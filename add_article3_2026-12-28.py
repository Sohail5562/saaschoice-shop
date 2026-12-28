import re, base64, io
from PIL import Image
src_img='images/media-generation-wide-1200x600-advanced-present-0-76a1e7bb-1e6b-415a-b1bc-64d766ab079c.webp'
im=Image.open(src_img).convert('RGB').resize((1200,600))
buf=io.BytesIO(); im.save(buf,'JPEG',quality=82)
b64=base64.b64encode(buf.getvalue()).decode()
open('images/best-accounting-software-small-business.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 600" width="1200" height="600"><image href="data:image/jpeg;base64,{b64}" width="1200" height="600"/></svg>')
im.save('images/best-accounting-software-small-business.webp','WEBP',quality=82)

new_products=[
 ("Zoho Books","zoho-books","ZB","#e42527","$0","free plan 1 user + accountant; Standard $15/org/month billed yearly","https://www.zoho.com/books/","zoho.com","Business & CRM","Accounting","Full double-entry accounting from $0 — free for 1 user plus your accountant, Standard $15 an organization a month billed yearly for 3 users with bank feeds.","Free plan: 1 user + 1 accountant, 1,000 invoices/year|Standard $15/org/month billed yearly, 3 users|Professional $40 billed yearly, 5 users|Premium $60 billed yearly, 10 users","Budget accounting with a real free plan","Cheapest full ledger here at $15 yearly|Priced per organization, not per seat|Free plan includes accountant access","Free Plan","Free plan: 1 user plus 1 accountant, up to 1,000 invoices a year, quotes, expenses, bank reconciliation and 50+ reports; Zoho lists a revenue limit for free eligibility in some regions, so confirm yours before you rely on it. Standard is $15/organization/month billed yearly ($20 monthly) for 3 users and 5,000 invoices a year with bank feeds. Professional is $40 billed yearly ($50 monthly) for 5 users, Premium $60 billed yearly ($70 monthly) for 10 users. Extra users cost extra."),
]
site=open('build_site.py').read()
for name,slug,mono,color,price,note,url,domain,cat,sub,desc,feats,best,pros,ftype,ftext in new_products:
    open(f'images/{slug}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 128 128" role="img"><title>{name}</title><rect width="128" height="128" rx="24" fill="{color}"/><text x="64" y="82" font-family="Arial, sans-serif" font-size="52" font-weight="700" fill="#ffffff" text-anchor="middle">{mono}</text></svg>')
    if f"('{name}'" in site or f'("{name}"' in site:
        print(name,'already present'); continue
    anchor="'/images/render.svg'),\n"
    assert anchor in site, 'product anchor'
    entry=f"'/images/render.svg'),\n ('{name}','{cat}','{price}','{note}','{url}','{domain}','{mono}','{color}','{sub}','{desc}','{feats}','/images/{slug}.svg'),\n"
    site=site.replace(anchor,entry,1)
    ed=" 'Render': (4.6,"
    assert ed in site
    site=site.replace(ed,f" '{name}': (4.6, '{best}', '{pros}'),\n"+ed,1)
    assert "\n}\ndef free_info" in site
    site=site.replace("\n}\ndef free_info",f" '{name}': ('{ftype}','{ftext}'),\n}}\ndef free_info",1)
    print(name,'added')
open('build_site.py','w').write(site)

