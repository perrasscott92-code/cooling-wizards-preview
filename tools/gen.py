#!/usr/bin/env python3
"""Builds the Cooling Wizards preview site: four design options, same content.
Run: python3 tools/gen.py   (writes into the repo root)"""
import os, html

OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # repo root

# ---------------------------------------------------------------- content (his own wording)
PHONE, TEL = '214-466-7545', '+12144667545'
EMAIL = 'INFO@CoolingWizardsHeatingandAir.com'
ADDRESS = 'The Colony, TX 75056'
LIC = 'TDLR LIC# TACLA145755E'
PROMO = 'Save 10% On Your Next Repair! Free Consult!!'
TAG = 'Your Comfort, Our Magic!'
NAME = 'Cooling Wizards Heating and Air Conditioning'
HIGHLIGHTS = [('15+', 'Years experience', 'clock', '15+ years experience'), ('Family', 'Owned and operated', 'home', 'Family-owned and operated'),
              ('Licensed', 'Insured and fully licensed', 'shield', 'Insured and fully licensed'), ('Financing', 'We offer financing!', 'card', 'We offer financing!')]
HL_LINE = 'Family-owned and operated · 15+ years experience · Insured and fully licensed · We offer financing!'
COMMIT = ('Our commitment is to provide Five-Star HVAC services to Denton County and surrounding communities, '
          'keeping you comfortable with clean air all year round.')
SERVICES = [
    ('AC Repair and Maintenance', 'Repair and maintenance for residential and commercial air conditioning.', 'diagnostics.jpg', 'wrench'),
    ('HVAC Install and Replacement', 'Heating system installation and replacement, with energy-efficient brands.', 'amana-condenser.jpg', 'house'),
    ('Indoor Air Quality Solutions', 'Blower wheel and evaporator coil cleaning, air purification and humidity control.', 'evap-coil.jpg', 'wind'),
    ('Emergency Services', 'Help for HVAC emergencies at any time.', 'night-board.jpg', 'bolt'),
    ('Commercial HVAC Services', 'Installation, repair and maintenance for offices and large buildings.', 'rooftop.jpg', 'building'),
    ('Energy-Efficient Solutions', 'Help choosing products that lower your utility bills.', 'samsung-outdoor.jpg', 'leaf'),
]
WORK = [
    ('Multi-Zone Mini Split Install!', '', 'mini-split.jpg', 'Amana multi-zone mini split outdoor unit', 'center'),
    ('Blow-In Insulation Services!', 'Save money during extreme seasons with a properly insulated home! Reach out for your Free Inspection!',
     'insulation-truck.jpg', 'Blow-in insulation machine and insulation bags loaded in a truck', 'center 62%'),
    ('Evaporator Coil Inspection', 'We will inspect your evaporator coil in every visit!', 'evap-coil.jpg', 'Indoor evaporator coil', 'center 40%'),
]
VID = 'https://img1.wsimg.com/blobby/go/ec58a76c-9485-4aef-99af-0503d1891115/video/'
VIDEOS = [
    (VID + 'Video%20Project%20(4).mp4', 'Multi-Zone Mini Split Install!', '', 'mini-split.jpg'),
    (VID + '20250514_110341.mp4', 'Blow-In Insulation Services!', 'Save money during extreme seasons with a properly insulated home! Reach out for your Free Inspection!', 'insulation-truck.jpg'),
    (VID + '20250627_123822.mp4', '', '', 'diagnostics.jpg'),
]
ALT = {
    'rooftop.jpg': 'Rooftop condensers with refrigerant gauges connected',
    'evap-coil.jpg': 'Indoor evaporator coil',
    'samsung-outdoor.jpg': 'Samsung mini split outdoor unit on a brick wall',
    'mini-split.jpg': 'Amana multi-zone mini split outdoor unit',
    'cassette-1.jpg': 'Ceiling cassette mini split in an office',
    'amana-condenser.jpg': 'Amana air conditioner condenser on a concrete pad',
    'night-board.jpg': 'Control board wiring checked at night, with a drill and tool bag',
    'samsung-wall.jpg': 'Samsung wall-mounted mini split in a garage',
    'gree-outdoor.jpg': 'GREE mini split outdoor unit beside a building',
    'coil-cleaning.jpg': 'Outdoor unit coil opened up for cleaning',
    'cassette-2.jpg': 'Ceiling cassette mini split with a ladder below',
    'diagnostics.jpg': 'Technician testing an outdoor AC unit with a meter and gauges',
    'compressor.jpg': 'Outdoor unit opened up to the compressor',
    'amana-tall.jpg': 'Amana condenser installed beside a brick wall',
    'cassette-3.jpg': 'Ceiling cassette mini split in a drop ceiling',
    'coils-sunlight.jpg': 'Two outdoor unit coils opened up for service',
    'insulation-truck.jpg': 'Blow-in insulation machine and insulation bags loaded in a truck',
    'cassette-4.jpg': 'Ceiling cassette mini split above kennels',
    'coil.jpg': 'Outdoor unit coil removed for cleaning',
}
PHOTO_CAPS = {'evap-coil.jpg': ('Evaporator Coil Inspection.', 'We will inspect your evaporator coil in every visit!')}
PHOTOS = [(f, a, PHOTO_CAPS.get(f)) for f, a in ALT.items()]
GALLERY_INTRO = ("There's much to see here. So, take your time, look around, and learn all there is to know about us. "
                 "We hope you enjoy our site and take a moment to drop us a line.")
