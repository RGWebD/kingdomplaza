from core import *
STOPS=[  # key, page slug, label on map, rect, door, zone, panel img/logo/icon, name, short, keywords
 ('01','king-pins-bowling','BOWLING',(24,24,204,150),(126,174),'play',('img','lanes'),'King Pins Bowling','Twenty professional regulation lanes, big-screen TVs, arcade games and a pro shop. Open to the whole community since 2007.','bowling bowl lanes arcade league party birthday lock-in pro shop king pins games'),
 ('02','soul-food-bistro','BISTRO',(238,24,150,150),(313,174),'eat',('logo','bistro'),"The Potter's House Soul Food Bistro",'Southern-style home cooking in a pleasant, family environment, plus catering for events.','food eat soul southern lunch dinner restaurant catering bistro senior discount'),
 ('03','fitness','FITNESS',(398,24,218,150),(507,174),'grow',('img','temple-builders'),'Temple Builders Fitness','A fitness center that fosters disciplined, healthy lifestyles for body, spirit and mind.','gym fitness workout exercise health temple builders zumba'),
 ('04','event-venues','THE VENUE',(24,250,204,146),(126,250),'gather',('logo','thevenue'),'The Venue & Regency Room','A 2,600 sq ft banquet hall with a stage and A/V. Up to 180 guests for dinner or 200 theater-style. Four-hour rentals from $1,265.','venue event rent rental banquet hall party wedding meeting regency room stage'),
 ('05','business-center','BUSINESS CTR',(404,250,108,146),(458,250),'work',('icon','brief'),'The Business Center','Jobs and career information, resume workshops, job fairs and free tax preparation in season.','jobs career work resume job fair tax business center employment'),
 ('06','leasing','LEASING',(522,250,94,146),(569,250),'work',('img','kp-banner'),'Leasing & Tenants','Launch or relocate your business in the heart of the Westside, and meet the shops already here.','lease leasing space suite store tenant rent shop business'),
 ('07','community','CENTER COURT',(238,250,156,110),(316,250),'gather',('img','center-court'),'Community at the Plaza','First Fridays, job fairs and workshops bring the Westside together under one roof.','community events first fridays workshop giveaway fair'),
]
def kiosk():
    units=[];tabs=[];pans=[]
    for i,(k,slug,lab,(x,y,w,h),(dx,dy),zone,(kind,src),name,short,kw) in enumerate(STOPS):
        z=ZC[zone];cx=x+w/2;cy=y+h/2
        lines=lab.split(' ') if w<120 else [lab]
        lt=''.join(f'<text class="ulabel" x="{cx}" y="{cy+22+j*17}">{t}</text>' for j,t in enumerate(lines))
        units.append(f'<g class="u" data-k="{k}" style="--z:{z}"><rect class="unit" x="{x}" y="{y}" width="{w}" height="{h}" rx="10"/><g class="num"><circle cx="{cx}" cy="{cy-12}" r="15"/><text x="{cx}" y="{cy-12}">{k}</text></g>{lt}</g>')
        sel='true' if i==0 else 'false'
        tabs.append(f'<button class="k-tab" role="tab" id="kt{k}" aria-controls="kp{k}" aria-selected="{sel}" tabindex="{0 if i==0 else -1}" data-k="{k}" data-door="{dx},{dy}" data-kw="{E(kw+" "+name.lower())}" style="--z:{z}"><span class="k" aria-hidden="true">{k}</span>{E(name.replace("The Potter&#x27;s House ","").replace("The Potter\'s House ",""))}</button>')
        if kind=='img':
            im=f'<div class="k-img"><img class="ph" src="img/{src}-1000.webp" alt="{E(name)} at Kingdom Plaza" loading="{"eager" if i==0 else "lazy"}" width="1000" height="625">'
        elif kind=='logo':
            im=f'<div class="k-img logo"><img src="logos/{src}.webp" alt="{E(name)} logo" loading="lazy">'
        else:
            im=f'<div class="k-img logo"><span style="width:30%;color:var(--navy);display:block;position:relative;z-index:1">{I[src]}</span>'
        im+=f'<span class="chip"><i></i>{ZONES[zone][0]} · {k}</span></div>'
        pans.append(f'<div class="k-pan" role="tabpanel" id="kp{k}" aria-labelledby="kt{k}" style="--z:{z}"{"" if i==0 else " hidden"}>{im}<div class="k-txt"><h3>{E(name)}</h3><p>{E(short)}</p><a href="{slug}.html">Walk this way {I["arrow"]}</a></div></div>')
    svg=f'''<svg class="k-map" viewBox="0 0 640 440" role="img" aria-labelledby="kmt"><title id="kmt">Kingdom Plaza directory: bowling, bistro and fitness along the top, The Venue, center court, the Business Center and leasing along the bottom, with the main entrance in the middle.</title>
<defs><pattern id="tiles" width="20" height="20" patternUnits="userSpaceOnUse"><rect width="20" height="20" fill="#f4ead8"/><path d="M0 0h20v20" fill="none" stroke="#e5d6bb" stroke-width="1"/></pattern></defs>
<path class="bld" d="M10 10h620v400H350v-6h-60v6H10z"/><rect class="floor" x="14" y="178" width="612" height="68"/><rect class="floor" x="290" y="246" width="60" height="160"/>
{''.join(units)}
<path class="rt" id="kroute" d="M320 420"/>
<text class="door" x="320" y="214">MAIN CORRIDOR</text>
<g class="yah" transform="translate(320 418)"><circle class="pg" r="12" cx="0" cy="0"/><polygon points="0,-13 3.8,-4.2 13,-4.2 5.6,1.6 8.4,11 0,5.5 -8.4,11 -5.6,1.6 -13,-4.2 -3.8,-4.2"/></g>
<text class="door" x="470" y="430" style="fill:var(--magd)">★ YOU ARE HERE · LENOX AVE ENTRANCE</text>
</svg>'''
    return f'''<section class="sec dir-sec" id="directory" aria-labelledby="dir-h"><div class="wrap">
<div class="sh c"><p class="kick"><span class="kd">★</span>Mall directory</p><h2 id="dir-h">Find your stop</h2><p class="lead">Bowling, soul food, a workout, a banquet hall and career help, all under one roof. Pick a stop or search the directory.</p></div>
<div class="kiosk" data-kiosk><div class="k-head"><span class="t"><img src="brand/emblem-light.svg" alt="" width="34" height="34">Kingdom Plaza directory</span><span class="s"><i></i>Mall hours {HOURS}</span></div>
<div class="k-body"><div class="k-screen">{svg}<div class="k-legend" aria-hidden="true">{"".join(f'<span style="--z:{c}"><i></i>{n}</span>' for n,c in ZONES.values())}</div></div>
<div class="k-side"><label class="k-search"><span class="sr">Search the directory</span>{I["search"]}<input type="search" placeholder="Try bowling, food, jobs, lease…" autocomplete="off" data-ksearch></label>
<div class="k-list" role="tablist" aria-label="Directory stops">{''.join(tabs)}</div>
<div class="k-disp" aria-live="polite">{''.join(pans)}</div></div></div>
<div class="k-foot"><span>Eat · Work · Play</span><span>Questions? <a href="tel:{TEL}">{PHONE}</a></span></div></div></div></section>'''

