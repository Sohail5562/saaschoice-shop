import re, base64, io
from PIL import Image
src_img='images/media-generation-wide-1200x600-advanced-present-0-16dd64cd-2a7d-4a2e-853a-6b6ace277402.webp'
im=Image.open(src_img).convert('RGB').resize((1200,600))
buf=io.BytesIO(); im.save(buf,'JPEG',quality=82)
b64=base64.b64encode(buf.getvalue()).decode()
open('images/best-survey-tools-small-business.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 600" width="1200" height="600"><image href="data:image/jpeg;base64,{b64}" width="1200" height="600"/></svg>')
im.save('images/best-survey-tools-small-business.webp','WEBP',quality=82)

tools=[
 ("Tally","tally","tally.svg","Free unlimited forms and responses (fair use); Pro $24/month billed yearly ($290/year, $29 monthly)","Free plan: unlimited responses","Best survey tool to buy for most small businesses","4.8/5","https://tally.so/pricing",
  "Tally is the survey tool to buy first because its free plan has no response cap: unlimited forms and unlimited responses within fair use, with conditional logic, calculations, file uploads and Stripe payments included. A cafe running a feedback survey after every order, or a coach collecting intake answers before calls, can collect thousands of replies and still pay $0. You only pay when the form must carry your own brand: Pro at $24 a month billed yearly removes Tally branding, adds a custom domain and unlimited team members for one flat price, so a five-person team pays $290 a year total instead of per-seat fees. Start free today, send your first survey this week, and buy Pro only when branding or team access becomes the limit.",
  "Unlimited free responses, logic and payments on free, flat team pricing on Pro.",
  "Tally branding stays on free forms; advanced survey analysis is thinner than SurveyMonkey."),
 ("Google Forms","google-forms","google-forms.svg","Free with a Google account","Free plan: unlimited forms and responses","Best free survey tool to start with today","4.5/5","https://workspace.google.com/products/forms/",
  "Google Forms is the free survey tool to start with today if you already live in Google Workspace. It costs $0, answers land straight in Google Sheets, and anyone on your team can read the results without another login. For a quick staff poll, event RSVP or post-purchase question set, that speed beats paying for design. The trade-offs show up fast in customer-facing work: forms look plain, branching logic is basic, there is no payment collection, and you cannot remove Google branding or put the survey on your own domain. Use Google Forms free for internal and simple surveys, then move customer feedback to Tally free when you want logic, payments and a cleaner look without paying yet.",
  "Completely free, answers in Sheets, zero learning curve for Google users.",
  "Plain design, basic logic, no payments or custom domain."),
 ("Fillout","fillout","fillout.svg","Free 1,000 responses/month; Starter $15/month billed yearly ($19 monthly), 2,000 responses; Pro $40 yearly","Free plan: 1,000 responses a month","Best survey tool to buy for teams that share forms","4.6/5","https://www.fillout.com/pricing",
  "Fillout is the buy for a team where several people build and edit surveys together, because every plan includes unlimited seats and unlimited forms. The free plan already covers 1,000 responses a month with payments, scheduling, PDF generation and workflows, which is enough for a small agency running client feedback for a handful of accounts. Starter at $15 a month billed yearly raises the cap to 2,000 responses and adds signatures and your own logo, while Pro at $40 removes Fillout branding fully for customer-facing surveys. Because pricing is per workspace, not per seat, a six-person team pays the same $15 as one person. Start free, invite your team, and buy Starter when responses or branding push you there.",
  "Unlimited seats on every plan, generous 1,000-response free tier, payments included.",
  "Response caps return on paid tiers; full branding removal needs Pro."),
 ("Jotform","jotform","jotform.svg","Free Starter 5 forms, 100 submissions/month; Bronze $34/month billed yearly ($39 monthly), 1,000 submissions","Free plan: 100 submissions a month","Best survey tool to buy for payments and approvals","4.5/5","https://www.jotform.com/pricing/",
  "Jotform is the buy when a survey is really an intake process: application forms with file uploads, payment collection and approval steps in one place. A training company collecting registrations with payment, or a clinic taking intake forms with documents attached, gets templates for almost every use case and widgets for signatures and payments. The free Starter plan covers 5 forms and 100 submissions a month, enough to test one real process. Bronze at $34 a month billed yearly raises that to 25 forms and 1,000 submissions, which suits a busy small business running several forms at once. Start free with one form, watch the submission count for a month, then buy Bronze before a campaign pushes you past 100.",
  "Huge template library, payments, uploads and approvals in one tool.",
  "Free caps are tight: 5 forms and 100 submissions a month."),
 ("Typeform","typeform","typeform.svg","Free 10 responses/month; Basic $28/month billed yearly ($39 monthly), 100 responses; Plus $56 yearly, 1,000 responses","Free plan: 10 responses a month","Best survey tool to buy for customer-facing design","4.4/5","https://www.typeform.com/pricing/",
  "Typeform is the buy when how the survey feels decides whether people finish it. Questions appear one at a time in a clean, conversational flow, which suits lead qualification, product feedback and brand surveys where completion rate matters more than raw volume. Be honest about the math before you buy: free stops at 10 responses a month, Basic at $28 a month billed yearly covers 100 responses, and Plus at $56 covers 1,000 with branding removal. A business collecting 500 survey replies a month therefore pays $56 here against $0 on Tally free. Buy Typeform for high-value surveys where design lifts completion, and keep high-volume feedback on a free unlimited tool.",
  "Best-looking conversational surveys, strong completion experience.",
  "Expensive per response; free plan is only 10 responses a month."),
 ("SurveyMonkey","surveymonkey","surveymonkey.svg","Free Basic plan; Advantage $39/month billed yearly; Team Advantage $30/user/month billed yearly, 3-user minimum","Free plan: Basic, limited questions","Best survey tool to buy for research and benchmarks","4.4/5","https://www.surveymonkey.com/pricing/",
  "SurveyMonkey is the buy when the survey is research, not just feedback: template library, question bank, benchmarking against other surveys and deeper analysis for repeat quarterly programs. A company running employee engagement or market research every quarter gets structure that free form builders do not try to match. Price it with open eyes: the free Basic plan limits questions per survey, individual Advantage is $39 a month billed yearly, and Team Advantage at $30 per user a month has a three-user minimum, so the real floor is $90 a month or $1,080 a year. Start on the free Basic plan to test your question set, then buy Advantage for one researcher or Team Advantage when several people run programs together.",
  "Research templates, benchmarking and analysis depth for repeat programs.",
  "Team pricing starts at $90/month with the 3-user minimum."),
]
rows="\n".join(f"<tr><td>{t[0]}</td><td>{t[3]}</td><td>{t[4]}</td><td>{t[5]}</td><td>{t[6]}</td></tr>" for t in tools)
sections=""
for i,t in enumerate(tools,1):
    sections+=f'''
<h2>{i}. {t[0]} — {t[5].lower()}</h2>
<figure class="post-fig"><img class="post-inline-img" src="/images/{t[2]}" alt="{t[0]} logo" loading="lazy"><figcaption>{t[0]} — {t[3]}.</figcaption></figure>
<p><strong>Price:</strong> {t[3]}. <strong>Free plan:</strong> {t[4]}. <strong>Best for:</strong> {t[5]}. See our <a href="/product/{t[1]}"><strong>{t[0]} price and free plan</strong></a> page before you buy, and start with the free plan first where one exists.</p>
<p>{t[8]}</p>
<p><strong>Pros:</strong> {t[9]}</p>
<p><strong>Cons:</strong> {t[10]}</p>
<p><a class="btn buy" href="/product/{t[1]}">Try {t[0]} / Buy now</a></p>'''

