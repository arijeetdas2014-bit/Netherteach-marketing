"""Homepage hero: 3D MacBook (NetherTech dashboard) + iPhone (the caller's side of the same call).
12 s loop. Rohan calls the main line, presses 1, Priyanka's dashboard rings, she answers, the call ends and is logged."""
import sys, pathlib
sys.path.insert(0, "/home/claude/tools")
import devpages as dp

ROOT = pathlib.Path("/home/claude/netherteach-marketing")
box, Anim, CUR, END = dp.box, dp.Anim, dp.CUR_SVG, dp.END

def build():
    a = Anim("hh")
    side = '<div class="mk-side"><span class="mk-side__h">MENU</span></div>' + "".join(
        f'<span class="dv-nav{" dv-nav--on" if i == 0 else ""}" style="{box(16, 92 + i*44, 158, 34)}">{t}</span>'
        for i, t in enumerate(["Dashboard", "Calls", "Call flows", "Messages", "Team", "Settings"]))
    kpis = [("Answered today", ("46", "47"), 8.3), ("Missed", ("0", None), None), ("In queue", ("2", "1"), 2.7), ("Avg. answer", ("6s", None), None)]
    kh = ""
    for i, (k, (v0, v1), t) in enumerate(kpis):
        val = (f'<b class="hh-sw"><span style="{a.hide(f"k{i}a", t)}">{v0}</span><span style="{a.show(f"k{i}b", t, rise=False)}">{v1}</span></b>' if v1 else f"<b>{v0}</b>")
        kh += f'<div class="hn-kpi" style="{box(205 + i*196, 136, 182, 86)}"><span>{k}</span>{val}</div>'
    rows = [("Rohan Kapoor", "Main line → 1 Sales", "Priyanka · 101", "2:14"), ("Acme Supplies", "Sales ring group", "Sara · 102", "6:37"),
            ("+91 98xxx xx455", "Support queue", "Meera · 105", "3:02"), ("Front desk", "Internal", "Priyanka · 101", "0:48"),
            ("+1 (646) 555-0123", "After hours → voicemail", "Emailed to you", "0:31"), ("Bright Dental", "Main line → 2 Support", "Dev · 103", "4:10")]
    n = len(rows)
    rh = "".join(f'<div class="hh-row" style="top:{i/n*100:.3f}%;height:{100/n:.3f}%"><b>{c}</b><span>{r}</span><span>{w}</span><em>{l}</em></div>' for i, (c, r, w, l) in enumerate(rows))
    slide = a.n("slide"); s0, s1 = dp.pc(8.45), dp.pc(8.85); e0, e1 = dp.pc(END), dp.pc(END + .3)
    a.css.append(f"@keyframes {slide}{{0%,{s0}{{transform:translateY(-{100/n:.3f}%)}}{s1},{e0}{{transform:none}}{e1},100%{{transform:translateY(-{100/n:.3f}%)}}}}")
    glow = a.show("newrow", 8.6, rise=False)
    screen = f'''<div class="mk-screen hh-screen">
      {dp.top("Dashboard", '<span class="dv-avail">● Available</span><span class="dv-user"><i>PB</i>Priyanka Boral · 101</span>')}
      {side}
      <div class="mk-canvas dv-plain"></div>
      <div class="hh-hello" style="{box(205, 74, 560, 54)}"><b>Good morning, Priyanka Boral 👋</b><small>Sales · Ext 101 · Main line +1 (415) 555-0188</small></div>
      {kh}
      <div class="dv-card" style="{box(205, 238, 775, 366)}"><span class="dv-card__h">Recent calls</span></div>
      <div class="hh-thead" style="{box(221, 278, 743, 30)}"><span>Caller</span><span>Route</span><span>Answered by</span><span>Length</span></div>
      <div class="bp-clip" style="{box(221, 310, 743, 285)}"><div class="bp-list" style="height:{n/5*100:.3f}%;animation-name:{slide}">{rh}<span class="bp-newglow" style="height:{100/n:.3f}%;{glow}"></span></div></div>
      <div class="hn-ring hh-ring" style="{box(612, 22, 372, 140)};{a.show('ring', .95, 2.7)}">
        <div class="hn-ring__top"><i class="hn-ring__ic">✆</i><span><b>Incoming call · Sales</b><small>Rohan Kapoor · +1 (212) 555-0147<br>Main line → pressed 1 → Sales</small></span></div>
        <div class="hn-ring__btns"><span class="no">Decline</span><span class="yes" style="{a.press('ans', 2.45)}">Answer</span></div>
      </div>
      <div class="hh-call" style="{box(640, 22, 344, 150)};{a.show('call', 2.75, 8.25)}">
        <div class="hh-call__top"><span class="hh-call__av">RK</span><span><b>Rohan Kapoor</b><small class="hh-live">● On call · 00:42</small></span></div>
        <span class="wave">{"<i></i>"*20}</span>
        <span class="hh-call__ctl"><i>Mute</i><i>Hold</i><i>Transfer</i><i class="end" style="{a.press('end', 8.0)}">End</i></span>
      </div>
      <span class="hn-logged" style="{box(640, 22, 344, 44)};{a.show('logged', 8.35, 10.6)}">✓ Call logged · 2:14 · Rohan Kapoor</span>
      <span class="mk-cursor" style="{a.cursor([(0,470,560,0),(2.1,925,135,0),(2.45,925,135,1),(2.6,925,135,0),(7.6,946,150,0),(8.0,946,150,1),(8.15,946,150,0),(10.2,946,150,0),(11.3,470,560,0),(12,470,560,0)])}">{CUR}<em>Priyanka · admin</em></span>
    </div>'''
    phone = f'''<div class="hcp">
        <div class="hp-calling" style="{a.hide('pc', 2.75)}">
          <span class="hp-k">Calling…</span><span class="hp-av">KT</span><b>Kapoor Traders</b><small>+1 (415) 555-0188</small>
          <span class="hp-menu"><span style="{a.hide('m1', .55)}">🔊 "Press 1 for Sales, 2 for Support"</span><span style="{a.show('m2', .55, 2.75, rise=False)}">You pressed 1 · ringing Sales…</span></span>
          <span class="hp-pad">{"".join(f'<i class="{"hp-hit" if k == "1" else ""}" style="{a.press("k1", .45) if k == "1" else ""}">{k}</i>' for k in "123456789*0#")}</span>
        </div>
        <div class="hp-talk" style="{a.show('pt', 2.75, 8.25)}">
          <span class="hp-k">Connected · Sales</span><span class="hp-av hp-av--still">PB</span><b>Priyanka Boral</b><small>Kapoor Traders · Sales</small>
          <span class="wave">{"<i></i>"*14}</span>
          <span class="mp-ctl"><i>Mute</i><i>Keypad</i><i>Speaker</i></span><span class="mp-end">End</span>
        </div>
        <div class="hp-ended" style="{a.show('pe', 8.25)}"><span class="hp-k">Call ended</span><b>2:14</b><small>Kapoor Traders · Sales</small></div>
      </div>'''
    label = ("Animation: a customer calls the main line on his phone, hears the menu and presses 1. Priyanka's NetherTech dashboard "
             "on the laptop shows the incoming call, she answers in the browser, they talk, and the call is added to Recent calls.")
    html = dp.shell(screen, phone, label).replace('class="mbk-wrap reveal" data-delay="1"', 'class="mbk-wrap mbk-wrap--hero reveal" data-delay="1"').replace('<div class="mbk" ', '<div class="mbk mbk--hero" ')
    return html, a.css

