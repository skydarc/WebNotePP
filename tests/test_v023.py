from pathlib import Path
import re
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1]/'web'
s=(root/'index.html').read_text()
s=re.sub(r'<script src="([^"]+)"></script>',lambda m:'<script>'+re.sub('</script','<\\/script',(root/m[1]).read_text(),flags=re.I)+'</script>',s)
s=re.sub(r'<link rel="stylesheet" href="([^"]+)">',lambda m:'<style>'+(root/m[1]).read_text()+'</style>',s)
mock='<script>window.testStorage={};Object.defineProperty(window,"localStorage",{value:{getItem:k=>window.testStorage[k]??null,setItem:(k,v)=>window.testStorage[k]=String(v),removeItem:k=>delete window.testStorage[k]}});</script>'
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage']);p=b.new_page(viewport={'width':1400,'height':900});p.set_default_timeout(5000);errs=[];p.on('pageerror',lambda e:errs.append(str(e)));p.set_content(mock+s,wait_until='domcontentloaded');p.wait_for_selector('#boot',state='hidden')
 def menu(sub,action):
  p.get_by_role('button',name='Affichage',exact=True).click();p.get_by_role('button',name=sub+' ›',exact=True).click();
  if sub=='Onglet':p.get_by_role('button',name=('Navigation' if action.startswith('tabNav:') else 'Déplacement' if action.startswith('tabMove:') else 'Couleurs')+' ›',exact=True).click()
  p.locator('.dropdown:visible button[data-action="'+action+'"]').click()
 p.evaluate("document.querySelector('#editor .CodeMirror').CodeMirror.setValue('\\t\\tfoo \\u0000\\u200b\\u2028\\nbar')")
 menu('Symboles spéciaux','symbol:spaces');assert p.locator('#editor .cm-tab').count()==2;assert p.locator('#editor .cm-tab').first.evaluate('e=>getComputedStyle(e).backgroundImage').startswith('url(')
 assert not p.locator('#editor .CodeMirror').evaluate("e=>e.classList.contains('wn-show-eol')")
 menu('Symboles spéciaux','symbol:eol');assert p.locator('#editor .CodeMirror').evaluate("e=>e.classList.contains('wn-show-eol')")
 menu('Symboles spéciaux','symbol:nonprint');assert p.locator('#editor .wn-control-char:not(.wn-control-hidden)').all_text_contents()==['NUL'],p.locator('#editor .wn-control-char').evaluate_all('(x)=>x.map(y=>[y.textContent,y.className,y.title])')
 menu('Symboles spéciaux','symbol:unicode');assert 'U+200B' in p.locator('#editor .wn-control-char:not(.wn-control-hidden)').all_text_contents()
 menu('Symboles spéciaux','symbol:unicodeEol');assert 'LS' in p.locator('#editor .wn-control-char:not(.wn-control-hidden)').all_text_contents()
 assert p.locator('#toolbar [data-action=allChars]').get_attribute('aria-pressed')=='true'
 p.locator('#toolbar [data-action=allChars]').click();assert p.locator('#editor .wn-control-char:not(.wn-control-hidden)').count()==0
 p.evaluate("document.querySelector('#editor .CodeMirror').CodeMirror.setValue('hello '.repeat(400))")
 p.locator('#toolbar [data-action=wrap]').click();menu('Symboles spéciaux','symbol:wraps');p.wait_for_selector('#editor .wn-wrap-layer span',state='attached');assert p.locator('#editor .wn-wrap-layer span').count()>0
 p.locator('#toolbar [data-action=new]').click();p.locator('#toolbar [data-action=new]').click();names=p.locator('#tabs .tab>span').all_text_contents();assert len(names)==3
 menu('Onglet','tabNav:1');assert p.locator('#tabs .tab.active>span').inner_text()==names[0]
 menu('Onglet','tabColor:3');assert p.locator('#tabs .tab.active').get_attribute('data-tab-color')=='3'
 menu('Onglet','tabMove:last');assert p.locator('#tabs .tab>span').all_text_contents()==names[1:]+names[:1]
 p.keyboard.press('Control+PageUp');assert p.locator('#tabs .tab.active>span').inner_text()==names[2]
 menu('Onglet','tabNav:3');menu('Onglet','tabColor:0');assert p.locator('#tabs .tab.active').get_attribute('data-tab-color') is None
 p.get_by_role('button',name='Paramètres',exact=True).click();p.locator('.dropdown:visible button[data-action=preferences]').click();p.get_by_label('Taille de police de l’interface et des menus').select_option('14');p.locator('#modalButtons .primary').click();assert p.evaluate("getComputedStyle(document.documentElement).fontSize")=='14px';assert p.evaluate("JSON.parse(testStorage['wn-prefs-v2']).uiFont")=='14'
 p.get_by_role('button',name='Affichage',exact=True).click();p.get_by_role('button',name='Onglet ›',exact=True).click();p.screenshot(path='/tmp/webnote023-menu.png');assert not errs,errs
 print('Independent whitespace/EOL/control/wrap markers, tab navigation/reorder/colors, UI font setting OK');b.close()
