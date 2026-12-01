import json, html
from data import *
E=html.escape
ZC={k:v[1] for k,v in ZONES.items()}
def zc(p): return ZC[p['zone']]
I={
'phone':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/></svg>',
'pin':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 10c0 6-8 12-8 12S4 16 4 10a8 8 0 0 1 16 0z"/><circle cx="12" cy="10" r="3"/></svg>',
'clock':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>',
'mail':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></svg>',
'cal':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/></svg>',
'star':'<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="m12 2 3 6.9 7.5.7-5.7 5 1.7 7.4L12 18.3 5.5 22l1.7-7.4-5.7-5 7.5-.7z"/></svg>',
'chev':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg>',
'search':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-4-4"/></svg>',
'arrow':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" width="18" height="18"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
'fb':'<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M14 8h3V4h-3c-2.8 0-4 1.7-4 4.3V10H7v4h3v8h4v-8h3l1-4h-4V8.6c0-.4.3-.6.6-.6z"/></svg>',
'access':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="4" r="2"/><path d="M8 22a5 5 0 1 1 7-7M10 8v6h6l2 6M10 11h5"/></svg>',
'bowl':'<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="17" cy="30" r="11"/><circle cx="14" cy="26" r="1.6" fill="currentColor"/><circle cx="19" cy="25" r="1.6" fill="currentColor"/><circle cx="16" cy="31" r="1.6" fill="currentColor"/><path d="M36 6c3 0 4 3 3 6-1 2-1 3 0 5 3 5 4 10 2 16-1 4-3 7-5 9h-1c-2-2-4-5-5-9-2-6-1-11 2-16 1-2 1-3 0-5-1-3 0-6 4-6z"/></svg>',
'fork':'<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 5v14a5 5 0 0 0 10 0V5M17 5v38M34 43V5c-5 2-8 8-8 16 0 4 3 6 8 6"/></svg>',
'grow':'<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M24 43V22M24 22c0-9 6-15 16-15 0 10-6 15-16 15zM24 28c0-7-5-12-14-12 0 8 5 12 14 12zM14 43h20"/></svg>',
'brief':'<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="5" y="14" width="38" height="27" rx="4"/><path d="M17 14V9a2 2 0 0 1 2-2h10a2 2 0 0 1 2 2v5M5 25h38M21 25v4h6v-4"/></svg>',
'gym':'<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 18v12M11 13v22M37 13v22M42 18v12M11 24h26"/></svg>',
'people':'<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="17" cy="15" r="6"/><circle cx="34" cy="17" r="5"/><path d="M5 40c0-7 5-12 12-12s12 5 12 12M29 29c7-1 13 3 13 11"/></svg>',
'store':'<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 18 9 7h30l3 11M6 18h36v3a6 6 0 0 1-12 0 6 6 0 0 1-12 0 6 6 0 0 1-12 0zM9 26v16h30V26M19 42V31h10v11"/></svg>',
'stage':'<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 8h40M8 8c0 10 4 14 8 16M40 8c0 10-4 14-8 16M6 40h36M10 40v-8h28v8"/><circle cx="24" cy="22" r="3"/></svg>',
}
def stars(v): return f'<span class="stars" style="--v:{v}" role="img" aria-label="{v} out of 5 stars"><i></i></span>'

def jld(o): return '<script type="application/ld+json">'+json.dumps(o,ensure_ascii=False)+'</script>'
ADDR_O={"@type":"PostalAddress","streetAddress":STREET,"addressLocality":CITY,"addressRegion":REGION,"postalCode":ZIP,"addressCountry":"US"}
GEO={"@type":"GeoCoordinates","latitude":LAT,"longitude":LNG}
PLAZA_REF={"@id":BASE+"#plaza"}
def plaza_ld(full=False):
    o={"@context":"https://schema.org","@type":"ShoppingCenter","@id":BASE+"#plaza","name":NAME,"alternateName":["Kingdom Plaza Mall","Formerly Normandy Mall"],
       "description":"Kingdom Plaza, the former Normandy Mall, is a community mall on Jacksonville's Westside with King Pins Bowling, The Potter's House Soul Food Bistro, Temple Builders fitness, event venues, a business center and retail tenants.",
       "url":BASE,"telephone":"+1-904-394-0875","faxNumber":"+1-904-394-0876","email":EMAIL,"address":ADDR_O,"geo":GEO,
       "hasMap":f"https://www.google.com/maps?q={LAT},{LNG}","sameAs":[FB],"image":BASE+"img/facade-1200.webp","logo":BASE+"brand/icon-512.png",
       "slogan":"Eat. Work. Play.","amenityFeature":[{"@type":"LocationFeatureSpecification","name":"Wheelchair accessible entrance","value":True}],
       "parentOrganization":{"@id":BASE+"#tphcdec"}}
    if full:
        o["aggregateRating"]={"@type":"AggregateRating","ratingValue":RATING,"reviewCount":REVIEWS,"bestRating":5}
        o["review"]=[{"@type":"Review","author":{"@type":"Person","name":n},"reviewBody":t,"reviewRating":{"@type":"Rating","ratingValue":5,"bestRating":5}} for n,t in REVIEWS_Q[:5]]
        o["containsPlace"]=[{"@id":BASE+p['slug']+".html#biz"} for p in PAGES[:4]]
    return o
