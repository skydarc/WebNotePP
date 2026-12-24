// Le raccourci URL peut s'ouvrir sans accès au bureau (ex. navigateur isolé).
(function(){
 const desktop=window.opener;
 let done=false;
 function fallback(){if(!done){done=true;window.name='';location.replace('index.html');}}
 function launch(){
  if(done)return;
  try{
   if(desktop.SYNO.WebNotePP.open46('',window)){
    done=true;desktop.focus();window.close();return;
   }
  }catch(e){}
  fallback();
 }
 try{
  if(!desktop||desktop.location.origin!==location.origin)return fallback();
  if(desktop.SYNO?.WebNotePP?.open46)return launch();
  if(!desktop.SYNO?.SDS?.JSLoad)return fallback();
  setTimeout(fallback,3000);
  desktop.SYNO.SDS.JSLoad('SYNO.WebNotePP.launchFn',launch);
 }catch(e){fallback();}
})();
