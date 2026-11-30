function post(actor,path,form){const r=actor.post(path,{accept:'json',form});assert.equal(r.status,200,r.text);assert.equal(r.text.includes('"errors"'),false,r.text)}
function action(page,label){page.evaluate(label=>{document.querySelectorAll('[data-action-review]').forEach(n=>n.removeAttribute('data-action-review'));const a=Array.from(document.querySelectorAll('button,a,.q-item')).filter(n=>n.getBoundingClientRect().width&&n.innerText.includes(label));a[a.length-1].setAttribute('data-action-review','Y');return true},label);page.locator('[data-action-review]').click()}
feature('a contradictory transitive feature rule is refused with retained input and a used feature cannot be deleted',{
    expect(){
        const actor=session({user:'catalog.edit'}),suffix=Date.now().toString(36),ids=['A','B','C'].map(x=>'FOLLOWUP_CAT_RULE_'+x+'_'+suffix),labels=['A','B','C'].map(x=>'Followup rule '+x+' '+suffix),base='/apps/Products/Features/FeatureInteractions',page=browser.newPage({user:'catalog.edit',viewport:{width:1280,height:1000},timeout:6})
        page.allowProblems(/userPhoto\?userId=|Feature dependency conflicts|This catalog master is used|500 Internal Server Error/)
        for(let i=0;i<3;i++)post(actor,'/apps/Products/Features/NewFeature/create',{productFeatureId:ids[i],description:labels[i],ownerPartyId:'ORG_ZIZI_SERVICES',productFeatureTypeEnumId:'PftColor'})
        for(let i=0;i<2;i++)post(actor,base+'/saveInteraction',{productFeatureId:ids[i],toProductFeatureId:ids[i+1],iactnTypeEnumId:'PfitDependency'})
        page.goto('/qapps/Products/Features/FeatureInteractions')
        page.getByRole('button',{name:'Add rule',exact:true}).click();let dialog=page.getByRole('dialog')
        dialog.getByLabel('Feature',{exact:true}).click();page.getByRole('option',{name:labels[0],exact:true}).click()
        dialog.getByLabel('Related feature',{exact:true}).click();page.getByRole('option',{name:labels[2],exact:true}).click()
        dialog.getByLabel('Interaction',{exact:true}).click();page.getByRole('option',{name:'Incompatible',exact:true}).click()
        dialog.locator('input[name=quantity]').fill('2')
        dialog.getByRole('button',{name:'Save',exact:true}).click()
        page.waitFor(()=>document.body.innerText.includes('Feature dependency conflicts with incompatible rule'))
        assert.equal(dialog.count(),1);assert.equal(dialog.locator('input[name=quantity]').value(),'2')
        const rows=actor.get(base+'/actions/Interactions',{accept:'json',params:{productFeatureId:ids[0]}}).json().rows
        assert.equal(rows.some(r=>r.toProductFeatureId===ids[1]),true);assert.equal(rows.some(r=>r.toProductFeatureId===ids[2]),false)
        page.screenshot('Contradictory-rule-refused-and-input-retained')
        page.keyboard.press('Escape')
        page.goto('/qapps/Products/Features/FeatureDetail?productFeatureId=BOSS_VAR_BLUE')
        action(page,'More');action(page,'Delete unused feature')
        page.locator('.q-dialog-plugin').getByRole('button',{name:'Confirm',exact:true}).click()
        page.waitFor(()=>document.body.innerText.includes('This catalog master is used by'))
        const result=actor.get('/apps/Products/Features/FeatureDetail/actions',{accept:'json',params:{productFeatureId:'BOSS_VAR_BLUE'}}).json()
        assert.equal(result.master.productFeatureId,'BOSS_VAR_BLUE')
        assert.equal(page.text().includes('Ocean blue'),true)
        page.screenshot('Used-feature-delete-refused')
        log.warn('Contradiction '+ids.join('→')+' incompatibleA→C refused; only2dependenciespersist. Used BOSS_VAR_BLUE native deleteconfirm refused and masterremains.')
    }
})
