#!/usr/bin/env python3
"""Build SaaSChoice.shop static site. Systeme.io and ClickFunnels use active affiliate links; other Buy/Try links go to official product sites until programmes approve us."""
import os, json, re
OUT = os.path.dirname(os.path.abspath(__file__))
GA_MEASUREMENT_ID = "G-JRH20YBNVS"
GA_SNIPPET = (
    '<link rel="dns-prefetch" href="https://www.googletagmanager.com">'
    '<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}'
    f"gtag('js',new Date());gtag('config','{GA_MEASUREMENT_ID}');"
    "(function(){var done=false;function loadGA(){if(done)return;done=true;var s=document.createElement('script');s.async=true;"
    f"s.src='https://www.googletagmanager.com/gtag/js?id={GA_MEASUREMENT_ID}';document.head.appendChild(s);}}"
    "['pointerdown','keydown','scroll','touchstart'].forEach(function(e){addEventListener(e,loadGA,{once:true,passive:true})});"
    "addEventListener('load',function(){setTimeout(loadGA,8000)});})();</script>"
)

PRODUCTS = [
 # name, category, price, price_note, url, logo_domain, monogram, color, tag, desc, features
 ("ChatGPT Plus","AI Tools","$20","/month","https://openai.com/chatgpt/","openai.com","AI","#10a37f","Most Popular","OpenAI's flagship AI assistant for writing, coding, research and brainstorming — with GPT models, file uploads and voice.","GPT models & voice mode|Write, code & summarize in seconds|Upload files, images & data|Available on web, iOS & Android","/images/openai.svg"),
 ("Jasper AI","AI Tools","$59","/seat/month billed yearly","https://www.jasper.ai/","jasper.ai","Ja","#7c3aed","AI Writing","AI writing assistant that creates marketing copy, blog posts and ads in your brand voice, with templates for every channel.","80+ copy templates|Brand voice memory|SEO mode & plagiarism check|Team collaboration","/images/jasper.svg"),
 ("Midjourney","AI Tools","$10","/month","https://www.midjourney.com/","midjourney.com","Mj","#111827","AI Images","Generate stunning, photorealistic images and artwork from simple text prompts — a favorite with designers who want a distinctive look, not stock-photo sameness.","Text-to-image generation|Upscale & vary images|Commercial use on paid plans|Active creator community","/images/midjourney.svg"),
 ("Notion","Productivity","$10","/user/month","https://www.notion.com/","notion.com","N","#111827","Best Seller","The all-in-one workspace for notes, docs, wikis and projects — now with Notion AI built in for teams of any size.","Docs, wikis & databases|Notion AI writing help|100+ templates|Real-time collaboration","/images/notion.svg"),
 ("Todoist","Productivity","$5","/month Pro billed yearly","https://todoist.com/","todoist.com","Td","#e44332","Simple & Fast","A clean, fast to-do app to organize tasks, projects and deadlines — trusted by over 30 million people worldwide.","Tasks, projects & labels|Recurring due dates|Calendar & Gmail sync|Karma productivity tracking","/images/todoist.svg"),
 ("Slack","Productivity","$7.25","/user/month","https://slack.com/","slack.com","Sl","#4a154b","Team Chat","Team messaging that replaces email — channels, huddles, file sharing and 2,600+ app integrations in one place.","Channels & direct messages|Voice & video huddles|2,600+ integrations|Unlimited message history on Pro","/images/slack.svg"),
 ("Semrush","Marketing & SEO","$139.95","/month","https://www.semrush.com/","semrush.com","Se","#ff642d","Pro SEO","The all-in-one SEO and marketing toolkit: keyword research, site audits, competitor analysis and content marketing.","Keyword & competitor research|Site audit & rank tracking|Content marketing toolkit|55+ tools in one suite","/images/semrush.svg"),
 ("HubSpot","Business & CRM","Free","starter $20/mo","https://www.hubspot.com/","hubspot.com","Hu","#ff5c35","Free CRM","Free CRM plus marketing, sales and service hubs — grow your business with email, landing pages and automation.","Free CRM & contact management|Email marketing & automation|Landing pages & forms|Sales pipeline & reporting","/images/hubspot.svg"),
 ("Systeme.io","Marketing & SEO","$17","/month Startup; free plan","https://systeme.io/?sa=sa028884184779a15ca1405d4abaa93bc6eb053936","systeme.io","Sy","#1e40af","All-in-One","Build funnels, sell courses, send emails and run affiliates — the all-in-one platform for online businesses, free to start.","Sales funnels & websites|Email marketing automation|Online courses & memberships|Affiliate programme manager","/images/systeme.svg"),
 ("Canva Pro","Design","$18","/month; $144/year ($12/month billed annually)","https://www.canva.com/","canva.com","Ca","#00c4cc","Design Favorite","Design anything in minutes — social posts, presentations, logos and videos — with 600k+ templates and AI tools.","600k+ templates & 100M+ assets|Magic Studio AI tools|Brand Kit & team sharing|One-click resize (Magic Resize)","/images/canva.svg"),
 ("Adobe Express","Design","$9.99","/month billed monthly","https://www.adobe.com/express/","adobe.com","Ae","#eb1000","Design Value","Make social posts, flyers and short videos from 345,000+ free templates, with Adobe Fonts and Firefly AI built in.","345,000+ free templates|1M+ Adobe Stock assets free|250 AI credits on Premium|Brand kits and one-click resize","/images/adobe-express.svg"),
 ("VistaCreate","Design","$10","/month billed annually ($13 monthly), up to 10 seats","https://create.vista.com/","create.vista.com","Vc","#0057ff","Team Design Deal","Template design for social posts, ads and presentations — Pro covers up to 10 seats with unlimited brand kits on one subscription.","100K+ free templates|Free plan with 1 Brand Kit, 10 GB|Pro covers up to 10 seats|Unlimited brand kits on Pro","/images/vistacreate.svg"),
 ("Adobe Creative Cloud","Design","$59.99","/month","https://www.adobe.com/creativecloud.html","adobe.com","Ad","#fa0f00","Pro Design","Photoshop, Illustrator, Premiere Pro and 20+ creative apps, plus Adobe Firefly AI and 100GB of cloud storage.","20+ apps incl. Photoshop & Illustrator|Adobe Firefly generative AI|100GB cloud storage|Fonts, stock & Behance Pro","/images/adobe.svg"),
 ("Figma","Design","$16","/Full seat/month billed annually ($20 monthly)","https://www.figma.com/","figma.com","Fi","#1e1e1e","Design Teams","Collaborative design in the browser — UI design, prototyping and whiteboarding, loved by product teams everywhere.","Real-time collaborative design|Prototyping & Dev Mode|FigJam whiteboarding|Huge community plugin library","/images/figma.svg"),
 ("Zoom Workplace","Business & CRM","$14.16","/user/month","https://zoom.us/","zoom.us","Zo","#2d8cff","Meetings","Video meetings, team chat and phone in one place — with AI Companion to summarize meetings and draft follow-ups.","HD video meetings|AI Companion summaries|Team chat & phone|Webinars & whiteboard","/images/zoom.svg"),
 ("Shopify","Business & CRM","$39","/month","https://www.shopify.com/","shopify.com","Sh","#95bf47","Sell Online","Start and grow an online store — themes, payments, shipping and marketing tools, no coding needed.","Drag-and-drop store builder|Shopify Payments & checkout|App store with 8,000+ apps|Sell on social & marketplaces","/images/shopify.svg"),
 ("GitHub Copilot","Developer Tools","$10","/month","https://github.com/features/copilot","github.com","Gh","#24292f","For Developers","Your AI pair programmer — autocomplete, chat and code review inside your editor, trained on public code.","AI code completions|Copilot Chat in your IDE|Works in VS Code & JetBrains|Code review & CLI help","/images/github.svg"),
 ("Hostinger","Developer Tools","$2.99","/month","https://www.hostinger.com/","hostinger.com","Ho","#673de6","Hosting","Affordable, fast web hosting with a free domain, SSL and AI website builder — ideal for launching your first site.","Free domain & SSL|99.9% uptime|AI website builder|24/7 support","/images/hostinger.svg"),
 ("Grammarly","AI Tools","$12","/member/month","https://www.grammarly.com/","grammarly.com","Gr","#027e6f","AI Writing","AI writing assistant that fixes grammar, rewrites sentences and keeps your team's tone consistent — inside the apps you already use.","Grammar & spelling checks|Full-sentence rewrites|Tone & brand-voice settings|Plagiarism & AI detection","/images/grammarly.svg"),
 ("Monday.com","Productivity","$9","/user/month","https://monday.com/","monday.com","Mo","#ff3d57","Project Management","Visual work management — boards, timelines and automations that turn chaotic projects into a plan everyone can follow.","Customizable boards & views|Timeline & Gantt charts|250+ automations a month|200+ integrations","/images/monday.svg"),
 ("Asana","Productivity","$10.99","/user/month","https://asana.com/","asana.com","As","#f06a6a","Team Projects","Work management for teams — plan projects, assign tasks and hit deadlines with timelines, dashboards and unlimited automations.","Timeline & Gantt views|Unlimited automations|Reporting dashboards|Custom fields & forms","/images/asana.svg"),
 ("ClickUp","Productivity","$9","/user/month","https://clickup.com/","clickup.com","Cl","#7b68ee","All-in-One","One workspace for tasks, docs, goals and chat — the all-in-one alternative to juggling five separate tools.","Tasks, docs & goals in one|Gantt charts & custom fields|Native time tracking|Unlimited storage on Core","/images/clickup.svg"),
 ("Mailchimp","Marketing & SEO","$13","/month","https://mailchimp.com/","mailchimp.com","Mc","#ffe01b","Email Marketing","The best-known email marketing platform — build your list, send campaigns and automate follow-ups that turn subscribers into customers.","Email campaigns & templates|Automation flows up to 200 steps|Audience segmentation|300+ integrations","/images/mailchimp.svg"),
 ("Ahrefs","Marketing & SEO","$29","/month","https://ahrefs.com/","ahrefs.com","Ah","#ff6b00","Pro SEO","A full SEO suite built on one of the web's largest backlink indexes — find keywords, audit your site and research competitors.","Site Explorer & backlinks|Keywords Explorer|Site Audit|Rank Tracker","/images/ahrefs.svg"),
 ("Buffer","Marketing & SEO","$6","/channel/month","https://buffer.com/","buffer.com","Bu","#231f20","Social Scheduling","Simple social media scheduling — plan posts for every channel, publish on time and see what actually works.","Schedule posts across 12+ channels|Unlimited posts on Essentials|Analytics & reports|AI Assistant for captions","/images/buffer.svg"),
 ("Wix","Design","$17","/month","https://www.wix.com/","wix.com","Wx","#0c6efc","Website Builder","Drag-and-drop website builder with 2,000+ templates and an AI builder — launch a professional site with no code.","2,000+ customizable templates|AI website builder|Free domain for 1 year|Built-in SEO tools","/images/wix.svg"),
 ("Squarespace","Design","$19","/month","https://www.squarespace.com/","squarespace.com","Sq","#000000","Website Builder","Beautiful, award-winning website templates in an all-in-one platform — site, domain, hosting and commerce in one place.","Award-winning templates|All-in-one hosting & domain|Built-in commerce|Analytics included","/images/squarespace.svg"),
 ("Zendesk","Business & CRM","$19","/agent/month","https://www.zendesk.com/","zendesk.com","Ze","#03363d","Customer Support","Customer support software — ticketing, live chat and a help center that keeps every customer conversation in one place.","Email ticketing & routing|Live chat & messaging|Help centre & knowledge base|Prebuilt analytics dashboards","/images/zendesk.svg"),
 ("FreshBooks","Business & CRM","$23","/month","https://www.freshbooks.com/","freshbooks.com","Fr","#0075dd","Invoicing","Invoicing and accounting for freelancers and small businesses — send invoices, track expenses and get paid faster.","Unlimited invoicing|Expense tracking|Time tracking|Online payments by card & bank","/images/freshbooks.svg"),
 ("QuickBooks Online","Business & CRM","$38","/month","https://quickbooks.intuit.com/","quickbooks.intuit.com","Qb","#2ca01c","Accounting","Cloud accounting that most bookkeepers already know — track income and expenses, run payroll and stay tax-ready.","Invoicing & payments|Automated bank feeds|Income & expense tracking|Accountant access included","/images/quickbooks.svg"),
 ("Zapier","Developer Tools","$19.99","/month","https://zapier.com/","zapier.com","Za","#ff4f00","Automation","Connect 9,000+ apps and automate repetitive work — move data between tools without writing a line of code.","9,000+ app integrations|Multi-step Zaps|Webhooks & premium apps|AI by Zapier","/images/zapier.svg"),
 ("Airtable","Developer Tools","$20","/user/month","https://www.airtable.com/","airtable.com","Ai","#18bfff","Databases","A spreadsheet-database hybrid — organize projects, content and customers in flexible bases with views, automations and AI.","Grid, Kanban & Gantt views|25,000 automation runs a month|15,000 AI credits per user|100+ templates","/images/airtable.svg"),
 ("Claude","AI Tools","$20","/month","https://claude.ai/","claude.ai","Cl","#d97757","AI Assistant","Anthropic's AI assistant for writing, analysis and coding — strong on long documents and careful reasoning.","Long-document analysis|Writing & editing help|Claude Code for developers|Projects & file uploads","/images/claude.svg"),
 ("Perplexity","AI Tools","$20","/month","https://www.perplexity.ai/","perplexity.ai","Px","#20808d","AI Search","An AI answer engine that searches the web and cites its sources — built for research you need to verify.","Answers with citations|Deep research mode|Multiple AI models|Follow-up questions","/images/perplexity.svg"),
 ("Trello","Productivity","$5","/user/month","https://trello.com/","trello.com","Tr","#0052cc","Kanban Boards","Simple visual boards, lists and cards to organize projects — drag, drop and done, with a generous free plan.","Boards, lists & cards|Butler automations|Power-Ups & integrations|Free plan with 10 boards","/images/trello.svg"),
 ("Calendly","Productivity","$10","/seat/month","https://calendly.com/","calendly.com","Ca","#006bff","Scheduling","Share a booking link and let clients pick a time — no more email chains to arrange a meeting.","Unlimited event types on Standard|Calendar sync & reminders|Payments via Stripe & PayPal|Team round-robin scheduling","/images/calendly.svg"),
 ("Typeform","Marketing & SEO","$28","/month","https://www.typeform.com/","typeform.com","Tf","#262627","Forms & Surveys","Beautiful one-question-at-a-time forms and surveys that people actually finish — for leads, feedback and quizzes.","Conversational form design|Logic jumps & branching|100 responses on Basic|Integrations & exports","/images/typeform.svg"),
 ("Miro","Design","$8","/member/month","https://miro.com/","miro.com","Mi","#050038","Whiteboard","An infinite online whiteboard for workshops, diagrams and planning — with thousands of ready templates.","Infinite canvas & templates|Real-time collaboration|Diagrams & mind maps|Free plan with 3 boards","/images/miro.svg"),
 ("Google Workspace","Business & CRM","$7","/user/month","https://workspace.google.com/","workspace.google.com","Gw","#4285f4","Office Suite","Gmail on your own domain plus Docs, Drive, Sheets and Meet — the default office suite for small teams.","Custom-domain Gmail|Docs, Sheets & Slides|30 GB pooled storage on Starter|Meet video calls","/images/google-workspace.svg"),
 ("Pipedrive","Business & CRM","$14","/user/month","https://www.pipedrive.com/","pipedrive.com","Pd","#017737","Sales CRM","A visual sales pipeline CRM that shows every deal and the next action — built for teams that sell every day.","Visual deal pipeline|Activity reminders|Email sync & templates|Reporting dashboards","/images/pipedrive.svg"),
 ("Linear","Developer Tools","$10","/user/month","https://linear.app/","linear.app","Li","#5e6ad2","Issue Tracking","Fast, keyboard-first issue tracking for product teams — cycles, projects and roadmaps without the bloat.","Keyboard-first issue tracking|Cycles & project roadmaps|GitHub integration|Free plan with 250 issues","/images/linear.svg"),
 ("Vercel","Developer Tools","$20","/user/month","https://vercel.com/","vercel.com","Ve","#000000","Deployment","Deploy websites and web apps to a global edge network — preview every change before it goes live.","Git-push deployments|Preview URLs for every change|Global edge network|Custom domains & SSL","/images/vercel.svg"),
 ("Make","Developer Tools","$9","/month billed annually","https://www.make.com/","make.com","Mk","#6d00cc","Automation","Visual automation scenarios that connect your apps — a lower-cost Zapier alternative with 10,000 credits on Core.","Visual scenario builder|10,000 credits on Core|Unlimited scenarios on paid plans|Free plan with 1,000 credits","/images/make.svg"),
 ("n8n","Developer Tools","€20","/month billed annually","https://n8n.io/","n8n.io","n8","#ea4b71","Automation","Workflow automation you can run in the cloud or self-host for free — priced per execution, not per step.","Free self-hosted Community Edition|2,500 executions on Starter|Unlimited users and workflows|AI workflow nodes","/images/n8n.svg"),
 ("IFTTT","Developer Tools","$2.99","/month Starter; $2.09 billed annually","https://ifttt.com/","ifttt.com","If","#111827","Automation","Simple if-this-then-that Applets for apps and smart devices — the cheapest way to automate everyday tasks.","Unlimited Applets on every plan|5,000 credits on Starter|Smart-home and app services|Free plan with 1,000 credits","/images/ifttt.svg"),
 ("Pabbly Connect","Developer Tools","$16","/month billed annually","https://www.pabbly.com/connect/","pabbly.com","Pb","#0f766e","Automation","Connect 2,000+ apps with multi-step workflows, routers and formatters — triggers and internal steps do not count as tasks.","10,000 tasks on Standard|Triggers & internal steps free|Multi-step workflows & routers|Free plan with 100 tasks","/images/pabbly-connect.svg"),
 ("Activepieces","Developer Tools","$16","/month billed annually","https://www.activepieces.com/","activepieces.com","Ap","#7c3aed","Open Automation","Open-source workflow automation you can use in the cloud or self-host, billed per run rather than per step.","1,000 free credits a month|10,000 credits on Plus|Self-host option|AI agents & 700+ pieces","/images/activepieces.svg"),
 ("Obsidian","Productivity","Free","app; Sync $4/user/month billed annually","https://obsidian.md/","obsidian.md","Ob","#7c3aed","Free Notes","A private notes app that stores everything as plain Markdown files on your own device — no account needed to start.","Local Markdown files you own|Linked notes & graph view|Large plugin library|Optional Sync & Publish","/images/obsidian.svg"),
 ("Tally","Marketing & SEO","Free","Pro $29/month","https://tally.cello.so/mk2Coa9ZAxx","tally.so","Ta","#111827","Free Forms","A simple form builder with unlimited forms and submissions on the free plan — good for waitlists, surveys and lead capture.","Unlimited forms & submissions (fair use)|Conditional logic & file uploads|Payment collection|Integrations & exports","/images/tally.svg"),
 ("Cal.com","Productivity","Free","Teams $12/user/month billed annually","https://cal.com/","cal.com","Cal","#111827","Free Scheduling","Scheduling with unlimited event types and calendars for one user — a generous Calendly alternative.","Unlimited event types & calendars|Email & SMS notifications|Stripe & PayPal payments|100+ integrations","/images/calcom.svg"),
 ("Brevo","Marketing & SEO","$9","/month","https://www.brevo.com/","brevo.com","Br","#0b996e","Email & CRM","Email, SMS and CRM in one place, priced by emails sent rather than contacts stored — with a free plan to start.","300 free emails a day|Email & SMS campaigns|CRM & automation|Transactional email","/images/brevo.svg"),
 ("ElevenLabs","AI Tools","$6","/month Starter; free plan","https://elevenlabs.io/","elevenlabs.io","El","#111111","AI Voice","Turn text into natural-sounding speech for videos, podcasts and audiobooks, with voice cloning on paid plans.","Text-to-speech in many languages|Instant voice cloning on Starter|Sound effects & dubbing tools|API for apps and workflows","/images/elevenlabs.svg"),
 ("Leonardo AI","AI Tools","$12","/month Essential; free plan","https://leonardo.ai/","leonardo.ai","Le","#7c3aed","AI Images","Create and edit AI images and video with a choice of models, style controls and private generations on paid plans.","150 free fast tokens a day|80+ models on Essential|Private creations on paid plans|Image editing & upscaling","/images/leonardo.svg"),
 ("Runway","AI Tools","$12","/month billed annually; free plan","https://runway.com/","runway.com","Rw","#000000","AI Video","Generate and edit AI video from text or images, with camera controls and upscaling for creators and marketing teams.","Text-to-video generation|Image-to-video & editing tools|4K upscaling on Standard|No watermarks on paid plans","/images/runway.svg"),
 ("Descript","AI Tools","$16","/person/month billed annually; free plan","https://www.descript.com/","descript.com","De","#6c5ce7","Video Editing","Edit video and podcasts by editing the transcript — delete a word and the clip cuts itself.","Text-based video editing|Automatic transcription|AI voice & filler-word removal|Screen recording & captions","/images/descript.svg"),
 ("Otter.ai","Productivity","$8.33","/user/month billed annually; free plan","https://otter.ai/","otter.ai","Ot","#1a73e8","Meeting Notes","An AI notetaker that joins Zoom, Teams and Meet calls, then writes transcripts, summaries and action items.","Live meeting transcription|AI summaries & action items|Searchable conversation history|Zoom, Teams & Meet support","/images/otter.svg"),
 ("Loom","Productivity","$15","/user/month billed annually; free plan","https://www.loom.com/","loom.com","Lo","#625df5","Video Messages","Record your screen and camera to explain anything in a short video instead of booking another meeting.","Screen & camera recording|Shareable video links|Transcripts & comments|AI summaries on Business + AI","/images/loom.svg"),
 ("Kit","Marketing & SEO","Free","Creator from $39/month","https://kit.com/","kit.com","Ki","#f45d22","Creator Email","Email marketing built for creators — grow a list, send broadcasts and sell digital products from one account.","Free up to 10,000 subscribers|Forms & landing pages|Automations on Creator|Sell products & subscriptions","/images/kit.svg"),
 ("ActiveCampaign","Marketing & SEO","$15","/month billed yearly, 1,000 contacts","https://www.activecampaign.com/","activecampaign.com","Ac","#356ae6","Email Automation","Email marketing with deep multi-step automations that react to clicks, purchases and site visits.","Multi-step automation builder|950+ automation recipes|Email templates & forms|Shopify & WooCommerce integrations","/images/activecampaign.svg"),
 ("Webflow","Design","$15","/month billed yearly; free plan","https://webflow.com/","webflow.com","Wf","#4353ff","Website Builder","Design and publish professional websites visually, with a CMS, hosting and clean code under the hood.","Visual design canvas|CMS on Premium plan|Hosting & custom domain|SEO controls built in","/images/webflow.svg"),
 ("Framer","Design","$10","/month billed yearly; free plan","https://www.framer.com/","framer.com","Fm","#0055ff","Website Builder","Design and publish fast marketing sites and portfolios on a free-form canvas, no code required.","Free-form design canvas|CMS & hosting included|AI page generation help|Custom domain on paid plans","/images/framer.svg"),
 ("Zoho CRM","Business & CRM","Free","Standard $14/user/month billed annually","https://www.zoho.com/crm/","zoho.com","Zo","#e42527","Free CRM","A full CRM for leads, deals and follow-ups that stays free for up to three users, with fair paid pricing after that.","Free for up to 3 users|Leads, deals & pipelines|Workflow automation|Mobile apps included","/images/zoho.svg"),
 ("Freshdesk","Business & CRM","$19","/agent/month billed annually","https://www.freshworks.com/freshdesk/","freshworks.com","Fd","#0f7b6c","Customer Support","Help-desk ticketing, a shared inbox and a knowledge base for support teams that have outgrown a shared email address.","Ticketing & shared inbox|Customer portal & knowledge base|Automations & reports|Freddy AI agent sessions","/images/freshdesk.svg"),
 ("Microsoft 365","Business & CRM","$7","/user/month billed annually","https://www.microsoft.com/en-us/microsoft-365/business","microsoft.com","M365","#d83b01","Office Suite","Outlook email on your domain, Teams, OneDrive and Word, Excel and PowerPoint for small teams.","Custom-domain Outlook email|Teams chat & meetings|1 TB OneDrive per user|Word, Excel & PowerPoint","/images/microsoft365.svg"),
 ("Supabase","Developer Tools","$25","/month Pro; free plan","https://supabase.com/","supabase.com","Su","#3ecf8e","Backend & Database","An open-source backend with Postgres database, auth, storage and edge functions — generous free tier for prototypes.","Postgres database & APIs|Authentication & file storage|Edge functions & realtime|Free tier for 2 projects","/images/supabase.svg"),
 ("Salesforce","Business & CRM","$25","/user/month Starter Suite","https://www.salesforce.com/","salesforce.com","Sf","#00a1e0","CRM Leader","The CRM most large sales teams standardize on — accounts, pipeline, marketing and service in one platform that scales far beyond a spreadsheet.","Sales pipeline & forecasting|Marketing email & lead scoring|Service cases & support tools|Huge app and integration ecosystem","/images/salesforce.svg"),
 ("Kajabi","Marketing & SEO","$143","/month billed yearly Basic; $179 monthly","https://kajabi.com/","kajabi.com","Ka","#5a2d81","Courses & Coaching","Sell courses, coaching and memberships with your website, email and checkout in one account — no separate plugins to maintain.","Courses, coaching & communities|Website, funnels & checkout|Unlimited email sends on Basic|2,500 contacts on Basic","/images/kajabi.svg"),
 ("Teachable","Marketing & SEO","$29","/month billed yearly Starter; $39 monthly","https://teachable.com/","teachable.com","Te","#1b4942","Online Courses","Turn lessons into a paid online school with checkout, student management and certificates handled for you.","Course builder & student pages|Checkout & payment handling|Quizzes and certificates|7.5% fee on Starter, 0% on Builder","/images/teachable.svg"),
 ("ClickFunnels","Marketing & SEO","$81","/month billed yearly Launch; $97 monthly","https://www.clickfunnels.com/signup-flow?aff=a27a4d70e431aefeb58e17a735baebe51b24d1650f3b54c7a588e37aacd26df","clickfunnels.com","Cf","#1d4ed8","Sales Funnels","Build landing pages, order forms and follow-up emails as one funnel, aimed at turning ad clicks into buyers.","Drag-and-drop funnel builder|Order forms & upsells|Email follow-up built in|10,000 contacts on Launch","/images/clickfunnels.svg"),
 ("Surfer SEO","Marketing & SEO","$49","/month billed yearly Discovery; $59 monthly","https://surferseo.com/","surferseo.com","Su","#0ea47a","Content SEO","Score a draft against the pages already ranking for your keyword, with term and structure suggestions as you write.","Content Editor with live score|Keyword and topic research|AI writing and humanizer tools|120 documents a year on Discovery","/images/surfer-seo.svg"),
 ("1Password","Productivity","$3.99","/month billed yearly Individual","https://1password.com/","1password.com","1P","#1a8cff","Password Manager","Store passwords, cards and secure notes in one vault that autofills on every device, with breach alerts built in.","Unlimited passwords on all devices|Autofill in browsers and apps|Watchtower breach monitoring|Shared vaults for families and teams","/images/1password.svg"),
 ("NordVPN","Productivity","$2.99","/month 2-yr intro; renews $139.08/yr","https://nordvpn.com/","nordvpn.com","Nv","#4687ff","VPN Privacy","Encrypt your connection on public Wi-Fi and route traffic through servers in dozens of countries, on up to 10 devices at once.","Fast servers worldwide|10 simultaneous devices|Threat Protection malware blocking|30-day money-back guarantee","/images/nordvpn.svg"),
 ("Dropbox","Productivity","$9.99","/month billed yearly Plus 2 TB; $11.99 monthly","https://www.dropbox.com/","dropbox.com","Db","#0061ff","Cloud Storage","Sync and share files across Windows, Mac, Linux and phones, with big-file transfers and 30 days to undo mistakes.","2 TB storage on Plus|Unlimited connected devices|Transfers up to 50 GB|30-day file recovery","/images/dropbox.svg"),
 ("Intercom","Business & CRM","$29","/seat/month billed annually Essential; Fin $0.99/outcome","https://www.intercom.com/","intercom.com","Ic","#1f8ded","Customer Messaging","Live chat, a shared support inbox and an AI agent that resolves common questions before a human has to step in.","Messenger live chat|Shared inbox & ticketing|Fin AI agent per outcome|Help center included","/images/intercom.svg"),
 ("SurveyMonkey","Marketing & SEO","$39","/month billed annually Advantage","https://www.surveymonkey.com/","surveymonkey.com","Sm","#00bf6f","Surveys & Feedback","Run customer, employee and market surveys from ready templates, then analyze answers without a spreadsheet marathon.","Large survey template library|15,000 responses a year on Advantage|Skip logic and data exports|NPS and satisfaction tracking","/images/surveymonkey.svg"),
 ("DocuSign","Business & CRM","$10","/month billed annually Personal; 5 envelopes/month","https://www.docusign.com/","docusign.com","Ds","#4c00ff","E-Signatures","Send contracts for legally binding e-signature and track who has opened, signed or stalled — no printing or scanning.","Legally binding e-signatures|5 envelopes a month on Personal|Signer reminders and audit trail|Templates on Standard and up","/images/docusign.svg"),
 ("PandaDoc","Business & CRM","$19","/seat/month billed annually Starter","https://www.pandadoc.com/","pandadoc.com","Pd","#248567","Proposals & Docs","Build proposals and quotes with pricing tables, then collect the signature in the same document instead of emailing PDFs.","Proposal and quote builder|Pricing tables in documents|E-signature and tracking|Free plan for 5 documents a month","/images/pandadoc.svg"),
 ("Xero","Business & CRM","$27","/month Early","https://www.xero.com/","xero.com","Xe","#13b5ea","Accounting","Cloud accounting with bank feeds, invoicing and reports, and unlimited users on every plan so your accountant can just log in.","Unlimited users on all plans|Bank reconciliation feeds|Invoicing and bill tracking|Reports your accountant will like","/images/xero.svg"),
 ("Gusto","Business & CRM","$49","/month + $6/person Simple","https://gusto.com/","gusto.com","Gu","#f45d48","Payroll & HR","Run US payroll with tax filing handled for you, plus benefits, time tracking and HR paperwork in the same place.","Full-service US payroll|Automatic tax filing|Benefits and 401(k) options|Employee self-service portal","/images/gusto.svg"),
 ("Deel","Business & CRM","$49","/contractor/month; EOR from $599/employee/month","https://www.deel.com/","deel.com","De","#15357a","Global Hiring","Hire and pay contractors or full-time employees in other countries without opening a local company first.","Contractor payments worldwide|Employer of Record in 100+ countries|Localized contracts included|Payroll and compliance handled","/images/deel.svg"),
 ("MailerLite","Marketing & SEO","$12","/month Comfort, 500 subscribers; free plan","https://www.mailerlite.com/","mailerlite.com","Ml","#09c269","Email Marketing","Simple email marketing with newsletters, automations, landing pages and signup forms, priced by active subscribers.","Drag-and-drop email editor|Automations and signup forms|Landing pages and websites|Free plan for 250 subscribers","/images/mailerlite.svg"),
 ("GetResponse","Marketing & SEO","$19","/month Starter, 1,000 contacts; free plan","https://www.getresponse.com/","getresponse.com","Gr","#00baff","Email Marketing","Email marketing with unlimited sends on paid plans, plus landing pages, funnels, webinars and courses on higher tiers.","Unlimited sends on paid plans|Automation workflows|Landing pages and funnels|Free plan for 500 contacts","/images/getresponse.svg"),
 ("Synthesia","AI Tools","$19","/month Starter; free Basic plan","https://www.synthesia.io/","synthesia.io","Sy","#6c3df4","AI Video","Turn a script into a presenter-led training or explainer video with AI avatars and voices in many languages.","AI avatars and voices|140+ languages|Templates and captions|Free Basic plan, watermarked","/images/synthesia.svg"),
 ("HeyGen","AI Tools","$29","/month Creator; free plan","https://www.heygen.com/","heygen.com","Hg","#5b5bd6","AI Video","Create avatar videos and translate talking-head clips with lip-sync, aimed at creators and marketing teams.","AI avatars and voice cloning|Video translation with lip-sync|600 credits on Creator|Free plan, 3 videos a month","/images/heygen.svg"),
 ("Netlify","Developer Tools","$9","/month Personal; free plan","https://www.netlify.com/","netlify.com","Nf","#00c7b7","Deployment","Deploy static sites and web apps from Git to a global CDN, with preview deploys for every change.","Git-push deployments|Deploy previews|Global CDN and SSL|Free plan with 300 credits","/images/netlify.svg"),
 ("Basecamp","Productivity","$29","/month Freelancer, up to 5 users; free plan","https://basecamp.com/","basecamp.com","Bc","#1d2d35","Project Management","Calm project management with to-dos, message boards, schedules and file sharing at one flat price, not per seat.","To-dos, boards and schedules|Client access included|Flat pricing, no per-seat fees|Free plan for 1 project","/images/basecamp.svg"),
 ("Close","Business & CRM","$9","/month Solo billed annually; free trial","https://close.com/","close.com","Cl","#5b6cff","Sales CRM","A sales CRM with calling, email and SMS built in, so reps work leads without switching apps.","Built-in calling and SMS|Email sequences and workflows|AI sales assistant credits|14-day free trial, no card","/images/close.svg"),
 ("Hootsuite","Marketing & SEO","$69","/month Essentials billed annually; free trial","https://www.hootsuite.com/","hootsuite.com","Hs","#143059","Social Scheduling","Schedule, publish and report on social media across accounts from one calendar and inbox.","5 accounts on Essentials|Scheduling calendar|Unified inbox|Analytics and AI captions","/images/hootsuite.svg"),
 ("Moz Pro","Marketing & SEO","$49","/month Starter, 1 website","https://moz.com/products/pro","moz.com","Mz","#4a9fd8","SEO Tools","Keyword research, rank tracking, site crawls and Domain Authority checks for one website on Starter.","Keyword Explorer|Rank tracking|Site crawl and audits|Domain Authority metrics","/images/moz.svg"),
 ("WordPress.com","Design","$4","/month Personal billed yearly; free plan","https://wordpress.com/","wordpress.com","Wp","#21759b","Website Builder","Hosted WordPress with hosting, updates and security handled for you — start free, add a domain and plugins on paid plans.","Hosting and updates handled|Free plan to start|Custom domain on paid plans|Plugins on paid plans","/images/wordpress.svg"),
 ("Writesonic","AI Tools","$79","/month billed annually Starter; free trial","https://writesonic.com/","writesonic.com","Ws","#7c3aed","AI Search Visibility","Track how your brand appears in AI search answers and produce SEO articles from the same platform.","AI search visibility tracking|15 AI articles on Starter|Site audits|7-day free trial","/images/writesonic.svg"),
 ("QuillBot","AI Tools","$8.33","/month Premium billed annually; free plan","https://quillbot.com/","quillbot.com","Qb","#499557","AI Writing","Paraphrase, grammar-check, summarize and humanize text in the browser, with a useful free plan.","Paraphraser in 9 modes on Premium|Grammar checker|Summarizer and AI detector|Free plan with word limits","/images/quillbot.svg"),
 ("Thinkific","Marketing & SEO","$82","/month billed yearly Start; free trial","https://www.thinkific.com/","thinkific.com","Th","#0f1e46","Online Courses","Build and sell online courses and communities with checkout, quizzes and certificates handled for you.","Unlimited courses on Start|Community spaces|Checkout and payments|30-day free trial","/images/thinkific.svg"),
 ("Gumroad","Business & CRM","Free","no monthly fee; 10% + 50¢ per direct sale","https://gumroad.com/","gumroad.com","Gu","#ff90e8","Sell Digital Products","Sell ebooks, templates, courses and software with a checkout link in minutes — you pay only when you sell.","No monthly fee|Checkout and file delivery|Sales tax handled|Discover marketplace","/images/gumroad.svg"),
 ("beehiiv","Marketing & SEO","Free","up to 2,500 subscribers; Lite $49/month billed yearly","https://www.beehiiv.com/","beehiiv.com","be","#111827","Newsletter Platform","A newsletter platform built for growth — website, recommendation network, paid subscriptions with a 0% platform cut on Lite, and ad monetisation in one account.","Free up to 2,500 subscribers|Paid subscriptions, 0% take rate on Lite|Recommendation network for growth|Website, polls & A/B testing","/images/beehiiv.svg"),
 ("Fireflies.ai","Productivity","$10","/seat/month Pro billed annually; free plan","https://fireflies.ai/","fireflies.ai","Ff","#6d28d9","AI Meeting Notes","An AI notetaker that joins Zoom, Meet and Teams calls, then returns a searchable transcript, summary and action items in 100+ languages.","Joins calls and transcribes in 100+ languages|AI summaries & action items|Searchable meeting archive|CRM and task integrations","/images/fireflies.svg"),
 ("ProWritingAid","AI Tools","$10","/month Premium billed yearly; free plan","https://prowritingaid.com/","prowritingaid.com","Pw","#5b3df5","AI Writing","A grammar and style editor built for long documents — 25+ editing reports for books, reports and manuscripts, not just quick fixes.","25+ style and readability reports|Grammar, spelling & punctuation checks|Unlimited rephrases on Premium|Lifetime licence option ($399)","/images/prowritingaid.svg"),
 ('Apollo.io','Business & CRM','$49','/user/month Basic billed annually; free plan','https://www.apollo.io/','apollo.io','Ap','#f59e0b','Sales Leads','A B2B sales platform with a large contact database, email sequences and a dialer, so reps can find leads and reach them from one place.','240M+ contact database|Email sequences & dialer|CRM integrations|Intent data & enrichment','/images/apollo.svg'),
 ('Copy.ai','AI Tools','$24','/month Chat billed yearly, 5 seats','https://www.copy.ai/','copy.ai','Co','#7c3aed','AI Writing','An AI workspace for marketing and sales teams, with access to several leading AI models, brand voice and shared projects for five seats.','OpenAI, Anthropic & Gemini models|Brand voice & shared projects|5 seats included|GTM workflow plans available','/images/copyai.svg'),
 ('InVideo','AI Tools','$10','/seat/month Starter billed annually; free plan','https://invideo.io/','invideo.io','In','#2563eb','AI Video','Turn a text prompt into a finished video with AI generation, stock media, voiceover and a timeline editor for final touches.','Prompt-to-video generation|Stock media & voiceover|Timeline editor|Guest seats on paid plans','/images/invideo.svg'),
 ('Hunter.io','Marketing & SEO','$34','/month Starter billed yearly; free plan','https://hunter.io/','hunter.io','Hu','#f97316','Email Finder','Find and verify professional email addresses, then run outreach sequences with unlimited team members sharing one credit pool.','Email finder & verifier|Outreach sequences|Unlimited users|Domain search & enrichment','/images/hunter.svg'),
 ('lemlist','Marketing & SEO','$55','/month Email plan billed yearly','https://www.lemlist.com/','lemlist.com','Le','#0ea5e9','Cold Outreach','Cold outreach platform for email, LinkedIn and calls, with personalisation, warm-up and unlimited users on the Email plan.','Email, LinkedIn & call outreach|Personalised images & videos|Email warm-up included|Unlimited users on Email plan','/images/lemlist.svg'),
 ('Pictory','AI Tools','$25','/month Starter billed annually; free trial','https://pictory.ai/','pictory.ai','Pi','#db2777','AI Video','Turn scripts, articles and recordings into captioned videos with stock footage, AI voiceover and an AI video agent.','Script & article to video|Stock footage library|AI voiceover & captions|14-day free trial','/images/pictory.svg'),
 ('Postman','Developer Tools','$9','/month Solo billed annually; free plan','https://www.postman.com/','postman.com','Po','#ff6c37','API Platform','The standard workspace for designing, testing, documenting and monitoring APIs, alone or with your whole team.','API client & collections|Automated tests & monitors|Mock servers & docs|Team workspaces','/images/postman.svg'),
 ('Sentry','Developer Tools','$26','/month Team billed annually; free plan','https://sentry.io/','sentry.io','Se','#7c3aed','Error Tracking','Error and performance monitoring that shows exactly where your app broke, with stack traces, releases and alerts.','Error grouping & stack traces|Performance tracing|Release tracking|Alerts for new issues','/images/sentry.svg'),
 ('SE Ranking','Marketing & SEO','$129','/month Core; $103.20 billed yearly','https://seranking.com/','seranking.com','SE','#2563eb','SEO Suite','An all-in-one SEO suite with rank tracking, site audits, keyword and competitor research and backlink checks, built for small teams and agencies.','Rank tracking for 2,000 keywords on Core|10 projects on Core|Site audits & backlink checks|14-day free trial','/images/se-ranking.svg'),
 ('Microsoft Teams','Productivity','$4','/user/month Essentials billed yearly; free plan','https://www.microsoft.com/en-us/microsoft-teams/group-chat-software','microsoft.com','MT','#5059c9','Team Chat','Team chat and meetings in one app, with channels, calls and Microsoft 365 file sharing for small businesses.','Chat, channels & meetings|Meetings up to 300 people on Essentials|Microsoft 365 integration|Free plan to start','/images/microsoft-teams.svg'),
 ('Zoho Cliq','Productivity','$1.80','/user/month Professional billed yearly; free plan','https://www.zoho.com/cliq/','zoho.com','ZC','#e42527','Budget Chat','Low-cost team chat with channels, calls, tasks and Zoho app integrations, plus a flat price for up to 25 users.','Cheapest paid seat at $1.80|Standard $16.20 flat up to 25 users|Channels, calls & tasks|Free plan included','/images/zoho-cliq.svg'),
 ('SpyFu','Marketing & SEO','$39','/month Basic; $29 billed yearly','https://www.spyfu.com/','spyfu.com','Spy','#b45309','Competitor Research','See which keywords competitors rank for and bid on, with years of ad history, so a small business can copy what already works in its market.','Competitor keyword research|Google Ads history|Rank tracking included|Limited free searches','/images/spyfu.svg'),
 ('Shortcut','Developer Tools','$8.50','/user/month Team billed yearly; free plan','https://www.shortcut.com/','shortcut.com','Sc','#2e6ff2','Issue Tracking','Project management built for software teams — stories, epics, iterations and roadmaps without heavy setup, free for up to 10 users.','Stories, epics & iterations|Free for up to 10 users|GitHub, Slack & Figma integrations|Roadmaps & reports','/images/shortcut.svg'),
 # Paid-only additions 2026-12-20: no permanent free plan (trials stated in notes).
 ('Instantly', 'Marketing & SEO', '$37.60', '/month Growth billed yearly; $47 monthly; 14-day trial', 'https://instantly.ai/', 'instantly.ai', 'In', '#6d28d9', 'Cold Email', 'Cold email outreach built for volume — unlimited sending accounts and warm-up on every plan, so campaigns scale without buying more inboxes.', '1,000 uploaded contacts & 5,000 emails a month on Growth|Unlimited email accounts & warm-up|Campaigns, sequences & analytics|14-day free trial; no free plan', '/images/instantly.svg'),
 ('SocialBee', 'Marketing & SEO', '$24.20', '/month Bootstrap billed yearly; $29 monthly; free trial', 'https://socialbee.com/', 'socialbee.com', 'Sb', '#f59e0b', 'Social Scheduling', 'Plan, categorise and recycle social posts for up to 5 profiles on Bootstrap, with AI captions and a content calendar in one workspace.', '5 social profiles & 1 workspace on Bootstrap|Category-based post recycling|AI caption help & Canva integration|Free trial; no free plan', '/images/socialbee.svg'),
 ('Smartlead', 'Marketing & SEO', '$32', '/month Base billed yearly; $39 monthly; free trial', 'https://www.smartlead.ai/', 'smartlead.ai', 'Sm', '#0f766e', 'Cold Email', 'Cold outreach with unlimited mailboxes and warm-up, built for agencies and lead-gen teams that send at serious volume.', '2,000 contacts & 6,000 sends a month on Base|Unlimited mailboxes & warm-up|Master inbox for replies|Free trial; no free plan', '/images/smartlead.svg'),
 ('Sendible', 'Marketing & SEO', '$30', '/month Core billed yearly; $35 monthly; 14-day trial', 'https://www.sendible.com/', 'sendible.com', 'Se', '#1d4ed8', 'Social Scheduling', 'Social media management priced by workspaces, not seats — unlimited users, 6 profiles on Core, with approvals and reports on higher plans.', '6 social profiles & unlimited users on Core|Unlimited scheduling & AI Assist|Monitoring, replies & standard reports|14-day free trial; no free plan', '/images/sendible.svg'),
 ('Kagi', 'AI Tools', '$5', '/month Starter + tax; Pro $10/month unlimited', 'https://kagi.com/', 'kagi.com', 'Ka', '#111827', 'AI Search', 'A paid, ad-free search engine with no tracking — Starter covers 300 searches a month and Pro removes the limit.', 'Ad-free search with no tracking|300 searches a month on Starter|Unlimited searches on Pro ($10/month + tax)|100-search trial; no free plan', '/images/kagi.svg'),
 ('scite', 'AI Tools', '$12', '/month Basic billed yearly; $20 monthly; free trial', 'https://scite.ai/', 'scite.ai', 'sc', '#2563eb', 'AI Research', 'See whether later papers support or contradict a study before you cite it — Smart Citations for researchers, students and writers.', 'Smart Citations: supporting vs contrasting|Search across research papers|Citation context, not just counts|Free trial; no free plan', '/images/scite.svg'),
 ('Winston AI', 'AI Tools', '$10', '/month Essential billed yearly; $18 monthly; 14-day trial', 'https://gowinston.ai/', 'gowinston.ai', 'Wi', '#7c3aed', 'AI Detection', 'Detect AI-written text and images before you publish or grade — 100,000 credits a month on Essential, with OCR and PDF reports.', '100,000 credits a month on Essential|AI text, image & deepfake detection|OCR & PDF reports|14-day trial with 2,000 credits; no free plan', '/images/winston-ai.svg'),
 ('Less Annoying CRM', 'Business & CRM', '$15', '/user/month; 30-day trial', 'https://www.lessannoyingcrm.com/', 'lessannoyingcrm.com', 'LA', '#0ea5e9', 'Simple CRM', 'One simple CRM plan with everything included — contacts, tasks and calendar for small teams that do not want a complicated sales suite.', 'One plan, everything included|Contacts, tasks, calendar & pipelines|No contracts or setup fees|30-day free trial; no free plan', '/images/less-annoying-crm.svg'),
 ('Copper', 'Business & CRM', '$23', '/seat/month Basic billed annually; $29 monthly; free trial', 'https://www.copper.com/', 'copper.com', 'Co', '#b45309', 'Google CRM', 'A CRM that lives inside Gmail and Google Workspace, so contacts, deals and emails update without switching tabs.', 'Built for Google Workspace & Gmail|Pipelines & contact management|2,500 contacts on Basic|Free trial; no free plan', '/images/copper.svg'),
 ('LiveChat', 'Business & CRM', '$19', '/agent/month Starter billed annually; $25 monthly; 14-day trial', 'https://www.livechat.com/', 'livechat.com', 'Lc', '#dc2626', 'Live Chat', 'Add live chat to your website and answer customers in real time — Starter covers one seat, so growing teams step up a plan.', 'Website chat widget & canned responses|Chat reports & agent tools|Integrations with CRM & help desks|14-day free trial; no free plan', '/images/livechat.svg'),
 ('Acuity Scheduling', 'Business & CRM', '$16', '/month Starter billed annually; $20 monthly; free trial', 'https://acuityscheduling.com/', 'acuityscheduling.com', 'Ac', '#0f766e', 'Scheduling', 'Online booking for appointments and classes, with intake forms, reminders and payments — one calendar on Starter.', '1 calendar on Starter|Intake forms & automated reminders|Payments at booking|Free trial; no free plan', '/images/acuity-scheduling.svg'),
 ('Nutshell', 'Business & CRM', '$13', '/user/month Foundation billed annually; $19 monthly; free trial', 'https://www.nutshell.com/', 'nutshell.com', 'Nu', '#ea580c', 'Sales CRM', 'A straightforward sales CRM with pipelines and reporting for small teams — Foundation allows 100 open leads per user.', 'Pipelines & contact management|100 open leads on Foundation|Reporting & team collaboration|Free trial; no free plan', '/images/nutshell.svg'),
 ('Motion', 'Productivity', '$29', '/month Individuals Pro AI billed annually; $49 monthly; free trial', 'https://www.usemotion.com/', 'usemotion.com', 'Mo', '#4f46e5', 'AI Planner', 'An AI planner that auto-schedules your tasks around your calendar and reshuffles the day when meetings move.', 'Auto-scheduling for tasks & calendar|Teams Pro AI is $19/seat/month billed annually|Project & task management built in|Free trial; no free plan', '/images/motion.svg'),
 ('Sunsama', 'Productivity', '$17', '/user/month billed annually; $22 monthly; free trial', 'https://sunsama.com/', 'sunsama.com', 'Su', '#d97706', 'Daily Planner', 'A calm daily planner that pulls tasks from your other tools and helps you plan a realistic day, one morning at a time.', 'Guided daily planning ritual|Calendar & task-tool integrations|Timeboxing & focus view|Free trial; no free plan', '/images/sunsama.svg'),
 ('Superhuman', 'Productivity', '$25', '/member/month Starter billed annually; $30 monthly', 'https://superhuman.com/', 'superhuman.com', 'Sh', '#111827', 'Email Client', 'A fast, keyboard-first email client with split inbox, read statuses and AI writing help for people who live in their inbox.', 'Keyboard shortcuts for everything|Split inbox & read statuses|AI writing & follow-up reminders|No free plan and no free trial listed', '/images/superhuman.svg'),
 ('ExpressVPN', 'Productivity', '$2.99', '/month Basic 2-year plan ($83.72 upfront); renews $99.95/year', 'https://www.expressvpn.com/', 'expressvpn.com', 'Ex', '#b91c1c', 'VPN Privacy', 'Encrypt your connection on public Wi-Fi and route traffic through servers in dozens of countries, on up to 10 devices on Basic.', '10 simultaneous devices on Basic|Fast servers worldwide|30-day money-back guarantee|No free plan; check the renewal price', '/images/expressvpn.svg'),
 ('Envato Elements', 'Design', '$16.50', '/month Core billed annually; $39 monthly', 'https://elements.envato.com/', 'envato.com', 'En', '#65a30d', 'Stock & Templates', 'Unlimited downloads of templates, stock video, photos, fonts and graphics under one subscription, with AI credits on every plan.', 'Unlimited stock downloads|Templates, video, photos & fonts|20 AI credits a month on Core|Commercial licence per project; no free plan', '/images/envato-elements.svg'),
 ('Sketch', 'Design', '$12', '/editor/month Standard billed yearly; $14 monthly; free trial', 'https://www.sketch.com/', 'sketch.com', 'Sk', '#f59e0b', 'UI Design', 'The Mac design editor for interface work — shared libraries, symbols and developer handoff, with free viewers for stakeholders.', 'Native Mac design app|Shared libraries & symbols|Developer handoff included|Free viewers; editors are paid, no free plan', '/images/sketch.svg'),
 ('Balsamiq', 'Design', '$16', '/editor/month Starter billed annually; $23 monthly; free trial', 'https://balsamiq.com/', 'balsamiq.com', 'Ba', '#991b1b', 'Wireframing', 'Fast, sketch-style wireframes that keep feedback on structure instead of colours — unlimited free reviewers on every plan.', 'Up to 10 projects on Starter|Unlimited free reviewers|500 AI credits per editor a month|Free trial; no free plan', '/images/balsamiq.svg'),
 ('Storyblocks', 'Design', '$21', '/month Essentials billed annually; $42 monthly', 'https://www.storyblocks.com/', 'storyblocks.com', 'Sb', '#0e7490', 'Stock Video', 'Unlimited downloads of stock footage, templates, photos and vectors — music and sound effects join on the $30 All Access plan.', 'Unlimited 8K, 4K & HD footage|Templates, photos & vectors included|3,000 AI credits a month on Essentials|Music needs All Access ($30/month); no free plan', '/images/storyblocks.svg'),
 ('Epidemic Sound', 'Design', '$9.99', '/month Creator billed yearly; $17.99 monthly; 30-day trial', 'https://www.epidemicsound.com/', 'epidemicsound.com', 'Es', '#111827', 'Music & SFX', 'Royalty-free music and sound effects with unlimited downloads for videos and podcasts — Creator covers one monetised channel per platform.', 'Unlimited music & SFX downloads|Monetise 1 channel per platform on Creator|Ads & client work start on Pro ($16.99/month)|30-day trial; prices vary by country, no free plan', '/images/epidemic-sound.svg'),
 ('JetBrains All Products Pack', 'Developer Tools', '$299', '/year individual first year; $979/user/year for organisations', 'https://www.jetbrains.com/all/', 'jetbrains.com', 'JB', '#7c2d12', 'IDE Suite', 'Every JetBrains IDE in one subscription — IntelliJ IDEA, PyCharm, WebStorm, GoLand and more, with a perpetual fallback licence.', '10 IDEs & 16 tools in one subscription|Perpetual fallback licence on yearly plans|Individual price drops in years two and three|30-day trial; no free plan', '/images/jetbrains.svg'),
 ('PlanetScale', 'Developer Tools', '$5', '/month single-node Postgres; MySQL from $39/month', 'https://planetscale.com/', 'planetscale.com', 'Ps', '#111827', 'Database', 'A managed MySQL and Postgres platform with Git-style database branching, so schema changes deploy like code reviews.', 'Database branching & deploy requests|Vitess-powered MySQL scaling|Managed Postgres from $5/month|No free tier', '/images/planetscale.svg'),
 ('Cloudways', 'Developer Tools', '$11', '/month 1GB DigitalOcean server, billed hourly; free trial', 'https://www.cloudways.com/', 'cloudways.com', 'Cw', '#1e40af', 'Managed Hosting', 'Managed cloud hosting on DigitalOcean, Vultr, Linode, AWS or Google Cloud — server setup, security and staging handled for you.', 'Managed server stack & security|Staging sites & free SSL|Hourly billing capped at the monthly price|Free trial; no free plan', '/images/cloudways.svg'),
 ('DigitalOcean', 'Developer Tools', '$4', '/month Basic Droplet (512 MiB, 1 vCPU)', 'https://www.digitalocean.com/', 'digitalocean.com', 'DO', '#0069ff', 'Cloud Servers', 'Simple cloud servers for apps and websites — Droplets from $4 a month with generous transfer, plus managed databases and Kubernetes.', '512 MiB RAM, 10 GiB SSD & 500 GiB transfer on Basic|Per-second billing capped at the monthly price|Managed databases & Kubernetes add-ons|No free plan', '/images/digitalocean.svg'),
]

