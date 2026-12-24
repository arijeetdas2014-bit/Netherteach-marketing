"""Feature detail pages (/features/<slug>), number pages (/numbers/<slug>) and company pages.

Statuses come from tools/gen_v1.py FEATURES, so a feature flipped to "live" there changes these pages too.
Re-run: python3 tools/gen_more.py
"""
import html
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from gen_v1 import FEATURES, STATUS, badge  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
PAGES = ROOT / "src/pages"
ST = {f[0]: f[4] for f in FEATURES}
from seo_extra import X as EXTRA, AVAIL  # noqa: E402

ICONS = {
    "web": '<rect x="3" y="4" width="18" height="13" rx="2"/><path d="M8 21h8M12 17v4"/>',
    "route": '<circle cx="6" cy="6" r="2.5"/><circle cx="18" cy="6" r="2.5"/><circle cx="12" cy="19" r="2.5"/><path d="M6 8.5v2a3 3 0 0 0 3 3h6a3 3 0 0 0 3-3v-2M12 13.5v3"/>',
    "queue": '<path d="M4 6h16M4 12h10M4 18h6"/><circle cx="18" cy="17" r="3"/>',
    "ivr": '<rect x="5" y="2" width="14" height="20" rx="2"/><path d="M9 7h.01M12 7h.01M15 7h.01M9 11h.01M12 11h.01M15 11h.01M9 15h.01M12 15h.01M15 15h.01"/>',
    "rec": '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="3.5"/>',
    "eye": '<path d="M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
    "transfer": '<path d="M17 3l4 4-4 4"/><path d="M21 7H9"/><path d="M7 21l-4-4 4-4"/><path d="M3 17h12"/>',
    "forward": '<path d="M15 5l6 6-6 6"/><path d="M21 11H9a6 6 0 0 0-6 6v2"/>',
    "ext": '<circle cx="9" cy="8" r="3.2"/><path d="M3 20c0-3.3 2.7-6 6-6s6 2.7 6 6"/><path d="M17 8h4M19 6v4"/>',
    "moon": '<path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/>',
    "wait": '<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3"/><path d="M15 2h6v6M15 9l6-6"/>',
    "id": '<rect x="3" y="5" width="18" height="14" rx="2"/><circle cx="9" cy="11" r="2.5"/><path d="M14 10h4M14 14h4M5.5 16c.6-1.5 2-2.5 3.5-2.5s2.9 1 3.5 2.5"/>',
    "log": '<path d="M8 6h13M8 12h13M8 18h13M3 6h.01M3 12h.01M3 18h.01"/>',
    "text": '<path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/><path d="M8 9h8M8 13h5"/>',
    "bolt": '<path d="M13 2L4 14h7l-1 8 9-12h-7z"/>',
    "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    "hash": '<path d="M5 9h14M5 15h14M10 4L8 20M16 4l-2 16"/>',
    "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.5 3.8 5.5 3.8 9s-1.3 6.5-3.8 9c-2.5-2.5-3.8-5.5-3.8-9S9.5 5.5 12 3z"/>',
    "star": '<path d="M12 3l2.8 5.7 6.2.9-4.5 4.4 1 6.2L12 17.3 6.5 20.2l1-6.2L3 9.6l6.2-.9z"/>',
    "port": '<path d="M7 7h10v10H7z"/><path d="M3 12h4M17 12h4"/>',
    "cloud": '<path d="M18 10h-1.3A8 8 0 1 0 9 20h9a5 5 0 0 0 0-10z"/>',
    "gift": '<rect x="3" y="8" width="18" height="13" rx="1"/><path d="M12 8v13M3 12h18M12 8S9 3 7 5s5 3 5 3 3-5 5-3-5 3-5 3"/>',
    "map": '<path d="M9 4L3 6v14l6-2 6 2 6-2V4l-6 2z"/><path d="M9 4v14M15 6v14"/>',
    "dl": '<path d="M12 3v12M7 10l5 5 5-5M5 21h14"/>',
    "cal": '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>',
    "rocket": '<path d="M5 15c-1.5 1.5-2 5-2 5s3.5-.5 5-2"/><path d="M9 15l-3-3c1-4 4-8 9-9 1 0 2 0 3 1 1 1 1 2 1 3-1 5-5 8-9 9z"/>',
    "vs": '<path d="M4 4l5 16 5-16M15 15a3 3 0 1 0 5 2c0-3-5-2-5-5a3 3 0 0 1 5-1"/>',
}


def svg(k, w="2"):
    return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[k]}</svg>'


def esc(s):
    return html.escape(s, quote=True)


def meta(**m):
    return f"<!--meta {json.dumps(m, ensure_ascii=False, indent=2)} -->\n"


def status_of(keys):
    sts = [ST[k] for k in keys]
    if all(s == "live" for s in sts):
        return "live"
    if any(s == "v2" for s in sts):
        return "v2"
    return "soon"


NOTE = {
    "soon": "Coming soon: part of NetherTech V1, being built now and not switched on yet. This page updates when it goes live.",
    "v2": "Planned for NetherTech V2 (target June 2027). Not in today's plans and not priced yet; details can change.",
}


