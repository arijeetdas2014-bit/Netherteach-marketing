"""V1 feature pages: /outbound-dialler, /call-centre, /numbers, /integrations and the /features overview.

One registry (FEATURES) drives every page. To launch a feature, change its status from "soon" to "live" and
re-run: python3 tools/gen_v1.py && node build.mjs. Status values:
  live = in today's plans · soon = V1, being built (D-59) · v2 = planned for V2 (target June 2027)
Copy never claims a "soon" feature works today.
"""
import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAGES = ROOT / "src/pages"

# id, name, one-line description, area, status
FEATURES = [
    # ---- Calling (live today)
    ("browser-calls", "Calls in the browser", "Make and take business calls in a Chrome or Edge tab with a headset.", "calling", "live"),
    ("extensions", "Extensions & departments", "Every teammate gets an extension; sort people into departments.", "calling", "live"),
    ("transfer", "Hold, mute, transfer, conference", "Pass callers to a teammate or pull one into the call.", "calling", "live"),
    ("voicemail-email", "Voicemail to email", "Messages land in the inboxes you choose.", "calling", "live"),
    ("recording", "Call recording", "Off by default; on per company, user or call type, with a consent announcement.", "calling", "live"),
    ("history", "Call & message history", "Every call and text, with its outcome, in one list.", "calling", "live"),
    # ---- Call flows (live)
    ("flow-builder", "Drag-and-drop call flows", "Build the path every call takes on a canvas, then test-call it.", "flows", "live"),
    ("ivr", "IVR menus", "\"Press 1 for sales\" with keys 0–9, * and #, timeouts and repeats.", "flows", "live"),
    ("hours", "Business hours & holidays", "Open and closed times per time zone, several slots a day.", "flows", "live"),
    ("queues", "Queues with position announcements", "Hold music, place in line and a maximum wait.", "flows", "live"),
    ("ring-groups", "Ring groups & user groups", "Ring a team all at once or one by one.", "flows", "live"),
    ("greetings", "Greetings in English or Hindi", "Typed greetings read aloud, or your own recording.", "flows", "live"),
    # ---- Messaging (live)
    ("sms", "Business SMS & MMS", "Text from your business number with approved templates.", "messaging", "live"),
    ("sms-safety", "Message safety check", "Every message checked before it's sent.", "messaging", "live"),
    ("10dlc", "A2P 10DLC registration", "Register to text US numbers, from the dashboard.", "messaging", "live"),
    # ---- Security (live)
    ("data-india", "Data stored in India", "Account data, recordings and documents in Mumbai.", "security", "live"),
    ("2fa", "Two-factor sign-in", "Authenticator-app codes; required for sensitive admin actions.", "security", "live"),
    ("audit", "Audit log", "Logins, changes and important actions, recorded.", "security", "live"),
    # ---- Outbound (D-59, soon)
    ("preview-dialler", "Preview dialler", "See who you're calling and their last note before the call starts.", "outbound", "soon"),
    ("voicemail-drop", "Voicemail drop", "Hit voicemail? Drop a pre-recorded message in one click and move on.", "outbound", "soon"),
    ("dispositions", "Call tagging & dispositions", "Tag every outcome: interested, call back, not now.", "outbound", "soon"),
    ("campaigns", "Campaign scheduling", "Plan calling campaigns and when they run.", "outbound", "soon"),
    ("click-to-call", "Click-to-call & Chrome extension", "Click any phone number in your browser to call it.", "outbound", "soon"),
    ("auto-answer", "Auto answer", "Choose how fast campaign calls connect to agents.", "outbound", "soon"),
    ("reputation", "Number reputation management", "Keep an eye on your caller ID's reputation so calls get picked up.", "outbound", "soon"),
    ("flag-replace", "Flagged-number replacement", "If a number gets flagged as spam, swap it out automatically.", "outbound", "soon"),
    # ---- Call centre (soon)
    ("skills", "Skills & priority routing", "Send calls to the right person by skill, availability or priority.", "callcentre", "soon"),
    ("callback", "Customer callback", "Callers hang up and keep their place in line; you call them back.", "callcentre", "soon"),
    ("vip-block", "VIP & block lists", "Fast-track your best customers, shut out spam callers.", "callcentre", "soon"),
    ("dnd", "Do Not Disturb", "Agents pause incoming calls without logging out.", "callcentre", "soon"),
    ("statuses", "Custom user statuses", "Lunch, training, wrap-up: statuses that control who gets calls.", "callcentre", "soon"),
    ("dial-by-name", "Dial by name", "Callers find a teammate by spelling their name.", "callcentre", "soon"),
    ("screening", "Call screening & call waiting", "Know who's calling before you pick up; never miss a second call.", "callcentre", "soon"),
    ("duration", "Call duration limits", "Cap how long calls can run.", "callcentre", "soon"),
    ("contacts", "Contact book & call notes", "Client cards with every call and the notes your team left.", "callcentre", "soon"),
    ("roles", "Custom roles & permissions", "Build roles with exactly the access each person needs.", "callcentre", "soon"),
    # ---- Supervision & reports (soon)
    ("listen", "Listen in", "Supervisors hear live calls silently to coach later.", "supervision", "soon"),
    ("whisper", "Whisper", "Coach an agent mid-call; the customer can't hear.", "supervision", "soon"),
    ("barge", "Barge in", "Join the call and talk to the customer.", "supervision", "soon"),
    ("takeover", "Take over", "Step in and take the call from the agent.", "supervision", "soon"),
    ("dashboard", "Live dashboard", "Who's on calls, who's free and how long people are waiting.", "supervision", "soon"),
    ("workspaces", "Supervisor & agent workspaces", "Everything each role needs on one screen.", "supervision", "soon"),
    ("reports", "Call centre reports", "Volume, productivity, dispositions and campaign results.", "supervision", "soon"),
    # ---- Numbers (live + soon)
    ("us-numbers", "US local numbers", "Give US customers a local number to call.", "numbers", "live"),
    ("in-numbers", "Indian numbers", "For businesses registered in India, after verification.", "numbers", "live"),
    ("tollfree", "Toll-free numbers", "Free-to-call numbers that look big-brand.", "numbers", "soon"),
    ("vanity", "Vanity numbers", "Numbers that spell something people remember.", "numbers", "soon"),
    ("intl", "International numbers", "Local numbers in more countries.", "numbers", "soon"),
    ("porting", "Number porting", "Bring the number you already have.", "numbers", "soon"),
    ("cnam", "Company name as caller ID", "Customers see your business name, not just digits.", "numbers", "soon"),
    ("stir", "STIR/SHAKEN", "Verified caller ID on US calls, so you don't look like spam.", "numbers", "soon"),
    ("e911", "E911", "Emergency calling for US and Canada numbers, with your registered address.", "numbers", "soon"),
    ("deskphones", "Desk phones (SIP)", "Prefer a handset? Connect SIP desk phones.", "numbers", "soon"),
    # ---- Integrations (soon)
    ("hubspot", "HubSpot", "Calls and outcomes logged against your HubSpot contacts.", "integrations", "soon"),
    ("salesforce", "Salesforce", "Call from Salesforce and keep records in sync.", "integrations", "soon"),
    ("pipedrive", "Pipedrive", "Calls tied to the deals your team is chasing.", "integrations", "soon"),
    ("zoho", "Zoho CRM", "Connect the CRM your team already runs on.", "integrations", "soon"),
    ("zapier", "Zapier", "Send call events to thousands of apps.", "integrations", "soon"),
    ("gmail", "Gmail", "Calls and voicemails alongside your email.", "integrations", "soon"),
    ("balto", "Balto", "Real-time agent guidance on live calls.", "integrations", "soon"),
    ("api", "Public API", "Build your own integrations on NetherTech.", "integrations", "soon"),
    # ---- V2
    ("predictive", "Predictive & progressive dialler", "Dials ahead through lead lists, connected to your CRM and Google Sheets.", "v2", "v2"),
    ("ai-agent", "AI lead agent", "Calls new leads and follows up by voice, WhatsApp and SMS.", "v2", "v2"),
    ("ai-tools", "AI call tools", "Call summaries, voicemail-to-text and answering-machine detection.", "v2", "v2"),
    ("sheets", "Google Sheets & ad leads", "Leads from Meta Ads and Google Ads, through Google Sheets.", "v2", "v2"),
    ("apps", "Desktop & mobile apps", "Windows, macOS, iOS and Android apps.", "v2", "v2"),
    ("carriers", "More carriers", "Telnyx and Exotel alongside Twilio and Plivo.", "v2", "v2"),
]

