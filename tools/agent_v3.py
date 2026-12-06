NEW_FUNC = r'''
# Sources float as tilted stickers all around the bot; the bot "talks" through what it's doing;
# the 5 automation actions are a gamified quest bar ("lead -> deal") that fills up and unlocks checkpoints.
STICKERS = [  # x, y (top-left, stage units 1200 x 660), tilt
    (176, 58, -7), (40, 196, 5), (150, 334, -4), (40, 452, 6),
    (858, 186, 6), (800, 330, -5), (930, 452, 4)]
THOUGHTS = [  # time on, time off, text
    (0.3, 2.0, "Ooh, new leads incoming 👀"), (2.0, 4.0, "Pulling them in… 🧲"), (4.0, 6.1, "Scanning the vibe… 🧠"),
    (6.1, 7.45, "Hot lead! Score 92 🔥"), (7.45, 8.7, "Booked: Tue 11:00 📅"), (8.7, 9.95, "Follow-up sent on WhatsApp 💬"),
    (9.95, 11.2, "HubSpot synced 🔄"), (11.2, 12.4, "Nurturing… almost a yes 💸"), (12.4, END4, "Deal closed. Easy. 😎")]
BOTC = (600, 250)

def card_agent():
    srcs, wires, parts = "", "", ""
    for i, ((k, name, msg, col), (x, y, r)) in enumerate(zip(SOURCES, STICKERS)):
        t = .25 + i * .24
        srcs += (f'<div class="ag-stk" style="--x:{SX(x)};--y:{SY(y)};--r:{r}deg;--c:{col};--d:{-i*.9:.1f}s">'
                 f'<span class="ag-stk__ic">{ic(k)}</span><span class="ag-stk__t"><b>{name}</b><small>{msg}</small></span>'
                 f'<em class="ag-plus" style="{ag_show(f"n{i}", t, 4.0)}">+1 lead</em><i class="ag-hit" style="{ag_glow(f"h{i}", t, .9)}"></i></div>')
        cx, cy = x + 95, y + 27
        mx = (cx + BOTC[0]) / 2; my = min(cy, BOTC[1]) - 70
        d = f"M{cx} {cy} Q {mx:.0f} {my:.0f} {BOTC[0]} {BOTC[1]}"
        s, e = (2.0 + i * .2) / T4, (3.2 + i * .2) / T4
        wires += f'<path class="ag-trail" d="{d}" style="{ag_glow(f"w{i}", 2.0 + i*.2, 1.0)}"/>'
        parts += (f'<circle class="ag-dot" r="6"><animateMotion dur="{T4}s" repeatCount="indefinite" calcMode="spline" keySplines="0 0 1 1;.4 0 .2 1;0 0 1 1" keyTimes="0;{s:.4f};{e:.4f};1" keyPoints="0;0;1;1" path="{d}"/>'
                  f'<animate attributeName="opacity" dur="{T4}s" repeatCount="indefinite" calcMode="discrete" keyTimes="0;{s:.4f};{e:.4f}" values="0;1;0"/></circle>')
    svg = (f'<svg class="ag-svg" viewBox="0 0 1200 660" aria-hidden="true">'
           f'<defs><linearGradient id="ag-wg" x1="0" x2="1"><stop offset="0" stop-color="#6a03fa" stop-opacity=".1"/><stop offset="1" stop-color="#e9029b" stop-opacity=".85"/></linearGradient></defs>'
           f'{wires}{parts}</svg>')
    thoughts = "".join(f'<span style="{ag_show(f"t{i}", a, b)}">{txt}</span>' for i, (a, b, txt) in enumerate(THOUGHTS))
    # quest bar
    qx0, qx1 = 70, 1130; cps = [qx0 + 60 + i * ((qx1 - qx0 - 120) / 4) for i in range(5)]
    fill_frames = []
    for i in range(5):
        on = 6.2 + i * 1.25
        fill_frames.append((on + .9, (cps[i] - qx0) / (qx1 - qx0)))
    kf = [f"0%,{p4(5.9)}{{transform:scaleX(0)}}"]
    prev = 0
    for t, f in fill_frames:
        kf.append(f"{p4(t)}{{transform:scaleX({f:.3f})}}")
    kf.append(f"{p4(12.4)},{p4(END4)}{{transform:scaleX(1)}}{p4(END4 + .4)},100%{{transform:scaleX(1);opacity:0}}")
    ag_css.append("@keyframes ag-fill{" + "".join(kf) + "}")
    quest = ""
    for i, ((k, name, desc, done), cx) in enumerate(zip(ACTIONS, cps)):
        on = 6.2 + i * 1.25
        quest += (f'<div class="ag-cp" style="--x:{SX(cx)};--y:{SY(498)}">'
                  f'<span class="ag-cp__node"><i class="ag-cp__on" style="{ag_show(f"o{i}", on + .9, rise=False)}">✓</i></span>'
                  f'<div class="ag-cp__card"><i class="ag-cp__glow" style="{ag_glow(f"g{i}", on, 1.0)}"></i>'
                  f'<span class="ag-cp__ic">{ic(k)}</span><b>{name}</b><small>{desc}</small>'
                  f'<span class="ag-st"><em class="ag-st__w" style="{ag_hide(f"w0{i}", on)}">Up next</em><em class="ag-st__p" style="{ag_show(f"p{i}", on, on + .9, rise=False)}"><i></i>Processing</em>'
                  f'<em class="ag-st__d" style="{ag_show(f"d{i}", on + .9, rise=False)}">✓ {done}</em></span></div></div>')
    confetti = "".join(f'<i style="--a:{a}deg;--c:{c}"></i>' for a, c in zip(range(0, 360, 30), ["#e9029b","#6a03fa","#fbbf24","#22c55e","#a855f7","#f472b6"]*2))
    stage = f\'\'\'<div class="ag" role="img" aria-label="Animated preview of the planned NetherTech V2 AI Lead Agent: leads pop in from voice calls, WhatsApp, SMS, email, website forms, Google Ads and Meta Ads and fly into the AI bot. The bot scans each lead, then a progress bar fills as it qualifies the lead, books a call, sends follow-ups, updates the CRM and nurtures it into a deal.">
      <div class="ag__bg"><span class="ag__light ag__light--1"></span><span class="ag__light ag__light--2"></span><span class="ag__big" aria-hidden="true">24/7</span>{"".join(f'<i class="ag-p" style="--x:{(13 + i*9.3)%88+4:.1f}%;--s:{.6 + (i%4)*.25:.2f};--d:{-i*1.7:.1f}s;--t:{9 + (i%5)*2}s"></i>' for i in range(12))}</div>
      <div class="ag__grid">
        <span class="ag-badge" style="--x:{SX(470)};--y:{SY(24)}">V2 preview · planned for June 2027</span>
        <div class="ag-status" style="--x:{SX(872)};--y:{SY(40)}">
          <span class="ag-status__live"><i></i>Live</span><b>Your 24/7 AI sales agent</b>
          <span class="ag-status__wave">{"<i></i>"*9}</span>
          <span class="ag-status__auto"><span style="{ag_hide('auto0', 12.4)}">Autopilot on</span><span class="ag-status__done" style="{ag_show('auto1', 12.4, END4, rise=False)}">✓ Done</span></span>
        </div>
        {svg}
        <div class="ag-srcs">{srcs}</div>
__ROBOT__
        <div class="ag-think" style="--x:{SX(706)};--y:{SY(76)}"><span class="ag-think__in">{thoughts}</span></div>
        <div class="ag-win" style="--x:{SX(430)};--y:{SY(150)};{ag_show('win', 12.45)}"><span class="ag-confetti">{confetti}</span><b>🏆 Achievement unlocked</b><small>Lead → customer, on autopilot</small></div>
        <div class="ag-quest">
          <span class="ag-quest__label" style="--x:{SX(70)};--y:{SY(446)}">Lead → deal <i>XP</i></span>
          <span class="ag-quest__track" style="--x:{SX(qx0)};--y:{SY(492)};width:{(qx1-qx0)/12:.3f}%"><i class="ag-quest__fill" style="animation-name:ag-fill"></i></span>
          {quest}
        </div>
      </div>
    </div>\'\'\'
    return stage
'''

