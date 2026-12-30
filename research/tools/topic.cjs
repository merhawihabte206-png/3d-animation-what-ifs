const {chromium}=require('playwright');const fs=require('fs');const H=['CompassionTails','AnimalsTalesTM','We_Love_Animals','soulsandpaws521','AnimalLoversUnited247','PawsHearts1231','AnimalTales26826','hopeafter.rescue'];
const Q=process.argv.slice(2);const num=s=>{const m=String(s||'').replace(/,/g,'').match(/([\d.]+)\s*([KMB])?/i);return m?Math.round(m[1]*({K:1e3,M:1e6,B:1e9}[(m[2]||'').toUpperCase()]||1)):0};
const walk=(o,k,out=[])=>{if(o&&typeof o==='object'){if(o[k])out.push(o[k]);for(const i in o)walk(o[i],k,out)}return out};
const js=t=>{const m=t.match(/var ytInitialData = (\{.*?\});<\/script>/s);try{return JSON.parse(m[1])}catch(e){return null}};
(async()=>{const b=await chromium.connectOverCDP('http://127.0.0.1:9333');const c=b.contexts()[0];const p=await c.newPage();await p.goto('https://www.youtube.com/robots.txt');
for(const q of Q){const ts=await p.evaluate(async us=>Promise.all(us.map(async u=>{try{return await(await fetch(u,{headers:{'Accept-Language':'en-US'}})).text()}catch(e){return ''}})),H.map(h=>'/@'+h+'/search?query='+encodeURIComponent(q)));
 ts.forEach((t,i)=>{for(const v of walk(js(t),'videoRenderer'))fs.appendFileSync('topic.jsonl',JSON.stringify({h:H[i],q,id:v.videoId,t:(v.title?.runs||[]).map(r=>r.text).join(''),v:num(v.viewCountText?.simpleText),when:v.publishedTimeText?.simpleText||'',len:v.lengthText?.simpleText||''})+'\n')})}
await p.close();process.exit(0)})();
