# invader-site-feed

Data feed for the Invader Comics site (invadercomics.com).

- `feed.json`: homepage ticker, terminal, release grid, Kickstarter carousel, /releases and the genre pages.
- `press.json`: the /press archive and the homepage press cards.
- `titles.json`: ONE record per Invader print title (codes, covers, FOC and in-shops dates, price, ISBN/UPC, pages,
  store link, genres, pitch, themes, sell-sheet spec). Source of truth for the retailer catalog (/retailer-catalog),
  the store's release status, hub pages, newsletters and blog posts. Status lines (FOC / coming / out now) are never
  stored: every page computes them from `foc` and `instore` and today's date. Edit it with `tools/titles_tool.py`.
- `js/iv-catalog.js`: the catalog renderer, loaded by the live page from jsDelivr and used by `tools/bake_catalog.js`
  to bake the static copy that crawlers read.
- `previews/`: preview page images.
- `covers/`, `js/iv-covers.js`: Invader-hosted covers. Never link media.lunardistribution.com images in feed.json, titles.json,
  pages or emails (their image server went down 2026-12-24 and blanked covers site-wide). Use the store listing's image URL
  (images.squarespace-cdn.com ... ?format=750w) or a file in `covers/`.
