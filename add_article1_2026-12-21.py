import re

def monogram(path, letters, color, title):
    open(path,'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 128 128" role="img"><title>{title}</title><rect width="128" height="128" rx="24" fill="{color}"/><text x="64" y="82" font-family="Arial, sans-serif" font-size="44" font-weight="700" fill="#ffffff" text-anchor="middle">{letters}</text></svg>')

monogram('images/pabbly-connect.svg','Pb','#0f766e','Pabbly Connect')
monogram('images/activepieces.svg','Ap','#7c3aed','Activepieces')
monogram('images/bardeen.svg','Ba','#111827','Bardeen')
monogram('images/integrately.svg','In','#2563eb','Integrately')

# --- product updates in build_site.py: IFTTT price fix + 2 new products ---
s = open('build_site.py').read()
if '"Pabbly Connect"' not in s:
    s = s.replace('("IFTTT","Developer Tools","$4.99","/month"',
                  '("IFTTT","Developer Tools","$2.99","/month Starter; $2.09 billed annually"')
    anchor = ' (\"Obsidian\",\"Productivity\"'
    new = (' ("Pabbly Connect","Developer Tools","$16","/month billed annually","https://www.pabbly.com/connect/","pabbly.com","Pb","#0f766e","Automation","Connect 2,000+ apps with multi-step workflows, routers and formatters — triggers and internal steps do not count as tasks.","10,000 tasks on Standard|Triggers & internal steps free|Multi-step workflows & routers|Free plan with 100 tasks","/images/pabbly-connect.svg"),\n'
           ' ("Activepieces","Developer Tools","$16","/month billed annually","https://www.activepieces.com/","activepieces.com","Ap","#7c3aed","Open Automation","Open-source workflow automation you can use in the cloud or self-host, billed per run rather than per step.","1,000 free credits a month|10,000 credits on Plus|Self-host option|AI agents & 700+ pieces","/images/activepieces.svg"),\n')
    assert anchor in s
    s = s.replace(anchor, new + anchor, 1)
    s = s.replace(' "IFTTT": (4.5, "Simple personal automations"',
                  ' "Pabbly Connect": (4.5, "High task volume on a budget", "Triggers and internal steps are free|10,000 tasks on Standard|Multi-step workflows included"),\n'
                  ' "Activepieces": (4.6, "Open-source automation", "Billed per run, not per step|Free self-host option|1,000 free credits a month"),\n'
                  ' "IFTTT": (4.5, "Simple personal automations"', 1)
    s = s.replace(' "IFTTT": ("Free Plan","Free plan with 1,000 credits a month and unlimited Applets; checks run hourly."),',
                  ' "IFTTT": ("Free Plan","Free plan with 1,000 credits a month and unlimited Applets; checks run hourly."),\n'
                  ' "Pabbly Connect": ("Free Plan","Free plan with 100 tasks a month; triggers and internal steps do not count as tasks."),\n'
                  ' "Activepieces": ("Free Plan","Free plan with 1,000 credits a month and no card required; a self-hosted edition is also available."),', 1)
    open('build_site.py','w').write(s)
    print('build_site updated')
else:
    print('products already present')

svg = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 600"><rect width="1200" height="600" fill="#1e1b4b"/><circle cx="1100" cy="40" r="200" fill="#f97316"/><circle cx="40" cy="580" r="190" fill="#0f766e"/><rect x="70" y="70" width="700" height="460" rx="28" fill="#ffffff"/><text x="420" y="138" font-family="Arial,sans-serif" font-size="36" font-weight="700" fill="#101828" text-anchor="middle">Best Automation Tools</text><text x="420" y="176" font-family="Arial,sans-serif" font-size="24" fill="#475467" text-anchor="middle">8 Picks to Buy — Start Free Today</text><g font-family="Arial,sans-serif" font-size="28" font-weight="700"><rect x="115" y="205" width="610" height="60" rx="14" fill="#ede9fe"/><text x="140" y="244" fill="#5b21b6">Make</text><text x="700" y="244" fill="#5b21b6" text-anchor="end">$9/month yearly</text><rect x="115" y="282" width="610" height="60" rx="14" fill="#ffedd5"/><text x="140" y="321" fill="#9a3412">Zapier</text><text x="700" y="321" fill="#9a3412" text-anchor="end">$19.99/month yearly</text><rect x="115" y="359" width="610" height="60" rx="14" fill="#ccfbf1"/><text x="140" y="398" fill="#115e59">Pabbly Connect</text><text x="700" y="398" fill="#115e59" text-anchor="end">$16/month yearly</text><rect x="115" y="436" width="610" height="60" rx="14" fill="#e0e7ff"/><text x="140" y="475" fill="#3730a3">IFTTT</text><text x="700" y="475" fill="#3730a3" text-anchor="end">$2.99/month</text></g><g font-family="Arial,sans-serif" font-size="26" font-weight="700" fill="#ffffff"><text x="860" y="250">Save</text><text x="860" y="290">hours</text><text x="860" y="330">every</text><text x="860" y="370">week</text></g><text x="860" y="470" font-family="Arial,sans-serif" font-size="22" fill="#fed7aa">SaaSChoice.shop</text></svg>'''
open('images/best-automation-tools-small-business.svg','w').write(svg)

