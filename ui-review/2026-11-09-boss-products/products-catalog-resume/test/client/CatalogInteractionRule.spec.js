feature("an editor scopes a required feature rule to the disposable virtual product", {
    expect(){
        const page=browser.newPage({user:"catalog.edit",viewport:{width:1280,height:900},timeout:6})
        page.allowProblems(/userPhoto\?userId=/)
        page.goto("/qapps/Products/Features/FeatureInteractions?productId=REVIEW_VIRT_3AXIS")
        page.getByRole("button",{name:"Add rule",exact:true}).click()
        const dialog=page.getByRole("dialog")
        dialog.getByLabel("Feature",{exact:true}).click()
        page.getByRole("option",{name:"Ocean blue",exact:true}).click()
        dialog.getByLabel("Related feature",{exact:true}).click()
        page.getByRole("option",{name:"Review fabric A",exact:true}).click()
        dialog.getByLabel("Interaction",{exact:true}).click()
        page.getByRole("option",{name:"Dependency",exact:true}).click()
        dialog.getByRole("button",{name:"Save",exact:true}).click()
        page.waitFor(()=>!document.querySelector("[role=dialog]"))
        assert.ok(page.text().includes("BOSS_VAR_BLUE")&&page.text().includes("REVIEW_FAB_A"))
        log.warn("Scoped dependency BOSS_VAR_BLUE→REVIEW_FAB_A created on REVIEW_VIRT_3AXIS")
    }
})