def flaps():
    items=[('1963','Normandy Mall opens','Jacksonville’s first indoor mall'),('177,000','Square feet renewed','The 2006 renovation'),('20','Bowling lanes','King Pins, since 2007'),('180','Seated banquet guests','The Venue, 2,600 sq ft'),('4.6','Google rating',f'From {REVIEWS} reviews')]
    out=[]
    for i,(v,l,u) in enumerate(items):
        cells=''.join(f'<span class="fl{" p" if not c.isdigit() else ""}" data-v="{c}">{c}</span>' for c in v)
        out.append(f'<div class="flapc" data-r style="--d:{i}"><div class="lab">{l}</div><div class="fl-row" data-flap aria-hidden="true">{cells}</div><span class="sr">{v} {l}</span><div class="u">{u}</div></div>')
    return f'''<section class="sec ceiling board-sec on-dark" aria-labelledby="fl-h"><div class="wrap"><div class="sh"><p class="kick"><span class="kd">i</span>Plaza information board</p><h2 id="fl-h">A Westside landmark, by the numbers</h2></div><div class="flaps">{''.join(out)}</div></div></section>'''

def seatmap(idp='sm'):
    # banquet: 18 round tables x 10 seats; theater: 10 rows x 20 seats
    import math
    tb=[];bs=[];ts=[]
    cols=6;rows=3
    for r in range(rows):
        for c in range(cols):
            cx=40+c*48;cy=78+r*42
            tb.append(f'<circle class="tb" cx="{cx}" cy="{cy}" r="9"/>')
            for s in range(10):
                a=s/10*2*math.pi
                bs.append(f'<circle class="seat b" cx="{cx+14*math.cos(a):.1f}" cy="{cy+14*math.sin(a):.1f}" r="2.6"/>')
    for r in range(10):
        for c in range(20):
            x=26+c*13.6+(7 if c>=10 else 0);y=68+r*11.5
            ts.append(f'<circle class="seat t off" cx="{x:.1f}" cy="{y:.1f}" r="3.2"/>')
    return f'''<div class="seatmap" data-seatmap><div class="sm-top"><div class="seg" role="group" aria-label="Room setup"><button type="button" aria-pressed="true" data-set="b">Banquet</button><button type="button" aria-pressed="false" data-set="t">Theater</button></div>
<div class="sm-count" aria-live="polite"><b data-count>180</b><span data-clab>guests seated at tables</span></div></div>
<div class="sm-stage"><svg viewBox="0 0 320 200" role="img" aria-label="Illustrated seating plan for The Venue: up to 180 guests banquet-style or 200 theater-style"><rect class="stage" x="80" y="10" width="160" height="34" rx="6"/><text class="stage-t" x="160" y="31">STAGE · A/V</text><g data-tables>{''.join(tb)}</g>{''.join(bs)}{''.join(ts)}</svg></div>
<p class="sm-note">Tables and chairs are included with every rental, along with two complimentary hours for setup and breakdown.</p></div>'''

