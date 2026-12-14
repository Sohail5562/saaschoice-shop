#!/usr/bin/env python3
"""Build SaaSChoice.shop static site. Affiliate links = official product sites (no affiliate IDs yet)."""
import os, json, re
OUT = os.path.dirname(os.path.abspath(__file__))

PRODUCTS = [
 # name, category, price, price_note, url, logo_domain, monogram, color, tag, desc, features
 ("ChatGPT Plus","AI Tools","$20","/month","https://openai.com/chatgpt/","openai.com","AI","#10a37f","Most Popular","OpenAI's flagship AI assistant for writing, coding, research and brainstorming — with GPT models, file uploads and voice.","GPT models & voice mode|Write, code & summarize in seconds|Upload files, images & data|Available on web, iOS & Android","/images/openai.svg"),
 ("Jasper AI","AI Tools","$49","/month","https://www.jasper.ai/","jasper.ai","Ja","#7c3aed","AI Writing","AI writing assistant that creates marketing copy, blog posts and ads in your brand voice, with templates for every channel.","80+ copy templates|Brand voice memory|SEO mode & plagiarism check|Team collaboration","/images/jasper.svg"),
 ("Midjourney","AI Tools","$10","/month","https://www.midjourney.com/","midjourney.com","Mj","#111827","AI Images","Generate stunning, photorealistic images and artwork from simple text prompts — a favorite with designers who want a distinctive look, not stock-photo sameness.","Text-to-image generation|Upscale & vary images|Commercial use on paid plans|Active creator community","/images/midjourney.svg"),
 ("Notion","Productivity","$10","/user/month","https://www.notion.com/","notion.com","N","#111827","Best Seller","The all-in-one workspace for notes, docs, wikis and projects — now with Notion AI built in for teams of any size.","Docs, wikis & databases|Notion AI writing help|100+ templates|Real-time collaboration","/images/notion.svg"),
 ("Todoist","Productivity","$4","/user/month","https://todoist.com/","todoist.com","Td","#e44332","Simple & Fast","A clean, fast to-do app to organize tasks, projects and deadlines — trusted by over 30 million people worldwide.","Tasks, projects & labels|Recurring due dates|Calendar & Gmail sync|Karma productivity tracking","/images/todoist.svg"),
 ("Slack","Productivity","$7.25","/user/month","https://slack.com/","slack.com","Sl","#4a154b","Team Chat","Team messaging that replaces email — channels, huddles, file sharing and 2,600+ app integrations in one place.","Channels & direct messages|Voice & video huddles|2,600+ integrations|Unlimited message history on Pro","/images/slack.svg"),
 ("Semrush","Marketing & SEO","$139.95","/month","https://www.semrush.com/","semrush.com","Se","#ff642d","Pro SEO","The all-in-one SEO and marketing toolkit: keyword research, site audits, competitor analysis and content marketing.","Keyword & competitor research|Site audit & rank tracking|Content marketing toolkit|55+ tools in one suite","/images/semrush.svg"),
 ("HubSpot","Business & CRM","Free","starter $20/mo","https://www.hubspot.com/","hubspot.com","Hu","#ff5c35","Free CRM","Free CRM plus marketing, sales and service hubs — grow your business with email, landing pages and automation.","Free CRM & contact management|Email marketing & automation|Landing pages & forms|Sales pipeline & reporting","/images/hubspot.svg"),
 ("Systeme.io","Marketing & SEO","$27","/month","https://systeme.io/","systeme.io","Sy","#1e40af","All-in-One","Build funnels, sell courses, send emails and run affiliates — the all-in-one platform for online businesses, free to start.","Sales funnels & websites|Email marketing automation|Online courses & memberships|Affiliate programme manager","/images/systeme.svg"),
 ("Canva Pro","Design","$15","/month","https://www.canva.com/","canva.com","Ca","#00c4cc","Design Favorite","Design anything in minutes — social posts, presentations, logos and videos — with 600k+ templates and AI tools.","600k+ templates & 100M+ assets|Magic Studio AI tools|Brand Kit & team sharing|One-click resize (Magic Resize)","/images/canva.svg"),
 ("Adobe Creative Cloud","Design","$59.99","/month","https://www.adobe.com/creativecloud.html","adobe.com","Ad","#fa0f00","Pro Design","Photoshop, Illustrator, Premiere Pro and 20+ creative apps, plus Adobe Firefly AI and 100GB of cloud storage.","20+ apps incl. Photoshop & Illustrator|Adobe Firefly generative AI|100GB cloud storage|Fonts, stock & Behance Pro","/images/adobe.svg"),
 ("Figma","Design","$15","/editor/month","https://www.figma.com/","figma.com","Fi","#1e1e1e","Design Teams","Collaborative design in the browser — UI design, prototyping and whiteboarding, loved by product teams everywhere.","Real-time collaborative design|Prototyping & Dev Mode|FigJam whiteboarding|Huge community plugin library","/images/figma.svg"),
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
 ("IFTTT","Developer Tools","$4.99","/month","https://ifttt.com/","ifttt.com","If","#111827","Automation","Simple if-this-then-that Applets for apps and smart devices — the cheapest way to automate everyday tasks.","Unlimited Applets on every plan|5,000 credits on Starter|Smart-home and app services|Free plan with 1,000 credits","/images/ifttt.svg"),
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
 "Linear": (4.7, "Product & engineering teams", "Very fast to use|Clean cycles and roadmaps|Great GitHub integration"),
 "Vercel": (4.7, "Deploying web apps", "Preview every change|Fast global hosting|Simple Git workflow"),
 "Make": (4.6, "Visual automation on a budget", "Much cheaper per run than Zapier|Visual scenario builder|Generous free plan"),
 "n8n": (4.6, "Technical teams and self-hosting", "Free self-hosted edition|Priced per execution, not per step|Unlimited users"),
 "IFTTT": (4.5, "Simple personal automations", "Cheapest paid automation|Unlimited Applets|Great for smart devices"),
}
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

