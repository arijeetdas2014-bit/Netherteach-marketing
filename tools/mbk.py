"""Generate the animated 3D MacBook call-flow visual (HTML + CSS) for /call-flows-ivr.
Screen is designed on a 1000 x 625 grid (16:10); everything is placed in % of the screen
and sized in cqw, so it scales with the laptop."""
import re

T = 12.0  # loop length, seconds
END = 11.0  # everything built fades out here

def X(v): return f"{v/10:.2f}%"
def Y(v): return f"{v/6.25:.3f}%"
def pc(t): return f"{t/T*100:.2f}%"

css = []
html = []

def show(name, on, scale=True):
    a = pc(on); b = pc(on + .35); c = pc(END); d = pc(END + .45)
    t0 = "transform:scale(.86);" if scale else ""
    css.append(f"@keyframes {name}{{0%,{a}{{opacity:0;{t0}}}{b},{c}{{opacity:1;transform:none}}{d},100%{{opacity:0;transform:none}}}}")

# ---------- nodes ----------
nodes = [
    # id, x, y, w, h, color, kind, title, sub, on, glow
    ("in",  480, 78,  230, 56, "hot",    "INCOMING CALL",  "Main line rings",        "+1 (415) 555-0188", None, 5.4),
    ("hr",  480, 178, 230, 64, "#a855f7","BUSINESS HOURS", "Are we open?",           "Mon–Fri · 9:00–18:00", 1.75, 5.65),
    ("mn",  480, 292, 230, 64, "#c026d3","MENU (IVR)",     "Press a key",            "1 Sales · 2 Support · 0 Desk", 3.35, 6.0),
    ("rg",  290, 432, 170, 60, "#d946ef","RING GROUP",     "1 · Sales",              "Rings 2 people", 4.0, 6.95),
    ("qu",  510, 432, 170, 60, "#e9029b","QUEUE",          "2 · Support",            "Callers wait their turn", 4.2, None),
    ("ex",  730, 432, 170, 60, "#1e8e5a","EXTENSION",      "0 · Front desk",         "Ext 100", 4.4, None),
]
for nid, x, y, w, h, col, k, title, sub, on, glow in nodes:
    style = f"left:{X(x)};top:{Y(y)};width:{X(w)};height:{Y(h)}"
    cls = "mk-node mk-node--hot" if col == "hot" else "mk-node"
    if col != "hot": style += f";--c:{col}"
    if on is not None:
        show(f"mk-{nid}", on); style += f";animation-name:mk-{nid}"
    else:
        cls += " mk-static"
    g = ""
    if glow is not None:
        a, b, c = pc(glow - .15), pc(glow + .1), pc(glow + .9)
        css.append(f"@keyframes mkg-{nid}{{0%,{a}{{opacity:0}}{b}{{opacity:1}}{c},100%{{opacity:0}}}}")
        g = f'<i class="mk-glow" style="animation-name:mkg-{nid}"></i>'
    html.append(f'<div class="{cls}" style="{style}">{g}<span class="k">{k}</span><b>{title}</b><small>{sub}</small></div>')

# ---------- links ----------
links = [
    ("l1", "M595 134 V178", 1.9),
    ("l2", "M595 242 V292", 3.5),
    ("l3", "M595 356 V394 H375 V432", 4.0),
    ("l4", "M595 394 V432", 4.2),
    ("l5", "M595 394 H815 V432", 4.4),
]
paths = []
for lid, d, on in links:
    a, b, c, e = pc(on), pc(on + .4), pc(END), pc(END + .45)
    css.append(f"@keyframes mk-{lid}{{0%,{a}{{stroke-dashoffset:1;opacity:1}}{b},{c}{{stroke-dashoffset:0;opacity:1}}{e},100%{{stroke-dashoffset:0;opacity:0}}}}")
    paths.append(f'<path class="mk-line" pathLength="1" d="{d}" style="animation-name:mk-{lid}"/>')
show("mk-open", 3.7, scale=False)
pulse_path = "M595 106 V394 H375 V462"
p0, p1 = 5.3 / T, 7.0 / T
svg = (f'<svg class="mk-svg" viewBox="0 0 1000 625" aria-hidden="true">'
       f'<defs><filter id="mk-gl" x="-80%" y="-80%" width="260%" height="260%"><feGaussianBlur stdDeviation="5"/></filter></defs>'
       + "".join(paths) +
       f'<text class="mk-open" x="605" y="272" style="animation-name:mk-open">OPEN</text>'
       f'<g class="mk-pulse"><circle r="11" filter="url(#mk-gl)"/><circle r="5.5"/>'
       f'<animateMotion dur="{T}s" repeatCount="indefinite" calcMode="linear" keyTimes="0;{p0:.4f};{p1:.4f};1" keyPoints="0;0;1;1" path="{pulse_path}"/>'
       f'<animate attributeName="opacity" dur="{T}s" repeatCount="indefinite" calcMode="discrete" keyTimes="0;{p0:.4f};{(7.25/T):.4f}" values="0;1;0"/>'
       f'</g></svg>')

