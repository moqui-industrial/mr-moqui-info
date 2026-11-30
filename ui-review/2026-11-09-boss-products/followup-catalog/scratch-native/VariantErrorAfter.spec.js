feature('actual over-limit and missing-revision errors return JSON while the original variant policy is restored',{
    expect(){
        const id='FOLLOWUP_CAT_VAR_20261110',actor=session({user:'followup.variant.20261110'}),admin=session({user:'catalog.admin'}),page=browser.newPage({user:'catalog.admin',viewport:{width:1280,height:1000},timeout:6}),base='/apps/Products/Products/VariantBuilder',policyPath='/apps/Products/Settings/VariantSettings/actions'
        page.allowProblems(/userPhoto\?userId=/)
        const original=admin.get(policyPath,{accept:'json',params:{organizationPartyId:'ORG_ZIZI_SERVICES'}}).json().settings
        assert.equal(original.batchLimit,1000)
        let changed=false
        try{
            page.goto('/qapps/Products/Settings/VariantSettings?organizationPartyId=ORG_ZIZI_SERVICES')
            page.locator('#VariantPolicy input[name=batchLimit]').fill('2');page.locator('#VariantPolicy input[name=changeReason]').fill('Verify named over-limit recovery after shared fix')
            page.locator('#VariantPolicy').getByRole('button',{name:'Save policy',exact:true}).click();changed=true
            const params={productId:id,copyFieldsJson:JSON.stringify(['description','amountUomId'])},preview=actor.get(base+'/preview',{accept:'json',params}).json()
            assert.equal(preview.batchLimit,2);assert.equal(preview.rows.length,4)
            const selection=JSON.stringify(preview.rows.map(r=>r.productFeatureIds)),over=actor.post(base+'/generate',{accept:'json',form:Object.assign({},params,{previewRevision:preview.previewRevision,selectedFeatureSetsJson:selection})})
            assert.equal(over.status>=400,true,over.text);assert.equal(over.json().errors.includes('Selection exceeds the interactive limit'),true,over.text);over.save('Variant-over-limit-named-error.json')
            const missing=actor.post(base+'/generate',{accept:'json',form:Object.assign({},params,{selectedFeatureSetsJson:JSON.stringify([preview.rows[0].productFeatureIds])})})
            assert.equal(missing.status>=400,true,missing.text);assert.equal(missing.json().errors.includes('Preview the selection before generating'),true,missing.text);missing.save('Variant-missing-revision-named-error.json')
            const batch=actor.get(base+'/batch',{accept:'json',params:{operationKey:'FOLLOWUP_OPERATION_MISSING'}})
            assert.equal(batch.status>=400,true,batch.text);assert.equal(batch.json().errors.includes('Variant operation is not available'),true,batch.text);batch.save('Variant-missing-operation-named-error.json')
            log.warn('After sharedfix:4validchoices atlimit2→'+over.status+' namedlimit; missingrevision→'+missing.status+' namedpreview; missingoperation→'+batch.status+' namedunavailable. No extra variantproducts created.')
        }finally{
            if(changed){page.goto('/qapps/Products/Settings/VariantSettings?organizationPartyId=ORG_ZIZI_SERVICES');page.locator('#VariantPolicy input[name=batchLimit]').fill(String(original.batchLimit));page.locator('#VariantPolicy input[name=changeReason]').fill('Restore exact policy values after error retest');page.locator('#VariantPolicy').getByRole('button',{name:'Save policy',exact:true}).click()}
            const restored=admin.get(policyPath,{accept:'json',params:{organizationPartyId:'ORG_ZIZI_SERVICES'}})
            assert.equal(JSON.stringify(restored.json().settings),JSON.stringify(original));restored.save('Variant-policy-restored-after-error-retest.json')
        }
    }
})
