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
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage']);p=b.new_page(viewport={'width':1400,'height':900});errs=[];p.on('pageerror',lambda e:errs.append(str(e)));p.set_content(html());p.wait_for_selector('#boot',state='hidden');
 def tb(n):return p.locator('#toolbar button[data-action="'+n+'"]')
 def menu(n,action):
  p.get_by_role('button',name=n,exact=True).click()
  if n=='Affichage' and action in ['Vue haut / bas','Fermer la seconde vue']:p.get_by_role('button',name='Déplacer / cloner le document actuel ›',exact=True).click()
  p.get_by_role('button',name=action,exact=True).click()
 def edit(n,text):p.evaluate('(a)=>document.querySelectorAll(".CodeMirror")[a[0]].CodeMirror.setValue(a[1])',[n,text])
 def val(n):return p.evaluate('(n)=>document.querySelectorAll(".CodeMirror")[n].CodeMirror.getValue()',n)
 edit(0,'first');tb('new').click();edit(0,'second');tb('new').click();edit(0,'third');p.locator('#tabs .tab').nth(1).click(button='right');p.get_by_role('menuitem',name='Cloner dans l’autre vue').click();assert p.locator('.viewpane').nth(1).is_visible();assert val(1)=='second';edit(1,'linked');assert val(0)=='third';p.locator('#tabs .tab').nth(1).click();assert val(0)=='linked';edit(0,'linked twice');assert val(1)=='linked twice';assert tb('syncV').is_enabled();tb('syncV').click();assert tb('syncV').get_attribute('aria-pressed')=='true';menu('Affichage','Vue haut / bas');assert p.locator('#views').evaluate("el=>el.classList.contains('tb')");menu('Affichage','Fermer la seconde vue');assert not p.locator('.viewpane').nth(1).is_visible();p.on('dialog',lambda d:d.accept());p.locator('#tabs .tab').nth(1).click(button='right');p.get_by_role('menuitem',name='Fermer les onglets à droite').click();assert p.locator('#tabs .tab').count()==2
 # record and replay simple typing at a new position
 tb('new').click();tb('record').click();p.locator('#editor .CodeMirror textarea').focus();p.keyboard.type('abc');tb('stopRecord').click();assert val(0)=='abc';p.evaluate("document.querySelector('.CodeMirror').CodeMirror.setCursor(0,3)");tb('playRecord').click();assert val(0)=='abcabc',val(0)
 with tempfile.TemporaryDirectory() as td:
  f=Path(td)/'sample.bin';f.write_bytes(bytes([0,255,65,128,10,13,90,1]));p.locator('#localFiles').set_input_files(str(f));p.wait_for_selector('.hexpane:visible');assert p.locator('.hexpane:visible input').count()==8;assert p.locator('.hexpane:visible input').nth(1).input_value()=='FF';p.evaluate("window.captured=null; URL.createObjectURL=b=>{window.captured=b;return 'blob:mock'};HTMLAnchorElement.prototype.click=function(){};")
  menu('Fichier','Télécharger une copie');assert p.evaluate('async()=>Array.from(new Uint8Array(await captured.arrayBuffer()))')==list(f.read_bytes())
  p.locator('.hexpane:visible input').nth(1).fill('AB');menu('Fichier','Télécharger une copie');assert p.evaluate('async()=>Array.from(new Uint8Array(await captured.arrayBuffer()))')==[0,171,65,128,10,13,90,1]
  p.locator('.hexpane:visible').get_by_role('button',name='Annuler',exact=True).click();menu('Fichier','Télécharger une copie');assert p.evaluate('async()=>Array.from(new Uint8Array(await captured.arrayBuffer()))')==list(f.read_bytes())
  p.locator('.hexpane:visible').get_by_role('button',name='Insérer…',exact=True).click();p.locator('#modalBody input').nth(0).fill('2');p.locator('#modalBody input').nth(1).fill('DE AD');p.get_by_role('button',name='Valider',exact=True).click();p.wait_for_selector('#modal',state='hidden');menu('Fichier','Télécharger une copie');assert p.evaluate('async()=>Array.from(new Uint8Array(await captured.arrayBuffer()))')==[0,255,222,173,65,128,10,13,90,1];p.locator('.hexpane:visible').get_by_role('button',name='Annuler',exact=True).click();menu('Fichier','Télécharger une copie');assert p.evaluate('async()=>Array.from(new Uint8Array(await captured.arrayBuffer()))')==list(f.read_bytes())
  p.screenshot(path='/tmp/webnote015-hex.png')
 assert not errs,errs;print('OK: split, clone shared edits, orientation, tab closure, macro replay, binary round-trip, byte edit, insert and undo');b.close()
