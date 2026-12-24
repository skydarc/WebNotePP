from pathlib import Path
exec((Path(__file__).parent/'test_v046.py').read_text().split('with sync_playwright() as pw:')[0])
assert module['allowMultiInstance'] and module['appWindow'] in module['depend']
desktop+="""
<div id="bar"></div>
<script>
const classes={},instances=[];
window.Ext={define(n,v){classes[n]=v},ns(){}};
SYNO.SDS.AppLaunch=function(id,info){
 let instance=classes[id], win=classes[instance.appWindowName],events={};
 let w={...win,on(n,f){events[n]=f},show(){this.frame.hidden=false;events.show()},toFront(){events.activate()},
 callParent(args){
  if(this.frame)return;
  const cfg=args[0],entry=document.createElement('button'),f=document.createElement('iframe');
  this.setTitle=label=>entry.innerHTML=label;this.frame=f;this.cfg=cfg;entry.textContent=cfg.title;entry.onclick=()=>{this.show();this.toFront()};
  Object.assign(f,cfg.items[0].autoEl);document.body.appendChild(f);
  document.getElementById('bar').appendChild(entry);
  this.close=()=>{if(events.beforeclose()===false)return;f.remove();entry.remove();events.destroy()};
 }};
 try{win.constructor.call(w,{})}catch(e){window.failure=e.stack;throw e;}instances.push(w);events.afterrender();w.onOpen(info);
};
</script>"""
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROMIUM','/usr/bin/chromium'),args=['--no-sandbox','--disable-dev-shm-usage'])
 ctx=b.new_context(locale='fr-FR',);ctx.set_default_timeout(6000);ctx.route('**/*',serve)
 d=ctx.new_page();errors=[];d.on('pageerror',lambda e: errors.append(str(e)))
 d.goto('https://dsm.test/desk')
 d.evaluate("""()=>new Promise(resolve=>{localStorage['wn-dsm46:alice']=JSON.stringify({dsmMode:'desktop',dsmReuse:false});SYNO.SDS.JSLoad('',resolve)})""")
 d.evaluate("runFile('a.php');runFile('demo.txt')")
 d.wait_for_function("frames[0]?.api46?.active?.name==='a.php'&&frames[1]?.api46?.active?.name==='demo.txt'")
 assert d.locator('#bar button').count()==2
 d.wait_for_function("document.querySelector('#bar button').textContent.endsWith(' - WebNote++')")
 assert d.evaluate("instances.every(w=>w.cfg.minimizable&&w.cfg.maximizable&&w.cfg.resizable&&w.cfg.closable)")
 d.evaluate("frames[0].api46.active.doc.setValue('brouillon');instances[0].frame.hidden=true")
 d.locator('#bar button').first.click()
 d.wait_for_function("document.querySelector('#bar button').textContent==='*a.php - WebNote++'")
 assert d.evaluate("!instances[0].frame.hidden")
 d.evaluate("localStorage['wn-dsm46:alice']=JSON.stringify({dsmMode:'desktop',dsmReuse:true});runFile('demo.txt')")
 d.wait_for_function("frames[0].api46.docs.length===2")
 assert d.evaluate("frames[0].api46.docs[0].doc.getValue()")== 'brouillon'
 d.once('dialog',lambda a:a.dismiss());d.evaluate('instances[0].close()')
 assert d.locator('#bar button').count()==2
 d.wait_for_function("document.querySelector('#bar button').textContent.endsWith(' - WebNote++')")
 d.evaluate('instances[1].close()')
 assert d.locator('#bar button').count()==1
 assert not errors,errors
 print('OK simulated DSM AppLaunch, native controls requested, independent instances, reuse, close and restore')
 b.close()
