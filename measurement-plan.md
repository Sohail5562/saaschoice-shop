# SaaSChoice.shop — Measurement Plan (2026-12-14)

## Implemented (no tracking ID invented)
- Every Buy Now / Visit Official Site button carries `data-track`, `data-product`, `data-category` (and `data-price` on Buy Now).
- A small script on every page pushes clicks to `window.dataLayer` as `outbound_buy_click` / `outbound_click` with product, category, price, destination and page path.
- If Google Analytics (`gtag`) is added later with the owner's real Measurement ID, the same clicks are forwarded automatically as GA4 events. **No analytics ID is installed yet — do not invent one.** Owner action: create GA4 property for saaschoice.shop, provide Measurement ID (G-…), then add the gtag snippet in `build_site.py` page() head and mark `outbound_buy_click` as a key event.
- Privacy: no cookies are set by this instrumentation; it only records outbound clicks when an analytics tool is connected. Update Privacy Policy when GA4/AdSense cookies go live.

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