# Editorial ratings — SaaSChoice editors' own judgement, labelled "Editor's rating" on every card.
# These are NOT user reviews and NO review counts are shown anywhere.
EDITOR = {
 "ChatGPT Plus": (4.9, "Writing, coding & research", "Best all-round AI assistant|Voice mode & file uploads|Huge app ecosystem"),
 "Jasper AI": (4.6, "Marketing teams & brand voice", "Strong brand-voice memory|80+ copy templates|Great for long-form copy"),
 "Midjourney": (4.7, "Designers & creators", "Best-in-class image quality|Distinctive artistic styles|Active creator community"),
 "Notion": (4.8, "Teams, docs & wikis", "All-in-one workspace|Notion AI built in|100+ ready templates"),
 "Todoist": (4.7, "Personal productivity", "Fast and simple to use|Excellent recurring tasks|Works on every device"),
 "Slack": (4.7, "Team communication", "Channels keep work organized|2,600+ integrations|Reliable voice & video huddles"),
 "Semrush": (4.7, "SEO & content teams", "55+ tools in one suite|Deep competitor data|Strong site audits"),
 "HubSpot": (4.7, "Growing businesses", "Free CRM to start|Email marketing & automation|Sales, marketing & service in one"),
 "Systeme.io": (4.6, "Course creators & funnels", "Funnels + email + courses in one|Free plan to start|Simple, no-code setup"),
 "Canva Pro": (4.8, "Non-designers & social media", "600k+ templates|Magic Studio AI tools|One-click resize for any platform"),
 "Adobe Express": (4.6, "Cheapest paid design plan", "Premium only $9.99/month, no annual lock-in|345,000+ free templates|Adobe Fonts and Firefly AI"),
 "VistaCreate": (4.6, "Small teams sharing brand kits", "Pro covers up to 10 seats for $10/month yearly|100K+ free templates|Unlimited brand kits on Pro"),
 "Adobe Creative Cloud": (4.8, "Professional creatives", "Industry-standard apps|Adobe Firefly generative AI|100GB cloud storage"),
 "Figma": (4.8, "UI/UX design teams", "Real-time collaborative design|Excellent prototyping|Huge community plugin library"),
 "Zoom Workplace": (4.6, "Remote meetings", "Reliable HD video|AI Companion summaries|Team chat & phone included"),
 "Shopify": (4.7, "Selling online", "Easy drag-and-drop builder|8,000+ apps|Built-in payments & checkout"),
 "GitHub Copilot": (4.7, "Developers", "Accurate code completions|Works in VS Code & JetBrains|Copilot Chat in your IDE"),
 "Hostinger": (4.6, "First websites & blogs", "Very affordable pricing|Free domain & SSL|AI website builder included"),
 "Grammarly": (4.7, "Everyday writing & teams", "Works inside 1M+ apps|2,000 AI prompts a month on Pro|Style guide & brand tone"),
 "Monday.com": (4.6, "Visual project teams", "Beautiful, visual boards|Flexible for any workflow|Strong automations on Standard"),
 "Asana": (4.6, "Structured team projects", "Clear timelines & ownership|Unlimited automations on Starter|Free guests for clients"),
 "ClickUp": (4.6, "Small teams on a budget", "Huge value at $9/user|Everything in one place|Generous free plan"),
 "Mailchimp": (4.6, "Email lists & newsletters", "Easiest email builder to learn|Strong automation on Standard|Free plan to start"),
 "Ahrefs": (4.7, "Serious SEO work", "Best backlink data in the business|Deep keyword research|Reliable rank tracking"),
 "Buffer": (4.6, "Solo founders & creators", "Cheapest per-channel pricing|Dead simple to use|Free plan for 3 channels"),
 "Wix": (4.6, "First business websites", "Easiest builder to learn|Huge template library|AI builder gets you started fast"),
 "Squarespace": (4.7, "Portfolios & stylish sites", "Best-looking templates|Everything in one subscription|Great for creatives"),
 "Zendesk": (4.6, "Support teams", "Industry-standard ticketing|Omnichannel on Suite plans|Scales from 1 agent up"),
 "FreshBooks": (4.6, "Freelancers & invoicing", "Invoices in minutes|Clients pay online|Simple, jargon-free accounting"),
 "QuickBooks Online": (4.7, "Small business accounting", "The standard most accountants use|Strong reporting|Scales to 25 users"),
 "Zapier": (4.7, "Automating busywork", "Connects almost everything|No-code automation|Huge template library"),
 "Airtable": (4.6, "Flexible team databases", "Spreadsheet-simple, database-powerful|Great automations|Free plan to try"),
 "Claude": (4.8, "Writing, analysis & coding", "Excellent with long documents|Careful, clear reasoning|Claude Code included on Pro"),
 "Perplexity": (4.7, "Research with sources", "Every answer cites sources|Fast web research|Multiple models in one plan"),
 "Trello": (4.6, "Simple visual projects", "Easiest board tool to learn|Generous free plan|Cheap Standard plan"),
 "Calendly": (4.7, "Booking client meetings", "Ends scheduling email chains|Reliable reminders|Free plan to start"),
 "Typeform": (4.6, "Lead forms & surveys", "Forms people finish|Beautiful design out of the box|Smart logic jumps"),
 "Miro": (4.6, "Workshops & planning", "Huge template library|Great for remote workshops|Free plan for 3 boards"),
 "Google Workspace": (4.8, "Small team email & docs", "Gmail on your own domain|Docs and Drive everyone knows|Fair $7 starting price"),
 "Pipedrive": (4.6, "Sales teams & pipelines", "Visual pipeline anyone understands|Strong activity reminders|Fair entry price"),
 "Shortcut": (4.6, "Small software teams", "Free for up to 10 users|Stories and iterations|Simple setup, GitHub links"),
 "Linear": (4.7, "Product & engineering teams", "Very fast to use|Clean cycles and roadmaps|Great GitHub integration"),
 "Vercel": (4.7, "Deploying web apps", "Preview every change|Fast global hosting|Simple Git workflow"),
 "Make": (4.6, "Visual automation on a budget", "Much cheaper per run than Zapier|Visual scenario builder|Generous free plan"),
 "n8n": (4.6, "Technical teams and self-hosting", "Free self-hosted edition|Priced per execution, not per step|Unlimited users"),
 "Pabbly Connect": (4.5, "High task volume on a budget", "Triggers and internal steps are free|10,000 tasks on Standard|Multi-step workflows included"),
 "Activepieces": (4.6, "Open-source automation", "Billed per run, not per step|Free self-host option|1,000 free credits a month"),
 "IFTTT": (4.5, "Simple personal automations", "Cheapest paid automation|Unlimited Applets|Great for smart devices"),
 "Obsidian": (4.7, "Private notes you own", "App is free, no account needed|Plain Markdown files|Huge plugin library"),
 "Tally": (4.6, "Forms, waitlists & surveys", "Unlimited forms and submissions free|Logic and file uploads included|Simple to build"),
 "Cal.com": (4.6, "Solo scheduling & bookings", "Unlimited event types free|Payments built in|Calendly import"),
 "Brevo": (4.6, "Email lists on a budget", "300 free emails a day|Priced by sends, not contacts|SMS and CRM included"),
 "ElevenLabs": (4.7, "Voiceovers & narration", "Very natural AI voices|Cheap $6 commercial plan|Strong dubbing tools"),
 "Leonardo AI": (4.6, "AI images & concept art", "Daily free tokens|Many models in one place|Private paid generations"),
 "Runway": (4.6, "AI video creation", "Leading AI video models|Camera and motion controls|4K upscaling on Standard"),
 "Descript": (4.6, "Podcasts & talking-head video", "Edit video like a document|Fast transcription|Captions in minutes"),
 "Otter.ai": (4.6, "Meeting transcripts & notes", "Generous 300 free minutes|Joins your calls for you|Searchable history"),
 "Loom": (4.7, "Async updates & walkthroughs", "Fastest way to explain on video|Free plan to start|Transcripts included"),
 "Kit": (4.6, "Creators & newsletters", "Free to 10,000 subscribers|Sell products in the same account|Simple forms and pages"),
 "ActiveCampaign": (4.6, "Serious email automation", "Deepest automations in its class|Recipes for common flows|Strong ecommerce triggers"),
 "Webflow": (4.7, "Professional marketing sites", "Designer-grade control|Clean, fast hosting|Powerful CMS on Premium"),
 "Framer": (4.6, "Portfolios & landing pages", "Fast to design and publish|Generous free plan|Built-in CMS and hosting"),
 "Zoho CRM": (4.5, "Small sales teams on a budget", "Free for 3 users|Fair per-user pricing|Part of the Zoho suite"),
 "Freshdesk": (4.6, "Small support teams", "Solid ticketing at a fair price|Knowledge base included|AI agent sessions available"),
 "Microsoft 365": (4.7, "Teams that live in Office files", "Word, Excel & Outlook included|1 TB storage per user|Teams meetings built in"),
 "Supabase": (4.7, "App backends & prototypes", "Real Postgres, not a toy database|Auth and storage included|Generous free tier"),
 "Salesforce": (4.7, "Sales teams that will scale", "The CRM standard for large teams|Deep reporting and forecasting|Huge integration ecosystem"),
 "Kajabi": (4.6, "Course creators & coaches", "Everything in one account|No transaction fee on sales|Strong community features"),
 "Teachable": (4.5, "First online courses", "Simple course setup|Checkout handled for you|Certificates included"),
 "ClickFunnels": (4.5, "Funnels & paid traffic", "Funnel, checkout and email together|Proven templates|Upsells built in"),
 "Surfer SEO": (4.6, "Content teams chasing rankings", "Clear live content score|Practical term suggestions|AI search tracking on higher plans"),
 "1Password": (4.8, "Passwords for people & teams", "Polished apps everywhere|Breach monitoring included|Shared vaults done well"),
 "NordVPN": (4.6, "Privacy on public Wi-Fi", "Fast, reliable servers|10 devices at once|Clear renewal pricing to check"),
 "Dropbox": (4.6, "File sync & big transfers", "Sync that just works|50 GB transfers on Plus|Works on Linux too"),
 "Intercom": (4.6, "Support with AI deflection", "Best-in-class live chat|Fin resolves routine questions|Clean shared inbox"),
 "SurveyMonkey": (4.5, "Customer & employee surveys", "Templates for every survey type|Solid analysis tools|Recognized, trusted brand"),
 "DocuSign": (4.6, "Contracts & signatures", "Signers trust the name|Clear audit trail|Reminders reduce chasing"),
 "PandaDoc": (4.6, "Proposals that close", "Pricing tables in the document|Signature in the same flow|Free plan to test"),
 "Xero": (4.6, "Small business accounting", "Unlimited users included|Clean bank reconciliation|Accountants know it well"),
 "Gusto": (4.7, "US payroll without headaches", "Tax filing handled for you|Benefits in the same account|Employees manage their own details"),
 "Deel": (4.6, "Hiring across borders", "No local entity needed for EOR|Contractors paid in local currency|Compliance handled by Deel"),

 "MailerLite": (4.6, "Newsletters on a budget", "Simple editor|Automations on free plan|Fair subscriber pricing"),
 "GetResponse": (4.5, "Email plus funnels", "Unlimited paid sends|Funnels and webinars higher up|Free plan to start"),
 "Synthesia": (4.6, "Training and explainer video", "No camera needed|Many languages|Free plan to test"),
 "HeyGen": (4.6, "Avatar and translated video", "Strong lip-sync translation|Voice cloning on Creator|Free videos each month"),
 "Netlify": (4.6, "Static sites and Jamstack", "Fast Git deploys|Preview every change|Free plan for small sites"),
 "Basecamp": (4.5, "Calm team projects", "Flat pricing|Clients included|No feature bloat"),
 "Close": (4.6, "Phone-first sales teams", "Calling built in|Fast lead workflows|Cheap Solo plan"),
 "Hootsuite": (4.4, "Social teams at scale", "Many networks in one place|Unified inbox|Deep reporting"),
 "Moz Pro": (4.5, "SEO for one website", "Trusted Domain Authority|Clear keyword data|Cheaper than big suites"),
 "WordPress.com": (4.5, "Blogs and simple sites", "Hosting handled|Free to start|Plugins on paid plans"),
 "Writesonic": (4.4, "AI search visibility", "Tracks AI answers|Articles included|Audits in same tool"),
 "QuillBot": (4.6, "Rewriting and polishing text", "Generous free plan|Cheap annual Premium|Works in browser"),
 "beehiiv": (4.7, "Newsletter growth & paid subscriptions", "Free to 2,500 subscribers|0% cut on paid subscriptions|Built-in growth network"),
 "Fireflies.ai": (4.6, "Team meeting archive & CRM sync", "Cheap $10 Pro seat|100+ languages|Searchable call archive"),
 "ProWritingAid": (4.6, "Authors & long documents", "25+ deep editing reports|Cheaper yearly plan than Grammarly|Lifetime licence option"),
 'Apollo.io': (4.6, 'Outbound sales teams', 'Data and outreach in one tool|Generous credit allowance|Free plan to start'),
 'Copy.ai': (4.5, 'Marketing & sales teams', 'Several AI models in one plan|5 seats for one price|Brand voice memory'),
 'InVideo': (4.6, 'YouTube & social creators', 'Fast prompt-to-video workflow|Editor included, not just generation|Low starting price'),
 'Hunter.io': (4.6, 'Founders & outbound teams', 'Unlimited users on every plan|Finder, verifier and sequences together|Free plan to test'),
 'lemlist': (4.6, 'Agencies & SDR teams', 'Unlimited users on Email plan|Strong personalisation|Warm-up built in'),
 'Pictory': (4.5, 'Bloggers & faceless channels', 'Great for article-to-video|Captions done for you|No filming needed'),
 'Postman': (4.8, 'API developers & teams', 'Industry-standard API tool|Strong free plan|Tests, mocks and monitors together'),
 'Sentry': (4.7, 'Live apps & SaaS teams', 'Fast, clear error grouping|Free plan for solo developers|Works across languages'),
 'SE Ranking': (4.6, 'Small teams tracking many keywords', '2,000 tracked keywords on Core|Audits and backlinks included|14-day trial to test'),
 'Microsoft Teams': (4.6, 'Microsoft 365 teams', 'Low $4 Essentials seat|Chat and meetings together|Free plan to start'),
 'Zoho Cliq': (4.5, 'Tight budgets and Zoho users', 'Cheapest paid seat|Flat price up to 25 users|Free plan included'),
 'SpyFu': (4.5, 'Competitor keyword research', 'Years of ad history|Cheap Basic plan|Clear rival keyword lists'),
 "Thinkific": (4.5, "Courses and communities", "Unlimited courses|Community included|30-day trial"),
 "Gumroad": (4.6, "First digital product", "No monthly fee|Live in minutes|Tax handled for you"),
 'Instantly': (4.6, 'Cold email outreach at volume', 'Unlimited mailboxes on the entry plan|Built-in warm-up|Scales sending without new inboxes'),
 'SocialBee': (4.5, 'Small brands recycling content', 'Category-based recycling|5 profiles at a fair price|AI caption help included'),
 'Smartlead': (4.6, 'Agencies & lead-gen teams', 'Unlimited mailboxes & warm-up|Master inbox for replies|Built for high sending volume'),
 'Sendible': (4.5, 'Agencies managing client brands', 'Unlimited users on every plan|Priced by workspace, not seats|Approvals & reports on higher plans'),
 'Kagi': (4.7, 'Ad-free, private search', 'No ads and no tracking|Pro is unlimited at $10/month|Search lenses & AI answers'),
 'scite': (4.6, 'Researchers checking citations', 'Supporting vs contrasting citations|Context before you cite|Built for academic work'),
 'Winston AI': (4.5, 'Teachers, editors & publishers', 'Text and image detection together|100,000 credits on Essential|PDF reports for records'),
 'Less Annoying CRM': (4.7, 'Small teams wanting simple CRM', 'One plan, everything included|No contracts or upsells|Easy to learn in a day'),
 'Copper': (4.5, 'Google Workspace teams', 'Lives inside Gmail|Automatic contact enrichment|Clean pipeline views'),
 'LiveChat': (4.6, 'Websites selling with support chat', 'Fast, polished chat widget|Strong agent & reporting tools|Many integrations'),
 'Acuity Scheduling': (4.6, 'Appointments, classes & consultants', 'Intake forms & reminders|Payments at booking|Handles complex availability'),
 'Nutshell': (4.5, 'Small sales teams', 'Simple pipelines & reporting|Fair per-user price|Easy onboarding'),
 'Motion': (4.6, 'Busy professionals & teams', 'Auto-schedules around meetings|Tasks and calendar together|Reshuffles when plans change'),
 'Sunsama': (4.7, 'Calm, realistic daily planning', 'Guided morning planning|Pulls tasks from other tools|Prevents overloading the day'),
 'Superhuman': (4.6, 'Heavy email users', 'Very fast keyboard workflow|Split inbox & read statuses|AI writing built in'),
 'ExpressVPN': (4.7, 'Privacy on public Wi-Fi', 'Fast, reliable servers|10 devices on Basic|30-day money-back guarantee'),
 'Envato Elements': (4.7, 'Creators downloading assets weekly', 'Unlimited downloads, one price|Huge template & stock library|AI credits included'),
 'Sketch': (4.6, 'Mac-based product design teams', 'Focused interface-design editor|Shared libraries & symbols|Free viewers for stakeholders'),
 'Balsamiq': (4.6, 'Fast wireframes & feedback', 'Sketch style keeps focus on structure|Unlimited free reviewers|Quick to learn'),
 'Storyblocks': (4.6, 'Video creators downloading clips often', 'Unlimited footage downloads|4K and 8K included|Templates, photos & vectors too'),
 'Epidemic Sound': (4.7, 'YouTubers & podcasters', 'Unlimited music & SFX|Clear channel licensing|30-day trial to test'),
 'JetBrains All Products Pack': (4.8, 'Developers across many languages', '10 IDEs in one subscription|Perpetual fallback licence|Price drops after year one'),
 'PlanetScale': (4.6, 'MySQL teams needing scale', 'Branching for schema changes|Vitess horizontal scaling|Postgres from $5/month'),
 'Cloudways': (4.6, 'WordPress & app hosting without server work', 'Managed stack & security|Staging & free SSL|Hourly billing, no contract'),
 'DigitalOcean': (4.7, 'Developers hosting apps & sites', 'Droplets from $4/month|Generous transfer allowance|Simple, predictable pricing'),
}

