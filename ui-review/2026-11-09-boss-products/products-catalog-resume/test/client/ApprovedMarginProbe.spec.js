function run(actor,serviceName,parameters){const response=actor.post('/apps/tools/Service/ServiceRun/runJson',{accept:'json',form:Object.assign({serviceName},parameters)});assert.equal(response.status,200,response.text.slice(0,400));return JSON.parse(response.text)}
feature('inspect existing approved standard and price context without writing',{
    expect(){
        const admin=session({user:'john.doe'})
        const standards=run(admin,'mantle.product.CostServices.find#ProductStandardCosts',{includeHistory:true}).standardCostRows;log.warn('Existing standards '+JSON.stringify(standards.map(r=>({productStandardCostId:r.productStandardCostId,productId:r.productId,state:r.state,organizationPartyId:r.organizationPartyId,totalCost:r.totalCost,unitCost:r.unitCost,quantity:r.quantity,quantityUomId:r.quantityUomId,priceUomId:r.priceUomId}))));for(const productId of Array.from(new Set(['BOSS_PRD_PACK',...standards.filter(r=>r.state==='approved').map(r=>r.productId)]))){
            log.warn('Existing prices '+productId+' '+JSON.stringify(run(admin,'ironstone.products.CatalogServices.find#ProductPrices',{productId,includeHistory:true}).priceRows.map(r=>({productPriceId:r.productPriceId,price:r.price,state:r.state,direction:r.direction,organizationPartyId:r.organizationPartyId,vendorPartyId:r.vendorPartyId,priceUomId:r.priceUomId,minQuantity:r.minQuantity}))))
        }

        const params={productId:'BOSS_PRD_PACK',organizationPartyId:'ORG_ZIZI_SERVICES',direction:'sales',priceUomId:'USD',quantity:1,quantityUomId:'OTH_ea'}
        for(const user of ['catalog.admin','catalog.price.read','catalog.cost.read']){
            const actor=session({user}),response=actor.get('/apps/Products/Prices/PriceExplain.qvt',{params})
            log.warn(user+' qvtstatus '+response.status+' prefix '+response.text.slice(0,500))
            response.save(user.replaceAll('.','-')+'-margin.qvt.txt')
        }
    }
})
