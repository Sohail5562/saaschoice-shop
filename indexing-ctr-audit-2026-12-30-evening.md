# SaaSChoice indexing + CTR audit — 30 Dec 2026 evening (ChatGPT plan)

## 24h / GSC actual (no invented numbers)
- 24 hours: 0 clicks, 2 impressions, CTR 0%, position 58 (hourly view; position improved from 68.5 28-day avg, still page ~6, clicks need top 10).
- 28 days 9-28 Dec: 2 clicks, 6,042 impressions, CTR 0%, position 68.5.
- Indexed 147 / not indexed 96: Discovered-currently-not-indexed 92 (new site, low authority/crawl demand — main bucket), Blocked by robots.txt 2 (/saved + /compare, intentional, do not unblock/submit), Crawled-currently-not-indexed 2 (quality/duplicate signal; improve, do not force). Manual actions none, security none.
- Fix path: daily Request Indexing within quota (queue: photopea, gimp, krita, pixlr, alternatives-to-chatgpt, new products/articles), IndexNow/Bing daily, internal links (below), genuine editorial links. Request != guaranteed indexing. Third-party pages cannot be submitted.

## Top opportunity pages (GSC impressions 9-28 Dec)
| Page | Impr | Inbound before->after | Action |
|---|---|---|---|
| /blog/semrush-alternatives | 4,185 | 13->13 (already bold-linked from SEO guides) | Title/meta now carry top-query wording "competitors": "Best Semrush Alternatives 2026: 7 Competitors From $29" |
| /blog/zapier-alternatives | 415 | 56 | Meta now "Best Zapier alternative picks..." (singular query match) |
| /blog/best-seo-tools-beginners | 321 | 81 | Already strong title/links, unchanged |
| /product/notion | 118 | 142 | Unchanged (price title ok) |
| /blog/slack-vs-teams | 106 | 23 | Meta sales rewrite, no vs in title |
| /blog/employee-onboarding-checklist | 70 | 6->7 | Title/meta free+buy hook, new bold link from remote-teams guide |
| /blog/asana-alternatives | 70 | 12->12 (already linked) | Meta buy/free/from-$5 hook |
| /blog/best-crm-for-startups | 60 | 4->7 | 3 new bold links (CRM small-business, under-$20, freelancers), meta buy hook |
| /blog/chatgpt-vs-claude | 55, 1 click | 13->15 | 2 new bold links from both ChatGPT alternatives articles |
Plus title hooks: calendly-alternatives + zoom-alternatives (brand suffix dropped, free/from-price hook). Sales angle only, no vs titles, design/logo/colour/URLs unchanged. Persistent in ctr_internal_links_2026_12_30.py phase 2, duplicate-checked each build.

## Sitemap / canonical audit (local, 341 HTML)
- Sitemap 337 URLs, 0 duplicates, 0 missing files, 0 noindex URLs in sitemap.
- Canonical bad: 0. Duplicate titles 0, duplicate meta 0, broken internal links 0.
- HTML not in sitemap (correct): google verification file, /compare, /saved, /404.
- Robots correct: /saved + /compare disallowed intentional, AI bots allowed, sitemap declared.
- Counts: blog 84, products 230, sitemap 337.
