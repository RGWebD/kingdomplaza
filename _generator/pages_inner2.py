from core import *
from pages_inner import P, callbtn, biz_ld
def bizcenter():
    p=dict(P('business-center'));p['icon']='brief'
    body=storefront(p,'The Business Center','Jobs and career information, job fairs, resume workshops and free tax preparation in season. A place to take your next step, right inside the mall.',
        facts=[('Suite 28','Business Office'),('Resumes','Workshops'),('Taxes','Free prep in season')],win_label='Business Office')
    opts=[('Job and career information','jobs'),('Upcoming job fairs','fairs'),('Resume writing workshops','resume'),('Free income tax preparation','tax'),('Renting a suite for the day','suite')]
    pk=''.join(f'<label><input type="checkbox" value="{v}"><span>{v}</span></label>' for v,k in opts)
    body+=f'''<section class="sec"><div class="wrap"><div class="sh"><p class="kick"><span class="kd" style="background:{zc(p)};color:#fff">05</span>The job board</p><h2>How the Business Center helps</h2><p class="lead">Through TPHCDEC’s businesses and the other mall tenants, Kingdom Plaza empowers people with employment opportunities. The Business Center is where that starts, in the Kingdom Plaza Business Office, Suite 28, led by Business Center Manager Mrs. Pennie Williams.</p></div>
<div class="cork"><div class="tiles">
<div class="tile" style="--z:var(--gold)"><span class="tn">Careers</span><h3>Jobs &amp; career information</h3><p>Information about jobs and career opportunities, shared at the Business Center and at community events.</p></div>
<div class="tile" style="--z:var(--sky)"><span class="tn">Hiring</span><h3>Community job fairs</h3><p>TPHCDEC brings employers to Kingdom Plaza for community job fairs, including veterans job and resource fairs.</p></div>
<div class="tile" style="--z:var(--mag)"><span class="tn">Workshops</span><h3>Resumes for today’s careers</h3><p>Monthly job search strategy workshops from TPHCDEC, starting with resume writing: successful ways to market yourself, creating a winning, results-oriented resume, turning it into a tool that gets interviews, and highlighting your qualifications and skills.</p></div>
<div class="tile" style="--z:var(--grow)"><span class="tn">Tax season</span><h3>Free income tax preparation</h3><p>Get your taxes done free on Saturdays, 9:00 AM to 1:00 PM, from early February into April at the Business Office. First come, first served.</p></div>
<div class="tile" style="--z:var(--work)"><span class="tn">Networking</span><h3>Business networking</h3><p>Business networking events bring local owners and job seekers together during First Fridays at the Plaza.</p></div>
<div class="tile" style="--z:var(--gold)"><span class="tn">Space</span><h3>Suites for your group</h3><p>Organizations can rent a suite for the day to train, meet or work, like Suite 10, where workshops are held. Call to ask what’s open.</p></div>
</div></div></div></section>
<section class="sec marble"><div class="wrap two"><div><p class="kick"><span class="kd" style="background:{zc(p)};color:#fff">✓</span>Before you call</p><h2>What can we help with?</h2><p class="lead">Tap everything you’re looking for. We’ll turn it into a quick note so you know exactly what to ask.</p>
<figure class="ccard" style="--rot:-1deg;margin-top:20px"><div class="ch"><span>Guest comment card</span><span>Google review</span></div><blockquote>“{E(REVIEWS_Q[1][1])}”</blockquote><figcaption class="cl"><span><b>{E(REVIEWS_Q[1][0])}</b><small>Google review</small></span><span class="bx"><i>✓</i>Visit again</span></figcaption></figure></div>
<div class="panel" data-bc><div class="pick">{pk}</div><div class="out" data-out aria-live="polite">Pick a topic above.</div><div class="ctas">{callbtn('Call the Business Center')}</div></div></div></section>'''
    faqs=[('What does the Business Center offer?','Information about jobs and career opportunities, plus programs like job fairs, resume workshops and free income tax preparation in season.'),
          ('Is tax preparation really free?','Yes. The finance team offers free income tax preparation at the Kingdom Plaza Business Office on Saturdays from 9:00 AM to 1:00 PM, early February into April, first come, first served.'),
          ('Can my organization rent a room for the day?',f'Yes. Organizations have rented suites at Kingdom Plaza for the day. Call {PHONE} to ask what’s available.'),
          ('How do I reach the Business Center?',f'Call Kingdom Plaza at {PHONE} and ask for Business Center Manager Mrs. Pennie Williams.')]
    body+=faq_html(faqs)+related(p['slug'])+open_band('Ready for what’s next?','Call the Plaza and ask for the Business Center. We’ll point you to the right program.','NEXT STEP')
    ld=[biz_ld(p,'LocalBusiness',{"name":"Kingdom Plaza Business Center","parentOrganization":{"@id":BASE+"#tphcdec"}}),faq_ld(faqs),crumbs([('Kingdom Plaza',''),('Business Center','business-center.html')])]
    return ('Business Center at Kingdom Plaza | Jobs, Resumes & Free Tax Prep','The Kingdom Plaza Business Center in Jacksonville: jobs and career information, community job fairs, resume workshops, financial workshops and free tax preparation in season.',ld,body)