STATUS = {"live": ("Live", "ft-live"), "soon": ("Coming soon", "ft-soon"), "v2": ("Planned · V2", "ft-v2")}
AREAS = {
    "calling": "Calling", "flows": "Call flows & IVR", "messaging": "Messaging", "security": "Security",
    "outbound": "Outbound", "callcentre": "Call centre", "supervision": "Supervision & reports",
    "numbers": "Numbers & caller ID", "integrations": "Integrations", "v2": "V2 roadmap",
}
AREA_LINK = {"calling": "/business-phone", "flows": "/call-flows-ivr", "messaging": "/business-sms", "security": "/security",
             "outbound": "/outbound-dialler", "callcentre": "/call-centre", "supervision": "/call-centre",
             "numbers": "/numbers/", "integrations": "/integrations", "v2": "/pricing#v2"}

ICON = {
    "dial": '<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/>',
    "headset": '<path d="M3 18v-6a9 9 0 0 1 18 0v6"/><path d="M21 19a2 2 0 0 1-2 2h-1v-6h3zM3 19a2 2 0 0 0 2 2h1v-6H3z"/>',
    "hash": '<path d="M5 9h14M5 15h14M10 4L8 20M16 4l-2 16"/>',
    "plug": '<path d="M9 2v6M15 2v6M6 8h12v4a6 6 0 0 1-12 0zM12 18v4"/>',
    "grid": '<rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/><rect x="14" y="14" width="7" height="7" rx="1"/>',
}


