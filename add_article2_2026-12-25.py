import re, base64, io
from PIL import Image
src_img='images/media-generation-advanced-presentation-style-wi-0-1048319d-b9dc-40b7-a2d3-05250f9658ee.webp'
im=Image.open(src_img).convert('RGB').resize((1200,600))
buf=io.BytesIO(); im.save(buf,'JPEG',quality=82)
b64=base64.b64encode(buf.getvalue()).decode()
open('images/best-note-taking-apps.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 600" width="1200" height="600"><image href="data:image/jpeg;base64,{b64}" width="1200" height="600"/></svg>')
im.save('images/best-note-taking-apps.webp','WEBP',quality=82)

new_products=[
 ("Evernote","evernote","Ev","#00a82d","Starter $8.25/month billed yearly ($99/year; $14.99 monthly), 1,000 notes and 20 notebooks","Free plan: 50 notes, 1 notebook, 1 device","https://evernote.com/compare-plans","evernote.com","Note Taking","The classic capture-everything notes app for web clips, scans, PDFs and searchable research — Starter covers 1,000 notes and 20 notebooks.","Web clipper and document scanning|Search inside PDFs and images|Starter: 1,000 notes, 20 notebooks|Advanced: unlimited notes $249.99/year"),
 ("Bear","bear","Be","#d64541","Pro $3.99/month or $39.99/year for new subscribers, 7-day free trial","Free on each Apple device; sync needs Pro","https://bear.app/","bear.app","Note Taking","A calm Markdown writing app for iPhone, iPad and Mac — Pro adds iCloud sync, Bear Web, encryption and full exports for $39.99 a year.","Beautiful Markdown editor|Nested tags instead of folders|iCloud sync and Bear Web on Pro|Export to PDF, HTML and DOCX"),
 ("Craft","craft","Cr","#6c5ce7","Plus $6/month billed yearly on the web ($9.99 monthly in app pricing)","Free Starter: 1,500 blocks and 1 GB storage","https://www.craft.do/","craft.do","Note Taking","Polished notes and documents you can share as web pages — Plus removes block limits and adds 30-day version history.","Share any doc as a web page|Nested pages and daily notes|Free Starter with 1,500 blocks|Apps for Apple, Windows, Android and web"),
 ("Microsoft OneNote","microsoft-onenote","On","#7719aa","Free app; Microsoft 365 Personal $9.99/month or $99.99/year adds 1 TB storage","Free with a Microsoft account, 5 GB OneDrive","https://www.microsoft.com/en-us/microsoft-365/onenote/digital-note-taking-app","microsoft.com","Note Taking","The free Microsoft digital notebook for typed notes, pen ink, audio and files on every platform — pay only for extra OneDrive storage and Copilot.","Free on Windows, Mac, iOS, Android and web|Pen ink, sketching and audio notes|Notebooks, sections and pages|Optional Microsoft 365 for 1 TB storage"),
]
for name,slug,mono,color,price,free,url,domain,tag,desc,feats in new_products:
    open(f'images/{slug}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 128 128" role="img"><title>{name}</title><rect width="128" height="128" rx="24" fill="{color}"/><text x="64" y="82" font-family="Arial, sans-serif" font-size="52" font-weight="700" fill="#ffffff" text-anchor="middle">{mono}</text></svg>')

