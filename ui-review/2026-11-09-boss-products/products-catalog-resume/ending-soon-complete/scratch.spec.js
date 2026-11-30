function data(actor,path,params={}){const response=actor.get(path,{accept:'json',params});assert.equal(response.status,200,response.text.slice(0,300));return response.json()}
function cardValue(page){return page.evaluate(()=>Number(document.querySelector('a[href*="list=discontinuingSoon"] .m-number-card-value').textContent.replaceAll(',','')))}
feature('a future sales-discontinuation date adds one Home item and the card opens that product; restoring removes it',{
    expect(){
        const productId='BOSS_PRD_OWN',actor=session({user:'catalog.edit'}),page=browser.newPage({user:'catalog.edit',viewport:{width:1280,height:1080},timeout:6}),url='/qapps/Products/Products/Product360?productId='+productId,summaryPath='/apps/Products/Products/Product360/Summary/actions',homePath='/apps/Products/Home/actions'
        page.allowProblems(/userPhoto\?userId=/)
        const before=data(actor,homePath),baseline=Number(before.summary.discontinuingSoon),originalProduct=data(actor,summaryPath,{productId}).product
        assert.equal(originalProduct.statusId,'PrdActive')
        assert.equal(originalProduct.salesDiscontinuationDate==null,true,'current fixture has no scheduled sales end')
        page.goto('/qapps/Products/Home')
        assert.equal(cardValue(page),baseline)
        page.goto(url)
        const originalInput=page.locator('#Product input[name=salesDiscontinuationDate]').value(),future=Math.floor((Date.now()+15*86400000)/60000)*60000
        const futureInput=page.evaluate(({future,zone})=>new Intl.DateTimeFormat('sv-SE',{timeZone:zone,year:'numeric',month:'2-digit',day:'2-digit',hour:'2-digit',minute:'2-digit',hour12:false}).format(new Date(future)),{future,zone:before.catalogTimeZone||'UTC'})
        let changed=false
        try{
            page.locator('#Product input[name=salesDiscontinuationDate]').fill(futureInput)
            page.locator('#Product').getByRole('button',{name:'Save',exact:true}).click()
            changed=true
            page.goto(url)
            const scheduled=data(actor,summaryPath,{productId}).product
            log.warn('Scheduled raw '+JSON.stringify(scheduled.salesDiscontinuationDate)+' requested '+futureInput+' zone '+before.catalogTimeZone+' futureepoch '+future+' reloadedinput '+page.locator('#Product input[name=salesDiscontinuationDate]').value())
            assert.equal(Math.abs(Number(scheduled.salesDiscontinuationDate)-future)<1000,true,'native minute-resolution future date persisted')
            assert.equal(page.locator('#Product input[name=salesDiscontinuationDate]').value(),futureInput)
            assert.equal(scheduled.statusId,'PrdActive')
            page.screenshot('Future-sales-discontinuation-summary')
            page.goto('/qapps/Products/Home')
            assert.equal(cardValue(page),baseline+1)
            assert.equal(Number(data(actor,homePath).summary.discontinuingSoon),baseline+1)
            page.screenshot('Ending-soon-positive-count')
            page.locator('a[href*="list=discontinuingSoon"]').click()
            page.waitFor(()=>new URL(location.href).searchParams.get('list')==='discontinuingSoon')
            page.waitFor(productId=>Array.from(document.querySelectorAll('.tr')).some(r=>r.innerText.includes(productId)),{arg:productId})
            assert.equal(page.locator('a[href*="productId='+productId+'"]').count()>0,true)
            page.screenshot('Ending-soon-filtered-product')
            log.warn('Actual Summary '+productId+' salesDiscontinuationDate '+futureInput+' ('+(before.catalogTimeZone||'UTC')+'), epoch'+scheduled.salesDiscontinuationDate+'; Home Ending soon '+baseline+'→'+(baseline+1)+'; native card opened list=discontinuingSoon containing correctid')
        }finally{
            if(changed){
                page.goto(url)
                page.locator('#Product input[name=salesDiscontinuationDate]').fill(originalInput)
                page.locator('#Product').getByRole('button',{name:'Save',exact:true}).click()
                page.goto(url)
                assert.equal(data(actor,summaryPath,{productId}).product.salesDiscontinuationDate==null,true,'original nullable date restored')
                page.goto('/qapps/Products/Home')
                assert.equal(cardValue(page),baseline)
                assert.equal(Number(data(actor,homePath).summary.discontinuingSoon),baseline)
                page.locator('a[href*="list=discontinuingSoon"]').click()
                assert.equal(page.locator('a[href*="productId='+productId+'"]').count(),0)
                page.screenshot('Ending-soon-restored-baseline')
                log.warn('Restored '+productId+' salesDiscontinuationDate=null through Summary; reload Homecount '+baseline+' and endingsoonlist excludes product; no lifecycle/price/stock changes')
            }
        }
    }
})
