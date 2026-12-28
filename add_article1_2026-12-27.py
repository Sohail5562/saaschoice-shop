import re, base64, io
from PIL import Image
src_img='images/media-generation-wide-1200x600-advanced-present-0-facd8da8-ca82-4fc5-a7ae-0c68fcaeacc4.webp'
im=Image.open(src_img).convert('RGB').resize((1200,600))
buf=io.BytesIO(); im.save(buf,'JPEG',quality=82)
b64=base64.b64encode(buf.getvalue()).decode()
open('images/best-ai-meeting-notes-tools.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 600" width="1200" height="600"><image href="data:image/jpeg;base64,{b64}" width="1200" height="600"/></svg>')
im.save('images/best-ai-meeting-notes-tools.webp','WEBP',quality=82)

new_products=[
 ("Fathom","fathom","Fa","#0e7c5b","$0","free plan; Premium $16/user/month billed yearly","https://www.fathom.ai/pricing","fathom.ai","AI Meeting Notes","AI meeting notetaker with unlimited free recordings and transcriptions for Zoom, Google Meet and Teams; Premium is $16 a user a month billed yearly.","Free plan: unlimited recordings and transcription|Instant AI summaries and clips|Premium $16/user/month billed yearly|Team $15/user/month billed yearly, 2-user minimum","Best free AI meeting notes to start with","Unlimited free recordings|Instant summaries after each call|Search across your calls","Free Plan","Free plan: unlimited recordings, transcriptions, instant AI summaries, clips, playlists and search, with advanced summary templates limited to the first 5 calls a month. Premium is $16/user/month billed yearly ($20 monthly); Team is $15/user/month billed yearly with a 2-user minimum."),
 ("Grain","grain","Gr","#111827","$15","/seat/month Pro billed yearly ($19 monthly); free plan","https://grain.com/pricing","grain.com","AI Meeting Notes","AI meeting notes built for shared team memory — free for meetings up to 45 minutes, Pro at $15 a seat a month billed yearly.","Free plan: meetings up to 45 minutes|Pro $15/seat/month billed yearly|AI notes, next steps and recaps|Business $29/seat/month billed yearly","Teams building a shared meeting memory","AI notes on every plan|Shared workspace on Business|Clips and highlights from calls","Free Plan","Free plan: unlimited meetings up to 45 minutes each with 30 days of history and AI notes. Pro is $15/seat/month billed yearly ($19 monthly); Business is $29/seat/month billed yearly with shared workspaces and free viewers."),
 ("Read AI","read-ai","Ra","#4f46e5","$15","/user/month Pro billed yearly; free plan","https://www.read.ai/pricing","read.ai","AI Meeting Notes","AI meeting reports with summaries, action items and search across meetings, email and messages; Pro is $15 a user a month billed yearly.","Free plan: 5 meeting transcripts a month|Pro $15/user/month billed yearly|Unlimited transcripts on Pro|Search across meetings and messages","Managers who want reports after every call","Structured report after each meeting|Action items and key questions|Search beyond meetings","Free Plan","Free plan: 5 meeting transcripts a month with a 1-hour meeting cap. Pro is $15/user/month billed yearly with unlimited meeting transcripts and reports; higher tiers add admin and enterprise search controls."),
 ("tl;dv","tl-dv","tl","#e11d48","$18","/seat/month Pro billed yearly; free plan","https://tldv.io/pricing/","tldv.io","AI Meeting Notes","AI meeting recorder for clips and highlight reels — free unlimited recording and transcription, Pro at $18 a seat a month billed yearly.","Free plan: unlimited recording and transcription|Pro $18/seat/month billed yearly|Clips and highlight reels|Custom AI note templates on Pro","Product and sales teams sharing call moments","Unlimited free recording|Best clips and highlights here|Notes in fixed templates on Pro","Free Plan","Free plan: unlimited recording and transcription in 100+ languages, with AI notes limited to a set number of meetings. Pro is $18/seat/month billed yearly with unlimited AI notes, custom templates and action-item assignment; Business is $29/seat/month billed yearly."),
]
site=open('build_site.py').read()
for name,slug,mono,color,price,note,url,domain,cat,desc,feats,best,pros,ftype,ftext in new_products:
    open(f'images/{slug}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 128 128" role="img"><title>{name}</title><rect width="128" height="128" rx="24" fill="{color}"/><text x="64" y="82" font-family="Arial, sans-serif" font-size="52" font-weight="700" fill="#ffffff" text-anchor="middle">{mono}</text></svg>')
    if f"'{name}'" in site or f'"{name}"' in site:
        print(name,'already present'); continue
    anchor="'/images/render.svg'),\n"
    assert anchor in site, 'product anchor'
    entry=f"'/images/render.svg'),\n ('{name}','Productivity','{price}','{note}','{url}','{domain}','{mono}','{color}','{cat}','{desc}','{feats}','/images/{slug}.svg'),\n"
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
 ("Fathom","fathom","fathom.svg","Free plan $0; Premium $16/user/month billed yearly ($20 monthly), Team $15 billed yearly","Free plan: unlimited recordings and transcription","Best AI meeting notes tool to buy first — start free","4.7/5","https://www.fathom.ai/pricing",
  "Fathom is the AI meeting notes tool to buy first because the free plan is the product, not a teaser. Free gives unlimited recordings and transcriptions on Zoom, Google Meet and Microsoft Teams, instant AI summaries when the call ends, clips, playlists and search across your own calls. The honest limit is the AI layer: advanced summary templates cover your first 5 calls each month, and AI action items and follow-up emails start on Premium at $16 a user a month billed yearly. A consultant on ten client calls a week can record everything free, then buy Premium only when templated summaries and action items save real time. Teams should price Team at $15 a user billed yearly with a 2-user minimum, so the smallest team bill is $30 a month. Start free today on your next real call.",
  "Unlimited free recording and transcription, instant summaries, clips and search.",
  "Advanced summaries capped on free, action items are paid, and team plans need 2 users."),
 ("Otter.ai","otter-ai","otter.svg","Pro $8.33/user/month billed annually ($16.99 monthly)","Free plan: 300 minutes a month, 30 minutes per conversation","Best AI meeting notes tool to buy on the lowest paid price","4.6/5","https://otter.ai/pricing",
  "Otter.ai is the buy when the lowest paid seat matters and your meetings are mostly short. Pro at $8.33 a user a month billed annually is the cheapest paid plan here, with 1,200 transcription minutes a month, 90 minutes per conversation and unlimited conversation history. The free Basic plan gives 300 minutes a month with a 30-minute cap per conversation and only your 25 most recent conversations visible, so it suits a weekly standup test, not a full call diary. Live transcription is the draw for people who read along during the call. A solo user pays about $100 a year on Pro billed annually, roughly $20 a year less than Fireflies Pro. Start free today, run a real 30-minute call, then buy Pro yearly when the minute cap bites.",
  "Cheapest paid seat here, live transcription, clear free-plan limits.",
  "Free plan caps conversations at 30 minutes, and Pro still caps minutes each month."),
 ("Fireflies.ai","fireflies-ai","fireflies.svg","Pro $10/seat/month billed annually ($18 monthly)","Free plan: unlimited transcription, 400 minutes of storage per team","Best AI meeting notes tool to buy for teams and languages","4.6/5","https://fireflies.ai/pricing",
  "Fireflies.ai is the buy for a team that meets often, in more than one language, and wants one searchable archive. Pro at $10 a seat a month billed annually includes unlimited transcription and AI summaries, 8,000 minutes of storage per seat and video recording, with transcription in 100+ languages. The free plan offers unlimited transcription with 400 minutes of storage per team and limited AI summaries, enough to test the bot on real calls before paying. Five Pro seats cost $50 a month billed annually against $90 billed monthly, so yearly billing is where the value sits. Business at $19 a seat billed annually adds unlimited storage and conversation intelligence. Start free today with your team, then buy Pro yearly for the people who host calls.",
  "100+ languages, unlimited summaries on Pro, searchable team archive.",
  "Free storage is only 400 minutes per team, and monthly billing jumps to $18 a seat."),
 ("Grain","grain","grain.svg","Pro $15/seat/month billed yearly ($19 monthly)","Free plan: meetings up to 45 minutes, 30-day history","Best AI meeting notes tool to buy for shared team memory","4.5/5","https://grain.com/pricing",
  "Grain is the buy when the point is not one person's notes but a shared memory the whole team can search. Every plan includes AI meeting notes, next steps and automatic recaps, and Business at $29 a seat a month billed yearly adds shared workspaces with free viewers, so people who only read notes do not need a paid seat. The free plan covers unlimited meetings up to 45 minutes each with 30 days of history, which fits a founder testing customer calls. Pro at $15 a seat billed yearly removes the length and history squeeze for regular hosts. A five-seat Pro team pays $75 a month billed yearly. Start free today on a customer call under 45 minutes, then buy Pro or Business yearly when the archive becomes the team record.",
  "AI notes on every plan, clips and highlights, free viewers on Business.",
  "Free meetings cap at 45 minutes with 30-day history, and shared memory needs Business."),
 ("Read AI","read-ai","read-ai.svg","Pro $15/user/month billed yearly","Free plan: 5 meeting transcripts a month, 1-hour cap","Best AI meeting notes tool to buy for manager reports","4.5/5","https://www.read.ai/pricing",
  "Read AI is the buy for a manager who wants a structured report after every call: summary, topics, action items and key questions, plus search across meetings, email and messages instead of meetings alone. Pro at $15 a user a month billed yearly includes unlimited meeting transcripts and reports, so a manager hosting twenty calls a month pays one flat seat price. The free plan is the narrowest here at 5 meeting transcripts a month with a 1-hour cap, enough for one recorded call a week and no more. That makes the decision simple: test the report format free, and buy Pro yearly as soon as weekly calls pass five a month. Five Pro users cost $75 a month billed yearly, the same as Grain Pro.",
  "Report-led follow-up, action items, search across meetings and messages.",
  "Free plan is only 5 transcripts a month, and higher tiers climb fast."),
 ("tl;dv","tl-dv","tldv.svg","Pro $18/seat/month billed yearly","Free plan: unlimited recording and transcription, AI notes capped","Best AI meeting notes tool to buy for clips and highlights","4.5/5","https://tldv.io/pricing/",
  "tl;dv is the buy when you need to show moments from a call, not just read about them. Product, research and sales teams use its clips and highlight reels to share the exact customer sentence with people who were not on the call. The free plan gives unlimited recording and transcription in 100+ languages, but AI notes are capped to a set number of meetings, so the paid plan is where ongoing note work sits. Pro at $18 a seat a month billed yearly adds unlimited AI notes, custom note templates and action-item assignment, which helps teams running the same call types every week. Five Pro seats cost $90 a month billed yearly, the highest entry bill here, so buy it for the clips, not the transcript. Start free today, clip a real call, then buy Pro yearly.",
  "Best clips and highlight reels, unlimited free recording, fixed note templates.",
  "Highest entry price here, and free AI notes are capped."),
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
body=f'''<p>The best AI meeting notes tools to buy in 2026 start with Fathom free for unlimited recordings and transcriptions, Otter.ai Pro at $8.33 a user a month billed annually for the lowest paid seat, and Fireflies.ai Pro at $10 a seat billed annually for teams. Start free today on a real call, check the summary quality, then buy the tool that matches your call volume.</p>
<p>AI meeting notes tools cap different things: Fathom and tl;dv leave recording unlimited and ration the AI layer, Otter caps minutes, and Read AI caps meetings. Counting wrong is how a free plan runs out in week two. We ranked these six by starting price, free-plan usefulness and fit for solo users, managers and teams. Browse our <a href="/category/productivity"><strong>productivity tools to buy</strong></a> and <a href="/free-tools"><strong>free tools and trials</strong></a>, shortlist two from the table, and run the same call through both before paying.</p>
<h2>Best AI meeting notes tools to buy at a glance: prices and free plans</h2>
<table><tr><th>Tool</th><th>Price</th><th>Free plan</th><th>Best for</th><th>Rating</th></tr>
{rows}</table>
<p>Here is the honest budget math. A solo user can stay on Fathom free with unlimited recordings, or pay Otter Pro at $8.33 billed annually for 1,200 minutes a month. A five-person team pays $50 a month billed annually on Fireflies Pro, $75 on Grain Pro or Read AI Pro, and $90 on tl;dv Pro. Fathom Team needs at least 2 users at $15 each billed yearly, so $30 a month is the smallest team bill. Price the full stack with our <a href="/tools/saas-cost-calculator"><strong>SaaS cost calculator</strong></a>, turn action items into work with our <a href="/blog/best-project-management-tools-small-teams"><strong>best project management tools for small teams</strong></a> picks, and keep the notes with our <a href="/blog/best-note-taking-apps"><strong>best note taking apps</strong></a> guide.</p>
{sections}
<h2>Which AI meeting notes tool should you choose?</h2>
<p>Start free with <a href="/product/fathom"><strong>Fathom</strong></a> for unlimited recordings, buy <a href="/product/otter-ai"><strong>Otter.ai</strong></a> for the lowest paid seat, and choose <a href="/product/fireflies-ai"><strong>Fireflies.ai</strong></a> for a team archive in 100+ languages. Pick <a href="/product/grain"><strong>Grain</strong></a> for shared team memory, <a href="/product/read-ai"><strong>Read AI</strong></a> for manager reports, and <a href="/product/tldv"><strong>tl;dv</strong></a> for clips and highlights. Remote teams should also read our <a href="/blog/best-productivity-tools-remote-teams"><strong>best productivity tools for remote teams</strong></a> picks, and anyone unsure can use the <a href="/tool-finder"><strong>Tool Finder</strong></a>.</p>
<h2>Common AI meeting notes mistakes to avoid</h2>
<p>Do not buy seats for people who only read notes — Grain Business includes free viewers, and summaries can be shared from one host account. Do not ignore what the free plan caps: Otter stops at 300 minutes and 30 minutes per conversation, Read AI at 5 transcripts a month, while Fathom keeps recording unlimited and caps advanced summaries. And do not pay monthly when yearly billing cuts the bill hard, such as Fireflies Pro at $10 billed annually against $18 monthly. Our <a href="/blog/best-team-chat-tools-small-business"><strong>best team chat tools for small business</strong></a> guide covers where the follow-up conversation lives.</p>
<h2>Frequently asked questions</h2>
<h3>What is the best AI meeting notes tool to buy first?</h3>
<p>Fathom is the best AI meeting notes tool to buy first for most people because the free plan gives unlimited recordings and transcriptions with instant summaries. Otter.ai Pro at $8.33 billed annually is the cheapest paid seat, and Fireflies.ai Pro at $10 billed annually suits teams.</p>
<h3>Which AI meeting notes tool is cheapest?</h3>
<p>Fathom free and tl;dv free both record without a minute cap, so they are the cheapest way to start. The cheapest paid plan is Otter.ai Pro at $8.33 a user a month billed annually, then Fireflies.ai Pro at $10 a seat billed annually.</p>
<h3>How much should a small team pay for AI meeting notes?</h3>
<p>Most small teams should pay $8.33 to $18 a seat a month billed yearly: Otter.ai $8.33, Fireflies.ai $10, Fathom Team $15, Grain $15, Read AI $15 or tl;dv $18. Five seats cost $50 to $90 a month billed annually depending on the tool.</p>
<h3>Is there a free AI meeting notes tool worth starting with?</h3>
<p>Yes. Fathom free gives unlimited recordings and transcriptions, tl;dv free gives unlimited recording with capped AI notes, Fireflies free gives 400 minutes of storage per team, and Otter free gives 300 minutes a month. That is enough to test summary quality on real calls.</p>
<h3>Do guests need an account or a paid seat?</h3>
<p>No. Guests join the call as usual and the notetaker records for the host account. You pay for the people who host and record calls, so count hosts, not everyone who reads the summary.</p>
<h2>How we chose these AI meeting notes tools</h2>
<p>Methodology: starting prices, free-plan caps and seat minimums were checked on 27 December 2026 against vendor pricing pages and December 2026 pricing reports. Editor ratings are our judgment based on price, free-plan usefulness and fit for solo users, managers and teams, not user reviews, and we do not claim hands-on testing. Confirm the current price and limits on the seller site before you buy, because AI meeting notes pricing changes often.</p>
<p><strong>Sources (official pricing pages):</strong> {sources}</p>'''