def card(p):
    name,cat,price,note,url,dom,mono,color,tag,desc,feats,img = p
    fl = "".join(f"<li>{f}</li>" for f in feats.split("|"))
    rating,bestfor,pros = EDITOR[name]
    pl = "".join(f"<li>{x}</li>" for x in pros.split("|"))
    return f'''<article class="card" data-cat="{cat}">
      <div class="product-img"><img class="product-pic" src="{img}" alt="{name}" width="92" height="92" loading="lazy" decoding="async">
      <span class="badge">{tag}</span></div>
      <h3><a href="/product/{product_slug(p)}">{name}</a></h3><p class="cat"><a href="/category/{CAT_SLUG[cat]}">{cat}</a></p>
      <div class="rating"><span class="stars">{stars(rating)}</span><strong>{rating}/5</strong><span>Editor's rating</span></div>
      <p class="bestfor">Best for: <b>{bestfor}</b></p>
      <p class="desc">{desc}</p>
      <div class="pros"><strong>Pros</strong><ul>{pl}</ul></div>
      <p class="feats-title">Key features</p>
      <ul class="feats">{fl}</ul>
      <div class="price"><strong>From {price}</strong><span>{note}</span></div>
      <p class="price-note">Starting price.</p>
      <a class="btn buy" href="{url}" target="_blank" rel="sponsored nofollow noopener" data-track="buy-now" data-product="{name}" data-category="{cat}">Buy Now →</a>
      <a class="btn ghost" href="/product/{product_slug(p)}">View Details</a>
      <a class="btn ghost" href="{url}" target="_blank" rel="nofollow noopener" data-track="official-site" data-product="{name}" data-category="{cat}">Visit Official Site</a>
    </article>'''

def nav(active=""):
    links = [("Home","/"),("Blog","/blog"),("About Us","/about"),("Contact Us","/contact"),("Affiliate Disclosure","/affiliate-disclosure")]
    items = "".join(f'<a href="{h}" class="{"on" if h==active or (h=="/blog" and active.startswith("blog")) else ""}">{t}</a>' for t,h in links)
    return f'''<header><div class="topbar">43 SaaS &amp; AI tools, compared side by side • Updated December 2026</div><div class="wrap nav"><a class="brand" href="/"><span class="mark">S</span> SaaS<span>Choice</span><em>.shop</em></a>
    <nav>{items}</nav><a class="btn small" href="/#products">Shop SaaS →</a>
    <button class="menu" onclick="document.querySelector('nav').classList.toggle('open')" aria-label="Menu">☰</button></div></header>'''

