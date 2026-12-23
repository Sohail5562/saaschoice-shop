import re, base64, io, os
from PIL import Image
# --- add Crisp product (verified 23 Dec 2026: Free 2 seats, Mini $45/workspace 4 seats, Essentials $95/10 seats) ---
src_site=open('build_site.py').read()
if '"Crisp"' not in src_site and "'Crisp'" not in src_site:
    name,cat,price,note,url,dom,mono,color,tag,desc,feats,img=("Crisp","Business & CRM","Free","for 2 seats; Mini $45/workspace/month for 4 seats","https://crisp.chat/pricing/","crisp.chat","Cr","#1972f5","Live Chat","Live chat and shared inbox billed per workspace, not per agent — free for 2 seats, Mini covers 4 seats for one flat $45 a month.","Free plan for 2 seats|Flat workspace pricing, not per agent|Mini: 4 seats for $45/month|Essentials: 10 seats for $95/month","/images/crisp.svg")
    line=f' ({name!r},{cat!r},{price!r},{note!r},{url!r},{dom!r},{mono!r},{color!r},{tag!r},{desc!r},{feats!r},{img!r}),\n'
    anchor="\n]\n\n# Editorial"; assert anchor in src_site
    src_site=src_site.replace(anchor,"\n"+line+"]\n\n# Editorial",1)
    eanchor="\n}\n\n# Free plan"; assert eanchor in src_site
    src_site=src_site.replace(eanchor,"\n 'Crisp': (4.5, 'Small teams wanting flat-price live chat', 'Free for 2 seats|Flat workspace price|No per-agent surprise'),"+eanchor,1)
    fanchor="\n}\ndef free_info"; assert fanchor in src_site
    src_site=src_site.replace(fanchor,"\n 'Crisp': ('Free Plan', 'Free plan with a website chat widget and 2 seats. Mini is $45/workspace/month for 4 seats and Essentials is $95/workspace/month for 10 seats.'),"+fanchor,1)
    open('images/crisp.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 112 112"><rect width="112" height="112" rx="24" fill="{color}"/><text x="56" y="68" font-family="Arial,sans-serif" font-size="36" font-weight="bold" fill="#fff" text-anchor="middle">{mono}</text></svg>')
    open('build_site.py','w').write(src_site); print('added Crisp product')
else:
    print('Crisp already present')

src_img='images/media-generation-wide-1200x600-advanced-present-0-df79d353-a89f-4122-a843-3069686a1d66.webp'
im=Image.open(src_img).convert('RGB').resize((1200,600))
buf=io.BytesIO(); im.save(buf,'JPEG',quality=82)
b64=base64.b64encode(buf.getvalue()).decode()
open('images/best-customer-support-tools.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 600" width="1200" height="600"><image href="data:image/jpeg;base64,{b64}" width="1200" height="600"/></svg>')
im.save('images/best-customer-support-tools.webp','WEBP',quality=82)

