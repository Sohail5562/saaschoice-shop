import re, base64, io
from PIL import Image
src_img='images/media-generation-wide-1200x600-advanced-present-0-7b728a2f-0f09-4132-92a6-527dc4df566b.webp'
im=Image.open(src_img).convert('RGB').resize((1200,600))
buf=io.BytesIO(); im.save(buf,'JPEG',quality=82)
b64=base64.b64encode(buf.getvalue()).decode()
open('images/best-hr-software-small-business.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 600" width="1200" height="600"><image href="data:image/jpeg;base64,{b64}" width="1200" height="600"/></svg>')
im.save('images/best-hr-software-small-business.webp','WEBP',quality=82)

new_products=[
 ("Zoho People","zoho-people","ZP","#c62828","$1.25","/user/month Essential HR billed yearly; free plan","https://www.zoho.com/people/pricing-comparison.html","zoho.com","HR Software","Cheapest full HR system for small teams — free for up to 5 users, Essential HR from $1.25 a user a month billed yearly with onboarding and reports.","Free plan: up to 5 users|Essential HR from $1.25/user/month billed yearly|Professional $2 adds attendance|30-day trial on paid plans","Cheapest HR system for small teams","Free for up to 5 users|Lowest paid seat here|Leave, records and documents in one place","Free Plan","Free edition covers up to 5 users (Zoho shows 3 for US customers) with employee records, time-off management and documents. Essential HR starts at $1.25/user/month billed annually ($1.50 monthly) in published price lists, Professional is $2 and Premium $3, with a 5-user minimum on paid plans and a 30-day trial. Regional pricing varies, so confirm your country price before you buy."),
 ("BambooHR","bamboohr","Bh","#558b2f","$10.25","/employee/month Core over 25 staff; $250 flat under 25","https://www.bamboohr.com/pricing","bamboohr.com","HR Software","Polished HR platform for growing companies — Core is a flat $250 a month for 25 or fewer employees, then $10.25 an employee a month.","Core $250/month flat up to 25 employees|Pro $425 flat, Elite $650 flat|Hiring, onboarding and time off included|Quote needed to buy","Growing teams that want polished HR","Clean employee records and reports|Hiring and onboarding built in|Published flat rates under 25 staff","Free Trial","No permanent free plan; pricing is by quote with a trial/demo route. Core is a flat $250/month for 25 or fewer employees ($425 Pro, $650 Elite); above 25 employees pricing starts at $10.25 per employee/month for Core, $17.50 for Pro and $25 for Elite, with volume discounts."),
 ("Factorial","factorial","Fa","#6a1b9a","$8","/user/month starting price; modules by quote","https://factorial.com/pricing","factorial.com","HR Software","Modular HR platform — Core records, onboarding and documents from $8 a user a month, with time, talent, finance and IT modules quoted on top.","From $8/user/month for Core|Directory, onboarding, e-signature|Time, talent and finance modules|Tailored quote, no free plan","Modular HR you build up piece by piece","Start with Core, add modules later|Documents and e-signature included|Strong European coverage","Free Trial","No free plan; demo and tailored quote. Published starting price is $8/user/month for Core (employee directory, onboarding and offboarding, payslip distribution, documents and e-signature). Time off, time tracking, performance, recruitment and other modules are priced in the quote, and seat minimums apply by market."),
 ("Homebase","homebase","Hb","$24".replace("$24","#ef6c00"),"$24","/location/month Essentials billed yearly; free Basic","https://www.joinhomebase.com/pricing","joinhomebase.com","HR Software","Scheduling and time clock for hourly teams — free Basic for one location up to 10 employees, Essentials $24 a location a month billed yearly.","Free Basic: 1 location, up to 10 employees|Essentials $24/location/month billed yearly|Unlimited employees on paid plans|Payroll add-on available","Hourly teams at one location","Free for up to 10 employees|Flat per-location pricing|Scheduling and time clock together","Free Plan","Basic is free for one location with up to 10 employees, with basic scheduling and time tracking. Essentials is $30/location/month billed monthly ($24 billed yearly) with unlimited employees, Plus is $70 ($56 yearly) and All-in-One is $120 ($96 yearly). Payroll is an add-on at $49/month plus $6 per employee paid."),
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
 ("Zoho People","zoho-people","zoho-people.svg","Essential HR from $1.25/user/month billed yearly ($1.50 monthly); Professional $2 billed yearly","Free plan: up to 5 users (3 shown for US customers), records, leave and documents","Best HR software to buy first for a small team","4.6/5","https://www.zoho.com/people/pricing-comparison.html",
  "Zoho People is the HR software to buy first for most small teams, because it is the only full HR system here that starts at $0 and stays cheap. The free edition covers employee records, time-off management and documents for up to 5 users — Zoho shows 3 for US customers, so check your country page — which is enough for a five-person agency to stop running leave requests through chat messages. Essential HR starts at $1.25 a user a month billed yearly and adds onboarding, offboarding and HR reports, so a ten-person team pays about $12.50 a month billed yearly, subject to regional pricing. Professional at $2 billed yearly adds attendance and timesheets. Start free today with your real team list, then buy Essential HR yearly when onboarding paperwork starts to pile up.",
  "Free plan for a real small team, the cheapest paid seat in this guide, and leave, records and documents in one place.",
  "Regional prices vary and the US free limit shows 3 users, and payroll sits outside the core product in most countries."),
 ("Homebase","homebase","homebase.svg","Essentials $24/location/month billed yearly ($30 monthly), unlimited employees","Free Basic: 1 location, up to 10 employees, basic scheduling and time clock","Best HR software to buy for hourly shift teams","4.6/5","https://www.joinhomebase.com/pricing",
  "Homebase is the buy when your HR problem is really a scheduling problem. A cafe, shop or cleaning crew with one location and up to 10 employees runs basic scheduling and a time clock at $0, with no per-person fee waiting at hire number six. Essentials at $24 a location a month billed yearly removes the employee cap and adds shift trades, availability, time-off requests and geofenced clock-in, so a 25-person single-site team still pays $24, not $24 times 25. Plus at $70 monthly and All-in-One at $120 add PTO controls, onboarding and HR compliance, and payroll is an add-on at $49 plus $6 per employee paid. Start free today on next week's rota, then buy Essentials yearly when the eleventh employee or a second location arrives.",
  "Free for 10 employees at one location, flat per-location pricing that gets cheaper per person as you hire, and scheduling plus time clock together.",
  "Built for hourly shift work, not office HR records, and every extra location is billed as a full plan."),
 ("Deel","deel","deel.svg","Deel HR Core $5/employee/month; Advanced $19, Elite $29; contractors $49","No free plan; free demo, month-to-month terms","Best HR software to buy for global contractors and staff","4.5/5","https://deel.com/pricing",
  "Deel is the buy when your team crosses borders. Deel HR Core at $5 an employee a month holds profiles, org charts, time off and attendance for a distributed team, and the same account can add contractor management at $49 per contractor a month, global payroll at $29 an employee, or employer-of-record hiring from $599 an employee when you need to employ someone where you have no company. A startup with three contractors in three countries can contract and pay them compliantly from one dashboard instead of wiring money and hoping the paperwork holds. There is no free plan, so book the demo with your real hiring map, then buy Core month to month and add only the country services you actually use.",
  "HR, contractors, payroll and global hiring in one account, published prices, and month-to-month terms.",
  "No free plan or trial, and contractor and employer-of-record fees add up fast for larger teams."),
 ("Factorial","factorial","factorial.svg","From $8/user/month for Core; time, talent and finance modules by quote","No free plan; demo and tailored quote","Best HR software to buy module by module","4.5/5","https://factorial.com/pricing",
  "Factorial is the buy when you want to assemble HR piece by piece instead of paying for a suite on day one. Core, from $8 a user a month, covers the employee directory, onboarding and offboarding, payslip distribution, documents and legal e-signature. Time off, time tracking, performance, recruitment, expenses and IT modules are added through a tailored quote, so a 25-person company starts at a $200-a-month floor and pays more only for the modules it switches on. That flexibility suits European small businesses especially well. The catch is transparency: module prices are not published, so get the full quote in writing, with seat minimums for your market, before you sign. Start with a demo on your real org chart, then buy Core plus the two modules your team will use weekly.",
  "Modular pricing, documents and e-signature in Core, and strong coverage for European teams.",
  "Only the $8 starting price is published, modules need a quote, and there is no free plan."),
 ("BambooHR","bamboohr","bamboohr.svg","Core flat $250/month up to 25 employees; over 25, from $10.25/employee/month","No free plan; quote and demo route","Best HR software to buy for a growing company","4.6/5","https://www.bamboohr.com/pricing",
  "BambooHR is the buy when headcount is heading past 25 and spreadsheets are breaking. Core is a flat $250 a month for 25 or fewer employees, which sounds steep for a team of eight — that is $31.25 a head — but at 25 people it works out at $10 a head, and above 25 pricing starts at $10.25 an employee a month with volume discounts. For that you get clean employee records, a report builder, hiring with applicant tracking, onboarding, time off and benefits tracking in one polished system your managers will actually open. Pro at a flat $425 up to 25 staff adds performance reviews and recognition. Do the honest math first: under 15 people, Zoho People or Homebase will cost far less. Start with a demo, get the quote in writing, then buy Core when hiring and onboarding volume justify it.",
  "Polished records, hiring and onboarding in one system, and published flat rates for teams up to 25.",
  "The $250 flat rate is expensive per head for very small teams, and buying runs through a quote."),
 ("Gusto","gusto","gusto.svg","Simple $49/month + $6/person; Plus $80 + $12/person; Premium $180 + $22/person","No free plan; month-to-month, no contract","Best HR software to buy when payroll is the pain","4.6/5","https://gusto.com/resources/guides/best-payroll-small-business",
  "Gusto is the buy when payroll, not HR records, is what keeps you up at night. Simple at $49 a month plus $6 a person runs full-service payroll in one state with unlimited runs, direct deposit, automatic tax filings and basic PTO, so a five-person US team pays $79 a month and stops calculating withholdings by hand. Plus at $80 plus $12 a person adds multi-state payroll, time tracking and next-day pay, and Premium at $180 plus $22 adds a named advisor and deeper HR guidance. Pair Gusto with Zoho People free for records and leave, and a small US business covers HR and payroll without an enterprise suite. Confirm the current base and per-person fees on the pricing page before you commit, then buy Simple month to month and upgrade only when a second state or time tracking forces it.",
  "Payroll, tax filings and benefits in one place, clear base-plus-per-person pricing, and no long contract.",
  "US-focused, no free plan, and the base fee makes it pricey for a team of one or two."),
]
rows="\n".join(f"<tr><td>{t[0]}</td><td>{t[3]}</td><td>{t[4]}</td><td>{t[5]}</td><td>{t[6]}</td></tr>" for t in tools)
sections=""
for i,t in enumerate(tools,1):
    sections+=f'''
<h2>{i}. {t[0]} — {t[5].lower()}</h2>
<figure class="post-fig"><img class="post-inline-img" src="/images/{t[2]}" alt="{t[0]} logo" loading="lazy"><figcaption>{t[0]} — {t[3]}.</figcaption></figure>
<p><strong>Price:</strong> {t[3]}. <strong>Free plan:</strong> {t[4]}. <strong>Best for:</strong> {t[5]}. See our <a href="/product/{t[1]}"><strong>{t[0]} price and free plan</strong></a> page before you buy, and start free or on the demo first.</p>
<p>{t[8]}</p>
<p><strong>Pros:</strong> {t[9]}</p>
<p><strong>Cons:</strong> {t[10]}</p>
<p><a class="btn buy" href="/product/{t[1]}">Try {t[0]} free / Buy now</a></p>'''

