feature("an editor creates and applies a selectable Fabric value inline", {
    expect(){
        const suffix=params.axis||"A",id="REVIEW_FAB_"+suffix,label="Review fabric "+suffix
        const page=browser.newPage({user:"catalog.edit",viewport:{width:1280,height:900},timeout:6})
        page.allowProblems(/userPhoto\?userId=/)
        page.goto("/qapps/Products/Products/Product360/Features?productId=REVIEW_VIRT_3AXIS")
        page.getByRole("button",{name:"Create and apply feature",exact:true}).click()
        const dialog=page.getByRole("dialog")
        dialog.locator("input[name=newProductFeatureId]").fill(id)
        dialog.locator("input[name=newFeatureDescription]").fill(label)
        dialog.getByLabel("Feature type",{exact:true}).click()
        page.getByRole("option",{name:"Fabric",exact:true}).click()
        dialog.getByLabel("Application",{exact:true}).click()
        page.getByRole("option",{name:"Selectable",exact:true}).click()
        dialog.getByRole("button",{name:"Create and apply",exact:true}).click()
        page.waitFor(()=>!document.querySelector("[role=dialog]"))
        assert.ok(page.text().includes(id))
        log.warn("Created and applied selectable Fabric value "+id+" to REVIEW_VIRT_3AXIS")
    }
})