def footer():
    return '''<footer><div class="wrap foot">
    <div><a class="brand" href="/"><span class="mark">S</span> SaaS<span>Choice</span><em>.shop</em></a>
    <p>We compare SaaS and AI tools on price and features, then link you straight to the seller.</p></div>
    <div><h4>Shop</h4><a href="/category/ai-tools">AI Tools</a><a href="/category/productivity">Productivity</a><a href="/category/marketing-seo">Marketing &amp; SEO</a><a href="/category/design">Design</a><a href="/category/business-crm">Business &amp; CRM</a><a href="/category/developer-tools">Developer Tools</a><a href="/#featured">Featured</a><a href="/#popular">Popular</a><a href="/#products">All Products</a></div>
    <div><h4>Company</h4><a href="/blog">Blog</a><a href="/about">About Us</a><a href="/contact">Contact Us</a><a href="/affiliate-disclosure">Affiliate Disclosure</a></div>
    <div><h4>Legal</h4><a href="/privacy">Privacy Policy</a><a href="/terms">Terms &amp; Conditions</a><a href="/sitemap.xml">Sitemap</a></div>
    </div><div class="copy">© 2026 SaaSChoice.shop — All rights reserved. Prices are starting prices shown by the official sellers and may change. As an affiliate partner, we may earn a commission from qualifying purchases made through links on this site, at no extra cost to you.</div></footer>'''

def page(title, desc, body, active="", schema=None):
    canonical = "/" if active in ("", "index.html") else "/" + active[:-5]
    schema_html = ""
    if schema:
        objs = schema if isinstance(schema, list) else [schema]
        schema_html = "".join('<script type="application/ld+json">' + json.dumps(o, ensure_ascii=False) + '</script>' for o in objs)
    html = f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} | SaaSChoice.shop</title><meta name="description" content="{desc}">