site=open('build_site.py').read()
for name,slug,mono,color,price,free,url,domain,tag,desc,feats in new_products:
    if f"'{name}'" in site or f'"{name}"' in site:
        print(name,'already present'); continue
    # price split: first token as price, rest as note
    parts=price.split(' ',1); p0=parts[0]; note=parts[1] if len(parts)>1 else ''
    if name=='Microsoft OneNote': p0='Free'; note='app; Microsoft 365 Personal $9.99/month or $99.99/year'
    if name=='Evernote': p0='$8.25'; note='/month Starter billed yearly ($99/year; $14.99 monthly)'
    if name=='Bear': p0='$3.99'; note='/month Pro, or $39.99/year; 7-day free trial'
    if name=='Craft': p0='$6'; note='/month Plus billed yearly on the web'
    anchor="\n]\n\n# Editorial"
    assert anchor in site, 'product anchor'
    entry=f"\n ('{name}','Productivity','{p0}','{note}','{url}','{domain}','{mono}','{color}','{tag}','{desc}','{feats}','/images/{slug}.svg'),\n]\n\n# Editorial"
    # insert after snov, subsequent inserts also after snov (order reversed, fine)
    site=site.replace(anchor,entry,1)
    ed_anchor="\n}\n\n# Free plan"
    assert ed_anchor in site, 'editorial anchor'
    ed_map={'Evernote':(4.4,'Researchers who clip and search everything','Web clipper and OCR search|Starter $99/year for 1,000 notes|Works on every platform'),
            'Bear':(4.6,'Apple writers who want calm Markdown','Cheapest paid sync here at $39.99/year|Nested tags, no folder fuss|Beautiful, fast editor'),
            'Craft':(4.5,'People who share polished documents','Docs share as web pages|Free Starter to test|Clean design on every device'),
            'Microsoft OneNote':(4.6,'Students and pen-note takers on a budget','Full app is free|Best pen ink here|Syncs everywhere with OneDrive')}
    r,bf,pros=ed_map[name]
    site=site.replace(ed_anchor,f"\n '{name}': ({r}, '{bf}', '{pros}'),\n}}\n\n# Free plan",1)
    m=re.search(r" 'Snov\.io': \('Free Plan'.*\n",site); assert m
    free_terms={'Evernote':'Free plan is capped at 50 notes, 1 notebook and 1 device. Starter is $99/year ($14.99 monthly) for 1,000 notes and 20 notebooks; Advanced is $249.99/year for unlimited notes.',
                'Bear':'Free on each Apple device on its own. Bear Pro is $3.99/month or $39.99/year for new subscribers with a 7-day free trial, adding iCloud sync, Bear Web, encryption and full exports.',
                'Craft':'Free Starter plan with 1,500 blocks, 1 GB storage and 7-day version history. Plus is $6/month billed yearly on the web and removes block limits.',
                'Microsoft OneNote':'OneNote is free on Windows, Mac, iPhone, iPad, Android and the web with a Microsoft account and 5 GB of OneDrive storage. Microsoft 365 Personal at $99.99/year adds 1 TB storage and Copilot.'}
    site=site[:m.end()]+f" '{name}': ('Free Plan','{free_terms[name]}'),\n"+site[m.end():]
    print(name,'product added')
open('build_site.py','w').write(site)

