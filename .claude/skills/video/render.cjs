// Vorschau: node render.cjs scene.html outDir 1.5,4,8      -> outDir/p_<t>.jpg
// Video:    node render.cjs scene.html outDir               -> outDir/f_00000.jpg … + outDir/meta.json
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');
(async () => {
  const [html, out, times] = process.argv.slice(2);
  fs.mkdirSync(out, { recursive: true });
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1080, height: 1920 } });
  const errors = [];
  page.on('pageerror', e => errors.push(String(e)));
  page.on('console', m => { if (m.type() === 'error') errors.push(m.text()); });
  await page.goto('file://' + path.resolve(html));
  await page.waitForFunction(() => window.ready === true, null, { timeout: 15000 });
  const el = await page.$('canvas');
  if (times) {
    for (const t of times.split(',').map(Number)) {
      await page.evaluate(t => renderAt(t), t);
      await el.screenshot({ path: `${out}/p_${String(t).padStart(5, '0')}.jpg`, type: 'jpeg', quality: 85 });
    }
  } else {
    const fps = 30, dur = await page.evaluate(() => window.DURATION);
    const n = Math.round(dur * fps);
    for (let i = 0; i < n; i++) {
      await page.evaluate(t => renderAt(t), i / fps);
      await el.screenshot({ path: `${out}/f_${String(i).padStart(5, '0')}.jpg`, type: 'jpeg', quality: 92 });
    }
    const music = await page.evaluate(() => window.MUSIC || { mood: 'major', hits: [] });
    fs.writeFileSync(`${out}/meta.json`, JSON.stringify({ duration: dur, ...music }));
    console.log('frames', n);
  }
  if (errors.length) { console.error('SEITENFEHLER:\n' + errors.join('\n')); process.exitCode = 1; }
  await browser.close();
})();
