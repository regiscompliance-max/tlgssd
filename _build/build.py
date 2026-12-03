#!/usr/bin/env python3
"""Builds the TLG website (tlgssd.com) as static pages.

Edit the content below, then run:  python3 _build/build.py
Outputs: index.html, one page per service, assets/site.css, assets/site.js
"""
import html, json, os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
E = lambda s: html.escape(s, quote=True)

PHONE, PHONE_TEL, WA = "+211 981 281 414", "+211981281414", "https://wa.me/211981281414"
EMAIL = "TLGsouthsudan@gmail.com"
REG = "COY-QPHDD7P"
OFFICE = "Medan Focus, Rock City Road, Juba, South Sudan"

SERVICES = [
 dict(slug="trading-supply", img="supply", n="one", t="General Trading and Supply", short="Trading and Supply",
  s="Sourcing and supplying the products your operations depend on.",
  alt="Illustrative image: two South Sudanese staff in a storeroom, one carrying a box while a colleague in a hi-vis vest ticks items off a supply list.",
  h="Reliable supply, sourced to your specification",
  intro="Reliable supply keeps offices, projects and programmes running. TLG sources and supplies products for client operations in Juba, working from your specification, quantities and timelines so that the right items arrive ready for use.",
  groups=[("What we supply", [
    ("Office supplies and consumables", "Everyday items that keep offices and teams working."),
    ("Branded merchandise", "Items carrying your organisation's identity for staff, partners and events."),
    ("Project materials", "Materials for projects and programmes, sourced to your list.")]),
   ("How we supply", [
    ("Sourcing to specification", "We work from your item list, quality requirements and budget to identify suitable products."),
    ("Quotations and order coordination", "Clear quotations and a single point of contact from request to delivery."),
    ("Checking before handover", "Goods are checked against the agreed list so you receive what you ordered."),
    ("Repeat and ongoing supply", "Support for recurring needs as your operations continue.")])],
  note="The product categories above are examples. Share your list and TLG will confirm what it can supply for your requirement."),
 dict(slug="branding-events", img="events", n="two", t="Corporate Branding and Event Management", short="Branding and Events",
  s="Branded materials, signage and well-run events that reflect your organisation.",
  alt="Illustrative image: a South Sudanese event professional holding a tablet directs set-up in a conference hall with rows of chairs and a lectern.",
  h="Your brand and your events, delivered with care",
  intro="How an organisation presents itself matters, from the materials on a reception desk to the room where a workshop takes place. TLG helps clients bring their brand and their events together with practical, well-coordinated delivery.",
  groups=[("Corporate branding", [
    ("Branded materials", "Materials for staff, partners and events that carry your identity."),
    ("Signage", "Signs for offices, sites and venues."),
    ("Conference and workshop branding", "Branding that keeps your identity consistent across an event.")]),
   ("Event management", [
    ("Meetings and workshops", "Practical support for working sessions and training."),
    ("Conferences and launches", "Delivery support for larger events and announcements."),
    ("Event setup and room arrangement", "Venue and room preparation so everything is ready on time."),
    ("On-the-day coordination", "Coordination on the day so your team can focus on the programme and its participants.")])],
  note=""),
 dict(slug="freight-logistics", img="logistics", n="three", t="Freight and Logistics", short="Freight and Logistics",
  s="Coordinating the movement of goods, with paperwork and timing in order.",
  alt="Illustrative image: South Sudanese logistics staff in hi-vis vests review dispatch documents at an outdoor loading area beside a truck.",
  h="Goods moved with clarity at every stage",
  intro="Getting goods where they need to be involves more than transport. TLG helps clients coordinate the movement of goods, keeping paperwork, timing and communication in order so procurement and operations teams know where things stand.",
  groups=[("Freight and logistics support", [
    ("Movement planning", "Agreeing what needs to move, from where, and by when."),
    ("Coordination of parties", "Acting as your point of contact with the people and providers handling the goods."),
    ("Dispatch documentation", "Checking dispatch paperwork against what is being sent."),
    ("Status updates", "Clear updates so you can plan around the delivery."),
    ("Supply-linked delivery", "Movement coordinated alongside a TLG supply order, so the team that sources your goods also coordinates how they reach you.")])],
  note=""),
 dict(slug="business-consultancy", img="consultancy", n="four", t="Business Consultancy", short="Business Consultancy",
  s="Practical, locally informed support for plans and operational decisions.",
  alt="Illustrative image: a South Sudanese consultant leads a discussion with colleagues around a laptop and notebook in a meeting room.",
  h="Local insight for better decisions",
  intro="Operating in Juba brings its own practical questions. TLG draws on eight years of local experience to help organisations think through plans, coordinate locally and make well-informed operational decisions.",
  groups=[("Areas of support", [
    ("Business planning", "Working through the practical steps behind a new activity, project or expansion in Juba."),
    ("Local business coordination", "Connecting the people, suppliers and arrangements a piece of work depends on."),
    ("Operational decision support", "A clear, locally informed view on how work is organised and delivered."),
    ("Brief and scope definition", "Understanding what you want to achieve, then agreeing the scope with you before work begins.")])],
  note="The exact scope of each assignment is agreed with the client."),
]

