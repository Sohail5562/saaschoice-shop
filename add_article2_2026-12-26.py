import re, base64, io
from PIL import Image
src_img='images/media-generation-advanced-presentation-style-wi-0-a57b8c2f-80ed-4e23-9c09-f382c8398106.webp'
im=Image.open(src_img).convert('RGB').resize((1200,600))
buf=io.BytesIO(); im.save(buf,'JPEG',quality=82)
b64=base64.b64encode(buf.getvalue()).decode()
open('images/best-invoicing-tools.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 600" width="1200" height="600"><image href="data:image/jpeg;base64,{b64}" width="1200" height="600"/></svg>')
im.save('images/best-invoicing-tools.webp','WEBP',quality=82)

new_products=[
 ("Wave","wave","Wv","#2046f5","$0","Starter free; Pro $19/month or $190/year","https://www.waveapps.com/pricing","waveapps.com","Invoicing","Free invoicing and bookkeeping for micro businesses — unlimited invoices and estimates on Starter, Pro at $19 a month adds bank import and reminders.","Free Starter: unlimited invoices|Pro $19/month or $190/year|Bookkeeping included free|Card payments 2.9% + 60c","Free invoicing plus basic books","Unlimited invoices free|Bookkeeping in the same account|Pro is one flat $19","Free Plan","Starter is free with unlimited invoices, estimates and bookkeeping. Pro is $19/month or $190/year and adds automatic bank import, recurring billing and payment reminders. Card payments cost 2.9% + 60c per transaction."),
 ("Zoho Invoice","zoho-invoice","Zi","#e42527","$0","free forever; 500 invoices/year, 2 users","https://www.zoho.com/invoice/pricing/","zoho.com","Invoicing","Completely free invoicing from Zoho — recurring invoices, reminders and a client portal for up to 500 invoices a year, with no paid tier.","Free forever, no card|500 invoices a year, 2 users|Recurring invoices and reminders|Client portal included","Free invoicing for freelancers","$0 with reminders included|500 invoices a year free|Fits other Zoho apps","Free Plan","Zoho Invoice is free forever for 2 users and up to 500 invoices a year, with recurring invoices, auto-reminders and a client portal. Invoices carry Zoho branding and there is no paid tier to remove it."),
 ("Invoice Ninja","invoice-ninja","In","#1a1a2e","$14","/month Pro ($140/year); free up to 5 clients","https://invoiceninja.com/pricing/","invoiceninja.com","Invoicing","Low-cost invoicing with a self-host option — free for up to 5 clients with unlimited invoices, Pro at $14 a month removes client limits and branding.","Free up to 5 clients|Pro $14/month or $140/year|Unlimited invoices on free|Self-hosted option available","Invoicing you can grow or self-host","Cheapest paid upgrade at $14|Unlimited invoices free|Self-hosting keeps data yours","Free Plan","Free plan covers up to 5 clients with unlimited invoices, recurring invoices and time tracking. Pro is $14/month or $140/year for unlimited clients, no branding, auto-reminders and API access."),
]
site=open('build_site.py').read()
for name,slug,mono,color,price,note,url,domain,cat,desc,feats,best,pros,ftype,ftext in new_products:
    open(f'images/{slug}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 128 128" role="img"><title>{name}</title><rect width="128" height="128" rx="24" fill="{color}"/><text x="64" y="82" font-family="Arial, sans-serif" font-size="52" font-weight="700" fill="#ffffff" text-anchor="middle">{mono}</text></svg>')
    if f"'{name}'" in site or f'"{name}"' in site:
        print(name,'already present'); continue
    anchor="'/images/render.svg'),\n"
    assert anchor in site, 'product anchor'
    entry=f"'/images/render.svg'),\n ('{name}','Business & CRM','{price}','{note}','{url}','{domain}','{mono}','{color}','{cat}','{desc}','{feats}','/images/{slug}.svg'),\n"
    site=site.replace(anchor,entry,1)
    ed=" 'Render': (4.6,"
    assert ed in site
    site=site.replace(ed,f" '{name}': (4.5, '{best}', '{pros}'),\n"+ed,1)
    m=re.search(r" 'Evernote': \('Free Plan'.*\n\}",site)
    assert m, 'free anchor'
    site=site[:m.end()-2]+f" '{name}': ('{ftype}','{ftext}'),\n}}"+site[m.end():]
    print(name,'added')
open('build_site.py','w').write(site)

