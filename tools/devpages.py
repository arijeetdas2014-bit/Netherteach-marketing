"""MacBook + iPhone hero animations for /business-phone and /business-sms.
Reuses the device shell and screen styles built for /call-flows-ivr (mbk.py):
.mbk* (laptop), .mbp* (phone), .mk-screen / .mk-top / .mk-side / .mk-cursor (laptop UI),
.mp-* (phone UI). Each page adds its own screen content (bp-* / bs-*) and keyframes.
Screen grid: 1000 x 625 units (16:10). Phone screen sized in cqw."""
import pathlib, re

ROOT = pathlib.Path("/home/claude/netherteach-marketing")
T, END = 12.0, 11.0
def X(v): return f"{v/10:.2f}%"
def Y(v): return f"{v/6.25:.3f}%"
def pc(t): return f"{max(0, min(t, T))/T*100:.2f}%"
def box(x, y, w, h): return f"left:{X(x)};top:{Y(y)};width:{X(w)};height:{Y(h)}"

class Anim:
    def __init__(self, p): self.p, self.css = p, []
    def n(self, name): return f"{self.p}-{name}"
    def show(self, name, on, off=END, rise=True):
        k = self.n(name); a, b, c, d = pc(on), pc(on + .3), pc(off), pc(off + .3)
        t0 = "transform:translateY(8%);" if rise else ""
        self.css.append(f"@keyframes {k}{{0%,{a}{{opacity:0;{t0}}}{b},{c}{{opacity:1;transform:none}}{d},100%{{opacity:0;transform:none}}}}")
        return f"animation-name:{k}"
    def hide(self, name, at, back=END):  # visible, then hidden from `at` until `back`
        k = self.n(name); a, b, c, d = pc(at), pc(at + .25), pc(back), pc(back + .3)
        self.css.append(f"@keyframes {k}{{0%,{a}{{opacity:1}}{b},{c}{{opacity:0}}{d},100%{{opacity:1}}}}")
        return f"animation-name:{k}"
    def type(self, name, on, off, steps):
        k = self.n(name); a, b, c, d = pc(on), pc(off), pc(END), pc(END + .3)
        self.css.append(f"@keyframes {k}{{0%,{a}{{clip-path:inset(0 100% 0 0);animation-timing-function:steps({steps},end)}}{b},{c}{{clip-path:inset(0 0 0 0);opacity:1}}{d},100%{{clip-path:inset(0 0 0 0);opacity:0}}}}")
        return f"animation-name:{k}"
    def press(self, name, at):
        k = self.n(name); a, b, c = pc(at - .05), pc(at + .1), pc(at + .3)
        self.css.append(f"@keyframes {k}{{0%,{a}{{transform:none}}{b}{{transform:scale(.92)}}{c},100%{{transform:none}}}}")
        return f"animation-name:{k}"
    def cursor(self, frames):
        k = self.n("cur"); out = []
        for t, x, y, p in frames: out.append(f"{pc(t)}{{left:{X(x)};top:{Y(y)};transform:scale({.82 if p else 1})}}")
        self.css.append(f"@keyframes {k}{{" + "".join(out) + "}")
        return f"animation-name:{k}"

# ---------------------------------------------------------------- shells
rows = [
    [("", 1.4)] + [("", 1)] * 12 + [("", 1.4)],
    [("", 1)] * 13 + [("", 1.6)],
    [("", 1.5)] + [("", 1)] * 12 + [("", 1.1)],
    [("", 1.8)] + [("", 1)] * 11 + [("", 1.8)],
    [("", 2.3)] + [("", 1)] * 10 + [("", 2.3)],
    [("", 1)] * 3 + [("", 1.25), ("", 5.6), ("", 1.25)] + [("", 1)] * 2 + [("arrows", 1.9)],
]
KB = "".join(
    f'<span class="mbk__row{" mbk__row--fn" if i == 0 else ""}">' + "".join(
        f'<i style="flex:{w}"></i>' if t != "arrows" else f'<i class="arw" style="flex:{w}"><b></b><b></b></i>' for t, w in r) + "</span>"
    for i, r in enumerate(rows))

