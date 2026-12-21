import { chromium } from 'playwright-core';
import { spawn } from 'node:child_process';
import { mkdir, mkdtemp, readFile, rm } from 'node:fs/promises';
import { join } from 'node:path';
import { tmpdir } from 'node:os';
import axe from 'axe-core';

const root = new URL('../', import.meta.url).pathname;
const port = 18000 + Math.floor(Math.random() * 32000);
const base = 'http://127.0.0.1:' + port;
const server = spawn(process.execPath, ['scripts/dev.mjs'], {
  cwd: root, stdio: 'pipe',
  env: { ...process.env, PORT: String(port), RIX_PREVIEW_ONLY: '1' }
});
server.stderr.on('data', chunk => process.stderr.write(chunk));
server.on('exit', (code, signal) => {
  if (code !== 0 || signal) console.error('Preview server exited:', code, signal);
});
const assert = (value, message) => { if (!value) throw Error(message); };
let browser;
try {
  for (let i = 0; i < 40; i++) {
    try { if ((await fetch(base)).ok) break; } catch {}
    await new Promise(resolve => setTimeout(resolve, 150));
    if (i === 39) throw Error('Preview server did not start');
  }
  browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', headless: true, args: ['--no-sandbox'] });
  const searchEntries = JSON.parse(await readFile(join(root, 'dist', 'search-en.json'), 'utf8'));
  const newsRouteCount = searchEntries.filter(entry => entry.url.startsWith('/news/') && entry.url !== '/news/').length;
  const routes = [
    '/', '/framework/', '/libraries/', '/libraries/pdf/', '/libraries/csv/', '/docs/',
    '/docs/architecture/execution-model/', '/docs/production/configuration/', '/docs/security/https/',
    '/docs/reference/router/app/', '/docs/reference/server/concurrentserverconfig/',
    '/docs/specifications/', '/docs/compatibility/limitations/',
    '/libraries/pdf/docs/tables/', '/libraries/pdf/reference/types/document/',
    '/libraries/csv/docs/configuration/', '/libraries/csv/reference/types/options/',
    '/engineering/vix-registry/', '/community/', '/news/',
    '/news/introducing-rix/', '/news/rix-framework-0-1-0/',
    '/news/building-vix-registry-with-rix/', '/releases/', '/search/'
  ];
  const screenshotDir = join(root, 'planning', 'screenshots');
  await mkdir(screenshotDir, { recursive: true });
  for (const width of [360, 390, 768, 1024, 1440, 1920]) {
    const context = await browser.newContext({ viewport: { width, height: width < 600 ? 844 : 900 } });
    const page = await context.newPage();
    for (const route of routes) {
      const response = await page.goto(base + route);
      assert(response?.ok(), width + ' ' + route + ': HTTP ' + response?.status());
      assert(await page.locator('h1').count() === 1, route + ': expected one h1');
      if (route === '/') {
        assert(await page.locator('.home-libraries thead th').allTextContents().then(x => x.join('|')) ===
          'Library|Description|Documentation', 'Homepage library headings changed');
        assert(await page.locator('.home-libraries tbody tr').count() === 2,
          'Homepage library table is incomplete');
        assert(await page.locator('.home-news li').count() === Math.min(3, newsRouteCount),
          'Homepage News entries are incomplete');
      }
      if (route === '/libraries/') {
        assert(await page.locator('.catalog-table thead th').allTextContents().then(x => x.join('|')) ===
          'Library|Description|Version|Requirements|Links', 'Catalog table headings changed');
        assert(await page.locator('.catalog-table tbody tr').count() === 2,
          'Published library directory is incomplete');
        if (width < 600) assert(await page.locator('.catalog-scroll').evaluate(element =>
          element.scrollWidth > element.clientWidth), 'Mobile catalog table should scroll inside its container');
      }
      if (route === '/news/') assert(await page.locator('.news-list li').count() === newsRouteCount,
        'News index is incomplete');
      if (route.startsWith('/news/') && route !== '/news/') {
        const schema = JSON.parse(await page.locator('script[type="application/ld+json"]').textContent());
        const date = await page.locator('.article-meta time').getAttribute('datetime');
        assert(schema['@type'] === 'BlogPosting' && schema.datePublished === date &&
          schema.author.name === 'Rix.cpp', route + ': article metadata is incomplete');
      }
      assert(!await page.evaluate(() => document.documentElement.scrollWidth > innerWidth + 1),
        width + ' ' + route + ': horizontal overflow');
      assert(await page.evaluate(() => getComputedStyle(document.documentElement).backgroundColor) === 'rgb(0, 0, 0)',
        route + ': dark background missing');
      assert(await page.evaluate(() => ['body', '.site-header', '.site-footer', '.hero', '.home-section']
        .flatMap(selector => [...document.querySelectorAll(selector)])
        .every(element => getComputedStyle(element).backgroundColor === 'rgb(0, 0, 0)')),
        route + ': nonblack page background');
      if ([390, 1440, 1920].includes(width) || ['/', '/libraries/', '/docs/architecture/execution-model/'].includes(route)) {
        const label = route === '/' ? 'home' : route.split('/').filter(Boolean).join('-');
        await page.screenshot({ path: join(screenshotDir, label + '-' + width + '.png'), fullPage: route === '/' || width >= 768 });
      }
    }
    await context.close();
  }
  const context = await browser.newContext({ viewport: { width: 1440, height: 900 }, permissions: ['clipboard-read', 'clipboard-write'] });
  const page = await context.newPage();
  async function copyCheck(route, button, expected) {
    await page.goto(base + route);
    const control = page.locator(button).first();
    await control.click();
    await page.waitForFunction(selector => document.querySelector(selector)?.dataset.copyState === 'success', button);
    assert((await page.evaluate(() => navigator.clipboard.readText())).includes(expected), route + ': copy failed');
  }
  await copyCheck('/libraries/csv/', '[data-copy]', 'vix add rixcpp/csv');
  await copyCheck('/docs/first-application/', '[aria-label="Copy commands"]', 'vix add rixcpp/rix --version exact=0.1.0');
  await copyCheck('/docs/first-application/', '[aria-label="Copy code"]', "target = 'rix'");
  await copyCheck('/libraries/pdf/docs/installation/', '[aria-label="Copy commands"]', 'vix add rixcpp/pdf --version exact=0.1.0');
  await copyCheck('/libraries/csv/reference/types/options/', '[aria-label="Copy code"]', 'struct Options');

  const auditRoutes = searchEntries.map(entry => entry.url);
  let auditContext;
  let auditPage;
  for (let index = 0; index < auditRoutes.length; index++) {
    if (index % 40 === 0) {
      await auditContext?.close();
      auditContext = await browser.newContext({ viewport: { width: 1440, height: 900 } });
      auditPage = await auditContext.newPage();
      console.log('Accessibility batch ' + (Math.floor(index / 40) + 1) + ' of ' + Math.ceil(auditRoutes.length / 40));
    }
    const route = auditRoutes[index];
    const response = await auditPage.goto(base + route);
    assert(response?.ok(), route + ': HTTP ' + response?.status());
    await auditPage.addScriptTag({ content: axe.source });
    const violations = await auditPage.evaluate(async () => (await axe.run(document, {
      runOnly: { type: 'tag', values: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa'] }
    })).violations);
    assert(!violations.length, route + ': WCAG violations ' + violations.map(v => v.id).join(', '));
  }
  await auditContext?.close();
  await page.goto(base + '/search/?q=PDF');
  await page.waitForSelector('.search-result');
  assert(await page.locator('.search-result').count() > 0, 'Search returned no results');
  await page.goto(base + '/search/?q=rix%3A%3Acsv%3A%3AOptions');
  await page.waitForSelector('.search-result');
  assert((await page.locator('.search-result a').first().getAttribute('href')) ===
    '/libraries/csv/reference/types/options/', 'Qualified C++ search failed');
  await page.goto(base + '/search/?q=max_field_size');
  await page.waitForSelector('.search-result');
  assert((await page.locator('.search-result a').first().getAttribute('href'))?.includes('#max-field-size'),
    'Member anchor search failed');
  await page.goto(base + '/');
  await page.keyboard.press('Control+k');
  await page.waitForURL('**/search/**');
  assert(page.url().includes('/search/'), 'Ctrl+K failed');
  await page.goto(base + '/libraries/');
  assert(await page.locator('.catalog-table tbody tr').count() === 2, 'Published library directory failed');
  const feed = await page.request.get(base + '/news/feed.xml');
  assert(feed.ok(), 'News RSS is not served');
  const feedXml = await feed.text();
  const rss = await page.evaluate(xml => new DOMParser().parseFromString(xml, 'application/xml')
    .documentElement.outerHTML, feedXml);
  assert(!rss.includes('parsererror') && rss.startsWith('<rss') &&
    (rss.match(/<item>/g) || []).length === newsRouteCount &&
    rss.includes('https://www.rixcpp.org/news/introducing-rix/'), 'News RSS is invalid');
  const missing = await page.goto(base + '/does-not-exist/');
  assert(missing.status() === 404 && await page.locator('h1').textContent() === 'Page not found', '404 failed');
  await context.close();

  const visitedProfile = await mkdtemp(join(tmpdir(), 'rix-visited-'));
  const visitedContext = await chromium.launchPersistentContext(visitedProfile, {
    executablePath: '/usr/bin/google-chrome', headless: true, args: ['--no-sandbox'],
    viewport: { width: 900, height: 700 }
  });
  const visitedPage = await visitedContext.newPage();
  await visitedPage.goto(base + '/framework/');
  const contentLink = visitedPage.locator('.page-article a[href="/docs/first-application/"]').first();
  assert(await contentLink.evaluate(element => getComputedStyle(element).color) === 'rgb(138, 180, 248)',
    'Unvisited content link color failed');
  const before = await contentLink.screenshot({ path: join(screenshotDir, 'link-unvisited.png') });
  await contentLink.click();
  await visitedPage.goBack();
  await visitedPage.reload();
  await visitedPage.mouse.move(0, 0);
  const after = await visitedPage.locator('.page-article a[href="/docs/first-application/"]').first()
    .screenshot({ path: join(screenshotDir, 'link-visited.png') });
  assert(!before.equals(after), 'Visited link did not change visually after navigation and reload');
  await visitedContext.close();
  await rm(visitedProfile, { recursive: true, force: true });

  const fallback = await browser.newContext({ viewport: { width: 390, height: 844 } });
  await fallback.addInitScript(() => Object.defineProperty(navigator, 'clipboard', { value: undefined, configurable: true }));
  const fallbackPage = await fallback.newPage();
  await fallbackPage.goto(base + '/libraries/pdf/');
  await fallbackPage.locator('[data-copy]').first().click();
  await fallbackPage.waitForFunction(() => document.querySelector('[data-copy]')?.textContent === 'Copied');
  await fallback.close();

  const nojs = await browser.newContext({ viewport: { width: 390, height: 844 }, javaScriptEnabled: false });
  const nojsPage = await nojs.newPage();
  await nojsPage.goto(base + '/');
  await nojsPage.locator('.mobile-nav > summary').click();
  await nojsPage.locator('.mobile-group').filter({ hasText: 'Libraries' }).locator('summary').click();
  assert(await nojsPage.locator('.mobile-nav a[href="/libraries/"]').isVisible(), 'No-JS mobile navigation failed');
  await nojsPage.goto(base + '/docs/production/configuration/');
  await nojsPage.locator('.doc-sidebar__mobile > summary').click();
  const security = nojsPage.locator('.doc-sidebar__mobile .doc-nav-group')
    .filter({ has: nojsPage.locator('summary', { hasText: 'Security' }) }).locator('summary');
  await security.focus();
  await nojsPage.keyboard.press('Tab');
  await nojsPage.keyboard.press('Shift+Tab');
  assert(await security.evaluate(element => document.activeElement === element), 'Keyboard focus did not return to the documentation section');
  assert(await security.evaluate(element => getComputedStyle(element).outlineStyle) !== 'none', 'Focus outline missing');
  await security.press('Enter');
  assert(await nojsPage.locator('.doc-sidebar__mobile a[href="/docs/security/https/"]').isVisible(),
    'No-JS documentation navigation failed');
  await nojs.close();
  console.log('Browser checks passed: ' + routes.length + ' routes at six widths, ' +
    auditRoutes.length + ' WCAG audits, copy and fallback, search, no-JS navigation, 404');
} finally {
  await browser?.close();
  server.kill('SIGTERM');
}
