/* Invader Comics retailer catalog + sell sheets (invadercomics.com/retailer-catalog).
   Renders from titles.json (same repo). Used two ways:
   1. node bake_catalog.js  -> static HTML pasted into the page's code block (what crawlers and AI read)
   2. in the browser, loaded from jsDelivr: fetches the live titles.json and re-renders, so new books,
      date changes and FOC / coming / out-now status lines appear without re-pasting the page.
   Status lines are computed from foc / instore and today's date in US Eastern time. No em or en dashes. */
(function (root) {
  'use strict';
  var SITE = 'https://www.invadercomics.com';
  var DATA = 'https://raw.githubusercontent.com/kigoemiller-765/invadercomics-invader-site-feed/main/titles.json';
  var MIRROR = 'https://cdn.jsdelivr.net/gh/kigoemiller-765/invadercomics-invader-site-feed@main/titles.json';
  var MON = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'];
  var RECENT_DAYS = 60;

  function esc(s) { return String(s == null ? '' : s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;'); }
  function todayET() {
    try { return new Intl.DateTimeFormat('en-CA', { timeZone: 'America/New_York', year: 'numeric', month: '2-digit', day: '2-digit' }).format(new Date()); }
    catch (e) { return new Date().toISOString().slice(0, 10); }
  }
  function parts(d) { var p = d.split('-'); return { y: +p[0], m: +p[1], d: +p[2] }; }
  function longDate(d) { var p = parts(d); return MON[p.m - 1] + ' ' + p.d + ', ' + p.y; }
  function shortDate(d) { var p = parts(d); return MON[p.m - 1] + ' ' + p.d; }
  function addDays(d, n) { var p = parts(d); var t = new Date(Date.UTC(p.y, p.m - 1, p.d + n)); return t.toISOString().slice(0, 10); }

  /* phase: foc (orders open, today <= FOC), coming (past FOC, before in-store), recent (out <= 60 days), out, undated */
  function phase(foc, instore, today) {
    if (!instore) return 'undated';
    if (foc && today <= foc) return 'foc';
    if (today < instore) return 'coming';
    if (today <= addDays(instore, RECENT_DAYS)) return 'recent';
    return 'out';
  }
  function one(foc, instore, today) {
    var ph = phase(foc, instore, today);
    if (ph === 'foc') return 'FOC ' + shortDate(foc).toUpperCase() + ' :: IN SHOPS ' + longDate(instore).toUpperCase();
    if (ph === 'coming') return 'IN SHOPS ' + longDate(instore).toUpperCase();
    if (ph === 'recent') return 'OUT NOW :: IN COMIC SHOPS SINCE ' + longDate(instore).toUpperCase();
    return 'OUT NOW';
  }
  function status(t, today) {
    today = today || todayET();
    var s;
    if (t.parts && t.parts.length) {
      var out = [], next = null;
      t.parts.forEach(function (p) { if (p.instore && today >= p.instore) out.push(p.label); else if (!next) next = p; });
      if (!next) s = (out.length > 1 ? out[0] + ' TO ' + out[out.length - 1] : out[0]) + ' OUT NOW';
      else s = (out.length ? (out.length > 2 ? out[0] + ' TO ' + out[out.length - 1] : out.join(' AND ')) + ' OUT NOW :: ' : '') + next.label + ' ' + one(next.foc, next.instore, today);
      if (!next && t.sheet && t.sheet.status && phase(t.foc, t.instore, today) === 'out') s = t.sheet.status;
    } else {
      s = one(t.foc, t.instore, today);
      if (s === 'OUT NOW' && t.sheet && t.sheet.status) s = t.sheet.status;
    }
    return s;
  }
  function rank(t, today) {
    var ph = phase(t.foc, t.instore, today);
    if (t.parts && t.parts.length) {
      var next = t.parts.filter(function (p) { return p.instore && today < p.instore; })[0];
      if (next) ph = phase(next.foc, next.instore, today);
    }
    var g = { foc: 0, coming: 1, recent: 2, out: 3, undated: 3 }[ph];
    var key = g === 0 ? t.foc : g === 1 ? t.instore : g === 2 ? String(99999999 - +t.instore.replace(/-/g, '')) : String(1000 + (t.order || 0));
    return [g, key];
  }
  function sheetsInOrder(titles, today) {
    return titles.filter(function (t) { return t.sheet; }).sort(function (a, b) {
      var ra = rank(a, today), rb = rank(b, today);
      return ra[0] - rb[0] || (ra[1] < rb[1] ? -1 : ra[1] > rb[1] ? 1 : (a.order || 0) - (b.order || 0));
    });
  }
  function ids(t) {
    var x = [];
    if (t.isbn) x.push((t.isbn_shop ? 'ISBN (bookstores, IPG) ' : 'ISBN ') + t.isbn);
    if (t.isbn_shop) x.push('ISBN (comic shops, Lunar) ' + t.isbn_shop);
    if (t.upc) x.push('UPC ' + t.upc);
    if (t.lunar && t.lunar.length) x.push('Lunar ' + t.lunar.join(', '));
    if (t.pages) x.push(t.pages + ' pages');
    return x.join(' :: ');
  }
  function channels(t) {
    return 'Comic shops: Lunar Distribution (US), Universal Distribution (Canada).' +
      (t.channels && t.channels.indexOf('ipg') >= 0 ? ' Bookstores and libraries: IPG.' : '') + ' Direct: invadercomics.com/store';
  }
  function sheet(t, today) {
    var ph = rank(t, today)[0];
    return '<section class="sheet" data-id="' + esc(t.id) + '"><div class="cov">' +
      (t.cover ? '<img src="' + esc(t.cover) + '" alt="' + esc(t.title) + ' cover" loading="lazy">' : '') + '</div>' +
      '<div class="txt"><div class="kick">INVADER COMICS :: SELL SHEET</div><h2>' + esc(t.title) + '</h2>' +
      '<div class="status' + (ph === 0 ? ' urgent' : '') + '">' + esc(status(t, today)) + '</div>' +
      '<p class="cr">' + esc(t.credits) + '</p><p class="lead">' + esc(t.lead) + '</p>' + (t.pitch ? '<p>' + esc(t.pitch) + '</p>' : '') +
      (t.themes ? '<p class="th"><b>Themes and comps:</b> ' + esc(t.themes) + '</p>' : '') +
      '<div class="spec"><div>' + esc(t.sheet.spec) + '</div><div>' + esc(ids(t)) + '</div>' +
      (t.covers && t.covers.length ? '<div>Covers: ' + esc(t.covers.map(function (c) { return c.label + ' (' + c.code + ')'; }).join('; ')) + '</div>' : '') +
      (t.note ? '<div>' + esc(t.note) + '</div>' : '') +
      '<div>' + esc(channels(t)) + '</div></div>' +
      '<div class="foot">Creator-owned. Every page by human artists, no AI-generated art. Reprints follow reorders: ask and we print. Questions and review copies: info@invadercomics.com :: <a href="' + esc(t.store) + '">store listing</a></div></div></section>\n';
  }
  function row(t, today) {
    var ph = rank(t, today)[0];
    var idcell = [t.isbn ? (t.isbn_shop ? 'ISBN ' + t.isbn + ' (bookstores)' : 'ISBN ' + t.isbn) : '', t.isbn_shop ? 'ISBN ' + t.isbn_shop + ' (comic shops)' : '', t.upc ? 'UPC ' + t.upc : '', t.lunar && t.lunar.length ? 'Lunar ' + t.lunar[0] : '', t.note && /No ISBN/.test(t.note) ? t.note : ''].filter(Boolean).join(' / ');
    var direct = /sold out/i.test(t.direct) ? 'Sold out at Invader; reprint follows demand' : (t.direct === 'in stock' ? 'In stock' : t.direct.charAt(0).toUpperCase() + t.direct.slice(1));
    return '<tr><td class="t"><a href="' + esc(t.store) + '">' + esc(t.title) + '</a><div class="c">' + esc(t.credits) + '</div>' +
      (ph < 3 && t.instore ? '<div class="s">' + esc(status(t, today)) + '</div>' : '') + '</td>' +
      '<td>' + esc(t.format) + '</td><td>' + (t.pages || '') + '</td><td class="n">' + esc(idcell) + '</td><td>$' + esc(t.retail) + '</td><td>' + esc(direct) + '</td></tr>\n';
  }
  function body(data, today) {
    today = today || todayET();
    var titles = data.titles || [];
    var sheets = sheetsInOrder(titles, today);
    var rest = titles.filter(function (t) { return !t.sheet; }).sort(function (a, b) { return (a.order || 0) - (b.order || 0); });
    var b = '<div class="sec">\n<div class="mono" style="color:#EC1C8E;font-size:22px">&gt; retailer_catalog_</div>\n' +
      '<h1 style="font-size:56px;letter-spacing:-0.03em;line-height:1.02;margin-top:10px !important">INVADER COMICS<br><span style="color:#EC1C8E">CATALOG + SELL SHEETS</span></h1>\n' +
      '<p style="margin:18px 0 0;font-size:17px;line-height:1.65;color:#d8d6e0;max-width:760px">Everything Invader has in print, for comic shops, bookstores and libraries: creator-owned horror, sci-fi and weird fiction comics, graphic novels and illustrated novels, every page drawn by human artists. ISBNs, UPCs, Lunar codes, page counts and retail prices are below. Books still open for order (before FOC) come first.</p>\n' +
      '<p style="margin:16px 0 0"><button class="btn" onclick="window.print()">download as PDF (print this page)</button> <span class="mono">each sell sheet prints as one page; the full catalog follows :: updated ' + esc(longDate(data.updated || today)) + '</span></p>\n' +
      '<div class="how">\n<div><b>Comic shops, US</b>Order through <a href="https://lunardistribution.com/home/search?term=invader+comics" target="_blank" rel="noopener">Lunar Distribution</a>. New releases are solicited monthly with FOC dates on <a href="' + SITE + '/releases">the releases page</a>. Backlist reorders restock on demand.</div>\n' +
      '<div><b>Comic shops, Canada</b>Order through <a href="https://ca.universaldist.com/" target="_blank" rel="noopener">Universal Distribution</a>, same codes, same dates.</div>\n' +
      '<div><b>Bookstores and libraries</b>Order through <a href="https://www.ipgbook.com/invader-comics-publisher-INV.php" target="_blank" rel="noopener">IPG (Independent Publishers Group)</a> using the ISBNs below. Standard trade terms and returns through IPG. Review copies and library reading copies: <a href="mailto:info@invadercomics.com">info@invadercomics.com</a>.</div>\n</div>\n</div>\n';
    sheets.forEach(function (t) { b += sheet(t, today); });
    b += '<div class="sec catalog">\n<h2 style="font-size:32px;letter-spacing:-0.02em">FULL CATALOG</h2><div class="mono" style="margin:6px 0 18px">[print titles :: single issues listed by first issue :: digital editions of every title at invadercomics.com/store/digital]</div>\n' +
      '<table><thead><tr><th>Title</th><th>Format</th><th>Pages</th><th>ISBN / UPC / Lunar</th><th>Retail</th><th>Direct stock</th></tr></thead><tbody>\n';
    sheets.concat(rest).forEach(function (t) { b += row(t, today); });
    b += '</tbody></table>\n<p style="margin:18px 0 0;font-size:14px;color:#918ea3;line-height:1.6">Prices are US retail. "Direct stock" is the Invader store; Lunar, Universal and IPG carry their own stock and reorder from us. Sold-out books return to print when reorders show demand; tell your distributor rep or email us. Kickstarter editions are campaign exclusives and are not solicited through distributors, except where a campaign offered a retailer tier.</p>\n</div>\n' +
      '<div class="sec" style="border-bottom:0"><div class="mono">[more :: <a href="' + SITE + '/retailers" style="color:#d8d6e0">retailers page</a> :: <a href="' + SITE + '/releases" style="color:#d8d6e0">releases and FOC dates</a> :: <a href="' + SITE + '/illustrated-novels" style="color:#d8d6e0">illustrated novels</a> :: <a href="' + SITE + '/where-to-buy" style="color:#d8d6e0">where to buy</a> :: PROTECT. YOUR. SHELVES.]</div></div>\n';
    return b;
  }
  function jsonld(data) {
    var url = SITE + '/retailer-catalog';
    var items = (data.titles || []).map(function (t, i) {
      var it = { '@type': t.isbn ? 'Book' : 'Product', name: t.title, url: t.store };
      if (t.isbn) { it.isbn = t.isbn; it.bookFormat = 'https://schema.org/Paperback'; if (t.isbn_shop) it.identifier = [t.isbn, t.isbn_shop]; }
      else if (t.lunar && t.lunar.length) it.sku = t.lunar[0];
      it.offers = { '@type': 'Offer', price: t.retail, priceCurrency: 'USD' };
      return { '@type': 'ListItem', position: i + 1, item: it };
    });
    return { '@context': 'https://schema.org', '@type': 'WebPage', '@id': url, url: url, name: 'Invader Comics Retailer Catalog and Sell Sheets',
      description: 'Wholesale catalog and sell sheets for comic shops, bookstores and libraries: every Invader Comics print title with ISBN, UPC, Lunar code, page count and retail price. Order through Lunar Distribution, Universal Distribution or IPG.',
      inLanguage: 'en-US', dateModified: data.updated, publisher: { '@id': SITE + '/#organization' },
      audience: { '@type': 'BusinessAudience', name: 'Comic shops, bookstores and libraries' },
      mainEntity: { '@type': 'ItemList', numberOfItems: items.length, itemListElement: items } };
  }

  var API = { status: status, phase: phase, body: body, jsonld: jsonld, sheetsInOrder: sheetsInOrder, todayET: todayET, DATA: DATA };
  if (typeof module !== 'undefined' && module.exports) { module.exports = API; return; }
  root.IVCAT = API;

  function boot() {
    var el = document.getElementById('iv-cat-body');
    if (!el) return;
    var baked = el.getAttribute('data-updated') || '';
    var today = todayET();
    var paint = function (d) { try { el.innerHTML = body(d, today); el.setAttribute('data-live', d.updated || ''); } catch (e) { if (root.console) console.log('[iv-catalog]', e); } };
    var cached = null;
    try { cached = JSON.parse(sessionStorage.getItem('iv-titles') || 'null'); } catch (e) { }
    if (cached && cached.titles) paint(cached);
    var get = function (u) { return fetch(u, { cache: 'no-cache' }).then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); }); };
    get(DATA + '?d=' + today).catch(function () { return get(MIRROR); }).then(function (d) {
      if (!d || !d.titles || !d.titles.length) return;
      if (d.updated < baked) return;
      try { sessionStorage.setItem('iv-titles', JSON.stringify(d)); } catch (e) { }
      paint(d);
    }).catch(function (e) { if (root.console) console.log('[iv-catalog] live data unavailable, showing baked page', e); });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot); else boot();
})(this);
