from core import *
from pages_inner import P, callbtn, biz_ld
def bizcenter():
    p=dict(P('business-center'));p['icon']='brief'
    body=storefront(p,'The Business Center','Jobs and career information, job fairs, resume workshops and free tax preparation in season. A place to take your next step, right inside the mall.',
        facts=[('Jobs','Career information'),('Resumes','Workshops'),('Taxes','Free prep in season')],win_label='Business Office')
    opts=[('Job and career information','jobs'),('Upcoming job fairs','fairs'),('Resume writing workshops','resume'),('Free income tax preparation','tax'),('Renting a suite for the day','suite')]
    pk=''.join(f'<label><input type="checkbox" value="{v}"><span>{v}</span></label>' for v,k in opts)
    body+=f'''<section class="sec"><div class="wrap"><div class="sh"><p class="kick"><span class="kd" style="background:{zc(p)};color:#fff">05</span>The job board</p><h2>How the Business Center helps</h2><p class="lead">Through TPHCDEC’s businesses and the other mall tenants, Kingdom Plaza empowers people with employment opportunities. The Business Center is where that starts.</p></div>
<div class="cork"><div class="tiles">
<div class="tile" style="--z:var(--gold)"><span class="tn">Careers</span><h3>Jobs &amp; career information</h3><p>Information about jobs and career opportunities, shared at the Business Center and at community events.</p></div>
<div class="tile" style="--z:var(--sky)"><span class="tn">Hiring</span><h3>Community job fairs</h3><p>TPHCDEC brings employers to Kingdom Plaza for community job fairs, including veterans job and resource fairs.</p></div>
<div class="tile" style="--z:var(--mag)"><span class="tn">Workshops</span><h3>Resumes for today’s careers</h3><p>Job search strategy workshops: how to market yourself, build a results-oriented resume and highlight your skills.</p></div>
<div class="tile" style="--z:var(--grow)"><span class="tn">Tax season</span><h3>Free income tax preparation</h3><p>Free tax preparation on Saturday mornings during tax season, first come, first served.</p></div>
<div class="tile" style="--z:var(--work)"><span class="tn">Networking</span><h3>Business networking</h3><p>Business networking events bring local owners and job seekers together during First Fridays at the Plaza.</p></div>
<div class="tile" style="--z:var(--gold)"><span class="tn">Space</span><h3>Suites for your group</h3><p>Organizations can rent a suite for the day to train, meet or work. Call to ask what’s open.</p></div>
</div></div></div></section>
<section class="sec marble"><div class="wrap two"><div><p class="kick"><span class="kd" style="background:{zc(p)};color:#fff">✓</span>Before you call</p><h2>What can we help with?</h2><p class="lead">Tap everything you’re looking for. We’ll turn it into a quick note so you know exactly what to ask.</p>
<figure class="ccard" style="--rot:-1deg;margin-top:20px"><div class="ch"><span>Guest comment card</span><span>Google review</span></div><blockquote>“{E(REVIEWS_Q[1][1])}”</blockquote><figcaption class="cl"><span><b>{E(REVIEWS_Q[1][0])}</b><small>Google review</small></span><span class="bx"><i>✓</i>Visit again</span></figcaption></figure></div>
<div class="panel" data-bc><div class="pick">{pk}</div><div class="out" data-out aria-live="polite">Pick a topic above.</div><div class="ctas">{callbtn('Call the Business Center')}</div></div></div></section>'''
    faqs=[('What does the Business Center offer?','Information about jobs and career opportunities, plus programs like job fairs, resume workshops and free income tax preparation in season.'),
          ('Is tax preparation really free?','Yes. Free income tax preparation has been offered at the Kingdom Plaza Business Office during tax season, first come, first served. Call to ask about this year’s dates.'),
          ('Can my organization rent a room for the day?',f'Yes. Organizations have rented suites at Kingdom Plaza for the day. Call {PHONE} to ask what’s available.'),
          ('How do I reach the Business Center?',f'Call Kingdom Plaza at {PHONE} and ask for the Business Center.')]
    body+=faq_html(faqs)+related(p['slug'])+open_band('Ready for what’s next?','Call the Plaza and ask for the Business Center. We’ll point you to the right program.','NEXT STEP')
    ld=[biz_ld(p,'LocalBusiness',{"name":"Kingdom Plaza Business Center","parentOrganization":{"@id":BASE+"#tphcdec"}}),faq_ld(faqs),crumbs([('Kingdom Plaza',''),('Business Center','business-center.html')])]
    return ('Business Center at Kingdom Plaza | Jobs, Resumes & Free Tax Prep','The Kingdom Plaza Business Center in Jacksonville: jobs and career information, community job fairs, resume workshops, financial workshops and free tax preparation in season.',ld,body)

