function more(page){
    page.evaluate(()=>{document.querySelectorAll("[data-review-more]").forEach(one=>one.removeAttribute("data-review-more"));const button=Array.from(document.querySelectorAll("button")).find(button=>button.innerText.includes("More")&&button.getBoundingClientRect().width);button.setAttribute("data-review-more","Y");return true})
    page.locator("[data-review-more]").click()
}
function cloneDialog(page){
    page.evaluate(()=>{document.querySelectorAll("[data-review-clone]").forEach(one=>one.removeAttribute("data-review-clone"));const button=Array.from(document.querySelectorAll("button")).find(button=>button.innerText.trim().endsWith("Clone")&&button.getBoundingClientRect().width);button.setAttribute("data-review-clone","Y");return true})
    page.locator("[data-review-clone]").click()
}
feature("clone cancellation and unused-draft deletion preserve the original product", {
    expect() {
        const page=browser.newPage({user:"catalog.edit",viewport:{width:1280,height:900},timeout:8})
        page.allowProblems(/userPhoto\?userId=/)
        const id="UI_REVIEW_CLONE_"+Date.now(),name="Review disposable clone "+id
        page.goto("/qapps/Products/Products/Product360?productId=BOSS_PRD_OWN").status==200
        more(page)
        assert.equal(page.getByText("Delete unused draft",{exact:true}).count(),0)
        cloneDialog(page)
        page.getByRole("dialog").locator("input[name=newProductId]").fill(id)
        page.getByRole("dialog").locator("input[name=newProductName]").fill(name)
        page.keyboard.press("Escape")
        page.waitFor(()=>!document.querySelector("[role=dialog]"))
        page.goto("/qapps/Products/Products/Product360?productId=BOSS_PRD_OWN")
        more(page)
        cloneDialog(page)
        page.getByRole("dialog").locator("input[name=newProductId]").fill(id)
        page.getByRole("dialog").locator("input[name=newProductName]").fill(name)
        page.getByRole("dialog").getByRole("button",{name:"Clone",exact:true}).click()
        page.waitForURL(new RegExp(id))
        assert.ok(page.text().includes(name))
        more(page)
        page.getByText("Delete unused draft",{exact:true}).click()
        page.locator(".q-dialog-plugin").getByRole("button",{name:"Cancel",exact:true}).click()
        page.waitFor(()=>!document.querySelector(".q-dialog-plugin"))
        assert.ok(page.text().includes(name))
        page.goto("/qapps/Products/Products/Product360?productId="+id)
        more(page)
        page.getByText("Delete unused draft",{exact:true}).click()
        page.locator(".q-dialog-plugin").getByRole("button",{name:"Confirm",exact:true}).click()
        page.waitForURL(/List/)
        const s=session({user:"catalog.edit"}),gone=s.get("/apps/Products/Products/Product360",{params:{productId:id}})
        assert.ok(!gone.text.includes(name))
        log.warn("Clone/cancel/delete complete; disposed product "+id)
    }
})