sources=" • ".join(f'<a href="{t[7]}" rel="sponsored nofollow">{t[0]} pricing</a>' for t in tools)
body=f'''<p>The best HR software to buy for a small business in 2026 starts free: Zoho People covers up to 5 users at $0 with paid plans from $1.25 a user a month billed yearly, Homebase is free for one location with up to 10 employees, and Deel HR Core is $5 an employee for global teams. Start free today where a free plan exists, run one real leave cycle, then buy the tool that matches your team size.</p>
<p>HR software splits into three camps: core HR records and leave, scheduling for hourly teams, and payroll or global hiring. Buying the wrong camp means paying enterprise prices to solve a rota problem. We ranked these six by starting price, free-plan usefulness and fit for small teams. Browse our <a href="/category/business-crm"><strong>business and CRM tools to buy</strong></a> and <a href="/free-tools"><strong>free tools and trials</strong></a>, shortlist two from the table, and test both with your real employee list before paying.</p>
<h2>Best HR software to buy at a glance: prices and free plans</h2>
<table><tr><th>Tool</th><th>Price</th><th>Free plan</th><th>Best for</th><th>Rating</th></tr>
{rows}</table>
<p>Here is the honest budget math. A team of five or fewer can stay at $0 on Zoho People free, and a single-location hourly team of ten can stay at $0 on Homebase Basic. The first paid step worth taking is Zoho People Essential HR from $1.25 a user billed yearly, or Homebase Essentials at $24 a location billed yearly once you pass ten employees. Deel HR Core at $5 and Factorial from $8 buy global reach and modules, BambooHR Core is a flat $250 a month up to 25 staff, and Gusto Simple at $49 plus $6 a person buys US payroll. Price the full stack with our <a href="/tools/saas-cost-calculator"><strong>SaaS cost calculator</strong></a>, track hours with our <a href="/blog/best-time-tracking-tools"><strong>best time tracking tools</strong></a> picks, and plan new starters with our <a href="/blog/employee-onboarding-checklist"><strong>employee onboarding checklist</strong></a>.</p>
{sections}
<h2>Which HR software should you choose?</h2>
<p>Start free with <a href="/product/zoho-people"><strong>Zoho People</strong></a> for records and leave, or <a href="/product/homebase"><strong>Homebase</strong></a> when shifts and clock-ins are the daily problem. Buy <a href="/product/deel"><strong>Deel</strong></a> when contractors or employees sit in other countries, <a href="/product/factorial"><strong>Factorial</strong></a> when you want modules added one by one, <a href="/product/bamboohr"><strong>BambooHR</strong></a> when you are growing past 25 people, and <a href="/product/gusto"><strong>Gusto</strong></a> when US payroll is the pain. Remote teams should also read our <a href="/blog/best-productivity-tools-remote-teams"><strong>best productivity tools for remote teams</strong></a> guide, and anyone unsure can use the <a href="/tool-finder"><strong>Tool Finder</strong></a>.</p>
<h2>Common HR software mistakes to avoid</h2>
<p>Do not pay per-employee prices before you need them — a five-person team on a $250 flat plan is burning money a free plan would save. Do not ignore seat minimums and flat rates: they decide your real bill, not the headline price. And do not buy payroll, scheduling and HR records in one suite until you know which of the three actually hurts. Our <a href="/blog/best-automation-tools-small-business"><strong>best automation tools for small business</strong></a> guide covers the admin around HR in more detail.</p>
<h2>Frequently asked questions</h2>
<h3>What is the best HR software to buy first for a small business?</h3>
<p>Zoho People is the best HR software to start with for most small teams: free for up to 5 users, Essential HR from $1.25 a user billed yearly. Homebase suits hourly shift teams, Deel suits global teams, and Gusto suits US payroll.</p>
<h3>Which HR software is cheapest?</h3>
<p>Zoho People and Homebase both have real free plans. The cheapest paid seat here is Zoho People Essential HR from $1.25 a user a month billed yearly, followed by Deel HR Core at $5 and Factorial from $8.</p>
<h3>How much should a small business pay for HR software?</h3>
<p>Most small teams should pay $0 to $5 an employee a month: free on Zoho People or Homebase, from $1.25 for Zoho People Essential HR, or $5 for Deel HR Core. Pay flat suite prices like BambooHR Core at $250 a month only when headcount and hiring volume justify them.</p>
<h3>Is there free HR software worth starting with?</h3>
<p>Yes. Zoho People free covers up to 5 users with records, leave and documents, and Homebase Basic is free for one location with up to 10 employees. That is enough to run real HR admin before you pay anything.</p>
<h3>Do I need HR software, payroll software, or both?</h3>
<p>If leave, records and onboarding are the mess, start with HR software like Zoho People. If calculating pay and tax filings is the mess, buy payroll like Gusto. Many small businesses run Zoho People free for HR beside Gusto for payroll.</p>
<h2>How we chose these HR tools</h2>
<p>Methodology: starting prices, flat rates, seat minimums and free-plan limits were checked on 26 December 2026 against vendor pricing pages and December 2026 pricing reports. Editor ratings are our judgment based on price, free-plan usefulness and fit for small teams, not user reviews, and we do not claim hands-on testing. Confirm the current price, regional limits and quote terms on the seller site before you buy, because HR pricing changes often.</p>
<p><strong>Sources (official pricing pages):</strong> {sources}</p>'''

