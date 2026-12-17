#!/usr/bin/env python3
"""Generates the static pages in ../site from the content below. Run: python3 tools/build.py
Output is plain HTML — deploying needs no build step. Edit wording here (or in the HTML), then re-run."""
import os, re, json, html, datetime
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "site")
SITE = "https://princeways.com"          # CONFIRM final domain, then re-run
CFG = open(os.path.join(ROOT, "site-config.js"), encoding="utf8").read()
def cfg(k, d):
    m = re.search(k + r'\s*:\s*"([^"]*)"', CFG)
    return m.group(1) if m and m.group(1) else d
EMAIL = cfg("email", "hello@princeways.com")
HOURS = cfg("hours", "Mon–Sat, 8:00 AM–6:00 PM CT")
TODAY = datetime.date.today().isoformat()
OG = os.path.exists(os.path.join(ROOT, "og-image.png"))
TOUCH = os.path.exists(os.path.join(ROOT, "apple-touch-icon.png"))
# Motion libraries are self-hosted and pinned in site/vendor (no CDN, nothing updates underneath you).
VENDOR = ["/vendor/gsap-3.15.1.min.js", "/vendor/ScrollTrigger-3.15.1.min.js", "/vendor/lenis-1.1.13.min.js"]
RV = " data-rv"      # below-the-fold rise-in      (see site/motion.js)
HERO = " data-hero"  # hero intro sequence

SERVICES = {
 "haulage": dict(name="Haulage", h1="Heavy loads, <em>moved properly.</em>",
  desc="Haulage in Winnipeg and across Manitoba: materials, equipment, furniture loads and freight, with an itemised quote before work begins.",
  lede="Bulk and heavy loads moved across Winnipeg and Manitoba: construction material, equipment, furniture loads and general freight.",
  pts=["Local and provincial hauls", "Equipment, materials and freight loads", "Loading support and careful securing", "An itemised price before work begins"],
  faq=[("What affects the price of a haul?", "Distance, load size and weight, and access at both ends. Send those details and we price the specific job, line by line."), ("Can you haul outside Winnipeg?", "Yes, across Manitoba. Ontario routes are quoted per load on request.")]),
 "moving": dict(name="Moving", h1="Homes and offices, <em>moved with care.</em>",
  desc="Home and office moving in Winnipeg, Manitoba: packing, loading, transport and furniture set-up, with transparent itemised quotes.",
  lede="House, apartment and office moves, handled by one coordinator from your first message to the last box.",
  pts=["House and apartment moves", "Office and commercial relocations", "Packing, wrapping and furniture protection", "Furniture assembly on arrival"],
  faq=[("How do I get a moving quote?", "Send the quote form with your addresses, date and a list of larger items. We reply with an itemised price."), ("Can you help with a truck-only rental?", "We can help you work out the truck size you need and point you to a rental provider such as U-Haul. U-Haul is a trademark of its owner; PrinceWays is not affiliated with it.")]),
 "logistics": dict(name="Logistics &amp; Deliveries", h1="Deliveries and freight, <em>coordinated.</em>",
  desc="Deliveries and freight coordination in Winnipeg and Manitoba: scheduled deliveries, courier, parcels and pallets, quoted per job.",
  lede="Scheduled deliveries and freight coordination for businesses and households, picked up and delivered to the door.",
  pts=["Scheduled and same-day deliveries, subject to availability", "Courier, parcels and pallet freight", "Inside delivery on request", "Manitoba routes, Ontario on request"],
  faq=[("Do you offer same-day delivery?", "Where schedules allow. Tell us the pickup, drop-off and deadline and we confirm what is possible before you commit."), ("Can you deliver to Ontario?", "Ontario routes are available on request and priced per load.")]),
 "landscaping": dict(name="Landscaping", h1="Yards and grounds, <em>through every season.</em>",
  desc="Landscaping in Winnipeg, Manitoba: lawn care, seasonal clean-ups and grounds maintenance for homes and businesses.",
  lede="Care for yards, grounds and outdoor spaces through Winnipeg's four very different seasons.",
  pts=["Lawn care and seasonal clean-ups", "Garden and grounds maintenance", "Snow-season readiness support", "One-off jobs or regular visits"],
  faq=[("Can landscaping be combined with a move?", "Yes. A yard reset at your new place is a common add-on; mention it in the form and we quote it together.")]),
 "cleaning": dict(name="Cleaning", h1="Clean spaces, <em>homes and workplaces.</em>",
  desc="Commercial and private cleaning in Winnipeg, Manitoba: offices, homes, deep cleans and move-in or move-out cleaning.",
  lede="Reliable cleaning for offices, businesses and homes, as a one-off deep clean or on a regular schedule.",
  pts=["Commercial and office cleaning", "Private home cleaning", "Move-in and move-out cleaning", "One-off or regular schedules"],
  faq=[("Do you clean after a move?", "Yes. Move-out and move-in cleans can be booked with a move or on their own.")]),
}
OPTIONS = ["Haulage", "Moving", "Logistics & Delivery", "Truck rental advice", "Landscaping", "Cleaning", "Something else"]
e = html.escape
IMGS = {"haulage": ("photo-1519003722824-194d4455a60c", "Freight truck hauling cargo on a highway"),
 "moving": ("photo-1553413077-190dd305871c", "Movers preparing boxes and a shipment in a warehouse"),
 "logistics": ("photo-1586528116311-ad8dd3c8310d", "Delivery worker handling parcels"),
 "landscaping": ("photo-1416879595882-3373a0480b5b", "Hands tending plants in a garden"),
 "cleaning": ("photo-1581578731548-c64695cc6952", "Cleaner sanitising a surface")}