def detail(base, slug, d):
    st = status_of(d["keys"])
    x = EXTRA.get(slug, {})
    d = {**d, "title": x.get("title", d["title"]), "desc": x.get("desc", d["desc"]), "faq": list(d["faq"]) + x.get("faq", [])}
    who = "".join(f'<article class="ft-card reveal" data-delay="{i % 3}"><h3>{esc(a)}</h3><p>{esc(b)}</p></article>' for i, (a, b) in enumerate(x.get("who", [])))
    who_sec = f'''<section class="section" aria-labelledby="dt-who">
  <div class="container">
    <div class="sv-section-head reveal"><p class="eyebrow">Who it's for</p><h2 class="h2" id="dt-who">Made for teams <span class="serif">like these.</span></h2></div>
    <div class="ft-grid">{who}</div>
    <p class="dt-avail reveal"><b>Availability and price.</b> {esc(AVAIL[st])}</p>
  </div>
</section>''' if who else ""
    hero_badge = badge(st)
    note = f'<p class="dt-note dt-note--{st}">{esc(NOTE[st])}</p>' if st != "live" else ""
    points = "".join(f'<article class="ft-card reveal" data-delay="{i % 2}"><h3>{esc(a)}</h3><p>{esc(b)}</p></article>' for i, (a, b) in enumerate(d["points"]))
    steps_h = "How to set it up" if st == "live" else "How it'll work"
    steps = "".join(f'<div class="sv-step reveal" data-delay="{i}"><h3>{esc(a)}</h3><p>{esc(b)}</p></div>' for i, (a, b) in enumerate(d["steps"]))
    faqs = "\n      ".join(f'<details class="faq-item"><summary>{esc(q)}</summary><div class="faq-a"><p>{esc(a)}</p></div></details>' for q, a in d["faq"])
    rel = "".join(f'<a class="dt-rel" href="{u}">{esc(t)} <span>→</span></a>' for t, u in d["related"])
    answer = d["answer"][st] if isinstance(d["answer"], dict) else d["answer"]
    return meta(title=f'{d["title"]} | NetherTech', description=d["desc"], ogTitle=x.get("og", d["title"]), path=f"/{base}/{slug}", out=f"{base}/{slug}.html",
                crumb=d["name"], nav="product", about=d.get("about", [d["name"]]), bodyClass="page-industry page-v1 page-dt") + f'''
<section class="page-hero dt-hero">
  <div class="container dt-hero__in">
    <div class="dt-orb reveal" aria-hidden="true"><span class="dt-orb__ring"></span><span class="dt-orb__ring dt-orb__ring--2"></span><span class="dt-orb__core">{svg(d["icon"], "1.8")}</span></div>
    <p class="eyebrow reveal"><a href="/{base}/">{"Features" if base == "features" else "Numbers"}</a> · {esc(d["name"])} {hero_badge}</p>
    <h1 class="display reveal">{d["h1"]}</h1>
    <p class="lead reveal">{esc(d["lead"])}</p>
    {note}
    <div class="hero-ctas reveal"><a class="btn btn--solid" href="{"/pricing" if st == "live" else "/contact?topic=Talk%20to%20sales"}">{"See pricing →" if st == "live" else "Get notified →"}</a><a class="btn btn--outline" href="/features/">All features</a></div>
  </div>
</section>
<section class="sv-glance"><div class="container"><div class="answer-box reveal"><b>What is {esc(d["name"].lower() if d.get("lower", True) else d["name"])}?</b><p>{esc(answer)}</p></div></div></section>
<section class="section" aria-labelledby="dt-pts">
  <div class="container">
    <div class="sv-section-head reveal"><p class="eyebrow">The good bits</p><h2 class="h2" id="dt-pts">{d.get("ptsh", 'Why it <span class="serif">slaps.</span>')}</h2></div>
    <div class="ft-grid ft-grid--2">{points}</div>
  </div>
</section>
<section class="section section--alt" aria-labelledby="dt-how">
  <div class="container">
    <div class="sv-section-head center reveal"><p class="eyebrow">{steps_h}</p><h2 class="h2" id="dt-how">Three steps. <span class="serif">Easy.</span></h2></div>
    <div class="sv-steps">{steps}</div>
  </div>
</section>
{who_sec}
<section class="section" id="faq" aria-labelledby="dt-faq">
  <div class="container">
    <div class="sv-section-head center reveal"><p class="eyebrow">FAQ</p><h2 class="h2" id="dt-faq">Quick <span class="serif">answers.</span></h2></div>
    <div class="faq">
      {faqs}
    </div>
    <div class="dt-rels reveal"><b>Keep exploring</b>{rel}</div>
  </div>
</section>
<section class="cta">
  <div class="container">
    <h2 class="reveal">{d.get("cta", 'Your phone system, <span class="serif">but make it good.</span>')}</h2>
    <div class="hero-ctas"><a class="btn btn--solid" href="/pricing">See pricing →</a><a class="btn btn--outline" href="/contact">Talk to a human</a></div>
  </div>
</section>
'''


A = lambda live, soon=None: {"live": live, "soon": soon or live, "v2": soon or live}  # noqa: E731

