function run(admin, serviceName, parameters) {
    const response=admin.post('/apps/tools/Service/ServiceRun/runJson',{accept:'json',form:Object.assign({serviceName},parameters)})
    assert.equal(response.status,200,response.text.slice(0,500));return JSON.parse(response.text)
}
feature('bulk price preview can be left without writes and stale source is refused rather than applied',{
    expect(){
        const productId='UI_PRICE_RECOVERY_BULK_'+Date.now().toString(36),catalog=session({user:'catalog.edit'}),editor=session({user:'catalog.price.edit'}),admin=session({user:'john.doe'}),page=browser.newPage({user:'catalog.price.edit',viewport:{width:1280,height:1080},timeout:6})
        page.allowProblems(/userPhoto\?userId=|Confirm the reviewed price changes before applying|500 Internal Server Error/)
        catalog.post('/apps/Products/Products/NewProduct/create',{accept:'html',form:{productId,productName:productId,ownerPartyId:'ORG_ZIZI_SERVICES',productTypeEnumId:'PtAsset',amountUomId:'OTH_ea'}})
        const stored=editor.post('/apps/Products/Prices/List/store',{accept:'json',form:{productId,vendorPartyId:'ORG_ZIZI_SERVICES',priceTypeEnumId:'PptCurrent',pricePurposeEnumId:'PppPurchase',priceUomId:'USD',quantityUomId:'OTH_ea',minQuantity:'0',price:'20',changeReason:'UI bulk recovery fixture'}})
        assert.equal(stored.status,200,stored.text)
        const prices=()=>run(admin,'ironstone.products.CatalogServices.find#ProductPrices',{productId,includeHistory:true}).priceRows
        const price=prices()[0],url='/qapps/Products/Products/BulkPrice?productPriceIds='+price.productPriceId+'&organizationPartyId=ORG_ZIZI_SERVICES'
        const preview=()=>{
            page.goto(url)
            page.locator('#BulkPriceSetup input[name=fixedPrice]').fill('24.00')
            page.locator('#BulkPriceSetup input[name=effectiveDate]').fill('2031-06-03 14:00')
            page.locator('#BulkPriceSetup input[name=changeReason]').fill('UI bulk reviewed future change')
            page.locator('#BulkPriceSetup').getByRole('button',{name:'Preview price changes',exact:true}).click()
            page.waitForURL(/operationKey=/)
            page.waitFor(()=>document.querySelector('.q-page')?.innerText.includes('ready'))
        }
        preview()
        assert.equal(prices().length,1)
        assert.equal(Number(prices()[0].price),20)
        page.screenshot('Bulk-preview-no-writes-before-leaving')
        page.goto('/qapps/Products/Prices/List?productId='+productId+'&includeHistory=true')
        assert.equal(prices().length,1)
        assert.equal(Number(prices()[0].price),20)
        preview()
        const operationKey=page.evaluate(()=>new URL(location.href).searchParams.get('operationKey'))
        page.getByRole('button',{name:'Apply reviewed changes',exact:true}).click()
        page.waitFor(()=>document.body.innerText.includes('Confirm the reviewed price changes before applying'))
        assert.equal(prices().length,1)
        assert.equal(page.evaluate(()=>new URL(location.href).searchParams.get('operationKey')),operationKey)
        const correction=editor.post('/apps/Products/Prices/List/store',{accept:'json',form:{productId,productPriceId:price.productPriceId,expectedLastUpdatedStamp:price.lastUpdatedStamp,price:'21',minQuantity:'0',changeReason:'UI bulk concurrent source correction'}})
        assert.equal(correction.status,200,correction.text)
        page.getByRole('checkbox',{name:'I reviewed these rows and their proposed amounts',exact:true}).click()
        page.getByRole('button',{name:'Apply reviewed changes',exact:true}).click()
        page.waitFor(()=>document.querySelector('.q-page')?.innerText.includes('Price changed; preview again before applying'))
        assert.equal(prices().length,1)
        assert.equal(Number(prices()[0].price),21)
        page.screenshot('Bulk-stale-source-refused-with-row-reason')
        log.warn('Bulk preview cancel/unconfirmed/stale no mutation '+operationKey+' source '+price.productPriceId+' '+productId)
    }
})
