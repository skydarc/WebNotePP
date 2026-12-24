from pathlib import Path
exec((Path(__file__).parent/'test_v046.py').read_text().split('with sync_playwright() as pw:')[0])
import re
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROMIUM','/usr/bin/chromium'),args=['--no-sandbox','--disable-dev-shm-usage'])
 ctx=b.new_context(locale='fr-FR',viewport={'width':1366,'height':768})
 ctx.set_default_timeout(5000);ctx.route('**/*',serve)
 p=ctx.new_page();errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
 p.goto('https://dsm.test/webman/3rdparty/WebNotePP/index.html')
 p.wait_for_function('window.api46 && document.querySelector("#boot").hidden')
 assert p.locator('body>header').count()==0
 assert p.locator('#menuRow').bounding_box()['y']==0
 assert p.title().endswith(' - WebNote++')
 assert p.locator('#toolbar .separator + #theme:last-child').count()==1
 assert p.locator('#connection').get_attribute('data-state')=='online'
 assert p.locator('#connection').bounding_box()['x']>1100
 def grab(label):
  if os.getenv('SNAPSHOTS'):p.screenshot(path='/tmp/'+label+'.png',clip=dict(x=0,y=0,width=p.viewport_size['width'],height=122))
 assert p.locator('#theme g').evaluate_all("groups=>groups.map(g=>getComputedStyle(g).display)") == ['inline','none']
 grab('clair')
 p.locator('#theme').click()
 assert p.locator('body.dark #theme .sun48').is_visible()
 assert p.locator('#theme g').evaluate_all("groups=>groups.map(g=>getComputedStyle(g).display)") == ['none','inline']
 p.evaluate("api46.active.doc.setValue('Modifié')")
 p.wait_for_function("document.title.startsWith('*')")
 p.wait_for_selector('#connection[data-state=pending]')
 grab('sombre')
 p.wait_for_selector('#connection[data-state=online]',timeout=9000)
 assert 'Synchronisé' in p.locator('#session').inner_text()
 for width in [1024,980,840,720,420]:
  p.set_viewport_size({'width':width,'height':630})
  assert p.locator('#shortSession').is_visible()==(width<=980)
  assert p.locator('#connection').bounding_box()['x']>=p.locator('#menus').bounding_box()['width']
  assert p.locator('#connection').get_attribute('title')==p.locator('#session').text_content()
  if width==840:grab('compact')
 p.evaluate("window.fetch=async()=>new Response('',{status:403});window.dispatchEvent(new Event('focus'))")
 p.wait_for_selector('#connection[data-state=offline] #login')
 grab('offline')
 assert not errors,errors
 print('OK header removed, menu, theme, title, sync, narrow layout and reconnect')
 b.close()
