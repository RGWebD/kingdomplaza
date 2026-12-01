from core import *
from pages_inner import P, callbtn
def about():
    zz=('About Kingdom Plaza',ZC['play'],'★','Since 2007','facade-front',None,None,'The front of Kingdom Plaza with its blue sign, gold crown and harlequin diamond panels')
    st=''.join(f'<div class="step"><div class="yr"><span></span></div><div class="bd"><span class="y">{y}</span><h3>{t}</h3><p>{d}</p></div></div>' for y,t,d in HISTORY)
    gl=''.join(f'<li>{E(g)}</li>' for g in GOALS)
    sf=''.join(f'<div class="scard" data-r style="--d:{i}"><span class="mono">{m}</span><span class="st">{E(t)}</span><b>{E(n)}</b><a href="tel:{tl}">{I['phone']}{ph}</a>'+(f'<a href="mailto:{em}">{I['mail']}{em}</a>' if em else '')+'</div>' for i,(m,n,t,ph,tl,em) in enumerate(STAFF))
    body=storefront(zz,'A Westside landmark, reborn','Formerly Normandy Mall, Kingdom Plaza is a coming together of retail merchants and community-centered businesses, and the premier retail center and family empowerment facility on the Westside of Jacksonville.',
        facts=[('1963','Normandy Mall opens'),('177,000','Sq ft renewed'),('2004','TPHCDEC founded')],crumb='About',win_label='5310 Lenox Ave')
    body=body.replace('<li><a href="index.html#directory">Directory</a></li>','')
    body+=f'''<section class="sec"><div class="wrap two"><div class="prose"><p class="kick"><span class="kd">⌂</span>Who we are</p><h2>Family entertainment, fine Southern cuisine, personal growth</h2>
<p class="big">Supported by The Potter’s House Community Development Empowering Center (TPHCDEC), our purpose is to aid, educate and mentor disadvantaged individuals and families and point them towards a life of self-sufficiency.</p>
<p>Through TPHCDEC’s businesses and other mall tenants, we empower people with employment opportunities while also providing goods and services to our community. We are a coming together of retail merchants and community-centered services, here to empower, employ and impact the Normandy Village community.</p>
<p>After renovations began on the remaining 177,000 square feet in the spring of 2006, the former Normandy Mall became the Westside’s largest shopping venue: Kingdom Plaza Mall.</p></div>
<figure class="photo" data-r><img src="img/kp-banner-700.webp" alt="A Kingdom Plaza KP banner hanging from the mall ceiling" width="700" height="829" loading="lazy" style="max-height:520px;object-fit:cover"><figcaption>Inside Kingdom Plaza</figcaption></figure></div></section>
<section class="sec marble"><div class="wrap"><div class="sh c"><p class="kick"><span class="kd">↑</span>Going up</p><h2>From Normandy Mall to Kingdom Plaza</h2><p class="lead">Ride the escalator through more than sixty years on Lenox Avenue.</p></div><div class="esc" data-esc>{st}</div></div></section>
<section class="sec dark on-dark"><div class="wrap"><div class="sh"><p class="kick"><span class="kd">T</span>TPHCDEC</p><h2>The Potter’s House Community Development Empowering Center</h2><p class="lead">TPHCDEC is a nonprofit organization founded by Bishop Vaughn and Lady Narlene McLaughlin in 2004. Its purpose is to educate and empower individuals to improve their quality of life.</p></div>
<div class="ppl" style="margin-bottom:40px"><div class="pcard"><span class="mono">VM</span><span><b>Bishop Vaughn McLaughlin</b><small>Chief Executive Officer · Co-founder</small></span></div><div class="pcard"><span class="mono">NM</span><span><b>Lady Narlene McLaughlin</b><small>Chief Operating Officer · Co-founder</small></span></div></div>
<h3 style="color:var(--gold);margin-bottom:18px">The goals of TPHCDEC</h3><ol class="goals">{gl}</ol></div></section>
<section class="sec" id="team"><div class="wrap"><div class="sh"><p class="kick"><span class="kd">☎</span>Mall office</p><h2>Meet the management team</h2><p class="lead">The people who keep Kingdom Plaza running, from mall operations and tenant relations to the Business Center and finance.</p></div>
<div class="staff">{sf}</div>
<p class="sfoot">Mall office · {ADDR} · Phone {PHONE} · Fax {FAX} · <a href="mailto:{EMAIL}">{EMAIL}</a></p></div></section>'''
    faqs=[('Is Kingdom Plaza the old Normandy Mall?','Yes. Kingdom Plaza is the former Normandy Mall, which opened in 1963 as Jacksonville’s first indoor shopping mall.'),
          ('Who owns and supports Kingdom Plaza?','The Potter’s House International Ministries purchased the property in November 2002. Kingdom Plaza is supported by The Potter’s House Community Development Empowering Center (TPHCDEC), a nonprofit founded in 2004.'),
          ('Who manages Kingdom Plaza?','Mrs. Sirena Thomas is Director of Mall Operations, Mr. Brent Brown is Tenant Relations Manager, Mrs. Pennie Williams is Business Center Manager and Mr. Al Merrick is Director of Finance. The mall office is at (904) 394-0875.'),
          ('What is at Kingdom Plaza?','King Pins Bowling Center, The Potter’s House Soul Food Bistro, Temple Builders fitness, The Venue and Regency Room event spaces, the Business Center and retail and service tenants.')]
    body+=faq_html(faqs)+open_band('Come see it for yourself','Jacksonville’s first indoor mall has a whole new story. Stop by Lenox Avenue and be part of it.','SINCE 1963')
    ld=[TPH,faq_ld(faqs),crumbs([('Kingdom Plaza',''),('About','about.html')])]
    return ('About Kingdom Plaza | The Former Normandy Mall & TPHCDEC','The story of Kingdom Plaza, the former Normandy Mall, Jacksonville’s first indoor mall (1963), reborn by The Potter’s House and supported by the nonprofit TPHCDEC, founded in 2004.',ld,body)

