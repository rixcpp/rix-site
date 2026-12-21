import { readFile, readdir, stat, writeFile } from 'node:fs/promises';
import { createHash } from 'node:crypto';
import { join, resolve } from 'node:path';

const root = resolve(new URL('..', import.meta.url).pathname);
const dist = join(root, 'dist');
const baseline = JSON.parse(await readFile(join(root, 'planning', 'REDESIGN_BASELINE.json'), 'utf8'));
const routes = [];
async function walk(directory) {
  for (const entry of await readdir(directory, { withFileTypes: true })) {
    const path = join(directory, entry.name);
    if (entry.isDirectory()) await walk(path);
    else if (path.endsWith('/index.html')) {
      routes.push('/' + path.slice(dist.length + 1).replace(/index\.html$/, ''));
    }
  }
}
await walk(dist);
routes.sort();
const assets = {};
for (const name of [
  'assets/rix.svg', 'assets/rix-mono.svg', 'assets/rix-social-mono.png', 'assets/site.css', 'assets/site.js',
  'assets/fonts/inter-latin-variable.woff2', 'assets/fonts/jetbrains-mono-latin-variable.woff2'
]) assets[name] = (await stat(join(dist, name))).size;
const logo = createHash('sha256').update(await readFile(join(dist, 'assets/rix.svg'))).digest('hex');
const inventory = {
  generated_pages: routes.length,
  original_pages: baseline.routes.length,
  removed_routes: baseline.routes.filter(route => !routes.includes(route)),
  added_routes: routes.filter(route => !baseline.routes.includes(route)),
  routes,
  asset_bytes: assets,
  official_svg_sha256: logo
};
await writeFile(join(root, 'planning', 'REDESIGN_RESULT.json'), JSON.stringify(inventory, null, 2) + '\n');
console.log('Captured ' + routes.length + ' generated routes and seven asset sizes');
