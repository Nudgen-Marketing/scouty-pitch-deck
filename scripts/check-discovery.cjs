/* Browser checks for language discovery, static metadata and the no-JavaScript fallback. */
const {chromium} = require('playwright');
const assert = require('node:assert/strict');
const path = require('node:path');
const {pathToFileURL} = require('node:url');
const root = path.resolve(__dirname, '..');
const url = name => pathToFileURL(path.join(root, 'site', name)).href;
(async () => {
  const browser = await chromium.launch({headless: true, ...(process.env.CHROME_PATH ? {executablePath: process.env.CHROME_PATH} : {})});
  try {
    const page = await browser.newPage({viewport: {width: 375, height: 667}, reducedMotion: 'reduce'});
    await page.goto(url('index.html') + '#slide-4');
    assert.equal(await page.locator('html').getAttribute('lang'), 'en');
    assert.equal(await page.locator('.language-menu').count(), 0);
    for (const edition of ['vi', 'zh-Hant', 'ja']) {
      await page.goto(url(`scouty-pitch-deck-${edition}.html`));
      await page.locator('#language-toggle').click();
      assert.equal(await page.locator('meta[property="og:locale"]').getAttribute('content'), 'en_US');
      assert((await page.locator('meta[property="og:image"]').getAttribute('content')).endsWith('/og-en.png'));
      await page.locator('#language-toggle').click();
      assert((await page.locator('meta[property="og:image"]').getAttribute('content')).endsWith(`/og-${edition}.png`));
    }
    await page.goto(url('index.html'));
    await page.screenshot({path: path.join(root, 'output', 'seo-mobile.png')});
    const plain = await browser.newContext({javaScriptEnabled: false, viewport: {width: 375, height: 667}});
    const reader = await plain.newPage();
    for (const name of ['index.html', 'scouty-pitch-deck-vi.html', 'scouty-pitch-deck-zh-Hant.html', 'scouty-pitch-deck-ja.html']) {
      await reader.goto(url(name));
      assert.equal(await reader.locator('.slide:visible').count(), 8);
      await reader.locator('#slide-8').scrollIntoViewIfNeeded();
      assert(await reader.locator('#slide-8').evaluate(el => {const r=el.getBoundingClientRect(); return r.top < innerHeight && r.bottom > 0;}));
      assert.equal(await reader.locator('.nav:visible').count(), 0);
      const overflow = await reader.evaluate(() => document.documentElement.scrollWidth > innerWidth);
      assert.equal(overflow, false, `No-JavaScript horizontal overflow in ${name}`);
    }
    await plain.close();
    console.log('PASS: packaged English default, English language selector removed, localized social metadata and all eight slides without JavaScript');
  } finally {
    await browser.close();
  }
})().catch(error => {console.error(error); process.exit(1);});
