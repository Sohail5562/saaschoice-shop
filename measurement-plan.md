# SaaSChoice.shop — Measurement Plan (2026-12-14)

## Implemented — GA4 live 2026-12-14
- Every Buy Now / Visit Official Site button carries `data-track`, `data-product`, `data-category` (and `data-price` on Buy Now).
- A small script on every page pushes clicks to `window.dataLayer` as `outbound_buy_click` (Buy Now), `try_now_click` (Try Now / free trial) and `outbound_click` (official site), with product, category, price, destination/link_url and page path, and forwards them to GA4 via `gtag('event', …)` with beacon transport.
- GA4 Measurement ID `G-JRH20YBNVS` (owner-provided 2026-12-14) installed in `build_site.py` page() head on every page, async gtag.js. Remaining owner step in GA4 UI: mark `outbound_buy_click` (and optionally `try_now_click`) as a key event once the events appear.
- Privacy: Privacy Policy updated 2026-12-14 with Google Analytics cookie disclosure and opt-out link.

## Weekly outcomes to measure
1. Search Console: clicks, impressions, CTR, average position; top queries/pages; indexed vs not-indexed (Pages report); sitemap discovered URLs (72 after 2026-12-14 deploy).
2. Outbound Buy Now clicks by product/category (once GA4 connected) — proxy for affiliate intent until affiliate IDs exist.
3. Blog → product/category click-through (internal links), top landing pages.
4. Affiliate enrolment status (PartnerStack etc.) — revenue stays $0 until tracked links replace official-site links.

## Search Console checklist
- [ ] Sitemap https://saaschoice.shop/sitemap.xml submitted, status Success, discovered URLs = 72.
- [ ] Request indexing (respect daily quota) for: /, /category/ai-tools, /category/business-crm, top product pages, newest blog posts.
- [ ] Check Pages report weekly: fix "Crawled – currently not indexed" by strengthening internal links/content, not by resubmitting repeatedly.
- [ ] Check Enhancements: Breadcrumbs, FAQ, Product/ItemList structured data errors.
- [ ] Compare impressions week over week; strengthen pages with impressions but low CTR (title/meta), pages ranking 8–20 (content/internal links).