def visit():
    zz=('Visit Kingdom Plaza',ZC['eat'],'★','Visit','lot',None,None,'Kingdom Plaza and its parking lot under a blue Jacksonville sky')
    body=storefront(zz,'Plan your visit',f'Find us at {STREET} in the Normandy Village area of Jacksonville’s Westside. Mall hours are {HOURS}, and individual businesses may vary.',
        facts=[('10 – 8','Mall hours'),('Accessible','Wheelchair entrance')],crumb='Visit',win_label='Lenox Ave')
    body=body.replace('<li><a href="index.html#directory">Directory</a></li>','')
    body+=f'''<section class="sec"><div class="wrap two"><div class="mapk"><div class="mh"><span>★ You are here → <b>You’ll be here</b></span><span>{STREET}</span></div><iframe src="{MAPS_EMBED}" title="Map of Kingdom Plaza at {STREET}, Jacksonville" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div>
<div><p class="kick"><span class="kd">i</span>Information desk</p><h2>Everything you need to find us</h2><div class="dlist">
<a class="dl" href="{MAPS_DIR}" target="_blank" rel="noopener"><span class="k">{I['pin']}</span><span><b>{STREET}</b><small>{CITY}, {REGION} {ZIP} · Get directions</small></span></a>
<div class="dl"><span class="k">{I['clock']}</span><span><b>Mall hours {HOURS}</b><small>Individual businesses may vary</small></span></div>
<a class="dl" href="tel:{TEL}"><span class="k">{I['phone']}</span><span><b>{PHONE}</b><small>Main line · general questions and leasing</small></span></a>
<a class="dl" href="tel:{BOOK_TEL}"><span class="k">{I['cal']}</span><span><b>{BOOK_PHONE}</b><small>Event booking line · The Venue &amp; Regency Room</small></span></a>
<a class="dl" href="mailto:{EMAIL}"><span class="k">{I['mail']}</span><span><b>{EMAIL}</b><small>General questions and facility rentals</small></span></a>
<div class="dl"><span class="k">{I['access']}</span><span><b>Wheelchair accessible entrance</b><small>Fax {FAX}</small></span></div>
<a class="dl" href="{FB}" target="_blank" rel="noopener"><span class="k">{I['fb']}</span><span><b>Kingdom Plaza on Facebook</b><small>Events and updates</small></span></a></div></div></div></section>'''
    faqs=[('What are the mall hours?',f'Standard mall hours are {HOURS}. Hours for individual businesses may vary.'),('Which number should I call?',f'Call {PHONE} for general questions and leasing. For event rentals at The Venue or the Regency Room, call the booking line at {BOOK_PHONE}.'),
          ('Is there parking?','Yes. Kingdom Plaza has a large parking lot right out front.'),('Is the entrance accessible?','Yes. Kingdom Plaza has a wheelchair accessible entrance.'),
          ('What neighborhood is Kingdom Plaza in?','Kingdom Plaza is in the Normandy Village area of Jacksonville’s Westside.')]
    body+=faq_html(faqs)+open_band('The doors are open','We’re on Lenox Avenue with plenty of parking out front. Come on in.','WELCOME')
    ld=[faq_ld(faqs),crumbs([('Kingdom Plaza',''),('Visit','visit.html')])]
    return ('Visit Kingdom Plaza | Hours, Directions & Contact, Jacksonville FL',f'Visit Kingdom Plaza at {ADDR}. Mall hours {HOURS}. Call {PHONE}, event booking {BOOK_PHONE}, or email {EMAIL}.',ld,body)

def notfound():
    return f'''<section class="sec nf marble"><div class="wrap"><svg class="empty" viewBox="0 0 520 260" role="img" aria-label="An empty storefront with a For Lease sign"><rect x="20" y="20" width="480" height="56" rx="12" fill="#14213d"/><text x="260" y="57" text-anchor="middle" font-family="Bricolage Grotesque, sans-serif" font-weight="800" font-size="26" fill="#2a3654" letter-spacing="3">— — — — — —</text><rect x="20" y="76" width="480" height="20" fill="#d63c7c"/><rect x="30" y="96" width="460" height="150" fill="#fff" stroke="#e9dfcd" stroke-width="4"/><rect x="46" y="110" width="200" height="124" fill="#eaf6fb"/><rect x="274" y="110" width="200" height="124" fill="#eaf6fb"/><rect x="170" y="150" width="180" height="56" rx="6" fill="#f2b632"/><text x="260" y="185" text-anchor="middle" font-family="DM Mono, monospace" font-size="16" fill="#14213d" letter-spacing="2">PAGE NOT HERE</text></svg>
<p class="kick" style="justify-content:center"><span class="kd">404</span>Directory error</p><h1>You are not here.</h1><p class="lead" style="margin:0 auto 26px">This storefront is empty. The page may have moved, or the link has a typo. Head back to the directory and we’ll point you the right way.</p>
<div class="ctas" style="justify-content:center"><a class="btn" href="/kingdomplaza/index.html#directory">★ Back to the directory</a><a class="btn call" href="tel:{TEL}">{I['phone']}Call {PHONE}</a></div></div></section>'''
