function post(actor,path,form){const r=actor.post(path,{accept:'json',form});assert.equal(r.status,200,r.text);assert.equal(r.text.includes('"errors"'),false,r.text);return r}
feature('four valid choices exceed a temporary interactive limit and queue a durable operation with an unrelated id collision',{
    expect(){
        const id='FOLLOWUP_CAT_VAR_20261110',actor=session({user:'followup.variant.20261110'}),catalog=session({user:'catalog.edit'}),admin=session({user:'catalog.admin'}),policyPage=browser.newPage({user:'catalog.admin',viewport:{width:1280,height:1000},timeout:6}),page=browser.newPage({user:'followup.variant.20261110',viewport:{width:1280,height:1000},timeout:6}),base='/apps/Products/Products/VariantBuilder'
        policyPage.allowProblems(/userPhoto\?userId=/);page.allowProblems(/userPhoto\?userId=/)
        const baseline=admin.get('/apps/Products/Settings/VariantSettings/actions',{accept:'json',params:{organizationPartyId:'ORG_ZIZI_SERVICES'}})
        const currentLimit=baseline.json().settings.batchLimit;assert.equal([1000,2].includes(currentLimit),true);if(currentLimit===1000)baseline.save('Original-variant-policy.json')
        if(currentLimit===1000){policyPage.goto('/qapps/Products/Settings/VariantSettings?organizationPartyId=ORG_ZIZI_SERVICES')
        policyPage.locator('#VariantPolicy input[name=batchLimit]').fill('2');policyPage.locator('#VariantPolicy input[name=changeReason]').fill('Bounded followup4validchoices interactive2')
        policyPage.locator('#VariantPolicy').getByRole('button',{name:'Save policy',exact:true}).click()}
        assert.equal(admin.get('/apps/Products/Settings/VariantSettings/actions',{accept:'json',params:{organizationPartyId:'ORG_ZIZI_SERVICES'}}).json().settings.batchLimit,2)
        page.goto('/qapps/Products/Products/VariantBuilder?productId='+id)
        const initial=actor.get(base+'/preview',{accept:'json',params:{productId:id}}).json()
        for(const field of initial.copyFieldOptions.filter(f=>!['description','amountUomId'].includes(f.value)))page.getByRole('checkbox',{name:field.label,exact:true}).click()
        page.getByRole('button',{name:'Preview combinations',exact:true}).click()
        page.waitFor(()=>document.querySelectorAll('[data-feature-key]').length===4)
        page.getByRole('button',{name:'Select allowed on page',exact:true}).click()
        assert.equal(page.getByRole('button',{name:'Generate selected',exact:true}).attribute('disabled')!==null,true)
        assert.equal(page.text().includes('4 selected')&&page.text().includes('interactive limit 2'),true)
        const params={productId:id,productTypeEnumId:'PtAsset',copyFieldsJson:JSON.stringify(['description','amountUomId']),copyCategoryMembers:false},preview=actor.get(base+'/preview',{accept:'json',params}).json()
        const refused=actor.post(base+'/generate',{accept:'json',form:Object.assign({},params,{previewRevision:preview.previewRevision,selectedFeatureSetsJson:JSON.stringify(preview.rows.map(r=>r.productFeatureIds))})})
        log.warn('REPRODUCED overlimit nativeendpoint status='+refused.status+' body='+JSON.stringify(refused.text));refused.save('Over-limit-endpoint-response.txt');assert.equal(refused.status,200);assert.equal(refused.text.trim(),'')
        page.screenshot('Four-valid-choices-interactive-limit2')
        page.getByRole('button',{name:'Queue selected',exact:true}).click()
        page.waitFor(()=>document.querySelector('input[name=operationKey]')?.value.startsWith('variants-'))
        const operationKey=page.locator('input[name=operationKey]').value(),collision=preview.rows[0].proposedProductId
        post(catalog,'/apps/Products/Products/NewProduct/create',{productId:collision,productName:'Unrelated followup collision blocker',ownerPartyId:'ORG_ZIZI_SERVICES',productTypeEnumId:'PtAsset',amountUomId:'OTH_ea'})
        page.getByRole('button',{name:'Process next batch',exact:true}).click()
        page.waitFor(()=>document.querySelector('[role=status]')?.textContent.includes('1 failed'))
        const result=actor.get(base+'/batch',{accept:'json',params:{operationKey}});result.save('Variant-failed-operation.json')
        assert.equal(result.json().failedCount,1);assert.equal(result.json().createdCount,1);assert.equal(result.json().pendingCount,2)
        page.screenshot('Collision-fails-one-item-others-persist')
        log.warn('Queued '+operationKey+' base '+id+'; unrelatedblocker '+collision+'; nativeprocess2 yields1created1failed2pending. Overlimit4validsets namedrefusal; policycurrently2 pendingrestore1000 afterretry.')
    }
})