FEAT = {
    "webphone": dict(keys=["browser-calls"], icon="web", name="Webphone", title="Webphone: Business Calls in Your Browser",
        desc="NetherTech's webphone lets your team make and take business calls in Chrome or Edge with a headset, using your business number as caller ID. No apps, no desk phones.",
        h1='Your work phone is <span class="serif grad-text">a browser tab now.</span>', lead="Open Chrome or Edge, put on a headset, take calls. Your business number shows as caller ID, and nobody needs a desk phone or a personal SIM.",
        answer="A webphone is a phone that runs in a web browser. NetherTech's webphone lets your team make and answer business calls in Chrome or Edge, with your business number as caller ID, transfers, hold and conference built in.",
        points=[("Zero hardware", "No desk phones or SIMs to buy. A headset is all you need."), ("Your number, everywhere", "Work from the office, home or another city with the same business number."), ("Calls that follow your flow", "Incoming calls follow your published call flow to the right people."), ("All the buttons", "Hold, mute, transfer and conference during any call.")],
        steps=[("Sign in", "Open the dashboard in Chrome or Edge."), ("Allow the mic", "Choose Allow when the browser asks for your microphone."), ("Call", "Dial from the dashboard or pick up when it rings.")],
        faq=[("Do I need to install anything?", "No. NetherTech runs in Chrome or Edge. Desktop and mobile apps are planned for V2."), ("What happens if I close the tab?", "Calls can't reach you in the browser while the tab is closed. Your call flow can send them to a teammate, voicemail or an outside number.")],
        related=[("Extensions", "/features/extensions"), ("Call transfer", "/features/call-transfer"), ("Business phone", "/business-phone")], about=["Webphone", "Browser phone", "Softphone"]),
    "call-routing": dict(keys=["ring-groups", "hours", "ivr"], icon="route", name="Call routing", title="Call Routing: Send Every Call to the Right Person",
        desc="Route calls by time of day, IVR choice, department or ring group with NetherTech's drag-and-drop call flows. Skills and priority routing are coming soon.",
        h1='Every call, <span class="serif grad-text">right person, first try.</span>', lead="Route by business hours, menu choice, department or ring group, all on a drag-and-drop canvas. Skills and priority routing are coming soon.",
        answer="Call routing decides where an incoming call goes. In NetherTech you build it as a call flow: check business hours, play a menu, then ring an extension, department or group, queue the caller or send them to voicemail or an outside number.",
        points=[("By time", "Open and closed hours per time zone, plus holidays."), ("By choice", "IVR menus send callers where they pick."), ("By team", "Ring a department or user group all at once or in turns."), ("By skill (soon)", "Skills and priority routing are part of V1 and coming soon.")],
        steps=[("Draw it", "Drag business hours, menus and ring steps onto the canvas."), ("Test it", "Walk a pretend call through every branch."), ("Publish it", "Go live; calls in progress keep their version.")],
        faq=[("Can routing differ per number?", "Yes. Each number can have its own call flow."), ("Is skills-based routing available?", "It's coming soon as part of V1. Today you route by time, menu choice, department and group.")],
        related=[("Call queues", "/features/call-queues"), ("IVR", "/features/ivr"), ("Call Flows & IVR", "/call-flows-ivr")], about=["Call routing", "Call flow", "Ring groups"]),
    "call-queues": dict(keys=["queues"], icon="queue", name="Call queues", title="Call Queues with Position Announcements",
        desc="NetherTech call queues hold callers with music, tell them their place in line and stop at the maximum wait you set, then go to voicemail or another step.",
        h1='Queues that don\'t make callers <span class="serif grad-text">rage-quit.</span>', lead="Hold music that isn't awful, \"you're number 2 in line\", and a maximum wait so nobody's stuck forever.",
        answer="A call queue holds callers until someone is free to answer. NetherTech queues play hold music, announce the caller's position in line, and move the call to the next step, such as voicemail, when the maximum wait you set is reached.",
        points=[("Position announcements", "Callers hear where they stand."), ("Your music or ours", "Upload a tune or use NetherTech's hold music."), ("Max wait", "Set a limit, then route to voicemail or elsewhere."), ("Callback (soon)", "Letting callers hang up and keep their place is coming soon.")],
        steps=[("Add a queue step", "Drop it into your call flow."), ("Set the rules", "Pick music, announcements and the maximum wait."), ("Choose the overflow", "Voicemail, another team or an outside number.")],
        faq=[("Can callers request a callback?", "Customer callback is coming soon as part of V1."), ("Can I use my own hold music?", "Yes. Upload your own or use ours.")],
        related=[("Call routing", "/features/call-routing"), ("Call centre", "/call-centre"), ("Voicemail", "/help/voicemail")], about=["Call queue", "ACD", "Hold music"]),
    "ivr": dict(keys=["ivr", "greetings"], icon="ivr", name="IVR", lower=False, title="IVR Phone Menus: \"Press 1 for Sales\" Made Easy",
        desc="Build IVR phone menus in NetherTech with keys 0–9, * and #, timeouts and repeats. Greetings can be typed and read in English (India, US, UK) or Hindi, or uploaded.",
        h1='"Press 1 for Sales," <span class="serif grad-text">but make it aesthetic.</span>', lead="Menus with keys 0–9, * and #, greetings in English or Hindi, and a test call before anything goes live.",
        answer="IVR (interactive voice response) is the phone menu callers hear: \"For sales, press 1.\" In NetherTech you build it on the call flow canvas, with keys 0–9, * and #, timeouts, repeats and greetings typed or recorded.",
        points=[("Any key", "0–9, * and #, plus what happens if nobody presses."), ("Hindi or English", "Typed greetings read in English (India, US or UK) or Hindi."), ("Your recording", "Upload MP3 or WAV up to 5 MB."), ("Test first", "Run a pretend call through every branch before publishing.")],
        steps=[("Write the greeting", "Name first, reason then key, 3–4 options."), ("Connect the keys", "Each key goes to a person, team, queue or message."), ("Test and publish", "Try every option, then go live.")],
        faq=[("Do I need a voice artist?", "No. Type your greeting and choose a voice, or upload your own recording."), ("Where can I find sample scripts?", "See IVR scripts by industry on our blog.")],
        related=[("IVR scripts by industry", "/blog/ivr-scripts-by-industry"), ("Call routing", "/features/call-routing"), ("Call Flows & IVR", "/call-flows-ivr")], about=["IVR", "Phone menu", "Auto attendant"]),
    "call-recording": dict(keys=["recording"], icon="rec", name="Call recording", title="Call Recording with Consent Announcements",
        desc="NetherTech call recording is off by default; turn it on per company, user or call type. Callers hear a consent announcement, recordings are stored in India and kept 30 days by default.",
        h1='Record calls. <span class="serif grad-text">Respect people.</span>', lead="Off until you turn it on, a consent announcement every time, and recordings stored in India.",
        answer="Call recording saves the audio of calls so you can train, check quality or settle disputes. In NetherTech it's off by default; an admin can turn it on per company, user or call type, and callers hear a consent announcement first.",
        points=[("Off by default", "Nothing is recorded until an admin turns it on."), ("Consent built in", "Callers hear an announcement before a recorded call."), ("Stored in India", "Recordings live in Mumbai with your other data."), ("30 days by default", "Choose a different retention period per company.")],
        steps=[("Turn it on", "Pick company, specific users or call types."), ("Check consent", "Make sure the rules where you and your callers are allow it."), ("Review", "Play recordings from the dashboard.")],
        faq=[("How long are recordings kept?", "30 days by default; each company can change it."), ("Will AI summarise recordings?", "AI call summaries are planned for V2.")],
        related=[("Call monitoring", "/features/call-monitoring"), ("Data security", "/security"), ("Recording help", "/help/call-recording")], about=["Call recording", "Recording consent"]),
    "call-monitoring": dict(keys=["listen", "whisper", "barge", "takeover"], icon="eye", name="Live call monitoring", title="Live Call Monitoring: Listen, Whisper, Barge and Take Over",
        desc="Supervisor tools coming soon to NetherTech: listen to live calls, whisper to agents, barge into calls and take them over, with every action recorded in the audit log.",
        h1='Coach live calls <span class="serif grad-text">without the awkward.</span>', lead="Listen in silently, whisper a tip only the agent hears, jump in or take over. Coming soon.",
        answer={"live": "Live call monitoring lets supervisors listen to calls, whisper to agents, barge in or take over.", "soon": "Live call monitoring lets supervisors listen to live calls, whisper to an agent without the customer hearing, barge into the call or take it over. It's part of NetherTech V1 and coming soon; each action will be written to the audit log."},
        points=[("Listen", "Hear a live call silently."), ("Whisper", "Coach the agent; the customer can't hear."), ("Barge", "Join the call and talk to the customer."), ("Take over", "Move the call from the agent to you.")],
        steps=[("Open the dashboard", "See who's on a call right now."), ("Pick a call", "Choose listen, whisper, barge or take over."), ("Review later", "Every action is logged for your records.")],
        faq=[("Will agents know they're being monitored?", "Monitoring is recorded in the audit log. Let your team know how you use it."), ("Is it available today?", "Not yet. It's part of V1 and coming soon.")],
        related=[("Call centre", "/call-centre"), ("Call recording", "/features/call-recording")], about=["Call monitoring", "Call whisper", "Call barging"]),
    "call-transfer": dict(keys=["transfer"], icon="transfer", name="Call transfer", title="Call Transfer and Conference Calls",
        desc="Transfer callers to a teammate or bring a teammate into a conference call in NetherTech, with hold and mute, from the browser.",
        h1='Pass the call, <span class="serif grad-text">not the problem.</span>', lead="Send a caller to the right teammate in a click, or pull someone into the call. No \"let me call you back\".",
        answer="Call transfer moves a caller from you to a teammate. In NetherTech you can transfer a caller, put them on hold, mute yourself or bring a teammate into a conference call, all from the browser.",
        points=[("Transfer", "Pick an available teammate and pass the call."), ("Conference", "Bring a teammate into the call with the customer."), ("Hold and mute", "Pause the caller or mute your mic."), ("See who's free", "The list shows who's available.")],
        steps=[("Take the call", "Answer in the dashboard."), ("Choose transfer", "Pick a teammate from the list."), ("Done", "The caller is connected to them.")],
        faq=[("Can I talk to my teammate first?", "Use conference to bring them into the call, then drop off when you're ready."), ("Can I transfer to an outside number?", "Call flows can forward calls to outside numbers.")],
        related=[("Call forwarding", "/features/call-forwarding"), ("Webphone", "/features/webphone")], about=["Call transfer", "Conference call"]),
    "call-forwarding": dict(keys=["flow-builder"], icon="forward", name="Call forwarding", title="Call Forwarding to Any Number",
        desc="Forward calls to an outside number as a step in your NetherTech call flow, for example after hours or when nobody answers.",
        h1='Never miss a call <span class="serif grad-text">when you\'re away.</span>', lead="Add a forward step to your call flow and calls go to any outside number you choose: after hours, overflow or always.",
        answer="Call forwarding sends a call to another phone number. In NetherTech, forwarding is a step in your call flow, so you can forward calls after hours, when a queue is full or whenever you like.",
        points=[("Any number", "Send calls to a mobile or another line."), ("Smart timing", "Forward only after hours or on overflow."), ("Per number", "Each business number has its own flow."), ("Test first", "Try the flow with the simulator before publishing.")],
        steps=[("Add a forward step", "Drag it into your call flow."), ("Enter the number", "Type the outside number."), ("Publish", "Calls follow the new path.")],
        faq=[("Can I forward to my mobile?", "Yes, to any outside number you enter in the call flow."), ("Can I forward only some calls?", "Yes. Put the forward step on the branch you want, such as closed hours or queue overflow.")],
        related=[("Call routing", "/features/call-routing"), ("Business hours", "/help/business-hours")], about=["Call forwarding"]),
    "extensions": dict(keys=["extensions"], icon="ext", name="User extensions", title="Extensions and Departments for Every Teammate",
        desc="Give every teammate a NetherTech extension and sort them into departments. Internal calls between extensions are included; every company starts with extension 101.",
        h1='Everyone gets <span class="serif grad-text">their own line.</span>', lead="Personal extensions, departments for each team and free internal calls. Your company starts with extension 101 on day one.",
        answer="An extension is a short internal number for each teammate. In NetherTech every user gets an extension and a department, teammates call each other by extension, and call flows can ring one extension, a department or a group.",
        points=[("Day-one setup", "Every company starts with a General department and extension 101."), ("Departments", "Sales rings Sales, Support rings Support."), ("Internal calls", "Call a teammate by dialling their extension."), ("Groups", "Ring a user group from your call flow.")],
        steps=[("Add teammates", "Settings → Team."), ("Assign", "Give each an extension and department."), ("Route", "Point call flows at extensions or departments.")],
        faq=[("How many extensions can I have?", "One per user. Plans start at 3, 5 or 10 users, and you add users one at a time after that."), ("Are internal calls charged?", "Internal calls between extensions are included.")],
        related=[("Webphone", "/features/webphone"), ("Call routing", "/features/call-routing")], about=["Extensions", "Departments"]),
    "do-not-disturb": dict(keys=["dnd", "statuses"], icon="moon", name="Do Not Disturb", lower=False, title="Do Not Disturb and Custom Statuses",
        desc="Coming soon to NetherTech: Do Not Disturb and custom user statuses like lunch or training that control who receives calls.",
        h1='Focus mode, <span class="serif grad-text">but for calls.</span>', lead="Pause incoming calls without logging out, and set statuses like lunch or training that decide who gets rung. Coming soon.",
        answer={"live": "Do Not Disturb pauses incoming calls for a user.", "soon": "Do Not Disturb lets a teammate pause incoming calls without signing out. Custom statuses such as lunch, training or wrap-up decide who gets rung. Both are part of NetherTech V1 and coming soon."},
        points=[("One click", "Pause calls without leaving the dashboard."), ("Custom statuses", "Lunch, training, wrap-up: your call."), ("Smart routing", "Calls skip people who aren't available."), ("Visible to supervisors", "See everyone's status on the live dashboard.")],
        steps=[("Set statuses", "Admins create the statuses your team uses."), ("Switch", "Agents change status in a click."), ("Route around", "Calls go to whoever's available.")],
        faq=[("Is it available today?", "Not yet. It's part of V1 and coming soon."), ("What can I do now?", "Close the dashboard tab, and your call flow sends calls elsewhere.")],
        related=[("Call centre", "/call-centre"), ("Call waiting", "/features/call-waiting")], about=["Do not disturb", "Agent status"]),
    "call-waiting": dict(keys=["screening"], icon="wait", name="Call waiting & screening", title="Call Waiting and Call Screening",
        desc="Coming soon to NetherTech: call waiting so a second call isn't missed, and call screening so you know who's calling before you pick up.",
        h1='Two calls at once? <span class="serif grad-text">No drama.</span>', lead="Know a second caller is waiting, and see who's calling before you answer. Coming soon.",
        answer={"live": "Call waiting alerts you to a second call; screening shows who's calling.", "soon": "Call waiting alerts you to a second incoming call while you're on one. Call screening lets you know who's calling before you answer. Both are part of NetherTech V1 and coming soon."},
        points=[("Second-call alert", "Know someone else is calling."), ("Switch", "Hold one caller and answer the other."), ("Screen", "See who's calling first."), ("Route the rest", "Unanswered calls follow your call flow.")],
        steps=[("Turn it on", "Choose who gets call waiting."), ("Get alerted", "A second call shows while you talk."), ("Decide", "Answer, hold or let it go to your flow.")],
        faq=[("Is it available today?", "Not yet. It's part of V1 and coming soon."), ("What happens to second calls now?", "They follow your call flow, for example to a queue or another teammate.")],
        related=[("Do Not Disturb", "/features/do-not-disturb"), ("Call queues", "/features/call-queues")], about=["Call waiting", "Call screening"]),
    "cnam": dict(keys=["cnam"], icon="id", name="CNAM caller ID", lower=False, title="CNAM: Show Your Company Name as Caller ID",
        desc="Coming soon to NetherTech: CNAM, so people see your company name, not just a number, when you call US phones.",
        h1='Your name on <span class="serif grad-text">their screen.</span>', lead="People answer calls they recognise. CNAM shows your business name on US caller ID. Coming soon.",
        answer={"live": "CNAM shows your company name as caller ID on US calls.", "soon": "CNAM (caller name) is the registry that shows a business name alongside the number on US caller ID. Company-name caller ID is part of NetherTech V1 and coming soon; whether the name shows also depends on the receiving carrier and phone."},
        points=[("Recognisable", "Your business name, not \"Unknown\"."), ("More pickups", "People answer calls they trust."), ("Pairs with STIR/SHAKEN", "Verified caller ID is coming too."), ("Per number", "Set the name for each business number.")],
        steps=[("Choose the name", "Enter how your business should appear."), ("We register it", "We submit it for your US numbers."), ("Call", "Supported phones show your name.")],
        faq=[("Will every phone show my name?", "It depends on the receiving carrier and phone; many US phones do."), ("Is it available today?", "Not yet. It's part of V1 and coming soon.")],
        related=[("Numbers & caller ID", "/numbers/"), ("Toll-free numbers", "/numbers/toll-free")], about=["CNAM", "Caller ID name"]),
    "call-logs": dict(keys=["history"], icon="log", name="Call logs", title="Call Logs and Message History",
        desc="See every incoming, outgoing, internal and missed call in the NetherTech dashboard, plus message history with outcomes. Call centre reports are coming soon.",
        h1='Every call, <span class="serif grad-text">receipts included.</span>', lead="Incoming, outgoing, internal and missed calls in one list, plus every text and its outcome. Deeper reports are coming soon.",
        answer="Call logs list the calls your business makes and receives. In NetherTech the dashboard shows incoming, outgoing, internal and missed calls, and Messages → Message History shows every text with its outcome. Call centre reports are part of V1 and coming soon.",
        points=[("Every call", "Incoming, outgoing, internal and missed."), ("Every message", "Sent, blocked or held, with the reason."), ("Recordings", "Play recorded calls when recording is on."), ("Reports (soon)", "Volume, productivity and disposition reports are coming.")],
        steps=[("Open the dashboard", "Recent calls are on the home screen."), ("Filter", "Find calls by type."), ("Follow up", "Call back missed callers in a click.")],
        faq=[("Where do I find my calls?", "Recent calls are listed in the dashboard, and messages in Messages → Message History."), ("Are there reports?", "Call centre reports are coming soon as part of V1.")],
        related=[("Call recording", "/features/call-recording"), ("Call centre", "/call-centre")], about=["Call log", "Call history"]),
    "voicemail-to-text": dict(keys=["ai-tools"], icon="text", name="Voicemail to text", title="Voicemail to Text (Planned for V2)",
        desc="Planned for NetherTech V2: voicemail transcribed to text, alongside AI call summaries. Today, voicemail is emailed to you as audio.",
        h1='Read your voicemail. <span class="serif grad-text">Skip the audio.</span>', lead="Voicemail turned into text you can skim, built into NetherTech's own AI. Planned for V2.",
        answer="Voicemail to text turns a recorded voicemail into written text. It's planned for NetherTech V2 as part of its AI call tools. Today, voicemail is emailed to the people you choose as an audio message.",
        points=[("Skim, don't listen", "Read messages in seconds."), ("Searchable", "Find that one message later."), ("Part of the AI tools", "Alongside AI call summaries."), ("Today: audio to email", "Voicemail already lands in your inbox.")],
        steps=[("Caller leaves a message", "From your voicemail step."), ("AI transcribes it", "Text appears with the audio."), ("You read it", "In the dashboard or your email.")],
        faq=[("Is it available today?", "No. It's planned for V2 (target June 2027)."), ("What works now?", "Voicemail is emailed to you as audio and stored in the dashboard.")],
        related=[("Voicemail help", "/help/voicemail"), ("V2 roadmap", "/pricing#v2")], about=["Voicemail to text", "Voicemail transcription"]),
    "predictive-dialler": dict(keys=["predictive"], icon="bolt", name="Predictive & progressive dialler", lower=False, title="Predictive and Progressive Dialler (Planned for V2)",
        desc="Planned for NetherTech V2: a predictive and progressive dialler that works through lead lists, connected to your CRM and Google Sheets, with calling windows and a press-1 menu.",
        h1='Dial ahead. <span class="serif grad-text">Never wait.</span>', lead="A dialler that calls ahead through your lead lists, connected to your CRM and Google Sheets. Planned for V2.",
        answer="A progressive dialler calls the next lead as soon as an agent is free; a predictive dialler calls ahead, guessing when agents will be free. Both are planned for NetherTech V2, working from your CRM and Google Sheets, with admin-set calling windows and a press-1 menu.",
        points=[("Progressive", "Dials the next lead when an agent is free."), ("Predictive", "Calls ahead so agents spend less time waiting."), ("CRM and Sheets", "Works from your CRM and Google Sheets."), ("Calling windows", "Admins set when it's allowed to call.")],
        steps=[("Load leads", "From your CRM or Google Sheets."), ("Set the rules", "Calling windows and the press-1 menu."), ("Let it dial", "Agents take connected calls.")],
        faq=[("Is it available today?", "No. It's planned for V2 (target June 2027)."), ("What can I use now?", "Reps call from the browser today; the preview dialler is coming soon in V1.")],
        related=[("Outbound & preview dialler", "/outbound-dialler"), ("Integrations", "/integrations")], about=["Predictive dialer", "Progressive dialer", "Auto dialer"]),
}

