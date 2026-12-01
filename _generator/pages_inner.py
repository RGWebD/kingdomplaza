from core import *
from pages_home import seatmap
def P(s): return [x for x in PAGES if x['slug']==s][0]
def callbtn(label=None,cls='call'): return f'<a class="btn {cls}" href="tel:{TEL}">{I["phone"]}{label or "Call "+PHONE}</a>'
def biz_ld(p,typ,extra=None):
    o={"@context":"https://schema.org","@type":typ,"@id":BASE+p['slug']+".html#biz","name":p['name'],"description":p['short'],"url":BASE+p['slug']+".html","address":ADDR_O,"geo":GEO,"telephone":"+1-904-394-0875","containedInPlace":PLAZA_REF}
    if extra:o.update(extra)
    return o

def kingpins():
    p=P('king-pins-bowling')
    tabs=[('birthday','Birthday parties','Celebrate on the lanes','King Pins is available for birthday parties, with twenty lanes, big-screen TVs and arcade games, so there’s something for every guest.'),
          ('lockin','Youth lock-ins','Lock-ins for youth groups','The center is available for youth group lock-ins: a safe, exciting place to spend the night bowling with friends.'),
          ('league','Leagues & social groups','Competitive play','Bowling leagues and social groups can meet at King Pins for competitive play.'),
          ('school','Schools & non-profits','Special events for your group','Youth groups, schools and other non-profit organizations can book special events at King Pins.'),
          ('rally','Rallies & celebrations','Big nights out','King Pins hosts rallies and celebrations. Bring the whole crew.')]
    tb=''.join(f'<button type="button" role="tab" id="lt-{k}" aria-controls="lp-{k}" aria-selected="{"true" if i==0 else "false"}" tabindex="{0 if i==0 else -1}">{n}</button>' for i,(k,n,h,d) in enumerate(tabs))
    pn=''.join(f'<div class="lane-p" role="tabpanel" id="lp-{k}" aria-labelledby="lt-{k}"{"" if i==0 else " hidden"}><h3>{h}</h3><p>{d}</p><a class="btn call sm" href="tel:{TEL}">{I["phone"]}Call about {n.lower()}</a></div>' for i,(k,n,h,d) in enumerate(tabs))
    pins=''.join(f'<span class="pin" style="left:{x}px;top:{y}px;--tx:{tx}px;--ty:{ty}px;--tr:{tr}deg"></span>' for x,y,tx,ty,tr in [(70,40,30,-20,80),(54,26,20,-40,-70),(54,54,26,30,90),(38,12,10,-50,-110),(38,40,22,8,120),(38,68,16,40,-80),(22,0,6,-46,60),(22,26,14,-18,-140),(22,52,12,22,100),(22,78,8,40,-60)])
    body=storefront(p,'King Pins Bowling Center','Twenty professional regulation lanes, big-screen TVs, arcade games and a pro shop. A safe and exciting place for Jacksonville families to have a great time, since 2007.',
        facts=[('20','Professional lanes'),('2007','Opened its doors'),('Pro shop','Balls, shoes & apparel')],
        ctas=callbtn()+f'<a class="btn ghost" href="#party">{I["cal"]}Plan a party</a>',win_label='Welcome to King Pins')
    body+=f'''<section class="sec"><div class="wrap two"><div class="prose"><p class="kick"><span class="kd" style="background:{zc(p)}">01</span>How it started</p><h2>Born from a memory of Memphis</h2>
<p class="big">When Bishop Vaughn and Lady Narlene McLaughlin were given the vision for Kingdom Plaza, they prayed about how to use part of the property to provide wholesome entertainment for families.</p>
<p>A movie theater and an amphitheater were both on the table. Then Lady Narlene remembered a bowling alley in her hometown of Memphis, Tennessee, a safe haven for her and other teenagers growing up. They stayed off the street and out of trouble by spending their time bowling.</p>
<p>From that fond memory, the vision for King Pins Bowling Center was born. It opened its doors in 2007 with one goal: to serve the city of Jacksonville by providing a safe and exciting environment where you can be entertained and enjoy a great time.</p></div>
<figure class="photo lgf" data-r style="--z:var(--sky)"><div class="lgw"><img src="logos/kingpins.webp" alt="King Pins Bowling Center logo" width="560" height="560" loading="lazy"></div><figcaption>King Pins Bowling Center · since 2007</figcaption></figure></div></section>
<section class="sec dark on-dark" id="party"><div class="wrap two c"><div><p class="kick"><span class="kd">★</span>Pick your party</p><h2>Something for everyone at King Pins</h2><p class="lead">Choose what you’re planning and roll a ball down the lane. Then give us a call and we’ll get you set up.</p>
<ul class="chk" style="--z:var(--sky);color:var(--ink)"><li>Twenty professional regulation lanes</li><li>Large-screen televisions and arcade games</li><li>A pro shop with the latest bowling balls, shoes and apparel</li></ul></div>
<div class="lane" data-lane><div class="lane-tabs" role="tablist" aria-label="Party types">{tb}</div><div class="alley" aria-hidden="true"><span class="gut t"></span><span class="gut b"></span><span class="ball"></span><span class="pins">{pins}</span></div>{pn}</div></div></section>'''
    faqs=[('When did King Pins open?','King Pins Bowling Center at Kingdom Plaza opened its doors in 2007.'),('How many lanes are there?','King Pins has twenty professional regulation lanes, plus large-screen televisions and arcade games.'),
          ('Can my group book a special event?','Yes. Youth groups, schools and other non-profit organizations can book special events, and the center hosts youth group lock-ins, birthday parties, rallies and celebrations.'),
          ('Do you have bowling leagues?','Bowling leagues and social groups can meet at King Pins for competitive play.'),('Is there a pro shop?','Yes. The pro shop carries the latest in bowling balls, shoes and apparel.'),
          ('Where is King Pins?',f'Inside Kingdom Plaza at {ADDR}. Call {PHONE} for details.')]
    body+=faq_html(faqs)+related(p['slug'])+open_band('Ready to roll?','Lanes, arcade games and a pro shop are waiting on Lenox Avenue. Call ahead to plan a party or a league night.','STRIKE')
    ld=[biz_ld(p,'BowlingAlley',{"name":"King Pins Bowling Center","foundingDate":"2007","amenityFeature":[{"@type":"LocationFeatureSpecification","name":n,"value":True} for n in ['20 professional regulation lanes','Arcade games','Pro shop','Large-screen televisions']]}),faq_ld(faqs),crumbs([('Kingdom Plaza',''),('King Pins Bowling','king-pins-bowling.html')])]
    return ('King Pins Bowling Center | 20 Lanes at Kingdom Plaza, Jacksonville','King Pins Bowling Center at Kingdom Plaza: 20 professional regulation lanes, arcade games, a pro shop, leagues, birthday parties and youth lock-ins on Jacksonville’s Westside since 2007.',ld,body)

