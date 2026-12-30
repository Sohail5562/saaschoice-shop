import re, base64, io
from PIL import Image
src_img='images/media-generation-wide-1200x600-advanced-present-0-e9af17c8-e3a2-46f8-8c21-0aa34682e2eb.webp'
im=Image.open(src_img).convert('RGB').resize((1200,600))
buf=io.BytesIO(); im.save(buf,'JPEG',quality=82)
b64=base64.b64encode(buf.getvalue()).decode()
open('images/free-photoshop-alternatives.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 600" width="1200" height="600"><image href="data:image/jpeg;base64,{b64}" width="1200" height="600"/></svg>')
im.save('images/free-photoshop-alternatives.webp','WEBP',quality=82)

new_products=[
 ("Photopea","photopea","Ph","#18a999","$0","free full editor in browser with ads; Premium $5/month or $50/year removes ads","https://www.photopea.com/","photopea.com","Photo Editor","Photoshop-style photo editing free in your browser — layers, masks and PSD files at $0, Premium $5 a month only removes the ads.","Free full editor, no install|Opens PSD, AI, Sketch and XD files|Layers, masks and adjustment tools|Premium $5/month or $50/year removes ads","Anyone who needs Photoshop-style editing free in a browser","Full editor free, nothing to install|Opens and saves PSD files|Premium only removes ads, features stay free","Free Plan","The full editor is free in your browser with ads beside the canvas; every editing feature works at $0. Premium is $5/month or $50/year and only removes ads. Prices checked 30 December 2026."),
 ("GIMP","gimp","Gi","#5c5543","$0","free and open source, no paid plan","https://www.gimp.org/","gimp.org","Photo Editor","Free open-source photo editor for Windows, Mac and Linux — deep retouching, layers and plugins at $0 with no paid plan waiting.","Free and open source forever|Layers, masks and advanced retouching|Huge plugin and brush library|Windows, Mac and Linux","Deep photo retouching on a desktop at $0","Completely free with no upsell|Powerful layers, masks and plugins|Runs offline on any computer","Free Plan","GIMP is free and open source with no paid plan at all — download it for Windows, Mac or Linux and every feature is included. Prices checked 30 December 2026."),
 ("Krita","krita","Kr","#3daee9","$0","free and open source, no paid plan","https://krita.org/","krita.org","Digital Painting","Free open-source painting studio built for artists — brushes, layers and animation tools at $0, made for drawing tablets.","Free and open source forever|Brush engines built for digital painting|Layers, masks and animation tools|Windows, Mac and Linux","Digital painting and illustration at $0","Brushes artists actually love|Free forever, no account needed|Animation and comic tools included","Free Plan","Krita is free and open source with no paid plan — the full painting studio, brushes and animation tools are included at $0. Prices checked 30 December 2026."),
 ("Pixlr","pixlr","Px","#00bfa5","$0","free with ads; Plus $1.99/month billed yearly ($2.49 monthly) removes ads","https://pixlr.com/","pixlr.com","Photo Editor","Fast browser photo editing free with ads — Plus at $1.99 a month billed yearly is the cheapest paid upgrade here, with AI tools included.","Free editor with ads, no install|Plus $1.99/month billed yearly, ad-free|AI background removal and generative fill|Web, desktop and mobile apps","Quick photo fixes and AI edits in a browser","Cheapest paid plan here at $1.99/month yearly|Fast AI background removal|Same account on web and mobile","Free Plan","Free plan covers the editor with ads and basic AI features. Plus is $1.99/month billed yearly ($2.49 monthly) and removes ads with unlimited saves. Prices checked 30 December 2026."),
]
site=open('build_site.py').read()
for name,slug,mono,color,price,note,url,domain,cat,desc,feats,best,pros,ftype,ftext in new_products:
    open(f'images/{slug}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 128 128" role="img"><title>{name}</title><rect width="128" height="128" rx="24" fill="{color}"/><text x="64" y="82" font-family="Arial, sans-serif" font-size="52" font-weight="700" fill="#ffffff" text-anchor="middle">{mono}</text></svg>')
    if f"('{name}'" in site or f'("{name}"' in site:
        print(name,'already present'); continue
    anchor="'/images/render.svg'),\n"
    assert anchor in site, 'product anchor'
    entry=f"'/images/render.svg'),\n ('{name}','Design','{price}','{note}','{url}','{domain}','{mono}','{color}','{cat}','{desc}','{feats}','/images/{slug}.svg'),\n"
    site=site.replace(anchor,entry,1)
    ed=" 'Render': (4.6,"
    assert ed in site
    site=site.replace(ed,f" '{name}': (4.5, '{best}', '{pros}'),\n"+ed,1)
    assert "\n}\ndef free_info" in site
    site=site.replace("\n}\ndef free_info",f" '{name}': ('{ftype}','{ftext}'),\n}}\ndef free_info",1)
    print(name,'added')
