feature('actual catalog export returns named narrow-filter guidance for201 matches and removes its temporary fixtures',{
    expect(){
        const actor=session({user:'catalog.edit'}),ids=[],prefix='FOLLOWUP_EXPORT_LIMIT_20261110_'
        try{
            for(let i=0;i<201;i++){
                const id=prefix+String(i).padStart(3,'0'),r=actor.post('/apps/Products/Products/NewProduct/create',{accept:'json',form:{productId:id,productName:id,ownerPartyId:'ORG_ZIZI_SERVICES',productTypeEnumId:'PtAsset',amountUomId:'OTH_ea'}})
                assert.equal(r.status,200,r.text);ids.push(id)
            }
            const response=actor.get('/apps/Products/Products/List.csv',{params:{text:prefix,pageSize:1,pageIndex:1,pageNoLimit:true}})
            response.save('Catalog-over-200-guidance-response.txt')
            assert.equal(response.status>=400,true,response.text.slice(0,500))
            assert.equal(response.text.includes('Narrow product export to at most 200 matching products'),true,response.text.slice(0,500))
            assert.equal(response.text.startsWith('Product ID,Name'),false)
            const workbook=actor.get('/apps/Products/Products/List.xlsx',{params:{text:prefix,pageSize:1,pageIndex:1,pageNoLimit:true}})
            workbook.save('Catalog-over-200-XLSX-guidance-response.json')
            assert.equal(workbook.status>=400,true,workbook.text.slice(0,500))
            assert.equal(workbook.json().errors.includes('Narrow product export to at most 200 matching products'),true,workbook.text.slice(0,500))
            log.warn('Actual authored CSV/XLSX export request201matches, stalepage1/size1/pageNoLimittrue→'+response.status+' namednarrow-filterguidance, no partialCSVsuccess')
        }finally{
            for(const productId of ids){const removed=actor.post('/apps/Products/Products/Product360/deleteDraft',{accept:'json',form:{productId}});assert.equal(removed.status,200,removed.text)}
            const result=actor.get('/apps/Products/Products/List/actions/ProductList',{accept:'json',params:{text:prefix}}).json()
            assert.equal(result.productListCount,0);log.warn('Removed all '+ids.length+' temporary overflowdrafts; prefixcount0')
        }
    }
})