def shell(screen, phone_screen, label):
    return f'''<div class="mbk-wrap reveal" data-delay="1">
      <div class="mbk" role="img" aria-label="{label}">
        <div class="mbk__scene">
          <div class="mbk__device">
            <div class="mbk__base">
              <div class="mbk__deck"><span class="mbk__grill mbk__grill--l"></span><span class="mbk__grill mbk__grill--r"></span><span class="mbk__kb">{KB}</span><span class="mbk__pad"></span></div>
              <div class="mbk__bottom"></div><div class="mbk__edge mbk__edge--front"><span></span></div><div class="mbk__edge mbk__edge--back"></div><div class="mbk__edge mbk__edge--l"></div><div class="mbk__edge mbk__edge--r"></div><div class="mbk__floor"></div>
            </div>
            <div class="mbk__lid">
              <div class="mbk__lidback"></div><div class="mbk__lidedge mbk__lidedge--top"></div><div class="mbk__lidedge mbk__lidedge--l"></div><div class="mbk__lidedge mbk__lidedge--r"></div>
              <div class="mbk__face"><span class="mbk__notch"><i></i></span>{screen}<span class="mbk__glare"></span></div>
            </div>
          </div>
          <div class="mbp">
            <div class="mbp__back"></div>
            <div class="mbp__side mbp__side--l"><i class="b1"></i><i class="b2"></i><i class="b3"></i></div>
            <div class="mbp__side mbp__side--r"><i class="b4"></i></div>
            <div class="mbp__cap mbp__cap--t"></div><div class="mbp__cap mbp__cap--b"></div>
            <div class="mbp__face"><div class="mbp__glass"><div class="mp-screen">
              <div class="mp-status"><b>9:41</b><span><i></i><i></i><i></i></span></div><span class="mp-island"></span>
              {phone_screen}
              <span class="mp-bar"></span>
            </div></div><span class="mbp__shine"></span></div>
          </div>
        </div>
      </div>
    </div>'''

def top(title, right_html):
    return f'<div class="mk-top"><span class="mk-brand"><i></i><b>{title}</b> NetherTech</span>{right_html}</div>'

def nav(active):
    items = ["Calls", "Call flows", "Messages", "Numbers", "Team", "Settings"]
    out = '<div class="mk-side"><span class="mk-side__h">MENU</span></div>'
    for i, it in enumerate(items):
        out += f'<span class="dv-nav{" dv-nav--on" if it == active else ""}" style="{box(16, 92 + i*44, 158, 34)}">{it}</span>'
    return out

WAVE = "<i></i>" * 16
CUR_SVG = '<svg viewBox="0 0 24 24"><path d="M5 3l14 8-6.2 1.6L10 19z" fill="#fff" stroke="#120b2e" stroke-width="1.6" stroke-linejoin="round"/></svg>'