def leasing():
    p=P('leasing')
    tc=[]
    for i,(lg,n,d) in enumerate(TENANTS):
        dk=' dk' if lg in ('kingpins','templebuilders','thevenue','slickexperience','tellison') else ''
        if lg in ('kingpins','bistro'): dk=''
        tc.append(f'<div class="tcard" data-r style="--d:{i%5}"><span class="n">{i+1:02d}</span><div class="lg{dk}"><img src="logos/{lg}.webp" alt="{E(n)} logo" loading="lazy"></div><b>{E(n)}</b><small>{E(d)}</small></div>')
    body=storefront(p,'Leasing &amp; Tenants','Looking for a place to launch or relocate your business? We have spaces available in Kingdom Plaza, right in the heart of Jacksonville’s Westside.',
        facts=[('Westside','Heart of the community'),('177,000','Sq ft mall')],ctas=callbtn()+f'<a class="btn ghost" href="#wish">{I["store"]}Start an inquiry</a>',win_label='Now leasing')
    body+=f'''<section class="sec"><div class="wrap"><div class="sh"><p class="kick"><span class="kd" style="background:{zc(p)};color:#fff">06</span>Store directory</p><h2>Meet your neighbors</h2><p class="lead">Retail merchants and community-centered businesses share one roof at Kingdom Plaza, from a bowling center and a soul food restaurant to salons, a barbershop and a preschool.</p></div>
<div class="tboard"><div class="tbh"><span>Kingdom Plaza · Tenant directory</span><span>★ You are here</span></div><div class="tgrid">{''.join(tc)}</div></div></div></section>
<section class="sec marble" id="wish"><div class="wrap two"><div><p class="kick"><span class="kd" style="background:{zc(p)};color:#fff">✉</span>Storefront wish list</p><h2>Picture your name on the sign</h2><p class="lead">Tell us a little about your business and what you need. We’ll write the email, or just call {PHONE}.</p>
<ul class="chk" style="--z:var(--work)"><li>A Westside location in a mall the neighborhood already knows</li><li>Neighbors like King Pins, the Soul Food Bistro and The Venue bringing people through the doors</li><li>Front display spaces for businesses that want to be seen</li></ul></div>
<form class="panel" data-lease onsubmit="return false"><div class="fgrid"><label class="full">Business name<input class="inp" name="biz" type="text" autocomplete="organization"></label>
<label>Type of business<select class="inp" name="kind"><option>Retail shop</option><option>Food or drink</option><option>Beauty or barber</option><option>Office or services</option><option>Non-profit or ministry</option><option>Other</option></select></label>
<label>Looking for<select class="inp" name="space"><option>A suite or storefront</option><option>A front display space</option><option>Not sure yet</option></select></label>
<label>Timeline<select class="inp" name="when"><option>As soon as possible</option><option>In the next 3 months</option><option>Later this year</option><option>Just exploring</option></select></label>
<label>Your name<input class="inp" name="name" type="text" autocomplete="name"></label></div>
<div class="out" data-out aria-live="polite"></div><div class="ctas"><a class="btn" href="mailto:{EMAIL}" data-mail>{I['mail']}Email the leasing team</a>{callbtn()}</div></form></div></section>'''
    faqs=[('Are there spaces available at Kingdom Plaza?',f'Yes. Kingdom Plaza has spaces available for businesses looking to launch or relocate. Call {PHONE} for more information.'),
          ('Where is Kingdom Plaza?',f'In the heart of Jacksonville’s Westside at {ADDR}, in the Normandy Village community.'),
          ('Can I rent a front display space?','Yes. Ask about front display space when you call or email the leasing team.'),('How do I start?',f'Call {PHONE} or email {EMAIL} with your business name and what you’re looking for.')]
    body+=faq_html(faqs)+related(p['slug'])+open_band('Your storefront is waiting','Launch or relocate your business in the heart of the Westside. Call the Plaza to talk about space.','NOW LEASING',(f'mailto:{EMAIL}','Email the leasing team',False))
    ld=[biz_ld(p,'LocalBusiness',{"name":"Kingdom Plaza Leasing","email":EMAIL}),faq_ld(faqs),crumbs([('Kingdom Plaza',''),('Leasing & Tenants','leasing.html')])]
    return ('Leasing & Tenants | Retail Space at Kingdom Plaza, Jacksonville','Lease retail or office space at Kingdom Plaza on Jacksonville’s Westside, the former Normandy Mall. See the tenant directory and start a leasing inquiry. Call (904) 394-0875.',ld,body)

