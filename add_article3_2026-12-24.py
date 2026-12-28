import re, base64, io
from PIL import Image
src_img='images/media-generation-wide-1200x600-advanced-present-0-964457eb-71d7-46b9-bdda-f5298bf80982.webp'
im=Image.open(src_img).convert('RGB').resize((1200,600))
buf=io.BytesIO(); im.save(buf,'JPEG',quality=82)
b64=base64.b64encode(buf.getvalue()).decode()
open('images/best-online-course-platforms.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 600" width="1200" height="600"><image href="data:image/jpeg;base64,{b64}" width="1200" height="600"/></svg>')
im.save('images/best-online-course-platforms.webp','WEBP',quality=82)

tools=[
 ("Systeme.io","systeme-io","systeme.svg","Free plan; Startup $17/month or $170/year","Free: 1 course, 500 students, 2,000 contacts, 0% platform fee","Best online course platform to buy first on a small budget","4.7/5","https://systeme.io/pricing",
  "Systeme.io is the course platform to buy first when money is tight and you still need the full selling setup. The free plan holds one course for up to 500 students, plus sales funnels and email for 2,000 contacts, and Systeme.io takes 0% platform fees on every plan. A language tutor can publish a first course, collect emails with a free lesson, and sell through a funnel without paying for three separate tools. Start free today, make your first sales, then buy Startup at $17 a month, or $170 a year, for 5 courses and 5,000 contacts. Watch the free plan limit: sales stop at a $10,000 lifetime cap, so upgrade before a launch pushes you over it.",
  "Real free plan, 0% platform fees, funnels and email included, lowest paid price here.",
  "Free plan caps at 1 course and $10,000 lifetime sales, and you connect your own Stripe or PayPal."),
 ("Gumroad","gumroad","gumroad.svg","No monthly fee; 10% + 50 cents per direct sale","Free to start, you pay only when you sell","Best no-monthly-fee start for a first mini course","4.5/5","https://gumroad.com/pricing",
  "Gumroad is the buy when you want a course or workshop selling today with no monthly bill at all. There is no subscription: Gumroad takes 10% plus 50 cents on each direct sale, plus card processing, and 30% when a buyer finds you through its Discover marketplace. It also handles sales tax as merchant of record, which saves a new seller real paperwork. A designer selling a $40 mini course keeps about $34.24 after the platform and card fees on a direct sale. That math works for testing an idea, but it gets expensive fast: at 50 sales of $50 a month, Gumroad platform fees alone pass $275. Start free today to prove demand, then move to a flat monthly plan once sales are steady.",
  "No monthly fee, fast setup, sales tax handled for you, Discover marketplace can bring buyers.",
  "10% plus 50 cents per direct sale adds up, 30% on Discover sales, and no real course school or email system."),
 ("Teachable","teachable","teachable.svg","Starter $29/month billed yearly ($39 monthly) + 7.5% fee; Builder $69 yearly","7-day free trial, no free plan","Best polished course school to buy for coaching brands","4.6/5","https://teachable.com/pricing",
  "Teachable is the buy when you want a clean, professional course school that students trust on sight. Starter costs $29 a month billed yearly, or $39 monthly, for up to 5 published products, with coupons, order bumps, student apps and tax handling through Teachable Payments. The catch is the 7.5% transaction fee on Starter, charged on top of card processing. On $1,000 of monthly sales that fee is $75, which already costs more than upgrading to Builder at $69 a month billed yearly with a 0% Teachable fee. So treat Starter as a launch plan: start with the 7-day free trial, publish one real course, and budget the Builder upgrade into your first good month.",
  "Polished student experience, apps included, order bumps and cart recovery, tax handling built in.",
  "7.5% fee on Starter, only 5 products on Starter, and no free plan."),
 ("ClickFunnels","clickfunnels","clickfunnels.svg","Launch $97/month or $970/year (about $81/month)","14-day free trial, no free plan","Best funnel-first course platform to buy for paid ads","4.6/5","https://www.clickfunnels.com/pricing",
  "ClickFunnels is the buy when your course sells through funnels and paid ads, not through a course catalog. Launch at $97 a month, or $970 a year, includes 3 courses, 3 communities, 10,000 contacts and 50,000 emails a month, so the landing page, checkout, upsells, course area and email all live in one account. A coach running a webinar funnel can register students, sell a $297 course with an order bump, and deliver lessons without stitching tools together. Start with the 14-day free trial and build your real funnel before paying. If you only need a course school with no funnel, this price is hard to justify, so buy it for the selling system, not the lessons alone.",
  "Funnels, checkout, email, courses and community in one bill, strong for webinar and ad sales.",
  "Expensive at $97 a month, only 3 courses on Launch, and no free plan."),
 ("Thinkific","thinkific","thinkific.svg","Start $82/month billed yearly ($978/year) or $109 monthly","30-day free trial, no free plan for new accounts","Best structured course school to buy for serious teaching","4.6/5","https://www.thinkific.com/pricing",
  "Thinkific is the buy when teaching structure matters most: unlimited courses on Start, with quizzes, assignments, certificates, bundles, memberships and live cohorts. Start costs $82 a month billed yearly, $978 a year, or $109 month to month, and includes one community and 200 GB of video bandwidth a month. A training company selling a certification course with graded assignments and payment plans will feel at home here. Start with the 30-day free trial and build one full module with a quiz before you pay. Be honest about the jump in price, though: there is no cheap entry plan for new accounts, so Thinkific suits creators who already have students or a clear launch plan.",
  "Unlimited courses, assignments and certificates, memberships and bundles, strong teaching tools.",
  "High entry price at $82 a month billed yearly, no free plan, and selling tools cost extra effort."),
 ("Kajabi","kajabi","kajabi.svg","Basic $143/month billed yearly ($1,716/year) or $179 monthly","14-day free trial, no free plan","Best all-in-one premium platform to buy for established creators","4.7/5","https://kajabi.com/pricing",
  "Kajabi is the premium buy when your course business already earns and you want one polished system for courses, website, email, funnels and community. Basic costs $143 a month billed yearly, $1,716 a year, or $179 monthly, for 5 products and 2,500 contacts, with no Kajabi revenue share. An established coach replacing a website builder, email tool, course host and community platform can come out ahead on one bill and one login. Start with the 14-day free trial only if you can test it properly that week. For a first course with no audience yet, $1,716 a year is money better spent on making and marketing the course, so buy Kajabi after sales prove the model.",
  "Complete all-in-one system, no revenue share, polished website and community, one login.",
  "Most expensive here at $143 a month billed yearly, 5 products and 2,500 contacts on Basic."),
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
body=f'''<p>The best online course platforms to buy in 2026 start with Systeme.io, free for one course and then $17 a month, Gumroad with no monthly fee and 10% plus 50 cents per sale, and Teachable Starter at $29 a month billed yearly for a polished course school. Start free today, sell one real course, then buy the platform your sales can support.</p>
<p>A course platform earns its money when students can buy, log in and finish lessons without you fixing links every week. The real cost is not only the monthly price: transaction fees, product limits and contact caps decide what you keep from each sale. We ranked these six by starting price, free start and fit for first-time and growing creators. Browse our <a href="/category/marketing-seo"><strong>marketing tools to buy</strong></a> and <a href="/free-tools"><strong>free tools and trials</strong></a>, shortlist two from the table, and publish the same first lesson in both before paying.</p>
<h2>Best online course platforms to buy at a glance: prices and free plans</h2>
<table><tr><th>Tool</th><th>Price</th><th>Free plan</th><th>Best for</th><th>Rating</th></tr>
{rows}</table>
<p>Here is the honest budget math. Systeme.io free, then $17 a month, and Gumroad at no monthly fee keep a first course near $0 to $204 a year. Teachable Starter at $348 a year plus 7.5% of sales suits a launch, while ClickFunnels Launch at $970 a year and Thinkific Start at $978 a year are serious yearly commitments. Kajabi Basic at $1,716 a year only makes sense when it replaces several tools you already pay for. Price your full stack with our <a href="/tools/saas-cost-calculator"><strong>SaaS cost calculator</strong></a>, plan the selling side with our <a href="/blog/best-sales-funnel-tools"><strong>best sales funnel tools</strong></a> guide, and keep early spending tight with our <a href="/blog/best-ai-tools-under-20"><strong>best AI tools under $20</strong></a> list.</p>
{sections}
<h2>Which online course platform should you choose?</h2>
<p>Buy <a href="/product/systeme-io"><strong>Systeme.io</strong></a> first for the free start and 0% platform fees, <a href="/product/gumroad"><strong>Gumroad</strong></a> for a no-monthly-fee test, and <a href="/product/teachable"><strong>Teachable</strong></a> for a polished course school. Choose <a href="/product/clickfunnels"><strong>ClickFunnels</strong></a> when funnels and ads drive sales, <a href="/product/thinkific"><strong>Thinkific</strong></a> for structured teaching with assignments and certificates, and <a href="/product/kajabi"><strong>Kajabi</strong></a> when an established business wants one premium system. Creators should also read our <a href="/blog/best-ai-tools-content-creators"><strong>best AI tools for content creators</strong></a> guide, sellers our <a href="/blog/best-email-marketing-software-small-business"><strong>best email marketing software</strong></a> picks, and anyone unsure can use the <a href="/tool-finder"><strong>Tool Finder</strong></a>.</p>
<h2>Common course platform mistakes to avoid</h2>
<p>Do not buy a $1,716 yearly plan before your first sale proves students will pay. Do not ignore transaction fees: 7.5% on Teachable Starter and 10% plus 50 cents on Gumroad quietly cost more than a flat monthly plan once sales grow. And do not build your whole course inside a trial you cannot finish; publish one paid lesson first, then expand. Our <a href="/blog/best-ai-video-tools"><strong>best AI video tools</strong></a> guide helps with lesson recording.</p>
<h2>Frequently asked questions</h2>
<h3>What is the best online course platform to buy first?</h3>
<p>Systeme.io is the best online course platform to buy first for most creators, because the free plan holds one course for 500 students with 0% platform fees, and Startup is only $17 a month. Gumroad is better for a no-monthly-fee test, and Teachable Starter at $29 a month billed yearly is better for a polished course school.</p>
<h3>Which online course platform is cheapest?</h3>
<p>Systeme.io free and Gumroad with no monthly fee are the cheapest starts. Systeme.io Startup at $17 a month is the cheapest paid plan here, followed by Teachable Starter at $29 a month billed yearly plus a 7.5% fee, Thinkific Start at $82 billed yearly and Kajabi Basic at $143 billed yearly.</p>
<h3>How much should a beginner pay for a course platform?</h3>
<p>Most beginners should pay $0 to $29 a month: Systeme.io free or $17 Startup, Gumroad fees only when you sell, or Teachable Starter $29 billed yearly. Pay $82 to $143 a month for Thinkific or Kajabi only after course sales already cover the bill.</p>
<h3>Do course platforms take a cut of my sales?</h3>
<p>Some do. Gumroad takes 10% plus 50 cents per direct sale and Teachable Starter takes 7.5%, while Systeme.io takes 0% platform fees on every plan and Kajabi takes no revenue share. Card processing fees apply on top almost everywhere.</p>
<h3>Can I sell a course for free?</h3>
<p>Yes. Systeme.io free lets you sell one course to up to 500 students with 0% platform fees, up to a $10,000 lifetime sales cap, and Gumroad charges no monthly fee, only 10% plus 50 cents when you sell. Start free today and upgrade after real sales.</p>
<h2>How we chose these online course platforms</h2>
<p>Methodology: starting prices, fees and free-plan limits were checked on 24 December 2026 against vendor pricing pages and December 2026 pricing reports. Editor ratings are our judgment based on price, free start and fit for creators, not user reviews, and we do not claim hands-on testing. Confirm the current price and fee on the seller site before you buy, because course platform pricing changes often.</p>
<p><strong>Sources (official pricing pages):</strong> {sources}</p>'''

post={'slug':'best-online-course-platforms','title':'Best Online Course Platforms to Buy in 2026: 6 Picks From $0 Free','meta':'Best online course platforms to buy in 2026: Systeme.io free then $17, Gumroad no monthly fee, Teachable $29 yearly. 6 picks — start free today.','category':'Marketing & SEO','image':'/images/best-online-course-platforms.svg','read':'9 min read','date':'24 December 2026','date_short':'24 Dec 2026','updated':'24 December 2026','excerpt':'Systeme.io free then $17 is the best online course platform to buy first, Gumroad has no monthly fee, and Teachable is $29 billed yearly — start free today.','body':body}
src=open('build_blog.py').read()
assert 'best-online-course-platforms' not in src
assert ' vs ' not in post['title'].lower()
src=src.replace('\nCOMMERCIAL = {','\nPOSTS += ['+repr(post)+']\n\nCOMMERCIAL = {',1)
src=src.replace('("best-ai-video-tools","best-ai-image-generator-tools",)','("best-ai-video-tools","best-ai-image-generator-tools","best-online-course-platforms",)',1)
open('build_blog.py','w').write(src)
print('bold internal links:',len(re.findall(r'<a href="/[^"]+"><strong>',body)),'| words:',len(re.sub(r'<[^>]+>',' ',body).split()))
