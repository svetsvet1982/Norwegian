// build_pdf.py가 호출: node render.js <입력.html> <출력.pdf> <바닥글>
const { chromium } = require('playwright');
(async () => {
  const [src, dst, label] = process.argv.slice(2);
  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.goto('file://' + src);
  await page.evaluate(() => document.fonts.ready);
  await page.pdf({ path: dst, preferCSSPageSize: true, printBackground: true, displayHeaderFooter: true,
    headerTemplate: '<span></span>',
    footerTemplate: `<div style="width:100%;text-align:center;font-size:8px;color:#777">${label} — <span class="pageNumber"></span> / <span class="totalPages"></span></div>` });
  await browser.close();
})();
