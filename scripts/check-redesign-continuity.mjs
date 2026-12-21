import { readFile, readdir } from 'node:fs/promises';
import { createHash } from 'node:crypto';
import { join, resolve } from 'node:path';

const root = resolve(new URL('..', import.meta.url).pathname);
const baseline = JSON.parse(await readFile(join(root, 'planning', 'REDESIGN_BASELINE.json'), 'utf8'));
const actualRoutes = new Set();
async function walk(directory) {
  for (const item of await readdir(directory, { withFileTypes: true })) {
    const full = join(directory, item.name);
    if (item.isDirectory()) await walk(full);
    else if (full.endsWith('/index.html')) {
      actualRoutes.add('/' + full.slice(join(root, 'dist').length + 1).replace(/index\.html$/, ''));
    }
  }
}
await walk(join(root, 'dist'));
const missing = baseline.routes.filter(route => !actualRoutes.has(route));
if (missing.length) throw Error('Previously published routes missing: ' + missing.join(', '));
const reviewedLandingChanges = new Set(['content/en/engineering.md', 'content/en/news.md']);
for (const [name, digest] of Object.entries(baseline.content_sha256)) {
  if (reviewedLandingChanges.has(name)) continue;
  const actual = createHash('sha256').update(await readFile(join(root, name))).digest('hex');
  if (actual !== digest) throw Error('Technical content changed during visual redesign: ' + name);
}
const sitemap = await readFile(join(root, 'dist', 'sitemap.xml'), 'utf8');
const search = JSON.parse(await readFile(join(root, 'dist', 'search-en.json'), 'utf8'));
for (const route of baseline.routes) {
  if (!search.some(entry => entry.url === route)) throw Error('Search route missing: ' + route);
}
if (sitemap.includes('/planning/') || search.some(entry => entry.url.includes('/planning/'))) {
  throw Error('Internal planning content published');
}
console.log('Redesign continuity passed: ' + baseline.routes.length + ' routes and ' +
  (Object.keys(baseline.content_sha256).length - reviewedLandingChanges.size) +
  ' Markdown sources match the reviewed baseline; two landing indexes are separately reviewed');
