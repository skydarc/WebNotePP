const assert=require('node:assert/strict'),fs=require('fs'),vm=require('vm');
const source=fs.readFileSync(__dirname+'/../web/app-0409.js','utf8');
const code=source.slice(source.indexOf('const root42='),source.indexOf('function renderMenuBar()'));
const fn=name=>source.split('\n').find(x=>x.startsWith('function '+name+'('));
const disk=new Map(),home='/home/webpad++';
let owner='a';
function client(){
 const data={},storage={getItem:k=>data[k],setItem:(k,v)=>data[k]=v};
 let files=[],restored;
 const ctx={trUi:x=>x,suffix46:'',requests43:[],HOME40:home,uniq40:()=>Date.now()+'-'+crypto.randomUUID().replaceAll('-','').slice(0,16),localStorage:storage,sessionStorage:storage,navigator:{userAgent:'Android Chrome'},TextEncoder,Blob,Uint8Array,DataView,Math,console,Date,JSON,setTimeout,clearTimeout,actions:{},window:{addEventListener(){}},NAS:true,connected:true,prefs:{sessions42:true,openHistory42:true,drafts42:true,sessionCount:'10',sessionDays:'30',delay42:'5'},notify:()=>{},$:()=>({dataset:{}}),within:(p,r)=>p.startsWith(r),remoteConfig40:async()=>({profileId:owner}),ensure40:async(d,n)=>d+'/'+n,entries40:async d=>[...disk.keys()].filter(k=>k.startsWith(d+'/')&&!k.slice(d.length+1).includes('/')).map(k=>({name:k.split('/').pop()})),readJSON40:async p=>JSON.parse(await disk.get(p).text()),writeJSON40:async(d,n,m)=>disk.set(d+'/'+n,new Blob([JSON.stringify(m)])),upload:async(d,n,b)=>disk.set(d+'/'+n,b),api:async(a,b,p)=>disk.get(JSON.parse(p.path)[0]),deleteLegacy41:async p=>disk.delete(p),workspaceSnapshot:()=>JSON.stringify({files,panes:[]}),docs:[{doc:{getValue:()=>''}}],restoreLocalSnapshot:m=>restored=m};
 vm.runInNewContext(fn('md5')+'\n'+code+'\nthis.list=()=>list42;',ctx);
 return {ctx,load:()=>ctx.start42({profileId:owner}),save:async f=>{files=f;ctx.enqueue42(ctx.workspaceSnapshot());await ctx.flush42()},result:()=>restored};
}
(async()=>{
 const a=client();await a.load();
 let f={id:'1',name:'dsm-config.php',path:'/wow/dsm-config.php',content:'ancien',original:null,dirty:false};
 await a.save([f]);assert.equal(a.ctx.list().length,1);
 let draft={id:'2',name:'nouveau 2',content:'brouillon',path:null,dirty:true};
 await a.save([f,draft]);await a.save([]);assert.equal(a.ctx.list()[0].files.length,2);
 disk.set(f.path,new Blob(['remplacé']));
 let b=client();await b.load();assert(!b.result());await b.ctx.last42();
 assert.deepEqual(b.result().files.map(x=>x.content).join(','),'ancien,brouillon');assert.equal(await disk.get(f.path).text(),'remplacé');
 await a.save([draft]);assert.equal(a.ctx.list()[0].history.filter(x=>x.path===f.path).length,1);
 assert.equal((await a.ctx.load42(a.ctx.list()[0],a.ctx.list()[0].history.find(x=>x.path===f.path))).content,'ancien');
 owner='b';await assert.rejects(a.ctx.refresh42());owner='a';
 console.log('OK automatic session, blank startup, cross-device restore, draft, history, owner change');
 let q={active:{},searchState:{},searchDialog:{open:true,querySelector:()=>({focus(){},select(){}})},cm:{getSelection:()=>'été'},folder:'',renderSearch(){},searchFocus(){}};
 vm.runInNewContext(fn('openSearch'),q);q.openSearch();assert.equal(q.searchState.query,'été');q.cm.getSelection=()=>'autre';q.openSearch('replace');assert.equal(q.searchState.query,'autre');
 let addon=fs.readFileSync(__dirname+'/../web/vendor/addon/search/match-highlighter-0402.js','utf8'),option;
 vm.runInNewContext(addon,{CodeMirror:{defineOption:(k,d,v)=>option=v},setTimeout,clearTimeout});
 let query='été',ed={state:{},hasFocus:()=>true,on(){},operation:f=>f(),somethingSelected:()=>true,getCursor:()=>({line:0}),getRange:()=>query,addOverlay:o=>ed.overlay=o};
 option(ed,{minChars:1});let st={string:'été étés réété été',pos:0,match(q){if(this.string.startsWith(q,this.pos)){this.pos+=q.length;return true}},next(){this.pos++},skipTo(c){let i=this.string.indexOf(c,this.pos);if(i>=0){this.pos=i;return true}},skipToEnd(){this.pos=this.string.length}};
 let found=[];while(st.pos<st.string.length){st.start=st.pos;if(ed.overlay.token(st))found.push(st.start)}
 assert.deepEqual(found,[0,15]);console.log('OK find, replace, accented whole words');
})().catch(e=>{console.error(e);process.exit(1)});