def img(k, sizes, eager=False):
    """Uses self-hosted /images/*.webp when present (run tools/images.py), else the Unsplash originals.
    The wrapper (.pw) clips the photo so motion.js can wipe it open and drift it gently on desktop."""
    pid, alt = IMGS[k]
    if os.path.exists(os.path.join(ROOT, "images", k + "-800.webp")):
        ss = ",".join(f"/images/{k}-{w}.webp {w}w" for w in (480, 800, 1200)); src = f"/images/{k}-800.webp"
    else:
        u = lambda w: f"https://images.unsplash.com/{pid}?auto=format&fit=crop&ar=3:2&w={w}&q=75"
        ss = ",".join(f"{u(w)} {w}w" for w in (480, 800, 1200)); src = u(800)
    return f'<div class="pw" data-wipe><img class="ph" src="{src}" srcset="{ss}" sizes="{sizes}" width="800" height="533" alt="{alt}" loading="{"eager" if eager else "lazy"}" decoding="async"></div>'

def head(title, desc, path, schema=None, noindex=False):
    url = SITE + path
    og = '<meta property="og:image" content="%s/og-image.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="PrinceWays: Bringing the world to your doorstep"><meta name="twitter:image" content="%s/og-image.png">' % (SITE, SITE) if OG else ""
    touch = '<link rel="apple-touch-icon" href="/apple-touch-icon.png">' if TOUCH else ""
    ld = '<script type="application/ld+json">%s</script>' % json.dumps(schema, separators=(",", ":")) if schema else ""
    nav = "".join(f'<a href="/{k}/"{" aria-current=page" if path == f"/{k}/" else ""}>{v["name"].replace("&amp; Deliveries", "")}</a>' for k, v in SERVICES.items())
    robots = '<meta name="robots" content="noindex">' if noindex else ""
    return f"""<!DOCTYPE html>
<html lang="en-CA"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}">
<link rel="canonical" href="{url}">{robots}
<meta name="theme-color" content="#F8F5F1">
<meta property="og:type" content="website"><meta property="og:site_name" content="PrinceWays"><meta property="og:locale" content="en_CA">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:url" content="{url}">{og}
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">{touch}
<link rel="preload" href="/fonts/inter.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/fonts/dm-sans.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/styles.css"><link rel="stylesheet" href="/editor.css"><script src="/js-flag.js"></script>{ld}
</head><body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-header"><div class="wrap bar">
<a class="logo brand-lockup" href="/" aria-label="PrinceWays home"><img class="brand-mark" src="/globe.png" alt="" width="260" height="206"><span>Prince<span>Ways</span></span></a>
<nav class="nav" id="nav" aria-label="Primary" data-lenis-prevent>{nav}</nav>
<div class="bar-actions"><a class="phone" data-cfg="phone" href="/quote/" hidden></a><a class="btn sm" href="/quote/" aria-label="Get a free quote"><span class="x">Get a free&nbsp;</span>quote</a>
<button class="menu-btn" id="navToggle" type="button" aria-expanded="false" aria-controls="nav">Menu</button></div>
</div></header><main id="main">"""