STORY1 = ('Cooling Wizards Heating and Air Conditioning was founded in December 2024 by Santiago Jaramillo, '
          'who has over 15 years of industry experience.')
STORY2 = ('We serve The Colony, Texas and nearby areas. Our goal is to provide top-quality HVAC service and excellent '
          'customer service, backed by over 15 years of experience.')
STORY3 = "We're a family-owned and operated business, insured and fully licensed (TDLR LIC# TACLA145755E), and we offer financing."
BRANDS = ['Amana', 'Goodman', 'American Standard', 'Ameristar']
HOURS = [('Monday', '8:00 am – 8:00 pm'), ('Tuesday', '8:00 am – 8:00 pm'), ('Wednesday', '8:00 am – 8:00 pm'),
         ('Thursday', '8:00 am – 8:00 pm'), ('Friday', '8:00 am – 8:00 pm'), ('Saturday', 'By appointment'), ('Sunday', 'Closed')]
SOCIAL = [('Facebook', 'https://www.facebook.com/518588351347541'),
          ('Instagram', 'https://www.instagram.com/coolingwizards'),
          ('Yelp', 'https://www.yelp.com/biz/cooling-wizards-heating-and-air-conditioning-the-colony')]
YELP, FB = SOCIAL[2][1], SOCIAL[0][1]
TERMS = [
    ('Services', 'HVAC services offered, including installation, maintenance, diagnostics and repairs, for residential and commercial customers, subject to availability.'),
    ('Appointments & Scheduling', 'Appointment times are estimates. Customers must give accurate contact and location details. Missed or canceled visits without notice may incur a fee.'),
    ('Payments & Fees', 'Payment is due when services are completed unless agreed otherwise. Late or unpaid balances may bring extra fees under Texas law.'),
    ('Estimates & Pricing', 'Estimates rely on conditions visible at inspection. Unforeseen problems may change the price. Estimates are not guarantees unless put in writing.'),
    ('Warranties', 'Manufacturer warranties apply to equipment where relevant. Labor warranties are listed on the invoice. Damage from misuse, neglect or unauthorized changes is not covered.'),
    ('Customer Responsibilities', 'Customers must provide safe access, make sure utilities are available, secure pets and remove hazards from work areas.'),
    ('Communication & SMS Messaging', 'Providing a phone number means agreeing to service-related contact by phone, email or text. Message frequency varies and standard rates may apply. Reply STOP to opt out. SMS consent is not shared with third parties. See our privacy policy.'),
    ('Limitation of Liability', 'Indirect, incidental or consequential damages are excluded, and total liability is capped at the amount paid for the services.'),
    ('Indemnification', 'Customers agree to cover the company against claims arising from misuse of services, violations of these terms or inaccurate information they provide.'),
    ('Governing Law', 'Texas law governs these terms, with venue in Denton or Collin County.'),
    ('Changes to These Terms', 'The company may update these terms at any time, posting changes on this page with a new effective date.'),
    ('Contact Information', None),
]
PAGES = [('index', 'Home'), ('services', 'Services'), ('gallery', 'Gallery'), ('about', 'About'), ('blog', 'Blog'), ('contact', 'Contact')]

