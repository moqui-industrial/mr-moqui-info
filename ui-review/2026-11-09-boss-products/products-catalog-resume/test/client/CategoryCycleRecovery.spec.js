feature('placing a parent beneath its current child names the cycle and leaves both edge sets unchanged',{
    expect(){
        const actor=session({user:'catalog.edit'}),page=browser.newPage({user:'catalog.edit',viewport:{width:1280,height:1000},timeout:6}),parent='BOSS_PRD_PARENT_B',child='BOSS_PRD_CAT',base='/apps/Products/Categories/CategoryDetail/Parents/actions'
        page.allowProblems(/userPhoto\?userId=|Category cycle|500 Internal Server Error/)
        const detail=id=>{const response=actor.get(base,{accept:'json',params:{productCategoryId:id}});assert.equal(response.status,200,response.text.slice(0,300));return response.json().detail}
        const beforeParent=detail(parent),beforeChild=detail(child)
        assert.equal(beforeChild.parents.some(r=>r.parentProductCategoryId===parent),true,'existing positive edge remains')
        assert.equal(beforeParent.parents.some(r=>r.parentProductCategoryId===child),false)
        page.goto('/qapps/Products/Categories/CategoryDetail/Parents?productCategoryId='+parent)
        page.getByRole('button',{name:'Add parent',exact:true}).click()
        const dialog=page.getByRole('dialog')
        dialog.getByLabel('Parent',{exact:true}).click()
        page.getByRole('option',{name:'Services catalog',exact:true}).click()
        dialog.locator('input[name=sequenceNum]').fill('73')
        dialog.getByRole('button',{name:'Save',exact:true}).click()
        page.waitFor(()=>document.body.innerText.includes('Category cycle:'))
        assert.equal(dialog.count(),1)
        assert.equal(dialog.locator('input[name=sequenceNum]').value(),'73')
        assert.equal(page.text().includes(parent)&&page.text().includes(child),true)
        const afterParent=detail(parent),afterChild=detail(child)
        assert.equal(JSON.stringify(afterParent.parents),JSON.stringify(beforeParent.parents))
        assert.equal(JSON.stringify(afterChild.parents),JSON.stringify(beforeChild.parents))
        page.screenshot('Category-cycle-refusal-retained-input')
        page.keyboard.press('Escape')
        page.goto('/qapps/Products/Categories/CategoryDetail/Parents?productCategoryId='+child)
        assert.equal(page.text().includes(parent),true)
        log.warn('Native category cycle refused BOSS_PRD_PARENT_B→BOSS_PRD_CAT→BOSS_PRD_PARENT_B, named path and retainedinput73; both persisted parent edge sets unchanged')
    }
})
