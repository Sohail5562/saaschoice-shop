#!/usr/bin/env python3
"""Free online utilities for SaaSChoice.shop (added 2026-12-19).

Five browser-based tools visitors can use free, no signup:
word counter, subscription availability checker, SaaS cost calculator,
password generator and UTM link builder. Called from build_site.py so the
pages, the /free-tools section and the sitemap stay in sync on rebuilds.
All tools run locally in the visitor's browser; nothing is uploaded.
"""
import os

UTILITIES = [
    ("word-counter", "🔤", "Word Counter",
     "Count words, characters, sentences and reading time for any article — free, instant, no signup."),
    ("subscription-checker", "✅", "Subscription Availability Checker",
     "Check which SaaS tools have a free plan, a free trial, or are paid only — with starting prices."),
    ("saas-cost-calculator", "🧮", "SaaS Cost Calculator",
     "Work out the real monthly and yearly cost of per-user software for your team size."),
    ("password-generator", "🔐", "Strong Password Generator",
     "Generate strong random passwords in your browser. Nothing is sent or stored anywhere."),
    ("utm-builder", "🔗", "UTM Link Builder",
     "Build campaign tracking links for ads, social posts and newsletters in seconds."),
]

CSS = """<style>
.u-stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(128px,1fr));gap:14px;margin:20px 0}
.u-stat{background:var(--bg-soft);border:1px solid var(--line);border-radius:14px;padding:16px 10px;text-align:center}
.u-stat b{display:block;font-size:26px;color:var(--navy);line-height:1.2}
.u-stat span{font-size:13px;color:var(--mut)}
textarea.u-in,input.u-in,select.u-in{width:100%;padding:13px;border:1.5px solid var(--line);border-radius:10px;font:inherit;background:#fff;margin-top:6px}
textarea.u-in{min-height:220px;resize:vertical}
.u-row{display:flex;gap:10px;flex-wrap:wrap;margin:14px 0;align-items:center}
.u-out{background:var(--bg-soft);border:1px solid var(--line);border-radius:14px;padding:18px;word-break:break-all;font-size:16px}
.u-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:18px;margin:20px 0}
.u-card{border:1px solid var(--line);border-radius:16px;padding:22px;background:#fff}
.u-card h3{margin:8px 0 6px;color:var(--navy)}
.u-card p{color:var(--mut);margin:0 0 14px}
.u-ico{font-size:30px;line-height:1}
.u-meter{height:12px;background:var(--line);border-radius:99px;overflow:hidden;margin:10px 0}
.u-meter i{display:block;height:100%;background:var(--emerald);width:0;transition:width .3s}
.u-table{width:100%;border-collapse:collapse}
.u-table th,.u-table td{border-bottom:1px solid var(--line);padding:10px 8px;text-align:left;font-size:15px;vertical-align:top}
label.u-lab{display:block;font-weight:700;color:var(--navy);margin:14px 0 0}
.u-checks{display:flex;gap:18px;flex-wrap:wrap;margin:14px 0;font-weight:600;color:var(--navy)}
.u-checks label{display:flex;gap:8px;align-items:center}
.u-checks input{width:20px;height:20px}
</style>"""


def utilities_section():
    cards = "".join(
        f'<div class="u-card"><div class="u-ico" aria-hidden="true">{ico}</div>'
        f'<h3>{name}</h3><p>{desc}</p>'
        f'<a class="btn" href="/tools/{slug}">Use Free →</a></div>'
        for slug, ico, name, desc in UTILITIES)
    return (CSS + '<section><h2>Free online tools — use them right here, no signup</h2>'
            '<p class="sub">Five handy tools we built for small teams and writers. They run in your '
            'browser, cost nothing, and need no account.</p>'
            f'<div class="u-grid">{cards}</div></section>')


def _related(current):
    links = "".join(
        f'<div class="u-card"><div class="u-ico" aria-hidden="true">{ico}</div>'
        f'<h3>{name}</h3><p>{desc}</p><a class="btn" href="/tools/{slug}">Use Free →</a></div>'
        for slug, ico, name, desc in UTILITIES if slug != current)
    return f'<section><h2>More free tools</h2><div class="u-grid">{links}</div></section>'


def _faq_html(faqs):
    return "".join(f"<h3>{q}</h3><p>{a}</p>" for q, a in faqs)


