#!/usr/bin/env python3
"""Generates the service pages and the portfolio page. Run: python3 build.py"""
import json, pathlib
ROOT = pathlib.Path(__file__).parent

PHONE = "734-968-9290"
TEL = "+17349689290"

SERVICES = [
 dict(slug="mechanical-repair", name="Mechanical & Repair", short="Mechanical repair",
  title="Auto Repair in Garden City, MI",
  desc="Honest auto repair in Garden City, MI. Engine work, leaks, brake fixes and general repair from a Metro Detroit-owned, Michigan-certified shop with 25+ years of experience.",
  h1="Auto repair you can trust.",
  intro="Every vehicle that comes into our shop gets checked over, and we do everything we can to get it fixed right the first time.",
  body=["When something goes wrong with your car, you want a straight answer, not a runaround. At Green's Auto we look the vehicle over, explain what we found in plain language, and give you the price before any work starts.",
        "We have been doing this in Metro Detroit for over 25 years, and we are certified with the State of Michigan. Daily drivers, work trucks and weekend cars all get the same attention."],
  handle=["Engine repair","Fluid and oil leaks","Brake repair and replacement","General mechanical repair","Vehicle inspections"],
  faqs=[("How do I know what is wrong with my car?","Bring it in or call us. We check the vehicle over and tell you what we find before doing any work."),
        ("Will you give me a price first?","Yes. You get the price before work begins, so there are no surprises."),
        ("Do I need an appointment?","Not for most repairs. Call or stop by, and call ahead for bigger jobs so we can set time aside.")],
  related=["oil-brake-service","welding-fabrication"]),
 dict(slug="oil-brake-service", name="Oil & Brake Service", short="Oil and brake service",
  title="Oil Change & Brake Service in Garden City, MI",
  desc="Oil changes, brake checks and brake replacement in Garden City, MI. Fair prices, evening and weekend hours at Green's Auto.",
  h1="Oil and brakes, done right.",
  intro="The basics keep your vehicle safe and reliable. We check your oil and brakes, and handle oil changes and brake replacement at a fair price.",
  body=["Routine maintenance is the cheapest way to avoid big repair bills. We check your oil and your brakes every time, and tell you honestly what needs attention now and what can wait.",
        "With evening and weekend hours, you can get it done without taking time off work."],
  handle=["Oil changes","Oil level and condition checks","Brake inspections","Brake pad and brake replacement"],
  faqs=[("Can I just stop by for an oil change?","Yes, give us a call or come by. We are open daily."),
        ("How do I know if my brakes need work?","Squealing, grinding or a soft pedal are warning signs. We will inspect them and show you what we find."),
        ("Do you work evenings and weekends?","Yes, we are open seven days a week with flexible hours.")],
  related=["mechanical-repair","classic-car-restoration"]),
 dict(slug="classic-car-restoration", name="Classic Car Restoration", short="Classic car restoration",
  title="Classic Car Restoration in Garden City, MI",
  desc="Classic car, hot rod and old-school restoration near Detroit. Mechanical work, welding and custom finishing under one roof at Green's Auto in Garden City, MI.",
  h1="Bring the classic back.",
  intro="Classic car, hot rod, old school or new school. If it needs some real TLC, call us and set up an appointment.",
  body=["Restoration is the work we are proudest of. A project car deserves a shop that understands the mechanical side, the welding and fabrication, and the finishing details.",
        "Because all of it happens in one garage, there are no hand-offs between shops and no lost time. You talk to the people doing the work."],
  handle=["Classic and muscle car restoration","Hot rod and old-school builds","Mechanical rebuild and repair","Welding and fabrication","Chrome and vinyl wraps, decals and lettering"],
  faqs=[("Do I need to call before bringing a project in?","Yes. Call and set up an appointment so we can give your project the time it deserves."),
        ("Can you handle the welding and the mechanical work?","Yes. Mechanical, welding and custom finishing are all done in-house."),
        ("Can you finish a build with a wrap or decals?","Yes. We do chrome wraps, vinyl wraps and custom decals.")],
  related=["welding-fabrication","vehicle-wraps"]),
 dict(slug="welding-fabrication", name="Welding & Fabrication", short="Welding and fabrication",
  title="Welding & Custom Fabrication in Garden City, MI",
  desc="Custom welding and fabrication in Garden City, MI. Repairs, brackets and one-off projects from Green's Auto, a Metro Detroit-owned shop.",
  h1="If it can be welded, we can talk.",
  intro="We take on a wide variety of welding projects. Call us and tell us how we can help.",
  body=["From repairs to one-off custom pieces, welding is a core part of what we do. Because we are a full mechanic shop too, we understand how a fabrication job has to work on a real vehicle.",
        "Not sure if your project is something we can do? Call and describe it. We will tell you honestly."],
  handle=["Welding repairs","Custom fabrication","Project and restoration welding","Custom one-off pieces"],
  faqs=[("What kinds of welding do you do?","A wide variety. Call us and describe your project and we will tell you if we can help."),
        ("Can you weld as part of a restoration?","Yes. Welding is a regular part of our restoration work."),
        ("How do I get a price?","Call or send a request with a description. We will quote the job before starting.")],
  related=["classic-car-restoration","mechanical-repair"]),
 dict(slug="vehicle-wraps", name="Chrome & Vinyl Wraps", short="Vehicle wraps",
  title="Vehicle Wraps in Garden City, MI | Chrome & Vinyl",
  desc="Chrome and vinyl vehicle wraps in Garden City, MI. Change the look of your car, truck or work vehicle with Green's Auto.",
  h1="Change the whole look.",
  intro="We offer chrome wraps and vinyl wraps, so you can transform your vehicle without touching the paint.",
  body=["A wrap is one of the fastest ways to completely change how a vehicle looks. Chrome for a statement, vinyl in the color and finish you want.",
        "Because we are also a mechanic and fabrication shop, we can take care of the vehicle itself while it is here."],
  handle=["Chrome wraps","Vinyl wraps","Full and partial wraps","Business and fleet vehicles"],
  faqs=[("What types of wrap do you offer?","Chrome wraps and vinyl wraps."),
        ("Can a wrap be used on a work vehicle?","Yes. Many customers wrap trucks and vans to advertise their business."),
        ("How do I get a quote?","Call us or send a request with your vehicle and what you have in mind.")],
  related=["custom-decals","classic-car-restoration"]),
 dict(slug="custom-decals", name="Custom Decals", short="Custom decals",
  title="Custom Decals & Vehicle Graphics in Garden City, MI",
  desc="Custom decals, lettering and vehicle graphics in Garden City, MI from Green's Auto. For personal builds and business vehicles.",
  h1="Sharp graphics that last.",
  intro="From racing stripes to custom lettering, we make decals that make your vehicle stand out.",
  body=["Decals are a simple way to add personality to a build or put your business name on the road.",
        "Tell us what you have in mind, whether it is a personal project or a company vehicle, and we will help you get it right."],
  handle=["Custom decals","Racing stripes","Lettering","Business graphics for vehicles"],
  faqs=[("Can you make decals for my business vehicle?","Yes. Call us with your idea and we will help."),
        ("Can I combine decals with a wrap?","Yes. Many of our customers do both."),
        ("How long does it take?","It depends on the design. Call us and we will give you a realistic timeline.")],
  related=["vehicle-wraps","classic-car-restoration"]),
]
BY_SLUG = {s["slug"]: s for s in SERVICES}