# ================================================================ BUSINESS PHONE
def business_phone():
    a = Anim("bp")
    # recent calls list (slot 0 is the new call, revealed by sliding the list down)
    calls = [
        ("out", "Kapoor Traders", "Outgoing · transferred to Sara", "2:14"),
        ("int", "Front desk · Ext 100", "Internal", "0:48"),
        ("in", "+91 98xxx xx455", "Incoming · Support queue", "3:02"),
        ("int", "Meera · Ext 105", "Internal", "1:10"),
        ("miss", "+1 (646) 555-0123", "Missed · voicemail sent to email", "—"),
        ("out", "Acme Supplies", "Outgoing", "6:37"),
    ]
    ic = {"out": "↗", "in": "↙", "int": "⇄", "miss": "✕"}
    rows_html = "".join(
        f'<div class="bp-row" style="top:{i/len(calls)*100:.3f}%;height:{100/len(calls):.3f}%"><i class="bp-ic bp-ic--{k}">{ic[k]}</i><span><b>{n}</b><small>{s}</small></span><em>{d}</em></div>'
        for i, (k, n, s, d) in enumerate(calls))
    slide = a.n("slide"); s0, s1 = pc(8.55), pc(8.95); e0, e1 = pc(END), pc(END + .3)
    a.css.append(f"@keyframes {slide}{{0%,{s0}{{transform:translateY(-{100/len(calls):.3f}%)}}{s1},{e0}{{transform:none}}{e1},100%{{transform:translateY(-{100/len(calls):.3f}%)}}}}")
    new_glow = a.show("newrow", 8.7, rise=False)

    keys = "".join(f'<span class="bp-key" style="{box(686 + (i%3)*92, 196 + (i//3)*62, 84, 54)}"><b>{k}</b><small>{s}</small></span>'
                   for i, (k, s) in enumerate([("1",""),("2","ABC"),("3","DEF"),("4","GHI"),("5","JKL"),("6","MNO"),("7","PQRS"),("8","TUV"),("9","WXYZ"),("*",""),("0","+"),("#","")]))
    screen = f'''<div class="mk-screen bp-screen">
      {top("Calls", '<span class="dv-avail">● Available</span><span class="dv-user"><i>PB</i>Priyanka Boral · 101</span>')}
      {nav("Calls")}
      <div class="mk-canvas dv-plain"></div>
      <div class="dv-card" style="{box(205, 78, 440, 525)}"><span class="dv-card__h">Recent calls</span><span class="dv-tabs"><b>All</b><i>Missed</i><i>Voicemail</i></span></div>
      <div class="bp-clip" style="{box(215, 160, 420, 432)}"><div class="bp-list" style="height:{len(calls)/5*100:.3f}%;animation-name:{slide}">{rows_html}<span class="bp-newglow" style="height:{100/len(calls):.3f}%;{new_glow}"></span></div></div>
      <div class="dv-card" style="{box(665, 78, 315, 525)}"><span class="dv-card__h">Make a call</span></div>
      <div class="bp-num" style="{box(686, 128, 274, 52)}"><span class="bp-num__ph" style="{a.hide('ph', .7)}">Enter a number</span><span class="bp-num__v" style="{a.type('num', .7, 2.5, 15)}">+1 (212) 555-0147</span></div>
      {keys}
      <span class="bp-callbtn" style="{box(686, 450, 274, 50)};{a.press('callbtn', 2.85)}">✆ Call from Main line</span>
      <span class="bp-from" style="{box(686, 512, 274, 70)}">Caller ID: +1 (415) 555-0188<br>Recorded: off</span>
      <div class="bp-call" style="{box(665, 78, 315, 525)};{a.show('call', 2.95, 8.45)}">
        <span class="bp-call__k"><span style="{a.hide('calling', 3.9)}">Calling…</span><span class="bp-call__live" style="{a.show('conn', 3.9, 8.45, rise=False)}">● Connected · 00:42</span></span>
        <span class="bp-call__av">KT</span><b>Kapoor Traders</b><small>+1 (212) 555-0147</small>
        <span class="wave">{WAVE}</span>
        <span class="bp-ctl"><i>Hold</i><i>Mute</i><i class="bp-xfer" style="{a.press('xfer', 4.85)}">Transfer</i><i class="end">End</i></span>
        <div class="bp-pop" style="{a.show('pop', 5.0, 6.15)}"><span>Transfer to</span><i class="hot" style="{a.press('sara', 5.85)}">Sara · 102 <small>Sales · available</small></i><i>Dev · 103 <small>Sales · on a call</small></i><i>Meera · 105 <small>Support · available</small></i></div>
        <span class="bp-toast" style="{a.show('toast', 6.25, 8.45)}">✓ Transferred to Sara · 102</span>
      </div>
      <span class="mk-cursor" style="{a.cursor([(0,330,600,0),(.6,730,220,0),(.75,730,220,1),(.9,730,220,0),(1.2,822,282,1),(1.35,822,282,0),(1.65,730,344,1),(1.8,730,344,0),(2.1,914,282,1),(2.25,914,282,0),(2.75,820,474,0),(2.9,820,474,1),(3.05,820,474,0),(4.6,858,565,0),(4.85,858,565,1),(5.0,858,565,0),(5.6,760,422,0),(5.85,760,422,1),(6.0,760,422,0),(9.6,760,422,0),(10.8,330,600,0),(12,330,600,0)])}">{CUR_SVG}<em>Priyanka · admin</em></span>
    </div>'''
    phone = f'''<div class="mp-app">
        <div class="mp-head"><span class="mp-logo"></span><b>NetherTech</b><span class="mp-avail">Available</span></div>
        <div class="mp-me"><span class="mp-av">SA</span><span><b>Sara</b><small>Ext 102 · Sales</small></span></div>
        <span class="mp-h">Recent calls</span>
        <div class="mp-rec"><span><b>Acme Supplies</b><small>Outgoing</small></span><em>9m</em></div>
        <div class="mp-rec"><span><b>Priyanka · 101</b><small>Internal</small></span><em>32m</em></div>
        <div class="mp-rec"><span><b>Sales line</b><small>Ring group · Sales</small></span><em>1h</em></div>
      </div>
      <div class="mp-ring" style="{a.show('pring', 6.3, 7.55)}"><span class="mp-ring__k">Transfer from Priyanka</span><span class="mp-ring__av">KT</span><b>Kapoor Traders</b><small>+1 (212) 555-0147</small><span class="mp-ring__path">Priyanka · 101 → you</span><span class="mp-ring__btns"><i class="no">✕</i><i class="yes">✓</i></span></div>
      <div class="mp-talk" style="{a.show('ptalk', 7.55)}"><span class="mp-ring__k">On call · Sales</span><span class="mp-ring__av mp-ring__av--still">KT</span><b>Kapoor Traders</b><small>00:12</small><span class="wave">{"<i></i>"*14}</span><span class="mp-ctl"><i>Mute</i><i>Hold</i><i>Transfer</i></span><span class="mp-end">End</span></div>'''
    label = ("Animation: on a laptop, Priyanka dials Kapoor Traders from the browser phone, the call connects and she transfers it "
             "to Sara at extension 102. Sara's phone rings with the transfer and she answers. The call is added to Recent calls.")
    return shell(screen, phone, label), a.css

