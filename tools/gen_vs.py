"""Generates the comparison pages src/pages/vs/{aircall,dialpad}.html.

Every competitor fact comes from the competitor's own public page, checked 7 Dec 2026 (sources listed on
each page). NetherTech facts come from the site's own pages. Re-run after editing: python3 tools/gen_vs.py
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CHECKED = "7 December 2026"

US = {
    "rupee": '<span class="cx-yes">✓</span> Sign up with your <b>Indian business identity</b><br><span class="cx-yes">✓</span> Pay in <b>₹ with Indian cards</b> through Razorpay<small>even for US numbers, billed by Beeq Media Labs (OPC) Pvt Ltd, an Indian company</small>',
    "price": '<b data-plan-usd="25">$25</b> per user / month<small data-bill-y="Starter, billed yearly ($25 monthly)" data-bill-m="Starter, billed monthly (15% off yearly)">Starter, billed yearly ($25 monthly)</small>',
    "team": "3 users<small>sold in packs of 3</small>",
    "numbers": "1–5 numbers per pack included<small>US local and Indian numbers; Indian numbers need an Indian registered business</small>",
    "calling": "<b>2,000 min</b> per user / month included<small>Starter; 5,000 on Business, 10,000 on Enterprise</small>",
    "sms": 'Add-on from <b data-inr="999">₹999</b> per company / month<small>approved templates and a safety check on every message</small>',
    "routing": '<span class="cx-yes">✓</span> Drag-and-drop call flows<small>business hours, IVR, ring groups, queues and voicemail on every plan; test call before you publish</small>',
    "recording": '<span class="cx-yes">✓</span> Optional, off by default<small>consent announcement; stored in India, kept 30 days by default</small>',
    "apps": "Browser (Chrome, Edge)<small>desktop and mobile apps planned for V2</small>",
    "integrations": '<span class="cx-na">Planned</span><small>HubSpot, Pipedrive and Salesforce in V2</small>',
    "ai": '<span class="cx-na">Planned</span><small>AI lead agent in V2, target June 2027</small>',
    "data": "India (Mumbai)",
}

HOT = ' class="cx-hot"'

ROWS = [
    ("rupee", '<span class="cx-flag">🇮🇳 Only us</span>Indian business, Indian card, rupees', True),
    ("price", "Starting price", False),
    ("team", "Smallest team", False),
    ("numbers", "Business numbers", False),
    ("calling", "Calling", False),
    ("sms", "SMS &amp; MMS", False),
    ("routing", "Call routing &amp; IVR", False),
    ("recording", "Call recording", False),
    ("apps", "Apps", False),
    ("integrations", "CRM integrations", False),
    ("ai", "AI today", False),
    ("data", "Where your data is stored", False),
]

COMPETITORS = {
    "aircall": {
        "name": "Aircall",
        "title": "NetherTech vs Aircall: Pricing, Features and Rupee Billing Compared",
        "description": "NetherTech vs Aircall, side by side: starting prices, minimum team size, numbers, calling, SMS, IVR, AI and whether you can pay in rupees with an Indian business. Facts from each company's pricing page, checked December 2026.",
        "h1": 'NetherTech vs Aircall. <span class="serif grad-text">The honest breakdown.</span>',
        "lead": "Aircall is a big, polished cloud phone system with a huge app marketplace and AI built in. NetherTech is the newer kid built for small teams, with one thing Aircall can't do for Indian businesses: sign you up with your Indian business identity and bill you in rupees.",
        "answer": "NetherTech and Aircall are both cloud phone systems that need at least 3 users. NetherTech starts at $25 per user per month ($21.25 billed yearly) with calling minutes and numbers included, lets Indian businesses sign up with Indian business documents and pay in rupees through Razorpay, and stores data in India. Aircall starts at $30 per license per month billed annually, bills only in US dollars (Indian billing addresses contract with Aircall SAS), and offers more integrations, native apps and AI features today.",
        "them": {
            "rupee": '<span class="cx-no">✕</span> No rupee billing<small>all payments must be in USD; Indian billing addresses contract with Aircall SAS</small>',
            "price": "<b>$30</b> per license / month<small>Essentials, billed annually</small>",
            "team": "3 licenses<small>25 on Enterprise</small>",
            "numbers": "1 local or toll-free number included<small>extra numbers $6 / month each</small>",
            "calling": "Unlimited domestic calls in US &amp; Canada<small>inbound and internal unlimited; international by quote on Essentials and Professional</small>",
            "sms": "Listed on Essentials &amp; Professional<small>rates on request; MMS for US and Canadian numbers</small>",
            "routing": '<span class="cx-yes">✓</span> IVR on every plan<small>basic call flows on Essentials; smart routing and queue callback from Professional</small>',
            "recording": '<span class="cx-yes">✓</span> Included<small>up to 1 year of access on Essentials; unlimited on Professional and Enterprise</small>',
            "apps": "Desktop and mobile apps",
            "integrations": '<span class="cx-yes">✓</span> 250+ integrations<small>Salesforce integrations from Professional</small>',
            "ai": '<span class="cx-yes">✓</span> 50 AI Voice Agent min / month<small>on every plan; AI call summaries on Professional or with the AI Assist add-on</small>',
            "data": '<span class="cx-na">Not compared</span><small>not listed on the pricing page</small>',
        },
        "them_wins": [
            ("A giant app marketplace", "250+ integrations on every plan, with Salesforce integrations from Professional. If your team lives inside a CRM today, that matters."),
            ("AI that ships today", "Every Aircall plan includes 50 AI Voice Agent minutes a month and call transcription, with summaries and scoring on Professional. Ours is planned for V2."),
            ("Native apps", "Aircall has desktop and mobile apps. NetherTech runs in Chrome or Edge today, with desktop, iOS and Android apps planned for V2."),
        ],
        "us_wins": [
            ("Your Indian business, your rupees", "Sign up with your Indian business identity and pay in ₹ with an Indian card through Razorpay, with GST on the invoice. Aircall says all payments must be in USD and Indian billing addresses contract with Aircall SAS."),
            ("A lower starting price", "Starter is $25 per user per month, or $21.25 billed yearly, versus Aircall Essentials at $30 per license billed annually. Calling minutes and 1 number per pack are included."),
            ("Indian and US numbers", "Pick US local numbers or Indian numbers (Indian numbers for India-registered businesses, after verification), and run both from the same browser tab."),
            ("Call flows you can test", "Business hours, IVR menus, ring groups, queues and voicemail on every plan, with a test call through the simulator before anything goes live."),
            ("Data stays in India", "Your company's data is stored in Mumbai, and call recording is off until your admin turns it on."),
        ],
        "pick_us": "you're an Indian business that wants to sign up with your own business documents and pay in rupees, you want US and Indian numbers in one place, or you're a small team that wants minutes and numbers included without a big bill.",
        "pick_them": "you need native mobile apps, 250+ integrations or built-in AI today, and paying in US dollars works for you.",
        "faq": [
            ("Is NetherTech cheaper than Aircall?", "On the entry plans, yes: NetherTech Starter is $25 per user per month ($21.25 billed yearly) and Aircall Essentials is $30 per license per month billed annually, according to Aircall's pricing page in December 2026. Both need at least 3 users. Compare what's included for your own team before deciding."),
            ("Can I pay Aircall in rupees?", "Aircall's help centre says all payments must be made in USD and that a billing address in India contracts with Aircall SAS. NetherTech bills Indian customers in rupees through Razorpay, with GST added at checkout."),
            ("Does NetherTech have AI like Aircall?", "Not yet. NetherTech's AI lead agent is planned for V2, with a target of June 2027, and isn't part of today's plans. Aircall includes AI Voice Agent minutes on every plan."),
            ("Can I move from Aircall to NetherTech?", "Yes, you can sign up and set up NetherTech alongside your current system, build and test your call flows, then switch when you're ready. Talk to us about keeping your existing numbers before you cancel anything."),
        ],
        "sources": [
            ("aircall.io/pricing", "https://aircall.io/pricing/"),
            ("Aircall help: billing currency and entity", "https://support.aircall.io/en-gb/articles/26108944695965"),
        ],
    },
    "dialpad": {
        "name": "Dialpad",
        "title": "NetherTech vs Dialpad: Pricing, Features and Rupee Billing Compared",
        "description": "NetherTech vs Dialpad, side by side: starting prices, minimum users, numbers, calling, SMS, IVR, AI and rupee billing for Indian businesses. Facts from each company's pricing pages, checked December 2026.",
        "h1": 'NetherTech vs Dialpad. <span class="serif grad-text">No cap, just facts.</span>',
        "lead": "Dialpad is an AI-heavy business communications platform with a low single-user price. NetherTech is built for small teams that want call flows they can test, numbers and minutes in the plan, and, for Indian businesses, sign-up and billing in rupees.",
        "answer": "Dialpad lists its Standard plan at $15 per user per month with a 1-user minimum, and Pro at $25 with a 3-user minimum, priced in USD, CAD, EUR, GBP, NZD and AUD. NetherTech starts at $25 per user per month ($21.25 billed yearly) in packs of 3 users with calling minutes and 1 to 5 numbers per pack included, lets Indian businesses sign up with Indian business documents and pay in rupees through Razorpay, and stores data in India. Dialpad includes AI transcripts and call summaries today; NetherTech's AI is planned for V2.",
        "them": {
            "rupee": '<span class="cx-no">✕</span> No rupee pricing listed<small>USD, CAD, EUR, GBP, NZD and AUD listed</small>',
            "price": "<b>$15</b> per user / month<small>Standard, as listed on Dialpad's pricing page; Pro $25</small>",
            "team": "1 user on Standard<small>3 on Pro</small>",
            "numbers": "1 local number per user<small>more local or international numbers on Pro</small>",
            "calling": "Unlimited calling<small>within your country, the US and Canada; other countries at international rates</small>",
            "sms": "Included<small>SMS, MMS and group messaging on Standard and Pro</small>",
            "routing": '<span class="cx-yes">✓</span> Multi-level auto attendant<small>3 departments on Standard (25 on Pro); hold queues from Pro</small>',
            "recording": '<span class="cx-yes">✓</span> Included<small>on Standard and Pro</small>',
            "apps": "Desktop and mobile apps",
            "integrations": '<span class="cx-yes">✓</span> CRM integrations<small>key CRM integrations from Pro</small>',
            "ai": '<span class="cx-yes">✓</span> AI transcripts &amp; call summaries<small>on Standard</small>',
            "data": '<span class="cx-na">Not compared</span><small>not listed on the pricing page</small>',
        },
        "them_wins": [
            ("Solo-friendly pricing", "Dialpad Standard is listed at $15 per user per month with a 1-user minimum. If you're a team of one, that's hard to beat."),
            ("SMS in the base plan", "SMS, MMS and group messaging are included on Standard and Pro. With NetherTech, texting is a separate add-on from ₹999 per company per month."),
            ("AI out of the box", "Real-time transcripts and instant call summaries are on Standard. NetherTech's AI lead agent is planned for V2."),
        ],
        "us_wins": [
            ("Your Indian business, your rupees", "Sign up with your Indian business identity and pay in ₹ with an Indian card through Razorpay, with GST added. Dialpad's pricing page lists USD, CAD, EUR, GBP, NZD and AUD, with no rupee pricing."),
            ("Queues and ring groups on every plan", "Queues with hold music and position announcements, ring groups and IVR menus are in every NetherTech plan. Dialpad lists hold queues from Pro and 3 departments on Standard."),
            ("Indian and US numbers", "Pick US local numbers or Indian numbers (for India-registered businesses, after verification), with 1 to 5 numbers per 3-user pack included."),
            ("Call flows you can test", "Drag together business hours, menus, queues and voicemail, run a test call through the simulator, then publish. NetherTech blocks publishing if a step is missing settings."),
            ("Texting with guardrails", "Every business text comes from an approved template and gets a safety check before it's sent, which protects your number with carriers."),
        ],
        "pick_us": "you're an Indian business that wants to pay in rupees with your own business identity, you're a team of 3 or more that needs queues and call flows on the entry plan, or you want US and Indian numbers included.",
        "pick_them": "you're a single user, you want SMS bundled into the base plan, or you need built-in AI transcripts and mobile apps today.",
        "faq": [
            ("Is Dialpad cheaper than NetherTech?", "For one person, Dialpad Standard's listed $15 per user per month is lower, and it has a 1-user minimum. For a team of 3 or more that needs queues and more than 3 ring groups, compare Dialpad Pro (listed at $25 per user per month) with NetherTech Starter at $25, or $21.25 billed yearly."),
            ("Can I pay Dialpad in rupees?", "Dialpad's pricing page offers USD, CAD, EUR, GBP, NZD and AUD, and doesn't list rupee pricing. NetherTech bills Indian customers in rupees through Razorpay, with GST added at checkout."),
            ("Does NetherTech include SMS like Dialpad?", "Not in the voice plans. Business SMS & MMS is a separate add-on from ₹999 per company per month, with credits shared by the whole company and a safety check on every message."),
            ("Does NetherTech have AI call summaries?", "Not yet. NetherTech's AI features are planned for V2, with a target of June 2027, and aren't part of today's plans."),
        ],
        "sources": [
            ("dialpad.com/pricing", "https://www.dialpad.com/pricing/"),
            ("Dialpad plan features", "https://www.dialpad.com/pricing-ucaas-features"),
        ],
    },
}


def page(slug: str, c: dict) -> str:
    rows = "".join(
        f'<tr{HOT if hot else ""}><th scope="row">{label}</th><td class="cx-us">{US[key]}</td><td>{c["them"][key]}</td></tr>'
        for key, label, hot in ROWS
    )
    them_wins = "".join(f'<div class="vs-point reveal"><h3>{t}</h3><p>{p}</p></div>' for t, p in c["them_wins"])
    us_wins = "".join(f'<div class="vs-point vs-point--us reveal"><h3>{t}</h3><p>{p}</p></div>' for t, p in c["us_wins"])
    faq = "\n      ".join(f'<details class="faq-item"><summary>{q}</summary><div class="faq-a"><p>{a}</p></div></details>' for q, a in c["faq"])
    src = " · ".join(f'<a href="{u}" target="_blank" rel="noopener nofollow">{t}</a>' for t, u in c["sources"])
    other = "dialpad" if slug == "aircall" else "aircall"
    other_name = COMPETITORS[other]["name"]
    return f'''<!--meta {{
  "title": "{c["title"]} | NetherTech",
  "description": "{c["description"]}",
  "path": "/vs/{slug}",
  "out": "vs/{slug}.html",
  "crumb": "NetherTech vs {c["name"]}",
  "nav": "product",
  "about": ["NetherTech vs {c["name"]}", "{c["name"]} alternative", "Cloud phone system comparison", "Business phone system India"],
  "bodyClass": "page-vs"
}} -->

<section class="page-hero vs-hero">
  <div class="container">
    <p class="eyebrow reveal">Compare · checked {CHECKED}</p>
    <h1 class="display reveal">{c["h1"]}</h1>
    <p class="lead reveal">{c["lead"]}</p>
    <div class="hero-ctas reveal"><a class="btn btn--solid" href="/pricing">See NetherTech plans →</a><a class="btn btn--outline" href="#table">Jump to the table</a></div>
  </div>
</section>

<section class="sv-glance" aria-label="NetherTech vs {c["name"]} in short">
  <div class="container">
    <div class="answer-box reveal"><b>NetherTech vs {c["name"]} in one paragraph</b><p>{c["answer"]}</p></div>
  </div>
</section>

<section class="section cx" id="table" aria-labelledby="vs-table">
  <div class="container">
    <div class="cx-head reveal">
      <p class="eyebrow">The receipts</p>
      <h2 class="h2" id="vs-table">Side by side. <span class="serif">Line by line.</span></h2>
      <p class="lead">From each company's public pricing pages, checked {CHECKED}. Prices and plans change, so double-check before you buy.</p>
    </div>
    <span class="cx-swipe" aria-hidden="true">Swipe to compare →</span>
    <div class="cx-wrap reveal" role="region" aria-label="Comparison table: NetherTech and {c["name"]}" tabindex="0">
      <table class="cx-table cx-table--two">
        <thead><tr><th scope="col"><span class="sr-only">Feature</span></th><th scope="col" class="cx-us"><span class="cx-badge">You are here</span>NetherTech</th><th scope="col">{c["name"]}</th></tr></thead>
        <tbody>{rows}</tbody>
      </table>
    </div>
    <p class="cx-src">Sources: {src} · NetherTech: <a href="/pricing">pricing</a>, <a href="/security">security</a>.</p>
  </div>
</section>

<section class="section section--alt" aria-labelledby="vs-wins">
  <div class="container">
    <div class="sv-section-head reveal">
      <p class="eyebrow">Real talk</p>
      <h2 class="h2" id="vs-wins">Where each one <span class="serif">actually wins.</span></h2>
    </div>
    <div class="vs-cols">
      <div><h3 class="vs-cols__h">Where NetherTech wins</h3>{us_wins}</div>
      <div><h3 class="vs-cols__h">Where {c["name"]} wins</h3>{them_wins}</div>
    </div>
    <div class="cx-verdict reveal">
      <div><b>Pick NetherTech if…</b><p>{c["pick_us"]}</p></div>
      <div><b>Pick {c["name"]} if…</b><p>{c["pick_them"]}</p></div>
    </div>
  </div>
</section>

<section class="section" id="faq" aria-labelledby="vs-faq">
  <div class="container">
    <div class="sv-section-head center reveal">
      <p class="eyebrow">FAQ</p>
      <h2 class="h2" id="vs-faq">The questions <span class="serif">people actually ask.</span></h2>
    </div>
    <div class="faq">
      {faq}
    </div>
  </div>
</section>

<section class="section section--alt" style="padding-top:80px" aria-labelledby="vs-more">
  <div class="container">
    <div class="sv-section-head reveal"><p class="eyebrow">Keep comparing</p><h2 class="h2" id="vs-more">More <span class="serif">receipts.</span></h2></div>
    <div class="sv-more">
      <a class="reveal" href="/vs/{other}"><span class="k">Compare</span><h3>NetherTech vs {other_name}</h3><p>Prices, minimum team size, calling, SMS, IVR and rupee billing, side by side.</p><span class="go">See the comparison →</span></a>
      <a class="reveal" data-delay="1" href="/us-number-for-indian-business"><span class="k">For Indian businesses</span><h3>US numbers, rupee billing.</h3><p>Sign up with your Indian business, pay in ₹ and give US customers a local number to call.</p><span class="go">See how it works →</span></a>
    </div>
  </div>
</section>

<section class="cta">
  <div class="container">
    <h2 class="reveal">Seen the receipts? <span class="serif">Try the real thing.</span></h2>
    <div class="hero-ctas"><a class="btn btn--solid" href="/pricing">See pricing →</a><a class="btn btn--outline" href="/contact">Talk to sales</a></div>
  </div>
</section>
'''


if __name__ == "__main__":
    (ROOT / "src/pages/vs").mkdir(parents=True, exist_ok=True)
    for slug, c in COMPETITORS.items():
        (ROOT / f"src/pages/vs/{slug}.html").write_text(page(slug, c))
        print("wrote", slug)
