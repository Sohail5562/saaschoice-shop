# SaaSChoice.shop — Daily SEO & Website Maintenance Checklist
Goal: healthy website, top 5 Google rankings. Updated 2026-12-10.
Site: https://saaschoice.shop/ | 16 products | Blog: /blog | Search Console verified, sitemap submitted (13 URLs)

## Honest expectation
- Long-tail / comparison posts: first impressions in 2-8 weeks, page 1 in 1-3 months on weak SERPs.
- Secondary keywords: 3-6 months.
- Primary head terms (best CRM software, etc.): 6-12+ months. G2 / Capterra own page 1 — top 5 there is a long-term goal, not a daily one.
- Ranking is earned by: helpful content + fast site + no broken links + real backlinks + regular publishing. No trick makes a new site top 5 overnight.

## DAILY (15-20 min) — RUHI does this, user checks nothing
1. Site is up: open https://saaschoice.shop/ — homepage loads, no error.
2. Blog + homepage load fast, images show, Buy Now buttons work.
3. Search Console: check Coverage / Pages — any new error? Any page indexed / impressions up?
4. Contact form: test once a week, not daily — check gleathertex@gmail.com for form submissions.
5. Check for broken links: homepage + latest blog post — click 3-4 Buy Now links.

## MONDAY — Content planning (30 min)
1. Pick next blog post from Top 10 quick-win keywords (see keyword-research.md).
2. Check Google page 1 for that keyword — what do top 3 posts cover that we must beat?
3. Outline: H1, 5-7 H2s, FAQ (3-5 questions), internal links to 2-3 products, Buy Now CTA.
4. Write / publish 1 post per week (2 per week for first 5 weeks if possible — quick wins first).

## TUESDAY — Publish + technical (30 min)
1. Add post via build_blog.py, run it, check locally, push to GitHub, deploy to Vercel production (manual deploy — auto-deploy is broken, GitHub Login Connection missing in Vercel).
2. Verify live: post URL 200, clean URL, images 200, no noindex, sitemap includes it.
3. Search Console > URL Inspection > paste new post URL > Request indexing.
4. Check sitemap.xml still lists all pages, robots.txt still Allow.

## WEDNESDAY — On-page SEO (20 min)
1. Check 1 old post / product page: title, meta description, H1, internal links, alt text, price still correct?
2. Update any outdated price / feature (products change prices — check official seller site).
3. Add 1-2 internal links from new post to old posts / product pages, and vice versa.
4. Check mobile: open site on phone — menu, cards, search, form all work.

## THURSDAY — Off-page / backlinks (20 min)
1. Share new post in 1 place: X / LinkedIn / relevant forum / Reddit (no spam, helpful answer + link only where allowed).
2. List site in 1 free directory per week: SaaSHub, AlternativeTo, Product Hunt (when launching), etc.
3. Reply to any contact form / comment — same day.
4. Never buy backlinks, never use link farms — Google penalises this.

## FRIDAY — Review + fix (30 min)
1. Search Console: impressions, clicks, average position, top queries — which keyword moved up?
2. Check: any 404s, any page with 0 clicks after 4 weeks? Improve its title / intro / internal links.
3. Check site speed: homepage should load in under 3 seconds on mobile.
4. Backup check: GitHub repo has latest files? Vercel deployment is READY?
5. Plan next week's post.

## WEEKLY (once a week)
- Publish 1-2 blog posts (see keyword plan).
- Update 1 old post with fresh data / date.
- Check all 16 product prices + Buy Now links — fix any broken / changed link.
- Check affiliate programmes: enrol in 1 programme per week (Notion, Canva, Semrush, HubSpot, Systeme.io, Shopify) — swap official link for affiliate link only after approval.
- Check Google Analytics / Search Console trends — record in a simple sheet.

## MONTHLY (once a month)
- Full site audit: all pages 200, no broken images/links, sitemap + robots correct, SSL valid, domain renewal date (SaaSChoice.shop renews $31.05/yr, Dec 2027).
- Content audit: which 3 posts get most clicks? Write more like them. Which 3 get none? Rewrite or merge.
- Competitor check: G2 / Capterra — what new categories / posts did they publish?
- AdSense: apply only after Google indexes 10+ posts and traffic starts — do not apply too early.
- Security: no plugins to update (static site), but check Vercel / GitHub for any warning.

## NEVER DO
- Never copy content from G2 / Capterra / other sites — Google penalises duplicate content.
- Never invent review counts, ratings, or prices — editorial ratings only, labelled as such.
- Never buy backlinks, followers, or traffic.
- Never stuff keywords — write for humans first, Google second.
- Never add noindex again unless the site must be hidden.

## Top 10 quick-win keywords — write these next (from keyword-research.md)
1. Slack vs Teams — 1,900/mo, KD 0 — /blog/slack-vs-teams
2. Notion alternatives — 1,300/mo, KD 0 — /blog/notion-alternatives
3. Notion vs Obsidian — 2,400/mo, KD 3 — /blog/notion-vs-obsidian
4. HubSpot competitors / alternatives — 590/mo, KD 0 — /blog/hubspot-alternatives-small-business
5. Monday vs Asana — 1,600/mo, KD 5 — /blog/monday-vs-asana
6. best AI tool for small business under $20 — est. 10-100/mo, very low — /blog/best-ai-tools-under-20
7. best CRM for freelancers — est. 100-1,000/mo, low — /blog/best-crm-for-freelancers
8. Canva Pro vs free for small business — est. 100-1,000/mo, low — /blog/canva-pro-vs-free-small-business
9. is ChatGPT Plus worth it — est. 1,000-10,000/mo, medium — /blog/is-chatgpt-plus-worth-it
10. best CRM under $20 per user — est. 100-1,000/mo, low — /blog/best-crm-under-20

Volumes: KD 0-5 keywords verified from published sources Dec 2026; tertiary volumes are estimates — confirm in Google Keyword Planner (free) before writing.
Full report: keyword-research.md in the repo — https://github.com/Sohail5562/saaschoice-shop/blob/main/keyword-research.md
