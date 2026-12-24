"""Modeless search window and SVG file badge regression tests."""
from pathlib import Path
import re, io
from playwright.sync_api import sync_playwright
from PIL import Image
root=Path(__file__).resolve().parents[1]/'web'
s=(root/'index.html').read_text()
s=re.sub(r'<script src="([^"]+)"></script>',lambda m:'<script>'+re.sub('</script','<\\/script',(root/m[1]).read_text(),flags=re.I)+'</script>',s)
s=re.sub(r'<link rel="stylesheet" href="([^"]+)">',lambda m:'<style>'+(root/m[1]).read_text()+'</style>',s)
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage']);p=b.new_page(viewport={'width':1400,'height':900});errs=[];p.on('pageerror',lambda e:errs.append(str(e)));p.set_content(s);p.wait_for_selector('#boot',state='hidden')
 p.evaluate('document.querySelector(".CodeMirror").CodeMirror.setValue("alpha beta alpha\\nsecond line")')
 p.locator('#toolbar [data-action=find]').click();d=p.locator('#searchDialog');p.locator('#srquery').fill('alpha');assert d.evaluate('e=>e.open&&!e.matches(":modal")')
 before=d.bounding_box();h=d.locator('.panelhead b').bounding_box();p.mouse.move(h['x']+20,h['y']+8);p.mouse.down();p.mouse.move(h['x']+140,h['y']+88,steps=8);p.mouse.up();after=d.bounding_box();assert abs(after['x']-before['x']-120)<2 and abs(after['y']-before['y']-80)<2,(before,after)
 p.locator('.CodeMirror-code').first.click(position={'x':40,'y':5});assert d.evaluate('e=>e.open&&e.classList.contains("srInactive")');p.wait_for_timeout(150);assert d.evaluate('e=>getComputedStyle(e).opacity')=='0.72';p.keyboard.press('End');p.keyboard.type('!');assert '!' in p.evaluate('document.querySelector(".CodeMirror").CodeMirror.getValue()')
 p.locator('#srquery').click();assert d.evaluate('e=>e.open&&!e.classList.contains("srInactive")');p.wait_for_timeout(150);assert d.evaluate('e=>getComputedStyle(e).opacity')=='1';assert p.locator('#srquery').input_value()=='alpha';p.locator('[data-tab=replace]').click();assert d.evaluate('e=>e.open');assert abs(d.bounding_box()['x']-after['x'])<2
 p.set_viewport_size({'width':650,'height':480});p.wait_for_timeout(100);r=d.bounding_box();assert r['x']>=7 and r['y']>=7 and r['x']+r['width']<=650 and r['y']+r['height']<=480,r
 p.set_viewport_size({'width':1400,'height':900});p.locator('#srquery').click();p.keyboard.press('Escape');assert not d.evaluate('e=>e.open');p.locator('#toolbar [data-action=find]').click();assert d.evaluate('e=>e.open&&!e.classList.contains("srInactive")');p.locator('#srClose').click()
 # Inspect the transparent reserve independently of the colored badge, using a pixel screenshot.
 for dark in [False,True]:
  p.evaluate('(dark)=>document.body.classList.toggle("dark",dark)',dark)
  for id,color in [('new','green'),('close','red'),('closeall','red')]:
   svg=p.locator(f'#toolbar [data-action={id}] svg');assert svg.locator('g[mask]').count()==1
   # Test the actual white/black mask with the badge hidden: a 2px clearance around the badge.
   svg.locator(f'path.{color}').evaluate("e=>e.style.visibility='hidden'");p.mouse.move(900,70)
   im=Image.open(io.BytesIO(svg.screenshot())).convert('RGB');bg=im.getpixel((19,19));
   im.save(f"/tmp/wn18-{id}-{dark}.png")
   for y in range(11 if color=='green' else 12,20):
    for x in range(10 if color=='green' else 11,20):
     assert im.getpixel((x,y))==bg,(id,dark,x,y,im.getpixel((x,y)),bg)
   svg.locator(f'path.{color}').evaluate("e=>e.style.visibility=''")
 p.screenshot(path='/tmp/webnote018.png');assert not errs,errs;print('OK: floating drag, click-through, opacity/focus, editing, Escape, resize, mask pixel checks in both themes');b.close()
