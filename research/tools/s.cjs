const {chromium}=require('playwright');const fs=require('fs');const D='/home/user/skyline/tool/';
const [,,cmd,agent,...a]=process.argv;
const rd=f=>fs.existsSync(D+f)?fs.readFileSync(D+f,'utf8').split('\n').filter(Boolean).map(l=>JSON.parse(l)):[];
const ap=(f,o)=>fs.appendFileSync(D+f,JSON.stringify(o)+'\n');
const stop=fs.existsSync(D+'stop')?+fs.readFileSync(D+'stop','utf8'):9e12;const now=()=>Date.now()/1000;
const num=s=>{const m=String(s||'').replace(/,/g,'').match(/([\d.]+)\s*([KMB])?/i);return m?Math.round(m[1]*({K:1e3,M:1e6,B:1e9}[(m[2]||'').toUpperCase()]||1)):0};
const sh=n=>n>=1e6?(n/1e6).toFixed(1)+'M':n>=1e3?Math.round(n/1e3)+'K':''+n;
const norm=h=>'@'+decodeURIComponent(h).replace(/^.*@/,'').replace(/[\/?].*$/,'').toLowerCase();
async function tab(){const b=await chromium.connectOverCDP('http://127.0.0.1:9333');const c=b.contexts()[0]||await b.newContext();let p=null;
 for(const x of c.pages()){if(await x.evaluate(()=>window.name).catch(()=>'')===agent)p=x}
 if(!p){p=await c.newPage();await p.goto('https://www.youtube.com/robots.txt');await p.evaluate(n=>{window.name=n},agent)}return [b,c,p]}
const grab=(p,urls)=>p.evaluate(async us=>Promise.all(us.map(async u=>{try{const r=await fetch(u,{headers:{'Accept-Language':'en-US,en'}});return await r.text()}catch(e){return ''}})),urls);
const init=t=>{const m=t.match(/var ytInitialData = (\{.*?\});<\/script>/s);try{return m?JSON.parse(m[1]):null}catch(e){return null}};
const walk=(o,k,out=[])=>{if(o&&typeof o==='object'){if(o[k])out.push(o[k]);for(const i in o)walk(o[i],k,out)}return out};
const vids=j=>walk(j,'videoRenderer').map(v=>({id:v.videoId,t:v.title?.runs?.[0]?.text||'',v:num(v.viewCountText?.simpleText),len:v.lengthText?.simpleText||'',ch:v.ownerText?.runs?.[0]?.text||'',h:v.ownerText?.runs?.[0]?.navigationEndpoint?.browseEndpoint?.canonicalBaseUrl||''}));
const chan=t=>walk(init(t),'lockupViewModel').map(l=>{const m=l.metadata?.lockupMetadataViewModel;const parts=(m?.metadata?.contentMetadataViewModel?.metadataRows||[]).flatMap(r=>(r.metadataParts||[]).map(x=>x.text?.content));return {id:l.contentId,t:m?.title?.content||'',m:parts.join(', '),len:(JSON.stringify(l.contentImage||{}).match(/"text":"([\d:]+)"/)||[])[1]||''}});
async function vidiq(b,hs){const c=await b.newContext({javaScriptEnabled:false,locale:'en-US'});
 const r=await Promise.all(hs.map(async h=>{const p=await c.newPage();try{await p.goto('https://vidiq.com/youtube-stats/channel/'+h,{waitUntil:'domcontentloaded',timeout:25000});
  const t=(await p.locator('body').innerText()).replace(/\s+/g,' ');const i=t.indexOf('YouTube Stats: Sub');const u=t.slice(i,i+520);
  const m=u.match(/Est\. ad revenue \(USD\).{0,12}?\$[\d.,]+[KMB]? ?\$([\d,]+)/)||u.match(/Est\. ad revenue \(USD\).{0,12}?\$([\d.,]+[KMB]?)/);
  const v=u.match(/Total Views.{0,40}? ([\d.,]+[KMB]?) in 28d/);return {money:m?num(m[1]):null,v28:v?num(v[1]):null,raw:u}}catch(e){return {money:null,raw:'ERR '+e.message.slice(0,80)}}}));
 await c.close();return r}
