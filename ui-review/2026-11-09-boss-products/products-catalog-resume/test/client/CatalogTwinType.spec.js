feature("the terminal setup shows the resolved nonvirtual product type", {
    expect(){
        const s=session({user:"catalog.edit"}),r=s.get("/apps/Products/Products/VariantBuilderTui.tui",{params:{productId:"BOSS_PRD_VIRT"}})
        assert.equal(r.status,200)
        const fields=[]
        function walk(value){if(!value||typeof value!=="object")return;if(value.name==="productTypeEnumId"&&value.w?.kind==="dropDown")fields.push(value.w);for(const item of Object.values(value))if(item&&typeof item==="object")walk(item)}
        walk(r.json())
        log.warn(JSON.stringify(fields))
        assert.equal(fields[0]?.value,"PtAsset")
        assert.ok(!JSON.stringify(fields[0]?.options).includes("PtVirtual"))
    }
})
