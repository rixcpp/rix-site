import { readFile, writeFile, mkdir, readdir, cp, rm } from 'node:fs/promises';
import { join, dirname, relative } from 'node:path';
import { marked } from 'marked';
import hljs from 'highlight.js';
import { siteHeader, siteFooter, docSidebar, docAround, pageToc, entryAside, documentationKind } from './site-layout.mjs';
import { home, libraryCatalog } from './site-pages.mjs';
import { newsArticles, newsDate, newsFeed, newsIndex } from './site-news.mjs';
import { interfaceText, libraries } from './site-data.mjs';

const root = new URL('../', import.meta.url).pathname;
const out = join(root, 'dist');
const origin = 'https://www.rixcpp.org';
const escape = value => String(value).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;');
const slug = value => value.toLowerCase().replace(/<[^>]*>/g,'').replace(/[^a-z0-9]+/g,'-').replace(/^-|-$/g,'');
let currentLocale = 'en';

function panel(code,language='text',locale='en') {
  const t=interfaceText[locale] || interfaceText.en;
  const names={cpp:'C++',toml:'TOML',bash:'Bash',sh:'Bash',terminal:'Terminal',console:'Terminal',json:'JSON',http:'HTTP'};
  const terminal=language==='terminal' || language==='console';
  const commands=terminal ? code.split('\n').filter(line=>line.startsWith('$ ')).map(line=>line.slice(2)).join('\n') : '';
  const highlighted=terminal
    ? code.split('\n').map(line => line.startsWith('$ ')
      ? `<span class="terminal-prompt">$ </span><span class="terminal-command">${escape(line.slice(2))}</span>`
      : `<span class="terminal-output">${escape(line)}</span>`).join('\n')
    : hljs.getLanguage(language) ? hljs.highlight(code,{language}).value : escape(code);
  const label=names[language] || language;
  const copyCommands=commands ? `<button type="button" data-copy="${escape(commands)}" aria-label="${t.copyCommands}">${t.copyCommands}</button>` : '';
  return `<div class="code-panel${terminal ? ' code-panel--terminal' : ''}"><div class="code-panel__top"><span>${escape(label)}</span><div class="code-panel__actions">${copyCommands}<button type="button" data-copy="${escape(code)}" aria-label="${terminal ? 'Copy transcript' : 'Copy code'}">${commands ? t.copyAll : t.copy}</button></div></div><pre tabindex="0" aria-label="${escape(label)} code"><code class="hljs language-${escape(language)}">${highlighted}</code></pre></div>`;
}