# ================================================================ BUSINESS SMS
def business_sms():
    a = Anim("bs")
    tpls = [("Order update", "Transactional"), ("Appointment reminder", "Service"), ("Festive offer", "Promotional"), ("Login code", "OTP / Verification")]
    tpl_html = "".join(
        f'<div class="bs-tpl" style="{box(215, 166 + i*82, 280, 70)}{";" + a.show("sel", .95, rise=False) if i == 0 else ""}"><b>{n}</b><small>{c}</small><em>✓ Approved</em></div>' if i == 0 else
        f'<div class="bs-tpl" style="{box(215, 166 + i*82, 280, 70)}"><b>{n}</b><small>{c}</small><em>✓ Approved</em></div>'
        for i, (n, c) in enumerate(tpls))
    # base (unselected) layer for template 1 under the selected overlay
    tpl_base = f'<div class="bs-tpl" style="{box(215, 166, 280, 70)}"><b>Order update</b><small>Transactional</small><em>✓ Approved</em></div>'
    def ph(name, raw, val, at):
        kr, kv = a.n(name + "r"), a.n(name + "v")
        t0, t1, e0, e1 = pc(at), pc(at + .35), pc(END), pc(END + .3)
        a.css.append(f"@keyframes {kr}{{0%,{t0}{{opacity:1;max-width:12em}}{t1},{e0}{{opacity:0;max-width:0;padding:0}}{e1},100%{{opacity:1;max-width:12em}}}}")
        a.css.append(f"@keyframes {kv}{{0%,{t0}{{opacity:0;max-width:0;padding:0}}{t1},{e0}{{opacity:1;max-width:8em}}{e1},100%{{opacity:0;max-width:0;padding:0}}}}")
        return (f'<span class="bs-ph__raw" style="animation-name:{kr}">{raw}</span>'
                f'<span class="bs-ph__val" style="animation-name:{kv}">{val}</span>')
    msg = (f'Hi {ph("fn", "{first_name}", "Rohan", 1.6)}, your order {ph("oid", "{order_id}", "#2041", 2.1)} '
           f'is packed and ships today. Reply STOP to opt out.')
    screen = f'''<div class="mk-screen bs-screen">
      {top("Messages", f'<span class="dv-credits">Credits <b><span style="{a.hide("c0", 5.2)}">1,500</span><span class="bs-c1" style="{a.show("c1", 5.2, rise=False)}">1,496</span></b></span><span class="dv-user"><i>PB</i>Priyanka Boral · 101</span>')}
      {nav("Messages")}
      <div class="mk-canvas dv-plain"></div>
      <div class="bs-tabs" style="{box(205, 74, 775, 44)}"><i>Templates &amp; Application</i><b>Approved Templates</b><i>Message History</i></div>
      {tpl_base}{tpl_html}
      <div class="dv-card" style="{box(515, 130, 465, 475)}"><span class="dv-card__h">Send a message</span></div>
      <div class="bs-field" style="{box(535, 178, 425, 40)}"><span>To</span><b>Rohan Kapoor · +1 (415) 555-0188</b></div>
      <div class="bs-field" style="{box(535, 226, 425, 40)}"><span>Template</span><b><span style="{a.hide('t0', .95)}" class="bs-muted">Pick an approved template</span><span class="bs-tv" style="{a.show('t1', .95, rise=False)}">Order update · Transactional</span></b></div>
      <div class="bs-msg" style="{box(535, 276, 425, 118)}"><span style="{a.show('msg', 1.05, rise=False)}">{msg}</span></div>
      <span class="bs-add" style="{box(535, 404, 140, 38)};{a.press('add', 3.0)}">＋ Add photo</span>
      <span class="bs-thumb" style="{box(684, 400, 64, 46)};{a.show('thumb', 3.1)}"></span>
      <span class="bs-count" style="{box(790, 404, 170, 38)}"><span style="{a.hide('k0', 3.1)}">SMS · 1 credit</span><span class="bs-k1" style="{a.show('k1', 3.1, rise=False)}">MMS · 4 credits</span></span>
      <div class="bs-check" style="{box(535, 456, 425, 44)};{a.show('chk', 4.35, rise=False)}"><span class="bs-spin" style="{a.hide('spin', 5.0)}"><i></i>Running safety check…</span><span class="bs-ok" style="{a.show('ok', 5.0, rise=False)}">✓ Safety check passed · nothing blocked</span></div>
      <span class="bs-send" style="{box(800, 520, 160, 52)};{a.press('send', 4.25)}"><span style="{a.hide('s0', 5.2)}">Send ➜</span><span class="bs-sent" style="{a.show('s1', 5.2, rise=False)}">Sent ✓</span></span>
      <span class="bs-toast" style="{box(535, 528, 250, 40)};{a.show('toast', 5.35)}">Added to Message History</span>
      <span class="mk-cursor" style="{a.cursor([(0,330,600,0),(.7,330,200,0),(.95,330,200,1),(1.1,330,200,0),(2.7,600,422,0),(3.0,600,422,1),(3.15,600,422,0),(4.0,880,545,0),(4.25,880,545,1),(4.4,880,545,0),(9.6,880,545,0),(10.8,330,600,0),(12,330,600,0)])}">{CUR_SVG}<em>Priyanka · admin</em></span>
    </div>'''
    phone = f'''<div class="bs-p">
        <div class="bs-p__head"><span class="bs-p__av">KT</span><b>Kapoor Traders</b><small>+1 (415) 555-0100 · Text message</small></div>
        <div class="bs-p__thread">
          <span class="bs-p__day">Today 9:41</span>
          <div class="bs-p__in" style="{a.show('pin1', 5.75)}">Hi Rohan, your order #2041 is packed and ships today. Reply STOP to opt out.</div>
          <div class="bs-p__img" style="{a.show('pin2', 6.15)}"><span></span></div>
          <span class="bs-p__typing" style="{a.show('ptype', 7.3, 8.6)}"><i></i><i></i><i></i></span>
        </div>
        <div class="bs-p__bar"><span>Text message</span><i>↑</i></div>
      </div>
      <div class="bs-p__note" style="{a.show('pnote', 5.5, 6.9)}"><span class="mp-logo"></span><span><b>Kapoor Traders</b><small>Hi Rohan, your order #2041 is packed…</small></span><em>now</em></div>'''
    label = ("Animation: on a laptop, Priyanka picks an approved Order update template, the customer's name and order number fill in, "
             "she adds a photo so it becomes an MMS using 4 credits, the safety check passes and the message is sent. "
             "On the customer's phone, the text and the photo arrive.")
    return shell(screen, phone, label), a.css