post={'slug':'best-ai-meeting-notes-tools','title':'Best AI Meeting Notes Tools to Buy in 2026: 6 Picks From $0','meta':'Best AI meeting notes tools to buy in 2026: Fathom free unlimited, Otter $8.33, Fireflies $10 yearly. 6 picks with free plans — start free today.','category':'Productivity','image':'/images/best-ai-meeting-notes-tools.svg','read':'9 min read','date':'27 December 2026','date_short':'27 Dec 2026','updated':'27 December 2026','excerpt':'Fathom free is the best AI meeting notes tool to start with, Otter.ai at $8.33 is the cheapest paid seat, and Fireflies.ai at $10 suits teams — start free today.','body':body}
src=open('build_blog.py').read()
assert 'best-ai-meeting-notes-tools' not in src
assert ' vs ' not in post['title'].lower()
src=src.replace('\nCOMMERCIAL = {','\nPOSTS += ['+repr(post)+']\n\nCOMMERCIAL = {',1)
src=src.replace('("2026-12-26" if p["slug"] in (','("2026-12-27" if p["slug"] in ("best-ai-meeting-notes-tools",) else "2026-12-26" if p["slug"] in (',1)
open('build_blog.py','w').write(src)
print('bold internal links:',len(re.findall(r'<a href="/[^"]+"><strong>',body)),'| words:',len(re.sub(r'<[^>]+>',' ',body).split()))
