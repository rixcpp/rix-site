const packages=['rix','pdf','csv'];
const timeout=12000;
import {readdir,readFile} from 'node:fs/promises';
import {join,resolve} from 'node:path';
for (const name of packages) {
  const api=`https://api.registry.vixcpp.com/api/v1/catalog/rixcpp/${name}`;
  const response=await fetch(api,{signal:AbortSignal.timeout(timeout)});
  if (!response.ok) throw Error(`${api}: ${response.status}`);
  const data=await response.json();
  if (data.identity!==`rixcpp/${name}` || !data.versions?.some(v=>v.version==='0.1.0' && v.state==='published')) throw Error(`${name}: published package identity/version changed`);
  const page=await fetch(`https://registry.vixcpp.com/rixcpp/${name}`,{method:'HEAD',signal:AbortSignal.timeout(timeout)});
  if (!page.ok) throw Error(`${name}: Registry page ${page.status}`);
  console.log(`${name}: Registry page and published 0.1.0 verified`);
}
for (const url of [
  'https://rixcpp.org/',
  'https://www.vixcpp.com/',
  'https://www.vixcpp.com/docs/',
  'https://www.vixcpp.com/docs/domains/files/',
  'https://www.vixcpp.com/docs/domains/http/',
  'https://www.vixcpp.com/docs/reference/tls/types/tlsserveroptions/',
  'https://www.vixcpp.com/docs/toolchain/manifests/vix-toml/',
  'https://www.vixcpp.com/downloads/',
  'https://github.com/rixcpp',
  'https://github.com/rixcpp/rix',
  'https://github.com/rixcpp/pdf',
  'https://github.com/rixcpp/csv',
  'https://github.com/rixcpp/rix-site',
  'https://github.com/vixcpp/registry-server',
  'https://registry.vixcpp.com/',
  'https://softadastra.com/'
]) {
  const response=await fetch(url,{method:'HEAD',redirect:'follow',signal:AbortSignal.timeout(timeout)});
  if (!response.ok) throw Error(`${url}: ${response.status}`);
  console.log(`${url}: ${response.status}`);
}
// Check the source and standards links introduced by the versioned reference.
const dist=resolve(new URL('../dist',import.meta.url).pathname);
async function htmlFiles(dir) {
  const found=[];
  for(const entry of await readdir(dir,{withFileTypes:true})){
    const path=join(dir,entry.name);
    if(entry.isDirectory())found.push(...await htmlFiles(path));
    else if(path.endsWith('.html'))found.push(path);
  }
  return found;
}
const sourceLinks=new Set();
for(const path of await htmlFiles(dist)){
  const html=await readFile(path,'utf8');
  for(const match of html.matchAll(/href="(https:\/\/[^"#]+)(?:#[^"]*)?"/g)){
    const url=match[1];
    if(/github\.com\/rixcpp\/(?:rix|pdf|csv)\/blob\//.test(url)||url.includes('github.com/vixcpp/registry-server/blob/')||url.startsWith('https://www.rfc-editor.org/')||url.startsWith('https://json.nlohmann.me/'))sourceLinks.add(url);
  }
}
const pending=[...sourceLinks];
const errors=[];
async function worker(){
  while(pending.length){
    const url=pending.pop();
    let okay=false;
    for(let attempt=0;attempt<2&&!okay;attempt++){
      try{
        const response=await fetch(url,{method:'HEAD',redirect:'follow',signal:AbortSignal.timeout(timeout)});
        okay=response.ok;
        if(!okay&&response.status===405){
          const fallback=await fetch(url,{redirect:'follow',signal:AbortSignal.timeout(timeout)});
          okay=fallback.ok;
        }
      }catch{}
    }
    if(!okay)errors.push(url);
  }
}
await Promise.all(Array.from({length:4},()=>worker()));
if(errors.length)throw Error(`Unreachable source or standard links:\n${errors.join('\n')}`);
console.log(`Checked ${sourceLinks.size} immutable source and standards links`);