CSS = r'''
/* ===== Homepage hero: 3D MacBook + iPhone ===== */
.hero-dev { position: relative; margin-top: clamp(20px, 4vw, 48px); }
.hero-dev::before { content: ""; position: absolute; left: 10%; right: 10%; top: 10%; bottom: 10%; border-radius: 50%; background: radial-gradient(closest-side, rgba(106,3,250,.35), rgba(233,2,155,.15) 55%, transparent); filter: blur(30px); z-index: -1; }
.mbk--hero { aspect-ratio: 100 / 64; max-width: 1100px; margin: 0 auto; }
.mbk--hero .mbk__scene { font-size: 1cqw; perspective: 220em; perspective-origin: 50% 20%; }
.mbk--hero .mbk__device { left: 12em; top: 3em; transform: rotateX(-6deg) rotateY(-10deg); }
.mbk--hero .mbk__device { animation-name: hh-float; } @keyframes hh-float { 50% { transform: rotateX(-5deg) rotateY(-6deg) translateY(-.6em); } }
.mbk--hero .mbp { left: 78em; top: 21em; transform: translateZ(8em) rotateY(-16deg) rotateX(-4deg); animation-name: hh-pfloat; } @keyframes hh-pfloat { 50% { transform: translateZ(8em) rotateY(-12deg) rotateX(-4deg) translateY(-.9em); } }
@media (max-width: 680px) { .mbk--hero { aspect-ratio: 100 / 76; } .mbk--hero .mbk__scene { font-size: 1.04cqw; } .mbk--hero .mbk__device { left: 11em; top: 4em; } .mbk--hero .mbp { left: 77em; top: 26em; } }
.hh-hello { z-index: 2; display: grid; align-content: center; } .hh-hello b { font-size: 2cqw; font-weight: 800; letter-spacing: -.02em; } .hh-hello small { margin-top: .4cqw; font-size: 1.15cqw; color: var(--s-mut); }
.hh-sw { display: inline-grid !important; } .hn-kpi .hh-sw > span { grid-area: 1 / 1; font-size: inherit; color: inherit; }
.hh-thead, .hh-row { display: grid; grid-template-columns: 1.15fr 1.35fr 1fr .45fr; align-items: center; gap: 1cqw; padding: 0 .8cqw; }
.hh-thead { z-index: 2; font-size: 1cqw; font-weight: 800; letter-spacing: .08em; text-transform: uppercase; color: var(--s-mut); border-bottom: 1px solid var(--s-line); }
.hh-row { position: absolute; left: 0; right: 0; border-bottom: 1px solid var(--s-line); font-size: 1.2cqw; }
.hh-row b { font-weight: 700; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; } .hh-row span { color: var(--s-mut); white-space: nowrap; overflow: hidden; text-overflow: ellipsis; } .hh-row em { font-style: normal; font-weight: 700; text-align: right; font-variant-numeric: tabular-nums; }
.hh-call { z-index: 5; display: flex; flex-direction: column; padding: 1.4cqw; border-radius: 6px; color: #fff; background: radial-gradient(120% 90% at 30% 0%, #6a03fa 0%, #2a0a5e 55%, #0b0620 100%); box-shadow: 0 1.8cqw 3.6cqw -1.2cqw rgba(0,0,0,.6); }
.hh-call__top { display: flex; align-items: center; gap: 1.2cqw; } .hh-call__top b { display: block; font-size: 1.5cqw; } .hh-live { display: block; margin-top: .3cqw; font-size: 1.1cqw; color: #4ade80; }
.hh-call__av { width: 4cqw; height: 4cqw; border-radius: 50%; display: grid; place-items: center; font-size: 1.3cqw; font-weight: 800; background: linear-gradient(135deg,#6a03fa,#e9029b); }
.hh-call .wave { height: 2.6cqw; margin: 1cqw 0 0; gap: .3cqw; justify-content: flex-start; } .hh-call .wave i { width: .35cqw; }
.hh-call__ctl { display: grid; grid-template-columns: repeat(4, 1fr); gap: .5cqw; margin-top: auto; } .hh-call__ctl i { padding: .7cqw 0; border-radius: 4px; text-align: center; font-style: normal; font-size: 1.05cqw; font-weight: 700; background: rgba(255,255,255,.14); } .hh-call__ctl .end { background: #e5304d; }
.hcp > div { position: absolute; inset: 0; display: flex; flex-direction: column; align-items: center; padding: 22cqw 7cqw 0; text-align: center; color: #fff; background: radial-gradient(120% 70% at 50% 0%, #6a03fa 0%, #2a0a5e 45%, #0b0620 100%); }
.hp-k { font-size: 3.8cqw; font-weight: 700; letter-spacing: .08em; text-transform: uppercase; color: #e7d6ff; }
.hp-av { margin: 6cqw 0 4cqw; width: 22cqw; height: 22cqw; border-radius: 50%; display: grid; place-items: center; font-size: 7cqw; font-weight: 800; background: linear-gradient(135deg,#6a03fa,#e9029b); }
.hcp b { font-size: 6.4cqw; } .hcp small { margin-top: 1.4cqw; font-size: 4cqw; color: #cfc4ee; }
.hp-menu { display: grid; margin-top: 5cqw; } .hp-menu > span { grid-area: 1 / 1; padding: 2cqw 3cqw; border-radius: 2cqw; font-size: 3.4cqw; background: rgba(255,255,255,.12); }
.hp-pad { display: grid; grid-template-columns: repeat(3, 1fr); gap: 2.4cqw; width: 78%; margin-top: 6cqw; }
.hp-pad i { aspect-ratio: 1; border-radius: 50%; display: grid; place-items: center; font-style: normal; font-size: 5.4cqw; font-weight: 600; background: rgba(255,255,255,.12); }
.hp-pad .hp-hit { background: #e9029b; box-shadow: 0 0 4cqw rgba(233,2,155,.8); }
.hp-talk .wave { height: 9cqw; margin: 6cqw 0 0; gap: 1.2cqw; } .hp-talk .wave i { width: 1.4cqw; }
.hp-ended b { margin-top: 10cqw; font-size: 12cqw; }
.hcp [style*="animation-name"] { animation-duration: 12s; animation-iteration-count: infinite; animation-fill-mode: both; animation-timing-function: ease; }
@media (prefers-reduced-motion: reduce) { .hh-call, .hn-ring.hh-ring, .hp-calling, .hp-ended { display: none; } .hp-talk { opacity: 1 !important; } }
'''

def main():
    html, css = build()
    p = ROOT / "src/pages/index.html"; s = p.read_text()
    if '<div class="container hero-dev">' in s:
        a = s.index('  <div class="container hero-dev">'); b = s.index("</section>", a)
    else:
        a = s.index('  <div class="container"><div class="stage-wrap hero-stage" data-stage-wrap>'); b = s.index("</section>", a)
    s = s[:a] + '  <div class="container hero-dev">\n    ' + html.strip() + "\n  </div>\n" + s[b:]
    p.write_text(s)
    cf = ROOT / "assets/css/site.css"; c = cf.read_text()
    m = "\n/* ===== Homepage hero: 3D MacBook + iPhone ===== */"
    if m in c: c = c[:c.index(m)]
    c = c.rstrip() + "\n" + CSS.strip("\n") + "\n" + "\n".join(css) + "\n"
    cf.write_text(c); print("ok", len(css))

if __name__ == "__main__":
    main()