ICON = {
    'wrench': '<path d="M14.7 6.3a4 4 0 0 0-5.4 5.4L3 18l3 3 6.3-6.3a4 4 0 0 0 5.4-5.4l-2.5 2.5-2.4-.6-.6-2.4z"/>',
    'house': '<path d="M3 11l9-7 9 7v9H3z"/><path d="M10 20v-6h4v6"/>',
    'wind': '<path d="M3 8h11a3 3 0 1 0-3-3"/><path d="M3 12h16a3 3 0 1 1-3 3"/><path d="M3 16h8"/>',
    'bolt': '<path d="M13 2L4 14h7l-1 8 9-12h-7z"/>',
    'building': '<path d="M4 21V5l8-3v19"/><path d="M12 21V9l8 3v9"/><path d="M2 21h20M7 8h2M7 12h2M7 16h2M15 14h2M15 18h2"/>',
    'leaf': '<path d="M5 19c0-9 6-14 15-14 0 9-5 15-14 15"/><path d="M5 19l7-7"/>',
    'clock': '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    'home': '<path d="M3 11l9-7 9 7v9H3z"/><path d="M10 20v-6h4v6"/>',
    'shield': '<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M8.5 12l2.5 2.5 4.5-5"/>',
    'card': '<rect x="3" y="6" width="18" height="12" rx="2"/><path d="M3 10h18M7 15h3"/>',
}
def icon(name, cls='ico'):
    return f'<svg class="{cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICON[name]}</svg>'

SPARKLES = ('<svg class="sparkles" viewBox="0 0 1440 600" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><g>'
            '<path d="M180 120l6 16 16 6-16 6-6 16-6-16-16-6 16-6z" opacity=".8"/><path d="M1240 90l5 13 13 5-13 5-5 13-5-13-13-5 13-5z" opacity=".6"/>'
            '<path d="M1320 330l4 10 10 4-10 4-4 10-4-10-10-4 10-4z" opacity=".5"/><path d="M110 380l4 10 10 4-10 4-4 10-4-10-10-4 10-4z" opacity=".5"/></g></svg>')

# ---------------------------------------------------------------- themes
LOGO = '<img class="logo" src="../assets/img/logo.png" alt="" width="52" height="56">'
THEMES = [
    dict(key='slate-flame', name='Slate and flame', n=1,
         fonts='family=Archivo:wdth,wght@112,800&family=Inter:wght@400;600;700',
         blurb="His current slate gray with flame-orange buttons. Rounded and friendly.",
         logo=LOGO,
         hero='A', hero_img='amana-condenser.jpg', hero_alt='Amana air conditioner condenser on a concrete pad'),
    dict(key='hot-cold', name='Hot and cold', n=2,
         fonts='family=Barlow+Condensed:wght@700;800&family=Barlow:wght@400;600;700',
         blurb="Blue for cooling, red for heating, with tall condensed headings.",
         logo=LOGO,
         hero='B', hero_img='diagnostics.jpg', hero_alt='Technician testing an outdoor AC unit with a meter and gauges'),
    dict(key='night-teal', name='Night teal', n=3,
         fonts='family=Space+Grotesk:wght@500;700&family=Inter:wght@400;600;700',
         blurb="Dark teal background with bright cyan accents.",
         logo=LOGO,
         hero='C', hero_img='coils-sunlight.jpg', hero_alt='Two outdoor unit coils opened up for service'),
    dict(key='plain-teal', name='Plain teal', n=4,
         fonts='family=Bitter:wght@700;800&family=Source+Sans+3:wght@400;600;700',
         blurb="White pages, his slate teal, slab headings and big photos. The plainest, most hand-made look.",
         logo=LOGO,
         hero='D', hero_img='diagnostics.jpg', hero_alt='Technician testing an outdoor AC unit with a meter and gauges'),
]

e = html.escape
def img(name, alt, cls='', pos=None, lazy=True):
    st = f' style="object-position:{pos}"' if pos and pos != 'center' else ''
    return f'<img src="../assets/img/{name}" alt="{e(alt)}"{" class=" + chr(34) + cls + chr(34) if cls else ""}{st}{" loading=" + chr(34) + "lazy" + chr(34) if lazy else ""}>'

def btn_quote(cls='btn'): return f'<a class="{cls}" href="contact.html">Get your free quote!</a>'
def btn_call(cls='btn ghost'): return f'<a class="{cls}" href="tel:{TEL}">Call {PHONE}</a>'

