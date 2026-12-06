"""Homepage 'The Good Stuff' visuals (brief: Remove_the_drop_shadow_of_this_box.docx, 6 Dec 2026)
 01 Business Phone  -> 3D MacBook, desktop call notifications popping in (12 s loop)
 02 Business SMS    -> 3D iPhone 14 (true proportions), SMS + MMS sending and receiving (12 s loop)
 03 Call Flows      -> the same MacBook + iPhone call-flow animation as the /call-flows-ivr hero
 04 V2 AI Lead Agent-> new section: 3D robot, 7 lead sources, 5 automation actions, status pill (15 s loop)
Static site: plain HTML + CSS keyframes + SVG (no framework / no new dependencies)."""
import sys, pathlib, re
sys.path.insert(0, "/home/claude/tools")
import devpages as dp
import mbk

ROOT = pathlib.Path("/home/claude/netherteach-marketing")
box, X, Y, pc, Anim, top, nav, CUR = dp.box, dp.X, dp.Y, dp.pc, dp.Anim, dp.top, dp.nav, dp.CUR_SVG
END = dp.END

# ------------------------------------------------------------------ device shells (solo)
def mac_solo(screen, label):
    full = dp.shell(screen, "", label)
    a = full.index('          <div class="mbp">'); b = full.index('        </div>\n      </div>\n    </div>', a)
    full = full[:a] + full[b:]
    return full.replace('class="mbk-wrap reveal" data-delay="1"', 'class="mbk-wrap mbk-wrap--solo"').replace('<div class="mbk" ', '<div class="mbk mbk--solo" ')

def phone_solo(phone_screen, label):
    return f'''<div class="iph" role="img" aria-label="{label}">
      <div class="iph__stage">
        <div class="mbp mbp--solo">
          <div class="mbp__back"></div>
          <div class="mbp__side mbp__side--l"><i class="b1"></i><i class="b2"></i><i class="b3"></i></div>
          <div class="mbp__side mbp__side--r"><i class="b4"></i></div>
          <div class="mbp__cap mbp__cap--t"></div><div class="mbp__cap mbp__cap--b"></div>
          <div class="mbp__face"><div class="mbp__glass"><div class="mp-screen">
            <div class="mp-status"><b>9:41</b><span><i></i><i></i><i></i></span></div><span class="mp-island mp-island--notch"></span>
            {phone_screen}
            <span class="mp-bar"></span>
          </div></div><span class="mbp__shine"></span></div>
        </div>
        <span class="iph__floor"></span>
      </div>
    </div>'''

# ------------------------------------------------------------------ 01 Business Phone (MacBook + notifications)
def card_phone():
    a = Anim("hn")
    kpis = [("Answered today", "47"), ("Missed", "0"), ("In queue", "2"), ("Avg. answer", "6s")]
    kpi = "".join(f'<div class="hn-kpi" style="{box(205 + i*196, 78, 182, 92)}"><span>{k}</span><b>{v}</b></div>' for i, (k, v) in enumerate(kpis))
    live = [("Meera · 105", "Support queue · 03:12", "in"), ("Dev · 103", "Outgoing · Acme Supplies · 01:47", "out"), ("Front desk · 100", "Internal · 00:21", "int")]
    rows = "".join(f'<div class="hn-row" style="{box(221, 236 + i*62, 520, 54)}"><i class="bp-ic bp-ic--{c}">{"↙↗⇄"[i]}</i><span><b>{n}</b><small>{s}</small></span><em class="hn-on">● On a call</em></div>' for i, (n, s, c) in enumerate(live))
    notes = [
        ("hn-n2", 3.7, "Voicemail · Support", "New voicemail from +1 (646) 555-0123. Sent to your email.", "✉", "#a855f7", 0),
        ("hn-n3", 5.3, "Ring group · Sales", "Sara picked up Acme Supplies in 4 seconds.", "☎", "#2fbf7d", 1),
        ("hn-n4", 6.9, "Call transferred", "Rohan Kapoor → Sara · Ext 102", "⇄", "#e9029b", 2),
    ]
    nh = "".join(f'<div class="hn-note" style="{box(612, 22 + slot*96, 372, 86)};{a.show(k[3:], t)}"><i style="background:{c}">{ic}</i><span><b>{ttl}</b><small>{txt}</small></span><em>now</em></div>'
                 for k, t, ttl, txt, ic, c, slot in notes)
    screen = f'''<div class="mk-screen hn-screen">
      {top("Dashboard", '<span class="dv-avail">● Available</span><span class="dv-user"><i>PB</i>Priyanka Boral · 101</span>')}
      {nav("Calls")}
      <div class="mk-canvas dv-plain"></div>
      {kpi}
      <div class="dv-card" style="{box(205, 186, 552, 230)}"><span class="dv-card__h">Live right now</span></div>
      {rows}
      <div class="dv-card" style="{box(205, 432, 552, 172)}"><span class="dv-card__h">Your numbers</span></div>
      <div class="hn-num" style="{box(221, 480, 520, 50)}"><b>Main line</b><span>+1 (415) 555-0188 · Call flow: Business hours</span></div>
      <div class="hn-num" style="{box(221, 538, 520, 50)}"><b>India line</b><span>+91 22 xxxx 4410 · Call flow: Sales menu</span></div>
      <div class="hn-ring" style="{box(612, 22, 372, 132)};{a.show('ring', .8, 2.65)}">
        <div class="hn-ring__top"><i class="hn-ring__ic">✆</i><span><b>Incoming call · Sales</b><small>Rohan from Kapoor Traders · +1 (415) 555-0188</small></span></div>
        <div class="hn-ring__btns"><span class="no">Decline</span><span class="yes" style="{a.press('ans', 2.4)}">Answer</span></div>
      </div>
      <div class="hn-call" style="{box(772, 430, 212, 174)};{a.show('call', 2.75, 8.6)}">
        <span class="hn-call__k">● On call · Sales</span><b>Rohan Kapoor</b><small>Kapoor Traders</small>
        <span class="wave">{"<i></i>"*12}</span>
        <span class="hn-call__ctl"><i>Mute</i><i>Hold</i><i style="{a.press('xf', 6.5)}">Transfer</i></span>
      </div>
      <span class="hn-logged" style="{box(772, 566, 212, 38)};{a.show('logged', 8.7)}">✓ Call logged · 2:14</span>
      {nh}
      <span class="mk-cursor" style="{a.cursor([(0,400,560,0),(2.1,930,118,0),(2.4,930,118,1),(2.55,930,118,0),(6.2,900,575,0),(6.5,900,575,1),(6.65,900,575,0),(9.8,900,575,0),(10.9,400,560,0),(12,400,560,0)])}">{CUR}<em>Priyanka · admin</em></span>
    </div>'''
    label = ("Animation: a NetherTech dashboard on a laptop. An incoming call notification pops up, Priyanka answers it, "
             "then notifications arrive for a new voicemail, a ring group pickup and a call transfer.")
    return mac_solo(screen, label), a.css

