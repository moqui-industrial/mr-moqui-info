function visibleAction(page,label){
    page.evaluate(label=>{document.querySelectorAll("[data-review-action]").forEach(one=>one.removeAttribute("data-review-action"));const nodes=Array.from(document.querySelectorAll("button,a,.q-item")).filter(node=>node.innerText.includes(label)&&node.getBoundingClientRect().width);nodes[nodes.length-1].setAttribute("data-review-action","Y");return true},label)
    page.locator("[data-review-action]").click()
}
feature("canceling deletion keeps the unused clone and confirming removes it", {
    expect(){
        const page=browser.newPage({user:"catalog.edit",viewport:{width:1280,height:900},timeout:6}),id="UI_REVIEW_CLONE_1794279017484",name="Review disposable clone "+id
        page.allowProblems(/userPhoto\?userId=/)
        const url="/qapps/Products/Products/Product360?productId="+id
        page.goto(url)
        assert.ok(page.text().includes(name))
        visibleAction(page,"More")
        visibleAction(page,"Delete unused draft")
        page.locator(".q-dialog-plugin").getByRole("button",{name:"Cancel",exact:true}).click()
        page.goto(url)
        assert.ok(page.text().includes(name))
        visibleAction(page,"More")
        visibleAction(page,"Delete unused draft")
        page.locator(".q-dialog-plugin").getByRole("button",{name:"Confirm",exact:true}).click()
        page.waitForURL(/List/)
        const s=session({user:"catalog.edit"}),gone=s.get("/apps/Products/Products/Product360",{params:{productId:id}})
        assert.ok(!gone.text.includes(name))
        log.warn("Clone deletion canceled, then confirmed and persisted: "+id)
    }
})
