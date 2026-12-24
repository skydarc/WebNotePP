from pathlib import Path
import re
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1]/'web'
s=(root/'index.html').read_text()
s=re.sub(r'<script src="([^"]+)"></script>',lambda m:'<script>'+re.sub('</script','<\\/script',(root/m[1]).read_text(),flags=re.I)+'</script>',s)
s=re.sub(r'<link rel="stylesheet" href="([^"]+)">',lambda m:'<style>'+(root/m[1]).read_text()+'</style>',s)
mock='<script>window.testStorage={};Object.defineProperty(window,"localStorage",{value:{getItem:k=>window.testStorage[k]??null,setItem:(k,v)=>window.testStorage[k]=String(v),removeItem:k=>delete window.testStorage[k]}});</script>'
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage']);p=b.new_page(viewport={'width':1450,'height':950});p.set_default_timeout(5000);errs=[];p.on('pageerror',lambda e:errs.append(str(e)));p.set_content(mock+s,wait_until='domcontentloaded');p.wait_for_selector('#boot',state='hidden')
 def inspect():
  data=p.evaluate('''()=>Array.from(document.querySelectorAll('.dropdown:not([hidden])')).filter(d=>d.getClientRects().length).map(d=>{let rows=Array.from(d.children).flatMap(x=>x.matches('button')?[x]:x.matches('.subwrap')?[x.firstElementChild]:[]);let x=d.getBoundingClientRect().left;return {labels:rows.map(r=>r.querySelector('.menu-label').getBoundingClientRect().left-x),keys:rows.flatMap(r=>r.querySelector('kbd')?[r.querySelector('kbd').getBoundingClientRect().right-x]:[]),arrows:rows.flatMap(r=>r.querySelector('.menu-arrow')?[r.querySelector('.menu-arrow').getBoundingClientRect().right-x]:[]),overflow:d.scrollWidth-d.clientWidth,check:rows.filter(r=>r.dataset.checked==='true').length,disabled:rows.filter(r=>r.disabled).length}})''')
  assert data
  for d in data:
   for k in ['labels','keys','arrows']:
    assert not d[k] or max(d[k])-min(d[k])<1,(k,d)
   assert d['overflow']<=1,d
  return data
 names=p.locator('#menus .menu>button').all_text_contents()
 for n in names:
  p.locator('#menus .menu>button').get_by_text(n,exact=True).click() if False else p.locator('#menus .menu>button').filter(has_text=re.compile('^'+re.escape(n)+'$')).click()
  inspect();p.keyboard.press('Escape')
 p.get_by_role('button',name='Affichage',exact=True).click();data=inspect();assert data[0]['arrows'];p.get_by_role('button',name='Vues multiples ›',exact=True).click();data=inspect();assert data[-1]['disabled']>0;assert data[-1]['keys'];p.screenshot(path='/tmp/webnote022-menus.png');p.keyboard.press('Escape')
 p.get_by_role('button',name='Encodage',exact=True).click();p.get_by_role('button',name='Codage de caractères ›',exact=True).click();inspect();p.get_by_role('button',name='Cyrillique ›',exact=True).click();inspect();p.keyboard.press('Escape')
 p.locator('.viewtabs .tab').first.click(button='right');m=p.locator('.fs-context:visible');assert m.count()==1;assert len(set(m.locator('button').evaluate_all('(rs)=>rs.map(r=>getComputedStyle(r).paddingLeft)')))==1;p.keyboard.press('Escape');p.locator('header').click()
 p.locator('#theme').click();p.get_by_role('button',name='Affichage',exact=True).click();inspect();p.keyboard.press('Escape')
 p.set_viewport_size({'width':520,'height':700});p.get_by_role('button',name='Affichage',exact=True).click();inspect();p.keyboard.press('Escape')
 assert not errs,errs;print('All main menus: label, shortcut, arrow alignment; nested menus; contextual menu; dark theme; narrow viewport OK');b.close()