# ------------------------------------------------------------------ 02 Business SMS (iPhone 14 solo)
def card_sms():
    a = Anim("hs")
    phone = f'''<div class="hs">
        <div class="hs__head"><span class="hs__back">‹</span><span class="hs__av">KT</span><b>Kapoor Traders</b><small>Business · Text message</small></div>
        <div class="hs__thread">
          <span class="hs__day">Today 9:41</span>
          <div class="hs__in" style="{a.show('in1', 2.2)}">Hi Rohan, your order #2041 is packed and ships today. Reply STOP to opt out.</div>
          <div class="hs__out" style="{a.show('out1', 4.55)}">Can I see it? 👀<small>Delivered</small></div>
          <span class="hs__typing" style="{a.show('typ', 5.5, 6.55)}"><i></i><i></i><i></i></span>
          <div class="hs__mms" style="{a.show('in2', 6.6)}"><span class="hs__pic"><span></span></span>Here you go, packed with love 💜<small>MMS</small></div>
          <div class="hs__out" style="{a.show('out2', 9.15)}">Perfect, thank you!! 🙌<small>Read 9:42</small></div>
        </div>
        <div class="hs__bar"><span class="hs__ph" style="{a.hide('ph', 3.1)}">Text message</span>
          <span class="hs__type" style="{a.type('t1', 3.15, 4.2, 14)}">Can I see it? 👀</span>
          <i style="{a.press('send1', 4.4)}">↑</i></div>
        <div class="hs__bar hs__bar--2" style="{a.show('bar2', 4.5, rise=False)}"><span class="hs__ph" style="{a.hide('ph2', 7.8)}">Text message</span>
          <span class="hs__ph hs__ph--b" style="{a.show('ph2b', 9.05, rise=False)}">Text message</span>
          <span class="hs__type" style="{a.hide('t2w', 9.05)}"><span style="{a.type('t2', 7.85, 8.85, 22)}">Perfect, thank you!! 🙌</span></span>
          <i style="{a.press('send2', 9.0)}">↑</i></div>
      </div>
      <div class="hs__note" style="{a.show('note', .7, 2.1)}"><span class="mp-logo"></span><span><b>Kapoor Traders</b><small>Hi Rohan, your order #2041 is packed…</small></span><em>now</em></div>'''
    label = ("Animation: an iPhone receives a text from Kapoor Traders about order 2041, the customer replies, "
             "a picture message of the packed order arrives, and the customer sends a thank-you reply.")
    return phone_solo(phone, label), a.css

# ------------------------------------------------------------------ 04 AI Lead Agent (V2, planned)
T4, END4 = 15.0, 14.2
def p4(t): return f"{max(0, min(t, T4))/T4*100:.2f}%"
ag_css = []
def ag_show(name, on, off=END4, rise=True):
    a, b, c, d = p4(on), p4(on + .35), p4(off), p4(off + .4)
    t0 = "transform:translateY(10%) scale(.96);" if rise else ""
    ag_css.append(f"@keyframes ag-{name}{{0%,{a}{{opacity:0;{t0}}}{b},{c}{{opacity:1;transform:none}}{d},100%{{opacity:0;transform:none}}}}")
    return f"animation-name:ag-{name}"
def ag_hide(name, at, back=END4):
    a, b, c, d = p4(at), p4(at + .3), p4(back), p4(back + .4)
    ag_css.append(f"@keyframes ag-{name}{{0%,{a}{{opacity:1}}{b},{c}{{opacity:0}}{d},100%{{opacity:1}}}}")
    return f"animation-name:ag-{name}"
def ag_glow(name, at, hold=1.0):
    a, b, c, d = p4(at - .2), p4(at), p4(at + hold), p4(at + hold + .5)
    ag_css.append(f"@keyframes ag-{name}{{0%,{a}{{opacity:0}}{b},{c}{{opacity:1}}{d},100%{{opacity:0}}}}")
    return f"animation-name:ag-{name}"

ICON = {
 "voice": '<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/>',
 "wa": '<path d="M3.5 20.5l1.3-4.2A8.6 8.6 0 1 1 8 19.4z"/><path d="M9 8.6c.3 2.4 2.2 4.6 4.8 5.6l1.3-1.2 1.9.9-.5 1.8c-3.6.4-7.9-3.3-8.5-7.6l1.7-.6.9 1.9z" fill="currentColor" stroke="none"/>',
 "sms": '<path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/><path d="M8 10h.01M12 10h.01M16 10h.01"/>',
 "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
 "form": '<rect x="4" y="3" width="16" height="18" rx="2"/><path d="M8 8h8M8 12h8M8 16h4"/>',
 "gads": '<path d="M4 18l6-12"/><path d="M14 6l6 12"/><circle cx="6" cy="18" r="2.2" fill="currentColor"/>',
 "meta": '<path d="M2.5 15.5c0-4.5 2.2-8 4.6-8 3 0 5 8 9.8 8 2.2 0 4.6-1.5 4.6-4.6 0-2.4-1.4-3.4-2.7-3.4-3.5 0-5.6 8-9.6 8-2.2 0-6.7-.5-6.7 0z"/>',
 "target": '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1.5" fill="currentColor"/>',
 "cal": '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4M8 14h3M13 17h3"/>',
 "chat": '<path d="M21 14a2 2 0 0 1-2 2H8l-5 4V6a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/><path d="M7 9h10M7 12h6"/>',
 "crm": '<path d="M12 3l9 5-9 5-9-5z"/><path d="M3 13l9 5 9-5"/><path d="M3 17.5l9 5 9-5" opacity=".5"/>',
 "conv": '<path d="M4 20V14M10 20V9M16 20v-7M22 20V4"/>',
}
def ic(k): return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICON[k]}</svg>'

SOURCES = [("voice", "Voice Calls", "Missed call → captured", "#6a03fa"), ("wa", "WhatsApp", "\"Is the demo free?\"", "#1fae5b"),
           ("sms", "SMS", "\"PRICING\" to your number", "#2f7cf6"), ("mail", "Email", "RFP: 25-seat setup", "#8b5cf6"),
           ("form", "Website Forms", "Contact form · 12 users", "#0ea5e9"), ("gads", "Google Ads", "Lead form · Search", "#f59e0b"),
           ("meta", "Meta Ads", "Instant form · Reels", "#3b82f6")]
ACTIONS = [("target", "Capture & Qualify Leads", "Understands inquiries. Filters and scores prospects.", "Completed"),
           ("cal", "Schedule Calls & Demos", "Finds a good time and books it.", "Completed"),
           ("chat", "Smart Follow-ups", "Personal WhatsApp, SMS and email messages.", "Completed"),
           ("crm", "Update CRM", "Logs calls, notes and lead status.", "Synced"),
           ("conv", "Nurture & Convert", "Keeps the chat going until it's a yes.", "Completed")]

# stage grid 1200 x 660 units
def SX(v): return f"{v/12:.3f}%"
def SY(v): return f"{v/6.6:.3f}%"
BOT = (600, 300)

