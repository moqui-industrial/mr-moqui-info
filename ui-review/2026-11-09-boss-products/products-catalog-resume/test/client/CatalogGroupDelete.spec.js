function action(page,label){
    page.evaluate(label=>{document.querySelectorAll("[data-review-action]").forEach(one=>one.removeAttribute("data-review-action"));const nodes=Array.from(document.querySelectorAll("button,a,.q-item")).filter(node=>node.innerText.includes(label)&&node.getBoundingClientRect().width);nodes[nodes.length-1].setAttribute("data-review-action","Y");return true},label)
    page.locator("[data-review-action]").click()
}
feature("an unused group can be created and deleted through its record menu", {
    expect(){
        const page=browser.newPage({user:"catalog.edit",viewport:{width:1280,height:900},timeout:6}),id="REVIEW_DELETE_GROUP_"+Date.now(),name="Review unused group "+id
        page.allowProblems(/userPhoto\?userId=/)
        page.goto("/qapps/Products/Features/FeatureGroups/NewGroup")
        page.fill("input[name=productFeatureGroupId]",id)
        page.fill("input[name=description]",name)
        page.locator("#NewFeatureGroup").getByRole("button",{name:"Create",exact:true}).click()
        page.waitForURL(/FeatureGroupDetail/)
        assert.ok(page.text().includes(name))
        action(page,"More");action(page,"Delete unused group")
        page.locator(".q-dialog-plugin").getByRole("button",{name:"Confirm",exact:true}).click()
        page.waitForURL(/List/)
        const s=session({user:"catalog.edit"}),gone=s.get("/apps/Products/Features/FeatureGroups/FeatureGroupDetail",{params:{productFeatureGroupId:id}})
        assert.ok(!gone.text.includes(name))
        log.warn("Unused group deleted: "+id)
    }
})