def esc(s):
    return html.escape(s, quote=True)


def svg(k):
    return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICON[k]}</svg>'


def badge(status):
    label, cls = STATUS[status]
    return f'<span class="ft-badge {cls}">{label}</span>'


def cards(areas):
    out = []
    for i, (fid, name, desc, area, st) in enumerate(f for f in FEATURES if f[3] in areas):
        out.append(f'<article class="ft-card reveal" data-delay="{i % 3}" id="f-{fid}">{badge(st)}<h3>{esc(name)}</h3><p>{esc(desc)}</p></article>')
    return "".join(out)


def page_status(areas):
    sts = [f[4] for f in FEATURES if f[3] in areas]
    return "live" if all(s == "live" for s in sts) else "soon"


def faq(items):
    return "\n      ".join(f'<details class="faq-item"><summary>{esc(q)}</summary><div class="faq-a"><p>{esc(a)}</p></div></details>' for q, a in items)


def meta(**m):
    return f"<!--meta {json.dumps(m, ensure_ascii=False, indent=2)} -->\n"


LEGEND = '<p class="ft-legend reveal">' + "".join(f'{badge(k)}' for k in ("live", "soon")) + '<span>Coming soon = in our V1 build, not switched on yet.</span></p>'


# ------------------------------------------------------------------------------------------------ animated visuals
def vis_dialler():
    rows = [("Riya Sharma", "Kapoor Traders", "Asked for pricing last week"), ("Marcus Lee", "Lee & Co. Realty", "Wants a demo on Friday"),
            ("Ananya Gupta", "Bloom D2C", "Interested in SMS add-on")]
    tags = ["Interested", "Call back", "Booked a demo"]
    cards_ = "".join(
        f'<div class="dl-card" style="animation-delay:{-i * 4}s"><span class="dl-card__k">Up next · {i + 1} of 3</span>'
        f'<div class="dl-who"><i>{"".join(w[0] for w in n.split())}</i><span><b>{n}</b><small>{c}</small></span></div>'
        f'<p class="dl-note"><em>Last note</em>{note}</p>'
        f'<div class="dl-bar"><span class="dl-count">Calling in <b>3</b></span><span class="dl-live">● Connected · 00:18</span></div>'
        f'<span class="dl-tag">✓ Tagged: {tags[i]}</span></div>'
        for i, (n, c, note) in enumerate(rows))
    return f'''<div class="v1-vis dl" role="img" aria-label="Animation: a preview dialler shows the next contact and their last note, counts down, connects the call and tags the outcome, then moves to the next contact.">
  <div class="v1-vis__top"><span class="v1-dot"></span><b>Campaign · Q1 follow-ups</b><span class="v1-chip">Preview mode</span></div>
  <div class="dl-stage">{cards_}</div>
  <div class="dl-queue"><span>Queue</span><i></i><i></i><i></i><i></i><i></i><em>42 left today</em></div>
  <span class="v1-soon">Coming soon · concept preview</span>
</div>'''