tools=[
 ("QuickBooks Online","quickbooks-online","quickbooks.svg","Simple Start $38/month (1 user); Essentials $85 (3 users); Plus $140 (5 users); Advanced $340 (25 users)","Very limited free plan (1 user, about 2 invoices/month); 50% off first 3 months for new customers","Best accounting software to buy for most small businesses","4.7/5","https://quickbooks.intuit.com/pricing/",
  "QuickBooks Online is the accounting software to buy when you want the tool your bookkeeper, accountant and tax preparer already know. Simple Start at $38 a month covers one user plus two accountant seats, with invoicing, payments, automated bank feeds and income and expense tracking — enough for a solo owner who wants clean books without learning accounting language. The honest catch is the user cap: the moment a partner or admin needs a login, Essentials at $85 a month for three users is the real price, and Plus at $140 for five users adds inventory, projects and budgets. New customers often see 50% off for the first three months, so Simple Start may start at $19, but budget for the $38 list price from month four. Start with the trial or the limited free plan today, connect your bank, and buy Simple Start only if one login is truly enough.",
  "Widest accountant support, strong reports, scales from solo to 25 users.",
  "Priciest here, and the one-user cap pushes growing teams to $85 fast."),
 ("Xero","xero","xero.svg","Early $27/month; Growing $59/month; Established $97/month, billed monthly","No free plan; 30-day free trial, unlimited users on every plan","Best accounting software to buy for teams with many users","4.6/5","https://www.xero.com/us/pricing/",
  "Xero is the buy when several people need the books open at once, because no plan charges per user. Your accountant, bookkeeper, partner and admin all log in for the same flat price, which quietly beats per-seat rivals as the team grows. Early at $27 a month caps you at 20 invoices and 5 bills a month, so it only fits very light volume — most working businesses land on Growing at $59 a month for unlimited invoices and bills, automated bill entry and auto-reconciliation. Established at $97 adds multi-currency, project time and cost tracking and expense claims for businesses billing abroad. There is no free plan, only a 30-day trial, and US billing is monthly with no annual discount. Start the trial today, invite your accountant, and buy Growing if your invoice count passes twenty in a normal month.",
  "Unlimited users at one flat price, clean bank reconciliation, accountant-friendly.",
  "No free plan, and Early's 20-invoice cap is easy to outgrow."),
 ("FreshBooks","freshbooks","freshbooks.svg","Lite $23/month (5 clients); Plus $43/month (50 clients); Premium $70/month (unlimited clients)","No free plan; 30-day free trial, team members $11/month each","Best accounting software to buy for freelancers who bill clients","4.6/5","https://www.freshbooks.com/pricing",
  "FreshBooks is the buy when your accounting is really client billing: proposals, invoices, time tracking, retainers and getting paid, all in plain language a freelancer can run without an accounting degree. Lite at $23 a month covers up to five billable clients with unlimited invoices, expense and time tracking and automated bank import. Plus at $43 a month raises that to fifty clients and adds proposals, retainers, double-entry reports, bank reconciliation and accountant access — the tier most service businesses actually need. Premium at $70 covers unlimited clients with project profitability and accounts payable. Extra team members cost $11 a month each on top, so a three-person studio on Plus pays $43 plus $22. Yearly billing saves about 10%. Start the 30-day trial today with one real client invoice, then buy Plus yearly if client work is your whole business.",
  "Easiest client billing here, time tracking built in, jargon-free reports.",
  "Client caps bite fast, and team members cost $11 each extra."),
 ("Zoho Books","zoho-books","zoho-books.svg","Free plan; Standard $15/organization/month billed yearly ($20 monthly); Professional $40 yearly; Premium $60 yearly","Free plan: 1 user + 1 accountant, 1,000 invoices/year","Best accounting software to buy on a small budget","4.6/5","https://www.zoho.com/books/",
  "Zoho Books is the buy when you want a full double-entry ledger without the QuickBooks bill. The free plan covers one user plus your accountant and up to 1,000 invoices a year, with quotes, expenses, bank reconciliation and more than fifty reports — check the free-plan revenue eligibility for your region before you build on it. Standard at $15 an organization a month billed yearly ($20 monthly) covers three users and 5,000 invoices a year with bank feeds, sales tax handling and custom reports, which is less than half the price of QuickBooks Simple Start for more logins. Professional at $40 billed yearly adds five users, purchase orders, multi-currency and inventory, and Premium at $60 covers ten users. Start free today, import last month's bank statement, and buy Standard yearly when a second person needs a login.",
  "Cheapest full ledger here, per-organization pricing, real free plan.",
  "Free plan has eligibility limits, and US prices differ from other regions."),
 ("Wave","wave","wave.svg","Starter $0; Pro $19/month or $190/year per business","Free plan: unlimited invoices, estimates, bills and bookkeeping, manual bank entry","Best free accounting software to start with today","4.5/5","https://www.waveapps.com/pricing",
  "Wave is the accounting software to start free with today when the business is tiny and every dollar counts. Starter at $0 includes unlimited invoices, estimates, bills and bookkeeping records with a cash-flow dashboard, so a sole trader can send professional invoices and keep real books tonight for nothing. The trade-off is automation: bank transactions do not import automatically on Starter, so you upload statements or type entries yourself, and card payments cost 2.9% plus 60 cents per transaction. Pro at $19 a month or $190 a year adds automatic bank import and categorizing, unlimited receipt capture, late-payment reminders and extra user roles, priced per business rather than per seat. Start free today, send your next invoice from Wave, and buy Pro yearly only when manual bank entry starts eating your Fridays.",
  "Truly free core books, unlimited invoices, simple for sole traders.",
  "No automatic bank import on free, and card fees add up."),
 ("Invoice Ninja","invoice-ninja","invoice-ninja.svg","Free up to 5 clients; Pro $14/month or $140/year; Enterprise from $18/month","Free plan: 5 clients, unlimited invoices, no card","Best accounting software to buy for invoicing you can self-host","4.5/5","https://invoiceninja.com/pricing/",
  "Invoice Ninja is the buy when invoicing is the job and you want the cheapest paid upgrade in this guide. The free plan covers up to five clients with unlimited invoices, recurring billing, a client portal and online payment gateways, which suits a freelancer with a handful of steady customers. Pro at $14 a month or $140 a year removes the client cap and the Invoice Ninja branding, adds automatic late-payment reminders, custom invoice designs and API access, and covers up to ten companies under one login — handy if you run two small brands. Enterprise from $18 a month adds extra users with permissions and bank sync. You can also self-host the open-source edition and keep your data on your own server. Start free today with your five biggest clients, then buy Pro yearly when the sixth client signs.",
  "Cheapest paid plan here at $140 a year, self-host option, unlimited free invoices.",
  "Invoicing-first, so full accounting reports are thinner than Zoho or Xero."),
]
rows="\n".join(f"<tr><td>{t[0]}</td><td>{t[3]}</td><td>{t[4]}</td><td>{t[5]}</td><td>{t[6]}</td></tr>" for t in tools)
sections=""
for i,t in enumerate(tools,1):
    sections+=f'''
<h2>{i}. {t[0]} — {t[5].lower()}</h2>
<figure class="post-fig"><img class="post-inline-img" src="/images/{t[2]}" alt="{t[0]} logo" loading="lazy"><figcaption>{t[0]} — {t[3]}.</figcaption></figure>
<p><strong>Price:</strong> {t[3]}. <strong>Free plan:</strong> {t[4]}. <strong>Best for:</strong> {t[5]}. See our <a href="/product/{t[1]}"><strong>{t[0]} price and free plan</strong></a> page before you buy, and start free first where a free plan exists.</p>
<p>{t[8]}</p>
<p><strong>Pros:</strong> {t[9]}</p>
<p><strong>Cons:</strong> {t[10]}</p>
<p><a class="btn buy" href="/product/{t[1]}">Try {t[0]} free / Buy now</a></p>'''