def foot(fab=True):
    links = "".join(f'<a href="/{k}/">{v["name"]}</a>' for k, v in SERVICES.items())
    fab_html = '<a class="btn fab" href="/quote/">Get a free quote</a>' if fab else ""
    vend = "".join(f'<script src="{s}" defer></script>' for s in VENDOR)
    return f"""</main>
<footer class="site-footer"><div class="wrap fgrid">
<div><a class="logo logo-plate" href="/" aria-label="PrinceWays home"><img class="brand-logo brand-logo-lg" src="/logo.png" alt="PrinceWays" width="480" height="436"></a><p>Bringing the world to your doorstep. Haulage, moving, logistics, landscaping and cleaning, launching in Winnipeg, Manitoba.</p></div>
<nav aria-label="Services"><h2>Services</h2>{links}<a href="/#car-rental">Car rental (coming soon)</a></nav>
<div><h2>Contact</h2><p>Winnipeg, Manitoba, Canada</p><a data-cfg="email" href="mailto:{EMAIL}">{EMAIL}</a><p data-cfg="hours">{HOURS}</p><a class="btn wa sm" data-cfg="wa" href="/quote/" hidden>WhatsApp us</a></div>
</div><div class="wrap fbot"><p>© <span id="year">2026</span> PrinceWays</p><p><a href="/quote/">Free quote</a> · <a href="/privacy/">Privacy</a> · <a href="#" id="pw-edit-link">Site editor</a></p></div></footer>{fab_html}
<script src="/site-config.js"></script><script src="/script.js" defer></script>{vend}<script src="/motion.js" defer></script><script src="/editor.js" defer></script></body></html>"""

def write(path, content):
    d = os.path.join(ROOT, path.strip("/"))
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w", encoding="utf8").write(content)

def steps():
    return f"""<ol class="steps"><li{RV}><h3>Tell us the job</h3><p>Where from, where to, when, and what. Use the form, email or WhatsApp.</p></li>
<li{RV}><h3>Get an itemised quote</h3><p>One clear price with every line listed, before any work is booked.</p></li>
<li{RV}><h3>We schedule and handle it</h3><p>One coordinator confirms the date and sees the job through.</p></li></ol>"""

def faq(items):
    return "".join(f"<details{RV}><summary>{q}</summary><p>{a}</p></details>" for q, a in items)

def qlink(s): return "/quote/?service=" + s.replace(" ", "%20").replace("&", "%26")

