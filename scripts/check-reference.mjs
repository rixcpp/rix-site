import {readFile, access} from 'node:fs/promises';
import {resolve,join} from 'node:path';
import {createHash} from 'node:crypto';
const root=resolve(new URL('..',import.meta.url).pathname);
const load=async p=>JSON.parse(await readFile(join(root,p),'utf8'));
const inventory=await load('planning/rix-public-api.json');
const map=await load('planning/rix-reference-disposition.json');
const localized=await load('planning/rix-reference-localization.json');
const search=await load('dist/search-en.json');
const sitemap=await readFile(join(root,'dist/sitemap.xml'),'utf8');
const fail=[];
const check=(ok,msg)=>{if(!ok)fail.push(msg);};
const norm=s=>s.replace(/\s+/g,'').replaceAll('&amp;','&');
const key=e=>`${e.name}${e.signature?' '+e.signature:''} @${e.header}:${e.line}`;
const inv=new Map(inventory.entities.map(e=>[key(e),e]));
check(inv.size===333,'expected 333 distinct inventory identities');
check(map.entities.length===333,'expected 333 dispositions');
check(inventory.headers.length===15,'expected 15 published headers');
check(map.artifact_digest===inventory.artifact_digest,'artifact digest differs');
const seen=new Set(),dest=new Set(),routeSources=new Map();
for(const e of map.entities){
  check(inv.has(e.key),`unknown disposition: ${e.key}`);
  check(!seen.has(e.key),`duplicate disposition: ${e.key}`);seen.add(e.key);
  const original=inv.get(e.key);
  if(!original)continue;
  check(e.declaration===original.declaration,`stale declaration: ${e.key}`);
  check(e.header===original.header,`wrong header: ${e.key}`);
  check(e.source_url===`https://github.com/rixcpp/rix/blob/${inventory.content_equivalent_git_revision}/${e.header}#L${original.line}`,`wrong source link: ${e.key}`);
  check(['initial_reference','baseline_reference_only','external_alias_reference','published_outside_initial_scope','internal_excluded'].includes(e.disposition),`unknown disposition: ${e.key}`);
  check(e.review_status===(e.disposition==='internal_excluded'?'excluded_from_public_reference':'declaration_and_destination_checked'),`unreviewed identity: ${e.key}`);
  const allowed={initial_reference:['within_approved_perimeter','not_applicable'],baseline_reference_only:['baseline_reference_only'],external_alias_reference:['within_approved_perimeter'],published_outside_initial_scope:['published_outside_approved_perimeter','experimental_outside_umbrella','experimental_facility_outside_perimeter'],internal_excluded:['implementation_detail']};
  check(allowed[e.disposition]?.includes(e.initial_scope),`classification contradicts scope: ${e.key}`);
  if(e.disposition==='external_alias_reference')check(e.support_classification==='third_party_alias',`external alias owner changed: ${e.key}`);
  if(e.disposition==='internal_excluded')check(e.support_classification==='publicly_reachable_internal',`internal owner changed: ${e.key}`);
  if(e.disposition==='internal_excluded'){
    check(e.route===null,`internal identity has public route: ${e.key}`);continue;
  }
  check(Boolean(e.route),`identity lacks destination: ${e.key}`);
  const destination=e.anchor?`${e.route}#${e.anchor}`:e.route;
  check(!dest.has(destination),`duplicate destination: ${destination}`);dest.add(destination);
  if(!routeSources.has(e.route)){
    const path=join(root,'dist',e.route,'index.html');
    try{await access(path);routeSources.set(e.route,await readFile(path,'utf8'))}catch{fail.push(`missing reference route: ${e.route}`);continue}
  }
  const html=routeSources.get(e.route);
  if(!html)continue;
  if(e.anchor)check(html.includes(`id="${e.anchor}"`),`missing member anchor: ${e.key}`);
  const record=localized.pages.find(p=>p.route===e.route);
  check(Boolean(record),`reference source not localized: ${e.route}`);
  if(!record)continue;
  const src=await readFile(join(root,record.source),'utf8');
  check(src.includes(e.source_url),`missing declaration link: ${e.key}`);
  if(e.disposition==='published_outside_initial_scope'){
    check(e.route==='/docs/reference/availability/',`outside identity has functional reference: ${e.key}`);
  } else if(e.kind!=='namespace') {
    // Every supported identity has its exact signature in an addressable code block.
    const code=[...src.matchAll(/```cpp\n([\s\S]*?)```/g)].map(m=>m[1]);
    check(code.some(c=>norm(c).includes(norm(e.declaration))),`declaration absent from reference: ${e.key}`);
  }
}
for(const e of inventory.entities)check(seen.has(key(e)),`identity not disposed: ${key(e)}`);
const expected=new Set(map.entities.filter(e=>e.route).map(e=>e.route));
for(const route of expected){
  check(search.some(x=>x.url===route),`reference not indexed for search: ${route}`);
  check(sitemap.includes(`<loc>https://www.rixcpp.org${route}</loc>`),`reference absent from sitemap: ${route}`);
}
for(const p of localized.pages){
  const raw=await readFile(join(root,p.source),'utf8');
  const body=raw.split('---\n',3)[2];
  check(createHash('sha256').update(body).digest('hex')===p.source_sha256,`stale localization fingerprint: ${p.route}`);
  check(p.fr_route==='/fr'+p.route&&p.fr_status==='not translated',`incorrect translation status: ${p.route}`);
  check(search.some(x=>x.url===p.route),`new page absent from search: ${p.route}`);
  check(sitemap.includes(`<loc>https://www.rixcpp.org${p.route}</loc>`),`new page absent from sitemap: ${p.route}`);
  const html=await readFile(join(root,'dist',p.route,'index.html'),'utf8');
  for(const id of p.heading_ids)check(html.includes(`id="${id}"`),`missing localized stable anchor: ${p.route}#${id}`);
}
const spec=await readFile(join(root,'content/en/docs/specifications/index.md'),'utf8');
check(spec.includes('no separately approved, cross-version normative specification'),'unapproved normative status changed');
for(const record of localized.pages.filter(p=>p.route.startsWith('/docs/specifications/'))){
  const raw=await readFile(join(root,record.source),'utf8');
  check(!/^status:\s*(?:draft|proposed|pending)|^approval:\s*(?:pending|unapproved)/m.test(raw.split('---\n',3)[1]||''),`draft specification published: ${record.route}`);
}
const guidePaths=['framework','architecture','production','security'];
for(const family of guidePaths){
  const dir=join(root,'content/en/docs',family);
  const {readdir}=await import('node:fs/promises');
  for(const name of await readdir(dir)){
    if(!name.endsWith('.md'))continue;
    const raw=await readFile(join(dir,name),'utf8');
    const snippets=[...raw.matchAll(/```(?:cpp|c\+\+)[^\n]*\n([\s\S]*?)```/g)].map(m=>m[1]);
    for(const [pattern,label] of [[/\bapp\.(?:group|head|patch|cors)\s*\(/,'post-pin route or CORS'],[/\b(?:Multipart|SseEvent|CookieJar|ValidationRule)\b/,'post-pin interface']])
      check(!snippets.some(s=>pattern.test(s)),`${family}/${name}: ${label} in initial guide code`);
  }
}
if(fail.length){console.error(fail.join('\n'));process.exitCode=1}else console.log(`Reference coverage passed: ${map.entities.length} identities, ${expected.size} destinations, ${localized.pages.length} localized-page records`);
