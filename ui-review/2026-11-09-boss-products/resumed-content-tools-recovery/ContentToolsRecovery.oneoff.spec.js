// Disposable UI review evidence only; not a registered component or test suite.
const RUN = '/apps/tools/Service/ServiceRun/runJson'
let admin
const stamp = String(Date.now())+'_'+Math.random().toString(36).slice(2,7), own = 'ORG_ZIZI_SERVICES', pid = 'UI_REC_' + stamp
function svc(name, input = {}) {
    const r = admin.post(RUN, {json: Object.assign({serviceName: name}, input), accept: 'json'})
    assert.equal(r.status, 200, r.text)
    const out = r.json(); assert.equal(!!out.errors, false, r.text); return out
}
function grid(entityName, conditions = {}) {
    const columns={
        'mantle.product.ProductContent':['productContentId','productId','locale','contentLocation'],
        'mantle.product.ProductAssoc':['productId','toProductId','productAssocTypeEnumId','fromDate','thruDate','quantity','quantityUomId'],
        'mantle.product.ProductCatalogOperation':['operationKey','state','outputContentLocation'],
        'moqui.basic.Uom':['uomId','description']
    }[entityName]
    return svc('org.moqui.dev.DatabaseServices.get#DataGridRows', {source: {type:'entity', entityName, conditions}, columns,size:200, page:1}).data
}
function pageFor(user = 'catalog.edit') {
    const p = browser.newPage({user, viewport:{width:1280,height:1080}, timeout:30})
    p.allowProblems(/userPhoto\?userId=/); return p
}
function detail(id, productId = pid) { return '/qapps/Products/DocumentDetail?productId='+productId+'&productContentId='+id }
function getContent(id) {return svc('mantle.product.ContentServices.get#CatalogContent', {productContentId:id})}
spec({setupSpec() {
    admin = session({user:'john.doe'}); admin.get('/apps/tools/Service/ServiceRun')
    svc('create#mantle.product.Product', {productId:pid,productName:'Content recovery '+stamp,ownerPartyId:own,productTypeEnumId:'PtAsset',amountUomId:'OTH_ea',statusId:'PrdActive'})
}})
feature('managed document compares versions, cancels restore, restores bytes and downloads conflict draft', {
    expect() {
        const firstText='Initial café 日本語 '+stamp, winner='Winning current '+stamp, draft='Retained local draft '+stamp
        const created=svc('mantle.product.ContentServices.store#CatalogContent', {productId:pid,productContentTypeEnumId:'PcntDescription',locale:'en',filename:'review.txt',contentText:firstText})
        const id=created.contentId, first=getContent(id)
        svc('mantle.product.ContentServices.store#CatalogContent', {productContentId:id,expectedRevision:first.expectedRevision,contentText:winner})
        svc('mantle.product.ContentServices.store#CatalogContent', {productContentId:id,expectedRevision:first.expectedRevision,contentText:draft})
        const before=getContent(id), old=before.versionRows.at(-1), p=pageFor()
        p.goto(detail(id)); p.getByRole('link',{name:'Compare with current',exact:true}).last().click()
        p.waitFor(text => document.querySelector('.q-page')?.innerText.includes(text),{arg:firstText})
        assert.equal(p.text().includes(winner),true)
        p.locator('.m-record-actions .q-btn-dropdown').click()
        p.getByText('Restore a version',{exact:true}).click()
        p.getByLabel('Version to restore',{exact:true}).click()
        p.getByRole('option',{name:new RegExp('^'+old.versionName+' ·')}).click()
        p.getByRole('button',{name:'Restore as new version',exact:true}).click()
        p.waitFor(()=>!!document.querySelector('.q-dialog-plugin'))
        p.press('Escape')
        p.waitFor(()=>!document.querySelector('.q-dialog-plugin'))
        assert.equal(getContent(id).versionRows.length,before.versionRows.length)
        p.getByRole('button',{name:'Restore as new version',exact:true}).click()
        p.locator('.q-dialog-plugin button:last-child').click()
        p.waitFor(text=>document.querySelector('.q-page')?.innerText.includes(text),{arg:firstText})
        const after=getContent(id)
        assert.equal(after.contentText,firstText)
        assert.equal(after.versionRows.length,before.versionRows.length+1)
        const reader=session({user:'catalog.reader'}); reader.get('/apps/Products/Documents')
        const bytes=reader.get('/apps/Products/DocumentDetail/download',{params:{productContentId:id}})
        assert.equal(bytes.status,200); assert.equal(bytes.text,firstText); bytes.save('restored-document.txt')
        const draftHref=p.getByRole('link',{name:'Download draft',exact:true}).attribute('href')
        const draftBytes=reader.get(draftHref); assert.equal(draftBytes.status,200); assert.equal(draftBytes.text,draft)
        draftBytes.save('retained-conflict-draft.txt')
        p.screenshot('managed-content-restored')
        log.info(JSON.stringify({productId:pid,contentId:id,oldVersion:old.versionName,versionsBefore:before.versionRows.length,versionsAfter:after.versionRows.length,restoreCancelled:true,restoredBytes:bytes.text,draftBytes:draftBytes.text}))
    }
})
feature('translation stale source preserves draft, then Unicode save and explicit clear keep the selected locale', {
    expect() {
        const source=svc('mantle.product.ContentServices.store#CatalogContent',{productId:pid,productContentTypeEnumId:'PcntProductName',locale:'en',contentText:'Source '+stamp})
        const id=source.contentId, p=pageFor(), url='/qapps/Products/Translations?productId='+pid+'&sourceLocale=en&targetLocale=fr'
        p.allowProblems(/\/Translations\/(?:Index\/)?saveTranslation/)
        p.allowProblems(/notification: warning Error: Translation source changed; review it again/)
        p.goto(url)
        p.getByRole('button',{name:'Translate '+pid+': Product Name',exact:true}).click()
        p.getByRole('dialog').locator('textarea[name=targetText]').fill('Mon brouillon café 日本語')
        const before=getContent(id)
        svc('mantle.product.ContentServices.store#CatalogContent',{productContentId:id,expectedRevision:before.expectedRevision,contentText:'Updated source '+stamp})
        p.getByRole('dialog').getByRole('button',{name:'Save translation',exact:true}).click()
        p.waitFor(()=>document.body.innerText.includes('Translation source changed; review it again'))
        assert.equal(p.locator('textarea[name=targetText]').value(),'Mon brouillon café 日本語')
        assert.equal(grid('mantle.product.ProductContent',{productId:pid,locale:'fr'}).length,0)
        p.goto(url)
        p.getByRole('button',{name:'Translate '+pid+': Product Name',exact:true}).click()
        p.getByRole('dialog').locator('textarea[name=targetText]').fill('Nom français café 日本語')
        log.info(JSON.stringify({freshTranslationHidden:p.evaluate(()=>Object.fromEntries(new FormData(document.querySelector('[role=dialog] form')).entries())),currentSourceRevision:getContent(id).expectedRevision}))
        p.getByRole('dialog').getByRole('button',{name:'Save translation',exact:true}).click()
        p.waitFor(()=>!document.querySelector('[role=dialog]'))
        p.waitFor(()=>document.querySelector('.q-page')?.innerText.includes('Nom français café 日本語'))
        const translated=grid('mantle.product.ProductContent',{productId:pid,locale:'fr'})[0]
        assert.equal(getContent(translated.productContentId).contentText,'Nom français café 日本語')
        p.getByRole('button',{name:'Translate '+pid+': Product Name',exact:true}).click()
        p.getByRole('dialog').locator('textarea[name=targetText]').fill('')
        p.getByRole('dialog').getByRole('button',{name:'Save translation',exact:true}).click()
        p.waitFor(()=>!document.querySelector('[role=dialog]'))
        assert.equal(getContent(translated.productContentId).contentText,'')
        assert.equal(p.evaluate(()=>new URL(location.href).searchParams.get('targetLocale')),'fr')
        const editor=session({user:'catalog.edit'});editor.get('/apps/Products/Translations')
        const current=getContent(id)
        for(const locale of ['en','invalid locale']) {
            const r=editor.post('/apps/Products/Translations/Index/saveTranslation',{form:{productId:pid,sourceContentId:id,sourceRevision:current.expectedRevision,targetLocale:locale,targetText:'Rejected'},accept:'json'})
            assert.equal(r.text.includes('Choose a different valid target locale'),true,r.text);r.save('translation-invalid-'+locale.replace(/\s/g,'-')+'.json')
        }
        p.screenshot('translation-clear-and-locale')
        log.info(JSON.stringify({productId:pid,sourceId:id,targetId:translated.productContentId,staleDraftPreserved:true,targetLocale:'fr',clearedText:getContent(translated.productContentId).contentText}))
    }
})
feature('packaging rejects incompatible units and stale changes while cancelled dated edits write nothing', {
    expect() {
        const pack=pid+'_PACK'
        svc('create#mantle.product.Product',{productId:pack,productName:'Recovery pack',ownerPartyId:own,productTypeEnumId:'PtAsset',amountUomId:'OTH_ea'})
        const stored=svc('mantle.product.ProductServices.store#ProductPackaging',{packProductId:pack,baseProductId:pid,quantity:12,quantityUomId:'OTH_ea',changeReason:'Disposable recovery pack'})
        const p=pageFor(),url='/qapps/Products/Units/Packaging?baseProductId='+pid+'&selectedPackProductId='+pack
        p.allowProblems(/\/Packaging\/storePack/)
        p.allowProblems(/notification: warning Error: Incompatible units WT_kg and OTH_ea/)
        p.allowProblems(/notification: warning Error: Packaging changed; reload before saving/)
        p.goto(url);p.waitFor(()=>!!document.querySelector('#ProductPackaging input[name=quantity]'))
        const rowsBefore=grid('mantle.product.ProductAssoc',{productId:pack,productAssocTypeEnumId:'PatPackagingFor'})
        p.fill('#ProductPackaging input[name=quantity]','15')
        p.fill('#ProductPackaging input[name=changeReason]','Cancelled dated pack edit')
        p.goto('/qapps/Products/Units/Packaging?baseProductId='+pid)
        assert.deepEqual(grid('mantle.product.ProductAssoc',{productId:pack,productAssocTypeEnumId:'PatPackagingFor'}),rowsBefore)
        p.goto(url)
        p.getByLabel('Contained unit',{exact:true}).click()
        const weight=grid('moqui.basic.Uom',{uomId:'WT_kg'})[0]
        log.info(JSON.stringify({weight,unitOptions:p.evaluate(()=>Array.from(document.querySelectorAll('[role=option]')).map(o=>o.innerText).filter(t=>/kilo|penny/i.test(t)))}))
        p.getByRole('option',{name:weight.description,exact:true}).evaluate(el=>{el.click();return true})
        log.info(JSON.stringify({selectedUnit:p.evaluate(()=>Object.fromEntries(new FormData(document.querySelector('#ProductPackaging')).entries()))}))
        p.fill('#ProductPackaging input[name=changeReason]','Incompatible unit refused')
        p.locator('#ProductPackaging').getByRole('button',{name:'Store packaging definition',exact:true}).click()
        p.waitFor(()=>document.body.innerText.includes('Incompatible units WT_kg and OTH_ea'))
        assert.equal(grid('mantle.product.ProductAssoc',{productId:pack,productAssocTypeEnumId:'PatPackagingFor'}).length,rowsBefore.length)
        p.goto(url)
        svc('mantle.product.ProductServices.store#ProductPackaging',{packProductId:pack,baseProductId:pid,quantity:18,quantityUomId:'OTH_ea',expectedRevision:stored.expectedRevision,changeReason:'Independent changed definition'})
        p.fill('#ProductPackaging input[name=quantity]','99')
        p.fill('#ProductPackaging input[name=changeReason]','Stale change refused')
        p.locator('#ProductPackaging').getByRole('button',{name:'Store packaging definition',exact:true}).click()
        p.waitFor(()=>document.body.innerText.includes('Packaging changed; reload before saving'))
        const after=grid('mantle.product.ProductAssoc',{productId:pack,productAssocTypeEnumId:'PatPackagingFor'})
        assert.equal(after.length,rowsBefore.length+1)
        assert.equal(after.some(r=>Number(r.quantity)===99),false)
        assert.equal(p.locator('#ProductPackaging input[name=quantity]').value(),'99')
        p.screenshot('packaging-stale-retained')
        log.info(JSON.stringify({packProductId:pack,baseProductId:pid,cancelledNoWrite:true,incompatibleRefused:true,staleRefused:true,historyQuantities:after.map(r=>r.quantity)}))
    }
})
feature('labels name invalid codes and layout failures and refuse changed preparation fingerprints', {
    expect() {
        const bad=pid+'_BAD',long=pid+'_LONG'
        for(const id of [bad,long])svc('create#mantle.product.Product',{productId:id,productName:'Label recovery '+id,ownerPartyId:own,productTypeEnumId:'PtAsset',amountUomId:'OTH_ea'})
        svc('create#mantle.product.ProductIdentification',{productId:bad,productIdTypeEnumId:'PidtEan',idValue:'4006381333930'})
        svc('mantle.product.ProductServices.store#ProductIdentifier',{productId:long,productIdTypeEnumId:'PidtSku',idValue:'UI-LONG-'+stamp+'-ABCDEFGHIJKLMNOPQRSTUVWXYZ-ABCDEFGHIJKLMNOPQRSTUVWXYZ',changeReason:'Disposable long layout fixture'})
        svc('mantle.product.ProductServices.store#ProductIdentifier',{productId:pid,productIdTypeEnumId:'PidtSku',idValue:'UI-LABEL-'+stamp,changeReason:'Disposable label fixture'})
        const p=pageFor('catalog.reader')
        p.allowProblems(/\/Labels\/renderLabels/)
        p.allowProblems(/notification: warning Error: Label inputs changed; prepare and review a new selection/)
        p.goto('/qapps/Products/Units/Labels')
        p.fill('#LabelSelection input[name=productIds]',bad)
        p.getByRole('button',{name:'Prepare labels',exact:true}).click()
        p.waitFor(()=>document.querySelector('.q-page')?.innerText.includes('check digit'))
        assert.equal(p.text().includes(bad),true)
        assert.equal(p.locator('#RenderLabels').count(),0)
        p.goto('/qapps/Products/Units/Labels')
        p.fill('#LabelSelection input[name=productIds]',long)
        p.getByLabel('Symbology',{exact:true}).click();p.getByRole('option',{name:'Code128',exact:true}).click()
        p.getByRole('button',{name:'Prepare labels',exact:true}).click()
        p.waitFor(()=>document.querySelector('.q-page')?.innerText.includes('does not fit'))
        assert.equal(p.text().includes(long),true)
        p.goto('/qapps/Products/Units/Labels')
        p.fill('#LabelSelection input[name=productIds]',pid)
        p.getByLabel('Symbology',{exact:true}).click();p.getByRole('option',{name:'QR',exact:true}).click()
        p.getByRole('button',{name:'Prepare labels',exact:true}).click()
        p.waitFor(()=>!!document.querySelector('#RenderLabels'))
        const key=p.evaluate(()=>new URL(location.href).searchParams.get('operationKey'))
        svc('mantle.product.ProductServices.store#ProductIdentifier',{productId:pid,productIdTypeEnumId:'PidtSku',idValue:'UI-CHANGED-'+stamp,changeReason:'Changed preparation source'})
        p.locator('#RenderLabels').getByRole('button',{name:'Render PDF',exact:true}).click()
        p.waitFor(()=>document.body.innerText.includes('Label inputs changed; prepare and review a new selection'))
        const job=grid('mantle.product.ProductCatalogOperation',{operationKey:key})[0]
        assert.equal(job.outputContentLocation==null,true)
        p.goto('/qapps/Products/Units/Labels?operationKey='+key)
        p.waitFor(()=>document.querySelector('.q-page')?.innerText.includes('Inputs changed. Prepare a new selection'))
        assert.equal(p.locator('#RenderLabels').count(),0)
        p.screenshot('label-stale-selection')
        log.info(JSON.stringify({badProductId:bad,longProductId:long,operationKey:key,invalidNamed:true,layoutNamed:true,stale:true,state:job.state,output:job.outputContentLocation}))
    }
})
feature('category and inherited content entries retain identity and direct bytes enforce owner and resource availability', {
    expect() {
        const cat=pid+'_CAT',virt=pid+'_VIRT',variant=pid+'_VAR',foreign=pid+'_OTHER'
        svc('create#mantle.product.category.ProductCategory',{productCategoryId:cat,categoryName:'Content recovery category',ownerPartyId:own,productCategoryTypeEnumId:'PctCatalog'})
        for(const [id,type,owner] of [[virt,'PtVirtual',own],[variant,'PtAsset',own],[foreign,'PtAsset','ORG_ZIZI_RETAIL']])
            svc('create#mantle.product.Product',{productId:id,productName:'Recovery '+id,productTypeEnumId:type,ownerPartyId:owner,amountUomId:'OTH_ea',statusId:'PrdActive'})
        svc('create#mantle.product.ProductAssoc',{productId:virt,toProductId:variant,productAssocTypeEnumId:'PatVariant',fromDate:'2000-01-01T00:00:00Z'})
        const category=svc('mantle.product.ContentServices.store#CatalogContent',{recordKind:'category',productCategoryId:cat,categoryContentTypeEnumId:'PcctDescription',locale:'en',filename:'category-review.txt',contentText:'Category managed content '+stamp})
        const inherited=svc('mantle.product.ContentServices.store#CatalogContent',{productId:virt,productContentTypeEnumId:'PcntDescription',locale:'en',filename:'inherited-review.txt',contentText:'Inherited virtual content '+stamp})
        const restricted=svc('mantle.product.ContentServices.store#CatalogContent',{productId:foreign,productContentTypeEnumId:'PcntDescription',locale:'en',filename:'restricted-review.txt',contentText:'Foreign content secret '+stamp})
        const p=pageFor('catalog.reader')
        p.goto('/qapps/Products/Categories/CategoryDetail/Content?productCategoryId='+cat)
        p.getByRole('link',{name:'category-review.txt',exact:true}).click()
        p.waitFor(text=>document.querySelector('.q-page')?.innerText.includes(text),{arg:'Category managed content '+stamp})
        assert.equal(p.text().includes(cat),true)
        p.goto('/qapps/Products/Products/Product360/Documents?productId='+variant)
        p.waitFor(text=>document.querySelector('.q-page')?.innerText.includes(text),{arg:'Inherited from '+virt})
        p.getByRole('link',{name:'inherited-review.txt',exact:true}).click()
        p.waitFor(text=>document.querySelector('.q-page')?.innerText.includes(text),{arg:'Inherited virtual content '+stamp})
        assert.equal(p.text().includes(virt),true)
        const reader=session({user:'catalog.reader'});reader.get('/apps/Products/Documents')
        const denied=reader.get('/apps/Products/DocumentDetail/download',{params:{productContentId:restricted.contentId},accept:'json'})
        denied.save('denied-foreign-content.json');log.info(JSON.stringify({deniedStatus:denied.status,denied:denied.text}))
        assert.equal(denied.text.includes('Foreign content secret'),false)
        assert.equal(denied.status>=400,true,denied.text)
        assert.equal(denied.text.includes('Catalog content owner is not available'),true,denied.text)
        const holder=session({user:'review.retail.estimate',password:'ProductsReview2026!'});holder.get('/apps/Products/Documents')
        const counterpart=holder.get('/apps/Products/DocumentDetail/download',{params:{productContentId:restricted.contentId}})
        assert.equal(counterpart.status,200);assert.equal(counterpart.text,'Foreign content secret '+stamp);counterpart.save('holder-foreign-content.txt')
        const missing=reader.get('/apps/Products/DocumentDetail/download',{params:{productContentId:'UI_CONTENT_MISSING_'+stamp},accept:'json'})
        missing.save('missing-content.json');assert.equal(missing.status>=400,true,missing.text)
        assert.equal(missing.text.includes('Catalog document is not available'),true,missing.text)
        const positive=reader.get('/apps/Products/DocumentDetail/download',{params:{productContentId:inherited.contentId}})
        assert.equal(positive.status,200);assert.equal(positive.text,'Inherited virtual content '+stamp);positive.save('inherited-content.txt')
        p.screenshot('inherited-source-identity')
        log.info(JSON.stringify({categoryId:cat,categoryContentId:category.contentId,virtualId:virt,variantId:variant,inheritedId:inherited.contentId,deniedStatus:denied.status,holderStatus:counterpart.status,missingStatus:missing.status}))
    }
})
feature('supplier documents uploads and downloads a generic Party attachment without managed catalog controls', {
    expect() {
        const vendor='BOSS_PRD_SUPPLIER',name='supplier-recovery-'+stamp+'.txt',text='Supplier attachment café 日本語 '+stamp,p=pageFor('john.doe')
        p.goto('/qapps/Products/SupplierPrices/Supplier360/Documents?vendorPartyId='+vendor)
        p.waitFor(()=>!!document.querySelector('.m-record-files-panel'))
        const panel=p.locator('.m-record-files-panel')
        panel.getByRole('button',{name:'Upload',exact:true}).click()
        p.waitFor(()=>!!document.querySelector('.m-record-files-panel input[type=file]'))
        p.evaluate(({name,text})=>{const transfer=new DataTransfer();transfer.items.add(new File([text],name,{type:'text/plain'}));const input=document.querySelector('.m-record-files-panel input[type=file]');input.files=transfer.files;input.dispatchEvent(new Event('change',{bubbles:true}));return true},{name,text})
        panel.getByRole('button',{name:'Upload',exact:true}).last().click()
        p.waitFor(name=>document.querySelector('.m-record-files-panel')?.innerText.includes(name),{arg:name})
        assert.equal(p.getByRole('button',{name:'Edit document',exact:true}).count(),0)
        assert.equal(p.getByRole('button',{name:'Restore a version',exact:true}).count(),0)
        const reader=session({user:'catalog.supplier.price.read'});reader.get('/apps/Products/SupplierPrices/Supplier360/Documents',{params:{vendorPartyId:vendor}})
        const context={recordEntity:'mantle.party.Party',recordId:vendor}
        const data=reader.get('/apps/Products/RecordFiles/filesData',{params:context}).json(),file=data.fileList.find(f=>f.fileName===name)
        assert.equal(!!file,true,JSON.stringify(data))
        const bytes=reader.get('/apps/Products/RecordFiles/download',{params:Object.assign({contentKey:file.contentKey},context)})
        assert.equal(bytes.status,200);assert.equal(bytes.text,text);bytes.save('supplier-generic-attachment.txt')
        p.screenshot('supplier-generic-files')
        log.info(JSON.stringify({vendorPartyId:vendor,recordEntity:context.recordEntity,filename:name,contentKey:file.contentKey,readerCanUpload:data.canUpload,bytes:bytes.text}))
    }
})
