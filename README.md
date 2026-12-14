# SaaSChoice.shop
Premium affiliate marketplace for SaaS, AI tools and digital products. Static site (HTML/CSS/JS), deployed on Vercel from GitHub.

## Affiliate links — IMPORTANT
Systeme.io Buy/Try buttons use the owner's active affiliate link (60% lifetime programme; see affiliate-status.md). Other Buy Now buttons link directly to each product's OFFICIAL site until that programme approves us. Do NOT invent affiliate IDs; add tracked URLs in build_site.py/build_blog.py only after approval.

## Products ({len(PRODUCTS)})
AI Tools: ChatGPT Plus, Jasper AI, Midjourney, Grammarly, Claude, Perplexity, ElevenLabs, Leonardo AI, Runway, Descript
Productivity: Notion, Todoist, Slack, Monday.com, Asana, ClickUp, Trello, Calendly, Obsidian, Cal.com, Otter.ai, Loom
Marketing & SEO: Semrush, Systeme.io, Mailchimp, Ahrefs, Buffer, Typeform, Tally, Brevo, Kit, ActiveCampaign
Design: Canva Pro, Adobe Creative Cloud, Figma, Wix, Squarespace, Miro, Webflow, Framer
Business & CRM: HubSpot, Zoom Workplace, Shopify, Zendesk, FreshBooks, QuickBooks Online, Google Workspace, Pipedrive, Zoho CRM, Freshdesk, Microsoft 365
Developer Tools: GitHub Copilot, Hostinger, Zapier, Airtable, Linear, Vercel, Make, n8n, IFTTT, Supabase

## Deploy
- GitHub: Sohail5562/saaschoice-shop
- Vercel: manual production deploy (Git auto-deploy broken); verify live after every deploy
- Custom domain: saaschoice.shop — add in Vercel, then set DNS at Spaceship (see Vercel domain panel for A 76.76.21.21 / CNAME cname.vercel-dns.com)