def route_band():
    """Decorative route line linking the three lead services. Nodes sit at the column centres of the 3-card grid
    below; motion.js draws it as you scroll and lights each card as the dot arrives. Hidden below 900px."""
    pts = [(0, 54), (160, 22), (330, 60), (500, 22), (670, 60), (840, 22), (1000, 54)]
    d = f"M{pts[0][0]} {pts[0][1]}"
    for i in range(len(pts) - 1):   # Catmull-Rom -> cubic Bezier, so the curve passes exactly through every point
        p0, p1, p2, p3 = pts[max(i - 1, 0)], pts[i], pts[i + 1], pts[min(i + 2, len(pts) - 1)]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d += f"C{c1[0]:.1f} {c1[1]:.1f} {c2[0]:.1f} {c2[1]:.1f} {p2[0]} {p2[1]}"
    nodes = "".join(f'<circle class="r-node" cx="{x}" cy="{y}" r="7"/>' for x, y in (pts[1], pts[3], pts[5]))
    return (f'<div class="routeband" aria-hidden="true"><svg viewBox="0 -12 1000 100" focusable="false"><path class="r-base" d="{d}"/>'
            f'<path class="r-prog" pathLength="1" d="{d}"/>{nodes}<circle class="r-ring" r="7"/><circle class="r-dot" r="6"/></svg></div>')

# ---------- home ----------
home_faq = [("How much does a job cost?", "It depends on distance, load size and access, so every quote is itemised. Send the details and we price your specific job."),
 ("How do I book?", "Send a quote request, email us, or message us on WhatsApp. We confirm availability for your date, agree the price in writing, then schedule the job."),
 ("Which areas do you cover?", "Winnipeg and Manitoba. Ontario routes are available on request and priced per load."),
 ("Is car rental available?", "Not yet. Join the notify list below and we will email you once when bookings open.")]
org = {"@context": "https://schema.org", "@type": "MovingCompany", "name": "PrinceWays", "url": SITE + "/", "slogan": "Bringing the world to your doorstep",
 "description": "Haulage, moving, logistics and deliveries, landscaping, and commercial and private cleaning in Winnipeg, Manitoba.",
 "email": EMAIL, "logo": SITE + "/logo.png", "areaServed": [{"@type": "City", "name": "Winnipeg"}, {"@type": "AdministrativeArea", "name": "Manitoba"}],
 "address": {"@type": "PostalAddress", "addressLocality": "Winnipeg", "addressRegion": "MB", "addressCountry": "CA"},
 "openingHoursSpecification": [{"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"], "opens": "08:00", "closes": "18:00"}]}
def card(k, v):
    return f'<a class="card svc nodeco" data-rv href="/{k}/">{img(k, "(max-width:900px) 100vw, 33vw")}<div class="sb"><h3>{v["name"]}</h3><p>{v["lede"]}</p><span class="more">Learn more</span></div></a>'