def bistro():
    p=P('soul-food-bistro')
    body=storefront(p,"The Potter’s House Soul Food Bistro",'Good food in a pleasant, family environment. Southern-style home cooking on Jacksonville’s Westside, served with excellent service and a mission.',
        facts=[('Southern','Home-style cooking'),('Seniors','Meal discounts'),('Catering','For your event')],win_label='Soul Food Bistro')
    body+=f'''<section class="sec"><div class="wrap two"><div class="prose"><p class="kick"><span class="kd" style="background:{zc(p)}">02</span>Our story</p><h2>A restaurant born from a simple wish</h2>
<p class="big">After their conversion to Christianity in 1982, Vaughn and Narlene McLaughlin would visit local restaurants after evening church services. Most were full of smoke and alcohol. They wished for a place with good food in a pleasant, family environment.</p>
<p>The Bistro began as The Potter’s House Café, a small sandwich shop inside the Potter’s House Multiplex, a business incubation center on Normandy Blvd. The café was an instant success and grew fast. After two expansions, the ministry purchased the former Normandy Mall, renamed the restaurant the Soul Food Bistro and greatly expanded the menu with an array of good Southern-style home cooking.</p>
<p>Bishop McLaughlin’s vision is to keep impacting the community and the world through the Bistro’s good food and excellent service.</p><p><a class="tlink" href="https://www.thesoulfoodbistro.com/" target="_blank" rel="noopener">Visit thesoulfoodbistro.com →</a></p></div>
<div><div class="ticket" data-ticket><h3>Order ticket</h3><p class="tsub">Soul Food Bistro · Kingdom Plaza</p>
<label><input type="checkbox" value="Catering for an event at The Venue">Catering for an event at The Venue</label>
<label><input type="checkbox" value="Catering for my non-profit">Catering for my non-profit</label>
<label><input type="checkbox" value="Senior citizen meal discounts">Senior citizen meal discounts</label>
<label><input type="checkbox" value="Culinary internships">Culinary internships</label>
<label><input type="checkbox" value="Job opportunities at the Bistro">Job opportunities at the Bistro</label>
<div class="row"><label>Your name<input class="inp" type="text" data-tname autocomplete="name"></label><label>Guests (catering)<input class="inp" type="number" min="1" max="500" data-tguests></label></div>
<div class="tot"><span>Ask us about</span><span data-tcount>0 items</span></div>
<div class="ctas" style="margin-top:16px"><a class="btn call" href="tel:{TEL}">{I['phone']}Call the Plaza</a><a class="btn ghost" href="mailto:{EVENTS_EMAIL}" data-tmail>{I['mail']}Email about catering</a></div></div></div></div></section>
<section class="sec marble"><div class="wrap"><div class="sh"><p class="kick"><span class="kd" style="background:{zc(p)}">♥</span>More than a meal</p><h2>Good food that does good</h2><p class="lead">The Bistro provides job opportunities to people who might otherwise be considered “unemployable,” and helps them become all they were created to be.</p></div>
<div class="tiles"><div class="tile" data-r><span class="tn">For seniors</span><h3>Meal discounts</h3><p>Substantial meal discounts for senior citizens.</p></div><div class="tile" data-r style="--d:1"><span class="tn">For non-profits</span><h3>Catering discounts</h3><p>Catering discounts for non-profit organizations.</p></div><div class="tile" data-r style="--d:2"><span class="tn">For students</span><h3>Culinary internships</h3><p>Internships for culinary students who want real kitchen experience.</p></div>
<div class="tile" data-r><span class="tn">For the team</span><h3>Real benefits</h3><p>Employee benefits include a free fitness center membership, educational discounts and reimbursements, and health insurance benefits.</p></div><div class="tile" data-r style="--d:1"><span class="tn">For events</span><h3>Catering at The Venue</h3><p>The Bistro caters events at The Venue, with a catering menu that can be customized for your event.</p></div><div class="tile" data-r style="--d:2"><span class="tn">For everyone</span><h3>A family setting</h3><p>Good Southern-style home cooking in a pleasant, family environment, right inside the mall.</p></div></div></div></section>'''
    faqs=[('What kind of food does the Bistro serve?','Southern-style home cooking, served in a pleasant, family environment.'),('Do you offer senior discounts?','Yes. The Bistro offers substantial meal discounts for senior citizens.'),
          ('Can the Bistro cater my event?',f'Yes. The Soul Food Bistro catering service caters events at The Venue, and the catering menu can be customized for your event. Call the booking line at {BOOK_PHONE}.'),
          ('Do non-profits get a catering discount?','Yes. The Bistro offers catering discounts for non-profit organizations.'),('Do you offer culinary internships?','Yes. The Bistro offers internships for culinary students.')]
    body+=faq_html(faqs)+related(p['slug'])+open_band('Hungry yet?','Come taste good Southern-style home cooking at Kingdom Plaza, or call to talk catering for your next event.','SOUL FOOD')
    ld=[biz_ld(p,'Restaurant',{"servesCuisine":["Southern","Soul food"],"hasMenu":None}),faq_ld(faqs),crumbs([('Kingdom Plaza',''),('Soul Food Bistro','soul-food-bistro.html')])]
    ld[0].pop('hasMenu')
    return ("The Potter’s House Soul Food Bistro | Southern Cooking at Kingdom Plaza","The Potter’s House Soul Food Bistro at Kingdom Plaza in Jacksonville: Southern-style home cooking, senior meal discounts, non-profit catering discounts, event catering and culinary internships.",ld,body)