tools=[
 ("HubSpot","hubspot","hubspot.svg","Free tools for up to 2 users; Service Hub Starter $20/seat/month at list price","Free plan: live chat, ticketing and CRM for up to 2 users, with HubSpot branding","Best free customer support tool to start today","4.7/5","https://www.hubspot.com/pricing/service",
  "HubSpot is the support tool to start free today when your customer emails, chats and sales notes currently live in three different places. The free tools give up to 2 users a shared inbox, live chat and tickets tied to the same contact record your sales team sees, so a support reply never starts with asking who the customer is. A two-person shop can answer website chat in the morning and see yesterday's order conversation beside it. Buy Service Hub Starter at $20 a seat a month at list price only when branding, more seats or ticket automation start to matter. Until then, $0 is a real working setup, not a demo.",
  "Free live chat, tickets and CRM together for 2 users, no sync step between sales and support.",
  "Free tools carry HubSpot branding, and paid seats at $20 list add up as the team grows."),
 ("Freshdesk","freshdesk","freshdesk.svg","Growth $19/agent/month billed annually ($23 monthly); Omni with chat from $29/agent/month","No permanent free plan: 14-day trial, plus a 6-month Free Program for up to 2 agents","Best value help desk to buy for a small support team","4.6/5","https://www.freshworks.com/freshdesk/pricing/",
  "Freshdesk is the first paid buy when a shared Gmail inbox starts losing customer emails. Growth at $19 an agent a month billed annually turns every email into a ticket with an owner, a status and a customer portal, so a three-agent team pays $57 a month and nothing falls between people. The knowledge base is included, which means the tenth 'where is my order' email can become a help article instead of another reply. Need live chat in the same desk? Freshdesk Omni starts at $29 an agent. Start with the 14-day trial on your real inbox, and check whether your team qualifies for the 6-month Free Program for up to 2 agents before paying anything.",
  "Fair $19 Growth price, knowledge base and portal included, Omni chat from $29.",
  "No permanent free plan, and chat needs the Omni plans rather than plain Growth."),
 ("Zendesk","zendesk","zendesk.svg","Support Team $19/agent/month billed annually ($25 monthly); Suite Team with chat and voice $55/agent/month billed annually","No free plan: 14-day free trial","Best customer support tool to buy for a team that will grow","4.6/5","https://www.zendesk.com/pricing/",
  "Zendesk is the buy when support is becoming a real department, not a side job. Support Team at $19 an agent a month billed annually covers email ticketing, routing and reporting well. The honest catch is in the plan name: chat, messaging, voice and AI agents start on Suite Team at $55 an agent, so budget for $55 if customers expect to chat, not the $19 headline. A store doing 500 tickets a month with two agents pays $110 a month on Suite Team and gets every channel in one queue. Start the 14-day trial with your busiest channel connected, and buy Suite Team only if the trial proves one queue saves real hours.",
  "Every channel in one queue on Suite plans, strong routing and reporting, scales past 25 agents.",
  "Chat and voice need Suite Team at $55 an agent, nearly triple the $19 headline price."),
 ("LiveChat","livechat","livechat.svg","$19/user/month billed annually ($25 monthly); 14-day free trial","No free plan: 14-day free trial","Best live chat tool to buy for website sales and support","4.6/5","https://www.livechat.com/pricing/",
  "LiveChat is the buy when the job is one thing done well: answering visitors on your website while they are still deciding to buy. At $19 a user a month billed annually, one agent covering a store's peak hours costs $228 a year, and canned replies keep answers to shipping and returns questions fast and consistent. A clothing store can put sizing help beside the buy button instead of hoping shoppers email and wait. It is not a full help desk, so pair it with email ticketing elsewhere if ticket volume grows. Start the 14-day trial during your busiest sales week and count how many chats end in an order before you pay.",
  "Polished chat widget, canned responses and chat reports, simple per-user price.",
  "No free plan, and it is chat-first rather than a full ticketing help desk."),
 ("Intercom","intercom","intercom.svg","Essential $29/seat/month billed annually; Fin AI Agent $0.99 per outcome","No free plan: 14-day free trial, no card required","Best customer support tool to buy for AI-first product support","4.6/5","https://www.intercom.com/pricing",
  "Intercom is the buy when the same product questions arrive every day and an AI agent should answer the routine ones first. Essential is $29 a seat a month billed annually for the messenger, shared inbox and help center, and Fin AI Agent costs $0.99 per resolved outcome on top. That math works when Fin closes, say, 200 password and billing questions a month for $198 instead of hiring another agent — and fails when your questions need a human every time. A SaaS team with a good help center gets the most from it. Start the 14-day trial, point Fin at your help articles, and buy only if the resolution count beats the per-outcome bill.",
  "Strong in-product messenger, Fin AI resolves routine questions, clean shared inbox.",
  "Seats plus $0.99 per Fin outcome means the bill grows with AI success; no free plan."),
 ("Crisp","crisp","crisp.svg","Free for 2 seats; Mini $45/workspace/month for 4 seats; Essentials $95/workspace/month for 10 seats","Free plan: website chat widget and shared inbox for 2 seats","Best flat-price live chat to buy for a growing team","4.5/5","https://crisp.chat/pricing/",
  "Crisp is the buy when per-agent pricing is the problem. Instead of paying for every seat, you pay per workspace: free for 2 seats, Mini at $45 a month for 4 seats, and Essentials at $95 a month for 10 seats. A ten-person team that would pay $190 a month at $19 a seat elsewhere pays $95 here, and adding a part-time helper does not trigger a new seat bill inside the plan limit. Start free today with two seats on your website, answer real chats for a week, then move to Mini when a third teammate needs access. For a small store or agency, that flat bill is easier to plan than seat math.",
  "Flat workspace pricing beats per-agent bills as the team grows, free 2-seat start.",
  "Full ticketing depth sits on higher plans, and free seats stop at two."),
]
rows="\n".join(f"<tr><td>{t[0]}</td><td>{t[3]}</td><td>{t[4]}</td><td>{t[5]}</td><td>{t[6]}</td></tr>" for t in tools)
sections=""
for i,t in enumerate(tools,1):
    sections+=f'''
<h2>{i}. {t[0]} — {t[5].lower()}</h2>
<figure class="post-fig"><img class="post-inline-img" src="/images/{t[2]}" alt="{t[0]} logo" loading="lazy"><figcaption>{t[0]} — {t[3]}.</figcaption></figure>
<p><strong>Price:</strong> {t[3]}. <strong>Free plan:</strong> {t[4]}. <strong>Best for:</strong> {t[5]}. See our <a href="/product/{t[1]}"><strong>{t[0]} price and free plan</strong></a> page before you buy, and start free first.</p>
<p>{t[8]}</p>
<p><strong>Pros:</strong> {t[9]}</p>
<p><strong>Cons:</strong> {t[10]}</p>
<p><a class="btn buy" href="/product/{t[1]}">Try {t[0]} free / Buy now</a></p>'''