cards = "".join(card(k, v) for k, v in list(SERVICES.items())[:3])
cards2 = "".join(card(k, v) for k, v in list(SERVICES.items())[3:])
ROUTE = '<svg class="route" viewBox="0 0 1200 300" preserveAspectRatio="none" aria-hidden="true" focusable="false"><path d="M-10 250C220 120 420 270 640 180S980 90 1210 190" fill="none" stroke="#4F85F6" stroke-width="2" stroke-dasharray="8 10"/></svg>'
body = f'''<section class="hero">{ROUTE}<div class="wrap hero-grid"><div>
<p class="tag"{HERO}>Launching in Winnipeg, Manitoba</p>
<h1{HERO}>Bringing the <em>world</em> to your doorstep.</h1>
<p class="lede"{HERO}>Haulage, moving and logistics, quoted line by line and handled by one point of contact from first message to final delivery.</p>
<div class="row"{HERO}><a class="btn" href="/quote/">Get a free quote</a><a class="btn ghost" href="#services">Explore services</a></div>
<ul class="points"{HERO}><li>Itemised quotes</li><li>One coordinator per job</li><li>Based in Winnipeg</li></ul></div>
<aside class="card lift"{HERO} aria-labelledby="hc"><h2 id="hc" class="t-sm">Tell us what needs to move.</h2>
<ul class="facts"><li><span>Haulage</span><strong>Heavy and bulk loads</strong></li><li><span>Moving</span><strong>Homes and offices</strong></li><li><span>Logistics</span><strong>Deliveries and freight</strong></li></ul>
<a class="btn full" href="/quote/">Request my quote</a><p class="note center">Free, no obligation. Itemised price, no hidden fees.</p></aside></div></section>
<section class="sec alt" id="services"><div class="wrap"><div class="head"{RV}><span class="kick">What we do</span><h2>Haulage, moving and logistics, <em>under one roof.</em></h2>
<p class="lede">Most companies make you juggle a truck, a mover and a courier. We give you one coordinator and one clear quote.</p></div>
{route_band()}<div class="grid3">{cards}</div><div class="head subhead"{RV}><h3>Also from PrinceWays</h3></div><div class="grid2">{cards2}</div></div></section>
<section class="sec dark" id="how"><div class="wrap"><div class="head"{RV}><span class="kick">How it works</span><h2>Three steps. <em>No drama.</em></h2></div>{steps()}</div></section>
<section class="sec"><div class="wrap split"><div{RV}><span class="kick">Where we work</span><h2>Based in Winnipeg, <em>working across Manitoba.</em></h2>
<p class="lede">Winnipeg and Manitoba jobs are our focus. Ontario routes are available on request and priced per load.</p><p class="mt15"><a class="btn ghost" href="/quote/">Check your area</a></p></div>
<div class="cols"{RV}><div><h3>Winnipeg</h3><ul class="muted"><li>Downtown and Osborne</li><li>St. Boniface, St. Vital</li><li>Charleswood, Tuxedo</li><li>Transcona</li></ul></div>
<div><h3>Manitoba</h3><ul class="muted"><li>Selkirk, Steinbach</li><li>Portage la Prairie</li><li>Brandon</li><li>Other towns on request</li></ul></div>
<div><h3>Ontario</h3><ul class="muted"><li>On request</li><li>Priced per load</li></ul></div></div></div></section>
<section class="sec alt" id="car-rental"><div class="wrap"><div class="card dark-card"{RV}><div class="split"><div><h2>Car rental is on the way.</h2>
<p>We are building a rental fleet for later. Leave your email and we will write to you once, when bookings open.</p></div>
<form name="notify" method="POST" action="/thank-you/" data-netlify="true" netlify-honeypot="bot-field"><input type="hidden" name="form-name" value="notify"><p hidden><label>Leave blank <input name="bot-field"></label></p>
<label class="sr-only" for="nemail">Email address</label><input id="nemail" name="email" type="email" required autocomplete="email" placeholder="you@example.com">
<label class="check"><input type="checkbox" name="consent" value="yes" required> <span>I agree to receive one email from PrinceWays when car rental opens. <a href="/privacy/">Privacy</a></span></label>
<button class="btn" type="submit">Notify me</button></form></div></div></div></section>
<section class="sec"><div class="wrap narrow"><div class="head"{RV}><span class="kick">Questions</span><h2>Before you ask</h2></div>{faq(home_faq)}</div></section>
<section class="sec alt"><div class="wrap cta"{RV}><h2>Ready when you are.</h2><p class="lede">Send the details and get an itemised quote, usually within one business day.</p><div class="row"><a class="btn" href="/quote/">Get a free quote</a><a class="btn wa" data-cfg="wa" href="/quote/" hidden>WhatsApp us</a></div></div></section>'''
write("/", head("PrinceWays | Haulage, Moving &amp; Logistics in Winnipeg, Manitoba", "Haulage, moving, logistics, landscaping and cleaning in Winnipeg, Manitoba. Get a free, itemised quote with no hidden fees.", "/", org) + body + foot())

