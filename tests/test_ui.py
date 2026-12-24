import json, tempfile, pathlib, threading, functools, http.server
from playwright.sync_api import sync_playwright
root=pathlib.Path(__file__).resolve().parents[1]
class H(http.server.SimpleHTTPRequestHandler):
 def __init__(self,*a,**kw):super().__init__(*a,directory=str(root/'web'),**kw)
 def translate_path(self,p):return super().translate_path(p.replace('/webman/3rdparty/WebNotePP/','/',1))
 def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),H);threading.Thread(target=srv.serve_forever,daemon=True).start();base=f'http://127.0.0.1:{srv.server_port}'
with sync_playwright() as pw:
 browser=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage'])
 page=browser.new_page(viewport={'width':1400,'height':900},accept_downloads=True);errs=[];page.on('pageerror',lambda e:errs.append(str(e)))
 page.goto(base+'/index.html');page.wait_for_selector('.CodeMirror');page.evaluate("document.querySelector('.CodeMirror').CodeMirror.setValue('bonjour\\nmonde')");assert 'Modifié' in page.locator('#modified').inner_text();page.get_by_role('button',name='Nouveau',exact=True).click();assert page.locator('.tab').count()==2;page.locator('.tab').first.click();assert page.evaluate("document.querySelector('.CodeMirror').CodeMirror.getValue()")=='bonjour\nmonde';
 with tempfile.TemporaryDirectory() as td:
  f=pathlib.Path(td)/'test.py';f.write_bytes(b'print("hello")\r\n');page.locator('#localFiles').set_input_files(str(f));page.wait_for_function("document.querySelector('#titleFile').textContent==='test.py'");assert page.locator('#eolStatus').inner_text()=='CRLF';assert page.evaluate("document.querySelector('.CodeMirror').CodeMirror.getOption('mode')")=='text/x-python';
  page.get_by_role('button',name='Fichier',exact=True).click();
  with page.expect_download() as di:page.get_by_role('button',name='Télécharger une copie').click()
  out=pathlib.Path(td)/'out';di.value.save_as(out);assert out.read_bytes()==f.read_bytes()
 page.get_by_role('button',name='Langage',exact=True).click();page.get_by_role('button',name='JavaScript',exact=True).click();page.evaluate("document.querySelector('.CodeMirror').CodeMirror.setValue('function example() {\\n  return 42;\\n}')");page.get_by_role('button',name='Recherche',exact=True).click();page.get_by_role('button',name='Ajouter / retirer un signet',exact=True).click();assert page.locator('.bookmark').count()==1
 page.screenshot(path='/tmp/webnote-preview.png');print('Local UI: tabs, syntax mode, CRLF round-trip, downloads, bookmarks OK',flush=True)
 # Simulate File Station under same origin, including denial before login.
 nas=browser.new_page();nas.on('pageerror',lambda e:errs.append(str(e)));state={'authorized':False,'uploaded':False}
 def route(r):
  req=r.request;u=req.url
  if 'query.cgi' in u:
   data={name:{'path':'entry.cgi','minVersion':1,'maxVersion':2} for name in ['SYNO.FileStation.List','SYNO.FileStation.Download','SYNO.FileStation.Upload']};r.fulfill(json={'success':True,'data':data});return
  body=req.post_data or ''
  if not state['authorized']:r.fulfill(json={'success':False,'error':{'code':119}});return
  if 'FileStation.Download' in body:r.fulfill(status=200,body=b'hello NAS\n',headers={'content-type':'application/octet-stream','content-disposition':'attachment; filename="demo.txt"'});return
  if 'FileStation.Upload' in body:assert 'name="file"' in body and 'demo.txt' in body;state['uploaded']=True;r.fulfill(json={'success':True});return
  if 'list_share' in body:r.fulfill(json={'success':True,'data':{'shares':[{'name':'Documents','path':'/Documents','isdir':True}],'total':1}});return
  r.fulfill(json={'success':True,'data':{'files':[{'name':'demo.txt','path':'/Documents/demo.txt','isdir':False,'additional':{'size':10}}],'total':1}})
 nas.route('**/webapi/**',route);nas.goto(base+'/webman/3rdparty/WebNotePP/index.html');nas.wait_for_selector('#login:visible');nas.wait_for_timeout(300);assert nas.locator('#tree').inner_text()=='';state['authorized']=True;nas.evaluate("window.dispatchEvent(new Event('focus'))");nas.locator('.treeitem').filter(has_text='Documents').click(timeout=5000);nas.get_by_role('button',name='demo.txt').click();nas.wait_for_function("document.querySelector('#titleFile').textContent==='demo.txt'");assert nas.evaluate("document.querySelector('.CodeMirror').CodeMirror.getValue()")=='hello NAS\n';nas.on('dialog',lambda d:d.accept());nas.get_by_role('button',name='Enregistrer',exact=True).click();nas.wait_for_function("document.querySelector('#toast').textContent.includes('Enregistré sur le NAS')");assert state['uploaded'];state['authorized']=False;nas.evaluate("window.dispatchEvent(new Event('focus'))");nas.wait_for_selector('#login:visible');assert not errs,errs;print('NAS simulated: authentication rejection, share listing, file read/write, session expiry OK',flush=True)
 browser.close()
srv.shutdown()