NEW_CSS = r'''.ag { --ag-ink: #120b2e; --ag-mut: #5a5578; --ag-card: rgba(255,255,255,.78); --ag-line: rgba(106,3,250,.14); --ag-shadow: 0 16px 34px -18px rgba(106,3,250,.45);
  container-type: inline-size; position: relative; width: 100%; aspect-ratio: 1200 / 660; border-radius: 5px; overflow: hidden; color: var(--ag-ink);
  background: linear-gradient(135deg, #fbf8ff 0%, #f1e8ff 40%, #f6e2ff 70%, #fde6f4 100%); border: 1px solid rgba(106,3,250,.12); }
[data-theme="dark"] .ag { --ag-ink: #f6f2ff; --ag-mut: #c4bbe0; --ag-card: rgba(32,18,68,.82); --ag-line: rgba(233,2,155,.22); --ag-shadow: 0 16px 34px -18px rgba(0,0,0,.7);
  background: linear-gradient(135deg, #1d0f45 0%, #26104f 45%, #3a0a4c 100%); border-color: rgba(233,2,155,.22); }
.ag__bg { position: absolute; inset: 0; pointer-events: none; overflow: hidden; }
.ag__light { position: absolute; width: 55%; aspect-ratio: 1; border-radius: 50%; filter: blur(40px); opacity: .55; animation: ag-drift 14s ease-in-out infinite; }
.ag__light--1 { left: -12%; top: -30%; background: radial-gradient(closest-side, #c084fc, transparent); }
.ag__light--2 { right: -15%; bottom: -35%; background: radial-gradient(closest-side, #f472b6, transparent); animation-delay: -7s; }
@keyframes ag-drift { 50% { transform: translate(8%, 10%) scale(1.1); } }
.ag__big { position: absolute; left: 50%; top: 4%; transform: translateX(-50%); font: 900 30cqw/1 var(--display); letter-spacing: -.06em; color: transparent; -webkit-text-stroke: .18cqw rgba(106,3,250,.16); white-space: nowrap; user-select: none; }
[data-theme="dark"] .ag__big { -webkit-text-stroke-color: rgba(233,2,155,.22); }
.ag-p { position: absolute; left: var(--x); bottom: -4%; width: .6cqw; height: .6cqw; border-radius: 50%; background: #fff; box-shadow: 0 0 1cqw #e9029b; opacity: .7; transform: scale(var(--s)); animation: ag-rise var(--t) linear infinite; animation-delay: var(--d); }
@keyframes ag-rise { to { transform: translateY(-110cqw) scale(var(--s)); opacity: 0; } }
.ag__grid { position: absolute; inset: 0; }
.ag__grid > *, .ag-srcs > *, .ag-quest > * { position: absolute; left: var(--x); top: var(--y); }
.ag-srcs, .ag-quest { position: static !important; }
.ag-svg { left: 0 !important; top: 0 !important; width: 100%; height: 100%; overflow: visible; }
.ag-trail { fill: none; stroke: url(#ag-wg); stroke-width: 2.5; stroke-linecap: round; opacity: 0; }
.ag-dot { fill: #fff; filter: drop-shadow(0 0 6px #e9029b) drop-shadow(0 0 14px #6a03fa); }
/* sticker-style lead sources */
.ag-stk { width: 15.8%; height: 8.2%; display: flex; align-items: center; gap: .9cqw; padding: 0 1cqw 0 .7cqw; border-radius: 5px; background: var(--ag-card); border: 1px solid var(--ag-line); box-shadow: var(--ag-shadow), .35cqw .35cqw 0 var(--c); transform: rotate(var(--r)); animation: ag-wobble 5s ease-in-out infinite; animation-delay: var(--d); backdrop-filter: blur(6px); -webkit-backdrop-filter: blur(6px); }
@keyframes ag-wobble { 0%, 100% { transform: rotate(var(--r)) translateY(0); } 50% { transform: rotate(calc(var(--r) * -.4)) translateY(-.5cqw); } }
.ag-stk__ic { width: 3.1cqw; height: 3.1cqw; flex: none; display: grid; place-items: center; border-radius: 5px; color: #fff; background: var(--c); }
.ag-stk__ic svg { width: 58%; height: 58%; }
.ag-stk__t { min-width: 0; display: grid; } .ag-stk__t b { font-size: 1.2cqw; white-space: nowrap; } .ag-stk__t small { font-size: .88cqw; color: var(--ag-mut); white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.ag-plus { position: absolute; right: -1.2cqw; top: -1.3cqw; padding: .3cqw .65cqw; border-radius: 5px; font-style: normal; font-size: .9cqw; font-weight: 800; color: #fff; background: linear-gradient(110deg,#6a03fa,#e9029b); transform: rotate(8deg); box-shadow: 0 .6cqw 1.2cqw -.4cqw rgba(233,2,155,.8); }
.ag-hit { position: absolute; inset: -2px; border-radius: 5px; box-shadow: 0 0 0 2px #e9029b, 0 0 2cqw rgba(233,2,155,.55); pointer-events: none; }
/* robot */
.ag-bot { width: 22%; aspect-ratio: 300 / 360; }
.ag-bot__float { position: absolute; inset: 0 0 8% 0; animation: ag-float 5s ease-in-out infinite; }
@keyframes ag-float { 50% { transform: translateY(-3%) rotate(-1.5deg); } }
.ag-robot { width: 100%; height: auto; overflow: visible; filter: drop-shadow(0 1.6cqw 2cqw rgba(106,3,250,.35)); }
.ag-eye { transform-box: fill-box; transform-origin: center; animation: ag-blink 4.5s ease-in-out infinite; }
@keyframes ag-blink { 0%, 44%, 50%, 100% { transform: scaleY(1); } 47% { transform: scaleY(.12); } }
.ag-scanbar { animation: ag-scanbar .9s ease-in-out infinite alternate; }
@keyframes ag-scanbar { from { transform: translateY(-34px); } to { transform: translateY(46px); } }
.ag-podring { transform-box: fill-box; transform-origin: center; animation: ag-pod 2.4s ease-in-out infinite; } .ag-podring--r { animation-delay: -1.2s; }
@keyframes ag-pod { 50% { opacity: .45; transform: scale(.85); } }
.ag-ant { transform-box: fill-box; transform-origin: 50% 100%; animation: ag-ant 3s ease-in-out infinite; } .ag-ant--r { animation-delay: -1.5s; }
@keyframes ag-ant { 50% { transform: rotate(6deg); } }
.ag-scan { position: absolute; left: 8%; right: 8%; top: 6%; height: 80%; overflow: hidden; border-radius: 5px; pointer-events: none; }
.ag-scan::after { content: ""; position: absolute; left: 0; right: 0; top: 0; height: 18%; background: linear-gradient(180deg, transparent, rgba(233,2,155,.32) 50%, transparent); animation: ag-sweep 1.2s ease-in-out infinite alternate; }
@keyframes ag-sweep { from { transform: translateY(-20%); } to { transform: translateY(470%); } }
.ag-halo { position: absolute; left: 10%; right: 10%; top: 12%; height: 62%; border-radius: 50%; background: radial-gradient(closest-side, rgba(168,85,247,.55), rgba(233,2,155,.22) 60%, transparent); filter: blur(1.2cqw); animation: ag-halo 4s ease-in-out infinite; }
@keyframes ag-halo { 50% { opacity: .65; transform: scale(1.06); } }
.ag-ring { position: absolute; left: -12%; right: -12%; top: 52%; height: 22%; border-radius: 50%; border: .25cqw solid transparent; border-top-color: rgba(233,2,155,.85); border-bottom-color: rgba(168,85,247,.6); transform: rotateX(70deg); animation: ag-spin 6s linear infinite; }
.ag-ring--2 { left: -22%; right: -22%; top: 46%; height: 30%; border-top-color: rgba(168,85,247,.7); border-bottom-color: rgba(233,2,155,.4); animation-duration: 10s; animation-direction: reverse; }
@keyframes ag-spin { to { transform: rotateX(70deg) rotate(360deg); } }
.ag-plat { position: absolute; left: 4%; right: 4%; bottom: 0; height: 12%; }
.ag-plat i { position: absolute; inset: 0; border-radius: 50%; background: radial-gradient(closest-side, rgba(255,255,255,.95), rgba(168,85,247,.6) 55%, rgba(233,2,155,.25) 75%, transparent); }
.ag-plat i + i { inset: 18% 18%; background: none; border: .25cqw solid rgba(233,2,155,.8); box-shadow: 0 0 1.6cqw rgba(233,2,155,.75); animation: ag-halo 3s ease-in-out infinite; }
/* the bot's speech bubble */
.ag-think { width: 20%; height: 7.2%; }
.ag-think__in { position: relative; display: grid; height: 100%; padding: 0 1.2cqw; border-radius: 5px 5px 5px 0; background: #fff; color: #120b2e; box-shadow: 0 1.2cqw 2.4cqw -1.2cqw rgba(106,3,250,.55), .3cqw .3cqw 0 #e9029b; transform: rotate(-3deg); }
.ag-think__in::before { content: ""; position: absolute; left: -.9cqw; bottom: 0; border: .5cqw solid transparent; border-right-color: #fff; border-bottom-color: #fff; }
.ag-think__in > span { grid-area: 1 / 1; align-self: center; font-size: 1.18cqw; font-weight: 800; white-space: nowrap; }
/* badge + status stickers */
.ag-badge { width: 21.7%; padding: .55cqw 1cqw; border-radius: 5px; text-align: center; white-space: nowrap; font-size: .95cqw; font-weight: 800; letter-spacing: .1em; text-transform: uppercase; color: #fff; background: #120b2e; transform: rotate(-2deg); box-shadow: .3cqw .3cqw 0 #e9029b; }
[data-theme="dark"] .ag-badge { color: #120b2e; background: #fff; }
.ag-status { width: 24.5%; height: 7%; display: flex; align-items: center; gap: .8cqw; padding: 0 1cqw; border-radius: 5px; color: #fff; background: linear-gradient(110deg,#4a02b0,#6a03fa 45%,#e9029b); box-shadow: 0 1.2cqw 3cqw -1.2cqw rgba(106,3,250,.8), .3cqw .3cqw 0 #120b2e; transform: rotate(3deg); }
[data-theme="dark"] .ag-status { box-shadow: 0 1.2cqw 3cqw -1.2cqw rgba(0,0,0,.8), .3cqw .3cqw 0 #fff; }
.ag-status b { font-size: .95cqw; letter-spacing: .06em; text-transform: uppercase; white-space: nowrap; }
.ag-status__live { display: inline-flex; align-items: center; gap: .4cqw; font-size: .8cqw; font-weight: 800; text-transform: uppercase; }
.ag-status__live i { width: .8cqw; height: .8cqw; border-radius: 50%; background: #4ade80; animation: ag-live 1.6s ease-out infinite; }
@keyframes ag-live { 0% { box-shadow: 0 0 0 0 rgba(74,222,128,.7); } 70% { box-shadow: 0 0 0 .8cqw rgba(74,222,128,0); } 100% { box-shadow: 0 0 0 0 rgba(74,222,128,0); } }
.ag-status__wave { display: flex; align-items: center; gap: .2cqw; height: 1.6cqw; } .ag-status__wave i { width: .22cqw; height: 100%; border-radius: 1px; background: rgba(255,255,255,.85); animation: ag-wave 1s ease-in-out infinite; }
.ag-status__wave i:nth-child(odd) { animation-delay: -.3s; } .ag-status__wave i:nth-child(3n) { animation-delay: -.6s; }
@keyframes ag-wave { 0%, 100% { transform: scaleY(.3); } 50% { transform: scaleY(1); } }
.ag-status__auto { display: grid; margin-left: auto; } .ag-status__auto > span { grid-area: 1 / 1; justify-self: end; padding: .3cqw .55cqw; border-radius: 5px; font-size: .78cqw; font-weight: 800; white-space: nowrap; background: rgba(255,255,255,.18); }
.ag-status__done { background: #22a565 !important; }
/* achievement toast */
.ag-win { width: 28%; padding: 1.4cqw 1.6cqw; border-radius: 5px; text-align: center; color: #fff; background: linear-gradient(110deg,#6a03fa,#e9029b); box-shadow: 0 2cqw 4cqw -1.6cqw rgba(233,2,155,.8), .35cqw .35cqw 0 #120b2e; z-index: 5; }
.ag-win b { display: block; font: 800 1.9cqw/1.1 var(--display); } .ag-win small { display: block; margin-top: .4cqw; font-size: 1.05cqw; opacity: .9; }
.ag-confetti { position: absolute; left: 50%; top: 50%; } .ag-confetti i { position: absolute; width: .8cqw; height: 1.4cqw; border-radius: 1px; background: var(--c); transform: rotate(var(--a)) translateY(0); animation: ag-pop 1.4s ease-out infinite; }
@keyframes ag-pop { 0% { transform: rotate(var(--a)) translateY(0) scale(.4); opacity: 1; } 100% { transform: rotate(var(--a)) translateY(-11cqw) scale(1); opacity: 0; } }
/* quest bar */
.ag-quest__label { font: 800 1.1cqw var(--display); letter-spacing: .1em; text-transform: uppercase; color: var(--ag-ink); }
.ag-quest__label i { font-style: normal; margin-left: .4cqw; padding: .2cqw .5cqw; border-radius: 4px; color: #fff; background: #e9029b; }
.ag-quest__track { height: .7cqw; border-radius: 5px; background: var(--ag-line); overflow: hidden; }
.ag-quest__fill { position: absolute; inset: 0; transform-origin: 0 50%; transform: scaleX(0); background: linear-gradient(90deg,#6a03fa,#e9029b); box-shadow: 0 0 1.4cqw rgba(233,2,155,.7); animation-duration: 15s; animation-iteration-count: infinite; animation-fill-mode: both; animation-timing-function: ease-in-out; }
.ag-cp { width: 0; }
.ag-cp__node { position: absolute; left: -1.3cqw; top: -1.05cqw; width: 2.6cqw; height: 2.6cqw; border-radius: 50%; display: grid; place-items: center; background: var(--ag-card); border: .25cqw solid var(--ag-line); }
.ag-cp__on { width: 100%; height: 100%; border-radius: 50%; display: grid; place-items: center; font-style: normal; font-size: 1.2cqw; font-weight: 900; color: #fff; background: #22a565; box-shadow: 0 0 1.2cqw rgba(34,165,101,.7); }
.ag-cp__card { position: absolute; left: -8.2cqw; top: 2.6cqw; width: 16.4cqw; padding: 1cqw 1cqw .9cqw; border-radius: 5px; background: var(--ag-card); border: 1px solid var(--ag-line); box-shadow: var(--ag-shadow); }
.ag-cp:nth-child(odd) .ag-cp__card { transform: rotate(-1.5deg); } .ag-cp:nth-child(even) .ag-cp__card { transform: rotate(1.5deg); }
.ag-cp__glow { position: absolute; inset: -2px; border-radius: 5px; box-shadow: 0 0 0 2px #e9029b, 0 0 2.4cqw rgba(233,2,155,.45); pointer-events: none; }
.ag-cp__ic { float: left; width: 2.4cqw; height: 2.4cqw; margin: 0 .8cqw .2cqw 0; display: grid; place-items: center; border-radius: 5px; color: #fff; background: linear-gradient(135deg,#6a03fa,#e9029b); }
.ag-cp__ic svg { width: 60%; height: 60%; }
.ag-cp__card b { display: block; font-size: 1.05cqw; line-height: 1.15; } .ag-cp__card small { display: block; clear: both; margin-top: .5cqw; font-size: .82cqw; line-height: 1.3; color: var(--ag-mut); }
.ag-st { position: relative; display: grid; margin-top: .6cqw; }
.ag-st em { grid-area: 1 / 1; justify-self: start; display: inline-flex; align-items: center; gap: .4cqw; padding: .3cqw .55cqw; border-radius: 5px; font-style: normal; font-size: .8cqw; font-weight: 800; white-space: nowrap; }
.ag-st__w { color: var(--ag-mut); background: var(--ag-line); }
.ag-st__p { color: #86198f; background: rgba(192,38,211,.12); } .ag-st__p i { width: .8cqw; height: .8cqw; border-radius: 50%; border: .18cqw solid rgba(192,38,211,.25); border-top-color: #c026d3; animation: bs-rot .8s linear infinite; }
[data-theme="dark"] .ag-st__p { color: #f5d0fe; background: rgba(192,38,211,.28); }
.ag-st__d { color: #fff; background: #22a565; }
.ag [style*="animation-name:ag-"] { animation-duration: 15s; animation-iteration-count: infinite; animation-fill-mode: both; animation-timing-function: ease; }
.ag-stk[style*="animation-name"] { animation-name: ag-wobble !important; }

/* tablet */
@media (max-width: 1000px) { .gs-card--v2 .gs-copy { grid-template-columns: 1fr; grid-template-areas: "meta" "title" "side"; gap: 0; } .gs-card--v2 .gs-v2side { margin-top: 18px; } }
/* mobile: badge, bot (with its bubble), source sticker cloud, quest list, status */
@media (max-width: 760px) {
  .ag { aspect-ratio: auto; padding: 6cqw 4.5cqw 7cqw; }
  .ag__grid { position: relative; display: flex; flex-direction: column; gap: 4cqw; }
  .ag__grid > *, .ag-srcs > *, .ag-quest > * { position: relative; left: auto; top: auto; }
  .ag-srcs, .ag-quest { position: relative !important; }
  .ag-svg, .ag-ring--2, .ag-quest__track, .ag-cp__node { display: none; }
  .ag__big { font-size: 46cqw; top: 22%; }
  .ag-badge { order: 0; width: auto; align-self: center; font-size: 2.8cqw; padding: 1.4cqw 2.4cqw; }
  .ag-think { order: 1; width: auto; height: auto; align-self: center; } .ag-think__in { padding: 2.2cqw 3cqw; height: 9cqw; } .ag-think__in > span { font-size: 3.6cqw; }
  .ag-bot { order: 2; width: 56%; align-self: center; }
  .ag-win { order: 3; width: auto; margin-top: -8cqw; padding: 3cqw; } .ag-win b { font-size: 4.6cqw; } .ag-win small { font-size: 3.2cqw; }
  .ag-srcs { order: 4; display: flex; flex-wrap: wrap; justify-content: center; gap: 3.4cqw 2.6cqw; }
  .ag-stk { width: auto; height: auto; padding: 2cqw 3cqw 2cqw 2cqw; gap: 2cqw; box-shadow: var(--ag-shadow), .8cqw .8cqw 0 var(--c); }
  .ag-stk__ic, .ag-cp__ic { width: 8cqw; height: 8cqw; } .ag-stk__t b { font-size: 3.6cqw; } .ag-stk__t small { display: none; }
  .ag-plus { font-size: 2.6cqw; padding: .8cqw 1.4cqw; right: -2cqw; top: -2.6cqw; }
  .ag-quest { order: 5; display: grid; gap: 3cqw; margin-top: 2cqw; }
  .ag-quest__label { font-size: 3.4cqw; } .ag-quest__label i { padding: .4cqw 1.2cqw; }
  .ag-cp { width: auto; } .ag-cp__card { position: relative; left: auto; top: auto; width: auto; padding: 3cqw; }
  .ag-cp__card b { font-size: 4cqw; } .ag-cp__card small { font-size: 3.2cqw; margin-top: 1.2cqw; } .ag-cp__ic { margin-right: 2.4cqw; }
  .ag-st { margin-top: 2cqw; } .ag-st em { font-size: 2.9cqw; padding: 1cqw 1.6cqw; gap: 1.2cqw; } .ag-st__p i { width: 2.2cqw; height: 2.2cqw; }
  .ag-status { order: 6; width: auto; height: 13cqw; gap: 2.2cqw; padding: 0 3cqw; margin-top: 2cqw; transform: rotate(-1.5deg); }
  .ag-status b { font-size: 3cqw; white-space: normal; } .ag-status__live { font-size: 2.4cqw; } .ag-status__live i { width: 2cqw; height: 2cqw; }
  .ag-status__wave { display: none; } .ag-status__auto > span { font-size: 2.4cqw; padding: .9cqw 1.4cqw; }
  .ag-p { width: 1.4cqw; height: 1.4cqw; }
  .ag-plat i + i { border-width: .6cqw; }
}
'''
