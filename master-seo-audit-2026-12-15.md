# SaaSChoice.shop — Master SEO Audit & Growth Plan
**Date:** 15 Dec 2026 · **Site:** https://saaschoice.shop/ · **Schedule kept:** 4 articles/day (8:50, 11:50, 14:50, 16:50 PKT)
**Baseline (Search Console, 14 Dec):** 0 clicks, 112 impressions, 0% CTR, avg position 40.5. 16 indexed / 2 crawled-not-indexed (11 Dec report).
**Honest note:** Top-5 rankings, traffic and commissions cannot be guaranteed. New domain (bought 10 Dec 2026). Plan targets low-KD commercial terms first, pillars later.

## 1. Complete SEO audit (115 HTML pages checked 15 Dec)
Inventory: 76 product pages, 21 blog posts, 6 categories, homepage, free-tools, compare, tool-finder, saved, about/contact/privacy/terms/affiliate-disclosure. Sitemap 114 URLs, robots Allow + sitemap.

**Passing:** every real page has title, meta description, canonical, exactly one H1, schema (Organization+WebSite everywhere; Breadcrumb/ItemList/Product/Article/FAQ where relevant, no fake aggregateRating), 723 images all with alt text, 0 duplicate titles/descriptions, 0 broken internal links (116 targets checked), no noindex, clean URLs + .html redirects, GA4 G-JRH20YBNVS with Buy/Try click events, mobile breakpoints, lazy images, minified CSS/JS, 1-year immutable asset cache, Brotli. Live checks 15 Dec: home/free-tools/blog/category/product/sitemap/robots all 200.

**Issues found:**
1. 15 titles >65 chars (truncation risk) — 6 core fixed today (below), 9 blog/product titles remain (slack-vs-teams 68, notion-vs-obsidian 67, hubspot-alternatives 70, monday-vs-asana 67, zoom-alternatives 67, trello-vs-asana 71, employee-onboarding 71, adobe-creative-cloud 69, quickbooks-online 66). Shorten in next content refresh, keep keyword + price hook.
2. Homepage (95 KB) and free-tools (96 KB) HTML are heavy because all 76 cards render server-side. Mitigated by compression (~11.6 KB wire) and caching; do not add cards without slimming markup.
3. Thin utility pages: saved (241 words), contact (259). Acceptable for utility; keep out of sitemap priority focus.
4. Legal meta descriptions short (privacy 35, terms 39 chars). Low impact; lengthen when AdSense privacy text is added in January.
5. No llms.txt / AI-crawler guidance — **fixed today**.
6. Product pages rely on editor rating + starting price; no hands-on screenshots/testing notes yet. Biggest trust gap vs Zapier/PCMag-style roundups.
7. Only 1 active affiliate link (Systeme.io, 28 placements verified live). 75 products earn $0 until Batch 2 approval.
8. Indexing: only ~16 pages indexed of 114. Daily quota requests must continue; internal links from indexed blog posts to product/category pages are the lever.

**Quick fixes implemented + deployed 15 Dec (commit fd6e47f, verified live):**
- Shorter CTR titles: homepage "Best SaaS & AI Tools — Compare Prices & Buy", free-tools "Free SaaS Tools & Trials — Start at $0", compare, tool-finder, blog index, email-marketing article.
- Added /llms.txt for AI search (site summary, key pages, disclosure, editor-rating honesty).
- Verified live: new homepage title + llms.txt 200.

## 2. Keyword research — 100 terms, best 20
Full 100+ term set already researched with sources in `keyword-research.md` (12 primary + 25 secondary + 35 tertiary + daily refreshes §§7–12). Metrics below are **estimates from named third-party sources (DataForSEO/Semrush/Ahrefs via secondary reports, Oct–Dec 2026), US unless stated; tools disagree — confirm in Google Keyword Planner before major writes. CPC mostly not verified — do not quote.** Target markets USA/UK/CA/AU (English, USD pricing).