# ---------------------------------------------------------------- shared chrome
def head(t, title, desc):
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="robots" content="noindex">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?{t['fonts']}&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../assets/base.css">
<link rel="stylesheet" href="style.css">
</head>
'''

def chrome_top(t, page):
    nav = ''.join(f'<a href="{p}.html"{" aria-current=" + chr(34) + "page" + chr(34) if p == page else ""}>{l}</a>' for p, l in PAGES)
    return f'''<body class="page-{page}">
<div class="preview-bar">Design option {t['n']} of 4: {t['name']} · <a href="../index.html">See all four options</a></div>
<div class="promo"><div class="wrap"><span>{PROMO}</span><span class="promo-meta">Mon – Fri 8:00 am – 8:00 pm · {LIC}</span><a class="promo-call" href="tel:{TEL}">{PHONE}</a></div></div>
<header class="site"><div class="wrap">
<a class="brand" href="index.html">{t['logo']}<span><b>Cooling Wizards</b><small>Heating and Air Conditioning</small></span></a>
<nav class="main" aria-label="Main">{nav}</nav>
<a class="call" href="tel:{TEL}"><small>Call us</small><b>{PHONE}</b></a>
</div></header>
<main>
'''

def chrome_bottom():
    hours = ''.join(f'<li>{d}: {h}</li>' for d, h in [('Mon – Fri', '8:00 am – 8:00 pm'), ('Saturday', 'By appointment'), ('Sunday', 'Closed')])
    soc = ''.join(f'<li><a href="{u}">{n}</a></li>' for n, u in SOCIAL)
    return f'''</main>
<footer class="site"><div class="wrap">
<div class="foot-cols">
<div><p class="foot-name">Cooling Wizards</p><p>{ADDRESS}<br><a href="tel:{TEL}">{PHONE}</a><br><a class="mail" href="mailto:{EMAIL}">{EMAIL}</a></p></div>
<div><p class="foot-h">Hours</p><ul>{hours}<li>Closed on major holidays</li></ul></div>
<div><p class="foot-h">Connect With Us</p><ul>{soc}</ul></div>
</div>
<div class="foot-base"><span>Copyright © 2026 {NAME} - All Rights Reserved.</span><span>{LIC} · <a href="terms.html">Terms and Conditions</a></span></div>
</div></footer>
<script src="../assets/site.js"></script>
</body>
</html>
'''

def pagehead(title, kicker='', lead=''):
    k = f'<p class="kicker">{kicker}</p>' if kicker else ''
    l = f'<p class="lead">{lead}</p>' if lead else ''
    return f'<section class="pagehead">{SPARKLES}<div class="wrap">{k}<h1>{title}</h1>{l}</div></section>\n'

def band(title, text):
    t = f'<p>{text}</p>' if text else ''
    return f'<section class="band"><div class="wrap"><div><h2>{title}</h2>{t}</div><div class="btns">{btn_quote()}{btn_call()}</div></div></section>\n'

def reviews_line():
    return f'Read our reviews on <a href="{YELP}">Yelp</a> and <a href="{FB}">Facebook</a>.'

def contact_block(level='h2', heading=True):
    rows = ''.join(f'<tr><th scope="row">{d}</th><td>{h}</td></tr>' for d, h in HOURS)
    soc = ' · '.join(f'<a href="{u}">{n}</a>' for n, u in SOCIAL)
    hd = f'<{level} class="contact-title">Contact us for a free estimate!</{level}><p class="lead">Drop us a line!</p>' if heading else ''
    return f'''<div class="contact-grid">
<form class="quote" novalidate>
{hd}
<div class="row2"><label for="q-name">Name*<input id="q-name" name="name" autocomplete="name" required></label>
<label for="q-phone">Phone Number*<input id="q-phone" name="phone" type="tel" autocomplete="tel" required></label></div>
<label for="q-email">Email*<input id="q-email" name="email" type="email" autocomplete="email" required></label>
<label for="q-addr">Address<input id="q-addr" name="address" autocomplete="street-address"></label>
<label for="q-file">Attach photos<input id="q-file" name="photos" type="file" accept="image/*" multiple></label>
<label class="check" for="q-list"><input id="q-list" name="list" type="checkbox">Sign up for our email list for updates, promotions, and more.</label>
<button class="btn" type="submit">Send</button>
<p class="form-status" role="status"></p>
</form>
<div class="contact-info">
<h3>Cooling Wizards</h3>
<p>{ADDRESS}, USA</p>
<p class="big-phone"><a href="tel:{TEL}">Call us {PHONE}</a></p>
<p><a class="mail" href="mailto:{EMAIL}">{EMAIL}</a></p>
<h3>Hours of Operation</h3>
<table class="hours">{rows}</table>
<p class="note-strong">Closed on major holidays</p>
<h3>Reviews</h3>
<p>{reviews_line()}</p>
<p class="social">{soc}</p>
</div>
</div>
'''

# ---------------------------------------------------------------- home
def hero(t):
    v, im = t['hero'], img(t['hero_img'], t['hero_alt'], lazy=False)
    if v == 'A':
        return f'''<section class="hero"><div class="wrap">
