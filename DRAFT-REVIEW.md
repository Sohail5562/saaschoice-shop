# SaaSChoice.shop — DRAFT ONLY (not live)

**Status on 2026-12-10 ~10:45 PKT, per user instruction: DO NOT make live yet. No Vercel production deploy, no custom domain added, no DNS changed.**

## Domain (verified)
- SaaSChoice.shop — bought 2026-12-10 10:34 PKT by the user in the live browser, $0.90 paid ($0.70 + $0.20 ICANN), 1 year, renews $31.05/yr, auto-renew On, order 880ac809-0128-445d-8310-7177cb506eca, Spaceship SOHAIL556.
- APIGuides.online was NOT bought.
- DNS check 2026-12-10: saaschoice.shop still resolves to 198.18.119.81 (Spaceship parking) — NOT connected to Vercel. No DNS change was made.

## Draft files (local, ready for review)
Location: `~/workspace/saaschoice/`
- index.html (36 KB) — homepage
- about.html, contact.html, privacy.html, terms.html, affiliate-disclosure.html
- style.css, sitemap.xml, robots.txt, README.md, build_site.py

## Review checklist
- [x] Products listed: 16 unique products, 26 product cards on homepage (Featured 4 + Popular 6 + All 16)
- [x] Homepage built: hero, Editor's Pick, Shop by category (6 categories), Featured, Popular, All Products with category filter chips, Why shop with SaaSChoice
- [x] Categories: AI Tools (3), Productivity (3), Marketing & SEO (3), Design (3), Business & CRM (2), Developer Tools (2)
- [x] Every product: name, description, 4 features, starting price, Buy Now button
- [x] Buy Now: 28 buttons on homepage, all linking to the real official seller site (target _blank, rel="sponsored nofollow noopener") — NO affiliate IDs invented, none present yet
- [x] Legal / AdSense pages: About, Contact (form shows success message, no fake backend), Privacy Policy, Terms, Affiliate Disclosure
- [x] SEO: unique title + meta description on all 6 pages, semantic HTML, sitemap.xml, robots.txt, footer navigation
- [x] Responsive: CSS breakpoints at 900px and 600px (desktop / tablet / mobile), sticky nav with mobile menu
- [x] Local serve test 2026-12-10: all 6 pages + style.css + sitemap.xml returned HTTP 200

## Products (16) with starting prices
AI Tools: ChatGPT Plus $20/mo, Jasper AI $49/mo, Midjourney $10/mo
Productivity: Notion $10/user/mo, Todoist $4/user/mo, Slack $7.25/user/mo
Marketing & SEO: Semrush $139.95/mo, HubSpot Free (Starter $20/mo), Systeme.io $27/mo
Design: Canva Pro $15/mo, Adobe Creative Cloud $59.99/mo, Figma $15/editor/mo
Business & CRM: Zoom Workplace $13.33/user/mo, Shopify $39/mo
Developer Tools: GitHub Copilot $10/mo, Hostinger $2.99/mo

## NOT done (blocked / awaiting user review)
- GitHub repo: creation failed — `create_repository` returned 403 "Resource not accessible by integration". The Muse GitHub App is not installed on GitHub account Sohail5562. To push the draft to GitHub, the user must install the app at https://github.com/apps/meta-muse-ai/installations/new and select the repo, OR create the repo `saaschoice-shop` manually on github.com. No repo exists yet — do not claim one.
- Vercel: NO project created, NO deployment made (per draft-only instruction). Vercel account is connected (team gleathertex-8655, Hobby plan).
- Domain connection: NOT done. When the user approves going live, add saaschoice.shop in Vercel, then set DNS at Spaceship (Vercel will give A 76.76.21.21 for @ and CNAME cname.vercel-dns.com for www — confirm from the Vercel panel at that time, do not set DNS from memory alone).
- Affiliate IDs: none. Buy Now links go to official sites only. Swap in tracked affiliate URLs after enrolling in each seller's programme.
- AdSense: site structure is AdSense-ready, but no AdSense application has been made.

## To go live (after user review)
1. User reviews draft files and approves (or lists changes).
2. Install Muse GitHub App / create repo, push draft.
3. Create Vercel Git project from the repo, deploy, verify the .vercel.app URL.
4. Add saaschoice.shop in Vercel, add the DNS records it gives in Spaceship, verify propagation.
5. Enrol in affiliate programmes and replace Buy Now hrefs with tracked links.
6. Apply for AdSense later, once the site is live.
