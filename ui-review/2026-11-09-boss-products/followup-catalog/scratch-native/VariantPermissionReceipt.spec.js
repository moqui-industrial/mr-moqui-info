function run(actor,serviceName,parameters){const r=actor.post('/apps/tools/Service/ServiceRun/runJson',{accept:'json',form:Object.assign({serviceName},parameters)});assert.equal(r.status,200,r.text);return r.json()}
feature('revoked unique editor cannot process pending work and restoring the grant resumes the same operation safely',{
    expect(){
        const id='FOLLOWUP_CAT_VAR_20261110',actor=session({user:'followup.variant.20261110'}),catalog=session({user:'catalog.edit'}),admin=session({user:'john.doe'}),page=browser.newPage({user:'followup.variant.20261110',viewport:{width:1280,height:1000},timeout:6}),base='/apps/Products/Products/VariantBuilder',membership={userId:'FOLLOWUP_CAT_VAR_USER',userGroupId:'BOSS_PRODUCTS_CATALOG_EDIT',fromDate:0}
        page.allowProblems(/userPhoto\?userId=|403 Forbidden|is not authorized/)
        page.goto('/qapps/Products/Products/VariantBuilder?productId='+id)
        page.getByRole('button',{name:'Select allowed on page',exact:true}).click();page.getByRole('button',{name:'Queue selected',exact:true}).click()
        page.waitFor(()=>document.querySelector('input[name=operationKey]')?.value.startsWith('variants-'))
        const operationKey=page.locator('input[name=operationKey]').value(),batch=()=>catalog.get(base+'/batch',{accept:'json',params:{operationKey}}).json()
        assert.equal(batch().pendingCount,4)
        let revoked=false
        try{
            run(admin,'delete#moqui.security.UserGroupMember',membership);revoked=true
            page.getByRole('button',{name:'Process next batch',exact:true}).click()
            page.waitFor(()=>document.querySelector('[role=alert]')?.innerText.includes('not authorized'))
            assert.equal(batch().pendingCount,4);assert.equal(batch().existingCount,0)
            page.screenshot('Revoked-editor-named-refusal-four-pending-unchanged')
            run(admin,'create#moqui.security.UserGroupMember',membership);revoked=false
            page.getByRole('button',{name:'Process next batch',exact:true}).click()
            page.waitFor(()=>document.querySelector('[role=status]')?.textContent.includes('4 existing'))
            assert.equal(batch().pendingCount,0);assert.equal(batch().existingCount,4)
            const product=catalog.get('/apps/Products/Products/Product360/Summary/actions',{accept:'json',params:{productId:id+'_BL_L'}}).json().product
            assert.equal(product.description,'FOLLOWUP_SELECTED_DESCRIPTION_20261110');assert.equal(product.comments==null||product.comments==='',true)
            page.screenshot('Restored-grant-same-operation-four-existing')
            log.warn('Revoked actor denied native processing with4pending unchanged; grantrestore resumes SAMEoperation '+operationKey+'→4existing0pending, existingchildvaluespreserved. Sharedusers untouched.')
        }finally{if(revoked)run(admin,'create#moqui.security.UserGroupMember',membership)}
    }
})
