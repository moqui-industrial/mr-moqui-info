feature("the generic substitute transition reports packaging semantics as refused", {
    expect(){
        const s=session({user:"catalog.edit"}),r=s.post("/apps/Products/Products/Product360/Associations/storeRow",{form:{productId:"REVIEW_ASSOC_SOURCE_1794281614030",toProductId:"BOSS_PRD_DRAFT",productAssocTypeEnumId:"PatPackagingFor",quantity:12},accept:"json",follow:true})
        const output=r.contentType.includes("json")?JSON.stringify(r.json()):r.text
        assert.ok(output.includes("Use the dedicated kit, variant, BOM or packaging editor"))
        log.warn("Generic substitute request refused with named dedicated-editor message; finalstatus "+r.status)
    }
})