ARROW = '<svg viewBox="0 0 16 16" width="15" height="15" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M2 8h11M9 4l4 4-4 4"/></svg>'
CHAT = lambda s=22: f'<svg viewBox="0 0 24 24" width="{s}" height="{s}" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linejoin="round" aria-hidden="true"><path d="M4.5 19.5l1.2-3.6A8 8 0 1 1 8.4 18.6z"/><path d="M9.2 8.6c.2 2.6 2.4 5 5.2 5.6l1.1-1.2 1.6.8-.3 1.5c-3.9.4-8-3.3-8.4-7.4l1.5-.4.8 1.6z" fill="currentColor" stroke="none"/></svg>'
wa_link = lambda text: WA + "?text=" + re.sub(r"[^A-Za-z0-9]", lambda m: "%%%02X" % ord(m.group()), text)

def head(title, desc, img="img/hero.jpg"):
    return f'''<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:image" content="{img}">
<meta name="theme-color" content="#0b2440">
<link rel="icon" href="img/logo.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@500;600;700&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/site.css">
</head>
<body>
'''

def header(active=""):
    sv = "".join(f'<a href="{x["slug"]}.html"{" aria-current=page" if active==x["slug"] else ""}>{E(x["t"])}</a>' for x in SERVICES)
    on = ' class="on"' if active else ''
    return f'''<header class="top" id="top">
  <div class="wrap">
    <a class="brand" href="index.html" aria-label="TLG home"><img src="img/logo.png" alt="TLG: We consult. We brand. We build." width="200" height="97"></a>
    <nav class="nav" aria-label="Main">
      <a href="index.html#about">About</a>
      <div class="dd"><a href="index.html#services"{on}>Services <svg viewBox="0 0 12 12" width="10" height="10" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M2 4l4 4 4-4"/></svg></a><div class="ddm">{sv}</div></div>
      <a href="index.html#sectors">Who we serve</a><a href="index.html#why">Why TLG</a><a href="#contact">Contact</a>
    </nav>
    <a class="btn or" href="#contact">Discuss your requirements</a>
    <button class="burger" id="burger" aria-label="Open menu" aria-expanded="false" aria-controls="drawer"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M3 7h18M3 12h18M3 17h18"/></svg></button>
  </div>
  <div class="drawer" id="drawer">
    <a href="index.html">Home</a><a href="index.html#about">About</a>
    <div class="dsv"><span>Services</span>{sv}</div>
    <a href="index.html#sectors">Who we serve</a><a href="index.html#why">Why TLG</a><a href="#contact">Contact</a>
    <a href="{WA}" target="_blank" rel="noopener">WhatsApp us</a>
    <a class="btn or" href="#contact">Discuss your requirements</a>
  </div>
</header>
'''

def options(default=""):
    out = []
    for x in SERVICES:
        opts = [f"{x['t']}: general enquiry"] + [f"{x['t']}: {s[0]}" for g in x["groups"] for s in g[1]]
        out.append(f'<optgroup label="{E(x["t"])}">' + "".join(f'<option{" selected" if o==default else ""}>{E(o)}</option>' for o in opts) + "</optgroup>")
    out.append('<optgroup label="Other"><option>More than one service</option></optgroup>')
    return "".join(out)