tools=[
 ("Wave","wave","wave.svg","Starter $0; Pro $19/month or $190/year","Free Starter: unlimited invoices and estimates, plus bookkeeping","Best invoicing tool to start free with books included","4.5/5","https://www.waveapps.com/pricing",
  "Wave is the invoicing tool to start with when you want invoices and basic books in one free account. Starter costs $0 with unlimited invoices and estimates, so a freelancer sending 40 invoices a month pays nothing for the software and only pays 2.9% plus 60 cents when a client pays by card. Pro at $19 a month or $190 a year adds automatic bank import, recurring billing and payment reminders — the three things that save real hours once billing is weekly. Start free today, send this month's real invoices, and buy Pro only when chasing late payments starts eating your Fridays.",
  "Unlimited invoices free, bookkeeping included, one flat Pro price with no per-user fee.",
  "Bank import and reminders sit behind Pro, and Wave serves US and Canada businesses best."),
 ("Zoho Invoice","zoho-invoice","zoho-invoice.svg","$0 free forever; no paid tier","Free forever: 2 users, 3 projects, 500 invoices a year","Best free invoicing tool to buy into at $0","4.5/5","https://www.zoho.com/invoice/pricing/",
  "Zoho Invoice is the buy at $0 when you send fewer than 500 invoices a year — about 41 a month — and want features rivals charge for. Recurring invoices, automatic reminders and a client portal are all included free, which suits a consultant billing the same five clients every month. The limits are clear: 2 users, 3 projects and Zoho branding on invoices that no paid tier removes. Start free today, run a full billing cycle, and only move when the 500-invoice cap or the branding starts to matter.",
  "Truly free with reminders and recurring billing, generous 500-invoice yearly cap, no card needed.",
  "Zoho branding stays on invoices, and there is no paid upgrade path inside the product."),
 ("Invoice Ninja","invoice-ninja","invoice-ninja.svg","Pro $14/month or $140/year; Enterprise $18/month","Free plan: up to 5 clients, unlimited invoices","Best invoicing tool to buy for a cheap paid upgrade","4.6/5","https://invoiceninja.com/pricing/",
  "Invoice Ninja is the buy when you want the cheapest clean upgrade from free. The free plan covers up to 5 clients with unlimited invoices, recurring invoices and time tracking, so a new freelancer can bill real clients today at $0. Pro at $14 a month or $140 a year removes the client cap and the branding and adds auto-reminders and API access — less than FreshBooks Lite and Wave Pro. There is also a self-hosted version if keeping invoice data on your own server matters. Start free today, then buy Pro yearly once client number six arrives.",
  "Lowest paid price here at $14, unlimited invoices even on free, self-host option.",
  "Free plan stops at 5 clients, and it is invoicing only — you still need separate books."),
 ("FreshBooks","freshbooks","freshbooks.svg","Lite $23/month for 5 billable clients; Plus $43 for 50; Premium $70 unlimited","30-day free trial; no permanent free plan","Best invoicing tool to buy for billing time and projects","4.6/5","https://www.freshbooks.com/pricing",
  "FreshBooks is the buy when your invoices come from tracked time and client projects, not just a price list. Lite at $23 a month covers 5 billable clients with unlimited invoices, estimates, expense and time tracking and late-payment reminders, so a designer billing five retainers gets one clean client portal. Plus at $43 a month raises the cap to 50 clients and adds proposals, retainers and bank reconciliation; Premium at $70 removes the client cap. Extra team members cost $11 a month each, so count seats before you commit. Start the 30-day free trial on real client work, then buy Lite or Plus yearly — annual billing is 10% less.",
  "Polished client experience, time tracking built into invoices, proposals and retainers on Plus.",
  "No free plan, Lite caps at 5 billable clients, and team members cost $11 each."),
 ("Xero","xero","xero.svg","Early $27/month; Growing $59; Established $97 (US)","Free trial; no permanent free plan","Best invoicing tool to buy for teams with flat pricing","4.6/5","https://www.xero.com/us/pricing-plans/",
  "Xero is the buy when several people need to invoice and you refuse per-user fees. Early at $27 a month allows 20 invoices and 5 bills a month with unlimited users, which suits a small team where the owner, a bookkeeper and an accountant all log in. Growing at $59 a month removes the invoice cap for busier businesses, and Established at $97 adds multi-currency and project tools. A ten-person team pays the same flat $59 that a two-person team pays — compare that with per-seat tools before renewing. Use the free trial with your real chart of accounts, then buy Growing when invoices pass 20 a month.",
  "Unlimited users on every plan, clean bank reconciliation, flat pricing as the team grows.",
  "Early caps at 20 invoices a month, so most growing businesses land on the $59 plan."),
 ("QuickBooks Online","quickbooks-online","quickbooks.svg","Simple Start $38/month for 1 user; Essentials $85 for 3; Plus $140 for 5","Free plan: 1 user, 2 invoices a month; 30-day trial on paid plans","Best invoicing tool to buy when your accountant asks for it","4.6/5","https://quickbooks.intuit.com/pricing/",
  "QuickBooks Online is the buy when your accountant, bank or payroll already runs on it and switching would cost more than the subscription. The free plan covers 1 user and 2 invoices a month for testing, Simple Start at $38 a month gives 1 user unlimited invoicing and expense tracking, and Essentials at $85 covers 3 users with bill management. It is the most expensive entry here, so buy it for the accounting depth and accountant access, not for invoicing alone. Start free or on the trial, send real invoices, then buy Simple Start yearly only if your accountant confirms it is the right ledger.",
  "Name every US accountant knows, deep accounting and payroll options, free tier to test.",
  "Highest starting price here, user caps per plan, and invoicing alone does not justify $38."),
]
rows="\n".join(f"<tr><td>{t[0]}</td><td>{t[3]}</td><td>{t[4]}</td><td>{t[5]}</td><td>{t[6]}</td></tr>" for t in tools)
sections=""
for i,t in enumerate(tools,1):
    sections+=f'''
<h2>{i}. {t[0]} — {t[5].lower()}</h2>
<figure class="post-fig"><img class="post-inline-img" src="/images/{t[2]}" alt="{t[0]} logo" loading="lazy"><figcaption>{t[0]} — {t[3]}.</figcaption></figure>
<p><strong>Price:</strong> {t[3]}. <strong>Free plan:</strong> {t[4]}. <strong>Best for:</strong> {t[5]}. See our <a href="/product/{t[1]}"><strong>{t[0]} price and free plan</strong></a> page before you buy, and start free or on the trial first.</p>
<p>{t[8]}</p>
<p><strong>Pros:</strong> {t[9]}</p>
<p><strong>Cons:</strong> {t[10]}</p>
<p><a class="btn buy" href="/product/{t[1]}">Try {t[0]} free / Buy now</a></p>'''

