function action(page,label){
    page.evaluate(label=>{document.querySelectorAll("[data-review-action]").forEach(one=>one.removeAttribute("data-review-action"));const nodes=Array.from(document.querySelectorAll("button,a,.q-item")).filter(node=>node.innerText.includes(label)&&node.getBoundingClientRect().width);nodes[nodes.length-1].setAttribute("data-review-action","Y");return true},label)
    page.locator("[data-review-action]").click()
}
feature("an unused feature can be created and deleted through its record menu", {
    expect(){
        const page=browser.newPage({user:"catalog.edit",viewport:{width:1280,height:900},timeout:6}),id="REVIEW_DELETE_FEAT_"+Date.now(),name="Review unused feature "+id
        page.allowProblems(/userPhoto\?userId=/)
        page.goto("/qapps/Products/Features/NewFeature")
        page.fill("input[name=productFeatureId]",id)
        page.fill("input[name=description]",name)
        page.locator("#NewFeature").getByRole("button",{name:"Create",exact:true}).click()
        page.waitForURL(/FeatureDetail/)
        assert.ok(page.text().includes(name))
        action(page,"More");action(page,"Delete unused feature")
        page.locator(".q-dialog-plugin").getByRole("button",{name:"Confirm",exact:true}).click()
        page.waitForURL(/List/)
        const s=session({user:"catalog.edit"}),gone=s.get("/apps/Products/Features/FeatureDetail",{params:{productFeatureId:id}})
        assert.ok(!gone.text.includes(name))
        log.warn("Unused feature deleted: "+id)
    }
})