def contact(default="", lead="Tell us what you need and when. We will respond with a clear proposal and a named point of contact."):
    return f'''<section class="band contact" id="contact">
  <div class="wrap">
    <div class="rv">
      <div class="eyebrow">Contact</div>
      <h2>Discuss your requirements with TLG</h2>
      <p class="lead">{E(lead)}</p>
      <dl class="details">
        <div><dt>Phone</dt><dd><a href="tel:{PHONE_TEL}">{PHONE}</a></dd></div>
        <div><dt>WhatsApp</dt><dd><a href="{WA}" target="_blank" rel="noopener">{PHONE}</a></dd></div>
        <div><dt>Email</dt><dd><a href="mailto:{EMAIL}">{EMAIL}</a></dd></div>
        <div><dt>Office</dt><dd>{OFFICE}</dd></div>
        <div><dt>Registration</dt><dd>TLG South Sudan, company registration {REG}</dd></div>
      </dl>
    </div>
    <div class="formcard rv">
      <form id="enq" novalidate>
        <div class="two">
          <label>Name<input id="f-name" autocomplete="name" required></label>
          <label>Organisation<input id="f-org" autocomplete="organization"></label>
        </div>
        <div class="two">
          <label>Email<input id="f-email" type="email" autocomplete="email" required></label>
          <label>Phone<input id="f-phone" type="tel" autocomplete="tel"></label>
        </div>
        <label>Service<select id="f-svc">{options(default)}</select></label>
        <label>Your requirement<textarea id="f-msg" placeholder="What you need, quantities or scope, timing and location" required></textarea></label>
        <input type="text" id="f-hp" name="_honey" tabindex="-1" autocomplete="off" aria-hidden="true" class="hp">
        <p id="f-err" role="alert" class="err"></p>
        <div><button class="btn or" type="submit" id="f-send">Send enquiry {ARROW}</button></div>
        <div class="ok" id="ok" role="status" tabindex="-1"><svg viewBox="0 0 32 32" width="34" height="34" fill="none" stroke="#1f8f4e" stroke-width="2" aria-hidden="true"><circle cx="16" cy="16" r="13"/><path d="M10 16.5l4 4 8-9"/></svg><div><b>Thank you, your enquiry has been sent to TLG.</b><span>We will reply to the email address you gave. For anything urgent, call or WhatsApp {PHONE}.</span></div></div>
        <div class="out" id="out" aria-live="polite">
          <b>We could not send your enquiry just now.</b> Please send it to TLG by email or WhatsApp instead, or copy the text into a message.
          <pre id="out-txt"></pre>
          <div class="acts"><a class="btn or" id="out-mail" href="#">Open in email</a><a class="btn wa-btn" id="out-wa" href="#" target="_blank" rel="noopener">Send on WhatsApp</a><button class="btn line" type="button" id="out-copy">Copy text</button></div>
        </div>
      </form>
    </div>
  </div>
</section>
'''

def footer(wa_text="Hello TLG, I'd like to discuss a requirement."):
    sv = "".join(f'<a href="{x["slug"]}.html">{E(x["short"])}</a>' for x in SERVICES)
    return f'''<footer class="foot">
  <div class="wrap">
    <div><a class="brand" href="index.html" aria-label="TLG home"><img src="img/logo.png" alt="TLG" width="200" height="97"></a><p style="margin:0;max-width:36ch">General trading and business services for corporate clients, government agencies and NGOs in Juba, South Sudan.</p></div>
    <div><b>Services</b>{sv}</div>
    <div><b>Company</b><a href="index.html#about">About TLG</a><a href="index.html#sectors">Who we serve</a><a href="index.html#why">Why TLG</a><a href="#contact">Contact</a></div>
    <div><b>Contact</b><a href="tel:{PHONE_TEL}">{PHONE}</a><a href="{WA}" target="_blank" rel="noopener">WhatsApp</a><a href="mailto:{EMAIL}">{EMAIL}</a><span style="display:block;padding-top:4px">Medan Focus, Rock City Road, Juba</span></div>
    <div class="base"><span>© <span id="yr">2026</span> TLG South Sudan · Company registration {REG}</span><span>We consult. | We brand. | We build.</span></div>
  </div>
</footer>
<a class="wa" href="{wa_link(wa_text)}" target="_blank" rel="noopener" aria-label="Chat with TLG on WhatsApp">{CHAT()}<span>WhatsApp us</span></a>
<script src="assets/site.js"></script>
</body>
</html>
'''

STEPS = '''<div class="steps rv" aria-label="How to start">
      <div><small>Step one</small><b>Share your requirement</b><span>Tell us what you need, when you need it and any constraints we should know about.</span></div>
      <div><small>Step two</small><b>Receive a clear proposal</b><span>TLG responds with a clear proposal setting out how we can help.</span></div>
      <div><small>Step three</small><b>Work with a named contact</b><span>One point of contact coordinates your brief from start to finish.</span></div>
    </div>'''

