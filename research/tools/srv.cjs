const {chromium}=require('playwright');
(async()=>{await chromium.launch({args:['--remote-debugging-port=9333']});console.log('up');setInterval(()=>{},1e6)})();