open('build_site.py','w').write(site)

tools=[
 ("Photopea","photopea","photopea.svg","Free full editor; Premium $5/month or $50/year removes ads","Free plan: full editor with ads, no install, no account needed","Best free Photoshop alternative to start today in a browser","4.7/5","https://www.photopea.com/",
  "Photopea is the free Photoshop alternative to start with today because it feels like Photoshop the moment it opens: layers, masks, adjustment tools and PSD support, all inside a browser tab with nothing to install. A seller who receives a PSD mockup from a client can open it, swap the product photo, change the text and export a PNG in minutes, without paying for Adobe or creating an account. Every editing feature is free; the ads beside the canvas are the only catch, and Premium at $5 a month or $50 a year simply removes them. Files are processed locally in your browser, so private photos are not uploaded to a server. Start free today, open your first PSD, and only buy Premium if the ads slow you down.",
  "Full Photoshop-style editor free, opens PSD files, nothing to install.",
  "Ads beside the canvas on free, and heavy files depend on your computer and browser."),
 ("GIMP","gimp","gimp.svg","Free and open source; no paid plan","Free plan: the complete desktop app at $0, forever","Best free Photoshop alternative to buy into for deep retouching","4.6/5","https://www.gimp.org/",
  "GIMP is the free Photoshop alternative for deep retouching on your own computer. It is open source, completely free, and there is no paid plan waiting to upsell you later, which makes it the safest long-term $0 pick here. Layers, masks, curves, healing tools and a huge library of free plugins and brushes cover serious photo work: a photographer restoring an old family photo can repair damage, correct color and rebuild backgrounds layer by layer, offline, with no subscription clock running. The interface takes a weekend to learn if you come from Photoshop, and some PSD files with complex smart objects will not open perfectly. Start free today, download it once, and it is yours to keep.",
  "Completely free forever, powerful retouching, works offline.",
  "Steeper learning curve, and complex PSD smart objects can break."),
 ("Krita","krita","krita.svg","Free and open source; no paid plan","Free plan: full painting studio at $0, forever","Best free Photoshop alternative for digital painting","4.6/5","https://krita.org/",
  "Krita is the free Photoshop alternative to choose when your work is painting, not photo fixing. It was built by artists for artists, so the brush engines feel natural with a drawing tablet, and layers, masks, color management and even frame-by-frame animation are all included at $0. An illustrator drawing a children's book or a comic can sketch, ink, color and export print-ready pages without a monthly bill, and the same file opens on Windows, Mac and Linux. It is less suited to heavy photo retouching or print-layout work, where GIMP or Photopea fit better. Start free today, plug in your tablet, and spend your budget on brushes only if you ever want extras.",
  "Brushes made for painting, animation included, free forever.",
  "Painting-first design, weaker for photo retouching and layout."),
 ("Pixlr","pixlr","pixlr.svg","Free with ads; Plus $1.99/month billed yearly ($2.49 monthly)","Free plan: editor with ads and basic AI features","Best free Photoshop alternative for quick AI photo fixes","4.5/5","https://pixlr.com/",
  "Pixlr is the free Photoshop alternative for quick fixes that need to look good fast. Background removal, generative fill and one-click adjustments run in the browser, so a shop owner can clean up a product photo, drop it on a plain background and post it to a listing in a couple of minutes. The free plan carries ads and basic AI limits, and Plus at $1.99 a month billed yearly ($2.49 monthly) is the cheapest paid upgrade in this guide, removing ads and unlocking unlimited saves across web, desktop and mobile. It will not replace deep layer work in Photopea or GIMP, and that is fine, because speed is its job. Start free today, fix one photo, then buy Plus yearly if you edit every week.",
  "Fastest AI fixes here, cheapest paid plan at $1.99/month yearly.",
  "Free plan has ads and AI limits, lighter layer tools than Photopea."),
 ("Canva Pro","canva-pro","canva.svg","Free plan; Pro $18/month or $144/year ($12/month billed annually)","Free plan: templates, basic edits and 5 GB storage","Best free Photoshop alternative to buy for social graphics","4.7/5","https://www.canva.com/pricing/",
  "Canva is the free Photoshop alternative to buy when the finished post matters more than pixel-level editing. The free plan already covers templates, basic photo edits and 5 GB of storage, so a small business can turn one product photo into an Instagram post, a story and a flyer without touching layers at all. Pro at $18 a month, or $144 a year, adds background removal, premium templates and assets, a brand kit and one-click resize for every platform, which is where weekly social content gets fast. It is not a true photo editor: no serious masks, no PSD workflow, no RAW processing. Start free today, publish your first design, and buy Pro yearly only when templates and resizing save you real hours.",
  "Templates and resize make social graphics fast, generous free plan.",
  "Not a deep photo editor, and the best assets and AI sit in Pro."),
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
body=f'''<p>The best free Photoshop alternatives to start today are Photopea free in your browser with full layers and PSD support, GIMP and Krita completely free on your desktop, Pixlr free for quick AI fixes with Plus at $1.99 a month billed yearly, and Canva free for social graphics with Pro at $144 a year. Start free today and edit your first photo at $0.</p>
<p>Photoshop is excellent, but its subscription is hard to justify when you edit a few photos a week. The good news is that free no longer means weak: Photopea opens real PSD files, GIMP retouches at a professional level, Krita paints like a studio tool, Pixlr removes backgrounds with AI, and Canva turns photos into finished posts. We ranked these five by what the free plan actually lets you finish, how close the editing feels to Photoshop, and what the first paid upgrade costs when you outgrow free. Browse our <a href="/category/design"><strong>design tools to buy</strong></a> and <a href="/free-tools"><strong>free tools and trials</strong></a>, then open the same photo in two of these editors and keep the one that feels natural.</p>
<h2>Best free Photoshop alternatives at a glance: prices and free plans</h2>
<table><tr><th>Tool</th><th>Price</th><th>Free plan</th><th>Best for</th><th>Rating</th></tr>
{rows}</table>
<p>Here is the honest budget math. A full year of editing can cost $0 on Photopea, GIMP, Krita, Pixlr free or Canva free. Removing ads costs $50 a year on Photopea Premium or about $24 a year on Pixlr Plus billed yearly. Canva Pro at $144 a year is the only real subscription here, and it buys templates and brand tools rather than deeper editing. Compare that with paying every month for a photo editor you open twice a week. Price your full design stack with our <a href="/tools/saas-cost-calculator"><strong>SaaS cost calculator</strong></a>, see our <a href="/blog/best-free-design-tools-small-business"><strong>best free design tools for small business</strong></a> picks, and if paid pro editors are on your list, read our <a href="/blog/photoshop-alternatives"><strong>Photoshop alternatives to buy</strong></a> guide next.</p>
{sections}
<h2>Which free Photoshop alternative should you choose?</h2>
<p>Start free with <a href="/product/photopea"><strong>Photopea</strong></a> when you need Photoshop-style layers and PSD files today, download <a href="/product/gimp"><strong>GIMP</strong></a> for deep offline retouching, and choose <a href="/product/krita"><strong>Krita</strong></a> when you paint or illustrate. Pick <a href="/product/pixlr"><strong>Pixlr</strong></a> for fast AI fixes at $1.99 a month billed yearly, and buy <a href="/product/canva-pro"><strong>Canva Pro</strong></a> when templates and social graphics are the real job. Still deciding? Read our <a href="/blog/best-design-tools-non-designers"><strong>best design tools for non-designers</strong></a> picks, or use the <a href="/tool-finder"><strong>Tool Finder</strong></a>.</p>
<h2>Common free-editor mistakes to avoid</h2>
<p>Do not judge a free editor by its homepage: open your hardest real file, with layers, and export it before you commit. Do not pay for Canva Pro expecting Photoshop-level retouching, because templates are its strength, not masks. And keep your originals backed up in one folder, since free browser editors save wherever you tell them, which makes version chaos easy. Our <a href="/blog/best-ai-image-generator-tools"><strong>best AI image generator tools</strong></a> guide pairs well with these editors when you need fresh images to edit.</p>
<h2>Frequently asked questions</h2>
<h3>What is the best free Photoshop alternative to start with?</h3>
<p>Photopea is the best free Photoshop alternative to start with for most people because the full editor, layers, masks and PSD support are free in a browser with nothing to install. GIMP suits deep desktop retouching, Krita suits painting, Pixlr suits quick AI fixes and Canva suits social graphics.</p>
<h3>Which free Photoshop alternative opens PSD files?</h3>
<p>Photopea opens and saves PSD files best among these free picks, including layers and masks, right in your browser. GIMP also opens PSD files, though complex smart objects can break, so test your hardest file before you rely on it for client work.</p>
<h3>Are GIMP and Krita really free forever?</h3>
<p>Yes. GIMP and Krita are free and open source with no paid plan, no account and no feature lock. You download the full desktop app for Windows, Mac or Linux at $0 and every tool is included.</p>
<h3>How much does it cost to remove ads from free editors?</h3>
<p>Photopea Premium costs $5 a month or $50 a year and only removes ads, since every feature is already free. Pixlr Plus costs $1.99 a month billed yearly, or $2.49 monthly, and removes ads with unlimited saves.</p>
<h3>Is Canva a good Photoshop replacement?</h3>
<p>Canva replaces Photoshop only for finished graphics like social posts, flyers and presentations, where templates matter more than layers. For real photo editing with masks and PSD files, start free with Photopea or GIMP instead, and buy Canva Pro at $144 a year only for templates, brand kit and resizing.</p>
<h2>How we chose these free Photoshop alternatives</h2>
<p>Methodology: starting prices, free-plan limits and billing periods were checked on 30 December 2026 against vendor pages and December 2026 pricing reports. Editor ratings are our judgment based on free-plan usefulness, editing depth and fit for small businesses and creators, not user reviews, and we do not claim hands-on testing. Confirm the current price and limits on the seller site before you buy, because pricing changes often.</p>
<p><strong>Sources (official pricing pages):</strong> {sources}</p>'''

post={'slug':'free-photoshop-alternatives','title':'Best Free Photoshop Alternatives to Buy in 2026: 5 Picks From $0','meta':'Best free Photoshop alternatives in 2026: Photopea, GIMP and Krita free, Pixlr Plus $1.99 yearly, Canva free. Start free today at $0.','category':'Design','image':'/images/free-photoshop-alternatives.svg','read':'8 min read','date':'30 December 2026','date_short':'30 Dec 2026','updated':'30 December 2026','excerpt':'Photopea free is the best Photoshop alternative to start today, GIMP and Krita cost $0 forever, and Pixlr Plus is $1.99 a month yearly.','body':body}
src=open('build_blog.py').read()
assert 'free-photoshop-alternatives' not in src
assert ' vs ' not in post['title'].lower()
src=src.replace('\nCOMMERCIAL = {','\nPOSTS += ['+repr(post)+']\n\nCOMMERCIAL = {',1)
src=src.replace('("2026-12-29" if p["slug"] in (','("2026-12-30" if p["slug"] in ("free-photoshop-alternatives",) else "2026-12-29" if p["slug"] in (',1)
open('build_blog.py','w').write(src)
print('bold internal links:',len(re.findall(r'<a href="/[^"]+"><strong>',body)),'| words:',len(re.sub(r'<[^>]+>',' ',body).split()))