post={'slug':'best-hr-software-small-business','title':'Best HR Software to Buy in 2026: 6 Picks From $1.25','meta':'Best HR software to buy in 2026: Zoho People free for 5 users, from $1.25, Homebase free for 10, Deel HR $5. 6 picks — start free today.','category':'Business & CRM','image':'/images/best-hr-software-small-business.svg','read':'9 min read','date':'26 December 2026','date_short':'26 Dec 2026','updated':'26 December 2026','excerpt':'Zoho People free for 5 users is the best HR software to start with, Homebase free suits hourly teams, and Deel HR $5 fits global staff — start free today.','body':body}
src=open('build_blog.py').read()
assert 'best-hr-software-small-business' not in src
assert ' vs ' not in post['title'].lower()
src=src.replace('\nCOMMERCIAL = {','\nPOSTS += ['+repr(post)+']\n\nCOMMERCIAL = {',1)
src=src.replace('("best-e-signature-tools","best-invoicing-tools","best-time-tracking-tools",)','("best-e-signature-tools","best-invoicing-tools","best-time-tracking-tools","best-hr-software-small-business",)',1)
open('build_blog.py','w').write(src)
print('bold internal links:',len(re.findall(r'<a href="/[^"]+"><strong>',body)),'| words:',len(re.sub(r'<[^>]+>',' ',body).split()))