TF = {"800": "the original toll-free prefix, in use since the 1960s and the most recognised", "888": "added in 1996 when 800 numbers ran short", "877": "added in 1998",
      "866": "added in 2000", "855": "added in 2010", "844": "added in 2013", "833": "added in 2017"}

NUM = {
    "toll-free": dict(keys=["tollfree"], icon="gift", name="Toll-free numbers", lower=True, title="Toll-Free Numbers for Your Business",
        desc="Coming soon to NetherTech: US toll-free numbers (800, 833, 844, 855, 866, 877, 888) that are free for callers and route through your call flows.",
        h1='Free to call. <span class="serif grad-text">Big-brand energy.</span>', lead="Toll-free numbers your customers can call for free, routed through the same call flows as the rest of your numbers. Coming soon.",
        answer={"live": "A toll-free number is free for the caller.", "soon": "A toll-free number is free for the person calling; the business pays for the call. In the US they start with 800, 833, 844, 855, 866, 877 or 888. Toll-free numbers are part of NetherTech V1 and coming soon."},
        points=[("Free for callers", "No cost to the person calling you."), ("Nationwide", "One number for customers across the US."), ("Same call flows", "Menus, queues and routing work the same."), ("Pick a prefix", "800, 833, 844, 855, 866, 877 or 888.")],
        steps=[("Pick a number", "Choose a prefix and number."), ("Verify", "Toll-free numbers need business verification."), ("Route it", "Give it a call flow.")],
        faq=[("Which prefixes are there?", "800, 833, 844, 855, 866, 877 and 888. They all work the same way."), ("Is it available today?", "Not yet. Toll-free numbers are part of V1 and coming soon.")],
        related=[("800 numbers", "/numbers/800-numbers"), ("Vanity numbers", "/numbers/vanity"), ("Local numbers", "/numbers/local")], about=["Toll-free number"]),
    "local": dict(keys=["us-numbers", "in-numbers"], icon="map", name="Local numbers", title="Local Business Numbers: US and India",
        desc="Get US local numbers, and Indian numbers for India-registered businesses, with NetherTech. 1, 2 or 5 free numbers per company, answered in the browser.",
        h1='A local number, <span class="serif grad-text">wherever you are.</span>', lead="US local numbers your customers trust, and Indian numbers for India-registered businesses. Included with every plan.",
        answer="A local number has an area code tied to a city or region, so callers see a familiar number. NetherTech offers US local numbers and, for businesses registered in India, Indian numbers. Each company gets 1, 2 or 5 free numbers depending on the plan.",
        points=[("US local", "Area codes your US customers recognise."), ("India", "For India-registered businesses, after verification."), ("Included", "1, 2 or 5 free numbers per company."), ("Answered anywhere", "Your team picks up in the browser.")],
        steps=[("Pick at checkout", "Choose your first number when you sign up."), ("Verify", "Complete business verification."), ("Go live", "Add a call flow and start taking calls.")],
        faq=[("Can a team in India answer a US number?", "Yes. That's one of the most common setups."), ("How many numbers do I get?", "1 on Starter, 2 on Business and 5 on Enterprise, per company.")],
        related=[("US number for Indian businesses", "/us-number-for-indian-business"), ("Virtual numbers", "/numbers/virtual")], about=["Local phone number"]),
    "virtual": dict(keys=["us-numbers"], icon="cloud", name="Virtual phone numbers", title="Virtual Phone Numbers Not Tied to a SIM or Desk",
        desc="A NetherTech virtual number lives in the cloud, not on a SIM or desk phone. Answer it in the browser from anywhere, with call flows, queues and voicemail.",
        h1='A number without <span class="serif grad-text">a phone attached.</span>', lead="Your business number lives in the cloud, not on a SIM. Answer it in the browser from anywhere, and route it however you like.",
        answer="A virtual phone number is a real phone number that isn't tied to a SIM card or desk phone. NetherTech numbers are virtual: calls reach your team in the browser wherever they are, following your call flow.",
        points=[("No SIM", "Nothing to lose when someone leaves."), ("Anywhere", "Answer from the office or home."), ("Routable", "Menus, queues, groups and voicemail."), ("Owned by the business", "Not one employee's personal number.")],
        steps=[("Choose a number", "US local, or Indian for India-registered businesses."), ("Verify", "Complete business verification."), ("Answer anywhere", "Sign in and take calls in the browser.")],
        faq=[("Is a virtual number a real number?", "Yes. Anyone can call it from any phone."), ("Is it the same as an internet number?", "Yes, both mean a number delivered over the internet instead of a SIM or landline.")],
        related=[("Local numbers", "/numbers/local"), ("Webphone", "/features/webphone")], about=["Virtual phone number", "Internet phone number"]),
    "international": dict(keys=["intl"], icon="globe", name="International numbers", title="International Business Numbers",
        desc="Coming soon to NetherTech: local numbers in more countries. Today NetherTech offers US local numbers and Indian numbers for India-registered businesses.",
        h1='Go global. <span class="serif grad-text">Sound local.</span>', lead="Local numbers in more countries, answered by your team from anywhere. Coming soon; US and Indian numbers work today.",
        answer={"live": "International numbers are local numbers in other countries.", "soon": "International numbers are local numbers in countries beyond the US and India, so customers abroad can call a familiar number. They're part of NetherTech V1 and coming soon; availability will depend on each country's rules."},
        points=[("Local trust", "A number customers recognise."), ("One dashboard", "All your countries in one place."), ("Same routing", "Call flows work the same."), ("Country rules", "Some countries need extra documents.")],
        steps=[("Pick a country", "Choose from available countries."), ("Verify", "Provide any documents that country needs."), ("Route it", "Add a call flow.")],
        faq=[("Which countries?", "The list will be published when international numbers go live."), ("What works today?", "US local numbers, and Indian numbers for India-registered businesses.")],
        related=[("Local numbers", "/numbers/local"), ("Toll-free numbers", "/numbers/toll-free")], about=["International phone number"]),
    "vanity": dict(keys=["vanity"], icon="star", name="Vanity numbers", title="Vanity Phone Numbers People Remember",
        desc="Coming soon to NetherTech: vanity numbers that spell a word, like 1-800-FLOWERS style numbers, for easy-to-remember business lines.",
        h1='A number that <span class="serif grad-text">spells your vibe.</span>', lead="Numbers that spell a word on the keypad, so customers remember you. Coming soon.",
        answer={"live": "A vanity number spells a word on the keypad.", "soon": "A vanity number uses the letters on a phone keypad to spell a word, making it easier to remember. Vanity numbers are part of NetherTech V1 and coming soon; which words are possible depends on which numbers are free."},
        points=[("Memorable", "Words beat digits."), ("Great for ads", "Easy to say on radio, print and video."), ("Toll-free or local", "Depending on what's available."), ("Same call flows", "Route it like any other number.")],
        steps=[("Search a word", "See which spellings are free."), ("Reserve it", "Claim the number you like."), ("Route it", "Add a call flow.")],
        faq=[("Can I get any word?", "Only if the matching number is free with carriers."), ("Is it available today?", "Not yet. Vanity numbers are part of V1 and coming soon.")],
        related=[("Toll-free numbers", "/numbers/toll-free"), ("Local numbers", "/numbers/local")], about=["Vanity number"]),
    "porting": dict(keys=["porting"], icon="port", name="Number porting", title="Number Porting: Keep Your Existing Number",
        desc="Coming soon to NetherTech: bring your existing business number from another provider. Until then, forward your old number to a NetherTech number.",
        h1='Switch providers. <span class="serif grad-text">Keep your number.</span>', lead="Bring the number your customers already know. Coming soon; until then, forward it to NetherTech.",
        answer={"live": "Number porting moves your existing number to NetherTech.", "soon": "Number porting moves an existing phone number from one provider to another. Porting to NetherTech is part of V1 and coming soon. Until then, you can forward your old number to a NetherTech number with your current provider."},
        points=[("Keep your number", "No reprinting cards or updating listings."), ("Planned switch date", "Move the number on a date you choose."), ("Guided forms", "Step-by-step help with the carrier paperwork."), ("Today: forward it", "Forward your old number to NetherTech now.")],
        steps=[("Request a port", "Tell us the number and current provider."), ("Sign the forms", "Authorise the move with your account details."), ("Switch day", "Calls start arriving in NetherTech.")],
        faq=[("Is it available today?", "Not yet. Number porting is part of V1 and coming soon."), ("What can I do now?", "Start with a new NetherTech number and forward your old number to it.")],
        related=[("Local numbers", "/numbers/local"), ("Call forwarding", "/features/call-forwarding")], about=["Number porting", "Port phone number"]),
}
for code, fact in TF.items():
    NUM[f"{code}-numbers"] = dict(keys=["tollfree"], icon="gift", name=f"{code} numbers", title=f"{code} Toll-Free Numbers for Business",
        desc=f"Coming soon to NetherTech: {code} toll-free numbers that are free for callers in the US and route through your call flows.",
        h1=f'{code} numbers, <span class="serif grad-text">free to call.</span>', lead=f"A {code} toll-free number for your business, routed through the same call flows as the rest of your numbers. Coming soon.",
        answer={"live": f"{code} is a US toll-free prefix.", "soon": f"{code} is a US toll-free prefix, {fact}. Calls to toll-free numbers are free for the caller. {code} numbers are part of NetherTech V1 and coming soon; which numbers you can get depends on what's free."},
        points=[("Free for callers", "Customers don't pay to call you."), (f"{code} prefix", fact[0].upper() + fact[1:] + "."), ("Same features", "Menus, queues and routing."), ("Verified", "Toll-free numbers need business verification.")],
        steps=[("Search", f"Find a free {code} number."), ("Verify", "Complete business verification."), ("Route it", "Add a call flow.")],
        faq=[(f"Is a {code} number better than other toll-free prefixes?", "They all work the same way; callers don't pay for any of them. 800 is the most familiar."), ("Is it available today?", "Not yet. Toll-free numbers are part of V1 and coming soon.")],
        related=[("Toll-free numbers", "/numbers/toll-free")] + [(f"{c} numbers", f"/numbers/{c}-numbers") for c in TF if c != code][:2], about=[f"{code} number", "Toll-free number"])