**Best 20 (commercial/transactional, low KD first):**
| Keyword | Vol/mo (est.) | KD | CPC | Intent | Target page | Status |
|---|---|---|---|---|---|---|
| slack vs teams | 1,900 | 0 | not verified | Commercial | /blog/slack-vs-teams | Live, strengthen |
| notion alternatives | 1,300 | 0 | n/v | Commercial | /blog/notion-alternatives | Live |
| zapier alternatives | 590 | 0 | n/v | Commercial | /blog/zapier-alternatives | Live |
| hubspot alternatives | 590 | 0 | high (related ~$62 reported) | Commercial | /blog/hubspot-alternatives-small-business | Live |
| prowritingaid vs grammarly | 480 | 0 | n/v | Commercial | /blog/prowritingaid-vs-grammarly | Write next |
| notion vs obsidian | 2,400 | 3 | n/v | Commercial | /blog/notion-vs-obsidian | Live |
| email marketing for small business | 1,600 | 4 | n/v | Commercial | /blog/email-marketing-for-small-business | Live 15 Dec |
| monday vs asana | 1,600 | 5 | $14.84 reported | Commercial | /blog/monday-vs-asana | Live |
| zoom alternatives | 1,300 | 6 | n/v | Commercial | /blog/zoom-alternatives | Live |
| mailchimp alternatives | 1,000 | 8–22 | n/v | Commercial | /blog/mailchimp-alternatives | Write next |
| calendly alternative | 500 | 8 | n/v | Commercial | /blog/calendly-alternatives | Write |
| trello vs asana | 480 | 13 | n/v | Commercial | /blog/trello-vs-asana | Live |
| best newsletter platform | 720 | 15 | n/v | Commercial | /blog/best-newsletter-platform | Write |
| clickup vs asana | 1,300 | 15 | n/v | Commercial | /blog/clickup-vs-asana | Live |
| descript alternatives | 320 | 15 | n/v | Commercial | /blog/descript-alternatives | Write |
| employee onboarding checklist | 1,600 | 17 | n/v | Informational | /blog/employee-onboarding-checklist | Live |
| best crm for realtors | 1,300 | 19 | n/v | Commercial | /blog/best-crm-for-realtors | Write |
| quickbooks alternatives | 2,900 | est. medium | n/v | Commercial | /blog/quickbooks-alternatives | Write |
| typeform alternatives | ~2,000 | est. low-med | n/v | Commercial | /blog/typeform-alternatives | Write |
| best crm for small business | 2,900 | 29 | n/v | Commercial | /blog/best-crm-software-small-business | Pillar, extend |

Pillars (6–12 mo): crm software, project management software, best AI tools, best SEO tools — category pages, not single posts.

## 3. Competitor analysis — 10 competitors
Traffic figures are **third-party estimates (DataForSEO US organic/mo, Aug 2026, via saaslinks.net)** — order of magnitude only. Backlink counts not verified (no Ahrefs/Semrush account); strategy read from public structure.
| Competitor | Type | Est. US organic/mo | Strategy | Opportunity for SaaSChoice |
|---|---|---|---|---|
| G2 | Review platform (now owns Capterra/GetApp/Software Advice) | ~2.3M | Category grids, verified reviews, awards | Cannot out-review; win long-tail comparisons G2 ignores |
| Capterra | SMB review | ~1.8M | SMB categories, PPC listings | "for small business / under $X" angles |
| Software Advice | Advisory review | ~977K | FrontRunners, advisor content | Price-first verdict boxes |
| GetApp | SMB apps | ~496K | Category Leaders, integrations | Integration/use-case posts |
| Product Hunt | Launch/discovery | ~434K | Launch spikes, maker community | Launch SaaSChoice + daily social |
| TrustRadius | Enterprise reviews | ~248K | Long detailed reviews AI quotes | Detailed pros/cons, FAQ depth |
| AlternativeTo | Alternatives finder | ~173K | Crowdsourced "X alternatives" | Our alternatives posts compete here — fresher prices |
| SaaSHub | Alternatives directory | ~144K | Comparison pages, 251K products | Same, with free-plan limits shown |
| Zapier Blog | Editorial roundups | not verified | "Best X / X vs Y / alternatives" = majority of traffic (DataForSEO est.) | Copy structure: verdict table, testing notes, update dates |
| PCMag/TechRadar/Forbes Vetted | Editorial tested lists | not verified | Hands-on testing, methodology, disclosure | Add methodology + author + update date to every guide |

**Gaps to exploit:** price-qualified terms (under $20), persona terms (for realtors/freelancers/creators), free-plan limit honesty, AI-Overview-ready quick answers, fresh 2026 pricing. Avoid head terms until authority builds.

