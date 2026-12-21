import { readFile } from 'node:fs/promises';

const origin = 'https://www.rixcpp.org';
const routes = [
  '/', '/framework/', '/libraries/', '/libraries/pdf/', '/libraries/csv/',
  '/docs/', '/docs/production/configuration/', '/docs/reference/router/app/',
  '/docs/specifications/', '/docs/compatibility/limitations/',
  '/libraries/pdf/docs/', '/libraries/csv/docs/',
  '/engineering/vix-registry/', '/community/', '/releases/',
  '/framework/releases/', '/libraries/pdf/releases/', '/libraries/csv/releases/',
  '/news/', '/news/introducing-rix/', '/news/rix-framework-0-1-0/',
  '/news/building-vix-registry-with-rix/'
];
const assert = (condition, message) => { if (!condition) throw Error(message); };
const get = async (url, options = {}) => fetch(url, {
  signal: AbortSignal.timeout(15000), ...options
});
for (const route of routes) {
  const response = await get(origin + route);
  assert(response.status === 200, `${route}: HTTP ${response.status}`);
  assert(response.headers.get('content-type')?.includes('text/html'), `${route}: wrong content type`);
  const html = await response.text();
  assert(html.includes('<title>') && html.includes('name="description"'), `${route}: missing page metadata`);
  assert(html.includes(`<link rel="canonical" href="${origin}${route}">`), `${route}: wrong canonical`);
  assert(html.includes(`property="og:url" content="${origin}${route}"`), `${route}: wrong social URL`);
  assert(!html.includes('name="robots" content="noindex'), `${route}: unexpected noindex`);
  assert((html.match(/<h1(?:\s|>)/g) || []).length === 1, `${route}: missing primary heading`);
}
for (const host of ['https://rixcpp.org', 'https://rix-site.vercel.app']) {
  const path = '/docs/production/configuration/?source=publication';
  const response = await get(host + path, { redirect: 'manual' });
  assert([301, 308].includes(response.status), `${host}: redirect HTTP ${response.status}`);
  assert(response.headers.get('location') === origin + path, `${host}: redirect lost path or query`);
}
const missing = await get(origin + '/no-such-rix-documentation-page/');
assert(missing.status === 404, `Missing route returned ${missing.status}`);
const sitemap = await get(origin + '/sitemap.xml');
assert(sitemap.status === 200, 'Sitemap unavailable');
const sitemapXml = await sitemap.text();
const expectedSitemap = await readFile(new URL('../dist/sitemap.xml', import.meta.url), 'utf8');
assert(sitemapXml === expectedSitemap, 'Deployed sitemap differs from the final local build');
for (const route of routes) assert(sitemapXml.includes(`<loc>${origin}${route}</loc>`), `${route}: absent from sitemap`);
assert(!sitemapXml.includes('/search/') && !sitemapXml.includes('/planning/'), 'Unpublished route in sitemap');
const robots = await get(origin + '/robots.txt');
assert(robots.status === 200 && (await robots.text()).includes(`Sitemap: ${origin}/sitemap.xml`), 'Robots sitemap missing');
const rss = await get(origin + '/news/feed.xml');
const rssXml = await rss.text();
const expectedRss = await readFile(new URL('../dist/news/feed.xml', import.meta.url), 'utf8');
assert(rss.status === 200 && rssXml === expectedRss, 'Deployed News RSS differs from the final local build');
const search = await get(origin + '/search-en.json');
const entries = await search.json();
const expectedEntries = JSON.parse(await readFile(new URL('../dist/search-en.json', import.meta.url), 'utf8'));
assert(search.status === 200 && JSON.stringify(entries) === JSON.stringify(expectedEntries) &&
  entries.some(entry => entry.url === '/news/building-vix-registry-with-rix/'), 'Search index incomplete');
for (const asset of ['/assets/site.css','/assets/site.js','/assets/rix-mono.svg',
  '/assets/rix-social-mono.png','/assets/fonts/inter-latin-variable.woff2']) {
  const response = await get(origin + asset);
  assert(response.status === 200, `${asset}: HTTP ${response.status}`);
}
console.log(`Production verified: ${routes.length} routes, both redirects, 404, ${
  (sitemapXml.match(/<url>/g) || []).length} sitemap URLs, RSS, search and assets`);