# ---------- service pages ----------
for k, v in SERVICES.items():
    plain = v["name"].replace("&amp;", "&")
    sch = {"@context": "https://schema.org", "@type": "Service", "name": plain, "serviceType": plain, "description": v["desc"],
           "provider": {"@type": "Organization", "name": "PrinceWays", "url": SITE + "/"}, "areaServed": [{"@type": "City", "name": "Winnipeg"}, {"@type": "AdministrativeArea", "name": "Manitoba"}]}
    others = "".join(f'<a class="more mr" href="/{o}/">{ov["name"]}</a>' for o, ov in SERVICES.items() if o != k)
    opt = "Logistics & Delivery" if k == "logistics" else plain
    ticks = "".join(f"<li>{p}</li>" for p in v["pts"])
    b = f'''<section class="hero pb3"><div class="wrap hero-grid"><div><p class="tag"{HERO}>Winnipeg &amp; Manitoba</p><h1{HERO}>{v["h1"]}</h1><p class="lede"{HERO}>{v["lede"]}</p>
<ul class="ticks"{HERO}>{ticks}</ul><div class="row"{HERO}><a class="btn" href="{qlink(opt)}">Get a {plain.lower()} quote</a></div></div><div>{img(k, "(max-width:900px) 100vw, 45vw", True)}</div></div></section>
<section class="sec dark"><div class="wrap"><div class="head"{RV}><span class="kick">How a quote works</span><h2>From first message to <em>booked job.</em></h2></div>{steps()}</div></section>
<section class="sec"><div class="wrap narrow"><div class="head"{RV}><span class="kick">Good to know</span><h2>Common questions</h2></div>{faq(v["faq"])}<p class="muted mt25">Other services:</p><p>{others}</p></div></section>'''
    write(f"/{k}/", head(f'{plain} in Winnipeg, Manitoba | PrinceWays', v["desc"], f"/{k}/", sch) + b + foot())

# ---------- quote ----------
def fld(i, label, typ="text", req=False, ph="", ac=""):
    r = f' required aria-describedby="{i}-err"' if req else ""
    star = ' <span aria-hidden="true">*</span>' if req else ""
    msg = f'<p class="err" id="{i}-err" hidden>Enter your {label.lower()}.</p>' if req else ""
    ph_a = ' placeholder="%s"' % ph if ph else ""
    ac_a = ' autocomplete="%s"' % ac if ac else ""
    return f'<div class="field"><label for="{i}">{label}{star}</label><input id="{i}" name="{i}" type="{typ}"{r}{ph_a}{ac_a}>{msg}</div>'

opts = "".join(f'<option value="{e(o)}">{e(o)}</option>' for o in OPTIONS)
form = f"""<form class="card lift" name="quote" method="POST" action="/thank-you/" data-netlify="true" netlify-honeypot="bot-field" data-enhance novalidate>
<input type="hidden" name="form-name" value="quote"><p hidden><label>Leave blank <input name="bot-field"></label></p>
<div class="fr"><div class="field"><label for="service">Service <span aria-hidden="true">*</span></label><select id="service" name="service" required aria-describedby="service-err"><option value="">Select a service</option>{opts}</select><p class="err" id="service-err" hidden>Choose a service.</p></div>
<div class="field"><label for="date">Preferred date</label><input id="date" name="date" type="date"></div></div>
{fld("pickup", "Pickup or job address", "text", True, "e.g. Osborne Village, Winnipeg", "street-address")}
<div class="field"><label for="dropoff">Drop-off address <span class="muted">(moves and deliveries)</span></label><input id="dropoff" name="dropoff" type="text" placeholder="e.g. Charleswood, Winnipeg"></div>
<div class="fr">{fld("fullname", "Name", "text", True, "", "name")}{fld("phone", "Phone", "tel", True, "(204) 555-0123", "tel")}</div>
{fld("email", "Email", "email", False, "you@example.com", "email")}
<div class="field"><label for="details">Tell us about the job</label><textarea id="details" name="details" rows="4" data-lenis-prevent placeholder="e.g. 2-bedroom apartment, sofa and washer/dryer, 3rd floor with elevator"></textarea></div>
<p class="err" id="sendErr" role="alert" hidden>We could not send that. Please email <a data-cfg="email" href="mailto:{EMAIL}">{EMAIL}</a> with the same details and we will reply.</p>
<button class="btn full" type="submit">Send my quote request</button>
<p class="note">We use your details only to reply to this request. <a href="/privacy/">Privacy</a></p></form>
<div class="card sent" id="sent" tabindex="-1" role="status" hidden><h2 class="t-md">Request received</h2><p>Thank you. We will reply by phone or email during business hours, usually within one business day.</p>
<a class="btn wa" id="sentWa" href="/quote/" hidden>Continue on WhatsApp</a></div>"""
b = f'''<section class="hero pb3"><div class="wrap split"><div><p class="tag"{HERO}>Free, no obligation</p><h1{HERO}>Tell us what needs to <em>move.</em></h1>
<p class="lede"{HERO}>Fill in the form and we reply with an itemised quote. Prefer to talk? Email us or message on WhatsApp once our Canadian line is live.</p>
<ul class="contact"{HERO}><li><strong>Service area</strong><span>Winnipeg, Manitoba. Ontario on request</span></li><li><strong>Email</strong><span><a data-cfg="email" href="mailto:{EMAIL}">{EMAIL}</a></span></li><li><strong>Hours</strong><span data-cfg="hours">{HOURS}</span></li></ul>
<a class="btn wa" data-cfg="wa" href="/quote/" hidden>Message us on WhatsApp</a></div><div{HERO}>{form}</div></div></section>'''
write("/quote/", head("Get a Free Quote | PrinceWays Winnipeg", "Request a free, itemised quote for haulage, moving, logistics, landscaping or cleaning in Winnipeg, Manitoba.", "/quote/") + b + foot(False))

