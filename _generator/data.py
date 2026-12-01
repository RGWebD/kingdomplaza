# Kingdom Plaza: all facts here are sourced in /workspace/lead-qvgq/notes.md
NAME="Kingdom Plaza"
BASE="https://rgwebd.github.io/kingdomplaza/"
PHONE="(904) 394-0875"; TEL="+19043940875"
BOOK_PHONE="(904) 929-7063"; BOOK_TEL="+19049297063"
FAX="(904) 394-0876"
EMAIL="contact@tphcdec.org"; EVENTS_EMAIL="events@tphcdec.org"
STREET="5310 Lenox Avenue"; CITY="Jacksonville"; REGION="FL"; ZIP="32205"
ADDR=f"{STREET}, {CITY}, {REGION} {ZIP}"
LAT=30.3111518; LNG=-81.7354124
MAPS_DIR="https://www.google.com/maps/dir/?api=1&destination=Kingdom+Plaza,+5310+Lenox+Ave,+Jacksonville,+FL+32205"
MAPS_EMBED=f"https://maps.google.com/maps?q={LAT},{LNG}&z=16&output=embed"
FB="https://www.facebook.com/kingdomplazajax/"
RATING=4.6; REVIEWS=37
HOURS="10 AM – 8 PM"

# zones: colour keys on the directory
ZONES={'play':('Play','#5cc8e6'),'eat':('Eat','#f2b632'),'grow':('Grow','#3fb68b'),'gather':('Gather','#d63c7c'),'work':('Work','#8b6cf0')}

# Directory stops / pages (key, slug, name, zone, short, image or logo)
PAGES=[
 dict(key='01',slug='king-pins-bowling',name='King Pins Bowling',zone='play',nav='King Pins Bowling',
      short='Twenty professional regulation lanes, arcade games and a pro shop. Open to the whole community since 2007.',
      img='lanes',logo='kingpins',alt='Glowing lanes under the Welcome to King Pins sign'),
 dict(key='02',slug='soul-food-bistro',name="The Potter's House Soul Food Bistro",zone='eat',nav='Soul Food Bistro',
      short='Good Southern-style home cooking in a pleasant family setting, with catering for your event.',
      img=None,logo='bistro',alt="The Potter's House Soul Food Bistro logo"),
 dict(key='03',slug='fitness',name='Temple Builders Fitness',zone='grow',nav='Temple Builders Fitness',
      short='A fitness center for disciplined, healthy living: body, spirit and mind.',
      img='temple-builders',logo='templebuilders',alt='The Physically Fit Temple Builders sign over the gym entrance'),
 dict(key='04',slug='event-venues',name='The Venue & Regency Room',zone='gather',nav='Event Venues',
      short='A 2,600 sq ft banquet hall with a stage and A/V, plus the Regency Room. Seats up to 180 for dinner.',
      img=None,logo='thevenue',alt='The Venue at Kingdom Plaza Mall logo'),
 dict(key='05',slug='business-center',name='The Business Center',zone='work',nav='Business Center',
      short='Jobs and career information, job fairs, resume workshops and free tax preparation in season.',
      img=None,logo=None,alt='Business Center'),
 dict(key='06',slug='leasing',name='Leasing & Tenants',zone='work',nav='Leasing & Tenants',
      short='Launch or relocate your business in the heart of the Westside. Meet the shops already here.',
      img='kp-banner',logo=None,alt='A Kingdom Plaza KP banner hanging inside the mall'),
]
OTHER=[('community','Community'),('about','About'),('visit','Visit')]

