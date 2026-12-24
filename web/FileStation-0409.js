// Adaptateur File Station pour le menu contextuel uniquement.
(function (root) {

  var ns = root.SYNO = root.SYNO || {};
  var bridge = ns.WebNotePP = ns.WebNotePP || {};
  function ui49(fr,en){
    try {var lang=root.localStorage.getItem('wn-language')||root.navigator.language;
      if(/^en(-|$)/i.test(lang))return en;
    } catch(ignore){}
    return fr;
  }
  function status(stage) {
    try { root.localStorage.setItem('wn-fs-1032',JSON.stringify({stage:stage,time:Date.now()})); } catch(ignore) {}
  }
  status('Module chargé');
  function value(record, key) {
    return typeof record.get === 'function' ? record.get(key) :
      (record.data || record)[key];
  }
  function selected(records) {
    if (!records || records.length !== 1 || !records[0]) return '';
    var rec = records[0], path = value(rec, 'path');
    if (value(rec, 'isdir') || (rec.data && rec.data.isdir)) return '';
    if (typeof path !== 'string' || !/^\/[^/]+\/[^/]/.test(path) ||
        /[\x00-\x1f]|\/\/|\/$|\/(?:\.|\.\.)(?:\/|$)/.test(path)) return '';
    return path;
  }
  // DSM supplies the selection and indicates whether this is a double-click.
  function account(){
    try { var u=root._S && root._S('user'); return typeof u==='string'?u:''; } catch(e){return '';}
  }
  function options(){
    try {return JSON.parse(root.localStorage.getItem('wn-dsm46:'+account()))||{};} catch(e){return {};}
  }
  function textFile(path){
    var file=path.split('/').pop();
    return /\.(?:txt|log|md|markdown|csv|tsv|ini|conf|config|cfg|env|properties|toml|jsonc?|ya?ml|xml|xsl|svg|html?|xhtml|css|scss|less|php\d*|phtml|[cm]?js|jsx|tsx?|vue|svelte|sql|py|rb|pl|lua|sh|bash|zsh|bat|cmd|ps1|c|cpp|cc|h|hpp|cs|java|go|rs|ino|htaccess|gitignore)$/i.test(file)||/^(README|LICENSE|Makefile|Dockerfile)$/i.test(file);
  }
  bridge.checkFn = function (context, records, doubleClick) {
    var path=selected(records)||selected(context), p=options();
    var ok=!!path && (doubleClick===true ? p.dsmDouble===true && textFile(path) : p.dsmMenu!==false);
    status(ok?'Sélection acceptée':'Commande inactive');
    return ok;
  };
  var base='/webman/3rdparty/WebNotePP/index.html';
  var tabs=new Map(), windows=new Map(), live=new Set(), serial=0;
  function send(target,path){
    if(!target||target.closed)return false;
    try{
      if(target.location.pathname!==base)return false;
      if(path){
        if(target.wnOpen46)target.wnOpen46(path);
        else target.location.hash='open='+encodeURIComponent(path);
      }
      target.focus();
      return true;
    }catch(e){return false;}
  }
  function url(path,id){
    return base+(id?'?wn='+encodeURIComponent(id):'')+(path?'#open='+encodeURIComponent(path):'');
  }
  function unique(){return Date.now().toString(36)+'-'+(++serial);}
  function tab(path,source,p){
    var key=account();
    if(p.dsmReuse!==false && send(tabs.get(key),path))return true;
    if(source){tabs.set(key,source);return false;}
    var target=root.open(url(path,''),'_blank');
    if(target){tabs.set(key,target);target.focus();}
    else {status('Fenêtre bloquée');root.alert(ui49('Autorisez les fenêtres surgissantes pour ouvrir WebNote++.','Allow pop-ups to open WebNote++.'));}
    return !!target;
  }
  // An isolated window on the current desktop, without changing DSM styles or files.
  function desktop(path,p){
    var key=account(),old=windows.get(key);
    if(p.dsmReuse!==false && old && old.live()){
      old.raise(path);return true;
    }
    var doc=root.document,host=doc.createElement('div'),shadow=host.attachShadow({mode:'closed'});
    var slot=(Array.from(live).some(function(w){return w.owner===key&&w.slot==='main'&&w.live();})||p.dsmReuse===false)?unique():'main';
    var storage='wn-rect46:'+key;
    var box={x:Math.round(root.innerWidth*.07),y:64,w:Math.round(root.innerWidth*.86),h:Math.round(root.innerHeight*.8)};
    if(p.dsmRemember!==false)try{
      var saved=JSON.parse(root.localStorage.getItem(storage));
      if(saved&&['x','y','w','h'].every(function(k){return Number.isFinite(saved[k]);}))box=saved;
    }catch(e){}
    var full=p.dsmMax===true,mini=false,drag=null,closed=false;
    shadow.innerHTML='<style>:host{all:initial;position:fixed;display:block;z-index:20000;font:13px Arial,sans-serif;color:#203346}section{display:flex;flex-direction:column;height:100%;background:#fff;border-radius:6px;overflow:hidden;box-shadow:0 6px 26px #0005,0 0 0 1px #0002}header{display:flex;align-items:center;flex:none;height:34px;background:#f4f6fa;user-select:none;touch-action:none;cursor:move}strong{padding-left:12px;flex:1;min-width:0;overflow:hidden;white-space:nowrap;text-overflow:ellipsis}button{width:37px;height:34px;border:0;background:transparent;color:inherit;font:17px Arial;cursor:pointer}button:hover{background:#dce7f3}button:last-child:hover{background:#b53535;color:white}iframe{width:100%;min-height:0;flex:1;border:0}i{position:absolute;bottom:0;right:0;width:13px;height:13px;cursor:nwse-resize;touch-action:none;background:linear-gradient(135deg,transparent 58%,#8294a5 60%,transparent 68%,#8294a5 75%,transparent 80%)}[hidden]{display:none!important}</style><section><header><strong>WebNote++</strong><button title="Réduire">−</button><button title="Agrandir">□</button><button title="Fermer">×</button></header><iframe title="WebNote++"></iframe><i></i></section>';
    function glyph(button,shape){
      button.innerHTML='<svg style="pointer-events:none" width="16" height="16" viewBox="0 0 16 16" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2"><path d="'+shape+'"/></svg>';
      button.style.color='#90969c';button.style.lineHeight='0';button.setAttribute('aria-label',button.title);
    }
    var frame=shadow.querySelector('iframe'),head=shadow.querySelector('header'),grip=shadow.querySelector('i'),buttons=shadow.querySelectorAll('button');
    function layout(){
      var w=root.innerWidth,h=root.innerHeight,top=h>380?42:0;
      box.w=Math.min(w,Math.max(360,box.w));box.h=Math.min(h-top,Math.max(230,box.h));
      box.x=Math.max(0,Math.min(w-box.w,box.x));box.y=Math.max(top,Math.min(h-box.h,box.y));
      var cols=Math.max(1,Math.floor(w/253)),idx=Math.max(0,Array.from(live).filter(function(a){return a.mini();}).indexOf(item));
      var r=mini?{x:8+253*(idx%cols),y:top+4+38*Math.floor(idx/cols),w:Math.min(245,w-8),h:34}:full?{x:0,y:top,w:w,h:h-top}:box;
      Object.assign(host.style,{position:'fixed',left:r.x+'px',top:r.y+'px',width:r.w+'px',height:r.h+'px'});
      frame.hidden=mini;grip.hidden=mini||full;
      buttons[0].title=mini?ui49('Restaurer','Restore'):ui49('Réduire','Minimize');glyph(buttons[0],mini?'M4 12L12 4M5 4H12V11':'M2 9H14');
      buttons[1].title=full?ui49('Restaurer','Restore'):ui49('Agrandir','Maximize');glyph(buttons[1],full?'M6 4V2H14V10H12M2 6H10V13H2Z':'M3 3H13V13H3Z');buttons[2].title=ui49('Fermer','Close');glyph(buttons[2],'M3 3L13 13M13 3L3 13');
      if(!mini)try{frame.contentWindow.wnRefresh46?.();}catch(e){}
    }
    function front(){host.style.zIndex=String(20000+(++serial));}
    function realign(){live.forEach(function(a){if(a.mini())a.layout();});}
    function raise(next){
      mini=false;front();layout();realign();
      if(next&&!send(frame.contentWindow,next))pending.push(next);
      try{frame.contentWindow.focus();}catch(e){}
    }
    function close(){
      try{if(frame.contentWindow.wnCanClose46 && !frame.contentWindow.wnCanClose46())return;}catch(e){return;}
      closed=true;root.removeEventListener('resize',layout);host.remove();
      live.delete(item);realign();
      if(windows.get(key)===item){
        windows.delete(key);
        live.forEach(function(w){if(w.owner===key&&w.live())windows.set(key,w);});
      }
    }
    var item={owner:key,slot:slot,layout:layout,mini:function(){return mini;},live:function(){return !closed&&host.isConnected;},raise:raise};
    var pending=[];
    frame.onload=function(){
      try{
        if(!frame.contentWindow.wnOpen46)throw Error();
        pending.splice(0).forEach(function(f){send(frame.contentWindow,f);});
        frame.contentWindow.addEventListener('focus',front);
        watchTitle48(frame,function(label){var name=head.querySelector('strong');name.textContent=label;name.title=label;});
      }catch(e){
        status('Intégration indisponible');
        var link=doc.createElement('a');link.textContent='Ouvrir WebNote++ dans un onglet';
        link.href=url(path,'');link.target='_blank';link.style.padding='18px';frame.replaceWith(link);
      }
    };
    buttons[0].onclick=function(){mini=!mini;layout();realign();};
    buttons[1].onclick=function(){mini=false;full=!full;layout();realign();};
    buttons[2].onclick=close;
    head.ondblclick=function(e){if(!e.target.closest('button')){if(mini)raise();else buttons[1].click();}};
    head.onclick=function(e){if(mini&&!e.target.closest('button'))raise();};
    [head,grip].forEach(function(el){
      el.onpointerdown=function(e){
        front();if(e.button!==0||mini||full||e.target.closest('button'))return;
        drag={x:e.clientX,y:e.clientY,b:Object.assign({},box)};el.setPointerCapture(e.pointerId);frame.style.pointerEvents='none';
      };
      el.onpointermove=function(e){
        if(!drag)return;
        var dx=e.clientX-drag.x,dy=e.clientY-drag.y;
        if(el===head){box.x=drag.b.x+dx;box.y=drag.b.y+dy;}
        else{box.w=Math.min(root.innerWidth-box.x,drag.b.w+dx);box.h=Math.min(root.innerHeight-box.y,drag.b.h+dy);}
        layout();
      };
      el.onlostpointercapture=el.onpointercancel=el.onpointerup=function(){
        if(!drag)return;drag=null;frame.style.pointerEvents='';
        if(options().dsmRemember!==false)try{root.localStorage.setItem(storage,JSON.stringify(box));}catch(e){}
      };
    });
    frame.src=url(path,slot);front();layout();doc.body.appendChild(host);live.add(item);windows.set(key,item);root.addEventListener('resize',layout);
    return true;
  }
  bridge.open46=function(path,source){
    if(path&&!selected([{path:path}]))return false;
    var p=options();
    if(p.dsmMode==='desktop'){
      try{return launchNative(path,p);}catch(e){status('Repli vers un onglet');}
    }
    return tab(path,source,p);
  };
  bridge.launchFn=function(records,other){
    var path=selected(records)||selected(other);
    if(path){status('Ouverture demandée');bridge.open46(path,null);}
  };
  // DSM owns the frame, task button and title-bar commands.
  var appId='SYNO.WebNotePP.Application', windowId='SYNO.WebNotePP.MainWindow';
  var nativeReady=false, launches=[], activeWindows=new Set();
  function findWindow(owner){
    var match=null;
    activeWindows.forEach(function(w){
      if(w.destroyed!==true&&w.isDestroyed!==true&&w.wnJob.owner===owner)match=w;
    });
    return match;
  }
  function frameOf(w){return root.document.getElementById(w.wnJob.frameId);}
  function flush(w){
    var job=w.wnJob,frame=frameOf(w);
    if(!frame||job.owner!==account())return;
    try{
      var editor=frame.contentWindow;
      if(!editor.wnOpen46)return;
      while(job.files.length)editor.wnOpen46(job.files.shift());
      if(editor.wnRefresh46)editor.wnRefresh46();
    }catch(e){status('Éditeur DSM inaccessible');}
  }
  function activate(w,path){
    if(path)w.wnJob.files.push(path);
    if(w.show)w.show();
    if(w.toFront)w.toFront();
    flush(w);
    var frame=frameOf(w);
    if(frame&&frame.contentWindow)frame.contentWindow.focus();
  }
  function fallback(job){
    if(job.handled||account()!==job.owner)return;
    job.handled=true;
    status('Fenêtre de secours');
    desktop(job.first,job.p);
    job.files.forEach(function(path){windows.get(job.owner).raise(path);});
  }
  function launchNative(path,p){
    if(!nativeReady||typeof ns.SDS.AppLaunch!=='function')return desktop(path,p);
    var owner=account();
    if(p.dsmReuse!==false){
      var w=findWindow(owner);
      if(w){activate(w,path);return true;}
      var waiting=launches.find(function(x){return !x.handled&&x.owner===owner;});
      if(waiting){if(path)waiting.files.push(path);return true;}
      var previous=windows.get(owner);
      if(previous&&previous.live()){previous.raise(path);return true;}
    }
    var job={owner:owner,first:path,files:[],p:p,frameId:'wn-frame-'+unique(),handled:false};
    launches.push(job);
    job.timer=root.setTimeout(function(){
      var index=launches.indexOf(job);
      if(index<0)return;
      launches.splice(index,1);
      nativeReady=false;
      fallback(job);
    },6500);
    try{
      status('Lancement DSM');
      if(ns.SDS.AppLaunch(appId,{wnRequest:job.frameId})===false&&!job.handled)throw Error();
    }catch(e){
      var i=launches.indexOf(job);
      if(i>=0)launches.splice(i,1);
      root.clearTimeout(job.timer);fallback(job);
    }
    return true;
  }
  function claim(){
    var i=launches.findIndex(function(j){return j.owner===account();});
    if(i===-1)return null;
    var job=launches.splice(i,1)[0];
    root.clearTimeout(job.timer);
    return job;
  }
  function bounds(job){
    var width=Math.max(300,root.innerWidth-12),height=Math.max(180,root.innerHeight-52);
    var box={w:Math.round(width*.88),h:Math.round(height*.88)};
    if(job.p.dsmRemember!==false)try{
      var rect=JSON.parse(root.localStorage.getItem('wn-rect46:'+job.owner));
      if(rect&&['x','y','w','h'].every(function(key){return Number.isFinite(rect[key]);}))box=rect;
    }catch(e){}
    var cfg={minWidth:Math.min(400,width),minHeight:Math.min(240,height)};
    cfg.width=Math.min(width,Math.max(cfg.minWidth,box.w));
    cfg.height=Math.min(height,Math.max(cfg.minHeight,box.h));
    if(Number.isFinite(box.x)){
      cfg.x=Math.max(0,Math.min(width-cfg.width,box.x));
      cfg.y=Math.max(40,Math.min(height+40-cfg.height,box.y));
    }
    return cfg;
  }
  // Read only the title of our own same-origin editor.
  function watchTitle48(frame,apply){
    var doc=frame.contentDocument, title=doc&&doc.querySelector('title');
    if(!title)return;
    function update(){apply(doc.title||'WebNote++');}
    var watcher=new root.MutationObserver(update);
    watcher.observe(title,{childList:true,subtree:true,characterData:true});
    frame.contentWindow.addEventListener('pagehide',function(){watcher.disconnect();},{once:true});
    update();
  }
  function attachWindow(w,job){
    job.handled=true;
    activeWindows.add(w);
    var initialized=false;
    function remember(){
      if(!initialized||job.owner!==account()||w.maximized||w.minimized||options().dsmRemember===false)return;
      try{
        var pos=w.getPosition(),size=w.getSize();
        if(size.width>=300&&size.height>=180&&pos[0]>=0&&pos[1]>=0)
          root.localStorage.setItem('wn-rect46:'+job.owner,JSON.stringify({x:pos[0],y:pos[1],w:size.width,h:size.height}));
      }catch(e){}
    }
    function ready(){
      var f=frameOf(w);
      if(!f||initialized)return;
      initialized=true;
      function loaded(){
        flush(w);
        if(typeof w.setTitle==='function')watchTitle48(f,function(label){
          var safe=root.document.createElement('span');safe.textContent=label;
          w.setTitle(safe.innerHTML);
        });
      }
      f.addEventListener('load',loaded);
      if(f.contentWindow.wnOpen46)loaded();
      if(job.p.dsmMax&&w.maximize)w.maximize();
      
      status('Fenêtre DSM native');
      flush(w);
    }
    w.on('afterrender',ready);
    w.on('show',function(){ready();flush(w);});
    w.on('activate',function(){
      activeWindows.delete(w);activeWindows.add(w);flush(w);
    });
    w.on('move',remember);w.on('resize',remember);
    w.on('beforeclose',function(){
      var f=frameOf(w);
      try{return !f||!f.contentWindow.wnCanClose46||f.contentWindow.wnCanClose46();}
      catch(e){return true;}
    });
    function release(){activeWindows.delete(w);}
    w.on('close',release);w.on('destroy',release);
    if(w.rendered)ready();
  }
  // Ext.callParent relies on non-strict method wrappers on older DSM versions.
  var X=root.Ext;
  if(X&&X.define&&ns.SDS){
    try{
      if(X.ns)X.ns('SYNO.WebNotePP');
      X.define(windowId,{
        extend:'SYNO.SDS.AppWindow',
        constructor:function(config){
          var job=claim();
          if(!job)job={owner:account(),first:'',files:[],frameId:'wn-frame-'+unique(),p:options()};
          this.wnJob=job;
          var slot=(job.p.dsmReuse===false||findWindow(job.owner))?unique():'main';
          var cfg=Object.assign({},config||{},bounds(job),{
            title:'WebNote++',layout:'fit',border:false,resizable:true,
            maximizable:true,minimizable:true,closable:true,closeAction:'close',
            items:[{xtype:'box',id:job.frameId,autoEl:{tag:'iframe',id:job.frameId,title:'WebNote++',
              src:url(job.first,slot),frameborder:'0',style:'display:block;width:100%;height:100%;border:0'}}]
          });
          try{this.callParent([cfg]);attachWindow(this,job);}
          catch(e){fallback(job);throw e;}
        },
        onOpen:function(info){this.callParent([info]);flush(this);},
        onRequest:function(info){
          var job=claim();
          if(job){
            if(job.p.dsmReuse===false){fallback(job);return;}
            job.handled=true;
            this.wnJob.files.push.apply(this.wnJob.files,job.files);
            activate(this,job.first);
          }else this.onOpen(info);
        }
      });
      X.define(appId,{extend:'SYNO.SDS.AppInstance',appWindowName:windowId,
        constructor:function(){this.callParent(arguments);}});
      nativeReady=true;
    }catch(e){status('Fenêtres DSM non disponibles');}
  }
})(window);