# ---------- privacy / thank-you / 404 ----------
priv = f'''<section class="hero pb5"><div class="wrap narrow"><h1>Privacy</h1><p class="lede muted">Last updated {TODAY}. Plain-language summary; have it reviewed before launch.</p>
<h3 class="mt25">What we collect</h3><p>Only what you type into our forms: name, phone, email, addresses and job details for a quote request, or your email for the car-rental notify list.</p>
<h3 class="mt2">How we use it</h3><p>To reply to your request and schedule the job. Notify-list emails are used once, to tell you when car rental opens, and only if you ticked the consent box. We do not sell your information.</p>
<h3 class="mt2">Where it is stored</h3><p>Form submissions are received through our hosting provider (Netlify) and delivered to our inbox. This site does not use advertising cookies or analytics at present.</p>
<h3 class="mt2">Your choices</h3><p>Email <a data-cfg="email" href="mailto:{EMAIL}">{EMAIL}</a> to see, correct or delete your information, or to be removed from the notify list.</p></div></section>'''
write("/privacy/", head("Privacy | PrinceWays", "How PrinceWays collects and uses the information you send through our quote and notify forms.", "/privacy/") + priv + foot())
write("/thank-you/", head("Thank you | PrinceWays", "Thanks for contacting PrinceWays.", "/thank-you/", noindex=True) + '<section class="hero"><div class="wrap narrow cta"><h1>Thank you.</h1><p class="lede">We have your request and will reply during business hours, usually within one business day.</p><div class="row"><a class="btn" href="/">Back to home</a></div></div></section>' + foot(False))
open(os.path.join(ROOT, "404.html"), "w", encoding="utf8").write(head("Page not found | PrinceWays", "That page could not be found.", "/404.html", noindex=True) + '<section class="hero"><div class="wrap narrow cta"><h1>Page not <em>found.</em></h1><p class="lede">The page you wanted has moved or never existed. Try the home page or ask for a quote.</p><div class="row"><a class="btn" href="/">Home</a><a class="btn ghost" href="/quote/">Get a quote</a></div></div></section>' + foot(False))

# ---------- sitemap / robots ----------
urls = ["/"] + [f"/{k}/" for k in SERVICES] + ["/quote/", "/privacy/"]
open(os.path.join(ROOT, "sitemap.xml"), "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>{SITE}{u}</loc><lastmod>{TODAY}</lastmod></url>\n" for u in urls) + "</urlset>\n")
open(os.path.join(ROOT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nDisallow: /thank-you/\n\nSitemap: {SITE}/sitemap.xml\n")
print("built", len(urls) + 2, "pages")