# name, slug-or-None, img, price, free, bestfor, rating, url, desc, pros, cons
tools = [
 ("Make","make","make.svg","Core $9/month billed annually ($10.59 monthly) for 10,000 credits","Free, 1,000 credits/month, 2 active scenarios","Best value automation to buy first","4.6/5","https://www.make.com/",
  "Make is the best automation tool to buy first for most small businesses: the visual builder shows every step of a workflow, and Core gives you 10,000 credits a month for $9 billed annually. One credit is one module run, so a four-step workflow costs about four credits each time it runs. Start free today with 1,000 credits, build one real workflow, and count your credits for a week before you pay.",
  "Cheapest strong paid plan here, clear visual builder, and unlimited active scenarios once you pay.",
  "Credits burn faster than new users expect on big syncs, and the free plan allows only two active scenarios."),
 ("Zapier","zapier","zapier.svg","Professional $19.99/month billed annually ($29.99 monthly) for 750 tasks","Free, 100 tasks/month, two-step Zaps only","Widest app library, easiest setup","4.7/5","https://zapier.com/",
  "Zapier is the automation tool to buy when your apps are unusual: it connects 9,000+ apps, so the niche CRM, form tool or regional payment provider is most likely to be here. Professional starts at $19.99 a month billed annually for 750 tasks, and each action step that runs counts as a task. The free plan covers 100 tasks a month but only two-step Zaps, so use it to test one simple handoff.",
  "Largest app catalog, fastest setup for non-technical staff, and templates for common jobs.",
  "Task pricing climbs quickly: 2,000 tasks cost $49 a month billed annually, so busy workflows get expensive."),
 ("Pabbly Connect","pabbly-connect","pabbly-connect.svg","Standard $16/month billed annually ($19 monthly) for 10,000 tasks","Free, 100 tasks/month","High task volume on a flat budget","4.5/5","https://www.pabbly.com/connect/",
  "Pabbly Connect is the buy when volume matters more than polish: Standard is $16 a month billed annually for 10,000 tasks across 2,000+ apps, and triggers, filters, routers and formatters do not count as tasks. That counting rule makes multi-step workflows far cheaper than the headline comparison suggests. Start free with 100 tasks and test your busiest workflow first.",
  "Internal steps are free, unlimited workflows, and 10,000 tasks at a flat small-business price.",
  "Smaller app catalog than Zapier and a plainer interface, so check your exact apps before paying."),
 ("n8n","n8n","n8n.svg","Cloud Starter €20/month billed annually for 2,500 executions","Free self-hosted Community Edition; 14-day Cloud trial","Technical teams and AI workflows","4.6/5","https://n8n.io/",
  "n8n is the automation tool to buy when someone on the team is technical: it bills per workflow execution, not per step, and the self-hosted Community Edition is free if you run the server. Cloud Starter is €20 a month billed annually for 2,500 executions. Code steps and AI agent nodes make it strong for data work that no-code builders handle badly.",
  "Per-execution pricing, free self-hosting, and code steps when a workflow needs real logic.",
  "Self-hosting means you own updates, backups and security, and Cloud prices are in euros."),
 ("Activepieces","activepieces","activepieces.svg","Plus $16/month billed annually ($20 monthly) for 10,000 credits","Free, 1,000 credits/month, no card","Open-source automation, billed per run","4.6/5","https://www.activepieces.com/",
  "Activepieces is the open-source automation tool to buy when you want cloud ease with an exit route: Plus is $16 a month billed annually for 10,000 credits, one credit covers a whole flow run however many steps it has, and you can self-host instead. The free plan gives 1,000 credits a month with no card, so start free today and measure real runs.",
  "Per-run billing, self-host option, and a generous free plan for testing real workflows.",
  "Fewer integrations than Zapier, and the Team plan jumps to $200 a month monthly billing."),
 ("Bardeen",None,"bardeen.svg","Basic $10/month; Premium $50/month, annual billing saves 20%","Free, 100 credits/month","Browser and lead-sourcing automation","4.5/5","https://www.bardeen.ai/",
  "Bardeen is the buy when the work lives in browser tabs: it scrapes pages, enriches leads and pushes results into sheets and CRMs. Basic is $10 a month and Premium is $50, with 100 free credits every month to start. Scraper and AI rows cost one credit and enrichment rows cost three, so price your list size before you commit.",
  "Strong at web scraping and lead enrichment that app-to-app tools cannot reach.",
  "Credit costs vary by row type, and it is a specialist tool rather than a general workflow hub."),
 ("Integrately",None,"integrately.svg","Starter $19.99/month billed annually for 2,000 tasks","Free, 100 tasks/month, single-step","Ready-made one-click automations","4.4/5","https://integrately.com/",
  "Integrately is the automation tool to buy when you want ready-made recipes instead of building: pick a preset connection, connect two apps, and it runs. Starter is $19.99 a month billed annually for 2,000 tasks, and the free plan covers 100 tasks with single-step automations. It suits owners who value speed over flexibility.",
  "Fastest path from signup to a running automation, with clear preset recipes.",
  "Per-task billing and one user on Starter make team use and busy workflows costly."),
 ("IFTTT","ifttt","ifttt.svg","Starter $2.99/month ($2.09 billed annually) for 5,000 credits","Free, 1,000 credits/month, unlimited Applets","Simple routines and smart devices","4.5/5","https://ifttt.com/",
  "IFTTT is the cheapest automation tool to buy for simple routines: Starter is $2.99 a month for 5,000 credits, and the free plan includes unlimited Applets with 1,000 credits a month. It shines on notifications, social posting helpers and smart devices. For multi-step business workflows with branching and error handling, buy Make or Pabbly Connect above instead.",
  "Lowest paid price here, unlimited Applets, and excellent smart-device support.",
  "Simple trigger-action logic only, and free-plan checks run hourly rather than instantly."),
]