sources=" • ".join(f'<a href="{t[7]}" rel="sponsored nofollow">{t[0]} pricing</a>' for t in tools)
body=f'''<p>The best customer support tools to buy in 2026 start free: HubSpot gives up to 2 users live chat, tickets and a CRM at $0, Freshdesk Growth and Zendesk Support Team are $19 an agent a month billed annually, and Crisp is free for 2 seats with flat workspace pricing after that. Start free today, answer real customers for a week, and pay only when ticket volume proves the bill.</p>
<p>Good support software does three jobs: no customer message gets lost, the person replying can see the customer's history, and repeat questions turn into help articles instead of repeat work. We ranked these six tools by starting price, free-plan usefulness and fit for freelancers, stores and small teams. Browse our <a href="/category/business-crm"><strong>Business and CRM tools to buy</strong></a> and <a href="/free-tools"><strong>free tools and trials</strong></a>, then test two finalists on the same week of real customer messages.</p>
<h2>Best customer support tools to buy at a glance: prices and free plans</h2>
<table><tr><th>Tool</th><th>Price</th><th>Free plan</th><th>Best for</th><th>Rating</th></tr>
{rows}</table>
<p>Here is the honest first-year math for a three-person team. HubSpot free and Crisp free both cost $0 while you learn your ticket volume. Freshdesk Growth or Zendesk Support Team at $19 an agent is $57 a month, or $684 a year, for email ticketing. Add chat and the bill changes: Freshdesk Omni starts at $29 an agent ($87 for three) and Zendesk Suite Team is $55 an agent ($165 for three). Crisp Mini covers 4 seats for one flat $45. Price your full stack with our <a href="/tools/saas-cost-calculator"><strong>SaaS cost calculator</strong></a>, pair support with our <a href="/blog/best-crm-software-small-business"><strong>best CRM software for small business</strong></a> picks, and see our <a href="/blog/best-team-chat-tools-small-business"><strong>best team chat tools</strong></a> guide for internal messages.</p>
{sections}
<h2>Which customer support tool should you choose?</h2>
<p>Start free with <a href="/product/hubspot"><strong>HubSpot</strong></a> if support and sales should share one customer record, <a href="/product/crisp"><strong>Crisp</strong></a> if flat workspace pricing matters most, and <a href="/product/freshdesk"><strong>Freshdesk</strong></a> when email tickets need owners and a knowledge base. Choose <a href="/product/zendesk"><strong>Zendesk</strong></a> for a growing multi-channel team, <a href="/product/livechat"><strong>LiveChat</strong></a> for website chat that helps sales, and <a href="/product/intercom"><strong>Intercom</strong></a> when an AI agent should answer routine product questions first. Unsure where to start? Use the <a href="/tool-finder"><strong>Tool Finder</strong></a>.</p>
<h2>Common customer support tool mistakes to avoid</h2>
<p>Do not buy seats for people who answer one ticket a week; HubSpot free for 2 users and Crisp free for 2 seats cover most new businesses for months. Do not trust the headline price alone: Zendesk chat starts at $55 an agent on Suite Team, not $19, and Intercom adds $0.99 per Fin outcome on top of seats. And write help articles for your five most repeated questions before paying for AI, because every AI agent here answers from the help content you give it. Our <a href="/blog/best-ai-tools-small-business-2026"><strong>best AI tools for small business</strong></a> guide covers the tools around your support desk.</p>
<h2>Frequently asked questions</h2>
<h3>What is the best customer support tool to buy first?</h3>
<p>HubSpot is the best customer support tool to start with in 2026 because its free tools cover up to 2 users with live chat, ticketing and a CRM. Freshdesk Growth at $19 an agent a month billed annually is the best first paid help desk, and Crisp Mini at $45 a workspace suits teams that hate per-seat pricing.</p>
<h3>Which customer support tool is completely free?</h3>
<p>HubSpot free tools cover up to 2 users with live chat and tickets, and Crisp free covers 2 seats with a website chat widget and shared inbox. Freshdesk has no permanent free plan, but its 6-month Free Program covers up to 2 agents for qualifying teams.</p>
<h3>How much should a small business pay for customer support software?</h3>
<p>Most small businesses should pay $0 to $19 an agent a month: HubSpot or Crisp free while volume is low, then Freshdesk Growth or Zendesk Support Team at $19 an agent billed annually. Budget $29 to $55 an agent when live chat and voice join the same help desk.</p>
<h3>Do I need live chat, or is email support enough?</h3>
<p>Email ticketing is enough when customers accept same-day replies. Add live chat when visitors ask buying questions on your website and leave without ordering; LiveChat at $19 a user a month billed annually and Crisp free for 2 seats are the simplest starts.</p>
<h3>Is an AI support agent worth paying for?</h3>
<p>An AI agent is worth it when the same questions repeat and your help articles already answer them. Intercom Fin costs $0.99 per resolved outcome on top of $29 Essential seats, so it pays when it closes routine questions cheaper than agent time, not when every ticket needs a human.</p>
<h2>How we chose these customer support tools</h2>
<p>Methodology: starting prices, free-plan limits and billing periods were checked on 23 December 2026 against each vendor pricing page. Editor ratings are our judgment based on price, free-plan usefulness and fit for small businesses, not user reviews, and we do not claim hands-on testing. Confirm the current price, seat limits and AI outcome fees on the seller site before you buy, because support pricing changes often.</p>
<p><strong>Sources (official pricing pages):</strong> {sources}</p>'''

