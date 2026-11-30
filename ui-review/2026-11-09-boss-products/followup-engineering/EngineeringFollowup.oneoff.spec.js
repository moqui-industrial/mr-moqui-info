// Finite disposable Products follow-up evidence. Not a registered suite or server component.
const RUN='/apps/tools/Service/ServiceRun/runJson', stamp=String(Date.now())+'_'+Math.random().toString(36).slice(2,7)
const org='ORG_ZIZI_SERVICES', password='ProductsReview2026!'
let admin
spec({setupSpec(){admin=session({user:'john.doe'});admin.get('/apps/tools/Service/ServiceRun')}})
function svc(name,input={}){
 const r=admin.post(RUN,{json:Object.assign({serviceName:name},input),accept:'json'})
 assert.equal(r.status,200,r.text);const out=r.json();assert.equal(!!out.errors,false,r.text);return out
}
function grid(entityName,conditions={},columns=[]){return svc('org.moqui.dev.DatabaseServices.get#DataGridRows',{source:{type:'entity',entityName,conditions},columns,page:1,size:200}).data}
function pageFor(user='catalog.edit',extra={}){const p=browser.newPage(Object.assign({user,viewport:{width:1280,height:1080},timeout:30},extra));p.allowProblems(/userPhoto\?userId=/);return p}
function ensure(entity,key,values={}){if(!grid(entity,key).length)svc('create#'+entity,Object.assign({},key,values))}
feature('prepare only the disposable routing terminal release candidate',{
 expect(){
  const routingId='100055',before=svc('mantle.work.RoutingServices.get#RoutingDetail',{workEffortId:routingId}),newName='Terminal postfix release candidate '+stamp
  const operation=svc('mantle.work.RoutingServices.store#RoutingOperation',{workEffortId:routingId,operationWorkEffortId:before.releasedOperationRows[0].workEffortId,workEffortName:newName,changeReason:'Prepare only disposable route terminal approval'})
  const after=svc('mantle.work.RoutingServices.get#RoutingDetail',{workEffortId:routingId})
  assert.equal(after.releaseHistory.length,before.releaseHistory.length)
  assert.equal(after.operationRows.length,1)
  assert.equal(after.operationRows[0].workEffortName,newName)
  log.info(JSON.stringify({routingId,operationId:operation.operationWorkEffortId,expectedOperationName:newName,expectedRevision:after.expectedRevision,priorReleaseHistory:before.releaseHistory.length,preparedOnly:true,productId:'PRD_UI_MFG_FIN',organizationPartyId:'ORG_ZIZI_RETAIL',actor:'catalog.method.approve',terminalPath:'/apps/Products/Products/Product360/BOM/RoutingDetail?productId=PRD_UI_MFG_FIN&workEffortId='+routingId}))
 }
})
feature('disposable routing current and historical readback agrees after the actual releases',{
 expect(){
  const routingId='100055',persisted=svc('mantle.work.RoutingServices.get#RoutingDetail',{workEffortId:routingId}),p=pageFor('catalog.method.approve')
  assert.equal(persisted.releaseHistory.length,2)
  assert.equal(persisted.releasedOperationRows.length,1)
  const latestName=persisted.releasedOperationRows[0].workEffortName,url='/qapps/Products/Products/Product360/BOM/RoutingDetail?productId=PRD_UI_MFG_FIN&workEffortId='+routingId
  p.goto(url)
  p.waitFor(name=>document.querySelector('.q-page')?.innerText.includes(name),{arg:latestName})
  assert.equal(p.text().includes('1 released operation'),true)
  p.screenshot('routing-current-after-real-releases')
  const historicalDate=persisted.releaseHistory[1].fromDate,historical=svc('mantle.work.RoutingServices.get#RoutingDetail',{workEffortId:routingId,asOfDate:historicalDate})
  p.goto(url+'&asOfDate='+encodeURIComponent(String(historicalDate)))
  p.waitFor(name=>document.querySelector('.q-page')?.innerText.includes(name),{arg:historical.releasedOperationRows[0].workEffortName})
  assert.equal(historical.releasedOperationRows[0].workEffortName===latestName,false)
  p.screenshot('routing-historical-release-still-readable')
  log.info(JSON.stringify({routingId,releaseHistory:2,currentReleasedOperations:1,latestName,historicalDate,historicalName:historical.releasedOperationRows[0].workEffortName,sourceChanges:false,newFinding:false}))
 }
})
feature('disposable routing release exposes the retained earlier snapshot in the actual browser',{
 expect(){
  const routingId='100055',before=svc('mantle.work.RoutingServices.get#RoutingDetail',{workEffortId:routingId})
  const newName='Revised disposable operation '+stamp
  const operation=svc('mantle.work.RoutingServices.store#RoutingOperation',{workEffortId:routingId,operationWorkEffortId:before.releasedOperationRows[0].workEffortId,workEffortName:newName,changeReason:'Only disposable route revised for dated release review'})
  const asOfDate=new Date().toISOString(),p=pageFor('catalog.method.approve'),url='/qapps/Products/Products/Product360/BOM/RoutingDetail?productId=PRD_UI_MFG_FIN&workEffortId='+routingId+'&asOfDate='+encodeURIComponent(asOfDate)
  p.goto(url)
  p.getByRole('button',{name:'Approve routing',exact:true}).click()
  const rendered=p.evaluate(()=>{const f=document.querySelector('#RoutingRelease');return{action:f.getAttribute('action'),hidden:Array.from(f.querySelectorAll('input[type=hidden]')).map(e=>({name:e.name,value:e.value}))}})
  p.evaluate(()=>{window.__releaseReview=null;const fetch=window.fetch;window.fetch=function(...args){return fetch.apply(this,args).then(response=>{const url=String(args[0]);if(url.includes('/releaseRouting'))response.clone().text().then(responseText=>window.__releaseReview={url,status:response.status,responseText});return response})};return true})
  p.fill('#RoutingRelease input[name=changeReason]','Bounded real browser release '+stamp)
  p.locator('#RoutingRelease').getByRole('button',{name:'Release routing',exact:true}).click()
  p.waitFor(()=>!document.querySelector('[role=dialog]'))
  p.waitFor(()=>window.__releaseReview!==null)
  const response=p.evaluate(()=>window.__releaseReview),persisted=svc('mantle.work.RoutingServices.get#RoutingDetail',{workEffortId:routingId}),responseJson=JSON.parse(response.responseText)
  const actualBody=p.text(),afterUrl=p.url()
  assert.equal(persisted.releasedOperationRows.length,1)
  assert.equal(persisted.releasedOperationRows[0].workEffortName,newName)
  assert.equal(!!responseJson.screenParameters.asOfDate,true,response.responseText)
  assert.equal(actualBody.includes('Revised disposable operation'),false,actualBody)
  p.screenshot('routing-released-old-snapshot-before')
  log.info(JSON.stringify({routingId,operationId:operation.operationWorkEffortId,rendered,response,afterUrl,persistedReleaseCount:persisted.releaseHistory.length,persistedReleasedCount:persisted.releasedOperationRows.length,persistedOperationName:newName,uiRetainsPriorReleasedOperation:true}))
 }
})
feature('direct operational stock tabs and valuation helpers retain their owning authority',{
 expect(){
  const reader=session({user:'catalog.reader'});reader.get('/apps/Products/Products/Product360/Stock',{params:{productId:'BOSS_PRD_OWN',facilityId:'BOSS_PRD_WH'}})
  const evidence=[]
  for(const tab of ['Movements','Reservations']){
   const params={productId:'BOSS_PRD_OWN',facilityId:'BOSS_PRD_WH',appRoot:'Warehouse'}
   const denied=admin.get('/apps/Products/Products/Product360/Stock/'+tab,{params,accept:'json'})
   denied.save('Products-'+tab+'-forged.json');assert.equal(denied.text.includes(tab==='Movements'?'Stock movements':'Open reservations'),false)
   assert.equal(denied.text.includes('BOSS_PRD_STOCK'),false)
   const owning=admin.get('/apps/Warehouse/Inventory/Availability/'+tab,{params,accept:'html'})
   owning.save('Warehouse-'+tab+'-holder.html');assert.equal(owning.status,200,owning.text)
   assert.equal(owning.text.includes(tab==='Movements'?'Stock movements':'Open reservations'),true,owning.text)
   evidence.push({tab,productsStatus:denied.status,warehouseStatus:owning.status})
  }
  const before=grid('mantle.product.asset.Asset',{assetId:'BOSS_COST_STOCK'},['assetId','acquireCost','quantityOnHandTotal'])
  const repair=admin.post('/apps/Products/InventoryValuation/repairCost',{form:{appRoot:'Accounting',organizationPartyId:org,repairProductId:'BOSS_PRD_PACK',repairFacilityId:'BOSS_PRD_WH',acquireCost:'8',changeReason:'Forbidden inherited repair guard '+stamp,operationKey:'UI_NO_REPAIR_'+stamp},accept:'json'})
  repair.save('Products-repairCost-forged.json');assert.equal(repair.status>=400,true,repair.text);assert.equal(repair.text.includes('not available in Products'),true,repair.text)
  assert.deepEqual(grid('mantle.product.asset.Asset',{assetId:'BOSS_COST_STOCK'},['assetId','acquireCost','quantityOnHandTotal']),before)
  for(const [transition,choice,root]of[['choices','organizations','Accounting'],['reportChoices','facilities','Warehouse'],['inventoryChoices','products','Warehouse']]){
   const params={choice,appRoot:root,organizationPartyId:org,term:choice==='organizations'?org:choice==='products'?'BOSS_PRD_OWN':'BOSS_PRD_WH'}
   const narrow=reader.get('/apps/Products/InventoryValuation/'+transition,{params,accept:'json'});narrow.save('Products-'+transition+'-catalog-only.json')
   assert.equal(narrow.status>=400,true,narrow.text);assert.equal(narrow.text.includes('BOSS_PRD_WH'),false)
   const owningPath=root==='Accounting'?'/apps/Accounting/Inventory/InventoryValuation/':'/apps/Warehouse/Reports/InventoryValuation/'
   const holder=admin.get(owningPath+transition,{params,accept:'json'});holder.save(root+'-'+transition+'-holder.json')
   assert.equal(holder.status,200,holder.text)
   assert.equal(holder.json().length>0,true,holder.text)
   evidence.push({transition,nonholderStatus:narrow.status,holderStatus:holder.status,holderText:holder.text})
  }
  log.info(JSON.stringify({boundaries:evidence,repairStatus:repair.status,unchangedAsset:before}))
 }
})
feature('Admin catalog health fix returns to its exact origin with one Back',{
 expect(){
  const p=pageFor('john.doe'),origin='/qapps/Admin/Operations/Health?providerKey=products.catalogChecks&organizationPartyId='+org
  p.goto(origin)
  p.waitFor(()=>Array.from(document.querySelectorAll('a')).some(a=>a.getAttribute('href')?.includes('/Products/CatalogChecks')))
  const actualOrigin=p.url(),href=p.evaluate(()=>Array.from(document.querySelectorAll('a')).find(a=>a.getAttribute('href')?.includes('/Products/CatalogChecks')).getAttribute('href'))
  p.locator('a[href="'+href+'"] ').first().click()
  p.waitForURL(url=>url.includes('/Products/CatalogChecks'))
  p.waitFor(()=>!!document.querySelector('#CheckSelection'))
  p.evaluate(()=>{history.back();return true});p.waitForURL(url=>url===actualOrigin)
  p.screenshot('Admin-health-one-back')
  log.info(JSON.stringify({origin:actualOrigin,fixHref:href,returned:p.url(),oneBack:true}))
 }
})
feature('a live reviewed import refuses a revoked grant and applies once after restoration',{
 expect(){
  const username='review.import.'+stamp,partyId='UI_IMP_USER_'+stamp,productId='UI_IMP_REVOKED_'+stamp
  svc('create#mantle.party.Party',{partyId,partyTypeEnumId:'PtyPerson'})
  svc('create#mantle.party.Person',{partyId,firstName:'Import review',lastName:stamp})
  svc('create#mantle.party.PartyRelationship',{fromPartyId:partyId,toPartyId:org,relationshipTypeEnumId:'PrtAgent',toRoleTypeId:'OrgInternal',fromDate:'2000-01-01T00:00:00Z'})
  const user=svc('org.moqui.impl.UserServices.create#UserAccount',{username,partyId,userFullName:'Disposable import revoke review',newPassword:password,newPasswordVerify:password,locale:'en_US',currencyUomId:'USD'})
  const membership={userId:user.userId,userGroupId:'BOSS_PRODUCTS_CATALOG_EDIT',fromDate:'2000-01-01T00:00:00Z'}
  for(const userGroupId of ['BOSS_USERS','BOSS_PRODUCTS','BOSS_PRODUCTS_CATALOG_EDIT'])svc('create#moqui.security.UserGroupMember',{userId:user.userId,userGroupId,fromDate:membership.fromDate})
  const p=pageFor(username,{password})
  p.allowProblems(/\/ProductImport\/Index\/apply/)
  p.allowProblems(/notification: warning Error: Catalog.*authority is required|notification: warning Error: Catalog.*not available|notification: warning Error: Catalog edit/)
  p.allowProblems(/notification: warning Error: This import kind needs its own edit authority/)
  p.goto('/qapps/Products/ProductImport?organizationPartyId='+org)
  p.fill('#CatalogImportUpload textarea[name=sourceText]','productId,productName\n'+productId+',Restored live grant product\n')
  p.getByRole('button',{name:'Stage import',exact:true}).click()
  p.waitFor(()=>!!document.querySelector('#ValidateCatalogImport'))
  p.getByRole('button',{name:'Validate mapped rows',exact:true}).click()
  p.waitFor(()=>!!document.querySelector('#ApplyCatalogImport'))
  const key=p.evaluate(()=>new URL(location.href).searchParams.get('operationKey'))
  const revoked=svc('delete#moqui.security.UserGroupMember',membership)
  let restored=false
  try{
   p.getByRole('button',{name:'Apply reviewed valid rows',exact:true}).click()
   p.locator('.q-dialog-plugin button:last-child').click()
   p.waitFor(()=>Array.from(document.querySelectorAll('.q-notification')).some(n=>/authority|required|permission|not available/i.test(n.innerText)))
   assert.equal(grid('mantle.product.Product',{productId}).length,0)
   const job=grid('mantle.product.ProductCatalogOperation',{operationKey:key},['operationKey','state','appliedCount'])[0]
   log.info(JSON.stringify({revokedUsername:username,operationKey:key,revokedState:job.state,noProduct:true,notice:p.evaluate(()=>Array.from(document.querySelectorAll('.q-notification')).map(n=>n.innerText))}))
  }finally{const restoredMembership=svc('create#moqui.security.UserGroupMember',membership);restored=true}
  assert.equal(restored,true)
  p.goto('/qapps/Products/ProductImport?operationKey='+key)
  p.getByRole('button',{name:'Apply reviewed valid rows',exact:true}).click()
  p.locator('.q-dialog-plugin button:last-child').click()
  p.waitFor(()=>document.querySelector('.q-page')?.innerText.includes('1 applied'))
  assert.equal(grid('mantle.product.Product',{productId},['productId','productName'])[0].productName,'Restored live grant product')
  p.screenshot('import-grant-restored-positive')
  log.info(JSON.stringify({operationKey:key,productId,restoredGrant:true,appliedCount:1}))
 }
})
feature('restore the early aborted disposable import account membership',{
 expect(){
  const result=svc('store#moqui.security.UserGroupMember',{userId:'100051',userGroupId:'BOSS_PRODUCTS_CATALOG_EDIT',fromDate:'2000-01-01T00:00:00Z'})
  log.info('Restored only disposable import account100051 after harness assertion interrupted before apply')
 }
})
feature('import file size row and UTF8 limits refuse named inputs then valid UTF8 stages',{
 expect(){
  const p=pageFor(),base='/qapps/Products/ProductImport?organizationPartyId='+org
  p.allowProblems(/\/ProductImport\/Index\/stage/)
  p.allowProblems(/notification: warning Error: Import files may contain at most 2 MiB|notification: warning Error: Import at most 5000 data rows|notification: warning Error: The file is not valid UTF-8/)
  const cases=[{name:'too-large.csv',kind:'size',expected:'Import files may contain at most 2 MiB'},
   {name:'too-many.csv',kind:'rows',expected:'Import at most 5000 data rows'},
   {name:'invalid-utf8.csv',kind:'encoding',expected:'not valid UTF-8'}]
  for(const sample of cases){
   p.goto(base)
   p.evaluate(sample=>{const transfer=new DataTransfer();let data
    if(sample.kind==='size')data='productId,productName\n'+('x'.repeat(2*1024*1024))
    else if(sample.kind==='rows')data='productId,productName\n'+Array.from({length:5001},(_,i)=>'UI_LIMIT_'+i+',Limit row').join('\n')
    else data=new Uint8Array([112,114,111,100,117,99,116,73,100,44,112,114,111,100,117,99,116,78,97,109,101,10,88,44,0xC3,0x28,10])
    transfer.items.add(new File([data],sample.name,{type:'text/csv'}));const input=document.querySelector('#CatalogImportUpload input[type=file]');input.files=transfer.files;input.dispatchEvent(new Event('change',{bubbles:true}));return true},sample)
   p.getByRole('button',{name:'Stage import',exact:true}).click()
   p.waitFor(text=>document.body.innerText.includes(text),{arg:sample.expected})
   assert.equal(p.locator('#CatalogImportUpload').count(),1)
   log.info(JSON.stringify({filename:sample.name,namedRefusal:sample.expected}))
  }
  p.goto(base)
  p.fill('#CatalogImportUpload textarea[name=sourceText]','productId,productName\nUI_UTF8_'+stamp+',Café 日本語\n')
  p.getByRole('button',{name:'Stage import',exact:true}).click()
  p.waitFor(()=>!!document.querySelector('#ValidateCatalogImport'))
  assert.equal(p.text().includes('Café 日本語'),true)
  p.screenshot('import-utf8-valid-after-refusals')
  log.info(JSON.stringify({validUtf8Staged:true,operationKey:p.evaluate(()=>new URL(location.href).searchParams.get('operationKey'))}))
 }
})
feature('prepare a single disposable missing-name record for actual terminal fix and rerun',{
 expect(){
  const productId='UI_TUI_CHECK_FOLLOW'
  const existing=grid('mantle.product.Product',{productId})
  if(!existing.length){const made=svc('create#mantle.product.Product',{productId,ownerPartyId:org,productTypeEnumId:'PtAsset',amountUomId:'OTH_ea',statusId:'PrdActive'})}
  const result=svc('mantle.product.CatalogCheckServices.validate#Catalog',{productIds:[productId],checkIds:['requiredFields'],organizationPartyId:org})
  assert.equal(result.issueRows.some(r=>r.evidence?.includes('productName')),true,JSON.stringify(result))
  log.info(JSON.stringify({productId,terminalRoute:'Products/CatalogChecks/Index?productIds='+productId+'&checkIds=requiredFields&runChecks=true&organizationPartyId='+org,issueRows:result.issueRows,fixProductName:'Terminal corrected catalog name'}))
 }
})
feature('Standard stock and finance read modes retain quantities and separate posting authority',{
 expect(){
  const reader=session({user:'catalog.reader'});reader.get('/apps/Products/Home')
  const rows=[]
  for(const tab of ['Summary','Projection','Policy']){
   const r=reader.get('/apps/Products/Products/Product360/Stock/'+tab,{params:{productId:'BOSS_PRD_OWN',facilityId:'BOSS_PRD_WH'}})
   assert.equal(r.status,200,r.text);r.save('Standard-stock-'+tab+'.html')
   assert.equal(r.text.includes('Services catalog sample'),true)
   assert.equal(r.text.includes('BOSS_PRD_FOREIGN_STOCK'),false)
   rows.push({tab,status:r.status,outputBytes:r.text.length})
  }
  const params={productId:'BOSS_PRD_PACK',productStandardCostId:'100051'}
  for(const [user,preview]of[['catalog.cost.read',false],['catalog.cost.gl',true]]){
   const actor=session({user});actor.get('/apps/Products/Home')
   const r=actor.get('/apps/Products/InventoryValuation',{params});r.save('Standard-valuation-'+user+'.html')
   assert.equal(preview?r.status===200:r.status>=400,true,r.text)
   assert.equal(r.text.includes('Preview revaluation'),preview)
   rows.push({user,status:r.status,previewAvailable:preview})
  }
  const events=grid('mantle.product.asset.AssetBookEvent',{productId:'BOSS_PRD_PACK'},['assetBookEventId','acctgTransId'])
  assert.equal(events.length,1)
  log.info(JSON.stringify({modes:rows,bookEventCount:events.length,noPostInvoked:true}))
 }
})
feature('rollup reconciles grams kilograms and a dated foreign currency and names incompatible or missing bases',{
 expect(){
  const productId='UI_COST_UNIT_'+stamp
  const made=svc('create#mantle.product.Product',{productId,productName:'Review gram cost '+stamp,ownerPartyId:org,productTypeEnumId:'PtAsset',amountUomId:'WT_g',statusId:'PrdActive'})
  const estimate=session({user:'catalog.cost.estimate'}),approve=session({user:'catalog.cost.approve'})
  estimate.get('/apps/Products/Prices/StandardCosts');approve.get('/apps/Products/Prices/StandardCosts')
  const stored=estimate.post('/apps/Products/Prices/StandardCosts/Index/store',{form:{productId,organizationPartyId:org,quantity:1,quantityUomId:'WT_kg',priceUomId:'USD',changeReason:'Disposable kilogram standard'},accept:'json'})
  assert.equal(stored.status,200,stored.text)
  const id=stored.json().screenParameters.productStandardCostId
  let current=svc('mantle.product.CostServices.get#ProductStandardCost',{productStandardCostId:id})
  const component=estimate.post('/apps/Products/Prices/StandardCosts/Index/component',{form:{productStandardCostId:id,productId,organizationPartyId:org,expectedRevision:current.estimateRevision,componentTypeEnumId:'PccMaterial',quantity:1,quantityUomId:'WT_kg',rateAmount:4,priceUomId:'USD',changeReason:'Four USD per kilogram'},accept:'json'})
  assert.equal(component.status,200,component.text)
  current=svc('mantle.product.CostServices.get#ProductStandardCost',{productStandardCostId:id})
  const approved=approve.post('/apps/Products/Prices/StandardCosts/Index/approve',{form:{productStandardCostId:id,productId,organizationPartyId:org,expectedRevision:current.estimateRevision,changeReason:'Separate approval of mass basis'},accept:'json'})
  assert.equal(approved.status,200,approved.text)
  const target=['EUR','AUD','JPY','CHF'].find(to=>!grid('moqui.basic.UomConversion',{uomId:'USD',toUomId:to},['uomConversionId']).length&&!grid('moqui.basic.UomConversion',{uomId:to,toUomId:'USD'},['uomConversionId']).length)
  assert.equal(!!target,true,'A fixture currency without an existing conversion is available')
  const fxId='UI_COST_FX_'+stamp,date='2069-01-02T00:00:00Z'
  const fx=svc('create#moqui.basic.UomConversion',{uomConversionId:fxId,uomId:'USD',toUomId:target,conversionFactor:'0.8',fromDate:'2069-01-01T00:00:00Z'})
  const p=pageFor('catalog.cost.estimate'),receipts=[]
  p.allowProblems(/response: 500.*\/Prices\/CostRollup\/Index\/preview/)
  p.allowProblems(/notification: warning Error: Incompatible units LEN_m and WT_g/)
  p.allowProblems(/notification: warning Error: Missing currency conversion from USD to/)
  function preview(quantity,unit,currency,refusal){
   const values={productId,organizationPartyId:org,quantity,quantityUomId:unit,priceUomId:currency,asOfDate:date,methodMode:'purchased',materialBasis:'standard'}
   p.goto('/qapps/Products/Prices/CostRollup?'+Object.entries(values).map(([k,v])=>encodeURIComponent(k)+'='+encodeURIComponent(v)).join('&'))
   p.getByRole('button',{name:'Preview estimate',exact:true}).click()
   if(refusal){p.waitFor(text=>document.body.innerText.includes(text),{arg:refusal});receipts.push({quantity,unit,currency,namedRefusal:refusal});return {complete:false}}
   p.waitFor(()=>!!new URL(location.href).searchParams.get('calculationId'))
   const calculationId=p.evaluate(()=>new URL(location.href).searchParams.get('calculationId'))
   const result=svc('mantle.product.CostServices.get#ProductCostRollup',{calculationId})
   receipts.push({quantity,unit,currency,calculationId,total:result.standardCost.totalCost,complete:result.complete,findings:result.findings})
   log.info(JSON.stringify({receipt:receipts[receipts.length-1]}))
   return result
  }
  try{
   const grams=preview(500,'WT_g','USD');assert.equal(grams.complete,true);assert.equal(Number(grams.standardCost.totalCost),2)
   const kg=preview('0.5','WT_kg','USD');assert.equal(kg.complete,true);assert.equal(Number(kg.standardCost.totalCost),2)
   const currency=preview('0.5','WT_kg',target);assert.equal(currency.complete,true);assert.equal(Number(currency.standardCost.totalCost),1.6)
   p.screenshot('rollup-mass-currency-positive')
   const incompatible=preview(1,'LEN_m','USD','Incompatible units LEN_m and WT_g');assert.equal(incompatible.complete,false)
  }finally{const removed=svc('delete#moqui.basic.UomConversion',{uomConversionId:fxId})}
  const missing=preview('0.5','WT_kg',target,'Missing currency conversion');assert.equal(missing.complete,false)
  assert.equal(grid('mantle.product.asset.AssetBookEvent',{productId}).length,0)
  assert.equal(grid('mantle.ledger.transaction.AcctgTransEntry',{productId}).length,0)
  p.screenshot('rollup-missing-currency-basis')
  log.info(JSON.stringify({productId,approvedStandardId:id,fxId,fxRestoredByDeletion:true,receipts,noCostDraftSaved:true,noStockOrLedgerRows:true}))
 }
})
feature('routing equipment and skill requirements persist and negative resource inputs retain the draft',{
 expect(){
  const retail='ORG_ZIZI_RETAIL',equipmentId='UI_METHOD_EQ_'+stamp,skillId='UI_METHOD_SK_'+stamp
  const equipment=svc('create#mantle.product.Product',{productId:equipmentId,productName:'Review routing equipment',ownerPartyId:retail,productTypeEnumId:'PtAsset',assetTypeEnumId:'AstTpEquipment',amountUomId:'OTH_ea'})
  const skill=svc('create#moqui.basic.Enumeration',{enumId:skillId,enumTypeId:'SkillType',description:'Review assembly skill '+stamp})
  const routing=svc('mantle.work.RoutingServices.store#Routing',{organizationPartyId:retail,workEffortName:'Resource types '+stamp,changeReason:'Disposable resource branch review'}).routing
  const op=svc('mantle.work.RoutingServices.store#RoutingOperation',{workEffortId:routing.workEffortId,workEffortName:'Minute standards operation',estimatedSetupTime:30,estimatedWorkTime:12,methodMachineSetupTime:15,methodMachineRunTime:6,timeUomId:'TF_min',methodBatchQuantity:2,methodQuantityUomId:'OTH_ea',methodWorkCenterId:'PRD_UI_MFG_FAC',changeReason:'Minute operation basis'})
  const opId=op.operationWorkEffortId,url='/qapps/Products/Products/Product360/BOM/RoutingDetail?productId=PRD_UI_MFG_FIN&workEffortId='+routing.workEffortId,p=pageFor('catalog.method')
  p.allowProblems(/\/RoutingDetail\/saveResource/)
  p.allowProblems(/notification: warning Error: Resource quantities and durations cannot be negative/)
  p.goto(url)
  p.getByRole('button',{name:'Add requirement',exact:true}).click()
  p.fill('#RoutingResource input[name=operationWorkEffortId]',opId)
  p.fill('#RoutingResource input[name=assetProductId]',equipmentId)
  p.fill('#RoutingResource input[name=estimatedQuantity]','-1')
  p.fill('#RoutingResource input[name=estimatedDuration]','30')
  p.fill('#RoutingResource input[name=changeReason]','Invalid equipment quantity retained')
  p.getByRole('button',{name:'Save resource draft',exact:true}).click()
  p.waitFor(()=>document.body.innerText.includes('Resource quantities and durations cannot be negative'))
  assert.equal(p.locator('#RoutingResource input[name=assetProductId]').value(),equipmentId)
  assert.equal(grid('mantle.work.effort.WorkEffortAssetNeeded',{workEffortId:opId}).length,0)
  p.fill('#RoutingResource input[name=estimatedQuantity]','2')
  p.getByRole('button',{name:'Save resource draft',exact:true}).click()
  p.waitFor(()=>!document.querySelector('[role=dialog]'))
  p.goto(url)
  p.getByRole('button',{name:'Add requirement',exact:true}).click()
  p.fill('#RoutingResource input[name=operationWorkEffortId]',opId)
  p.getByLabel('Skill',{exact:true}).click()
  p.getByRole('option',{name:'Review assembly skill '+stamp,exact:true}).evaluate(el=>{el.click();return true})
  p.fill('#RoutingResource input[name=estimatedNumPeople]','1')
  p.fill('#RoutingResource input[name=estimatedDuration]','12')
  p.fill('#RoutingResource input[name=changeReason]','Skilled person requirement')
  p.getByRole('button',{name:'Save resource draft',exact:true}).click()
  p.waitFor(()=>!document.querySelector('[role=dialog]'))
  const detail=svc('mantle.work.RoutingServices.get#RoutingDetail',{workEffortId:routing.workEffortId})
  const saved=detail.operationRows.find(row=>row.workEffortId===opId)
  assert.equal(saved.timeUomId,'TF_min')
  assert.equal(saved.resources.some(r=>r.kind==='Equipment'&&r.assetProductId===equipmentId&&Number(r.estimatedQuantity)===2),true)
  assert.equal(saved.resources.some(r=>r.kind==='Skill'&&r.skillTypeEnumId===skillId&&Number(r.estimatedNumPeople)===1),true)
  const reader=pageFor('catalog.method.read');reader.goto(url)
  assert.equal(reader.getByRole('button',{name:'Add requirement',exact:true}).count(),0)
  p.screenshot('routing-resource-types-saved')
  log.info(JSON.stringify({routingId:routing.workEffortId,operationId:opId,timeUnit:saved.timeUomId,resources:saved.resources,negativeRetained:true,readerCannotEdit:true,resourceIdentityShown:p.text().includes(equipmentId)&&p.text().includes(skillId)}))
 }
})
feature('saved routing resources read back on draft and released operations without reader durations',{
 expect(){
  const routingId='100044',url='/qapps/Products/Products/Product360/BOM/RoutingDetail?productId=PRD_UI_MFG_FIN&workEffortId='+routingId
  const p=pageFor('catalog.method'),reader=pageFor('catalog.method.read')
  let detail=svc('mantle.work.RoutingServices.get#RoutingDetail',{workEffortId:routingId})
  const source=detail.operationRows[0]||detail.releasedOperationRows[0]
  const equipmentId=source.resources.find(r=>r.kind==='Equipment').assetProductId,skillId=source.resources.find(r=>r.kind==='Skill').skillTypeEnumId
  p.goto(url);p.waitFor(id=>document.querySelector('.q-page')?.innerText.includes(id),{arg:equipmentId})
  assert.equal(p.text().includes(skillId),true)
  assert.equal(p.text().includes('Resource durations'),true)
  p.screenshot(detail.operationRows.length?'routing-draft-resource-readback':'routing-current-resource-readback')
  if(detail.operationRows.length){
   const approver=pageFor('catalog.method.approve');approver.goto(url)
   approver.getByRole('button',{name:'Approve routing',exact:true}).click()
   approver.fill('#RoutingRelease input[name=changeReason]','Independent resource readback approval')
   approver.locator('#RoutingRelease').getByRole('button',{name:'Release routing',exact:true}).click()
   approver.waitFor(()=>!document.querySelector('[role=dialog]'))
   detail=svc('mantle.work.RoutingServices.get#RoutingDetail',{workEffortId:routingId})
  }
  assert.equal(detail.releasedOperationRows[0].resources.length,2)
  p.goto(url);p.waitFor(id=>document.querySelector('.q-page')?.innerText.includes(id),{arg:equipmentId})
  reader.goto(url);reader.waitFor(id=>document.querySelector('.q-page')?.innerText.includes(id),{arg:equipmentId})
  assert.equal(reader.text().includes(skillId),true)
  assert.equal(reader.text().includes('Resource durations'),false)
  p.screenshot('routing-released-resource-readback');reader.screenshot('routing-reader-resource-identities')
  log.info(JSON.stringify({routingId,equipmentId,skillId,releasedResourceCount:detail.releasedOperationRows[0].resources.length,editorHasDurations:true,readerHasDurations:false}))
 }
})
feature('stock policy cancel invalid minimum and lost facility scope preserve the saved rule',{
 expect(){
  const productId='UI_STOCK_REC_'+stamp,facilityId='UI_STOCK_FAC_'+stamp
  const product=svc('create#mantle.product.Product',{productId,productName:'Stock recovery '+stamp,ownerPartyId:org,productTypeEnumId:'PtAsset',assetTypeEnumId:'AstTpInventory',amountUomId:'OTH_ea',statusId:'PrdActive'})
  const facility=svc('create#mantle.facility.Facility',{facilityId,facilityName:'Review policy facility',ownerPartyId:org,facilityTypeEnumId:'FcTpWarehouse'})
  const p=pageFor('catalog.stock.plan'),url='/qapps/Products/Products/Product360/Stock/Policy?productId='+productId+'&facilityId='+facilityId
  p.allowProblems(/\/Stock\/Policy\/stockPolicy/)
  p.allowProblems(/notification: warning Error: minimumStock cannot be negative|notification: warning Error: Facility is not available/)
  p.goto(url)
  p.fill('#FacilityStockPolicy input[name=minimumStock]','9')
  p.fill('#FacilityStockPolicy input[name=changeReason]','Abandoned stock edit')
  p.goto('/qapps/Products/Products/Product360/Stock/Summary?productId='+productId+'&facilityId='+facilityId)
  assert.equal(grid('mantle.facility.ProductFacility',{productId,facilityId}).length,0)
  p.goto(url)
  p.fill('#FacilityStockPolicy input[name=minimumStock]','-1')
  p.fill('#FacilityStockPolicy input[name=changeReason]','Invalid stock minimum')
  p.getByRole('button',{name:'Save stock policy',exact:true}).click()
  p.waitFor(()=>document.body.innerText.includes('minimumStock cannot be negative'))
  assert.equal(p.locator('#FacilityStockPolicy input[name=minimumStock]').value(),'-1')
  assert.equal(grid('mantle.facility.ProductFacility',{productId,facilityId}).length,0)
  p.fill('#FacilityStockPolicy input[name=minimumStock]','2')
  p.fill('#FacilityStockPolicy input[name=maximumStock]','5')
  p.fill('#FacilityStockPolicy input[name=reorderQuantity]','3')
  p.fill('#FacilityStockPolicy input[name=changeReason]','Valid stock rule after correction')
  p.getByRole('button',{name:'Save stock policy',exact:true}).click()
  p.waitFor(()=>Array.from(document.querySelectorAll('.q-notification')).some(n=>n.innerText.includes('Submit successful')))
  p.goto(url)
  const changed=svc('update#mantle.facility.Facility',{facilityId,ownerPartyId:'ORG_ZIZI_RETAIL'})
  try{
   p.fill('#FacilityStockPolicy input[name=minimumStock]','4')
   p.fill('#FacilityStockPolicy input[name=changeReason]','Must refuse lost facility')
   p.getByRole('button',{name:'Save stock policy',exact:true}).click()
   p.waitFor(()=>document.body.innerText.includes('Facility is not available'))
   const saved=grid('mantle.facility.ProductFacility',{productId,facilityId},['productId','facilityId','minimumStock','maximumStock','reorderQuantity'])[0]
   assert.equal(Number(saved.minimumStock),2)
   log.info(JSON.stringify({productId,facilityId,cancelledNoWrite:true,invalidMinimumRetained:true,lostFacilityRefused:true,savedRule:saved}))
  }finally{const restored=svc('update#mantle.facility.Facility',{facilityId,ownerPartyId:org})}
  p.goto(url);p.waitFor(()=>!!document.querySelector('#FacilityStockPolicy'))
  p.screenshot('stock-policy-scope-restored')
 }
})
feature('Manufacturing shares resource identities while its read role omits durations',{
 expect(){
  const url='/qapps/Manufacturing/Routings/RoutingDetail?workEffortId=100044',evidence=[]
  for(const [user,durations]of[['manufacturing.method',true],['manufacturing.read',false]]){
   const p=pageFor(user);p.goto(url)
   p.waitFor(()=>document.querySelector('.q-page')?.innerText.includes('Review routing equipment'))
   assert.equal(p.text().includes('Review assembly skill'),true)
   assert.equal(p.text().includes('Resource durations'),durations)
   p.screenshot('Manufacturing-resource-readback-'+user)
   evidence.push({user,durations,resourceNamesVisible:true})
  }
  log.info(JSON.stringify({routingId:'100044',secondConsumer:'Manufacturing/Routings/RoutingDetail',evidence}))
 }
})
feature('minute routing standards value Labor Machine and Overhead on the stated costing lot',{
 expect(){
  const productId='UI_MINUTE_FIN_'+stamp,retail='ORG_ZIZI_RETAIL'
  const product=svc('create#mantle.product.Product',{productId,productName:'Minute-rate rollup '+stamp,ownerPartyId:retail,productTypeEnumId:'PtAsset',amountUomId:'OTH_ea',statusId:'PrdActive'})
  const bom=svc('mantle.product.BomServices.store#Bom',{productId,organizationPartyId:retail,methodCode:'MAIN',baseQuantity:4,quantityUomId:'OTH_ea',routingWorkEffortId:'100044',changeReason:'Four-unit costing lot for minute standards'})
  const id=bom.productBom.productBomId
  const item=svc('mantle.product.BomServices.store#BomItem',{productBomId:id,productId:'PRD_UI_MFG_RM',quantity:4,quantityUomId:'OTH_ea',changeReason:'Four raw units in one lot'})
  const released=svc('mantle.product.BomServices.release#BomDraft',{productBomId:id,expectedRevision:item.expectedRevision,changeReason:'Release disposable minute-standard method'})
  const p=pageFor('review.retail.estimate',{password})
  p.goto('/qapps/Products/Prices/CostRollup?productId='+productId+'&organizationPartyId='+retail+'&quantity=4&quantityUomId=OTH_ea&priceUomId=USD&materialBasis=standard&overheadBasis=work-center')
  p.getByRole('button',{name:'Preview estimate',exact:true}).click()
  p.waitFor(()=>document.querySelector('.q-page')?.innerText.includes('Complete estimate'))
  const calculationId=p.evaluate(()=>new URL(location.href).searchParams.get('calculationId')),calculated=svc('mantle.product.CostServices.get#ProductCostRollup',{calculationId})
  const amounts=Object.fromEntries(['PccMaterial','PccLabor','PccMachine','PccOverhead'].map(type=>[type,calculated.componentRows.filter(row=>row.componentTypeEnumId===type).reduce((total,row)=>total+Number(row.amount),0)]))
  assert.deepEqual(amounts,{PccMaterial:16,PccLabor:18,PccMachine:4.5,PccOverhead:2.25})
  assert.equal(Number(calculated.standardCost.totalCost),40.75)
  assert.equal(grid('mantle.product.asset.AssetBookEvent',{productId}).length,0)
  assert.equal(grid('mantle.ledger.transaction.AcctgTransEntry',{productId}).length,0)
  p.screenshot('minute-rate-components-lot')
  log.info(JSON.stringify({productId,productBomId:id,routingId:'100044',calculationId,quantity:4,setupHours:0.5,runHours:0.4,machineHours:0.45,efficiency:100,amounts,total:40.75,currency:'USD',previewOnly:true,noStockOrLedgerRows:true}))
 }
})
feature('phone routing resource readback stays within the narrow viewport',{
 expect(){
  const p=pageFor('catalog.method',{viewport:{width:390,height:844}})
  p.goto('/qapps/Products/Products/Product360/BOM/RoutingDetail?productId=PRD_UI_MFG_FIN&workEffortId=100044')
  p.waitFor(()=>document.querySelector('.q-page')?.innerText.includes('Review routing equipment'))
  assert.equal(p.text().includes('Review assembly skill'),true)
  const dimensions=p.evaluate(()=>({viewport:innerWidth,client:document.documentElement.clientWidth,scroll:document.documentElement.scrollWidth,page:document.querySelector('.q-page').getBoundingClientRect().width,pageScroll:document.querySelector('.q-page').scrollWidth}))
  assert.equal(p.evaluate(()=>{const resource=Array.from(document.querySelectorAll('.q-page *')).find(el=>!el.children.length&&el.textContent.includes('Equipment: Review routing equipment'));resource?.scrollIntoView({block:'center'});return!!resource}),true)
  p.screenshot('routing-resources-phone-two-columns')
  assert.equal(dimensions.scroll<=dimensions.viewport,true,JSON.stringify(dimensions))
  assert.equal(dimensions.pageScroll<=dimensions.page+1,true,JSON.stringify(dimensions))
  log.info(JSON.stringify({twoMobileColumnsAuthored:true,routingId:'100044',dimensions,equipmentAndSkillVisible:true}))
 }
})