marked.use({
  gfm:true,
  renderer:{
    code({text,lang}) { return panel(text,(lang || 'text').trim(),currentLocale); },
    heading({tokens,depth}) {
      const raw=this.parser.parseInline(tokens);
      const explicit=raw.match(/\s*\{#([a-z0-9-]+)\}\s*$/i);
      const label=explicit ? raw.replace(explicit[0],'') : raw;
      const id=explicit ? explicit[1] : slug(label);
      return `<h${depth} id="${id}">${label}</h${depth}>`;
    }
  }
});
function renderMarkdown(body) {
  return marked.parse(body)
    .replaceAll('<table>', '<div class="table-scroll" tabindex="0"><table>')
    .replaceAll('</table>', '</table></div>')
    .replace(/<thead>[\s\S]*?<\/thead>/g, head => head.replace(/<th(?=[\s>])/g, '<th scope="col"'));
}

async function walk(dir) {
  const paths=[];
  for (const entry of await readdir(dir,{withFileTypes:true})) {
    const path=join(dir,entry.name);
    if (entry.isDirectory()) paths.push(...await walk(path));
    else if (path.endsWith('.md')) paths.push(path);
  }
  return paths;
}
function frontmatter(source) {
  const match=source.match(/^---\n([\s\S]*?)\n---\n/);
  if (!match) throw Error('Missing frontmatter');
  const meta=Object.fromEntries(match[1].split('\n').filter(Boolean).map(line=>{
    const at=line.indexOf(':');
    return [line.slice(0,at).trim(),line.slice(at+1).trim()];
  }));
  if (!meta.title || !meta.description || !meta.route) throw Error('Missing page metadata');
  return {meta,body:source.slice(match[0].length)};
}
function sectionFor(route) {
  if (route.startsWith('/libraries/pdf/reference/')) return 'PDF API reference';
  if (route.startsWith('/libraries/csv/reference/')) return 'CSV API reference';
  if (route.startsWith('/libraries/pdf/')) return 'PDF library';
  if (route.startsWith('/libraries/csv/')) return 'CSV library';
  if (route.startsWith('/docs/reference/')) return 'Framework API reference';
  if (route.startsWith('/docs/specifications/')) return 'Specifications';
  if (route.startsWith('/docs/')) return 'Framework documentation';
  if (route.startsWith('/engineering/')) return 'Engineering';
  if (route.startsWith('/news/')) return 'News';
  if (route.startsWith('/releases/') || route.includes('/releases/')) return 'Releases';
  return 'Rix.cpp';
}
function pageKind(route) {
  if (documentationKind(route)) return route.includes('/reference/') ? 'reference' : 'documentation';
  if (route === '/libraries/') return 'catalog';
  if (route === '/libraries/pdf/' || route === '/libraries/csv/') return 'library-entry';
  if (route === '/framework/') return 'framework-entry';
  if (route === '/') return 'home';
  if (route === '/news/') return 'news-index';
  if (route.startsWith('/news/')) return 'news-article';
  if (route === '/search/') return 'search';
  return 'interior';
}
function pageTitle(meta, route) {
  if (route === '/') return 'Rix.cpp | Native C++ Web Framework and Libraries';
  const landing = {
    '/framework/': 'Rix Framework | Native C++ Web Development',
    '/libraries/': 'C++ Libraries | Rix.cpp',
    '/libraries/pdf/': 'PDF Generation Library for C++ | Rix.cpp',
    '/libraries/csv/': 'CSV Parser and Writer for C++ | Rix.cpp'
  };
  if (landing[route]) return landing[route];
  if (route === '/docs/') return 'Rix Framework Documentation | Rix.cpp';
  if (route === '/docs/reference/') return 'Rix Framework API Reference | Rix.cpp';
  if (route.startsWith('/docs/reference/')) return `${meta.title} | Rix API Reference`;
  if (route.startsWith('/docs/')) return `${meta.title} | Rix Framework`;
  for (const library of libraries) {
    if (route === library.docs) return `${library.name} Documentation | Rix.cpp`;
    if (route === library.reference) return `${library.name} API Reference | Rix.cpp`;
    if (route.startsWith(library.reference)) return `${meta.title} | ${library.name} API Reference`;
    if (route.startsWith(library.entry)) return `${meta.title} | Rix.cpp`;
  }
  if (route === '/news/') return 'News | Rix.cpp';
  if (route.startsWith('/news/')) return `${meta.title} | Rix News`;
  return `${meta.title} | Rix.cpp`;
}
function softwareFor(route, meta) {
  const library = libraries.find(item => item.entry === route);
  if (library) return {
    '@type': 'SoftwareSourceCode', name: `${library.name} C++ library`,
    description: meta.description, codeRepository: library.source,
    programmingLanguage: 'C++', version: library.version,
    license: `${library.source}/blob/main/LICENSE`
  };
  if (route === '/framework/') return {
    '@type': 'SoftwareSourceCode', name: 'Rix Framework',
    description: meta.description, codeRepository: 'https://github.com/rixcpp/rix',
    programmingLanguage: 'C++', version: '0.1.0',
    license: 'https://github.com/rixcpp/rix/blob/main/LICENSE'
  };
  return null;
}
function page(meta,html,locale='en',translations={}) {
  const route=meta.route;
  const kind=pageKind(route);
  const title=pageTitle(meta,route);
  const canonical=origin+route;
  const baseRoute=locale === 'fr' ? route.slice(3) : route;
  const alternate=translations[baseRoute]
    ? `<link rel="alternate" hreflang="fr" href="${origin}/fr${baseRoute}"><link rel="alternate" hreflang="en" href="${origin}${baseRoute}"><link rel="alternate" hreflang="x-default" href="${origin}${baseRoute}">`
    : '';
  const article=kind==='news-article';
  const schema={'@context':'https://schema.org','@type':article ? 'BlogPosting' : route==='/' ? 'WebSite' : 'WebPage',
    name:meta.title,url:canonical,description:meta.description,inLanguage:locale,
    publisher:{'@type':'Organization',name:'Softadastra',url:'https://softadastra.com/'},
    ...(softwareFor(route,meta) ? {mainEntity:softwareFor(route,meta)} : {}),
    ...(article ? {headline:meta.title,datePublished:meta.published,dateModified:meta.published,
      author:{'@type':'Organization',name:meta.author,url:'https://github.com/rixcpp'},
      image:`${origin}/assets/rix-social-mono.png`} : {})};
  const doc=kind==='documentation' || kind==='reference';
  const around=doc ? docAround(route,meta.title,locale,translations) : null;
  const toc=doc ? pageToc(html,locale) : '';
  let body;
  if (kind==='home') body=html;
  else if (doc) body=`<div class="doc-layout">${docSidebar(route,locale,translations)}<article class="prose doc-content">${around.before}${toc}${html}${around.after}</article></div>`;
  else if (kind==='library-entry') body=`<div class="entry-layout"><article class="prose page-article">${html}</article>${entryAside(route)}</div>`;
  else if (kind==='catalog') body=html;
  else if (article) body=`<div class="page-shell"><article class="prose page-article news-article"><div class="article-meta"><time datetime="${meta.published}">${newsDate(meta.published,locale)}</time><span>${escape(meta.category)}</span><span>${interfaceText[locale]?.by || 'By'} ${escape(meta.author)}</span></div>${html}</article></div>`;
  else if (kind==='news-index') body=`<div class="page-shell"><article class="prose page-article news-index">${html}</article></div>`;
  else body=`<div class="page-shell"><article class="prose page-article">${html}</article></div>`;
  const rssAlternate=route==='/' || route.startsWith('/news/')
    ? `<link rel="alternate" type="application/rss+xml" title="Rix.cpp News" href="${origin}/news/feed.xml">` : '';
  const articleMeta=article ? `<meta name="author" content="${escape(meta.author)}"><meta property="article:published_time" content="${meta.published}"><meta property="article:section" content="${escape(meta.category)}">` : '';
  return `<!doctype html><html lang="${locale}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="color-scheme" content="dark"><style>html{background:#000;color:#fff}</style><title>${escape(title)}</title><meta name="description" content="${escape(meta.description)}"><meta name="robots" content="${escape(meta.robots || 'index, follow')}">${meta.error ? '' : `<link rel="canonical" href="${canonical}">`}${alternate}${rssAlternate}<meta property="og:type" content="${article ? 'article' : 'website'}"><meta property="og:site_name" content="Rix.cpp"><meta property="og:title" content="${escape(title)}"><meta property="og:description" content="${escape(meta.description)}"><meta property="og:url" content="${canonical}"><meta property="og:image" content="${origin}/assets/rix-social-mono.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="1200"><meta property="og:image:alt" content="Official Rix.cpp emblem">${articleMeta}<meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="${origin}/assets/rix-social-mono.png"><meta name="twitter:image:alt" content="Official Rix.cpp emblem"><meta name="twitter:title" content="${escape(title)}"><meta name="twitter:description" content="${escape(meta.description)}"><link rel="icon" href="/assets/rix-mono.svg" type="image/svg+xml"><link rel="preload" href="/assets/fonts/inter-latin-variable.woff2" as="font" type="font/woff2" crossorigin><link rel="stylesheet" href="/assets/site.css">${meta.error ? '' : `<script type="application/ld+json">${JSON.stringify(schema)}</script>`}<script src="/assets/site.js" defer></script></head><body data-page-kind="${kind}">${siteHeader(route,locale,translations)}<main id="main" class="${doc ? 'doc-main' : 'page-main'}">${body}</main>${siteFooter(locale,translations)}</body></html>`;
}

await rm(out,{recursive:true,force:true});
await mkdir(out,{recursive:true});
await cp(join(root,'public'),out,{recursive:true});
const sourceFiles=await walk(join(root,'content'));
const translations={};
const docs=[];
for (const file of sourceFiles) {
  const locale=relative(join(root,'content'),file).split('/')[0];
  const {meta,body}=frontmatter(await readFile(file,'utf8'));
  if (locale==='fr') translations[meta.route]=true;
  docs.push({meta,body,locale,file});
}
const articles=newsArticles(docs);
const newsLanding=docs.find(({meta,locale})=>locale==='en' && meta.route==='/news/');
if (!newsLanding) throw Error('News landing page is missing');
newsLanding.custom=newsIndex(articles);
const pages=[{meta:{title:'Rix.cpp',description:'Rix is a native C++ web framework and a growing ecosystem of reusable libraries.',route:'/'},body:'',locale:'en',custom:home(panel,articles.slice(0,3))}];
pages.push(...docs);
const routes=new Set();
const indexed=new Set();
const search={};
for (const source of pages) {
  const {meta,locale}=source;
  if (!/^\/(?:[a-z0-9.-]+\/)*$/.test(meta.route) || meta.route.includes('..')) throw Error(`Invalid route ${meta.route}`);
  const route=locale==='fr' ? '/fr'+meta.route : meta.route;
  if (routes.has(route)) throw Error(`Duplicate route ${route}`);
  routes.add(route);
  if (!meta.robots?.startsWith('noindex')) indexed.add(route);
  currentLocale=locale;
  const html=source.custom || (route==='/libraries/' && locale==='en' ? libraryCatalog() : renderMarkdown(source.body));
  const destination=join(out,route,'index.html');
  await mkdir(dirname(destination),{recursive:true});
  await writeFile(destination,page({...meta,route},html,locale,translations));
  const headings=[...source.body.matchAll(/^#{1,4}\s+(.+)$/gm)].map(m=>m[1].replace(/\{#.*?\}/g,'').replaceAll('`',''));
  const members=[...source.body.matchAll(/^###\s+`([^`]+)`\s+\{#([a-z0-9-]+)\}/gm)].map(m=>({name:m[1],anchor:m[2]}));
  const terms=headings.map(x=>meta.title.startsWith('rix::') ? meta.title+'::'+x : x).join(' ');
  const plain=source.body.replace(/```[\s\S]*?```/g,' ').replace(/<[^>]+>/g,' ').replace(/[#*`\[\]()]/g,' ');
  (search[locale] ||= []).push({title:meta.title,description:meta.description,url:route,section:sectionFor(route),body:plain.slice(0,7000),terms,members});
}
for (const [locale,entries] of Object.entries(search)) await writeFile(join(out,`search-${locale}.json`),JSON.stringify(entries));
await writeFile(join(out,'news','feed.xml'),newsFeed(articles,origin));
const urls=[...indexed].sort().map(route=>`<url><loc>${origin}${route}</loc></url>`).join('');
await writeFile(join(out,'sitemap.xml'),`<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">${urls}</urlset>`);
await writeFile(join(out,'robots.txt'),`User-agent: *\nAllow: /\nSitemap: ${origin}/sitemap.xml\n`);
const missing=`<p class="section-kicker">404</p><h1>Page not found</h1><p>This address does not match a published Rix page. Use search or return to the documentation.</p><div class="section-links"><a href="/search/">Search the site →</a><a href="/docs/">Framework documentation →</a><a href="/libraries/">Libraries →</a></div>`;
await writeFile(join(out,'404.html'),page({title:'Page not found',description:'The requested Rix page could not be found.',route:'/404/',robots:'noindex, follow',error:true},missing));
console.log(`Built ${pages.length} static pages to dist/`);
