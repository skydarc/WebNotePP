"""Exercise locale switching in place, nested hex menu and binary navigation."""
from pathlib import Path
import re,tempfile
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1]/'web'
s=(root/'index.html').read_text()
s=re.sub(r'<script src="([^"]+)"></script>',lambda m:'<script>'+re.sub('</script','<\\/script',(root/m[1]).read_text(),flags=re.I)+'</script>',s)
s=re.sub(r'<link rel="stylesheet" href="([^"]+)">',lambda m:'<style>'+(root/m[1]).read_text()+'</style>',s)
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage']);p=b.new_page(viewport={'width':1400,'height':900});errs=[];p.on('pageerror',lambda e:errs.append(str(e)));p.set_content(s);p.wait_for_selector('#boot',state='hidden')
 p.evaluate("document.querySelector('.CodeMirror').CodeMirror.setValue('unmodified name and content')")
 cases=[('en','File','Settings','Preferences…','Tools','Hex editor','Find','OK'),('de','Datei','Einstellungen','Optionen…','Werkzeuge','Hex-Editor','Suchen','OK'),('es','Archivo','Configuración','Preferencias…','Herramientas','Editor hexadecimal','Buscar','Aceptar'),('it','File','Impostazioni','Preferenze…','Strumenti','Editor esadecimale','Cerca','OK'),('fr','Fichier','Paramètres','Préférences…','Outils','Éditeur hexadécimal','Rechercher','Valider')]
 cur=('Paramètres','Préférences…','Valider')
 for lang,file,settings,pref,tools,hexmenu,find,ok in cases:
  p.get_by_role('button',name=cur[0],exact=True).click();p.get_by_role('button',name=cur[1],exact=True).click();p.locator('#modal select').select_option(lang);p.locator('#modalButtons .primary').click();p.wait_for_selector('#modal',state='hidden');assert p.locator('html').get_attribute('lang')==lang
  assert p.locator('#menus .menu>button').first.inner_text()==file
  assert p.locator('#toolbar button[data-action=find]').get_attribute('aria-label')==find
  assert p.evaluate("document.querySelector('.CodeMirror').CodeMirror.getValue()")=='unmodified name and content'
  assert p.locator('#menus .menu>button').count()==11
  p.get_by_role('button',name=tools,exact=True).click();p.get_by_role('button',name=hexmenu+' ›').click();assert p.locator('.subdropdown:visible').count()==1;p.keyboard.press('Escape');cur=(settings,pref,ok)
 # open a hex file, check a non-French locale and byte focus
 with tempfile.TemporaryDirectory() as td:
  f=Path(td)/'sample.bin';f.write_bytes(b'\x00\xff\x41');p.locator('#localFiles').set_input_files(str(f));p.wait_for_selector('.hexpane:visible');p.get_by_role('button',name='Paramètres',exact=True).click();p.get_by_role('button',name='Préférences…',exact=True).click();p.locator('#modal select').select_option('en');p.locator('#modalButtons .primary').click();p.wait_for_selector('#modal',state='hidden');x=p.locator('.hexpane:visible input').first;x.fill('11');assert p.locator('.hexpane:visible input').nth(1).evaluate('(el)=>el===document.activeElement');assert x.input_value()=='11'
 assert not errs,errs
 print('OK: 5 locales, editor contents preserved, translated toolbar, nested hex menu and byte focus in English');b.close()