def card(x):
    mini = "".join(f"<li>{E(s[0])}</li>" for g in x["groups"] for s in g[1])
    return f'''<a class="rv" href="{x["slug"]}.html"><div class="ph"><img src="img/{x["img"]}.jpg" alt="" loading="lazy" width="1200" height="675"></div><div class="bd"><h3>{E(x["t"])}</h3><p>{E(x["s"])}</p><ul class="mini">{mini}</ul><span class="more">View service {ARROW}</span></div></a>'''

def home():
    cards = "".join(card(x) for x in SERVICES)
    return head("TLG | General Trading and Business Services, Juba", "TLG is a general trading and business services company in Juba, South Sudan, serving corporate clients, government agencies and NGOs: general trading and supply, corporate branding and event management, freight and logistics, and business consultancy.") + header() + f'''
<section class="hero" id="home">
  <img src="img/hero.jpg" alt="Illustrative image: South Sudanese professionals discussing work around a laptop in a modern Juba office." width="1200" height="825" fetchpriority="high">
  <div class="wrap">
    <div class="txt">
      <div class="eyebrow">General trading and business services · Juba, South Sudan</div>
      <h1>One trusted partner for <em>getting business done</em> in Juba</h1>
      <p>For eight years, TLG has supported corporate clients, government agencies and NGOs with supply, branding and events, freight and logistics, and business consultancy, all coordinated through one team.</p>
      <div class="cta">
        <a class="btn or" href="#contact">Discuss your requirements {ARROW}</a>
        <a class="btn ghost" href="{wa_link("Hello TLG, I'd like to discuss a requirement.")}" target="_blank" rel="noopener">{CHAT(18)} WhatsApp us</a>
      </div>
    </div>
    <div class="creds">
      <div><b>Eight years</b><span>of experience serving clients in Juba</span></div>
      <div><b>Four services</b><span>coordinated through one point of contact</span></div>
      <div><b>Three sectors</b><span>corporate clients, government agencies and NGOs</span></div>
    </div>
  </div>
</section>

<section class="band about" id="about">
  <div class="wrap">
    <div class="rv">
      <div class="eyebrow">About TLG</div>
      <h2>Eight years of quality, service and straightforward partnership</h2>
      <p class="lead">TLG is a general trading and business services company based in Juba, South Sudan. We support corporate clients, government agencies and NGOs with the products and services they need to keep their operations moving.</p>
      <p>Clients come to TLG for quality products, efficient service and clear communication, and they stay because we are easy to work with. Whether you need a single supply order or support across several parts of a programme, you deal with one team that understands how business gets done in Juba.</p>
      <dl class="glance">
        <div><dt>Location</dt><dd>Juba, South Sudan</dd></div>
        <div><dt>Experience</dt><dd>Eight years in Juba</dd></div>
        <div><dt>Client sectors</dt><dd>Corporate, government and NGO</dd></div>
        <div><dt>Services</dt><dd>Four coordinated service areas</dd></div>
      </dl>
    </div>
    <figure class="frame rv"><img src="img/about.jpg" alt="Illustrative image: a South Sudanese woman points to a plan on a table while two colleagues follow along and take notes." width="1200" height="525" loading="lazy"></figure>
  </div>
</section>

<section class="band svcs" id="services">
  <div class="wrap">
    <div class="intro rv">
      <div><div class="eyebrow">Our services</div><h2>Four service areas, one point of contact</h2></div>
      <p class="lead" style="margin:0">Bring TLG a single requirement or a whole brief. Each service stands on its own, and together they let you coordinate sourcing, branding, the movement of goods and planning through one relationship.</p>
    </div>
    <div class="cards">{cards}</div>
  </div>
</section>

<section class="band sectors" id="sectors">
  <div class="wrap">
    <div class="rv" style="max-width:760px">
      <div class="eyebrow">Who we serve</div>
      <h2>Built around the organisations that keep Juba running</h2>
      <p class="lead">TLG works with three kinds of client. Each can draw on any combination of our four services.</p>
    </div>
    <div class="sec rv">
      <div><h3>Corporate clients</h3><p>Supplies for offices and projects, branded materials and signage, event support, coordinated deliveries and practical advice on operating in Juba.</p></div>
      <div><h3>Government agencies</h3><p>Sourcing to specification, conference and workshop support, and a clear point of contact for coordinating requirements from request to handover.</p></div>
      <div><h3>NGOs</h3><p>Support for programme and operations teams with project materials, workshops and events, movement of goods and local business coordination.</p></div>
    </div>
  </div>
</section>

<section class="band why" id="why">
  <div class="wrap">
    <div class="rv" style="max-width:760px">
      <div class="eyebrow">Why work with TLG</div>
      <h2>What clients can expect from us</h2>
      <p class="lead">TLG is known for four things. Each one makes a practical difference to the teams we work with.</p>
    </div>
    <div class="grid rv">
      <div><svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M16 3l11 5v8c0 7-5 11-11 13C10 27 5 23 5 16V8z"/><path d="M11 16l4 4 7-8"/></svg><h3>Quality products</h3><p>Goods are sourced to your specification and checked before handover, so what arrives is fit for use.</p></div>
      <div><svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="1.6"><circle cx="16" cy="17" r="11"/><path d="M16 10v7l5 3M12 3h8"/></svg><h3>Efficient service</h3><p>Requests are handled promptly and coordinated by one team, reducing the follow-up your staff need to do.</p></div>
      <div><svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M5 7h22v14H14l-6 5v-5H5z"/><path d="M10 12h12M10 16h8"/></svg><h3>Clear communication</h3><p>A clear point of contact and regular updates mean you know where your request stands.</p></div>
      <div><svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M4 17l6-6 5 3 5-5 8 8M10 11l-4 10 6 5 4-3 4 3 6-5-2-5"/></svg><h3>Easy to work with</h3><p>One relationship across four service areas makes it simpler to coordinate a brief from start to finish.</p></div>
    </div>
    {STEPS}
  </div>
</section>
''' + contact() + footer()