def vis_callcentre():
    agents = [("Sara", "102", ["Available", "On call", "Wrap-up"]), ("Dev", "103", ["On call", "Wrap-up", "Available"]),
              ("Meera", "105", ["Wrap-up", "Available", "On call"]), ("Arjun", "106", ["On call", "On call", "Available"])]
    cls = {"Available": "ok", "On call": "busy", "Wrap-up": "wrap"}
    rows = "".join(
        f'<div class="cc-row"><i>{n[0]}</i><span><b>{n}</b><small>ext {x}</small></span><span class="cc-pills">' +
        "".join(f'<em class="cc-pill cc-{cls[s]}" style="animation-delay:{j * 3}s">{s}</em>' for j, s in enumerate(sts)) +
        '</span><span class="cc-bar"><i></i></span></div>'
        for n, x, sts in agents)
    return f'''<div class="v1-vis cc" role="img" aria-label="Animation: a live supervisor dashboard shows agents changing between available, on call and wrap-up, a queue counter, and a supervisor whispering to an agent on a call.">
  <div class="v1-vis__top"><span class="v1-dot"></span><b>Live dashboard</b><span class="v1-chip">Support desk</span></div>
  <div class="cc-stats"><span><small>Waiting</small><b class="cc-wait"><em>3</em><em>2</em><em>4</em></b></span><span><small>Longest wait</small><b>0:47</b></span><span><small>Answered today</small><b>128</b></span></div>
  <div class="cc-rows">{rows}</div>
  <div class="cc-whisper"><b>Whisper → Dev</b><span>"Offer the yearly plan, it's 15% off."</span><small>Customer can't hear this</small></div>
  <span class="v1-soon">Coming soon · concept preview</span>
</div>'''


def vis_numbers():
    nums = [("Toll-free", "+1 (888) 555-0142", "US"), ("Local", "+1 (212) 555-0199", "New York"), ("Local", "+91 80 4555 0123", "Bengaluru"), ("Ported", "+1 (415) 555-0188", "Kept your number")]
    flips = "".join(f'<div class="nm-card" style="animation-delay:{-i * 3}s"><span class="nm-k">{k}</span><b>{n}</b><small>{c}</small></div>' for i, (k, n, c) in enumerate(nums))
    return f'''<div class="v1-vis nm" role="img" aria-label="Animation: number cards flip between toll-free, local and ported numbers, and a phone shows an incoming call displaying the company name with a verified badge.">
  <div class="v1-vis__top"><span class="v1-dot"></span><b>Your numbers</b><span class="v1-chip">Caller ID</span></div>
  <div class="nm-split">
    <div class="nm-flip">{flips}</div>
    <div class="nm-phone"><span class="nm-phone__notch"></span><small>Incoming call</small><span class="nm-av">AT</span><b>Acme Traders</b><span class="nm-ver">✓ Verified caller</span><em>+1 (888) 555-0142</em><span class="nm-btns"><i class="no"></i><i class="yes"></i></span></div>
  </div>
  <span class="v1-soon">Coming soon · concept preview</span>
</div>'''


def vis_integrations():
    apps = ["HubSpot", "Salesforce", "Pipedrive", "Zoho CRM", "Zapier", "Gmail", "Balto", "API"]
    chips = "".join(f'<span class="ig-chip" style="--a:{i * 45}deg">{a}</span>' for i, a in enumerate(apps))
    return f'''<div class="v1-vis ig" role="img" aria-label="Animation: NetherTech in the centre with CRM and app names orbiting it, and call events syncing out to them.">
  <div class="ig-orbit">
    <span class="ig-ring"></span><span class="ig-ring ig-ring--2"></span>
    <span class="ig-core"><b>NetherTech</b><small>call events</small></span>
    <div class="ig-spin">{chips}</div>
    <span class="ig-ping ig-ping--1">Call logged → HubSpot</span><span class="ig-ping ig-ping--2">Note synced → Salesforce</span><span class="ig-ping ig-ping--3">Zap triggered → Slack</span>
  </div>
  <span class="v1-soon">Coming soon · concept preview</span>
</div>'''


