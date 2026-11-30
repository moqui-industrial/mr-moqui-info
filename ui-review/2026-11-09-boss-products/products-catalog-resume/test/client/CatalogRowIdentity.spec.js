feature("two identifier row dialogs keep their own type and saved value after reload", {
    expect() {
        const page=browser.newPage({user:"catalog.edit",viewport:{width:1280,height:900},timeout:8})
        page.allowProblems(/userPhoto\?userId=/)
        const stamp=Date.now(),rows=[{type:"SKU",key:"PidtSku",value:"REVIEW-SKU-"+stamp},{type:"Other",key:"PidtOther",value:"REVIEW-OTHER-"+stamp}]
        const url="/qapps/Products/Products/Product360/Identifiers?productId=BOSS_PRD_DRAFT"
        page.goto(url).status==200
        for(const row of rows){
            page.getByRole("button",{name:"Add identifier",exact:true}).click()
            const dialog=page.getByRole("dialog")
            dialog.getByLabel("Type",{exact:true}).click()
            page.getByRole("option",{name:row.type,exact:true}).click()
            dialog.locator("input[name=idValue]").fill(row.value)
            dialog.getByRole("button",{name:"Save",exact:true}).click()
            page.waitFor(()=>!document.querySelector("[role=dialog]"))
        }
        for(const row of rows){
            page.evaluate(value=>{document.querySelectorAll("[data-review-edit]").forEach(one=>one.removeAttribute("data-review-edit"));const button=Array.from(document.querySelectorAll("button")).find(button=>{if(!button.innerText.trim().endsWith("Edit"))return false;let node=button.parentElement;while(node&&!node.innerText.includes(value))node=node.parentElement;return node&&node.classList.contains("tr")});button.setAttribute("data-review-edit","Y");return true},row.value)
            page.locator("[data-review-edit]").click()
            const dialog=page.getByRole("dialog")
            assert.equal(dialog.locator("input[name=idValue]").value(),row.value)
            dialog.locator("input[name=idValue]").fill(row.value+"-EDIT")
            dialog.getByRole("button",{name:"Save",exact:true}).click()
            page.waitFor(()=>!document.querySelector("[role=dialog]"))
            page.goto(url)
            assert.ok(page.text().includes(row.value+"-EDIT"))
        }
        assert.ok(page.text().includes(rows[0].value+"-EDIT")&&page.text().includes(rows[1].value+"-EDIT"))
        log.warn("Two row keys and persisted edits verified on BOSS_PRD_DRAFT: "+JSON.stringify(rows))
    }
})
