function post(actor,path,form){const r=actor.post(path,{accept:'json',form});assert.equal(r.status,200,r.text);assert.equal(r.text.includes('"errors"'),false,r.text)}
function rowEdit(page,key){page.evaluate(key=>{document.querySelectorAll('[data-row-edit]').forEach(n=>n.removeAttribute('data-row-edit'));const row=Array.from(document.querySelectorAll('.tr')).find(r=>r.innerText.includes(key));const button=Array.from(row.querySelectorAll('button')).find(b=>b.innerText.trim().endsWith('Edit'));button.setAttribute('data-row-edit','Y');return true},key);page.locator('[data-row-edit]').click()}
feature('two kit component dialogs save their own quantities and preserve the other component',{
    expect(){
        const actor=session({user:'catalog.edit'}),id='FOLLOWUP_CAT_KIT_'+Date.now().toString(36),base='/apps/Products/Products/Product360/KitComponents',page=browser.newPage({user:'catalog.edit',viewport:{width:1280,height:1000},timeout:6})
        page.allowProblems(/userPhoto\?userId=/)
        post(actor,'/apps/Products/Products/NewProduct/create',{productId:id,productName:'Followup kit identity',ownerPartyId:'ORG_ZIZI_SERVICES',productTypeEnumId:'PtPickAssembly',amountUomId:'OTH_ea'})
        for(const [toProductId,quantity] of [['BOSS_PRD_OWN',2],['BOSS_PRD_DRAFT',4]])post(actor,base+'/storeRow',{productId:id,toProductId,quantity})
        const url='/qapps/Products/Products/Product360/KitComponents?productId='+id
        page.goto(url)
        for(const [key,before,after] of [['BOSS_PRD_OWN',2,3],['BOSS_PRD_DRAFT',4,5]]){
            rowEdit(page,key);const dialog=page.getByRole('dialog');assert.equal(Number(dialog.locator('input[name=quantity]').value()),before)
            dialog.locator('input[name=quantity]').fill(String(after));dialog.getByRole('button',{name:'Save',exact:true}).click();page.waitFor(()=>!document.querySelector('[role=dialog]'))
        }
        page.goto(url)
        const rows=actor.get(base+'/actions',{accept:'json',params:{productId:id}}).json().detail.kitRows
        assert.equal(rows.length,2);assert.equal(Number(rows.find(r=>r.toProductId==='BOSS_PRD_OWN').quantity),3);assert.equal(Number(rows.find(r=>r.toProductId==='BOSS_PRD_DRAFT').quantity),5)
        page.screenshot('Two-kit-component-ids-after-reload');log.warn('Kit identity '+id+' '+JSON.stringify(rows))
    }
})
