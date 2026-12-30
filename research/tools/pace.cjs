const fs=require('fs');const D='/home/user/skyline/tool/';let n=0;const end=+fs.readFileSync(D+'stop2','utf8')*1000;
setInterval(()=>{if(Date.now()>end)process.exit(0);const L=fs.readFileSync(D+'loads.jsonl','utf8').split('\n').filter(Boolean);if(L.length>n){n=L.length;const x=JSON.parse(L[n-1]);if(x.ok)fs.writeFileSync(D+'cool',String(x.t+11))}},100);
