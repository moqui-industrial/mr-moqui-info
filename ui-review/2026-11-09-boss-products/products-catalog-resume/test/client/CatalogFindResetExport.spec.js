function toolbar(page,label){
    page.evaluate(label=>{document.querySelectorAll("[data-review-toolbar]").forEach(one=>one.removeAttribute("data-review-toolbar"));const button=Array.from(document.querySelectorAll("button")).find(button=>button.innerText.includes(label)&&button.getBoundingClientRect().width);button.setAttribute("data-review-toolbar","Y");return true},label)
    page.locator("[data-review-toolbar]").click()
}
feature("find controls recover from no matches and filtered exports contain the same permitted product", {
    expect(){
        const page=browser.newPage({user:"catalog.edit",viewport:{width:1280,height:900},timeout:6})
        page.allowProblems(/userPhoto\?userId=/)
        const path="/qapps/Products/Products/List"
        page.goto(path+"?formListFindId=_clear")
        toolbar(page,"Find Options")
        page.getByRole("dialog").getByLabel("ID or name",{exact:true}).fill("REVIEW-NO-SUCH-PRODUCT-1794279700000")
        page.getByRole("dialog").getByLabel("ID or name",{exact:true}).press("Tab")
        log.warn(JSON.stringify(page.evaluate(()=>{const input=document.querySelector('.m-find-options input[name=text]');return{value:input?.value,field:input?.getAttribute('name'),textData:input?.closest('form')?new FormData(input.closest('form')).get('text'):null}})))
        page.getByRole("dialog").getByRole("button",{name:"Find",exact:true}).click()
        page.waitFor(()=>!document.querySelector("[role=dialog]"))
        assert.ok(page.text().includes("No results found"))
        page.getByRole("button",{name:"Reset filters to default",exact:true}).click()
        page.waitFor(()=>document.body.innerText.includes("BOSS_PRD_OWN"))
        toolbar(page,"Find Options")
        page.getByRole("dialog").getByLabel("ID or name",{exact:true}).fill("BOSS_PRD_OWN")
        page.getByRole("dialog").getByRole("button",{name:"Find",exact:true}).click()
        page.waitFor(()=>!document.querySelector("[role=dialog]"))
        assert.ok(page.text().includes("BOSS_PRD_OWN")&&!page.text().includes("BOSS_PRD_DRAFT"))
        toolbar(page,"Export")
        const links=page.evaluate(()=>Array.from(document.querySelectorAll("a[href]")).filter(link=>["CSV","XLS"].includes(link.innerText.trim())).map(link=>({label:link.innerText.trim(),href:link.href})))
        assert.equal(links.length,2)
        const s=session({user:"catalog.edit"})
        for(const link of links){
            const output=s.get(link.href,{follow:true})
            assert.equal(output.status,200)
            if(link.label==="CSV"){
                assert.ok(output.text.includes("BOSS_PRD_OWN"))
                assert.ok(!output.text.includes("BOSS_PRD_OTHER")&&!output.text.includes("BOSS_PRD_DRAFT"))
                assert.ok(output.text.includes("Product ID")&&output.text.includes("Name"))
                output.save("Products-filtered.csv")
            }else{
                assert.ok(/^(PK|504b0304)/.test(output.magic))
                output.save("Products-filtered.xlsx")
            }
        }
    }
})