CSS_COMMON = r'''
/* ----- shared laptop UI for the service-page devices ----- */
.dv-plain { background-image: none; }
.dv-nav { z-index: 3; display: flex; align-items: center; padding: 0 1.2cqw; border-radius: 4px; font-size: 1.3cqw; font-weight: 600; color: var(--s-mut); }
.dv-nav--on { color: #fff; background: linear-gradient(110deg,#6a03fa,#e9029b); }
.dv-avail { margin-left: auto; padding: .45cqw .9cqw; border-radius: 4px; font-size: 1.15cqw; font-weight: 700; color: #2fbf7d; background: rgba(30,142,90,.16); }
.dv-credits { margin-left: auto; padding: .45cqw .9cqw; border-radius: 4px; font-size: 1.15cqw; font-weight: 600; color: var(--s-mut); background: var(--s-line); }
.dv-credits b { position: relative; display: inline-grid; margin-left: .4cqw; color: var(--s-ink); }
.dv-credits b > span { grid-area: 1 / 1; }
.dv-user { display: flex; align-items: center; gap: .7cqw; font-size: 1.25cqw; font-weight: 600; }
.dv-user i { width: 2.6cqw; height: 2.6cqw; border-radius: 50%; display: grid; place-items: center; font-style: normal; font-size: 1cqw; font-weight: 800; color: #fff; background: linear-gradient(135deg,#6a03fa,#e9029b); }
.dv-card { z-index: 1; border-radius: 6px; background: var(--s-card); border: 1px solid var(--s-line); }
.dv-card__h { position: absolute; left: 1.8cqw; top: 1.6cqw; font-size: 1.55cqw; font-weight: 800; }
.dv-tabs { position: absolute; right: 1.6cqw; top: 1.4cqw; display: flex; gap: .5cqw; font-size: 1.1cqw; }
.dv-tabs b, .dv-tabs i { padding: .4cqw .9cqw; border-radius: 4px; font-style: normal; color: var(--s-mut); }
.dv-tabs b { color: var(--s-ink); background: var(--s-line); }
.mk-screen [style*="animation-name"], .mp-screen [style*="animation-name"] { animation-duration: 12s; animation-iteration-count: infinite; animation-fill-mode: both; animation-timing-function: ease; }
'''