sources=" • ".join(f'<a href="{t[7]}" rel="sponsored nofollow">{t[0]} pricing</a>' for t in tools)
body=f'''<p>The best survey tools for small business in 2026 start with Tally free for unlimited responses, Google Forms free for quick internal polls, and Fillout free for 1,000 responses a month with unlimited team seats. Jotform adds payments and approvals from $34 a month billed yearly, while Typeform and SurveyMonkey suit design-led and research surveys.</p>
<p>Survey pricing punishes success when a tool charges per response: collect 500 replies a month and Typeform Plus costs $56, Jotform Bronze $34, Fillout free still covers you, and Tally free has no cap at all. That is why the smart order is free first, paid only for branding, seats or analysis. We ranked these six by free-plan usefulness, response limits, team pricing and fit for small businesses. Browse our <a href="/category/business-crm"><strong>business and CRM tools to buy</strong></a> and <a href="/free-tools"><strong>free tools and trials</strong></a>, then launch one real survey on a free plan this week before spending anything.</p>
<h2>Best survey tools for small business at a glance: prices and free plans</h2>
<table><tr><th>Tool</th><th>Price</th><th>Free plan</th><th>Best for</th><th>Rating</th></tr>
{rows}</table>
<p>Here is the honest first-year math. A solo owner collecting feedback pays $0 on Tally or Google Forms, $180 a year on Fillout Starter, $290 on Tally Pro for branding, $336 on Typeform Basic or $408 on Jotform Bronze. A five-person team pays $290 flat on Tally Pro, $180 on Fillout Starter with unlimited seats, or $1,800 a year on SurveyMonkey Team Advantage. Price your full stack with our <a href="/tools/saas-cost-calculator"><strong>SaaS cost calculator</strong></a>, turn replies into leads with our <a href="/blog/best-form-builder-tools"><strong>best form builder tools</strong></a> guide, and follow up by email with our <a href="/blog/best-email-marketing-software-small-business"><strong>best email marketing software for small business</strong></a> picks.</p>
{sections}
<h2>Which survey tool should you choose?</h2>
<p>Start free with <a href="/product/tally"><strong>Tally</strong></a> for customer feedback with no response cap, use <a href="/product/google-forms"><strong>Google Forms</strong></a> for quick internal polls, and choose <a href="/product/fillout"><strong>Fillout</strong></a> when your whole team builds forms together. Pick <a href="/product/jotform"><strong>Jotform</strong></a> for payments, uploads and approvals, <a href="/product/typeform"><strong>Typeform</strong></a> when design lifts completion on high-value surveys, and <a href="/product/surveymonkey"><strong>SurveyMonkey</strong></a> for repeat research with benchmarks. Still unsure? Use the <a href="/tool-finder"><strong>Tool Finder</strong></a> and test two free plans with the same five questions.</p>
<h2>Common survey tool mistakes to avoid</h2>
<p>Do not buy per-response pricing before you know your volume: a viral feedback link can burn a 100-response plan in a day, while Tally and Google Forms keep collecting free. Do not pay for team seats you do not need either, since Fillout includes unlimited seats and Tally Pro is one flat price. And do not ask twenty questions when five decide the matter — short surveys get finished, and finished surveys are the only ones that help you sell better.</p>
<h2>Frequently asked questions</h2>
<h3>What is the best survey tool for a small business?</h3>
<p>Tally is the best survey tool for most small businesses because its free plan includes unlimited forms and responses with logic and payments. Fillout is best for teams that share forms, Jotform for payments and approvals, and SurveyMonkey for repeat research programs.</p>
<h3>Which survey tool is completely free?</h3>
<p>Google Forms is completely free with a Google account, and Tally free has no response cap within fair use. Fillout free covers 1,000 responses a month, Jotform free 100 submissions, and Typeform free only 10 responses a month.</p>
<h3>How much should a small business pay for survey software?</h3>
<p>Most small businesses should pay $0 to $34 a month to start: Tally or Google Forms free, Fillout Starter $15 billed yearly, Tally Pro $24 for branding, or Jotform Bronze $34 for payments and approvals. Pay Typeform or SurveyMonkey prices only when design or research depth earns it.</p>
<h3>Is a free survey tool enough for customer feedback?</h3>
<p>Yes. Tally free collects unlimited customer feedback with conditional logic and file uploads, and Fillout free covers 1,000 responses a month with payments and workflows. Upgrade only when you need your own branding, a custom domain or deeper analysis.</p>
<h3>Do I need a survey tool if I already have a form builder?</h3>
<p>Not always. If your form builder already handles logic and unlimited responses, like Tally, it covers surveys too. Buy a dedicated survey tool such as SurveyMonkey only when you need research templates, benchmarking and repeat-program analysis.</p>
<h2>How we chose these survey tools</h2>
<p>Methodology: starting prices, free-plan response limits, seat rules and billing periods were checked on 29 December 2026 against vendor pricing pages and December 2026 pricing reports. Editor ratings are our judgment based on free-plan usefulness, response limits, team pricing and fit for small businesses, not user reviews, and we do not claim hands-on testing. Confirm the current price and limits on the seller site before you buy, because survey pricing changes often.</p>
<p><strong>Sources (official pricing pages):</strong> {sources}</p>'''

