feature("the scoped rule can be edited back without restricting the source virtual product", {
    expect(){
        const page=browser.newPage({user:"catalog.edit",viewport:{width:1280,height:900},timeout:6})
        page.allowProblems(/userPhoto\?userId=/)
        page.goto("/qapps/Products/Features/FeatureInteractions?productId=REVIEW_VIRT_3AXIS")
        page.getByRole("button",{name:"Edit BOSS_VAR_BLUE → REVIEW_FAB_A",exact:true}).click()
        page.getByRole("dialog").getByLabel("Interaction",{exact:true}).click()
        page.getByRole("option",{name:"Compatible",exact:true}).click()
        page.getByRole("dialog").getByRole("button",{name:"Save",exact:true}).click()
        page.waitFor(()=>!document.querySelector("[role=dialog]"))
        const s=session({user:"catalog.edit"}),preview=s.get("/apps/Products/Products/VariantBuilder/preview",{params:{productId:"REVIEW_VIRT_3AXIS"}}).json()
        assert.equal(preview.rows.length,8)
        assert.ok(preview.rows.every(row=>row.allowed))
        log.warn("Scoped rule edited to Compatible; REVIEW_VIRT_3AXIS eight combinations allowed again")
    }
})
