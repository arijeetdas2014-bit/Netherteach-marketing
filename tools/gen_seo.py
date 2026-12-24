"""SEO landing pages from the keyword strategy (25 Dec 2026): industries, solutions and countries.

Writes src/pages/industries/*, src/pages/solutions/* and src/pages/{india,usa,philippines,vietnam}/index.html.
Facts only from llms.txt / the pricing and feature pages. Anything not live is labelled Coming soon (V1)
or Planned (V2, target June 2027). Re-run after editing: python3 tools/gen_seo.py
"""
from pathlib import Path
import json

from gen_for import svg

ROOT = Path(__file__).resolve().parent.parent
PAGES = ROOT / "src/pages"

PLAN_ROWS = '''      <div class="sv-row"><span>Starter</span><b><span data-plan-usd="25">$25</span> / user / month · 2,000 min · at least 3 users</b></div>
      <div class="sv-row"><span>Business</span><b><span data-plan-usd="49">$49</span> / user / month · 5,000 min · at least 5 users</b></div>
      <div class="sv-row"><span>Enterprise</span><b><span data-plan-usd="99">$99</span> / user / month · 10,000 min · at least 10 users</b></div>
      <div class="sv-row"><span>Free numbers</span><b>1, 2 or 5 per company</b></div>
      <div class="sv-row"><span>Yearly billing</span><b>10% off voice plans</b></div>
      <div class="sv-row"><span>Pay in</span><b>₹ via Razorpay (GST) or $ via PayPal</b></div>'''

STATUS = {"live": "Live", "soon": "Coming soon", "v2": "Planned · V2"}


def faq_html(items):
    return "\n      ".join(f'<details class="faq-item"><summary>{q}</summary><div class="faq-a"><p>{a}</p></div></details>' for q, a in items)


def card(icon, title, text, st, delay):
    d = f' data-delay="{delay}"' if delay else ""
    tag = "" if st == "live" else f' <span class="ft-badge ft-{st}">{STATUS[st]}</span>'
    return f'<article class="sv-card reveal"{d}><span class="sv-card__ic" aria-hidden="true">{svg(icon)}</span><h3>{title}{tag}</h3><p>{text}</p></article>'


def page(base, hub_name, slug, p, siblings):
    path = f"/{base}/{slug}" if slug else f"/{slug or base}/"
    out = f"{base}/{slug}.html" if slug else f"{base}/index.html"
    pains = "".join(f'<div class="ind-pain reveal" data-delay="{i}"><b>{t}</b><p>{x}</p></div>' for i, (t, x) in enumerate(p["pains"]))
    feats = "".join(card(ic, t, x, st, i % 3) for i, (ic, t, x, st) in enumerate(p["features"]))
    steps = "".join(f'<li><span class="ind-flow__k">{k}</span><b>{v}</b></li>' for k, v in p["flow"])
    road = "".join(f"<li><b>{STATUS[st]}</b>{x}</li>" for st, x in p["roadmap"])
    more = "".join(
        f'<a class="reveal" data-delay="{i}" href="{u}"><span class="k">{k}</span><h3>{n}</h3><p>{d}</p><span class="go">See how →</span></a>'
        for i, (k, n, d, u) in enumerate(siblings[:2])
    )
    plan_name, plan_why = p["plan"]
    m = {
        "title": p["title"], "description": p["description"], "ogTitle": p.get("og", p["title"].split(" | ")[0]),
        "path": path, "out": out, "crumb": p["crumb"], "nav": "product",
        "about": p["about"], "bodyClass": "page-industry",
    }
    if p.get("parent"):
        m["parent"] = p["parent"]
    return f'''<!--meta {json.dumps(m, ensure_ascii=False, indent=2)} -->

<section class="page-hero ind-hero">
  <div class="container ind-hero__grid">
    <div>
      <p class="eyebrow reveal"><a href="/{base}/">{hub_name}</a> · {p["eyebrow"]}</p>
      <h1 class="display reveal">{p["h1"]}</h1>
      <p class="lead reveal">{p["lead"]}</p>
      <div class="hero-ctas reveal"><a class="btn btn--solid" href="/pricing">See plans →</a><a class="btn btn--outline" href="/book-a-demo">Book a demo</a></div>
    </div>
    <figure class="ind-flow reveal" data-delay="1" aria-label="Example call flow">
      <figcaption>Example call flow</figcaption>
      <ol>{steps}</ol>
      <span class="ind-flow__tag">Built in the drag-and-drop editor · test call before you publish</span>
    </figure>
  </div>
</section>

<section class="sv-glance" aria-label="Quick answer">
  <div class="container">
    <div class="answer-box reveal"><b>{p["question"]}</b><p>{p["answer"]}</p></div>
  </div>
</section>

<section class="section" aria-labelledby="sx-pain">
  <div class="container">
    <div class="sv-section-head reveal"><p class="eyebrow">The problem</p><h2 class="h2" id="sx-pain">{p["pain_h"]}</h2></div>
    <div class="ind-pains">{pains}</div>
  </div>
</section>

<section class="section section--alt" aria-labelledby="sx-feat">
  <div class="container">
    <div class="sv-section-head reveal"><p class="eyebrow">How NetherTech™ fits</p><h2 class="h2" id="sx-feat">{p["feat_h"]}</h2></div>
    <div class="sv-features">{feats}</div>
  </div>
</section>

<section class="section" aria-labelledby="sx-how">
  <div class="container sv-split">
    <div class="reveal">
      <p class="eyebrow">How it works</p>
      <h2 class="h2" id="sx-how">{p["how_h"]}</h2>
      {"".join(f'<p class="lead" style="margin-top:14px">{x}</p>' for x in p["how"])}
    </div>
    <div class="reveal" data-delay="1">
      <p class="eyebrow">Our pick: {plan_name}</p>
      <p style="margin:6px 0 18px">{plan_why}</p>
      <div class="sv-rows" style="margin-top:0">
{PLAN_ROWS}
      </div>
    </div>
  </div>
</section>

<section class="section section--alt" aria-labelledby="sx-road" style="padding-top:60px">
  <div class="container">
    <div class="sv-next reveal">
      <div>
        <span class="sv-tag">Honest roadmap</span>
        <h2 class="h3" id="sx-road">What's live, and what's next.</h2>
        <p>Coming soon means part of V1, being built now. Planned means V2, target June 2027, not in today's plans or prices.</p>
        <a class="link-arrow" href="/features/">See every feature and its status →</a>
      </div>
      <ul>{road}</ul>
    </div>
  </div>
</section>

<section class="section" id="faq" aria-labelledby="sx-faq">
  <div class="container">
    <div class="sv-section-head center reveal"><p class="eyebrow">FAQ</p><h2 class="h2" id="sx-faq">Quick <span class="serif">answers.</span></h2></div>
    <div class="faq">
      {faq_html(p["faq"])}
    </div>
  </div>
</section>

<section class="section section--alt" style="padding-top:80px" aria-labelledby="sx-more">
  <div class="container">
    <div class="sv-section-head reveal"><p class="eyebrow">Keep exploring</p><h2 class="h2" id="sx-more">Related <span class="serif">pages.</span></h2></div>
    <div class="sv-more">{more}</div>
    <p class="ind-all reveal"><a class="link-arrow" href="/{base}/">All {hub_name.lower()} →</a></p>
  </div>
</section>

<section class="cta">
  <div class="container">
    <h2 class="reveal">{p.get("cta", 'Every call answered. <span class="serif">Every agent in a browser tab.</span>')}</h2>
    <div class="hero-ctas"><a class="btn btn--solid" href="/pricing">See pricing →</a><a class="btn btn--outline" href="/book-a-demo">Book a demo</a></div>
  </div>
</section>
'''


