import { chromium } from 'playwright';
import { createServer } from 'node:http';
import { readFile, stat } from 'node:fs/promises';
import { resolve, extname, relative, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';
import { performance } from 'node:perf_hooks';
const here=dirname(fileURLToPath(import.meta.url));
const root=resolve(here,'../..');
const mime={'.html':'text/html','.js':'text/javascript','.json':'application/json'};
const server=createServer(async(req,res)=>{
 try{
  const url=new URL(req.url,'http://127.0.0.1:4173');
  const file=resolve(root,'.'+decodeURIComponent(url.pathname));
  if(!file.startsWith(root))throw new Error('Invalid path');
  const body=await readFile(file);res.writeHead(200,{'content-type':mime[extname(file)]||'application/octet-stream'});res.end(body);
 }catch(e){res.writeHead(404);res.end(String(e));}
});
await new Promise(ok=>server.listen(4173,'127.0.0.1',ok));
let browser;
try{
 browser=await chromium.launch({headless:true,args:['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-webgl','--ignore-gpu-blocklist']});
 const page=await browser.newPage({viewport:{width:540,height:960},deviceScaleFactor:1});
 const errors=[];page.on('pageerror',e=>errors.push(e.message));
 const start=performance.now();await page.goto('http://127.0.0.1:4173/benchmarks/threejs/index.html',{waitUntil:'networkidle'});
 await page.waitForFunction(()=>window.__BENCHMARK_READY__!==undefined,{timeout:30000});
 const output=resolve(root,'artifacts/threejs-reference.png');
 await page.screenshot({path:output});
 const info=await page.evaluate(()=>window.__BENCHMARK_READY__);
 const elapsed=performance.now()-start;
 if(errors.length)throw new Error(errors.join('; '));
 const f=await stat(output);
 if(f.size<10000)throw new Error('PNG unexpectedly small: '+f.size);
 console.log(JSON.stringify({status:'ok',elapsed_ms:Math.round(elapsed),png_bytes:f.size,...info}));
}finally{if(browser)await browser.close();server.close();}