# ---------- drag ghosts ----------
def ghost(gid, label, color, sx, sy, tx, ty, t0, t1):
    a, b, c, d = pc(t0 - .05), pc(t0), pc(t1), pc(t1 + .12)
    css.append(f"@keyframes mk-{gid}{{0%,{a}{{opacity:0;left:{X(sx)};top:{Y(sy)}}}{b}{{opacity:1;left:{X(sx)};top:{Y(sy)}}}{c}{{opacity:1;left:{X(tx)};top:{Y(ty)}}}{d},100%{{opacity:0;left:{X(tx)};top:{Y(ty)}}}}}")
    return f'<span class="mk-ghost" style="--c:{color};animation-name:mk-{gid}"><i></i>{label}</span>'
ghosts = ghost("g1", "Business hours", "#a855f7", 18, 98, 490, 186, .7, 1.7) + ghost("g2", "Menu (IVR)", "#c026d3", 18, 142, 490, 300, 2.3, 3.3)

# ---------- cursor ----------
cur = [  # time, x, y, pressed
    (0, 300, 560, 0), (.5, 120, 112, 0), (.7, 120, 112, 1), (1.7, 592, 200, 1), (1.85, 592, 200, 0),
    (2.1, 110, 156, 0), (2.3, 110, 156, 1), (3.3, 592, 314, 1), (3.45, 592, 314, 0),
    (4.6, 800, 30, 0), (4.95, 800, 30, 1), (5.15, 800, 30, 0),
    (7.6, 800, 30, 0), (8.0, 925, 30, 0), (8.25, 925, 30, 1), (8.45, 925, 30, 0),
    (10.6, 925, 30, 0), (11.6, 300, 560, 0), (12, 300, 560, 0)]
frames = []
for t, x, y, p in cur:
    frames.append(f"{pc(t)}{{left:{X(x)};top:{Y(y)};transform:scale({.82 if p else 1})}}")
css.append("@keyframes mk-cur{" + "".join(frames) + "}")

# ---------- top bar / toast states ----------
def swap(name, on):  # 0 before `on`, 1 after, back to 0 at END
    a, b, c, d = pc(on), pc(on + .2), pc(END), pc(END + .3)
    css.append(f"@keyframes {name}{{0%,{a}{{opacity:0}}{b},{c}{{opacity:1}}{d},100%{{opacity:0}}}}")
def unswap(name, on):
    a, b, c, d = pc(on), pc(on + .2), pc(END), pc(END + .3)
    css.append(f"@keyframes {name}{{0%,{a}{{opacity:1}}{b},{c}{{opacity:0}}{d},100%{{opacity:1}}}}")
swap("mk-live", 8.3); unswap("mk-draft", 8.3); swap("mk-pub", 8.3)
a, b, c, d = pc(4.95), pc(5.1), pc(5.35), pc(5.5)
css.append(f"@keyframes mk-run{{0%,{a}{{transform:none}}{b}{{transform:scale(.93)}}{c},100%{{transform:none}}}}")
show("mk-toast", 7.15)

steps = ["Business hours", "Menu (IVR)", "Ring group", "Queue", "Voicemail", "Forward", "Message", "Hang up"]
cols = ["#a855f7", "#c026d3", "#d946ef", "#e9029b", "#db2777", "#e9029b", "#6a03fa", "#6b6782"]
side = "".join(f'<span class="mk-step" style="top:{Y(92 + i*44)};--c:{c}"><i></i>{s}</span>' for i, (s, c) in enumerate(zip(steps, cols)))

screen = f'''<div class="mk-screen">
  <div class="mk-top"><span class="mk-brand"><i></i><b>Main line</b> Call flow</span>
    <span class="mk-chip mk-chip--draft">Draft</span><span class="mk-chip mk-chip--live">● Live</span>
    <span class="mk-btn mk-btn--run">Run test call</span><span class="mk-btn mk-btn--pub"><span class="a">Publish</span><span class="b">Published ✓</span></span></div>
  <div class="mk-side"><span class="mk-side__h">ADD A STEP</span></div>
  {side}
  <div class="mk-canvas"></div>
  {svg}
  {"".join(html)}
  {ghosts}
  <div class="mk-toast"><b>✓ Test call passed</b><small>Open · pressed 1 · rang Sales · no errors found</small></div>
  <span class="mk-cursor"><svg viewBox="0 0 24 24"><path d="M5 3l14 8-6.2 1.6L10 19z" fill="#fff" stroke="#120b2e" stroke-width="1.6" stroke-linejoin="round"/></svg><em>Priyanka · admin</em></span>
</div>'''

# ---------- keyboard ----------
rows = [
    [("esc",1.4)] + [("",1)]*12 + [("",1.4)],
    [("",1)]*13 + [("",1.6)],
    [("",1.5)] + [("",1)]*12 + [("",1.1)],
    [("",1.8)] + [("",1)]*11 + [("",1.8)],
    [("",2.3)] + [("",1)]*10 + [("",2.3)],
    [("",1)]*3 + [("",1.25),("",5.6),("",1.25)] + [("",1)]*2 + [("arrows",1.9)],
]
kb = ""
for i, r in enumerate(rows):
    keys = "".join(f'<i style="flex:{w}"></i>' if t != "arrows" else f'<i class="arw" style="flex:{w}"><b></b><b></b></i>' for t, w in r)
    kb += f'<span class="mbk__row{" mbk__row--fn" if i == 0 else ""}">{keys}</span>'


