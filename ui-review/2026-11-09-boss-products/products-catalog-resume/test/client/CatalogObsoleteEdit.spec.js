function action(page,label){
    page.evaluate(label=>{document.querySelectorAll("[data-review-action]").forEach(one=>one.removeAttribute("data-review-action"));const nodes=Array.from(document.querySelectorAll("button,a,.q-item")).filter(node=>node.innerText.includes(label)&&node.getBoundingClientRect().width);nodes[nodes.length-1].setAttribute("data-review-action","Y");return true},label)
    page.locator("[data-review-action]").click()
    if(page.locator(".q-dialog-plugin").count())page.locator(".q-dialog-plugin").getByRole("button",{name:"Confirm",exact:true}).click()
}
feature("an obsolete product retains its editable master while lifecycle controls remain truthful", {
    expect(){
        const page=browser.newPage({user:"catalog.edit",viewport:{width:1280,height:900},timeout:6}),id="REVIEW_VIRT_3AXIS_BL_REVIEW_FAB_A_L",url="/qapps/Products/Products/Product360?productId="+id
        page.allowProblems(/userPhoto\?userId=/)
        page.goto(url)
        action(page,"More");action(page,"Make obsolete")
        page.waitFor(()=>document.querySelector("#ProductStatus")?.dataset.status==="PrdObsolete")
        page.locator("#Product textarea[name=description]").fill("Reviewed obsolete master metadata")
        page.locator("#Product").getByRole("button",{name:"Save",exact:true}).click()
        page.goto(url)
        assert.equal(page.evaluate(()=>document.querySelector("#ProductStatus").dataset.status),"PrdObsolete")
        assert.equal(page.locator("#Product textarea[name=description]").value(),"Reviewed obsolete master metadata")
        assert.equal(page.evaluate(()=>Array.from(document.querySelectorAll("button,a")).filter(node=>node.innerText.trim().endsWith("Activate")).length),0)
        log.warn("Discontinued→Obsolete control and reloaded master edit verified: "+id)
    }
})