def card_agent():
    src_y = [118 + i*64 for i in range(7)]          # widget top; height 54
    act_y = [118 + i*86 for i in range(5)]          # widget top; height 74
    srcs = ""
    for i, ((k, name, msg, col), y) in enumerate(zip(SOURCES, src_y)):
        t = .25 + i * .24
        srcs += (f'<div class="ag-src" style="--x:{SX(40)};--y:{SY(y)};--c:{col};--d:{-i*.7:.1f}s">'
                 f'<span class="ag-src__ic">{ic(k)}</span><span class="ag-src__t"><b>{name}</b><small style="{ag_show(f"m{i}", t, END4, rise=False)}">{msg}</small></span>'
                 f'<em class="ag-new" style="{ag_show(f"n{i}", t, 4.2)}">New lead</em><i class="ag-hit" style="{ag_glow(f"h{i}", t, .9)}"></i></div>')
    acts = ""
    for i, ((k, name, desc, done), y) in enumerate(zip(ACTIONS, act_y)):
        on = 6.2 + i * 1.25
        acts += (f'<div class="ag-act" style="--x:{SX(826)};--y:{SY(y)}">'
                 f'<i class="ag-act__glow" style="{ag_glow(f"ag{i}", on, 1.0)}"></i>'
                 f'<span class="ag-act__ic">{ic(k)}</span><span class="ag-act__t"><b>{name}</b><small>{desc}</small></span>'
                 f'<span class="ag-st"><em class="ag-st__p" style="{ag_show(f"p{i}", on, on + .9, rise=False)}"><i></i>Processing</em>'
                 f'<em class="ag-st__d" style="{ag_show(f"d{i}", on + .9, rise=False)}">✓ {done}</em></span></div>')
    # SVG wires + particles
    wires, parts = "", ""
    for i, y in enumerate(src_y):
        y0 = y + 27; d = f"M318 {y0} C 420 {y0}, 430 {BOT[1]+10}, 512 {BOT[1]+10}"
        wires += f'<path class="ag-wire" d="{d}"/>'
        s, e = (2.0 + i * .2) / T4, (3.25 + i * .2) / T4
        parts += (f'<circle class="ag-dot" r="5"><animateMotion dur="{T4}s" repeatCount="indefinite" calcMode="linear" keyTimes="0;{s:.4f};{e:.4f};1" keyPoints="0;0;1;1" path="{d}"/>'
                  f'<animate attributeName="opacity" dur="{T4}s" repeatCount="indefinite" calcMode="discrete" keyTimes="0;{s:.4f};{e:.4f}" values="0;1;0"/></circle>')
    for i, y in enumerate(act_y):
        y1 = y + 37; d = f"M690 {BOT[1]+10} C 760 {BOT[1]+10}, 760 {y1}, 822 {y1}"
        wires += f'<path class="ag-wire ag-wire--out" d="{d}"/>'
        on = 6.2 + i * 1.25; s, e = (on - .55) / T4, (on - .02) / T4
        parts += (f'<circle class="ag-dot ag-dot--out" r="5"><animateMotion dur="{T4}s" repeatCount="indefinite" calcMode="linear" keyTimes="0;{s:.4f};{e:.4f};1" keyPoints="0;0;1;1" path="{d}"/>'
                  f'<animate attributeName="opacity" dur="{T4}s" repeatCount="indefinite" calcMode="discrete" keyTimes="0;{s:.4f};{e:.4f}" values="0;1;0"/></circle>')
    svg = (f'<svg class="ag-svg" viewBox="0 0 1200 660" preserveAspectRatio="none" aria-hidden="true">'
           f'<defs><linearGradient id="ag-wg" x1="0" x2="1"><stop offset="0" stop-color="#8b5cf6" stop-opacity=".15"/><stop offset="1" stop-color="#22d3ee" stop-opacity=".9"/></linearGradient>'
           f'<linearGradient id="ag-wg2" x1="0" x2="1"><stop offset="0" stop-color="#22d3ee" stop-opacity=".9"/><stop offset="1" stop-color="#8b5cf6" stop-opacity=".2"/></linearGradient></defs>'
           f'{wires}{parts}</svg>')

    bot = f'''<div class="ag-bot" style="--x:{SX(445)};--y:{SY(86)}">
        <span class="ag-halo"></span>
        <span class="ag-ring ag-ring--1"></span><span class="ag-ring ag-ring--2"></span>
        <div class="ag-bot__float">
          <svg class="ag-robot" viewBox="0 0 300 330" aria-hidden="true">
            <defs>
              <radialGradient id="ag-white" cx="35%" cy="25%" r="85%"><stop offset="0" stop-color="#ffffff"/><stop offset=".55" stop-color="#eef0fb"/><stop offset="1" stop-color="#b9bde0"/></radialGradient>
              <linearGradient id="ag-visor" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a1d5e"/><stop offset=".6" stop-color="#0d0824"/><stop offset="1" stop-color="#05030f"/></linearGradient>
              <radialGradient id="ag-pod" cx="40%" cy="35%" r="70%"><stop offset="0" stop-color="#5b5f80"/><stop offset="1" stop-color="#1d1f33"/></radialGradient>
              <filter id="ag-eyeglow" x="-50%" y="-80%" width="200%" height="260%"><feGaussianBlur stdDeviation="3.2" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
              <clipPath id="ag-visorclip"><rect x="74" y="70" width="152" height="94" rx="42"/></clipPath>
            </defs>
            <g class="ag-ant"><path d="M96 52 L82 16" stroke="#cfd2ec" stroke-width="7" stroke-linecap="round"/><circle cx="80" cy="12" r="9" fill="#c4b5fd"/><circle cx="80" cy="12" r="4.5" fill="#fff"/></g>
            <g class="ag-ant ag-ant--r"><path d="M204 52 L218 16" stroke="#cfd2ec" stroke-width="7" stroke-linecap="round"/><circle cx="220" cy="12" r="9" fill="#67e8f9"/><circle cx="220" cy="12" r="4.5" fill="#fff"/></g>
            <ellipse cx="150" cy="306" rx="70" ry="10" fill="#6a03fa" opacity=".18"/>
            <path d="M104 214 Q150 196 196 214 L208 276 Q150 312 92 276 Z" fill="url(#ag-white)"/>
            <path d="M112 222 Q150 208 188 222" stroke="#fff" stroke-width="5" stroke-linecap="round" fill="none" opacity=".9"/>
            <ellipse cx="86" cy="238" rx="15" ry="26" fill="url(#ag-white)" transform="rotate(14 86 238)"/>
            <ellipse cx="214" cy="238" rx="15" ry="26" fill="url(#ag-white)" transform="rotate(-14 214 238)"/>
            <circle cx="150" cy="250" r="23" fill="#0d0824"/>
            <image href="/assets/img/mark-192.png?v={{{{site.version}}}}" x="133" y="233" width="34" height="34"/>
            <rect x="128" y="190" width="44" height="18" rx="8" fill="#2b2d45"/>
            <rect x="44" y="34" width="212" height="164" rx="74" fill="url(#ag-white)"/>
            <path d="M80 54 Q150 30 222 56" stroke="#fff" stroke-width="7" stroke-linecap="round" fill="none" opacity=".85"/>
            <circle cx="46" cy="116" r="27" fill="url(#ag-pod)"/><circle cx="46" cy="116" r="16" fill="none" stroke="#22d3ee" stroke-width="4" class="ag-podring"/>
            <circle cx="254" cy="116" r="27" fill="url(#ag-pod)"/><circle cx="254" cy="116" r="16" fill="none" stroke="#a78bfa" stroke-width="4" class="ag-podring ag-podring--r"/>
            <rect x="74" y="70" width="152" height="94" rx="42" fill="url(#ag-visor)"/>
            <g clip-path="url(#ag-visorclip)">
              <path d="M84 84 Q120 70 176 76 L96 160 Q78 140 84 84Z" fill="#fff" opacity=".07"/>
              <g class="ag-eyes ag-eyes--happy" filter="url(#ag-eyeglow)" style="{ag_hide('eh', 4.0, 6.1)}">
                <path class="ag-eye" d="M104 124 Q122 100 140 124" stroke="#c4f1ff" stroke-width="9" stroke-linecap="round" fill="none"/>
                <path class="ag-eye" d="M160 124 Q178 100 196 124" stroke="#e3d4ff" stroke-width="9" stroke-linecap="round" fill="none"/>
              </g>
              <g class="ag-eyes ag-eyes--scan" filter="url(#ag-eyeglow)" style="{ag_show('es', 4.0, 6.1, rise=False)}">
                <rect x="104" y="106" width="34" height="18" rx="9" fill="#67e8f9"/><rect x="162" y="106" width="34" height="18" rx="9" fill="#67e8f9"/>
                <rect class="ag-scanbar" x="74" y="108" width="152" height="3" fill="#a5f3fc" opacity=".8"/>
              </g>
            </g>
          </svg>
          <span class="ag-scan" style="{ag_show('scan', 4.0, 6.1, rise=False)}"></span>
        </div>
        <span class="ag-plat"><i></i><i></i></span>
      </div>'''
    parts_fx = "".join(f'<i class="ag-p" style="--x:{(13 + i*9.3)%88+4:.1f}%;--s:{.6 + (i%4)*.25:.2f};--d:{-i*1.7:.1f}s;--t:{9 + (i%5)*2}s"></i>' for i in range(12))
    stage = f'''<div class="ag" role="img" aria-label="Animated preview of the planned NetherTech V2 AI Lead Agent: leads arrive from voice calls, WhatsApp, SMS, email, website forms, Google Ads and Meta Ads; the AI bot scans each lead, then qualifies it, schedules a call, sends follow-ups, updates the CRM and nurtures it to a sale.">
      <div class="ag__bg"><span class="ag__light ag__light--1"></span><span class="ag__light ag__light--2"></span>{parts_fx}</div>
      <div class="ag__grid">
        <p class="ag-h ag-h--l" style="--x:{SX(40)};--y:{SY(34)}">All your leads, <span>in one place</span></p>
        <p class="ag-h ag-h--r" style="--x:{SX(826)};--y:{SY(34)}">AI handles <span>the rest</span></p>
        <span class="ag-badge" style="--x:{SX(440)};--y:{SY(30)}">V2 preview · planned for June 2027</span>
        {svg}
        <div class="ag-srcs">{srcs}</div>
        {bot}
        <div class="ag-proc" style="--x:{SX(470)};--y:{SY(470)}">
          <span class="ag-proc__p" style="{ag_show('proc', 4.0, 6.1)}"><i></i>Scanning new lead…</span>
          <span class="ag-proc__q" style="{ag_show('qual', 6.1, END4)}"><b>Lead qualified</b> · Website form · 12 users · score 92</span>
        </div>
        <div class="ag-acts">{acts}</div>
        <div class="ag-status" style="--x:{SX(330)};--y:{SY(560)}">
          <span class="ag-status__live"><i></i>Live</span>
          <b>YOUR 24/7 AI SALES AGENT</b>
          <span class="ag-status__wave">{"<i></i>"*12}</span>
          <span class="ag-status__auto"><span style="{ag_hide('auto0', 12.4)}">Autopilot · on</span><span class="ag-status__done" style="{ag_show('auto1', 12.4, END4, rise=False)}">✓ Workflow complete</span></span>
        </div>
      </div>
    </div>'''
    return stage

