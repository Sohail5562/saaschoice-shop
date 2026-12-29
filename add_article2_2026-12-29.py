import re, base64, io
from PIL import Image
src_img='images/media-generation-wide-1200x600-advanced-present-0-4882810f-e803-4324-b0cc-a63d57b2ec13.webp'
im=Image.open(src_img).convert('RGB').resize((1200,600))
buf=io.BytesIO(); im.save(buf,'JPEG',quality=82)
b64=base64.b64encode(buf.getvalue()).decode()
open('images/best-payroll-software-small-business.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 600" width="1200" height="600"><image href="data:image/jpeg;base64,{b64}" width="1200" height="600"/></svg>')
im.save('images/best-payroll-software-small-business.webp','WEBP',quality=82)

new_products=[
 ("OnPay","onpay","On","#0b6e4f","$49","/month + $6/worker; first month free for new customers","https://onpay.com/pricing/","onpay.com","Business & CRM","Payroll","One flat payroll plan for small US teams — $49 a month plus $6 per worker, with multi-state tax filing and W-2s included in the same price.","$49/month + $6 per worker|Multi-state payroll included|Tax filings and W-2s included|First month free for new customers","Small US teams spread across states","One plan, every payroll feature included|Multi-state at no extra base fee|Predictable flat formula","Free Trial","No free plan. Payroll Essentials is $49/month plus $6 per worker, with the first month free for new customers as reported December 2026. HR and time add-ons cost extra. Confirm the current offer before you buy."),
 ("Square Payroll","square-payroll","Sq","#111111","$35","/month + $6/person; contractors only $6/person, no base fee","https://squareup.com/us/en/payroll/pricing","squareup.com","Business & CRM","Payroll","Payroll for shops and cafes already on Square — $35 a month plus $6 per person, with hours imported from Square POS and tax filing handled for you.","$35/month + $6 per person|Contractors only: $6/person, no base fee|Hours import from Square POS|Federal and state tax filing included","Hourly and tipped teams already using Square","Cheapest full-service start for Square sellers|Hours flow in from POS and Team app|Contractor-only plan has no base fee","Paid","No free plan and no standard free trial. Full-service payroll is $35/month plus $6 per person paid; a contractor-only plan is $6 per person with no base fee. Prices checked 29 December 2026."),
 ("Zoho Payroll","zoho-payroll","Zo","#c8202f","$29","/month + $5/employee billed yearly, one state; $39 + $6 monthly","https://www.zoho.com/payroll/pricing/","zoho.com","Business & CRM","Payroll","The lowest full-service payroll bill here for a one-state team — Standard $29 a month plus $5 per employee billed yearly, inside the Zoho app family.","Standard $29/month + $5/employee billed yearly|Standard covers one state|$39 + $6 billed monthly|Professional multi-state from $49 + $7 yearly","One-state teams already using Zoho apps","Lowest yearly-billed bill here|Works beside Zoho Books and People|Tax filing included","Free Trial","No free plan; a free trial is offered (length varies by region). Standard is $29/month plus $5 per employee billed yearly for one state, or $39 plus $6 billed monthly. Multi-state Professional starts at $49 plus $7 billed yearly. Confirm your state coverage before you buy."),
 ("Patriot Payroll","patriot-payroll","Pa","#1d4e89","$37","/month + $5/worker full service; 30-day free trial","https://www.patriotsoftware.com/payroll/pricing/","patriotsoftware.com","Business & CRM","Payroll","Low monthly-billed full-service payroll — $37 a month plus $5 per worker with taxes filed for you and a 30-day free trial to test a real pay run.","Full Service $37/month + $5 per worker|30-day free trial|Tax filing included on Full Service|Extra states cost extra per month","Budget teams that want monthly billing","Low per-worker fee at $5|Monthly billing, no yearly lock-in|30-day trial covers a real pay run","Free Trial","No free plan; 30-day free trial. Full Service Payroll is $37/month plus $5 per worker paid, with tax filing included; each extra state adds a monthly fee. A cheaper Basic plan leaves tax filing to you. Prices checked 29 December 2026."),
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
    site=site.replace(ed,f" '{name}': (4.5, '{best}', '{pros}'),\n"+ed,1)
    assert "\n}\ndef free_info" in site
    site=site.replace("\n}\ndef free_info",f" '{name}': ('{ftype}','{ftext}'),\n}}\ndef free_info",1)
    print(name,'added')
open('build_site.py','w').write(site)

tools=[
 ("Gusto","gusto","gusto.svg","Simple $49/month + $6/person; Plus $80 + $12; Premium $180 + $22","No free plan; free account setup","Best payroll software to buy for payroll plus benefits","4.7/5","https://gusto.com/product/pricing",
  "Gusto is the payroll software to buy when pay day is only half the job and you also want benefits, onboarding and employee self-service in one login. Simple at $49 a month plus $6 per person covers single-state payroll, tax filing and direct deposit, so a five-person team pays $79 a month and a ten-person team pays $109. Plus at $80 plus $12 adds multi-state payroll, time tracking and next-day pay, which is the tier a growing remote team usually lands on. Premium at $180 plus $22 adds HR guidance and compliance help for owners who want a named advisor instead of a help center. There is no free plan, so price your exact headcount first, then buy Simple if everyone sits in one state and move to Plus the month you hire across a state line.",
  "Payroll, benefits and onboarding in one login, clear per-person math, strong employee app.",
  "No free plan, and multi-state payroll needs the pricier Plus tier."),
 ("OnPay","onpay","onpay.svg","Payroll Essentials $49/month + $6/worker; first month free for new customers","No free plan; first month free offer","Best payroll software to buy for one flat price","4.6/5","https://onpay.com/pricing/",
  "OnPay is the buy for owners who hate tier charts. One plan, Payroll Essentials, costs $49 a month plus $6 per worker and already includes multi-state payroll, tax filings and W-2s, so a ten-person team spread across three states still pays $109 a month instead of unlocking features tier by tier. That matters for a small agency with two remote hires in other states, where Gusto Simple would not cover the second state at all. New customers have been offered the first month free, which lets you run one real payroll before the first charge. HR and time tracking are paid add-ons, so check whether you need them before comparing the headline price. Start with the free first month, run your next pay day on it, and keep it if the flat formula stays cheaper than tiered rivals at your headcount.",
  "Every payroll feature in one plan, multi-state included, predictable bill.",
  "No free plan, and HR/time tools cost extra on top of payroll."),
 ("Square Payroll","square-payroll","square-payroll.svg","$35/month + $6/person; contractors only $6/person with no base fee","No free plan; contractor-only plan has no base fee","Best payroll software to buy for Square sellers","4.5/5","https://squareup.com/us/en/payroll/pricing",
  "Square Payroll is the buy if your till already runs on Square. At $35 a month plus $6 per person it is the cheapest full-service start in this guide for a cafe or shop, and hours import straight from Square POS and the Team app, so hourly and tipped staff are paid from the shifts they already clocked instead of a spreadsheet you retype on Friday night. A five-person team pays $65 a month and ten people pay $95, with federal and state tax filing handled for you. If you only pay 1099 contractors, the contractor-only plan is $6 per person paid with no base fee at all, the cheapest way here to pay a small contractor roster correctly. There is no free plan or standard trial, so confirm your Square hours are clean first, then buy it before your next pay run.",
  "Cheapest full-service start here, hours import from POS, contractor plan has no base fee.",
  "Best value only if you already use Square, and there is no free trial."),
 ("Zoho Payroll","zoho-payroll","zoho-payroll.svg","Standard $29/month + $5/employee billed yearly (one state); $39 + $6 monthly","No free plan; free trial offered","Best payroll software to buy on the lowest budget","4.5/5","https://www.zoho.com/payroll/pricing/",
  "Zoho Payroll is the buy when the budget decides and your whole team sits in one state. Standard billed yearly is $29 a month plus $5 per employee, so five people cost $54 a month and ten cost $79, the lowest full-service bill in this guide with tax filing included. It also sits beside Zoho Books and Zoho People, so a business already running its accounts on Zoho keeps payroll, books and employee records in one family of apps instead of three logins. The catch is written into the price: Standard covers one state, and a second state means Professional from $49 plus $7 billed yearly. Monthly billing is $39 plus $6 if you do not want the yearly commitment. Start the free trial, check your state is covered, then buy Standard yearly if one state is truly all you need.",
  "Lowest yearly-billed bill here, tax filing included, fits the Zoho app family.",
  "Standard is one state only, and the best price needs yearly billing."),
 ("Patriot Payroll","patriot-payroll","patriot-payroll.svg","Full Service $37/month + $5/worker; extra states cost extra","No free plan; 30-day free trial","Best payroll software to buy with monthly billing","4.5/5","https://www.patriotsoftware.com/payroll/pricing/",
  "Patriot Payroll is the buy for a budget team that wants monthly billing without a yearly lock-in. Full Service at $37 a month plus $5 per worker files your taxes for you, so five workers cost $62 a month and ten cost $87, cheaper per head than every $6-per-person rival here once the team grows. The 30-day free trial is long enough to run a real pay day and see the tax filings land before you pay anything, which no other tool in this guide offers in quite the same way. Each extra state adds a monthly fee, so a team hiring across several states should add those fees before comparing against OnPay's flat multi-state price. Start the 30-day trial today, run one payroll inside it, then buy Full Service monthly if the numbers hold.",
  "Low $5 per-worker fee, monthly billing, 30-day trial covers a real pay run.",
  "Extra states add monthly fees, and the cheaper Basic plan leaves taxes to you."),
 ("Deel","deel","deel.svg","Global payroll from $29/employee/month with your own entity; contractors $49/month; EOR $599/employee/month","No free plan","Best payroll software to buy for international teams","4.6/5","https://www.deel.com/pricing",
  "Deel is the buy the moment your team crosses a border. If you already have a local entity, global payroll starts at $29 per employee a month; contractors cost $49 per contractor a month, and the employer-of-record service at $599 per employee a month lets you hire in a country where you have no entity at all, with Deel handling the local employment paperwork. That is a different job from US payroll: a five-person US team is cheaper on Square or Zoho, but one developer hired abroad can create tax and labor-law duties that a US-only tool cannot touch. Price Deel per country and per worker type before you sign, because contractor, payroll and EOR lines stack quickly. Buy it for the international hire, and keep a cheaper US tool for the home team if both exist.",
  "Hire and pay across borders without local entities, contractor and EOR options in one place.",
  "Far pricier than US-only payroll, and per-country pricing needs careful checking."),
]
rows="\n".join(f"<tr><td>{t[0]}</td><td>{t[3]}</td><td>{t[4]}</td><td>{t[5]}</td><td>{t[6]}</td></tr>" for t in tools)
sections=""
for i,t in enumerate(tools,1):
    sections+=f'''
<h2>{i}. {t[0]} — {t[5].lower()}</h2>
<figure class="post-fig"><img class="post-inline-img" src="/images/{t[2]}" alt="{t[0]} logo" loading="lazy"><figcaption>{t[0]} — {t[3]}.</figcaption></figure>
<p><strong>Price:</strong> {t[3]}. <strong>Free plan:</strong> {t[4]}. <strong>Best for:</strong> {t[5]}. See our <a href="/product/{t[1]}"><strong>{t[0]} price and free plan</strong></a> page before you buy, and start with the trial or free month first where one exists.</p>
<p>{t[8]}</p>
<p><strong>Pros:</strong> {t[9]}</p>
<p><strong>Cons:</strong> {t[10]}</p>
<p><a class="btn buy" href="/product/{t[1]}">Try {t[0]} / Buy now</a></p>'''

sources=" • ".join(f'<a href="{t[7]}" rel="sponsored nofollow">{t[0]} pricing</a>' for t in tools)
body=f'''<p>The best payroll software for small business in 2026 starts with Zoho Payroll Standard at $29 a month plus $5 per employee billed yearly for a one-state team, Square Payroll at $35 plus $6 for shops already on Square, and Gusto Simple at $49 plus $6 when you want benefits and onboarding beside payroll. OnPay matches Gusto at $49 plus $6 but includes multi-state payroll in that one flat price.</p>
<p>Payroll pricing is a base fee plus a per-person fee, so the cheapest logo on the pricing page is not always the cheapest bill at your headcount. A five-person team pays $54 a month on Zoho yearly, $62 on Patriot, $65 on Square and $79 on Gusto or OnPay; at ten people those bills are $79, $87, $95 and $109. We ranked these six by the real monthly bill, tax filing included, state coverage and fit for small US teams, with Deel for international hires. Browse our <a href="/category/business-crm"><strong>business and CRM tools to buy</strong></a> and <a href="/free-tools"><strong>free tools and trials</strong></a>, then shortlist two from the table and price both at your exact headcount.</p>
<h2>Best payroll software for small business at a glance: prices and free plans</h2>
<table><tr><th>Tool</th><th>Price</th><th>Free plan</th><th>Best for</th><th>Rating</th></tr>
{rows}</table>
<p>Here is the honest budget math for a full year. Ten employees cost $948 a year on Zoho Standard billed yearly, $1,044 on Patriot Full Service, $1,140 on Square Payroll and $1,308 on Gusto Simple or OnPay. One international employee on Deel employer of record is $7,188 a year before salary, which is why Deel only makes sense when the hire itself is abroad. Price your full stack with our <a href="/tools/saas-cost-calculator"><strong>SaaS cost calculator</strong></a>, keep the books straight with our <a href="/blog/best-accounting-software-small-business"><strong>best accounting software for small business</strong></a> picks, and plan hiring with our <a href="/blog/best-hr-software-small-business"><strong>best HR software for small business</strong></a> guide.</p>
{sections}
<h2>Which payroll software should you choose?</h2>
<p>Buy <a href="/product/zoho-payroll"><strong>Zoho Payroll</strong></a> for the lowest bill in one state, <a href="/product/square-payroll"><strong>Square Payroll</strong></a> if your shop already runs on Square, and <a href="/product/patriot-payroll"><strong>Patriot Payroll</strong></a> for low monthly billing with a 30-day trial. Choose <a href="/product/onpay"><strong>OnPay</strong></a> when your team spans several states and you want one flat price, <a href="/product/gusto"><strong>Gusto</strong></a> when benefits and onboarding matter beside pay day, and <a href="/product/deel"><strong>Deel</strong></a> when the hire lives in another country. Still unsure which fits your team size and states? Use the <a href="/tool-finder"><strong>Tool Finder</strong></a> and compare two finalists at your real headcount.</p>
<h2>Common payroll software mistakes to avoid</h2>
<p>Do not compare base fees alone: a $29 base with $5 per employee beats a $35 base with $6 per person by more every time you hire. Do not buy a one-state plan the month before a remote hire in a second state, because the upgrade or extra-state fees land immediately. And do not skip the trial where one exists — Patriot gives 30 days and OnPay has offered the first month free, enough to see one real pay run and its tax filings before money leaves your account.</p>
<h2>Frequently asked questions</h2>
<h3>What is the best payroll software for a small business?</h3>
<p>Gusto and OnPay are the best payroll software for most small businesses at $49 a month plus $6 per person: Gusto adds benefits and onboarding, while OnPay includes multi-state payroll in one flat plan. Zoho Payroll at $29 plus $5 billed yearly is the best buy if your whole team is in one state.</p>
<h3>Which payroll software is cheapest?</h3>
<p>Zoho Payroll Standard is cheapest for a one-state team at $29 a month plus $5 per employee billed yearly, so ten employees cost $79 a month. Patriot Full Service at $37 plus $5 is the cheapest monthly-billed option, and Square Payroll at $35 plus $6 is cheapest for businesses already using Square.</p>
<h3>How much should a small business pay for payroll?</h3>
<p>Most small businesses should pay $35 to $49 a month plus $5 to $6 per employee for full-service payroll with tax filing. A ten-person team should budget $79 to $109 a month depending on state coverage and billing period. International hiring through an employer of record costs far more, from $599 per employee a month on Deel.</p>
<h3>Is there free payroll software for small business?</h3>
<p>None of these six full-service tools has a permanent free plan. Patriot offers a 30-day free trial, OnPay has offered the first month free for new customers, and Zoho Payroll offers a free trial. Square's contractor-only plan has no base fee at $6 per contractor paid, which is the cheapest way to pay contractors only.</p>
<h3>Do I need multi-state payroll?</h3>
<p>Yes, if any employee works in a different state from your business, because that state expects its own tax withholding and filings. OnPay includes multi-state payroll at $49 plus $6, Gusto needs Plus at $80 plus $12, Zoho needs Professional, and Patriot charges extra per state.</p>
<h2>How we chose this payroll software</h2>
<p>Methodology: starting prices, per-person fees, billing periods and trial terms were checked on 29 December 2026 against vendor pricing pages and December 2026 pricing reports. Editor ratings are our judgment based on the real monthly bill at five and ten employees, tax filing, state coverage and fit for small teams, not user reviews, and we do not claim hands-on testing. Confirm the current price, state coverage and offers on the seller site before you buy, because payroll pricing and new-customer offers change often.</p>
<p><strong>Sources (official pricing pages):</strong> {sources}</p>'''

post={'slug':'best-payroll-software-small-business','title':'Best Payroll Software for Small Business in 2026: 6 Picks From $29','meta':'Best payroll software for small business in 2026: Zoho $29+$5 yearly, Square $35+$6, Gusto $49+$6. 6 picks with trials — start free today.','category':'Business & CRM','image':'/images/best-payroll-software-small-business.svg','read':'9 min read','date':'29 December 2026','date_short':'29 Dec 2026','updated':'29 December 2026','excerpt':'Zoho Payroll at $29+$5 yearly is the cheapest buy in one state, OnPay wins multi-state at $49+$6, and Gusto adds benefits — start free today.','body':body}
src=open('build_blog.py').read()
assert 'best-payroll-software-small-business' not in src
assert ' vs ' not in post['title'].lower()
src=src.replace('\nCOMMERCIAL = {','\nPOSTS += ['+repr(post)+']\n\nCOMMERCIAL = {',1)
src=src.replace('("best-landing-page-builders",)','("best-landing-page-builders","best-payroll-software-small-business",)',1)
open('build_blog.py','w').write(src)
print('bold internal links:',len(re.findall(r'<a href="/[^"]+"><strong>',body)),'| words:',len(re.sub(r'<[^>]+>',' ',body).split()))