def _schema(breadcrumb, slug, name, desc, faqs):
    return [breadcrumb([("Home", "/"), ("Free Tools", "/free-tools"), (name, f"/tools/{slug}")]),
            {"@context": "https://schema.org", "@type": "WebApplication", "name": name,
             "description": desc, "url": f"https://saaschoice.shop/tools/{slug}",
             "applicationCategory": "UtilitiesApplication", "operatingSystem": "Web",
             "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}},
            {"@context": "https://schema.org", "@type": "FAQPage",
             "mainEntity": [{"@type": "Question", "name": q,
                             "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}]


WORD_COUNTER_FAQS = [
    ("How many words should a blog article be?",
     "For most buying guides and how-to posts, 1,200 to 2,500 words covers a topic properly without padding. Short news or product updates can work at 500 to 800 words. Length alone does not rank a page — answering the reader's question completely does."),
    ("Does this word counter store my text?",
     "No. The counting happens in your browser with JavaScript. Your text is never uploaded, saved or sent to a server, so you can safely paste drafts and client work."),
    ("How is reading time calculated?",
     "Reading time uses an average adult reading speed of 200 words per minute, and speaking time uses 130 words per minute, which is a comfortable pace for presentations and voiceovers."),
    ("What is keyword density and why does it matter?",
     "Keyword density is how often a word appears compared with the total word count. A natural article usually keeps its main keyword around 0.5% to 1.5%. Much higher can read like stuffing, which hurts both readers and rankings."),
]

WORD_COUNTER_BODY = CSS + """<main class="wrap"><nav class="breadcrumb"><a href="/">Home</a> › <a href="/free-tools">Free Tools</a> › <span>Word Counter</span></nav>
<section class="blog-hero"><h1>Free Word Counter — Count Words, Characters &amp; Reading Time</h1>
<p class="sub">Paste your article, essay or product description and get instant counts. Free forever, no signup, and your text never leaves your browser.</p></section>
<section class="prose">
<label class="u-lab" for="wc-text">Your text</label>
<textarea class="u-in" id="wc-text" placeholder="Paste or type your text here… counting starts automatically."></textarea>
<div class="u-row"><button class="btn" type="button" id="wc-copy">Copy Text</button>
<button class="btn light" type="button" id="wc-clear">Clear</button>
<span class="sub" id="wc-msg" aria-live="polite"></span></div>
<div class="u-stats">
<div class="u-stat"><b id="wc-words">0</b><span>Words</span></div>
<div class="u-stat"><b id="wc-chars">0</b><span>Characters</span></div>
<div class="u-stat"><b id="wc-chars-ns">0</b><span>Characters (no spaces)</span></div>
<div class="u-stat"><b id="wc-sent">0</b><span>Sentences</span></div>
<div class="u-stat"><b id="wc-para">0</b><span>Paragraphs</span></div>
<div class="u-stat"><b id="wc-read">0 min</b><span>Reading time</span></div>
<div class="u-stat"><b id="wc-speak">0 min</b><span>Speaking time</span></div>
<div class="u-stat"><b id="wc-avg">0</b><span>Avg. word length</span></div>
</div>
<h2>Top keywords in your text</h2>
<div id="wc-kw"><p class="sub">Start typing and your most-used words will appear here with their density.</p></div>
<h2>How to use this word counter</h2>
<p>Paste the full draft, not just the introduction. Writers use the word count to hit a brief, the character count for meta titles and social posts, and the reading time to check whether a guide feels like a five-minute read or a twenty-minute one. The keyword list shows whether your main topic word appears naturally or whether one word is repeating so often the text will read as stuffed.</p>
<p>Writing a lot of content? Compare the <a href="/blog/best-ai-tools-small-business-2026"><strong>best AI tools for small business to buy</strong></a> and the <a href="/category/ai-tools"><strong>AI tools category</strong></a> — several have free plans you can start on today. When you share the finished article, tag the link with our free <a href="/tools/utm-builder"><strong>UTM link builder</strong></a> so you can see which post brought the readers.</p>
<h2>Frequently asked questions</h2><div class="faq">__FAQS__</div>
</section>__RELATED__</main>
<script>
(function(){
var t=document.getElementById('wc-text');
var stop={the:1,and:1,for:1,with:1,that:1,this:1,you:1,your:1,are:1,from:1,have:1,has:1,will:1,can:1,not:1,but:1,all:1,any:1,our:1,their:1,they:1,its:1,it:1,is:1,in:1,on:1,of:1,to:1,a:1,an:1,or:1,as:1,at:1,by:1,be:1,so:1,if:1,we:1,do:1,how:1,what:1,when:1,more:1,than:1,then:1,into:1,about:1,over:1,also:1,just:1,one:1,two:1,get:1,use:1,using:1,used:1};
function fmt(n){return n.toLocaleString('en-US');}
function mins(w,per){if(!w)return '0 min';var m=w/per;if(m<1)return Math.max(1,Math.round(m*60))+' sec';return (Math.round(m*10)/10)+' min';}
function count(){
var v=t.value;
var words=v.trim()?v.trim().split(/\\s+/):[];
var w=words.length;
document.getElementById('wc-words').textContent=fmt(w);
document.getElementById('wc-chars').textContent=fmt(v.length);
document.getElementById('wc-chars-ns').textContent=fmt(v.replace(/\\s/g,'').length);
var sent=v.split(/[.!?]+/).filter(function(s){return s.trim().length>0;}).length;
document.getElementById('wc-sent').textContent=fmt(sent);
var para=v.split(/\\n\\s*\\n/).filter(function(s){return s.trim().length>0;}).length;
document.getElementById('wc-para').textContent=fmt(para);
document.getElementById('wc-read').textContent=mins(w,200);
document.getElementById('wc-speak').textContent=mins(w,130);
var letters=words.join('').length;
document.getElementById('wc-avg').textContent=w?(Math.round(letters/w*10)/10):'0';
var freq={};
words.forEach(function(x){var k=x.toLowerCase().replace(/[^a-z0-9'-]/g,'');if(k.length>2&&!stop[k])freq[k]=(freq[k]||0)+1;});
var top=Object.keys(freq).sort(function(a,b){return freq[b]-freq[a];}).slice(0,10);
var box=document.getElementById('wc-kw');
if(!top.length){box.innerHTML='<p class="sub">Start typing and your most-used words will appear here with their density.</p>';return;}
var rows=top.map(function(k){return '<tr><td><strong>'+k+'</strong></td><td>'+freq[k]+'</td><td>'+(Math.round(freq[k]/w*1000)/10)+'%</td></tr>';}).join('');
box.innerHTML='<table class="u-table"><thead><tr><th>Keyword</th><th>Times used</th><th>Density</th></tr></thead><tbody>'+rows+'</tbody></table>';
}
t.addEventListener('input',count);count();
document.getElementById('wc-clear').addEventListener('click',function(){t.value='';count();t.focus();});
document.getElementById('wc-copy').addEventListener('click',function(){
var m=document.getElementById('wc-msg');
if(!t.value){m.textContent='Nothing to copy yet.';return;}
if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(t.value).then(function(){m.textContent='Copied ✓';});}
else{t.select();document.execCommand('copy');m.textContent='Copied ✓';}
});
})();
</script>"""

SUBSCRIPTION_FAQS = [
    ("What is the difference between a free plan and a free trial?",
     "A free plan never expires — you keep using the tool within its limits. A free trial gives you the paid product for a set number of days, and some trials ask for a card and bill you when they end. This checker labels every tool so you know which one you are getting."),
    ("Are the prices on this page exact?",
     "They are the starting prices shown by the official sellers when we checked in December 2026. Vendors change prices and plan limits, so always confirm on the seller's own site before you subscribe."),
    ("Which tools can I start using at $0 today?",
     "Filter by Free Plan above and every result can be used at $0 within its limits. Popular starting points are a free CRM for follow-ups, a free project tool for tasks, and a free design tool for social posts."),
    ("Do I need a credit card for a free trial?",
     "Sometimes. Some vendors ask for a card up front and charge you when the trial ends unless you cancel. The free-plan and trial notes on each result tell you the limit that matters; check the seller page for card requirements before signing up."),
]

SUBSCRIPTION_BODY = CSS + """<main class="wrap"><nav class="breadcrumb"><a href="/">Home</a> › <a href="/free-tools">Free Tools</a> › <span>Subscription Availability Checker</span></nav>
<section class="blog-hero"><h1>Subscription Availability Checker — Free Plan, Free Trial or Paid Only?</h1>
<p class="sub">Search any SaaS or AI tool we track and instantly see whether you can start free, test it on a trial, or have to pay from day one — with the starting price.</p></section>
<section class="prose">
<label class="u-lab" for="sub-q">Search a tool</label>
<input class="u-in" id="sub-q" type="search" placeholder="Try Notion, Canva, Semrush, CRM…" autocomplete="off">
<div class="u-row" role="group" aria-label="Filter by availability">
<button class="btn" type="button" data-f="all">All tools</button>
<button class="btn light" type="button" data-f="Free Plan">🆓 Free plan</button>
<button class="btn light" type="button" data-f="Free Trial">⏳ Free trial</button>
<button class="btn light" type="button" data-f="Paid">💳 Paid only</button>
</div>
<p class="sub" id="sub-count" aria-live="polite">Loading tools…</p>
<div id="sub-out"></div>
<h2>How to use this checker</h2>
<p>Type the name of a tool you are considering, or tap a filter to see everything you can start at $0. Each result shows the availability, the starting price, and the free-plan or trial limit that matters — the seat, contact or storage cap you will hit first. Open the tool page for pros, features and alternatives, or go straight to the official seller to start free today.</p>
<p>Not sure which tool fits your budget and team size? Take the <a href="/tool-finder"><strong>30-second Tool Finder quiz</strong></a>, put two finalists through our <a href="/compare"><strong>comparison tool</strong></a>, and estimate the real bill with the free <a href="/tools/saas-cost-calculator"><strong>SaaS cost calculator</strong></a> before you subscribe.</p>
<h2>Frequently asked questions</h2><div class="faq">__FAQS__</div>
</section>__RELATED__</main>
<script>
(function(){
var data=[],filter='all';
var q=document.getElementById('sub-q'),out=document.getElementById('sub-out'),cnt=document.getElementById('sub-count');
function esc(s){return String(s||'').replace(/&/g,'&amp;').replace(/</g,'&lt;');}
function badge(p){if(p.free==='Free Plan')return '🆓 Free Plan';if(p.free==='Free Trial')return '⏳ Free Trial';return '💳 Paid Only';}
function render(){
var term=q.value.trim().toLowerCase();
var rows=data.filter(function(p){
var okF=filter==='all'||(filter==='Paid'?!p.free:p.free===filter);
var okQ=!term||(p.name+' '+p.cat+' '+p.bestfor).toLowerCase().indexOf(term)>-1;
return okF&&okQ;});
cnt.textContent=rows.length+' tool'+(rows.length===1?'':'s')+' found';
if(!rows.length){out.innerHTML='<p class="sub">No tool matches that search yet. Try a shorter name, or browse <a href="/free-tools"><strong>all free tools and trials</strong></a>.</p>';return;}
out.innerHTML=rows.slice(0,60).map(function(p){
var cta=p.free?'<a class="btn" href="'+p.url+'" target="_blank" rel="sponsored nofollow noopener" data-track="try-now" data-product="'+esc(p.name)+'">'+(p.free==='Free Plan'?'Try Now Free →':'Start Free Trial →')+'</a>'
:'<a class="btn" href="'+p.url+'" target="_blank" rel="sponsored nofollow noopener" data-track="buy-now" data-product="'+esc(p.name)+'">Buy Now →</a>';
return '<div class="u-card" style="margin:0 0 14px"><h3>'+esc(p.name)+' <span class="free-badge inline">'+badge(p)+'</span></h3>'
+'<p>'+esc(p.cat)+' • From <strong>'+esc(p.price)+esc(p.note)+'</strong> • Best for: '+esc(p.bestfor)+'</p>'
+(p.freeTerms?'<p class="free-terms">'+esc(p.freeTerms)+'</p>':'')
+'<div class="u-row">'+cta+' <a class="btn light" href="/product/'+p.slug+'">View Details</a></div></div>';
}).join('');
}
document.querySelectorAll('[data-f]').forEach(function(b){b.addEventListener('click',function(){
filter=b.getAttribute('data-f');
document.querySelectorAll('[data-f]').forEach(function(x){x.className='btn light';});
b.className='btn';render();});});
q.addEventListener('input',render);
fetch('/products.json').then(function(r){return r.json();}).then(function(d){data=d;render();})
.catch(function(){cnt.textContent='';out.innerHTML='<p class="sub">The tool list could not load. Browse <a href="/free-tools"><strong>free tools and trials</strong></a> instead.</p>';});
})();
</script>"""

COST_FAQS = [
    ("How do I calculate the real cost of per-user software?",
     "Multiply the per-user price by the number of seats, then add any flat add-ons. A $9 per-user tool for eight people is $72 a month, not $9. This calculator does that maths and also shows the yearly and three-year totals."),
    ("Is annual billing really cheaper?",
     "Usually yes — vendors commonly discount 10% to 20% for paying yearly. The trade-off is flexibility: you are committed for the year, so annual billing suits tools your team already uses daily."),
    ("What other costs should I budget for?",
     "Add-ons, extra storage, automation runs, contact tiers and implementation time. Enter those as other monthly costs above so the total reflects your real bill, not the headline price."),
    ("How many seats do I actually need?",
     "Count everyone who needs to edit or administer, not everyone who only views. Many tools let viewers or guests in free, so buying a seat for every employee often overpays."),
]

COST_BODY = CSS + """<main class="wrap"><nav class="breadcrumb"><a href="/">Home</a> › <a href="/free-tools">Free Tools</a> › <span>SaaS Cost Calculator</span></nav>
<section class="blog-hero"><h1>Free SaaS Cost Calculator — What Will This Tool Really Cost?</h1>
<p class="sub">Per-user pricing hides the real bill. Enter the price, your team size and any extras to see the true monthly, yearly and three-year cost before you subscribe.</p></section>
<section class="prose">
<label class="u-lab" for="cost-price">Price per user, per month (USD)</label>
<input class="u-in" id="cost-price" type="number" min="0" step="0.01" value="10">
<label class="u-lab" for="cost-seats">Team seats</label>
<input class="u-in" id="cost-seats" type="number" min="1" step="1" value="5">
<label class="u-lab" for="cost-other">Other monthly costs — add-ons, storage, extra tiers (USD)</label>
<input class="u-in" id="cost-other" type="number" min="0" step="0.01" value="0">
<label class="u-lab" for="cost-discount">Annual billing discount (%)</label>
<input class="u-in" id="cost-discount" type="number" min="0" max="90" step="1" value="15">
<div class="u-stats">
<div class="u-stat"><b id="cost-monthly">$0</b><span>Monthly billing</span></div>
<div class="u-stat"><b id="cost-annual-month">$0</b><span>Per month, billed yearly</span></div>
<div class="u-stat"><b id="cost-year">$0</b><span>Total per year</span></div>
<div class="u-stat"><b id="cost-3yr">$0</b><span>Total over 3 years</span></div>
<div class="u-stat"><b id="cost-per-user">$0</b><span>Per user, per year</span></div>
<div class="u-stat"><b id="cost-save">$0</b><span>Saved yearly on annual billing</span></div>
</div>
<p class="sub" id="cost-note" aria-live="polite"></p>
<h2>How to use this calculator</h2>
<p>Copy the per-user price from the vendor's pricing page, enter how many people truly need a paid seat, and add the extras vendors charge for separately — automation runs, contact tiers, storage. The yearly total is the number to compare between tools, because a cheaper per-user price with expensive add-ons often costs more than a flat-rate rival.</p>
<p>Before paying, check whether the tool has a free plan or trial with our <a href="/tools/subscription-checker"><strong>subscription availability checker</strong></a>, compare finalists side by side in the <a href="/compare"><strong>comparison tool</strong></a>, and browse <a href="/free-tools"><strong>free tools and trials</strong></a> you can start at $0 today. Pricing an SEO suite? Compare <a href="/blog/semrush-alternatives"><strong>Semrush alternatives by real monthly cost</strong></a> first.</p>
<h2>Frequently asked questions</h2><div class="faq">__FAQS__</div>
</section>__RELATED__</main>
<script>
(function(){
var ids=['cost-price','cost-seats','cost-other','cost-discount'];
function num(id){var v=parseFloat(document.getElementById(id).value);return isNaN(v)||v<0?0:v;}
function money(n){return '$'+n.toLocaleString('en-US',{minimumFractionDigits:2,maximumFractionDigits:2});}
function calc(){
var price=num('cost-price'),seats=Math.max(1,Math.round(num('cost-seats'))),other=num('cost-other'),disc=Math.min(90,num('cost-discount'));
var monthly=price*seats+other;
var annualMonth=monthly*(1-disc/100);
var year=annualMonth*12;
document.getElementById('cost-monthly').textContent=money(monthly);
document.getElementById('cost-annual-month').textContent=money(annualMonth);
document.getElementById('cost-year').textContent=money(year);
document.getElementById('cost-3yr').textContent=money(year*3);
document.getElementById('cost-per-user').textContent=money(seats?year/seats:0);
document.getElementById('cost-save').textContent=money(monthly*12-year);
document.getElementById('cost-note').textContent='For '+seats+' seat'+(seats===1?'':'s')+' at '+money(price)+' per user, budget '+money(year)+' a year on annual billing — or '+money(monthly*12)+' a year paying monthly.';
}
ids.forEach(function(id){document.getElementById(id).addEventListener('input',calc);});
calc();
})();
</script>"""

PASSWORD_FAQS = [
    ("How long should a strong password be?",
     "Use at least 16 characters for important accounts, mixing uppercase, lowercase, numbers and symbols. Length matters more than complexity tricks — every extra character multiplies the guesses an attacker needs."),
    ("Is it safe to generate a password on this page?",
     "Yes. Passwords are generated in your browser using its built-in cryptographic random generator. Nothing is sent to a server, stored, or logged — you can even disconnect from the internet and the tool still works."),
    ("Should I reuse one strong password everywhere?",
     "No. If one site leaks, attackers try that password on every other service. Generate a different password for each account and keep them in a password manager so you only remember one master password."),
    ("What does the strength meter measure?",
     "It estimates entropy in bits — how many guesses an attacker would need on average. Above 80 bits is very strong for an online account; above 100 bits is excellent."),
]

PASSWORD_BODY = CSS + """<main class="wrap"><nav class="breadcrumb"><a href="/">Home</a> › <a href="/free-tools">Free Tools</a> › <span>Password Generator</span></nav>
<section class="blog-hero"><h1>Free Strong Password Generator — Random &amp; Private</h1>
<p class="sub">Generate a strong random password for every account. It is created in your browser and never sent or stored anywhere.</p></section>
<section class="prose">
<label class="u-lab" for="pw-len">Password length: <span id="pw-len-n">16</span> characters</label>
<input class="u-in" id="pw-len" type="range" min="8" max="64" step="1" value="16">
<div class="u-checks">
<label><input type="checkbox" id="pw-upper" checked> Uppercase A–Z</label>
<label><input type="checkbox" id="pw-lower" checked> Lowercase a–z</label>
<label><input type="checkbox" id="pw-digits" checked> Numbers 0–9</label>
<label><input type="checkbox" id="pw-symbols" checked> Symbols !@#$</label>
<label><input type="checkbox" id="pw-ambig"> Avoid look-alikes (O, 0, l, 1)</label>
</div>
<div class="u-out" id="pw-out" aria-live="polite"></div>
<div class="u-meter" aria-hidden="true"><i id="pw-meter"></i></div>
<p class="sub" id="pw-strength"></p>
<div class="u-row"><button class="btn" type="button" id="pw-gen">Generate New Password</button>
<button class="btn light" type="button" id="pw-copy">Copy Password</button>
<span class="sub" id="pw-msg" aria-live="polite"></span></div>
<h2>Five more to choose from</h2>
<div id="pw-list"></div>
<h2>How to use this generator</h2>
<p>Pick a length of 16 or more, keep all character types on, then generate a fresh password for each account — email, banking, your store, your CRM. Paste it straight into a password manager instead of a notes app or a sticky note. One unique password per account means a leak on one site cannot unlock the rest of your business.</p>
<p>Setting up new software accounts? Start with tools that have a free plan — check availability in our <a href="/tools/subscription-checker"><strong>subscription checker</strong></a> and browse <a href="/free-tools"><strong>free tools and trials</strong></a> to start at $0 today.</p>
<h2>Frequently asked questions</h2><div class="faq">__FAQS__</div>
</section>__RELATED__</main>
<script>
(function(){
var len=document.getElementById('pw-len'),out=document.getElementById('pw-out');
function pool(){
var p='';
if(document.getElementById('pw-upper').checked)p+='ABCDEFGHJKLMNPQRSTUVWXYZ';
if(document.getElementById('pw-lower').checked)p+='abcdefghijkmnpqrstuvwxyz';
if(document.getElementById('pw-digits').checked)p+='23456789';
if(document.getElementById('pw-symbols').checked)p+='!@#$%^&*()-_=+[]{}<>?';
if(!document.getElementById('pw-ambig').checked){
if(document.getElementById('pw-upper').checked)p+='IO';
if(document.getElementById('pw-lower').checked)p+='lo';
if(document.getElementById('pw-digits').checked)p+='01';}
return p;
}
function make(n,p){
var a=new Uint32Array(n);crypto.getRandomValues(a);var s='';
for(var i=0;i<n;i++)s+=p[a[i]%p.length];
return s;
}
function gen(){
var n=parseInt(len.value,10);
document.getElementById('pw-len-n').textContent=n;
var p=pool();
if(!p){out.textContent='Tick at least one character type.';return;}
var pw=make(n,p);
out.textContent=pw;
var bits=Math.round(n*Math.log2(p.length));
var label=bits<50?'Weak':bits<80?'Good':bits<100?'Strong':'Excellent';
document.getElementById('pw-strength').textContent='Strength: '+label+' — about '+bits+' bits of entropy.';
document.getElementById('pw-meter').style.width=Math.min(100,bits)+'%';
var list='';
for(var i=0;i<5;i++){var x=make(n,p);list+='<div class="u-out" style="margin:0 0 10px">'+x.replace(/&/g,'&amp;').replace(/</g,'&lt;')+'</div>';}
document.getElementById('pw-list').innerHTML=list;
}
['pw-upper','pw-lower','pw-digits','pw-symbols','pw-ambig'].forEach(function(id){
document.getElementById(id).addEventListener('change',gen);});
len.addEventListener('input',gen);
document.getElementById('pw-gen').addEventListener('click',gen);
document.getElementById('pw-copy').addEventListener('click',function(){
var m=document.getElementById('pw-msg');
if(navigator.clipboard&&navigator.clipboard.writeText){
navigator.clipboard.writeText(out.textContent).then(function(){m.textContent='Copied ✓';});}
else m.textContent='Select the password and copy it manually.';
});
gen();
})();
</script>"""

UTM_FAQS = [
    ("What are UTM parameters?",
     "UTM parameters are short tags added to the end of a link — source, medium and campaign — so analytics tools like Google Analytics can tell you exactly which post, ad or email brought each visitor."),
    ("What should I put in source, medium and campaign?",
     "Source is where the click came from (facebook, google, newsletter), medium is the type of traffic (social, cpc, email), and campaign is the name of the push (winter-sale, launch-week). Keep them lowercase with hyphens instead of spaces."),
    ("Do UTM links hurt SEO or change the page?",
     "No. The page itself is unchanged; the tags only describe the click. Use them on links you share in ads, social posts and emails — not on links inside your own website."),
    ("Can I use the same campaign name everywhere?",
     "Yes, and you should. Using one campaign name across Facebook, email and ads lets you compare channels side by side for the same promotion."),
]

UTM_BODY = CSS + """<main class="wrap"><nav class="breadcrumb"><a href="/">Home</a> › <a href="/free-tools">Free Tools</a> › <span>UTM Link Builder</span></nav>
<section class="blog-hero"><h1>Free UTM Link Builder — Track Every Campaign Click</h1>
<p class="sub">Turn any link into a tracked campaign URL for ads, social posts and newsletters, so your analytics show exactly what worked.</p></section>
<section class="prose">
<label class="u-lab" for="utm-url">Website URL *</label>
<input class="u-in" id="utm-url" type="url" placeholder="https://yourstore.com/sale" value="https://saaschoice.shop/free-tools">
<label class="u-lab" for="utm-source">Campaign source * — where the click comes from</label>
<input class="u-in" id="utm-source" type="text" placeholder="facebook" value="facebook">
<label class="u-lab" for="utm-medium">Campaign medium * — type of traffic</label>
<input class="u-in" id="utm-medium" type="text" placeholder="social" value="social">
<label class="u-lab" for="utm-campaign">Campaign name *</label>
<input class="u-in" id="utm-campaign" type="text" placeholder="winter-sale" value="free-tools-launch">
<label class="u-lab" for="utm-term">Campaign term (optional — paid keywords)</label>
<input class="u-in" id="utm-term" type="text" placeholder="best crm">
<label class="u-lab" for="utm-content">Campaign content (optional — which ad or button)</label>
<input class="u-in" id="utm-content" type="text" placeholder="blue-button">
<div class="u-row" role="group" aria-label="Presets">
<button class="btn light" type="button" data-preset="facebook,social">Facebook post</button>
<button class="btn light" type="button" data-preset="google,cpc">Google ad</button>
<button class="btn light" type="button" data-preset="newsletter,email">Email newsletter</button>
<button class="btn light" type="button" data-preset="youtube,video">YouTube video</button>
</div>
<h2>Your tracked link</h2>
<div class="u-out" id="utm-out" aria-live="polite"></div>
<div class="u-row"><button class="btn" type="button" id="utm-copy">Copy Link</button>
<span class="sub" id="utm-msg" aria-live="polite"></span></div>
<h2>How to use this UTM builder</h2>
<p>Paste the page you want to promote, name the source and medium, and give the campaign one consistent name you will reuse everywhere. Copy the tracked link into your ad, post or email. In Google Analytics, look under traffic acquisition to see which source and campaign brought visitors — and which ones brought buyers.</p>
<p>Promoting a product or article? Check your draft length with the free <a href="/tools/word-counter"><strong>word counter</strong></a>, and find tools with free plans to promote in our <a href="/free-tools"><strong>free tools and trials</strong></a> list — start free, then track every click back to the post that earned it.</p>
<h2>Frequently asked questions</h2><div class="faq">__FAQS__</div>
</section>__RELATED__</main>
<script>
(function(){
var fields=['utm-url','utm-source','utm-medium','utm-campaign','utm-term','utm-content'];
function val(id){return document.getElementById(id).value.trim();}
function clean(s){return s.toLowerCase().replace(/\\s+/g,'-');}
function build(){
var base=val('utm-url');
var out=document.getElementById('utm-out');
if(!base){out.textContent='Enter your website URL to build the link.';return '';}
if(!/^https?:\\/\\//i.test(base))base='https://'+base;
var params=[];
[['utm_source',clean(val('utm-source'))],['utm_medium',clean(val('utm-medium'))],
['utm_campaign',clean(val('utm-campaign'))],['utm_term',clean(val('utm-term'))],
['utm_content',clean(val('utm-content'))]].forEach(function(kv){
if(kv[1])params.push(kv[0]+'='+encodeURIComponent(kv[1]));});
var link=base+(params.length?(base.indexOf('?')>-1?'&':'?')+params.join('&'):'');
out.textContent=link;
return link;
}
fields.forEach(function(id){document.getElementById(id).addEventListener('input',build);});
document.querySelectorAll('[data-preset]').forEach(function(b){b.addEventListener('click',function(){
var p=b.getAttribute('data-preset').split(',');
document.getElementById('utm-source').value=p[0];
document.getElementById('utm-medium').value=p[1];
build();});});
document.getElementById('utm-copy').addEventListener('click',function(){
var link=build(),m=document.getElementById('utm-msg');
if(!link){m.textContent='Build a link first.';return;}
if(navigator.clipboard&&navigator.clipboard.writeText){
navigator.clipboard.writeText(link).then(function(){m.textContent='Copied ✓';});}
else m.textContent='Select the link and copy it manually.';
});
build();
})();
</script>"""

PAGES = [
    ("word-counter", "Free Word Counter — Words & Reading Time",
     "Free online word counter: words, characters, sentences, paragraphs, reading time and keyword density. No signup, text never leaves your browser.",
     WORD_COUNTER_BODY, WORD_COUNTER_FAQS),
    ("subscription-checker", "Subscription Checker — Free Plan or Paid?",
     "Check if a SaaS tool has a free plan, free trial or is paid only, with starting prices and free limits. Search our tool listings and start free today.",
     SUBSCRIPTION_BODY, SUBSCRIPTION_FAQS),
    ("saas-cost-calculator", "SaaS Cost Calculator — Monthly & Yearly Cost",
     "Free SaaS cost calculator: enter per-user price, seats and add-ons to see the real monthly, yearly and 3-year cost before you subscribe.",
     COST_BODY, COST_FAQS),
    ("password-generator", "Strong Password Generator — Free & Private",
     "Generate strong random passwords in your browser with length and character options. Free, private, nothing stored or sent anywhere.",
     PASSWORD_BODY, PASSWORD_FAQS),
    ("utm-builder", "UTM Link Builder — Free Campaign URL Generator",
     "Free UTM builder: create tracked campaign links for ads, social posts and newsletters with source, medium and campaign tags in seconds.",
     UTM_BODY, UTM_FAQS),
]


def build_utilities(out_dir, page, breadcrumb):
    """Write tools/<slug>.html for every utility. Returns list of slugs."""
    os.makedirs(os.path.join(out_dir, "tools"), exist_ok=True)
    names = {slug: name for slug, _ico, name, _desc in UTILITIES}
    for slug, title, desc, body, faqs in PAGES:
        html_body = body.replace("__FAQS__", _faq_html(faqs)).replace("__RELATED__", _related(slug))
        schema = _schema(breadcrumb, slug, names[slug], desc, faqs)
        with open(os.path.join(out_dir, "tools", slug + ".html"), "w") as f:
            f.write(page(title, desc, html_body, f"tools/{slug}.html", schema=schema))
    return [slug for slug, _t, _d, _b, _f in PAGES]