def fitness():
    p=P('fitness')
    body=storefront(p,'Temple Builders Fitness','A fitness center that helps you care for your whole self: physical, spiritual and emotional. Find us in Suite 27 inside Kingdom Plaza.',
        facts=[('Suite 27','Inside Kingdom Plaza'),('Body','Spirit & mind')],win_label='Physically fit')
    body+=f'''<section class="sec"><div class="wrap two c"><div class="prose"><p class="kick"><span class="kd" style="background:{zc(p)}">03</span>Physically fit</p><h2>Healthy, disciplined living</h2>
<p class="big">Temple Builders exists to stimulate, motivate and educate believers and nonbelievers alike about the proper care of their physical bodies, and to foster disciplined, healthy lifestyles.</p>
<p>Operating as an extension of TPHIM Healthcare Ministry, the fitness center is also a platform for stewardship, bringing clarity and balance to caring for the entire body: physical, spiritual and emotional.</p>
<p>Temple Builders is open to the community, a spiritually enriching environment for perfecting and building up the physical body.</p><p class="quote">“It is God’s perfect will that all believers prosper and be in good health even as their souls prosper.”</p><p><a class="tlink" href="http://gettemplefit.com" target="_blank" rel="noopener">Visit gettemplefit.com →</a></p></div>
<figure class="photo lgf" data-r style="--z:var(--grow)"><div class="lgw"><img src="logos/templebuilders.webp" alt="Temple Builders logo" width="350" height="200" loading="lazy"></div><figcaption>Suite 27 · Kingdom Plaza</figcaption></figure></div></section>
<section class="sec marble"><div class="wrap"><div class="sh"><p class="kick"><span class="kd" style="background:{zc(p)}">3</span>Three ways to grow</p><h2>Care for the entire body</h2></div>
<div class="tiles"><div class="tile" data-r style="--z:{zc(p)}"><span class="tn">Physical</span><h3>Move your body</h3><p>A fitness center built to help you build disciplined, healthy habits.</p></div><div class="tile" data-r style="--d:1"><span class="tn">Spiritual</span><h3>Strengthen your soul</h3><p>Good health and a prospering soul go hand in hand at Temple Builders.</p></div><div class="tile" data-r style="--d:2"><span class="tn">Emotional</span><h3>Find your balance</h3><p>Clarity and balance for the whole person, not just the workout.</p></div></div></div></section>'''
    faqs=[('Where is Temple Builders?',f'Temple Builders is in Suite 27 inside Kingdom Plaza, {ADDR}.'),('Who is Temple Builders for?','Everyone. Temple Builders works to motivate and educate believers and nonbelievers about caring for their physical bodies.'),
          ('How do I find out about membership?',f'Call Kingdom Plaza at {PHONE} and ask about Temple Builders.')]
    body+=faq_html(faqs)+related(p['slug'])+open_band('Ready to move?','Stop by Suite 27 or call the Plaza to ask about Temple Builders.','GET FIT')
    ld=[biz_ld(p,'ExerciseGym',{"name":"Temple Builders","alternateName":"Physically Fit Temple Builders"}),faq_ld(faqs),crumbs([('Kingdom Plaza',''),('Temple Builders Fitness','fitness.html')])]
    return ('Temple Builders Fitness | Gym at Kingdom Plaza, Jacksonville','Temple Builders is the fitness center at Kingdom Plaza in Jacksonville: Suite 27, healthy and disciplined living for body, spirit and mind.',ld,body)

