#!/usr/bin/env python3
"""Maintain titles.json, the one record per Invader print title that the site reads live.

  python3 tools/titles_tool.py validate [titles.json]
      Schema and house-rule checks (no em/en dashes, genres, Naughty List naming, unique ids, ISO dates).
  python3 tools/titles_tool.py lunar <lunar_pull.json> [titles.json] [--write]
      Compares a Lunar pull with titles.json by Lunar code. Prints CHANGED (foc, instore, retail, pages) for codes the
      file already has, and NEW for Invader codes no record carries. --write applies the CHANGED values and bumps
      "updated". NEW codes are never added automatically: write the record (see `template`) after the store listing
      exists, because a record needs the store id.
  python3 tools/titles_tool.py template <code> <store-id> <lunar_pull.json>
      Prints a record skeleton from Lunar data for a new title, to paste into titles.json and complete
      (title in house style, credits, lead, pitch, themes, genres, sheet spec).
  python3 tools/titles_tool.py feed <feed.json> [titles.json]
      Every feed.json releases[] book (by the Lunar code in "source") must have a titles.json record (GAP), and its
      FOC / in-shops day in feed.json must match titles.json (MISMATCH). Exit code 0 only when both are clean: the daily
      task's cheap first check.

Lunar pull rows: the arrays lunar_sync.py documents ([code, title, retail, due, foc, instore, pages, upc, isbn, creators,
newprint], dates M/D/YYYY) or dicts with those keys. After any --write: commit titles.json; the site updates within
minutes (raw.githubusercontent.com caches about 5 minutes). Nothing needs re-pasting in Squarespace.
"""
import json, re, sys, datetime

DASH = re.compile('[\u2013\u2014]')
ISO = re.compile(r'^\d{4}-\d{2}-\d{2}$')
GENRES = {'horror', 'sci-fi', 'weird'}

def iso(d):
    d = (d or '').strip()
    if not d or ISO.match(d): return d
    m, dd, y = d.split('/')
    return '%s-%02d-%02d' % (y, int(m), int(dd))

def load(p): return json.load(open(p, encoding='utf-8'))
F = ('code', 'title', 'retail', 'due', 'foc', 'instore', 'pages', 'upc', 'isbn', 'creators', 'newprint')
def rows_of(pull):
    rows = pull if isinstance(pull, list) else pull.get('items', [])
    return [dict(zip(F, r)) if isinstance(r, list) else r for r in rows]
def save(p, d): open(p, 'w', encoding='utf-8').write(json.dumps(d, indent=1, ensure_ascii=False) + '\n')

def validate(d):
    errs = []
    if DASH.search(json.dumps(d, ensure_ascii=False)): errs.append('em or en dash present')
    seen = set()
    for t in d.get('titles', []):
        i = t.get('id', '?')
        if i in seen: errs.append('duplicate id ' + i)
        seen.add(i)
        for k in ('id', 'title', 'series', 'format', 'credits', 'lead', 'genres', 'retail', 'store'):
            if k not in t or t[k] in (None, '', []): errs.append('%s: missing %s' % (i, k))
        if not set(t.get('genres') or []) <= GENRES: errs.append('%s: bad genres %s' % (i, t.get('genres')))
        for k in ('foc', 'instore'):
            if t.get(k) and not ISO.match(t[k]): errs.append('%s: %s not YYYY-MM-DD' % (i, k))
        for p in t.get('parts') or []:
            if not ISO.match(p.get('instore', '')): errs.append('%s: part %s instore' % (i, p.get('label')))
        if 'naughty list' in t.get('title', '').lower() and not t['title'].startswith('Invader Comics Presents: The Naughty List'):
            errs.append('%s: Naughty List must be titled "Invader Comics Presents: The Naughty List ..."' % i)
        for k in ('isbn', 'isbn_shop'):
            if t.get(k) and not re.match(r'^97[89]\d{10}$', t[k]): errs.append('%s: %s not a 13-digit ISBN' % (i, k))
        if t.get('sheet') and not t['sheet'].get('spec'): errs.append('%s: sheet without spec' % i)
    return errs

def codes(d):
    m = {}
    for t in d['titles']:
        for c in t.get('lunar') or []: m.setdefault(c, (t, None))
        for p in t.get('parts') or []:
            if p.get('code'): m[p['code']] = (t, p)
    return m

