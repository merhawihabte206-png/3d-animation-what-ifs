const {chromium}=require('playwright');const fs=require('fs');(async()=>{
const f='/home/user/skyline/'+fs.readdirSync('/home/user/skyline').filter(x=>/^\d+\.json$/.test(x)).sort().pop();const d=JSON.parse(fs.readFileSync(f));const rep=fs.existsSync('/home/user/skyline/tool/report.json')?JSON.parse(fs.readFileSync('/home/user/skyline/tool/report.json')):null;
const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist']});
for(const [n,w,h] of [['wide',1280,800],['phone',390,844]]){const c=await b.newContext({viewport:{width:w,height:h}});const p=await c.newPage();p.on('pageerror',e=>console.log(n,'ERR',e.message.slice(0,200)));
await p.route('**/three.min.js',r=>r.fulfill({path:'/tmp/claude-0/s/823822745135/scratchpad/swarm/npm/package/build/three.min.js',contentType:'text/javascript'}));
await p.route('https://fonts.googleapis.com/**',r=>r.abort());
await p.addInitScript(([d,rep])=>{const S=x=>({exists:!!x,data:()=>x});window.claude={use:async()=>({collection:()=>({orderBy(){return this},limit(){return this},onSnapshot(cb){cb({docs:[S(d)]})}}),doc:()=>({onSnapshot(cb){cb(S(rep))}})})}},[d,rep]);
await p.goto('file:///home/user/skyline/index.html');await p.waitForTimeout(5000);await p.screenshot({path:'/home/user/skyline/tool/shot-'+n+'.png'});
console.log(n,await p.evaluate(()=>({over:document.documentElement.scrollWidth-innerWidth,h:document.documentElement.scrollHeight,labs:[...document.querySelectorAll('.lab')].filter(x=>x.style.visibility==='visible').length,rows:document.querySelectorAll('.row').length})));
if(rep){await p.evaluate(()=>document.getElementById('rep').scrollIntoView());await p.waitForTimeout(400);await p.screenshot({path:'/home/user/skyline/tool/shot-'+n+'-rep.png'})}await c.close()}await b.close()})();
