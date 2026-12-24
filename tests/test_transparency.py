"""Check slider, cancellation, default, focus behavior, and storage via simulated localStorage."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import re,json
root=Path(__file__).resolve().parents[1]/'web'
s=(root/'index.html').read_text()
s=re.sub(r'<script src="([^"]+)"></script>',lambda m:'<script>'+re.sub('</script','<\\/script',(root/m[1]).read_text(),flags=re.I)+'</script>',s)
s=re.sub(r'<link rel="stylesheet" href="([^"]+)">',lambda m:'<style>'+(root/m[1]).read_text()+'</style>',s)
def page_content(storage):
 return '<script>window.testStorage='+json.dumps(storage)+';Object.defineProperty(window,"localStorage",{value:{getItem:k=>window.testStorage[k]??null,setItem:(k,v)=>window.testStorage[k]=String(v)}});</script>'+s
with sync_playwright() as pw:
  b=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage']);p=b.new_page(viewport={'width':1400,'height':900});errs=[];p.on('pageerror',lambda e:errs.append(str(e)))
  p.set_content(page_content({}));p.wait_for_selector('#boot',state='hidden')
  def prefs():
   p.get_by_role('button',name='Paramètres',exact=True).click();p.get_by_role('button',name='Préférences…',exact=True).click();p.locator('.wn-prefs-nav button').filter(has_text='Recherche').click();return p.locator('#searchTransparency')
  def setval(r,n):r.evaluate('(e,n)=>{e.value=n;e.dispatchEvent(new Event("input",{bubbles:true}));}',n)
  def check(n):
   p.locator('#toolbar [data-action=find]').click();d=p.locator('#searchDialog');p.locator('.CodeMirror-code').first.click(position={'x':40,'y':5});p.wait_for_timeout(180);assert abs(float(d.evaluate('e=>getComputedStyle(e).opacity'))-(100-n)/100)<0.001
   p.locator('#srquery').click();p.wait_for_timeout(180);assert d.evaluate('e=>getComputedStyle(e).opacity')=='1';p.locator('#srClose').click()
  r=prefs();assert r.input_value()=='28';setval(r,45);assert p.locator('.searchTransparencyControls output').inner_text()=='45 %';assert p.locator('.searchTransparencySample span').evaluate('e=>e.style.opacity')=='0.55';p.locator('#modal').get_by_role('button',name='Annuler',exact=True).click();check(28)
  r=prefs();setval(r,45);p.locator('#modalButtons .primary').click();check(45);assert p.evaluate('localStorage.getItem("wn-search-transparency")')=='45'
  storage=p.evaluate("window.testStorage");p.set_content(page_content(storage));p.wait_for_selector('#boot',state='hidden');check(45);r=prefs();assert r.input_value()=='45';setval(r,0);p.locator('#modalButtons .primary').click();check(0)
  r=prefs();p.get_by_role('button',name='Par défaut',exact=True).click();assert r.input_value()=='28';p.locator('#modalButtons .primary').click();check(28);assert not errs,errs
  print('OK: transparency setting, preview, cancel, storage/reload, zero, reset and focus');b.close()

