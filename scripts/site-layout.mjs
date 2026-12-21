import { frameworkGroups, frameworkPages } from './docs-navigation.mjs';
import { libraryGroups, libraryGuidePages } from './library-navigation.mjs';
import { libraries, interfaceText, primaryLabelsFr, primaryNavigation } from './site-data.mjs';

const escape = value => String(value).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;');
const localized = (url,locale,translations) => locale === 'fr' && translations[url] ? '/fr' + url : url;
const link = (label,url,locale,translations,className='') =>
  `<a${className ? ' class="'+className+'"' : ''} href="${localized(url,locale,translations)}">${escape(label)}</a>`;
const external = (label,url) => `<a href="${url}" target="_blank" rel="noopener noreferrer">${escape(label)}<span aria-hidden="true"> ↗</span></a>`;
const secondaryFr = {
  'Overview':'Vue d’ensemble','Get started':'Premiers pas','Architecture':'Architecture',
  'Production':'Production','Security':'Sécurité','Compatibility':'Compatibilité',
  'Releases':'Versions','All libraries':'Toutes les bibliothèques',
  'Framework documentation':'Documentation du framework','Framework API reference':'Référence API du framework',
  'Specifications':'Spécifications','PDF documentation':'Documentation PDF','PDF API reference':'Référence API PDF',
  'CSV documentation':'Documentation CSV','CSV API reference':'Référence API CSV'
};
const menuLabel = (label,locale) => locale === 'fr' ? secondaryFr[label] || label : label;
const activeTop = (route,item) => {
  if (item.label === 'Framework') return route === '/framework/' || route.startsWith('/framework/');
  if (item.label === 'Libraries') return route.startsWith('/libraries/');
  if (item.label === 'Docs') return route.startsWith('/docs/');
  return route === item.route || route.startsWith(item.route);
};

export function siteHeader(route,locale,translations) {
  const t=interfaceText[locale] || interfaceText.en;
  const base=locale === 'fr' ? route.slice(3) : route;
  const switcher=translations[base]
    ? `<a class="language-link" href="${locale === 'fr' ? base : '/fr'+base}" lang="${locale === 'fr' ? 'en' : 'fr'}" hreflang="${locale === 'fr' ? 'en' : 'fr'}">${locale === 'fr' ? 'English' : 'Français'}</a>`
    : '';
  const desktop=primaryNavigation.map(item => {
    const label=locale === 'fr' ? primaryLabelsFr[item.label] : item.label;
    const active=activeTop(base,item);
    if (!item.links) return `<a class="nav-direct${active ? ' is-active' : ''}" href="${localized(item.route,locale,translations)}"${active ? ' aria-current="page"' : ''}>${escape(label)}</a>`;
    const entries=item.links.map(([name,url]) => link(menuLabel(name,locale),url,locale,translations)).join('');
    return `<details class="nav-dropdown${active ? ' is-active' : ''}"><summary>${escape(label)}<span class="chevron" aria-hidden="true"></span></summary><div class="nav-popover">${entries}</div></details>`;
  }).join('');
  const mobile=primaryNavigation.map(item => {
    const label=locale === 'fr' ? primaryLabelsFr[item.label] : item.label;
    if (!item.links) return link(label,item.route,locale,translations,'mobile-direct');
    return `<details class="mobile-group"><summary>${escape(label)}</summary><div>${item.links.map(([name,url]) => link(menuLabel(name,locale),url,locale,translations)).join('')}</div></details>`;
  }).join('');
  return `<a class="skip-link" href="#main">${t.skip}</a>
<header class="site-header">
  <div class="header-inner">
    <a class="brand" href="${localized('/',locale,translations)}" aria-label="${t.home}">Rix.cpp</a>
    <nav class="desktop-nav" aria-label="Primary">${desktop}</nav>
    <div class="header-tools">
      <a class="header-tool header-tool--search" href="${localized('/search/',locale,translations)}" aria-label="${t.searchSite}"><svg viewBox="0 0 24 24" width="19" height="19" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.7"/><path d="m15.5 15.5 5.1 5.1"/></svg><span>${t.search}</span><kbd>Ctrl K</kbd></a>
      <a class="header-tool header-tool--external" href="https://github.com/rixcpp">${t.github}</a>
      ${switcher}
      <details class="mobile-nav"><summary aria-label="${t.menu}"><span class="menu-lines" aria-hidden="true"></span><span>${t.menu}</span></summary><nav aria-label="Mobile">${mobile}<div class="mobile-external">${external(t.github,'https://github.com/rixcpp')}${external(t.registry,'https://registry.vixcpp.com/')}${link(t.search,'/search/',locale,translations)}</div></nav></details>
    </div>
  </div>
</header>`;
}

export function siteFooter(locale,translations) {
  const t=interfaceText[locale] || interfaceText.en;
  const group=(title,entries) => `<div class="footer-group"><h2>${title}</h2>${entries.map(([name,url]) => url.startsWith('https:') ? external(name,url) : link(name,url,locale,translations)).join('')}</div>`;
  return `<footer class="site-footer"><div class="footer-inner">
  <div class="footer-brand"><a class="brand" href="${localized('/',locale,translations)}" aria-label="${t.home}">Rix.cpp</a></div>
  ${group('Rix',[['Framework','/framework/'],['Documentation','/docs/'],['API reference','/docs/reference/'],['Specifications','/docs/specifications/'],['Releases','/releases/']])}
  ${group('Libraries',[['All libraries','/libraries/'],['PDF','/libraries/pdf/'],['CSV','/libraries/csv/']])}
  ${group('Community',[['GitHub','https://github.com/rixcpp'],['Contribute','/community/'],['News','/news/'],['Engineering','/engineering/']])}
  ${group('Ecosystem',[['Vix.cpp','https://www.vixcpp.com/'],['Vix Registry','https://registry.vixcpp.com/'],['Softadastra','https://softadastra.com/'],['Legal & privacy','/legal/']])}
  </div><div class="footer-bottom"><span>© ${new Date().getUTCFullYear()} Softadastra</span></div></footer>`;
}

