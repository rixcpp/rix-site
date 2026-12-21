import { chromium } from 'playwright-core';
import { spawn } from 'node:child_process';
import { stat } from 'node:fs/promises';

const root = new URL('../', import.meta.url).pathname;
const port = 18000 + Math.floor(Math.random() * 32000);
const origin = `http://127.0.0.1:${port}`;
const server = spawn(process.execPath, ['scripts/dev.mjs'], {
  cwd: root, stdio: 'ignore',
  env: { ...process.env, PORT: String(port), RIX_PREVIEW_ONLY: '1' }
});
let browser;
try {
  for (let attempt = 0; attempt < 40; attempt++) {
    try { if ((await fetch(origin)).ok) break; } catch {}
    if (attempt === 39) throw Error('Local preview did not start');
    await new Promise(resolve => setTimeout(resolve, 150));
  }
  browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', headless: true, args: ['--no-sandbox'] });
  for (const width of [390, 1440]) {
    for (const route of ['/', '/docs/production/configuration/', '/libraries/']) {
      const context = await browser.newContext({ viewport: { width, height: 900 } });
      await context.addInitScript(() => {
        window.__rixMetrics = { lcp: 0, cls: 0 };
        new PerformanceObserver(list => {
          for (const entry of list.getEntries()) window.__rixMetrics.lcp = entry.startTime;
        }).observe({ type: 'largest-contentful-paint', buffered: true });
        new PerformanceObserver(list => {
          for (const entry of list.getEntries()) {
            if (!entry.hadRecentInput) window.__rixMetrics.cls += entry.value;
          }
        }).observe({ type: 'layout-shift', buffered: true });
      });
      const page = await context.newPage();
      await page.goto(origin + route, { waitUntil: 'networkidle' });
      await page.waitForTimeout(150);
      const metrics = await page.evaluate(() => ({
        ...window.__rixMetrics,
        navigation: performance.getEntriesByType('navigation')[0]?.duration || 0,
        resources: performance.getEntriesByType('resource').length
      }));
      console.log(JSON.stringify({ route, width, ...metrics }));
      await context.close();
    }
  }
  const assets = ['site.css','site.js','rix-social-mono.png','fonts/inter-latin-variable.woff2','fonts/jetbrains-mono-latin-variable.woff2'];
  for (const asset of assets) {
    const size = (await stat(new URL(`../public/assets/${asset}`, import.meta.url))).size;
    console.log(JSON.stringify({ asset, bytes: size }));
  }
} finally {
  await browser?.close();
  server.kill('SIGTERM');
}