OG = '''<link rel="apple-touch-icon" href="assets/apple-touch-icon.png">
<link rel="canonical" href="{base}{page}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Green's Auto">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{base}{page}">
<meta property="og:image" content="{base}assets/og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{base}assets/og.jpg">'''

PHONE_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z"/></svg>'

def head(title, desc, extra="", page=""):
    og = OG.format(base="https://bilalnaveed20023.github.io/greens-auto/", page=page, title=title.replace('&','&amp;').replace('"','&quot;')+" | Green\'s Auto", desc=desc)
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} | Green's Auto</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#0a0c0a">
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
{og}
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@500;600;700;800&family=Barlow:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="styles.css">
{extra}
</head>
<body class="sub">
<a class="skip" href="#main">Skip to content</a>
<header class="nav is-solid" id="nav">
  <div class="wrap nav__in">
    <a class="brand" href="index.html" aria-label="Green's Auto home"><img src="assets/logo.png" alt="Green's Auto" width="1303" height="355"></a>
    <nav class="nav__links" aria-label="Primary">
      <a href="index.html#services">Services</a>
      <a href="work.html">Our Work</a>
      <a href="index.html#why">Why Green's</a>
      <a href="index.html#faq">FAQ</a>
      <a href="index.html#visit">Visit</a>
    </nav>
    <a class="btn btn--sm btn--solid nav__cta" href="tel:{TEL}">{PHONE_SVG} {PHONE}</a>
  </div>
