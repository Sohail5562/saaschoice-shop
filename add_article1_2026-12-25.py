import re, base64, io
from PIL import Image
src_img='images/media-generation-advanced-presentation-style-wi-0-bf202b2f-efbe-4fae-b574-2bd1ea6a7cfb.webp'
im=Image.open(src_img).convert('RGB').resize((1200,600))
buf=io.BytesIO(); im.save(buf,'JPEG',quality=82)
b64=base64.b64encode(buf.getvalue()).decode()
open('images/best-cold-email-tools.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 600" width="1200" height="600"><image href="data:image/jpeg;base64,{b64}" width="1200" height="600"/></svg>')
im.save('images/best-cold-email-tools.webp','WEBP',quality=82)
# Snov.io product monogram (same style as other product icons)
open('images/snov-io.svg','w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 128 128" role="img"><title>Snov.io</title><rect width="128" height="128" rx="24" fill="#5b5bd6"/><text x="64" y="82" font-family="Arial, sans-serif" font-size="52" font-weight="700" fill="#ffffff" text-anchor="middle">Sn</text></svg>')

# --- Add Snov.io product (new listing, verified price 25 Dec 2026) ---
site=open('build_site.py').read()
if "'Snov.io'" not in site:
    anchor="'/images/crisp.svg'),\n]"
    assert anchor in site
    snov="'/images/crisp.svg'),\n ('Snov.io','Marketing & SEO','$36.75','/month Starter billed yearly; $49 monthly; free plan','https://snov.io/pricing','snov.io','Sn','#5b5bd6','Cold Email','Cold email outreach with lead finding and verification in one account — Starter covers 1,500 credits and 5,000 recipients a month with unlimited warm-ups and team seats.','Free plan: 50 credits & 100 recipients a month|Starter: 1,500 credits & 5,000 recipients|Unlimited warm-ups & team seats on Starter|Email finder and verifier included','/images/snov-io.svg'),\n]"
    site=site.replace(anchor,snov,1)
    ed=" 'Crisp': (4.5, 'Small teams wanting flat-price live chat', 'Free for 2 seats|Flat workspace price|No per-agent surprise'),\n}"
    assert ed in site
    site=site.replace(ed," 'Crisp': (4.5, 'Small teams wanting flat-price live chat', 'Free for 2 seats|Flat workspace price|No per-agent surprise'),\n 'Snov.io': (4.5, 'Founders who want leads and sending in one tool', 'Free plan renews monthly|Finder, verifier and campaigns together|Unlimited seats on Starter'),\n}",1)
    # FREE entry after Crisp free line
    m=re.search(r" 'Crisp': \('Free Plan'.*\n",site)
    assert m
    site=site[:m.end()]+" 'Snov.io': ('Free Plan','Free Trial plan renews monthly with 50 credits, 100 recipients and 1 warm-up slot. Starter is $36.75/month billed yearly ($49 monthly) with 1,500 credits and 5,000 recipients a month.'),\n"+site[m.end():]
    open('build_site.py','w').write(site)
    print('Snov.io product added')
else:
    print('Snov.io already present')

