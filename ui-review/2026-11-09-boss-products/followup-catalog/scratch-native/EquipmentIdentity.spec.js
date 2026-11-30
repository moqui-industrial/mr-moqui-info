function post(actor,path,form){const r=actor.post(path,{accept:'json',form});assert.equal(r.status,200,r.text);assert.equal(r.text.includes('"errors"'),false,r.text)}
function rowEdit(page,key){page.evaluate(key=>{document.querySelectorAll('[data-row-edit]').forEach(n=>n.removeAttribute('data-row-edit'));const row=Array.from(document.querySelectorAll('.tr')).find(r=>r.innerText.includes(key));const button=Array.from(row.querySelectorAll('button')).find(b=>b.innerText.trim().endsWith('Edit'));button.setAttribute('data-row-edit','Y');return true},key);page.locator('[data-row-edit]').click()}
feature('two equipment meter dialogs retain independent targets after saving and reloading',{
    expect(){
        const actor=session({user:'catalog.edit'}),id='FOLLOWUP_CAT_EQUIP_'+Date.now().toString(36),base='/apps/Products/Products/Product360/Equipment',page=browser.newPage({user:'catalog.edit',viewport:{width:1280,height:1000},timeout:6})
        page.allowProblems(/userPhoto\?userId=/)
        post(actor,'/apps/Products/Products/NewProduct/create',{productId:id,productName:'Followup equipment identity',ownerPartyId:'ORG_ZIZI_SERVICES',productTypeEnumId:'PtAsset',assetTypeEnumId:'AstTpEquipment',amountUomId:'OTH_ea'})
        for(const [meterName,type,unit] of [['FOLLOWUP_METER_A','PdMtrDistance','LEN_m'],['FOLLOWUP_METER_B','PdMtrUseCount','OTH_ea']])post(actor,base+'/storeRow',{productId:id,productMeterTypeId:type,meterUomId:unit,meterName})
        const url='/qapps/Products/Products/Product360/Equipment?productId='+id
        page.goto(url)
        for(const name of ['FOLLOWUP_METER_A','FOLLOWUP_METER_B']){
            rowEdit(page,name);const dialog=page.getByRole('dialog');assert.equal(dialog.locator('input[name=meterName]').value(),name)
            dialog.locator('input[name=meterName]').fill(name+'_EDIT');dialog.getByRole('button',{name:'Save',exact:true}).click();page.waitFor(()=>!document.querySelector('[role=dialog]'))
        }
        page.goto(url)
        const rows=actor.get(base+'/actions',{accept:'json',params:{productId:id}}).json().detail.meterRows
        assert.equal(rows.length,2);assert.equal(new Set(rows.map(r=>r.productMeterId)).size,2)
        for(const name of ['FOLLOWUP_METER_A_EDIT','FOLLOWUP_METER_B_EDIT'])assert.equal(rows.some(r=>r.meterName===name),true)
        page.screenshot('Two-equipment-meter-ids-after-reload');log.warn('Equipment identity '+id+' '+JSON.stringify(rows))
    }
})