def leasing():
    p=P('leasing')
    tc=[]
    for i,(lg,n,d,links) in enumerate(TENANTS):
        lk=''.join(f'<a href="{E(h)}"'+('' if h.endswith('.html') or '.html#' in h or h.startswith('mailto') else ' target="_blank" rel="noopener"')+f'>{E(t)}</a>' for t,h in links)
        lk=f'<span class="tl">{lk}</span>' if lk else '<span class="tl"><span>Visit in the mall</span></span>'
        tc.append(f'<div class="tcard" data-r style="--d:{i%4}"><span class="n">{i+1:02d}</span><div class="lg"><img src="logos/{lg}.webp" alt="{E(n)} logo" loading="lazy"></div><b>{E(n)}</b><small>{E(d)}</small>{lk}</div>')
    body=storefront(p,'Leasing &amp; Tenants','Looking for a place to launch or relocate your business? We have spaces available in Kingdom Plaza, right in the heart of Jacksonville’s Westside.',
        facts=[('Westside','Heart of the community'),('177,000','Sq ft mall')],ctas=f'<a class="btn" href="{E(DOORLOOP)}" target="_blank" rel="noopener">{I["store"]}Apply to lease</a>'+callbtn(),win_label='Now leasing')
    body+=f'''<section class="sec"><div class="wrap"><div class="sh"><p class="kick"><span class="kd" style="background:{zc(p)};color:#fff">06</span>Store directory</p><h2>Meet your neighbors</h2><p class="lead">Retail merchants and community-centered businesses share one roof at Kingdom Plaza, from a bowling center and a soul food restaurant to salons, a barbershop and a preschool.</p></div>
<div class="tboard"><div class="tbh"><span>Kingdom Plaza · Tenant directory</span><span>★ You are here</span></div><div class="tgrid">{''.join(tc)}</div></div>
<figure class="ccard" style="--rot:-.6deg;margin:34px auto 0;max-width:640px"><div class="ch"><span>Guest comment card</span><span>Satisfied shopper</span></div><blockquote>“{E(SHOPPER)}”</blockquote><figcaption class="cl"><span><b>Satisfied shopper</b><small>Kingdom Plaza</small></span><span class="bx"><i>✓</i>Visit again</span></figcaption></figure></div></section>
<section class="sec dark on-dark" id="apply"><div class="wrap"><div class="sh"><p class="kick"><span class="kd" style="background:{zc(p)};color:#fff">✎</span>Applications</p><h2>Lease a space, or take the front window</h2><p class="lead">Apply for a suite online, or, if you’re already a tenant, apply for a turn in the mall’s front window display.</p></div>
<div class="apps">
<article class="app" data-r><span class="tn">Lease a space</span><h3>Rental application</h3><p>Start your lease application online. Questions first? Call Tenant Relations Manager Mr. Brent Brown at {PHONE}.</p><div class="ctas"><a class="btn" href="{E(DOORLOOP)}" target="_blank" rel="noopener">{I["store"]}Apply to lease</a><a class="btn call" href="tel:{TEL}">{I["phone"]}Call {PHONE}</a></div></article>
<article class="app" data-r style="--d:1"><span class="tn">For current tenants</span><h3>Front window display</h3><p>The front window display is a premium spot that catches shoppers’ eyes. Tenants take turns on a set schedule, with 30 days in the window for each approved tenant.</p>
<ul class="chk" style="--z:var(--gold)"><li>Open to tenants in good standing: current on rent and following lease terms</li><li>Apply at least 30 days ahead with a simple display plan</li><li>Professionally printed, brand-consistent signage only</li><li>Approved tenants hear back 15 days before their display period</li></ul>
<div class="ctas"><a class="btn" href="{FRONT_PDF}" target="_blank" rel="noopener">{I["mail"]}Front display application (PDF)</a></div></article>
</div>
<details class="rules"><summary>Front window display rules &amp; guidelines</summary><div class="rgrid">
<div><h4>Selection</h4><p>Mall management selects tenants on seasonal relevance (such as holiday themes), product appeal and uniqueness, the professionalism of the display proposal, and previous usage history to keep the rotation fair. Businesses that fit seasonal themes, special events or general shopper interest get priority.</p></div>
<div><h4>During your display</h4><p>Each tenant is allotted a 30-day period, then clears the display promptly for the next tenant. Keep the display clean and appealing, stable and secure, with nothing blocking pathways. Promotional signage must show clear expiration dates for any offers.</p></div>
<div><h4>Lighting &amp; promotions</h4><p>Standard display lighting is provided. Extra lighting or tech devices, such as digital screens, need prior approval. Displays may not promote offers that compete directly with mall-sponsored events or offers. Handwritten, homemade or low-quality signs are not permitted.</p></div>
<div><h4>Terms</h4><p>Approved display access can’t be transferred or swapped with other tenants. Tenants who don’t follow the guidelines lose display privileges for the following six months. Special event periods, like Black Friday and Christmas, may bring extra display opportunities, and tenants are notified ahead of time.</p></div>
<div><h4>Submit</h4><p>Complete the application and submit it to the mall management office at least 30 days in advance. Questions go to Director of Mall Operations Mrs. Sirena Thomas at <a href="mailto:sthomas@tphcdec.org">sthomas@tphcdec.org</a> or {PHONE}.</p></div>
</div></details></div></section>
<section class="sec marble" id="wish"><div class="wrap two"><div><p class="kick"><span class="kd" style="background:{zc(p)};color:#fff">✉</span>Storefront wish list</p><h2>Picture your name on the sign</h2><p class="lead">Tell us a little about your business and what you need. We’ll write the email, or just call {PHONE}.</p>
<ul class="chk" style="--z:var(--work)"><li>A Westside location in a mall the neighborhood already knows</li><li>Neighbors like King Pins, the Soul Food Bistro and The Venue bringing people through the doors</li><li>A front window display program that puts tenants in front of shoppers</li></ul></div>
<form class="panel" data-lease onsubmit="return false"><div class="fgrid"><label class="full">Business name<input class="inp" name="biz" type="text" autocomplete="organization"></label>
<label>Type of business<select class="inp" name="kind"><option>Retail shop</option><option>Food or drink</option><option>Beauty or barber</option><option>Office or services</option><option>Non-profit or ministry</option><option>Other</option></select></label>
<label>Looking for<select class="inp" name="space"><option>A suite or storefront</option><option>A front display space</option><option>Not sure yet</option></select></label>
<label>Timeline<select class="inp" name="when"><option>As soon as possible</option><option>In the next 3 months</option><option>Later this year</option><option>Just exploring</option></select></label>
<label>Your name<input class="inp" name="name" type="text" autocomplete="name"></label></div>
<div class="out" data-out aria-live="polite"></div><div class="ctas"><a class="btn" href="mailto:{EMAIL}" data-mail>{I['mail']}Email the leasing team</a>{callbtn()}</div></form></div></section>'''
    faqs=[('Are there spaces available at Kingdom Plaza?',f'Yes. Kingdom Plaza has spaces available for businesses looking to launch or relocate. Call {PHONE} for more information.'),
          ('Where is Kingdom Plaza?',f'In the heart of Jacksonville’s Westside at {ADDR}, in the Normandy Village community.'),
          ('How do I apply for a space?',f'Start the rental application online, or call Tenant Relations Manager Mr. Brent Brown at {PHONE}.'),
          ('How does the front window display work?','Tenants in good standing apply at least 30 days ahead with a simple display plan. Approved tenants get a 30-day turn in the front window and hear back 15 days before their display period.'),
          ('Who do I talk to about my lease?',f'Tenant Relations Manager Mr. Brent Brown, at {PHONE}. For mall operations, ask for Director of Mall Operations Mrs. Sirena Thomas.')]
    body+=faq_html(faqs)+related(p['slug'])+open_band('Your storefront is waiting','Launch or relocate your business in the heart of the Westside. Apply online or call the Plaza to talk about space.','NOW LEASING',(DOORLOOP,'Apply to lease',True))
    ld=[biz_ld(p,'LocalBusiness',{"name":"Kingdom Plaza Leasing","email":EMAIL}),faq_ld(faqs),crumbs([('Kingdom Plaza',''),('Leasing & Tenants','leasing.html')])]
    return ('Leasing & Tenants | Retail Space at Kingdom Plaza, Jacksonville','Lease retail or office space at Kingdom Plaza on Jacksonville’s Westside, the former Normandy Mall. See the tenant directory, apply to lease online and learn about the front window display program. Call (904) 394-0875.',ld,body)

