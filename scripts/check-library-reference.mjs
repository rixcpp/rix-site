import { readFile, readdir, access } from 'node:fs/promises';
import { join } from 'node:path';
import { createHash } from 'node:crypto';
import { libraryGroups } from './library-navigation.mjs';

const root = new URL('../', import.meta.url).pathname;
const expected = {
  pdf: {count:741,version:'0.1.0',digest:'sha256:7a887275a5d40f38f6c9508905c057cc904881463302b693a84188b9dea00b3f',revision:'8b90e68e600043e31fc71b5257dca37b5e02a635',headers:28,
    dispositions:{public:424,legacy_header:142,low_level_public:52,excluded_private:108,excluded_implementation_detail:15}},
  csv: {count:213,version:'0.1.0',digest:'sha256:9d32ea208d1608c41fd0fe6ffb1c99cfbd7b1a7475101c29bc0d8a83a033b327',revision:'254ffe3a102b99fd6edb49baab01f982147a16ad',headers:1,
    dispositions:{public:133,excluded_private:21,excluded_implementation_detail:59}}
};
const read = path => readFile(join(root,path),'utf8');
const exists = async path => { try { await access(join(root,path)); return true; } catch { return false; } };
const fail = message => { throw Error('Library reference: '+message); };
const front = source => Object.fromEntries((source.match(/^---\n([\s\S]*?)\n---\n/)?.[1] || '').split('\n').filter(Boolean).map(line => {
  const at=line.indexOf(':');
  return [line.slice(0,at).trim(),line.slice(at+1).trim()];
}));
const routeFile = route => 'content/en'+route+'index.md';
const search = JSON.parse(await read('dist/search-en.json'));
const searchRoutes = new Set(search.map(entry=>entry.url));
const sitemap = await read('dist/sitemap.xml');
const sourceCache = new Map();
for (const [lib,meta] of Object.entries(expected)) {
  const inventory=JSON.parse(await read('planning/rix-'+lib+'-public-api.json'));
  if(inventory.package!=='rixcpp/'+lib || inventory.version!==meta.version ||
     inventory.artifact_digest!==meta.digest || inventory.content_equivalent_git_revision!==meta.revision)
    fail(lib+': package provenance differs from verified 0.1.0 metadata');
  if(inventory.headers.length!==meta.headers || new Set(inventory.headers).size!==meta.headers)
    fail(lib+': public-header inventory changed');
  if(inventory.entities.length!==meta.count) fail(lib+': expected '+meta.count+' classified identities, found '+inventory.entities.length);
  const keys=new Set();
  const destinations=new Set();
  const classified=new Map();
  for(const entity of inventory.entities) {
    if(keys.has(entity.key)) fail(lib+': duplicate identity '+entity.key);
    keys.add(entity.key);
    const correctDisposition = entity.disposition==='private_implementation' ? 'excluded_private'
      : entity.disposition==='implementation_detail' ? 'excluded_implementation_detail' : entity.disposition;
    if(entity.documentation_disposition!==correctDisposition) fail(lib+': incorrect classification for '+entity.key);
    classified.set(entity.documentation_disposition,(classified.get(entity.documentation_disposition)||0)+1);
    if(!inventory.headers.includes(entity.header)) fail(lib+': undeclared header '+entity.header);
    if(entity.source_revision!==meta.revision) fail(lib+': wrong source revision for '+entity.key);
    const sourcePrefix='https://github.com/rixcpp/'+lib+'/blob/'+meta.revision+'/'+entity.header+'#L'+entity.line;
    if(entity.source_url!==sourcePrefix) fail(lib+': broken source link for '+entity.key);
    const sourcePath=join(root,'..',lib,entity.header);
    if(!sourceCache.has(sourcePath)) {
      try { sourceCache.set(sourcePath,(await readFile(sourcePath,'utf8')).split('\n').length); }
      catch { sourceCache.set(sourcePath,null); }
    }
    const lineCount=sourceCache.get(sourcePath);
    if(lineCount!==null && (entity.line<1 || entity.line>lineCount)) fail(lib+': invalid source line for '+entity.key);
    if(entity.documentation_disposition.startsWith('excluded_')) {
      if(entity.reference_route || entity.member_anchor) fail(lib+': excluded identity has a public destination: '+entity.key);
      continue;
    }
    const route=entity.reference_route;
    const anchor=entity.member_anchor;
    if(!route?.startsWith('/libraries/'+lib+'/reference/') || !anchor) fail(lib+': missing reference destination for '+entity.key);
    const destination=route+'#'+anchor;
    if(destinations.has(destination)) fail(lib+': duplicate reference destination '+destination);
    destinations.add(destination);
    const path=routeFile(route);
    if(!await exists(path)) fail(lib+': missing page '+route);
    const body=await read(path);
    if(front(body).route!==route) fail(lib+': route mismatch on '+route);
    if(!body.includes('{#'+anchor+'}')) fail(lib+': missing member anchor '+destination);
    if(!body.includes(entity.declaration.trim())) fail(lib+': declaration mismatch for '+entity.key);
    if(!body.includes(entity.source_url)) fail(lib+': missing source link for '+entity.key);
    if(!searchRoutes.has(route) || !sitemap.includes('https://www.rixcpp.org'+route+'</loc>'))
      fail(lib+': reference page absent from search or sitemap: '+route);
  }
  for(const [kind,count] of Object.entries(meta.dispositions)) {
    if(classified.get(kind)!==count) fail(lib+': classification count changed for '+kind);
  }
  if(classified.size!==Object.keys(meta.dispositions).length) fail(lib+': unexpected classification');
  const index=await read('content/en/'+lib+'-reference.md');
  for(const destination of new Set(inventory.entities.filter(e=>e.reference_route && e.kind!=='namespace').map(e=>e.reference_route))) {
    if(!index.includes(']('+destination+')')) fail(lib+': reference index omits '+destination);
  }
  const guideDir=join(root,'content/en/libraries',lib,'docs');
  const guides=(await readdir(guideDir,{withFileTypes:true})).filter(e=>e.isDirectory()).map(e=>'/libraries/'+lib+'/docs/'+e.name+'/');
  const navigation=new Set(libraryGroups[lib].flatMap(group=>group.entries.map(([,route])=>route)));
  for(const guide of guides) {
    if(!navigation.has(guide)) fail(lib+': guide absent from navigation: '+guide);
    if(!searchRoutes.has(guide) || !sitemap.includes('https://www.rixcpp.org'+guide+'</loc>'))
      fail(lib+': guide absent from search or sitemap: '+guide);
  }
  console.log(lib.toUpperCase()+' reference coverage: '+inventory.entities.length+' identities, '+destinations.size+' public destinations, '+guides.length+' guides; '+JSON.stringify(Object.fromEntries(classified)));
}
if(sitemap.includes('/planning/') || search.some(x=>x.url.includes('/planning/'))) fail('unpublished planning content entered public indexes');
const localization=JSON.parse(await read('planning/rix-library-documentation-localization.json'));
if(localization.records.length!==182) fail('library localization inventory is incomplete');
const localizedRoutes=new Set();
for(const record of localization.records) {
  if(localizedRoutes.has(record.en_route)) fail('duplicate localization route '+record.en_route);
  localizedRoutes.add(record.en_route);
  const source=await read(record.source);
  const body=source.split(/^---\n[\s\S]*?\n---\n/)[1];
  if(!body) fail('localization source lacks body: '+record.source);
  const sha=createHash('sha256').update(body).digest('hex');
  if(sha!==record.source_sha256) fail('outdated localization fingerprint: '+record.en_route);
  const anchors=[...body.matchAll(/\{#([a-z0-9-]+)\}/g)].map(match=>match[1]);
  if(JSON.stringify(anchors)!==JSON.stringify(record.heading_anchors)) fail('localization anchors changed: '+record.en_route);
  if(record.future_fr_route!=='/fr'+record.en_route || record.translation_status!=='pending') fail('unreviewed translation status: '+record.en_route);
  if(await exists('dist'+record.future_fr_route+'index.html')) fail('unfinished French page published: '+record.future_fr_route);
}