# ------------------------------------------------------------------------------------------------ page builder
def feature_page(slug, title, desc, crumb, eyebrow, h1, lead, vis, areas, answer_soon, answer_live, steps, today, faqs, more, cta, about, icon):
    st = page_status(areas)
    answer = answer_live if st == "live" else answer_soon
    if st == "live":
        vis = vis.replace('<span class="v1-soon">Coming soon · concept preview</span>', '')
    steps_html = "".join(f'<div class="sv-step reveal" data-delay="{i}"><h3>{esc(a)}</h3><p>{esc(b)}</p></div>' for i, (a, b) in enumerate(steps))
    today_html = "".join(f'<li><a href="{u}">{esc(t)}</a></li>' for t, u in today)
    more_html = "".join(f'<a class="reveal" data-delay="{i}" href="{u}"><span class="k">{esc(k)}</span><h3>{esc(t)}</h3><p>{esc(d)}</p><span class="go">Take a look →</span></a>' for i, (k, t, d, u) in enumerate(more))
    sections = "".join(
        f'<div class="ft-area reveal"><h3 class="ft-area__h">{esc(AREAS[a])}</h3><div class="ft-grid">{cards([a])}</div></div>' for a in areas)
    return meta(title=title, description=desc, path=(f"/{slug}/" if slug == "numbers" else f"/{slug}"), out=(f"{slug}/index.html" if slug == "numbers" else f"{slug}.html"), crumb=crumb, nav="product", about=about, bodyClass="page-industry page-v1") + f'''
<section class="page-hero ind-hero v1-hero">
  <div class="container ind-hero__grid">
    <div>
      <p class="eyebrow reveal"><span class="v1-hero__ic">{svg(icon)}</span>{esc(eyebrow)}</p>
      <h1 class="display reveal">{h1}</h1>
      <p class="lead reveal">{esc(lead)}</p>
      <div class="hero-ctas reveal"><a class="btn btn--solid" href="/features/">See every feature →</a><a class="btn btn--outline" href="/contact">Get early access</a></div>
      {LEGEND}
    </div>
    <div class="reveal" data-delay="1">{vis}</div>
  </div>
</section>

<section class="sv-glance">
  <div class="container"><div class="answer-box reveal"><b>{esc(crumb)} in NetherTech</b><p>{esc(answer)}</p></div></div>
</section>

<section class="section" aria-labelledby="v1-feat">
  <div class="container">
    <div class="sv-section-head reveal"><p class="eyebrow">What's in it</p><h2 class="h2" id="v1-feat">The full <span class="serif">lineup.</span></h2></div>
    {sections}
  </div>
</section>

<section class="section section--alt" aria-labelledby="v1-how">
  <div class="container">
    <div class="sv-section-head center reveal"><p class="eyebrow">How it'll work</p><h2 class="h2" id="v1-how">Three moves. <span class="serif">That's it.</span></h2></div>
    <div class="sv-steps">{steps_html}</div>
  </div>
</section>

<section class="section" aria-labelledby="v1-today">
  <div class="container">
    <div class="v1-today reveal">
      <div><p class="eyebrow">Can't wait?</p><h2 class="h3" id="v1-today">Here's what already works today.</h2><p>These are live on every plan right now.</p></div>
      <ul>{today_html}</ul>
    </div>
  </div>
</section>

<section class="section section--alt" id="faq" aria-labelledby="v1-faq">
  <div class="container">
    <div class="sv-section-head center reveal"><p class="eyebrow">FAQ</p><h2 class="h2" id="v1-faq">Real talk, <span class="serif">real answers.</span></h2></div>
    <div class="faq">
      {faq(faqs)}
    </div>
  </div>
</section>

<section class="section" style="padding-top:80px" aria-labelledby="v1-more">
  <div class="container">
    <div class="sv-section-head reveal"><p class="eyebrow">Keep scrolling</p><h2 class="h2" id="v1-more">More of the <span class="serif">good stuff.</span></h2></div>
    <div class="sv-more">{more_html}</div>
  </div>
</section>

<section class="cta">
  <div class="container">
    <h2 class="reveal">{cta}</h2>
    <div class="hero-ctas"><a class="btn btn--solid" href="/pricing">See pricing →</a><a class="btn btn--outline" href="/contact">Talk to a human</a></div>
  </div>
</section>
'''


EARLY = ("When will these features be available?", "They're part of NetherTech V1 and being built now. Each one is switched on as it's tested, and this page updates the moment it goes live. Want a heads-up? Get in touch and we'll let you know.")