# Free plan / free trial terms, checked December 2026 against vendor pricing pages and
# current pricing guides. Labelled honestly: a free plan never expires; a trial does.
# Midjourney and Hostinger have neither, so they are deliberately absent.
FREE = {
 "ChatGPT Plus": ("Free Plan","Free ChatGPT plan with everyday text chats and web search; uploads, images and voice are limited. Plus adds higher limits."),
 "Jasper AI": ("Free Trial","7-day free trial of the paid plan; no permanent free plan."),
 "Notion": ("Free Plan","Free for solo use with unlimited blocks, 5 MB file uploads and 7-day page history. Team workspaces hit a block limit."),
 "Todoist": ("Free Plan","Free Beginner plan with 5 personal projects and 3 filter views."),
 "Slack": ("Free Plan","Free plan keeps 90 days of message history and up to 10 apps."),
 "Semrush": ("Free Trial","Limited free reports, plus a 7-day trial of paid plans (card required)."),
 "HubSpot": ("Free Plan","Free CRM for up to 2 users and 1,000 contacts, with 2,000 marketing emails a month."),
 "Systeme.io": ("Free Plan","Free plan with 2,000 contacts, 3 sales funnels, 1 course (up to 500 students) and unlimited email sends; no card required. Paid Startup is $17/month, Webinar $47/month and Unlimited $97/month."),
 "Canva Pro": ("Free Plan","Free Canva plan with templates and 5 GB storage; Pro adds premium assets, Brand Kit and more AI."),
 "Adobe Express": ("Free Plan","Free plan with 345,000+ templates, 1M+ stock assets, 5 GB storage and limited AI; Premium is $9.99/month."),
 "VistaCreate": ("Free Plan","Free Starter plan for 1 seat with 100K+ templates, 1 Brand Kit and 10 GB storage; Pro is $10/month billed annually."),
 "Adobe Creative Cloud": ("Free Trial","7-day free trial; card required and billing starts unless you cancel."),
 "Figma": ("Free Plan","Free Starter plan with unlimited drafts and limited AI credits; team files are limited."),
 "Zoom Workplace": ("Free Plan","Free Basic plan: meetings up to 40 minutes with up to 100 participants."),
 "Shopify": ("Free Trial","3-day free trial with no card required, then a promotional $1/month offer on selected plans."),
 "GitHub Copilot": ("Free Plan","Copilot Free with 2,000 code completions a month and limited chat; no card required."),
 "Grammarly": ("Free Plan","Free spelling and grammar checks, tone feedback and 100 AI prompts a month."),
 "Monday.com": ("Free Plan","Free plan for up to 2 seats and 3 boards."),
 "Asana": ("Free Plan","Free Personal plan for up to 2 users with unlimited tasks and projects."),
 "ClickUp": ("Free Plan","Free Forever plan with unlimited members and tasks; storage is capped at 60 MB."),
 "Mailchimp": ("Free Plan","Free plan for 250 contacts and 500 email sends a month."),
 "Ahrefs": ("Free Plan","Ahrefs Free account for websites you verify you own; competitor research needs a paid plan."),
 "Buffer": ("Free Plan","Free plan for 3 social channels with 10 scheduled posts per channel."),
 "Wix": ("Free Plan","Free website on a Wix subdomain with Wix branding; a custom domain needs a paid plan."),
 "Squarespace": ("Free Trial","14-day free trial, no credit card required; no permanent free plan."),
 "Zendesk": ("Free Trial","14-day free trial, no card required."),
 "FreshBooks": ("Free Trial","30-day free trial, no card required."),
 "QuickBooks Online": ("Free Trial","30-day free trial. A very limited US free plan (1 user, 2 invoices a month) may also be available."),
 "Zapier": ("Free Plan","Free plan with 100 tasks a month on two-step Zaps."),
 "Airtable": ("Free Plan","Free plan with 1,000 records per base and up to 5 editors."),
 "Claude": ("Free Plan","Free plan with web search and up to 5 Projects; usage is capped in 5-hour and weekly windows."),
 "Perplexity": ("Free Plan","Free basic searches with citations, plus 3 Pro Searches a day."),
 "Trello": ("Free Plan","Free plan with up to 10 boards and 10 collaborators per Workspace."),
 "Calendly": ("Free Plan","Free plan with 1 event type and 1 calendar connection."),
 "Typeform": ("Free Plan","Free plan with unlimited forms but only 10 responses a month."),
 "Miro": ("Free Plan","Free plan with 3 editable boards and unlimited team members."),
 "Google Workspace": ("Free Trial","14-day free trial; card required and billing starts unless you cancel."),
 "Pipedrive": ("Free Trial","14-day free trial, no credit card required."),
 "Shortcut": ("Free Plan","Free plan for up to 10 users, 1 team and 1 workflow, with 5 GB storage."),
 "Linear": ("Free Plan","Free plan with unlimited members, 2 teams and 250 issues."),
 "Vercel": ("Free Plan","Free Hobby plan for personal, non-commercial projects; commercial use needs Pro."),
 "Make": ("Free Plan","Free plan with 1,000 credits a month."),
 "n8n": ("Free Plan","Free self-hosted Community Edition (you run the server); n8n Cloud has a 14-day trial."),
 "IFTTT": ("Free Plan","Free plan with 1,000 credits a month and unlimited Applets; checks run hourly."),
 "Pabbly Connect": ("Free Plan","Free plan with 100 tasks a month; triggers and internal steps do not count as tasks."),
 "Activepieces": ("Free Plan","Free plan with 1,000 credits a month and no card required; a self-hosted edition is also available."),
 "Obsidian": ("Free Plan","The app is free for personal and commercial use; optional Sync is $4/user/month billed annually."),
 "Tally": ("Free Plan","Free plan with unlimited forms and submissions under fair use."),
 "Cal.com": ("Free Plan","Free for one user with unlimited event types, calendars and bookings."),
 "Brevo": ("Free Plan","Free plan sends up to 300 emails a day."),
 "ElevenLabs": ("Free Plan","Free plan with 10,000 credits a month (about 10 minutes of speech) and no commercial license. Starter at $6/month adds the commercial license."),
 "Leonardo AI": ("Free Plan","Free plan with 150 fast tokens a day that reset daily; free creations are public. Essential is $12/month."),
 "Runway": ("Free Plan","Free plan with 125 one-time credits that do not refill, watermarked exports and 5 GB storage. Standard is $12/month billed annually."),
 "Descript": ("Free Plan","Free plan with 60 media minutes a month, 100 one-time AI credits and watermarked 720p exports. Hobbyist is $16/person/month billed annually."),
 "Otter.ai": ("Free Plan","Free Basic plan with 300 transcription minutes a month and a 30-minute cap per conversation. Pro is $8.33/user/month billed annually."),
 "Loom": ("Free Plan","Free Starter plan with 25 videos per person, 5 minutes per recording and up to 720p. Business is $15/user/month billed annually ($18 monthly)."),
 "Kit": ("Free Plan","Free plan for up to 10,000 subscribers with unlimited broadcasts, but no automations or sequences and Kit branding stays. Creator starts at $39/month."),
 "ActiveCampaign": ("Free Trial","14-day free trial, no credit card required; there is no permanent free plan. Starter is $15/month billed yearly for 1,000 contacts."),
 "Webflow": ("Free Plan","Free Starter site on a webflow.io address with 2 static pages and 50 form submissions. Basic with a custom domain is $15/month billed yearly."),
 "Framer": ("Free Plan","Free plan on a Framer subdomain with a Made in Framer banner. Basic with a custom domain is $10/month billed yearly."),
 "Zoho CRM": ("Free Plan","Free edition for up to 3 users with 5,000 records and one pipeline; no mass email. Standard is $14/user/month billed annually."),
 "Freshdesk": ("Free Trial","14-day trial of the Enterprise plan, plus a 6-month Free Program for up to 2 agents — there is no permanent free plan. Growth is $19/agent/month billed annually."),
 "Microsoft 365": ("Free Trial","One-month free trial of the Business plans for up to 25 users; a card is required and it becomes paid unless you cancel. Business Basic is $7/user/month billed annually."),
 "Supabase": ("Free Plan","Free plan with 2 active projects, a 500 MB database per project and 50,000 monthly active users; projects pause after a week idle. Pro is $25/month."),
 "Salesforce": ("Free Plan","Free Suite for up to 2 users; Starter Suite is $25/user/month with a free trial."),
 "Kajabi": ("Free Trial","14-day free trial; no permanent free plan. Basic is $143/month billed yearly."),
 "Teachable": ("Free Trial","7-day free trial; no permanent free plan. Starter is $29/month billed yearly plus a 7.5% transaction fee."),
 "ClickFunnels": ("Free Trial","Free trial available; no permanent free plan. Launch is $81/month billed yearly."),
 "Surfer SEO": ("Free Trial","7-day trial of the Pro plan for new accounts; Discovery is $49/month billed yearly."),
 "1Password": ("Free Trial","14-day free trial; no permanent free plan. Individual is $3.99/month billed yearly."),
 "Dropbox": ("Free Plan","Free Basic plan with 2 GB storage on up to 3 devices. Plus with 2 TB is $9.99/month billed yearly."),
 "Intercom": ("Free Trial","14-day free trial; Essential is $29/seat/month billed annually, plus $0.99 per Fin AI outcome."),
 "SurveyMonkey": ("Free Plan","Free Basic plan with 10 questions per survey. Advantage is $39/month billed annually."),
 "DocuSign": ("Free Trial","30-day free trial; Personal is $10/month billed annually with 5 envelopes a month."),
 "PandaDoc": ("Free Plan","Free plan with 5 documents a month. Starter is $19/seat/month billed annually."),
 "Xero": ("Free Trial","30-day free trial; Early is $27/month with unlimited users."),

 "MailerLite": ("Free Plan","Free plan for up to 250 active subscribers and 2,500 emails a month, with automations. Comfort starts at $12/month for 500 subscribers."),
 "GetResponse": ("Free Plan","Free plan for up to 500 contacts and 2,500 newsletters a month. Starter is $19/month for 1,000 contacts."),
 "Synthesia": ("Free Plan","Free Basic plan with 10 minutes of video or dubbing a month and 500 credits; videos are watermarked. Starter is $19/month."),
 "HeyGen": ("Free Plan","Free plan with 3 watermarked videos a month, up to 1 minute each. Creator is $29/month."),
 "Netlify": ("Free Plan","Free plan with 300 credits a month as a hard limit. Personal is $9/month with 1,000 credits."),
 "Basecamp": ("Free Plan","Free plan for 1 project, up to 3 users and 1 GB storage, plus a 30-day trial of paid packages. Freelancer is $29/month."),
 "Close": ("Free Trial","14-day free trial, no credit card required; no permanent free plan. Solo is $9/month billed annually for one user."),
 "Hootsuite": ("Free Trial","14-day free trial; no permanent free plan. Essentials is $69/month billed annually for up to 5 social accounts."),
 "Moz Pro": ("Free Trial","Free Moz Community account with limited queries, plus a 7-day trial on the Medium plan (card required). Starter is $49/month for one website."),
 "WordPress.com": ("Free Plan","Free plan with 1 GB storage on a wordpress.com address, with ads. Personal is $4/month billed yearly."),
 "Writesonic": ("Free Trial","7-day free trial; no permanent free plan. Starter is $79/month billed annually."),
 "QuillBot": ("Free Plan","Free plan paraphrases up to 125 words in 2 modes. Premium is $8.33/month billed annually."),
 "Thinkific": ("Free Trial","30-day free trial; no permanent free plan. Start is $82/month billed yearly."),
 "Gumroad": ("Free Plan","Free to start with no monthly fee; Gumroad takes 10% + 50 cents per direct sale, plus card processing."),
 "beehiiv": ("Free Plan","Free plan for up to 2,500 subscribers with unlimited sends, a website and the recommendation network. Lite is $49/month billed yearly at 1,000 subscribers and adds paid subscriptions with a 0% platform cut."),
 "Fireflies.ai": ("Free Plan","Free plan with 400 minutes of stored meetings and limited AI summaries. Pro is $10/seat/month billed annually ($18 monthly) with 8,000 storage minutes per seat."),
 "ProWritingAid": ("Free Plan","Free plan checks grammar and spelling on 500 words at a time, with each editing report twice a day. Premium is $10/month billed yearly ($120/year) or $399 once for a lifetime licence."),
 'Apollo.io': ('Free Plan','Free plan includes limited credits each month. Basic is $49/user/month billed annually ($65 monthly) with 30,000 credits per user per year.'),
 'InVideo': ('Free Plan','Free plan includes limited weekly credits. Starter is $10/seat/month billed annually ($20 monthly) with 400 credits per seat per month.'),
 'Hunter.io': ('Free Plan','Free plan includes 50 credits a month. Starter is $34/month billed yearly ($49 monthly) with 2,000 credits a month.'),
 'Pictory': ('Free Trial','14-day free trial with 300 credits, up to about 10 minutes of video. Starter is $25/month billed annually ($29 monthly).'),
 'Postman': ('Free Plan','Free plan for one user with API client, collections and mock servers. Solo is $9/month billed annually; Team is $19/user/month billed annually.'),
 'Sentry': ('Free Plan','Developer plan is free for one user with 5,000 errors a month. Team is $26/month billed annually ($29 monthly).'),
 'SE Ranking': ('Free Trial','14-day free trial; Core is $129/month or $103.20/month billed yearly with 10 projects and 2,000 tracked keywords.'),
 'Microsoft Teams': ('Free Plan','Free plan with 60-minute group meetings. Essentials is $4/user/month billed yearly with meetings up to 300 people.'),
 'Zoho Cliq': ('Free Plan','Free plan with 10,000 searchable messages. Professional is $1.80/user/month billed yearly; Standard is $16.20/month flat for up to 25 users.'),
 'SpyFu': ('Free Plan','Limited free searches; Basic is $39/month or $29/month billed yearly.'),
}
def free_info(name):
    return FREE.get(name)

