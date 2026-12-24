from pathlib import Path
import re
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1]/'web'
s=(root/'index.html').read_text()
s=re.sub(r'<script src="([^"]+)"></script>',lambda m:'<script>'+re.sub('</script','<\\/script',(root/m[1]).read_text(),flags=re.I)+'</script>',s)
s=re.sub(r'<link rel="stylesheet" href="([^"]+)">',lambda m:'<style>'+(root/m[1]).read_text()+'</style>',s)
s=s.replace('initPanes();docks=WNDocks','window.test21={makeDoc,getDocs:()=>docs,switchTo,manageDocuments};initPanes();docks=WNDocks')
mock='<script>window.testStorage={};Object.defineProperty(window,"localStorage",{value:{getItem:k=>window.testStorage[k]??null,setItem:(k,v)=>window.testStorage[k]=String(v),removeItem:k=>delete window.testStorage[k]}});</script>'
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage']);p=b.new_page(viewport={'width':1450,'height':950});p.set_default_timeout(5000);errs=[];p.on('pageerror',lambda e:errs.append(str(e)));p.set_content(mock+s,wait_until='domcontentloaded');p.wait_for_selector('#boot',state='hidden')
 def click(n):p.get_by_role('button',name=n,exact=True).click()
 def open_docs():click('Documents');click('Documents…');p.wait_for_selector('.wn-doc-manager-table')
 def rows():return p.locator('.wn-doc-manager-table tbody tr')
 def names():return rows().locator('td:first-child').all_text_contents()
 p.evaluate("""()=>{test21.makeDoc('zeta.h','123456789',{nasPath:'/web/zeta.h'});test21.makeDoc('alpha.txt','a',{nasPath:'/docs/alpha.txt'});test21.makeDoc('beta.js','abc',{nasPath:'/web/beta.js'});}""")
 open_docs();assert rows().count()==4;assert '4' in p.locator('#modalTitle').inner_text();assert rows().last.get_attribute('aria-selected')=='true';assert rows().nth(1).locator('td').all_text_contents()==['zeta.h','/web/zeta.h','C++','9'];p.screenshot(path='/tmp/webnote021-documents.png')
 orig=p.locator('.viewtabs .tab span').all_text_contents();p.locator('th[data-key=name] button').click();assert names()[0]=='alpha.txt';assert p.locator('.viewtabs .tab span').all_text_contents()==orig
 click('Trier les onglets');assert p.locator('.viewtabs .tab span').first.inner_text()=='alpha.txt';p.locator('th[data-key=size] button').click();assert names()[-1]=='zeta.h';p.locator('th[data-key=size] button').click();assert names()[0]=='zeta.h'
 rows().first.click();rows().nth(1).click(modifiers=['Control']);assert p.locator('tr[aria-selected=true]').count()==2;assert p.get_by_role('button',name='Activer',exact=True).is_disabled();rows().nth(2).click(modifiers=['Shift']);assert p.locator('tr[aria-selected=true]').count()==2;rows().first.click();click('Activer');assert p.locator('#titleFile').inner_text()=='zeta.h'
 open_docs();rows().filter(has_text='alpha.txt').dblclick();assert p.locator('#titleFile').inner_text()=='alpha.txt'
 # batch save via mock native handle on current local document
 p.evaluate("""()=>{window.saved=[];let d=test21.makeDoc('local.txt','old',{handle:{createWritable:async()=>({write:async b=>window.saved.push(await b.text()),close:async()=>{}})}});document.querySelector('.CodeMirror').CodeMirror.setValue('new');}""");open_docs();p.locator('.wn-doc-manager-actions').get_by_role('button',name='Enregistrer',exact=True).click();p.wait_for_function("saved[0]==='new'");p.wait_for_selector('.wn-doc-manager-table');assert p.locator('#modal').get_attribute('class')=='wn-doc-manager-dialog';click('Quitter')
 # close multiple without closing unrelated files, dirty confirmation respected
 open_docs();rows().filter(has_text='alpha.txt').click();rows().filter(has_text='beta.js').click(modifiers=['Control']);click('Fermer fenêtres');assert rows().count()==3;assert not any('alpha.txt' in n or 'beta.js' in n for n in names());click('Quitter')
 click('Documents');click('Trier par ›');assert p.locator('.subdropdown:visible button[data-action^="sort:"]').count()==8;assert not p.locator('.subdropdown:visible .subdropdown:visible').count();click('Taille de la plus grande à la plus petite');assert p.locator('.viewtabs .tab span').first.inner_text()=='zeta.h'
 click('Outils');assert p.get_by_role('button',name='Formater le code… Ctrl+Maj+Alt+F',exact=True).is_visible();click('Calcul d’empreintes ›');assert p.get_by_role('button',name='MD5 ›',exact=True).is_visible();click('MD5 ›');assert p.get_by_role('button',name='Générer…',exact=True).is_visible();p.keyboard.press('Escape')
 assert not errs,errs;print('v0.2.1: document table, row selection, sort, activate, save, close, flat menu, tools grouping OK');b.close()