def community():
    zz=('Community',ZC['gather'],'07','Gather','center-court',None,None,'Center court at Kingdom Plaza during a community day, with balloons and families walking the mall')
    progs=[('First Fridays','Family night','Food trucks, games, face painting and balloon creations, line dancing and Zumba, karaoke, bowling and business networking. Something for everyone.','var(--mag)'),
           ('Job fairs','Hiring','Employers come to Kingdom Plaza to meet job seekers, from community job fairs to veterans job and resource fairs.','var(--sky)'),
           ('Free tax preparation','Tax season','Free income tax preparation at the Business Office on Saturday mornings during tax season, first come, first served.','var(--grow)'),
           ('Resume workshops','Careers','Job search strategy sessions, starting with resume writing: how to market yourself and land the interview.','var(--gold)'),
           ('Business networking','Owners','Networking nights where local business owners meet, share and grow together.','var(--work)'),
           ('Your event here','The Venue','Planning something for the community? The Venue seats up to 180 for dinner. Call the booking line at '+BOOK_PHONE+'.','var(--mag)')]
    tl=''.join(f'<div class="tile" style="--z:{c}"><span class="tn">{k}</span><h3>{n}</h3><p>{d}</p></div>' for n,k,d,c in progs)
    body=storefront(zz,'Community at the Plaza','Kingdom Plaza exists to empower, employ and impact the Normandy Village community. Through the year, the mall fills up with family nights, job fairs and workshops.',
        facts=[('Westside','Normandy Village'),('Since 2004','TPHCDEC')],ctas=callbtn()+f'<a class="btn ghost" href="{FB}" target="_blank" rel="noopener">{I["fb"]}See what’s next</a>',crumb='Community',win_label='Center court')
    body+=f'''<section class="sec"><div class="wrap"><div class="sh"><p class="kick"><span class="kd" style="background:{ZC['gather']};color:#fff">07</span>Community board</p><h2>Programs for the whole community</h2><p class="lead">Programs from The Potter’s House Community Development Empowering Center and the businesses under our roof. Follow Kingdom Plaza on Facebook for dates.</p></div>
<div class="cork"><div class="tiles">{tl}</div></div></div></section>
<section class="sec marble"><div class="wrap two c"><figure class="photo" data-r><img src="img/center-court-1000.webp" alt="Families walking through center court at Kingdom Plaza on a community day" width="1000" height="667" loading="lazy"><figcaption>Center court on a community day</figcaption></figure>
<div><p class="kick"><span class="kd">♥</span>Our purpose</p><h2>Empower. Employ. Impact.</h2><p class="lead">Our purpose is to aid, educate and mentor disadvantaged individuals and families and point them towards a life of self-sufficiency, while providing goods and services to our community.</p>
<figure class="ccard" style="--rot:1deg;margin-top:10px"><div class="ch"><span>Guest comment card</span><span>Google review</span></div><blockquote>“{E(REVIEWS_Q[3][1])}”</blockquote><figcaption class="cl"><span><b>{E(REVIEWS_Q[3][0])}</b><small>Google review</small></span><span class="bx"><i>✓</i>Visit again</span></figcaption></figure></div></div></section>'''
    faqs=[('How do I find out about upcoming events?',f'Follow Kingdom Plaza on Facebook or call {PHONE}.'),('Are community events open to everyone?','Yes. Community events like First Fridays are open to the whole community.'),
          ('Who runs the community programs?','Kingdom Plaza is supported by The Potter’s House Community Development Empowering Center (TPHCDEC), a nonprofit founded in 2004.')]
    body+=faq_html(faqs)+open_band('See you at the Plaza','Family nights, job fairs and workshops happen right here on Lenox Avenue. Follow along on Facebook for what’s next.','TOGETHER',(FB,'Kingdom Plaza on Facebook',True))
    ld=[faq_ld(faqs),crumbs([('Kingdom Plaza',''),('Community','community.html')])]
    return ('Community Events & Programs | Kingdom Plaza, Jacksonville','First Fridays, job fairs, free tax preparation, resume workshops and business networking at Kingdom Plaza on Jacksonville’s Westside.',ld,body)