async function main(){
 if(cmd==='find'){
  if(now()>stop){console.log('STOP. Search time is over. Send your final report now.');return}
  const [b,c,p]=await tab();const known=new Set([...rd('found.jsonl'),...rd('skip.jsonl')].map(x=>x.h));
  const ts=await grab(p,a.flatMap(q=>['CAMSBAgFEAE%3D','EgQIBBAB'].map(sp=>'/results?search_query='+encodeURIComponent(q)+'&sp='+sp)));const by={};
  for(const v of ts.flatMap(t=>vids(init(t)))){if(!v.h.includes('@'))continue;const h=norm(v.h);if(known.has(h))continue;(by[h]??={h,ch:v.ch,m:{}}).m[v.id]=v}
  const L=Object.values(by).map(x=>({...x,vs:Object.values(x.m).sort((p,q)=>q.v-p.v)})).filter(x=>x.vs[0].v>=1000).sort((x,y)=>y.vs.length-x.vs.length||y.vs[0].v-x.vs[0].v).slice(0,45);
  for(const x of L)ap('hits.jsonl',{h:x.h,t:x.vs[0].t,v:x.vs[0].v});
  console.log(L.length+' channels not added yet. Add every one whose titles match the kind, ignore the rest:');
  for(const x of L)console.log(`${x.h} | ${x.ch} | ${x.vs.slice(0,2).map(v=>`${v.t.slice(0,75)} (${sh(v.v)}, ${v.len})`).join(' ; ')}`);return}
 if(cmd==='add'){
  const [b,c,p]=await tab();const known=new Set(rd('found.jsonl').map(x=>x.h));const hs=[...new Set(a.filter(x=>x!=='--new').map(norm))].filter(h=>!known.has(h)).slice(0,14);
  if(!hs.length){console.log('Already on the skyline.');return}
  const [ab,vp,vq]=await Promise.all([grab(p,hs.map(h=>'/'+h+'/about')),grab(p,hs.map(h=>'/'+h+'/videos')),vidiq(b,hs)]);const again=new Set(rd('found.jsonl').map(x=>x.h));
  hs.forEach((h,i)=>{const t=ab[i];if(!t||again.has(h))return;const j=(t.match(/Joined ([A-Z][a-z]{2} \d+, \d{4})/)||[])[1]||'';const views=num((t.match(/"viewCountText":"([\d,]+) views"/)||t.match(/"([\d,]{5,}) views"/)||[])[1]);const subs=num((t.match(/"([\d.,]+[KMB]?) subscribers"/)||[])[1]);
   const name=((t.match(/<title>(.*?) - YouTube<\/title>/)||[])[1]||h).replace(/&#39;/g,"'").replace(/&amp;/g,'&').replace(/&quot;/g,'"');
   const vs=chan(vp[i]);const big=vs.map(v=>({t:v.t,v:num((v.m.match(/^([\d.,]+[KMB]?)(?: views)?, /)||[])[1])})).concat(rd('hits.jsonl').filter(x=>x.h===h)).sort((x,y)=>y.v-x.v)[0]||{};
   const o={h,name,by:agent,joined:j,isNew:/2026$/.test(j),views,subs,money:vq[i].money,v28:vq[i].v28,big:big.t||'',bigv:big.v||0,join:/"title":"Join"|"text":"Join"|"simpleText":"Join"/.test(vp[i]),at:Date.now(),recent:vs.slice(0,12).map(v=>`${v.t} [${v.len}] ${v.m}`)};
   ap('found.jsonl',o);console.log(`${h} | makes ${o.money==null?'no vidIQ figure':'$'+o.money} in 28 days | ${sh(o.views)} views | joined ${j} | biggest: ${o.big.slice(0,70)} (${sh(o.bigv)})`)});return}
 if(cmd==='next'){
  const want=a[0]==='join';const T=Date.now();
  for(;;){const done=new Set(rd('verdict.jsonl').map(x=>x.h));const out=[];
   for(const f of rd('found.jsonl')){if(done.has(f.h)||(want&&!f.join))continue;try{fs.mkdirSync(D+'claims/'+f.h.slice(1).replace(/[^\w.-]/g,'_'))}catch(e){continue}out.push(f);if(out.length>=4)break}
   if(out.length){for(const f of out)console.log(`\n${f.h} (${f.name}), joined ${f.joined}, Join button: ${f.join?'yes':'no'}\n  `+f.recent.slice(0,8).join('\n  '));return}
   if(now()>stop+15){console.log('DONE. Nothing left. Send your final report now.');return}
   if(Date.now()-T>45000){console.log('Nothing new yet. Run next again.');return}
   await new Promise(r=>setTimeout(r,2000))}}
 if(cmd==='verdict'){const [h,ok,post,...n]=a;ap('verdict.jsonl',{h:norm(h),ok:ok==='same',posting:post==='posting',note:n.join(' '),by:agent,at:Date.now()});console.log('saved');return}
 if(cmd==='rule'){const b=await chromium.connectOverCDP('http://127.0.0.1:9333');const c=await b.newContext({javaScriptEnabled:false,locale:'en-US'});const p=await c.newPage();await p.goto('https://support.google.com/youtube/answer/1311392?hl=en',{waitUntil:'domcontentloaded'});const t=await p.locator('body').innerText();const i=t.search(/Inauthentic content|Reused content/i);console.log(t.slice(Math.max(0,i-200),i+7500));return}
 if(cmd==='watch'){const [b,c,p]=await tab();const q=await c.newPage();
  for(const id0 of a.slice(0,3)){let id=id0;if(id.startsWith('@')){const t=(await grab(p,['/'+norm(id)+'/videos']))[0];id=chan(t)[1]?.id}
   await q.goto('https://www.youtube.com/watch?v='+id,{waitUntil:'domcontentloaded'}).catch(()=>{});await q.waitForTimeout(800);
   const d=await q.evaluate(()=>{const x=window.ytInitialPlayerResponse;return {t:x?.videoDetails?.title,len:x?.videoDetails?.lengthSeconds,v:x?.videoDetails?.viewCount,d:x?.videoDetails?.shortDescription?.slice(0,900),sb:x?.storyboards?.playerStoryboardSpecRenderer?.spec}});
   if(d.sb){try{const L=d.sb.split('|');const k=L.length-1;const f=L[k].split('#');const u=L[0].replace('$L',k-1).replace('$N',f[6].replace('$M','2'))+'&sigh='+f[7];await q.goto(u);await q.screenshot({path:D+'w-'+id+'.png'})}catch(e){}}
   delete d.sb;console.log(id0,D+'w-'+id+'.png',JSON.stringify(d))}await q.close();return}
 if(cmd==='snap'){const n=Math.round(now());const V={};rd('verdict.jsonl').forEach(v=>V[v.h]=v);const X=fs.existsSync(D+'true.json')?JSON.parse(fs.readFileSync(D+'true.json')):{};const F=rd('found.jsonl').map(f=>X[f.h]?{...f,...X[f.h],isNew:/2026$/.test(X[f.h].joined||f.joined)}:f);
  const tw=F.filter(f=>!(V[f.h]&&!V[f.h].ok)).map(f=>({h:f.h,name:f.name,by:f.by,joined:f.joined,isNew:f.isNew,views:f.views,money:f.money,v28:f.v28,subs:f.subs,big:f.big,bigv:f.bigv,join:f.join,ok:!!V[f.h]?.ok,posting:V[f.h]?V[f.h].posting:null}));
  fs.writeFileSync('/home/user/skyline/'+n+'.json',JSON.stringify({n,towers:tw,looked:F.length}));console.log(n,'towers',tw.length,'found',F.length,'verdicts',Object.keys(V).length,'secs left',Math.round(stop-now()));
  if(agent==='v')tw.sort((x,y)=>(y.money||0)-(x.money||0)).forEach(t=>console.log(`${t.h}|${t.name}|$${t.money}|${sh(t.views)}|28d ${sh(t.v28||0)}|${t.joined}|join ${t.join}|ok ${t.ok}|post ${t.posting}|${V[t.h]?.note||''}`))}
}
main().then(()=>process.exit(0)).catch(e=>{console.log('ERR',e.message.slice(0,300));process.exit(1)});