<link rel="canonical" href="https://saaschoice.shop{canonical}">
<meta property="og:title" content="{title} | SaaSChoice.shop"><meta property="og:description" content="{desc}"><meta property="og:type" content="website"><meta property="og:site_name" content="SaaSChoice.shop"><meta property="og:url" content="https://saaschoice.shop{canonical}">
<meta name="robots" content="index,follow,max-image-preview:large">
<meta name="twitter:card" content="summary"><meta name="twitter:title" content="{title} | SaaSChoice.shop"><meta name="twitter:description" content="{desc}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<meta name="theme-color" content="#059669"><link rel="preload" href="/style.min.css?v=20261214" as="style"><link rel="stylesheet" href="/style.min.css?v=20261214">
<script type="application/ld+json">{{"@context":"https://schema.org","@graph":[{{"@type":"Organization","@id":"https://saaschoice.shop/#org","name":"SaaSChoice.shop","url":"https://saaschoice.shop/","logo":"https://saaschoice.shop/favicon.svg"}},{{"@type":"WebSite","@id":"https://saaschoice.shop/#website","url":"https://saaschoice.shop/","name":"SaaSChoice.shop","publisher":{{"@id":"https://saaschoice.shop/#org"}}}}]}}</script>
{schema_html}</head><body>{nav(active)}{body}{footer()}
<script src="/app.js?v=20261214" defer></script></body></html>'''
    html=re.sub(r'<img class="post-inline-img"([^>]*?)>',r'<img class="post-inline-img" width="88" height="88" decoding="async"\1>',html)
    html=re.sub(r'(<img[^>]*loading="lazy")(?![^>]*decoding)',r'\1 decoding="async"',html)
    return re.sub(r'>\s+<','><',html).strip()

# --- homepage ---
featured = [PRODUCTS[0],PRODUCTS[3],PRODUCTS[6],PRODUCTS[9]]
popular = [PRODUCTS[1],PRODUCTS[4],PRODUCTS[7],PRODUCTS[10],PRODUCTS[13],PRODUCTS[14]]
chips = "".join(f'<button class="chip{" on" if c=="All" else ""}" data-c="{c}" onclick="filterCat(\'{c}\')">{c}</button>' for c in ["All"]+CATS)
CAT_IMG = {"AI Tools":"/images/openai.svg","Productivity":"/images/notion.svg","Marketing & SEO":"/images/semrush.svg","Design":"/images/canva.svg","Business & CRM":"/images/hubspot.svg","Developer Tools":"/images/github.svg"}
CAT_GUIDE = {"AI Tools": ("/blog/best-ai-tools-small-business-2026", "best AI tools for small business"), "Productivity": ("/blog/best-project-management-tools-compared", "best project management tools"), "Marketing & SEO": ("/blog/best-seo-tools-beginners", "best SEO tools for beginners"), "Design": ("/blog/best-design-tools-non-designers", "best design tools for non-designers"), "Business & CRM": ("/blog/best-crm-software-small-business", "best CRM software for small business"), "Developer Tools": ("/blog", "SaaSChoice blog")}
cat_cards = "".join(f'''<div class="cat-card"><a href="/category/{CAT_SLUG[c]}"><img class="cat-img" src="{CAT_IMG[c]}" alt="{c} category image" width="52" height="52" loading="lazy" decoding="async"><h3>{c}</h3></a><p>{CAT_DESC[c]}</p><p class="cat-guide">Guide: <a href="{CAT_GUIDE[c][0]}"><strong>{CAT_GUIDE[c][1]}</strong></a></p><a href="/category/{CAT_SLUG[c]}"><span>{sum(1 for p in PRODUCTS if p[1]==c)} products →</span></a></div>''' for c in CATS)
home = f'''<section class="hero"><div class="wrap hero-in"><div><span class="pill">✦ SaaS and AI tools, compared without the sales pitch</span>
<h1>Find the best <u>software</u> for your business.</h1><p>Pricing pages are confusing on purpose. We line up 43 tools with their starting prices, what they're good at, and where they fall short — then send you to the official seller to buy.</p>
<div class="search-box"><input id="search" type="search" placeholder="Search software — try \'Notion\', \'AI writing\' or \'SEO\'…" aria-label="Search software"><button onclick="doSearch()">Search</button></div>
<div class="popular-searches">Popular: <button onclick="quickSearch('AI')">AI Tools</button><button onclick="quickSearch('Notion')">Notion</button><button onclick="quickSearch('Canva')">Canva</button><button onclick="quickSearch('SEO')">SEO</button><button onclick="quickSearch('CRM')">CRM</button></div>
<div class="hero-cta"><a class="btn big" href="#products">Browse All Products →</a><a class="btn big light" href="#categories">Explore Categories</a></div>
<div class="stats"><div><strong>43</strong><span>curated products</span></div><div><strong>6</strong><span>categories</span></div><div><strong>100%</strong><span>official sellers</span></div></div></div>
<div class="hero-card"><img class="hero-pic" src="/images/openai.svg" alt="ChatGPT Plus product image" width="68" height="68" fetchpriority="high" decoding="async"><h3>⭐ Editor's Pick</h3><p class="hp-name">ChatGPT Plus</p><p>AI writing, coding &amp; research — from $20/month.</p><a class="btn buy" href="https://openai.com/chatgpt/" target="_blank" rel="sponsored nofollow noopener" data-track="buy-now" data-product="ChatGPT Plus" data-category="AI Tools" data-price="$20/month">Buy Now →</a><p class="hp-note">Also loved: Notion, Canva Pro &amp; Semrush.</p></div></div></section>
<section class="hero-trust"><div class="wrap">✓ Prices checked December 2026 &nbsp;•&nbsp; Ratings are our editors' opinion, labeled as such &nbsp;•&nbsp; <a href="/affiliate-disclosure"><strong>How we earn commission</strong></a></div></section>
<section class="wrap" id="categories"><h2>Shop by category</h2><p class="sub">Pick a category to see full comparisons, or filter the list below.</p><div class="cats">{cat_cards}</div></section>
<section class="wrap" id="featured"><h2>✦ Featured products</h2><p class="sub">Four tools we'd shortlist first for most small teams.</p><div class="grid">{''.join(card(p) for p in featured)}</div></section>
<section class="wrap" id="popular"><h2>🔥 Popular right now</h2><p class="sub">Frequently compared by our readers.</p><div class="grid">{''.join(card(p) for p in popular)}</div></section>
<section class="wrap" id="products"><h2>All products</h2><p class="sub">Filter by category, or open a product page for alternatives and FAQs. Prices can change, so confirm on the seller's site.</p><div class="chips">{chips}</div><div class="grid">{''.join(card(p) for p in PRODUCTS)}</div><p class="no-results" id="no-results">No products match your search — try a different keyword or category.</p></section>
<section class="wrap" id="latest-posts"><h2>📝 Latest from the blog</h2><p class="sub">Guides written for people buying software, not for other marketers.</p><div class="blog-grid">
<a class="post-card" href="/blog/zapier-alternatives"><img src="/images/make.svg" alt="Best Zapier alternatives in 2026"><div><span class="post-cat">Developer Tools</span><h3><strong>Best Zapier Alternatives in 2026</strong></h3><p>Make, n8n, IFTTT and native automations compared — which one cuts your automation bill without breaking your workflows?</p><span class="post-meta">12 Dec 2026 • 7 min read</span></div></a>
<a class="post-card" href="/blog/hubspot-alternatives-small-business"><img src="/images/pipedrive.svg" alt="Best HubSpot alternatives for small business"><div><span class="post-cat">Business &amp; CRM</span><h3><strong>Best HubSpot Alternatives for Small Business in 2026</strong></h3><p>HubSpot is excellent, but its paid tiers climb fast. Six alternatives worth a look, depending on whether you need sales, email, projects or support.</p><span class="post-meta">11 Dec 2026 • 7 min read</span></div></a>
<a class="post-card" href="/blog/notion-vs-obsidian"><img src="/images/obsidian.svg" alt="Notion vs Obsidian comparison"><div><span class="post-cat">Productivity</span><h3><strong>Notion vs Obsidian: Which Notes App Wins in 2026?</strong></h3><p>Notion is a team workspace. Obsidian is a private notebook you own. Here is how to choose without paying for the wrong one.</p><span class="post-meta">11 Dec 2026 • 7 min read</span></div></a>
</div><p style="text-align:center;margin-top:22px"><a class="btn big" href="/blog">Read All Blog Posts →</a></p></section>
<section class="wrap trust"><h2>Why shop with SaaSChoice?</h2><p class="sub">Not sure where to start? Read our <a href="/blog"><strong>SaaSChoice blog</strong></a> — practical guides like the <a href="/blog/best-ai-tools-small-business-2026"><strong>best AI tools for small business</strong></a> and the <a href="/blog/best-crm-software-small-business"><strong>best CRM software for small business</strong></a> — or learn more on our <a href="/about"><strong>About Us</strong></a> page.</p><div class="trust-grid"><div><h3>✓ Official sellers only</h3><p>Buy Now takes you to the real product website — never a fake checkout.</p></div><div><h3>✓ Prices, labeled</h3><p>Every price says 'from' because plans differ. We show the starting point, not a teaser discount.</p></div><div><h3>✓ No extra cost to you</h3><p>If we earn a commission, the seller pays it — your price stays the same.</p></div></div></section>'''
open(os.path.join(OUT,"index.html"),"w").write(page("Best SaaS, AI Tools & Digital Products — Compare & Buy","Compare the best SaaS, AI tools and digital products — ChatGPT, Notion, Canva, Semrush, HubSpot and more. Buy from official sellers.",home,"index.html",schema=[breadcrumb([("Home","/")])]))

def simple(title,desc,body,active):
    return page(title,desc,f'<main class="wrap prose">{body}</main>',active)

about = '''<h1>About Us</h1><p><strong>SaaSChoice.shop</strong> is a curated marketplace for software. We started in 2026 with a simple frustration: finding the right SaaS tool meant opening twenty tabs, comparing confusing pricing pages, and wondering which reviews to trust.</p>
<p>So we built the comparison we kept wishing existed: starting prices up front, the features that matter, and a direct link to the seller. No pretend checkout, and no review scores we made up.</p>
<h2>How we make money</h2><p>When you click Buy Now and purchase from the official seller, we may earn a commission through an affiliate programme. That commission is paid by the seller and never increases the price you pay. Read our full <a href="/affiliate-disclosure"><strong>Affiliate Disclosure</strong></a>.</p>
<h2>How we choose products</h2><ul><li>We only list established products from reputable companies.</li><li>We show starting prices and label them clearly.</li><li>We never invent reviews, ratings or discounts.</li><li>We update prices and links regularly — always confirm the final price on the seller's site.</li></ul>
<p>New here? Start with our <a href="/blog"><strong>SaaSChoice blog</strong></a> — for example the <a href="/blog/best-ai-tools-small-business-2026"><strong>best AI tools for small business</strong></a> guide — browse <a href="/#products"><strong>all products</strong></a>, or <a href="/contact"><strong>contact us</strong></a> with a suggestion.</p>
<h2>What we are not</h2><p>We do not sell software ourselves, process payments, or provide customer support for the products listed. After you click Buy Now, your purchase, account and support are handled by the official seller. Contact us any time with feedback or a product suggestion — we read every message.</p>'''
open(os.path.join(OUT,"about.html"),"w").write(simple("About Us","About SaaSChoice.shop — a curated marketplace for SaaS, AI tools and digital products.",about,"about.html"))

contact = '''<h1>Contact Us</h1><p>Questions, feedback or a product you'd like us to list? Send us a message — we usually reply within 2 business days.</p>
<form id="contact-form" action="https://formsubmit.co/ajax/gleathertex@gmail.com" method="POST"><input type="hidden" name="_subject" value="New message from SaaSChoice.shop"><input type="hidden" name="_template" value="table"><input type="hidden" name="_captcha" value="false"><label>Your name<input required name="name" placeholder="Your name"></label><label>Your email<input required type="email" name="email" placeholder="you@example.com"></label><label>Subject<select name="subject"><option>General question</option><option>Product suggestion</option><option>Report a broken link</option><option>Business / partnership</option></select></label><label>Message<textarea required name="message" rows="6" placeholder="How can we help?"></textarea></label><button class="btn buy" type="submit">Send Message →</button></form>
<p id="form-ok" style="display:none;background:#dcfce7;border:1px solid #86efac;padding:14px;border-radius:10px;margin-top:16px">✅ Thank you! Your message has been sent. We will get back to you soon.</p>
<p id="form-err" style="display:none;background:#fee2e2;border:1px solid #fca5a5;padding:14px;border-radius:10px;margin-top:16px">⚠️ Sorry — your message could not be sent. Please email us directly at <a href="mailto:hello@saaschoice.shop">hello@saaschoice.shop</a>.</p>
<p>Before you write, you may find the answer in our <a href="/blog"><strong>SaaSChoice blog</strong></a> or on our <a href="/about"><strong>About Us</strong></a> page.</p>
<p>You can also reach us by email: <a href="mailto:hello@saaschoice.shop">hello@saaschoice.shop</a></p>'''
open(os.path.join(OUT,"contact.html"),"w").write(simple("Contact Us","Contact SaaSChoice.shop — questions, feedback and product suggestions.",contact,"contact.html"))

privacy = '''<h1>Privacy Policy</h1><p><em>Last updated: 10 December 2026.</em></p>
<h2>What we collect</h2><p>We do not run user accounts and we do not sell software, so we do not collect payment details. If you use our contact form, we receive the name, email and message you send, and use them only to reply to you.</p>
<h2>Cookies &amp; analytics</h2><p>We may use privacy-friendly analytics and advertising cookies (for example Google AdSense) to understand which pages are popular and to show relevant ads. You can disable cookies in your browser settings at any time.</p>
<h2>Third-party links</h2><p>Buy Now buttons link to official seller websites. Those sites have their own privacy policies and are not covered by this policy. We recommend reading their policies before you buy.</p>
<h2>Your rights</h2><p>You may ask us to delete any message you sent us by emailing hello@saaschoice.shop. We will never sell your personal information.</p>
<h2>Related</h2><p>See also: our <a href="/blog"><strong>SaaSChoice blog</strong></a>, our <a href="/about"><strong>About Us</strong></a> page, and <a href="/contact"><strong>contact us</strong></a> if you have a question.</p>
<h2>Contact</h2><p>Questions about this policy: hello@saaschoice.shop</p>'''
open(os.path.join(OUT,"privacy.html"),"w").write(simple("Privacy Policy","Privacy Policy for SaaSChoice.shop.",privacy,"privacy.html"))

terms = '''<h1>Terms &amp; Conditions</h1><p><em>Last updated: 10 December 2026.</em></p>
<h2>What this site is</h2><p>SaaSChoice.shop is an affiliate marketplace. We display products from other companies and link to their official websites. We do not sell, deliver or support those products, and we do not process payments.</p>
<h2>Prices</h2><p>Prices shown are the sellers' public starting prices at the time of writing and may change without notice. Always confirm the final price, terms and refund policy on the official seller's website before buying.</p>
<h2>Accuracy</h2><p>We work hard to keep listings accurate, but we do not guarantee that product details, prices or availability are error-free. The seller's website is the authoritative source.</p>
<h2>Liability</h2><p>Your purchase is a contract between you and the seller. We are not liable for the quality, performance or support of any product listed, or for any loss arising from its use.</p>
<h2>Related</h2><p>See also: our <a href="/blog"><strong>SaaSChoice blog</strong></a>, our <a href="/about"><strong>About Us</strong></a> page, and <a href="/contact"><strong>contact us</strong></a> if you have a question.</p>
<h2>Changes</h2><p>We may update these terms at any time. Continued use of the site after a change means you accept the new terms.</p>'''
open(os.path.join(OUT,"terms.html"),"w").write(simple("Terms & Conditions","Terms & Conditions for SaaSChoice.shop.",terms,"terms.html"))

aff = '''<h1>Affiliate Disclosure</h1><p><em>Last updated: 10 December 2026.</em></p>
<p>SaaSChoice.shop is a participant in affiliate marketing programmes. When you click a <strong>Buy Now</strong> button and make a purchase on the official seller's website, we may earn a commission — at <strong>no extra cost to you</strong>.</p>
<p>Our affiliate relationships do not influence which products we list or how we describe them. We only list products from established, reputable companies, and we label prices as starting prices. Some Buy Now links currently point directly to the official product site while our affiliate programme enrolments are being set up; affiliate tracking IDs will be added to those links as each programme approves us, without changing your price.</p>
<p>Thank you for supporting the site by using our links — it helps us keep the comparisons free for everyone.</p>
<p>Related: read our <a href="/blog"><strong>SaaSChoice blog</strong></a>, learn more on our <a href="/about"><strong>About Us</strong></a> page, or <a href="/contact"><strong>contact us</strong></a>.</p>'''
open(os.path.join(OUT,"affiliate-disclosure.html"),"w").write(simple("Affiliate Disclosure","Affiliate Disclosure for SaaSChoice.shop — how we earn commission.",aff,"affiliate-disclosure.html"))


# --- category & product detail pages ---
os.makedirs(os.path.join(OUT,"category"),exist_ok=True)
os.makedirs(os.path.join(OUT,"product"),exist_ok=True)
for c in CATS:
    items=[p for p in PRODUCTS if p[1]==c]
    guide_url,guide_label=CAT_GUIDE[c]
    other="".join(f'<li><a href="/category/{CAT_SLUG[o]}">{o}</a></li>' for o in CATS if o!=c)
    body=f'''<main class="wrap"><nav class="breadcrumb"><a href="/">Home</a> › <span>{c}</span></nav>
    <h1>Best {c} Software Compared</h1><p class="sub">{CAT_INTRO[c]}</p>
    <p>Start with our guide: <a href="{guide_url}"><strong>{guide_label}</strong></a>. Here are the {len(items)} {c} tools we currently list. Open View Details for alternatives and FAQs, or use Buy Now to go to the seller.</p>
    <div class="grid">{"".join(card(p) for p in items)}</div>
    <section class="prose"><h2>How to choose {c} software</h2><p>{CAT_HOW[c]}</p><p>Our ratings are our editors' judgment, labeled on every card. We don't publish invented user reviews or review counts.</p>
    <h2>Other categories</h2><ul>{other}</ul><p>Read practical buying guides on the <a href="/blog"><strong>SaaSChoice blog</strong></a>.</p></section></main>'''
    open(os.path.join(OUT,"category",CAT_SLUG[c]+".html"),"w").write(page(f"Best {c} Software Compared",CAT_INTRO[c][:155],body,f"category/{CAT_SLUG[c]}.html",schema=[breadcrumb([("Home","/"),(c,f"/category/{CAT_SLUG[c]}")]),itemlist(f"Best {c} software",[(p[0],"/product/"+product_slug(p)) for p in items])]))
for p in PRODUCTS:
    name,cat,price,note,url,dom,mono,color,tag,desc,feats,img=p
    rating,bestfor,pros=EDITOR[name]
    alts=[q for q in PRODUCTS if q[1]==cat and q[0]!=name][:4]
    fl="".join(f"<li>{f}</li>" for f in feats.split("|")); pl="".join(f"<li>{x}</li>" for x in pros.split("|"))
    amt,cur=price_schema(p)
    faqs=[(f"How much does {name} cost?",f"{name} starts at {price}{note} on the official site at the time of writing. Always confirm the current price and plan limits before buying."),
          (f"Who is {name} best for?",f"Our editors rate {name} {rating}/5 and recommend it for: {bestfor}."),
          (f"Where do I buy {name}?",f"Use the Buy Now button on this page to go to the official {name} website. SaaSChoice.shop does not process payments; your purchase and support are handled by the official seller.")]
    faq_html="".join(f"<h3>{q}</h3><p>{a}</p>" for q,a in faqs)
    body=f'''<main class="wrap"><nav class="breadcrumb"><a href="/">Home</a> › <a href="/category/{CAT_SLUG[cat]}">{cat}</a> › <span>{name}</span></nav>
    <section class="prose"><img class="post-hero-img" src="{img}" alt="{name} product image" width="96" height="96" fetchpriority="high" decoding="async">
    <p><span class="post-cat">{tag}</span> • {cat}</p><h1>{name} — Price, Features &amp; Alternatives</h1>
    <div class="rating"><span class="stars">{stars(rating)}</span><strong>{rating}/5</strong><span>Editor's rating (our editors' judgement, not user reviews)</span></div>
    <p class="bestfor">Best for: <b>{bestfor}</b></p><p>{desc}</p>
    <div class="price"><strong>From {price}</strong><span>{note}</span></div>
    <p class="price-note">Starting price shown by the official seller — check the official site for current offers and plan limits.</p>
    <p><a class="btn buy" href="{url}" target="_blank" rel="sponsored nofollow noopener" data-track="buy-now" data-product="{name}" data-category="{cat}">Buy Now →</a>
    <a class="btn ghost" href="{url}" target="_blank" rel="nofollow noopener" data-track="official-site" data-product="{name}" data-category="{cat}">Visit Official Site</a></p>
    <h2>Pros</h2><ul>{pl}</ul><h2>Key features</h2><ul>{fl}</ul>
    <h2>Frequently asked questions</h2><div class="faq">{faq_html}</div>
    <p>Compare more options in <a href="/category/{CAT_SLUG[cat]}"><strong>{cat}</strong></a> or read our <a href="{CAT_GUIDE[cat][0]}"><strong>{CAT_GUIDE[cat][1]}</strong></a> guide. See how we earn commission in our <a href="/affiliate-disclosure"><strong>Affiliate Disclosure</strong></a>.</p></section>
    <section><h2>{name} alternatives in {cat}</h2><div class="grid">{"".join(card(q) for q in alts)}</div></section></main>'''
    schema=[breadcrumb([("Home","/"),(cat,f"/category/{CAT_SLUG[cat]}"),(name,f"/product/{product_slug(p)}")]),
      {"@context":"https://schema.org","@type":"Product","name":name,"description":desc,"category":cat,"image":"https://saaschoice.shop"+img,"url":f"https://saaschoice.shop/product/{product_slug(p)}","offers":{"@type":"Offer","price":amt,"priceCurrency":cur,"url":url}},
      {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faqs]}]
    open(os.path.join(OUT,"product",product_slug(p)+".html"),"w").write(page(f"{name} Price, Features & Alternatives",f"{name} from {price}{note} — editor rating {rating}/5, pros, key features, FAQs and alternatives. Buy from the official seller.",body,f"product/{product_slug(p)}.html",schema=schema))

# sitemap + robots + README
pages = ["","about","contact","privacy","terms","affiliate-disclosure"]+[f"category/{CAT_SLUG[c]}" for c in CATS]+[f"product/{product_slug(p)}" for p in PRODUCTS]
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f'  <url><loc>https://saaschoice.shop/{p}</loc><lastmod>2026-12-14</lastmod><changefreq>weekly</changefreq><priority>{"1.0" if p=="" else "0.8"}</priority></url>\n' for p in pages) + '</urlset>\n'
open(os.path.join(OUT,"sitemap.xml"),"w").write(sm)
# LIVE ON GOOGLE (user instruction 2026-12-10): allow all bots, advertise sitemap.
open(os.path.join(OUT,"robots.txt"),"w").write("User-agent: *\nAllow: /\nSitemap: https://saaschoice.shop/sitemap.xml\n")
open(os.path.join(OUT,"README.md"),"w").write("""# SaaSChoice.shop
Premium affiliate marketplace for SaaS, AI tools and digital products. Static site (HTML/CSS/JS), deployed on Vercel from GitHub.

## Affiliate links — IMPORTANT
Buy Now buttons currently link directly to each product's OFFICIAL site (no affiliate IDs yet — the owner has no affiliate IDs yet).
To monetise: enrol in each seller's affiliate programme (e.g. Notion, Canva, Semrush, HubSpot, Systeme.io, Shopify) and replace the `href` in `index.html` with your tracked affiliate URL. Do NOT invent affiliate IDs.

## Products (43)
AI Tools: ChatGPT Plus, Jasper AI, Midjourney, Grammarly, Claude, Perplexity
Productivity: Notion, Todoist, Slack, Monday.com, Asana, ClickUp, Trello, Calendly
Marketing & SEO: Semrush, Systeme.io, Mailchimp, Ahrefs, Buffer, Typeform
Design: Canva Pro, Adobe Creative Cloud, Figma, Wix, Squarespace, Miro
Business & CRM: HubSpot, Zoom Workplace, Shopify, Zendesk, FreshBooks, QuickBooks Online, Google Workspace, Pipedrive
Developer Tools: GitHub Copilot, Hostinger, Zapier, Airtable, Linear, Vercel, Make, n8n, IFTTT

## Deploy
- GitHub: Sohail5562/saaschoice-shop
- Vercel: linked Git project, auto-deploys on push to main
- Custom domain: saaschoice.shop — add in Vercel, then set DNS at Spaceship (see Vercel domain panel for A 76.76.21.21 / CNAME cname.vercel-dns.com)
""")
print(f"Wrote {len(PRODUCTS)} products, {len(pages)} pages")