</header>
<main id="main">
'''

def foot():
    return f'''</main>
<footer class="foot">
  <div class="wrap foot__in">
    <div>
      <a class="brand" href="index.html" aria-label="Green's Auto home"><img src="assets/logo.png" alt="Green's Auto" width="1303" height="355"></a>
      <p>Trustworthy, Metro Detroit-owned mechanic shop.</p>
    </div>
    <div>
      <p>32625 Industrial Road<br>Garden City, MI 48135</p>
      <p><a href="tel:{TEL}">{PHONE}</a></p>
    </div>
    <p class="foot__copy">&copy; <span id="yr">2026</span> Green's Auto, LLC</p>
  </div>
</footer>
<a class="callbar" href="tel:{TEL}" aria-label="Call Green's Auto">{PHONE_SVG} Call now &middot; {PHONE}</a>
<script src="script.js"></script>
{{EXTRA_JS}}
</body>
</html>
'''

QV = {"mechanical-repair":"repair","oil-brake-service":"oil-brake","classic-car-restoration":"restoration","welding-fabrication":"welding","vehicle-wraps":"wrap","custom-decals":"decals"}

def cta(slug=None):
    q = f"?service={QV[slug]}" if slug else ""
    return f'''<section class="cta reveal">
  <div class="wrap cta__in">
    <h2>Ready when you are.</h2>
    <p>Call for the fastest answer, or send us the details and we will get back to you.</p>
    <div class="hero__actions">
      <a class="btn btn--solid" href="tel:{TEL}">{PHONE_SVG} Call {PHONE}</a>
      <a class="btn btn--ghost" href="index.html{q}#visit">Request a quote</a>
    </div>
  </div>
</section>
'''

def service_page(s):
    ld = json.dumps({"@context":"https://schema.org","@type":"Service","name":s["name"],
        "provider":{"@type":"AutoRepair","name":"Green's Auto, LLC","telephone":"+1-734-968-9290",
        "address":{"@type":"PostalAddress","streetAddress":"32625 Industrial Rd","addressLocality":"Garden City","addressRegion":"MI","postalCode":"48135"}},
        "areaServed":"Metro Detroit"})
    faq_ld = json.dumps({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[
        {"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in s["faqs"]]})
    extra = f'<script type="application/ld+json">{ld}</script>\n<script type="application/ld+json">{faq_ld}</script>'
    h = head(s["title"], s["desc"], extra, s["slug"]+".html")
    handle = "\n".join(f"<li>{x}</li>" for x in s["handle"])
    body = "\n".join(f"<p>{p}</p>" for p in s["body"])
    faqs = "\n".join(f"<details{' open' if i==0 else ''}><summary>{q}</summary><p>{a}</p></details>" for i,(q,a) in enumerate(s["faqs"]))
    related = "\n".join(f'<a class="rel" href="{r}.html"><span>{BY_SLUG[r]["name"]}</span><i>&rarr;</i></a>' for r in s["related"])
    page = h + f'''
<section class="phero">
  <div class="phero__bg" aria-hidden="true"><div class="hero__grid"></div></div>
  <div class="wrap">
    <p class="crumbs"><a href="index.html">Home</a> / <a href="index.html#services">Services</a> / {s["name"]}</p>
    <p class="kicker">Garden City, MI</p>
    <h1>{s["h1"]}</h1>
    <p class="lede">{s["intro"]}</p>
    <div class="hero__actions">
      <a class="btn btn--solid" href="tel:{TEL}">{PHONE_SVG} Call {PHONE}</a>
      <a class="btn btn--ghost" href="index.html?service={QV[s["slug"]]}#visit">Get a free quote</a>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap pgrid">
    <div class="prose reveal">
      <h2>{s["name"]} at Green's Auto</h2>
      {body}
      <h3>What we handle</h3>
      <ul class="ticks">{handle}</ul>
    </div>
    <aside class="side reveal">
      <h3>Why customers choose us</h3>
      <ul class="side__list">
        <li><strong>25+ years</strong> in Metro Detroit</li>
        <li><strong>Michigan certified</strong></li>
        <li><strong>4.2&#9733;</strong> on 138 Google reviews</li>
        <li><strong>Open daily</strong>, evenings and weekends</li>
      </ul>
      <a class="btn btn--solid" href="tel:{TEL}">{PHONE_SVG} {PHONE}</a>
    </aside>
  </div>