TPH={"@context":"https://schema.org","@type":"NGO","@id":BASE+"#tphcdec","name":"The Potter's House Community Development Empowering Center, Inc.","alternateName":"TPHCDEC","foundingDate":"2004",
     "founder":[{"@type":"Person","name":"Bishop Vaughn McLaughlin","jobTitle":"Chief Executive Officer"},{"@type":"Person","name":"Lady Narlene McLaughlin","jobTitle":"Chief Operating Officer"}],
     "description":"A nonprofit whose mission is to aid, educate, and mentor disadvantaged individuals and families and point them towards a life of self-sufficiency.","address":ADDR_O,"telephone":"+1-904-394-0875","email":EMAIL}
def crumbs(items):
    return {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":BASE+u} for i,(n,u) in enumerate(items)]}
def faq_ld(faqs):
    return {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faqs]}

def dd_links(cls=''):
    out=[]
    for p in PAGES:
        out.append(f'<a href="{p["slug"]}.html" style="--z:{zc(p)}"><span class="k" aria-hidden="true">{p["key"]}</span><span><b>{E(p["nav"])}</b><small>{E(ZONES[p["zone"]][0])} · {E(p["short"].split(".")[0])}</small></span></a>' if cls=='' else
                   f'<a href="{p["slug"]}.html" style="--z:{zc(p)}"><span class="k" aria-hidden="true">{p["key"]}</span>{E(p["nav"])}</a>')
    return ''.join(out)

def head(title,desc,path,extra_ld=(),og='img/facade-1200.webp',home=False,absb=''):
    canon=BASE+(path if path!='index.html' else '')
    ld=[plaza_ld(full=home)]+list(extra_ld)
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)}</title><meta name="description" content="{E(desc)}"><link rel="canonical" href="{canon}">
<meta property="og:type" content="website"><meta property="og:site_name" content="Kingdom Plaza"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{canon}"><meta property="og:image" content="{BASE}img/og.jpg">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{E(title)}"><meta name="twitter:description" content="{E(desc)}"><meta name="twitter:image" content="{BASE}img/og.jpg">
<meta name="theme-color" content="#14213d"><link rel="icon" href="{absb}brand/favicon.svg" type="image/svg+xml"><link rel="icon" href="{absb}brand/favicon.ico" sizes="any"><link rel="apple-touch-icon" href="{absb}brand/icon-180.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wdth,wght@12..96,75..100,500..800&family=DM+Mono:wght@400;500&family=Figtree:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{absb}styles.css">
{''.join(jld(o) for o in ld)}
</head>'''

def header(cur,absb=''):
    def a(slug,label):
        c=' aria-current="page"' if cur==slug else ''
        return f'<a href="{absb}{slug}.html"{c}>{label}</a>'
    mlinks=''.join(f'<a href="{absb}{s}.html">{l}</a>' for s,l in OTHER)
    return f'''<a class="skip" href="#main">Skip to content</a>
