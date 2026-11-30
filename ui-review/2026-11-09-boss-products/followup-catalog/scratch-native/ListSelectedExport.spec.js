feature('inspect actual export scope after selecting one visible Product row',{
    expect(){
        const actor=session({user:'catalog.edit'}),page=browser.newPage({user:'catalog.edit',viewport:{width:1280,height:1080},timeout:6});page.allowProblems(/userPhoto\?userId=/)
        page.goto('/qapps/Products/Products?text=FOLLOWUP_CAT_&pageSize=2')
        const total=actor.get('/apps/Products/Products/List/actions/ProductList',{accept:'json',params:{text:'FOLLOWUP_CAT_',pageSize:2}}).json().productListCount
        const ids=page.evaluate(()=>Array.from(document.querySelectorAll('.tr a[href*="productId="]')).map(a=>new URL(a.href).searchParams.get('productId')))
        assert.equal(ids.length,2)
        page.evaluate(()=>{document.querySelectorAll('[data-select-review]').forEach(n=>n.removeAttribute('data-select-review'));Array.from(document.querySelectorAll('.tr')).find(r=>r.querySelector('a[href*="productId="]')).querySelector('[role=checkbox]').setAttribute('data-select-review','Y');return true})
        page.locator('[data-select-review]').click()
        assert.equal(page.locator('[data-select-review]').attribute('aria-checked'),'true')
        page.getByRole('button',{name:'Expand "Export"',exact:true}).click()
        page.screenshot('One-product-selected-export-menu')
        const links=page.evaluate(()=>Array.from(document.querySelectorAll('.q-menu a')).map(a=>({text:a.innerText.trim(),href:a.getAttribute('href')})))
        for(const [label,name] of [['CSV','Selected-product.csv'],['XLS','Selected-product.xlsx']]){
            const link=links.find(a=>a.text===label);assert.equal(!!link,true)
            const response=actor.get(link.href);assert.equal(response.status,200,response.text.slice(0,200));response.save(name)
            if(label==='CSV'){
                const lines=response.text.trim().split(/\r?\n/)
                assert.equal(lines.length,total+1,'filtered export includes every matching page')
                log.warn('Selected '+ids[0]+' unselectedVisible '+ids[1]+' actualExportURL '+link.href+' actualCSVRows '+(lines.length-1)+' includesUnselected '+response.text.includes(ids[1]))
                log.warn('Actual export menu '+JSON.stringify(links))
            }
        }
        assert.equal(links.some(a=>/selected/i.test(a.text)),false,'observed menu offers general CSV/XLS only')
    }
})