def stars(r):
    full = int(round(r))
    return "★"*full + "☆"*(5-full)

CATS = ["AI Tools","Productivity","Marketing & SEO","Design","Business & CRM","Developer Tools"]
CAT_DESC = {
 "AI Tools":"AI assistants for writing and research, plus image tools — check what each plan actually includes before paying.",
 "Productivity":"Notes, tasks, projects and team chat. The right pick depends on how your team already works.",
 "Marketing & SEO":"SEO, email and social tools, priced for small teams rather than agencies.",
 "Design":"Graphics, websites and whiteboards you can use without hiring a designer first.",
 "Business & CRM":"CRM, meetings, support, accounting and online selling — the back office, sorted.",
 "Developer Tools":"Coding assistants, hosting, automation and deployment tools for builders.",
}

def slugify(x):
    return re.sub(r"[^a-z0-9]+","-",x.lower()).strip("-")
CAT_SLUG={c:slugify(c) for c in CATS}
def product_slug(p): return slugify(p[0])
CAT_INTRO={
 "AI Tools":"Some AI tools write, some research, some make images — and the paid plans differ more than the ads suggest. Compare starting prices and features here, then buy on the seller's own site.",
 "Productivity":"A five-person team and a fifty-person team need different things. These workspaces, task apps and chat tools are compared on per-user price and the features small teams actually use.",
 "Marketing & SEO":"SEO suites can cost more than rent; email tools charge by contacts. Check the starting price, what triggers the next tier, and whether you need the big suite yet.",
 "Design":"Need social posts by Friday, or a full product design workflow? These tools cover both ends — compare templates, collaboration and price.",
 "Business & CRM":"CRM, meetings, support, accounting and selling online. Most small businesses need two or three of these, not all of them — start with the gap that costs you time.",
 "Developer Tools":"Coding assistants, hosting, automation and deployment. Compare free tiers and per-seat pricing before your stack gets expensive.",
}
CAT_HOW={
 "AI Tools":"Start with the job: drafting, research, coding or images. Then check usage limits on the cheap plan — that is where most people get pushed to upgrade.",
 "Productivity":"Count your seats first; per-user pricing is the whole bill. Then ask whether you need docs, tasks and chat in one app or prefer separate tools.",
 "Marketing & SEO":"Match the tool to your list size and traffic today, not next year. Email and SEO pricing jumps at contact and keyword limits, so check those thresholds.",
 "Design":"If you mostly resize social posts, templates matter most. If a team designs product screens together, collaboration and prototyping matter more.",
 "Business & CRM":"Write down the process that breaks most often — follow-ups, invoicing, support replies — and buy for that first. Suites look cheap until every hub is a paid add-on.",
 "Developer Tools":"Check the free tier against a real project, then look at what happens at team size: seats, executions and bandwidth are where costs creep up.",
}
def price_schema(p):
    price=p[2]
    if price.lower()=="free": return ("0","USD")
    m=re.search(r"([0-9]+(?:\.[0-9]+)?)",price)
    return (m.group(1) if m else "0", "EUR" if "€" in price else "USD")