CSS_BP = r'''
/* ----- Business Phone device screens ----- */
.bp-clip { z-index: 2; overflow: hidden; }
.bp-list { position: absolute; left: 0; right: 0; top: 0; }
.bp-row { position: absolute; left: 0; right: 0; display: flex; align-items: center; gap: 1.2cqw; padding: 0 .6cqw; border-bottom: 1px solid var(--s-line); }
.bp-row span { flex: 1; min-width: 0; } .bp-row b { display: block; font-size: 1.4cqw; } .bp-row small { display: block; margin-top: .3cqw; font-size: 1.1cqw; color: var(--s-mut); white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.bp-row em { font-style: normal; font-size: 1.2cqw; font-weight: 700; color: var(--s-mut); font-variant-numeric: tabular-nums; }
.bp-ic { width: 3.2cqw; height: 3.2cqw; flex: none; border-radius: 50%; display: grid; place-items: center; font-style: normal; font-size: 1.4cqw; font-weight: 800; }
.bp-ic--out { color: #c084fc; background: rgba(168,85,247,.16); } .bp-ic--in { color: #2fbf7d; background: rgba(30,142,90,.16); }
.bp-ic--int { color: #60a5fa; background: rgba(96,165,250,.15); } .bp-ic--miss { color: #f43f5e; background: rgba(244,63,94,.14); }
.bp-newglow { position: absolute; left: 0; right: 0; top: 0; border-radius: 5px; box-shadow: inset 0 0 0 2px #e9029b; background: rgba(233,2,155,.08); pointer-events: none; }
.bp-num { z-index: 2; display: grid; align-items: center; padding: 0 1.4cqw; border-radius: 5px; border: 1px solid var(--s-line); background: var(--s-bg); font-size: 2cqw; font-weight: 700; letter-spacing: .02em; font-variant-numeric: tabular-nums; }
.bp-num > span { grid-area: 1 / 1; white-space: nowrap; } .bp-num__ph { font-size: 1.4cqw; font-weight: 500; color: var(--s-mut); }
.bp-key { z-index: 2; display: grid; place-items: center; align-content: center; border-radius: 6px; background: var(--s-bg); border: 1px solid var(--s-line); }
.bp-key b { font-size: 2cqw; font-weight: 600; line-height: 1; } .bp-key small { font-size: .85cqw; letter-spacing: .12em; color: var(--s-mut); min-height: 1cqw; }
.bp-callbtn { z-index: 2; display: grid; place-items: center; border-radius: 6px; color: #fff; font-size: 1.4cqw; font-weight: 800; background: #1e8e5a; box-shadow: 0 1cqw 2cqw -1cqw rgba(30,142,90,.8); }
.bp-from { z-index: 2; display: grid; place-items: center; text-align: center; font-size: 1.1cqw; line-height: 1.5; color: var(--s-mut); }
.bp-call { z-index: 4; display: flex; flex-direction: column; align-items: center; padding-top: 3.6cqw; border-radius: 6px; color: #fff; text-align: center; background: radial-gradient(120% 70% at 50% 0%, #6a03fa 0%, #2a0a5e 45%, #0b0620 100%); box-shadow: 0 2cqw 4cqw -2cqw rgba(0,0,0,.7); }
.bp-call__k { position: relative; display: grid; font-size: 1.2cqw; font-weight: 700; letter-spacing: .08em; text-transform: uppercase; color: #e7d6ff; }
.bp-call__k > span { grid-area: 1 / 1; } .bp-call__live { color: #4ade80; }
.bp-call__av { position: relative; margin: 2.4cqw 0 1.6cqw; width: 7.6cqw; height: 7.6cqw; border-radius: 50%; display: grid; place-items: center; font-size: 2.4cqw; font-weight: 800; background: linear-gradient(135deg,#6a03fa,#e9029b); isolation: isolate; }
.bp-call__av::before { content: ""; position: absolute; inset: 0; border-radius: 50%; background: #e9029b; z-index: -1; animation: ring 1.3s ease-out infinite; }
.bp-call b { font-size: 2cqw; } .bp-call small { margin-top: .4cqw; font-size: 1.2cqw; color: #cfc4ee; }
.bp-call .wave { height: 3.2cqw; margin-top: 2cqw; gap: .35cqw; } .bp-call .wave i { width: .4cqw; }
.bp-ctl { position: absolute; left: 1.6cqw; right: 1.6cqw; bottom: 2cqw; display: grid; grid-template-columns: repeat(4, 1fr); gap: .8cqw; }
.bp-ctl i { padding: 1.2cqw 0; border-radius: 5px; font-style: normal; font-size: 1.15cqw; font-weight: 700; background: rgba(255,255,255,.12); }
.bp-ctl .end { background: #e5304d; }
.bp-pop { position: absolute; left: 1.6cqw; right: 1.6cqw; bottom: 7.4cqw; display: grid; gap: .5cqw; padding: 1.2cqw; border-radius: 6px; text-align: left; background: #fff; color: #120b2e; box-shadow: 0 1.6cqw 3cqw -1cqw rgba(0,0,0,.6); }
.bp-pop > span { font-size: 1cqw; font-weight: 800; letter-spacing: .1em; text-transform: uppercase; color: #6b6782; }
.bp-pop i { display: flex; justify-content: space-between; align-items: center; padding: .8cqw 1cqw; border-radius: 4px; font-style: normal; font-size: 1.25cqw; font-weight: 700; background: #f3f0fb; }
.bp-pop i small { font-size: 1cqw; font-weight: 600; color: #6b6782; margin: 0; }
.bp-pop i.hot { color: #fff; background: linear-gradient(110deg,#6a03fa,#e9029b); } .bp-pop i.hot small { color: rgba(255,255,255,.85); }
.bp-toast { position: absolute; left: 1.6cqw; right: 1.6cqw; bottom: 7.4cqw; padding: 1.2cqw; border-radius: 5px; font-size: 1.3cqw; font-weight: 800; color: #4ade80; background: rgba(30,142,90,.2); border: 1px solid rgba(74,222,128,.4); }
'''