<div class="hero-text"><p class="kicker">{NAME}</p><h1>{TAG}</h1><p class="lead">Family-owned and operated HVAC service for The Colony, Denton County and surrounding communities.</p><div class="btns">{btn_quote()}{btn_call()}</div></div>
<div class="hero-media">{im}</div>
</div></section>
'''
    if v == 'B':
        return f'''<section class="hero">
<div class="hero-text"><div class="inner"><p class="kicker">Cooling and heating for The Colony and Denton County</p><h1>{TAG}</h1><p class="lead">Family-owned and operated business. 15+ years experience. Insured and fully licensed. We offer financing!</p><div class="btns">{btn_quote()}{btn_call()}</div></div></div>
<div class="hero-media">{im}<div class="offer"><b>Save 10%</b><span>On your next repair! Free consult!!</span></div></div>
</section>
'''
    if v == 'C':
        return f'''<section class="hero">{SPARKLES}
<div class="wrap hero-text"><p class="kicker">{NAME}</p><h1>{TAG}</h1><p class="lead">Family-owned and operated, with 15+ years experience. Insured and fully licensed, and we offer financing.</p><div class="btns">{btn_quote()}{btn_call()}</div></div>
<div class="wrap"><div class="hero-media">{im}</div></div>
</section>
'''
    return f'''<section class="hero">
<div class="hero-text"><div class="inner"><h1>{TAG}</h1><p class="lead">{NAME} is a family-owned HVAC company in The Colony, serving Denton County and the surrounding communities.</p><div class="btns">{btn_quote()}<a class="text-link" href="tel:{TEL}">or call {PHONE}</a></div></div></div>
<div class="hero-media">{im}</div>
</section>
'''

def highlights():
    items = ''.join(f'<li>{icon(i, "hl-ico")}<span class="hl-big">{b}</span><span class="hl-text">{x}</span><span class="hl-full">{full}</span></li>' for b, x, i, full in HIGHLIGHTS)
    return f'<section class="highlights"><div class="wrap"><ul class="hl-list">{items}</ul><p class="hl-line">{HL_LINE}</p></div></section>\n'

def svc_overview():
    items = ''.join(f'<div class="svc">{icon(ic, "svc-ico")}<h3>{n}</h3><p>{d}</p></div>' for n, d, _, ic in SERVICES)
    return f'''<section class="svc-overview"><div class="wrap svc-wrap">
<div class="svc-intro"><h2>HVAC Services</h2><p>{COMMIT}</p><a class="more" href="services.html">See all services</a></div>
<div class="svc-list">{items}</div>
</div></section>
'''

def work():
    figs = ''
    for i, (title, text, f, alt, pos) in enumerate(WORK):
        cap = f'<strong>{title}</strong>' + (f' {text}' if text else '')
        figs += f'<figure class="w{i}">{img(f, alt, pos=pos)}<figcaption>{cap}</figcaption></figure>'
    return f'''<section class="work"><div class="wrap">
<div class="sec-head"><h2>Our Work</h2><a class="more" href="gallery.html">See the gallery</a></div>
<div class="work-grid">{figs}</div>
</div></section>
'''

def about_teaser():
    return f'''<section class="about-teaser"><div class="wrap split">
