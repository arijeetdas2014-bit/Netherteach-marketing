"""Generates the industry pages src/pages/for/*.html and the hub src/pages/for/index.html.

Only NetherTech facts that already appear on the service and pricing pages are used. V2 items are labelled
"Planned". Re-run after editing: python3 tools/gen_for.py
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

ICON = {
    "browser": '<rect x="3" y="4" width="18" height="13" rx="2"/><path d="M8 21h8M12 17v4"/>',
    "phone": '<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/>',
    "users": '<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20c0-3.6 2.9-6.5 6.5-6.5s6.5 2.9 6.5 6.5"/><path d="M16 4.6a3.5 3.5 0 0 1 0 6.8M18 13.8c2 .9 3.5 3 3.5 6.2"/>',
    "flow": '<rect x="9" y="2" width="6" height="5" rx="1"/><rect x="2" y="17" width="6" height="5" rx="1"/><rect x="16" y="17" width="6" height="5" rx="1"/><path d="M12 7v5M5 17v-2.5h14V17M12 12v2.5"/>',
    "queue": '<path d="M4 6h16M4 12h10M4 18h6"/><circle cx="18" cy="17" r="3"/>',
    "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    "sms": '<path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/><path d="M8 9h8M8 13h5"/>',
    "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
    "rec": '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="3.5"/>',
    "transfer": '<path d="M17 3l4 4-4 4"/><path d="M21 7H9"/><path d="M7 21l-4-4 4-4"/><path d="M3 17h12"/>',
    "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.5 3.8 5.5 3.8 9s-1.3 6.5-3.8 9c-2.5-2.5-3.8-5.5-3.8-9S9.5 5.5 12 3z"/>',
    "shield": '<path d="M12 3l7 3v6c0 4.5-3 7.5-7 9-4-1.5-7-4.5-7-9V6z"/><path d="M9 12l2 2 4-4"/>',
    "voice": '<path d="M11 5L6 9H3v6h3l5 4z"/><path d="M15.5 8.5a5 5 0 0 1 0 7M18.5 5.5a9 9 0 0 1 0 13"/>',
}


def svg(k: str) -> str:
    return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICON[k]}</svg>'


# Feature library (facts from the service pages). Each industry picks and re-words.
PAGES = {
    "sales-teams": {
        "name": "Sales & lead gen teams", "short": "Sales teams", "icon": "phone",
        "title": "Business Phone System for Sales Teams and Lead Generation",
        "description": "A browser phone system for sales and lead generation teams: call leads from Chrome with a business caller ID, US and Indian numbers, ring groups for inbound leads, transfers to closers and business texting. From $25 per user per month.",
        "eyebrow": "For sales & lead gen teams",
        "h1": 'Leads go cold in minutes. <span class="serif grad-text">Your phone shouldn\'t be the reason.</span>',
        "lead": "Call every lead from a browser tab with your business number as caller ID, route new enquiries to whoever's free, and hand hot ones to a closer without the \"let me call you back\" moment.",
        "answer": "NetherTech gives sales and lead generation teams a cloud phone system that runs in Chrome or Edge. Reps call leads from a browser with a US or Indian business number as caller ID, inbound enquiries ring a sales group, calls transfer to a closer mid-conversation, and approved text templates handle follow-ups. Plans start at $25 per user per month in packs of 3, with calling minutes and numbers included.",
        "pains": [
            ("Personal mobiles everywhere", "Leads get called from whoever's phone, then the rep leaves and the number (and the lead) goes with them."),
            ("Missed enquiries", "A new lead calls back, nobody's free, and the call rings out. That lead was warm five minutes ago."),
            ("Handoffs that hurt", "\"I'll get my senior to call you\" usually means the lead never hears back."),
        ],
        "features": [
            ("browser", "Call leads from a tab", "Reps call from Chrome or Edge with the company number as caller ID. No apps to install, no personal SIMs."),
            ("users", "Ring the sales squad", "Send new enquiries to a sales ring group, all at once or in turns, so the first free rep picks up."),
            ("transfer", "Hand off without the drop", "Transfer a hot call to a closer or pull them into a conference call while the lead is still on the line."),
            ("globe", "US and Indian numbers", "Calling US leads from India? Use a US local number. Selling in India? Use an Indian number (for India-registered businesses)."),
            ("sms", "Follow up by text", "Send follow-ups from approved templates on the Business SMS & MMS add-on, each one safety-checked before it's sent."),
            ("rec", "Coach from real calls", "Turn on call recording when you want it. Callers hear a consent announcement, and recordings are kept 30 days by default."),
        ],
        "flow": [("Incoming call", "Main sales line"), ("Business hours", "Mon–Sat, 9:30–19:00"), ("Ring group", "Sales · all at once"), ("Queue", "hold music · max 2 min"), ("Voicemail", "emailed to the sales lead")],
        "plan": ("Business", "5,000 minutes per user and 2 numbers per 3-user pack give an outbound-heavy team room to dial."),
        "v2": ["An AI agent that calls new leads and follows up by voice, WhatsApp and SMS", "A predictive and progressive dialler connected to your CRM and Google Sheets", "Desktop, iOS and Android apps alongside the browser"],
        "faq": [
            ("Can my reps call from a browser with our company number?", "Yes. Reps sign in to the NetherTech dashboard and call from Chrome or Edge with a headset. Outbound calls show your NetherTech business number as caller ID."),
            ("Does NetherTech have a dialler or CRM integration?", "Not yet. HubSpot, Pipedrive and Salesforce connections are coming soon. A predictive and progressive dialler that works with your CRM and Google Sheets is planned for NetherTech V2, with a target of June 2027. Neither is part of current plans."),
            ("How many minutes do we get?", "Calling minutes are included per user each month: 2,000 on Starter, 5,000 on Business and 10,000 on Enterprise."),
        ],
    },
    "customer-support": {
        "name": "Customer support & BPO", "short": "Support & BPO", "icon": "queue",
        "title": "Cloud Call Centre Software for Customer Support and BPO Teams",
        "description": "A browser-based phone system for support desks and BPO teams: IVR menus, call queues with position announcements, ring groups, business hours per time zone, voicemail to email and optional call recording. Data stored in India.",
        "eyebrow": "For customer support & BPO",
        "h1": 'Queues that don\'t make callers <span class="serif grad-text">rage-quit.</span>',
        "lead": "Sort callers with a menu, line them up in a queue that tells them where they stand, and get every call to the right agent, from a browser tab. US clients from India? Give them a US number.",
        "answer": "NetherTech is a cloud phone system for support and BPO teams that runs in Chrome or Edge. It includes IVR menus, call queues with hold music, position announcements and a maximum wait, ring groups, business hours and holidays per time zone, voicemail to email, transfers and optional call recording with a consent announcement. Data is stored in India (Mumbai), and US local numbers let teams in India serve US customers.",
        "pains": [
            ("Callers stuck in limbo", "No menu, no queue, no idea how long they'll wait. So they hang up and try again. And again."),
            ("Wrong agent, every time", "Billing calls land with tech support, returns land with sales, and every transfer adds a minute."),
            ("Shifts across time zones", "US clients call during your night. Without proper business hours, calls ring an empty floor."),
        ],
        "features": [
            ("flow", "Menus that sort callers", "\"Press 1 for orders, 2 for billing.\" Keys 0–9, * and #, with timeouts and repeats you control."),
            ("queue", "Queues with manners", "Callers hear hold music (yours or ours), their position in line, and never wait past the limit you set."),
            ("users", "Ring the right team", "Ring a department or user group all at once or in turns, so the next free agent picks up."),
            ("clock", "Hours per time zone", "Set your time zone, several open slots a day and holidays. Closed hours go to voicemail or another route."),
            ("mail", "Voicemail in the inbox", "After-hours messages are emailed to the number's owner or your admins. Nothing gets lost overnight."),
            ("shield", "Built for client data", "Data stored in India (Mumbai), two-factor admin sign-in, an audit log, and recording off until you turn it on."),
        ],
        "flow": [("Incoming call", "US support line"), ("Business hours", "US Eastern time · holidays set"), ("IVR menu", "1 Orders · 2 Billing · 0 Agent"), ("Queue", "position announced · max 5 min"), ("Voicemail", "emailed to support leads")],
        "plan": ("Enterprise", "10,000 minutes per user and 5 numbers per 3-user pack suit a busy floor with several client lines."),
        "v2": ["Desktop, iOS and Android apps alongside the browser", "AI call summaries and voicemail-to-text", "Telnyx and Exotel alongside Twilio and Plivo"],
        "faq": [
            ("Can agents in India answer a US support number?", "Yes. Choose a US local number and your call flow routes calls to agents who answer in the browser in India, over the internet. Business verification is required before calls go live."),
            ("Do queues announce the caller's position?", "Yes. Callers hear hold music, their position in the queue, and you set a maximum wait after which the call moves to the next step, such as voicemail."),
            ("Is call recording available?", "Yes. It's off until your admin turns it on. Callers then hear a consent announcement, and recordings are stored in India and kept for 30 days by default."),
        ],
    },
    "ecommerce": {
        "name": "E-commerce & D2C brands", "short": "E-commerce & D2C", "icon": "sms",
        "title": "Business Phone and SMS for E-commerce and D2C Brands",
        "description": "Customer calls and texts for online stores and D2C brands: one business number customers recognise, an IVR for order and return questions, queues for sale days and approved SMS templates for order updates. Runs in the browser.",
        "eyebrow": "For e-commerce & D2C brands",
        "h1": '"Where\'s my order?" <span class="serif grad-text">Answered, not ignored.</span>',
        "lead": "Give customers one number they recognise for calls and texts, sort order and return questions with a menu, and survive sale days with a queue that keeps people calm.",
        "answer": "NetherTech gives online stores and D2C brands a business phone number for calls and texts that runs in a browser. An IVR menu sorts order, return and payment questions, queues hold callers during busy sale days, and the Business SMS & MMS add-on sends updates from approved templates with a safety check on every message. Voice plans start at $25 per user per month; messaging starts at ₹999 per company per month.",
        "pains": [
            ("Sale-day call storms", "Your campaign works, the phone explodes, and half the callers hear a busy tone."),
            ("Texts from random numbers", "Order updates from a personal phone look like spam, so customers ignore them."),
            ("The same three questions", "Order status, returns, payment issues. All landing on the same overwhelmed person."),
        ],
        "features": [
            ("phone", "One number they know", "Customers call and receive texts from the same business number, so they know it's really you."),
            ("flow", "Sort it before it rings", "\"Press 1 for an order, 2 for returns.\" Each option goes to the right person or queue."),
            ("queue", "Calm on sale days", "Queues with hold music and position announcements, plus a maximum wait before voicemail."),
            ("sms", "Order updates by text", "Transactional templates with fill-in blanks like {first_name}, approved once and checked on every send."),
            ("transfer", "Escalate in one click", "Transfer a tricky return to a senior or pull in a teammate without hanging up."),
            ("mail", "Night-time voicemail", "Calls after hours go to voicemail and land in your inbox, ready for the morning shift."),
        ],
        "flow": [("Incoming call", "Customer care line"), ("Business hours", "10:00–20:00 · sale days extended"), ("IVR menu", "1 Order · 2 Returns · 3 Payment"), ("Queue", "position announced"), ("Voicemail", "emailed to support")],
        "plan": ("Starter + SMS", "Starter for a small care team, plus the Business SMS & MMS add-on for order updates from your business number."),
        "v2": ["Leads from Meta Ads and Google Ads through Google Sheets", "An AI agent that follows up by SMS, WhatsApp and voice", "An AI check on top of today's message safety rules"],
        "faq": [
            ("Can we send order updates by SMS?", "Yes, with the Business SMS & MMS add-on. You write templates with blanks, such as an order number, choose the Transactional category and send them for approval, which usually takes 1 to 2 business days."),
            ("Does NetherTech connect to our store platform?", "Not today. NetherTech doesn't integrate with store platforms. Messages are sent from the dashboard using your approved templates."),
            ("Can customers text pictures?", "The add-on covers SMS and picture messages (MMS) sent from your business number. Availability depends on the destination country, number type and carrier registration."),
        ],
    },
    "real-estate": {
        "name": "Real estate", "short": "Real estate", "icon": "users",
        "title": "Business Phone System for Real Estate Agents and Brokers",
        "description": "One business number for every listing and ad: ring agents in turns, catch after-hours enquiries with voicemail to email, and send visit reminders by approved SMS. A browser phone system for real estate teams.",
        "eyebrow": "For real estate teams",
        "h1": 'Every enquiry is a deal. <span class="serif grad-text">Stop letting them ring out.</span>',
        "lead": "Put one business number on every ad and board, ring your agents in turns so leads are shared fairly, and catch the 9 pm buyer with voicemail that lands in your inbox.",
        "answer": "NetherTech gives real estate teams a business phone number and call routing in a browser. Enquiries ring agents all at once or in turns, after-hours callers leave voicemail that is emailed to the team, calls transfer between agents, and the Business SMS & MMS add-on sends visit reminders from approved templates. Plans start at $25 per user per month, in packs of 3.",
        "pains": [
            ("Leads on personal phones", "Buyers call an agent's own number. When the agent leaves, so does the pipeline."),
            ("Who gets the lead?", "The same agent grabs every call while the rest of the team waits around."),
            ("Evening and weekend calls", "Buyers browse at night. A missed call at 9 pm is a site visit that never happens."),
        ],
        "features": [
            ("phone", "One number on every ad", "Use a business number on listings, boards and ads, owned by the company, not one agent."),
            ("users", "Share leads fairly", "Ring agents one by one in turns, or all at once when speed matters more."),
            ("clock", "Hours that fit the job", "Several open slots a day plus holidays. Outside them, calls go to voicemail or a duty agent."),
            ("mail", "Voicemail to email", "After-hours enquiries arrive in your inbox with the caller's message."),
            ("sms", "Visit reminders by text", "Send site-visit reminders from approved Service templates with the Business SMS & MMS add-on."),
            ("transfer", "Pass to the right agent", "Transfer a caller to the agent handling that project without asking them to call back."),
        ],
        "flow": [("Incoming call", "Listings line"), ("Business hours", "Mon–Sun · 10:00–19:00"), ("Ring group", "Agents · in turns"), ("Voicemail", "after hours · emailed to the team")],
        "plan": ("Business", "Room for up to 9 users, with 2 numbers per 3-user pack for different projects or ad campaigns."),
        "v2": ["Leads from Meta Ads and Google Ads through Google Sheets", "An AI agent that calls new leads and follows up", "Desktop, iOS and Android apps alongside the browser"],
        "faq": [
            ("Can agents answer from their phones?", "NetherTech runs in Chrome or Edge on a computer today, with desktop, iOS and Android apps planned for NetherTech V2. Calls can also be forwarded to an outside number as a step in your call flow."),
            ("Can we use different numbers for different projects?", "Yes. Each 3-user pack includes numbers (1 on Starter, 2 on Business, 5 on Enterprise), and each number can have its own call flow."),
            ("Can we send site-visit reminders by SMS?", "Yes, with the Business SMS & MMS add-on, using templates you write and get approved once."),
        ],
    },
    "education": {
        "name": "Education & coaching", "short": "Education", "icon": "voice",
        "title": "Phone System for Schools, Colleges and Coaching Institutes",
        "description": "Handle admission-season calls with an IVR menu, queues and Hindi or English greetings, route fee and transport questions to the right desk, and send reminders to parents by SMS. A browser-based phone system for education.",
        "eyebrow": "For schools, colleges & coaching",
        "h1": 'Admission season, <span class="serif grad-text">minus the meltdown.</span>',
        "lead": "Route admissions, fees and transport questions to the right desk, greet parents in English or Hindi, and keep the phone line calm when every family calls on the same day.",
        "answer": "NetherTech gives schools, colleges and coaching institutes a cloud phone system in the browser. An IVR menu sends admissions, fees and transport calls to the right desk, queues hold callers in busy weeks, greetings can be read aloud in English (India, US or UK) or Hindi, and the Business SMS & MMS add-on sends reminders from approved templates. Plans start at $25 per user per month, in packs of 3.",
        "pains": [
            ("One number, every question", "Admissions, fees, transport and results all hit the same front desk."),
            ("Peak-week chaos", "Results day or admission season, and the line is busy for hours."),
            ("Parents who prefer Hindi", "An English-only phone menu loses half your callers at \"press 1\"."),
        ],
        "features": [
            ("flow", "A menu for every desk", "\"Press 1 for admissions, 2 for fees, 3 for transport.\" Each key goes to the right person or team."),
            ("voice", "Greetings in Hindi or English", "Type a greeting and have it read in English (India, US or UK) or Hindi, or upload your own recording."),
            ("queue", "Queues for peak weeks", "Callers wait their turn with hold music and hear their place in line."),
            ("clock", "Office hours and holidays", "Set your timings and holidays once. Closed hours go to voicemail."),
            ("sms", "Reminders to parents", "Send fee and event reminders from approved templates with the Business SMS & MMS add-on."),
            ("shield", "Data kept in India", "Your institution's data is stored in India (Mumbai), and only your team can see it."),
        ],
        "flow": [("Incoming call", "Main office line"), ("Greeting", "Hindi and English"), ("IVR menu", "1 Admissions · 2 Fees · 3 Transport"), ("Queue", "position announced"), ("Voicemail", "emailed to the office")],
        "plan": ("Business", "Up to 9 users for admissions, accounts and the front desk, with 5,000 minutes per user."),
        "v2": ["An AI agent that follows up with enquiries by voice, WhatsApp and SMS", "Lead workflows for Meta Ads and Google Ads campaigns", "Desktop, iOS and Android apps alongside the browser"],
        "faq": [
            ("Can our phone menu greet callers in Hindi?", "Yes. Type the greeting and have it read aloud in Hindi or English (India, US or UK), or upload your own MP3 or WAV recording up to 5 MB."),
            ("Can we send SMS reminders to parents?", "Yes, with the Business SMS & MMS add-on, using approved templates. In India, business SMS also falls under TRAI's DLT registration rules for senders, headers and templates."),
            ("Do we need desk phones?", "No. Staff answer in Chrome or Edge with a headset. There's no hardware to buy."),
        ],
    },
    "clinics": {
        "name": "Clinics & healthcare", "short": "Clinics", "icon": "clock",
        "title": "Phone System for Clinics, Diagnostic Centres and Healthcare Practices",
        "description": "Appointment and report calls sorted by an IVR menu, business hours and holidays, queues, voicemail to email and SMS appointment reminders. Call recording off by default and data stored in India. A browser phone system for clinics.",
        "eyebrow": "For clinics & healthcare",
        "h1": 'Patients call to book, <span class="serif grad-text">not to wait.</span>',
        "lead": "Send appointment, report and billing calls to the right desk, tell callers your hours (and holidays) before they wait, and send reminders that cut no-shows. Recording stays off unless you choose it.",
        "answer": "NetherTech gives clinics and healthcare practices a cloud phone system in the browser. An IVR menu routes appointment, report and billing calls, business hours and holidays decide what callers hear, queues and voicemail to email catch busy moments, and the Business SMS & MMS add-on sends appointment reminders from approved templates. Call recording is off by default, and data is stored in India.",
        "pains": [
            ("Reception on fire", "Bookings, reports, directions and billing, all on one line, all at once."),
            ("Calls after closing", "Patients call after hours, hear nothing useful, and call another clinic."),
            ("No-shows", "Appointments forgotten, slots wasted, and nobody had time to call and remind them."),
        ],
        "features": [
            ("flow", "Route by reason", "\"Press 1 to book, 2 for reports, 3 for billing.\" Each option reaches the right desk."),
            ("clock", "Hours and holidays", "Callers hear when you're open. Holidays are set once, so nobody waits on a closed line."),
            ("voice", "Clear greetings", "Typed greetings read aloud in English or Hindi, or your own recording. You can tell callers to dial emergency services for emergencies."),
            ("queue", "Queues, not busy tones", "Callers wait their turn with hold music and hear their place in line."),
            ("sms", "Appointment reminders", "Send reminders from approved Service templates with the Business SMS & MMS add-on."),
            ("shield", "Privacy first", "Recording off by default, data stored in India (Mumbai), two-factor sign-in for admins."),
        ],
        "flow": [("Incoming call", "Clinic line"), ("Business hours", "9:00–21:00 · holidays set"), ("IVR menu", "1 Book · 2 Reports · 3 Billing"), ("Queue", "max 3 min"), ("Voicemail", "emailed to reception")],
        "plan": ("Starter", "3 users with 2,000 minutes each and 1 number suit a single clinic. Move to Business as you add branches."),
        "v2": ["Desktop, iOS and Android apps alongside the browser", "An AI agent that follows up by voice, WhatsApp and SMS", "Telnyx and Exotel alongside Twilio and Plivo"],
        "faq": [
            ("Is call recording on by default?", "No. Recording is off until your admin turns it on. When it's on, callers hear a consent announcement, and recordings are stored in India and kept for 30 days by default."),
            ("Can NetherTech handle emergency calls?", "No. NetherTech is for business calls. Your greeting can tell callers to contact local emergency services for emergencies."),
            ("Can we send appointment reminders?", "Yes, with the Business SMS & MMS add-on, using templates you write once and get approved, with a safety check on every message."),
        ],
    },
}


def card(icon, title, text, delay):
    d = f' data-delay="{delay}"' if delay else ""
    return f'<article class="sv-card reveal"{d}><span class="sv-card__ic" aria-hidden="true">{svg(icon)}</span><h3>{title}</h3><p>{text}</p></article>'


def page(slug: str, p: dict) -> str:
    pains = "".join(f'<div class="ind-pain reveal" data-delay="{i}"><b>{t}</b><p>{x}</p></div>' for i, (t, x) in enumerate(p["pains"]))
    feats = "".join(card(ic, t, x, i % 3) for i, (ic, t, x) in enumerate(p["features"]))
    steps = "".join(f'<li><span class="ind-flow__k">{k}</span><b>{v}</b></li>' for k, v in p["flow"])
    v2 = "".join(f"<li><b>Planned</b>{x}</li>" for x in p["v2"])
    faq = "\n      ".join(f'<details class="faq-item"><summary>{q}</summary><div class="faq-a"><p>{a}</p></div></details>' for q, a in p["faq"])
    others = [s for s in PAGES if s != slug][:3]
    more = "".join(
        f'<a class="reveal" data-delay="{i}" href="/for/{s}"><span class="k">For</span><h3>{PAGES[s]["name"]}</h3><p>{PAGES[s]["lead"].split(".")[0]}.</p><span class="go">See how →</span></a>'
        for i, s in enumerate(others[:2])
    )
    plan_name, plan_why = p["plan"]
    return f'''<!--meta {{
  "title": "{p["title"]} | NetherTech",
  "description": "{p["description"]}",
  "path": "/for/{slug}",
  "out": "for/{slug}.html",
  "crumb": "{p["name"]}",
  "nav": "product",
  "about": ["{p["title"]}", "Cloud phone system", "Business phone system", "IVR"],
  "bodyClass": "page-industry"
}} -->

<section class="page-hero ind-hero">
  <div class="container ind-hero__grid">
    <div>
      <p class="eyebrow reveal"><a href="/for/">Teams like yours</a> · {p["eyebrow"]}</p>
      <h1 class="display reveal">{p["h1"]}</h1>
      <p class="lead reveal">{p["lead"]}</p>
      <div class="hero-ctas reveal"><a class="btn btn--solid" href="/pricing">See plans →</a><a class="btn btn--outline" href="/contact">Talk to a human</a></div>
    </div>
    <figure class="ind-flow reveal" data-delay="1" aria-label="Example call flow">
      <figcaption>Example call flow</figcaption>
      <ol>{steps}</ol>
      <span class="ind-flow__tag">Built in the drag-and-drop editor · test call before you publish</span>
    </figure>
  </div>
</section>

<section class="sv-glance" aria-label="NetherTech for {p["short"]} at a glance">
  <div class="container">
    <div class="answer-box reveal"><b>How does NetherTech help {p["name"].lower()}?</b><p>{p["answer"]}</p></div>
  </div>
</section>

<section class="section" aria-labelledby="ind-pain">
  <div class="container">
    <div class="sv-section-head reveal"><p class="eyebrow">Sound familiar?</p><h2 class="h2" id="ind-pain">The phone problems <span class="serif">nobody posts about.</span></h2></div>
    <div class="ind-pains">{pains}</div>
  </div>
</section>

<section class="section section--alt" aria-labelledby="ind-feat">
  <div class="container">
    <div class="sv-section-head reveal"><p class="eyebrow">How NetherTech fits</p><h2 class="h2" id="ind-feat">Built for how <span class="serif">your team actually works.</span></h2></div>
    <div class="sv-features">{feats}</div>
  </div>
</section>

<section class="section" aria-labelledby="ind-plan">
  <div class="container sv-split">
    <div class="reveal">
      <p class="eyebrow">Where to start</p>
      <h2 class="h2" id="ind-plan">Our pick: <span class="serif">{plan_name}.</span></h2>
      <p class="lead">{plan_why}</p>
      <div class="hero-ctas" style="justify-content:flex-start;margin-top:28px"><a class="btn btn--solid" href="/pricing">Compare plans →</a></div>
    </div>
    <div class="sv-rows reveal" data-delay="1" style="margin-top:0">
      <div class="sv-row"><span>Starter</span><b><span data-plan-usd="25">$25</span> / user / month · 2,000 min</b></div>
      <div class="sv-row"><span>Business</span><b><span data-plan-usd="49">$49</span> / user / month · 5,000 min</b></div>
      <div class="sv-row"><span>Enterprise</span><b><span data-plan-usd="99">$99</span> / user / month · 10,000 min</b></div>
      <div class="sv-row"><span>Users</span><b>Sold in packs of 3</b></div>
      <div class="sv-row"><span>Business SMS &amp; MMS</span><b>Add-on from <span data-inr="999">₹999</span> / company / month</b></div>
      <div class="sv-row"><span>Pay in</span><b>₹ via Razorpay or $ via PayPal</b></div>
    </div>
  </div>
</section>

<section class="section section--alt" aria-labelledby="ind-v2" style="padding-top:60px">
  <div class="container">
    <div class="sv-next reveal">
      <div>
        <span class="sv-tag">Planned · NetherTech V2</span>
        <h2 class="h3" id="ind-v2">What's coming for {p["short"].lower()}.</h2>
        <p>Roadmap, not the menu: V2 isn't in today's plans and doesn't have a price yet. Target: June 2027.</p>
        <a class="link-arrow" href="/pricing#v2">See the V2 roadmap →</a>
      </div>
      <ul>{v2}</ul>
    </div>
  </div>
</section>

<section class="section" id="faq" aria-labelledby="ind-faq">
  <div class="container">
    <div class="sv-section-head center reveal"><p class="eyebrow">FAQ</p><h2 class="h2" id="ind-faq">Quick <span class="serif">answers.</span></h2></div>
    <div class="faq">
      {faq}
    </div>
  </div>
</section>

<section class="section section--alt" style="padding-top:80px" aria-labelledby="ind-more">
  <div class="container">
    <div class="sv-section-head reveal"><p class="eyebrow">Other teams</p><h2 class="h2" id="ind-more">Same phone system, <span class="serif">different vibe.</span></h2></div>
    <div class="sv-more">{more}</div>
    <p class="ind-all reveal"><a class="link-arrow" href="/for/">All teams →</a></p>
  </div>
</section>

<section class="cta">
  <div class="container">
    <h2 class="reveal">Your next call could be your best customer. <span class="serif">Pick up.</span></h2>
    <div class="hero-ctas"><a class="btn btn--solid" href="/pricing">See pricing →</a><a class="btn btn--outline" href="/contact">Talk to sales</a></div>
  </div>
</section>
'''


def hub() -> str:
    cards = "".join(
        f'<a class="ind-card reveal" data-delay="{i % 3}" href="/for/{s}"><span class="sv-card__ic" aria-hidden="true">{svg(p["icon"])}</span><h2>{p["name"]}</h2><p>{p["lead"].split(".")[0]}.</p><span class="go">See how →</span></a>'
        for i, (s, p) in enumerate(PAGES.items())
    )
    return f'''<!--meta {{
  "title": "NetherTech for Your Team: Sales, Support, E-commerce, Real Estate, Education and Clinics",
  "description": "How teams use NetherTech's browser phone system: sales and lead gen, customer support and BPO, e-commerce and D2C, real estate, education and clinics. Call flows, queues, business numbers and texting.",
  "path": "/for/",
  "out": "for/index.html",
  "crumb": "Teams like yours",
  "nav": "product",
  "bodyClass": "page-industry"
}} -->

<section class="page-hero">
  <div class="container">
    <p class="eyebrow reveal">Teams like yours</p>
    <h1 class="display reveal">One phone system. <span class="serif grad-text">Six ways to slay it.</span></h1>
    <p class="lead reveal">Same browser phone, same call flows, same numbers. Here's how different teams set it up for the calls they actually get.</p>
  </div>
</section>

<section class="section" style="padding-top:30px">
  <div class="container">
    <div class="ind-grid">{cards}</div>
  </div>
</section>

<section class="cta">
  <div class="container">
    <h2 class="reveal">Don't see your team? <span class="serif">Tell us how you take calls.</span></h2>
    <div class="hero-ctas"><a class="btn btn--solid" href="/contact">Talk to a human →</a><a class="btn btn--outline" href="/pricing">See pricing</a></div>
  </div>
</section>
'''


if __name__ == "__main__":
    out = ROOT / "src/pages/for"
    out.mkdir(parents=True, exist_ok=True)
    for slug, p in PAGES.items():
        (out / f"{slug}.html").write_text(page(slug, p))
    (out / "index.html").write_text(hub())
    print("wrote", len(PAGES), "industry pages + hub")
