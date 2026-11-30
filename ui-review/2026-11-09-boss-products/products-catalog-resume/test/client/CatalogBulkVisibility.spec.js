feature("selected-product actions and price directions follow the user's separate editing grants", {
    expect(){
        for(const actor of [
            {user:"catalog.price.edit",catalog:false,direction:"Sales prices",hidden:"Supplier offers"},
            {user:"catalog.supplier.price.edit",catalog:false,direction:"Supplier offers",hidden:"Sales prices"},
            {user:"catalog.edit",catalog:true}
        ]){
            const page=browser.newPage({user:actor.user,viewport:{width:1280,height:900},timeout:6})
            page.allowProblems(/userPhoto\?userId=/)
            page.goto("/qapps/Products/Products/List?formListFindId=_clear")
            page.locator(".q-checkbox").first().click()
            page.evaluate(()=>{const button=Array.from(document.querySelectorAll("button")).find(button=>button.textContent.trim()==="more_vert");button.setAttribute("data-review-bulk-menu","Y");return true})
            page.locator("[data-review-bulk-menu]").click()
            assert.equal(page.getByRole("button",{name:"Category",exact:true}).count(),actor.catalog?1:0)
            assert.equal(page.getByRole("button",{name:"Feature",exact:true}).count(),actor.catalog?1:0)
            assert.equal(page.getByRole("button",{name:"Prices",exact:true}).count(),actor.direction?1:0)
            if(actor.direction){
                page.getByRole("button",{name:"Prices",exact:true}).click()
                page.getByRole("dialog").getByLabel("Prices to change",{exact:true}).click()
                assert.equal(page.getByRole("option",{name:actor.direction,exact:true}).count(),1)
                assert.equal(page.getByRole("option",{name:actor.hidden,exact:true}).count(),0)
            }
            page.close()
        }
    }
})
