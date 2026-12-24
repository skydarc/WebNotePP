import pathlib, threading, http.server, json
from playwright.sync_api import sync_playwright
root=pathlib.Path(__file__).resolve().parents[1]
class H(http.server.SimpleHTTPRequestHandler):
 def __init__(self,*a,**kw):super().__init__(*a,directory=str(root/'web'),**kw)
 def translate_path(self,p):return super().translate_path(p.replace('/webman/3rdparty/WebNotePP/','/',1))
 def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),H);threading.Thread(target=srv.serve_forever,daemon=True).start();base=f'http://127.0.0.1:{srv.server_port}/webman/3rdparty/WebNotePP/index.html'
from urllib.parse import parse_qs
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage']);p=b.new_page();errs=[];p.on('pageerror',lambda e:errs.append(str(e)));state={'auth':True,'missing':False,'downloads':[]}
 def route(r):
  if 'query.cgi' in r.request.url:
   r.fulfill(json={'success':True,'data':{n:{'path':'entry.cgi','minVersion':1,'maxVersion':2} for n in ['SYNO.FileStation.List','SYNO.FileStation.Download','SYNO.FileStation.Upload']}});return
  q=parse_qs(r.request.post_data or '');m=q.get('method',[''])[0]
  if not state['auth']:r.fulfill(json={'success':False,'error':{'code':119}});return
  if m=='download':
   path=json.loads(q['path'][0])[0];state['downloads'].append(path)
   if state['missing'] and path.endswith('b.bin'):r.fulfill(json={'success':False,'error':{'code':408}});return
   r.fulfill(status=200,body=b'\x00\xff\x42' if path.endswith('.bin') else b'first\nsecond\nthird\n',headers={'content-type':'application/octet-stream','content-disposition':'attachment; filename="file"'});return
  if m=='list_share':r.fulfill(json={'success':True,'data':{'shares':[{'name':'Documents','path':'/Documents','isdir':True}],'total':1}});return
  r.fulfill(json={'success':True,'data':{'files':[{'name':n,'path':'/Documents/'+n,'isdir':False} for n in ['a.txt','b.bin']],'total':2}})
 def static(r):
  from urllib.parse import urlsplit
  path=urlsplit(r.request.url).path.removeprefix('/webman/3rdparty/WebNotePP/')
  f=root/'web'/path
  if f.is_file():r.fulfill(path=f)
  else:r.fulfill(status=404,body='not found')
 p.route('**/*',static);p.route('**/webapi/**',route);base='https://webnote.test/webman/3rdparty/WebNotePP/index.html';p.goto(base);p.wait_for_selector('#boot',state='hidden');p.locator('#tree').get_by_role('button',name='Documents',exact=True).click();p.get_by_role('button',name='a.txt',exact=True).click();p.wait_for_function("document.querySelector('#titleFile').textContent==='a.txt'");p.evaluate("document.querySelector('#editor .CodeMirror').CodeMirror.setCursor(1,2)");p.get_by_role('button',name='b.bin',exact=True).click();p.wait_for_selector('.hextable');p.locator('.tab').filter(has_text='a.txt').click(button='right');p.get_by_role('menuitem',name='Cloner dans l’autre vue').click();p.locator('.tab').filter(has_text='a.txt').last.click(button='right');p.get_by_role('menuitem',name='Vue haut / bas').click();p.wait_for_timeout(400);snap=p.evaluate("JSON.parse(sessionStorage.getItem('webnotepp-workspace-v1'))");assert snap['split'] and snap['orientation']=='tb';assert any(f['name']=='a.txt' and 'first' in f['content'] for f in snap['files']);assert snap['current']==1
 p.reload();p.wait_for_selector('#boot',state='hidden');p.wait_for_function("Array.from(document.querySelectorAll('.tab')).filter(x=>x.textContent.includes('a.txt')).length===2");assert p.locator('#views').evaluate("e=>e.classList.contains('tb')");assert p.locator('#titleFile').inner_text()=='a.txt';assert p.locator('.tab').filter(has_text='b.bin').count()==1;assert p.locator('.tab').filter(has_text='a.txt').count()==2
 p.locator('.tab').filter(has_text='b.bin').locator('span').click();p.wait_for_selector('.hextable:visible');assert p.locator('[data-byte-offset="00000001"]').input_value()=='FF'
 state['auth']=False;state['downloads'].clear();p.reload();p.wait_for_selector('#login:visible');assert not state['downloads'];assert p.locator('.tab').filter(has_text='a.txt').count()==2
 state['auth']=True;p.evaluate("window.dispatchEvent(new Event('focus'))");p.wait_for_selector('#login',state='hidden');assert p.locator('.tab').filter(has_text='b.bin').count()==1;assert not state['downloads'];assert not errs,errs
 print('OK refresh, two files, cloned document, active tab, split orientation, binary bytes, cached content, authentication gating, offline recovery');b.close()
srv.shutdown()