def lunar(pull, d, write):
    rows = rows_of(pull)
    have = codes(d); other = d.get('other_codes', {}); changed = []; new = []
    for r in rows:
        c = r.get('code')
        if not c or c in other: continue
        if c not in have: new.append(r); continue
        t, p = have[c]
        tgt = p if p is not None else t
        first = (p is not None) or (t.get('lunar') or [None])[0] == c   # dates/price follow the Cover A (first) code
        if not first: continue
        for k, v in (('foc', iso(r.get('foc'))), ('instore', iso(r.get('instore')))):
            if v and tgt.get(k) != v: changed.append((t['id'], (p or {}).get('label', ''), k, tgt.get(k), v)); tgt[k] = v if write else tgt.get(k)
        if p is None:
            if r.get('retail'): r['retail'] = str(r['retail']).replace('$', '')
            if r.get('retail') and str(r['retail']) != str(t.get('retail')): changed.append((t['id'], '', 'retail', t.get('retail'), str(r['retail']))); t['retail'] = str(r['retail']) if write else t['retail']
            if r.get('pages') and not t.get('pages'): changed.append((t['id'], '', 'pages', None, int(r['pages']))); t['pages'] = int(r['pages']) if write else None
    # a series record's own foc/instore follow its next unreleased part
    if write:
        today = datetime.date.today().isoformat()
        for t in d['titles']:
            ps = t.get('parts') or []
            if ps:
                nxt = next((p for p in ps if p['instore'] > today), ps[-1])
                t['foc'], t['instore'] = nxt.get('foc', ''), nxt['instore']
    for x in changed: print('CHANGED', x[0], x[1], x[2], x[3], '->', x[4])
    for r in new: print('NEW', r.get('code'), r.get('title', ''), 'foc', iso(r.get('foc')), 'instore', iso(r.get('instore')), r.get('retail', ''))
    if not changed and not new: print('titles.json matches the Lunar pull')
    return changed, new

def template(code, sid, pull):
    rows = rows_of(pull)
    r = next((x for x in rows if x.get('code') == code), None)
    if not r: sys.exit('code not in pull')
    rec = dict(id=sid, title='', series='', format='Single issue' if r.get('upc') else 'Trade paperback', credits='', lead='', pitch='', themes='',
               genres=[], retail=str(r.get('retail', '')), store_price=None, pages=int(r['pages']) if r.get('pages') else None,
               isbn=r.get('isbn', '') or '', upc=r.get('upc', '') or '', lunar=[code], covers=[], parts=[], foc=iso(r.get('foc')), instore=iso(r.get('instore')),
               store='https://www.invadercomics.com/store/p/' + sid, cover='FILL IN: store listing image URL (images.squarespace-cdn.com ... ?format=750w), never a Lunar image URL',
               direct='in stock', channels=['lunar', 'universal'], note='', sheet=dict(order=50, spec=''), order=50)
    print(json.dumps(rec, indent=1, ensure_ascii=False))
    print('# Lunar says:', r.get('title', ''), '|', r.get('creators', ''))

MON = ['jan', 'feb', 'mar', 'apr', 'may', 'jun', 'jul', 'aug', 'sep', 'oct', 'nov', 'dec']
def md(s, word):
    m = re.search(word + r'\s+([A-Za-z]{3})[a-z]*\.?\s+(\d{1,2})', s or '', re.I)
    return (MON.index(m.group(1).lower()) + 1, int(m.group(2))) if m and m.group(1).lower() in MON else None

def feed(f, d):
    """GAP: a feed release with no titles.json record. MISMATCH: feed and titles.json disagree on FOC or in-shops day."""
    have = codes(d); gaps = []; mism = []
    for it in f.get('releases', []):
        m = re.search(r'([0-9]{4}MP[0-9]{3,4})', it.get('source', ''))
        if not m or m.group(1) not in have: gaps.append((it.get('title'), m.group(1) if m else 'no code')); continue
        t, p = have[m.group(1)]; tgt = p if p is not None else t
        for word, k in (('in shops', 'instore'), ('released', 'instore'), ('FOC', 'foc')):
            fv = md(it.get('date', ''), word); tv = tgt.get(k)
            if fv and tv and (int(tv[5:7]), int(tv[8:10])) != fv:
                mism.append((it.get('title'), k, tv, '%s %d' % (MON[fv[0] - 1], fv[1])))
    for g in gaps: print('GAP', g[0], g[1])
    for x in mism: print('MISMATCH', x[0], x[1], 'titles.json', x[2], 'feed.json', x[3])
    if not gaps and not mism: print('feed.json and titles.json agree')
    return gaps, mism

if __name__ == '__main__':
    a = sys.argv[1:]
    if not a: sys.exit(__doc__)
    cmd = a[0]
    if cmd == 'validate':
        p = a[1] if len(a) > 1 else 'titles.json'; e = validate(load(p))
        print('\n'.join(e) or 'titles.json OK (%d titles)' % len(load(p)['titles'])); sys.exit(1 if e else 0)
    if cmd == 'lunar':
        write = '--write' in a; a = [x for x in a if x != '--write']
        tp = a[2] if len(a) > 2 else 'titles.json'; d = load(tp)
        ch, _ = lunar(load(a[1]), d, write)
        if write and ch:
            d['updated'] = datetime.date.today().isoformat(); e = validate(d)
            if e: sys.exit('not written, validation failed:\n' + '\n'.join(e))
            save(tp, d); print('written', tp)
    elif cmd == 'template': template(a[1], a[2], load(a[3]))
    elif cmd == 'feed':
        g, m = feed(load(a[1]), load(a[2] if len(a) > 2 else 'titles.json')); sys.exit(1 if g or m else 0)
    else: sys.exit(__doc__)