rows = "\n".join(f"<tr><td>{t[0]}</td><td>{t[3]}</td><td>{t[4]}</td><td>{t[5]}</td><td>{t[6]}</td></tr>" for t in tools)
sections = ""
for i,t in enumerate(tools,1):
    prod = f' See our <a href="/product/{t[1]}"><strong>{t[0]} price and free plan</strong></a> page before you buy.' if t[1] else ""
    sections += f'''
<h2>{i}. {t[0]} — {t[5].lower()}</h2>
<figure class="post-fig"><img class="post-inline-img" src="/images/{t[2]}" alt="{t[0]} logo" loading="lazy"><figcaption>{t[0]} — {t[3]}.</figcaption></figure>
<p><strong>Price:</strong> {t[3]}. <strong>Free plan:</strong> {t[4]}. <strong>Best for:</strong> {t[5]}.{prod} Start free or on the trial and upgrade only when a real limit blocks your team.</p>
<p>{t[8]}</p>
<p><strong>Pros:</strong> {t[9]}</p>
<p><strong>Cons:</strong> {t[10]}</p>
<p><a class="btn buy" href="{t[7]}">Try {t[0]} free / Buy now</a></p>'''

body = f'''<p>The best automation tools for small business in 2026 start free: Make is the best value to buy first, with 1,000 free credits a month and Core at $9 a month billed annually for 10,000 credits. Zapier connects 9,000+ apps from $19.99 a month, Pabbly Connect gives 10,000 tasks for $16, and IFTTT is the cheapest paid pick at $2.99 a month. Start free today, count your real runs for one week, then buy the plan that fits.</p>
<p>Automation only saves money when the billing unit matches your workload, so we ranked these eight tools by free-plan usefulness, cost at real volumes, app coverage and how fast a small team can launch. Browse our <a href="/category/developer-tools"><strong>Developer Tools and automation picks to buy</strong></a> and <a href="/free-tools"><strong>free tools and trials</strong></a>, then use the table below to shortlist two tools and test both free.</p>
<h2>Best automation tools for small business at a glance: prices and free plans</h2>
<table><tr><th>Tool</th><th>Price</th><th>Free plan</th><th>Best for</th><th>Rating</th></tr>
{rows}</table>
<p>Here is the volume math that matters: a four-step workflow running 500 times a month costs about 2,000 Make credits (inside Core at $9), about 2,000 Zapier tasks ($49 a month billed annually), 500 Activepieces credits (inside Plus at $16) and 500 n8n executions (inside Starter at €20). Same job, very different bill. Read our <a href="/blog/zapier-alternatives"><strong>best Zapier alternatives to buy</strong></a> guide for the full price ladder, and price your stack with our <a href="/tools/saas-cost-calculator"><strong>SaaS cost calculator</strong></a> before you commit to annual billing.</p>
{sections}
<h2>Which automation tool should your small business choose?</h2>
<p>Buy <a href="/product/make"><strong>Make</strong></a> first if budget matters and your apps are mainstream, <a href="/product/zapier"><strong>Zapier</strong></a> if an unusual app must connect, and <a href="/product/pabbly-connect"><strong>Pabbly Connect</strong></a> if task volume is high. Choose <a href="/product/n8n"><strong>n8n</strong></a> or <a href="/product/activepieces"><strong>Activepieces</strong></a> when you want self-hosting or per-run pricing, and <a href="/product/ifttt"><strong>IFTTT</strong></a> for simple routines. Pair automation with our <a href="/blog/best-productivity-tools-remote-teams"><strong>best productivity tools for remote teams</strong></a> and <a href="/blog/best-crm-for-startups"><strong>best CRM for startups</strong></a> guides so leads land in a system, not a spreadsheet, and use the <a href="/tool-finder"><strong>Tool Finder</strong></a> if your budget is still unclear.</p>
<h2>Common automation mistakes to avoid</h2>
<p>Do not buy annual billing before a free week shows your real task, credit or execution count. Do not automate a broken process: fix the steps on paper first, then build. Add an error alert to every money workflow, because a silent failure on invoices or lead alerts costs more than the subscription. Our <a href="/blog/best-email-marketing-software-small-business"><strong>best email marketing software for small business</strong></a> guide covers the follow-up side, and the <a href="/compare"><strong>compare tools</strong></a> page lines these prices up side by side.</p>
<h2>Frequently asked questions</h2>
<h3>What is the best automation tool for a small business?</h3>
<p>Make is the best automation tool to buy first for most small businesses: 1,000 free credits a month, then Core at $9 a month billed annually for 10,000 credits. Zapier from $19.99 a month is better only when you need its 9,000+ app library.</p>
<h3>Which automation tool is cheapest?</h3>
<p>IFTTT Starter at $2.99 a month is the cheapest paid plan, for simple routines. For real multi-step business workflows, Make Core at $9 a month billed annually is the cheapest strong pick.</p>
<h3>How much should a small business pay for automation?</h3>
<p>Most small businesses should pay $9 to $20 a month at the start: Make $9, Bardeen $10, Pabbly Connect and Activepieces $16, and Zapier or Integrately $19.99, all billed annually where noted. Pay more only when measured volume demands it.</p>
<h3>Can automation tools really save a small team time?</h3>
<p>Yes, when the job repeats daily: lead alerts, invoice reminders, data entry between apps and report updates. Measure one workflow for a week on a free plan; if it saves an hour a week, a $9 to $20 plan pays for itself.</p>
<h3>Is there a free automation tool with no card required?</h3>
<p>Yes. Make gives 1,000 free credits a month, Activepieces gives 1,000 free credits with no card, IFTTT gives 1,000 free credits with unlimited Applets, and Zapier, Pabbly Connect and Integrately each give 100 free tasks a month.</p>
<h2>How we chose these automation tools</h2>
<p>Methodology: starting prices, free-plan limits and billing units were checked on 21 December 2026 against vendor pricing pages and December 2026 pricing reports. Editor ratings are our judgment based on price, free-plan usefulness and fit for a small business, not user reviews, and we do not claim hands-on testing. Confirm the current price on the seller site before you buy, because credits, tasks and executions are counted differently by every tool.</p>'''