def hub(base, m, h1, lead, items, extra_cards=(), intro_q="", intro_a="", faq=()):
    cards = "".join(
        f'<a class="ind-card reveal" data-delay="{i % 3}" href="{u}"><span class="sv-card__ic" aria-hidden="true">{svg(ic)}</span><h2>{n}</h2><p>{d}</p><span class="go">See how →</span></a>'
        for i, (ic, n, d, u) in enumerate(list(items) + list(extra_cards))
    )
    meta = {**m, "path": f"/{base}/", "out": f"{base}/index.html", "nav": "product", "bodyClass": "page-industry"}
    return f'''<!--meta {json.dumps(meta, ensure_ascii=False, indent=2)} -->

<section class="page-hero">
  <div class="container">
    <p class="eyebrow reveal">{m["crumb"]}</p>
    <h1 class="display reveal">{h1}</h1>
    <p class="lead reveal">{lead}</p>
  </div>
</section>

<section class="sv-glance" aria-label="Quick answer">
  <div class="container"><div class="answer-box reveal"><b>{intro_q}</b><p>{intro_a}</p></div></div>
</section>

<section class="section" style="padding-top:30px">
  <div class="container"><div class="ind-grid">{cards}</div></div>
</section>

<section class="section section--alt" id="faq" aria-labelledby="hub-faq">
  <div class="container">
    <div class="sv-section-head center reveal"><p class="eyebrow">FAQ</p><h2 class="h2" id="hub-faq">Quick <span class="serif">answers.</span></h2></div>
    <div class="faq">
      {faq_html(faq)}
    </div>
  </div>
</section>

<section class="cta">
  <div class="container">
    <h2 class="reveal">Tell us how your team takes calls. <span class="serif">We'll show you the setup.</span></h2>
    <div class="hero-ctas"><a class="btn btn--solid" href="/book-a-demo">Book a demo →</a><a class="btn btn--outline" href="/pricing">See pricing</a></div>
  </div>
</section>
'''


# ---------------------------------------------------------------- shared roadmap lines
R_DIAL = [("soon", "Preview dialler, voicemail drop and call dispositions (V1)"), ("v2", "Predictive and progressive dialler connected to your CRM and Google Sheets")]
R_SUP = [("soon", "Supervisor tools: listen in, whisper, barge in and take over (V1)"), ("soon", "Live dashboard and call centre reports (V1)")]
R_CRM = [("soon", "HubSpot, Salesforce, Pipedrive and Zoho CRM connections (V1)")]
R_TF = [("soon", "US toll-free numbers and number porting (V1)")]

COMMON_FAQ = {
    "price": ("How much does NetherTech cost?", "Plans are priced per user per month: Starter $25 (at least 3 users, 2,000 minutes each), Business $49 (at least 5 users, 5,000 minutes each) and Enterprise $99 (at least 10 users, 10,000 minutes each). Each company gets 1, 2 or 5 free business numbers. Pay in rupees through Razorpay with GST, or in US dollars through PayPal. Yearly billing is 10% off."),
    "browser": ("Do agents need desk phones or software?", "No. Agents sign in to the NetherTech dashboard in Chrome or Edge and take calls with a headset. There is nothing to install. Desktop and mobile apps are planned for V2."),
    "numbers": ("Which phone numbers can we get?", "US local numbers today, and Indian numbers for businesses registered in India after carrier approval. Toll-free and international numbers are coming soon."),
    "dialler": ("Does NetherTech have a predictive dialler?", "Not yet. A preview dialler with voicemail drop and dispositions is coming soon as part of V1. A predictive and progressive dialler connected to your CRM and Google Sheets is planned for V2 (target June 2027). Today agents click to dial from the browser."),
    "supervisor": ("Can supervisors listen in, whisper or barge in?", "These supervisor tools are coming soon as part of V1, together with a live dashboard and call centre reports. Today supervisors see call and message history and can turn on call recording."),
    "recording": ("Can we record calls?", "Yes. Call recording is off by default; when an admin turns it on, callers hear a consent announcement. Recordings are stored in India and kept for 30 days by default."),
    "data": ("Where is our data stored?", "In India (Mumbai). Each company's data is kept apart with row-level isolation, admins sign in with two-factor authentication, and every change is in the audit log."),
    "emergency": ("Can NetherTech be used for emergency calls?", "No. NetherTech is for business calls and does not support emergency calling today. E911 for US numbers is coming soon."),
    "sms": ("Can agents send text messages?", "Yes, with the Business SMS &amp; MMS add-on (from ₹999 per company per month). Messages use approved templates and a safety check runs on every send. US texting needs A2P 10DLC registration."),
}


def F(*keys):
    return [COMMON_FAQ[k] for k in keys]


