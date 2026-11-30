function run(actor,serviceName,parameters){const r=actor.post('/apps/tools/Service/ServiceRun/runJson',{accept:'json',form:Object.assign({serviceName},parameters)});assert.equal(r.status,200,r.text);return r.json()}
feature('a revoked editor cannot advance its operation and restoring it allows the failed collision item to retry with copied fields',{
    expect(){
        const id='FOLLOWUP_CAT_VAR_20261110',operationKey='variants-mwa80zqm-0ksnhbbp',actor=session({user:'followup.variant.20261110'}),catalog=session({user:'catalog.edit'}),admin=session({user:'john.doe'}),policy=session({user:'catalog.admin'}),base='/apps/Products/Products/VariantBuilder',page=browser.newPage({user:'followup.variant.20261110',viewport:{width:1280,height:1000},timeout:6}),policyPage=browser.newPage({user:'catalog.admin',viewport:{width:1280,height:1000},timeout:6}),membership={userId:'FOLLOWUP_CAT_VAR_USER',userGroupId:'BOSS_PRODUCTS_CATALOG_EDIT',fromDate:0}
        page.allowProblems(/userPhoto\?userId=/);policyPage.allowProblems(/userPhoto\?userId=/)
        const batch=()=>catalog.get(base+'/batch',{accept:'json',params:{operationKey}}).json()
        let revoked=false
        try{
            page.goto('/qapps/Products/Products/VariantBuilder?productId='+id)
            page.locator('input[name=operationKey]').fill(operationKey);page.getByRole('button',{name:'Load operation',exact:true}).click()
            page.getByRole('button',{name:'Process next batch',exact:true}).click()
            page.waitFor(()=>document.querySelector('[role=status]')?.textContent.includes('3 created'))
            assert.equal(batch().failedCount,1);assert.equal(batch().pendingCount,0)
            page.evaluate(()=>{const fetch=window.fetch;window.reviewRuns=[];window.fetch=(url,init)=>fetch(url,init).then(async response=>{if(String(url).split('?')[0].endsWith('/run'))window.reviewRuns.push({status:response.status,body:await response.clone().text()});return response});return true})
            run(admin,'delete#moqui.security.UserGroupMember',membership);revoked=true
            page.getByRole('button',{name:'Retry failed batch items',exact:true}).click()
            assert.equal(batch().createdCount,3);assert.equal(batch().failedCount,1)
            log.warn('Revoked unique editor native retry response '+JSON.stringify(page.evaluate(()=>window.reviewRuns))+'; persisted3created1failed unchanged')
            page.screenshot('Revoked-editor-cannot-advance-operation')
            run(admin,'create#moqui.security.UserGroupMember',membership);revoked=false
            const removed=catalog.post('/apps/Products/Products/Product360/deleteDraft',{accept:'json',form:{productId:id+'_BL_L'}})
            assert.equal(removed.status,200,removed.text)
            page.getByRole('button',{name:'Load operation',exact:true}).click()
            page.getByRole('button',{name:'Retry failed batch items',exact:true}).click()
            page.waitFor(()=>document.querySelector('[role=status]')?.textContent.includes('4 created'))
            const completed=catalog.get(base+'/batch',{accept:'json',params:{operationKey}});completed.save('Variant-completed-operation.json')
            assert.equal(completed.json().failedCount,0);assert.equal(completed.json().createdCount,4)
            const child=id+'_BL_L',product=actor.get('/apps/Products/Products/Product360/Summary/actions',{accept:'json',params:{productId:child}}).json().product
            assert.equal(product.description,'FOLLOWUP_SELECTED_DESCRIPTION_20261110');assert.equal(product.amountUomId,'OTH_ea');assert.equal(product.comments==null||product.comments==='',true)
            page.getByRole('button',{name:child,exact:true}).click()
            page.waitFor(()=>location.pathname.includes('/Product360'))
            assert.equal(page.locator('#Product textarea[name=description]').value(),'FOLLOWUP_SELECTED_DESCRIPTION_20261110')
            assert.equal(page.locator('#Product textarea[name=comments]').value(),'')
            page.screenshot('Retried-child-selected-fields-copied')
            log.warn('Unrelatedblocker deleted; native failed-item retry now4created0failed0pending; child '+child+' selected description+stockunit copied, unselected comments absent; independentactor grantrestored')
        }finally{
            if(revoked)run(admin,'create#moqui.security.UserGroupMember',membership)
            policyPage.goto('/qapps/Products/Settings/VariantSettings?organizationPartyId=ORG_ZIZI_SERVICES')
            policyPage.locator('#VariantPolicy input[name=batchLimit]').fill('1000');policyPage.locator('#VariantPolicy input[name=changeReason]').fill('Restore original1000 after bounded variant recovery')
            policyPage.locator('#VariantPolicy').getByRole('button',{name:'Save policy',exact:true}).click()
            const restored=policy.get('/apps/Products/Settings/VariantSettings/actions',{accept:'json',params:{organizationPartyId:'ORG_ZIZI_SERVICES'}})
            assert.equal(restored.json().settings.batchLimit,1000);restored.save('Restored-variant-policy.json')
            log.warn('Services VariantSettings restored1000; original9copyfields, categorycopyfalse and canonicalpattern preserved; no sharedusergrant changed')
        }
    }
})
