from pathlib import Path
import os,json,mimetypes
from playwright.sync_api import sync_playwright
base=Path(__file__).parent
web=base.parent/'web'
mock=(base/'test_v040.py').read_text().split("mock=r'''")[1].split("'''")[0]
mock=mock[mock.index('window.SYNO='):]+";fs40.set('/Documents/a.php',new TextEncoder().encode('php'));"
config=json.loads((web/'config').read_text())
module=config['FileStation-0409.js']['SYNO.WebNotePP.Application']
assert module['hidden'] and module['fb_extern'][0]['dbclick']
assert sum(1 for m in config.values() for a in m.values() if isinstance(a,dict) and a.get('type') in ['url','app'] and not a.get('hidden'))==1
desktop="""<body><a id="open" target="WebNoteTest" href="/webman/3rdparty/WebNotePP/start.html">Lancer</a><script>
window.user='alice';window._S=k=>k==='user'?user:'';window.SYNO={SDS:{JSLoad(n,cb){let s=document.createElement('script');s.src='/webman/3rdparty/WebNotePP/FileStation-0409.js';s.onload=cb;document.head.append(s)}}};
window.runFile=file=>SYNO.WebNotePP.launchFn([{path:'/Documents/'+file}]);window.check=(file,dbl)=>SYNO.WebNotePP.checkFn({},[{path:'/Documents/'+file}],dbl);
</script>"""
def serve(route):
 path=route.request.url.split('?')[0].split('#')[0].split('/')[-1]
 if path=='desk':return route.fulfill(content_type='text/html',body=desktop)
 name=route.request.url.split('/WebNotePP/')[-1].split('?')[0].split('#')[0]
 f=web/name
 if not f.is_file() or web.resolve() not in f.resolve().parents:return route.abort()
 body=f.read_bytes()
 if path=='index.html':body=body.replace(b'<head>',b'<head><script>'+mock.encode()+b'</script>')
 if path=='app-0409.js':body=body.replace(b'if(!NAS)window.wnReady?.();',b'window.api46={get docs(){return docs},get active(){return active},preferences20,applyLanguage,manager42,compare40,guardAccount49,useful42,prefs,checkSession};if(!NAS)window.wnReady?.();')
 route.fulfill(content_type=(mimetypes.guess_type(str(f))[0] or 'text/plain')+'; charset=utf-8',body=body)
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROMIUM','/usr/bin/chromium'),args=['--no-sandbox','--disable-dev-shm-usage'])
 ctx=b.new_context(locale='fr-FR',viewport={'width':1366,'height':768})
 ctx.set_default_timeout(6000);ctx.route('**/*',serve)
 errors=[]
 def setup(page):
  page.on('console',lambda msg: print(msg.text[:240],flush=True) if msg.type in ['error','warning'] else None)
  page.on('pageerror',lambda e:(errors.append(str(e)),print('ERROR',e,flush=True)))
 ctx.on('page',setup)
 d=ctx.new_page();d.goto('https://dsm.test/desk')
 with ctx.expect_page() as info:d.click('#open')
 p=info.value
 p.wait_for_url('**/index.html')
 p.wait_for_function('window.api46 && document.querySelector("#boot").hidden')
 assert d.evaluate("check('a.php',false)&&!check('a.php',true)")
 d.evaluate("runFile('a.php')")
 p.wait_for_function("api46.active?.name==='a.php'")
 p.evaluate("api46.active.doc.setValue('brouillon')")
 d.evaluate("runFile('a.php')")
 assert p.evaluate("api46.active.doc.getValue()")=='brouillon'
 print('OK shortcut, default and reused tab',flush=True)
 p.evaluate("api46.preferences20('Intégration DSM')")
 p.locator('.wn-prefs-panel select').select_option('desktop')
 p.get_by_label('Afficher « Ouvrir avec WebNote++ »').uncheck()
 p.get_by_label('Ouvrir les fichiers texte par double-clic').check()
 p.locator('#modalButtons .primary').click()
 p.wait_for_selector('#modal',state='hidden')
 assert d.evaluate("!check('a.php',false)&&check('a.php',true)&&!check('a.jpg',true)")
 assert d.evaluate("user='bob';check('a.php',false)&&!check('a.php',true)")
 with d.expect_event("framenavigated",predicate=lambda f:'wn=main' in f.url):
  d.evaluate("user='alice';runFile('a.php')")
 def editor():
  return next(f for f in d.frames if 'index.html' in f.url)
 editor().locator('.tab.active').filter(has_text='a.php').first.wait_for()
 f=editor()
 f.evaluate('api46.active.doc.setValue("essai")')
 d.evaluate("runFile('demo.txt')")
 f.locator('.tab.active').filter(has_text='demo.txt').first.wait_for()
 assert f.evaluate('api46.docs[0].doc.getValue()')=='essai'
 print('OK prefs, filtering, account isolation, embedded reuse',flush=True)
 d.mouse.move(260,80);d.mouse.down();d.mouse.move(300,120);d.mouse.up()
 assert d.evaluate("JSON.parse(localStorage['wn-rect46:alice']).y")>70
 d.evaluate("runFile('a.php')")
 f.locator('.tab.active').filter(has_text='a.php').first.wait_for()
 assert f.evaluate('api46.active.doc.getValue()')=='essai'
 assert not errors,errors
 print('OK move, geometry, preserved unsaved changes')
 rect=lambda:d.evaluate("document.body.lastElementChild.getBoundingClientRect().toJSON()")
 r=rect()
 def button(n):
  box=rect()
  d.mouse.click(box['right']-18-(2-n)*37,box['top']+16)
 button(0);assert rect()['height']==34
 button(0);assert rect()['height']==r['height']
 button(1);assert rect()['width']==1366
 button(1);assert rect()['width']==r['width']
 d.mouse.move(r['right']-3,r['bottom']-3);d.mouse.down();d.mouse.move(r['right']-104,r['bottom']-70);d.mouse.up()
 assert rect()['width']<r['width']-50
 size=rect()

 d.once('dialog',lambda a:a.dismiss())
 button(2);assert not f.is_detached()
 print('OK minimize, maximize, resize, cancel close',flush=True)
 with ctx.expect_page() as info:d.click('#open')
 other=info.value
 if not other.is_closed():other.wait_for_event('close')
 assert f.evaluate('api46.active.doc.getValue()')=='essai'
 print('OK DSM shortcut, existing embedded document',flush=True)
 d.evaluate("localStorage['wn-dsm46:alice']=JSON.stringify({dsmMode:'desktop',dsmReuse:false,dsmMax:true})")
 with d.expect_event("framenavigated",predicate=lambda h:'?wn=' in h.url and 'wn=main' not in h.url):
  d.evaluate("runFile('demo.txt')")
 latest=d.frames[-1]
 latest.locator('.tab.active').filter(has_text='demo.txt').first.wait_for()
 assert latest.evaluate('api46.docs.length')==1
 assert rect()['width']==1366
 assert f.evaluate('api46.active.doc.getValue()')=='essai'
 assert not errors,errors
 print('OK separate windows, launch maximized, independent documents')
 b.close()