# ------------------------------------------------------------------------------------------------ company pages
def simple(slug, title, desc, crumb, eyebrow, h1, lead, body, ctas, about):
    c = "".join(f'<a class="btn {"btn--solid" if i == 0 else "btn--outline"}" href="{u}">{t}</a>' for i, (t, u) in enumerate(ctas))
    return meta(title=f"{title} | NetherTech", description=desc, path=f"/{slug}", out=f"{slug}.html", crumb=crumb, about=about, bodyClass="page-industry page-v1") + f'''
<section class="page-hero dt-hero">
  <div class="container dt-hero__in">
    <p class="eyebrow reveal">{eyebrow}</p>
    <h1 class="display reveal">{h1}</h1>
    <p class="lead reveal">{lead}</p>
    <div class="hero-ctas reveal">{c}</div>
  </div>
</section>
{body}
'''


def cards(items, cls="ft-grid"):
    return f'<div class="{cls}">' + "".join(f'<article class="ft-card reveal" data-delay="{i % 3}">{b or ""}<h3>{t}</h3><p>{d}</p></article>' for i, (t, d, b) in enumerate(items)) + "</div>"


def sec(title, inner, alt=False, eyebrow=""):
    return f'<section class="section{" section--alt" if alt else ""}"><div class="container"><div class="sv-section-head reveal">{f"<p class=eyebrow>{eyebrow}</p>" if eyebrow else ""}<h2 class="h2">{title}</h2></div>{inner}</div></section>\n'


