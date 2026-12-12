// usage: node render.js scene.html outDir [preview t1,t2,...]
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');
(async () => {
  const [html, out, mode] = process.argv.slice(2);
  fs.mkdirSync(out, { recursive: true });
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1080, height: 1920 } });
  await page.goto('file://' + path.resolve(html));
  await page.waitForFunction(() => window.ready === true);
  const el = await page.$('canvas');
  if (mode) {
    for (const t of mode.split(',').map(Number)) {
      await page.evaluate(t => renderAt(t), t);
      await el.screenshot({ path: `${out}/p_${t}.jpg`, type: 'jpeg', quality: 85 });
    }
  } else {
    const fps = 30, dur = await page.evaluate(() => window.DURATION);
    const n = Math.round(dur * fps);
    for (let i = 0; i < n; i++) {
      await page.evaluate(t => renderAt(t), i / fps);
      await el.screenshot({ path: `${out}/f_${String(i).padStart(5, '0')}.jpg`, type: 'jpeg', quality: 92 });
    }
    console.log('frames', n);
  }
  await browser.close();
})();