post={'slug':'best-survey-tools-small-business','title':'Best Survey Tools for Small Business in 2026: 6 Picks From $0','meta':'Best survey tools for small business in 2026: Tally free unlimited, Fillout 1,000 free, Jotform $34. 6 picks — start free today.','category':'Business & CRM','image':'/images/best-survey-tools-small-business.svg','read':'9 min read','date':'29 December 2026','date_short':'29 Dec 2026','updated':'29 December 2026','excerpt':'Tally free is the best survey tool to start with, Fillout gives teams 1,000 free responses, and Jotform adds payments — start free today.','body':body}
src=open('build_blog.py').read()
assert 'best-survey-tools-small-business' not in src
assert ' vs ' not in post['title'].lower()
src=src.replace('\nCOMMERCIAL = {','\nPOSTS += ['+repr(post)+']\n\nCOMMERCIAL = {',1)
src=src.replace('("best-landing-page-builders","best-payroll-software-small-business","best-proposal-software-small-business",)','("best-landing-page-builders","best-payroll-software-small-business","best-proposal-software-small-business","best-survey-tools-small-business",)',1)
open('build_blog.py','w').write(src)
print('bold internal links:',len(re.findall(r'<a href="/[^"]+"><strong>',body)),'| words:',len(re.sub(r'<[^>]+>',' ',body).split()))