TENANTS=[
 ('kingpins','King Pins Bowling Center','Bowling, arcade & pro shop',[('See King Pins','king-pins-bowling.html')]),
 ('bistro',"The Potter's House Soul Food Bistro",'Southern home cooking & catering',[('Website','https://www.thesoulfoodbistro.com/'),('Details','soul-food-bistro.html')]),
 ('templebuilders','Temple Builders','Fitness center · Suite 27',[('Website','http://gettemplefit.com'),('Details','fitness.html')]),
 ('thevenue','The Venue at Kingdom Plaza Mall','Banquet & event hall',[('Request a date','https://bit.ly/kpvenue'),('Rates','event-venues.html#rates')]),
 ('langslittlelambs',"Lang's Little Lambs Preschool",'Preschool',[('Email','mailto:kid003natasha@yahoo.com?subject=Lang%27s%20Little%20Lambs')]),
 ('slickexperience','The Slick Experience','Barbershop · clean, cut, sharp',[]),
 ('rounddawaygirlz',"Round Da Way Girlz",'Lashes & beauty',[('Facebook','https://www.facebook.com/rounddawaygirlz/')]),
 ('lechezluxe',"Le'Chez Luxe Beauty Salon",'Beauty salon',[('Book online','https://squareup.com/appointments/book/7r39c2uvuq6lz2/L5NAHWKN4CRNQ/services')]),
 ('tellison','T Ellison Fashion House','Fashion',[('Shop online','https://tellisonfashionhouse.com/')]),
 ('highmark','The Highmark Group, LLC','Management consulting & coworking',[('Coworking space','https://teamhighmark.com/coworking-space')]),
 ('vetsuccess','VetSuccess101','Medical consulting',[('Website','https://vetsuccess101.com')]),
 ('wealthwatchers','Wealth Watchers','Building wealth for future generations',[('Website','https://wealthwatchersfl.com')]),
 ('careplus','CarePlus Health Plans','Health plans',[('Website','https://www.careplushealthplans.com/')]),
 ('cureviolence','Cure Violence Jacksonville','Westside MVP Team',[('Facebook','https://www.facebook.com/westsidemvpteam/about')]),
 ('nedori','Nedori Photography','Photography',[('Portfolio','http://nedori.zenfolio.com')]),
 ('diversityplus','Diversity Plus','Shop',[('Shop online','http://diversityplus.weebly.com/shop.html')]),
]

STAFF=[
 ('ST','Mrs. Sirena Thomas','Director of Mall Operations','(904) 394-0875','+19043940875','sthomas@tphcdec.org'),
 ('BB','Mr. Brent Brown','Tenant Relations Manager','(904) 394-0875','+19043940875',None),
 ('PW','Mrs. Pennie Williams','Business Center Manager','(904) 394-0875','+19043940875',None),
 ('AM','Mr. Al Merrick','Director of Finance','(904) 695-0181','+19046950181',None),
]
DOORLOOP="https://app.doorloop.com/tenant-portal/rental-application/auth?companyId=66b6242d90e7caa440c6d1c5&propertyId=66be2c06aaa03ae0ac616d32&source=UnitLink&unitId=66be2c07aaa03ae0ac6170fd"
FRONT_PDF="docs/front-display-application.pdf"
VENUE_REQ="https://bit.ly/kpvenue"
SHOPPER="Kingdom Plaza Mall is a special part of the West Side community of Jacksonville. They meet so many needs under one roof."

REVIEWS_Q=[
 ('Gloriusq q','I absolutely love this place!! Very clean, calm and a great place for your family to come and just have fun!! Great food and an awesome staff!'),
 ('Alexis Holton','Our organization rented Suite 10 out for the day and we had the BEST experience. The staff were amazing (shout out to Ms. Pennie)! We were able to utilize the space to fit our needs…'),
 ('Dean McKinnon','Professional staff and friendly environment!'),
 ('Aaron Werner','Best people and their GED classes are great'),
 ('clausell smith','Excellent staff Very Helpful Very friendly Staff.'),
 ('Deborah Hayes','It was very clean and nice .'),
 ('Glen Banville','Amazing church and plaza'),
]

HISTORY=[
 ('1963','Normandy Mall opens','Jacksonville\u2019s first indoor shopping mall, home to retailers like Montgomery Ward and Woolco.'),
 ('Late 1980s','Quieter years','Newer malls such as Regency Square and Orange Park Mall drew shoppers to the East and South sides.'),
 ('1992','The last store closes','The property sat vacant for more than ten years.'),
 ('2002','A new owner','In November 2002, The Potter\u2019s House International Ministries purchased the shopping complex.'),
 ('2003','A sanctuary','In November 2003, part of the property became the church\u2019s sanctuary.'),
 ('2005','Phase two','An 800-seat children\u2019s church, a coffee shop and teen caf\u00e9, a recording studio, a lecture hall, a wedding chapel, conference rooms, offices and a bookstore.'),
 ('2006','The mall reborn','Renovations began on the remaining 177,000 square feet, today Kingdom Plaza.'),
 ('2007','King Pins opens','The bowling center opens its doors, and Kingdom Plaza starts serving the Westside.'),
]

GOALS=[
 'Expand educational, employment, and other economic empowerment opportunities for residents of the local and surrounding communities',
 'Preserve the heritage of the community and its residents',
 'Aid, service, and develop people to reach their fullest potential by providing social services and promoting educational success',
 'Promote positive redevelopment of families, youth, and the elderly within our community',
 'Provide services and programs that will encourage and enhance the livelihood of individuals and families',
 'Establish, assist with, and provide affordable housing opportunities to individuals and families with low to moderate incomes',
]