# ------------------------------------------------------------------ CSS
CSS = r'''
/* ===== The Good Stuff: device visuals + AI Lead Agent (brief 6 Dec 2026) ===== */
.gs-visual--dev { padding: 0; background: none; border: 0; box-shadow: none; overflow: visible; }
.mbk-wrap--solo { position: relative; }
.mbk--solo { aspect-ratio: 100 / 80; }
.mbk--solo .mbk__scene { font-size: 1.12cqw; }
.mbk--solo .mbk__device { left: 10.5em; top: 5em; }
@media (max-width: 680px) { .mbk--solo .mbk__scene { font-size: 1.05cqw; } .mbk--solo .mbk__device { left: 14em; } }
/* iPhone 14 on its own: 71.5 x 146.7 x 7.8 mm */
.iph { container-type: inline-size; position: relative; aspect-ratio: 100 / 92; }
.iph__stage { position: absolute; inset: 0; font-size: 2.28cqw; perspective: 120em; perspective-origin: 50% 30%; }
.mbp--solo { --PW: 17em; --PH: 34.88em; --PT: 1.85em; left: calc(50% - 8.5em); top: 2.2em; transform: rotateY(-22deg) rotateX(8deg) rotateZ(2deg); animation: iph-float 7s ease-in-out infinite; }
@keyframes iph-float { 50% { transform: rotateY(-15deg) rotateX(7deg) rotateZ(1.2deg) translateY(-.7em); } }
.mbp--solo .mbp__face { border-radius: 2.45em; padding: .32em; }
.mbp--solo .mbp__glass { border-radius: 2.15em; padding: .62em; }
.mbp--solo .mbp__back, .mbp--solo .mbp__shine { border-radius: 2.45em; }
.mbp--solo .mbp__side, .mbp--solo .mbp__cap { --edge: 2.3em; }
.mbp--solo .mbp__side { top: 2.3em; bottom: 2.3em; } .mbp--solo .mbp__cap { left: 2.3em; right: 2.3em; }
.mbp--solo .mbp__side .b1 { top: 4.6em; height: 1.5em; } .mbp--solo .mbp__side .b2 { top: 7.6em; height: 3.2em; } .mbp--solo .mbp__side .b3 { top: 11.6em; height: 3.2em; } .mbp--solo .mbp__side .b4 { top: 8.6em; height: 5em; }
.mbp--solo .mp-screen { border-radius: 1.6em; }
.mp-island--notch { top: 0; width: 44cqw; height: 8.6cqw; margin-left: -22cqw; border-radius: 0 0 5cqw 5cqw; }
.iph__floor { position: absolute; left: 30%; right: 26%; bottom: 3%; height: 7%; border-radius: 50%; background: radial-gradient(closest-side, rgba(20,8,60,.5), transparent); filter: blur(10px); }
[data-theme="light"] .iph__floor { background: radial-gradient(closest-side, rgba(58,3,181,.25), transparent); }

/* 01 notifications on the laptop */
.hn-kpi { z-index: 2; display: flex; flex-direction: column; justify-content: center; gap: .4cqw; padding: 0 1.6cqw; border-radius: 6px; background: var(--s-card); border: 1px solid var(--s-line); }
.hn-kpi span { font-size: 1.1cqw; color: var(--s-mut); } .hn-kpi b { font-size: 2.6cqw; font-weight: 800; letter-spacing: -.02em; }
.hn-row { z-index: 2; display: flex; align-items: center; gap: 1.2cqw; padding: 0 .8cqw; border-bottom: 1px solid var(--s-line); }
.hn-row span { flex: 1; min-width: 0; } .hn-row b { display: block; font-size: 1.35cqw; } .hn-row small { display: block; margin-top: .3cqw; font-size: 1.05cqw; color: var(--s-mut); }
.hn-on { font-style: normal; font-size: 1.05cqw; font-weight: 700; color: #2fbf7d; }
.hn-num { z-index: 2; display: flex; align-items: center; justify-content: space-between; padding: 0 1.2cqw; border-radius: 5px; background: var(--s-bg); border: 1px solid var(--s-line); font-size: 1.2cqw; }
.hn-num span { color: var(--s-mut); }
.hn-note, .hn-ring { z-index: 6; border-radius: 5px; background: rgba(36,28,66,.86); color: #fff; border: 1px solid rgba(255,255,255,.14); box-shadow: 0 1.8cqw 3.6cqw -1.2cqw rgba(0,0,0,.6); backdrop-filter: blur(10px); -webkit-backdrop-filter: blur(10px); }
[data-theme="light"] .hn-note, [data-theme="light"] .hn-ring { background: rgba(255,255,255,.92); color: #120b2e; border-color: rgba(18,11,46,.1); box-shadow: 0 1.8cqw 3.6cqw -1.2cqw rgba(58,3,181,.35); }
.hn-note { display: flex; align-items: center; gap: 1.2cqw; padding: 0 1.4cqw; }
.hn-note > i { width: 3.6cqw; height: 3.6cqw; flex: none; display: grid; place-items: center; border-radius: 5px; font-style: normal; font-size: 1.6cqw; color: #fff; }
.hn-note span { flex: 1; min-width: 0; } .hn-note b, .hn-ring b { display: block; font-size: 1.35cqw; } .hn-note small, .hn-ring small { display: block; margin-top: .3cqw; font-size: 1.1cqw; line-height: 1.35; opacity: .75; }
.hn-note em { align-self: flex-start; margin-top: 1.4cqw; font-style: normal; font-size: 1cqw; opacity: .6; }
.hn-ring { padding: 1.4cqw; }
.hn-ring__top { display: flex; align-items: center; gap: 1.2cqw; }
.hn-ring__ic { position: relative; width: 4cqw; height: 4cqw; flex: none; display: grid; place-items: center; border-radius: 50%; font-style: normal; font-size: 1.8cqw; color: #fff; background: #1e8e5a; animation: hn-shake 1s ease-in-out infinite; }
@keyframes hn-shake { 0%, 100% { transform: rotate(0); } 10%, 30% { transform: rotate(-14deg); } 20%, 40% { transform: rotate(14deg); } 50% { transform: rotate(0); } }
.hn-ring__btns { display: grid; grid-template-columns: 1fr 1fr; gap: .8cqw; margin-top: 1.3cqw; }
.hn-ring__btns span { padding: .9cqw 0; border-radius: 4px; text-align: center; font-size: 1.2cqw; font-weight: 800; color: #fff; }
.hn-ring__btns .no { background: #e5304d; } .hn-ring__btns .yes { background: #1e8e5a; }
.hn-call { z-index: 4; display: flex; flex-direction: column; padding: 1.4cqw; border-radius: 6px; color: #fff; background: radial-gradient(120% 90% at 50% 0%, #6a03fa 0%, #2a0a5e 55%, #0b0620 100%); }
.hn-call__k { font-size: 1.05cqw; font-weight: 700; letter-spacing: .06em; text-transform: uppercase; color: #4ade80; }
.hn-call b { margin-top: .8cqw; font-size: 1.6cqw; } .hn-call small { font-size: 1.1cqw; color: #cfc4ee; }
.hn-call .wave { height: 2.4cqw; margin: .9cqw 0 0; gap: .3cqw; justify-content: flex-start; } .hn-call .wave i { width: .35cqw; }
.hn-call__ctl { display: grid; grid-template-columns: repeat(3, 1fr); gap: .5cqw; margin-top: auto; }
.hn-call__ctl i { padding: .7cqw 0; border-radius: 4px; text-align: center; font-style: normal; font-size: 1cqw; font-weight: 700; background: rgba(255,255,255,.14); }
.hn-logged { z-index: 5; display: grid; place-items: center; border-radius: 5px; font-size: 1.15cqw; font-weight: 800; color: #2fbf7d; background: rgba(30,142,90,.16); border: 1px solid rgba(47,191,125,.35); }

/* 02 iPhone messages */
.hs { position: absolute; inset: 0; display: flex; flex-direction: column; padding-top: 13cqw; }
.hs__head { position: relative; display: grid; justify-items: center; gap: .8cqw; padding: 0 6cqw 3cqw; border-bottom: 1px solid var(--p-line); text-align: center; }
.hs__back { position: absolute; left: 4cqw; top: 2cqw; font-size: 9cqw; line-height: 1; color: #8b5cf6; }
.hs__av { width: 12cqw; height: 12cqw; border-radius: 50%; display: grid; place-items: center; font-size: 4cqw; font-weight: 800; color: #fff; background: linear-gradient(135deg,#6a03fa,#e9029b); }
.hs__head b { font-size: 4.3cqw; } .hs__head small { font-size: 3cqw; color: var(--p-mut); }
.hs__thread { flex: 1; display: flex; flex-direction: column; gap: 2.2cqw; padding: 3cqw 4.4cqw; }
.hs__day { align-self: center; font-size: 2.9cqw; color: var(--p-mut); }
.hs__in, .hs__mms { align-self: flex-start; max-width: 80%; padding: 2.6cqw 3.4cqw; border-radius: 4cqw 4cqw 4cqw 1.2cqw; font-size: 3.6cqw; line-height: 1.38; background: var(--p-card); border: 1px solid var(--p-line); }
.hs__out { align-self: flex-end; max-width: 78%; padding: 2.6cqw 3.4cqw; border-radius: 4cqw 4cqw 1.2cqw 4cqw; font-size: 3.6cqw; line-height: 1.38; color: #fff; background: linear-gradient(110deg,#6a03fa,#b0058f); }
.hs__out small, .hs__mms small { display: block; margin-top: .8cqw; font-size: 2.5cqw; opacity: .7; text-align: right; }
.hs__mms small { text-align: left; }
.hs__pic { display: block; width: 48cqw; aspect-ratio: 4 / 3; margin-bottom: 2cqw; border-radius: 2.6cqw; position: relative; overflow: hidden; background: linear-gradient(140deg,#2a0a6e 0%,#6a03fa 45%,#e9029b 100%); }
.hs__pic span { position: absolute; left: 14%; right: 14%; bottom: 16%; height: 46%; border-radius: 1.6cqw; background: rgba(255,255,255,.9); }
.hs__pic span::after { content: "#2041 · PACKED"; position: absolute; inset: 0; display: grid; place-items: center; font-size: 2.8cqw; font-weight: 800; letter-spacing: .05em; color: #3a03b5; }
.hs__typing { align-self: flex-start; display: inline-flex; gap: 1.2cqw; padding: 3cqw 3.6cqw; border-radius: 4cqw; background: var(--p-card); border: 1px solid var(--p-line); }
.hs__typing i { width: 1.7cqw; height: 1.7cqw; border-radius: 50%; background: var(--p-mut); animation: sv-dot 1.2s ease-in-out infinite; }
.hs__typing i:nth-child(2) { animation-delay: .15s; } .hs__typing i:nth-child(3) { animation-delay: .3s; }
.hs__bar { position: absolute; left: 4cqw; right: 4cqw; bottom: 7cqw; display: flex; align-items: center; gap: 2cqw; padding: 1.8cqw 1.8cqw 1.8cqw 4cqw; border-radius: 6cqw; border: 1px solid var(--p-line); background: var(--p-bg); font-size: 3.4cqw; }
.hs__bar > span { flex: 1; min-width: 0; white-space: nowrap; overflow: hidden; } .hs__bar .hs__ph { color: var(--p-mut); }
.hs__bar .hs__type { position: absolute; left: 4cqw; right: 12cqw; }
.hs__bar i { width: 6.6cqw; height: 6.6cqw; flex: none; border-radius: 50%; display: grid; place-items: center; font-style: normal; font-weight: 800; color: #fff; background: linear-gradient(135deg,#6a03fa,#e9029b); }
.hs__bar--2 { z-index: 2; }
.hs__note { position: absolute; left: 3cqw; right: 3cqw; top: 13cqw; z-index: 6; display: flex; align-items: center; gap: 2.4cqw; padding: 2.8cqw 3.2cqw; border-radius: 4.5cqw; color: #120b2e; background: rgba(255,255,255,.94); box-shadow: 0 3cqw 6cqw -2cqw rgba(0,0,0,.5); }
.hs__note span:nth-child(2) { flex: 1; min-width: 0; } .hs__note b { display: block; font-size: 3.6cqw; } .hs__note small { display: block; font-size: 3cqw; color: #5f5b73; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.hs__note .mp-logo { width: 7.6cqw; height: 7.6cqw; border-radius: 2cqw; flex: none; } .hs__note em { font-style: normal; font-size: 2.8cqw; color: #5f5b73; }
.iph [style*="animation-name"] { animation-duration: 12s; animation-iteration-count: infinite; animation-fill-mode: both; animation-timing-function: ease; }

/* ===== 04 AI Lead Agent (V2 preview) ===== */
.gs-card--v2 .gs-card__in { grid-template-columns: 1fr; gap: 34px; align-items: start; overflow: hidden;
  background: linear-gradient(135deg, #1a1450 0%, #241a6b 40%, #123a8c 100%); }
[data-theme="light"] .gs-card--v2 .gs-card__in { color: #120b2e; --ink: #120b2e; --muted: #4f4a6b; background: linear-gradient(135deg, #f3eeff 0%, #e6e0ff 45%, #d9e8ff 100%); border-color: rgba(106,3,250,.14); }
.gs-card--v2 .gs-card__in::before { background: radial-gradient(closest-side, rgba(34,211,238,.25), transparent); }
.gs-card--v2 .gs-copy { display: grid; grid-template-columns: 1.1fr .9fr; grid-template-areas: "meta side" "title side"; gap: 0 56px; align-items: end; }
.gs-meta { grid-area: meta; } .gs-card--v2 .gs-v2top { grid-area: title; } .gs-card--v2 .gs-v2side { grid-area: side; align-self: end; }
.gs-card--v2 .gs-copy h3 { margin-top: 18px; }
.gs-card--v2 .gs-copy p { margin-top: 0; }
[data-theme="light"] .gs-card--v2 .gs-tag--v2 { color: #3a03b5; background: rgba(255,255,255,.7); border-color: rgba(106,3,250,.2); }
[data-theme="light"] .gs-card--v2 .gs-no { color: #6a03fa; }
[data-theme="light"] .gs-card--v2 .btn--solid { color: #fff; background: #120b2e; }

.ag { --ag-ink: #120b2e; --ag-mut: #5a5578; --ag-glass: rgba(255,255,255,.55); --ag-line: rgba(255,255,255,.75); --ag-shadow: 0 14px 34px -18px rgba(58,3,181,.45);
  container-type: inline-size; position: relative; width: 100%; aspect-ratio: 1200 / 660; border-radius: 5px; overflow: hidden; color: var(--ag-ink);
  background: linear-gradient(135deg, #efe7ff 0%, #ddd3ff 38%, #c9dcff 72%, #bfe9ff 100%); border: 1px solid rgba(255,255,255,.6); }
.ag__bg { position: absolute; inset: 0; pointer-events: none; }
.ag__light { position: absolute; width: 55%; aspect-ratio: 1; border-radius: 50%; filter: blur(40px); opacity: .55; animation: ag-drift 14s ease-in-out infinite; }
.ag__light--1 { left: -12%; top: -30%; background: radial-gradient(closest-side, #c4b5fd, transparent); }
.ag__light--2 { right: -15%; bottom: -35%; background: radial-gradient(closest-side, #7dd3fc, transparent); animation-delay: -7s; }
@keyframes ag-drift { 50% { transform: translate(8%, 10%) scale(1.1); } }
.ag-p { position: absolute; left: var(--x); bottom: -4%; width: .6cqw; height: .6cqw; border-radius: 50%; background: #fff; box-shadow: 0 0 1cqw #a78bfa; opacity: .7; transform: scale(var(--s)); animation: ag-rise var(--t) linear infinite; animation-delay: var(--d); }
@keyframes ag-rise { to { transform: translateY(-110cqw) scale(var(--s)); opacity: 0; } }
.ag__grid { position: absolute; inset: 0; }
.ag__grid > * , .ag-srcs > *, .ag-acts > * { position: absolute; left: var(--x); top: var(--y); }
.ag-srcs, .ag-acts { position: static !important; }
.ag-h { margin: 0; font: 800 2.5cqw/1.05 var(--display); letter-spacing: -.03em; color: var(--ag-ink); }
.ag-h span { display: block; background: linear-gradient(100deg,#6a03fa,#2f7cf6); -webkit-background-clip: text; background-clip: text; color: transparent; }
.ag-h--r { width: 25%; }
.ag-badge { padding: .6cqw 1cqw; border-radius: 5px; font-size: .95cqw; font-weight: 800; letter-spacing: .1em; text-transform: uppercase; color: #3a03b5; background: rgba(255,255,255,.65); border: 1px solid rgba(106,3,250,.2); width: 26.7%; text-align: center; white-space: nowrap; }
.ag-svg { inset: 0; left: 0; top: 0; width: 100%; height: 100%; }
.ag-wire { fill: none; stroke: url(#ag-wg); stroke-width: 2; stroke-dasharray: 6 7; animation: ag-flow 1.4s linear infinite; }
.ag-wire--out { stroke: url(#ag-wg2); }
@keyframes ag-flow { to { stroke-dashoffset: -26; } }
.ag-dot { fill: #fff; filter: drop-shadow(0 0 6px #22d3ee) drop-shadow(0 0 12px #8b5cf6); }
.ag-dot--out { filter: drop-shadow(0 0 6px #a78bfa) drop-shadow(0 0 12px #22d3ee); }
.ag-src { width: 23.3%; height: 8.18%; display: flex; align-items: center; gap: 1cqw; padding: 0 1cqw; border-radius: 5px; background: var(--ag-glass); border: 1px solid var(--ag-line); box-shadow: var(--ag-shadow), inset 0 1px 0 #fff; backdrop-filter: blur(8px); -webkit-backdrop-filter: blur(8px); animation: ag-bob 6s ease-in-out infinite; animation-delay: var(--d); }
@keyframes ag-bob { 50% { transform: translateY(-.35cqw); } }
.ag-src__ic { width: 3.2cqw; height: 3.2cqw; flex: none; display: grid; place-items: center; border-radius: 5px; color: #fff; background: var(--c); box-shadow: 0 .6cqw 1.4cqw -.6cqw var(--c); }
.ag-src__ic svg { width: 58%; height: 58%; }
.ag-src__t { flex: 1; min-width: 0; display: grid; align-content: center; gap: .15cqw; } .ag-src__t b { font-size: 1.25cqw; } .ag-src__t small { font-size: .95cqw; color: var(--ag-mut); white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.ag-new { position: absolute; right: -1cqw; top: -1cqw; padding: .3cqw .6cqw; border-radius: 5px; font-style: normal; font-size: .85cqw; font-weight: 800; color: #fff; background: linear-gradient(110deg,#6a03fa,#e9029b); box-shadow: 0 .6cqw 1.2cqw -.4cqw rgba(233,2,155,.8); }
.ag-hit { position: absolute; inset: -2px; border-radius: 5px; box-shadow: 0 0 0 2px #22d3ee, 0 0 2cqw rgba(34,211,238,.6); pointer-events: none; }
.ag-bot { width: 25.8%; aspect-ratio: 300 / 360; }
.ag-bot__float { position: absolute; inset: 0 0 8% 0; animation: ag-float 5s ease-in-out infinite; }
@keyframes ag-float { 50% { transform: translateY(-3%) rotate(-1.2deg); } }
.ag-robot { width: 100%; height: auto; overflow: visible; filter: drop-shadow(0 1.6cqw 2cqw rgba(58,3,181,.35)); }
.ag-eye { transform-box: fill-box; transform-origin: center; animation: ag-blink 4.5s ease-in-out infinite; }
@keyframes ag-blink { 0%, 44%, 50%, 100% { transform: scaleY(1); } 47% { transform: scaleY(.12); } }
.ag-scanbar { animation: ag-scanbar .9s ease-in-out infinite alternate; }
@keyframes ag-scanbar { from { transform: translateY(-34px); } to { transform: translateY(46px); } }
.ag-podring { transform-box: fill-box; transform-origin: center; animation: ag-pod 2.4s ease-in-out infinite; } .ag-podring--r { animation-delay: -1.2s; }
@keyframes ag-pod { 50% { opacity: .45; transform: scale(.85); } }
.ag-ant { transform-box: fill-box; transform-origin: 50% 100%; animation: ag-ant 3s ease-in-out infinite; } .ag-ant--r { animation-delay: -1.5s; }
@keyframes ag-ant { 50% { transform: rotate(6deg); } }
.ag-scan { position: absolute; left: 8%; right: 8%; top: 6%; height: 80%; overflow: hidden; border-radius: 5px; pointer-events: none; }
.ag-scan[style] { animation-duration: 15s; animation-iteration-count: infinite; animation-fill-mode: both; }
.ag-scan::after { content: ""; position: absolute; left: 0; right: 0; top: 0; height: 18%; background: linear-gradient(180deg, transparent, rgba(34,211,238,.55) 50%, transparent); box-shadow: 0 0 2cqw rgba(34,211,238,.35); animation: ag-sweep 1.2s ease-in-out infinite alternate; }
@keyframes ag-sweep { from { transform: translateY(-20%); } to { transform: translateY(470%); } }
.ag-halo { position: absolute; left: 10%; right: 10%; top: 12%; height: 62%; border-radius: 50%; background: radial-gradient(closest-side, rgba(167,139,250,.55), rgba(34,211,238,.2) 60%, transparent); filter: blur(1.2cqw); animation: ag-halo 4s ease-in-out infinite; }
@keyframes ag-halo { 50% { opacity: .65; transform: scale(1.06); } }
.ag-ring { position: absolute; left: -12%; right: -12%; top: 52%; height: 22%; border-radius: 50%; border: .25cqw solid transparent; border-top-color: rgba(34,211,238,.85); border-bottom-color: rgba(139,92,246,.6); transform: rotateX(70deg); animation: ag-spin 6s linear infinite; }
.ag-ring--2 { left: -22%; right: -22%; top: 46%; height: 30%; border-top-color: rgba(167,139,250,.7); border-bottom-color: rgba(34,211,238,.4); animation-duration: 10s; animation-direction: reverse; }
@keyframes ag-spin { to { transform: rotateX(70deg) rotate(360deg); } }
.ag-plat { position: absolute; left: 4%; right: 4%; bottom: 0; height: 12%; }
.ag-plat i { position: absolute; inset: 0; border-radius: 50%; background: radial-gradient(closest-side, rgba(255,255,255,.95), rgba(167,139,250,.6) 55%, rgba(34,211,238,.25) 75%, transparent); }
.ag-plat i + i { inset: 18% 18%; background: none; border: .25cqw solid rgba(34,211,238,.8); box-shadow: 0 0 1.6cqw rgba(34,211,238,.8); animation: ag-halo 3s ease-in-out infinite; }
.ag-proc { width: 21.7%; height: 6%; display: grid; }
.ag-proc > span { grid-area: 1 / 1; display: flex; align-items: center; justify-content: center; gap: .7cqw; padding: 0 1cqw; border-radius: 5px; font-size: 1.05cqw; font-weight: 700; white-space: nowrap; background: rgba(255,255,255,.75); border: 1px solid #fff; box-shadow: var(--ag-shadow); }
.ag-proc__p i { width: 1.2cqw; height: 1.2cqw; border-radius: 50%; border: .22cqw solid rgba(34,211,238,.3); border-top-color: #0ea5e9; animation: bs-rot .8s linear infinite; }
.ag-proc__q { color: #14532d; } .ag-proc__q b { color: #1e8e5a; margin-right: .3cqw; }
.ag-act { width: 28.5%; height: 11.2%; display: flex; align-items: center; gap: 1cqw; padding: 0 1.1cqw; border-radius: 5px; background: var(--ag-glass); border: 1px solid var(--ag-line); box-shadow: var(--ag-shadow), inset 0 1px 0 #fff; backdrop-filter: blur(8px); -webkit-backdrop-filter: blur(8px); }
.ag-act__glow { position: absolute; inset: -2px; border-radius: 5px; box-shadow: 0 0 0 2px #8b5cf6, 0 0 2.4cqw rgba(139,92,246,.55); pointer-events: none; }
.ag-act__ic { width: 3.2cqw; height: 3.2cqw; flex: none; display: grid; place-items: center; border-radius: 5px; color: #fff; background: linear-gradient(135deg,#6a03fa,#2f7cf6); }
.ag-act__ic svg { width: 58%; height: 58%; }
.ag-act__t { flex: 1; min-width: 0; } .ag-act__t b { display: block; font-size: 1.2cqw; white-space: nowrap; } .ag-act__t small { display: block; margin-top: .2cqw; font-size: .88cqw; line-height: 1.3; color: var(--ag-mut); }
.ag-st { position: relative; display: grid; width: 6.6cqw; flex: none; }
.ag-st em { grid-area: 1 / 1; justify-self: end; display: inline-flex; align-items: center; gap: .4cqw; padding: .35cqw .6cqw; border-radius: 5px; font-style: normal; font-size: .85cqw; font-weight: 800; white-space: nowrap; }
.ag-st__p { color: #0369a1; background: rgba(14,165,233,.14); } .ag-st__p i { width: .8cqw; height: .8cqw; border-radius: 50%; border: .18cqw solid rgba(14,165,233,.3); border-top-color: #0ea5e9; animation: bs-rot .8s linear infinite; }
.ag-st__d { color: #fff; background: #22a565; box-shadow: 0 .4cqw 1cqw -.3cqw rgba(34,165,101,.8); }
.ag-status { width: 45%; height: 8.5%; display: flex; align-items: center; gap: 1.2cqw; padding: 0 1.4cqw; border-radius: 5px; color: #fff; background: linear-gradient(110deg,#3a03b5,#6a03fa 50%,#2f7cf6); box-shadow: 0 1.2cqw 3cqw -1.2cqw rgba(58,3,181,.8), 0 0 2.4cqw rgba(139,92,246,.45); }
.ag-status b { font-size: 1.15cqw; letter-spacing: .08em; white-space: nowrap; }
.ag-status__live { display: inline-flex; align-items: center; gap: .5cqw; font-size: .95cqw; font-weight: 800; text-transform: uppercase; }
.ag-status__live i { width: .9cqw; height: .9cqw; border-radius: 50%; background: #4ade80; box-shadow: 0 0 0 0 rgba(74,222,128,.7); animation: ag-live 1.6s ease-out infinite; }
@keyframes ag-live { 70% { box-shadow: 0 0 0 .9cqw rgba(74,222,128,0); } 100% { box-shadow: 0 0 0 0 rgba(74,222,128,0); } }
.ag-status__wave { display: flex; align-items: center; gap: .25cqw; height: 2cqw; } .ag-status__wave i { width: .25cqw; height: 100%; border-radius: 1px; background: rgba(255,255,255,.85); animation: ag-wave 1s ease-in-out infinite; }
.ag-status__wave i:nth-child(odd) { animation-delay: -.3s; } .ag-status__wave i:nth-child(3n) { animation-delay: -.6s; } .ag-status__wave i:nth-child(4n) { animation-delay: -.15s; }
@keyframes ag-wave { 0%, 100% { transform: scaleY(.3); } 50% { transform: scaleY(1); } }
.ag-status__auto { position: relative; display: grid; margin-left: auto; } .ag-status__auto > span { grid-area: 1 / 1; justify-self: end; padding: .35cqw .7cqw; border-radius: 5px; font-size: .9cqw; font-weight: 800; white-space: nowrap; background: rgba(255,255,255,.16); }
.ag-status__done { background: #22a565 !important; }
.ag [style*="animation-name:ag-"] { animation-duration: 15s; animation-iteration-count: infinite; animation-fill-mode: both; animation-timing-function: ease; }
[data-theme="dark"] .ag { --ag-ink: #f4f1ff; --ag-mut: #b9b3d9; --ag-glass: rgba(26,20,72,.55); --ag-line: rgba(196,181,253,.25); --ag-shadow: 0 14px 34px -18px rgba(0,0,0,.6);
  background: linear-gradient(135deg, #2a1f6b 0%, #2b2486 38%, #1d3f99 72%, #155e8a 100%); border-color: rgba(196,181,253,.25); }
[data-theme="dark"] .ag-badge { color: #e9e3ff; background: rgba(255,255,255,.1); border-color: rgba(196,181,253,.3); }
[data-theme="dark"] .ag-h span { background-image: linear-gradient(100deg,#c4b5fd,#67e8f9); }
[data-theme="dark"] .ag-src, [data-theme="dark"] .ag-act { box-shadow: var(--ag-shadow), inset 0 1px 0 rgba(255,255,255,.12); }
[data-theme="dark"] .ag-proc > span { color: #120b2e; }
[data-theme="dark"] .ag-st__p { color: #a5f3fc; background: rgba(14,165,233,.25); }

/* mobile type scale (applied below 760px) */
@media (max-width: 760px) {
  .ag-src__t b { font-size: 4.3cqw !important; } .ag-src__t small { font-size: 3.3cqw !important; }
  .ag-act__t b { font-size: 4.5cqw !important; white-space: normal; } .ag-act__t small { font-size: 3.6cqw !important; }
  .ag-h { font-size: 7.6cqw !important; } .ag-proc > span { font-size: 3.6cqw !important; } .ag-proc { height: 11cqw !important; }
  .ag-status b { font-size: 3.5cqw !important; } .ag-status { height: 16cqw !important; }
  .ag-st { width: 24cqw !important; } .ag-st em { font-size: 3cqw !important; } .ag-new { font-size: 2.9cqw !important; }
  .ag-act { min-height: 20cqw !important; } .ag-src { height: 17cqw !important; } .ag-src__ic, .ag-act__ic { width: 10cqw !important; height: 10cqw !important; }
  .ag-badge { font-size: 3.1cqw !important; }
}
@media (max-width: 480px) { .ag-srcs { grid-template-columns: 1fr !important; } .ag-src { height: 14cqw !important; } }
/* tablet */
@media (max-width: 1000px) { .gs-card--v2 .gs-copy { grid-template-columns: 1fr; grid-template-areas: "meta" "title" "side"; gap: 0; } .gs-card--v2 .gs-v2side { margin-top: 18px; } }
/* mobile: bot first, then sources, then actions */
@media (max-width: 760px) {
  .ag { aspect-ratio: auto; padding: 5cqw 4cqw 6cqw; }
  .ag__grid { position: relative; display: flex; flex-direction: column; gap: 3cqw; }
  .ag__grid > *, .ag-srcs > *, .ag-acts > * { position: relative; left: auto; top: auto; }
  .ag-srcs, .ag-acts { position: relative !important; }
  .ag-svg, .ag-ring--2 { display: none; }
  .ag-badge { order: 0; width: auto; align-self: center; font-size: 2.6cqw; padding: 1.4cqw 2.4cqw; }
  .ag-bot { order: 1; width: 58%; align-self: center; }
  .ag-proc { order: 2; width: 100%; height: 9cqw; } .ag-proc > span { font-size: 3cqw; }
  .ag-h--l { order: 3; } .ag-srcs { order: 4; } .ag-h--r { order: 5; width: auto; } .ag-acts { order: 6; } .ag-status { order: 7; }
  .ag-h { font-size: 6.4cqw; margin-top: 3cqw; } .ag-h span { display: inline; }
  .ag-srcs { display: grid; grid-template-columns: 1fr 1fr; gap: 2.4cqw; }
  .ag-src { width: auto; height: 15cqw; gap: 2cqw; padding: 0 2.4cqw; }
  .ag-src__ic, .ag-act__ic { width: 8cqw; height: 8cqw; }
  .ag-src__t b { font-size: 3.2cqw; } .ag-src__t small { font-size: 2.5cqw; }
  .ag-new { font-size: 2.2cqw; padding: .6cqw 1.2cqw; right: -1.2cqw; top: -2cqw; }
  .ag-acts { display: grid; gap: 2.4cqw; }
  .ag-act { width: auto; height: auto; min-height: 17cqw; padding: 2cqw 2.6cqw; gap: 2.6cqw; }
  .ag-act__t b { font-size: 3.5cqw; } .ag-act__t small { font-size: 2.8cqw; }
  .ag-st { width: 19cqw; } .ag-st em { font-size: 2.3cqw; padding: .9cqw 1.4cqw; gap: 1cqw; } .ag-st__p i { width: 2cqw; height: 2cqw; }
  .ag-status { width: auto; height: 14cqw; gap: 2.4cqw; padding: 0 3cqw; margin-top: 2cqw; }
  .ag-status b { font-size: 2.7cqw; white-space: normal; line-height: 1.15; } .ag-status__live { font-size: 2.4cqw; } .ag-status__live i { width: 2cqw; height: 2cqw; }
  .ag-status__wave { display: none; } .ag-status__auto > span { font-size: 2.3cqw; padding: .9cqw 1.4cqw; }
  .ag-p { width: 1.4cqw; height: 1.4cqw; }
  .ag-plat i + i { border-width: .6cqw; }
}
@media (prefers-reduced-motion: reduce) {
  .ag *, .ag *::before, .ag *::after, .mbp--solo, .iph * { animation: none !important; }
  .ag-dot, .ag-new, .ag-hit, .ag-act__glow, .ag-st__p, .ag-scan, .ag-eyes--scan, .ag-proc__p, .hs__note, .hs__typing { display: none; }
}
'''