P = [
    dict(slug="outbound-dialler", icon="dial",
         title="Outbound Calling & Preview Dialler | NetherTech",
         desc="NetherTech's outbound toolkit for sales teams: preview dialler, voicemail drop, call dispositions, campaign scheduling, click-to-call and number reputation, alongside browser calling with your business caller ID.",
         crumb="Outbound & preview dialler", eyebrow="Outbound calling",
         h1='Dial smarter, <span class="serif grad-text">not harder.</span>',
         lead="A preview dialler that shows who's next and what they said last time, one-click voicemail drops, and tags on every outcome. Your reps stay in flow; your pipeline stays warm.",
         vis=vis_dialler(), areas=["outbound"],
         answer_soon="NetherTech's outbound toolkit adds a preview dialler, voicemail drop, call tagging and dispositions, campaign scheduling, click-to-call with a Chrome extension, auto answer, number reputation management and automatic replacement of flagged numbers. These are part of V1 and coming soon. Today, reps already call from the browser with your business number as caller ID.",
         answer_live="NetherTech's outbound toolkit includes a preview dialler, voicemail drop, call tagging and dispositions, campaign scheduling, click-to-call with a Chrome extension, auto answer, number reputation management and automatic replacement of flagged numbers.",
         steps=[("Load a list", "Pick the contacts for a campaign and when it runs."), ("Preview, then call", "See the contact and their last note, then the dialler places the call."), ("Tag and go", "Tag the outcome or drop a voicemail, and the next contact lines up.")],
         today=[("Call from the browser with your business caller ID", "/business-phone"), ("Ring new enquiries to a sales group", "/call-flows-ivr"), ("Follow up with approved SMS templates", "/business-sms")],
         faqs=[EARLY, ("Is this a predictive dialler?", "No. The preview dialler lets a rep see each contact before the call. A predictive and progressive dialler, connected to your CRM and Google Sheets, is planned for NetherTech V2 (target June 2027)."),
               ("What's voicemail drop?", "When a call reaches voicemail, the rep clicks once to leave a message they recorded earlier, then moves to the next contact."),
               ("Why does number reputation matter?", "Carriers can label busy outbound numbers as spam, and labelled calls get ignored. Reputation monitoring and flagged-number replacement help keep your calls answered.")],
         more=[("Call centre", "Call centre & supervision", "Skills routing, callback, whisper and barge.", "/call-centre"), ("Integrations", "CRM connections", "HubSpot, Salesforce, Pipedrive and more.", "/integrations")],
         cta='Leads go cold fast. <span class="serif">Your dialler shouldn\'t.</span>',
         about=["Preview dialler", "Outbound calling software", "Voicemail drop", "Click-to-call"]),
    dict(slug="call-centre", icon="headset",
         title="Cloud Call Centre Software: Routing, Supervision & Reports | NetherTech",
         desc="NetherTech for call centres: skills and priority routing, customer callback, VIP and block lists, custom statuses, listen, whisper, barge and take over, a live dashboard and call centre reports, on top of IVR menus and queues.",
         crumb="Call centre & supervision", eyebrow="Call centre",
         h1='Run the floor <span class="serif grad-text">like a main character.</span>',
         lead="Route every caller to the right person, let them skip the hold music with a callback, and coach agents live without the customer hearing a thing. All of it on one dashboard.",
         vis=vis_callcentre(), areas=["callcentre", "supervision"],
         answer_soon="NetherTech's call centre features add skills and priority routing, customer callback, VIP and block lists, Do Not Disturb, custom statuses, dial by name, call screening, call waiting, call duration limits, a contact book with call notes and custom roles. Supervisors get listen, whisper, barge and take over, a live dashboard, workspaces and reports. These are part of V1 and coming soon. IVR menus, queues with position announcements and ring groups work today.",
         answer_live="NetherTech's call centre features include skills and priority routing, customer callback, VIP and block lists, Do Not Disturb, custom statuses, listen, whisper, barge and take over, a live dashboard and call centre reports.",
         steps=[("Route", "Send callers to agents by skill, priority or availability."), ("Supervise", "Watch the live dashboard, listen in and whisper tips."), ("Improve", "Use reports on volume, productivity and outcomes to tune the floor.")],
         today=[("IVR menus and queues with position announcements", "/call-flows-ivr"), ("Ring groups that ring all at once or in turns", "/call-flows-ivr"), ("Call recording with a consent announcement", "/business-phone")],
         faqs=[EARLY, ("What's the difference between whisper and barge?", "Whisper lets a supervisor talk to the agent only; the customer can't hear. Barge brings the supervisor into the call so the customer hears them too. Take over moves the call from the agent to the supervisor."),
               ("How does customer callback work?", "Instead of waiting on hold, the caller chooses a callback. They keep their place in the queue and the next free agent calls them back."),
               ("Can agents in India run a US support line?", "Yes. That works today: give US customers a local US number and your team answers in the browser in India.")],
         more=[("Outbound", "Outbound & preview dialler", "Campaigns, dispositions and voicemail drop.", "/outbound-dialler"), ("For teams", "Customer support & BPO", "How support teams use NetherTech today.", "/for/customer-support")],
         cta='Happy agents, shorter queues. <span class="serif">Main character energy.</span>',
         about=["Call centre software", "Call whisper", "Call barging", "Skills-based routing", "Customer callback"]),
    dict(slug="numbers", icon="hash",
         title="Business Phone Numbers: Toll-Free, Local, Porting & Caller ID | NetherTech",
         desc="Business numbers with NetherTech: US local and Indian numbers today, with toll-free, vanity and international numbers, number porting, company-name caller ID, STIR/SHAKEN, E911 and SIP desk phones coming in V1.",
         crumb="Numbers & caller ID", eyebrow="Numbers & caller ID",
         h1='Numbers that <span class="serif grad-text">get picked up.</span>',
         lead="Local numbers your customers trust, toll-free lines that look big-brand, your old number brought along, and your company name on their screen. No more \"unknown caller\" energy.",
         vis=vis_numbers(), areas=["numbers"],
         answer_soon="NetherTech provides US local numbers and, for India-registered businesses, Indian numbers today. Toll-free, vanity and international numbers, number porting, company-name caller ID (CNAM), STIR/SHAKEN verification, E911 for US and Canada numbers and SIP desk phones are part of V1 and coming soon.",
         answer_live="NetherTech provides US local, Indian, toll-free, vanity and international numbers, number porting, company-name caller ID, STIR/SHAKEN verification, E911 and SIP desk phones.",
         steps=[("Pick or port", "Choose a new number or bring the one you have."), ("Brand it", "Show your company name and verified caller ID."), ("Route it", "Give each number its own call flow.")],
         today=[("US local numbers, answered from India", "/us-number-for-indian-business"), ("Indian numbers for India-registered businesses", "/help/indian-numbers"), ("1, 2 or 5 numbers included per 3-user pack", "/help/included-numbers")],
         faqs=[EARLY, ("Can I keep my current number?", "Number porting is coming in V1. Until then, you can start with a new NetherTech number and forward your old one to it with your current provider."),
               ("Can I call emergency services?", "Not today. E911 for US and Canada numbers is coming in V1 and needs your company's physical address registered first. Until it's live, keep another way to reach emergency services."),
               ("What is STIR/SHAKEN?", "It's the US system that verifies a call really comes from the number shown, which helps stop your calls being marked as spam.")],
         more=[("Landing", "US number for Indian businesses", "Local US number, answered from India, billed in ₹.", "/us-number-for-indian-business"), ("Pricing", "Plans & numbers", "Numbers included with every 3-user pack.", "/pricing")],
         cta='Your number, your name, <span class="serif">their screen.</span>',
         about=["Toll-free numbers", "Business phone numbers", "Number porting", "Caller ID name", "STIR/SHAKEN"]),
    dict(slug="integrations", icon="plug",
         title="Integrations: HubSpot, Salesforce, Pipedrive, Zoho, Zapier & API | NetherTech",
         desc="NetherTech integrations coming in V1: HubSpot, Salesforce, Pipedrive, Zoho CRM, Zapier, Gmail, Balto and a public API, so calls and outcomes land where your team already works.",
         crumb="Integrations", eyebrow="Integrations",
         h1='Plays nice with <span class="serif grad-text">your whole stack.</span>',
         lead="Calls, notes and outcomes flowing into the CRM your team already lives in. No copy-paste, no \"I'll update it later\" (we both know you won't).",
         vis=vis_integrations(), areas=["integrations"],
         answer_soon="NetherTech integrations with HubSpot, Salesforce, Pipedrive, Zoho CRM, Zapier, Gmail and Balto, plus a public API, are part of V1 and coming soon. In V2, the predictive and progressive dialler and the AI lead agent will use these same connections and Google Sheets.",
         answer_live="NetherTech connects with HubSpot, Salesforce, Pipedrive, Zoho CRM, Zapier, Gmail and Balto, and offers a public API.",
         steps=[("Connect", "Sign in to your CRM or app from NetherTech settings."), ("Map", "Choose which call details and outcomes sync."), ("Forget about it", "Calls and notes land in the right record automatically.")],
         today=[("Call and message history in the dashboard", "/business-phone"), ("Voicemail to email", "/help/voicemail"), ("Audit log of logins and changes", "/help/audit-log")],
         faqs=[EARLY, ("Which CRMs are supported?", "HubSpot, Salesforce, Pipedrive and Zoho CRM are planned for V1, plus Zapier for thousands of other apps and a public API for anything custom."),
               ("Will the dialler use my CRM?", "Yes. In V2, the predictive and progressive dialler and the AI lead agent will work from your CRM and Google Sheets through these connections."),
               ("Is NetherTech connected to my CRM today?", "Not yet. Calls and messages are listed in the NetherTech dashboard until the integrations go live.")],
         more=[("Outbound", "Outbound & preview dialler", "Dispositions that sync to your CRM.", "/outbound-dialler"), ("All features", "Everything NetherTech does", "Live, coming soon and V2, in one list.", "/features/")],
         cta='Your CRM called. <span class="serif">It wants the call logs.</span>',
         about=["HubSpot phone integration", "Salesforce calling", "Pipedrive calling", "Zapier", "Telephony API"]),
]