</section>

<section class="section section--alt">
  <div class="wrap faq">
    <div class="reveal"><p class="kicker">Questions</p><h2>{s["name"]}: common questions.</h2></div>
    <div class="faq__list reveal">{faqs}</div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <p class="kicker reveal">Related services</p>
    <div class="rels reveal">{related}<a class="rel" href="work.html"><span>See our work</span><i>&rarr;</i></a></div>
  </div>
</section>
''' + cta(s["slug"]) + foot().replace("{EXTRA_JS}", "")
    (ROOT / f'{s["slug"]}.html').write_text(page)

# Portfolio slots. Add photos as assets/photos/work/<file>. Slots without a file stay as placeholders.
WORK = [
 dict(file="build-01.jpg", cat="restoration", title="Classic garage lineup", note="Restoration"),
 dict(file="build-02.jpg", cat="welding", title="Metal fabrication", note="Welding"),
 dict(file="build-03.jpg", cat="wraps", title="Custom wrap", note="Wrap"),
 dict(file="build-04.jpg", cat="restoration", title="Classic in the bay", note="Restoration"),
 dict(file="build-05.jpg", cat="decals", title="Stripes and graphics", note="Decals"),
 dict(file="build-06.jpg", cat="repair", title="Engine service", note="Repair"),
 dict(file="build-07.jpg", cat="wraps", title="Matte finish wrap", note="Wrap"),
 dict(file="build-08.jpg", cat="welding", title="Weld repair", note="Welding"),
 dict(file="build-09.jpg", cat="restoration", title="Vintage pair", note="Restoration"),
]
CATS = [("all","All work"),("restoration","Restoration"),("welding","Welding"),("wraps","Wraps"),("decals","Decals"),("repair","Repair")]

def work_page():
    h = head("Our Work: Restorations, Welding, Wraps & Custom Builds",
             "See recent restoration, welding, wrap and custom decal projects from Green's Auto in Garden City, MI.", page="work.html")
    filters = "".join(f'<button type="button" class="chip{" is-on" if k=="all" else ""}" data-filter="{k}">{v}</button>' for k,v in CATS)
    tiles = "\n".join(
      f'<figure class="w" data-cat="{w["cat"]}" data-src="assets/photos/work/{w["file"]}" data-title="{w["title"]}"><figcaption><b>{w["note"]}</b><span>{w["title"]}</span></figcaption></figure>'
      for w in WORK)
    page = h + f'''
<section class="phero">
  <div class="phero__bg" aria-hidden="true"><div class="hero__grid"></div></div>
  <div class="wrap">
    <p class="crumbs"><a href="index.html">Home</a> / Our Work</p>
    <p class="kicker">Portfolio</p>
    <h1>Built in our shop.</h1>
    <p class="lede">Restorations, welding, wraps and custom finishing from the garage in Garden City.</p>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="chips reveal" role="group" aria-label="Filter projects">{filters}</div>
    <div class="wgrid" id="wgrid">
{tiles}
    </div>
    <p class="wempty" id="wempty" hidden>No projects in this category yet.</p>
  </div>
</section>
''' + cta() + '''<div class="lb" id="lb" hidden role="dialog" aria-modal="true" aria-label="Project photo">
  <button class="lb__x" id="lbx" aria-label="Close">&times;</button>
  <button class="lb__n lb__n--p" id="lbp" aria-label="Previous">&#8249;</button>
  <img id="lbi" alt="">
  <button class="lb__n lb__n--n" id="lbn" aria-label="Next">&#8250;</button>
  <p id="lbc"></p>
</div>
''' + foot().replace("{EXTRA_JS}", '<script src="work.js"></script>')
    (ROOT / "work.html").write_text(page)

for s in SERVICES: service_page(s)
work_page()
(ROOT / "assets/photos/work").mkdir(parents=True, exist_ok=True)
print("built", len(SERVICES), "service pages + work.html")
