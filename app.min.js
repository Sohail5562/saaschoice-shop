/* SaaSChoice.shop interactive layer — lightweight, no libraries. */
(function(){
"use strict";
var RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
var $=function(s,c){return (c||document).querySelector(s)},$$=function(s,c){return Array.prototype.slice.call((c||document).querySelectorAll(s))};
function store(k,v){try{if(v===undefined)return JSON.parse(localStorage.getItem(k)||'null');localStorage.setItem(k,JSON.stringify(v))}catch(e){return null}}
function toast(m){var t=$('#toast');if(!t)return;t.textContent=m;t.classList.add('show');clearTimeout(t._h);t._h=setTimeout(function(){t.classList.remove('show')},2600)}
window.dataLayer=window.dataLayer||[];
document.addEventListener('click',function(e){var a=e.target.closest('[data-track]');if(!a)return;var name=a.dataset.track==='buy-now'?'outbound_buy_click':a.dataset.track==='try-now'?'try_now_click':'outbound_click';var params={product:a.dataset.product||'',category:a.dataset.category||'',price:a.dataset.price||'',destination:a.href,link_url:a.href,page:location.pathname,page_path:location.pathname,transport_type:'beacon'};window.dataLayer.push(Object.assign({event:name},params));if(window.gtag)gtag('event',name,params);if(a.rel&&a.rel.indexOf('sponsored')>-1&&a.dataset.track!=='whatsapp-click'){var ap=Object.assign({},params,{affiliate_link_type:a.dataset.track||''});window.dataLayer.push(Object.assign({event:'affiliate_click'},ap));if(window.gtag)gtag('event','affiliate_click',ap)}});

/* header shadow + back to top + reading progress */
var hdr=$('header'),top=$('#to-top'),bar=$('#read-bar'),isPost=!!$('.post-body');
function onScroll(){var y=scrollY;if(hdr)hdr.classList.toggle('scrolled',y>8);if(top)top.classList.toggle('show',y>600);
 if(bar&&isPost){var h=document.documentElement.scrollHeight-innerHeight;bar.style.width=(h>0?Math.min(100,y/h*100):0)+'%';bar.parentNode.style.display='block'}}
addEventListener('scroll',onScroll,{passive:true});onScroll();
if(top)top.addEventListener('click',function(){scrollTo({top:0,behavior:RM?'auto':'smooth'})});

/* scroll reveal + animated counters */
if(!RM&&'IntersectionObserver' in window){document.documentElement.classList.add('js');
 var io=new IntersectionObserver(function(es){es.forEach(function(en){if(en.isIntersecting){en.target.classList.add('in');io.unobserve(en.target)}})},{threshold:.02,rootMargin:'0px 0px 40px'});
 $$('section.wrap,.card,.post-card,.cat-card,.trust-grid>div').forEach(function(el,i){el.classList.add('reveal');el.style.transitionDelay=((i%6)*90)+'ms';io.observe(el)});setTimeout(function(){$$('.reveal').forEach(function(el){var r=el.getBoundingClientRect();if(r.top<innerHeight)el.classList.add('in')})},1600);
 var cio=new IntersectionObserver(function(es){es.forEach(function(en){if(!en.isIntersecting)return;cio.unobserve(en.target);
  var el=en.target,end=parseFloat(el.dataset.count),suf=el.dataset.suffix||'',t0=null;
  function step(t){if(!t0)t0=t;var p=Math.min(1,(t-t0)/1700);el.textContent=Math.round(end*(1-Math.pow(1-p,3)))+suf;if(p<1)requestAnimationFrame(step)}
  requestAnimationFrame(step)})},{threshold:.5});
 $$('[data-count]').forEach(function(el){el.textContent='0'+(el.dataset.suffix||'');cio.observe(el)});
}

/* product data (lazy, cached) */
var P=null,Pp=null;
function products(){if(P)return Promise.resolve(P);if(!Pp)Pp=fetch('/products.json').then(function(r){return r.json()}).then(function(d){P=d;return d}).catch(function(){return[]});return Pp}
function esc(s){return String(s||'').replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
function stars(r){var f=Math.round(r),s='';for(var i=0;i<5;i++)s+=i<f?'★':'☆';return s}

/* favorites + compare tray */
function favs(){return store('sc_favs')||[]}
function paintFavs(){var f=favs();$$('[data-f]').forEach(function(b){var on=f.indexOf(b.dataset.f)>-1;b.classList.toggle('on',on);b.setAttribute('aria-pressed',on);b.textContent=on?(b.textContent.indexOf('Save')>-1?'♥ Saved':'♥'):(b.textContent.indexOf('Saved')>-1||b.textContent.indexOf('Save')>-1?'♡ Save':'♡')});
 var c=$('#fav-count');if(c){c.textContent=f.length;c.style.display=f.length?'inline-flex':'none'}}
function cmpList(){return store('sc_cmp')||[]}
function paintCmp(){var c=cmpList();$$('[data-c]').forEach(function(b){var on=c.indexOf(b.dataset.c)>-1;b.classList.toggle('on',on);b.setAttribute('aria-pressed',on);b.textContent=on?(b.textContent.indexOf('Compar')>-1?'✓ Comparing':'✓'):(b.textContent.indexOf('Compar')>-1?'⇄ Compare':'⇄')});
 var tray=$('#cmp-tray');if(tray){tray.classList.toggle('show',c.length>0);$('#cmp-tray-n').textContent=c.length+' selected'}}
document.addEventListener('click',function(e){
 var f=e.target.closest('[data-f]');if(f){var list=favs(),i=list.indexOf(f.dataset.f);
  if(i>-1){list.splice(i,1);toast('Removed from your saved list')}else{list.push(f.dataset.f);toast('Saved — find it under Saved ♥')}
  store('sc_favs',list);paintFavs();renderSaved();return}
 var c=e.target.closest('[data-c]');if(c){var l=cmpList(),j=l.indexOf(c.dataset.c);
  if(j>-1)l.splice(j,1);else if(l.length>=3){toast('Compare up to 3 tools — remove one first');return}else l.push(c.dataset.c);
  store('sc_cmp',l);paintCmp();return}
 var sh=e.target.closest('[data-share]');if(sh){var url=location.href,title=document.title;
  if(navigator.share)navigator.share({title:title,url:url}).catch(function(){});
  else if(navigator.clipboard)navigator.clipboard.writeText(url).then(function(){toast('Link copied — share it anywhere')});
  return}
});
paintFavs();paintCmp();

/* recently viewed */
var pp=document.body.dataset.product;
if(pp){var rec=(store('sc_recent')||[]).filter(function(s){return s!==pp});rec.unshift(pp);store('sc_recent',rec.slice(0,8))}
function miniCard(p){return '<article class="card mini"><h3><a href="/product/'+p.slug+'">'+esc(p.name)+'</a></h3><p class="cat">'+esc(p.cat)+'</p><div class="rating"><span class="stars">'+stars(p.rating)+'</span><strong>'+p.rating+'/5</strong></div><p class="desc">'+esc(p.bestfor)+'</p><div class="price"><strong>From '+esc(p.price)+'</strong><span>'+esc(p.note)+'</span></div>'+(p.free?'<p class="free-terms"><strong>'+esc(p.free)+'</strong></p>':'')+'<a class="btn buy'+(p.free?' try':'')+'" href="'+esc(p.url)+'" target="_blank" rel="sponsored nofollow noopener" data-track="'+(p.free?'try-now':'buy-now')+'" data-product="'+esc(p.name)+'" data-category="'+esc(p.cat)+'">'+(p.free==='Free Plan'?'Try Now Free →':p.free?'Start Free Trial →':'Buy Now →')+'</a><a class="btn buy" style="background:#25d366" href="https://wa.me/923266419642?text='+encodeURIComponent('Hi, I want to buy '+p.name+' from SaaSChoice.shop')+'" target="_blank" rel="noopener" data-track="whatsapp-click" data-product="'+esc(p.name)+'">Chat on WhatsApp →</a><a class="btn ghost" href="/product/'+p.slug+'">View Details</a></article>'}
function fillGrid(id,slugs,emptyMsg){var el=$(id);if(!el)return;products().then(function(all){
 var by={};all.forEach(function(p){by[p.slug]=p});
 var items=slugs.map(function(s){return by[s]}).filter(Boolean);
 el.innerHTML=items.length?items.map(miniCard).join(''):'<p class="sub">'+emptyMsg+'</p>';
 var sec=el.closest('section');if(sec)sec.style.display=items.length||emptyMsg?'':'none'})}
fillGrid('#recent-grid',(store('sc_recent')||[]).slice(0,3),'');
function renderSaved(){fillGrid('#saved-grid',favs(),'Nothing saved yet. Tap ♡ Save on any product and it will wait for you here — no account needed.')}
renderSaved();

/* homepage filter + search suggestions */
var curCat='All',curQ='';
function applyFilters(){var g=$('#products-grid');if(g&&(curCat!=='All'||curQ))g.classList.add('show-all');var n=0;$$('#products .card').forEach(function(el){
 var ok=(curCat==='All'||el.dataset.cat===curCat)&&(!curQ||el.textContent.toLowerCase().indexOf(curQ)>-1);
 if(ok){el.style.display='';requestAnimationFrame(function(){el.classList.remove('hide')});n++}
 else{el.classList.add('hide');el.style.display='none'}});
 var nr=$('#no-results');if(nr)nr.style.display=n?'none':'block';
 var rc=$('#result-count');if(rc)rc.textContent=n+' tool'+(n===1?'':'s')+' shown'}
window.filterCat=function(c){curCat=c;store('sc_cat',c);$$('.chip').forEach(function(b){b.classList.toggle('on',b.dataset.c===c);b.setAttribute('aria-pressed',b.dataset.c===c)});applyFilters();
 var s=$('#products');if(s)s.scrollIntoView({behavior:RM?'auto':'smooth'})};
window.doSearch=function(){var i=$('#search');curQ=i?i.value.trim().toLowerCase():'';store('sc_q',curQ);hideSug();applyFilters();
 var s=$('#products');if(s)s.scrollIntoView({behavior:RM?'auto':'smooth'})};
window.quickSearch=function(q){var i=$('#search');if(i)i.value=q;doSearch()};
var search=$('#search'),sug=$('#suggest');
function hideSug(){if(sug)sug.classList.remove('show')}
if(search){var savedQ=store('sc_q'),savedCat=store('sc_cat');if(savedCat&&savedCat!=='All'){curCat=savedCat;$$('.chip').forEach(function(b){b.classList.toggle('on',b.dataset.c===savedCat);b.setAttribute('aria-pressed',b.dataset.c===savedCat)})}if(savedQ){search.value=savedQ;curQ=savedQ}
 search.addEventListener('input',function(){curQ=search.value.trim().toLowerCase();store('sc_q',curQ);applyFilters();
  if(!sug||curQ.length<2){hideSug();return}
  products().then(function(all){var hits=all.filter(function(p){return(p.name+' '+p.cat+' '+p.bestfor).toLowerCase().indexOf(curQ)>-1}).slice(0,6);
   sug.innerHTML=hits.length?hits.map(function(p){return '<a href="/product/'+p.slug+'"><img src="'+esc(p.img)+'" alt="'+esc(p.name)+' logo" width="34" height="34" loading="lazy"><span><strong>'+esc(p.name)+'</strong><small>'+esc(p.cat)+' • from '+esc(p.price)+esc(p.note)+(p.free?' • '+esc(p.free):'')+'</small></span></a>'}).join(''):'<p class="sug-none">No match — press Search to filter the full list.</p>';
   sug.classList.add('show')})});
 document.addEventListener('click',function(e){if(!e.target.closest('.search-wrap'))hideSug()});
 search.addEventListener('keydown',function(e){if(e.key==='Enter')doSearch();if(e.key==='Escape')hideSug()});
 applyFilters()}

/* FAQ accordion (progressive enhancement) */
$$('.faq').forEach(function(box){var kids=Array.prototype.slice.call(box.children);
 for(var i=0;i<kids.length-1;i++){if(kids[i].tagName==='H3'&&kids[i+1].tagName==='P'){
  var d=document.createElement('details');d.className='faq-item';
  var s=document.createElement('summary');s.textContent=kids[i].textContent;
  d.appendChild(s);d.appendChild(kids[i+1]);box.replaceChild(d,kids[i]);kids[i].remove();i++}}});

/* compare page */
var cmpForm=$('#compare-form');
if(cmpForm){products().then(function(all){
 var by={};all.forEach(function(p){by[p.slug]=p});
 var sels=$$('.cmp-sel');
 sels.forEach(function(sel){sel.innerHTML='<option value="">Choose a tool…</option>'+all.map(function(p){return '<option value="'+p.slug+'">'+esc(p.name)+' ('+esc(p.cat)+')</option>'}).join('')});
 var q=new URLSearchParams(location.search),init=[q.get('a'),q.get('b'),q.get('c')].filter(Boolean);
 if(!init.length)init=cmpList();
 if(init.length<2)init=['notion','clickup'];
 sels.forEach(function(sel,i){sel.value=init[i]||''});
 function row(label,fn){return '<tr><th>'+label+'</th>'+chosen.map(function(p){return '<td>'+fn(p)+'</td>'}).join('')+'</tr>'}
 var chosen=[];
 function render(){chosen=sels.map(function(s){return by[s.value]}).filter(Boolean);
  var out=$('#compare-out');if(chosen.length<2){out.innerHTML='<p class="sub">Pick at least two tools to see them side by side.</p>';return}
  var u=new URL(location.href);['a','b','c'].forEach(function(k,i){chosen[i]?u.searchParams.set(k,chosen[i].slug):u.searchParams.delete(k)});
  history.replaceState(null,'',u);
  out.innerHTML='<div class="cmp-scroll"><table class="cmp-table"><thead><tr><th></th>'+chosen.map(function(p){
    return '<th><img src="'+esc(p.img)+'" alt="'+esc(p.name)+' logo" width="54" height="54" loading="lazy"><br><a href="/product/'+p.slug+'">'+esc(p.name)+'</a></th>'}).join('')+'</tr></thead><tbody>'
   +row('Category',function(p){return esc(p.cat)})
   +row('Starting price',function(p){return '<strong>'+esc(p.price)+'</strong>'+esc(p.note)})
   +row("Editor's rating",function(p){return '<span class="stars">'+stars(p.rating)+'</span> '+p.rating+'/5'})
   +row('Best for',function(p){return esc(p.bestfor)})
   +row('Free option',function(p){return p.free?'<strong>'+esc(p.free)+'</strong><br>'+esc(p.freeTerms):'No free plan or trial'})
   +row('Key features',function(p){return '<ul>'+p.features.map(function(f){return '<li>'+esc(f)+'</li>'}).join('')+'</ul>'})
   +row('Pros',function(p){return '<ul>'+p.pros.map(function(f){return '<li>'+esc(f)+'</li>'}).join('')+'</ul>'})
   +row('',function(p){return '<a class="btn buy'+(p.free?' try':'')+'" href="'+esc(p.url)+'" target="_blank" rel="sponsored nofollow noopener" data-track="'+(p.free?'try-now':'buy-now')+'" data-product="'+esc(p.name)+'" data-category="'+esc(p.cat)+'">'+(p.free==='Free Plan'?'Try Now Free →':p.free?'Start Free Trial →':'Buy Now →')+'</a>'})
   +'</tbody></table></div><p class="sub">Prices are starting prices from the official sellers and can change. Ratings are our editors\' judgment, not user reviews.</p>'}
 sels.forEach(function(sel){sel.addEventListener('change',render)});render()})}

/* tool finder quiz */
var quiz=$('#quiz-form');
if(quiz){quiz.addEventListener('submit',function(e){e.preventDefault();
 var cat=$('#q-cat').value,budget=parseFloat($('#q-budget').value),team=parseInt($('#q-team').value,10),freeOnly=$('#q-free').checked;
 products().then(function(all){
  var scored=all.map(function(p){
   var perUser=/user|seat/.test(p.note),est=p.free==='Free Plan'?0:p.amount*(perUser?team:1);
   var score=p.rating*10+(p.cat===cat?50:0)+(p.free?12:0)+(est<=budget?25:-Math.min(40,(est-budget)/4));
   return{p:p,est:est,score:score}}).filter(function(x){return(!cat||x.p.cat===cat)&&(!freeOnly||x.p.free)});
  scored.sort(function(a,b){return b.score-a.score});
  var top=scored.slice(0,3),out=$('#quiz-out');
  out.innerHTML=top.length?'<h2>Your shortlist</h2><p class="sub">For a team of '+team+' with about $'+budget+'/month'+(cat?' in '+esc(cat):'')+'. Estimates use starting prices; free plans count as $0 to start.</p><div class="grid">'
   +top.map(function(x){return miniCard(x.p).replace('</article>','<p class="free-terms">Estimated start: <strong>'+(x.est===0?'$0 on the free plan':'about $'+Math.round(x.est)+'/month')+'</strong></p></article>')}).join('')
   +'</div><p style="text-align:center;margin-top:20px"><a class="btn big" href="/compare?a='+(top[0]?top[0].p.slug:'')+'&b='+(top[1]?top[1].p.slug:'')+'">Compare these side by side →</a></p>'
   :'<p class="sub">No tool fits that combination yet — try a higher budget or untick free-only.</p>';
  out.scrollIntoView({behavior:RM?'auto':'smooth'})})})}

/* contact form */
var cf=$('#contact-form');
if(cf)cf.addEventListener('submit',async function(e){e.preventDefault();var btn=cf.querySelector('button[type=submit]');
 btn.disabled=true;btn.textContent='Sending…';$('#form-err').style.display='none';
 try{var r=await fetch(cf.action,{method:'POST',headers:{'Content-Type':'application/json','Accept':'application/json'},body:JSON.stringify(Object.fromEntries(new FormData(cf)))});
  if(!r.ok)throw new Error('send failed');$('#form-ok').style.display='block';cf.reset()}
 catch(err){$('#form-err').style.display='block'}
 finally{btn.disabled=false;btn.textContent='Send Message →'}});
})();