tools=[
 ("Notion","notion","notion.svg","Plus $10/user/month billed yearly ($12 monthly); Business $20 billed yearly","Free plan for solo use with 7-day page history","Best note taking app to buy for teams and shared docs","4.8/5","https://www.notion.com/pricing",
  "Notion is the note taking app to buy first when notes must turn into shared work: meeting notes become tasks, a product brief becomes a database, and a team wiki lives beside both. Plus at $10 a user a month billed yearly removes the free plan's upload and history limits, which matters the first time someone restores last month's version of a page. The honest catch is per-seat maths: five people on Plus cost $50 a month billed yearly, so invite editors, not everyone. Start free today on your own workspace, build one real project page, then buy Plus yearly when a second person needs to edit every week.",
  "Notes, docs, databases and wikis in one place, generous free plan, templates for everything.",
  "Per-seat price adds up, and it can feel heavy for quick personal notes."),
 ("Obsidian","obsidian","obsidian.svg","App free; Sync Standard $4/user/month billed yearly ($5 monthly)","Free app, no account needed","Best note taking app to buy for private Markdown notes","4.7/5","https://obsidian.md/pricing",
  "Obsidian is the buy for people who want their notes to outlive any company: every note is a plain Markdown file on your own device, linked to related notes and visible in a graph. The app is free for personal and commercial use, so you only pay for Sync Standard at $4 a user a month billed yearly when you want encrypted sync between laptop and phone. A researcher building a library of book notes, or a founder keeping private strategy notes, gets full ownership for $48 a year. Start free today with one vault, write for a week, then buy Sync yearly only if phone access becomes daily.",
  "Free app, notes are files you own, linked notes and a huge plugin library.",
  "No built-in real-time team editing, and plugins take time to learn."),
 ("Evernote","evernote","evernote.svg","Starter $99/year ($14.99 monthly), 1,000 notes and 20 notebooks; Advanced $249.99/year","Free plan: 50 notes, 1 notebook, 1 device","Best note taking app to buy for web clipping and research","4.4/5","https://evernote.com/compare-plans",
  "Evernote is still the buy when capturing is the job: clip a full web article, scan a receipt, save a PDF, then search inside all of them months later. Starter at $99 a year covers 1,000 notes and 20 notebooks, which suits a consultant filing client research or a student saving sources for one big project. Read the limits before you buy, because Advanced at $249.99 a year is a steep jump for unlimited notes, and the free plan's 50-note cap is only a test drive. Start free today, clip ten real pages, check the search finds them, then buy Starter yearly if capture becomes a habit.",
  "Best web clipper and document search here, captures everything into one place.",
  "Free plan is very limited, and unlimited notes cost $249.99 a year."),
 ("Bear","bear","bear.svg","Pro $3.99/month or $39.99/year for new subscribers","Free on each Apple device; 7-day Pro trial","Best note taking app to buy for Apple writers","4.6/5","https://bear.app/",
  "Bear is the buy for writers on iPhone, iPad and Mac who want notes to feel calm, not corporate. You write in clean Markdown, file with nested tags like #work/clients instead of folders, and Pro at $39.99 a year adds iCloud sync, Bear Web, note encryption and export to PDF or DOCX for sharing a draft. At about $3.33 a month billed yearly it is the cheapest paid sync in this guide, which is exactly right for a journal, blog drafts and meeting notes. Start free today on one device, use the 7-day Pro trial to test sync, then buy yearly if you write on two Apple devices.",
  "Cheapest paid plan here, beautiful editor, tags keep filing simple.",
  "Apple-first, so Windows and Android users should pick another app."),
 ("Craft","craft","craft.svg","Plus $6/month billed yearly on the web; app pricing can be higher","Free Starter: 1,500 blocks and 1 GB storage","Best note taking app to buy for polished shared documents","4.5/5","https://www.craft.do/",
  "Craft is the buy when your notes are read by other people: a proposal, a client update or a class handout can be shared as a clean web page in one click, without the reader needing an account. Plus at $6 a month billed yearly on the web removes the free Starter plan's 1,500-block cap and extends version history to 30 days, so a freelancer can keep every client doc in one tidy space. Check where you subscribe, because in-app pricing can be higher than the web price. Start free today, publish one real document, then buy Plus on the web when the block cap gets close.",
  "Documents look polished and share as web pages, free Starter to test properly.",
  "Block cap on free plan, and price differs between web and app stores."),
 ("Microsoft OneNote","microsoft-onenote","microsoft-onenote.svg","Free app; Microsoft 365 Personal $9.99/month or $99.99/year for 1 TB storage","Free with a Microsoft account and 5 GB OneDrive","Best free note taking app to buy nothing for pen notes","4.6/5","https://www.microsoft.com/en-us/microsoft-365/onenote/digital-note-taking-app",
  "OneNote is the pick when the budget is zero and handwriting matters: notebooks split into sections and pages, and you can type, sketch with a pen, record audio and drop files anywhere on the page. The full app is free on Windows, Mac, iPhone, iPad, Android and the web with a Microsoft account, which makes it ideal for students annotating lecture slides or a site manager marking up photos. You only pay for Microsoft 365 Personal at $99.99 a year if 5 GB of free OneDrive storage runs out or you want Copilot and the Office apps. Start free today and spend nothing until storage forces the question.",
  "Completely free full app, best pen and ink tools, syncs on every platform.",
  "Free storage is only 5 GB, and the interface feels dated next to Craft."),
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
body=f'''<p>The best note taking apps to buy in 2026 start with Notion Plus at $10 a user a month billed yearly for teams, Obsidian free with Sync at $4 billed yearly for private Markdown notes, and Bear Pro at $39.99 a year for Apple writers. Start free today on every pick here, write real notes for a week, then buy the one that fits how you actually work.</p>
<p>Note apps charge for three different things: seats for a team, sync between devices, or storage for attachments. Paying for the wrong one is how a free notebook becomes a $249.99 bill. We ranked these six by starting price, free-plan usefulness and fit for teams, writers, students and researchers. Browse our <a href="/category/productivity"><strong>productivity tools to buy</strong></a> and <a href="/free-tools"><strong>free tools and trials</strong></a>, shortlist two from the table, and test both with the same week of real notes before paying.</p>
<h2>Best note taking apps to buy at a glance: prices and free plans</h2>
<table><tr><th>Tool</th><th>Price</th><th>Free plan</th><th>Best for</th><th>Rating</th></tr>
{rows}</table>
<p>Here is the honest budget math. One person can stay at $0 with OneNote or Obsidian, pay $39.99 a year for Bear Pro, $48 a year for Obsidian Sync, $72 a year for Craft Plus billed yearly, or $99 a year for Evernote Starter. Notion Plus at $10 a user billed yearly is $120 a year for one person and $600 a year for a team of five, so it earns its price only when notes are shared work. Price your full stack with our <a href="/tools/saas-cost-calculator"><strong>SaaS cost calculator</strong></a>, pair notes with our <a href="/blog/best-productivity-tools-remote-teams"><strong>best productivity tools for remote teams</strong></a> guide, and keep tasks in our <a href="/blog/best-project-management-tools-compared"><strong>best project management tools to buy</strong></a> picks.</p>
{sections}
<h2>Which note taking app should you choose?</h2>
<p>Buy <a href="/product/notion"><strong>Notion</strong></a> first for team docs and wikis, <a href="/product/obsidian"><strong>Obsidian</strong></a> for private notes you own as files, and <a href="/product/bear"><strong>Bear</strong></a> for calm writing on Apple devices. Choose <a href="/product/evernote"><strong>Evernote</strong></a> for web clipping and searchable research, <a href="/product/craft"><strong>Craft</strong></a> for polished documents you share, and <a href="/product/microsoft-onenote"><strong>Microsoft OneNote</strong></a> for free pen notes. Teams should also read our <a href="/blog/notion-alternatives"><strong>Notion alternatives to buy</strong></a> guide, and anyone unsure can use the <a href="/tool-finder"><strong>Tool Finder</strong></a>.</p>
<h2>Common note taking mistakes to avoid</h2>
<p>Do not move ten years of notes into a new app before testing export — check you can get your notes out as files, the way Obsidian and Bear allow, before you commit. Do not buy a team plan for personal notes: Notion seats and Evernote Advanced solve problems a solo writer does not have. And do not ignore storage caps, because scanned PDFs fill OneNote's free 5 GB and Evernote's note limits faster than typed notes ever will. Our <a href="/blog/best-ai-tools-freelancers"><strong>best AI tools for freelancers</strong></a> guide covers turning notes into finished work.</p>
<h2>Frequently asked questions</h2>
<h3>What is the best note taking app to buy first?</h3>
<p>Notion Plus at $10 a user a month billed yearly is the best note taking app to buy first for most teams, Obsidian free with Sync at $4 billed yearly is best for private notes, and Bear Pro at $39.99 a year is best for Apple writers. OneNote is the best fully free pick.</p>
<h3>Which note taking app is cheapest?</h3>
<p>OneNote and the Obsidian app are free. Bear Pro at $39.99 a year is the cheapest paid sync, followed by Obsidian Sync at $48 a year, Craft Plus at $72 a year billed yearly and Evernote Starter at $99 a year. Every pick here has a free plan or trial, so start free today.</p>
<h3>How much should a small business pay for a note taking app?</h3>
<p>A solo user should pay $0 to $99 a year: OneNote free, Bear $39.99, Obsidian Sync $48, Craft $72 or Evernote Starter $99 a year. A team on Notion Plus pays $10 a user a month billed yearly, so five people cost $600 a year.</p>
<h3>Is there a free note taking app worth starting with?</h3>
<p>Yes. OneNote is a full free app with pen ink and sync, Obsidian is free with notes stored as your own files, and Notion, Craft and Evernote offer free plans with limits. That is enough to test your real workflow before you pay.</p>
<h3>Which note taking app is best for students?</h3>
<p>OneNote is best for most students because it is free, handles pen annotation on slides and syncs everywhere. Bear suits Apple students who write essays, and Notion suits students who plan projects and share notes with a study group.</p>
<h2>How we chose these note taking apps</h2>
<p>Methodology: starting prices, plan limits and free-plan terms were checked on 25 December 2026 against vendor pricing pages and December 2026 pricing reports. Editor ratings are our judgment based on price, free-plan usefulness and fit for teams, writers, students and researchers, not user reviews, and we do not claim hands-on testing. Confirm the current price and limits on the seller site before you buy, because note app pricing changed several times in 2026.</p>
<p><strong>Sources (official pricing pages):</strong> {sources}</p>'''

post={'slug':'best-note-taking-apps','title':'Best Note Taking Apps to Buy in 2026: 6 Picks, Free Plans','meta':'Best note taking apps to buy in 2026: Notion $10, Obsidian free, Bear $39.99/yr. 6 picks with free plans — start free today.','category':'Productivity','image':'/images/best-note-taking-apps.svg','read':'9 min read','date':'25 December 2026','date_short':'25 Dec 2026','updated':'25 December 2026','excerpt':'Notion at $10 is the best note taking app to buy for teams, Obsidian free for private notes, and Bear $39.99 a year for Apple writers — start free today.','body':body}
src=open('build_blog.py').read()
assert 'best-note-taking-apps' not in src
assert ' vs ' not in post['title'].lower()
src=src.replace('\nCOMMERCIAL = {','\nPOSTS += ['+repr(post)+']\n\nCOMMERCIAL = {',1)
src=src.replace('"2026-12-25" if p["slug"] in ("best-cold-email-tools",)','"2026-12-25" if p["slug"] in ("best-cold-email-tools","best-note-taking-apps",)',1)
open('build_blog.py','w').write(src)
print('bold internal links:',len(re.findall(r'<a href="/[^"]+"><strong>',body)),'| words:',len(re.sub(r'<[^>]+>',' ',body).split()))
