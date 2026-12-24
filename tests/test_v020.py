from pathlib import Path
import re, json, tempfile, hashlib
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1]/'web'
s=(root/'index.html').read_text()
s=re.sub(r'<script src="([^"]+)"></script>',lambda m:'<script>'+re.sub('</script','<\\/script',(root/m[1]).read_text(),flags=re.I)+'</script>',s)
s=re.sub(r'<link rel="stylesheet" href="([^"]+)">',lambda m:'<style>'+(root/m[1]).read_text()+'</style>',s)
# expose only functions within test harness (not shipped interface).
s=s.replace('initPanes();docks=WNDocks','window.test20={md5,digest,legacyEncode,legacyDecode,encodeText,decodeAs,allModes20,getPrefs:()=>prefs,getDocs:()=>docs};initPanes();docks=WNDocks')
mock='<script>window.testStorage={};Object.defineProperty(window,"localStorage",{value:{getItem:k=>window.testStorage[k]??null,setItem:(k,v)=>window.testStorage[k]=String(v),removeItem:k=>delete window.testStorage[k]}});</script>'
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage']);p=b.new_page(viewport={'width':1450,'height':950});p.set_default_timeout(5000);errs=[];p.on('pageerror',lambda e:errs.append(str(e)));p.set_content(mock+s,wait_until='domcontentloaded');p.wait_for_selector('#boot',state='hidden');assert not errs,errs
 def click(n):p.get_by_role('button',name=n,exact=True).click()
 def tb(n):p.locator('#toolbar [data-action="'+n+'"]').click()
 def menu(n,*names):
  click(n)
  for v in names:
   p.get_by_role('button',name=v,exact=True).click()
 def val():return p.evaluate('document.querySelector(".CodeMirror").CodeMirror.getValue()')
 assert p.locator('#menus .menu>button').count()==11
 # MD5/CRC and encoding roundtrip, including legacy non-ASCII and unsupported conversion.
 for t in ['', 'abc','a'*1000,'été 日本語']:
  assert p.evaluate('(t)=>test20.md5(new TextEncoder().encode(t))',t)==hashlib.md5(t.encode()).hexdigest()
 assert p.evaluate('async()=>await test20.digest("CRC32",new TextEncoder().encode("123456789"))')=='cbf43926'
 for enc,py,t in [('Windows-1252','cp1252','€ café'),('Windows-1251','cp1251','Привет'),('OEM 437','cp437','Çüé'),('ISO-8859-15','iso8859_15','€œ'),('Shift-JIS (CP932)','cp932','日本語'),('EUC-JP','euc_jp','日本語'),('GBK','gbk','中文'),('BIG5','big5','中文'),('CP949 (EUC-KR étendu)','cp949','한국어')]:
  expected=list(t.encode(py));assert p.evaluate('([t,e])=>Array.from(test20.legacyEncode(t,e))',[t,enc])==expected,(enc,expected);assert p.evaluate('([a,e])=>test20.legacyDecode(Uint8Array.from(a),e)',[expected,enc])==t
 assert p.evaluate('()=>{try{test20.legacyEncode("日本語","Windows-1252");return false}catch{return true}}')
 print('hash and encoding tests OK',flush=True)
 # preferences sections and effects
 menu('Paramètres','Préférences…');p.locator('.wn-prefs-nav button').filter(has_text='Marges et bordure').click();p.get_by_label('Afficher les numéros de ligne').uncheck();p.locator('.wn-prefs-nav button').filter(has_text='Nouveau document').click();p.get_by_label('Fin de ligne').select_option('CRLF');p.locator('.wn-prefs-nav button').filter(has_text='Recherche').click();p.locator('#searchTransparency').evaluate('e=>{e.value=45;e.dispatchEvent(new Event("input"))}');p.locator('.wn-prefs-nav button').filter(has_text='Général').click();p.screenshot(path='/tmp/webnote020-preferences.png');p.locator('#modalButtons .primary').click();p.wait_for_selector('#modal',state='hidden');assert p.evaluate('test20.getPrefs().numbers')==False;assert p.evaluate('document.querySelector(".CodeMirror").CodeMirror.getOption("lineNumbers")')==False;tb('new');assert p.locator('#eolStatus').inner_text()=='CRLF'
 # doc menu and checked active
 click('Documents');assert p.locator('.dropdown:visible button[data-action^="doc:"]').count()==2;assert p.locator('.dropdown:visible button[data-checked=true]').count()==1;p.locator('.dropdown:visible button[data-action="doc:0"]').click()
 # language submenu
 menu('Langage','J ›','JavaScript');assert p.evaluate('document.querySelector(".CodeMirror").CodeMirror.getOption("mode")')=='javascript'
 # encoding reinterpret and convert, refusal on dirty
 with tempfile.TemporaryDirectory() as td:
  f=Path(td)/'sample.txt';f.write_bytes('Привет'.encode('cp1251'));p.locator('#localFiles').set_input_files(str(f));p.wait_for_function("document.querySelector('#titleFile').textContent==='sample.txt'");menu('Encodage','Codage de caractères ›','Cyrillique ›','Windows-1251');p.wait_for_function("document.querySelector('#encodingStatus').textContent==='Windows-1251'");assert val()=='Привет';menu('Encodage','Convertir en UTF-8');assert p.locator('#encodingStatus').inner_text()=='UTF-8';p.evaluate("window.captured=null; URL.createObjectURL=b=>{window.captured=b;return 'blob:mock'};HTMLAnchorElement.prototype.click=function(){};");menu('Fichier','Télécharger une copie');assert p.evaluate('async()=>Array.from(new Uint8Array(await captured.arrayBuffer()))')==list('Привет'.encode());menu('Encodage','Convertir en ANSI');assert p.locator('#encodingStatus').inner_text()=='UTF-8'
 print('preferences, dynamic menus, reinterpretation and conversion OK',flush=True)
 # search result and new keyboard nav
 p.evaluate("document.querySelector('.CodeMirror').CodeMirror.setValue('one two one\\nthree one')");tb('find');p.locator('#srquery').fill('one');p.locator('#srAll').click();assert p.locator('#dock-results').is_visible();p.locator('#srClose').click();p.keyboard.press('F4');assert p.evaluate("document.querySelector('.CodeMirror').CodeMirror.getSelection()")=='one'
 menu('Affichage','Résumé…');assert 'Mots' in p.locator('#modalBody').inner_text() and 'Lignes' in p.locator('#modalBody').inner_text();p.locator('#modalButtons .primary').click();assert not errs,errs
 print('search and view OK',flush=True);b.close()
