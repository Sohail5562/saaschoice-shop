import re

def monogram(path, letters, color, title):
    open(path,'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 128 128" role="img"><title>{title}</title><rect width="128" height="128" rx="24" fill="{color}"/><text x="64" y="82" font-family="Arial, sans-serif" font-size="44" font-weight="700" fill="#ffffff" text-anchor="middle">{letters}</text></svg>')

monogram('images/adobe-express.svg','Ae','#eb1000','Adobe Express')
monogram('images/vistacreate.svg','Vc','#0057ff','VistaCreate')
monogram('images/kittl.svg','Kt','#111111','Kittl')
monogram('images/visme.svg','Vm','#0ea5a4','Visme')
monogram('images/pixlr.svg','Px','#7c3aed','Pixlr')
monogram('images/photopea.svg','Pp','#18a058','Photopea')

# --- product updates: Canva/Figma price corrections + 2 new products ---
s = open('build_site.py').read()
if '"Adobe Express"' not in s:
    s = s.replace('("Canva Pro","Design","$15","/month"',
                  '("Canva Pro","Design","$18","/month; $144/year ($12/month billed annually)"')
    s = s.replace('("Figma","Design","$15","/editor/month"',
                  '("Figma","Design","$16","/Full seat/month billed annually ($20 monthly)"')
    anchor = ' ("Adobe Creative Cloud","Design"'
    new = (' ("Adobe Express","Design","$9.99","/month billed monthly","https://www.adobe.com/express/","adobe.com","Ae","#eb1000","Design Value","Make social posts, flyers and short videos from 345,000+ free templates, with Adobe Fonts and Firefly AI built in.","345,000+ free templates|1M+ Adobe Stock assets free|250 AI credits on Premium|Brand kits and one-click resize","/images/adobe-express.svg"),\n'
           ' ("VistaCreate","Design","$10","/month billed annually ($13 monthly), up to 10 seats","https://create.vista.com/","create.vista.com","Vc","#0057ff","Team Design Deal","Template design for social posts, ads and presentations — Pro covers up to 10 seats with unlimited brand kits on one subscription.","100K+ free templates|Free plan with 1 Brand Kit, 10 GB|Pro covers up to 10 seats|Unlimited brand kits on Pro","/images/vistacreate.svg"),\n')
    assert anchor in s
    s = s.replace(anchor, new + anchor, 1)
    s = s.replace(' "Adobe Creative Cloud": (',
                  ' "Adobe Express": (4.6, "Cheapest paid design plan", "Premium only $9.99/month, no annual lock-in|345,000+ free templates|Adobe Fonts and Firefly AI"),\n'
                  ' "VistaCreate": (4.6, "Small teams sharing brand kits", "Pro covers up to 10 seats for $10/month yearly|100K+ free templates|Unlimited brand kits on Pro"),\n'
                  ' "Adobe Creative Cloud": (', 1)
    s = s.replace(' "Adobe Creative Cloud": ("Free Trial"',
                  ' "Adobe Express": ("Free Plan","Free plan with 345,000+ templates, 1M+ stock assets, 5 GB storage and limited AI; Premium is $9.99/month."),\n'
                  ' "VistaCreate": ("Free Plan","Free Starter plan for 1 seat with 100K+ templates, 1 Brand Kit and 10 GB storage; Pro is $10/month billed annually."),\n'
                  ' "Adobe Creative Cloud": ("Free Trial"', 1)
    open('build_site.py','w').write(s)
    print('build_site updated')
else:
    print('products already present')