def service_page(i, x):
    groups = "".join(
        f'<div class="grp rv"><h3>{E(g)}</h3><div class="subs">' +
        "".join(f'<div><b>{E(n)}</b><span>{E(t)}</span></div>' for n, t in subs) + '</div></div>'
        for g, subs in x["groups"])
    note = f'<p class="sub rv">{E(x["note"])}</p>' if x["note"] else ""
    others = "".join(card(o) for o in SERVICES if o is not x)
    wa_t = f"Hello TLG, I'd like to discuss {x['t']}."
    return head(f"{x['t']} | TLG Juba", f"{x['intro']}", f"img/{x['img']}.jpg") + header(x["slug"]) + f'''
<section class="phero">
  <img src="img/{x["img"]}.jpg" alt="{E(x["alt"])}" width="1200" height="675" fetchpriority="high">
  <div class="wrap">
    <div class="txt">
      <nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a><span>/</span><a href="index.html#services">Services</a><span>/</span><span aria-current="page">{E(x["short"])}</span></nav>
      <div class="eyebrow">Service {x["n"]}</div>
      <h1>{E(x["t"])}</h1>
      <p>{E(x["s"])}</p>
      <div class="cta">
        <a class="btn or" href="#contact">Enquire about this service {ARROW}</a>
        <a class="btn ghost" href="{wa_link(wa_t)}" target="_blank" rel="noopener">{CHAT(18)} WhatsApp us</a>
      </div>
    </div>
  </div>
</section>

<section class="band svcpage">
  <div class="wrap">
    <div class="sintro rv">
      <h2>{E(x["h"])}</h2>
      <p class="lead">{E(x["intro"])}</p>
    </div>
    {groups}
    {note}
  </div>
</section>

<section class="band why slim">
  <div class="wrap">
    <div class="rv" style="max-width:760px"><div class="eyebrow">How to start</div><h2>From first message to a named contact</h2></div>
    {STEPS}
  </div>
</section>

<section class="band svcs">
  <div class="wrap">
    <div class="intro rv"><div><div class="eyebrow">Other services</div><h2>Coordinate more of your brief with TLG</h2></div>
    <p class="lead" style="margin:0">Each TLG service can be combined with the others, so one team handles more of your requirement.</p></div>
    <div class="cards three">{others}</div>
  </div>
</section>
''' + contact(f"{x['t']}: general enquiry", f"Tell us what you need for {x['short'].lower()} and when. We will respond with a clear proposal and a named point of contact.") + footer(wa_t)

def main():
    base_css = open(os.path.join(ROOT, "_build", "base.css")).read()
    os.makedirs(os.path.join(ROOT, "assets"), exist_ok=True)
    open(os.path.join(ROOT, "assets", "site.css"), "w").write(base_css)
    open(os.path.join(ROOT, "index.html"), "w").write(home())
    for i, x in enumerate(SERVICES):
        open(os.path.join(ROOT, x["slug"] + ".html"), "w").write(service_page(i, x))
    print("built", 1 + len(SERVICES), "pages")

if __name__ == "__main__":
    main()