## 4. On-page / product / category SEO
Done: unique titles/metas, H1–H3, alt text, internal linking (14 bold links/post), schema, FAQ, comparison tables, verified starting prices, alternatives on product pages, 6 category intros + how-to-choose.
Next: shorten remaining 9 long titles; add "last updated + price checked" line and methodology box to blog template; author bio page for E-E-A-T/AdSense; product screenshots where licence allows; internal links from every new post to 2 product + 1 category page; refresh top-impression pages monthly (slack-vs-teams first).

## 5. Technical SEO
Sitemap/robots/canonical/schema/mobile/speed already in place (see audit). Continue: daily indexing requests within quota, monitor crawled-not-indexed, keep homepage HTML from growing, Core Web Vitals via GA4/Search Console, security headers present (nosniff, referrer-policy). No broken links found.

## 6. Analytics & Search Console
Baseline above. Daily: impressions/clicks/CTR/position, high-impression low-CTR pages get title/meta rewrites, GA4 Buy/Try clicks per product. Mark outbound_buy_click as GA4 key event (owner step pending).

## 7. Backlinks & guest posting
Free editorial only, SaaS/AI/digital related, natural homepage link. Ledger: guest-post-50-ledger.md. Paid routes excluded (Lilach $100, DataDab $350, MagazinePro $70, SmartPostly, Saalinko $50, YourSmartToolKit SaaS tier). Awaiting: Pepper Cloud topics, WritoryBuzz, StackVerdict, AIToolSync, Usermaven. No guest post live yet — share link immediately when published. Directory listings (Product Hunt, SaaSHub, AlternativeTo) are a safe additional route.

## 8. AI search & social
llms.txt live today. Content format for AI Overviews: quick verdict first, comparison table, direct FAQ answers, dated prices, consistent brand description across profiles. Social daily 1 post/account: Facebook Page, Instagram @saas.choice, YouTube Short @SaaSChoiceShop, Quora, Pinterest, Threads; LinkedIn blocked by verification limit; X/Reddit pending user steps.

## 9. Affiliate revenue
Systeme.io only active (60% lifetime, link verified 28 placements, sponsored nofollow). PartnerStack Network limited 14 Dec — 8 programs will not yield links; reapply after traffic/profile improves. Batch 2 (CJ, Dub Cal.com/Buffer, Adobe/Partnerize, Make; Awin only with $1 deposit approval) **awaiting user approval — no signup started**. Impact HubSpot/Grammarly not submitted. Never invent IDs; bank/tax entered by owner only.

## 10. 90-day content strategy (4 articles/day kept)
- **Days 1–30 (Dec 15–Jan 13):** finish best-20 writes (mailchimp/typeform/quickbooks alternatives, calendly, newsletter, realtors, prowritingaid), alternatives + vs posts from keyword file, daily indexing/social/guest 10 pitches, AdSense readiness (50+ posts, privacy AdSense text, author page), Batch 2 signup on approval.
- **Days 31–60:** persona + budget clusters (for freelancers/creators/agencies, under $20/$50), category pillar expansion, refresh top-impression pages, directory listings, first guest posts live target.
- **Days 61–90:** secondary terms (best crm for small business, free crm, best AI tools for small business), comparison hubs, price-update pass on all 76 products, affiliate placement optimisation from GA4 click data, AdSense application if traffic/posts ready (January earliest per user agreement).

## Top actions now
1. User approval: Batch 2 affiliate signup (CJ + Adobe first).
2. Write next best-20 posts in daily 4-article schedule.
3. Daily indexing quota + title/meta CTR fixes on high-impression pages.
4. Guest replies follow-up; publish draft fast when editor approves.
5. LinkedIn verification retry once/day max; X/Reddit user steps.

## Top actions performed 2026-12-15
- Remaining long titles shortened (slack/notion/hubspot/monday/zoom/trello/employee + product title template).
- Duplicate Slack quick-verdict removed; quick verdicts added Notion vs Obsidian + Email Marketing; verdict tables already present top pages.
- Methodology/how-we-compare box added to every blog post: prices checked Dec 2026, editor ratings judgment, no hands-on testing claimed unless stated, affiliate disclosure + category/free-tools internal links.
- Systeme.io placement verified 28; Batch 2 prepared in affiliate-status.md, no signup.
- Indexing priority: top keyword pages + new email article (daily quota, Search Console browser task by parent).