# ---------------------------------------------------------------- industries
IND = {
    "bpo-call-center": dict(
        title="BPO Call Center Software in the Browser | NetherTech", og="BPO call center software that runs in a browser tab",
        description="BPO call center software and telephony for outsourcing teams: agents take US and India calls in the browser, with queues, IVR, ring groups and recording.",
        crumb="BPO call centres", eyebrow="BPO call centre software",
        h1='BPO telephony that <span class="serif grad-text">scales by the seat.</span>',
        lead="Give every agent a business line in a browser tab. US and Indian numbers, IVR, queues and recording for inbound and outbound voice processes, without desk phones or a server room.",
        question="What is BPO call center software?",
        answer="BPO call center software is the telephony an outsourcing company uses to run voice processes for its clients: numbers, call routing, queues, agent phones and recording. NetherTech™ is a cloud phone system for BPOs that runs in Chrome or Edge, so agents in India, the Philippines, Vietnam or the US take calls on US or Indian business numbers from a browser tab. Plans start at $25 per user per month.",
        pain_h='Voice processes break <span class="serif">in the same places.</span>',
        pains=[("Hardware for every seat", "Desk phones, SIMs and an on-site PBX make every new seat and every new client slower and costlier."),
               ("One line, many clients", "Client numbers, greetings and hours end up tangled in one system nobody wants to touch."),
               ("Offshore agents, local numbers", "Clients want their customers to see a local US number, while the agents sit in another country.")],
        feat_h='Built for <span class="serif">multi-agent voice processes.</span>',
        features=[("browser", "Agents in a browser tab", "Every agent gets an extension and calls from Chrome or Edge with a headset. Add a seat by adding a user.", "live"),
                  ("globe", "US and Indian numbers", "US local numbers answered from anywhere, and Indian numbers for India-registered businesses.", "live"),
                  ("flow", "A call flow per client", "Each number gets its own hours, IVR menu, queue and voicemail, built on a drag-and-drop canvas.", "live"),
                  ("queue", "Queues and ring groups", "Hold music, position announcements and a maximum wait, then overflow to voicemail or another team.", "live"),
                  ("rec", "Call recording", "Turn on recording per company, with a consent announcement and 30-day default retention.", "live"),
                  ("users", "Supervisor tools", "Listen in, whisper, barge in, take over, live dashboard and reports for team leads.", "soon")],
        flow=[("Incoming call", "Client A · US local number"), ("Business hours", "Client's time zone"), ("IVR menu", "1 Orders · 2 Support"), ("Queue", "Tier 1 agents · max 3 min"), ("Voicemail", "emailed to the team lead")],
        how_h='From sign-up to <span class="serif">live calls.</span>',
        how=["Choose a plan and pick your first number, pay in rupees or dollars, then complete carrier business verification within 30 days.",
             "Invite agents, group them into departments and user groups, and draw a call flow for each client number. Run a test call through every branch, then publish.",
             "Agents open the dashboard in Chrome or Edge and start taking calls. Add seats one at a time as your client wins grow."],
        plan=("Business", "5,000 minutes per agent and 2 free numbers suit a growing voice process. Enterprise adds 10,000 minutes and 5 numbers for larger floors."),
        roadmap=R_SUP + R_DIAL + R_CRM,
        faq=[("Can agents in the Philippines or Vietnam use NetherTech?", "Yes. Agents only need Chrome or Edge, a headset and a stable internet connection. They take and make calls on your US or Indian business numbers from the browser. Local Philippine or Vietnamese numbers are not offered yet."),
             ("Can we run several clients on one account?", "Yes. Each number can have its own call flow, greeting, hours and queue, so client lines stay separate. Custom roles and separate supervisor workspaces are coming soon.")] + F("dialler", "supervisor", "price", "data"),
        about=["BPO call center software", "BPO telephony solutions", "Cloud phone system for BPO", "Outbound call center solution", "Inbound call center solution"]),
    "automotive-call-center": dict(
        title="Auto Parts Call Center Software | NetherTech", og="Auto parts and automotive call center software",
        description="Automotive and auto parts call center software: take parts orders on US numbers from a browser, route by department, queue callers and record calls.",
        crumb="Automotive & auto parts", eyebrow="Automotive call centre software",
        h1='Parts orders that <span class="serif grad-text">never hit a busy tone.</span>',
        lead="US auto parts sellers and their offshore teams take order calls, fitment questions and returns on local US numbers, routed to the right desk from a browser tab.",
        question="What does an automotive call center need from its phone system?",
        answer="An auto parts or automotive support team needs US local numbers, a menu that separates new orders from order status and returns, queues for busy hours, and recordings to settle disputes. NetherTech™ gives agents all of that in Chrome or Edge, so a US auto parts business can staff its phones from the US, India or the Philippines.",
        pain_h='Where parts sales <span class="serif">leak away.</span>',
        pains=[("Peak-hour busy tones", "Weekend and evening callers hang up and order from the next store in the search results."),
               ("Wrong desk, long call", "Order-status and returns calls land with sales agents who should be closing new orders."),
               ("He-said, she-said", "Wrong part shipped? Without a recording it's the customer's word against the agent's.")],
        feat_h='Order-taking, <span class="serif">sorted.</span>',
        features=[("globe", "US local numbers", "Customers call a familiar US area code; your agents answer from anywhere in the browser.", "live"),
                  ("flow", "Orders, status, returns", "An IVR menu sends each caller to the right department before an agent picks up.", "live"),
                  ("queue", "Queues for rush hours", "Callers hear their place in line instead of a busy tone; overflow goes to voicemail.", "live"),
                  ("rec", "Recordings for disputes", "Turn on recording to check what was ordered, with a consent announcement for callers.", "live"),
                  ("transfer", "Warm transfers", "Pass a fitment question to a specialist or conference them in while the customer waits.", "live"),
                  ("phone", "Outbound follow-ups", "Preview dialler and click-to-call from your order system for back-order callbacks.", "soon")],
        flow=[("Incoming call", "Parts line · US number"), ("Business hours", "Mon–Sat, US Eastern"), ("IVR menu", "1 New order · 2 Status · 3 Returns"), ("Ring group", "Sales desk · in turns"), ("Voicemail", "emailed to the orders inbox")],
        how_h='Set up the parts line <span class="serif">in an afternoon.</span>',
        how=["Pick a US local number at checkout and verify your business. Create departments for sales, order status and returns.",
             "Draw the call flow: business hours in your customers' time zone, a three-option menu, a queue for each desk and voicemail after hours. Test it, then publish.",
             "Agents open the dashboard in a browser and start taking orders. Recording, transfers and conference calls are there from day one."],
        plan=("Business", "5,000 minutes per agent covers a busy order desk, and 2 numbers let you split sales and support lines."),
        roadmap=R_DIAL + R_CRM + R_TF,
        faq=[("Can our team outside the US answer a US auto parts line?", "Yes. NetherTech numbers are answered in the browser, so agents in India, the Philippines or Vietnam can take calls on your US local number with the US number as caller ID on outbound calls."),
             ("Can callers choose between new orders and returns?", "Yes. An IVR menu with keys 0–9, * and # sends each caller to the right department, with a timeout and a fallback if they don't press anything.")] + F("recording", "numbers", "price"),
        about=["Auto parts call center software", "Automotive call center solutions", "Auto parts order taking call center", "Automotive customer service phone system"]),
    "travel-airline": dict(
        title="Travel Agency & Flight Booking Call Center Software", og="Call center software for travel agencies and flight booking",
        description="Call center software for travel agencies and flight booking teams: US and Indian numbers, IVR for bookings and changes, queues and call recording.",
        crumb="Travel & flight booking", eyebrow="Travel agency call centre software",
        h1='Bookings, changes, refunds. <span class="serif grad-text">One calm line.</span>',
        lead="Travel agencies and flight booking teams route new bookings, changes and refund queries to the right agents, on US or Indian numbers, from a browser tab.",
        question="What is travel agency call center software?",
        answer="Travel agency call center software routes booking, change and refund calls to the right agents and keeps a record of what was agreed. NetherTech™ does this with US and Indian business numbers, IVR menus, queues, transfers and call recording, all in Chrome or Edge, so reservation agents can work from any office or from home.",
        pain_h='Travel calls are <span class="serif">urgent by default.</span>',
        pains=[("Everyone calls at once", "A delay or a fare sale and the lines jam. Callers who can't get through book elsewhere."),
               ("Changes need context", "A refund call that reaches a new-bookings agent means a transfer, a wait and an annoyed traveller."),
               ("Around the clock", "Travellers call across time zones; one office can't cover every hour.")],
        feat_h='Built for <span class="serif">reservation desks.</span>',
        features=[("flow", "Bookings vs changes", "An IVR menu splits new bookings, changes and refunds before anyone picks up.", "live"),
                  ("queue", "Queues with position", "Callers hear their place in line, with a maximum wait and an overflow.", "live"),
                  ("clock", "Hours per time zone", "Set opening hours and holidays per call flow, so after-hours callers reach voicemail.", "live"),
                  ("globe", "US and Indian numbers", "Serve US travellers on a US local number and Indian travellers on an Indian one.", "live"),
                  ("rec", "Recorded agreements", "Recordings help confirm fares and conditions agreed on the phone.", "live"),
                  ("phone", "Callback", "Let callers hang up and keep their place in the queue.", "soon")],
        flow=[("Incoming call", "Reservations line"), ("Business hours", "24 hours · holidays set"), ("IVR menu", "1 New booking · 2 Change · 3 Refund"), ("Queue", "Reservations · max 4 min"), ("Voicemail", "emailed to the duty manager")],
        how_h='One reservations line, <span class="serif">many desks.</span>',
        how=["Choose a US or Indian number, verify your business, and create departments for bookings, changes and refunds.",
             "Build the call flow with a menu, a queue per desk and holiday hours. Test it with a pretend call before you publish.",
             "Agents in any office, or at home, answer in the browser. Add seats for peak season one user at a time."],
        plan=("Business", "Higher minute allowances suit long booking calls; Enterprise adds more numbers for separate brands or markets."),
        roadmap=[("soon", "Customer callback and skills routing (V1)")] + R_SUP + R_CRM,
        faq=[("Can reservation agents work from home?", "Yes. Agents need Chrome or Edge, a headset and a stable internet connection. Calls follow the same call flow wherever they sign in."),
             ("Can we offer a callback instead of a long wait?", "Customer callback is coming soon as part of V1. Today queues announce the caller's position and move them to voicemail when the maximum wait is reached.")] + F("recording", "numbers", "price"),
        about=["Travel agency call center software", "Flight booking call center solution", "Airline reservation call center software", "Travel BPO telephony solutions"]),
    "financial-services": dict(
        title="Financial Services Contact Center Software | NetherTech", og="Contact center software for financial services",
        description="Contact center software for financial services: call routing, queues and recorded calls, with data stored in India, two-factor sign-in and an audit log.",
        crumb="Financial services", eyebrow="Financial services contact centre",
        h1='Customer calls with <span class="serif grad-text">a paper trail.</span>',
        lead="Lenders, insurers and financial advisers route customer calls to the right team, record them when needed, and keep every admin change in an audit log.",
        question="What should financial services look for in contact center software?",
        answer="Financial services teams need reliable call routing, optional call recording with consent, and controls over who can change what. NetherTech™ provides IVR menus, queues, recording with a consent announcement, admin two-factor sign-in, an audit log and data stored in India. NetherTech does not hold financial or banking certifications, so check your own regulator's rules before you record or dial.",
        pain_h='Money calls are <span class="serif">high stakes.</span>',
        pains=[("Calls that must be right", "A missed payment question or a wrong transfer can cost a customer, or a complaint."),
               ("Who changed the menu?", "In many phone systems anyone can edit routing and nobody can see when."),
               ("Collections and reminders", "Outbound teams juggle spreadsheets and personal phones to reach customers.")],
        feat_h='Controls first, <span class="serif">then calls.</span>',
        features=[("flow", "Menus for each product", "Loans, cards, claims or support: each gets its own menu option and queue.", "live"),
                  ("rec", "Recording with consent", "Off by default; on, callers hear a consent announcement. Kept 30 days by default.", "live"),
                  ("shield", "Two-factor and audit log", "Admins sign in with two-factor authentication and every change is logged.", "live"),
                  ("globe", "Data stored in India", "Call data lives in Mumbai, kept apart per company.", "live"),
                  ("sms", "Payment reminders by text", "Approved templates with a safety check on each message (SMS add-on).", "live"),
                  ("phone", "Collections dialler", "Preview dialler with dispositions; predictive dialler planned for V2.", "soon")],
        flow=[("Incoming call", "Customer care line"), ("Business hours", "Mon–Sat, 9:30–18:30"), ("IVR menu", "1 Loans · 2 Payments · 3 Other"), ("Queue", "Payments team · max 2 min"), ("Voicemail", "emailed to customer care")],
        how_h='Set up with <span class="serif">controls on.</span>',
        how=["Sign up, verify your business, and turn on two-factor sign-in for every admin. Decide whether calls should be recorded.",
             "Build a call flow per product line, test it and publish. Admins need two-factor sign-in to publish, and every change lands in the audit log.",
             "Agents answer in the browser; supervisors review history and recordings. Outbound tools arrive with the V1 dialler."],
        plan=("Business", "Room for longer advisory calls, plus 2 numbers to separate customer care from collections."),
        roadmap=R_DIAL + R_SUP + R_CRM,
        faq=[("Is NetherTech certified for banking or PCI-DSS?", "No. NetherTech does not hold PCI-DSS or banking certifications. Don't take card numbers over recorded calls, and check your regulator's rules for recording and outbound calling."),
             ("Can we use NetherTech for loan collections?", "Agents can call customers from the browser today. A preview dialler with dispositions is coming soon, and a predictive dialler is planned for V2. You are responsible for following local rules on collection calls.")] + F("recording", "data", "price"),
        about=["Financial services contact center", "Banking call center software", "Loan collection dialer software", "Financial customer support software"]),
    "fintech": dict(
        title="Fintech Call Center Software for Support Teams", og="Call center software for fintech support teams",
        description="Fintech call center and customer communication software: browser calling, IVR, queues, business SMS and an audit log, priced per user per month.",
        crumb="Fintech", eyebrow="Fintech customer support",
        h1='Support that moves <span class="serif grad-text">as fast as your app.</span>',
        lead="Fintech support teams answer payment, KYC and account calls in the browser, text customers from the business number, and keep admin changes on record.",
        question="What is fintech call center software?",
        answer="Fintech call center software handles customer calls about payments, KYC, cards and accounts. NetherTech™ gives fintech support teams browser calling on US or Indian numbers, IVR menus by topic, queues, business texting with approved templates, call recording with consent and an audit log of admin changes, from $25 per user per month.",
        pain_h='Fintech support has <span class="serif">no quiet days.</span>',
        pains=[("Payment failed, customer calling", "Every failed payment or blocked card turns into a call that needs a fast, correct answer."),
               ("KYC questions on repeat", "The same verification questions eat agent time when they could be handled by the menu or a text."),
               ("Tools that don't scale", "Personal phones and shared SIMs don't survive a growth spurt or an audit.")],
        feat_h='Customer communication, <span class="serif">one dashboard.</span>',
        features=[("flow", "Topic-based IVR", "Payments, KYC, cards and account access each get their own menu option.", "live"),
                  ("queue", "Queues by topic", "Callers wait in the right queue with position announcements.", "live"),
                  ("sms", "Texts from your number", "Status updates and reminders from approved templates (SMS add-on).", "live"),
                  ("shield", "Audit log and 2FA", "See who changed what, with two-factor sign-in for admins.", "live"),
                  ("rec", "Recording with consent", "Turn recording on when you need it, with a consent announcement.", "live"),
                  ("users", "API and integrations", "Public API, Zapier and CRM connections to plug calls into your stack.", "soon")],
        flow=[("Incoming call", "Support line"), ("Business hours", "Every day, 8:00–22:00"), ("IVR menu", "1 Payments · 2 KYC · 3 Card"), ("Queue", "Payments desk · max 2 min"), ("Voicemail", "emailed to support")],
        how_h='Live in <span class="serif">days, not quarters.</span>',
        how=["Pick a number, verify your business and invite your support team. Turn on two-factor sign-in for admins.",
             "Build a call flow by topic and test it with a pretend call. Add the SMS add-on if you want to text customers from the same number.",
             "Agents answer in the browser. When the public API ships, connect calls to your own tools."],
        plan=("Starter", "Start with 3 agents and 2,000 minutes each; move to Business as the queue grows."),
        roadmap=[("soon", "Public API and Zapier (V1)")] + R_CRM + R_SUP,
        faq=[("Does NetherTech have an API?", "A public API is coming soon as part of V1, alongside Zapier, Gmail and CRM connections. It is not available yet."),
             ("Can we text customers about failed payments?", "Yes, with the Business SMS &amp; MMS add-on, using approved message templates. Every message goes through a safety check before it is sent.")] + F("data", "browser", "price"),
        about=["Fintech call center software", "Fintech customer communication platform", "Payment support call center software"]),
    "survey-campaigns": dict(
        title="Survey Call Center Software and Outbound Calling", og="Call center software for survey and market research calling",
        description="Telephone survey and market research call center software: agents call from the browser with a business caller ID; survey campaign dialler coming soon.",
        crumb="Survey campaigns", eyebrow="Survey and market research calling",
        h1='Survey calls, <span class="serif grad-text">minus the phone farm.</span>',
        lead="Market research and survey teams call respondents from a browser tab with a business caller ID, on US or Indian numbers. Campaign scheduling and a survey dialler are on the roadmap.",
        question="What is survey call center software?",
        answer="Survey call center software lets interviewers call respondents and record outcomes for telephone surveys, market research and feedback campaigns. Today NetherTech™ lets interviewers call from Chrome or Edge with a US or Indian business number as caller ID, with call history and optional recording. Campaign scheduling, dispositions and a preview dialler are coming soon; a predictive dialler is planned for V2. NetherTech is not a CATI questionnaire tool.",
        pain_h='Survey ops are <span class="serif">mostly logistics.</span>',
        pains=[("Phones for every interviewer", "Seasonal teams mean buying SIMs and handsets that sit idle between projects."),
               ("Unknown caller IDs", "Respondents ignore calls from random mobile numbers."),
               ("Dialling by hand", "Interviewers spend more time dialling and logging than talking.")],
        feat_h='What works <span class="serif">today, and next.</span>',
        features=[("browser", "Interviewers in a tab", "Each interviewer calls from Chrome or Edge with a headset. No handsets.", "live"),
                  ("globe", "Business caller ID", "Outbound calls show your US or Indian business number.", "live"),
                  ("rec", "Recording for QA", "Record calls for quality checks, with a consent announcement.", "live"),
                  ("clock", "Campaign scheduling", "Plan when each list is called.", "soon"),
                  ("queue", "Dispositions and preview dialler", "Tag outcomes and move to the next respondent faster.", "soon"),
                  ("phone", "Predictive dialler", "Automatic dialling for large survey lists.", "v2")],
        flow=[("Incoming call", "Respondent calls back"), ("Business hours", "Project hours"), ("Message", "\"Thanks for calling the survey line\""), ("Ring group", "Interviewers · all at once"), ("Voicemail", "emailed to the project lead")],
        how_h='Run a project <span class="serif">this week.</span>',
        how=["Pick a number and verify your business. Invite interviewers for the project; add or remove users as projects start and end.",
             "Set a call flow for respondents who call back, so a missed call reaches an interviewer or voicemail.",
             "Interviewers call from the browser and log outcomes in your survey tool. Dispositions and campaigns arrive with the V1 dialler."],
        plan=("Starter", "3 interviewers with 2,000 minutes each for small projects; Business for larger teams."),
        roadmap=[("soon", "Campaign scheduling, dispositions and preview dialler (V1)"), ("v2", "Predictive and progressive dialler with Google Sheets lists")],
        faq=[("Is NetherTech a CATI survey tool?", "No. NetherTech handles the calls; your survey or CATI software holds the questionnaire and answers. A survey campaign dialler is on the roadmap."),
             ("Can we add interviewers for a short project?", "Yes. After your plan's minimum, users are added one at a time at the plan's price. Downgrades apply at the end of the paid month.")] + F("dialler", "recording", "price"),
        about=["Survey call center software", "Outbound survey dialer", "Telephone survey software", "Market research call center software"]),
    "courier-logistics": dict(
        title="Logistics & Courier Call Center Software | NetherTech", og="Call center software for courier and logistics teams",
        description="Logistics and courier call center software: route tracking, delivery and pickup calls by IVR, queue callers and text delivery updates from your number.",
        crumb="Courier & logistics", eyebrow="Logistics call centre software",
        h1='Where\'s my parcel? <span class="serif grad-text">Answered fast.</span>',
        lead="Courier, delivery and logistics teams route tracking, pickup and delivery-issue calls to the right desk, and text customers from the business number.",
        question="What is logistics call center software?",
        answer="Logistics call center software handles shipment tracking, pickup booking and delivery-issue calls. NetherTech™ routes them with IVR menus and queues, lets agents answer in Chrome or Edge on US or Indian numbers, and sends delivery updates by text with the Business SMS &amp; MMS add-on, from $25 per user per month.",
        pain_h='Every delay <span class="serif">becomes a call.</span>',
        pains=[("Tracking calls flood the line", "Simple status questions crowd out calls that really need an agent."),
               ("Drivers and dispatch, out of sync", "Delivery problems bounce between call centre, dispatch and the driver."),
               ("Peaks you can't staff for", "Festive season and sales days double call volume overnight.")],
        feat_h='Built for <span class="serif">delivery days.</span>',
        features=[("flow", "Tracking, pickup, issues", "An IVR menu splits shipment status, pickups and delivery problems.", "live"),
                  ("queue", "Queues for peaks", "Position announcements and a maximum wait keep callers informed.", "live"),
                  ("sms", "Delivery texts", "Send delivery and pickup updates from your business number (SMS add-on).", "live"),
                  ("transfer", "Transfer to dispatch", "Pass a delivery problem to dispatch or conference them in.", "live"),
                  ("users", "Seasonal seats", "Add agents one at a time for peak season.", "live"),
                  ("phone", "Delivery confirmation calls", "Preview dialler and voicemail drop for confirmation call lists.", "soon")],
        flow=[("Incoming call", "Customer line"), ("Business hours", "Every day, 8:00–21:00"), ("IVR menu", "1 Track · 2 Pickup · 3 Issue"), ("Queue", "Delivery issues · max 3 min"), ("Voicemail", "emailed to dispatch")],
        how_h='From number to <span class="serif">first call.</span>',
        how=["Pick a US or Indian number and verify your business. Create departments for tracking, pickups and dispatch.",
             "Draw the call flow, test every branch and publish. Add the SMS add-on to text delivery updates.",
             "Agents and dispatch answer in the browser. Scale seats up for peak season and back down after."],
        plan=("Business", "5,000 minutes per agent for busy delivery seasons, plus 2 numbers for customers and merchants."),
        roadmap=R_DIAL + R_CRM + R_TF,
        faq=[("Can customers text instead of calling?", "Your team can send and receive texts from the business number with the Business SMS &amp; MMS add-on. Availability depends on the destination country, the number type and carrier registration."),
             ("Can we add agents just for festive season?", "Yes. Add users one at a time after the plan minimum. Downgrades take effect at the end of the paid month, with no refund for the month already started.")] + F("sms", "numbers", "price"),
        about=["Logistics call center software", "Courier customer support software", "Delivery support call center", "Logistics contact center solution"]),
}