# --- featured image: colorful design-studio scene, different from other articles ---
svg = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 600">
<defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#7c2d12"/><stop offset=".55" stop-color="#c2410c"/><stop offset="1" stop-color="#f59e0b"/></linearGradient></defs>
<rect width="1200" height="600" fill="url(#bg)"/>
<circle cx="105" cy="80" r="150" fill="#ffffff" opacity=".14"/><circle cx="1120" cy="540" r="190" fill="#7c2d12" opacity=".35"/>
<g transform="rotate(-6 880 300)"><rect x="700" y="90" width="360" height="420" rx="26" fill="#ffffff"/>
<rect x="735" y="125" width="290" height="150" rx="16" fill="#00c4cc"/><circle cx="810" cy="190" r="34" fill="#fde68a"/><path d="M735 275 L845 195 L925 255 L985 215 L1025 245 L1025 275 Z" fill="#0f766e"/>
<rect x="735" y="300" width="210" height="26" rx="13" fill="#101828"/><rect x="735" y="342" width="290" height="16" rx="8" fill="#d0d5dd"/><rect x="735" y="368" width="250" height="16" rx="8" fill="#d0d5dd"/>
<rect x="735" y="408" width="150" height="52" rx="26" fill="#f97316"/><text x="810" y="442" font-family="Arial,sans-serif" font-size="24" font-weight="700" fill="#ffffff" text-anchor="middle">START FREE</text></g>
<g transform="rotate(9 640 470)"><rect x="520" y="380" width="240" height="170" rx="20" fill="#1e1b4b"/><text x="640" y="450" font-family="Arial,sans-serif" font-size="30" font-weight="700" fill="#ffffff" text-anchor="middle">LOGO</text><circle cx="640" cy="500" r="26" fill="#f59e0b"/></g>
<rect x="70" y="70" width="205" height="46" rx="23" fill="#ffffff"/><text x="172" y="101" font-family="Arial,sans-serif" font-size="24" font-weight="700" fill="#c2410c" text-anchor="middle">SaaSChoice</text>
<text x="70" y="215" font-family="Arial,sans-serif" font-size="64" font-weight="800" fill="#ffffff">Best Free Design</text>
<text x="70" y="288" font-family="Arial,sans-serif" font-size="64" font-weight="800" fill="#ffffff">Tools 2026</text>
<text x="70" y="345" font-family="Arial,sans-serif" font-size="30" fill="#ffedd5">8 picks for small business — start at $0</text>
<g font-family="Arial,sans-serif" font-size="26" font-weight="700">
<rect x="70" y="395" width="270" height="58" rx="29" fill="#ffffff"/><text x="205" y="433" fill="#9a3412" text-anchor="middle">Canva · Free</text>
<rect x="360" y="395" width="300" height="58" rx="29" fill="#101828"/><text x="510" y="433" fill="#ffffff" text-anchor="middle">Adobe Express $9.99</text></g>
<text x="70" y="525" font-family="Arial,sans-serif" font-size="26" fill="#ffffff">VistaCreate $10 for 10 seats · Pixlr Plus $1.99</text>
</svg>'''
open('images/best-free-design-tools-small-business.svg','w').write(svg)

TOOLS = [
 ("Canva","Pro $18/month, or $144/year ($12/month billed annually) for one person","Free: 1.6M+ templates, 4.7M+ stock items, 1 Brand Kit (3 colors), 5 GB storage","Best free design tool to start with","4.8/5","/images/canva.svg","https://www.canva.com/","/product/canva-pro",
  "Canva is the free design tool to start with today: the free plan alone covers 1.6 million templates, millions of free photos and graphics, one Brand Kit and 5 GB of storage, with no watermark on exports. A bakery can make a week of Instagram posts, a price list and a shop poster before paying anything. Buy Pro at $144 a year when you need background removal, Magic Resize, premium assets and five Brand Kits.",
  "Largest free template library here, a Brand Kit even on free, and exports with no watermark.",
  "Pro is per person, so a three-person team pays three seats; transparent PNG and SVG exports need Pro."),
 ("Adobe Express","Premium $9.99/month billed monthly, no annual commitment","Free: 345,000+ templates, 1M+ stock assets, 5,000+ fonts, 5 GB storage, no card","Cheapest paid design plan to buy","4.6/5","/images/adobe-express.svg","https://www.adobe.com/express/","/product/adobe-express",
  "Adobe Express is the cheapest paid design plan to buy: Premium is $9.99 a month billed monthly with no annual lock-in, against Canva Pro at $18 month to month. The free plan already includes 345,000+ templates, over a million Adobe Stock assets, 5,000+ Adobe Fonts and scheduling for one account per social network. Start free, then buy Premium for brand kits, one-click resize and 250 generative AI credits a month.",
  "Lowest monthly paid price, real Adobe Fonts and stock, and free scheduling on the free plan.",
  "No Brand Kit on free, and Premium is monthly only, so a full year costs $119.88."),
 ("VistaCreate","Pro $10/month billed annually ($120/year, $13 monthly), up to 10 seats","Free Starter: 100K+ templates, 1M+ assets, 1 Brand Kit, 10 GB storage, 1 seat","Best team deal: 10 seats, one price","4.6/5","/images/vistacreate.svg","https://create.vista.com/","/product/vistacreate",
  "VistaCreate is the design tool to buy when a small team shares the work: Pro is $10 a month billed annually and covers up to 10 seats with unlimited brand kits, so a five-person shop pays $120 a year total instead of five separate subscriptions. The free Starter plan gives one seat, 100K+ templates, a Brand Kit and 10 GB of storage. Start free today and buy Pro when a second person needs access.",
  "One flat price for up to 10 seats, unlimited brand kits on Pro, and a 14-day free trial.",
  "Smaller template and stock library than Canva, and AI tools sit on the paid plan."),
 ("Figma","Professional Full seat $16/month billed annually ($20 monthly); viewers free","Free Starter: unlimited drafts, 3 team design files, 30-day history, 500 AI credits/month","Best free tool for website and app design","4.8/5","/images/figma.svg","https://www.figma.com/","/product/figma",
  "Figma is the free design tool to buy for website and app work, not social posts: the free Starter plan gives unlimited personal drafts, three shared team files and real-time co-editing in the browser. A small agency can mock up a client homepage free, share a link, and collect comments the same day. Buy Professional at $16 per Full seat billed annually when you need unlimited files, team libraries and Dev Mode.",
  "Real-time collaboration, excellent prototyping, and free viewers and commenters on paid plans.",
  "Overkill for flyers and posts, and every editor needs a paid seat on Professional."),
 ("Kittl","Pro $14/month billed annually ($19 monthly) per editor","Free: 5 projects, low-resolution exports, personal use only","Best for logos, T-shirts and merch","4.5/5","/images/kittl.svg","https://www.kittl.com/",None,
  "Kittl is the design tool to buy for logos, T-shirt graphics and labels: its vector editor, text effects and vintage textures produce print-ready merch that template tools struggle with. Pro is $14 a month billed annually and adds a commercial license, SVG and high-resolution exports. Use the free plan to learn the editor, but note it is personal use only, so buy Pro before you sell anything made with it.",
  "Strong typography and vector tools, print-ready exports, and a clear commercial license on Pro.",
  "Free plan cannot be used commercially, and prices rose in late 2026, so check before buying."),
 ("Visme","Starter $12.25/month billed annually ($147/year, $29 monthly)","Free Basic: unlimited drafts, 500 MB storage, but no downloads","Best for infographics and reports","4.4/5","/images/visme.svg","https://www.visme.co/",None,
  "Visme is the design tool to buy for infographics, reports and data-heavy presentations: charts, data widgets and interactive content sit in the same editor as your slides. Starter is $12.25 a month billed annually and unlocks JPG, PNG and PDF downloads. Be honest with yourself about the free plan, though: it blocks downloads entirely, so treat it as a trial and budget for Starter from day one.",
  "Best chart and infographic tools here, with live-data widgets for reports.",
  "Free plan allows no downloads, and month-to-month Starter jumps to $29."),
 ("Pixlr","Plus $1.99/month billed annually ($2.49 monthly); Premium $7.99 billed annually","Free browser editor with ads, daily save cap and limited AI credits","Cheapest paid upgrade: $1.99/month","4.4/5","/images/pixlr.svg","https://pixlr.com/",None,
  "Pixlr is the cheapest paid design upgrade to buy: Plus is $1.99 a month billed annually, removes ads and the daily save cap, and adds 80 AI credits a month for background removal and object cleanup. The free editor runs in the browser with layers and masks, so a shop owner can fix a product photo in minutes. Start free, and buy Plus the first week the ads slow you down.",
  "Lowest paid price in this guide, real layers and masks, and useful AI photo tools.",
  "Free plan has ads and a save cap, and 80 AI credits run out fast on big batches."),
 ("Photopea","Free full editor; optional Premium passes remove ads (priced in the app)","Free: full Photoshop-style editor, PSD support, unlimited exports, with ads","Best free Photoshop-style editor","4.6/5","/images/photopea.svg","https://www.photopea.com/",None,
  "Photopea is the free design tool to open when someone sends you a PSD file: it is a full Photoshop-style editor in the browser with layers, masks and smart objects, free with ads and no account needed. A freelancer can edit a client's layered banner at full resolution for $0. There is no subscription to buy; optional Premium passes simply remove the ads, so start free today and pay only if the ads bother you.",
  "Full layered editor for $0, opens PSD and other pro formats, and exports without a watermark.",
  "No template library or brand kits, and the interface assumes you know photo editing."),
]

rows = "\n".join(f"<tr><td>{t[0]}</td><td>{t[1]}</td><td>{t[2]}</td><td>{t[3]}</td><td>{t[4]}</td></tr>" for t in TOOLS)
sections = ""
for i,t in enumerate(TOOLS,1):
    prod = f' See our <a href="{t[7]}"><strong>{t[0]} price and free plan</strong></a> page before you buy.' if t[7] else ""
    sections += f"""
<h2>{i}. {t[0]} — {t[3].lower()}</h2>
<figure class="post-fig"><img class="post-inline-img" src="{t[5]}" alt="{t[0]} logo" loading="lazy"><figcaption>{t[0]} — {t[1]}.</figcaption></figure>
<p><strong>Price:</strong> {t[1]}. <strong>Free plan:</strong> {t[2]}. <strong>Best for:</strong> {t[3]}.{prod} Start free today and upgrade only when a real limit blocks your work.</p>
<p>{t[8]}</p>
<p><strong>Pros:</strong> {t[9]}</p>
<p><strong>Cons:</strong> {t[10]}</p>
<p><a class="btn buy" href="{t[6]}" target="_blank" rel="sponsored nofollow noopener">Try {t[0]} free / Buy now</a></p>"""

body = f"""<p>The best free design tools for small business in 2026 start at $0: Canva is the best free pick to start with, with 1.6M+ free templates and a Brand Kit on the free plan, and Pro at $144 a year when you outgrow it. Adobe Express Premium is the cheapest paid plan at $9.99 a month, VistaCreate Pro covers up to 10 seats for $10 a month billed annually, and Pixlr Plus is only $1.99 a month. Start free today, make real posts for one week, then buy the plan that removes the limit you actually hit.</p>
<p>We ranked these eight tools by what the free plan really lets you finish, the cheapest paid price, and the job each one does best, because a logo tool and a social-post tool are not interchangeable. Browse our <a href="/category/design"><strong>Design tools to buy</strong></a> and <a href="/free-tools"><strong>free tools and trials</strong></a>, then shortlist two tools from the table and test both free.</p>
<h2>Best free design tools for small business at a glance: prices and free plans</h2>
<table><tr><th>Tool</th><th>Price</th><th>Free plan</th><th>Best for</th><th>Rating</th></tr>
{rows}</table>
<p>Here is the team math that matters: five people on Canva Pro month to month pay $90 a month, five VistaCreate seats share one $10-a-month Pro plan billed annually, and one Adobe Express Premium seat is $9.99 with no annual commitment. Same design work, very different bill. Read our <a href="/blog/best-design-tools-non-designers"><strong>best design tools for non-designers</strong></a> guide for the beginner angle, and price your whole stack with our <a href="/tools/saas-cost-calculator"><strong>SaaS cost calculator</strong></a> before annual billing.</p>
{sections}
<h2>Which free design tool should your small business choose?</h2>
<p>Start free with <a href="/product/canva-pro"><strong>Canva</strong></a> for everyday posts, flyers and presentations, buy <a href="/product/adobe-express"><strong>Adobe Express</strong></a> when you want the cheapest paid plan at $9.99 a month, and buy <a href="/product/vistacreate"><strong>VistaCreate</strong></a> when up to 10 people share brand kits on one $10 plan. Choose <a href="/product/figma"><strong>Figma</strong></a> for website and app design, Kittl for merch, Visme for reports, Pixlr for cheap photo fixes and Photopea for free PSD editing. Pair design with our <a href="/blog/best-automation-tools-small-business"><strong>best automation tools for small business</strong></a> and <a href="/blog/best-email-marketing-software-small-business"><strong>best email marketing software for small business</strong></a> guides so finished designs actually reach customers, and use the <a href="/tool-finder"><strong>Tool Finder</strong></a> if your budget is still unclear.</p>
<h2>Common design-tool mistakes to avoid</h2>
<p>Do not buy annual billing before a free week shows which limits you hit. Do not sell designs made on a personal-use free plan, such as Kittl free, without the commercial license. Keep one master copy of your logo, colors and fonts outside any single tool, so switching stays cheap. Our <a href="/blog/best-ai-writing-tools-small-business"><strong>best AI writing tools for small business</strong></a> guide covers the words that go on the design, the <a href="/blog/best-productivity-tools-remote-teams"><strong>best productivity tools for remote teams</strong></a> guide covers sharing the work, and the <a href="/compare"><strong>compare tools</strong></a> page lines these prices up side by side.</p>
<h2>Frequently asked questions</h2>
<h3>What is the best free design tool for a small business?</h3>
<p>Canva is the best free design tool to start with: 1.6M+ free templates, millions of free stock items, one Brand Kit and 5 GB of storage for $0, with Pro at $144 a year when you need more. VistaCreate free is the closest alternative, with 100K+ templates and 10 GB of storage.</p>
<h3>Which design tool is cheapest to buy?</h3>
<p>Pixlr Plus at $1.99 a month billed annually is the cheapest paid plan, for photo editing. For template design, Adobe Express Premium at $9.99 a month billed monthly and VistaCreate Pro at $10 a month billed annually for up to 10 seats are the cheapest strong picks.</p>
<h3>How much should a small business pay for design tools?</h3>
<p>Most small businesses should pay $0 to $15 a month at the start: free Canva, Adobe Express $9.99, VistaCreate $10 for a whole team, Visme $12.25 and Kittl $14, billed annually where noted. Pay per-seat prices like Figma at $16 only for people who design every day.</p>
<h3>Can I use free design tools for commercial work?</h3>
<p>Yes on Canva, Adobe Express and VistaCreate free plans, within each tool's asset license terms, so check stock-photo rules before printing. Kittl's free plan is personal use only, so buy Pro at $14 a month billed annually before selling merch or logos made there.</p>
<h3>Is there a free Photoshop alternative in the browser?</h3>
<p>Yes. Photopea is a full layered editor that opens PSD files free in the browser with ads and no account, and Pixlr offers a free editor with layers, masks and AI background removal, with Plus at $1.99 a month billed annually to remove ads.</p>
<h2>How we chose these free design tools</h2>
<p>Methodology: starting prices, free-plan limits and license terms were checked on 21 December 2026 against vendor pricing pages and December 2026 pricing reports. Editor ratings are our judgment based on price, free-plan usefulness and fit for a small business, not user reviews, and we do not claim hands-on testing. Confirm the current price on the seller site before you buy, because per-person, per-seat and flat team pricing change the real bill.</p>"""

post = {
 'slug':'best-free-design-tools-small-business',
 'title':'Best Free Design Tools for Small Business 2026: 8 Picks From $0',
 'meta':'Best free design tools for small business in 2026: Canva free, Adobe Express $9.99, VistaCreate $10 for 10 seats, Pixlr $1.99. Start free today.',
 'category':'Design',
 'image':'/images/best-free-design-tools-small-business.svg',
 'read':'10 min read',
 'date':'21 December 2026','date_short':'21 Dec 2026','updated':'21 December 2026',
 'excerpt':'Canva is the best free design tool for small business to start with: 1.6M+ free templates, Pro $144/year. Adobe Express is $9.99/month and VistaCreate $10 covers 10 seats — start free today.',
 'body':body,
}
src = open('build_blog.py').read()
assert 'best-free-design-tools-small-business' not in src, 'already exists'
assert ' vs ' not in post['title'].lower()
src = src.replace('\nCOMMERCIAL = {', '\nPOSTS += [' + repr(post) + ']\n\nCOMMERCIAL = {', 1)
src = src.replace('("2026-12-21" if p["slug"] in ("best-automation-tools-small-business",)',
                  '("2026-12-21" if p["slug"] in ("best-automation-tools-small-business","best-free-design-tools-small-business",)', 1)
open('build_blog.py','w').write(src)
links = len(re.findall(r'<a href="/[^"]+"><strong>', body))
print('bold internal links:', links, '| words:', len(re.sub(r'<[^>]+>',' ',body).split()))
assert links >= 14
