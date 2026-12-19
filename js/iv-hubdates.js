/* ===== iv hub dates :: source js/iv-hubdates.js in kigoemiller-765/invadercomics-invader-site-feed :: do not edit by hand ===== */
/* Keeps the baked date lines on the hub pages (horror, weird, sci-fi, illustrated novels, where to buy, retailers) true
   to titles.json: "in shops Dec 16" becomes "out now :: in shops since Dec 16" and later "out now", FOC lines appear and
   disappear with the calendar, and Lunar links switch to the store listing after FOC (buy-link rule, Kevin 2026-12-09).
   Only lines that carry a date are rewritten. Also replaces en and em dashes in book cards (house rule). */
(function () {
  if (!document.querySelector('[data-match], .bk, a[href*="/store/p/"]')) return;
  var URL = 'https://raw.githubusercontent.com/kigoemiller-765/invadercomics-invader-site-feed/main/titles.json';
  var MON = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'];
  var DATED = /^(#[\d][^:]*?\s)?(FOC\b|in (comic )?shops|out now|coming)[^]*\b(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]* \d{1,2}\b/i;
  function today() { try { return new Intl.DateTimeFormat('en-CA', { timeZone: 'America/New_York', year: 'numeric', month: '2-digit', day: '2-digit' }).format(new Date()); } catch (e) { return new Date().toISOString().slice(0, 10); } }
  function md(d) { var p = d.split('-'); return MON[+p[1] - 1] + ' ' + (+p[2]); }
  function plus(d, n) { var p = d.split('-'); return new Date(Date.UTC(+p[0], +p[1] - 1, +p[2] + n)).toISOString().slice(0, 10); }
  function one(foc, s, t) {
    if (foc && t <= foc) return 'FOC ' + md(foc) + ' :: in shops ' + md(s);
    if (t < s) return 'in shops ' + md(s);
    if (t <= plus(s, 60)) return 'out now :: in shops since ' + md(s);
    return 'out now';
  }
  function line(r, t) {
    if (r.parts && r.parts.length) {
      var out = [], next = null;
      r.parts.forEach(function (p) { if (t >= p.instore) out.push(p.label); else if (!next) next = p; });
      if (!next) return (out.length > 1 ? out[0] + ' to ' + out[out.length - 1].slice(1) : out[0]) + ' out now';
      return (out.length ? out.join(' and ') + ' out now :: ' : '') + next.label + ' ' + one(next.foc, next.instore, t);
    }
    return one(r.foc, r.instore, t);
  }
  function norm(s) { return String(s || '').toLowerCase().replace(/^the |invader comics presents:? /g, '').replace(/[^a-z0-9 ]/g, '').replace(/\s+/g, ' ').trim(); }
  function phase(r, t) { if (!r.instore) return 'x'; if (r.foc && t <= r.foc) return 'foc'; return t < r.instore ? 'coming' : 'out'; }
  function apply(d) {
    if (!d || !d.titles) return;
    var t = today(), byId = {}, list = d.titles.filter(function (r) { return r.instore; });
    list.forEach(function (r) { byId[r.id] = r; (r.parts || []).forEach(function (p) { byId[p.id] = r; }); });
    function find(card) {
      var as = card.querySelectorAll('a[href*="/store/p/"]');
      for (var i = 0; i < as.length; i++) { var m = as[i].getAttribute('href').match(/\/store\/p\/([^/?#]+)/); if (m && byId[m[1]]) return byId[m[1]]; }
      var key = norm(card.getAttribute('data-match'));
      if (!key) return null;
      var hits = list.filter(function (r) { return norm(r.series).indexOf(key) >= 0 || key.indexOf(norm(r.series)) >= 0; });
      hits.sort(function (a, b) { return b.instore < a.instore ? -1 : 1; });
      return hits[0] || null;
    }
    var cards = document.querySelectorAll('.bk, [data-match]');
    var seen = [];
    function fix(card) {
      if (seen.indexOf(card) >= 0) return; seen.push(card);
      var w = document.createTreeWalker(card, NodeFilter.SHOW_TEXT), n;
      while ((n = w.nextNode())) if (/[\u2013\u2014]/.test(n.nodeValue)) n.nodeValue = n.nodeValue.replace(/(\d)\s*\u2013\s*(\d)/g, '$1 to $2').replace(/\s*[\u2013\u2014]\s*/g, ': ');
      var r = find(card); if (!r) return;
      var leaves = card.querySelectorAll('span, div, p');
      for (var i = 0; i < leaves.length; i++) {
        var el = leaves[i]; if (el.children.length) continue;
        var txt = (el.textContent || '').trim();
        if (/[\u00b7$]/.test(txt)) continue; /* feed-built lines (price, pages) are kept current by the feed */
        if (!DATED.test(txt.replace(/^(illustrated novel|graphic novel|trade paperback|single issue|one-shot|hardcover|illustrated book) :: /i, ''))) continue;
        var nl = line(r, t);
        var pre = txt.match(/^((illustrated novel|graphic novel|trade paperback|single issue|one-shot|hardcover|illustrated book) :: )/i);
        if (pre) nl = pre[1] + nl;
        var iss = txt.match(/^(#\d+) (?!and )/);
        if (iss && !(r.parts && r.parts.length)) nl = iss[1] + ' ' + nl;
        if (el.getAttribute('data-iv-was') === null) el.setAttribute('data-iv-was', txt);
        el.textContent = nl;
      }
      var ph = phase(r, t);
      if (ph === 'coming' || ph === 'out') {
        var ls = card.querySelectorAll('a[href*="lunardistribution.com/home/search"]');
        for (var j = 0; j < ls.length; j++) { ls[j].setAttribute('href', r.store); ls[j].removeAttribute('target'); }
      }
    }
    for (var c = 0; c < cards.length; c++) fix(cards[c]);
    /* hub pages: number ranges written with an en dash ("#1\u20134") read "#1 to 4" (house rule: no en or em dashes) */
    if (/^\/(horror|weird|sci-fi|illustrated-novels|where-to-buy|retailers|faq)\/?$/.test(location.pathname)) {
      var mw = document.querySelector('main'), tw = mw && document.createTreeWalker(mw, NodeFilter.SHOW_TEXT), tn;
      while (tw && (tn = tw.nextNode())) if (/\d\s*\u2013\s*\d/.test(tn.nodeValue)) tn.nodeValue = tn.nodeValue.replace(/(\d)\s*\u2013\s*(\d)/g, '$1 to $2');
    }
    /* cards without data-match (illustrated novels page): a dated line near a store link */
    var spans = document.querySelectorAll('main span, main div');
    for (var k = 0; k < spans.length; k++) {
      var s = spans[k]; if (s.children.length || s.closest('.bk, [data-match], #iv-cat, .product-list-item, .iv-status')) continue;
      if (!DATED.test((s.textContent || '').trim().replace(/^(illustrated novel|graphic novel|trade paperback|single issue|one-shot|hardcover|illustrated book) :: /i, ''))) continue;
      var box = s; for (var u = 0; u < 6 && box; u++) { box = box.parentElement; if (box && box.querySelector('a[href*="/store/p/"]')) break; }
      if (box) fix(box);
    }
  }
  var cached = null; try { cached = JSON.parse(sessionStorage.getItem('iv-titles') || 'null'); } catch (e) { }
  if (cached) apply(cached);
  fetch(URL, { cache: 'no-cache' }).then(function (x) { return x.json(); }).then(function (d) {
    try { sessionStorage.setItem('iv-titles', JSON.stringify(d)); } catch (e) { }
    if (!cached || cached.updated !== d.updated || JSON.stringify(cached) !== JSON.stringify(d)) apply(d);
  }).catch(function () { });
})();