function documentationKind(route) {
  if (route.startsWith('/libraries/pdf/docs/') || route.startsWith('/libraries/pdf/reference/')) return 'pdf';
  if (route.startsWith('/libraries/csv/docs/') || route.startsWith('/libraries/csv/reference/')) return 'csv';
  if (route.startsWith('/docs/')) return 'framework';
  return null;
}
export { documentationKind };

export function docSidebar(route,locale,translations) {
  const base=locale === 'fr' ? route.slice(3) : route;
  const kind=documentationKind(base);
  if (!kind) return '';
  const t=interfaceText[locale] || interfaceText.en;
  const groups=kind === 'framework' ? frameworkGroups : libraryGroups[kind];
  const title=kind === 'framework' ? t.frameworkDocs : kind === 'pdf' ? t.pdfDocs : t.csvDocs;
  const inner=groups.map(group => {
    const current=group.entries.some(([,url]) => url===base);
    const reference=base.includes('/reference/') && (group.title === 'Reference' || group.title === 'API reference' || group.title === 'Server reference');
    const entries=group.entries.map(([name,url]) => `<a href="${localized(url,locale,translations)}"${base===url ? ' aria-current="page"' : ''}>${escape(name)}</a>`).join('');
    return `<details class="doc-nav-group"${current || reference ? ' open' : ''}><summary>${escape(group.title)}</summary><div>${entries}</div></details>`;
  }).join('');
  return `<aside class="doc-sidebar"><div class="doc-sidebar__desktop"><a class="sidebar-home" href="${localized(kind === 'framework' ? '/docs/' : '/libraries/'+kind+'/docs/',locale,translations)}">${escape(title)}</a><nav aria-label="${escape(title)}">${inner}</nav></div><details class="doc-sidebar__mobile"><summary>${t.documentMenu}</summary><nav aria-label="${escape(title)}">${inner}</nav></details></aside>`;
}

export function docAround(route,title,locale,translations) {
  const base=locale === 'fr' ? route.slice(3) : route;
  const kind=documentationKind(base) || 'framework';
  const pages=kind === 'framework' ? frameworkPages : libraryGuidePages[kind];
  const index=pages.findIndex(p => p.route===base);
  const current=index >= 0 ? pages[index] : {label:title,section:base.includes('/reference/') ? 'API reference' : 'Documentation'};
  const rootRoute=kind === 'framework' ? '/docs/' : '/libraries/'+kind+'/docs/';
  const rootTitle=kind === 'framework' ? 'Framework documentation' : kind.toUpperCase()+' documentation';
  const sectionRoute=kind === 'framework' ? '/docs/reference/' : '/libraries/'+kind+'/reference/';
  const section=current.section === 'API reference' || current.section === 'Reference' ? `<a href="${localized(sectionRoute,locale,translations)}">${escape(current.section)}</a>` : `<span>${escape(current.section)}</span>`;
  const before=`<nav class="doc-breadcrumb" aria-label="Breadcrumb"><a href="${localized(rootRoute,locale,translations)}">${rootTitle}</a><span aria-hidden="true">/</span>${section}<span aria-hidden="true">/</span><span aria-current="page">${escape(current.label)}</span></nav>`;
  const neighbors=index < 0 ? '' : [['Previous',pages[index-1]],['Next',pages[index+1]]].filter(([,p])=>p).map(([direction,p]) =>
    `<a href="${localized(p.route,locale,translations)}"><span>${escape(direction)}</span><strong>${escape(p.label)}</strong></a>`).join('');
  return {before,after:neighbors ? `<nav class="doc-pager" aria-label="Adjacent documentation pages">${neighbors}</nav>` : ''};
}

export function pageToc(html,locale) {
  const t=interfaceText[locale] || interfaceText.en;
  const headings=[...html.matchAll(/<h([23]) id="([^"]+)">([\s\S]*?)<\/h\1>/g)].map(([,level,id,label])=>({
    level:Number(level),id,text:label.replace(/<[^>]*>/g,'').replaceAll('&amp;','&').replaceAll('&lt;','<').replaceAll('&gt;','>')
  }));
  if (headings.filter(h=>h.level===2).length < 2) return '';
  const items=headings.slice(0,54).map(h=>`<a class="toc-link toc-link--${h.level}" href="#${escape(h.id)}">${escape(h.text)}</a>`).join('');
  return `<details class="page-toc"><summary>${t.onPage}</summary><nav aria-label="${t.onPage}">${items}</nav></details>`;
}

export function entryAside(route) {
  const library=libraries.find(x=>x.entry===route);
  if (!library) return '';
  return `<aside class="entry-facts" aria-label="${library.name} package details"><h2>Package</h2><dl><dt>Identity</dt><dd><code>${library.package}</code></dd><dt>Registry version</dt><dd>${library.version}</dd><dt>Requirements</dt><dd>${library.requirements}</dd></dl><div class="entry-facts__links"><a href="${library.docs}">Documentation →</a><a href="${library.reference}">API reference →</a><a href="${library.releases}">Release history →</a><a href="${library.source}">Source ↗</a><a href="${library.registry}">Registry package ↗</a></div></aside>`;
}
