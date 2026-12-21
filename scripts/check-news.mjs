import { readFile, readdir, access } from 'node:fs/promises';
import { createHash } from 'node:crypto';
import { join } from 'node:path';
import { newsArticles } from './site-news.mjs';

const root = new URL('../', import.meta.url).pathname;
const read = path => readFile(join(root, path), 'utf8');
const fail = message => { throw Error(`News: ${message}`); };
const frontmatter = source => {
  const match = source.match(/^---\n([\s\S]*?)\n---\n/);
  if (!match) fail('missing frontmatter');
  const meta = Object.fromEntries(match[1].split('\n').filter(Boolean).map(line => {
    const at = line.indexOf(':');
    return [line.slice(0, at), line.slice(at + 1).trim()];
  }));
  return { meta, body: source.slice(match[0].length) };
};
const files = (await readdir(join(root, 'content/en/news'))).filter(name => name.endsWith('.md'));
const sourcePages = await Promise.all(files.map(async name => ({
  ...frontmatter(await read(`content/en/news/${name}`)),
  source: `content/en/news/${name}`, locale: 'en'
})));
const articles = newsArticles(sourcePages);
const required = new Set([
  '/news/introducing-rix/', '/news/rix-framework-0-1-0/',
  '/news/building-vix-registry-with-rix/'
]);
if (articles.length < required.size || [...required].some(route => !articles.some(x => x.meta.route === route)))
  fail('the initial three publications are incomplete');
if (new Set(articles.map(x => x.meta.route)).size !== articles.length)
  fail('duplicate article route');
const localization = JSON.parse(await read('planning/rix-news-localization.json'));
if (localization.schema_version !== 1 || localization.source_language !== 'en' ||
    localization.records.length !== articles.length + 1) fail('localization inventory is incomplete');
const expectedPages = [
  { ...frontmatter(await read('content/en/news.md')), source: 'content/en/news.md' },
  ...articles
];
const search = JSON.parse(await read('dist/search-en.json'));
const sitemap = await read('dist/sitemap.xml');
const home = await read('dist/index.html');
const index = await read('dist/news/index.html');
const feed = await read('dist/news/feed.xml');
if (index.includes('content="noindex') || !index.includes('href="/news/feed.xml"'))
  fail('News index is hidden or feed link is missing');
if ((index.match(/class="news-item__meta"/g) || []).length !== articles.length)
  fail('News index count differs from article source');
const indexPositions = articles.map(({ meta }) => index.indexOf(`href="${meta.route}"`));
const feedPositions = articles.map(({ meta }) => feed.indexOf(`<guid isPermaLink="true">https://www.rixcpp.org${meta.route}</guid>`));
if (indexPositions.some((position, index) => position < 0 || index > 0 && position <= indexPositions[index - 1]) ||
    feedPositions.some((position, index) => position < 0 || index > 0 && position <= feedPositions[index - 1]))
  fail('News index or RSS order differs from publication order');
if ((home.match(/<li><a href="\/news\/[^"/]+\/"/g) || []).length !== Math.min(3, articles.length))
  fail('homepage News entries differ from article source');
if ((feed.match(/<item>/g) || []).length !== articles.length ||
    /&(?!amp;|lt;|gt;|quot;|apos;|#\d+;|#x[0-9a-f]+;)/i.test(feed))
  fail('RSS item count or escaping is invalid');
if (!feed.startsWith('<?xml version="1.0" encoding="UTF-8"?><rss version="2.0">'))
  fail('RSS declaration or root is invalid');

const seen = new Set();
for (const page of expectedPages) {
  const { meta, body, source } = page;
  const route = meta.route;
  const record = localization.records.find(item => item.en_route === route);
  if (!record || seen.has(route)) fail(`missing or duplicate localization record: ${route}`);
  seen.add(route);
  if (record.source !== source || record.future_fr_route !== `/fr${route}` ||
      record.translation_status !== 'pending' ||
      record.source_sha256 !== createHash('sha256').update(body).digest('hex'))
    fail(`stale localization source: ${route}`);
  const headings = [...body.matchAll(/^#{1,4}\s+(.+)$/gm)].map(match => match[1]);
  if (headings.some(heading => !/\{#[a-z0-9-]+\}$/.test(heading)))
    fail(`heading lacks a stable anchor: ${route}`);
  const anchors = headings.map(heading => heading.match(/\{#([a-z0-9-]+)\}$/)[1]);
  if (new Set(anchors).size !== anchors.length ||
      JSON.stringify(anchors) !== JSON.stringify(record.heading_anchors))
    fail(`heading anchors changed: ${route}`);
  try { await access(join(root, 'dist', 'fr', route, 'index.html')); fail(`unfinished French page published: ${route}`); }
  catch (error) { if (error.code !== 'ENOENT') throw error; }
  const html = await read(`dist${route}index.html`);
  if (!html.includes(`<link rel="canonical" href="https://www.rixcpp.org${route}">`) ||
      !sitemap.includes(`<loc>https://www.rixcpp.org${route}</loc>`) ||
      !search.some(entry => entry.url === route) || html.includes('content="noindex'))
    fail(`canonical, search or sitemap missing: ${route}`);
  if (anchors.some(anchor => !html.includes(`id="${anchor}"`)))
    fail(`rendered heading anchor missing: ${route}`);
  if (route === '/news/') continue;
  const schemaText = html.match(/<script type="application\/ld\+json">([^<]+)<\/script>/)?.[1];
  const schema = schemaText && JSON.parse(schemaText);
  if (schema?.['@type'] !== 'BlogPosting' || schema.datePublished !== meta.published ||
      schema.headline !== meta.title || schema.author?.name !== meta.author ||
      !html.includes(`<time datetime="${meta.published}">`) ||
      !html.includes(`property="article:section" content="${meta.category}"`) ||
      !html.includes('property="og:type" content="article"'))
    fail(`article metadata missing: ${route}`);
  if (!index.includes(`href="${route}"`) || !feed.includes(`<guid isPermaLink="true">https://www.rixcpp.org${route}</guid>`) ||
      !feed.includes(`<pubDate>${new Date(`${meta.published}T00:00:00Z`).toUTCString()}</pubDate>`))
    fail(`index or feed entry missing: ${route}`);
}
console.log(`News coverage passed: ${articles.length} articles, RSS, metadata, search, sitemap and localization`);
