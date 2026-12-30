import re, base64, io
from PIL import Image
src_img='images/media-generation-wide-1200x600-advanced-present-0-cdb0f655-0e2e-468b-9977-dc5a8acb3d4a.webp'
im=Image.open(src_img).convert('RGB').resize((1200,600))
buf=io.BytesIO(); im.save(buf,'JPEG',quality=82)
b64=base64.b64encode(buf.getvalue()).decode()
open('images/photoshop-alternatives.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 600" width="1200" height="600"><image href="data:image/jpeg;base64,{b64}" width="1200" height="600"/></svg>')
im.save('images/photoshop-alternatives.webp','WEBP',quality=82)

new_products=[
 ("Affinity","affinity","Af","#0f766e","$0","free full app with a free Canva account; Canva AI tools inside need Canva Pro $144/year","https://www.affinity.studio/","affinity.studio","Photo Editor","Professional photo, vector and layout editing free in one desktop app — start at $0 with a free Canva account, buy Canva Pro only if you want its AI tools.","Free photo, vector and layout studios|RAW editing, layers, masks and batch jobs|PSD and other pro file import|AI tools unlock with Canva Pro $144/year","Professional photo editing on desktop at $0","Full pro toolset free, no trial clock|Photo, vector and layout in one app|Works offline after activation","Free Plan","Affinity is free for individuals with a free Canva account: every photo, vector and layout tool is included at $0 on Mac, Windows and iPad. The Canva AI tools inside Affinity, such as generative fill and background removal, need a paid Canva plan; Canva Pro is $144/year. Prices checked 30 December 2026."),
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
    site=site.replace(ed,f" '{name}': (4.7, '{best}', '{pros}'),\n"+ed,1)
    assert "\n}\ndef free_info" in site
    site=site.replace("\n}\ndef free_info",f" '{name}': ('{ftype}','{ftext}'),\n}}\ndef free_info",1)
    print(name,'added')
open('build_site.py','w').write(site)

tools=[
 ("Affinity","affinity","affinity.svg","Free full app with a free Canva account; Canva AI tools need Canva Pro $144/year","Free plan: every photo, vector and layout tool at $0, no trial clock","Best Photoshop alternative to buy into for pro desktop editing","4.8/5","https://www.affinity.studio/",
  "Affinity is the Photoshop alternative to buy into first in 2026 because the professional app itself now costs $0. Since Canva relaunched it as one app, the photo, vector and layout studios are free for individuals with a free Canva account, on Mac, Windows and iPad, with RAW development, layers, masks, batch jobs and pro file import included. A freelancer who shoots product photos in the morning, designs the label at noon and lays out a price list in the afternoon can do all three in one document without three subscriptions. The only paid layer is Canva AI inside the app: generative fill, background removal and similar tools need a paid Canva plan, and Canva Pro at $144 a year is the cheapest route. That is still far under Photoshop at $22.99 a month on an annual plan billed monthly. Start free today, activate with a free Canva account, and buy Canva Pro only when the AI tools save you paid hours.",
  "Full pro toolset free, photo plus vector plus layout in one app, works offline after activation.",
  "Free Canva account required, AI tools need a paid Canva plan, no Linux version."),
 ("Photopea","photopea","photopea.svg","Free full editor; Premium $5/month or $50/year removes ads","Free plan: full editor with ads, no install, no account needed","Best Photoshop alternative to start today in a browser","4.7/5","https://www.photopea.com/",
  "Photopea is the Photoshop alternative to start today when a PSD file lands in your inbox and Photoshop is not installed. It opens in a browser tab with layers, masks, adjustment tools and PSD, AI, Sketch and XD support, so a seller can swap a product photo inside a client mockup, change the headline text and export a PNG in minutes. Every editing feature is free; Premium at $5 a month or $50 a year only removes the ads beside the canvas, which makes it the cheapest calm workspace here for occasional PSD work. Files are processed locally in your browser rather than uploaded. Heavy files depend on your computer and browser memory, so very large print documents still belong in a desktop app like Affinity or GIMP. Start free today, open your hardest PSD, and buy Premium yearly only if ads interrupt paid work.",
  "Photoshop-style layers and PSD support free, nothing to install, Premium only removes ads.",
  "Ads on the free plan, and heavy files depend on browser and computer power."),
 ("GIMP","gimp","gimp.svg","Free and open source; no paid plan","Free plan: the complete desktop app at $0, forever","Best Photoshop alternative for deep offline retouching","4.6/5","https://www.gimp.org/",
  "GIMP is the Photoshop alternative to keep on your computer when you want deep retouching with no account, no ads and no subscription clock. It is free and open source on Windows, Mac and Linux, with layers, masks, curves, healing tools and a large library of free plugins and brushes. A photographer restoring an old family photo can repair damage, correct color and rebuild a background layer by layer, fully offline, and the same setup works for marketplace product photos that need careful cleanup. Because there is no paid plan, there is also no upsell waiting in the menus. The trade-offs are learning time and file fidelity: the interface takes a weekend to feel natural after Photoshop, and complex PSD smart objects can break on import. Start free today, download it once, and pair it with Photopea when a client PSD needs closer Photoshop behavior.",
  "Completely free forever, powerful offline retouching, huge plugin library.",
  "Steeper learning curve, and complex PSD smart objects can break."),
 ("Pixlr","pixlr","pixlr.svg","Free with ads; Plus $1.99/month billed yearly ($2.49 monthly)","Free plan: editor with ads and basic AI features","Best Photoshop alternative to buy for quick AI photo fixes","4.5/5","https://pixlr.com/",
  "Pixlr is the Photoshop alternative to buy when speed matters more than deep layer work. AI background removal, generative fill and one-click adjustments run in the browser, so a shop owner can clean a product photo, place it on a plain background and publish the listing in a couple of minutes instead of opening a heavy desktop editor. The free plan carries ads and basic AI limits. Plus at $1.99 a month billed yearly, or $2.49 monthly, is the cheapest paid upgrade in this guide and removes ads with unlimited saves across web, desktop and mobile. That makes a full year of quick editing cost about $24, against $275.88 for a year of Photoshop at $22.99 a month billed monthly on an annual plan. It will not replace Affinity or GIMP for careful retouching, and it does not need to. Start free today, fix one real listing photo, then buy Plus yearly if you edit every week.",
  "Fastest AI fixes here, cheapest paid plan at $1.99/month billed yearly.",
  "Free plan has ads and AI limits, lighter layer tools than desktop editors."),
 ("Canva Pro","canva-pro","canva.svg","Free plan; Pro $18/month or $144/year ($12/month billed annually)","Free plan: templates, basic edits and 5 GB storage","Best Photoshop alternative to buy for templates and AI graphics","4.7/5","https://www.canva.com/pricing/",
  "Canva Pro is the Photoshop alternative to buy when the finished post, flyer or presentation matters more than pixel-level editing, and it now does double duty: the same Pro plan also unlocks the Canva AI tools inside Affinity. The free plan covers templates, basic photo edits and 5 GB of storage, enough to turn one product photo into an Instagram post, a story and a flyer without touching layers. Pro at $18 a month, or $144 a year, adds background removal, premium templates and assets, a brand kit, one-click resize for every platform and the Affinity AI studio. For a small business publishing weekly, that combination replaces both a graphics subscription and the AI layer of a photo editor. It is still not a deep photo editor on its own: no serious masks and no RAW workflow in the web app. Start free today, publish your first design, and buy Pro yearly when templates, resizing and Affinity AI together save real hours.",
  "Templates, brand kit and resize, plus AI tools inside Affinity on the same Pro plan.",
  "Web app is not a deep photo editor, and the best assets and AI sit in Pro."),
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
body=f'''<p>The best Photoshop alternatives to buy in 2026 are Affinity free as a full professional desktop app, Photopea free in your browser for PSD files, GIMP free and open source for deep retouching, Pixlr Plus at $1.99 a month billed yearly for quick AI fixes, and Canva Pro at $144 a year for templates plus AI tools inside Affinity. Start free today and keep the editor that finishes your real work.</p>
<p>Photoshop itself costs $22.99 a month on an annual plan billed monthly in the US, which is $275.88 over a year before tax, and that price is exactly why buyers shop for Photoshop alternatives. The 2026 surprise is that the strongest alternative is no longer a cheaper subscription: Affinity, the former Affinity Photo, Designer and Publisher combined into one app, is free for individuals. This guide takes a buying angle, not a feature tour. What does the free plan finish, what does the first paid upgrade cost, and which job does each editor win outright? Browse our <a href="/category/design"><strong>design tools to buy</strong></a> and <a href="/free-tools"><strong>free tools and trials</strong></a>, open the same photo in two editors this week, and buy only the upgrade that removes a real bottleneck.</p>
<h2>Photoshop alternatives at a glance: prices and free plans</h2>
<table><tr><th>Tool</th><th>Price</th><th>Free plan</th><th>Best for</th><th>Rating</th></tr>
{rows}</table>
<p>Run the yearly math before you buy anything. Affinity, Photopea free, GIMP and Pixlr free can carry a full year of editing at $0. Removing ads costs $50 a year on Photopea Premium or about $24 a year on Pixlr Plus billed yearly. Canva Pro at $144 a year is the one real subscription here, and it buys templates, brand tools and the AI studio inside Affinity in a single plan. Even that top option saves about $132 a year against Photoshop at $275.88 a year. Price your whole design stack with our <a href="/tools/saas-cost-calculator"><strong>SaaS cost calculator</strong></a>, start with our <a href="/blog/free-photoshop-alternatives"><strong>free Photoshop alternatives</strong></a> guide if $0 is the whole budget, and see our <a href="/blog/best-free-design-tools-small-business"><strong>best free design tools for small business</strong></a> picks for the wider toolkit.</p>
{sections}
<h2>Which Photoshop alternative should you choose?</h2>
<p>Start free with <a href="/product/affinity"><strong>Affinity</strong></a> for professional desktop editing, open <a href="/product/photopea"><strong>Photopea</strong></a> when a PSD file arrives and nothing is installed, and download <a href="/product/gimp"><strong>GIMP</strong></a> for deep offline retouching with no account. Buy <a href="/product/pixlr"><strong>Pixlr Plus</strong></a> at $1.99 a month billed yearly for fast AI listing photos, and choose <a href="/product/canva-pro"><strong>Canva Pro</strong></a> at $144 a year when templates and Affinity AI are the real purchase. Still deciding? Read our <a href="/blog/best-design-tools-non-designers"><strong>best design tools for non-designers</strong></a> picks, or use the <a href="/tool-finder"><strong>Tool Finder</strong></a>.</p>
<h2>Common mistakes when buying a Photoshop alternative</h2>
<p>Do not judge an editor by its homepage: open your hardest real file, with layers, and export it before you commit your workflow. Do not pay for Canva Pro expecting Photoshop-level retouching in the web app, because templates are its strength and Affinity carries the deep editing. Do not stack two paid editors in the same month hoping one clicks; free plans here are strong enough to decide first. Keep originals backed up in one folder, since browser editors save wherever you tell them and version chaos is easy. Our <a href="/blog/best-ai-image-generator-tools"><strong>best AI image generator tools</strong></a> guide pairs well with these editors when you need fresh images to retouch.</p>
<h2>Frequently asked questions</h2>
<h3>What are the best Photoshop alternatives to buy in 2026?</h3>
<p>Affinity free, Photopea free, GIMP free, Pixlr Plus at $1.99 a month billed yearly and Canva Pro at $144 a year are the best Photoshop alternatives to buy in 2026, each winning a different job from pro desktop editing to quick AI fixes and templates.</p>
<h3>Is Affinity really free, and what do you pay for?</h3>
<p>Yes. Affinity is free for individuals with a free Canva account, including every photo, vector and layout tool at $0. You pay only for the Canva AI tools inside Affinity, such as generative fill and background removal, which need a paid Canva plan; Canva Pro is $144 a year.</p>
<h3>How much does Photoshop cost compared with these alternatives?</h3>
<p>Photoshop costs $22.99 a month on an annual plan billed monthly in the US, or $275.88 over a year before tax. Affinity, Photopea, GIMP and Pixlr free start at $0, Pixlr Plus is about $24 a year billed yearly, and Canva Pro at $144 a year is the most expensive option here.</p>
<h3>Which Photoshop alternative opens PSD files best?</h3>
<p>Photopea opens and saves PSD files best in a browser, including layers and masks, with nothing to install. Affinity and GIMP also import PSD files on desktop, though complex smart objects can flatten or break, so test your hardest client file before you rely on any of them.</p>
<h3>Should I cancel Photoshop before trying an alternative?</h3>
<p>Try Affinity and Photopea free first with real work for one week, then cancel Photoshop once the new editor covers your daily tasks. That order avoids a gap in client work and stops you paying $22.99 a month for a tool you no longer open.</p>
<h2>How we chose these Photoshop alternatives</h2>
<p>Methodology: starting prices, free-plan limits and billing periods were checked on 30 December 2026 against vendor pages and December 2026 pricing reports. Editor ratings are our judgment based on free-plan usefulness, editing depth and fit for small businesses and creators, not user reviews, and we do not claim hands-on testing. Confirm the current price and limits on the seller site before you buy, because pricing changes often.</p>
<p><strong>Sources (official pricing pages):</strong> {sources}</p>'''

post={'slug':'photoshop-alternatives','title':'Best Photoshop Alternatives to Buy in 2026: 5 Picks From $0','meta':'Best Photoshop alternatives in 2026: Affinity and Photopea free, GIMP $0, Pixlr Plus $1.99 yearly, Canva Pro $144. Start free today.','category':'Design','image':'/images/photoshop-alternatives.svg','read':'8 min read','date':'30 December 2026','date_short':'30 Dec 2026','updated':'30 December 2026','excerpt':'Affinity is now a free pro editor, Photopea opens PSD files free, Pixlr Plus is $1.99 a month yearly, and Canva Pro is $144 a year.','body':body}
src=open('build_blog.py').read()
assert "'slug': 'photoshop-alternatives'" not in src and '"slug": "photoshop-alternatives"' not in src
assert ' vs ' not in post['title'].lower()
src=src.replace('\nCOMMERCIAL = {','\nPOSTS += ['+repr(post)+']\n\nCOMMERCIAL = {',1)
src=src.replace('("2026-12-30" if p["slug"] in ("free-photoshop-alternatives","alternatives-to-chatgpt","chatgpt-alternatives",)','("2026-12-30" if p["slug"] in ("free-photoshop-alternatives","alternatives-to-chatgpt","chatgpt-alternatives","photoshop-alternatives",)',1)
open('build_blog.py','w').write(src)
print('bold internal links:',len(re.findall(r'<a href="/[^"]+"><strong>',body)),'| words:',len(re.sub(r'<[^>]+>',' ',body).split()))
