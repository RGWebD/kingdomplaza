import os, shutil, re, json, sys
from core import *
import pages_home, pages_inner, pages_inner2, pages_inner3
ROOT=os.path.dirname(os.path.abspath(__file__)); SRC=ROOT+'/src'; OUT=ROOT+'/site'
if os.path.exists(OUT): shutil.rmtree(OUT)
os.makedirs(OUT)
for d in ('img','logos','brand','docs'): shutil.copytree(f'{SRC}/{d}',f'{OUT}/{d}')
shutil.copy(f'{SRC}/styles.css',OUT);shutil.copy(f'{SRC}/script.js',OUT)
pages=[]
def write(fn,title,desc,ld,body,cur='',home=False):
    html=head(title,desc,fn,ld,home=home)+'<body>'+header(cur)+'<main id="main">'+body+'</main>'+footer()
    open(f'{OUT}/{fn}','w').write(html);pages.append((fn,title,desc))
write('index.html','Kingdom Plaza | Community Mall on Jacksonville’s Westside (Former Normandy Mall)','Kingdom Plaza, the former Normandy Mall at 5310 Lenox Ave, Jacksonville: King Pins Bowling, The Potter’s House Soul Food Bistro, Temple Builders fitness, event venues, a business center and shops. Mall hours 10 AM–8 PM. Call (904) 394-0875.',[TPH],pages_home.home(),home=True)
for fn,f in [('king-pins-bowling.html',pages_inner.kingpins),('soul-food-bistro.html',pages_inner.bistro),('fitness.html',pages_inner.fitness),('event-venues.html',pages_inner.venues),
             ('business-center.html',pages_inner2.bizcenter),('leasing.html',pages_inner2.leasing),('community.html',pages_inner2.community),('about.html',pages_inner3.about),('visit.html',pages_inner3.visit)]:
    t,d,ld,b=f();write(fn,t,d,ld,b,cur=fn[:-5])
# 404 with absolute paths
A='/kingdomplaza/'
nf=head('Page not found | Kingdom Plaza','This page is not in the Kingdom Plaza directory.','404.html',absb=A)+'<body>'+header('',absb=A)+'<main id="main">'+pages_inner3.notfound()+'</main>'+footer(absb=A)
nf=nf.replace('<meta name="viewport"','<meta name="robots" content="noindex"><meta name="viewport"')
open(f'{OUT}/404.html','w').write(nf)
# sitemap, robots, llms
sm=''.join(f'<url><loc>{BASE}{"" if fn=="index.html" else fn}</loc><changefreq>monthly</changefreq><priority>{"1.0" if fn=="index.html" else "0.8"}</priority></url>' for fn,_,_ in pages)
open(f'{OUT}/sitemap.xml','w').write(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{sm}</urlset>')
open(f'{OUT}/robots.txt','w').write(f'User-agent: *\nAllow: /\n\nSitemap: {BASE}sitemap.xml\n')
ll=f"""# Kingdom Plaza

> Kingdom Plaza (Kingdom Plaza Mall), formerly Normandy Mall, is a community mall at {ADDR}, in the Normandy Village area of Jacksonville's Westside. It is a coming together of retail merchants and community-centered businesses offering family entertainment, Southern cuisine and personal growth resources, supported by the nonprofit The Potter's House Community Development Empowering Center (TPHCDEC).

- Address: {ADDR}
- Main phone: {PHONE}
- Event booking: {BOOK_PHONE}, {EVENTS_EMAIL}
- Email: {EMAIL}
- Mall hours: {HOURS} (individual businesses may vary)
- Google rating: {RATING} from {REVIEWS} reviews
- Accessibility: wheelchair accessible entrance
- Facebook: {FB}

## Inside the Plaza
- King Pins Bowling Center (opened 2007): 20 professional regulation lanes, large-screen TVs, arcade games, pro shop, leagues, birthday parties, youth lock-ins, school and non-profit events. {BASE}king-pins-bowling.html
- The Potter's House Soul Food Bistro: Southern-style home cooking, senior meal discounts, non-profit catering discounts, event catering, culinary internships. {BASE}soul-food-bistro.html
- Temple Builders: fitness center in Suite 27. {BASE}fitness.html
- The Venue and Regency Room: 2,600 sq ft banquet hall with stage and A/V, up to 180 banquet or 200 theater seating; tables, chairs, setup time and staff included; Soul Food Bistro catering (custom catering menu; outside catering with prior approval). Rates: The Venue $1,465 for 4 hours, additional hours $250/hr plus a $215 admin fee; Regency Room $1,265 for 4 hours, additional hours $200/hr plus a $215 admin fee. 4-hour rates include a refundable $250 damage deposit. 50% of the base rental rate is required and non-refundable to book; balance due no later than 30 days before the event. Request a date: {VENUE_REQ}. {BASE}event-venues.html
- Business Center (Business Office, Suite 28; manager Mrs. Pennie Williams): jobs and career information, job fairs, resume workshops, free tax preparation on Saturdays 9 AM-1 PM, February to April. {BASE}business-center.html
- Leasing and tenants: retail and office space available; online lease application {DOORLOOP}; front window display program for tenants ({BASE}{FRONT_PDF}). Tenants: {'; '.join(t[1] for t in TENANTS)}. {BASE}leasing.html

## Management
{chr(10).join(f'- {t}: {n}, {ph}' for m,n,t,ph,tl,em in STAFF)}
- TPHCDEC: Bishop Vaughn McLaughlin (CEO), Lady Narlene McLaughlin (COO)
- Fax: {FAX}

## More
- Community programs: {BASE}community.html
- About and history (Normandy Mall opened 1963; purchased by The Potter's House International Ministries in 2002; renovated 2003-2006): {BASE}about.html
- Visit, hours and contact: {BASE}visit.html
"""
open(f'{OUT}/llms.txt','w').write(ll)
open(f'{OUT}/.nojekyll','w').write('')
# OG image
from PIL import Image, ImageDraw, ImageFont
im=Image.open(f'{SRC}/img/facade-1200.webp').convert('RGB').resize((1200,800)).crop((0,90,1200,720))
ov=Image.new('RGBA',im.size,(0,0,0,0));d=ImageDraw.Draw(ov);d.rectangle((0,430,1200,630),fill=(20,33,61,235))
im=Image.alpha_composite(im.convert('RGBA'),ov)
import cairosvg,io
lg=Image.open(io.BytesIO(cairosvg.svg2png(url=f'{SRC}/brand/logo-light.svg',output_width=560))).convert('RGBA')
im.alpha_composite(lg,(50,460))
f=ImageFont.truetype('/workspace/kingdomplaza-work/fonts/dmmono.ttf',28)
d=ImageDraw.Draw(im);d.text((680,500),'EAT · WORK · PLAY',font=f,fill=(242,182,50));d.text((680,548),'5310 Lenox Ave · Jacksonville',font=f,fill=(230,235,247))
im.convert('RGB').save(f'{OUT}/img/og.jpg',quality=86)
# generator copy (no qa)
G=f'{OUT}/_generator';os.makedirs(G)
for fn in ('build.py','core.py','data.py','pages_home.py','pages_inner.py','pages_inner2.py','pages_inner3.py','logo.py'): shutil.copy(f'{ROOT}/{fn}',G)
print('built',len(pages)+1,'pages')