CSS_BS = r'''
/* ----- Business SMS device screens ----- */
.bs-tabs { z-index: 2; display: flex; align-items: center; gap: 2.4cqw; border-bottom: 1px solid var(--s-line); font-size: 1.3cqw; }
.bs-tabs i { font-style: normal; color: var(--s-mut); } .bs-tabs b { position: relative; height: 100%; display: flex; align-items: center; } .bs-tabs b::after { content: ""; position: absolute; left: 0; right: 0; bottom: -1px; height: 2px; background: linear-gradient(90deg,#6a03fa,#e9029b); }
.bs-tpl { z-index: 2; display: grid; grid-template-columns: 1fr auto; align-content: center; column-gap: 1cqw; padding: 0 1.4cqw; border-radius: 6px; background: var(--s-card); border: 1px solid var(--s-line); }
.bs-tpl b { font-size: 1.4cqw; } .bs-tpl small { grid-column: 1; margin-top: .3cqw; font-size: 1.1cqw; color: var(--s-mut); }
.bs-tpl em { grid-row: 1 / 3; grid-column: 2; align-self: center; font-style: normal; font-size: 1.05cqw; font-weight: 700; color: #2fbf7d; }
.bs-tpl[style*="animation-name"] { z-index: 3; border: 2px solid #e9029b; box-shadow: 0 0 0 .4cqw rgba(233,2,155,.15); }
.bs-field { z-index: 2; display: flex; align-items: center; gap: 1.2cqw; padding: 0 1.2cqw; border-radius: 5px; border: 1px solid var(--s-line); background: var(--s-bg); font-size: 1.25cqw; }
.bs-field > span { width: 6.4cqw; flex: none; color: var(--s-mut); font-weight: 600; }
.bs-field b { display: grid; font-weight: 600; } .bs-field b > span { grid-area: 1 / 1; } .bs-muted { color: var(--s-mut); font-weight: 500; }
.bs-msg { z-index: 2; padding: 1.2cqw 1.4cqw; border-radius: 5px; border: 1px solid var(--s-line); background: var(--s-bg); font-size: 1.45cqw; line-height: 1.6; }
.bs-ph { position: relative; display: inline-grid; } .bs-ph > span { grid-area: 1 / 1; white-space: nowrap; }
.bs-ph__raw, .bs-ph__val { display: inline-block; vertical-align: bottom; overflow: hidden; white-space: nowrap; }
.bs-ph__raw { padding: 0 .4cqw; border-radius: 3px; color: #a855f7; background: rgba(168,85,247,.14); font-family: ui-monospace, monospace; font-size: .9em; }
.bs-ph__val { padding: 0 .4cqw; border-radius: 3px; font-weight: 800; color: #e9029b; background: rgba(233,2,155,.12); }
.bs-add { z-index: 2; display: grid; place-items: center; border-radius: 5px; border: 1px dashed #a855f7; font-size: 1.25cqw; font-weight: 700; color: #a855f7; }
.bs-thumb { z-index: 2; border-radius: 5px; background: linear-gradient(140deg,#2a0a6e 0%,#6a03fa 45%,#e9029b 100%); box-shadow: inset 0 0 0 .35cqw rgba(255,255,255,.75); }
.bs-count { z-index: 2; display: grid; justify-items: end; align-items: center; font-size: 1.25cqw; font-weight: 700; color: var(--s-mut); }
.bs-count > span { grid-area: 1 / 1; } .bs-k1 { color: #e9029b; }
.bs-check { z-index: 2; display: grid; align-items: center; padding: 0 1.4cqw; border-radius: 5px; font-size: 1.3cqw; font-weight: 700; background: var(--s-line); }
.bs-check > span { grid-area: 1 / 1; display: flex; align-items: center; gap: .8cqw; } .bs-ok { color: #2fbf7d; }
.bs-spin i { width: 1.6cqw; height: 1.6cqw; border-radius: 50%; border: .3cqw solid rgba(168,85,247,.25); border-top-color: #a855f7; animation: bs-rot .8s linear infinite; }
@keyframes bs-rot { to { transform: rotate(360deg); } }
.bs-send { z-index: 2; display: grid; place-items: center; border-radius: 6px; color: #fff; font-size: 1.5cqw; font-weight: 800; background: linear-gradient(110deg,#6a03fa,#e9029b); box-shadow: 0 1cqw 2cqw -1cqw rgba(233,2,155,.8); }
.bs-send > span { grid-area: 1 / 1; }
.bs-toast { z-index: 2; display: grid; place-items: center; border-radius: 5px; font-size: 1.2cqw; font-weight: 700; color: #2fbf7d; background: rgba(30,142,90,.16); }
.bs-p { position: absolute; inset: 0; display: flex; flex-direction: column; padding-top: 17cqw; }
.bs-p__head { display: grid; justify-items: center; gap: 1cqw; padding: 0 6cqw 3cqw; border-bottom: 1px solid var(--p-line); text-align: center; }
.bs-p__av { width: 13cqw; height: 13cqw; border-radius: 50%; display: grid; place-items: center; font-size: 4.4cqw; font-weight: 800; color: #fff; background: linear-gradient(135deg,#6a03fa,#e9029b); }
.bs-p__head b { font-size: 4.6cqw; } .bs-p__head small { font-size: 3.2cqw; color: var(--p-mut); }
.bs-p__thread { flex: 1; display: flex; flex-direction: column; gap: 2.4cqw; padding: 4cqw 5cqw; }
.bs-p__day { align-self: center; font-size: 3cqw; color: var(--p-mut); }
.bs-p__in { align-self: flex-start; max-width: 82%; padding: 3cqw 3.6cqw; border-radius: 4.4cqw 4.4cqw 4.4cqw 1.2cqw; font-size: 3.9cqw; line-height: 1.4; background: var(--p-card); border: 1px solid var(--p-line); }
.bs-p__img { align-self: flex-start; width: 58%; aspect-ratio: 4 / 3; border-radius: 4cqw; position: relative; overflow: hidden; background: linear-gradient(140deg,#2a0a6e 0%,#6a03fa 45%,#e9029b 100%); }
.bs-p__img span { position: absolute; left: 14%; right: 14%; bottom: 16%; height: 46%; border-radius: 2cqw; background: rgba(255,255,255,.88); }
.bs-p__img span::after { content: "#2041 · PACKED"; position: absolute; inset: 0; display: grid; place-items: center; font-size: 3cqw; font-weight: 800; letter-spacing: .05em; color: #3a03b5; }
.bs-p__typing { align-self: flex-end; display: inline-flex; gap: 1.2cqw; padding: 3cqw 3.6cqw; border-radius: 4.4cqw; background: linear-gradient(110deg,#6a03fa,#b0058f); }
.bs-p__typing i { width: 1.8cqw; height: 1.8cqw; border-radius: 50%; background: #fff; animation: sv-dot 1.2s ease-in-out infinite; }
.bs-p__typing i:nth-child(2) { animation-delay: .15s; } .bs-p__typing i:nth-child(3) { animation-delay: .3s; }
.bs-p__bar { display: flex; align-items: center; justify-content: space-between; margin: 0 4cqw 9cqw; padding: 2.4cqw 2.4cqw 2.4cqw 4cqw; border-radius: 6cqw; border: 1px solid var(--p-line); font-size: 3.4cqw; color: var(--p-mut); }
.bs-p__bar i { width: 7cqw; height: 7cqw; border-radius: 50%; display: grid; place-items: center; font-style: normal; color: #fff; background: linear-gradient(135deg,#6a03fa,#e9029b); }
.bs-p__note { position: absolute; left: 3cqw; right: 3cqw; top: 14cqw; z-index: 6; display: flex; align-items: center; gap: 2.6cqw; padding: 3cqw 3.4cqw; border-radius: 5cqw; color: #120b2e; background: rgba(255,255,255,.92); box-shadow: 0 3cqw 6cqw -2cqw rgba(0,0,0,.5); }
.bs-p__note span:nth-child(2) { flex: 1; min-width: 0; } .bs-p__note b { display: block; font-size: 3.8cqw; } .bs-p__note small { display: block; font-size: 3.2cqw; color: #5f5b73; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.bs-p__note .mp-logo { width: 8cqw; height: 8cqw; border-radius: 2cqw; flex: none; } .bs-p__note em { font-style: normal; font-size: 3cqw; color: #5f5b73; }
@media (prefers-reduced-motion: reduce) { .bp-call, .bp-pop, .bp-toast, .bs-p__note, .bs-p__typing, .bs-spin { display: none; } }
'''

