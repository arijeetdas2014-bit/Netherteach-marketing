"""Search titles (≤60 characters) and descriptions (120–160) for hand-written pages (25 Dec 2026).

Run after the generators: python3 tools/seo_meta.py. It rewrites only "title", "description" and
"ogTitle" in each page's meta header.
"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "src/pages"
M = {
 "index": ("Business Telephony & Cloud Contact Centre | NetherTech", "NetherTech is a business telephony and cloud contact centre platform for BPOs and teams in India and the US: numbers, IVR and queues in the browser, from $25.", "Business telephony and cloud contact centre in your browser"),
 "about": ("About NetherTech: Cloud Telephony Built in India", "NetherTech is a cloud telephony and contact centre platform by BeeQ Media Labs (OPC) Pvt Ltd, India: browser calling, business SMS and a public roadmap.", None),
 "acceptable-use": ("Acceptable Use Policy | NetherTech", "What you can't use NetherTech for: spam, robocalls, caller ID spoofing, harassment, fraud and breaking telemarketing, DND or SMS consent rules.", None),
 "business-phone": ("Business Phone System in Your Browser | NetherTech", "A business phone system in Chrome or Edge: US and Indian numbers, extensions, ring groups, transfers, voicemail to email and recording. From $25/user.", None),
 "business-sms": ("Business SMS and MMS from Your Number | NetherTech", "Send texts and picture messages from your business number with approved templates, a safety check on every message and shared credits. From ₹999/month.", None),
 "call-centre": ("Call Center Software: Routing & Supervision | NetherTech", "Cloud call center software with IVR, queues and recording today; skills routing, callback, listen, whisper, barge and reports coming soon in V1.", None),
 "call-flows-ivr": ("Call Flow and IVR Builder, Drag and Drop | NetherTech", "Build call flows by dragging boxes: business hours, IVR menus, ring groups, queues, voicemail and forwarding. Test with a pretend call, then publish.", None),
 "cookie-policy": ("Cookie Policy | NetherTech", "What nethertech.io stores in your browser: theme and currency choices, your tracking choice and, if you accept, a random visit ID. No ad cookies.", None),
 "delivery-policy": ("Service Delivery Policy | NetherTech", "NetherTech is an online service with nothing shipped: your account opens at once, calling starts after business verification, numbers after approval.", None),
 "integrations": ("CRM Integrations and API (Coming Soon) | NetherTech", "Coming in V1: HubSpot, Salesforce, Pipedrive, Zoho CRM, Zapier, Gmail, Balto and a public API, so calls and outcomes land where your team works.", None),
 "outbound-dialler": ("Outbound Calling Software & Dialler | NetherTech", "Outbound calling from the browser with your business caller ID today; preview dialler, voicemail drop, dispositions and campaigns coming soon in V1.", None),
 "pricing": ("Pricing: Business Calling Plans from $25 | NetherTech", "NetherTech pricing: Starter $25, Business $49 and Enterprise $99 per user per month with minutes and free numbers. 10% off yearly. SMS add-on extra.", "NetherTech pricing: plans from $25 per user per month"),
 "refund-policy": ("Cancellation and Refund Policy | NetherTech", "Full refund if business verification is rejected or not done in 30 days; no refund for a month or year already started; SMS credits and 10DLC fees are final.", None),
 "us-number-for-indian-business": ("US Business Number for Indian Companies | NetherTech", "Get a US local business number, answer it in the browser from India, sign up with Indian business documents and pay in rupees with GST via Razorpay.", None),
 "for/clinics": ("Phone System for Clinics and Healthcare | NetherTech", "Appointment and report calls sorted by IVR, business hours, queues and voicemail, with recording off by default and data stored in India. From $25/user.", None),
 "for/customer-support": ("Customer Support Call Center Software | NetherTech", "Browser call center software for support desks and BPOs: IVR menus, queues with position announcements, ring groups, recording and US or Indian numbers.", None),
 "for/ecommerce": ("Business Phone and SMS for E-commerce Brands | NetherTech", "Customer calls and texts for online stores and D2C brands: one business number, order and returns menus, queues and approved SMS templates.", None),
 "for/education": ("Phone System for Schools and Colleges | NetherTech", "Handle admission-season calls with an IVR menu, queues and Hindi or English greetings, routed to admissions, fees and transport desks in the browser.", None),
 "for/index": ("Cloud Phone System by Team | NetherTech", "How sales, support and BPO, e-commerce, real estate, education and clinic teams set up NetherTech's browser phone system: flows, queues and numbers.", None),
 "for/real-estate": ("Phone System for Real Estate Agents | NetherTech", "One business number for every listing and ad: ring agents in turns, catch after-hours enquiries in voicemail and follow up by text. From $25 per user.", None),
 "for/sales-teams": ("Phone System for Sales Teams | NetherTech", "Call leads from Chrome with your business caller ID, route enquiries to the first free rep and hand hot leads to a closer. US and Indian numbers.", None),
 "vs/aircall": ("NetherTech vs Aircall: Pricing Compared", "NetherTech vs Aircall side by side: starting prices, minimum team size, numbers, calling, SMS and rupee billing, from both companies' public pages.", None),
 "vs/dialpad": ("NetherTech vs Dialpad: Pricing Compared", "NetherTech vs Dialpad side by side: starting prices, minimum users, numbers, calling, SMS and rupee billing, from both companies' public pages.", None),
 "features/index": ("All NetherTech Features and Their Status", "Every NetherTech feature in one list, each labelled Live, Coming soon (V1) or Planned (V2): calling, call flows, SMS, call centre, numbers and more.", None),
 "numbers/index": ("Business Phone Numbers: Local & Toll-Free | NetherTech", "US local and Indian business numbers today, with toll-free, vanity, international numbers, porting, caller ID name and E911 coming soon in V1.", None),
 "help/index": ("Help Centre: Setup, Calls, Numbers, Billing | NetherTech", "Answers on setting up and running NetherTech: sign-up, verification, numbers, calls, call flows, team, recordings, SMS, billing and security.", "NetherTech help centre"),
 "blog/index": ("Blog: Cloud PBX, IVR and Calling Guides | NetherTech", "Plain-English guides to cloud phone systems, IVR menus, business numbers, SMS rules and running business calls from India and the US.", None),
 "blog/cloud-pbx-vs-epabx": ("Cloud PBX vs EPABX for Small Business | NetherTech", "An honest comparison of a cloud PBX and an on-premise EPABX with desk phones: setup, cost, remote work, maintenance and when each one makes sense.", None),
 "blog/dlt-and-10dlc-explained": ("DLT vs A2P 10DLC: Business SMS Rules | NetherTech", "A plain-English guide to India's TRAI DLT registration (entity, header, template) and US A2P 10DLC for business texting, and how they differ.", None),
 "blog/how-to-set-up-an-ivr-menu": ("How to Set Up an IVR Phone Menu | NetherTech", "A step-by-step guide to an IVR phone menu callers don't hate: keep it to four options, put the most common first, always offer a way to a person.", None),
 "blog/ivr-scripts-by-industry": ("IVR Script Examples by Industry | NetherTech", "Copy-ready IVR scripts for sales teams, support desks, online stores, real estate, schools and clinics, with after-hours and holiday versions.", None),
 "blog/us-business-number-for-teams-in-india": ("Answer a US Business Number from India | NetherTech", "Give US customers a local US number while your team works from India: what you need, how calls reach the browser, costs and verification steps.", None),
 "blog/what-is-a-cloud-pbx": ("What Is a Cloud PBX? A Plain-English Guide | NetherTech", "A cloud PBX gives your business numbers, extensions and call routing over the internet, with no hardware in the office. How it works and what it costs.", None),
 "sitemap": ("Sitemap | NetherTech", "Every page on nethertech.io in one list: solutions, industries, countries, features, numbers, teams, comparisons, help centre, blog and policies.", None),
}

def main():
    bad = 0
    for slug, (t, d, og) in M.items():
        f = ROOT / f"{slug}.html"
        raw = f.read_text()
        m = re.match(r"<!--meta\s*([\s\S]*?)-->", raw)
        meta = json.loads(m.group(1))
        meta["title"], meta["description"] = t, d
        if og:
            meta["ogTitle"] = og
        if len(t) > 60 or not (120 <= len(d) <= 160):
            print("LENGTH", slug, len(t), len(d)); bad += 1
        f.write_text("<!--meta " + json.dumps(meta, ensure_ascii=False, indent=2) + " -->" + raw[m.end():])
    print("updated", len(M), "pages;", bad, "length problems")

if __name__ == "__main__":
    main()