# ---------------------------------------------------------------- solutions
SOL = {
    "cloud-telephony": dict(
        title="Cloud Telephony Provider for India and the US", og="Cloud telephony for teams in India and the US",
        description="NetherTech is a cloud telephony provider for India and the US: business numbers, IVR, call routing, queues and recording in the browser, from $25 per user.",
        crumb="Cloud telephony", eyebrow="Cloud telephony",
        h1='Cloud telephony <span class="serif grad-text">without the telecom headache.</span>',
        lead="Business numbers, IVR menus, call routing, queues, recording and business SMS, run from the cloud and answered in a browser tab.",
        question="What is cloud telephony?",
        answer="Cloud telephony means your business phone system runs on the internet instead of on hardware in your office. Numbers, call routing, IVR menus and recordings live in the cloud, and people answer on a computer or phone. NetherTech™ is a cloud telephony provider for teams in India and the US, with calls answered in Chrome or Edge and data stored in India.",
        pain_h='Why teams leave <span class="serif">old phone lines.</span>',
        pains=[("Hardware lock-in", "EPABX boxes and desk phones tie your phone line to one office."),
               ("Changes need a technician", "New menu, new hours, new staff: each one is a service ticket."),
               ("No idea what happened", "Missed calls disappear without a record.")],
        feat_h='Everything a business line <span class="serif">should do.</span>',
        features=[("globe", "Numbers in India and the US", "US local numbers and Indian numbers for India-registered businesses.", "live"),
                  ("flow", "Visual call flows", "Hours, IVR, ring groups, queues and voicemail on a drag-and-drop canvas.", "live"),
                  ("browser", "Answer in the browser", "Calls ring in Chrome or Edge, wherever your team works.", "live"),
                  ("rec", "Recording and history", "Every call and message in the history; recording when you turn it on.", "live"),
                  ("sms", "Business SMS &amp; MMS", "Text from the same number with approved templates (add-on).", "live"),
                  ("users", "Toll-free and porting", "US toll-free numbers and bringing your existing numbers.", "soon")],
        flow=[("Incoming call", "Main number"), ("Business hours", "Mon–Sat, 9:30–19:00"), ("IVR menu", "1 Sales · 2 Support"), ("Ring group", "Sales · all at once"), ("Voicemail", "emailed to the team")],
        how_h='Cloud telephony <span class="serif">in three steps.</span>',
        how=["Choose a plan, pick a number and pay in rupees or dollars. Complete carrier business verification within 30 days.",
             "Draw your call flow, test it and publish. Invite your team and give everyone an extension.",
             "Answer and make calls in the browser. Change routing any time without calling a technician."],
        plan=("Starter", "3 users, 2,000 minutes each and 1 free number is enough to replace a small office line."),
        roadmap=R_TF + R_SUP + R_CRM,
        faq=[("Is cloud telephony the same as VoIP?", "Cloud telephony uses VoIP (voice over the internet) and adds the phone system features on top: numbers, call routing, IVR, queues and recording, managed from a web dashboard."),
             ("Who is NetherTech's cloud telephony for?", "Businesses and BPOs with teams in India, the US, the Philippines or Vietnam that want business numbers answered in a browser, priced per user.")] + F("numbers", "data", "price"),
        about=["Cloud telephony provider", "Cloud telephony India", "Cloud telephony software", "Business communication platform"]),
    "voip-phone-system": dict(
        title="VoIP Phone System for Business | NetherTech", og="A VoIP phone system for business that runs in your browser",
        description="A VoIP phone system for business that runs in Chrome or Edge: business numbers, extensions, transfers, IVR and recording. No desk phones; from $25 per user.",
        crumb="VoIP phone system", eyebrow="VoIP for business",
        h1='VoIP for business, <span class="serif grad-text">minus the hardware.</span>',
        lead="Make and take business calls over the internet in a browser tab, with extensions, transfers, conference calls and voicemail to email.",
        question="What is a VoIP phone system for business?",
        answer="A VoIP phone system carries business calls over the internet instead of copper phone lines. NetherTech™ is a business VoIP phone system that runs in Chrome or Edge: every user gets an extension, calls can be held, transferred and conferenced, and voicemail arrives by email. It works with US local numbers and Indian numbers.",
        pain_h='What old phones <span class="serif">get wrong.</span>',
        pains=[("Tied to a desk", "A desk phone works in one place; your team doesn't."),
               ("Personal numbers for work", "Staff use their own mobiles, and customers follow them when they leave."),
               ("Paying for lines you don't use", "Fixed lines and handsets cost money every month whether used or not.")],
        feat_h='A full VoIP system <span class="serif">in a tab.</span>',
        features=[("browser", "Calls in the browser", "Chrome or Edge with a headset. Nothing to install.", "live"),
                  ("users", "Extensions and departments", "Every user gets an extension; group them into departments.", "live"),
                  ("transfer", "Hold, transfer, conference", "All the call controls you expect from a business phone.", "live"),
                  ("mail", "Voicemail to email", "Voicemail recordings arrive in your inbox.", "live"),
                  ("globe", "Business caller ID", "Outbound calls show your business number.", "live"),
                  ("phone", "Desk phones (SIP)", "Use SIP desk phones alongside the browser.", "soon")],
        flow=[("Incoming call", "Office number"), ("Business hours", "Mon–Fri, 9:00–18:00"), ("IVR menu", "1 Sales · 2 Accounts"), ("Extension", "Reception · 100"), ("Voicemail", "emailed to reception")],
        how_h='Switch to VoIP <span class="serif">today.</span>',
        how=["Sign up, pick a number and verify your business.",
             "Invite your team; each person gets an extension. Build a call flow for your main number.",
             "Everyone calls from the browser. Desk phones (SIP) are coming soon for anyone who prefers a handset."],
        plan=("Starter", "Small offices start here: 3 users and 2,000 minutes each."),
        roadmap=[("soon", "SIP desk phones, Do Not Disturb and call waiting (V1)"), ("v2", "Desktop, iOS and Android apps")],
        faq=[("What do I need for VoIP calling?", "Chrome or Edge, a headset and a stable internet connection. Desk phones (SIP) are coming soon."),
             ("Is NetherTech a SIP trunk provider?", "No. NetherTech is a complete phone system with numbers, routing and agent phones in the browser. It does not sell SIP trunks for your own PBX.")] + F("browser", "emergency", "price"),
        about=["VoIP phone system for business", "VoIP service provider", "Business VoIP provider", "VoIP provider for business"]),
    "hosted-pbx": dict(
        title="Hosted PBX and Cloud PBX Provider | NetherTech", og="Hosted PBX and cloud PBX in your browser",
        description="NetherTech is a hosted PBX (cloud PBX): extensions, departments, IVR, ring groups and queues hosted for you and managed from a web dashboard. From $25/user.",
        crumb="Hosted PBX", eyebrow="Hosted PBX · cloud PBX",
        h1='A PBX you never <span class="serif grad-text">have to plug in.</span>',
        lead="Extensions, departments, IVR menus, ring groups and queues, hosted for you and managed from a web dashboard. No server room, no technician visits.",
        question="What is a hosted PBX?",
        answer="A hosted PBX is a private branch exchange (the system that connects extensions and routes calls) run by a provider in the cloud instead of in your office. NetherTech™ is a hosted PBX: it gives you extensions, departments, IVR menus, ring groups, queues and voicemail, managed from a web dashboard and answered in the browser.",
        pain_h='The on-site PBX <span class="serif">tax.</span>',
        pains=[("Upfront hardware", "A box, cards and handsets before you make your first call."),
               ("Maintenance contracts", "Every change or fault needs the vendor's technician."),
               ("One office only", "Branches and remote staff need extra lines or workarounds.")],
        feat_h='PBX features, <span class="serif">hosted.</span>',
        features=[("users", "Extensions and departments", "Dial a colleague by extension; route calls to a department.", "live"),
                  ("flow", "IVR and ring groups", "Menus and ring groups built visually and tested before going live.", "live"),
                  ("queue", "Queues", "Hold music, position announcements and maximum wait.", "live"),
                  ("clock", "Hours and holidays", "Different routing when you're closed.", "live"),
                  ("shield", "Admin controls", "Two-factor sign-in to publish changes, audit log of every edit.", "live"),
                  ("phone", "Call park and dial by name", "More classic PBX features on the way.", "soon")],
        flow=[("Incoming call", "Head office number"), ("Business hours", "Mon–Sat"), ("IVR menu", "1 Sales · 2 Support · 0 Operator"), ("Department", "Support · in turns"), ("Voicemail", "emailed to the department")],
        how_h='Replace the PBX <span class="serif">box.</span>',
        how=["Sign up, choose a number and verify your business. Existing number porting is coming soon.",
             "Recreate your extensions, departments and menu in the dashboard. Run a test call, then publish.",
             "Your team answers in the browser, in the office or at home."],
        plan=("Business", "5,000 minutes per user and 2 numbers suit an office moving off an on-site PBX."),
        roadmap=[("soon", "Dial by name, Do Not Disturb, call screening and call waiting (V1)")] + R_TF,
        faq=[("Is a hosted PBX the same as a cloud PBX?", "Yes, the terms are used interchangeably: the PBX runs at the provider and you manage it online."),
             ("Can I keep my existing number?", "Number porting is coming soon as part of V1. Today you pick a new US local or Indian number when you sign up.")] + F("browser", "data", "price"),
        about=["Hosted PBX system", "Cloud PBX provider", "Hosted PBX provider", "IP PBX solution"]),
    "virtual-phone-system": dict(
        title="Virtual Phone System for Business | NetherTech", og="A virtual phone system for business",
        description="A virtual phone system for business: virtual numbers answered in the browser, IVR, ring groups and voicemail to email, with no SIM or desk phone required.",
        crumb="Virtual phone system", eyebrow="Virtual phone system",
        h1='A business number <span class="serif grad-text">that lives in the cloud.</span>',
        lead="Virtual business numbers not tied to a SIM or desk, answered by your team in a browser tab, with menus, ring groups and voicemail to email.",
        question="What is a virtual phone system?",
        answer="A virtual phone system gives a business phone numbers that are not tied to a SIM card or a desk phone. Calls are routed in the cloud to whoever should answer. NetherTech™ is a virtual phone system with US local and Indian virtual numbers, IVR menus, ring groups, queues and voicemail to email, answered in Chrome or Edge.",
        pain_h='One number, <span class="serif">many problems.</span>',
        pains=[("Number tied to a person", "When the business number is someone's SIM, it goes where they go."),
               ("No after-hours plan", "Calls ring out at night with no message or voicemail."),
               ("Can't share the load", "Only one person can answer the line.")],
        feat_h='Virtual numbers, <span class="serif">real routing.</span>',
        features=[("globe", "Virtual numbers", "US local numbers, and Indian numbers for India-registered businesses.", "live"),
                  ("users", "Ring the whole team", "Ring groups send calls to several people at once or in turns.", "live"),
                  ("flow", "Menus and hours", "IVR options and after-hours routing.", "live"),
                  ("mail", "Voicemail to email", "Missed calls become emailed voicemails.", "live"),
                  ("sms", "Texts from the same number", "Business SMS &amp; MMS add-on.", "live"),
                  ("globe", "International and toll-free numbers", "More number types.", "soon")],
        flow=[("Incoming call", "Virtual number"), ("Business hours", "Mon–Sat"), ("Ring group", "Team · all at once"), ("Queue", "max 2 min"), ("Voicemail", "emailed to the owner")],
        how_h='Get a virtual number <span class="serif">today.</span>',
        how=["Pick a virtual number at checkout and verify your business.",
             "Set business hours, a menu if you need one and who should ring. Test, then publish.",
             "Answer in the browser from anywhere. Add teammates as you grow."],
        plan=("Starter", "1 free number and 3 users to share the line."),
        roadmap=[("soon", "International, toll-free and vanity numbers (V1)"), ("soon", "Number porting (V1)")],
        faq=[("What is a virtual phone number?", "A phone number that isn't tied to a SIM or a desk phone. It's routed in the cloud to whoever should answer, on any computer with a browser."),
             ("Can I get a virtual number in India?", "Yes, for businesses registered in India, after carrier approval.")] + F("numbers", "browser", "price"),
        about=["Virtual phone system for business", "Virtual business phone system", "Virtual business phone number India", "Virtual phone number"]),
}

