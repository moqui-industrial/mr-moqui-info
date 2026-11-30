function run(actor,serviceName,parameters){const r=actor.post('/apps/tools/Service/ServiceRun/runJson',{accept:'json',form:Object.assign({serviceName},parameters)});return{status:r.status,body:r.text,data:r.status===200?r.json():null}}
feature('used product deletion is refused and obsolete variant cannot be added to a real open sales order',{
    expect(){
        const actor=session({user:'catalog.edit'}),admin=session({user:'john.doe'}),obsolete='REVIEW_VIRT_3AXIS_BL_REVIEW_FAB_A_L',summary='/apps/Products/Products/Product360/Summary/actions'
        const before=actor.get(summary,{accept:'json',params:{productId:'BOSS_PRD_OWN'}}).json().product
        const refused=actor.post('/apps/Products/Products/Product360/deleteDraft',{accept:'json',form:{productId:'BOSS_PRD_OWN'}})
        assert.equal(refused.status>=400,true,refused.text);assert.equal(refused.text.includes('Only unused drafts may be deleted'),true,refused.text)
        assert.equal(actor.get(summary,{accept:'json',params:{productId:'BOSS_PRD_OWN'}}).json().product.productId,before.productId)
        assert.equal(actor.get(summary,{accept:'json',params:{productId:obsolete}}).json().product.statusId,'PrdObsolete')
        const created=run(admin,'mantle.order.OrderServices.create#Order',{orderName:'FOLLOWUP_CAT_OBSOLETE_'+Date.now().toString(36),vendorPartyId:'ORG_ZIZI_SERVICES',customerPartyId:'BOSS_CS_CUST_OTHER',currencyUomId:'USD'})
        assert.equal(created.status,200,created.body)
        const params={orderId:created.data.orderId,orderPartSeqId:created.data.orderPartSeqId,quantity:1,unitAmount:15},positive=run(admin,'mantle.order.OrderServices.add#OrderProductQuantity',Object.assign({productId:'BOSS_PRD_OWN'},params))
        assert.equal(positive.status,200,positive.body)
        const negative=run(admin,'mantle.order.OrderServices.add#OrderProductQuantity',Object.assign({productId:obsolete},params))
        assert.equal(negative.status>=400,true,negative.body);assert.equal(negative.body.includes('PrdObsolete'),true,negative.body)
        negative.body.includes('not usable')||negative.body.includes('Obsolete')
        log.warn('Useddelete '+refused.status+' masterunchanged; actualopenorder '+created.data.orderId+'/'+created.data.orderPartSeqId+' acceptsactive BOSS_PRD_OWN; samevalidquantity/amount obsolete '+obsolete+' refused '+negative.body)
    }
})
