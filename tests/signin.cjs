const assert = require('node:assert/strict');
const { chromium } = require('playwright-core');
const { randomBytes, createHmac } = require('node:crypto');
const origin = process.env.TEST_ORIGIN;

function otp(seed, step) {
  const bits = [...seed].map(c => 'ABCDEFGHIJKLMNOPQRSTUVWXYZ234567'.indexOf(c)
    .toString(2).padStart(5, '0')).join('');
  const secret = Buffer.from(bits.match(/.{8}/g).map(b => parseInt(b, 2)));
  const counter = Buffer.alloc(8);
  counter.writeBigUInt64BE(BigInt(step));
  const hash = createHmac('sha1', secret).update(counter).digest();
  return String((hash.readUInt32BE(hash[19] & 15) & 0x7fffffff) % 1000000).padStart(6, '0');
}

(async () => {
  const manual = process.argv.includes('--manual');
  const invite = process.env.TEST_INVITE;
  delete process.env.TEST_INVITE;
  const show = process.env.SHOW_SIGNIN === '1';
  const browser = await chromium.launch({channel: 'chrome', headless: !(show || manual), slowMo: show ? 250 : 0});
  try {
    const page = await browser.newPage({baseURL: origin, viewport: manual ? null : {width: 320, height: 880}});
    page.setDefaultTimeout(5000);
    // Node verifies the temporary localhost certificate. Chrome still enforces CSP and cookies.
    await page.route('**/*', async route => {
      if (new URL(route.request().url()).origin !== origin) return route.abort();
      await route.fulfill({response: await route.fetch()});
    });
    if (manual) {
      page.on('domcontentloaded', async () => {
        if (page.url() === origin + '/signup') {
          await page.fill('#invite', invite).catch(() => {});
        }
      });
      await page.goto('/signup');
      await page.waitForFunction(() => document.querySelector('#invite')?.value.length > 0);
      console.log('Setup ready in isolated Chrome at ' + origin + '/signup');
      await page.waitForEvent('close', {timeout: 0});
      return;
    }
    await page.addInitScript({path: require.resolve('axe-core/axe.min.js')});
    async function check() {
      assert.equal(await page.evaluate(() => document.documentElement.scrollWidth), 320);
      assert.deepEqual(await page.evaluate(async () =>
        (await axe.run()).violations.map(v => [v.id, v.nodes[0].target])), []);
    }
    const password = randomBytes(24).toString('hex');
    async function credentials() {
      await page.fill('#username', 'demo-user');
      await page.press('#username', 'Tab');
      assert.equal(await page.evaluate(() => document.activeElement.id), 'password');
      await page.keyboard.insertText(password);
      await page.keyboard.press('Enter');
      await page.waitForSelector('#code');
      await check();
    }
    async function verify(value, status) {
      const response = page.waitForResponse(r => /auth\/(confirm|verify)$/.test(r.url()));
      await page.fill('#code', value);
      await page.press('#code', 'Enter');
      assert.equal((await response).status(), status);
    }
    async function logout(id) {
      await page.click('a[href="/profile"]');
      await check();
      await page.click(id);
      await page.waitForSelector('#credentials');
    }
    await page.goto('/about');
    await page.waitForSelector('#credentials');
    await check();
    await page.click('a[href="/signup"]');
    await page.fill('#invite', invite);
    await check();
    await credentials();
    const seed = await page.textContent('#seed');
    const step = Math.floor(Date.now() / 30000);
    await verify(otp(seed, step), 200);
    await page.waitForSelector('#backup li');
    await check();
    assert.equal(await page.locator('#backup li').count(), 8);
    const backup = await page.locator('#backup li').first().textContent();
    await page.click('#backup a');
    await page.waitForURL('**/reviews');
    for (const width of [1440, 1024, 1001, 900, 768, 551, 375, 320]) {
      await page.setViewportSize({width, height: 880});
      assert.equal(await page.evaluate(() => document.documentElement.scrollWidth), width);
      assert.ok(await page.evaluate(() => document.querySelector('header').scrollWidth <= innerWidth), String(width));
    }


    await logout('#logout');
    await credentials();
    await verify(otp(seed, step), 401);
    await page.waitForSelector('#error:not(:empty)');
    // Wait for an unused authenticator period before signing in.
    while (Math.floor(Date.now() / 30000) === step) await page.waitForTimeout(500);
    const loginStep = Math.floor(Date.now() / 30000);
    await verify(otp(seed, loginStep), 200);
    await page.click('#run');
    await page.click('.outcome a[href^="/history/"]');
    await page.waitForSelector('.saved-note');
    const saved = page.url();
    await logout('#logout');
    await page.goto(saved);
    await page.waitForSelector('#credentials');
    await credentials();
    await page.click('#switch');
    await check();
    await verify(backup, 200);
    await page.waitForURL('**/reviews');
    await page.goto(saved);
    await page.waitForSelector('.saved-note');
    await page.click('a[href="/profile"]');
    await page.click('a[href="/security"]');
    await page.waitForSelector('#begin:enabled');
    assert.equal(await page.textContent('#remaining'), '7 of 8');
    await check();
    await page.click('#begin');
    await check();
    await page.fill('#pw', password);
    await page.fill('#otp', otp(seed, Math.floor(Date.now() / 30000) + 1));
    await page.check('#agree');
    await page.click('#generate');
    await page.waitForSelector('#result:not([hidden])');
    await check();
    const fresh = (await page.textContent('#codes')).split('\n');
    assert.equal(new Set(fresh).size, 8);
    await page.check('#saved');
    await page.click('#finish');
    await page.waitForSelector('#begin:enabled');
    await logout('#all');
    await credentials();
    await page.click('#switch');
    await verify(backup, 401);
    await page.goto(saved);
    await page.waitForSelector('#credentials');
    await credentials();
    await page.click('#switch');
    await verify(fresh[0], 200);
    await page.waitForURL('**/reviews');
    console.log('Replacement, enrollment, TOTP, review, logout, recovery, reuse denial, keyboard and 320px axe passed');
  } finally {
    await browser.close();
  }
})();