def company_pages():
    out = {}
    why = cards([
        ("Pay in rupees", "Indian customers pay in INR through Razorpay with GST. Most big US platforms bill in dollars only.", badge("live")),
        ("US numbers from India", "Give US customers a local number and answer it from India in the browser.", badge("live")),
        ("Data in India", "Account data, recordings and documents stored in Mumbai.", badge("live")),
        ("No hardware", "A browser tab and a headset. No desk phones, no SIMs.", badge("live")),
        ("Call flows you can see", "Drag-and-drop canvas with a test-call simulator before you publish.", badge("live")),
        ("Honest roadmap", "Every feature labelled live, coming soon or V2. No surprises.", badge("live")),
    ])
    out["why-nethertech"] = simple("why-nethertech", "Why NetherTech", "Why teams choose NetherTech: rupee billing with GST, US numbers answered from India, data stored in India, no hardware and call flows you can see, with an honest roadmap.",
        "Why NetherTech", "Why NetherTech", 'Built for teams <span class="serif grad-text">who are done settling.</span>',
        "A business phone system that bills in rupees, lets India answer America, keeps your data at home and tells you the truth about what's live.",
        sec('Six reasons, <span class="serif">zero fluff.</span>', why) + sec('See how we <span class="serif">stack up.</span>', '<div class="sv-more"><a class="reveal" href="/vs/aircall"><span class="k">Compare</span><h3>NetherTech vs Aircall</h3><p>Pricing, rupee billing and features, from public pages.</p><span class="go">Compare →</span></a><a class="reveal" data-delay="1" href="/vs/dialpad"><span class="k">Compare</span><h3>NetherTech vs Dialpad</h3><p>Pricing, currencies and features, from public pages.</p><span class="go">Compare →</span></a></div>', alt=True),
        [("See pricing →", "/pricing"), ("All features", "/features/")], ["Why NetherTech", "Business phone system India"])
    out["compare"] = simple("compare", "Compare NetherTech", "Side-by-side comparisons of NetherTech with Aircall and Dialpad, from each company's public pages: pricing, rupee billing, numbers and features.",
        "Comparisons", "Comparisons", 'Receipts, <span class="serif grad-text">not vibes.</span>', "Side-by-side comparisons built from each company's public pages, with sources and the date we checked.",
        sec('Pick a <span class="serif">matchup.</span>', '<div class="sv-more"><a class="reveal" href="/vs/aircall"><span class="k">vs</span><h3>NetherTech vs Aircall</h3><p>Rupee billing, minimum seats, numbers, SMS and AI.</p><span class="go">See the comparison →</span></a><a class="reveal" data-delay="1" href="/vs/dialpad"><span class="k">vs</span><h3>NetherTech vs Dialpad</h3><p>Currencies, departments, queues and messaging.</p><span class="go">See the comparison →</span></a></div>') +
        sec('Or start with <span class="serif">what matters to you.</span>', '<div class="sv-more"><a class="reveal" href="/us-number-for-indian-business"><span class="k">India → US</span><h3>US number for Indian businesses</h3><p>Billed in ₹, answered from India.</p><span class="go">Take a look →</span></a><a class="reveal" data-delay="1" href="/features/"><span class="k">Everything</span><h3>All features</h3><p>Live, coming soon and V2.</p><span class="go">Take a look →</span></a></div>', alt=True),
        [("NetherTech vs Aircall →", "/vs/aircall"), ("NetherTech vs Dialpad", "/vs/dialpad")], ["NetherTech comparison", "Aircall alternative", "Dialpad alternative"])
    out["book-a-demo"] = simple("book-a-demo", "Book a Demo", "Request a NetherTech demo: tell us about your team and we'll get back to you to set a time and show the browser phone, call flows and numbers.",
        "Book a demo", "Book a demo", 'See it before <span class="serif grad-text">you commit.</span>', "Tell us about your team and how you take calls. We'll get back to you to set a time and walk you through it.",
        sec('What we\'ll <span class="serif">show you.</span>', cards([
            ("Calls in the browser", "Making and taking calls with your business number.", None),
            ("Your call flow", "Business hours, menus and queues for the calls you actually get.", None),
            ("Numbers and pricing", "Which numbers fit you, and what you'd pay in ₹ or $.", None),
            ("What's coming", "The V1 features on the way and the V2 roadmap.", None)], "ft-grid ft-grid--2")) +
        sec('Three steps to <span class="serif">your demo.</span>', '<div class="sv-steps"><div class="sv-step reveal"><h3>Send the form</h3><p>Choose "Book a demo" on the contact page.</p></div><div class="sv-step reveal" data-delay="1"><h3>We reply</h3><p>We get back to you to agree a time.</p></div><div class="sv-step reveal" data-delay="2"><h3>See it live</h3><p>Bring your questions and your trickiest calls.</p></div></div>', alt=True),
        [("Request a demo →", "/contact?topic=Book%20a%20demo"), ("See pricing", "/pricing")], ["Book a demo", "Product demo"])
    out["onboarding"] = simple("onboarding", "Setup and Onboarding", "How to get NetherTech set up: the Getting started checklist, business verification, your first call flow and test call, plus how to ask our team for help.",
        "Onboarding", "Onboarding", 'From sign-up to first call, <span class="serif grad-text">no stress.</span>', "The dashboard walks you through setup step by step. Stuck anywhere? Ask our team and we'll help you finish.",
        sec('The <span class="serif">checklist.</span>', '<ol class="ob-list">' + "".join(f'<li class="reveal" data-delay="{i % 3}"><span>{i + 1}</span><div><b>{t}</b><p>{d}</p></div></li>' for i, (t, d) in enumerate([
            ("Verify your email address", "Confirm the address you signed up with."), ("Choose your number and pay", "Pick a plan, the number of users and your first number."),
            ("Upload business documents", "Business verification (KYC), within 30 days."), ("Verification approved", "Your number is activated by the carrier."),
            ("Turn on two-factor sign-in", "Needed for admin actions like publishing call flows."), ("Invite your team", "Add teammates with roles, departments and extensions."),
            ("Make a test call", "Check audio both ways from the browser.")])) + '</ol>') +
        sec('Need a <span class="serif">hand?</span>', cards([
            ("Help centre", 'Step-by-step answers for every part of setup. <a href="/help/">Open the help centre →</a>', None),
            ("Ask our team", 'Send a message and we\'ll help you finish setup. <a href="/contact?topic=Get%20help%20with%20my%20account">Contact support →</a>', None),
            ("IVR scripts", 'Copy-ready phone menus by industry. <a href="/blog/ivr-scripts-by-industry">Read the scripts →</a>', None)]), alt=True),
        [("Get started →", "/pricing"), ("Help centre", "/help/")], ["Onboarding", "Setup guide"])
    out["downloads"] = simple("downloads", "Downloads", "NetherTech runs in Chrome or Edge with nothing to install. A Chrome extension for click-to-call is coming soon, and desktop and mobile apps are planned for V2.",
        "Downloads", "Downloads", 'Nothing to download. <span class="serif grad-text">Seriously.</span>', "NetherTech runs in your browser. Apps and an extension are on the way.",
        sec('Get <span class="serif">NetherTech.</span>', cards([
            ("Web app", 'Chrome or Edge on any computer. <a href="https://dashboard.nethertech.io">Open the dashboard →</a>', badge("live")),
            ("Chrome extension", "Click any phone number in your browser to call it.", badge(ST["click-to-call"])),
            ("Windows & macOS apps", "Desktop apps alongside the browser.", badge(ST["apps"])),
            ("iOS & Android apps", "Take business calls on your phone.", badge(ST["apps"]))], "ft-grid ft-grid--2")),
        [("Open the dashboard →", "https://dashboard.nethertech.io"), ("All features", "/features/")], ["NetherTech app", "Download"])
    from seo_extra import CO
    for slug, c in CO.items():
        page = out[slug]
        page = re.sub(r'"title": "[^"]*"', '"title": ' + json.dumps(c["title"]), page, count=1)
        page = re.sub(r'"description": "[^"]*"', '"description": ' + json.dumps(c["desc"]), page, count=1)
        faq = "\n      ".join(f'<details class="faq-item"><summary>{esc(q)}</summary><div class="faq-a"><p>{esc(a)}</p></div></details>' for q, a in c["faq"])
        hero_end = page.index("</section>") + len("</section>")
        page = (page[:hero_end] + f'\n<section class="sv-glance"><div class="container"><div class="answer-box reveal"><b>{esc(c["q"])}</b><p>{esc(c["a"])}</p></div></div></section>' + page[hero_end:]
                + f'''<section class="section" id="faq" aria-labelledby="co-faq">
  <div class="container">
    <div class="sv-section-head center reveal"><p class="eyebrow">FAQ</p><h2 class="h2" id="co-faq">Quick <span class="serif">answers.</span></h2></div>
    <div class="faq">
      {faq}
    </div>
  </div>
</section>
''')
        out[slug] = page
    return out