<div class="route" aria-hidden="true"><i></i><b></b><s></s></div>
<div class="topbar"><div class="wrap"><span>Mall hours <b>{HOURS}</b><span class="hide-m"> · individual businesses may vary</span></span><span class="hide-m">{STREET} · Normandy Village · Westside Jacksonville</span><span><a href="tel:{TEL}">{PHONE}</a></span></div></div>
<header class="hdr"><div class="wrap">
<a class="brand" href="{absb}index.html"><img src="{absb}brand/logo.svg" alt="Kingdom Plaza home" width="450" height="124"></a>
<nav class="nv" aria-label="Main">
<div class="dd" data-dd><a href="{absb}index.html#directory">Directory</a><button class="dd-btn" type="button" aria-expanded="false" aria-controls="dd-panel" aria-label="Show the directory menu">{I['chev']}</button>
<div class="dd-panel" id="dd-panel"><div class="dd-head"><span>Inside the Plaza</span><span class="yah">★ You are here</span></div>{dd_links().replace('href="','href="'+absb)}</div></div>
{a('community','Community')}{a('about','About')}{a('visit','Visit')}
</nav>
<a class="btn call sm hcall" href="tel:{TEL}">{I['phone']}{PHONE}</a>
<button class="burger" type="button" aria-expanded="false" aria-controls="mnav" aria-label="Open menu"><span></span><span></span><span></span></button>
</div></header>
<div class="mnav" id="mnav"><a href="{absb}index.html">Home</a>
<button class="acc" type="button" aria-expanded="false" aria-controls="msub">Directory {I['chev']}</button>
<div class="sub" id="msub" hidden>{dd_links('m').replace('href="','href="'+absb)}</div>
{mlinks}
<div class="ctas"><a class="btn call" href="tel:{TEL}">{I['phone']}Call {PHONE}</a><a class="btn ghost lt" href="{MAPS_DIR}" target="_blank" rel="noopener">{I['pin']}Directions</a></div></div>'''

def footer(absb=''):
    dl=''.join(f'<li><a href="{absb}{p["slug"]}.html">{E(p["nav"])}</a></li>' for p in PAGES)
    return f'''<footer class="ft"><div class="wrap"><div class="cols">
<div><img class="logo" src="{absb}brand/logo-light.svg" alt="Kingdom Plaza" width="450" height="124" loading="lazy"><p>Formerly Normandy Mall, Kingdom Plaza is a coming together of retail merchants and community-centered businesses on Jacksonville’s Westside. Eat. Work. Play.</p><p><a href="{FB}" target="_blank" rel="noopener">Kingdom Plaza on Facebook</a></p></div>
<div><h4>Directory</h4><ul>{dl}</ul></div>
<div><h4>The Plaza</h4><ul><li><a href="{absb}index.html">Home</a></li><li><a href="{absb}community.html">Community</a></li><li><a href="{absb}about.html">About &amp; TPHCDEC</a></li><li><a href="{absb}visit.html">Visit &amp; contact</a></li></ul></div>
<div><h4>Visit</h4><ul><li>{STREET}<br>{CITY}, {REGION} {ZIP}</li><li>Mall hours {HOURS}<br><small>Individual businesses may vary</small></li><li>Main line <a href="tel:{TEL}">{PHONE}</a></li><li>Event booking <a href="tel:{BOOK_TEL}">{BOOK_PHONE}</a></li><li><a href="mailto:{EMAIL}">{EMAIL}</a></li></ul></div>
</div><div class="bot"><span>© 2026 Kingdom Plaza · The Potter’s House Community Development Empowering Center, Inc.</span><span class="egg" title="A little something for bowlers">psst… type S-T-R-I-K-E</span><span>Website by RGWebD</span></div></div></footer>
<nav class="mbar" aria-label="Quick actions"><a class="c" href="tel:{TEL}">{I['phone']}Call</a><a href="{MAPS_DIR}" target="_blank" rel="noopener">{I['pin']}Directions</a><a href="{absb}event-venues.html#plan">{I['cal']}Book a room</a></nav>
<script src="{absb}script.js" defer></script></body></html>'''

def open_band(title,sub,ghost='COME ON IN',btn2=None,tel=None):
    b2=btn2 or (MAPS_DIR,'Get directions',True)
    tgt=' target="_blank" rel="noopener"' if b2[2] else ''
    return f'''<section class="openband ceiling on-dark" aria-labelledby="ob-h"><span class="ghostw" aria-hidden="true">{ghost}</span><div class="wrap">
