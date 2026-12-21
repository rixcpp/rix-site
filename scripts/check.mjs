import { readFile, readdir, stat } from 'node:fs/promises';
import { join, resolve, dirname } from 'node:path';
import { createHash } from 'node:crypto';
import { frameworkPages } from './docs-navigation.mjs';
const root = resolve(new URL('../dist',import.meta.url).pathname);
const mode = process.argv[2] || 'all';
const failures = [];
const assert = (okay,message) => { if (!okay) failures.push(message); };
async function walk(dir) {
  const result=[];
  for (const e of await readdir(dir,{withFileTypes:true})) {
    const p=join(dir,e.name);
    if (e.isDirectory()) result.push(...await walk(p)); else result.push(p);
  }
  return result;
}
const files=await walk(root);
const css=await readFile(join(root,'assets','site.css'),'utf8');
assert(css.includes('--background:#000'), 'pure-black design token missing');
assert(css.includes('--accent:#fff'), 'monochrome accent missing');
assert(css.includes('--link:#8ab4f8') && css.includes('--link-visited:#c58af9'), 'content link colors missing');
assert(!/#6ce0a3|#32c781|#19945e/i.test(css), 'former green interface color remains');
const logoDigest=createHash('sha256').update(await readFile(join(root,'assets','rix.svg'))).digest('hex');
assert(logoDigest==='546981d4f0f135d35d635eb49db56b1b7f0f69af59228c3677bc1c1b74998b26','approved source SVG changed');
const htmlFiles=files.filter(x=>x.endsWith('.html') && !x.endsWith('/404.html'));
const errorPage=await readFile(join(root,'404.html'),'utf8');
assert(errorPage.includes('name="robots" content="noindex, follow"'),'404 page must be noindex');
assert(errorPage.includes('<h1>Page not found</h1>'),'404 page missing title');
const routes=new Set(htmlFiles.map(x=>'/'+x.slice(root.length+1).replace(/index\.html$/,'')));
const incoming=new Map([...routes].map(route=>[route,0]));
const planned=JSON.parse(await readFile(resolve(root,'../planning/rix-documentation-localization.json'),'utf8'));
const functional=frameworkPages.filter(p=>['Start','Framework','Architecture','Production','Security'].includes(p.section));
assert(planned.pages.length===functional.length,'functional documentation inventory count differs');
for (const entry of functional) {
  assert(routes.has(entry.route),`documentation navigation target missing: ${entry.route}`);
  const record=planned.pages.find(p=>p.route===entry.route);
  assert(Boolean(record),`documentation inventory entry missing: ${entry.route}`);
  if (!record) continue;
  const source=await readFile(resolve(root,'..',record.source),'utf8');
  const body=source.split('---\n',3)[2];
  const fingerprint=createHash('sha256').update(body).digest('hex');
  assert(record.source_sha256===fingerprint,`documentation source fingerprint changed: ${entry.route}`);
  assert(record.version==='0.1.0' && source.includes('version: 0.1.0'),`documentation version mismatch: ${entry.route}`);
  assert(record.fr_route==='/fr'+entry.route,`French route mismatch: ${entry.route}`);
  if (record.fr_status==='not translated') assert(!routes.has(record.fr_route),`unreviewed French route published: ${entry.route}`);
}
const titles=new Set();
const descriptions=new Set();
let indexed=0;
const pageIds=new Map();
for (const file of htmlFiles) {
  const html=await readFile(file,'utf8');
  const route='/'+file.slice(root.length+1).replace(/index\.html$/,'');
  pageIds.set(route,new Set([...html.matchAll(/\bid="([^"]+)"/g)].map(m=>m[1])));
}
for (const file of htmlFiles) {
  const html=await readFile(file,'utf8');
  const route='/'+file.slice(root.length+1).replace(/index\.html$/,'');
  if (mode==='all'||mode==='content') {
    assert((html.match(/<h1(?:\s|>)/g)||[]).length===1,`${route}: expected one h1`);
    assert(html.includes('id="main"'),`${route}: missing main landmark`);
    assert(!html.includes('planning/')&&!html.includes('/home/softadastra/'),`${route}: private path leak`);
    for (const m of html.matchAll(/<div class="code-panel(?: code-panel--terminal)?">[\s\S]*?<\/div><pre>/g)) assert(m[0].includes('data-copy='),`${route}: code without copy control`);
  }
  if (mode==='all'||mode==='seo') {
    const title=html.match(/<title>(.*?)<\/title>/)?.[1];
    const description=html.match(/<meta name="description" content="([^"]+)"/)?.[1];
    assert(Boolean(title),`${route}: missing title`);
    assert(!titles.has(title),`${route}: duplicate title`); titles.add(title);
    assert(!title?.includes('`'),`${route}: Markdown marker in title`);
    assert(Boolean(description),`${route}: missing description`);
    assert(!descriptions.has(description),`${route}: duplicate description`); descriptions.add(description);
    assert(html.includes(`<link rel="canonical" href="https://www.rixcpp.org${route}"`),`${route}: incorrect canonical`);
    const schemaSource=html.match(/<script type="application\/ld\+json">([\s\S]*?)<\/script>/)?.[1];
    assert(Boolean(schemaSource),`${route}: missing structured data`);
    if (schemaSource) {
      try {
        const schema=JSON.parse(schemaSource);
        assert(schema.url===`https://www.rixcpp.org${route}`,`${route}: structured data URL mismatch`);
        assert(schema.description && schema.publisher?.name==='Softadastra',`${route}: structured data identity mismatch`);
        if (['/framework/','/libraries/pdf/','/libraries/csv/'].includes(route))
          assert(schema.mainEntity?.['@type']==='SoftwareSourceCode' && schema.mainEntity.codeRepository,
            `${route}: software source identity missing`);
      } catch { assert(false,`${route}: invalid JSON-LD`); }
    }
    assert(html.includes('property="og:title"'),`${route}: missing Open Graph`);
    assert(html.includes('property="og:description"') && html.includes(`property="og:url" content="https://www.rixcpp.org${route}"`),`${route}: incomplete Open Graph`);
    assert(html.includes('property="og:image:width" content="1200"') && html.includes('property="og:image:height" content="1200"'),`${route}: missing social image dimensions`);
    assert(html.includes('name="twitter:card"') && html.includes('name="twitter:image:alt"'),`${route}: incomplete social metadata`);
    assert(html.includes('href="/assets/rix-mono.svg"'),`${route}: monochrome favicon missing`);
    assert(html.includes('/assets/rix-social-mono.png'),`${route}: monochrome social asset missing`);
    if (!html.includes('name="robots" content="noindex, follow"')) indexed++;
  }
  if (mode==='all'||mode==='links') {
    for (const match of html.matchAll(/\b(?:href|src)="([^"]+)"/g)) {
      const target=match[1].split('#')[0].split('?')[0];
      if (!target.startsWith('/') || target.startsWith('//')) continue;
      if (target.endsWith('/')) {
        assert(routes.has(target),`${route}: missing route ${target}`);
        if (target!==route && incoming.has(target)) incoming.set(target,incoming.get(target)+1);
      }
      else assert(files.includes(join(root,target)),`${route}: missing asset ${target}`);
    }
    const ids=new Set([...html.matchAll(/\bid="([^"]+)"/g)].map(m=>m[1]));
    for (const m of html.matchAll(/href="#([^"]+)"/g)) assert(ids.has(m[1]),`${route}: missing fragment ${m[1]}`);
    for (const m of html.matchAll(/href="(\/[^"?#]+\/)#([^"?]+)"/g)) {
      assert(pageIds.get(m[1])?.has(m[2]),`${route}: missing target fragment ${m[1]}#${m[2]}`);
    }
  }
}
if (mode==='all'||mode==='links') for (const [route,count] of incoming) {
  if (route!=='/') assert(count>0,`${route}: public page has no incoming site link`);
}
const sitemap=await readFile(join(root,'sitemap.xml'),'utf8');
const robots=await readFile(join(root,'robots.txt'),'utf8');
assert(!files.some(x=>x.includes('/planning/')), 'internal planning file in dist');
assert(!sitemap.includes('/planning/'), 'planning route in sitemap');
assert(sitemap.includes('https://www.rixcpp.org/'), 'sitemap hostname');
assert(robots.includes('Sitemap: https://www.rixcpp.org/sitemap.xml'), 'robots sitemap');
if (mode==='all'||mode==='seo') assert((sitemap.match(/<url>/g)||[]).length===indexed, 'sitemap indexed-page count differs');
if (failures.length) { console.error(failures.join('\n')); process.exitCode=1; }
else console.log(`Checked ${htmlFiles.length} pages: ${mode}`);