def home():
    p=lambda s:[x for x in PAGES if x['slug']==s][0]
    hero=f'''<section class="hero marble"><div class="wrap">
<div><p class="hk"><span class="dia"></span>Formerly Normandy Mall<span class="dia"></span>Jacksonville’s Westside</p>
<h1><span class="sr">Kingdom Plaza, the former Normandy Mall: a community mall on Jacksonville’s Westside with bowling, soul food, fitness, event venues and a business center under one roof.</span>
<span class="signs" aria-hidden="true"><span class="sign" style="--c:#f2b632"><span class="w">EAT.</span><span class="z">Soul Food Bistro</span></span><span class="sign" style="--c:#b9a6ff"><span class="w">WORK.</span><span class="z">Business Center · Leasing</span></span><span class="sign" style="--c:#5cc8e6"><span class="w">PLAY.</span><span class="z">King Pins · The Venue</span></span></span></h1>
<p class="lead">Kingdom Plaza is a coming together of retail merchants and community-centered businesses: family entertainment, fine Southern cuisine and personal growth resources, right on Lenox Avenue.</p>
<div class="ctas"><a class="btn call" href="tel:{TEL}">{I['phone']}Call {PHONE}</a><a class="btn" href="#directory">{I['search']}Find a store</a><a class="btn ghost" href="{MAPS_DIR}" target="_blank" rel="noopener">{I['pin']}Directions</a></div>
<div class="trust"><div class="plate"><span class="pi">{I['clock']}</span><span><b>Mall hours {HOURS}</b><small>Individual businesses may vary</small></span></div>
<div class="plate"><span class="pi">{I['star']}</span><span><b>{RATING} {stars(RATING)}</b><small>{REVIEWS} Google reviews</small></span></div></div></div>
<div class="hshot"><div class="hdia harl" aria-hidden="true"></div><div class="hdia b harl" aria-hidden="true"></div><div class="hframe"><img src="img/facade-1200.webp" srcset="img/facade-1200.webp 1200w, img/facade-2400.webp 2400w, img/facade-700.webp 700w" sizes="(max-width:900px) 92vw, 560px" alt="The Kingdom Plaza entrance on Lenox Avenue, with its blue sign and gold crown" width="1200" height="800" fetchpriority="high">
<span class="yah-pin" style="--x:50%;--y:93%"><span class="lbl">You are here</span><span class="st"></span><span class="ping"></span></span><span class="hcap">5310 Lenox Ave · Main entrance</span></div></div>
</div></section>'''
    words=['Bowling','Soul food','Fitness','Banquet hall','Job fairs','Leasing','First Fridays','Pro shop','Catering','Arcade','Workshops','Community']
    tick=f'<div class="tick" aria-hidden="true"><div class="tt">{"".join(f"<span>{w} ✦</span>" for w in words*2)}</div></div>'
    roof=[('bowl','play','Family entertainment','Twenty lanes, an arcade and a pro shop at King Pins, plus a banquet hall for life’s big days.'),
          ('fork','eat','Fine Southern cuisine','Good Southern-style home cooking at The Potter’s House Soul Food Bistro, in a pleasant family setting.'),
          ('grow','grow','Personal growth','Temple Builders fitness, workshops and programs that help families improve their quality of life.'),
          ('brief','work','Jobs & opportunity','Employment opportunities through TPHCDEC’s businesses, the Business Center and job fairs.')]
    rf=''.join(f'<div class="pict" data-r style="--d:{i};--z:{ZC[z]}"><div class="ic">{I[ic]}</div><h3>{t}</h3><p>{d}</p></div>' for i,(ic,z,t,d) in enumerate(roof))
    roofsec=f'<section class="sec marble" aria-labelledby="rf-h"><div class="wrap"><div class="sh"><p class="kick"><span class="kd">⌂</span>Under one roof</p><h2 id="rf-h">One stop for the whole Westside</h2><p class="lead">The mall offers family entertainment, fine Southern cuisine and personal growth resources, and through its businesses it creates jobs for neighbors.</p></div><div class="roof">{rf}</div></div></section>'
    host=f'''<section class="sec" aria-labelledby="ho-h"><div class="wrap host"><div><p class="kick"><span class="kd" style="background:{ZC['gather']};color:#fff">04</span>Gather · The Venue</p><h2 id="ho-h">Host it at the Plaza</h2><p class="lead">The Venue is a 2,600 square foot banquet hall with a stage and an audio/visual system. Seat 180 for dinner or 200 theater-style, with catering by the Soul Food Bistro. The Venue rents for $1,465 and the Regency Room for $1,265, each for four hours.</p>
<div class="ctas"><a class="btn mag" href="event-venues.html#plan">{I['cal']}Plan your event</a><a class="btn ghost" href="tel:{BOOK_TEL}">{I['phone']}Booking line {BOOK_PHONE}</a></div></div>{seatmap()}</div></section>'''
    rev=f'''<section class="sec marble" aria-labelledby="rv-h"><div class="wrap"><div class="sh c"><p class="kick"><span class="kd">✓</span>Guest services</p><h2 id="rv-h">Notes from the comment box</h2></div>
<div class="revsum"><span class="big">{RATING}</span>{stars(RATING)}<span>{REVIEWS} Google reviews</span></div><div class="cards">{ccards([REVIEWS_Q[0],REVIEWS_Q[2],REVIEWS_Q[4]])}</div></div></section>'''
    hs=[HISTORY[0],HISTORY[2],HISTORY[3],HISTORY[7]]
    st=''.join(f'<div class="step"><div class="yr"><span></span></div><div class="bd"><span class="y">{y}</span><h3>{t}</h3><p>{d}</p></div></div>' for y,t,d in hs)
    esc=f'''<section class="sec" aria-labelledby="es-h"><div class="wrap"><div class="sh c"><p class="kick"><span class="kd">↑</span>Going up</p><h2 id="es-h">From Normandy Mall to Kingdom Plaza</h2><p class="lead">Jacksonville’s first indoor mall sat empty for a decade. Then The Potter’s House brought it back to life for the community.</p></div>
<div class="esc" data-esc>{st}</div><p style="text-align:center;margin-top:30px"><a class="btn" href="about.html">The whole story {I['arrow']}</a></p></div></section>'''
    intro=f'''<div class="doors" hidden aria-hidden="true" data-intro><div class="lights">{''.join(f'<i style="--i:{i}"></i>' for i in range(6))}</div>
<div class="mark"><img src="brand/logo-light.svg" alt="" width="450" height="124"><span>Come on in</span></div>
<div class="pane l"><em>Welcome</em><b></b></div><div class="pane r"><em>Come in</em><b></b></div><button class="skp" type="button" tabindex="-1">Skip ›</button></div>'''
    body=intro+hero+tick+kiosk()+roofsec+flaps()+host+rev+esc+open_band('The doors are open','Bowl a few frames, grab a plate of soul food and see what’s new at the Plaza. We’d love to see you.')
    faqs=[]
    return body
