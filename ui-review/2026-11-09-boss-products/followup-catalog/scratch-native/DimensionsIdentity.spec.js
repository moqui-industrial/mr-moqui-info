function post(actor,path,form){const r=actor.post(path,{accept:'json',form});assert.equal(r.status,200,r.text);assert.equal(r.text.includes('"errors"'),false,r.text);return r}
function rowEdit(page,key){page.evaluate(key=>{document.querySelectorAll('[data-row-edit]').forEach(n=>n.removeAttribute('data-row-edit'));const row=Array.from(document.querySelectorAll('.tr')).find(r=>r.innerText.includes(key));const button=Array.from(row.querySelectorAll('button')).find(b=>b.innerText.trim().endsWith('Edit'));button.setAttribute('data-row-edit','Y');return true},key);page.locator('[data-row-edit]').click()}
feature('two dimension dialogs save their own row ids and survive reload',{
    expect(){
        const actor=session({user:'catalog.edit'}),id='FOLLOWUP_CAT_DIM_'+Date.now().toString(36),base='/apps/Products/Products/Product360/Dimensions',page=browser.newPage({user:'catalog.edit',viewport:{width:1280,height:1000},timeout:6})
        page.allowProblems(/userPhoto\?userId=/)
        post(actor,'/apps/Products/Products/NewProduct/create',{productId:id,productName:'Followup dimension identity',ownerPartyId:'ORG_ZIZI_SERVICES',productTypeEnumId:'PtAsset',amountUomId:'OTH_ea'})
        for(const [segment,type,value] of [['','Height',11],['','Width',22]])post(actor,base+'/storeRow',{productId:id,marketSegmentId:segment,uomDimensionTypeId:type,value,uomId:'LEN_m'})
        const url='/qapps/Products/Products/Product360/Dimensions?productId='+id
        page.goto(url)
        for(const [segment,before,after] of [['Height',11,111],['Width',22,222]]){
            rowEdit(page,segment);const dialog=page.getByRole('dialog')
            assert.equal(Number(dialog.locator('input[name=value]').value()),before)
            assert.equal(dialog.locator('input[name=marketSegmentId]').value(),'')
            dialog.locator('input[name=value]').fill(String(after));dialog.getByRole('button',{name:'Save',exact:true}).click()
            page.waitFor(()=>!document.querySelector('[role=dialog]'))
        }
        page.goto(url)
        const rows=actor.get(base+'/actions',{accept:'json',params:{productId:id}}).json().detail.dimensionRows
        assert.equal(rows.find(r=>r.uomDimensionTypeId==='Height').value,'111');assert.equal(rows.find(r=>r.uomDimensionTypeId==='Width').value,'222')
        assert.equal(new Set(rows.map(r=>r.productUomDimensionId)).size,2)
        page.screenshot('Two-dimension-row-ids-after-reload')
        log.warn('Dimension identity '+id+' '+JSON.stringify(rows.map(r=>({id:r.productUomDimensionId,segment:r.marketSegmentId,value:r.value}))))
    }
})
