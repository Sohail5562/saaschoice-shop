import re, base64, io
from PIL import Image
src_img='images/media-generation-wide-1200x600-advanced-present-0-ad3597a2-ca71-4ab6-bdef-1a019662580f.webp'
im=Image.open(src_img).convert('RGB').resize((1200,600))
buf=io.BytesIO(); im.save(buf,'JPEG',quality=82)
b64=base64.b64encode(buf.getvalue()).decode()
open('images/best-live-chat-tools.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 600" width="1200" height="600"><image href="data:image/jpeg;base64,{b64}" width="1200" height="600"/></svg>')
im.save('images/best-live-chat-tools.webp','WEBP',quality=82)

new_products=[
 ("tawk.to","tawk-to","ta","#03a84e","$0","free unlimited agents; branding removal $29/month billed yearly","https://www.tawk.to/","tawk.to","Live Chat","Free live chat with unlimited agents, chats and websites — you only pay for add-ons like branding removal at $29 a month billed yearly or AI Assist from $29 a month.","Free plan: unlimited agents and chats|Ticketing and knowledge base free|Branding removal $29/month billed yearly|AI Assist from $29/month","Best free live chat to start with today","Unlimited agents at $0|No chat volume cap|Ticketing and help center included","Free Plan","Live chat, ticketing, knowledge base, contacts and automation are free with unlimited agents, chats and websites and no credit card. The Powered by tawk.to badge stays until you buy branding removal at $39/month or $348/year ($29/month billed yearly) per website; AI Assist starts at $29/month."),
 ("Tidio","tidio","Ti","#0568ff","$0","free 50 conversations/month; Starter $29/month for 100 human conversations","https://www.tidio.com/pricing/","tidio.com","Live Chat","Live chat priced by conversations, not seats — free for 50 conversations a month, Starter $29 a month for 100 human conversations with up to 10 seats.","Free plan: 50 conversations a month|Starter $29/month, 100 conversations|Up to 10 seats included|Lyro AI Starter $39/month, 50 conversations","Online stores that want chat plus AI answers","Priced by conversations, not seats|10 seats on every plan|AI agent option with Lyro","Free Plan","Free plan: 50 human conversations and 100 Flows visitors a month, up to 10 seats, plus 50 Lyro AI conversations once (they do not renew). Starter Human only is $29/month ($290/year) for 100 conversations; Starter With Lyro AI is $39/month ($390/year) for 50 shared conversations."),
]
site=open('build_site.py').read()
for name,slug,mono,color,price,note,url,domain,cat,desc,feats,best,pros,ftype,ftext in new_products:
    open(f'images/{slug}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 128 128" role="img"><title>{name}</title><rect width="128" height="128" rx="24" fill="{color}"/><text x="64" y="82" font-family="Arial, sans-serif" font-size="52" font-weight="700" fill="#ffffff" text-anchor="middle">{mono}</text></svg>')
    if f"('{name}'" in site or f'("{name}"' in site:
        print(name,'already present'); continue
    anchor="'/images/render.svg'),\n"
    assert anchor in site, 'product anchor'
    entry=f"'/images/render.svg'),\n ('{name}','Business & CRM','{price}','{note}','{url}','{domain}','{mono}','{color}','{cat}','{desc}','{feats}','/images/{slug}.svg'),\n"
    site=site.replace(anchor,entry,1)
    ed=" 'Render': (4.6,"
    assert ed in site
    site=site.replace(ed,f" '{name}': (4.6, '{best}', '{pros}'),\n"+ed,1)
    assert "\n}\ndef free_info" in site
    site=site.replace("\n}\ndef free_info",f" '{name}': ('{ftype}','{ftext}'),\n}}\ndef free_info",1)
    print(name,'added')
open('build_site.py','w').write(site)

