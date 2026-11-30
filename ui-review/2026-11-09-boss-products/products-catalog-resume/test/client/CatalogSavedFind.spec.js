function toolbar(page,label){
    page.evaluate(label=>{document.querySelectorAll("[data-review-toolbar]").forEach(one=>one.removeAttribute("data-review-toolbar"));const button=Array.from(document.querySelectorAll("button")).find(button=>button.innerText.trim().endsWith(label)&&button.getBoundingClientRect().width);button.setAttribute("data-review-toolbar","Y");return true},label)
    page.locator("[data-review-toolbar]").click()
}
function findAction(page,name,label){
    page.evaluate(arg=>{document.querySelectorAll("[data-review-find-action]").forEach(one=>one.removeAttribute("data-review-find-action"));const link=Array.from(document.querySelectorAll(".m-saved-find-list a")).find(link=>link.textContent.startsWith(arg.name));const row=link.closest(".q-item"),button=Array.from(row.querySelectorAll("button")).find(button=>button.innerText===arg.label);button.setAttribute("data-review-find-action","Y");return true},{name,label})
    page.locator("[data-review-find-action]").click()
}
feature("a saved find can become the default, update its filters and be removed", {
    expect(){
        const page=browser.newPage({user:"catalog.edit",viewport:{width:1280,height:900},timeout:6}),name="Review find "+Date.now()
        page.allowProblems(/userPhoto\?userId=/)
        const path="/qapps/Products/Products/List"
        page.goto(path+"?text=BOSS_PRD_OWN")
        toolbar(page,"Saved Finds")
        const previous=page.evaluate(()=>{const link=Array.from(document.querySelectorAll(".m-saved-find-list a")).find(link=>link.textContent.includes("(Default)"));return link?{name:link.textContent.replace(" (Default)",""),href:link.getAttribute("href")}:null})
        page.getByRole("dialog").locator("input[name=_findDescription]").fill(name)
        page.getByRole("button",{name:"Save New Find",exact:true}).click()
        page.goto(path+"?text=BOSS_PRD_OWN")
        toolbar(page,"Saved Finds")
        const href=page.getByRole("link",{name,exact:true}).attribute("href"),id=decodeURIComponent(href.match(/formListFindId=([^&]+)/)[1])
        findAction(page,name,"Make Default")
        page.goto(path)
        assert.ok(page.text().includes("BOSS_PRD_OWN"))
        assert.ok(!page.text().includes("BOSS_PRD_DRAFT"))
        page.goto(path+"?formListFindId="+encodeURIComponent(id)+"&text=BOSS_PRD_DRAFT")
        toolbar(page,"Saved Finds")
        findAction(page,name,"Update to Current")
        page.goto(path+"?formListFindId="+encodeURIComponent(id))
        assert.ok(page.text().includes("BOSS_PRD_DRAFT"))
        assert.ok(!page.text().includes("BOSS_PRD_OWN"))
        toolbar(page,"Saved Finds")
        findAction(page,name,"Delete")
        page.locator(".q-dialog-plugin").getByRole("button",{name:"Confirm",exact:true}).click()
        page.goto(path+"?formListFindId=_clear")
        toolbar(page,"Saved Finds")
        assert.ok(!page.text().includes(name))
        if(previous){findAction(page,previous.name,"Make Default");page.goto(path)}
        log.warn("Saved find create/default/update/delete verified; previous default "+JSON.stringify(previous))
    }
})