post={'slug':'best-customer-support-tools','title':'Best Customer Support Tools to Buy in 2026: 6 Picks From $0','meta':'Best customer support tools to buy in 2026: HubSpot free, Freshdesk and Zendesk $19/agent, Crisp free for 2 seats. 6 picks — start free today.','category':'Business & CRM','image':'/images/best-customer-support-tools.svg','read':'9 min read','date':'23 December 2026','date_short':'23 Dec 2026','updated':'23 December 2026','excerpt':'HubSpot is the best customer support tool to start free in 2026 — live chat, tickets and CRM for 2 users at $0. Freshdesk and Zendesk start at $19 an agent. Start free today.','body':body}
src=open('build_blog.py').read()
assert 'best-customer-support-tools' not in src
assert ' vs ' not in post['title'].lower()
src=src.replace('\nCOMMERCIAL = {','\nPOSTS += ['+repr(post)+']\n\nCOMMERCIAL = {',1)
src=src.replace('("best-ai-presentation-tools","best-website-builder-tools","best-form-builder-tools",)','("best-ai-presentation-tools","best-website-builder-tools","best-form-builder-tools","best-customer-support-tools",)',1)
open('build_blog.py','w').write(src)
print('bold internal links:',len(re.findall(r'<a href="/[^"]+"><strong>',body)),'| words:',len(re.sub(r'<[^>]+>',' ',body).split()))
