# SaaSChoice.shop — PRODUCTION READY, NOT INDEXED BY GOOGLE YET

**Status 2026-12-10 ~11:50 PKT, per user instruction: connect hosting + domain, homepage + products complete, essential integrations configured — but do NOT make it publicly live on Google yet.**

## No-index (deliberate, until user says go live on Google)
- robots.txt: `User-agent: *` / `Disallow: /` — no Sitemap line advertised.
- Every page: `<meta name="robots" content="noindex, nofollow">` + `X-Robots-Tag: noindex, nofollow` header (vercel.json).
- Sitemap exists (sitemap.xml, clean URLs) but is NOT submitted anywhere. To go live on Google later: flip robots.txt to Allow + Sitemap line, remove the noindex meta/header, then submit in Search Console.

## Clean permalinks (short URLs, no .html)
- Homepage: https://saaschoice.shop/
- https://saaschoice.shop/about, /contact, /privacy, /terms, /affiliate-disclosure
- vercel.json: cleanUrls true + 301 redirects from *.html to the clean URL.
- All internal links use the clean form. No WordPress — static HTML site, so no WordPress plugins; see README for the static equivalents (SEO meta/OG/canonical, sitemap, robots, favicon, responsive CSS, contact form, legal pages).

## Site
- 16 products, 26 cards (Featured 4 + Popular 6 + All 16), 28 Buy Now buttons to official sellers (no affiliate IDs yet — enrol in programmes, then swap hrefs).
- 6 categories, hero + Editor's Pick, responsive (900px / 600px breakpoints).
- Domain: SaaSChoice.shop bought 2026-12-10, $0.90, order 880ac809-0128-445d-8310-7177cb506eca, Spaceship SOHAIL556, renews $31.05/yr.
- GitHub: Sohail5562/saaschoice-shop (main). Vercel project saaschoice-shop, team gleathertex-8655.
- DNS: add the exact records from the Vercel domain panel in Spaceship — do NOT guess from memory.