# ---------- iPhone beside the laptop ----------
def window(name, t_on, t_off):
    a, b, c, d = pc(t_on), pc(t_on + .3), pc(t_off), pc(t_off + .3)
    css.append(f"@keyframes {name}{{0%,{a}{{opacity:0;transform:translateY(6%)}}{b},{c}{{opacity:1;transform:none}}{d},100%{{opacity:0;transform:none}}}}")
window("mp-ring", 6.9, 8.55)
window("mp-talk", 8.55, END)
wave = "<i></i>" * 14
phone = f"""<div class="mbp">
        <div class="mbp__back"></div>
        <div class="mbp__side mbp__side--l"><i class="b1"></i><i class="b2"></i><i class="b3"></i></div>
        <div class="mbp__side mbp__side--r"><i class="b4"></i></div>
        <div class="mbp__cap mbp__cap--t"></div><div class="mbp__cap mbp__cap--b"></div>
        <div class="mbp__face"><div class="mbp__glass"><div class="mp-screen">
          <div class="mp-status"><b>9:41</b><span><i></i><i></i><i></i></span></div>
          <span class="mp-island"></span>
          <div class="mp-app">
            <div class="mp-head"><span class="mp-logo"></span><b>NetherTech</b><span class="mp-avail">Available</span></div>
            <div class="mp-me"><span class="mp-av">PB</span><span><b>Priyanka Boral</b><small>Ext 101 · Sales</small></span></div>
            <span class="mp-h">Recent calls</span>
            <div class="mp-rec"><span><b>Front desk</b><small>Internal · Ext 100</small></span><em>2m</em></div>
            <div class="mp-rec"><span><b>+91 98xxx xx455</b><small>Support queue</small></span><em>14m</em></div>
            <div class="mp-rec"><span><b>Voicemail</b><small>Sent to your email</small></span><em>1h</em></div>
          </div>
          <div class="mp-ring">
            <span class="mp-ring__k">Incoming call · Sales</span>
            <span class="mp-ring__av">RK</span>
            <b>Rohan Kapoor</b><small>+1 (415) 555-0188</small>
            <span class="mp-ring__path">Main line → pressed 1 → Sales</span>
            <span class="mp-ring__btns"><i class="no">✕</i><i class="yes">✓</i></span>
          </div>
          <div class="mp-talk">
            <span class="mp-ring__k">On call · Sales</span>
            <span class="mp-ring__av mp-ring__av--still">RK</span>
            <b>Rohan Kapoor</b><small class="mp-tm">00:07</small>
            <span class="wave">{wave}</span>
            <span class="mp-ctl"><i>Mute</i><i>Hold</i><i>Transfer</i></span>
            <span class="mp-end">End</span>
          </div>
          <span class="mp-bar"></span>
        </div></div><span class="mbp__shine"></span></div>
      </div>"""

mac = f'''<div class="mbk-wrap reveal" data-delay="1">
  <div class="mbk" role="img" aria-label="Animation: a call flow being built on a laptop, with a phone beside it. Business hours and an IVR menu are dragged onto the canvas, ring group, queue and extension branches are added, a test call passes and rings the Sales team member's phone, and the flow is published.">
    <div class="mbk__scene">
      <div class="mbk__device">
        <div class="mbk__base">
          <div class="mbk__deck">
            <span class="mbk__grill mbk__grill--l"></span><span class="mbk__grill mbk__grill--r"></span>
            <span class="mbk__kb">{kb}</span>
            <span class="mbk__pad"></span>
          </div>
          <div class="mbk__bottom"></div>
          <div class="mbk__edge mbk__edge--front"><span></span></div>
          <div class="mbk__edge mbk__edge--back"></div>
          <div class="mbk__edge mbk__edge--l"></div>
          <div class="mbk__edge mbk__edge--r"></div>
          <div class="mbk__floor"></div>
        </div>
        <div class="mbk__lid">
          <div class="mbk__lidback"></div>
          <div class="mbk__lidedge mbk__lidedge--top"></div>
          <div class="mbk__lidedge mbk__lidedge--l"></div>
          <div class="mbk__lidedge mbk__lidedge--r"></div>
          <div class="mbk__face"><span class="mbk__notch"><i></i></span>{screen}<span class="mbk__glare"></span></div>
        </div>
      </div>
      {phone}
    </div>
  </div>
</div>'''