sources=" • ".join(f'<a href="{t[7]}" rel="sponsored nofollow">{t[0]} pricing</a>' for t in tools)
body=f'''<p>The best accounting software for small business in 2026 starts with Wave free for unlimited invoices, Zoho Books free for one user plus your accountant, and QuickBooks Online Simple Start at $38 a month when your accountant needs the standard tool. Start free today, send one real invoice, then buy the plan that matches your users and invoice volume.</p>
<p>Accounting pricing hides three different meters, and each one decides a different winner. QuickBooks charges by users, so a second login jumps you from $38 to $85 a month. FreshBooks charges by billable clients, so the sixth client moves you from Lite to Plus. Xero and Zoho Books charge one flat price per organization, which is why teams and budget buyers land there. We ranked these six by starting price, free-plan usefulness and fit for freelancers, service firms and small teams. Browse our <a href="/category/business-crm"><strong>business and CRM tools to buy</strong></a> and <a href="/free-tools"><strong>free tools and trials</strong></a>, shortlist two from the table, and run the same month of invoices through both.</p>
<h2>Best accounting software to buy at a glance: prices and free plans</h2>
<table><tr><th>Tool</th><th>Price</th><th>Free plan</th><th>Best for</th><th>Rating</th></tr>
{rows}</table>
<p>Here is the honest budget math for one year. A solo owner pays $0 on Wave Starter or Zoho Books Free, $140 on Invoice Ninja Pro, $180 on Zoho Books Standard billed yearly, $190 on Wave Pro billed yearly, $276 on FreshBooks Lite, $324 on Xero Early and $456 on QuickBooks Simple Start. Add a second and third login and QuickBooks Essentials costs $1,020 a year, while Xero Growing stays $708 with unlimited users and Zoho Standard still covers three users for $180. Price your full stack with our <a href="/tools/saas-cost-calculator"><strong>SaaS cost calculator</strong></a>, compare billing-first options in our <a href="/blog/best-invoicing-tools"><strong>best invoicing tools</strong></a> guide, and read our <a href="/blog/quickbooks-alternatives"><strong>best QuickBooks alternatives</strong></a> before you renew anything.</p>
{sections}
<h2>Which accounting software should you choose?</h2>
<p>Start free with <a href="/product/wave"><strong>Wave</strong></a> for the simplest free books, buy <a href="/product/zoho-books"><strong>Zoho Books</strong></a> for the cheapest full ledger, and choose <a href="/product/quickbooks-online"><strong>QuickBooks Online</strong></a> when your accountant wants the standard. Pick <a href="/product/xero"><strong>Xero</strong></a> when many people need logins, <a href="/product/freshbooks"><strong>FreshBooks</strong></a> when client billing and time tracking drive the business, and <a href="/product/invoice-ninja"><strong>Invoice Ninja</strong></a> for the cheapest invoicing upgrade or self-hosting. Growing teams should also read our <a href="/blog/best-crm-software-small-business"><strong>best CRM software for small business</strong></a> picks, and anyone unsure can use the <a href="/tool-finder"><strong>Tool Finder</strong></a>.</p>
<h2>Common accounting software mistakes to avoid</h2>
<p>Do not budget on the promotional price: QuickBooks and FreshBooks discounts usually cover only the first three months, so the list price is your real monthly bill. Do not buy per-user plans for people who only need to view reports when a flat-price tool like Xero or Zoho Books covers them free. And do not skip the bank-feed test during your trial — connect your real bank, import a month of transactions, and check how much categorizing the tool does for you before you pay. Our <a href="/blog/best-hr-software-small-business"><strong>best HR software for small business</strong></a> guide covers the payroll side once your books are clean.</p>
<h2>Frequently asked questions</h2>
<h3>What is the best accounting software to buy first?</h3>
<p>Wave is the best accounting software to start with first for most tiny businesses because Starter is free with unlimited invoices and bookkeeping. Zoho Books Standard at $15 a month billed yearly is the better first buy if you need bank feeds and three users from day one.</p>
<h3>Which accounting software is cheapest?</h3>
<p>Wave Starter and Zoho Books Free are cheapest at $0. Invoice Ninja Pro at $140 a year is the cheapest paid plan, followed by Zoho Books Standard at $180 a year billed yearly and Wave Pro at $190 a year. QuickBooks Simple Start at $456 a year is the priciest entry plan here.</p>
<h3>How much should a small business pay for accounting software?</h3>
<p>Most small businesses should pay $0 to $60 a month: Wave or Zoho Books free, Zoho Standard at $15 billed yearly, FreshBooks Plus at $43 for client billing, Xero Growing at $59 for unlimited users, or QuickBooks Essentials at $85 when three QuickBooks logins are required.</p>
<h3>Is free accounting software enough for a small business?</h3>
<p>Yes, if volume stays small. Wave Starter covers unlimited invoices with manual bank entry, and Zoho Books Free covers one user plus an accountant and 1,000 invoices a year. Buy a paid plan when you need automatic bank feeds, more users or multi-currency.</p>
<h3>Do I need accounting software if I already send invoices?</h3>
<p>Yes, once expenses, taxes and unpaid bills pile up. Invoicing tools like Invoice Ninja and FreshBooks track who owes you, while full ledgers like Zoho Books, Xero and QuickBooks also track what you owe, reconcile the bank and produce profit reports your accountant can file from.</p>
<h2>How we chose this accounting software</h2>
<p>Methodology: starting prices, free-plan limits and billing periods were checked on 28 December 2026 against vendor pricing pages and December 2026 pricing reports. Editor ratings are our judgment based on price, free-plan usefulness and fit for freelancers and small teams, not user reviews, and we do not claim hands-on testing. Confirm the current price, user caps and free-plan eligibility on the seller site before you buy, because accounting pricing and promotions change often.</p>
<p><strong>Sources (official pricing pages):</strong> {sources}</p>'''

