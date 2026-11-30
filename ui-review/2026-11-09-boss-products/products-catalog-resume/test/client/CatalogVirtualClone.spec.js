function menuAction(page,label){
    page.evaluate(label=>{document.querySelectorAll("[data-review-menu]").forEach(one=>one.removeAttribute("data-review-menu"));const nodes=Array.from(document.querySelectorAll("button,a,.q-item")).filter(node=>node.innerText.includes(label)&&node.getBoundingClientRect().width);nodes[nodes.length-1].setAttribute("data-review-menu","Y");return true},label)
    page.locator("[data-review-menu]").click()
}
feature("a virtual clone copies selected features into a separate draft identity", {
    expect(){
        const page=browser.newPage({user:"catalog.edit",viewport:{width:1280,height:900},timeout:6})
        page.allowProblems(/userPhoto\?userId=/)
        page.goto("/qapps/Products/Products/Product360?productId=BOSS_PRD_VIRT")
        menuAction(page,"More");menuAction(page,"Clone")
        const dialog=page.getByRole("dialog")
        dialog.locator("input[name=newProductId]").fill("REVIEW_VIRT_3AXIS")
        dialog.locator("input[name=newProductName]").fill("Review three-axis shirt")
        dialog.getByRole("checkbox",{name:"Features",exact:true}).click()
        dialog.getByRole("button",{name:"Clone",exact:true}).click()
        page.waitForURL(/REVIEW_VIRT_3AXIS/)
        page.goto("/qapps/Products/Products/Product360/Features?productId=REVIEW_VIRT_3AXIS")
        assert.ok(page.text().includes("BOSS_VAR_BLUE")&&page.text().includes("BOSS_VAR_SMALL"))
        log.warn("Created disjoint virtualclone REVIEW_VIRT_3AXIS with selected feature copy")
    }
})