tools=[
 ("tawk.to","tawk-to","tawk-to.svg","Free core chat $0; branding removal $39/month or $348/year per website; AI Assist from $29/month","Free plan: unlimited agents, chats and websites, no card","Best live chat tool to start free today","4.6/5","https://www.tawk.to/",
  "tawk.to is the live chat tool to start with today because the software itself is free, with no seat fee and no chat cap. Unlimited agents can answer unlimited chats across unlimited websites, and ticketing, a knowledge base, contacts and automation are included at $0. A five-person support team that would pay per agent elsewhere pays nothing here while they answer chats themselves. The trade-off is the Powered by tawk.to badge on the widget: removing it costs $39 a month or $348 a year per website, and AI Assist for automated answers starts at $29 a month. That makes the decision easy — start free today, prove chat brings sales or saves support time, then buy branding removal only when the badge bothers you.",
  "Unlimited agents and chats at $0, ticketing and help center included.",
  "Branding stays on free, and AI answers are a paid add-on."),
 ("HubSpot","hubspot","hubspot.svg","Free for up to 2 users; Service Hub Starter $7/seat/month billed yearly for new customers ($20 list)","Free plan: live chat for up to 2 users with HubSpot branding","Best live chat tool to buy inside a free CRM","4.7/5","https://www.hubspot.com/pricing/service",
  "HubSpot is the buy when chat should sit inside the same CRM as your contacts, deals and email marketing. The free tools include live chat, a shared inbox and ticketing for up to 2 users, so a solo founder can answer website chats today and see every conversation on the contact record. HubSpot branding stays on the free chat widget. Service Hub Starter removes the branding and adds routing and calling, shown at $7 a seat a month billed yearly for new customers against a $20 list price, so budget for the list price at renewal and confirm your rate before you buy. Four Starter seats cost $28 a month at the new-customer price or $80 at list. Start free today if HubSpot is already your CRM.",
  "Chat, CRM, email and ticketing in one record; real free plan.",
  "Free plan stops at 2 users with branding, and the $7 price is a new-customer discount."),
 ("LiveChat","livechat","livechat.svg","Starter $19/agent/month billed annually ($25 monthly), 1 agent; Team $49 annually","No free plan; 14-day free trial, no card","Best live chat tool to buy for a polished sales widget","4.6/5","https://www.livechat.com/pricing/",
  "LiveChat is the buy when the chat widget itself has to sell: a polished, highly customisable widget, visitor details, canned responses, goals and reports built for turning chats into orders. Starter at $19 an agent a month billed annually ($25 monthly) covers exactly one agent with 60 days of chat history, which suits a single shop owner answering chats between other jobs. The honest catch is the next step: a second agent means Team at $49 an agent a month billed annually, so two agents cost $98 a month, not $38. There is no free plan, only a 14-day trial with no card that mirrors the Team plan. Start the trial today on your busiest product page, measure how many chats become sales, then buy Starter yearly if one agent is truly enough.",
  "Most polished sales widget here, strong agent tools and reports.",
  "No free plan, and Starter is capped at one agent."),
 ("Tidio","tidio","tidio.svg","Free 50 conversations/month; Starter $29/month for 100 human conversations ($290/year); With Lyro AI $39/month for 50","Free plan: 50 human conversations a month, up to 10 seats","Best live chat tool to buy for online stores with AI answers","4.5/5","https://www.tidio.com/pricing/",
  "Tidio is the buy for an online store that wants live chat, email, WhatsApp, Instagram and Messenger in one inbox, priced by conversations instead of seats. Every plan includes up to 10 seats, so adding a colleague does not change the bill — the conversation quota does. The free plan covers 50 human conversations a month plus 50 Lyro AI conversations once, which do not renew. Starter Human only is $29 a month, or $290 a year, for 100 conversations. Starter With Lyro AI is $39 a month, or $390 a year, for 50 conversations shared between the AI agent and your team, which suits a store answering the same delivery and returns questions all day. Start free today, count your real monthly conversations, then buy the quota that fits.",
  "10 seats included, one inbox for chat and social channels, AI option.",
  "Conversation quotas run out fast, and free AI conversations do not renew."),
 ("Crisp","crisp","crisp.svg","Free for 2 seats; Mini $45/workspace/month for 4 seats; Essentials $95 for 10 seats","Free plan: 2 seats, website chat and shared inbox","Best live chat tool to buy at a flat workspace price","4.5/5","https://crisp.chat/pricing/",
  "Crisp is the buy when you want one flat workspace price instead of counting agents or conversations. The free plan covers 2 seats with the chat widget, shared inbox and mobile apps, enough for a founder and one helper. Mini at $45 a month per workspace covers 4 seats with a shared email inbox, chat triggers and AI credits, and Essentials at $95 covers 10 seats with WhatsApp, Instagram, SMS, a knowledge base and routing. Ten people on Essentials pay $95 total, where per-agent tools can pass that with two or three seats. Conversations are unlimited on every plan. Start free today with two seats, then buy Mini or Essentials when the team, not the chat volume, outgrows the free plan.",
  "Flat workspace pricing, unlimited conversations, channels grow with plan.",
  "Free plan is only 2 seats, and WhatsApp needs the $95 Essentials plan."),
 ("Intercom","intercom","intercom.svg","Essential $29/seat/month billed yearly ($19 for new customers); Fin AI $0.99 per outcome","No free plan; 14-day free trial, no card","Best live chat tool to buy for AI-resolved support","4.6/5","https://www.intercom.com/pricing",
  "Intercom is the buy when support volume is high enough that an AI agent resolving routine questions pays for itself. Essential lists at $29 a seat a month billed yearly, shown at $19 for new customers, with Messenger live chat, a shared inbox, ticketing and a public help center. Fin, the AI agent, adds $0.99 per outcome, charged at most once per conversation, so 200 AI-resolved chats add $198 a month on top of seats. That math works when each resolved chat replaces several minutes of agent time, and it fails when chat volume is small. There is no free plan, only a 14-day trial with no card that includes Fin. Start the trial today, measure Fin outcomes on your real questions, then buy Essential yearly only if the outcome bill beats hiring.",
  "Fin resolves routine questions, mature inbox and help center.",
  "No free plan, and seat plus per-outcome pricing stacks up."),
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
body=f'''<p>The best live chat tools to buy in 2026 start with tawk.to free for unlimited agents and chats, HubSpot free for up to 2 users inside a CRM, and LiveChat Starter at $19 an agent a month billed annually for a polished sales widget. Start free today, answer real visitor questions, then buy the tool that matches your team size and chat volume.</p>
<p>Live chat pricing uses four different billing units, and mixing them up is how budgets break: tawk.to charges $0 for the software, HubSpot and LiveChat charge per seat, Tidio charges per conversation, and Crisp charges per workspace. A team of four pays $0 on tawk.to, $45 total on Crisp Mini, or $196 a month on LiveChat Team billed annually. We ranked these six by starting price, free-plan usefulness and fit for small businesses and online stores. Browse our <a href="/category/business-crm"><strong>business and CRM tools to buy</strong></a> and <a href="/free-tools"><strong>free tools and trials</strong></a>, shortlist two from the table, and test both on your busiest page.</p>
<h2>Best live chat tools to buy at a glance: prices and free plans</h2>
<table><tr><th>Tool</th><th>Price</th><th>Free plan</th><th>Best for</th><th>Rating</th></tr>
{rows}</table>
<p>Here is the honest budget math. A solo seller can run tawk.to or HubSpot free and pay $0, or buy LiveChat Starter at $19 a month billed annually for one agent. A four-person team pays $45 total on Crisp Mini, $29 on Tidio Starter if 100 conversations a month is enough, or $196 on LiveChat Team. Intercom Essential for three seats lists at $87 a month billed yearly before Fin outcomes at $0.99 each. Price the full stack with our <a href="/tools/saas-cost-calculator"><strong>SaaS cost calculator</strong></a>, compare wider support options in our <a href="/blog/best-customer-support-tools"><strong>best customer support tools</strong></a> guide, and connect chat to your pipeline with our <a href="/blog/best-crm-software-small-business"><strong>best CRM software for small business</strong></a> picks.</p>
{sections}
<h2>Which live chat tool should you choose?</h2>
<p>Start free with <a href="/product/tawk-to"><strong>tawk.to</strong></a> for unlimited agents at $0, choose <a href="/product/hubspot"><strong>HubSpot</strong></a> when chat belongs inside your CRM, and buy <a href="/product/livechat"><strong>LiveChat</strong></a> for a polished sales widget. Pick <a href="/product/tidio"><strong>Tidio</strong></a> for an online store inbox with AI answers, <a href="/product/crisp"><strong>Crisp</strong></a> for flat workspace pricing as the team grows, and <a href="/product/intercom"><strong>Intercom</strong></a> when Fin outcomes replace real agent hours. Small teams should also read our <a href="/blog/best-team-chat-tools-small-business"><strong>best team chat tools for small business</strong></a> picks, and anyone unsure can use the <a href="/tool-finder"><strong>Tool Finder</strong></a>.</p>
<h2>Common live chat mistakes to avoid</h2>
<p>Do not compare a per-agent price with a per-workspace price as if they were the same number: Crisp Mini at $45 covers 4 seats, while LiveChat Team at $49 covers one agent. Do not buy AI answers before counting conversations, because Tidio quotas and Intercom Fin outcomes both bill on volume. And do not leave chat unanswered — a widget nobody staffs loses more sales than no widget, so set operating hours and an offline form from day one. Our <a href="/blog/best-email-marketing-software-small-business"><strong>best email marketing software for small business</strong></a> guide covers following up the leads chat captures.</p>
<h2>Frequently asked questions</h2>
<h3>What is the best live chat tool to buy first?</h3>
<p>tawk.to is the best live chat tool to start with first for most small businesses because live chat, ticketing and a knowledge base are free with unlimited agents and chats. HubSpot free suits teams already on its CRM, and LiveChat Starter at $19 billed annually suits one agent who sells through chat.</p>
<h3>Which live chat tool is cheapest?</h3>
<p>tawk.to is cheapest at $0 for the core software with unlimited agents. HubSpot free covers up to 2 users, Crisp free covers 2 seats, and Tidio free covers 50 conversations a month. The cheapest paid entry here is LiveChat Starter at $19 an agent a month billed annually.</p>
<h3>How much should a small team pay for live chat?</h3>
<p>Most small teams should pay $0 to $45 a month to start: tawk.to free, Tidio Starter $29 for 100 conversations, or Crisp Mini $45 for 4 seats. Per-agent tools cost more as you grow, with LiveChat Team at $49 an agent and Intercom Essential listing at $29 a seat billed yearly plus Fin outcomes.</p>
<h3>Is free live chat enough for a small business?</h3>
<p>Yes, if your team answers chats itself. tawk.to free has no agent or chat cap, HubSpot free covers 2 users inside its CRM, and Crisp free covers 2 seats. Buy a paid plan when you need branding removed, more seats, WhatsApp channels or AI answers.</p>
<h3>Do I need AI chat answers from day one?</h3>
<p>No. Human answers on a free plan teach you which questions repeat. Add AI later with Tidio Lyro, Crisp AI credits, tawk.to AI Assist from $29 a month or Intercom Fin at $0.99 per outcome, once you can count the conversations it will actually resolve.</p>
<h2>How we chose these live chat tools</h2>
<p>Methodology: starting prices, free-plan limits and billing units were checked on 28 December 2026 against vendor pricing pages and December 2026 pricing reports. Editor ratings are our judgment based on price, free-plan usefulness and fit for small businesses and online stores, not user reviews, and we do not claim hands-on testing. Confirm the current price, discount terms and limits on the seller site before you buy, because live chat pricing and AI fees change often.</p>
<p><strong>Sources (official pricing pages):</strong> {sources}</p>'''

post={'slug':'best-live-chat-tools','title':'Best Live Chat Tools to Buy in 2026: 6 Picks From $0','meta':'Best live chat tools to buy in 2026: tawk.to free unlimited, HubSpot free, LiveChat $19 yearly. 6 picks with free plans — start free today.','category':'Business & CRM','image':'/images/best-live-chat-tools.svg','read':'9 min read','date':'28 December 2026','date_short':'28 Dec 2026','updated':'28 December 2026','excerpt':'tawk.to free is the best live chat tool to start with, HubSpot free suits CRM teams, and LiveChat at $19 wins sales chat — start free today.','body':body}
src=open('build_blog.py').read()
assert 'best-live-chat-tools' not in src
assert ' vs ' not in post['title'].lower()
src=src.replace('\nCOMMERCIAL = {','\nPOSTS += ['+repr(post)+']\n\nCOMMERCIAL = {',1)
src=src.replace('("2026-12-27" if p["slug"] in (','("2026-12-28" if p["slug"] in ("best-live-chat-tools",) else "2026-12-27" if p["slug"] in (',1)
open('build_blog.py','w').write(src)
print('bold internal links:',len(re.findall(r'<a href="/[^"]+"><strong>',body)),'| words:',len(re.sub(r'<[^>]+>',' ',body).split()))
