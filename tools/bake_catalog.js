#!/usr/bin/env node
/* Bakes the /retailer-catalog code block from titles.json with the same renderer the live page uses (js/iv-catalog.js).
   Usage: node tools/bake_catalog.js [titles.json] [out.html]
   The baked HTML is what crawlers and AI models read; in the browser the script re-renders from the live titles.json,
   so the block only needs re-pasting when the CSS or page frame changes, not when books or dates change. */
const fs = require('fs'), path = require('path');
const R = require(path.join(__dirname, '..', 'js', 'iv-catalog.js'));
const src = process.argv[2] || path.join(__dirname, '..', 'titles.json');
const out = process.argv[3] || 'invader-retailer-catalog-page.html';
const data = JSON.parse(fs.readFileSync(src, 'utf8'));
const Y = '#F5E13C', M = '#EC1C8E';
const css = `
#iv-cat { background: #07060c; color: #fff; font-family: 'Space Grotesk', 'Helvetica Neue', Arial, sans-serif; letter-spacing: normal; }
#iv-cat p, #iv-cat div, #iv-cat td, #iv-cat th, #iv-cat a { letter-spacing: normal; text-transform: none; }
#iv-cat, #iv-cat * { box-sizing: border-box; }
#iv-cat a { color: ${Y}; text-decoration: none; }
#iv-cat h1, #iv-cat h2, #iv-cat h3 { margin: 0 !important; font-weight: 700 !important; color: #fff !important; font-family: 'Space Grotesk', 'Helvetica Neue', Arial, sans-serif !important; text-transform: none !important; }
body, #siteWrapper, #page, .page-section, .content-wrapper, .content, main, article, section { background: #07060c !important; }
.content-wrapper { padding: 0 !important; max-width: none !important; }
.fluid-engine { display: block !important; grid-template-rows: none !important; grid-template-columns: 1fr !important; padding: 0 !important; }
.fluid-engine .fe-block { position: static !important; }
.page-section { min-height: 0 !important; }
#iv-cat .sec { padding: 48px 56px; border-bottom: 1px solid #2a2740; }
#iv-cat .mono { font-family: 'VT323', monospace; color: #918ea3; font-size: 18px; }
#iv-cat .btn { display: inline-block; border: 1px solid ${Y}; color: ${Y}; padding: 10px 16px; font-family: 'VT323', monospace; font-size: 20px; cursor: pointer; background: transparent; }
#iv-cat .how { display: grid; grid-template-columns: repeat(3, minmax(0,1fr)); gap: 18px; margin-top: 22px; }
#iv-cat .how div { border: 1px solid #2a2740; background: #0f0d17; padding: 18px; font-size: 15px; line-height: 1.6; color: #d8d6e0; }
#iv-cat .how b { color: #fff; display: block; margin-bottom: 6px; }
#iv-cat .sheet { display: grid; grid-template-columns: 300px minmax(0,1fr); gap: 32px; padding: 40px 56px; border-bottom: 1px solid #2a2740; }
#iv-cat .sheet img { width: 100%; border: 1px solid #2a2740; background: #fff; display: block; }
#iv-cat .kick { font-family: 'VT323', monospace; font-size: 18px; color: ${M}; letter-spacing: .08em; }
#iv-cat .sheet h2 { font-size: 30px; letter-spacing: -0.02em; line-height: 1.1; margin: 6px 0 8px !important; }
#iv-cat .status { font-family: 'VT323', monospace; font-size: 20px; color: ${Y}; margin-bottom: 10px; }
#iv-cat .status.urgent { color: ${M}; }
#iv-cat .sheet p { font-size: 15px; line-height: 1.6; color: #d8d6e0; margin: 0 0 10px; }
#iv-cat .sheet .cr { color: #918ea3; font-family: 'VT323', monospace; font-size: 18px; }
#iv-cat .sheet .lead { color: #fff; font-size: 16px; }
#iv-cat .spec { border-top: 1px solid #2a2740; border-bottom: 1px solid #2a2740; padding: 10px 0; margin: 10px 0; font-family: 'VT323', monospace; font-size: 18px; color: #d8d6e0; line-height: 1.5; }
#iv-cat .foot { font-size: 13px; color: #918ea3; line-height: 1.5; }
#iv-cat table { width: 100%; border-collapse: collapse; font-size: 14px; color: #d8d6e0; }
#iv-cat th { text-align: left; font-family: 'VT323', monospace; font-size: 18px; color: #918ea3; font-weight: 400; border-bottom: 1px solid #2a2740; padding: 8px 10px; }
#iv-cat td { border-bottom: 1px solid #1c1a2a; padding: 10px; vertical-align: top; }
#iv-cat td.t a { color: #fff; font-weight: 500; }
#iv-cat td .c { color: #918ea3; font-size: 12.5px; margin-top: 3px; }
#iv-cat td .s { color: ${Y}; font-family: 'VT323', monospace; font-size: 16px; margin-top: 3px; }
#iv-cat td.n { font-family: 'VT323', monospace; font-size: 17px; }
@media (max-width: 900px) { #iv-cat .sec, #iv-cat .sheet { padding: 28px 22px; } #iv-cat .sheet { grid-template-columns: minmax(0,1fr); } #iv-cat .sheet .cov { max-width: 240px; } #iv-cat .how { grid-template-columns: minmax(0,1fr); } #iv-cat table { font-size: 12px; } }
@media print {
  body, #siteWrapper, #page, .page-section, .content-wrapper, .content, main, article, section, #iv-cat, #iv-cat .how div, #iv-cat .sheet { background: #fff !important; color: #111 !important; }
  header, footer, #header, #footer, .header, .footer, #invader-chrome-header, #invader-chrome-footer, .sqs-cart-dropzone, #iv-cat .btn { display: none !important; }
  #iv-cat h1, #iv-cat h2, #iv-cat h3, #iv-cat td.t a, #iv-cat .sheet .lead { color: #111 !important; }
  #iv-cat .sheet p, #iv-cat .how div, #iv-cat td, #iv-cat .spec { color: #222 !important; }
  #iv-cat .status, #iv-cat a, #iv-cat td .s { color: #a0005a !important; }
  #iv-cat .sheet { page-break-after: always; break-after: page; border: 0; }
  #iv-cat .sec.catalog { page-break-before: always; }
  #iv-cat .sheet img { border: 1px solid #ccc; }
}`;
const today = R.todayET();
let h = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;500;700&family=VT323&display=swap">\n';
h += '<style>' + css + '\n</style>\n';
h += '<script type="application/ld+json">\n' + JSON.stringify(R.jsonld(data), null, 1) + '\n</script>\n';
h += '<div id="iv-cat"><div id="iv-cat-body" data-updated="' + data.updated + '">\n' + R.body(data, today) + '</div></div>\n';
h += '<script src="https://cdn.jsdelivr.net/gh/kigoemiller-765/invadercomics-invader-site-feed@main/js/iv-catalog.js" defer></script>\n';
if (/[\u2013\u2014]/.test(h)) { console.error('em or en dash in output'); process.exit(1); }
fs.writeFileSync(out, h);
console.log(out, h.length, 'chars,', data.titles.length, 'titles, baked', today);
