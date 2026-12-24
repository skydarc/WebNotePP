"""Exercise the shared Find/Replace window against the real CodeMirror editor."""
from pathlib import Path
import re
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1]/'web'
s=(root/'index.html').read_text()
s=re.sub(r'<script src="([^"]+)"></script>',lambda m:'<script>'+re.sub('</script','<\\/script',(root/m[1]).read_text(),flags=re.I)+'</script>',s)
s=re.sub(r'<link rel="stylesheet" href="([^"]+)">',lambda m:'<style>'+(root/m[1]).read_text()+'</style>',s)
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage']);p=b.new_page(viewport={'width':1400,'height':900});errs=[];p.on('pageerror',lambda e:errs.append(str(e)));p.set_content(s);p.wait_for_selector('#boot',state='hidden')
 def edit(t):p.evaluate('(t)=>{let c=document.querySelector(".CodeMirror").CodeMirror;c.setValue(t);c.setCursor(0,0)}',t)
 def val():return p.evaluate('document.querySelector(".CodeMirror").CodeMirror.getValue()')
 def click(id):p.locator('#'+id).click()
 def tb(id):p.locator('#toolbar button[data-action='+id+']').click()
 def q(t):p.locator('#srquery').fill(t)
 def sel():return p.evaluate('document.querySelector(".CodeMirror").CodeMirror.getSelection()')
 edit('cat Cat cats\ncat dog\ncat');tb('find');q('cat');click('srCount');assert p.locator('#srStatus').inner_text()=='Occurrence(s) : 5';click('srwhole');click('srmatchCase');click('srCount');assert p.locator('#srStatus').inner_text()=='Occurrence(s) : 3';click('srNext');assert sel()=='cat';click('srNext');assert p.evaluate('document.querySelector(".CodeMirror").CodeMirror.getCursor("from").line')==1;click('srPrev');assert p.evaluate('document.querySelector(".CodeMirror").CodeMirror.getCursor("from").line')==0
 p.locator('[data-tab=replace]').click();assert p.locator('#srquery').input_value()=='cat';p.locator('#srreplacement').fill('fox');click('srReplaceAll');assert val()=='fox Cat cats\nfox dog\nfox';assert p.locator('#srStatus').inner_text()=='Remplacement(s) : 3';click('srClose');tb('undo');assert val()=='cat Cat cats\ncat dog\ncat'
 edit('abc 123\nabc 456');tb('replace');q('(abc) (\\d+)');p.locator('input[value=regex]').check();p.locator('#srwhole').uncheck();p.locator('#srreplacement').fill('$2-$1');click('srReplaceAll');assert val()=='123-abc\n456-abc';q('(');click('srNext');assert 'invalide' in p.locator('#srStatus').inner_text();click('srClose')
 edit('A\tB\nC');tb('find');q('\\tB\\n');p.locator('input[value=extended]').check();click('srCount');assert p.locator('#srStatus').inner_text()=='Occurrence(s) : 1';click('srClose')
 edit('one one\none');p.evaluate('document.querySelector(".CodeMirror").CodeMirror.setSelection({line:0,ch:0},{line:0,ch:7})');tb('replace');q('one');p.locator('input[value=normal]').check();click('srinSelection');p.locator('#srreplacement').fill('two');click('srReplaceAll');assert val()=='two two\none';click('srClose')
 edit('hit\nno\nhit');tb('find');q('hit');p.locator('[data-tab=mark]').click();click('srbookmarks');click('srMarkAll');assert p.locator('#srStatus').inner_text()=='Occurrence(s) : 2';assert p.evaluate('document.querySelector(".CodeMirror").CodeMirror.getAllMarks().length')>=2;click('srClear');click('srClose')
 tb('new');edit('hit next');tb('find');q('hit');click('srAllDocs');assert p.locator('#srResults .srResult').count()==3;click('srClose');p.locator('#srResults .srResult').first.dblclick();assert sel()=='hit'
 p.keyboard.press('Control+h');p.wait_for_selector('#searchDialog',state='visible');assert p.locator('[data-tab=replace]').get_attribute('aria-selected')=='true';p.screenshot(path='/tmp/webnote017-search.png');click('srClose')
 p.on('dialog',lambda d:d.accept());tb('replace');q('hit');p.locator('#srreplacement').fill('done');click('srReplaceDocs');assert p.locator('#srStatus').inner_text()=='Remplacement(s) : 3';click('srClose');assert 'done' in val()
 assert not errs,errs;print('OK: shared search/replace, case/word, directions, regex captures, extended, selection, undo, marks, all open docs, shortcuts');b.close()