def build_section(phone_html, sms_html, cf_html, agent_html):
    cf_html = cf_html.replace('class="mbk-wrap reveal" data-delay="1"', 'class="mbk-wrap"')
    return f'''<!-- The Good Stuff: full-cover stacking services -->
<section class="gs" id="the-good-stuff" aria-labelledby="gs-h">
  <div class="container">
    <div class="gs-head reveal">
      <p class="eyebrow">The Good Stuff</p>
      <h2 class="h2" id="gs-h">Three tools. <span class="serif">One very calm phone line.</span></h2>
      <p class="lead">Calling, texting and call routing that actually talk to each other. Scroll the lineup, then go deep on whichever one's calling your name.</p>
    </div>
    <div class="gs-stack" data-gs>
      <article class="gs-card" style="--i:0" aria-labelledby="gs-1"><div class="gs-card__in">
        <div class="gs-copy">
          <span class="gs-no">01 <i>/ 04</i></span><span class="gs-tag">Business Phone</span>
          <h3 id="gs-1">Your work phone? <span class="serif">It's a tab now.</span></h3>
          <p>Make and take business calls in Chrome or Edge on real US or Indian numbers. Everyone gets their own extension. No desk phones, no IT guy, no drama.</p>
          <ul class="gs-chips"><li>Extensions &amp; ring groups</li><li>Hold · transfer · conference</li><li>Voicemail to email</li></ul>
          <div class="gs-cta"><a class="btn btn--solid" href="/business-phone">Explore Business Phone →</a><span>From <b data-usd="25">$25</b>/user/month</span></div>
        </div>
        <div class="gs-visual gs-visual--dev">{phone_html}</div>
      </div></article>

      <article class="gs-card" style="--i:1" aria-labelledby="gs-2"><div class="gs-card__in">
        <div class="gs-copy">
          <span class="gs-no">02 <i>/ 04</i></span><span class="gs-tag">Business SMS &amp; MMS</span>
          <h3 id="gs-2">Nobody picks up anymore. <span class="serif">Everybody reads texts.</span></h3>
          <p>Send texts and picture messages from your business number. Approved templates, a vibe check on every send and one credit pot for the whole team.</p>
          <ul class="gs-chips"><li>SMS + MMS</li><li>Approved templates</li><li>Safety check on every send</li></ul>
          <div class="gs-cta"><a class="btn btn--solid" href="/business-sms">Explore Business SMS →</a><span>Add-on from <b data-inr="999">₹999</b>/company/month</span></div>
        </div>
        <div class="gs-visual gs-visual--dev">{sms_html}</div>
      </div></article>

      <article class="gs-card" style="--i:2" aria-labelledby="gs-3"><div class="gs-card__in">
        <div class="gs-copy">
          <span class="gs-no">03 <i>/ 04</i></span><span class="gs-tag">Call Flows &amp; IVR</span>
          <h3 id="gs-3">"Press 1 for Sales," <span class="serif">but make it aesthetic.</span></h3>
          <p>Drag together business hours, menus, ring groups, queues and voicemail. Run a test call, hit Publish, and your phone line finally has its life together.</p>
          <ul class="gs-chips"><li>Business hours &amp; holidays</li><li>IVR menus · queues</li><li>Test call before publish</li></ul>
          <div class="gs-cta"><a class="btn btn--solid" href="/call-flows-ivr">Explore Call Flows →</a><span>Included in every voice plan</span></div>
        </div>
        <div class="gs-visual gs-visual--dev">{cf_html}</div>
      </div></article>

      <article class="gs-card gs-card--v2" style="--i:3" aria-labelledby="gs-4"><div class="gs-card__in">
        <div class="gs-copy">
          <div class="gs-meta"><span class="gs-no">04 <i>/ 04</i></span><span class="gs-tag gs-tag--v2">NetherTech V2 · Planned for June 2027</span></div>
          <h3 id="gs-4" class="gs-v2top">Meet your AI lead agent. <span class="serif">It never sleeps.</span></h3>
          <div class="gs-v2side">
            <p>Leads land from calls, WhatsApp, SMS, email, forms and ads. The agent reads each one, qualifies it, books the call, follows up and updates your CRM, 24/7, while you're literally asleep.</p>
            <div class="gs-cta"><a class="btn btn--solid" href="/pricing#v2">Peek the V2 roadmap →</a><span>Roadmap, not the menu: no price yet</span></div>
          </div>
        </div>
        {agent_html}
      </div></article>
    </div>
  </div>
</section>
'''

def main():
    mbk_css_ok = True
    phone_html, c1 = card_phone()
    sms_html, c2 = card_sms()
    agent_html = card_agent()
    sec = build_section(phone_html, sms_html, mbk.mac, agent_html)
    p = ROOT / "src/pages/index.html"; s = p.read_text()
    a = s.index("<!-- The Good Stuff: full-cover stacking services -->"); b = s.index('<section class="partners"')
    s = s[:a] + sec + "\n" + s[b:]
    p.write_text(s)
    cf = ROOT / "assets/css/site.css"; c = cf.read_text()
    m = "\n/* ===== The Good Stuff: device visuals + AI Lead Agent (brief 6 Dec 2026) ===== */"
    if m in c: c = c[:c.index(m)]
    c = c.rstrip() + "\n" + CSS + "\n".join(c1 + c2 + ag_css) + "\n"
    cf.write_text(c)
    print("ok", len(c1), len(c2), len(ag_css))

if __name__ == "__main__":
    main()