def venues():
    p=P('event-venues')
    body=storefront(p,'The Venue & Regency Room','Two rooms for life’s big moments on the Westside. The Venue is a 2,600 square foot banquet hall with a stage and an audio/visual system, and the Regency Room gives you a second space to celebrate.',
        facts=[('2,600','Square feet'),('180','Banquet seats'),('200','Theater seats')],
        ctas=f'<a class="btn mag" href="#rates">{I["cal"]}See rates</a><a class="btn call" href="tel:{BOOK_TEL}">{I["phone"]}Booking {BOOK_PHONE}</a>',win_label='At Kingdom Plaza Mall')
    body+=f'''<section class="sec"><div class="wrap two c"><div><p class="kick"><span class="kd" style="background:{zc(p)};color:#fff">04</span>Set the room</p><h2>Banquet or theater, your call</h2><p class="lead">Toggle the setup to see how The Venue fills: up to 180 guests seated at tables, or up to 200 in theater rows facing the stage.</p>
<ul class="chk" style="--z:var(--mag)"><li>Stage and audio/visual system</li><li>Tables and chairs included in the rental</li><li>Two complimentary hours for setup and breakdown</li><li>A facility coordinator and facility manager for every event</li></ul></div>{seatmap()}</div></section>
<section class="sec marble"><div class="wrap"><div class="sh"><p class="kick"><span class="kd" style="background:{zc(p)};color:#fff">★</span>What’s included</p><h2>Everything you need to host</h2></div>
<div class="tiles"><div class="tile" data-r><span class="tn">The Venue</span><h3>2,600 sq ft banquet hall</h3><p>A stage and audio/visual system, seating up to 180 banquet-style or 200 theater-style.</p></div>
<div class="tile" data-r style="--d:1"><span class="tn">Regency Room</span><h3>A second room</h3><p>The Regency Room is a second rental space at Kingdom Plaza. Ask the booking team which room fits your guest list.</p></div>
<div class="tile" data-r style="--d:2"><span class="tn">Catering</span><h3>Soul Food Bistro catering</h3><p>Catering by the Soul Food Bistro catering service, with a menu you can customize. Outside catering is welcome with prior approval.</p></div>
<div class="tile" data-r><span class="tn">Staffing</span><h3>Coordinator &amp; manager</h3><p>Every engagement includes a facility coordinator and a facility manager.</p></div>
<div class="tile" data-r style="--d:1"><span class="tn">Time</span><h3>Setup &amp; breakdown</h3><p>Two complimentary hours for setup and breakdown, plus use of the A/V equipment.</p></div>
<div class="tile" data-r style="--d:2"><span class="tn">Capacity</span><h3>Up to 200 guests</h3><p>Theater seating for up to 200 guests, banquet seating for up to 180. Tables and chairs are included in the rental.</p></div></div></div></section>
<section class="sec dark on-dark" id="rates"><div class="wrap"><div class="sh"><p class="kick"><span class="kd" style="background:{zc(p)};color:#fff">$</span>Rate board</p><h2>Rental rates</h2><p class="lead">Every rental starts with a four-hour block. Add more time by the hour.</p></div>
<div class="rates">
<article class="rate" data-r style="--z:var(--mag)"><div class="rh"><span>Room A</span><span>Seats 180</span></div><h3>The Venue</h3><p class="rsub">2,600 sq ft banquet hall · stage · A/V</p>
<div class="rrow main"><span>4-hour rental</span><b>$1,465<sup>*</sup></b></div><div class="rrow"><span>Each additional hour</span><b>$250<small>/hr</small><sup>++</sup></b></div></article>
<article class="rate" data-r style="--d:1;--z:var(--gold)"><div class="rh"><span>Room B</span><span>Regency</span></div><h3>Regency Room</h3><p class="rsub">A second room for your celebration</p>
<div class="rrow main"><span>4-hour rental</span><b>$1,265<sup>*</sup></b></div><div class="rrow"><span>Each additional hour</span><b>$200<small>/hr</small><sup>++</sup></b></div></article>
</div>
<div class="rnotes"><p><sup>*</sup>Includes a refundable $250 damage deposit.</p><p><sup>++</sup>Plus a $215 admin fee.</p></div>
<div class="terms">
<div class="term"><span class="tk">50%</span><p><b>To reserve your date</b>Fifty percent (50%) of the base rental rate is required and non-refundable to book each unit.</p></div>
<div class="term"><span class="tk">30</span><p><b>Days before your event</b>The remaining balance is due no later than 30 days before the event date.</p></div>
<div class="term"><span class="tk">2 hrs</span><p><b>Setup &amp; breakdown</b>Every rental includes two complimentary hours for setup and breakdown, plus use of the AV equipment.</p></div>
<div class="term"><span class="tk">2</span><p><b>Staff per engagement</b>The rate includes a facility coordinator and a facility manager.</p></div>
</div>
<div class="rcater"><p><b>Catering</b> is provided by the Soul Food Bistro catering service. The catering menu differs from the standard Soul Food Bistro menu and can be customized for your event. External catering is permitted with prior approval and compliance with requirements.</p>
<div class="ctas"><a class="btn mag" href="{VENUE_REQ}" target="_blank" rel="noopener">{I["cal"]}Request your date</a><a class="btn call" href="tel:{BOOK_TEL}">{I["phone"]}Call {BOOK_PHONE}</a><a class="btn ghost lt" href="mailto:{EVENTS_EMAIL}">{I["mail"]}{EVENTS_EMAIL}</a></div></div>
</div></section>
<section class="sec" id="plan"><div class="wrap two"><div><p class="kick"><span class="kd" style="background:{zc(p)};color:#fff">✉</span>Event planner</p><h2>Tell us about your event</h2><p class="lead">Fill in what you know and we’ll write the email for you. Prefer to talk? The booking line is {BOOK_PHONE}.</p>
<div class="dlist"><a class="dl" href="tel:{BOOK_TEL}"><span class="k">{I['phone']}</span><span><b>{BOOK_PHONE}</b><small>Event booking line</small></span></a><a class="dl" href="mailto:{EVENTS_EMAIL}"><span class="k">{I['mail']}</span><span><b>{EVENTS_EMAIL}</b><small>Event booking email</small></span></a><a class="dl" href="{VENUE_REQ}" target="_blank" rel="noopener"><span class="k">{I['cal']}</span><span><b>Request your date online</b><small>The Venue booking request form</small></span></a></div></div>
<form class="panel" data-plan onsubmit="return false"><div class="fgrid"><label>Event type<select class="inp" name="type"><option>Banquet or dinner</option><option>Celebration or party</option><option>Conference or meeting</option><option>Worship or ministry event</option><option>Other</option></select></label>
<label>Room<select class="inp" name="room"><option>The Venue</option><option>Regency Room</option><option>Not sure yet</option></select></label>
<label>Guests<input class="inp" name="guests" type="number" min="1" max="200" value="100"></label><label>Preferred date<input class="inp" name="date" type="date"></label>
<label class="full">Catering<select class="inp" name="cater"><option>Soul Food Bistro catering</option><option>Outside caterer (with approval)</option><option>No food service</option></select></label>
<label class="full">Your name<input class="inp" name="name" type="text" autocomplete="name"></label></div>
<div class="out" data-out aria-live="polite"></div><div class="ctas"><a class="btn mag" href="mailto:{EVENTS_EMAIL}" data-mail>{I['mail']}Email the booking team</a><a class="btn call" href="tel:{BOOK_TEL}">{I['phone']}Call {BOOK_PHONE}</a></div></form></div></section>'''
    faqs=[('How many guests does The Venue hold?','The Venue seats up to 180 guests banquet-style and up to 200 theater-style.'),('How big is The Venue?','The Venue is a 2,600 square foot banquet hall with a stage and an audio/visual system.'),
          ('Are tables and chairs included?','Yes. Tables and chairs are included in the rental, along with two complimentary hours for setup and breakdown and use of the A/V equipment.'),
          ('Can we bring our own caterer?','Catering is provided by the Soul Food Bistro catering service. External catering is permitted with prior approval and compliance with requirements.'),('Is the catering menu the same as the Bistro menu?','No. The catering menu differs from the standard Soul Food Bistro menu and can be customized for your event.'),
          ('How much does it cost to rent The Venue?','The Venue rents for $1,465 for four hours, and each additional hour is $250 plus a $215 admin fee. The rate includes a refundable $250 damage deposit.'),
          ('How much is the Regency Room?','The Regency Room rents for $1,265 for four hours, and each additional hour is $200 plus a $215 admin fee. The rate includes a refundable $250 damage deposit.'),
          ('How do I reserve a date?',f'Fifty percent (50%) of the base rental rate is required and non-refundable to book, and the remaining balance is due no later than 30 days before the event date. Request your date online, call {BOOK_PHONE} or email {EVENTS_EMAIL}.')]
    body+=faq_html(faqs)+related(p['slug'])+open_band('Got a date in mind?',f'The Venue starts at $1,465 for four hours. Call the booking line at {BOOK_PHONE} or request your date online.','CELEBRATE',(VENUE_REQ,'Request your date',True),tel=(BOOK_TEL,BOOK_PHONE))
    ld=[biz_ld(p,'EventVenue',{"name":"The Venue at Kingdom Plaza Mall","telephone":"+1-904-929-7063","email":EVENTS_EMAIL,"maximumAttendeeCapacity":200,"floorSize":{"@type":"QuantitativeValue","value":2600,"unitCode":"FTK"},"amenityFeature":[{"@type":"LocationFeatureSpecification","name":n,"value":True} for n in ['Stage','Audio/visual system','Tables and chairs included','On-site catering']],"makesOffer":[{"@type":"Offer","name":"The Venue 4-hour rental","price":"1465","priceCurrency":"USD"},{"@type":"Offer","name":"Regency Room 4-hour rental","price":"1265","priceCurrency":"USD"},{"@type":"Offer","name":"The Venue additional hour","price":"250","priceCurrency":"USD"},{"@type":"Offer","name":"Regency Room additional hour","price":"200","priceCurrency":"USD"}]}),faq_ld(faqs),crumbs([('Kingdom Plaza',''),('Event Venues','event-venues.html')])]
    return ('Event Venues at Kingdom Plaza | The Venue & Regency Room, Jacksonville','Rent The Venue at Kingdom Plaza: a 2,600 sq ft banquet hall with a stage and A/V, seating 180 banquet or 200 theater-style, plus the Regency Room. Rentals from $1,265 for four hours. Call (904) 929-7063.',ld,body)