tools=[
 ("Smartlead","smartlead","smartlead.svg","Base $32/month billed yearly ($39 monthly), 2,000 contacts and 6,000 sends a month","14-day free trial; no permanent free plan","Best cold email tool to buy first for volume sending","4.6/5","https://www.smartlead.ai/pricing",
  "Smartlead is the cold email tool to buy first when sending volume is the job. Base at $32 a month billed yearly gives 2,000 stored contacts, 6,000 sends a month, unlimited mailboxes and warm-up, so a solo founder can run a real campaign to 500 prospects with three follow-ups and still stay inside the plan. The master inbox keeps replies from every mailbox in one place, which is where small teams usually lose leads. Use the 14-day free trial on one real offer and one clean list, then buy Base yearly only if replies come in. Move up when contacts pass 2,000, not before.",
  "Lowest yearly price here, unlimited mailboxes and warm-up, master inbox for replies.",
  "No permanent free plan, and Base has no CRM or API, so integrations need a higher plan."),
 ("Hunter.io","hunter-io","hunter-io.svg","Starter $34/month billed yearly ($49 monthly), 2,000 credits a month","Free plan: 50 credits a month, 1 connected account","Best cold email tool to buy for finding verified emails","4.6/5","https://hunter.io/pricing",
  "Hunter.io is the buy when your problem is finding the right work email before you send anything. Starter at $34 a month billed yearly gives 2,000 credits a month for finding and verifying addresses, plus sequences for up to 2,500 recipients and unlimited team members sharing one credit pool. A freelancer targeting 200 agency owners a month can find, verify and email them without buying a separate database. Start free today with 50 credits on your exact niche, check how many addresses Hunter actually finds, then buy Starter yearly when weekly prospecting becomes routine.",
  "Finder, verifier and sequences in one tool, unlimited users, real free plan to test.",
  "Credits decide real cost, and 50 free credits run out fast on a big list."),
 ("Snov.io","snov-io","snov-io.svg","Starter $36.75/month billed yearly ($49 monthly), 1,500 credits and 5,000 recipients a month","Free plan renews monthly: 50 credits and 100 recipients","Best all-in-one cold email tool to buy for small teams","4.5/5","https://snov.io/pricing",
  "Snov.io is the buy when a small team wants lead finding, verification and campaigns under one login without per-seat pricing. Starter at $36.75 a month billed yearly covers 1,500 credits, 5,000 recipients a month, unlimited warm-ups and unlimited team seats, so a founder and a salesperson can work the same campaigns for one flat bill. That matters when a second hire would double a per-seat tool. Start free today on the monthly-renewing free plan with 50 credits and 100 recipients, send one small campaign, then buy Starter yearly when the reply rate proves the offer.",
  "Leads, verification and sending together, unlimited seats, free plan that renews monthly.",
  "Starter price rose in December 2026, and credits plus recipients both cap your volume."),
 ("Instantly","instantly","instantly.svg","Growth $37.60/month billed yearly ($47 monthly), 1,000 contacts and 5,000 emails a month","14-day free trial; no permanent free plan","Best cold email tool to buy for agencies scaling inboxes","4.6/5","https://instantly.ai/pricing",
  "Instantly is the buy for agencies and lead-gen teams that scale by adding mailboxes, not by sending more from one inbox. Growth at $37.60 a month billed yearly includes unlimited email accounts, unlimited warm-up, 1,000 uploaded contacts and 5,000 emails a month, which suits a first client campaign with careful daily limits per inbox. The honest catch is contacts: 1,000 stored contacts fills quickly, and lead data is a separate credits subscription, so budget both before you promise a client volume. Use the 14-day free trial with real mailboxes, then buy Growth yearly when deliverability holds.",
  "Unlimited mailboxes and warm-up on the entry plan, built for agency sending.",
  "Only 1,000 contacts on Growth, and lead credits cost extra on top of sending."),
 ("Apollo.io","apollo-io","apollo-io.svg","Basic $49/user/month billed annually ($65 monthly), 30,000 credits per user a year","Free plan: 75 credits a month and 2 sequences","Best cold email tool to buy with a built-in B2B database","4.6/5","https://www.apollo.io/pricing",
  "Apollo.io is the buy when you need the prospect database and the sending tool together. Basic at $49 a user a month billed annually gives 30,000 credits per user a year, unlimited sequences and CRM integrations, so a salesperson can build a list of operations managers at 50-person companies and email them the same day. Per-seat pricing is the trade-off: three reps on Basic cost $147 a month billed annually, far more than flat-price rivals. Start free today with 75 credits a month to test data quality in your niche, then buy one Basic seat first and add seats only for people who send daily.",
  "Large B2B database with sequences built in, generous credits, free plan to start.",
  "Per-seat price adds up fast for teams, and free credits are small."),
 ("lemlist","lemlist","lemlist.svg","Email plan $55/month billed yearly ($69 monthly), 50,000 emails a month, unlimited users","14-day free trial; no permanent free plan","Best cold email tool to buy for personalised team outreach","4.6/5","https://www.lemlist.com/pricing",
  "lemlist is the buy when personalisation is how you win replies: custom images, personalised landing touches and sequences a whole team can run for one flat price. The Email plan at $55 a month billed yearly covers 50,000 emails a month with unlimited users and senders, plus a lead database, email finder, warm-up and deliverability tools. For a five-person sales team that flat bill beats per-seat rivals quickly. It is overkill for one founder sending 500 emails a month, who should start cheaper. Use the 14-day free trial on your best segment, then buy yearly when the team sends every week.",
  "Flat team price with unlimited users, strong personalisation, huge send allowance.",
  "Highest entry price here, and 50,000 emails is far more than a beginner needs."),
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
body=f'''<p>The best cold email tools to buy in 2026 start with Smartlead Base at $32 a month billed yearly for volume sending, Hunter.io Starter at $34 billed yearly for finding verified emails, and Snov.io Starter at $36.75 billed yearly for leads and campaigns in one tool. Start free today where a free plan exists, test one real offer, then buy the tool that matches your monthly send volume.</p>
<p>Cold email tools charge in three different ways: by contacts and sends, by credits for finding emails, or per seat. Buying the wrong model is how a $32 plan becomes a $147 bill. We ranked these six by starting price, free-plan usefulness and fit for founders, agencies and sales teams. Browse our <a href="/category/marketing-seo"><strong>marketing and SEO tools to buy</strong></a> and <a href="/free-tools"><strong>free tools and trials</strong></a>, shortlist two from the table, and test both on the same 100-prospect list before paying.</p>
<h2>Best cold email tools to buy at a glance: prices and free plans</h2>
<table><tr><th>Tool</th><th>Price</th><th>Free plan</th><th>Best for</th><th>Rating</th></tr>
{rows}</table>
<p>Here is the honest budget math. A solo founder sending to 500 prospects a month fits Smartlead Base at $32, Hunter.io Starter at $34 or Snov.io Starter at $36.75 a month billed yearly — under $450 a year. Instantly Growth at $37.60 billed yearly suits agencies adding mailboxes, but lead data costs extra. Apollo.io Basic at $49 a user billed annually and lemlist Email at $55 billed yearly earn their place when a database or a whole team is involved. Price the full stack with our <a href="/tools/saas-cost-calculator"><strong>SaaS cost calculator</strong></a>, pair outreach with our <a href="/blog/best-email-marketing-software-small-business"><strong>best email marketing software for small business</strong></a> guide, and automate follow-ups with our <a href="/blog/best-automation-tools-small-business"><strong>best automation tools for small business</strong></a> picks.</p>
{sections}
<h2>Which cold email tool should you choose?</h2>
<p>Buy <a href="/product/smartlead"><strong>Smartlead</strong></a> first for volume sending, <a href="/product/hunter-io"><strong>Hunter.io</strong></a> for finding verified emails, and <a href="/product/snov-io"><strong>Snov.io</strong></a> for leads plus campaigns in one flat-price tool. Choose <a href="/product/instantly"><strong>Instantly</strong></a> to scale agency mailboxes, <a href="/product/apollo-io"><strong>Apollo.io</strong></a> for a built-in B2B database, and <a href="/product/lemlist"><strong>lemlist</strong></a> for personalised team outreach. Startups should also read our <a href="/blog/best-crm-for-startups"><strong>best CRM for startups</strong></a> picks to manage replies, and anyone unsure can use the <a href="/tool-finder"><strong>Tool Finder</strong></a>.</p>
<h2>Common cold email mistakes to avoid</h2>
<p>Do not send cold campaigns from your main domain — one spam complaint can hurt your everyday email, so use a separate sending domain with warm-up. Do not buy a yearly plan before a free plan or trial proves replies on a small, verified list; volume on a bad offer only burns domains faster. And do not count seats wrong: Apollo.io at $49 a user is $147 a month for three reps, while lemlist and Snov.io stay flat. Our <a href="/blog/best-crm-software-small-business"><strong>best CRM software for small business</strong></a> guide covers where replies should land.</p>
<h2>Frequently asked questions</h2>
<h3>What is the best cold email tool to buy first?</h3>
<p>Smartlead Base at $32 a month billed yearly is the best cold email tool to buy first for most founders, with 2,000 contacts, 6,000 sends a month and unlimited mailboxes. Hunter.io Starter at $34 billed yearly is better when finding emails is the problem, and Snov.io Starter at $36.75 billed yearly is better for leads plus sending in one tool.</p>
<h3>Which cold email tool is cheapest?</h3>
<p>Smartlead Base at $32 a month billed yearly is the cheapest paid pick here, followed by Hunter.io Starter at $34 and Snov.io Starter at $36.75 billed yearly. Hunter.io, Snov.io and Apollo.io offer free plans, and Smartlead, Instantly and lemlist offer free trials, so you can start free today.</p>
<h3>How much should a small business pay for a cold email tool?</h3>
<p>Most small businesses should pay $32 to $55 a month billed yearly: Smartlead $32, Hunter.io $34, Snov.io $36.75, Instantly $37.60, Apollo.io $49 a user or lemlist $55. Pay more only when contact, credit or seat limits block real campaigns.</p>
<h3>Is there a free cold email tool worth starting with?</h3>
<p>Yes. Hunter.io free gives 50 credits a month, Snov.io free renews monthly with 50 credits and 100 recipients, and Apollo.io free gives 75 credits a month with 2 sequences. That is enough to test one offer on a small list before you pay.</p>
<h3>Do cold email tools include lead data?</h3>
<p>Some do. Apollo.io, Hunter.io, Snov.io and lemlist include lead finding or a database, while Smartlead and Instantly focus on sending and charge separately for lead credits. Check what your plan includes before comparing headline prices.</p>
<h2>How we chose these cold email tools</h2>
<p>Methodology: starting prices, credit and contact limits and free-plan terms were checked on 25 December 2026 against vendor pricing pages and December 2026 pricing reports. Editor ratings are our judgment based on price, free-plan usefulness and fit for founders, agencies and sales teams, not user reviews, and we do not claim hands-on testing. Confirm the current price and limits on the seller site before you buy, because cold email pricing changes often.</p>
<p><strong>Sources (official pricing pages):</strong> {sources}</p>'''

post={'slug':'best-cold-email-tools','title':'Best Cold Email Tools to Buy in 2026: 6 Picks From $32','meta':'Best cold email tools to buy in 2026: Smartlead $32, Hunter.io $34, Snov.io $36.75 yearly. 6 picks with free plans — start free today.','category':'Marketing & SEO','image':'/images/best-cold-email-tools.svg','read':'9 min read','date':'25 December 2026','date_short':'25 Dec 2026','updated':'25 December 2026','excerpt':'Smartlead at $32 is the best cold email tool to buy for volume sending, Hunter.io $34 for finding verified emails, and Snov.io $36.75 for leads plus campaigns — start free today.','body':body}
src=open('build_blog.py').read()
assert 'best-cold-email-tools' not in src
assert ' vs ' not in post['title'].lower()
src=src.replace('\nCOMMERCIAL = {','\nPOSTS += ['+repr(post)+']\n\nCOMMERCIAL = {',1)
src=src.replace('"2026-12-24" if p["slug"] in (','"2026-12-25" if p["slug"] in ("best-cold-email-tools",) else "2026-12-24" if p["slug"] in (',1)
open('build_blog.py','w').write(src)
print('bold internal links:',len(re.findall(r'<a href="/[^"]+"><strong>',body)),'| words:',len(re.sub(r'<[^>]+>',' ',body).split()))