post = {
 'slug':'best-automation-tools-small-business',
 'title':'Best Automation Tools for Small Business 2026: 8 Picks From Free',
 'meta':'Best automation tools for small business in 2026: Make $9, Zapier $19.99, Pabbly $16, IFTTT $2.99. 8 tools to buy — start free today.',
 'category':'Developer Tools',
 'image':'/images/best-automation-tools-small-business.svg',
 'read':'10 min read',
 'date':'21 December 2026','date_short':'21 Dec 2026','updated':'21 December 2026',
 'excerpt':'Make is the best automation tool for small business to buy first: 1,000 free credits a month, Core $9 billed annually. Zapier is $19.99, Pabbly Connect $16 and IFTTT $2.99 — start free today.',
 'body':body,
}
src = open('build_blog.py').read()
assert 'best-automation-tools-small-business' not in src, 'already exists'
assert ' vs ' not in post['title'].lower()
src = src.replace('\nCOMMERCIAL = {', '\nPOSTS += [' + repr(post) + ']\n\nCOMMERCIAL = {', 1)
src = src.replace('_blog_lm={f"blog/{p[\'slug\']}":("2026-12-20" if p["slug"] in (',
                  '_blog_lm={f"blog/{p[\'slug\']}":("2026-12-21" if p["slug"] in ("best-automation-tools-small-business",) else "2026-12-20" if p["slug"] in (', 1)
open('build_blog.py','w').write(src)
links = len(re.findall(r'<a href="/[^"]+"><strong>', body))
print('bold internal links:', links, '| words:', len(re.sub(r'<[^>]+>',' ',body).split()))