post={'slug':'best-accounting-software-small-business','title':'Best Accounting Software for Small Business in 2026: 6 Picks From $0','meta':'Best accounting software for small business in 2026: Wave free, Zoho Books $15 yearly, QuickBooks $38. 6 picks with free plans — start free today.','category':'Business & CRM','image':'/images/best-accounting-software-small-business.svg','read':'9 min read','date':'28 December 2026','date_short':'28 Dec 2026','updated':'28 December 2026','excerpt':'Wave free is the best accounting software to start with, Zoho Books at $15 yearly is the cheapest full ledger, and QuickBooks wins accountant support — start free today.','body':body}
src=open('build_blog.py').read()
assert 'best-accounting-software-small-business' not in src
assert ' vs ' not in post['title'].lower()
src=src.replace('\nCOMMERCIAL = {','\nPOSTS += ['+repr(post)+']\n\nCOMMERCIAL = {',1)
src=src.replace('("2026-12-28" if p["slug"] in ("best-live-chat-tools","best-screen-recording-tools",)','("2026-12-28" if p["slug"] in ("best-live-chat-tools","best-screen-recording-tools","best-accounting-software-small-business",)',1)
open('build_blog.py','w').write(src)
print('bold internal links:',len(re.findall(r'<a href="/[^"]+"><strong>',body)),'| words:',len(re.sub(r'<[^>]+>',' ',body).split()))
