"""Render exact packaged HTML/JS/CSS inline because Chromium blocks URL navigation in this sandbox.
DSM tests replace environment detection and fetch only, not the editor/API implementation.
"""
from pathlib import Path
import re, tempfile
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1]/'web'
def html(nas=False):
 s=(root/'index.html').read_text()
 def js(m):
  p=root/m[1];t=p.read_text()
  if nas and p.name=='app-0202.js': t=t.replace("NAS=location.pathname.startsWith('/webman/3rdparty/WebNotePP/')",'NAS=true')
  return '<script>'+re.sub('</script','<\\\\/script',t,flags=re.I)+'</script>'
 s=re.sub(r'<script src="([^"]+)"></script>',js,s)
 s=re.sub(r'<link rel="stylesheet" href="([^"]+)">',lambda m:'<style>'+ (root/m[1]).read_text()+'</style>',s)
 return s
with sync_playwright() as pw:
 browser=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage'])
 page=browser.new_page(viewport={'width':1400,'height':900});errs=[];page.on('pageerror',lambda e:errs.append(str(e)))
 page.set_content(html(),wait_until='domcontentloaded');assert not errs,errs
 # Toolbar state follows selection, history, document dirtiness, and toggles.
 def tb(id):return page.locator('#toolbar button[data-action="'+id+'"]')
 for id in ['undo','redo','cut','copy','saveall']:assert tb(id).is_disabled(),id
 assert tb('paste').is_enabled() and tb('save').is_enabled()
 page.evaluate("document.querySelector('.CodeMirror').CodeMirror.setValue('  one\\n\\ttwo')")
 page.wait_for_function("!document.querySelector('[data-action=undo]').disabled")
 assert tb('saveall').is_enabled()
 page.evaluate("document.querySelector('.CodeMirror').CodeMirror.setSelection({line:0,ch:2},{line:0,ch:5})")
 page.wait_for_function("!document.querySelector('[data-action=copy]').disabled")
 assert tb('cut').is_enabled()
 tb('undo').click();page.wait_for_function("!document.querySelector('[data-action=redo]').disabled")
 tb('redo').click();page.wait_for_function("!document.querySelector('[data-action=undo]').disabled")
 for id in ['allChars','indentGuide','wrap']:
  tb(id).click();assert tb(id).get_attribute('aria-pressed')=='true'
 page.wait_for_selector('.cm-wn-space');page.wait_for_selector('.cm-wn-indent');assert page.evaluate("document.querySelector('.CodeMirror').CodeMirror.getValue()")=='  one\n\ttwo'
 tb('docList').click();assert page.locator('#dock-documents').is_visible();page.locator('#dock-documents .wn-doc-entry').first.click();assert page.locator('#dock-documents').is_visible();tb('sidebar').click();tb('sidebar').click();assert page.locator('#dock-explorer').is_visible()
 page.locator('#theme').click();page.screenshot(path='/tmp/webnote014-dark.png');page.locator('#theme').click()
 for id in ['allChars','indentGuide','wrap']:tb(id).click();assert tb(id).get_attribute('aria-pressed')=='false'
 assert tb('record').is_enabled() and tb('syncV').is_disabled();print('Toolbar: dynamic undo/redo, selection, dirty state, toggles, document list and SVG theme OK',flush=True)
 page.evaluate("document.querySelector('.CodeMirror').CodeMirror.setValue('bonjour\\nmonde')");assert 'Modifié' in page.locator('#modified').inner_text();page.get_by_role('button',name='Nouveau',exact=True).click();assert page.locator('.tab').count()==2;page.locator('.tab').first.click();assert page.evaluate("document.querySelector('.CodeMirror').CodeMirror.getValue()")=='bonjour\nmonde'
 with tempfile.TemporaryDirectory() as td:
  f=Path(td)/'test.py';f.write_bytes(b'print("hello")\r\n');page.locator('#localFiles').set_input_files(str(f));page.wait_for_function("document.querySelector('#titleFile').textContent==='test.py'");assert page.locator('#eolStatus').inner_text()=='CRLF';assert page.evaluate("document.querySelector('.CodeMirror').CodeMirror.getOption('mode')")=='text/x-python'
  page.evaluate("""window.captured=null; URL.createObjectURL=b=>{window.captured=b;return 'blob:mock';}; HTMLAnchorElement.prototype.click=function(){};""")
  page.get_by_role('button',name='Fichier',exact=True).click();page.get_by_role('button',name='Télécharger une copie').click();assert page.evaluate('async()=>Array.from(new Uint8Array(await captured.arrayBuffer()))')==list(f.read_bytes())
 page.get_by_role('button',name='Langage',exact=True).click();page.get_by_role('button',name='J ›',exact=True).click();page.get_by_role('button',name='JavaScript',exact=True).click();page.evaluate("document.querySelector('.CodeMirror').CodeMirror.setValue('function example() {\\n  return 42;\\n}')");page.get_by_role('button',name='Recherche',exact=True).click();page.get_by_role('button',name='Signet ›',exact=True).click();page.get_by_role('button',name='Ajouter / retirer un signet',exact=True).click();assert page.locator('.bookmark').count()==1
 assert not errs,errs;assert page.locator('#boot').is_hidden();assert page.locator('#toolbar button').count()==32;page.screenshot(path='/tmp/webnote-preview.png');print('Local UI: tabs, syntax mode, CRLF byte round-trip, bookmarks OK',flush=True)
 nas=browser.new_page();nas.on('pageerror',lambda e:errs.append(str(e)))
 mock='''<script>window.mock={authorized:false,uploaded:false}; window.fetch=async (url,opt)=>{const j=x=>new Response(JSON.stringify(x),{headers:{'content-type':'application/json'}});if(url.includes('query.cgi'))return j({success:true,data:Object.fromEntries(['List','Download','Upload'].map(n=>['SYNO.FileStation.'+n,{path:'entry.cgi',minVersion:1,maxVersion:2}]))});if(!mock.authorized)return j({success:false,error:{code:119}});let api=opt.body.get('api'),method=opt.body.get('method');if(api.endsWith('Download'))return new Response('hello NAS\\n',{headers:{'content-type':'application/octet-stream','content-disposition':'attachment; filename="demo.txt"'}});if(api.endsWith('Upload')){mock.uploaded=opt.body.get('file').name==='demo.txt';return j({success:mock.uploaded});}if(method==='list_share')return j({success:true,data:{shares:[{name:'Documents',path:'/Documents',isdir:true},{name:'Photos',path:'/Photos',isdir:true}],total:2}});if(opt.body.get('folder_path')==='/Photos')return j({success:true,data:{files:[{name:'photo.txt',path:'/Photos/photo.txt',isdir:false}],total:1}});return j({success:true,data:{files:[{name:'demo.txt',path:'/Documents/demo.txt',isdir:false,additional:{size:10}}],total:1}});};</script>'''
 nas.set_content(html(True).replace('<head>','<head>'+mock),wait_until='domcontentloaded');nas.wait_for_selector('#login:visible');nas.wait_for_timeout(200);assert nas.locator('#tree').inner_text()=='';nas.evaluate("mock.authorized=true; window.dispatchEvent(new Event('focus'))");nas.locator('.treeitem').filter(has_text='Documents').click(timeout=5000);nas.locator('.treeitem').filter(has_text='Photos').click();assert nas.locator('.treeitem').filter(has_text='demo.txt').is_visible();nas.locator('.treeitem').filter(has_text='photo.txt').wait_for(state='visible');nas.get_by_role('button',name='Replier Photos',exact=True).click();assert not nas.locator('.treeitem').filter(has_text='photo.txt').count();assert nas.locator('.treeitem').filter(has_text='demo.txt').is_visible();nas.get_by_role('button',name='demo.txt').click();nas.wait_for_function("document.querySelector('#titleFile').textContent==='demo.txt'");assert nas.evaluate("document.querySelector('.CodeMirror').CodeMirror.getValue()")=='hello NAS\n';nas.on('dialog',lambda d:d.accept());nas.get_by_role('button',name='Enregistrer',exact=True).click();nas.wait_for_function("document.querySelector('#toast').textContent.includes('Enregistré sur le NAS')");assert nas.evaluate('mock.uploaded');nas.evaluate("mock.authorized=false; window.dispatchEvent(new Event('focus'))");nas.wait_for_selector('#login:visible');assert not errs,errs;print('NAS simulated: authentication rejection, share listing, file read/write, session expiry OK',flush=True)
 browser.close()
