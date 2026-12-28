#!/usr/bin/env python3
"""Rebuilds the service, town and info pages in "Ranchline website/". Run: python3 tools/build.py
Edit the words in services.py and towns.py, not in the finished pages."""
import json,re,html,datetime,pathlib
from services import S,YARD,LAWN,FENCE,CREW
from towns import T
OUT=pathlib.Path(__file__).resolve().parent.parent/'Ranchline website'; B='https://ranchlinelandscaping.com/'; TODAY=datetime.date.today().isoformat()
FB='https://www.facebook.com/profile.php?id=61597092430156'; REV='https://g.page/r/CXjRL-mepYMeEBM/review'
sn={s['slug']:s for s in S}; e=html.escape
PHONE='<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/></svg>'
MSG='<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linejoin="round"><path d="M4 4h16v12H9l-5 4z"/></svg>'
NAV=[('services.html','Services'),('projects.html','Our work'),('service-area.html','Where we work'),('about.html','About'),('faq.html','Questions'),('contact.html','Get a quote')]
links=lambda cur='':''.join(f'<a href="{h}"{" aria-current=page" if h==cur else ""}>{t}</a>' for h,t in NAV)
def header(cur=''): return f'''<a class="skip" href="#main">Skip to content</a>
<header class="top"><div class="wrap">
<a class="brand" href="./"><img src="img/ranchline-monogram.svg" alt="" width="46" height="46"><span>RANCHLINE<small>LANDSCAPING</small></span></a>
<nav class="nav" aria-label="Main">{links(cur)}</nav>
<div class="top-act"><a class="btn btn-sun call" href="tel:+19547039683">{PHONE}<span class="long">(954) 703-9683</span><span class="short-label">Call</span></a>
<details class="menu"><summary>Menu</summary><nav aria-label="Menu">{links(cur)}</nav></details></div>
</div></header>'''
FOOT=f'''<footer>
  <div class="wrap">
    <div><img src="img/ranchline-wordmark.svg" alt="Ranchline Landscaping" width="320" height="85" loading="lazy"><p style="margin-top:1rem">Landscaping, planting, rock and mulch beds, sod and lawn care. Based in Southwest Ranches, FL.</p>
    <ul style="margin-top:1rem"><li>Evan, Owner: <a href="tel:+19547039683">(954) 703-9683</a></li><li>Noel, Operations Manager: <a style="white-space:nowrap" href="tel:+17863782416">(786) 378-2416</a></li><li><a href="sms:+19547039683">Text us a photo</a></li><li><a href="{FB}" target="_blank" rel="noopener">Facebook</a></li></ul></div>
    <ul aria-label="Services">{''.join(f'<li><a href="{s["slug"]}.html">{s["name"]}</a></li>' for s in S)}</ul>
    <ul aria-label="Towns">{''.join(f'<li><a href="landscaping-{t["slug"]}.html">{t["name"]}</a></li>' for t in T)}<li><a href="faq.html">Common questions</a></li><li><a href="{REV}" target="_blank" rel="noopener">Leave a Google review</a></li></ul>
    <div class="fine"><span>© {TODAY[:4]} Ranchline Landscaping</span><a href="./">Home</a><a href="privacy.html">Privacy</a><a href="terms.html">Terms</a></div>
  </div>
</footer>
<nav class="dock" aria-label="Contact"><a href="tel:+19547039683">{PHONE}Call now</a><a href="sms:+19547039683">{MSG}Text us</a></nav>'''
BIZ={"@type":"HomeAndConstructionBusiness","@id":B+"#business","name":"Ranchline Landscaping","url":B,"telephone":"+1-954-703-9683","logo":B+"img/og.png","image":[B+"img/photos/front-yard-1000.webp",B+"img/og.png"],
 "description":"Landscaping company based in Southwest Ranches, Florida. Landscape redesign and installation, rock and mulch beds, sod, planting, lawn maintenance, cleanups and lot clearing.",
 "address":{"@type":"PostalAddress","addressLocality":"Southwest Ranches","addressRegion":"FL","addressCountry":"US"},"sameAs":[FB],"founder":{"@type":"Person","name":"Evan"},
 "areaServed":[{"@type":"City","name":t['name'],"containedInPlace":{"@type":"State","name":"Florida"}} for t in T],
 "hasOfferCatalog":{"@type":"OfferCatalog","name":"Landscaping services","itemListElement":[{"@type":"Offer","itemOffered":{"@type":"Service","name":s['name'],"url":B+s['slug']+'.html'}} for s in S]+[{"@type":"Offer","itemOffered":{"@type":"Service","name":n}} for n in ['Palm and small tree trimming','Junk removal','Landscape bed borders']]}}