def features_page():
    counts = {k: sum(1 for f in FEATURES if f[4] == k) for k in STATUS}
    tabs = f'<button type="button" class="ft-tab on" data-ft="all">All <em>{len(FEATURES)}</em></button>' + "".join(
        f'<button type="button" class="ft-tab" data-ft="{k}">{STATUS[k][0]} <em>{counts[k]}</em></button>' for k in STATUS)
    groups = ""
    for a, label in AREAS.items():
        items = [f for f in FEATURES if f[3] == a]
        rows = "".join(f'<li data-st="{st}"><span><b>{esc(n)}</b><small>{esc(d)}</small></span>{badge(st)}</li>' for _, n, d, _, st in items)
        groups += f'<section class="ftl-group reveal" data-group><header><h2>{esc(label)}</h2><a href="{AREA_LINK[a]}">Learn more →</a></header><ul>{rows}</ul></section>'
    return meta(title="All NetherTech Features: Live, Coming Soon and V2 | NetherTech",
                description=f"Every NetherTech feature in one list: {counts['live']} live today, {counts['soon']} coming soon in V1 and {counts['v2']} planned for V2, from browser calling and IVR to dialling, supervision, numbers and integrations.",
                path="/features/", out="features/index.html", crumb="All features", nav="product",
                about=["Cloud phone system features", "Business phone features", "Call centre features"], bodyClass="page-industry page-v1") + f'''
<section class="page-hero v1-fhero">
  <div class="container">
    <p class="eyebrow reveal">All features</p>
    <h1 class="display reveal">Everything we do. <span class="serif grad-text">No cap.</span></h1>
    <p class="lead reveal">What's live today, what's landing next and what's on the V2 roadmap. Honest labels, every single one.</p>
    <div class="ft-counts reveal"><span><b data-count="{counts['live']}">{counts['live']}</b>live today</span><span><b data-count="{counts['soon']}">{counts['soon']}</b>coming soon</span><span><b data-count="{counts['v2']}">{counts['v2']}</b>planned for V2</span></div>
  </div>
</section>
<section class="section" style="padding-top:20px">
  <div class="container" data-ftl>
    <div class="ft-tabs" role="group" aria-label="Filter features">{tabs}</div>
    <div class="ftl">{groups}</div>
  </div>
</section>
<section class="cta">
  <div class="container">
    <h2 class="reveal">Like what's live? <span class="serif">Start today.</span></h2>
    <div class="hero-ctas"><a class="btn btn--solid" href="/pricing">See pricing →</a><a class="btn btn--outline" href="/contact">Ask about what's next</a></div>
  </div>
</section>
'''


if __name__ == "__main__":
    for p in P:
        slug = p["slug"]
        out = PAGES / (f"{slug}/index.html" if slug == "numbers" else f"{slug}.html"); out.parent.mkdir(exist_ok=True); out.write_text(feature_page(**p))
    (PAGES / "features").mkdir(exist_ok=True); (PAGES / "features/index.html").write_text(features_page())
    print("wrote", len(P), "feature pages + /features;", {k: sum(1 for f in FEATURES if f[4] == k) for k in STATUS})