# ---------------------------------------------------------------- countries
CTRY = {
    "india": dict(
        title="Cloud Telephony and Call Center Software in India", og="Cloud telephony and call center software in India",
        description="Cloud telephony and call center software in India: Indian and US numbers, IVR, queues and recording in the browser, billed in rupees with GST via Razorpay.",
        crumb="India", eyebrow="Cloud telephony India",
        h1='Built in India. <span class="serif grad-text">Billed in rupees.</span>',
        lead="Indian businesses and BPOs get Indian numbers, US numbers answered from India, IVR menus in English or Hindi, and a GST invoice from an Indian company.",
        question="Is NetherTech a cloud telephony provider in India?",
        answer="Yes. NetherTech™ is a cloud telephony and call center platform built by BeeQ Media Labs (OPC) Pvt Ltd, an Indian company. Businesses registered in India can get Indian numbers after carrier approval, answer US local numbers from India, pay in rupees through Razorpay with GST, and keep data stored in India (Mumbai).",
        pain_h='What Indian teams <span class="serif">tell us.</span>',
        pains=[("EPABX and SIM juggling", "Office exchanges and SIM boxes that only work in one building."),
               ("US clients, Indian team", "Clients want a US number; the team works from India."),
               ("Dollar bills, no GST", "Foreign tools bill in dollars without a GST invoice.")],
        feat_h='Made for <span class="serif">Indian businesses.</span>',
        features=[("globe", "Indian numbers", "For businesses registered in India, after carrier approval.", "live"),
                  ("phone", "US numbers from India", "Answer US local numbers from India in the browser.", "live"),
                  ("voice", "Hindi or English greetings", "Typed greetings read in Hindi or English (India, US, UK).", "live"),
                  ("shield", "Data in India", "Stored in Mumbai, kept apart per company.", "live"),
                  ("sms", "DLT-ready texting", "Business SMS with approved templates (add-on).", "live"),
                  ("users", "Exotel as a carrier", "More Indian carrier choice.", "v2")],
        flow=[("Incoming call", "Indian number"), ("Business hours", "Mon–Sat, IST"), ("IVR menu", "Hindi · 1 Sales · 2 Support"), ("Ring group", "Sales · in turns"), ("Voicemail", "emailed to the team")],
        how_h='Sign up in <span class="serif">rupees.</span>',
        how=["Choose a plan and pay in INR through Razorpay; GST is added and you get a GST invoice from BeeQ Media Labs (OPC) Pvt Ltd.",
             "Pick a US number at once, or apply for an Indian number with your business documents. Verification must be completed within 30 days; if it's rejected, you get a full refund.",
             "Build your call flow, invite the team and answer in the browser."],
        plan=("Starter", "₹ pricing at the day's rate; 3 users and 2,000 minutes each to start."),
        roadmap=[("soon", "Indian toll-free and number porting where carriers allow (V1)"), ("v2", "Exotel and Telnyx as extra carriers")] + R_DIAL,
        faq=[("Can I pay in rupees?", "Yes. Indian customers pay in INR through Razorpay, with GST added. Rupee prices use the day's reference USD/INR rate plus ₹3 per US dollar."),
             ("Who issues the invoice?", "BeeQ Media Labs (OPC) Pvt Ltd, India, which builds NetherTech.")] + F("numbers", "data", "price"),
        about=["Cloud telephony India", "Call center software India", "Business phone system India", "Hosted PBX India", "Virtual business phone number India"]),
    "usa": dict(
        title="Business Phone System USA: Cloud Calls in a Browser", og="Business phone system for US teams and US customers",
        description="A cloud business phone system for the USA: US local numbers, IVR, queues, recording and business texting with A2P 10DLC, answered in the browser. From $25.",
        crumb="United States", eyebrow="Business phone system USA",
        h1='US numbers. <span class="serif grad-text">Answered anywhere.</span>',
        lead="US local numbers with IVR menus, ring groups, queues and recording, answered in a browser tab by teams in the US or offshore.",
        question="Does NetherTech work for US businesses?",
        answer="Yes. NetherTech™ provides US local numbers with call routing, IVR menus, queues, call recording and business texting (with A2P 10DLC registration). Teams answer in Chrome or Edge from the US or from offshore offices, and pay in US dollars through PayPal. Toll-free numbers, porting, caller ID name and E911 are coming soon.",
        pain_h='US phone lines, <span class="serif">simplified.</span>',
        pains=[("Offshore team, US customers", "Customers expect a US number, wherever the agent sits."),
               ("Texting rules", "US business texting needs A2P 10DLC registration."),
               ("Per-line pricing", "Old systems charge per line and per handset.")],
        feat_h='For US <span class="serif">customers.</span>',
        features=[("globe", "US local numbers", "Area codes your customers recognise.", "live"),
                  ("sms", "A2P 10DLC texting", "Register and text US numbers (SMS add-on).", "live"),
                  ("flow", "IVR and queues", "Menus, hours in US time zones and queues.", "live"),
                  ("rec", "Call recording", "With a consent announcement.", "live"),
                  ("shield", "Caller ID name and STIR/SHAKEN", "Show your company name and sign your calls.", "soon"),
                  ("phone", "E911 and toll-free", "Emergency calling for US numbers, and 8XX numbers.", "soon")],
        flow=[("Incoming call", "US local number"), ("Business hours", "Mon–Fri, US Eastern"), ("IVR menu", "1 Sales · 2 Support"), ("Queue", "Support · max 3 min"), ("Voicemail", "emailed to the team")],
        how_h='Get a US number <span class="serif">today.</span>',
        how=["Choose a plan, pick a US local number and pay in USD through PayPal.",
             "Complete carrier business verification within 30 days. Register for A2P 10DLC if you want to text.",
             "Build your call flow and answer in the browser from any country."],
        plan=("Business", "5,000 minutes per user for busy US lines, with 2 free numbers."),
        roadmap=[("soon", "Toll-free numbers, porting, caller ID name, STIR/SHAKEN and E911 (V1)")] + R_SUP,
        faq=[("Can I text US customers?", "Yes, with the Business SMS &amp; MMS add-on and A2P 10DLC registration, which US carriers require for business texting from local numbers."),
             ("Does NetherTech support 911?", "Not today. E911 for US numbers is coming soon. NetherTech is not for emergency calls until then.")] + F("numbers", "browser", "price"),
        about=["Business phone system USA", "Call center software USA", "Cloud phone system for business", "Virtual business phone system"]),
    "philippines": dict(
        title="Call Center Software for BPOs in the Philippines", og="Call center software for Philippine BPOs serving US customers",
        description="Call center software for BPOs in the Philippines: agents take US-number calls in the browser, with IVR, queues, recording and USD billing via PayPal.",
        crumb="Philippines", eyebrow="Call centre software Philippines",
        h1='Manila agents, <span class="serif grad-text">US numbers.</span>',
        lead="Philippine BPOs and outsourcing teams give agents a US business line in a browser tab, with IVR menus, queues and recording, billed in US dollars.",
        question="Can BPOs in the Philippines use NetherTech?",
        answer="Yes. BPOs and outsourcing companies in the Philippines can sign up and pay in US dollars through PayPal. Agents take and make calls on US local numbers (or Indian numbers for India-registered businesses) from Chrome or Edge, with IVR menus, queues, ring groups and call recording. Local Philippine numbers are not offered yet, and call data is stored in India.",
        pain_h='What Philippine BPOs <span class="serif">deal with.</span>',
        pains=[("Clients want US numbers", "US end customers expect a local US caller ID."),
               ("Hardware at every station", "Desk phones and on-site PBXs slow down every new account."),
               ("Hybrid floors", "Agents split between the site and home need the same line.")],
        feat_h='Built for <span class="serif">offshore voice.</span>',
        features=[("phone", "US local numbers", "Your agents in the Philippines answer US numbers in the browser.", "live"),
                  ("browser", "Browser agents", "Chrome or Edge and a headset; works on-site or at home.", "live"),
                  ("flow", "A flow per account", "Each client number gets its own menu, hours and queue.", "live"),
                  ("rec", "Recording for QA", "With a consent announcement; kept 30 days by default.", "live"),
                  ("users", "Supervisor tools", "Listen in, whisper, barge in and reports.", "soon"),
                  ("globe", "Philippine numbers", "Local numbers in more countries.", "soon")],
        flow=[("Incoming call", "Client · US number"), ("Business hours", "US Eastern, night shift in Manila"), ("IVR menu", "1 Billing · 2 Tech support"), ("Queue", "Tier 1 · max 3 min"), ("Voicemail", "emailed to the team lead")],
        how_h='Launch an account <span class="serif">this week.</span>',
        how=["Sign up, pick a US local number and pay in USD through PayPal. Complete carrier business verification within 30 days.",
             "Create departments for each account, draw a call flow per client number, test and publish.",
             "Agents sign in from the site or from home. Add seats one at a time as accounts grow."],
        plan=("Business", "5,000 minutes per agent and 2 free numbers for a first client account."),
        roadmap=R_SUP + [("soon", "International numbers (V1)")] + R_DIAL,
        faq=[("Do you offer Philippine phone numbers?", "Not yet. International numbers are coming soon. Today Philippine teams use US local numbers, or Indian numbers for India-registered businesses."),
             ("How do Philippine companies pay?", "In US dollars through PayPal. Monthly or yearly billing; yearly is 10% off voice plans."),
             ("Where is the data stored?", "In India (Mumbai), kept apart per company with row-level isolation. Check your clients' data requirements before you start.")] + F("dialler", "price"),
        about=["Call center software Philippines", "BPO software Philippines", "Cloud telephony Philippines", "Offshore call center software"]),
    "vietnam": dict(
        title="Call Center Software for Teams in Vietnam", og="Call center software for Vietnam teams serving US customers",
        description="Call center software for outsourcing teams in Vietnam: agents answer US-number calls in a browser, with IVR, queues and recording, paid in USD via PayPal.",
        crumb="Vietnam", eyebrow="Call centre software Vietnam",
        h1='Vietnam team, <span class="serif grad-text">US customers.</span>',
        lead="Outsourcing and customer support teams in Vietnam answer US business numbers in a browser tab, with menus, queues and recording, billed in US dollars.",
        question="Can teams in Vietnam use NetherTech?",
        answer="Yes. Companies in Vietnam can sign up and pay in US dollars through PayPal. Their agents make and take calls on US local numbers from Chrome or Edge, with IVR menus, queues, ring groups and recording. Vietnamese numbers and a Vietnamese-language interface are not available yet, and call data is stored in India.",
        pain_h='Serving the US <span class="serif">from Vietnam.</span>',
        pains=[("Local caller ID matters", "US customers answer US numbers; they ignore unknown international ones."),
               ("Time-zone shifts", "Night shifts need routing that follows US business hours."),
               ("Fast ramp-ups", "New client accounts need seats in days, not weeks.")],
        feat_h='What you get <span class="serif">today.</span>',
        features=[("phone", "US local numbers", "Answered in the browser from Vietnam.", "live"),
                  ("clock", "US business hours", "Routing follows your client's time zone.", "live"),
                  ("flow", "IVR menus and queues", "Visual call flows per client number.", "live"),
                  ("rec", "Recording for QA", "With a consent announcement.", "live"),
                  ("users", "Supervisor tools and reports", "For team leads on the floor.", "soon"),
                  ("globe", "Vietnamese numbers", "Local numbers in more countries.", "soon")],
        flow=[("Incoming call", "Client · US number"), ("Business hours", "US Pacific"), ("IVR menu", "1 Orders · 2 Support"), ("Ring group", "Agents · in turns"), ("Voicemail", "emailed to the team lead")],
        how_h='Set up <span class="serif">in a day.</span>',
        how=["Sign up, pick a US local number and pay in USD through PayPal. Verify your business within 30 days.",
             "Build a call flow per client, with hours in the client's time zone. Test and publish.",
             "Agents answer in the browser. The interface and greetings are in English today."],
        plan=("Starter", "3 agents with 2,000 minutes each for a first account; Business as you grow."),
        roadmap=R_SUP + [("soon", "International numbers (V1)")] + R_DIAL,
        faq=[("Is the dashboard available in Vietnamese?", "Not yet. The dashboard and typed greetings are in English (and Hindi for greetings). You can upload your own recorded greetings in any language."),
             ("Do you offer Vietnamese phone numbers?", "Not yet. International numbers are coming soon. Teams in Vietnam use US local numbers today.")] + F("browser", "data", "price"),
        about=["Call center software Vietnam", "Cloud telephony Vietnam", "VoIP provider Vietnam", "BPO solutions Vietnam"]),
}


