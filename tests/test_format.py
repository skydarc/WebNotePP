from pathlib import Path
from playwright.sync_api import sync_playwright
import re
root=Path(__file__).resolve().parents[1]/'web'
s=(root/'index.html').read_text()
s=re.sub(r'<script src="([^"]+)"></script>',lambda m:'<script>'+re.sub('</script','<\\/script',(root/m[1]).read_text(),flags=re.I)+'</script>',s)
s=re.sub(r'<link rel="stylesheet" href="([^"]+)">',lambda m:'<style>'+(root/m[1]).read_text()+'</style>',s)
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage']);p=b.new_page(viewport={'width':1400,'height':900});errs=[];p.on('pageerror',lambda e:errs.append(str(e)));p.set_content(s);p.wait_for_selector('#boot',state='hidden')
 # Exercise exact embedded engines in the browser, without network.
 p.add_script_tag(content=(root/'vendor/formatter/typescript.js').read_text());p.add_script_tag(content=(root/'vendor/formatter/postcss.js').read_text())
 def edit(s,mode='javascript'):p.evaluate('(a)=>{let e=document.querySelector("#editor .CodeMirror").CodeMirror;e.setOption("mode",a[1]);e.setValue(a[0]);e.clearHistory();}',[s,mode])
 def val():return p.evaluate('document.querySelector("#editor .CodeMirror").CodeMirror.getValue()')
 def fmt():p.get_by_role('button',name='Outils',exact=True).click();p.locator('[data-action="formatCode"]').click();p.wait_for_function("document.querySelector('#fmt-result')?.value.length > 0")
 original='function f(){if(a>0){return 1;}else{return 2;}}';edit(original);fmt();assert p.locator('#fmt-result').input_value().startswith('function f()\n{');assert val()==original
 p.locator('#fmt-tabs').uncheck();p.locator('#fmt-width').fill('2');p.locator('#fmt-brace').select_option('kr');p.wait_for_function("document.querySelector('#fmt-result').value.startsWith('function f() {')");result=p.locator('#fmt-result').input_value();assert '\n  if' in result,result
 p.get_by_role('button',name='Appliquer',exact=True).click();p.wait_for_timeout(250);assert val()==result,(repr(val()),repr(result),p.locator('#toast').inner_text()); p.locator('#toolbar [data-action=undo]').click();assert val()==original
 # Settings persisted by language during this session; cancel leaves contents unchanged.
 fmt();assert p.locator('#fmt-width').input_value()=='2';assert not p.locator('#fmt-tabs').is_checked();p.locator('#modal').get_by_role('button',name='Annuler',exact=True).click();assert val()==original
 # Real tab glyph per DOM node, both editors get state.
 edit('\t\t\tfoo\n \t\tbar');p.locator('#toolbar [data-action=allChars]').click();assert p.locator('#editor .cm-tab').count()==5;assert p.locator('#editor .cm-tab').first.evaluate('e=>getComputedStyle(e).backgroundImage').startswith('url(')
 # JSON numeric literals and duplicate keys are preserved, CSS custom property unchanged, HTML inline whitespace untouched.
 v=p.evaluate('''async()=>{let a=await WNFormat.format('{"x":12345678901234567890,"x":0}','json');let b=await WNFormat.format('a{--x: { a:b };color:red;}','css');let c=await WNFormat.format('<html>\\n<body>\\n<div class="a" id = "b">a <b>x</b> y</div>\\n</body>\\n</html>','html',{htmlAttrs:'lines'});let d=await WNFormat.format('const x = `line\\n  literal`; const r = /[{}]/g;','js');return [a,b,c,d]}''');assert '12345678901234567890' in v[0] and v[0].count('"x"')==2;assert '--x: { a:b }' in v[1];assert 'a <b>x</b> y' in v[2] and 'id = "b"' in v[2];assert '`line\n  literal`' in v[3] and '/[{}]/g' in v[3];assert not errs,errs
 # selection only
 edit('const x=1;\nconst y=2;');p.evaluate('document.querySelector("#editor .CodeMirror").CodeMirror.setSelection({line:1,ch:0},{line:1,ch:10})');fmt();assert p.locator('#fmt-scope').input_value()=='selection';p.get_by_role('button',name='Appliquer',exact=True).click();assert val().startswith('const x=1;\nconst y = 2;'),val();print('OK: formatter UI, live preview, options, one-step undo, selection, individual tabs, JS/CSS/JSON/HTML payload preservation');b.close()