<div class="split-media">{img('amana-tall.jpg', 'Amana condenser installed beside a brick wall')}</div>
<div class="split-text"><h2>Our Story</h2><p>{STORY1} {STORY2}</p><p class="brands">Our brands: {', '.join(BRANDS[:-1])} and {BRANDS[-1]}.</p><a class="more" href="about.html">More about us</a></div>
</div></section>
'''

def home(t):
    return (hero(t) + highlights() + svc_overview() + band('Financing Available!', PROMO) + work() + about_teaser()
            + f'<section class="contact-sec"><div class="wrap">{contact_block()}</div></section>\n')

# ---------------------------------------------------------------- inner pages
def services_page():
    rows = ''
    for i, (n, d, f, ic) in enumerate(SERVICES):
        rows += f'<div class="svc-row{" flip" if i % 2 else ""}"><div class="svc-row-media">{img(f, ALT[f])}</div><div class="svc-row-text">{icon(ic, "svc-ico")}<h2>{n}</h2><p>{d}</p></div></div>'
    return (pagehead('HVAC Services', 'Welcome to Cooling Wizards Heating and Air Conditioning', TAG)
            + f'<section class="svc-rows"><div class="wrap">{rows}</div></section>\n'
            + band('Financing Available!', PROMO)
            + f'<section class="reviews"><div class="wrap"><h2>Reviews</h2><p>{reviews_line()}</p></div></section>\n')

def gallery_page():
    vids = ''
    for url, title, text, poster in VIDEOS:
        cap = ''
        if title:
            cap = f'<figcaption><strong>{title}</strong>' + (f' {text}' if text else '') + '</figcaption>'
        vids += (f'<figure class="video"><video controls preload="none" playsinline poster="../assets/img/{poster}">'
                 f'<source src="{url}" type="video/mp4"></video>{cap}</figure>')
    photos = ''
    for f, alt, cap in PHOTOS:
        c = f'<figcaption><strong>{cap[0]}</strong> {cap[1]}</figcaption>' if cap else ''
        photos += f'<figure>{img(f, alt)}{c}</figure>'
    return (pagehead('HVAC Gallery', 'Welcome to Cooling Wizards Heating and Air Conditioning', GALLERY_INTRO)
            + f'<section class="videos"><div class="wrap"><h2>Video</h2><div class="video-grid">{vids}</div></div></section>\n'
            + f'<section class="photos"><div class="wrap"><h2>Our Work</h2><div class="masonry">{photos}</div></div></section>\n'
            + band(TAG, ''))

def about_page():
    hl = ''.join(f'<li>{icon(i, "hl-ico")}<span class="hl-big">{b}</span><span class="hl-text">{x}</span><span class="hl-full">{full}</span></li>' for b, x, i, full in HIGHLIGHTS)
    brands = ''.join(f'<li>{b}</li>' for b in BRANDS)
    soc = ' · '.join(f'<a href="{u}">{n}</a>' for n, u in SOCIAL)
    return (pagehead('Our Story', 'About Cooling Wizards')
            + f'''<section class="story"><div class="wrap split">
<div class="split-text"><p class="story-lead">{STORY1}</p><p>{STORY2}</p><p>{STORY3}</p><div class="btns">{btn_quote()}{btn_call()}</div></div>
<div class="split-media stack">{img('amana-tall.jpg', 'Amana condenser installed beside a brick wall')}{img('coils-sunlight.jpg', 'Two outdoor unit coils opened up for service')}</div>
</div></section>
<section class="highlights"><div class="wrap"><ul class="hl-list">{hl}</ul><p class="hl-line">{HL_LINE}</p></div></section>
<section class="brands-sec"><div class="wrap"><h2>Our Brands</h2><ul class="brand-list">{brands}</ul></div></section>
<section class="reviews"><div class="wrap two"><div><h2>Reviews</h2><p>{reviews_line()}</p></div><div><h2>Connect With Us</h2><p>{soc}</p></div></div></section>
''')

def contact_page():
    return (pagehead('Contact us for a free estimate!', TAG, 'Drop us a line!')
            + f'<section class="contact-sec page"><div class="wrap">{contact_block(heading=False)}</div></section>\n')

def blog_page():
    rows = ''.join('<a class="post" href="#"><span class="post-date">[Date]</span><span class="post-body"><b>[Post title]</b>'
                   '<span>[The first two lines of the post go here.]</span></span></a>' for _ in range(3))
    return (pagehead('My Blog', TAG)
            + f'<section class="blog"><div class="wrap"><p class="draft">Placeholder posts: the blog has no posts yet. Each row shows where a post\'s date, title and opening lines go.</p><div class="posts">{rows}</div></div></section>\n'
            + band(PROMO.split('!')[0] + '!', ''))

def terms_page():
    toc = ''.join(f'<li><a href="#t{i+1}">{i+1}. {e(n)}</a></li>' for i, (n, _) in enumerate(TERMS))
    secs = ''
    for i, (n, txt) in enumerate(TERMS):
        if txt is None:
            txt = f'CoolingWizardsHeatingandAir.com · <a href="mailto:{EMAIL}">{EMAIL}</a> · <a href="tel:{TEL}">{PHONE}</a> · Fax: [fax number]'
        secs += f'<div class="term" id="t{i+1}"><h2>{i+1}. {e(n)}</h2><p>{txt}</p></div>'
    return (pagehead('Terms and Conditions', NAME, 'Effective Date: December 4, 2024 · Last Updated: January 18, 2026')
            + f'''<section class="terms"><div class="wrap terms-grid">
