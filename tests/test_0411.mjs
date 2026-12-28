import {readFileSync} from 'node:fs';
import assert from 'node:assert/strict';
const js=readFileSync(new URL('../web/app-0411.js',import.meta.url),'utf8');
const section=(a,b)=>{let i=js.indexOf(a),j=js.indexOf(b,i);assert(i>=0&&j>i);return js.slice(i,j)};
const line=a=>section(a,'\n');
const code=[line('function spec('),line('function validName('),section('async function upload(','const parentPath='),section('let tabDrag=','function renderTabs('),section('function workspaceSnapshot()', '\n}\n')+'\n}'].join('\n');
let fields,commit,err,request,fail=0,alerts=0,marked=0;
const apiInfo={'SYNO.FileStation.Upload':{path:'entry.cgi',minVersion:2,maxVersion:3}};
const docs=['a','b','c'].map(name=>({name,recoveryId:name,doc:{getCursor(){},getValue(){return name}}}));
const panes=[{items:[...docs],tabs:{getBoundingClientRect:()=>({left:0,right:500})},root:{style:{}}},{items:[docs[1]]}];
class Element extends EventTarget{
 constructor(){super();this.children=[];this.isConnected=true;this.classList={add(){},remove(){}};this.dataset={}}
 append(...args){this.children.push(...args)}
 replaceChildren(...args){this.children=args}
 after(el){this.go=el}
}
let body;
const ctx={window:new EventTarget(),cancelAnimationFrame(){},requestAnimationFrame(){},sEl:(tag,attrs,text)=>Object.assign(new Element(),{textContent:text}),list:async path=>path?{files:[{name:'nested',isdir:true},{name:'file.txt',isdir:false}]}:{shares:[{name:'home',path:'/home'}]},apiInfo,panes,docs,current:0,split:true,syncV:false,syncH:false,seq:3,legacyPending:null,connected:true,guardAccount49(){},readToken:()=>1,trUi:x=>x,prefs:{},inputLabel:(r,k,value)=>{let f=Object.assign(new Element(),{value,parentElement:new Element()});fields.push(f);return f},modal:(t,build,action)=>{fields=[];body=new Element();build(body);commit=action},encoded:()=>new Blob(['abc']),$:()=>({close(){},classList:{contains:()=>false}}),saveAlert:(d,e,t)=>{err=[d,e,t];alerts++},notify(){},markSaved(){marked++},treeNodes:new Map(),lastSaveFolder:'',status(){},renderTabs(){},fetch:async(url,opt)=>{
 const data=opt.body;
 request=await new Response(data).formData();
 return {ok:true,json:async()=>fail?{success:false,error:{code:fail}}:{success:true}};
}};
const {nasSave,bindTabDrag,workspaceSnapshot,upload}=Function(...Object.keys(ctx),code+'\nreturn {nasSave,bindTabDrag,workspaceSnapshot,upload}')( ...Object.values(ctx));
let d={name:'new 1',dirty:true};
await nasSave(d,true);
const [nav,rows]=body.children[0].children;
assert.equal(rows.children[0].dataset.directory,'/home');
await rows.children[0].onclick();
assert.equal(fields[0].value,'/home');
assert.equal(rows.children.length,2);
await rows.children[1].onclick();
assert.equal(fields[0].value,'/home/nested');
await rows.children[0].onclick();
assert.equal(fields[0].value,'/home');
await nav.children[0].onclick();
assert.equal(fields[0].value,'/');
fields[0].value='/home/';fields[1].value='résumé.txt';
fail=418;await commit();
assert.equal(err[1].dsmCode,418);assert.equal(d.name,'new 1');assert.equal(marked,0);
assert.deepEqual(err[2],{path:'/home',name:'résumé.txt'});
assert.equal(request.get('version'),'3');assert.equal(request.get('file').name,'résumé.txt');
assert.equal(await request.get('file').text(),'abc');assert(!request.has('overwrite'));
await nasSave(d,true,err[2]);assert.equal(fields[1].value,'résumé.txt');
fail=1805;await commit();assert.equal(marked,0);assert.equal(alerts,2);
fail=0;apiInfo['SYNO.FileStation.Upload'].maxVersion=2;
await nasSave(d,true,err[2]);fields[1].value='sample';await commit();
assert.equal(d.nasPath,'/home/sample');assert.equal(request.get('version'),'2');assert.equal(marked,1);
await nasSave(d,true);fields[0].value='/home/../foo';await assert.rejects(commit);assert.equal(marked,1);
await upload('/home','existing',new Blob(['xyz']),true);assert.equal(request.get('overwrite'),'true');
const root=panes[0].tabs;
root.getBoundingClientRect=()=>({left:0,right:400,top:0,bottom:40});
function tabs(){
 root.children=panes[0].items.map((doc,i)=>{
  const t=new Element();
  t.getBoundingClientRect=()=>({left:100*i,width:100});
  bindTabDrag(t,panes[0],doc);return t;
 });
 return root.children;
}
const ev={target:{closest:()=>false},button:0,pointerId:3,clientX:40,clientY:20};
function move(type,x,y=20,key=''){
 ctx.window.dispatchEvent(Object.assign(new Event(type),{pointerId:3,clientX:x,clientY:y,key}));
}
tabs()[0].onpointerdown(ev);move('pointermove',280);move('pointerup',280);
assert.deepEqual(JSON.parse(workspaceSnapshot()).panes.map(p=>p.paths),[['b','c','a'],['b']]);
tabs()[2].onpointerdown({...ev,clientX:260});move('pointermove',20);move('pointerup',20);
assert.deepEqual(panes[0].items,docs);
tabs()[0].onpointerdown(ev);move('pointermove',280);move('keydown',280,20,'Escape');move('pointerup',280);
assert.deepEqual(panes[0].items,docs);
tabs()[0].onpointerdown(ev);move('pointermove',280);move('pointerup',280,110);
assert.deepEqual(panes[0].items,docs);
console.log('PASS picker, subfolders, parent, shares, Save As, multipart v2/v3, collision, 418, retry, overwrite, pointer reorder, Escape, outside, split snapshot');