<div class="neon" aria-hidden="true">OPEN</div><h2 id="ob-h">{title}</h2><p class="lead">{sub}</p>
<div class="ctas"><a class="btn call" href="tel:{(tel or (TEL,PHONE))[0]}">{I['phone']}Call {(tel or (TEL,PHONE))[1]}</a><a class="btn ghost lt" href="{b2[0]}"{tgt}>{b2[1]}</a></div>
<p class="addr">{STREET} · {CITY}, {REGION} {ZIP} · Mall hours {HOURS}</p></div></section>'''

def storefront(p,h1,lead,facts=(),ctas=None,crumb=None,win_label=None):
    z=zc(p) if isinstance(p,dict) else p[1]
    key=p['key'] if isinstance(p,dict) else p[2]
    zone=ZONES[p['zone']][0] if isinstance(p,dict) else p[3]
    signname=p['nav'] if isinstance(p,dict) else p[0]
    img=p.get('img') if isinstance(p,dict) else p[4]
    logo=p.get('logo') if isinstance(p,dict) else p[5]
    icon=p.get('icon') if isinstance(p,dict) else (p[6] if len(p)>6 else None)
    alt=p['alt'] if isinstance(p,dict) else p[7]
    if img:
        win=f'<div class="gl"><img class="ph" src="img/{img}-1000.webp" srcset="img/{img}-1000.webp 1000w" sizes="(max-width:900px) 92vw, 560px" alt="{E(alt)}" fetchpriority="high"></div>'
    elif logo:
        win=f'<div class="gl logo"><img src="logos/{logo}.webp" alt="{E(alt)}"></div>'
    else:
        win=f'<div class="gl logo"><span style="width:38%;color:var(--navy);display:block" role="img" aria-label="{E(alt)}">{I[icon or "brief"]}</span></div>'
    fx=''.join(f'<div class="fact"><b>{a}</b>{b}</div>' for a,b in facts)
    ct=ctas or f'<a class="btn call" href="tel:{TEL}">{I["phone"]}Call {PHONE}</a><a class="btn ghost" href="{MAPS_DIR}" target="_blank" rel="noopener">{I["pin"]}Directions</a>'
    cr=crumb or signname
    return f'''<section class="store marble"><div class="wrap">
<nav class="bc" aria-label="Breadcrumb"><ol><li><a href="index.html">Kingdom Plaza</a></li><li><a href="index.html#directory">Directory</a></li><li aria-current="page">{E(cr)}</li></ol></nav>
<div class="sf"><div class="sf-copy"><p class="kick"><span class="kd" style="background:{z};color:var(--navy)">{key}</span>{zone} · Inside Kingdom Plaza</p><h1>{h1}</h1><p class="lead">{lead}</p><div class="ctas">{ct}</div><div class="facts">{fx}</div></div>
<div class="front" style="--z:{z}" aria-label="Storefront" role="group"><div class="s-sign"><span class="nm">{E(signname)}</span><span class="key">Directory <b>{key}</b></span></div><div class="s-awn" aria-hidden="true"></div>
<div class="s-win">{win}<div class="grille" aria-hidden="true"></div><span class="opn" aria-hidden="true">OPEN</span><span class="lbl" aria-hidden="true">{win_label or 'Kingdom Plaza'}</span></div></div></div></div></section>'''

def related(cur):
    out=''.join(f'<a class="rel" href="{p["slug"]}.html" style="--z:{zc(p)}"><span class="k" aria-hidden="true">{p["key"]}</span><span><b>{E(p["nav"])}</b><small>{ZONES[p["zone"]][0]}</small></span></a>' for p in PAGES if p['slug']!=cur)
    return f'<section class="sec tight"><div class="wrap"><div class="sh"><p class="kick"><span class="kd">★</span>Next stop</p><h2>More under the same roof</h2></div><div class="related">{out}</div></div></section>'

def faq_html(faqs,title='Questions people ask'):
    q=''.join(f'<details><summary>{E(a)}</summary><p>{E(b)}</p></details>' for a,b in faqs)
    return f'<section class="sec tight"><div class="wrap"><div class="sh"><p class="kick"><span class="kd">?</span>Information desk</p><h2>{title}</h2></div><div class="faq">{q}</div></div></section>'

def ccards(revs):
    out=[]
    for i,(n,t) in enumerate(revs):
        out.append(f'''<figure class="ccard" data-r style="--d:{i}"><div class="ch"><span>Guest comment card</span><span>No. {i+1:03d}</span></div><blockquote>“{E(t)}”</blockquote><figcaption class="cl"><span><b>{E(n)}</b><small>Google review</small></span><span class="bx"><i>✓</i>Visit again</span></figcaption>{stars(5)}</figure>''')
    return ''.join(out)