sources=" • ".join(f'<a href="{t[7]}" rel="sponsored nofollow">{t[0]} pricing</a>' for t in tools)
body=f'''<p>The best invoicing tools to buy in 2026 start free: Wave Starter and Zoho Invoice cost $0, Invoice Ninja Pro is $14 a month, and FreshBooks Lite is $23 a month for freelancers who bill time. Start free today where a free plan exists, send real invoices for one billing cycle, then buy the tool that matches your client count.</p>
<p>Invoicing tools charge in four ways: per client, per invoice, per user, or flat. Counting wrong is how a free tool becomes a $70 monthly bill. We ranked these six by starting price, free-plan usefulness and fit for freelancers, service businesses and small teams. Browse our <a href="/category/business-crm"><strong>business and CRM tools to buy</strong></a> and <a href="/free-tools"><strong>free tools and trials</strong></a>, shortlist two from the table, and bill the same client through both before paying.</p>
<h2>Best invoicing tools to buy at a glance: prices and free plans</h2>
<table><tr><th>Tool</th><th>Price</th><th>Free plan</th><th>Best for</th><th>Rating</th></tr>
{rows}</table>
<p>Here is the honest budget math. A freelancer with five clients or fewer can stay at $0 on Invoice Ninja free or Zoho Invoice, and Wave free removes the invoice cap entirely. The first paid step worth taking is Invoice Ninja Pro at $14 a month or Wave Pro at $19 for bank import and reminders. FreshBooks Lite at $23 suits five billable clients, but Plus at $43 is where most growing freelancers land. Xero Growing at $59 flat beats per-seat pricing once a team invoices together, while QuickBooks Simple Start at $38 earns its place through accountant access. Price the full stack with our <a href="/tools/saas-cost-calculator"><strong>SaaS cost calculator</strong></a>, manage the clients behind the invoices with our <a href="/blog/best-crm-software-small-business"><strong>best CRM software for small business</strong></a> picks, and get contracts signed first with our <a href="/blog/best-e-signature-tools"><strong>best e-signature tools</strong></a> guide.</p>
{sections}
<h2>Which invoicing tool should you choose?</h2>
<p>Start free with <a href="/product/wave"><strong>Wave</strong></a> for unlimited invoices plus books, or <a href="/product/zoho-invoice"><strong>Zoho Invoice</strong></a> for free reminders under 500 invoices a year. Buy <a href="/product/invoice-ninja"><strong>Invoice Ninja</strong></a> Pro at $14 for the cheapest clean upgrade, <a href="/product/freshbooks"><strong>FreshBooks</strong></a> when you bill time and projects, <a href="/product/xero"><strong>Xero</strong></a> when a team needs flat pricing, and <a href="/product/quickbooks-online"><strong>QuickBooks Online</strong></a> when your accountant asks for it. Freelancers should also read our <a href="/blog/best-crm-for-freelancers"><strong>best CRM for freelancers</strong></a> picks, and anyone unsure can use the <a href="/tool-finder"><strong>Tool Finder</strong></a>.</p>
<h2>Common invoicing mistakes to avoid</h2>
<p>Do not pay for accounting depth you never open — if you only send invoices, a $0 or $14 tool beats a $38 ledger. Do not ignore the cap that matters: FreshBooks Lite stops at 5 billable clients, Xero Early at 20 invoices a month and Zoho Invoice at 500 invoices a year. And do not forget payment fees: card payments around 2.9% plus a fixed fee cost more than the subscription once invoices get large, so offer bank payment where you can. Our <a href="/blog/quickbooks-alternatives"><strong>QuickBooks alternatives</strong></a> guide covers cheaper ledgers in more detail.</p>
<h2>Frequently asked questions</h2>
<h3>What is the best invoicing tool to buy first?</h3>
<p>Wave is the best invoicing tool to start with for most freelancers: Starter is free with unlimited invoices and bookkeeping, and Pro is $19 a month. Zoho Invoice is better if you want free reminders under 500 invoices a year, and Invoice Ninja Pro at $14 is the cheapest paid upgrade.</p>
<h3>Which invoicing tool is cheapest?</h3>
<p>Wave Starter, Zoho Invoice and Invoice Ninja free all cost $0. The cheapest paid plan here is Invoice Ninja Pro at $14 a month or $140 a year, followed by Wave Pro at $19 and FreshBooks Lite at $23.</p>
<h3>How much should a small business pay for invoicing?</h3>
<p>Most small businesses should pay $0 to $23 a month: free on Wave or Zoho Invoice, $14 for Invoice Ninja Pro, $19 for Wave Pro or $23 for FreshBooks Lite. Pay $43 to $59 only when client caps, team access or full accounting demand it.</p>
<h3>Is there a free invoicing tool worth starting with?</h3>
<p>Yes. Wave free gives unlimited invoices plus bookkeeping, Zoho Invoice free gives 500 invoices a year with reminders, and Invoice Ninja free covers 5 clients with unlimited invoices. That is enough to bill real clients before you pay anything.</p>
<h3>Do I need accounting software, or just invoicing?</h3>
<p>If you only quote, invoice and chase payment, an invoicing tool like Zoho Invoice or Invoice Ninja is enough. Buy Wave, FreshBooks, Xero or QuickBooks when you also need bank reconciliation, expense tracking, tax reports or accountant access in the same account.</p>
<h2>How we chose these invoicing tools</h2>
<p>Methodology: starting prices, client and invoice limits and free-plan terms were checked on 26 December 2026 against vendor pricing pages and December 2026 pricing reports. Editor ratings are our judgment based on price, free-plan usefulness and fit for freelancers, service businesses and small teams, not user reviews, and we do not claim hands-on testing. Confirm the current price, limits and payment fees on the seller site before you buy, because invoicing pricing changes often.</p>
<p><strong>Sources (official pricing pages):</strong> {sources}</p>'''

post={'slug':'best-invoicing-tools','title':'Best Invoicing Tools to Buy in 2026: 6 Picks From $0','meta':'Best invoicing tools to buy in 2026: Wave and Zoho Invoice free, Invoice Ninja $14, FreshBooks $23. 6 picks — start free today.','category':'Business & CRM','image':'/images/best-invoicing-tools.svg','read':'9 min read','date':'26 December 2026','date_short':'26 Dec 2026','updated':'26 December 2026','excerpt':'Wave and Zoho Invoice are the best invoicing tools to start free, Invoice Ninja Pro $14 is the cheapest upgrade, and FreshBooks $23 fits billing time — start free today.','body':body}
src=open('build_blog.py').read()
assert 'best-invoicing-tools' not in src
assert ' vs ' not in post['title'].lower()
src=src.replace('\nCOMMERCIAL = {','\nPOSTS += ['+repr(post)+']\n\nCOMMERCIAL = {',1)
src=src.replace('("best-e-signature-tools",)','("best-e-signature-tools","best-invoicing-tools",)',1)
open('build_blog.py','w').write(src)
print('bold internal links:',len(re.findall(r'<a href="/[^"]+"><strong>',body)),'| words:',len(re.sub(r'<[^>]+>',' ',body).split()))