<nav class="toc" aria-label="Contents"><p class="toc-h">Contents</p><ol>{toc}</ol></nav>
<div class="terms-body"><p class="draft">Draft: the section text below is a short summary. Paste the full wording from the current terms page before launch.</p>{secs}</div>
</div></section>
''')

PAGE_BODY = {'index': home, 'services': lambda t: services_page(), 'gallery': lambda t: gallery_page(),
             'about': lambda t: about_page(), 'contact': lambda t: contact_page(), 'blog': lambda t: blog_page(),
             'terms': lambda t: terms_page()}
TITLES = {'index': f'{NAME} | The Colony, TX', 'services': 'HVAC Services', 'gallery': 'HVAC Gallery', 'about': 'About Us',
          'contact': 'Contact Us', 'blog': 'Blog', 'terms': 'Terms and Conditions'}
DESC = ('Family-owned HVAC repair, maintenance and installation in The Colony and Denton County, TX. '
        '15+ years experience, insured and fully licensed, financing available. Call 214-466-7545.')

def build():
    for t in THEMES:
        d = os.path.join(OUT, t['key']); os.makedirs(d, exist_ok=True)
        for page, fn in PAGE_BODY.items():
            title = TITLES[page] if page == 'index' else f'{TITLES[page]} | {NAME}'
            doc = head(t, title, DESC) + chrome_top(t, page) + fn(t) + chrome_bottom()
            open(os.path.join(d, page + '.html'), 'w').write(doc)
    cards = ''.join(f'''<a class="opt" href="{t['key']}/index.html"><img src="assets/thumbs/{t['key']}.jpg" alt="Homepage of option {t['n']}, {t['name']}"><span class="opt-n">Option {t['n']}</span><b>{t['name']}</b><span class="opt-b">{t['blurb']}</span></a>''' for t in THEMES)
    open(os.path.join(OUT, 'index.html'), 'w').write(f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Cooling Wizards website options</title>
<meta name="robots" content="noindex">
<style>
*{{box-sizing:border-box}}
body{{margin:0;font:17px/1.55 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;color:#1b2422;background:#f4f5f4}}
main{{max-width:1200px;margin:0 auto;padding:48px max(5vw,16px) 64px}}
h1{{font-size:clamp(30px,4vw,44px);line-height:1.1;margin:0 0 10px}}
.sub{{margin:0 0 36px;color:#4d5a58;max-width:44em}}
.grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,220px),1fr));gap:24px}}
.opt{{display:flex;flex-direction:column;background:#fff;border:1px solid #d9dfdd;text-decoration:none;color:inherit}}
.opt:hover{{border-color:#2f4f4f}}.opt:focus-visible{{outline:3px solid #2f4f4f;outline-offset:2px}}
.opt img{{width:100%;aspect-ratio:16/11;object-fit:cover;object-position:top;display:block;border-bottom:1px solid #d9dfdd}}
.opt-n{{margin:16px 18px 0;font-size:14px;color:#4d5a58}}
.opt b{{margin:2px 18px 6px;font-size:21px}}
.opt-b{{margin:0 18px 20px;font-size:15px;color:#4d5a58}}
footer{{margin-top:40px;font-size:14px;color:#4d5a58}}
</style>
</head>
<body>
<main>
<h1>Cooling Wizards website options</h1>
<p class="sub">Four design options for coolingwizardsheatingandair.com. Each one has the same seven pages and the same content, photos and contact details. Open one and click around; there's a link at the top of every page back to this list.</p>
<div class="grid">{cards}</div>
<footer>Preview only. The quote forms open an email instead of sending, and these pages are hidden from search engines.</footer>
</main>
</body>
</html>
''')
    print('built', len(THEMES) * len(PAGE_BODY), 'pages')

if __name__ == '__main__':
    build()