def community():
    zz=('Community',ZC['gather'],'07','Gather',None,None,'people','Center court at Kingdom Plaza during a community day, with balloons and families walking the mall')
    progs=[('First Fridays','Every first Friday · 6–8 PM','Food trucks, a 50 ft gaming truck, free face painting and balloon creations, soul food from the Bistro, free line dance and Zumba with Temple Builders, karaoke with CarePlus, bowling at King Pins, a free 30-minute taekwondo class and business networking in Suite 22.','var(--mag)'),
           ('Job fairs','Hiring','Employers come to Kingdom Plaza to meet job seekers, from community job fairs to veterans job and resource fairs.','var(--sky)'),
           ('Free tax preparation','Tax season','Free income tax preparation at the Business Office, Suite 28, on Saturdays from 9:00 AM to 1:00 PM, early February into April. First come, first served.','var(--grow)'),
           ('Resumes for 21st Century Careers','Careers','Monthly job search strategy workshops, starting with resume writing: market yourself, build a winning resume and turn it into interviews.','var(--gold)'),
           ('Veterans job & resource fair','Veterans','Kingdom Plaza has hosted a Veterans Job and Resource Fair, connecting veterans with employers and resources.','var(--sky)'),
           ('Business networking','Owners','Networking nights where local business owners meet, share and grow together.','var(--work)'),
           ('Your event here','The Venue','Planning something for the community? The Venue seats up to 180 for dinner. Call the booking line at '+BOOK_PHONE+'.','var(--mag)')]
    tph=[('Back 2 School Bash','Students','An annual back-to-school day with school supplies, clothing and other essentials, including haircuts, hair styling and physicals.','var(--sky)'),
         ('Thanksgiving Giveaway','Families','Free turkey and the fixins’ for the community, in the Main Sanctuary.','var(--gold)'),
         ('Code R.E.D. financial workshops','Free','Free workshops on insurance and wills, and on investing current funds and unexpected windfalls, with a continental breakfast.','var(--grow)'),
         ('Caregiver workshop','Caregivers','A workshop for caregivers caring for seniors, presented by Community Hospice and Palliative Care.','var(--work)'),
         ('Generation NOW Vacation Bible School','Kids & teens','A week of Vacation Bible School: K5 through 4th grade in the mornings, 5th through 12th grade in the evenings.','var(--mag)'),
         ('Watch Night','New Year’s Eve','Bring in the New Year with a praise at the Main Sanctuary.','var(--sky)')]
    tl2=''.join(f'<div class="tile" data-r style="--z:{c}"><span class="tn">{k}</span><h3>{n}</h3><p>{d}</p></div>' for n,k,d,c in tph)
    tl=''.join(f'<div class="tile" style="--z:{c}"><span class="tn">{k}</span><h3>{n}</h3><p>{d}</p></div>' for n,k,d,c in progs)
    body=storefront(zz,'Community at the Plaza','Kingdom Plaza exists to empower, employ and impact the Normandy Village community. Through the year, the mall fills up with family nights, job fairs and workshops.',
        facts=[('Westside','Normandy Village'),('Since 2004','TPHCDEC')],ctas=callbtn()+f'<a class="btn ghost" href="{FB}" target="_blank" rel="noopener">{I["fb"]}See what’s next</a>',crumb='Community',win_label='Center court')
    body+=f'''<section class="sec"><div class="wrap"><div class="sh"><p class="kick"><span class="kd" style="background:{ZC['gather']};color:#fff">07</span>Community board</p><h2>Programs for the whole community</h2><p class="lead">Programs from The Potter’s House Community Development Empowering Center and the businesses under our roof. Follow Kingdom Plaza on Facebook for dates.</p></div>
<div class="cork"><div class="tiles">{tl}</div></div></div></section>
<section class="sec"><div class="wrap"><div class="sh"><p class="kick"><span class="kd" style="background:{ZC['gather']};color:#fff">✚</span>Across the street</p><h2>From The Potter’s House family</h2><p class="lead">The Potter’s House International Ministries, the church behind Kingdom Plaza, hosts community events at its home at 5119 Normandy Blvd. For details, call the church at (904) 695-0181.</p></div>
<div class="tiles">{tl2}</div></div></section>
<section class="sec marble"><div class="wrap two c"><figure class="photo" data-r><img src="img/center-court-1000.webp" alt="Families walking through center court at Kingdom Plaza on a community day" width="1000" height="667" loading="lazy"><figcaption>Center court on a community day</figcaption></figure>
<div><p class="kick"><span class="kd">♥</span>Our purpose</p><h2>Empower. Employ. Impact.</h2><p class="lead">Our purpose is to aid, educate and mentor disadvantaged individuals and families and point them towards a life of self-sufficiency, while providing goods and services to our community.</p>
<figure class="ccard" style="--rot:1deg;margin-top:10px"><div class="ch"><span>Guest comment card</span><span>Google review</span></div><blockquote>“{E(REVIEWS_Q[3][1])}”</blockquote><figcaption class="cl"><span><b>{E(REVIEWS_Q[3][0])}</b><small>Google review</small></span><span class="bx"><i>✓</i>Visit again</span></figcaption></figure></div></div></section>'''
    faqs=[('How do I find out about upcoming events?',f'Follow Kingdom Plaza on Facebook or call {PHONE}.'),('Are community events open to everyone?','Yes. Community events like First Fridays are open to the whole community.'),
          ('Who runs the community programs?','Kingdom Plaza is supported by The Potter’s House Community Development Empowering Center (TPHCDEC), a nonprofit founded in 2004.')]
    body+=faq_html(faqs)+open_band('See you at the Plaza','Family nights, job fairs and workshops happen right here on Lenox Avenue. Follow along on Facebook for what’s next.','TOGETHER',(FB,'Kingdom Plaza on Facebook',True))
    ld=[faq_ld(faqs),crumbs([('Kingdom Plaza',''),('Community','community.html')])]
    return ('Community Events & Programs | Kingdom Plaza, Jacksonville','First Fridays, job fairs, free tax preparation, resume workshops and business networking at Kingdom Plaza on Jacksonville’s Westside.',ld,body)