def html_sitemap(all_paths):
    groups = {}
    for path, title in all_paths:
        k = path.strip("/").split("/")[0] if "/" in path.strip("/") else "Main"
        groups.setdefault(k, []).append((path, title))
    names = {"Main": "Main pages", "features": "Features", "numbers": "Numbers", "help": "Help centre", "blog": "Blog", "for": "Teams", "vs": "Comparisons", "industries": "Industries", "solutions": "Solutions"}
    body = '<div class="ftl">' + "".join(
        f'<section class="ftl-group reveal"><header><h2>{names.get(k, k.title())}</h2></header><ul>' + "".join(f'<li><a href="{p}"><b>{esc(t)}</b></a></li>' for p, t in sorted(v, key=lambda x: x[0])) + "</ul></section>"
        for k, v in groups.items()) + "</div>"
    return simple("sitemap", "Sitemap", "Every page on nethertech.io: features, numbers, teams, comparisons, help centre, blog and policies.", "Sitemap", "Sitemap",
                  'Every page, <span class="serif grad-text">one list.</span>', "Lost? Here's everything on nethertech.io.", f'<section class="section" style="padding-top:20px"><div class="container">{body}</div></section>',
                  [("Home →", "/"), ("Help centre", "/help/")], ["Sitemap"])


if __name__ == "__main__":
    (PAGES / "features").mkdir(exist_ok=True)
    (PAGES / "numbers").mkdir(exist_ok=True)
    for slug, d in FEAT.items():
        (PAGES / f"features/{slug}.html").write_text(detail("features", slug, d))
    for slug, d in NUM.items():
        (PAGES / f"numbers/{slug}.html").write_text(detail("numbers", slug, d))
    for slug, content in company_pages().items():
        (PAGES / f"{slug}.html").write_text(content)
    # HTML sitemap from every page's meta
    import re
    paths = []
    for f in sorted(PAGES.rglob("*.html")):
        if f.name in ("404.html", "sitemap.html"):
            continue
        m = re.search(r'<!--meta (\{.*?\}) -->', f.read_text(), re.S)
        if not m:
            continue
        mm = json.loads(m.group(1))
        paths.append((mm.get("path", "/"), mm.get("crumb") or mm.get("title", "").split(" | ")[0] or "Home"))
    (PAGES / "sitemap.html").write_text(html_sitemap(paths))
    print(len(FEAT), "feature pages,", len(NUM), "number pages, company pages + sitemap,", len(paths), "pages listed")
