function run(actor,serviceName,parameters){const r=actor.post('/apps/tools/Service/ServiceRun/runJson',{accept:'json',form:Object.assign({serviceName},parameters)});assert.equal(r.status,200,r.text);return r.json()}
feature('existing modified ordering is descending and review-created catalog page-size preference is cleared to the default',{
    expect(){
        const actor=session({user:'catalog.edit'}),admin=session({user:'john.doe'}),policyAdmin=session({user:'catalog.admin'}),unique=session({user:'followup.variant.20261110'}),path='/apps/Products/Products/List/actions/ProductList'
        const operationKey='variants-mwa8i5qt-yok3xcv1',base='/apps/Products/Products/VariantBuilder'
        const old=unique.get(base+'/batch',{accept:'json',params:{operationKey}}).json()
        assert.equal(old.productId,'FOLLOWUP_CAT_VAR_20261110')
        if(old.pendingCount){
            const complete=unique.post(base+'/run',{accept:'json',form:{operationKey,retryFailed:false}})
            assert.equal(complete.status,200,complete.text);assert.equal(complete.json().createdCount,0);assert.equal(complete.json().existingCount,4);assert.equal(complete.json().pendingCount,0)
            complete.save('Pre-normalization-operation-cleaned-existing-only.json')
            log.warn('Cleaned exact pre-normalization pending operation '+operationKey+' to4existing0created0pending; no new products.')
        }
        try{
            const response=actor.get(path,{accept:'json',params:{text:'FOLLOWUP_CAT_',pageSize:200,orderByField:'-lastUpdatedStamp'}}),data=response.json(),rows=data.productList
            assert.equal(response.status,200,response.text);assert.equal(rows.length>=4,true)
            for(let i=1;i<rows.length;i++)assert.equal(Number(rows[i-1].lastUpdatedStamp)>=Number(rows[i].lastUpdatedStamp),true,JSON.stringify(rows))
            response.save('Products-modified-descending.json')
            log.warn('Existing orderByField=-lastUpdatedStamp returned '+rows.length+' followup rows in descending stamp order. Earlier actual header/menu observation found no sort control or selected-only export option; these are capability limits, not added features.')
        }finally{
            run(admin,'delete#moqui.security.UserPreference',{userId:'BOSS_PRD_CATALOG_EDIT',preferenceKey:'screen.user.page.size'})
        }
        const reset=actor.get(path,{accept:'json',params:{text:'FOLLOWUP_CAT_'}})
        assert.equal(reset.status,200,reset.text);assert.equal(reset.json().pageSize,25);reset.save('Catalog-default-page-size-restored.json')
        const policy=policyAdmin.get('/apps/Products/Settings/VariantSettings/actions',{accept:'json',params:{organizationPartyId:'ORG_ZIZI_SERVICES'}})
        assert.equal(policy.json().settings.batchLimit,1000);policy.save('Services-policy-final-restored.json')
        const grant=unique.get('/apps/Products/Products/VariantBuilder/preview',{accept:'json',params:{productId:'FOLLOWUP_CAT_VAR_20261110'}})
        assert.equal(grant.status,200,grant.text);assert.equal(grant.json().rows.length,4);grant.save('Isolated-variant-editor-grant-restored.json')
        log.warn('Cleared only review-created BOSS_PRD_CATALOG_EDIT screen.user.page.size; current unparameterized pageSize25. Initial row presence/value was not captured, so this restores the documented default rather than claiming exact prior-row restoration. Owner column already default restored. Services batchLimit1000 and isolated actor grant verified.')
    }
})