def write(rel, text):
    f = PAGES / rel
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(text)


def short(p):
    return p["answer"].split(". ")[0] + "."


if __name__ == "__main__":
    ind_items = [("users", p["crumb"], p["lead"].split(". ")[0].rstrip(".") + ".", f"/industries/{s}") for s, p in IND.items()]
    for s, p in IND.items():
        sib = [("Industry", q["crumb"], q["lead"].split(". ")[0].rstrip(".") + ".", f"/industries/{t}") for t, q in IND.items() if t != s]
        p["parent"] = {"name": "Industries", "path": "/industries/"}
        write(f"industries/{s}.html", page("industries", "Industries", s, p, sib))
    write("industries/index.html", hub("industries", {
        "title": "Call Center Software by Industry | NetherTech", "ogTitle": "Call center software for your industry",
        "description": "How BPOs, automotive, travel, financial services, fintech, survey, logistics and support teams use NetherTech's cloud call center software in the browser.",
        "crumb": "Industries", "about": ["Call center software", "Industry call center solutions"]},
        'Call center software <span class="serif grad-text">for how your industry calls.</span>',
        "Every industry has its own calls. Here's how each one sets up NetherTech™: the menus, queues, numbers and features it uses today, and what's on the roadmap.",
        ind_items,
        extra_cards=[("users", "Customer support &amp; back office", "Helpdesks, customer care and back-office teams.", "/for/customer-support"),
                     ("phone", "Sales &amp; lead generation", "Inbound enquiries and outbound follow-ups.", "/for/sales-teams")],
        intro_q="Which industries use NetherTech?",
        intro_a="NetherTech™ is used as cloud call center software by BPOs and outsourcing companies, automotive and auto parts sellers, travel agencies, financial services and fintech teams, survey and market research teams, courier and logistics companies, and customer support teams. All of them get browser calling, US and Indian numbers, IVR, queues and recording.",
        faq=[("Is there one plan for every industry?", "Yes. All industries use the same plans: Starter, Business and Enterprise, priced per user per month. The setup (menus, queues, numbers) is what changes."),
             COMMON_FAQ["dialler"], COMMON_FAQ["supervisor"], COMMON_FAQ["price"]]))

    sol_items = [("flow", p["crumb"], p["lead"].split(". ")[0].rstrip(".") + ".", f"/solutions/{s}") for s, p in SOL.items()]
    for s, p in SOL.items():
        sib = [("Solution", q["crumb"], q["lead"].split(". ")[0].rstrip(".") + ".", f"/solutions/{t}") for t, q in SOL.items() if t != s]
        p["parent"] = {"name": "Solutions", "path": "/solutions/"}
        write(f"solutions/{s}.html", page("solutions", "Solutions", s, p, sib))
    write("solutions/index.html", hub("solutions", {
        "title": "Cloud Telephony, VoIP and Hosted PBX Solutions", "ogTitle": "Cloud telephony, VoIP and hosted PBX in one platform",
        "description": "NetherTech solutions: cloud telephony, VoIP phone system, hosted PBX, virtual phone system, call center software and business SMS, all in the browser.",
        "crumb": "Solutions", "about": ["Cloud telephony", "VoIP", "Hosted PBX", "Business phone system"]},
        'One platform. <span class="serif grad-text">Every way to call.</span>',
        "Cloud telephony, VoIP, hosted PBX and virtual numbers are four names for parts of the same thing. NetherTech™ does all of them in one browser dashboard.",
        sol_items,
        extra_cards=[("phone", "Business phone system", "Calls, numbers and extensions for the whole team.", "/business-phone"),
                     ("queue", "Call centre software", "Queues, routing and supervision.", "/call-centre"),
                     ("sms", "Business SMS &amp; MMS", "Texts from your business number.", "/business-sms"),
                     ("flow", "Call flows &amp; IVR", "Drag-and-drop routing and menus.", "/call-flows-ivr")],
        intro_q="What does NetherTech provide?",
        intro_a="NetherTech™ is a business telephony and cloud contact centre platform: business numbers in the US and India, a hosted PBX with extensions and departments, IVR call flows, queues, call recording and business SMS, answered in Chrome or Edge and priced per user per month.",
        faq=[("What's the difference between cloud telephony, VoIP and hosted PBX?", "VoIP is the technology (voice over the internet). Hosted or cloud PBX is the phone system built on it (extensions, routing, menus). Cloud telephony is the whole service, delivered online. NetherTech covers all three."),
             COMMON_FAQ["browser"], COMMON_FAQ["numbers"], COMMON_FAQ["price"]]))

    for s, p in CTRY.items():
        sib = [("Country", q["crumb"], q["lead"].split(". ")[0].rstrip(".") + ".", f"/{t}/") for t, q in CTRY.items() if t != s]
        html = page(s, p["crumb"], "", p, sib)
        html = html.replace(f'"path": "/{s}/"', f'"path": "/{s}/"').replace(f'<a href="/{s}/">{p["crumb"]}</a> · ', '').replace(f'All {p["crumb"].lower()} →', 'All features →').replace(f'href="/{s}/">All features', 'href="/features/">All features')
        write(f"{s}/index.html", html)
    print("industries", len(IND), "solutions", len(SOL), "countries", len(CTRY))
