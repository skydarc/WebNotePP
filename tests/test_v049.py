from pathlib import Path
exec((Path(__file__).parent/'test_v046.py').read_text().split('with sync_playwright() as pw:')[0])
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROMIUM','/usr/bin/chromium'),args=['--no-sandbox'])
 for locale in ['en-US','fr-FR']:
  ctx=b.new_context(locale=locale)
  ctx.route('**/*',serve)
  p=ctx.new_page()
  errors=[]
  p.on('pageerror',lambda e: errors.append(str(e)))
  p.add_init_script("""window.who='alice';window._S=k=>k==='user'?window.who:'';window.blocks=[];document.addEventListener('securitypolicyviolation',e=>blocks.push(e.violatedDirective))""")
  p.goto('https://dsm.test/webman/3rdparty/WebNotePP/index.html')
  p.locator('#connection[data-state=online]').wait_for(timeout=5000)
  assert p.evaluate("window.wnLanguage")==locale[:2]
  p.evaluate("api46.preferences20()")
  for btn in p.locator('.wn-prefs-nav button').all():
   btn.click()
   if locale=='en-US':
    assert not any(w in p.locator('.wn-prefs-panel').inner_text() for w in ['Réglages','en clair','Agrandir','Ouvrir','Conserver les','brouillons'])
  p.locator('.wn-prefs-nav button').get_by_text('Sessions',exact=True).click(timeout=1500)
  p.locator('.wn-prefs-panel input[type=checkbox]').last.uncheck()
  p.locator('#modalButtons .primary').click()
  p.locator('#modal').wait_for(state='hidden')
  assert p.evaluate("!api46.useful42({dirty:true}) && !!api46.useful42({path:'/Documents/ok.txt'})")
  p.evaluate('api46.manager42()')
  assert ('Recent sessions' if locale=='en-US' else 'Sessions récentes') in p.locator('#sessions42').inner_text()
  p.evaluate("document.querySelector('#sessions42').close();api46.compare40()")
  print(locale,p.locator('#wnCompare40').inner_text()[:240],flush=True)
  p.evaluate("document.querySelector('#wnCompare40').close();api46.applyLanguage(wnLanguage==='fr'?'en':'fr')")
  assert p.locator('#menus button').first.inner_text()==('Fichier' if locale=='en-US' else 'File')
  p.evaluate("api46.active.doc.setValue('keep draft');window.who='bob';api46.checkSession()")
  p.locator('#connection[data-state=offline]').wait_for(timeout=5000)
  assert p.evaluate("api46.active.doc.getValue()")=='keep draft'
  assert not p.evaluate('blocks'),p.evaluate('blocks')
  assert not errors,errors
  ctx.close()
 print('OK translations, preferences, session exclusions, account change, CSP')
 b.close()