def breadcrumb(items):
    return {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":"https://saaschoice.shop"+u} for i,(n,u) in enumerate(items)]}
def itemlist(name, items):
    return {"@context":"https://schema.org","@type":"ItemList","name":name,"numberOfItems":len(items),"itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"url":"https://saaschoice.shop"+u} for i,(n,u) in enumerate(items)]}


CSS = open(os.path.join(OUT,"_style.css")).read() if os.path.exists(os.path.join(OUT,"_style.css")) else ""

def card(p, show_terms=True, compact=False):
    name,cat,price,note,url,dom,mono,color,tag,desc,feats,img = p
    fl = "".join(f"<li>{f}</li>" for f in feats.split("|"))
    rating,bestfor,pros = EDITOR[name]
    pl = "".join(f"<li>{x}</li>" for x in pros.split("|"))
    fi = free_info(name)
    free_badge = f'<span class="free-badge">{fi[0]}</span>' if fi else ""
    free_terms = f'<p class="free-terms">{fi[1]}</p>' if fi and show_terms else ""
    try_label = "Try Now Free →" if fi and fi[0]=="Free Plan" else "Start Free Trial →"
    primary = (f'<a class="btn buy try" href="{url}" target="_blank" rel="sponsored nofollow noopener" data-track="try-now" data-product="{name}">{try_label}</a>' if fi else f'<a class="btn buy" href="{url}" target="_blank" rel="sponsored nofollow noopener" data-track="buy-now" data-product="{name}">Buy Now →</a>')
    wa_card = f'<a class="btn buy" style="background:#25d366;box-shadow:0 4px 14px rgba(37,211,102,.35)" href="https://wa.me/923266419642?text=Hi%2C%20I%20want%20to%20buy%20{name.replace("&","%26").replace(" ","%20")}%20from%20SaaSChoice.shop" target="_blank" rel="noopener" data-track="whatsapp-click" data-product="{name}">Chat on WhatsApp →</a>'
    return f'''<article class="card" data-cat="{cat}">
      <div class="product-img"><img src="{img}" alt="{name} logo" width="112" height="112" loading="lazy" decoding="async">{free_badge}</div>
      <h3><a href="/product/{product_slug(p)}">{name}</a></h3><p class="cat">{cat}</p>
      <div class="rating"><span class="stars">{stars(rating)}</span><strong>{rating}/5</strong><span>Editor's rating</span></div>
      {"" if compact else f'<p class="bestfor">Best for: <b>{bestfor}</b></p>'}
      {f'<p class="desc">{desc}</p>' if show_terms or not compact else ""}
      {f'<div class="pros"><strong>Pros</strong><ul>{pl}</ul></div>' if show_terms and not compact else ""}
      {"" if compact else f'<p class="feats-title">Key features</p><ul class="feats">{fl}</ul>'}
      <div class="price"><strong>From {price}</strong><span>{note}</span></div>
      {free_terms}
      {primary}
      {wa_card}
      <div class=ca><button data-f={product_slug(p)}>♡</button><button data-c={product_slug(p)}>⇄</button></div>
      <a class="btn ghost" href="/product/{product_slug(p)}">View Details</a>
      {"" if fi else f'<a class="btn ghost" href="{url}" target="_blank" rel="sponsored nofollow noopener" data-track="official-site" data-product="{name}">Visit Official Site</a>'}
    </article>'''

def nav(active=""):
    links = [("Home","/"),("Free Tools","/free-tools"),("Compare","/compare"),("Tool Finder","/tool-finder"),("Blog","/blog"),("Saved ♥","/saved"),("About Us","/about"),("Contact Us","/contact")]
    items = "".join(f'<a href="{h}" class="{"on" if h==active or (h=="/blog" and active.startswith("blog")) else ""}">{t}{'<span id="fav-count" style="display:none"></span>' if h=="/saved" else ""}</a>' for t,h in links)
    return f'''<header><div class="topbar">{len(PRODUCTS)} SaaS &amp; AI tools, compared side by side • Updated December 2026</div><div class="wrap nav"><a class="brand" href="/"><img class="brand-logo" src="/images/logo-horizontal.svg" alt="SaaSChoice.shop logo" width="198" height="48" decoding="async"></a>
    <nav>{items}</nav><a class="btn small" href="/#products">Shop SaaS →</a>
    <button class="menu" onclick="document.querySelector('nav').classList.toggle('open')" aria-label="Menu">☰</button></div></header>'''

def footer():
    return '''<footer><div class="wrap foot">
    <div><a class="brand" href="/"><img class="brand-logo" src="/images/logo-horizontal.svg" alt="SaaSChoice.shop logo" width="198" height="48" loading="lazy" decoding="async"></a>
    <p>We compare SaaS and AI tools on price and features, then link you straight to the seller.</p></div>
    <div><h4>Shop</h4><a href="/category/ai-tools">AI Tools</a><a href="/category/productivity">Productivity</a><a href="/category/marketing-seo">Marketing &amp; SEO</a><a href="/category/design">Design</a><a href="/category/business-crm">Business &amp; CRM</a><a href="/category/developer-tools">Developer Tools</a><a href="/free-tools">Free Tools &amp; Trials</a><a href="/compare">Compare Tools</a><a href="/tool-finder">Tool Finder Quiz</a><a href="/saved">Saved Tools ♥</a><a href="/#featured">Featured</a><a href="/#popular">Popular</a><a href="/#products">All Products</a></div>
    <div><h4>Company</h4><a href="/blog">Blog</a><a href="/about">About Us</a><a href="/contact">Contact Us</a><a href="/affiliate-disclosure">Affiliate Disclosure</a><a href="/author">Our Editors</a><h4>Follow SaaSChoice</h4><a href="https://www.facebook.com/profile.php?id=61597139684280" target="_blank" rel="noopener">Facebook</a><a href="https://www.instagram.com/saas.choice/" target="_blank" rel="noopener">Instagram</a><a href="https://www.youtube.com/@SaaSChoiceShop" target="_blank" rel="noopener">YouTube</a><a href="https://www.pinterest.com/SaaSChoiceShop/" target="_blank" rel="noopener">Pinterest</a><a href="https://www.threads.com/@saaschoice.shop" target="_blank" rel="noopener">Threads</a><a href="https://www.quora.com/profile/SaaS-Choice" target="_blank" rel="noopener">Quora</a><a href="https://www.linkedin.com/in/saaschoice-online-558845455/" target="_blank" rel="noopener">LinkedIn</a></div>
    <div><h4>Legal</h4><a href="/privacy">Privacy Policy</a><a href="/cookie-policy">Cookie Policy</a><a href="/terms">Terms &amp; Conditions</a><a href="/sitemap.xml">Sitemap</a></div>
    </div><div class="copy">© 2026 SaaSChoice.shop — All rights reserved. Prices are starting prices shown by the official sellers and may change. As an affiliate partner, we may earn a commission from qualifying purchases made through links on this site, at no extra cost to you.</div></footer>'''

def page(title, desc, body, active="", schema=None, product_slug_attr="", robots="index,follow,max-image-preview:large"):
    body_attr=f' data-product="{product_slug_attr}"' if product_slug_attr else ""
    canonical = "/" if active in ("", "index.html") else "/" + active[:-5]
    schema_html = ""
    if schema:
        objs = schema if isinstance(schema, list) else [schema]
        schema_html = "".join('<script type="application/ld+json">' + json.dumps(o, ensure_ascii=False, separators=(',', ':')) + '</script>' for o in objs)
    html = f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
{GA_SNIPPET}
<title>{title} | SaaSChoice.shop</title><meta name="description" content="{desc}">
<link rel="canonical" href="https://saaschoice.shop{canonical}">
<meta property="og:title" content="{title} | SaaSChoice.shop"><meta property="og:description" content="{desc}"><meta property="og:type" content="website"><meta property="og:site_name" content="SaaSChoice.shop"><meta property="og:url" content="https://saaschoice.shop{canonical}"><meta property="og:image" content="https://saaschoice.shop/images/og-share.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="SaaSChoice.shop — Best SaaS &amp; AI Tools to Buy, Start Free">
<meta name="robots" content="{robots}">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{title} | SaaSChoice.shop"><meta name="twitter:description" content="{desc}"><meta name="twitter:image" content="https://saaschoice.shop/images/og-share.png"><meta name="twitter:image:alt" content="SaaSChoice.shop — Best SaaS &amp; AI Tools to Buy, Start Free">
<link rel="icon" href="/favicon-market-bag.svg?v=20261215e" type="image/svg+xml">
<link rel="apple-touch-icon" href="/favicon-market-bag.svg?v=20261215e">
<link rel="manifest" href="/site.webmanifest">
<meta name="theme-color" content="#ffffff"><style>:root{{--navy:#0a1f33;--emerald:#059669;--ink:#10233a;--mut:#51627a;--line:#e2e8f0}}*{{box-sizing:border-box}}body{{margin:0;font-family:system-ui,-apple-system,'Segoe UI',Roboto,Arial,sans-serif;color:var(--ink);background:#fff;line-height:1.65}}.wrap{{max-width:1200px;margin:0 auto;padding:0 24px}}.topbar{{background:var(--emerald);color:#fff;font-size:13px;font-weight:600;text-align:center;padding:8px 16px}}header{{background:#fff;position:sticky;top:0;z-index:50;box-shadow:0 1px 0 var(--line)}}.nav{{display:flex;align-items:center;gap:28px;height:68px}}.brand img.brand-logo{{width:198px;height:48px;object-fit:contain;display:block}}nav{{display:flex;gap:26px;margin-left:auto}}nav a{{color:var(--mut);font-weight:600;font-size:15px;text-decoration:none}}.hero{{padding:56px 0 44px}}.hero h1{{font-family:Georgia,serif;font-size:44px;line-height:1.12;margin:14px 0;color:var(--navy)}}.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:22px}}.card{{border:1px solid var(--line);border-radius:16px;padding:0 0 20px;background:#fff;content-visibility:auto;contain-intrinsic-size:auto 420px}}.btn{{display:inline-block;background:var(--emerald);color:#fff;padding:12px 20px;border-radius:10px;font-weight:700;text-decoration:none}}@media(max-width:768px){{.wrap{{padding:0 16px}}.hero{{padding:36px 0 32px}}.hero h1{{font-size:29px}}nav{{display:none}}.brand img.brand-logo{{width:168px;height:41px}}.grid{{grid-template-columns:1fr}}}}</style><link rel="preload" href="/style.min.css?v=20261220a" as="style" onload="this.onload=null;this.rel='stylesheet'"><noscript><link rel="stylesheet" href="/style.min.css?v=20261220a"></noscript>
<script type="application/ld+json">{{"@context":"https://schema.org","@graph":[{{"@type":"Organization","@id":"https://saaschoice.shop/#org","name":"SaaSChoice.shop","url":"https://saaschoice.shop/","logo":"https://saaschoice.shop/images/logo.svg","sameAs":["https://www.facebook.com/profile.php?id=61597139684280","https://www.instagram.com/saas.choice/","https://www.youtube.com/@SaaSChoiceShop","https://www.pinterest.com/SaaSChoiceShop/","https://www.threads.com/@saaschoice.shop","https://www.quora.com/profile/SaaS-Choice","https://www.linkedin.com/in/saaschoice-online-558845455/"]}},{{"@type":"WebSite","@id":"https://saaschoice.shop/#website","url":"https://saaschoice.shop/","name":"SaaSChoice.shop","publisher":{{"@id":"https://saaschoice.shop/#org"}}}}]}}</script>
{schema_html}</head><body{body_attr}><div id="read-wrap"><div id="read-bar"></div></div>{nav(active)}{body}{footer()}
<div id="cmp-tray" role="status"><span id="cmp-tray-n">0 selected</span><a href="/compare">Compare now →</a><button onclick="localStorage.removeItem('sc_cmp');location.reload()" aria-label="Clear comparison">✕</button></div>
<button id="to-top" aria-label="Back to top">↑</button><div id="toast" role="status" aria-live="polite"></div>
<script src="/app.min.js?v=20261221a" defer></script></body></html>'''
    html=re.sub(r'<img class="post-inline-img"([^>]*?)>',r'<img class="post-inline-img" width="88" height="88" decoding="async"\1>',html)
    html=re.sub(r'(<img[^>]*loading="lazy")(?![^>]*decoding)',r'\1 decoding="async"',html)
    return re.sub(r'>\s+<','><',html).strip()

# --- homepage ---
featured = [PRODUCTS[0],PRODUCTS[3],PRODUCTS[6],PRODUCTS[9]]
popular = [PRODUCTS[1],PRODUCTS[4],PRODUCTS[7],PRODUCTS[10],PRODUCTS[13],PRODUCTS[14]]
_by_name = {p[0]: p for p in PRODUCTS}
try_now = [_by_name[n] for n in ["HubSpot","ClickUp","Canva Pro","ChatGPT Plus","Systeme.io","Obsidian"]]  # Systeme.io = first active affiliate link
def try_card(p):
    name,cat,price,note,url,dom,mono,color,tag,desc,feats,img=p
    fi=free_info(name); rating,bestfor,pros=EDITOR[name]
    return f'<article class="card"><div class="product-img"><img src="{img}" alt="{name} logo" width="112" height="112" loading="lazy" decoding="async"><span class="free-badge">{fi[0]}</span></div><h3><a href="/product/{product_slug(p)}">{name}</a></h3><p class="cat">{cat}</p><div class="rating"><span class="stars">{stars(rating)}</span><strong>{rating}/5</strong><span>Editor\'s rating</span></div><p class="desc">{desc}</p><p class="free-terms"><strong>{fi[0]}:</strong> {fi[1]}</p><a class="btn buy try" href="{url}" target="_blank" rel="sponsored nofollow noopener" data-track="try-now" data-product="{name}">Try Now Free \u2192</a><a class="btn buy" style="background:#25d366;box-shadow:0 4px 14px rgba(37,211,102,.35)" href="https://wa.me/923266419642?text=Hi%2C%20I%20want%20to%20buy%20{name.replace(' ','%20')}%20from%20SaaSChoice.shop" target="_blank" rel="noopener" data-track="whatsapp-click" data-product="{name}">Chat on WhatsApp →</a><div class=ca><button data-f={product_slug(p)}>♡</button><button data-c={product_slug(p)}>⇄</button></div><a class="btn ghost" href="/product/{product_slug(p)}">View Details</a></article>'
chips = "".join(f'<button class="chip{" on" if c=="All" else ""}" data-c="{c}" onclick="filterCat(\'{c}\')">{c}</button>' for c in ["All"]+CATS)
CAT_IMG = {"AI Tools":"/images/openai.svg","Productivity":"/images/notion.svg","Marketing & SEO":"/images/semrush.svg","Design":"/images/canva.svg","Business & CRM":"/images/hubspot.svg","Developer Tools":"/images/github.svg"}
CAT_GUIDE = {"AI Tools": ("/blog/best-ai-tools-small-business-2026", "best AI tools for small business"), "Productivity": ("/blog/best-project-management-tools-compared", "best project management tools"), "Marketing & SEO": ("/blog/best-seo-tools-beginners", "best SEO tools for beginners"), "Design": ("/blog/best-design-tools-non-designers", "best design tools for non-designers"), "Business & CRM": ("/blog/best-crm-software-small-business", "best CRM software for small business"), "Developer Tools": ("/blog/zapier-alternatives", "best Zapier alternatives")}
cat_cards = "".join(f'''<div class="cat-card"><a href="/category/{CAT_SLUG[c]}"><img class="cat-img" src="{CAT_IMG[c]}" alt="{c} category image" width="52" height="52" loading="lazy" decoding="async"><h3>{c}</h3></a><p>{CAT_DESC[c]}</p><p class="cat-guide">Guide: <a href="{CAT_GUIDE[c][0]}"><strong>{CAT_GUIDE[c][1]}</strong></a></p><a href="/category/{CAT_SLUG[c]}"><span>{sum(1 for p in PRODUCTS if p[1]==c)} products →</span></a></div>''' for c in CATS)
home = f'''<section class="hero"><div class="wrap hero-in"><div><span class="pill">✦ SaaS and AI tools, compared without the sales pitch</span>
<h1>Find the best <u>software</u> for your business.</h1><p>Pricing pages are confusing on purpose. We line up {len(PRODUCTS)} tools with their starting prices, what they're good at, and where they fall short — then send you to the official seller to buy.</p>
<div class="search-wrap"><div class="search-box"><input id="search" type="search" placeholder="Search software — try \'Notion\', \'AI writing\' or \'SEO\'…" aria-label="Search software" autocomplete="off"><button onclick="doSearch()">Search</button></div><div id="suggest" role="listbox" aria-label="Search suggestions"></div></div>
<div class="popular-searches">Popular: <button onclick="quickSearch('AI')">AI Tools</button><button onclick="quickSearch('Notion')">Notion</button><button onclick="quickSearch('Canva')">Canva</button><button onclick="quickSearch('SEO')">SEO</button><button onclick="quickSearch('CRM')">CRM</button></div>
<div class="hero-cta"><a class="btn big" href="#products">Browse All Products →</a><a class="btn big light" href="#categories">Explore Categories</a></div>
<div class="stats"><div><strong data-count="{len(PRODUCTS)}">{len(PRODUCTS)}</strong><span>curated products</span></div><div><strong data-count="{len(FREE)}">{len(FREE)}</strong><span>free plans &amp; trials</span></div><div><strong data-count="100" data-suffix="%">100%</strong><span>official sellers</span></div></div></div>
<div class="hero-card" style="border-top-color:#f48120"><img class="hero-pic" src="/images/cloudflare.svg?v=20261220b" alt="Cloudflare logo" width="220" height="36" style="width:220px;max-width:100%;height:auto;mix-blend-mode:multiply" fetchpriority="high" decoding="async"><h3>⭐ Editor's Pick</h3><p class="hp-name">Cloudflare</p><p>CDN, DNS &amp; website security — Free plan available. Pro $20/month billed yearly. Business $200/month billed annually, $250/month billed monthly.</p><a class="btn buy" href="https://www.cloudflare.com/plans/" target="_blank" rel="sponsored nofollow noopener" data-track="buy-now" data-product="Cloudflare" data-category="Developer Tools" data-price="Free / Pro $20/month">Shop Now →</a><a class="btn buy" style="background:#25d366;box-shadow:0 4px 14px rgba(37,211,102,.35)" href="https://wa.me/923266419642?text=Hi%2C%20I%20want%20to%20buy%20Cloudflare%20from%20SaaSChoice.shop" target="_blank" rel="noopener" data-track="whatsapp-click" data-product="Cloudflare">Chat on WhatsApp →</a><p class="hp-note">Questions? Message us on WhatsApp — or start free on Cloudflare today.</p></div></div></section>
<div class="marquee" aria-label="Popular tools"><div class="marquee-track"><span>✦ <b>ChatGPT</b> &nbsp; ✦ Notion &nbsp; ✦ <b>Canva</b> &nbsp; ✦ HubSpot &nbsp; ✦ <b>ClickUp</b> &nbsp; ✦ Semrush &nbsp; ✦ <b>Zapier</b> &nbsp; ✦ Shopify &nbsp; ✦ <b>Grammarly</b> &nbsp; ✦ Monday.com</span><span aria-hidden="true">✦ <b>ChatGPT</b> &nbsp; ✦ Notion &nbsp; ✦ <b>Canva</b> &nbsp; ✦ HubSpot &nbsp; ✦ <b>ClickUp</b> &nbsp; ✦ Semrush &nbsp; ✦ <b>Zapier</b> &nbsp; ✦ Shopify &nbsp; ✦ <b>Grammarly</b> &nbsp; ✦ Monday.com</span></div></div>
<section class="hero-trust"><div class="wrap">✓ Prices checked December 2026 &nbsp;•&nbsp; Ratings are our editors' opinion, labeled as such &nbsp;•&nbsp; <a href="/affiliate-disclosure"><strong>How we earn commission</strong></a></div></section>
<section class="wrap"><div class="engage"><h2>Not sure which tool fits?</h2><p class="sub">Answer three quick questions and get a shortlist matched to your category, budget and team size — or put any two or three tools side by side on price, rating and free options.</p><div class="hero-cta"><a class="btn big" href="/tool-finder">Take the 30-second Tool Finder →</a><a class="btn big light" href="/compare">Compare Tools ⇄</a><a class="btn big light" href="/saved">My Saved Tools ♥</a></div></div></section>
<section class="wrap" id="recent" style="display:none"><h2>Recently viewed</h2><p class="sub">Pick up where you left off.</p><div class="grid" id="recent-grid"></div></section>
<section class="wrap" id="products"><h2>All products</h2><p class="sub">Filter by category, or open a product page for alternatives and FAQs. Prices can change, so confirm on the seller's site.</p><div class="chips">{chips}</div><p class="sub" id="result-count" aria-live="polite"></p><div class="grid limit-mobile" id="products-grid">{''.join(card(p,False,True) for p in sorted(PRODUCTS, key=lambda p: 0 if not free_info(p[0]) else 1))}</div><button class="btn show-all-btn" type="button" onclick="this.previousElementSibling.classList.add('show-all');this.remove()">Show all tools ↓</button><p class="no-results" id="no-results">No products match your search — try a different keyword or category.</p></section>
<section class="wrap" id="categories"><h2>Shop by category</h2><p class="sub">Pick a category to see full comparisons, or filter the list below.</p><div class="cats">{cat_cards}</div></section>
<section class="wrap" id="free-tools"><h2>🆓 Try now — free plans &amp; trials</h2><p class="sub">Start without paying. We label each one honestly: a free plan does not expire, a trial does — and we show the limit that matters before you click.</p><div class="grid">{''.join(try_card(p) for p in try_now)}</div><p style="text-align:center;margin-top:22px"><a class="btn big" href="/free-tools">See All {len(FREE)} Free Tools &amp; Trials →</a></p></section>
<section class="wrap" id="featured"><h2>✦ Featured products</h2><p class="sub">Four tools we'd shortlist first for most small teams.</p><div class="grid">{''.join(card(p,False,True) for p in featured)}</div></section>
<section class="wrap" id="popular"><h2>🔥 Popular right now</h2><p class="sub">Frequently compared by our readers.</p><div class="grid">{''.join(card(p,False,True) for p in popular)}</div></section>
<section class="wrap" id="new-guides"><h2>🆕 New guides this week</h2><p class="sub">Fresh comparisons with December 2026 prices — scheduling, forms, CRM for realtors and video editing.</p><div class="blog-grid">
<a class="post-card" href="/blog/otter-ai-alternatives"><img src="/images/otter-ai-alternatives.svg" alt="Best Otter.ai alternatives comparison" width="64" height="64" loading="lazy" decoding="async"><div><span class="post-cat">Productivity</span><h3><strong>Best Otter.ai Alternatives 2026: 7 Free &amp; Cheaper Picks</strong></h3><p>Fathom, Fireflies, Tactiq and Notta compared on free limits and real prices.</p><span class="post-meta">17 Dec 2026 • 9 min read</span></div></a>
<a class="post-card" href="/blog/best-newsletter-platform"><img src="/images/best-newsletter-platform.svg" alt="Best newsletter platform comparison" width="64" height="64" loading="lazy" decoding="async"><div><span class="post-cat">Marketing</span><h3><strong>Best Newsletter Platform 2026: 8 Free &amp; Paid Picks</strong></h3><p>beehiiv, Kit, MailerLite and Brevo compared on free limits and real prices.</p><span class="post-meta">17 Dec 2026 • 10 min read</span></div></a>
<a class="post-card" href="/blog/calendly-alternatives"><img src="/images/calendly-alternatives.svg" alt="Calendly alternatives comparison" width="64" height="64" loading="lazy" decoding="async"><div><span class="post-cat">Productivity</span><h3><strong>Best Calendly Alternatives 2026: Free &amp; Cheaper</strong></h3><p>Free scheduling tools compared before you pay per seat.</p><span class="post-meta">16 Dec 2026 • 7 min read</span></div></a>
<a class="post-card" href="/blog/prowritingaid-vs-grammarly"><img src="/images/prowritingaid.svg" alt="Best writing assistant tools to buy" width="64" height="64" loading="lazy" decoding="async"><div><span class="post-cat">AI Tools</span><h3><strong>Best Writing Assistant Tools to Buy in 2026</strong></h3><p>ProWritingAid, Grammarly and QuillBot picks with free plans inside.</p><span class="post-meta">17 Dec 2026 • 8 min read</span></div></a>
<a class="post-card" href="/blog/best-crm-for-realtors"><img src="/images/best-crm-for-realtors.svg" alt="Best CRM for realtors comparison" width="64" height="64" loading="lazy" decoding="async"><div><span class="post-cat">CRM</span><h3><strong>Best CRM for Realtors 2026: Prices &amp; Free Plans</strong></h3><p>Wise Agent, Follow Up Boss, HubSpot and Zoho compared.</p><span class="post-meta">16 Dec 2026 • 7 min read</span></div></a>
<a class="post-card" href="/blog/descript-alternatives"><img src="/images/descript-alternatives.svg" alt="Descript alternatives comparison" width="64" height="64" loading="lazy" decoding="async"><div><span class="post-cat">AI Tools</span><h3><strong>Best Descript Alternatives 2026: Prices &amp; Free Plans</strong></h3><p>Video and podcast editors compared on price and free plans.</p><span class="post-meta">16 Dec 2026 • 7 min read</span></div></a>
<a class="post-card" href="/blog/typeform-alternatives"><img src="/images/typeform-alternatives.svg" alt="Typeform alternatives comparison" width="64" height="64" loading="lazy" decoding="async"><div><span class="post-cat">Marketing</span><h3><strong>Best Typeform Alternatives 2026: Free &amp; Cheaper</strong></h3><p>Beautiful forms without the response limits — prices compared.</p><span class="post-meta">15 Dec 2026 • 7 min read</span></div></a>
<a class="post-card" href="/blog/best-seo-tools-beginners"><img src="/images/semrush.svg" alt="Best SEO tools for beginners comparison" width="64" height="64" loading="lazy" decoding="async"><div><span class="post-cat">Marketing &amp; SEO</span><h3><strong>Best SEO Tools for Beginners 2026</strong></h3><p>Start ranking without enterprise prices — free and cheap picks.</p><span class="post-meta">Updated Dec 2026 • 7 min read</span></div></a>
</div><p class="sub" style="margin-top:18px">More buying guides: <a href="/blog/asana-alternatives"><strong>best Asana alternatives</strong></a> • <a href="/blog/slack-alternatives"><strong>best Slack alternatives</strong></a> • <a href="/blog/zoom-alternatives"><strong>best Zoom alternatives</strong></a> • <a href="/blog/notion-alternatives"><strong>best Notion alternatives</strong></a> • <a href="/blog/best-ai-tools-under-20"><strong>best AI tools under $20</strong></a> • <a href="/blog/chatgpt-vs-claude"><strong>ChatGPT vs Claude</strong></a></p></section>
<section class="wrap" id="latest-posts"><h2>📝 Popular guides from the blog</h2><p class="sub">Guides written for people buying software, not for other marketers.</p><div class="blog-grid">
<a class="post-card" href="/blog/slack-vs-teams"><img src="/images/slack.svg" alt="Microsoft Teams vs Slack comparison" width="64" height="64" loading="lazy" decoding="async"><div><span class="post-cat">Productivity</span><h3><strong>Microsoft Teams vs Slack: Which Is Better in 2026?</strong></h3><p>Teams Essentials $4 vs Slack Pro $7.25 per user/month — free plans, meetings and apps compared.</p><span class="post-meta">10 Dec 2026 • 8 min read</span></div></a>
<a class="post-card" href="/blog/trello-vs-asana"><img src="/images/trello.svg" alt="Trello vs Asana comparison" width="64" height="64" loading="lazy" decoding="async"><div><span class="post-cat">Productivity</span><h3><strong>Trello vs Asana (2026): Pricing, Free Plans &amp; Verdict</strong></h3><p>Trello Standard $5 vs Asana Starter $10.99 — boards, timelines and free-plan limits.</p><span class="post-meta">13 Dec 2026 • 7 min read</span></div></a>
<a class="post-card" href="/blog/clickup-vs-asana"><img src="/images/clickup-vs-asana.svg" alt="ClickUp vs Asana comparison" width="64" height="64" loading="lazy" decoding="async"><div><span class="post-cat">Productivity</span><h3><strong>ClickUp vs Asana: Which Fits Your Team in 2026?</strong></h3><p>Core $9 vs Starter $10.99 pricing, free-plan limits and automations compared.</p><span class="post-meta">14 Dec 2026 • 7 min read</span></div></a>
<a class="post-card" href="/blog/monday-vs-asana"><img src="/images/monday.svg" alt="Monday vs Asana comparison" width="64" height="64" loading="lazy" decoding="async"><div><span class="post-cat">Productivity</span><h3><strong>Monday vs Asana 2026: Price &amp; Features Compared</strong></h3><p>Monday from $9 vs Asana Starter $10.99 — seat rules, automations and timelines.</p><span class="post-meta">Updated Dec 2026 • 7 min read</span></div></a>
<a class="post-card" href="/blog/notion-vs-obsidian"><img src="/images/notion.svg" alt="Notion vs Obsidian comparison" width="64" height="64" loading="lazy" decoding="async"><div><span class="post-cat">Productivity</span><h3><strong>Notion vs Obsidian 2026: Free vs Paid Compared</strong></h3><p>Collaboration, offline notes, databases and privacy — pick the right notes app first time.</p><span class="post-meta">Updated Dec 2026 • 7 min read</span></div></a>
<a class="post-card" href="/blog/mailchimp-alternatives"><img src="/images/mailchimp.svg" alt="Mailchimp alternatives comparison" width="64" height="64" loading="lazy" decoding="async"><div><span class="post-cat">Marketing</span><h3><strong>Best Mailchimp Alternatives in 2026: Cheaper Picks</strong></h3><p>Brevo from $9, Kit free to 10,000 subscribers, Systeme.io from $17 — real prices compared.</p><span class="post-meta">15 Dec 2026 • 7 min read</span></div></a>
<a class="post-card" href="/blog/email-marketing-for-small-business"><img src="/images/brevo.svg" alt="Email marketing for small business comparison" width="64" height="64" loading="lazy" decoding="async"><div><span class="post-cat">Marketing</span><h3><strong>Email Marketing for Small Business (2026)</strong></h3><p>Brevo, Mailchimp, Kit and Systeme.io compared on real starting prices and free plans.</p><span class="post-meta">15 Dec 2026 • 7 min read</span></div></a>
<a class="post-card" href="/blog/quickbooks-alternatives"><img src="/images/quickbooks.svg" alt="QuickBooks alternatives comparison" width="64" height="64" loading="lazy" decoding="async"><div><span class="post-cat">Business</span><h3><strong>Best QuickBooks Alternatives for Small Business</strong></h3><p>Xero, FreshBooks and Wave compared on price — cheaper picks before you renew.</p><span class="post-meta">15 Dec 2026 • 7 min read</span></div></a>
<a class="post-card" href="/blog/hubspot-alternatives-small-business"><img src="/images/hubspot.svg" alt="HubSpot alternatives comparison" width="64" height="64" loading="lazy" decoding="async"><div><span class="post-cat">CRM</span><h3><strong>Best HubSpot Alternatives for Small Business</strong></h3><p>Cheaper CRM picks with free plans, compared on pricing and best-for.</p><span class="post-meta">Updated Dec 2026 • 7 min read</span></div></a>
</div><p style="text-align:center;margin-top:22px"><a class="btn big" href="/blog">Read All Blog Posts →</a></p></section>
<section class="wrap trust"><h2>Why shop with SaaSChoice?</h2><p class="sub">Not sure where to start? Read our <a href="/blog"><strong>SaaSChoice blog</strong></a> — practical guides like the <a href="/blog/best-ai-tools-small-business-2026"><strong>best AI tools for small business</strong></a> and the <a href="/blog/best-crm-software-small-business"><strong>best CRM software for small business</strong></a> — or learn more on our <a href="/about"><strong>About Us</strong></a> page.</p><div class="trust-grid"><div><h3>✓ Official sellers only</h3><p>Buy Now takes you to the real product website — never a fake checkout.</p></div><div><h3>✓ Prices, labeled</h3><p>Every price says 'from' because plans differ. We show the starting point, not a teaser discount.</p></div><div><h3>✓ No extra cost to you</h3><p>If we earn a commission, the seller pays it — your price stays the same.</p></div></div></section>'''
open(os.path.join(OUT,"index.html"),"w").write(page("Best SaaS & AI Tools 2026 — Prices Compared",f"Compare {len(PRODUCTS)} SaaS & AI tools in 2026 — {len(FREE)} with free plans or trials. Real starting prices, pros and best-for picks, then buy from official sellers.",home,"index.html",schema=[breadcrumb([("Home","/")])]))

def simple(title,desc,body,active,schema=None):
    return page(title,desc,f'<main class="wrap prose">{body}</main>',active,schema=schema)

about = '''<h1>About Us</h1><p><strong>SaaSChoice.shop</strong> is a curated marketplace for software. We started in 2026 with a simple frustration: finding the right SaaS tool meant opening twenty tabs, comparing confusing pricing pages, and wondering which reviews to trust.</p>
<p>So we built the comparison we kept wishing existed: starting prices up front, the features that matter, and a direct link to the seller. No pretend checkout, and no review scores we made up.</p>
<h2>How we make money</h2><p>When you click Buy Now and purchase from the official seller, we may earn a commission through an affiliate programme. That commission is paid by the seller and never increases the price you pay. Read our full <a href="/affiliate-disclosure"><strong>Affiliate Disclosure</strong></a>.</p>
<h2>How we choose products</h2><ul><li>We only list established products from reputable companies.</li><li>We show starting prices and label them clearly.</li><li>We never invent reviews, ratings or discounts.</li><li>We update prices and links regularly — always confirm the final price on the seller's site.</li></ul>
<p>New here? Start with our <a href="/blog"><strong>SaaSChoice blog</strong></a> — for example the <a href="/blog/best-ai-tools-small-business-2026"><strong>best AI tools for small business</strong></a> guide — browse <a href="/#products"><strong>all products</strong></a>, or <a href="/contact"><strong>contact us</strong></a> with a suggestion.</p>
<h2>Find SaaSChoice online</h2><p><a href="https://dev.to/saaschoice" target="_blank" rel="noopener"><strong>DEV</strong></a> · <a href="https://github.com/saaschoice" target="_blank" rel="noopener"><strong>GitHub</strong></a> · <a href="https://medium.com/@saaschoice" target="_blank" rel="noopener"><strong>Medium</strong></a> · <a href="https://hashnode.com/@saaschoice" target="_blank" rel="noopener"><strong>Hashnode</strong></a> · <a href="https://substack.com/@saaschoice" target="_blank" rel="noopener"><strong>Substack</strong></a> · <a href="https://www.producthunt.com/products/saaschoice-shop" target="_blank" rel="noopener"><strong>Product Hunt</strong></a> · <a href="https://alternativeto.net/user/saaschoice/" target="_blank" rel="noopener"><strong>AlternativeTo</strong></a> · <a href="https://about.me/saaschoice" target="_blank" rel="noopener"><strong>about.me</strong></a> · <a href="https://wellfound.com/u/saas-choice" target="_blank" rel="noopener"><strong>Wellfound</strong></a> · <a href="https://wakelet.com/@saaschoice" target="_blank" rel="noopener"><strong>Wakelet</strong></a> · <a href="https://flipboard.com/@saaschoice" target="_blank" rel="noopener"><strong>Flipboard</strong></a> · <a href="https://vimeo.com/saaschoice" target="_blank" rel="noopener"><strong>Vimeo</strong></a> · <a href="https://www.slideshare.net/gleathertex" target="_blank" rel="noopener"><strong>SlideShare</strong></a></p>
<h2>What we are not</h2><p>We do not sell software ourselves, process payments, or provide customer support for the products listed. After you click Buy Now, your purchase, account and support are handled by the official seller. Contact us any time with feedback or a product suggestion — we read every message.</p>'''
open(os.path.join(OUT,"about.html"),"w").write(simple("About Us","About SaaSChoice.shop — a curated marketplace for SaaS, AI tools and digital products.",about,"about.html",schema=[breadcrumb([("Home","/"),("About Us","/about")]),{"@context":"https://schema.org","@type":"AboutPage","url":"https://saaschoice.shop/about","mainEntity":{"@id":"https://saaschoice.shop/#org"}}]))

author = """<h1>Our Editors — How We Review Software</h1><p><strong>SaaSChoice.shop editors</strong> compare SaaS and AI tools for small teams. We are a small editorial team based in Pakistan, writing for readers in the USA, UK, Canada, Australia and worldwide.</p>
<h2>How we work</h2><ul><li>Starting prices and free-plan limits are checked against official vendor pricing pages, with the check month shown in our guides.</li><li>Editor ratings are our editors' judgment, labelled on every card — never invented user reviews or review counts.</li><li>We do not claim hands-on testing unless a guide says so and shows the evidence.</li><li>Affiliate commission never changes your price and does not buy a better rating. See our <a href="/affiliate-disclosure"><strong>Affiliate Disclosure</strong></a>.</li><li>Corrections are welcome: <a href="/contact"><strong>contact us</strong></a> and we will re-check the vendor page.</li></ul>
<h2>Start here</h2><p>Read our <a href="/blog"><strong>buying guides</strong></a>, try <a href="/free-tools"><strong>free tools and trials</strong></a>, compare tools in our <a href="/compare"><strong>comparison tool</strong></a>, or learn more <a href="/about"><strong>about SaaSChoice.shop</strong></a>.</p>"""
open(os.path.join(OUT,"author.html"),"w").write(simple("Our Editors & Review Method","Meet the SaaSChoice.shop editors: how we check prices and free-plan limits, label editor ratings, handle affiliate links, and correct mistakes.",author,"author.html",schema=[breadcrumb([("Home","/"),("Our Editors","/author")]),{"@context":"https://schema.org","@type":"ProfilePage","url":"https://saaschoice.shop/author","mainEntity":{"@type":"Organization","name":"SaaSChoice Editors","url":"https://saaschoice.shop/author","parentOrganization":{"@id":"https://saaschoice.shop/#org"}}}]))

contact = '''<h1>Contact Us</h1><p>Questions, feedback or a product you'd like us to list? Send us a message — we usually reply within 2 business days.</p>
<form id="contact-form" action="https://formsubmit.co/ajax/gleathertex@gmail.com" method="POST"><input type="hidden" name="_subject" value="New message from SaaSChoice.shop"><input type="hidden" name="_template" value="table"><input type="hidden" name="_captcha" value="false"><label>Your name<input required name="name" placeholder="Your name"></label><label>Your email<input required type="email" name="email" placeholder="you@example.com"></label><label>Subject<select name="subject"><option>General question</option><option>Product suggestion</option><option>Report a broken link</option><option>Business / partnership</option></select></label><label>Message<textarea required name="message" rows="6" placeholder="How can we help?"></textarea></label><button class="btn buy" type="submit">Send Message →</button></form>
<p id="form-ok" style="display:none;background:#dcfce7;border:1px solid #86efac;padding:14px;border-radius:10px;margin-top:16px">✅ Thank you! Your message has been sent. We will get back to you soon.</p>
<p id="form-err" style="display:none;background:#fee2e2;border:1px solid #fca5a5;padding:14px;border-radius:10px;margin-top:16px">⚠️ Sorry — your message could not be sent. Please email us directly at <a href="mailto:hello@saaschoice.shop">hello@saaschoice.shop</a>.</p>
<p>Before you write, you may find the answer in our <a href="/blog"><strong>SaaSChoice blog</strong></a> or on our <a href="/about"><strong>About Us</strong></a> page.</p>
<p>You can also reach us by email: <a href="mailto:hello@saaschoice.shop">hello@saaschoice.shop</a></p>
<h2>Chat on WhatsApp</h2><p>Want a quick answer about a tool or price? Message us on WhatsApp.</p><p><a class="btn buy" style="background:#25d366" href="https://wa.me/923266419642?text=Hi%2C%20I%20have%20a%20question%20about%20SaaSChoice.shop" target="_blank" rel="noopener">Chat on WhatsApp →</a></p>
<h2>Find us online</h2><p>SaaSChoice.shop — Lahore, Punjab, Pakistan. Online only, serving customers in the USA, UK, Canada and Australia.</p><p><a href="https://www.facebook.com/profile.php?id=61597139684280" target="_blank" rel="noopener"><strong>Facebook</strong></a> · <a href="https://www.instagram.com/saas.choice/" target="_blank" rel="noopener"><strong>Instagram</strong></a> · <a href="https://www.youtube.com/@SaaSChoiceShop" target="_blank" rel="noopener"><strong>YouTube</strong></a> · <a href="https://www.pinterest.com/SaaSChoiceShop/" target="_blank" rel="noopener"><strong>Pinterest</strong></a> · <a href="https://www.threads.com/@saaschoice.shop" target="_blank" rel="noopener"><strong>Threads</strong></a> · <a href="https://www.quora.com/profile/SaaS-Choice" target="_blank" rel="noopener"><strong>Quora</strong></a> · <a href="https://www.linkedin.com/in/saaschoice-online-558845455/" target="_blank" rel="noopener"><strong>LinkedIn</strong></a></p>
<h2>Response time</h2><p>We usually reply within 2 business days, Monday to Saturday, Pakistan time (PKT).</p>'''
open(os.path.join(OUT,"contact.html"),"w").write(simple("Contact Us","Contact SaaSChoice.shop — questions, feedback and product suggestions.",contact,"contact.html"))

privacy = '''<h1>Privacy Policy</h1><p><em>Last updated: 15 December 2026.</em></p>
<h2>What we collect</h2><p>We do not run user accounts and we do not sell software, so we do not collect payment details. If you use our contact form, we receive the name, email and message you send, and use them only to reply to you.</p>
<h2>Cookies &amp; analytics</h2><p>We use Google Analytics 4 to understand how people use this site: which pages they visit, roughly where visitors come from, what device and browser they use, and which Buy Now or Try Now buttons they click. Google Analytics sets cookies (such as _ga) to tell visits apart. It does not give us your name, email address or payment details, and we do not use it to identify you personally.</p><p>You can block or delete cookies in your browser settings at any time, or use Google\'s <a href="https://tools.google.com/dlpage/gaoptout" target="_blank" rel="nofollow noopener">Analytics opt-out add-on</a>. The site works the same either way. Third-party vendors, including Google, may use cookies to serve ads based on your prior visits to this and other websites. Google's use of advertising cookies enables it and its partners to serve ads based on your visits. You may opt out of personalised advertising by visiting Google Ads Settings (adssettings.google.com) or aboutads.info. If advertising is enabled on this site, this section applies from that date.</p>
<h2>Third-party links</h2><p>Buy Now buttons link to official seller websites. Those sites have their own privacy policies and are not covered by this policy. We recommend reading their policies before you buy.</p>
<h2>Your rights</h2><p>You may ask us to delete any message you sent us by emailing hello@saaschoice.shop. We will never sell your personal information.</p>
<h2>Related</h2><p>See also: our <a href="/blog"><strong>SaaSChoice blog</strong></a>, our <a href="/about"><strong>About Us</strong></a> page, and <a href="/contact"><strong>contact us</strong></a> if you have a question.</p>
<h2>Contact</h2><p>Questions about this policy: hello@saaschoice.shop</p>'''
open(os.path.join(OUT,"privacy.html"),"w").write(simple("Privacy Policy","How SaaSChoice.shop handles data: contact messages, Google Analytics cookies, advertising cookies and opt-outs, third-party seller links, and your rights.",privacy,"privacy.html"))

terms = '''<h1>Terms &amp; Conditions</h1><p><em>Last updated: 10 December 2026.</em></p>
<h2>What this site is</h2><p>SaaSChoice.shop is an affiliate marketplace. We display products from other companies and link to their official websites. We do not sell, deliver or support those products, and we do not process payments.</p>
<h2>Prices</h2><p>Prices shown are the sellers' public starting prices at the time of writing and may change without notice. Always confirm the final price, terms and refund policy on the official seller's website before buying.</p>
<h2>Accuracy</h2><p>We work hard to keep listings accurate, but we do not guarantee that product details, prices or availability are error-free. The seller's website is the authoritative source.</p>
<h2>Liability</h2><p>Your purchase is a contract between you and the seller. We are not liable for the quality, performance or support of any product listed, or for any loss arising from its use.</p>
<h2>Related</h2><p>See also: our <a href="/blog"><strong>SaaSChoice blog</strong></a>, our <a href="/about"><strong>About Us</strong></a> page, and <a href="/contact"><strong>contact us</strong></a> if you have a question.</p>
<h2>Changes</h2><p>We may update these terms at any time. Continued use of the site after a change means you accept the new terms.</p>'''
open(os.path.join(OUT,"terms.html"),"w").write(simple("Terms & Conditions","Terms for using SaaSChoice.shop: we are an affiliate marketplace linking to official sellers, prices are starting prices to confirm before buying.",terms,"terms.html"))

cookies = """<h1>Cookie Policy</h1><p><em>Last updated: 21 December 2026.</em></p>
<p>This Cookie Policy explains how SaaSChoice.shop uses cookies and similar technologies when you visit our website.</p>
<h2>What are cookies?</h2><p>Cookies are small text files stored on your device by your browser. They help websites remember information about your visit, such as your preferences and how you use the site.</p>
<h2>Cookies we use</h2>
<h3>Analytics cookies</h3><p>We use Google Analytics 4 to understand how visitors use this site: which pages are visited, roughly where visitors come from, what device and browser are used, and which Buy Now, Try Now or WhatsApp buttons are clicked. Google Analytics sets cookies such as _ga and _ga_&lt;id&gt; to tell visits apart. This data does not give us your name, email address or payment details, and we do not use it to identify you personally.</p>
<h3>Preference storage</h3><p>We use your browser's local storage to remember tools you save and tools you select for comparison on this site. This information stays in your browser and is not sent to us.</p>
<h3>Affiliate cookies</h3><p>When you click a Buy Now or Try Now link to an official seller, that seller or its affiliate network may set a cookie so the sale can be credited to us if you buy. This is how we may earn a commission at no extra cost to you. Those cookies are set by the seller or network, not by us, and their own policies apply.</p>
<h3>Advertising cookies</h3><p>We do not currently show advertising on this site. If advertising is enabled in the future, third-party vendors including Google may use cookies to serve ads based on your prior visits to this and other websites. You may opt out of personalised advertising by visiting Google Ads Settings (adssettings.google.com) or aboutads.info.</p>
<h2>How to control cookies</h2><p>You can block or delete cookies at any time in your browser settings. You can also use Google's <a href="https://tools.google.com/dlpage/gaoptout" target="_blank" rel="nofollow noopener">Analytics opt-out add-on</a>. Blocking cookies will not stop you using this site, although saved tools and comparison selections may not be remembered.</p>
<h2>Third-party websites</h2><p>Our Buy Now and Try Now buttons link to official seller websites. Those sites set their own cookies under their own policies, which are not covered by this policy.</p>
<h2>Changes to this policy</h2><p>We may update this Cookie Policy from time to time. The date at the top of this page shows when it was last updated.</p>
<h2>Contact</h2><p>Questions about this policy: hello@saaschoice.shop, or use our <a href="/contact"><strong>contact page</strong></a>. See also our <a href="/privacy"><strong>Privacy Policy</strong></a> and <a href="/affiliate-disclosure"><strong>Affiliate Disclosure</strong></a>.</p>"""
open(os.path.join(OUT,"cookie-policy.html"),"w").write(simple("Cookie Policy","How SaaSChoice.shop uses cookies: Google Analytics, saved-tool preferences, affiliate cookies and how to block or delete them.",cookies,"cookie-policy.html"))

aff = '''<h1>Affiliate Disclosure</h1><p><em>Last updated: 14 December 2026.</em></p>
<p>SaaSChoice.shop is a participant in affiliate marketing programmes. When you click a <strong>Buy Now</strong> button and make a purchase on the official seller's website, we may earn a commission — at <strong>no extra cost to you</strong>.</p>
<p>Our affiliate relationships do not influence which products we list or how we describe them. We only list products from established, reputable companies, and we label prices as starting prices. Systeme.io links on this site are active affiliate links. Some other Buy Now links currently point directly to the official product site while our affiliate programme enrolments are being reviewed; affiliate tracking IDs will be added to those links as each programme approves us, without changing your price.</p>
<p>Thank you for supporting the site by using our links — it helps us keep the comparisons free for everyone.</p>
<p>Related: read our <a href="/blog"><strong>SaaSChoice blog</strong></a>, learn more on our <a href="/about"><strong>About Us</strong></a> page, or <a href="/contact"><strong>contact us</strong></a>.</p>'''
open(os.path.join(OUT,"affiliate-disclosure.html"),"w").write(simple("Affiliate Disclosure","How SaaSChoice.shop earns affiliate commission at no extra cost to you, which links are active affiliate links, and how listings are chosen.",aff,"affiliate-disclosure.html"))


PRODUCT_GUIDES = {
 "Slack": ' Deciding between chat tools? Read <a href="/blog/slack-vs-teams"><strong>Microsoft Teams vs Slack</strong></a> and <a href="/blog/slack-alternatives"><strong>best Slack alternatives</strong></a>.',
 "Microsoft 365": ' Teams is included here — see <a href="/blog/slack-vs-teams"><strong>Microsoft Teams vs Slack</strong></a> before you commit.',
 "Google Workspace": ' If chat is the deciding factor, compare <a href="/blog/slack-vs-teams"><strong>Microsoft Teams vs Slack</strong></a> first.',
 "Zoom Workplace": ' Comparing meeting tools? See <a href="/blog/zoom-alternatives"><strong>best Zoom alternatives</strong></a> and <a href="/blog/slack-vs-teams"><strong>Microsoft Teams vs Slack</strong></a>.',
 "Trello": ' Boards or structure? Read <a href="/blog/trello-vs-asana"><strong>Trello vs Asana</strong></a> for pricing and free-plan limits.',
 "Asana": ' Compare it properly in <a href="/blog/trello-vs-asana"><strong>Trello vs Asana</strong></a>, <a href="/blog/monday-vs-asana"><strong>Monday vs Asana</strong></a> and <a href="/blog/clickup-vs-asana"><strong>ClickUp vs Asana</strong></a>.',
 "Monday.com": ' See how it stacks up in <a href="/blog/monday-vs-asana"><strong>Monday vs Asana</strong></a> before buying seats.',
 "ClickUp": ' Read <a href="/blog/clickup-vs-asana"><strong>ClickUp vs Asana</strong></a> and <a href="/blog/asana-alternatives"><strong>best Asana alternatives</strong></a> first.',
 "Notion": ' Compare notes and project tools in <a href="/blog/notion-alternatives"><strong>free Notion alternatives</strong></a>, <a href="/blog/notion-vs-obsidian"><strong>Notion vs Obsidian</strong></a> and <a href="/blog/trello-vs-asana"><strong>Trello vs Asana</strong></a>.',
 "Todoist": ' For team projects, see <a href="/blog/trello-vs-asana"><strong>Trello vs Asana</strong></a> and <a href="/blog/best-project-management-tools-compared"><strong>best project management tools</strong></a>.',
 "Loom": ' Pair async video with the right chat tool — see <a href="/blog/slack-vs-teams"><strong>Microsoft Teams vs Slack</strong></a>.',
 "Otter.ai": ' Meeting notes work best with a clear meeting tool — compare <a href="/blog/slack-vs-teams"><strong>Microsoft Teams vs Slack</strong></a>.',
 "Salesforce": ' Weighing CRM options? Start with <a href="/blog/best-crm-software-small-business"><strong>best CRM software for small business</strong></a>.',
 "HubSpot": ' See the wider shortlist in <a href="/blog/hubspot-alternatives-small-business"><strong>best HubSpot alternatives</strong></a>.',
 "Surfer SEO": ' New to SEO tools? Read <a href="/blog/best-seo-tools-beginners"><strong>best SEO tools for beginners</strong></a>.',
 "Kajabi": ' Selling courses or funnels? Compare <a href="/blog/best-crm-software-small-business"><strong>best CRM software for small business</strong></a> first.',
 "Teachable": ' Selling courses? See <a href="/blog/best-crm-software-small-business"><strong>best CRM software for small business</strong></a> for the tools around it.',
 "ClickFunnels": ' Building funnels? Compare <a href="/blog/best-crm-software-small-business"><strong>best CRM software for small business</strong></a> first.',
 "Intercom": ' Support tools sit next to your CRM — see <a href="/blog/best-crm-software-small-business"><strong>best CRM software for small business</strong></a>.',
 "ChatGPT Plus": ' Compare it head-to-head in <a href="/blog/chatgpt-vs-claude"><strong>ChatGPT vs Claude</strong></a> and <a href="/blog/chatgpt-vs-jasper-vs-midjourney"><strong>ChatGPT vs Jasper vs Midjourney</strong></a>.',
 "Claude": ' See how it stacks up in <a href="/blog/chatgpt-vs-claude"><strong>ChatGPT vs Claude</strong></a> before paying for either.',
 "Jasper AI": ' Writing tools compared in <a href="/blog/chatgpt-vs-jasper-vs-midjourney"><strong>ChatGPT vs Jasper vs Midjourney</strong></a> and <a href="/blog/best-ai-tools-under-20"><strong>best AI tools under $20</strong></a>.',
 "Midjourney": ' Image tools compared in <a href="/blog/chatgpt-vs-jasper-vs-midjourney"><strong>ChatGPT vs Jasper vs Midjourney</strong></a>.',
 "Obsidian": ' Notes apps compared in <a href="/blog/notion-vs-obsidian"><strong>Notion vs Obsidian</strong></a>.',
 "Mailchimp": ' Paying more as your list grows? Read <a href="/blog/mailchimp-alternatives"><strong>best Mailchimp alternatives</strong></a> and <a href="/blog/email-marketing-for-small-business"><strong>email marketing for small business</strong></a>.',
 "Brevo": ' See where it wins in <a href="/blog/mailchimp-alternatives"><strong>best Mailchimp alternatives</strong></a> and <a href="/blog/email-marketing-for-small-business"><strong>email marketing for small business</strong></a>.',
 "Kit": ' Creator email compared in <a href="/blog/mailchimp-alternatives"><strong>best Mailchimp alternatives</strong></a> and <a href="/blog/email-marketing-for-small-business"><strong>email marketing for small business</strong></a>.',
 "MailerLite": ' Compare email pricing in <a href="/blog/mailchimp-alternatives"><strong>best Mailchimp alternatives</strong></a> first.',
 "GetResponse": ' Compare email pricing in <a href="/blog/mailchimp-alternatives"><strong>best Mailchimp alternatives</strong></a> first.',
 "ActiveCampaign": ' Automation-heavy email compared in <a href="/blog/email-marketing-for-small-business"><strong>email marketing for small business</strong></a>.',
 "Systeme.io": ' See it against email rivals in <a href="/blog/mailchimp-alternatives"><strong>best Mailchimp alternatives</strong></a> and <a href="/blog/email-marketing-for-small-business"><strong>email marketing for small business</strong></a>.',
 "QuickBooks Online": ' Price rises biting? Read <a href="/blog/quickbooks-alternatives"><strong>best QuickBooks alternatives</strong></a> before renewing.',
 "Xero": ' Accounting compared in <a href="/blog/quickbooks-alternatives"><strong>best QuickBooks alternatives</strong></a>.',
 "FreshBooks": ' Accounting compared in <a href="/blog/quickbooks-alternatives"><strong>best QuickBooks alternatives</strong></a>.',
 "Zoho CRM": ' CRM shortlist in <a href="/blog/hubspot-alternatives-small-business"><strong>best HubSpot alternatives</strong></a> and <a href="/blog/best-crm-software-small-business"><strong>best CRM software for small business</strong></a>.',
 "Pipedrive": ' CRM shortlist in <a href="/blog/hubspot-alternatives-small-business"><strong>best HubSpot alternatives</strong></a>.',
 "Close": ' CRM shortlist in <a href="/blog/hubspot-alternatives-small-business"><strong>best HubSpot alternatives</strong></a>.',
 "Zapier": ' Automation pricing compared in <a href="/blog/zapier-alternatives"><strong>best Zapier alternatives</strong></a>.',
 "Make": ' See it against Zapier in <a href="/blog/zapier-alternatives"><strong>best Zapier alternatives</strong></a>.',
 "n8n": ' See it against Zapier in <a href="/blog/zapier-alternatives"><strong>best Zapier alternatives</strong></a>.',
 "IFTTT": ' Automation compared in <a href="/blog/zapier-alternatives"><strong>best Zapier alternatives</strong></a>.',
 "Canva Pro": ' Design tools for non-designers compared in <a href="/blog/best-design-tools-non-designers"><strong>best design tools for non-designers</strong></a>.',
 "Figma": ' Design tools compared in <a href="/blog/best-design-tools-non-designers"><strong>best design tools for non-designers</strong></a>.',
 "Adobe Creative Cloud": ' Design tools compared in <a href="/blog/best-design-tools-non-designers"><strong>best design tools for non-designers</strong></a>.',
 "Semrush": ' SEO tools for beginners compared in <a href="/blog/best-seo-tools-beginners"><strong>best SEO tools for beginners</strong></a>.',
 "Ahrefs": ' SEO tools compared in <a href="/blog/best-seo-tools-beginners"><strong>best SEO tools for beginners</strong></a>.',
 "Moz Pro": ' SEO tools compared in <a href="/blog/best-seo-tools-beginners"><strong>best SEO tools for beginners</strong></a>.',
 "Basecamp": ' Project tools compared in <a href="/blog/best-project-management-tools-compared"><strong>best project management tools</strong></a> and <a href="/blog/asana-alternatives"><strong>best Asana alternatives</strong></a>.',
 "Airtable": ' Project tools compared in <a href="/blog/best-project-management-tools-compared"><strong>best project management tools</strong></a>.',
 "GitHub Copilot": ' AI coding in context: <a href="/blog/chatgpt-vs-claude"><strong>ChatGPT vs Claude</strong></a> and <a href="/blog/best-ai-tools-small-business-2026"><strong>best AI tools for small business</strong></a>.',
 "Gusto": ' Hiring and onboarding steps in our <a href="/blog/employee-onboarding-checklist"><strong>employee onboarding checklist</strong></a>.',
 "Deel": ' Hiring and onboarding steps in our <a href="/blog/employee-onboarding-checklist"><strong>employee onboarding checklist</strong></a>.',
}
# --- category & product detail pages ---
os.makedirs(os.path.join(OUT,"category"),exist_ok=True)
os.makedirs(os.path.join(OUT,"product"),exist_ok=True)
for c in CATS:
    items=[p for p in PRODUCTS if p[1]==c]
    guide_url,guide_label=CAT_GUIDE[c]
    CAT_EXTRA = {
     "Productivity": '<p>Popular comparisons: <a href="/blog/slack-vs-teams"><strong>Microsoft Teams vs Slack</strong></a> \u2022 <a href="/blog/trello-vs-asana"><strong>Trello vs Asana</strong></a> \u2022 <a href="/blog/clickup-vs-asana"><strong>ClickUp vs Asana</strong></a> \u2022 <a href="/blog/monday-vs-asana"><strong>Monday vs Asana</strong></a> \u2022 <a href="/blog/notion-vs-obsidian"><strong>Notion vs Obsidian</strong></a></p>',
     "AI Tools": '<p>Popular guides: <a href="/blog/chatgpt-vs-claude"><strong>ChatGPT vs Claude</strong></a> \u2022 <a href="/blog/best-ai-tools-under-20"><strong>Best AI Tools Under $20</strong></a> \u2022 <a href="/blog/best-ai-tools-small-business-2026"><strong>Best AI Tools for Small Business</strong></a> \u2022 <a href="/blog/chatgpt-vs-jasper-vs-midjourney"><strong>ChatGPT vs Jasper vs Midjourney</strong></a></p>',
     "Marketing & SEO": '<p>Popular guides: <a href="/blog/mailchimp-alternatives"><strong>Best Mailchimp Alternatives</strong></a> \u2022 <a href="/blog/email-marketing-for-small-business"><strong>Email Marketing for Small Business</strong></a> \u2022 <a href="/blog/best-seo-tools-beginners"><strong>Best SEO Tools for Beginners</strong></a> \u2022 <a href="/blog/zapier-alternatives"><strong>Best Zapier Alternatives</strong></a></p>',
     "Business & CRM": '<p>Popular guides: <a href="/blog/hubspot-alternatives-small-business"><strong>Best HubSpot Alternatives</strong></a> \u2022 <a href="/blog/quickbooks-alternatives"><strong>Best QuickBooks Alternatives</strong></a> \u2022 <a href="/blog/best-crm-software-small-business"><strong>Best CRM Software for Small Business</strong></a> \u2022 <a href="/blog/employee-onboarding-checklist"><strong>Employee Onboarding Checklist</strong></a></p>',
     "Design": '<p>Popular guides: <a href="/blog/best-design-tools-non-designers"><strong>Best Design Tools for Non-Designers</strong></a> \u2022 <a href="/blog/best-ai-tools-under-20"><strong>Best AI Tools Under $20</strong></a> \u2022 <a href="/blog/chatgpt-vs-jasper-vs-midjourney"><strong>ChatGPT vs Jasper vs Midjourney</strong></a></p>',
     "Developer Tools": '<p>Popular guides: <a href="/blog/zapier-alternatives"><strong>Best Zapier Alternatives</strong></a> \u2022 <a href="/blog/chatgpt-vs-claude"><strong>ChatGPT vs Claude</strong></a> \u2022 <a href="/blog/best-ai-tools-small-business-2026"><strong>Best AI Tools for Small Business</strong></a></p>',
    }
    extra_guides = CAT_EXTRA.get(c, "")
    other="".join(f'<li><a href="/category/{CAT_SLUG[o]}">{o}</a></li>' for o in CATS if o!=c)
    body=f'''<main class="wrap"><nav class="breadcrumb"><a href="/">Home</a> › <span>{c}</span></nav>
    <h1>Best {c} Software Compared</h1><p class="sub">{CAT_INTRO[c]}</p>
    <p>Start with our guide: <a href="{guide_url}"><strong>{guide_label}</strong></a>. Here are the {len(items)} {c} tools we currently list. Open View Details for alternatives and FAQs, or use Buy Now to go to the seller.</p>{extra_guides}
    <div class="grid">{"".join(card(p,True,True) for p in items)}</div>
    <section class="prose"><h2>How to choose {c} software</h2><p>{CAT_HOW[c]}</p><p>Our ratings are our editors' judgment, labeled on every card. We don't publish invented user reviews or review counts.</p>
    <h2>Other categories</h2><ul>{other}</ul><p>Want to start at $0? See our <a href="/free-tools"><strong>free tools and trials</strong></a> page, or read practical buying guides on the <a href="/blog"><strong>SaaSChoice blog</strong></a>.</p></section></main>'''
    open(os.path.join(OUT,"category",CAT_SLUG[c]+".html"),"w").write(page(f"Best {c} Software Compared",(CAT_INTRO[c][:152].rsplit(" ",1)[0]+"…" if len(CAT_INTRO[c])>155 else CAT_INTRO[c]),body,f"category/{CAT_SLUG[c]}.html",schema=[breadcrumb([("Home","/"),(c,f"/category/{CAT_SLUG[c]}")]),itemlist(f"Best {c} software",[(p[0],"/product/"+product_slug(p)) for p in items])]))
for p in PRODUCTS:
    name,cat,price,note,url,dom,mono,color,tag,desc,feats,img=p
    rating,bestfor,pros=EDITOR[name]
    alts=[q for q in PRODUCTS if q[1]==cat and q[0]!=name][:4]
    fl="".join(f"<li>{f}</li>" for f in feats.split("|")); pl="".join(f"<li>{x}</li>" for x in pros.split("|"))
    amt,cur=price_schema(p)
    pn=price+((" " if note and note[0].isalpha() else "")+note)
    fi=free_info(name)
    wa_name=name.replace("&","%26").replace(" ","%20")
    wa_btn=f' <a class="btn buy" style="background:#25d366;box-shadow:0 4px 14px rgba(37,211,102,.35)" href="https://wa.me/923266419642?text=Hi%2C%20I%20want%20to%20buy%20{wa_name}%20from%20SaaSChoice.shop" target="_blank" rel="noopener" data-track="whatsapp-click" data-product="{name}">Chat on WhatsApp →</a>'
    faqs=([(f"Is {name} free to try?", fi[1] + " Check the official site for current terms before you sign up.")] if fi else [])+[(f"How much does {name} cost?",f"{name} starts at {pn} on the official site at the time of writing. Always confirm the current price and plan limits before buying."),
          (f"Who is {name} best for?",f"Our editors rate {name} {rating}/5 and recommend it for: {bestfor}."),
          (f"Where do I buy {name}?",f"Use the Buy Now button on this page to go to the official {name} website. SaaSChoice.shop does not process payments; your purchase and support are handled by the official seller.")]
    faq_html="".join(f"<h3>{q}</h3><p>{a}</p>" for q,a in faqs)
    body=f'''<main class="wrap"><nav class="breadcrumb"><a href="/">Home</a> › <a href="/category/{CAT_SLUG[cat]}">{cat}</a> › <span>{name}</span></nav>
    <section class="prose"><img class="post-hero-img" src="{img}" alt="{name} logo" width="96" height="96" fetchpriority="high" decoding="async">
    <p><span class="post-cat">{tag}</span> • {cat}{f' • <span class="free-badge inline">{fi[0]}</span>' if fi else ''}</p><h1>{name} — Price, Features &amp; Alternatives</h1>
    <div class="rating"><span class="stars">{stars(rating)}</span><strong>{rating}/5</strong><span>Editor's rating (our editors' judgement, not user reviews)</span></div>
    <p class="bestfor">Best for: <b>{bestfor}</b></p><p>{desc}</p>
    <div class="price"><strong>From {price}</strong><span>{note}</span></div>
    <p class="price-note">Starting price shown by the official seller — check the official site for current offers and plan limits.</p>
    {f'<p class="free-terms"><strong>{fi[0]}:</strong> {fi[1]}</p>' if fi else ''}
    <p>{f'<a class="btn buy try" href="{url}" target="_blank" rel="sponsored nofollow noopener" data-track="try-now" data-product="{name}">{"Try Now Free →" if fi[0]=="Free Plan" else "Start Free Trial →"}</a> ' if fi else ''}<a class="btn buy" href="{url}" target="_blank" rel="sponsored nofollow noopener" data-track="buy-now" data-product="{name}">Buy Now →</a>{wa_btn}
    <a class="btn ghost" href="{url}" target="_blank" rel="sponsored nofollow noopener" data-track="official-site" data-product="{name}">Visit Official Site</a></p>
    <div class="share-row"><button type="button" data-f="{product_slug(p)}">♡ Save</button><button type="button" data-c="{product_slug(p)}">⇄ Compare</button><button type="button" data-share>↗ Share this tool</button><a href="/compare?a={product_slug(p)}">Compare with another tool</a></div>
    <h2>Pros</h2><ul>{pl}</ul><h2>Key features</h2><ul>{fl}</ul>
    <h2>Frequently asked questions</h2><div class="faq">{faq_html}</div>
    <p>Compare more options in <a href="/category/{CAT_SLUG[cat]}"><strong>{cat}</strong></a> or read our <a href="{CAT_GUIDE[cat][0]}"><strong>{CAT_GUIDE[cat][1]}</strong></a> guide.{PRODUCT_GUIDES.get(name,"")} See how we earn commission in our <a href="/affiliate-disclosure"><strong>Affiliate Disclosure</strong></a>.</p></section>
    <section><h2>{name} alternatives in {cat}</h2><div class="grid">{"".join(card(q,True,True) for q in alts)}</div></section></main>'''
    schema=[breadcrumb([("Home","/"),(cat,f"/category/{CAT_SLUG[cat]}"),(name,f"/product/{product_slug(p)}")]),
      {"@context":"https://schema.org","@type":"SoftwareApplication","name":name,"description":desc,"applicationCategory":cat,"operatingSystem":"Web","image":"https://saaschoice.shop"+img,"url":f"https://saaschoice.shop/product/{product_slug(p)}","offers":{"@type":"Offer","price":amt,"priceCurrency":cur,"url":url,"description":f"Starting price {pn}; confirm current price on the official seller site."}},
      {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faqs]}]
    open(os.path.join(OUT,"product",product_slug(p)+".html"),"w").write(page(f"{name}: Price & Alternatives",(lambda m: m if len(m)<=160 else m[:157].rsplit(" ",1)[0]+"…")(f"{name} from {pn} — rating {rating}/5, pros, features and alternatives. Buy from the official seller."),body,f"product/{product_slug(p)}.html",schema=schema,product_slug_attr=product_slug(p)))


# --- free online utilities (2026-12-19): word counter, subscription checker, etc. ---
from utilities_pages import UTILITIES, utilities_section, build_utilities
utilities_section_html = utilities_section()

# --- free tools landing page ---
free_products=[p for p in PRODUCTS if p[0] in FREE]
free_plans=[p for p in free_products if FREE[p[0]][0]=="Free Plan"]
free_trials=[p for p in free_products if FREE[p[0]][0]=="Free Trial"]
free_faqs=[
 ("What is the difference between a free plan and a free trial?","A free plan does not expire — you can keep using it within its limits, like HubSpot's free CRM or Trello's free boards. A free trial gives you the paid product for a set number of days, then stops or starts billing. We label every tool on this page so you know which one you are clicking."),
 ("Do these free tools need a credit card?","Most free plans here need no card at all. Some trials do — Adobe, Semrush and Google Workspace ask for a card and bill you when the trial ends unless you cancel. Where that applies, the card on this page says so."),
 ("Which free tool should a small business start with?","Start with the job that costs you time today. For customer follow-ups, HubSpot's free CRM. For projects, ClickUp or Trello. For design, Canva. For forms, Tally. For notes, Obsidian. Each free plan above shows the limit you will hit first."),
 ("Will the free plan be enough, or will I have to pay?","For many solo users and small teams, free is genuinely enough for months. You pay when a limit starts to hurt — more seats, more contacts, more storage, or automation. Check the limit on each card before you build your workflow on it."),
]
free_faq_html="".join(f"<h3>{q}</h3><p>{a}</p>" for q,a in free_faqs)
free_body=f'''<main class="wrap"><nav class="breadcrumb"><a href="/">Home</a> › <span>Free Tools</span></nav>
<section class="blog-hero"><h1>Free Tools &amp; Free Trials — Try Before You Pay</h1>
<p class="sub">Plenty of good software costs nothing to start. The catch is always the limit: seats, contacts, storage or days. This page lists every tool we track that has a real free plan or trial, with that limit written on the card.</p></section>
{utilities_section_html}
<section class="prose"><p>A <strong>free plan</strong> never expires. You sign up, use the tool within its limits, and pay only if you outgrow it. A <strong>free trial</strong> is different: you get the paid product for 3, 7, 14 or 30 days, and some trials ask for a card and bill you automatically. We checked these terms in December 2026 and label each tool honestly — no trial dressed up as free.</p>
<p>Not sure where to begin? Most small teams start with a <a href="/category/business-crm"><strong>free CRM</strong></a> for follow-ups, a <a href="/category/productivity"><strong>productivity tool</strong></a> for projects, and a <a href="/category/design"><strong>design tool</strong></a> for social posts. Our <a href="/blog"><strong>blog guides</strong></a> compare the paid upgrades when free stops being enough.</p></section>
<h2>Free plans — {len(free_plans)} tools you can use at $0</h2>
<p class="sub">These do not expire. Watch the seat, contact and storage limits on each card.</p>
<div class="grid limit-mobile">{"".join(card(p,True,True) for p in free_plans)}</div><button class="btn show-all-btn" type="button" onclick="this.previousElementSibling.classList.add('show-all');this.remove()">Show all tools ↓</button>
<h2>Free trials — {len(free_trials)} paid tools to test first</h2>
<p class="sub">Set a reminder before the trial ends, especially where a card is required.</p>
<div class="grid limit-mobile">{"".join(card(p,True,True) for p in free_trials)}</div><button class="btn show-all-btn" type="button" onclick="this.previousElementSibling.classList.add('show-all');this.remove()">Show all tools ↓</button>
<section class="prose"><h2>How to choose a free tool</h2>
<p>Pick by the limit, not the logo. Count your team seats, your contact list and your monthly sends today — then check which free plan still fits in six months. A generous free plan you outgrow in a month costs you a migration; a slightly smaller one that fits is cheaper in the end.</p>
<p>Browse by job instead: <a href="/category/ai-tools"><strong>AI Tools</strong></a>, <a href="/category/productivity"><strong>Productivity</strong></a>, <a href="/category/marketing-seo"><strong>Marketing &amp; SEO</strong></a>, <a href="/category/design"><strong>Design</strong></a>, <a href="/category/business-crm"><strong>Business &amp; CRM</strong></a> and <a href="/category/developer-tools"><strong>Developer Tools</strong></a>. Or see <a href="/#products"><strong>all products</strong></a> with paid starting prices.</p>
<h2>Free tools by job — read the guide first</h2>
<p>Choosing by job beats choosing by logo. For booking calls, see <a href="/blog/calendly-alternatives"><strong>free Calendly alternatives</strong></a> and <a href="/blog/cal-com-vs-calendly"><strong>Cal.com vs Calendly free plans</strong></a>. For lead forms, compare <a href="/blog/typeform-alternatives"><strong>Typeform alternatives with free plans</strong></a>. For email, start with <a href="/blog/email-marketing-for-small-business"><strong>email marketing for small business</strong></a> and <a href="/blog/mailchimp-alternatives"><strong>cheaper Mailchimp alternatives</strong></a>. For customers, read the <a href="/blog/best-crm-software-small-business"><strong>best CRM software for small business</strong></a> or <a href="/blog/best-crm-for-realtors"><strong>best CRM for realtors</strong></a>. On a tight budget, our <a href="/blog/best-ai-tools-under-20"><strong>best AI tools under $20</strong></a> and <a href="/blog/best-seo-tools-beginners"><strong>best SEO tools for beginners</strong></a> show what to skip. Still torn between two names? Put them through the <a href="/compare"><strong>comparison tool</strong></a> or take the <a href="/tool-finder"><strong>Tool Finder quiz</strong></a>.</p>
<h2>Frequently asked questions</h2><div class="faq">{free_faq_html}</div></section></main>'''
open(os.path.join(OUT,"free-tools.html"),"w").write(page("Free SaaS Tools & Trials — Start at $0","Free SaaS and AI tools with real free plans and free trials, limits shown on every card. Try HubSpot, ClickUp, Canva, ChatGPT, Tally and more at $0.",free_body,"free-tools.html",schema=[breadcrumb([("Home","/"),("Free Tools","/free-tools")]),itemlist("Free tools and free trials",[(p[0],"/product/"+product_slug(p)) for p in free_products]),{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in free_faqs]}]))

# --- interactive pages: compare, tool finder, saved + products.json ---
import json as _json
_catalog=[{"name":p[0],"slug":product_slug(p),"cat":p[1],"price":p[2],"note":p[3],"amount":float(price_schema(p)[0]),"url":p[4],"img":p[11],"desc":p[9],"features":p[10].split("|"),"rating":EDITOR[p[0]][0],"bestfor":EDITOR[p[0]][1],"pros":EDITOR[p[0]][2].split("|"),"free":(FREE[p[0]][0] if p[0] in FREE else None),"freeTerms":(FREE[p[0]][1] if p[0] in FREE else "")} for p in PRODUCTS]
open(os.path.join(OUT,"products.json"),"w").write(_json.dumps(_catalog,ensure_ascii=False,separators=(",",":")))
_cat_opts="".join(f'<option value="{c}">{c}</option>' for c in CATS)
compare_body="""<main class="wrap"><nav class="breadcrumb"><a href="/">Home</a> › <span>Compare</span></nav>
<section class="blog-hero"><h1>Compare SaaS Tools Side by Side</h1><p class="sub">Pick two or three tools and see starting price, editor rating, best use, free options, features and pros in one table. No fake urgency, no invented reviews — just the numbers that decide the bill.</p></section>
<form class="tool-form" id="compare-form" onsubmit="return false">
<label>Tool 1<select class="cmp-sel" aria-label="First tool to compare"></select></label>
<label>Tool 2<select class="cmp-sel" aria-label="Second tool to compare"></select></label>
<label>Tool 3 (optional)<select class="cmp-sel" aria-label="Third tool to compare"></select></label>
</form><div id="compare-out"><p class="sub">Loading tools…</p></div>
<section class="prose"><h2>How to use this comparison</h2><p>Start with the free option: a free plan lets your whole team test the real workflow before anyone pays. Then check whether the price is per user — for a team of eight, a $9 per-user tool costs more than a flat $49 tool. Finally, read the pros against your own bottleneck, not the vendor's feature list.</p>
<p>Want a shortlist instead? Try the <a href="/tool-finder"><strong>Tool Finder quiz</strong></a>, browse <a href="/free-tools"><strong>free tools and trials</strong></a>, or read our <a href="/blog"><strong>buying guides</strong></a>.</p></section></main>"""
open(os.path.join(OUT,"compare.html"),"w").write(page("Compare SaaS Tools — Price & Free Plans","Compare any two or three SaaS and AI tools side by side: starting price, editor rating, best use, free plan or trial, features and pros.","compare_body_placeholder","compare.html",schema=[breadcrumb([("Home","/"),("Compare","/compare")])]).replace("compare_body_placeholder",compare_body))
quiz_body=f"""<main class="wrap"><nav class="breadcrumb"><a href="/">Home</a> › <span>Tool Finder</span></nav>
<section class="blog-hero"><h1>Tool Finder — Which Software Fits You?</h1><p class="sub">Three questions, one honest shortlist. We match category, monthly budget and team size against starting prices and free options across all {len(PRODUCTS)} tools we track.</p></section>
<form class="tool-form" id="quiz-form">
<label>What do you need?<select id="q-cat"><option value="">Any category</option>{_cat_opts}</select></label>
<label>Monthly budget (USD)<select id="q-budget"><option value="0">$0 — free only</option><option value="20" selected>Up to $20</option><option value="50">Up to $50</option><option value="150">Up to $150</option><option value="10000">Budget is flexible</option></select></label>
<label>Team size<select id="q-team"><option value="1" selected>Just me</option><option value="3">2–3 people</option><option value="8">4–10 people</option><option value="25">11–50 people</option></select></label>
<label class="check"><input type="checkbox" id="q-free"> Only show tools with a free plan or trial</label>
<button class="btn big" type="submit">Find My Tools →</button>
</form><div id="quiz-out" aria-live="polite"></div>
<section class="prose"><h2>How the shortlist works</h2><p>Per-user prices are multiplied by your team size, free plans count as $0 to start, and tools inside your budget rank above tools outside it. Editor ratings break ties. It is a starting point, not a verdict — open each tool, check the free limit, and test it with real work before you pay.</p>
<p>Already have two names in mind? Use the <a href="/compare"><strong>comparison tool</strong></a> or browse <a href="/free-tools"><strong>free tools and trials</strong></a>.</p></section></main>"""
open(os.path.join(OUT,"tool-finder.html"),"w").write(page("Tool Finder — Find SaaS for Your Budget","Answer three questions — category, budget, team size — and get a shortlist of SaaS and AI tools matched to your needs, with free options first.",quiz_body,"tool-finder.html",schema=[breadcrumb([("Home","/"),("Tool Finder","/tool-finder")])]))
saved_body="""<main class="wrap"><nav class="breadcrumb"><a href="/">Home</a> › <span>Saved</span></nav>
<section class="blog-hero"><h1>Your Saved Tools ♥</h1><p class="sub">Tools you saved on this device, ready when you come back. No account, no email — the list lives in your browser.</p></section>
<div class="grid" id="saved-grid"><p class="sub">Loading your saved tools…</p></div>
<section class="prose"><h2>Next step</h2><p>Put two or three saved tools through the <a href="/compare"><strong>comparison tool</strong></a>, or start with the ones that have a <a href="/free-tools"><strong>free plan</strong></a> so testing costs nothing.</p></section></main>"""
open(os.path.join(OUT,"saved.html"),"w").write(page("Your Saved SaaS Tools","Your saved SaaS and AI tools on SaaSChoice.shop — compare them, try the free plans, and buy from official sellers.",saved_body,"saved.html",schema=[breadcrumb([("Home","/"),("Saved","/saved")])],robots="noindex,follow"))


# custom 404 (user order 2026-12-17) — Vercel serves /404.html with 404 status
notfound_body="""<main class="wrap"><section class="blog-hero" style="text-align:center;padding:56px 0 8px"><p style="font-size:72px;font-weight:800;color:var(--emerald);margin:0;line-height:1">404</p><h1>Page not found</h1><p class="sub">This page may have moved or the link may be old. The tools are still here — search by job, or start with a free plan.</p>
<form action="/tool-finder" method="get" style="max-width:560px;margin:24px auto;display:flex;gap:10px;flex-wrap:wrap;justify-content:center"><input type="search" name="q" placeholder="Search software — try 'CRM', 'AI writing' or 'SEO'…" aria-label="Search tools" style="flex:1;min-width:240px;padding:14px 16px;border:1px solid var(--line);border-radius:12px;font-size:16px"><button class="btn" type="submit" style="border:0;cursor:pointer">Find My Tool →</button></form>
<p><a class="btn" href="/free-tools">99 Free Tools &amp; Trials →</a> <a class="btn ghost" href="/">Back to Homepage</a></p></section>
<section class="prose"><h2>Popular guides</h2><ul>
<li><a href="/blog/best-seo-tools-beginners"><strong>Best SEO Tools for Beginners</strong></a> — free and cheap picks to start</li>
<li><a href="/blog/slack-vs-teams"><strong>Slack vs Microsoft Teams</strong></a> — prices and free plans compared</li>
<li><a href="/blog/notion-vs-obsidian"><strong>Notion vs Obsidian</strong></a> — $10 vs free, which notes app wins</li>
<li><a href="/blog/mailchimp-alternatives"><strong>Mailchimp Alternatives</strong></a> — cheaper email tools with free plans</li></ul>
<h2>Browse by category</h2><p><a href="/category/ai-tools"><strong>AI Tools</strong></a> · <a href="/category/productivity"><strong>Productivity</strong></a> · <a href="/category/marketing-seo"><strong>Marketing &amp; SEO</strong></a> · <a href="/category/design"><strong>Design</strong></a> · <a href="/category/business-crm"><strong>Business &amp; CRM</strong></a> · <a href="/category/developer-tools"><strong>Developer Tools</strong></a></p>
<p>Still stuck? Use the <a href="/tool-finder"><strong>Tool Finder quiz</strong></a> or read the <a href="/blog"><strong>blog</strong></a>.</p></section></main>"""
open(os.path.join(OUT,"404.html"),"w").write(page("404 — Page Not Found","This page could not be found on SaaSChoice.shop. Search SaaS and AI tools, browse free plans and trials, or read our popular buying guides.",notfound_body,"404.html",robots="noindex,follow"))

# free online utility pages: tools/<slug>.html
build_utilities(OUT, page, breadcrumb)

# sitemap + robots + README
# Include blog URLs here too (from the built blog/*.html files) so running
# build_site.py alone can never shrink the sitemap below the live one;
# build_blog.py regenerates the same full set with fresher lastmod dates.
_blog_dir = os.path.join(OUT, "blog")
_blog_pages = ["blog"] + [f"blog/{f[:-5]}" for f in sorted(os.listdir(_blog_dir)) if f.endswith(".html")] if os.path.isdir(_blog_dir) else []
pages = ["","free-tools","compare","tool-finder","about","author","contact","privacy","cookie-policy","terms","affiliate-disclosure"]+[f"tools/{u[0]}" for u in UTILITIES]+[f"category/{CAT_SLUG[c]}" for c in CATS]+[f"product/{product_slug(p)}" for p in PRODUCTS]+_blog_pages
_lm={"":"2026-12-20","free-tools":"2026-12-19","blog":"2026-12-17","about":"2026-12-15","author":"2026-12-15","contact":"2026-12-15","privacy":"2026-12-15","cookie-policy":"2026-12-21","terms":"2026-12-15","affiliate-disclosure":"2026-12-15",**{f"tools/{u[0]}":"2026-12-19" for u in UTILITIES},**{f"product/{x}":"2026-12-20" for x in ['instantly', 'socialbee', 'smartlead', 'sendible', 'kagi', 'scite', 'winston-ai', 'less-annoying-crm', 'copper', 'livechat', 'acuity-scheduling', 'nutshell', 'motion', 'sunsama', 'superhuman', 'expressvpn', 'envato-elements', 'sketch', 'balsamiq', 'storyblocks', 'epidemic-sound', 'jetbrains-all-products-pack', 'planetscale', 'cloudways', 'digitalocean']}}
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f'  <url><loc>https://saaschoice.shop/{p}</loc><lastmod>{_lm.get(p,"2026-12-16")}</lastmod><changefreq>weekly</changefreq><priority>{"1.0" if p=="" else "0.8"}</priority></url>\n' for p in pages) + '</urlset>\n'
open(os.path.join(OUT,"sitemap.xml"),"w").write(sm)
# LIVE ON GOOGLE (user instruction 2026-12-10): allow all bots, advertise sitemap.
# AEO (2026-12-19): explicitly allow AI answer-engine crawlers so guides can
# be cited in Google AI Overviews, ChatGPT, Perplexity, Claude and Gemini.
_ai_bots = ["GPTBot","OAI-SearchBot","ChatGPT-User","ClaudeBot","Claude-User","PerplexityBot","Perplexity-User","Google-Extended","Applebot","Applebot-Extended","Bingbot","DuckAssistBot","Meta-ExternalAgent","Amazonbot","cohere-ai","YouBot","CCBot"]
open(os.path.join(OUT,"robots.txt"),"w").write("User-agent: *\nAllow: /\nDisallow: /compare?*\n\n" + "".join(f"User-agent: {b}\nAllow: /\n\n" for b in _ai_bots) + "Sitemap: https://saaschoice.shop/sitemap.xml\n")
# IndexNow key file (Bing/Yandex instant indexing; public key, not a secret)
open(os.path.join(OUT,"5b77b340cea74507a9941be31ed755d6.txt"),"w").write("5b77b340cea74507a9941be31ed755d6")
open(os.path.join(OUT,"README.md"),"w").write("""# SaaSChoice.shop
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
""")
print(f"Wrote {len(PRODUCTS)} products, {len(pages)} pages")