base_css = r'''
/* ===== 3D MacBook with animated call-flow builder (Call Flows & IVR hero) ===== */
.page-service .sv-hero__grid--mac { grid-template-columns: .82fr 1.18fr; gap: 48px; }
.page-service .sv-hero__grid--mac > div:first-child { position: relative; z-index: 2; }
.mbk-wrap { position: relative; }
/* All sizes in em; 1em = 1% of the laptop area's width */
.mbk { container-type: inline-size; position: relative; aspect-ratio: 100 / 68; }
@media (max-width: 680px) { .mbk { margin: 0; } .mbk__scene { font-size: .84cqw; } .mbk__device { left: 17em; } .mbp { left: 86em; } }
.mbk__scene { position: absolute; inset: 0; font-size: .9cqw; perspective: 210em; perspective-origin: 50% 30%; }
.mbk__device { --W: 68em; --H: 43.85em; --D: 46em; --T: 1.5em; --LT: .6em;
  --al: #3a3b40; --al-hi: #55565c; --al-lo: #232428; --al-edge: #1c1d20; --key: #0e0e10; --well: #18191c;
  position: absolute; left: 15em; top: 6em; width: var(--W); height: var(--H); transform-style: preserve-3d;
  transform: rotateX(-8deg) rotateY(-14deg); animation: mbk-float 8s ease-in-out infinite; }
[data-theme="light"] .mbk__device { --al: #d4d5d9; --al-hi: #eeeff2; --al-lo: #b6b7bc; --al-edge: #9d9ea4; --key: #141416; --well: #c3c4c8; }
@keyframes mbk-float { 50% { transform: rotateX(-7deg) rotateY(-11deg) translateY(-.6em); } }

/* ----- lid ----- */
.mbk__lid { position: absolute; inset: 0; transform-style: preserve-3d; transform-origin: 50% 100%; transform: rotateX(10deg); }
.mbk__face { position: absolute; inset: 0; border-radius: 1.9em 1.9em .6em .6em; background: #050506; box-shadow: inset 0 0 0 .22em var(--al), inset 0 0 0 .32em #000; padding: 1.75em 2.05em 2.2em; transform: translateZ(.01em); }
.mbk__face .mk-screen { border-radius: .5em .5em .2em .2em; }
.mbk__notch { position: absolute; left: 50%; top: .32em; width: 9em; height: 1.45em; margin-left: -4.5em; border-radius: 0 0 .7em .7em; background: #050506; z-index: 8; }
.mbk__notch i { position: absolute; left: 50%; top: .38em; width: .55em; height: .55em; margin-left: -.275em; border-radius: 50%; background: #16161c; box-shadow: inset 0 0 0 .12em #24242e; }
.mbk__glare { position: absolute; inset: 0; border-radius: inherit; background: linear-gradient(118deg, rgba(255,255,255,.09) 0%, rgba(255,255,255,.02) 30%, transparent 31%); pointer-events: none; z-index: 9; }
.mbk__lidback { position: absolute; inset: 0; border-radius: 1.9em 1.9em .6em .6em; background: linear-gradient(160deg, var(--al-hi), var(--al) 45%, var(--al-lo)); transform: translateZ(calc(var(--LT) * -1)) rotateY(180deg); }
.mbk__lidedge { position: absolute; background: linear-gradient(90deg, var(--al-lo), var(--al-hi) 50%, var(--al-lo)); }
.mbk__lidedge--top { left: 1.2em; right: 1.2em; top: 0; height: var(--LT); transform-origin: 50% 0; transform: rotateX(90deg); }
.mbk__lidedge--l, .mbk__lidedge--r { top: 1.2em; bottom: .4em; width: var(--LT); background: linear-gradient(180deg, var(--al-hi), var(--al-lo)); }
.mbk__lidedge--l { left: 0; transform-origin: 0 50%; transform: rotateY(90deg); }
.mbk__lidedge--r { right: 0; transform-origin: 100% 50%; transform: rotateY(-90deg); }

/* ----- base (a flat box hinged at the lid's bottom edge) ----- */
.mbk__base { position: absolute; left: -.6em; right: -.6em; top: 100%; height: var(--D); transform-style: preserve-3d; transform-origin: 50% 0; transform: rotateX(90deg); }
.mbk__deck { position: absolute; inset: 0; border-radius: .5em .5em 1.6em 1.6em; background: linear-gradient(180deg, var(--al-lo) 0%, var(--al) 6%, var(--al-hi) 100%); box-shadow: inset 0 .15em 0 rgba(255,255,255,.18); }
.mbk__kb { position: absolute; left: 11.6%; right: 11.6%; top: 3.9em; height: 19.8em; display: flex; flex-direction: column; gap: .42em; padding: .55em; border-radius: .5em; background: var(--well); box-shadow: inset 0 .12em .25em rgba(0,0,0,.45); }
.mbk__row { flex: 1; display: flex; gap: .42em; }
.mbk__row--fn { flex: .62; }
.mbk__row i { position: relative; border-radius: .32em; background: linear-gradient(180deg, #1d1d21, var(--key) 70%); box-shadow: 0 .1em 0 rgba(0,0,0,.6), inset 0 .06em 0 rgba(255,255,255,.07); }
.mbk__row .arw { display: flex; flex-direction: column; gap: .2em; background: none; box-shadow: none; }
.mbk__row .arw b { flex: 1; border-radius: .25em; background: linear-gradient(180deg, #1d1d21, var(--key) 70%); box-shadow: 0 .1em 0 rgba(0,0,0,.6); }
.mbk__grill { position: absolute; top: 3.9em; height: 19.8em; width: 4em; background-image: radial-gradient(rgba(0,0,0,.45) .16em, transparent .2em); background-size: .62em .62em; opacity: .7; }
.mbk__grill--l { left: 2.9%; } .mbk__grill--r { right: 2.9%; }
.mbk__pad { position: absolute; left: 50%; top: 25.4em; width: 27.6em; height: 17em; margin-left: -13.8em; border-radius: .9em; background: linear-gradient(180deg, rgba(255,255,255,.05), rgba(0,0,0,.04)); box-shadow: inset 0 0 0 .1em rgba(0,0,0,.28), inset 0 .12em .2em rgba(255,255,255,.06); }
.mbk__bottom { position: absolute; inset: 0; border-radius: .5em .5em 1.6em 1.6em; background: var(--al-edge); transform: translateZ(calc(var(--T) * -1)); }
.mbk__edge { position: absolute; }
.mbk__edge--front { left: 1.4em; right: 1.4em; top: 100%; height: var(--T); transform-origin: 50% 0; transform: rotateX(-90deg); background: linear-gradient(180deg, var(--al-hi) 0%, var(--al) 25%, var(--al-lo) 100%); border-radius: 0 0 .9em .9em; }
.mbk__edge--front span { position: absolute; left: 50%; top: 0; width: 9em; height: .7em; margin-left: -4.5em; border-radius: 0 0 1em 1em; background: var(--al-edge); opacity: .8; }
.mbk__edge--back { left: .4em; right: .4em; top: 0; height: var(--T); transform-origin: 50% 0; transform: rotateX(-90deg) rotateY(180deg); background: var(--al-lo); }
.mbk__edge--l, .mbk__edge--r { top: .4em; bottom: 1.4em; width: var(--T); background: linear-gradient(90deg, var(--al-lo), var(--al)); }
.mbk__edge--l { left: 0; transform-origin: 0 50%; transform: rotateY(90deg); }
.mbk__edge--r { right: 0; transform-origin: 100% 50%; transform: rotateY(-90deg); background: linear-gradient(270deg, var(--al-lo), var(--al)); }
.mbk__floor { position: absolute; left: -6%; right: -6%; top: -4%; bottom: -10%; border-radius: 50%; background: radial-gradient(closest-side, rgba(10,4,30,.55), rgba(106,3,250,.18) 60%, transparent); filter: blur(1.6em); transform: translateZ(calc(var(--T) * -1 - .3em)); }
[data-theme="light"] .mbk__floor { background: radial-gradient(closest-side, rgba(58,3,181,.22), rgba(106,3,250,.08) 60%, transparent); }

/* ----- iPhone ----- */
.mbp { --PW: 17em; --PH: 35em; --PT: .95em; --fr: linear-gradient(135deg,#5d6574,#2f343d 45%,#4a515e); --fr-side: linear-gradient(90deg,#2a2e36,#5b6372 50%,#2a2e36);
  position: absolute; left: 83.5em; top: 26em; width: var(--PW); height: var(--PH); transform-style: preserve-3d; transform: translateZ(6em) rotateY(-20deg) rotateX(-6deg); animation: mbp-float 8s ease-in-out infinite; }
[data-theme="light"] .mbp { --fr: linear-gradient(135deg,#c9d6e6,#9fb2c9 45%,#c3d1e2); --fr-side: linear-gradient(90deg,#8ea2bb,#d5e0ee 50%,#8ea2bb); }
@keyframes mbp-float { 50% { transform: translateZ(6em) rotateY(-16deg) rotateX(-6deg) translateY(-1em); } }
.mbp__face { position: absolute; inset: 0; border-radius: 2.75em; padding: .28em; background: var(--fr); box-shadow: inset 0 0 0 .05em rgba(255,255,255,.35), 0 3em 4em -2em rgba(0,0,0,.6); }
.mbp__glass { height: 100%; border-radius: 2.5em; padding: .6em; background: #030304; }
.mbp__shine { position: absolute; inset: .28em; border-radius: 2.5em; background: linear-gradient(125deg, rgba(255,255,255,.14) 0%, rgba(255,255,255,.03) 34%, transparent 35%); pointer-events: none; }
.mbp__back { position: absolute; inset: 0; border-radius: 2.75em; background: var(--fr); transform: translateZ(calc(var(--PT) * -1)) rotateY(180deg); }
.mbp__side { position: absolute; top: 2.6em; bottom: 2.6em; width: var(--PT); background: var(--fr-side); }
.mbp__side--l { left: 0; transform-origin: 0 50%; transform: rotateY(90deg); }
.mbp__side--r { right: 0; transform-origin: 100% 50%; transform: rotateY(-90deg); }
.mbp__side i { position: absolute; left: -.08em; right: -.08em; border-radius: .2em; background: var(--fr-side); box-shadow: 0 0 0 .04em rgba(0,0,0,.3); }
.mbp__side .b1 { top: 4.4em; height: 1.4em; } .mbp__side .b2 { top: 7.2em; height: 3em; } .mbp__side .b3 { top: 11em; height: 3em; } .mbp__side .b4 { top: 8em; height: 4.6em; }
.mbp__cap { position: absolute; left: 2.6em; right: 2.6em; height: var(--PT); background: var(--fr-side); }
.mbp__cap--t { top: 0; transform-origin: 50% 0; transform: rotateX(-90deg); }
.mbp__cap--b { bottom: 0; transform-origin: 50% 100%; transform: rotateX(90deg); }
.mp-screen { --p-bg: #0d0a1c; --p-card: #17122f; --p-line: rgba(255,255,255,.09); --p-ink: #fff; --p-mut: #a59fc0;
  container-type: inline-size; position: relative; height: 100%; overflow: hidden; border-radius: 2em; background: var(--p-bg); color: var(--p-ink); font-family: var(--font); line-height: 1.25; text-align: left; }
[data-theme="light"] .mp-screen { --p-bg: #f5f3fb; --p-card: #fff; --p-line: rgba(18,11,46,.1); --p-ink: #120b2e; --p-mut: #6b6782; }
.mp-status { display: flex; justify-content: space-between; align-items: center; padding: 5.5cqw 9cqw 0; font-size: 5cqw; }
.mp-status span { display: flex; gap: 1.2cqw; } .mp-status span i { width: 2.4cqw; height: 3.2cqw; border-radius: .5cqw; background: currentColor; } .mp-status span i:nth-child(1) { height: 2cqw; align-self: end; } .mp-status span i:nth-child(3) { width: 6cqw; border-radius: 1cqw; }
.mp-island { position: absolute; left: 50%; top: 3.4cqw; width: 30cqw; height: 8.6cqw; margin-left: -15cqw; border-radius: 6cqw; background: #000; z-index: 5; }
.mp-app { padding: 7cqw 6cqw 0; }
.mp-head { display: flex; align-items: center; gap: 2.4cqw; font-size: 5.4cqw; }
.mp-logo { width: 6.4cqw; height: 4.4cqw; border-radius: 1cqw; background: linear-gradient(110deg,#6a03fa,#e9029b); }
.mp-avail { margin-left: auto; padding: 1.2cqw 2.6cqw; border-radius: 2cqw; font-size: 3.6cqw; font-weight: 700; color: #2fbf7d; background: rgba(30,142,90,.16); }
.mp-me { display: flex; align-items: center; gap: 3cqw; margin-top: 6cqw; padding: 4cqw; border-radius: 3cqw; background: var(--p-card); border: 1px solid var(--p-line); }
.mp-me b, .mp-rec b { display: block; font-size: 4.6cqw; } .mp-me small, .mp-rec small { display: block; margin-top: .6cqw; font-size: 3.6cqw; color: var(--p-mut); }
.mp-av { width: 11cqw; height: 11cqw; border-radius: 50%; display: grid; place-items: center; flex: none; font-size: 4cqw; font-weight: 800; color: #fff; background: linear-gradient(135deg,#6a03fa,#e9029b); }
.mp-h { display: block; margin: 6cqw 0 2.4cqw; font-size: 3.4cqw; font-weight: 800; letter-spacing: .12em; text-transform: uppercase; color: var(--p-mut); }
.mp-rec { display: flex; align-items: center; justify-content: space-between; padding: 3.4cqw 0; border-bottom: 1px solid var(--p-line); }
.mp-rec em { font-style: normal; font-size: 3.6cqw; color: var(--p-mut); }
.mp-ring, .mp-talk { position: absolute; inset: 0; z-index: 3; display: flex; flex-direction: column; align-items: center; padding: 22cqw 8cqw 0; text-align: center; color: #fff; background: radial-gradient(120% 70% at 50% 0%, #6a03fa 0%, #2a0a5e 45%, #0b0620 100%); animation: 12s ease infinite both; }
.mp-ring { animation-name: mp-ring; } .mp-talk { animation-name: mp-talk; }
.mp-ring__k { font-size: 3.8cqw; font-weight: 700; letter-spacing: .08em; text-transform: uppercase; color: #e7d6ff; }
.mp-ring__av { position: relative; margin: 8cqw 0 5cqw; width: 26cqw; height: 26cqw; border-radius: 50%; display: grid; place-items: center; font-size: 8cqw; font-weight: 800; background: linear-gradient(135deg,#6a03fa,#e9029b); isolation: isolate; }
.mp-ring__av::before, .mp-ring__av::after { content: ""; position: absolute; inset: 0; border-radius: 50%; background: #e9029b; z-index: -1; animation: ring 1.3s ease-out infinite; }
.mp-ring__av::after { background: #6a03fa; animation-delay: .65s; }
.mp-ring__av--still::before, .mp-ring__av--still::after { display: none; }
.mp-ring b, .mp-talk b { font-size: 7cqw; } .mp-ring small, .mp-talk small { margin-top: 1.6cqw; font-size: 4.2cqw; color: #cfc4ee; }
.mp-ring__path { margin-top: 5cqw; padding: 2cqw 3.6cqw; border-radius: 2cqw; font-size: 3.6cqw; background: rgba(255,255,255,.12); }
.mp-ring__btns { position: absolute; left: 12cqw; right: 12cqw; bottom: 16cqw; display: flex; justify-content: space-between; }
.mp-ring__btns i { width: 17cqw; height: 17cqw; border-radius: 50%; display: grid; place-items: center; font-style: normal; font-size: 7cqw; font-weight: 800; }
.mp-ring__btns .no { background: #e5304d; } .mp-ring__btns .yes { background: #1e8e5a; animation: mp-bounce 1s ease-in-out infinite; }
@keyframes mp-bounce { 50% { transform: translateY(-1.6cqw) scale(1.06); } }
.mp-talk .wave { height: 9cqw; margin: 6cqw 0 0; gap: 1.2cqw; } .mp-talk .wave i { width: 1.4cqw; }
.mp-ctl { display: grid; grid-template-columns: repeat(3,1fr); gap: 2.4cqw; width: 100%; margin-top: 8cqw; }
.mp-ctl i { padding: 3.4cqw 0; border-radius: 2.4cqw; font-style: normal; font-size: 3.6cqw; font-weight: 700; background: rgba(255,255,255,.12); }
.mp-end { margin-top: 5cqw; width: 100%; padding: 3.8cqw 0; border-radius: 2.4cqw; font-size: 4.2cqw; font-weight: 800; background: #e5304d; }
.mp-bar { position: absolute; left: 50%; bottom: 2.4cqw; width: 34cqw; height: 1.4cqw; margin-left: -17cqw; border-radius: 1cqw; background: currentColor; opacity: .5; z-index: 6; }
.mp-ring .mp-bar, .mp-talk + .mp-bar { color: #fff; }

.mk-screen { --s-bg: #0d0a1c; --s-panel: #120e27; --s-card: #17122f; --s-line: rgba(255,255,255,.09); --s-ink: #fff; --s-mut: #a59fc0; --s-dot: rgba(255,255,255,.08);
  container-type: inline-size; position: relative; aspect-ratio: 16 / 10; overflow: hidden; border-radius: 4px; background: var(--s-bg); color: var(--s-ink); font-family: var(--font); line-height: 1.25; text-align: left; }
[data-theme="light"] .mk-screen { --s-bg: #f5f3fb; --s-panel: #ffffff; --s-card: #ffffff; --s-line: rgba(18,11,46,.10); --s-ink: #120b2e; --s-mut: #6b6782; --s-dot: rgba(58,3,181,.13); }
.mk-screen > * { position: absolute; }
.mk-top { left: 0; right: 0; top: 0; height: 9.6%; display: flex; align-items: center; gap: 1.2cqw; padding: 0 1.8cqw; background: var(--s-panel); border-bottom: 1px solid var(--s-line); font-size: 1.35cqw; z-index: 3; }
.mk-brand { display: flex; align-items: center; gap: .8cqw; color: var(--s-mut); margin-right: auto; }
.mk-brand i { width: 2.2cqw; height: 1.4cqw; border-radius: 3px; background: linear-gradient(110deg,#6a03fa,#e9029b); }
.mk-brand b { color: var(--s-ink); font-weight: 700; font-size: 1.5cqw; }
.mk-chip { position: absolute; left: 30%; padding: .45cqw .9cqw; border-radius: 4px; font-size: 1.15cqw; font-weight: 700; }
.mk-chip--draft { background: var(--s-line); color: var(--s-mut); animation: mk-draft 12s linear infinite; }
.mk-chip--live { background: rgba(30,142,90,.18); color: #2fbf7d; animation: mk-live 12s linear infinite; }
.mk-btn { position: relative; padding: .75cqw 1.5cqw; border-radius: 4px; font-size: 1.25cqw; font-weight: 700; white-space: nowrap; }
.mk-btn--run { border: 1px solid var(--s-line); background: var(--s-card); animation: mk-run 12s linear infinite; }
.mk-btn--pub { color: #fff; background: linear-gradient(110deg,#6a03fa,#e9029b); min-width: 11.5cqw; text-align: center; }
.mk-btn--pub .b { position: absolute; inset: 0; display: grid; place-items: center; border-radius: inherit; background: linear-gradient(110deg,#5a02d6,#c2027f); animation: mk-pub 12s linear infinite; }
.mk-side { left: 0; top: 9.6%; bottom: 0; width: 19%; background: var(--s-panel); border-right: 1px solid var(--s-line); z-index: 2; }
.mk-side__h { position: absolute; left: 1.8cqw; top: 2.2%; font-size: 1.05cqw; font-weight: 800; letter-spacing: .12em; color: var(--s-mut); }
.mk-step { left: 1.6cqw; width: 15.8cqw; height: 3.5cqw; z-index: 3; display: flex; align-items: center; gap: .9cqw; padding: 0 1cqw; border-radius: 4px; border: 1px solid var(--s-line); background: var(--s-card); font-size: 1.25cqw; font-weight: 600; }
.mk-step i, .mk-ghost i { width: .9cqw; height: .9cqw; border-radius: 2px; background: var(--c); flex: none; }
.mk-canvas { left: 19%; right: 0; top: 9.6%; bottom: 0; background-image: radial-gradient(var(--s-dot) 1.2px, transparent 1.3px); background-size: 2.4cqw 2.4cqw; }
.mk-svg { inset: 0; width: 100%; height: 100%; overflow: visible; z-index: 1; }
.mk-line { fill: none; stroke: #a855f7; stroke-width: 2.4; stroke-dasharray: 1; stroke-dashoffset: 0; animation: 12s linear infinite both; }
.mk-open { font: 800 11px var(--font); letter-spacing: .1em; fill: #2fbf7d; animation: 12s linear infinite both; }
.mk-pulse circle { fill: #fff; } .mk-pulse circle:first-child { fill: #e9029b; }
.mk-node { z-index: 2; display: flex; flex-direction: column; justify-content: center; padding: 0 1.3cqw; border-radius: 5px; background: var(--s-card); border: 1px solid var(--s-line); border-top: 2px solid var(--c); box-shadow: 0 10px 24px -14px rgba(0,0,0,.5); animation: 12s cubic-bezier(.2,.8,.2,1.2) infinite both; }
.mk-node .k { font-size: .95cqw; font-weight: 800; letter-spacing: .1em; color: var(--c); }
.mk-node b { margin-top: .3cqw; font-size: 1.45cqw; font-weight: 700; }
.mk-node small { margin-top: .2cqw; font-size: 1.1cqw; color: var(--s-mut); white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.mk-node--hot { border: 0; color: #fff; background: linear-gradient(110deg,#6a03fa,#e9029b); }
.mk-node--hot .k, .mk-node--hot small { color: rgba(255,255,255,.85); }
.mk-glow { position: absolute; inset: -3px; border-radius: 7px; box-shadow: 0 0 0 2px #e9029b, 0 0 26px 4px rgba(233,2,155,.6); opacity: 0; animation: 12s linear infinite both; pointer-events: none; }
.mk-ghost { z-index: 4; display: flex; align-items: center; gap: .9cqw; width: 15.8cqw; height: 3.5cqw; padding: 0 1cqw; border-radius: 4px; border: 1px dashed #a855f7; background: var(--s-card); font-size: 1.25cqw; font-weight: 600; box-shadow: 0 16px 30px -12px rgba(106,3,250,.6); transform: rotate(-3deg); animation: 12s ease-in-out infinite both; }
.mk-toast { z-index: 4; right: 2.4%; bottom: 3.6%; display: flex; flex-direction: column; gap: .3cqw; padding: 1.1cqw 1.6cqw; border-radius: 5px; background: rgba(30,142,90,.16); border: 1px solid rgba(47,191,125,.45); backdrop-filter: blur(6px); animation: mk-toast 12s cubic-bezier(.2,.8,.2,1.2) infinite both; }
.mk-toast b { font-size: 1.4cqw; color: #2fbf7d; } .mk-toast small { font-size: 1.1cqw; color: var(--s-mut); }
.mk-cursor { z-index: 6; width: 2.6cqw; transform-origin: 0 0; animation: mk-cur 12s ease-in-out infinite; }
.mk-cursor svg { display: block; width: 100%; filter: drop-shadow(0 2px 3px rgba(0,0,0,.4)); }
.mk-cursor em { position: absolute; right: 1.4cqw; top: 2.6cqw; padding: .3cqw .7cqw; border-radius: 3px; font: normal 700 1cqw var(--font); white-space: nowrap; color: #fff; background: #e9029b; }
@media (max-width: 1000px) { .page-service .sv-hero__grid--mac { grid-template-columns: 1fr; } .mbk { max-width: 820px; margin: 0 auto; } }
@media (prefers-reduced-motion: reduce) {
  .mbk__device, .mbp, .mk-screen *, .mk-screen *::before, .mp-screen *, .mp-screen *::before { animation: none !important; }
  .mp-ring, .mp-talk { display: none; }
  .mk-chip--draft, .mk-ghost, .mk-cursor, .mk-pulse, .mk-glow { display: none; }
}
'''

if __name__ == "__main__":
    import pathlib
    root = pathlib.Path("/home/claude/netherteach-marketing")
    page = root / "src/pages/call-flows-ivr.html"
    s = page.read_text()
    key = '    <div class="mbk-wrap' if '<div class="mbk-wrap' in s else '    <div class="sv-visual reveal" data-delay="1" aria-label="Example call flow'
    start = s.index(key)
    end = s.index('  </div>\n</section>\n\n<!-- 02')
    s = s[:start] + "    " + mac.replace("\n", "\n    ") + "\n" + s[end:]
    s = s.replace('<div class="container sv-hero__grid">', '<div class="container sv-hero__grid sv-hero__grid--mac">', 1)
    page.write_text(s)
    cssf = root / "assets/css/site.css"
    c = cssf.read_text()
    marker = "\n/* ===== 3D MacBook with animated call-flow builder"
    if marker in c: c = c[:c.index(marker)]
    c = c.rstrip() + "\n" + base_css + "\n".join(css) + "\n"
    cssf.write_text(c)
    print("ok", len(css), "keyframes")