ld=lambda g:'<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org","@graph":g},ensure_ascii=False)+'</script>'
def crumbs(path): return {"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":B+u} for i,(n,u) in enumerate(path)]}
def pic(p,cls='',eager=False):
    k,alt,cap=p; w={'front-yard':1000,'crew':720}.get(k,900); h=round(w*4/3)
    return f'<img class="{cls}" src="img/photos/{k}-{w}.webp" srcset="img/photos/{k}-480.webp 480w, img/photos/{k}-{w}.webp {w}w" sizes="(min-width:900px) 40vw, 92vw" alt="{e(alt)}" width="{w}" height="{h}" {"fetchpriority=high" if eager else "loading=lazy decoding=async"}>'
HEARD=['Google search','Google Maps','ChatGPT or another AI','Facebook','Nextdoor','A neighbor or friend','Saw your truck or crew','Other']
def form(page,pick=''):
    opts=[s['name'] for s in S]+['Palm or tree trimming','Junk removal','Something else']
    return f'''<section class="quote light" id="quote" aria-labelledby="qt"><div class="wrap">
<div class="side"><p class="rail"><i></i>Get a quote</p><h2 id="qt">Tell us about your yard.</h2><p>We'll call or text you back. If we need to see it first, we set a time. You get a price before any work starts.</p><p class="who">Faster? Call or text Evan:</p><a class="bigphone" href="tel:+19547039683">(954) 703-9683</a><p>Photos help. <a href="sms:+19547039683">Text us two or three</a>.</p></div>
<form action="https://formsubmit.co/0a0671d79d38ba35fe89a1b998d96f02" method="POST">
<input type="hidden" name="_subject" value="New quote request: Ranchline Landscaping website"><input type="hidden" name="_template" value="table"><input type="hidden" name="_captcha" value="false"><input type="hidden" name="_next" value="{B}thanks.html"><input type="hidden" name="page" value="{e(page)}"><input type="text" name="_honey" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">
<div class="row"><div><label for="name">Your name</label><input id="name" name="name" autocomplete="name" required></div><div><label for="phone">Phone</label><input id="phone" name="phone" type="tel" autocomplete="tel" inputmode="tel" required></div></div>
<div class="row"><div><label for="addr">Street address or town</label><input id="addr" name="address" autocomplete="street-address"></div><div><label for="need">What do you need?</label><select id="need" name="services">{''.join(f'<option{" selected" if o==pick else ""}>{o}</option>' for o in opts)}</select></div></div>
<div><label for="msg">Tell us more</label><textarea id="msg" name="message" placeholder="What's there now, what you'd like, when you want it done"></textarea></div>
<div><label for="heard">How did you find us? (optional)</label><select id="heard" name="found_us_by"><option value="">Pick one</option>{''.join(f'<option>{h}</option>' for h in HEARD)}</select></div>
<div class="agree"><input type="checkbox" id="agree" name="agreed_to_terms" value="Yes" required><label for="agree">I have read and agree to the <a href="terms.html" target="_blank" rel="noopener">Terms and Conditions</a> and <a href="privacy.html" target="_blank" rel="noopener">Privacy Policy</a>.</label></div>
<div><button class="btn btn-sun" type="submit">Send my quote request</button></div><p class="form-note">We only use your info to get back to you about your yard.</p></form></div></section>'''
def page(slug,title,desc,main,graph,cur='',ogimg='img/og.png'):
    u=B+slug+'.html'; assert len(title)<=60,(slug,len(title)); assert 110<=len(desc)<=158,(slug,len(desc))
    (OUT/(slug+'.html')).write_text(f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{u}">
<meta name="theme-color" content="#0E0D0B">
<meta property="og:type" content="website"><meta property="og:site_name" content="Ranchline Landscaping"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{u}"><meta property="og:image" content="{B}{ogimg}"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="img/favicon.svg" type="image/svg+xml"><link rel="icon" href="img/favicon-32.png" sizes="32x32" type="image/png"><link rel="apple-touch-icon" href="img/apple-touch-icon.png">
<link rel="preload" href="fonts/cinzel-latin-900-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="style.css">
{ld([BIZ]+graph)}
</head>
<body>
{header(cur or slug+'.html')}
<main id="main">
{main}
</main>
{FOOT}
</body></html>
''')
def bc(path): return '<nav class="crumbs" aria-label="Breadcrumb"><div class="wrap">'+' <span aria-hidden="true">/</span> '.join(f'<a href="{u or "./"}">{n}</a>' if i<len(path)-1 else f'<span aria-current="page">{n}</span>' for i,(n,u) in enumerate(path))+'</div></nav>'
def hero(path,rail,h1,lede,photo,cta='Get a quote'): return bc(path)+f'''<section class="phero"><div class="wrap"><div><p class="rail"><i></i>{rail}</p><h1>{h1}</h1><p class="lede">{lede}</p><div class="actions"><a class="btn btn-sun" href="tel:+19547039683">{PHONE}Call (954) 703-9683</a><a class="btn btn-line" href="#quote">{cta}</a></div></div><figure>{pic(photo,eager=True)}<figcaption>{photo[2]}</figcaption></figure></div></section>'''
def blocks(body): return '<section class="copy light"><div class="wrap">'+''.join(f'<div class="blk"><h2>{h}</h2><div>{b}</div></div>' for h,b in body)+'</div></section>'
def faqs(q,h='Common questions'): return f'<section class="qa"><div class="wrap"><h2>{h}</h2><div>'+''.join(f'<details><summary><h3>{a}</h3></summary><p>{b}</p></details>' for a,b in q)+'</div></div></section>'
def cards(ss): return '<ul class="slist">'+''.join(f'<li><a href="{sn[x]["slug"]}.html"><h3>{sn[x]["name"]}</h3><p>{sn[x]["short"]}</p></a></li>' for x in ss)+'</ul>'
made=[]
for s in S:
    p=[('Home',''),('Services','services.html'),(s['name'],s['slug']+'.html')]
    towns='<p class="towns">We do this work in '+', '.join(f'<a href="landscaping-{t["slug"]}.html">{t["name"]}</a>' for t in T[:-1])+f' and <a href="landscaping-{T[-1]["slug"]}.html">{T[-1]["name"]}</a>.</p>'
    m=hero(p,s['name'],s['h1'],s['lede'],s['photo'])+blocks(s['body'])+faqs(s['faq'])+f'<section class="also"><div class="wrap"><h2>Often done with this</h2>{cards(s["rel"])}{towns}</div></section>'+form(s['name'],s['name'])
    page(s['slug'],s['title'],s['desc'],m,[{"@type":"Service","name":s['name'],"serviceType":s['name'],"description":s['desc'],"url":B+s['slug']+'.html',"provider":{"@id":B+"#business"},"areaServed":BIZ['areaServed']},crumbs(p)],'services.html',f'img/photos/{s["photo"][0]}-og.jpg')
    made.append(s['slug'])
for t in T:
    p=[('Home',''),('Where we work','service-area.html'),(t['name'],f'landscaping-{t["slug"]}.html')]
    m=hero(p,t['name']+', FL',t['h1'],t['lede'],t['photo'])+blocks(t['body']+[("Check the rules yourself",f'<p>Rules change. The current ones are here: <a href="{t["link"][1]}" target="_blank" rel="noopener">{t["link"][0]}</a>. This page is a heads-up, not legal advice.</p>')])+f'<section class="also"><div class="wrap"><h2>Good places to start in {t["name"]}</h2>{cards(t["top"])}<p class="towns"><a href="services.html">See everything we do</a></p></div></section>'+faqs(t['faq'],t['name']+' questions')+form('Town page: '+t['name'])
    page('landscaping-'+t['slug'],t['title'],t['desc'],m,[{"@type":"WebPage","name":t['title'],"url":B+f'landscaping-{t["slug"]}.html',"about":{"@id":B+"#business"}},crumbs(p)],'service-area.html',f'img/photos/{t["photo"][0]}-og.jpg')
    made.append('landscaping-'+t['slug'])
def simple(slug,title,desc,name,main,typ='WebPage'):
    p=[('Home',''),(name,slug+'.html')]; page(slug,title,desc,main(p),[{"@type":typ,"name":title,"url":B+slug+'.html',"about":{"@id":B+"#business"}},crumbs(p)],ogimg='img/photos/front-yard-og.jpg'); made.append(slug)
simple('services','Landscaping Services, Southwest Ranches | Ranchline','Landscape redesign, rock and mulch beds, planting, sod, mowing, cleanups and lot clearing from one crew based in Southwest Ranches, FL.','Services',
 lambda p:hero(p,'Services','One crew for the whole property.','Redesign the front, keep the lawn cut, clear the back fence. Pick what you need, or call and describe it.',YARD)+f'<section class="also"><div class="wrap"><h2>New beds and big changes</h2>{cards([s["slug"] for s in S[:6]])}<h2 class="sp">Upkeep and clearing</h2>{cards([s["slug"] for s in S[6:]])}<p class="towns">We also trim palms and small trees, haul junk and install bed borders. We don\'t spray weeds, fertilize, install sprinklers or remove large trees.</p></div></section>'+form('Services page'),'CollectionPage')
simple('service-area','Landscaping Service Area, Broward County | Ranchline','Ranchline works in Southwest Ranches, Davie, Weston, Pembroke Pines, Cooper City, Miramar and Plantation. See what each town needs to know.','Where we work',
 lambda p:hero(p,'Where we work','Based in the Ranches. Working all around it.','Seven towns in west Broward. Each one has its own kind of yard and its own rules, so each has its own page.',FENCE)+'<section class="also"><div class="wrap"><h2>Pick your town</h2><ul class="slist">'+''.join(f'<li><a href="landscaping-{t["slug"]}.html"><h3>{t["name"]}</h3><p>{t["lede"]}</p></a></li>' for t in T)+'</ul><p class="towns">Just outside these? <a href="tel:+19547039683">Call and ask</a>.</p></div></section>'+form('Where we work page'),'CollectionPage')
simple('projects','Our Landscaping Work, Southwest Ranches | Ranchline','Photos of real Ranchline jobs: a black rock front yard with palms, big-lot mowing and our crew at work in west Broward. No stock photos.','Our work',
 lambda p:hero(p,'Our work','Real yards. No stock photos.','Every picture here is our own work. There are only a few so far, and we add more as we finish jobs.',YARD)+f'''<section class="copy light"><div class="wrap"><div class="blk"><h2>Black rock front yard</h2><div><p>Two kinds of beds along one curved walk. Dark mulch goes around the plants and under the palm. Black rock runs along the walkway, where feet and rain would wash mulch away. A thin border keeps them apart.</p><p>Tall, narrow plants stand between the arched windows without covering them. Low, broad-leaved plants fill the front, and a few natural boulders keep it from looking too neat.</p><p>Want something like it? See <a href="landscape-redesign.html">landscape redesign</a> and <a href="rock-beds.html">rock beds</a>.</p></div></div></div></section>
<section class="cuts"><div class="wrap"><h2>Lawns and fence lines</h2><div class="grid"><figure>{pic(LAWN)}<figcaption>A big front lawn, just cut.</figcaption></figure><figure>{pic(FENCE)}<figcaption>Along a ranch fence and a tall hedge.</figcaption></figure><figure>{pic(CREW)}<figcaption>Our crew on the edges.</figcaption></figure></div></div></section>'''+form('Our work page'),'CollectionPage')
simple('about','About Ranchline Landscaping, Southwest Ranches FL','Ranchline is an owner-run landscaping crew in Southwest Ranches, FL. Meet Evan and Noel, see how we price jobs and what we will not do.','About',
 lambda p:hero(p,'About','A Ranches crew you can call by name.','Ranchline is owner-run. When you call, you get Evan. When the crew is at your house, you can reach Noel.',CREW)+blocks([
 ("Who you'll talk to","""<p><b>Evan, Owner.</b> Quotes, designs and questions: <a href="tel:+19547039683">(954) 703-9683</a>.</p><p><b>Noel, Operations Manager.</b> Scheduling and the crew: <a href="tel:+17863782416">(786) 378-2416</a>.</p>"""),
 ("How we work","""<ul class="plain"><li>You get a price before any work starts, and it's good for 30 days unless the quote says otherwise.</li><li>If we find something we couldn't see before, like buried debris, we stop and agree on the change with you first.</li><li>We call 811 before we dig.</li><li>We clean up before we leave.</li></ul>"""),
 ("What we don't do","""<p>Large tree removals, work near power lines, sprinkler installs, weed spraying, fertilizer or grading. If that's what you need, we'll say so and save you the visit.</p>""")])+form('About page'),'AboutPage')
simple('contact','Get a Landscaping Quote, Southwest Ranches | Ranchline','Call or text (954) 703-9683, or send the form, for a landscaping quote in Southwest Ranches, Davie, Weston, Pembroke Pines and nearby.','Get a quote',
 lambda p:bc(p)+'<section class="page"><div class="wrap"><p class="rail"><i></i>Get a quote</p><h1>Three ways to get a price.</h1><p><b>Call:</b> Evan, <a href="tel:+19547039683">(954) 703-9683</a>, or Noel, <a href="tel:+17863782416">(786) 378-2416</a>.</p><p><b>Text photos:</b> one from the street and one up close to <a href="sms:+19547039683">(954) 703-9683</a>, with your town.</p><p><b>Send the form</b> below, and we\'ll call or text you back.</p></div></section>'+form('Contact page'),'ContactPage')
Q=[("Hiring us",[("Who does landscaping in Southwest Ranches?","Ranchline Landscaping is based in Southwest Ranches and does landscape redesign, planting, rock and mulch beds, sod, mowing, cleanups and lot clearing. Call or text (954) 703-9683."),
 ("Which towns do you cover?","Southwest Ranches, Davie, Weston, Pembroke Pines, Cooper City, Miramar and Plantation. Just outside those, call and ask."),
 ("How does pricing work?","Every job is priced for that yard. We look at photos or visit, then give you a price before any work starts. A quote is good for 30 days unless it says otherwise."),
 ("Do you ask for a deposit?","For bigger projects we may ask for a deposit to cover materials before we order them. Regular service is paid per visit or on a schedule we agree on."),
 ("What's the best way to compare landscapers?","Get two or three written quotes for the same work. Check that each one lists the plants, the materials, the bed size and who hauls away the old stuff. Ask to see photos of their own jobs, who will be on site, and for proof of insurance. A price that's far below the rest usually leaves something out.")]),
 ("Planning the work",[("What should I expect from a landscape installation?","A yard visit, a price, an 811 call so lines get marked, then clearing, digging, planting and cleanup. Afterward the watering is up to you, and we leave instructions."),
 ("What landscaping holds up best in South Florida?","Plants that match the spot. Cocoplum, clusia and muhly grass handle sun well, and bromeliads and ferns like shade. Use a 2 to 3 inch layer of mulch, or rock where water runs. Leave room for everything to grow."),
 ("Rock or mulch: which is better?",'Rock costs more up front and stays put. Mulch costs less, feeds the soil and needs topping up. Many yards look best with both. See the comparison on our <a href="rock-beds.html">rock beds page</a>.'),
 ("Do I need a permit?",'Often for removing a tree, planting in the swale or changing the grade. Every town is different, so start with your <a href="service-area.html">town\'s page</a>. HOA approval is separate.'),
 ("Who installs mulch and rock beds in west Broward?",'We do, in all seven towns we cover. See <a href="mulch-installation.html">mulch</a> and <a href="rock-beds.html">rock beds</a>.')]),
 ("After we leave",[("How often should I water new plants?","Often for the first few weeks, then less as roots spread. South Florida rules generally don't allow sprinklers between 10 AM and 4 PM, and cities set the days. Check yours."),
 ("What if something gets damaged?","Tell us within 48 hours, with photos if you can. If we caused it, we'll repair it or make it right."),
 ("Can you keep the yard up after a redesign?",'Yes. Mowing, bed weeding and trimming can go on a <a href="lawn-maintenance.html">weekly or every-other-week schedule</a>.')])]
simple('faq','Landscaping Questions, Southwest Ranches FL | Ranchline','Straight answers on price, permits, rock or mulch, what grows in South Florida and how to compare landscapers, from Ranchline Landscaping.','Questions',
 lambda p:bc(p)+'<section class="page"><div class="wrap"><p class="rail"><i></i>Questions</p><h1>Straight answers before you call.</h1></div></section>'+''.join(faqs(q,h) for h,q in Q)+form('Questions page'))
# old pages: same header and footer everywhere
for f in ['privacy','terms','thanks','404']:
    fp=OUT/(f+'.html'); x=fp.read_text(); x=re.sub(r'(?:<a class="skip"[^\n]*\n)?<header class="top">.*?</header>',lambda m:header(),x,flags=re.S); x=re.sub(r'<footer>.*</footer>(?:\s*<nav class="dock".*?</nav>)?',lambda m:FOOT,x,flags=re.S)
    x=re.sub(r'<main (?:id="main" )?class="page',' <main id="main" class="page'.strip(),x)
    if f in('privacy','terms') and 'rel="canonical"' not in x: x=x.replace('<meta name="theme-color"',f'<link rel="canonical" href="{B}{f}.html">\n<meta name="theme-color"',1)
    if f=='404' and '<base' not in x: x=x.replace('<meta charset="utf-8">','<meta charset="utf-8">\n<base href="/">',1)
    if f=='404': x=x.replace('href="#main"','href="/404.html#main"')
    if f=='thanks' and 'Text us a photo of the yard' not in x: x=x.replace("We'll call or text you back about your yard.","We'll call or text you back about your yard.</p><p><a class=\"btn btn-sun\" style=\"color:var(--ink)\" href=\"sms:+19547039683\">Text us a photo of the yard</a></p><p>Photos help us price it faster.",1)
    fp.write_text(x)
urls=['']+[m+'.html' for m in made]+['privacy.html','terms.html']
(OUT/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'  <url><loc>{B}{u}</loc><lastmod>{TODAY if u not in ("privacy.html","terms.html") else "2026-12-03"}</lastmod></url>\n' for u in urls)+'</urlset>\n')
# home page: only the parts that repeat across the site
fp=OUT/'index.html'; x=fp.read_text()
x=re.sub(r'<script type="application/ld\+json">.*?</script>',lambda m:ld([BIZ,{"@type":"WebSite","@id":B+"#website","name":"Ranchline Landscaping","url":B,"publisher":{"@id":B+"#business"}}]),x,count=1,flags=re.S)
x=re.sub(r'<header class="top">.*?</header>',lambda m:header().split('\n',1)[1],x,count=1,flags=re.S); x=re.sub(r'<footer>.*?</footer>\s*<nav class="dock".*?</nav>',lambda m:FOOT,x,count=1,flags=re.S); fp.write_text(x)
print(len(made),'pages built')