def install(page, html, css_marker, css_text):
    p = ROOT / f"src/pages/{page}.html"; s = p.read_text()
    if '<div class="mbk-wrap' in s:
        a = s.index('    <div class="mbk-wrap'); b = s.index('  </div>\n</section>\n\n<!-- 02')
    else:
        a = s.index('    <div class="sv-visual reveal" data-delay="1"'); b = s.index('  </div>\n</section>\n\n<!-- 02')
    s = s[:a] + "    " + html.strip() + "\n" + s[b:]
    s = s.replace('<div class="container sv-hero__grid">', '<div class="container sv-hero__grid sv-hero__grid--mac">', 1)
    p.write_text(s)

def main():
    bp_html, bp_css = business_phone(); bs_html, bs_css = business_sms()
    install("business-phone", bp_html, None, None); install("business-sms", bs_html, None, None)
    cf = ROOT / "assets/css/site.css"; c = cf.read_text()
    m = "\n/* ===== Service devices: Business Phone + Business SMS ===== */"
    if m in c: c = c[:c.index(m)]
    c = c.rstrip() + "\n" + m + CSS_COMMON + CSS_BP + CSS_BS + "\n".join(bp_css + bs_css) + "\n"
    cf.write_text(c); print("ok", len(bp_css), len(bs_css))

if __name__ == "__main__":
    main()
