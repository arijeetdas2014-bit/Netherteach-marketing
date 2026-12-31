(() => {
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const root = document.documentElement;
  const reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* ---------- Theme: follows the device until the visitor picks one ---------- */
  const toggle = $('[data-theme-toggle]');
  const label = $('[data-theme-label]');
  const sysQuery = window.matchMedia('(prefers-color-scheme: light)');
  const saved = () => { try { return localStorage.getItem('nt-theme'); } catch { return null; } };
  const paint = (t) => {
    root.setAttribute('data-theme', t);
    if (label) label.textContent = t === 'dark' ? 'Dark' : 'Light';
    if (toggle) toggle.setAttribute('aria-label', t === 'dark' ? 'Switch to light theme' : 'Switch to dark theme');
  };
  paint(root.getAttribute('data-theme') || 'dark');
  sysQuery.addEventListener?.('change', (e) => { if (!saved()) paint(e.matches ? 'light' : 'dark'); });
  if (toggle) toggle.addEventListener('click', (ev) => {
    const next = root.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
    try { localStorage.setItem('nt-theme', next); } catch {}
    if (!document.startViewTransition || reduced) { paint(next); return; }
    const r = toggle.getBoundingClientRect();
    const x = r.left + r.width / 2, y = r.top + r.height / 2;
    const end = Math.hypot(Math.max(x, innerWidth - x), Math.max(y, innerHeight - y));
    const vt = document.startViewTransition(() => paint(next));
    vt.ready.then(() => {
      root.animate({ clipPath: [`circle(0px at ${x}px ${y}px)`, `circle(${end}px at ${x}px ${y}px)`] },
        { duration: 650, easing: 'cubic-bezier(.6,.05,.2,1)', pseudoElement: '::view-transition-new(root)' });
    });
  });

  /* ---------- Mega menu: The Good Stuff ---------- */
  const mega = $('[data-mega]');
  if (mega) {
    const btn = $('[data-mega-btn]', mega); let closeT;
    const set = (open) => { clearTimeout(closeT); mega.classList.toggle('open', open); btn.setAttribute('aria-expanded', String(open)); };
    const hover = window.matchMedia('(hover: hover)');
    btn.addEventListener('click', () => set(!mega.classList.contains('open')));
    mega.addEventListener('mouseenter', () => { if (hover.matches) set(true); });
    mega.addEventListener('mouseleave', () => { if (hover.matches) closeT = setTimeout(() => set(false), 180); });
    mega.addEventListener('focusout', (e) => { if (!mega.contains(e.relatedTarget)) set(false); });
    document.addEventListener('keydown', (e) => { if (e.key === 'Escape' && mega.classList.contains('open')) { set(false); btn.focus(); } });
    document.addEventListener('click', (e) => { if (!mega.contains(e.target)) set(false); });
  }
  /* ---------- Mobile menu: drawer that slides in from the left ---------- */
  const navBtn = $('[data-nav-toggle]'), drawer = $('[data-drawer]'), scrim = $('[data-drawer-scrim]');
  if (navBtn && drawer && scrim) {
    const setOpen = (open) => {
      drawer.classList.toggle('open', open); scrim.classList.toggle('open', open);
      drawer.setAttribute('aria-hidden', String(!open)); navBtn.setAttribute('aria-expanded', String(open));
      document.body.classList.toggle('drawer-lock', open);
      if (open) { scrim.hidden = false; drawer.inert = false; setTimeout(() => $('[data-drawer-close]', drawer).focus(), 60); }
      else { drawer.inert = true; setTimeout(() => { if (!drawer.classList.contains('open')) scrim.hidden = true; }, 400); navBtn.focus({ preventScroll: true }); }
    };
    drawer.inert = true;
    navBtn.addEventListener('click', () => setOpen(!drawer.classList.contains('open')));
    scrim.addEventListener('click', () => setOpen(false));
    $('[data-drawer-close]', drawer).addEventListener('click', () => setOpen(false));
    $$('a', drawer).forEach((a) => a.addEventListener('click', () => setOpen(false)));
    addEventListener('keydown', (e) => { if (e.key === 'Escape' && drawer.classList.contains('open')) setOpen(false); });
    matchMedia('(min-width: 1201px)').addEventListener?.('change', (e) => { if (e.matches) setOpen(false); });
  }

  /* ---------- Scale fixed-size scenes to their container ----------
     On narrow screens a scene would shrink until its text is unreadable, so it
     switches to a "camera": the scene stays at a readable size and the view pans
     to follow the action (the pointer, the block being dragged, the live call). */
  const stages = $$('[data-stage]');
  const cams = new Map();
  const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
  const camApply = (st, snap) => {
    const c = cams.get(st); if (!c) return;
    const tx = clamp(c.x * c.s - c.W / 2, 0, c.w * c.s - c.W), ty = clamp(c.y * c.s - c.H / 2, c.top * c.s, c.h * c.s - c.H);
    if (snap || c.ox == null || reduced) { c.ox = tx; c.oy = ty; } else { c.ox += (tx - c.ox) * 0.07; c.oy += (ty - c.oy) * 0.07; }
    st.style.transform = `translate(${-c.ox.toFixed(1)}px,${-c.oy.toFixed(1)}px) scale(${c.s})`;
  };
  const focus = (st, x, y) => { const c = cams.get(st); if (!c) return; c.x = x; c.y = y; camApply(st); };
  const fit = () => stages.forEach((st) => {
    const wrap = st.parentElement, w = +st.dataset.w, h = +st.dataset.h, W = wrap.clientWidth, f = W / w;
    if (f < +(st.dataset.camBelow || 0.62) && W > 0) {
      const top = +(st.dataset.camTop || 0);
      const s = Math.min(0.85, Math.max(f, W / 470));
      const H = Math.min(Math.round((h - top) * s), Math.round(Math.max(340, W * 1.12)));
      wrap.classList.add('cam'); wrap.style.aspectRatio = 'auto'; wrap.style.height = H + 'px';
      const c = cams.get(st) || { x: w / 2, y: h / 2, ox: null, oy: null };
      Object.assign(c, { s, W, H, w, h, top }); cams.set(st, c); camApply(st, true);
    } else {
      wrap.classList.remove('cam'); wrap.style.aspectRatio = ''; wrap.style.height = '';
      cams.delete(st); st.style.transform = `scale(${f})`;
    }
  });
  fit();
  if ('ResizeObserver' in window) { const ro = new ResizeObserver(fit); stages.forEach((s) => ro.observe(s.parentElement)); }
  else addEventListener('resize', fit);

  /* ---------- Reveal on scroll ---------- */
  const io = 'IntersectionObserver' in window ? new IntersectionObserver((es) => es.forEach((e) => {
    if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
  }), { rootMargin: '0px 0px -8% 0px' }) : null;
  $$('.reveal').forEach((el) => (io ? io.observe(el) : el.classList.add('in')));

  /* Run an animation loop only while its element is on screen */
  const loop = (el, tick) => {
    if (!el) return;
    let on = false, raf = 0, t0 = performance.now(), paused = 0;
    const frame = (now) => { tick((now - t0) / 1000); raf = requestAnimationFrame(frame); };
    const start = () => { if (on) return; on = true; t0 = performance.now() - paused * 1000; raf = requestAnimationFrame(frame); };
    const stop = () => { if (!on) return; on = false; paused = (performance.now() - t0) / 1000; cancelAnimationFrame(raf); };
    if ('IntersectionObserver' in window) new IntersectionObserver(([e]) => (e.isIntersecting ? start() : stop()), { rootMargin: '100px' }).observe(el);
    else start();
    if (reduced) { tick(3); stop(); }
  };
  const ease = (u) => (u < 0.5 ? 2 * u * u : 1 - Math.pow(-2 * u + 2, 2) / 2);
  const path = (K, t) => {
    for (let i = 0; i < K.length - 1; i++) {
      const [t0, x0, y0] = K[i], [t1, x1, y1] = K[i + 1];
      if (t >= t0 && t <= t1) { const u = ease(t1 === t0 ? 1 : (t - t0) / (t1 - t0)); return [x0 + (x1 - x0) * u, y0 + (y1 - y0) * u]; }
    }
    return [K[0][1], K[0][2]];
  };
  const mmss = (s) => String(Math.floor(s / 60)).padStart(2, '0') + ':' + String(s % 60).padStart(2, '0');

  /* ---------- Hero: live dashboard on the MacBook ---------- */
  const ld = $('[data-livedesk]');
  if (ld) {
    const q = (k) => $(`[data-ld-${k}]`, ld);
    const ptr = $('[data-pointer]', ld), ring = q('ring'), call = q('call'), rows = q('rows');
    const K = [[0, 560, 430], [0.7, 560, 430], [1.6, 832, 205], [2.0, 832, 205], [3.0, 520, 400], [5.6, 520, 400], [6.4, 1004, 208], [6.9, 1004, 208], [7.8, 620, 470], [8.6, 620, 470], [9.4, 832, 205], [9.8, 832, 205], [10.8, 480, 330], [12.0, 480, 330], [12.8, 1004, 208], [13.3, 1004, 208], [14, 560, 430]];
    const presses = [[1.6, 1.85], [6.4, 6.65], [9.4, 9.65], [12.8, 13.05]];
    const C = [{ ini: 'JM', caller: '+1 (555) 014-7781', team: 'SALES', route: 'Menu → 1 Sales', len: '4m 51s' }, { ini: 'AL', caller: '+1 (555) 014-3320', team: 'SUPPORT', route: 'Menu → 2 Support · Queue', len: '5m 06s' }];
    const base = [['Ankit · Ext 104', 'Internal call', 'Priyanka Boral · 101', '1m 05s'], ['+1 (555) 014-9902', 'Ring group · Sales', 'Dev · 103', '12m 40s'], ['+1 (555) 014-6610', 'Closed → Voicemail', 'Emailed', '0m 48s'], ['+91 98xxx xx210', 'Outbound', 'Priyanka Boral · 101', '2m 18s'], ['+1 (555) 014-1185', 'Menu → 3 Forward', 'Accounts mobile', '4m 02s']];
    let last = '';
    loop(ld, (T) => {
      const t = T % 14;
      const [x, y] = path(K, t);
      ptr.style.transform = `translate(${x}px,${y}px)`;
      focus(ld, x, y);
      const pressing = presses.some(([a, b]) => t >= a && t < b);
      ptr.classList.toggle('press', pressing);
      const r1 = t >= 0.3 && t < 1.85, o1 = t >= 1.85 && t < 6.65, r2 = t >= 8 && t < 9.65, o2 = t >= 9.65 && t < 13.05;
      const c = r2 || o2 ? C[1] : C[0];
      const secs = o1 ? 252 + Math.floor(t - 1.85) : o2 ? 64 + Math.floor(t - 9.65) : 0;
      ring.classList.toggle('show', r1 || r2); call.classList.toggle('show', o1 || o2);
      q('ini').textContent = q('ini2').textContent = c.ini;
      q('caller').textContent = q('caller2').textContent = c.caller;
      q('team').textContent = 'INCOMING · ' + c.team; q('route').textContent = c.route; q('route2').textContent = 'Connected · ' + c.route;
      q('timer').textContent = mmss(secs);
      q('ans').classList.toggle('press-btn', pressing && (r1 || r2)); q('end').classList.toggle('press-btn', pressing && (o1 || o2));
      const busy = o1 || o2, st = q('status');
      st.textContent = busy ? '● On a call' : '● Available'; st.classList.toggle('busy', busy);
      q('answered').textContent = 46 + (t >= 1.85) + (t >= 9.65); q('queue').textContent = r2 ? 1 : 0;
      const list = [];
      if (o2 || t >= 13.05) list.push([C[1].caller, C[1].route, 'Priyanka Boral · 101', o2 ? '● Live ' + mmss(secs) : C[1].len, o2]);
      if (o1 || t >= 6.65) list.push([C[0].caller, C[0].route, 'Priyanka Boral · 101', o1 ? '● Live ' + mmss(secs) : C[0].len, o1]);
      base.forEach((b) => list.push([...b, false]));
      const html = list.slice(0, 7).map((r) => `<div class="app-row${r[4] ? ' live' : ''}"><b>${r[0]}</b><span class="r2">${r[1]}</span><span>${r[2]}</span><span class="r4">${r[3]}</span></div>`).join('');
      if (html !== last) { rows.innerHTML = html; last = html; }
    });
  }

  /* ---------- Story: words light up in sequence ---------- */
  const story = $('[data-story]');
  if (story) {
    const ws = $$('.w', story);
    loop(story, (T) => {
      const t = T % 9, n = ws.length;
      ws.forEach((w, i) => { const a = i * 0.09; w.classList.toggle('lit', t >= a && t < a + 6.5); });
      if (reduced) ws.forEach((w) => w.classList.add('lit'));
      void n;
    });
  }

  /* ---------- Phone: highlight the step that matches the screen ---------- */
  const phone = $('[data-phone]'), steps = $$('[data-pstep]');
  if (phone && steps.length) loop(phone, () => {
    const anim = phone.getAnimations ? phone.getAnimations()[0] : null;
    const p = anim && anim.currentTime != null ? (anim.currentTime % 12000) / 12000 : 0;
    const i = p < 0.33 ? 0 : p < 0.66 ? 1 : 2;
    steps.forEach((s, k) => s.classList.toggle('on', k === i));
  });

  /* ---------- Drag-and-drop flow builder ---------- */
  const fb = $('[data-flowbuild]');
  if (fb) {
    const q = (k) => $(`[data-fb-${k}]`, fb);
    const ptr = $('[data-pointer]', fb), ghost = q('ghost'), fbCap = $('[data-fb-mcap]');
    const K = [[0, 1080, 780], [0.8, 174, 322], [1.0, 174, 322], [2.0, 800, 418], [2.4, 800, 418], [3.0, 174, 374], [3.2, 174, 374], [4.2, 800, 518], [4.6, 800, 518], [5.2, 174, 426], [5.4, 174, 426], [6.4, 620, 638], [6.9, 620, 638], [7.5, 174, 530], [7.7, 174, 530], [8.7, 1100, 418], [9.1, 1100, 418], [9.9, 1270, 240], [10.4, 1270, 240], [11.4, 1180, 640], [16, 1080, 780]];
    const drags = [[1.0, 2.0, 'Business hours'], [3.2, 4.2, 'Menu (IVR)'], [5.4, 6.4, 'Ring group'], [7.7, 8.7, 'Voicemail']];
    const presses = [[0.8, 1.0], [3.0, 3.2], [5.2, 5.4], [7.5, 7.7], [9.9, 10.15]];
    const drops = [2.0, 4.2, 6.4, 8.7];
    const steps = [[0, 'STEP 1 OF 5', 'Drag “Business hours” onto the canvas.'], [2.4, 'STEP 2 OF 5', 'Drop a menu: press 1 for Sales, 2 for Support.'], [4.6, 'STEP 3 OF 5', 'Add a ring group so the whole Sales team rings.'], [6.9, 'STEP 4 OF 5', 'After hours? Send callers to voicemail.'], [9.1, 'STEP 5 OF 5', 'Hit Publish. That\'s it.'], [10.6, 'DONE IN ABOUT 10 SECONDS', 'Live. Every call now follows your flow.']];
    loop(fb, (T) => {
      const t = T % 16;
      const [x, y] = path(K, t);
      ptr.style.transform = `translate(${x}px,${y}px)`;
      focus(fb, x, y);
      ptr.classList.toggle('press', presses.some(([a, b]) => t >= a && t < b));
      const d = drags.find(([a, b]) => t >= a && t < b);
      ghost.classList.toggle('hide', !d);
      if (d) { ghost.style.left = x - 100 + 'px'; ghost.style.top = y - 28 + 'px'; q('ghost-title').textContent = d[2]; }
      const alive = t < 15.8;
      drops.forEach((a, i) => {
        const n = q('n' + (i + 1));
        n.classList.toggle('hide', !(t >= a && alive));
        n.classList.toggle('pop', t >= a && t - a < 0.18);
        q('w' + (i + 1)).style.strokeDashoffset = alive ? Math.max(0, 1 - Math.max(0, (t - a) / 0.45)) : 1;
      });
      q('t2').classList.toggle('on', t >= 4.6 && alive); q('t3').classList.toggle('on', t >= 6.9 && alive); q('t4').classList.toggle('on', t >= 9.1 && alive);
      const live = t >= 10.6 && t < 15.6;
      q('bolts').classList.toggle('on', live); q('live').classList.toggle('show', live);
      const pub = q('pub');
      pub.textContent = t >= 10.0 && t < 10.6 ? 'Publishing…' : live ? 'Published ✓' : 'Publish';
      pub.classList.toggle('press', t >= 9.9 && t < 10.15); pub.classList.toggle('live', live);
      const b = q('badge'); b.textContent = live ? '● Live' : 'Draft'; b.classList.toggle('live', live);
      const s = steps.filter((s) => t >= s[0]).pop() || steps[0];
      q('stepno').textContent = s[1]; q('caption').textContent = s[2];
      if (fbCap && fbCap.dataset.v !== s[2]) { fbCap.dataset.v = s[2]; fbCap.innerHTML = `<b>${s[1]}</b> ${s[2]}`; }
      q('progress').style.width = Math.min(100, (t / 10.6) * 100) + '%';
    });
  }

  /* ---------- PBX map: cycle example calls and light up their route ---------- */
  const pbx = $('[data-pbx-root]');
  if (pbx) {
    const S = [
      ['+1 (415) 555-0142 called Main line → open → pressed 2 → Support queue → Sara answered', ['a1', 'b', 'c1', 'd2', 'e2']],
      ['+1 (212) 555-0193 called Sales line → open → pressed 1 → Sales ring group → Priyanka Boral answered', ['a2', 'b', 'c1', 'd1', 'e1']],
      ['+91 98xxx xx310 called India line → open → pressed 3 → forwarded to the Accounts mobile', ['a3', 'b', 'c1', 'd3', 'e3']],
      ['+1 (415) 555-0177 called Main line → closed → voicemail → emailed to sales@acme.example', ['a1', 'b', 'c2', 'e5']],
      ['+1 (415) 555-0120 called Main line → open → pressed 0 → Operator → Arjun answered', ['a1', 'b', 'c1', 'd4', 'e4']],
    ];
    const line = $('[data-pbx-line]', pbx), tm = $('[data-pbx-tm]', pbx), cards = $$('[data-pbx]', pbx);
    const mcap = $('[data-pbx-mcap]');
    const centre = (id) => { const c = cards.find((k) => k.dataset.pbx === id); return c ? [c.offsetLeft + c.offsetWidth / 2, c.offsetTop + c.offsetHeight / 2] : [800, 520]; };
    let shown = -1;
    loop(pbx, (T) => {
      const n = Math.floor(T / 2.6);
      const [txt, hot] = S[n % S.length];
      if (cams.has(pbx)) {
        const u = ease(Math.min(1, (T % 2.6) / 2.2)) * (hot.length - 1), i = Math.min(hot.length - 2, Math.floor(u));
        const [x0, y0] = centre(hot[i]), [x1, y1] = centre(hot[i + 1]), k = u - i;
        focus(pbx, x0 + (x1 - x0) * k, y0 + (y1 - y0) * k);
      }
      if (n === shown) return; shown = n;
      if (mcap) mcap.textContent = txt;
      line.textContent = txt; line.classList.remove('swap'); void line.offsetWidth; line.classList.add('swap');
      tm.textContent = 'Just now · call ' + (1204 + n);
      cards.forEach((c) => c.classList.toggle('hot', hot.includes(c.dataset.pbx)));
    });
  }

  /* ---------- Pitch for the boss ---------- */
  const pitch = $('[data-pitch]'), copyBtn = $('[data-copy-pitch]');
  if (pitch && copyBtn) copyBtn.addEventListener('click', async () => {
    const text = pitch.textContent.trim();
    let ok = true;
    try { await navigator.clipboard.writeText(text); } catch { ok = false; }
    if (!ok) location.href = 'mailto:?subject=' + encodeURIComponent('Can we try NetherTech for our calls?') + '&body=' + encodeURIComponent(text);
    const done = $('[data-copy-done]');
    if (done) { done.textContent = ok ? 'Copied! Paste it to your boss.' : ''; setTimeout(() => { done.textContent = ''; }, 4000); }
  });

  /* ---------- Pricing calculator ---------- */

  /* ---------- Currency: USD (PayPal) or INR (Razorpay) ----------
     Same rule as the dashboard's checkout: INR uses the day's ECB reference rate
     (frankfurter) plus a ₹3-per-dollar markup; USD is billed through PayPal. */
  const CUR = (() => {
    const fx = (() => { try { return JSON.parse(document.body.dataset.fx || '{}'); } catch (e) { return {}; } })();
    const KEY = 'nt-cur', RK = 'nt-fx';
    let cur = null, rate = null, failed = false;
    try { cur = localStorage.getItem(KEY); } catch (e) {}
    if (cur !== 'USD' && cur !== 'INR') { const tz = (Intl.DateTimeFormat().resolvedOptions().timeZone || ''); cur = /Kolkata|Calcutta/.test(tz) ? 'INR' : 'USD'; }
    try { const c = JSON.parse(localStorage.getItem(RK) || 'null'); if (c && Date.now() - c.t < 6 * 3600e3 && c.m === (fx.markupInr ?? 3)) rate = c.r; } catch (e) {}
    const listeners = [];
    const money = (v, c) => {
      const d = v < 1 && v > 0 ? Math.min(4, Math.max(2, (String(v).split('.')[1] || '').length)) : v < 100 && v !== Math.round(v) ? 2 : 0;
      const opts = { minimumFractionDigits: d, maximumFractionDigits: d };
      return c === 'INR' ? '₹' + v.toLocaleString('en-IN', opts) : '$' + v.toLocaleString('en-US', opts);
    };
    const convert = (v, from) => {
      if (from === cur) return v;
      if (!rate) return null;
      const r = from === 'USD' ? v * rate : v / rate;
      return r >= 100 ? Math.round(r) : r >= 1 ? Math.round(r * 100) / 100 : Math.round(r * 10000) / 10000;
    };
    const show = (v, from) => { const c = convert(v, from); return c === null ? money(v, from) : money(c, cur); };
    const note = () => cur === 'USD'
      ? 'Prices in US dollars. You pay through PayPal, and a payment processing fee is added at checkout.'
      : rate ? `Prices in rupees at today's rate (₹${(rate).toFixed(2)} per dollar, including the ₹${fx.markupInr ?? 3} markup). You pay through Razorpay, with GST and a payment processing fee added at checkout.`
        : failed ? 'Today’s exchange rate couldn’t load, so dollar plans are shown in USD. Your exact rupee price is shown at checkout through Razorpay.'
        : 'Loading today’s exchange rate…';
    const render = () => {
      document.documentElement.dataset.cur = cur;
      // a price already in the chosen currency keeps the text it was written with
      $$('[data-usd]').forEach((el) => { if (el.dataset.orig == null) el.dataset.orig = el.textContent; el.textContent = cur === 'USD' && el.hasAttribute('data-auto') ? el.dataset.orig : show(+el.dataset.usd, 'USD'); });
      $$('[data-inr]').forEach((el) => { if (el.dataset.orig == null) el.dataset.orig = el.textContent; el.textContent = cur === 'INR' && el.hasAttribute('data-auto') ? el.dataset.orig : show(+el.dataset.inr, 'INR'); });
      $$('[data-cur]').forEach((b) => b.setAttribute('aria-pressed', String(b.dataset.cur === cur)));
      $$('[data-cur-note]').forEach((n) => { n.textContent = note(); });
      listeners.forEach((f) => f());
    };
    // a rate is needed whenever a price on the page is in the other currency
    const needsRate = () => !!$(cur === 'INR' ? '[data-usd], [data-plan-usd], [data-plan-was]' : '[data-inr]');
    const load = () => {
      if (rate || !fx.url) return;
      fetch(fx.url).then((r) => r.json()).then((b) => {
        const ref = +b.rates.INR; if (!(ref > 50 && ref < 200)) throw new Error('rate');
        rate = Math.round((ref + (fx.markupInr ?? 3)) * 10000) / 10000;
        try { localStorage.setItem(RK, JSON.stringify({ r: rate, t: Date.now(), m: fx.markupInr ?? 3 })); } catch (e) {}
        render();
      }).catch(() => { failed = true; render(); });
    };
    document.addEventListener('click', (e) => {
      const b = e.target.closest('[data-cur]'); if (!b) return;
      cur = b.dataset.cur; try { localStorage.setItem(KEY, cur); } catch (e) {}
      render(); if (needsRate()) load();
    });
    render();
    if (needsRate()) load();
    return { get cur() { return cur; }, show, money, convert, on: (f) => listeners.push(f) };
  })();

  /* ---------- D-123: "a browser ran this page" ping, for the site's own page-view counts (no cookie, no id, nothing stored
     in the browser). Pages fetched by bots that don't run scripts never send it. ---------- */
  try { if (navigator.webdriver !== true) { if (!(navigator.sendBeacon && navigator.sendBeacon('/_h'))) fetch('/_h', { method: 'POST', keepalive: true, credentials: 'omit' }).catch(() => {}); } } catch (e) {}

  /* ---------- Visit tracking (consent first). A random click id, like Google's gclid, ties ads → visits → sign-ups ---------- */
  const TRACK = (() => {
    const CKEY = 'nt-consent', IKEY = 'nt-cid', LKEY = 'nt-landing', DAYS90 = 90 * 864e5, listeners = [];
    const endpoint = document.body.dataset.track || '';
    const bar = $('[data-consent]');
    const store = { get: (k) => { try { return JSON.parse(localStorage.getItem(k) || 'null'); } catch (e) { return null; } }, set: (k, v) => { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} }, del: (k) => { try { localStorage.removeItem(k); } catch (e) {} } };
    const PARAMS = { gclid: 'gclid', gbraid: 'gbraid', wbraid: 'wbraid', fbclid: 'fbclid', msclkid: 'msclkid', utm_source: 'utmSource', utm_medium: 'utmMedium', utm_campaign: 'utmCampaign', utm_term: 'utmTerm', utm_content: 'utmContent', kw: 'keyword', mt: 'matchType', cmp: 'campaignId', adg: 'adGroupId', ad: 'adId', net: 'network', dev: 'adsDevice' };
    // Ad / campaign parameters of this page (kept for the session only until the visitor decides).
    const q = new URLSearchParams(location.search);
    const here = {};
    Object.keys(PARAMS).forEach((p) => { const v = q.get(p); if (v) here[PARAMS[p]] = v.slice(0, 300); });
    let landing = null; try { landing = JSON.parse(sessionStorage.getItem(LKEY) || 'null'); } catch (e) {}
    if (!landing || Object.keys(here).length) {
      landing = { ...here, landingPage: location.pathname, referrer: document.referrer && !document.referrer.startsWith(location.origin) ? document.referrer : '' };
      try { sessionStorage.setItem(LKEY, JSON.stringify(landing)); } catch (e) {}
    }
    const consent = () => (store.get(CKEY) || {}).choice || null;
    // Google Analytics 4 (G-8B10K6SJ9G, inside container GTM-KKM9RVL4). Loaded only after Accept on the banner that names
    // Google (choice v2; a v1 "yes" did not mention it, so those visitors are asked again). Ad storage stays off.
    const GA = { box: 'GTM-KKM9RVL4', id: 'G-8B10K6SJ9G', on: false };
    const asked = () => ((store.get(CKEY) || {}).v || 0) >= 2;
    const google = () => {
      if (GA.on || consent() !== 'accepted' || !asked() || navigator.webdriver === true || !/^(www\.)?nethertech\.io$/.test(location.hostname)) return;
      GA.on = true;
      window[`ga-disable-${GA.id}`] = false;
      window.dataLayer = window.dataLayer || [];
      window.gtag = window.gtag || function () { window.dataLayer.push(arguments); };
      window.gtag('consent', 'default', { analytics_storage: 'granted', ad_storage: 'denied', ad_user_data: 'denied', ad_personalization: 'denied' });
      window.gtag('js', new Date());
      const s = document.createElement('script');
      s.async = true; s.src = `https://www.googletagmanager.com/gtm.js?id=${GA.box}`;
      document.head.appendChild(s);
    };
    const googleOff = () => {
      window[`ga-disable-${GA.id}`] = true;
      if (GA.on && window.gtag) window.gtag('consent', 'update', { analytics_storage: 'denied' });
      GA.on = false;
      const base = location.hostname.replace(/^www\./, '');
      document.cookie.split(';').map((c) => c.split('=')[0].trim()).filter((n) => /^_ga(_|$)/.test(n)).forEach((n) => ['', `; domain=.${base}`].forEach((d) => { document.cookie = `${n}=; Max-Age=0; path=/${d}`; }));
    };
    const uuid = () => (crypto.randomUUID ? crypto.randomUUID() : 'xxxxxxxx-xxxx-4xxx-yxxx-xxxxxxxxxxxx'.replace(/[xy]/g, (c) => { const r = crypto.getRandomValues(new Uint8Array(1))[0] & 15; return (c === 'x' ? r : (r & 3) | 8).toString(16); }));
    let cid = null;
    const current = () => {
      if (consent() !== 'accepted') return null;
      const v = store.get(IKEY);
      if (v && v.id && Date.now() - v.at < DAYS90) return v.id;
      return null;
    };
    const send = (kind, extra) => {
      if (!cid || !endpoint) return;
      const body = JSON.stringify({ id: cid, kind, consent: true, consentAt: (store.get(CKEY) || {}).at, page: location.pathname, language: navigator.language, timeZone: Intl.DateTimeFormat().resolvedOptions().timeZone, screen: `${screen.width}x${screen.height}`, webdriver: navigator.webdriver === true, languages: (navigator.languages || []).length, ...extra });
      try { if (navigator.sendBeacon && navigator.sendBeacon(endpoint, new Blob([body], { type: 'text/plain' }))) return; } catch (e) {}
      fetch(endpoint, { method: 'POST', body, keepalive: true, mode: 'cors', credentials: 'omit', headers: { 'Content-Type': 'text/plain' } }).catch(() => {});
    };
    const start = () => {
      cid = current();
      if (!cid) {
        cid = uuid();
        store.set(IKEY, { id: cid, at: Date.now() });
        send('visit', landing || {});
      } else {
        send('page', Object.keys(here).length ? { ...here, referrer: document.referrer } : {});
      }
      listeners.forEach((f) => f());
      engaged();
    };
    // A person moves, scrolls, types or touches; most bots do none of these. Sent once per page.
    let engagedSent = false;
    const engaged = () => {
      if (engagedSent) return;
      const evs = ['pointermove', 'pointerdown', 'scroll', 'keydown', 'touchstart'];
      const t0 = performance.now();
      const on = () => {
        if (engagedSent || !cid || document.visibilityState !== 'visible' || performance.now() - t0 < 800) return;
        engagedSent = true;
        evs.forEach((e) => removeEventListener(e, on, { capture: true }));
        send('engaged');
      };
      evs.forEach((e) => addEventListener(e, on, { capture: true, passive: true }));
    };
    const decide = (choice) => {
      store.set(CKEY, { choice, at: new Date().toISOString(), v: 2 });
      if (bar) bar.hidden = true;
      if (choice === 'accepted') { if (!cid) start(); google(); }
      else { store.del(IKEY); cid = null; googleOff(); listeners.forEach((f) => f()); }
    };
    document.addEventListener('click', (e) => {
      const b = e.target.closest('[data-consent-choice]');
      if (b) return decide(b.dataset.consentChoice);
      if (e.target.closest('[data-consent-open]')) { e.preventDefault(); if (bar) bar.hidden = false; return; }
      // Sign-up clicks
      const a = e.target.closest('a[href*="/signup"]');
      if (a && cid) {
        const plan = a.dataset.signupPlan || (/[?&]plan=([a-z]+)/.exec(a.href) || [])[1] || (a.closest('[data-calc]') ? ($('[data-plan][aria-pressed="true"]') || {}).dataset?.plan : undefined);
        send('cta', { plan, billing: document.documentElement.dataset.bill, label: (a.textContent || '').trim().slice(0, 80) });
      }
    });
    if (consent() === 'accepted') { start(); google(); }
    if (bar && (!consent() || (consent() === 'accepted' && !asked()))) setTimeout(() => { bar.hidden = false; }, 900);
    // Plain sign-up links (not plan buttons) carry the click id too.
    const decorate = () => $$('a[href^="' + (document.body.dataset.signupUrl || '#none') + '"]:not([data-signup-plan]):not([data-cta])').forEach((a) => {
      try { const u = new URL(a.href); if (cid) u.searchParams.set('cid', cid); else u.searchParams.delete('cid'); a.href = u.toString(); } catch (e) {}
    });
    listeners.push(decorate); decorate();
    return { get id() { return cid; }, on: (f) => listeners.push(f) };
  })();

  /* ---------- Billing period: monthly or yearly (yearly discount set in SKYNET, voice plans only) ---------- */
  const BILL = (() => {
    const cfg = (() => { try { return JSON.parse(document.body.dataset.bill || '{}'); } catch (e) { return {}; } })();
    // D-118: the discount is set in SKYNET; the page starts with the built value and takes the live one from the dashboard.
    let off = (cfg.yearlyDiscountPct ?? 10) / 100;
    const KEY = 'nt-bill', listeners = [];
    const pctText = () => String(Math.round(off * 10000) / 100);
    let per = null; try { per = localStorage.getItem(KEY); } catch (e) {}
    if (per !== 'monthly' && per !== 'yearly') per = cfg.default === 'monthly' ? 'monthly' : 'yearly';
    const factor = () => (per === 'yearly' ? 1 - off : 1);
    const price = (usd) => Math.round(usd * factor() * 100) / 100;
    // Signed sign-up links (built at deploy time): signup?c=<token> carries plan + billing period.
    const tokens = (() => { try { return JSON.parse(document.body.dataset.signup || '{}'); } catch (e) { return {}; } })();
    const signupBase = document.body.dataset.signupUrl || '';
    const link = (plan) => { const t = tokens[plan] && tokens[plan][per]; const id = TRACK.id; return (t ? `${signupBase}?c=${t}` : signupBase) + (id ? `${t ? '&' : '?'}cid=${id}` : ''); };
    const render = () => {
      document.documentElement.dataset.bill = per;
      $$('[data-plan-usd]').forEach((el) => { el.textContent = CUR.show(price(+el.dataset.planUsd), 'USD'); });
      $$('[data-plan-was]').forEach((el) => { el.textContent = CUR.show(+el.dataset.planWas, 'USD'); el.hidden = per !== 'yearly'; });
      $$('[data-bill-y]').forEach((el) => { el.textContent = (per === 'yearly' ? el.dataset.billY : el.dataset.billM).replace(/\d+(?:\.\d+)?%/g, pctText() + '%').replace(/\$(\d+(?:\.\d+)?)/g, (m, n) => CUR.show(+n, 'USD')); });
      $$('[data-yearly-pct]').forEach((el) => { el.textContent = pctText(); });
      $$('[data-yearly-usd]').forEach((el) => { el.textContent = CUR.show(Math.round(+el.dataset.yearlyUsd * (1 - off) * 100) / 100, 'USD'); });
      $$('.bill__save').forEach((el) => { el.textContent = `save ${pctText()}%`; });
      $$('[data-bill-pick]').forEach((b) => b.setAttribute('aria-pressed', String(b.dataset.billPick === per)));
      $$('a[data-signup-plan]').forEach((a) => { a.href = link(a.dataset.signupPlan); });
      listeners.forEach((f) => f());
    };
    document.addEventListener('click', (e) => {
      const b = e.target.closest('[data-bill-pick]'); if (!b) return;
      per = b.dataset.billPick; try { localStorage.setItem(KEY, per); } catch (e) {}
      render();
    });
    CUR.on(render); TRACK.on(render); render();
    // Live discount from the dashboard (cached by the server for 5 minutes).
    try {
      const base = new URL(signupBase || 'https://dashboard.nethertech.io/signup');
      fetch(`${base.origin}/api/public/pricing`, { credentials: 'omit' }).then((r) => (r.ok ? r.json() : null)).then((j) => {
        if (j && Number.isFinite(j.yearlyDiscountPct) && j.yearlyDiscountPct >= 0 && j.yearlyDiscountPct <= 50 && j.yearlyDiscountPct / 100 !== off) { off = j.yearlyDiscountPct / 100; render(); }
      }).catch(() => {});
    } catch (e) {}
    return { get per() { return per; }, get off() { return off; }, factor, price, link, on: (f) => listeners.push(f) };
  })();

  const calc = $('[data-calc]');
  if (calc) {
    const plans = JSON.parse(calc.dataset.plans);
    let plan = plans.find((p) => p.code === 'business') || plans[0];
    let users = plan.minUsers;
    const o = (k) => $(`[data-${k}]`, calc);
    const render = () => {
      users = Math.min(Math.max(users, plan.minUsers), plan.maxUsers);
      // D-122: per user, at least 3 / 5 / 10; free numbers per plan.
      o('users').textContent = `${users} users`;
      const unit = BILL.price(plan.price), month = Math.round(users * unit * 100) / 100;
      o('total').textContent = CUR.show(month, 'USD');
      const yl = o('year-line');
      if (yl) yl.textContent = BILL.per === 'yearly'
        ? `${CUR.show(Math.round(month * 12 * 100) / 100, 'USD')} billed once a year · you save ${CUR.show(Math.round(users * plan.price * 12 * BILL.off * 100) / 100, 'USD')}`
        : `Billed monthly · go yearly to save ${CUR.show(Math.round(users * plan.price * 12 * BILL.off * 100) / 100, 'USD')} a year`;
      o('plan-name').textContent = plan.name;
      if (o('packs')) o('packs').textContent = `At least ${plan.minUsers}`;
      o('numbers').textContent = `${plan.numbers} free`;
      o('rate').textContent = `${CUR.show(unit, 'USD')} × ${users} users`;
      if (o('minutes')) o('minutes').textContent = `${plan.minutes.toLocaleString('en-US')} per user`;
      o('minus').disabled = users <= plan.minUsers; o('plus').disabled = users >= plan.maxUsers;
      o('hint').textContent = `${plan.name}: at least ${plan.minUsers} users; each extra user is ${CUR.show(BILL.price(plan.price), 'USD')} a month.`;
      const cta = o('cta'); cta.href = BILL.link(plan.code); cta.querySelector('span').textContent = `Get ${plan.name}`;
      $$('[data-plan]', calc).forEach((b) => b.setAttribute('aria-pressed', String(b.dataset.plan === plan.code)));
    };
    $$('[data-plan]', calc).forEach((b) => b.addEventListener('click', () => { plan = plans.find((p) => p.code === b.dataset.plan); render(); }));
    o('minus').addEventListener('click', () => { users -= 1; render(); });
    o('plus').addEventListener('click', () => { users += 1; render(); });
    CUR.on(render); BILL.on(render);
    render();
  }

  /* ---------- D-138: email list sign-ups go to the NetherTech mail centre too (best effort, never blocks the form) ---------- */
  const mailSignup = (kind, data) => {
    try {
      const origin = new URL(document.body.dataset.signupUrl || 'https://dashboard.nethertech.io/signup').origin;
      fetch(`${origin}/api/v1/public/mail/${kind}`, { method: 'POST', mode: 'cors', credentials: 'omit', keepalive: true, headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ ...data, page: location.pathname }) }).catch(() => {});
    } catch { /* ignore */ }
  };

  /* ---------- Contact form ---------- */
  const form = $('[data-contact-form]');
  if (form) {
    const status = $('[data-form-status]', form);
    const show = (ok, msg) => { status.hidden = false; status.className = `form__status form__status--${ok ? 'ok' : 'err'}`; status.textContent = msg; };
    const params = new URLSearchParams(location.search);
    if (params.get('sent') === '1') show(true, "Thanks! Your message is in. We'll get back to you within one business day.");
    if (params.get('sent') === '0') show(false, 'Sorry, your message could not be sent. Please check the fields and try again.');
    form.addEventListener('submit', async (e) => {
      e.preventDefault();
      const btn = form.querySelector('button[type="submit"]'); btn.disabled = true;
      try {
        const res = await fetch(form.action, { method: 'POST', body: new FormData(form), headers: { Accept: 'application/json' } });
        const data = await res.json().catch(() => ({}));
        if (res.ok && data.ok) {
          // D-138: only people who ticked "product news" are added to NetherTech's email list.
          const fd = new FormData(form);
          if (fd.get('news')) mailSignup('lead', { email: fd.get('email'), name: fd.get('name'), company: fd.get('company'), phone: fd.get('phone'), topic: fd.get('topic'), form: /demo/i.test(String(fd.get('topic') || '')) ? 'demo' : 'contact', optIn: true });
          form.reset(); show(true, "Thanks! Your message is in. We'll get back to you within one business day.");
        }
        else show(false, data.error || 'Sorry, your message could not be sent. Please try again.');
      } catch { show(false, 'Sorry, your message could not be sent. Please check your connection and try again.'); }
      btn.disabled = false;
    });
  }

  /* ---------- Footer: newsletter sign-up, mobile accordion ---------- */
  const sub = $('[data-subscribe]');
  if (sub) {
    const msg = $('[data-subscribe-msg]', sub);
    sub.addEventListener('submit', async (e) => {
      e.preventDefault();
      msg.textContent = 'Sending…';
      try {
        const r = await fetch(sub.action, { method: 'POST', body: new FormData(sub), headers: { Accept: 'application/json' } });
        const j = await r.json().catch(() => ({}));
        msg.textContent = j.message || (r.ok ? "You're in." : 'Sorry, that did not work. Please try again.');
        if (r.ok) { const fd = new FormData(sub); if (!fd.get('website')) mailSignup('subscribe', { email: fd.get('email') }); sub.reset(); }
      } catch { msg.textContent = 'Sorry, that did not work. Please try again.'; }
    });
  }
  if (window.matchMedia('(max-width: 760px)').matches) document.querySelectorAll('.nf-row[open]').forEach((d) => d.removeAttribute('open'));
  document.querySelectorAll('.nf-row > summary').forEach((sm) => sm.addEventListener('click', (e) => { if (!window.matchMedia('(max-width: 760px)').matches) e.preventDefault(); }));


  /* ---------- Contact form: preselect topic from ?topic= ---------- */
  const ftopic = $('#f-topic');
  if (ftopic) {
    const want = new URLSearchParams(location.search).get('topic');
    if (want) Array.from(ftopic.options).forEach((o) => { if (o.text === want) ftopic.value = o.value || o.text; });
  }

  /* ---------- Features overview: filter by status ---------- */
  const ftl = $('[data-ftl]');
  if (ftl) {
    const tabs = Array.from(ftl.querySelectorAll('[data-ft]'));
    tabs.forEach((t) => t.addEventListener('click', () => {
      const f = t.dataset.ft;
      tabs.forEach((x) => x.classList.toggle('on', x === t));
      ftl.querySelectorAll('[data-group]').forEach((g) => {
        let any = false;
        g.querySelectorAll('li').forEach((li) => { const show = f === 'all' || li.dataset.st === f; li.hidden = !show; if (show) any = true; });
        g.hidden = !any;
      });
    }));
  }

  /* ---------- Knowledge base hub: instant search across every article ---------- */
  const kbh = $('[data-kbh]');
  if (kbh) {
    const q = $('[data-kbh-q]', kbh), out = $('[data-kbh-results]', kbh);
    let idx = [];
    try { idx = JSON.parse($('[data-kbh-index]', kbh).textContent); } catch { idx = []; }
    const escH = (t) => t.replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
    const run = () => {
      const words = q.value.toLowerCase().trim().split(/\s+/).filter(Boolean);
      if (!words.length) { out.hidden = true; out.innerHTML = ''; return; }
      const scored = idx.map((a) => {
        const t = a.t.toLowerCase(), k = (a.k + ' ' + a.c).toLowerCase();
        let s = 0;
        for (const w of words) { if (t.includes(w)) s += 3; else if (k.includes(w)) s += 1; else return null; }
        return [s, a];
      }).filter(Boolean).sort((x, y) => y[0] - x[0]).slice(0, 8);
      out.innerHTML = scored.length
        ? scored.map(([, a]) => `<li><a href="${a.u}"><b>${escH(a.t)}</b><small>${escH(a.c)}${a.v === 2 ? ' · Planned' : ''}</small></a></li>`).join('')
        : '<li class="kb-results__none">No answers match that. Try fewer words, or <a href="/contact">ask us</a>.</li>';
      out.hidden = false;
    };
    q.addEventListener('input', run);
    q.addEventListener('keydown', (e) => { if (e.key === 'Escape') { q.value = ''; run(); } if (e.key === 'Enter') { const f = $('a', out); if (f) location.href = f.getAttribute('href'); } });
    document.addEventListener('click', (e) => { if (!kbh.contains(e.target)) out.hidden = true; });
    q.addEventListener('focus', () => { if (q.value.trim()) run(); });
  }

  /* ---------- Help centre: topic sidebar, quick tiles and search across all answers ---------- */
  const hc = $('[data-hc]');
  if (hc) {
    const panels = $$('[data-kb-group]', hc), tabs = $$('[data-hc-tab]'), empty = $('[data-kb-empty]');
    const kbq = $('[data-kb-search]'), hits = $('[data-hc-hits]');
    const ids = panels.map((p) => p.id);
    let current = ids.includes(location.hash.slice(1)) ? location.hash.slice(1) : ids[0];
    const show = (id, scroll) => {
      current = id;
      panels.forEach((p) => p.classList.toggle('is-on', p.id === id));
      tabs.forEach((t) => { const on = t.dataset.hcTab === id; t.classList.toggle('is-on', on); if (on) t.setAttribute('aria-current', 'true'); else t.removeAttribute('aria-current'); });
      const onTab = tabs.find((t) => t.dataset.hcTab === id), strip = $('.hc-nav', hc);
      if (onTab && strip && strip.scrollWidth > strip.clientWidth) strip.scrollLeft = onTab.parentElement.offsetLeft - 8;
      if (scroll !== null && history.replaceState) history.replaceState(null, '', '#' + id);
      if (scroll) $('#topics').scrollIntoView({ behavior: reduced ? 'auto' : 'smooth', block: 'start' });
    };
    const clearSearch = () => { if (kbq && kbq.value) { kbq.value = ''; filter(); } };
    tabs.forEach((t) => t.addEventListener('click', (e) => { e.preventDefault(); clearSearch(); show(t.dataset.hcTab, matchMedia('(max-width: 860px)').matches); }));
    $$('[data-hc-go]').forEach((a) => a.addEventListener('click', (e) => { e.preventDefault(); clearSearch(); show(a.dataset.hcGo, true); }));
    const filter = () => {
      const words = kbq.value.toLowerCase().trim().split(/\s+/).filter(Boolean);
      const searching = words.length > 0;
      hc.classList.toggle('is-searching', searching);
      let total = 0;
      panels.forEach((g) => {
        let n = 0;
        $$('.faq-item', g).forEach((d) => {
          const ok = !searching || words.every((w) => d.textContent.toLowerCase().includes(w));
          d.hidden = !ok; if (ok) n++;
          d.open = searching && ok && n <= 2;
        });
        g.hidden = searching && !n; total += n;
        const tab = tabs.find((t) => t.dataset.hcTab === g.id);
        if (tab) { tab.classList.toggle('is-empty', searching && !n); $('em', tab).textContent = searching ? n : $$('.faq-item', g).length; }
      });
      if (empty) empty.hidden = !searching || total > 0;
      if (hits) hits.textContent = searching ? (total ? `${total} answer${total === 1 ? '' : 's'} for “${kbq.value.trim()}”` : '') : '';
    };
    if (kbq) kbq.addEventListener('input', filter);
    hc.classList.add('is-ready');
    show(current, null); // first paint: leave the address alone so the browser doesn't jump to a fragment
  }

  /* ---------- Glass sheen: a soft highlight that follows the pointer ---------- */
  if (matchMedia('(hover: hover)').matches && !reduced) {
    $$('.plan, .post-card, .fcard, .boss-col, .faq-item, .plan-row, .cta-band, .kb-contact, .partners__item').forEach((el) => {
      el.classList.add('glass-sheen');
      el.addEventListener('pointermove', (e) => { const r = el.getBoundingClientRect(); el.style.setProperty('--mx', `${e.clientX - r.left}px`); el.style.setProperty('--my', `${e.clientY - r.top}px`); });
    });
  }

  /* ---------- About page: live SMS / MMS conversation ---------- */
  const chat = $('[data-chat]');
  if (chat) {
    const log = $('[data-chat-log]', chat), typing = $('[data-chat-typing]', chat), send = $('.ab-chat__send', chat);
    const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
    const add = (html, cls) => { const d = document.createElement('div'); d.className = 'ab-bub ' + cls; d.innerHTML = html; log.appendChild(d); while (log.children.length > 6) log.firstChild.remove(); return d; };
    const dots = () => { const d = document.createElement('div'); d.className = 'ab-typing'; d.innerHTML = '<i></i><i></i><i></i>'; log.appendChild(d); return d; };
    const script = [
      ['in', 'Hi! Is my order going out today?'],
      ['out', 'Yes, it left our warehouse at 2 PM. Sending your invoice now.'],
      ['mms', 'INV-2041.jpg'],
      ['in', 'Got it, thank you so much!'],
    ];
    const staticView = () => { log.innerHTML = ''; script.forEach(([k, txt]) => k === 'mms' ? add(`<div class="ab-media"></div><p>${txt}</p><small>MMS · Delivered</small>`, 'ab-bub--out ab-bub--mms') : add(`${txt}<small>${k === 'in' ? 'Customer' : 'SMS · Delivered'}</small>`, k === 'in' ? 'ab-bub--in' : 'ab-bub--out')); };
    let visible = false, running = false;
    const run = async () => {
      if (running) return; running = true;
      while (visible) {
        log.innerHTML = ''; typing.textContent = '';
        for (const [k, txt] of script) {
          if (!visible) break;
          if (k === 'in') { const d = dots(); await sleep(1300); d.remove(); add(`${txt}<small>Customer</small>`, 'ab-bub--in'); await sleep(1100); }
          else if (k === 'out') {
            for (let i = 1; i <= txt.length && visible; i++) { typing.textContent = txt.slice(0, i); await sleep(34 + Math.random() * 30); }
            await sleep(350); send.classList.add('press'); await sleep(160); send.classList.remove('press');
            typing.textContent = ''; add(`${txt}<small>SMS · Delivered</small>`, 'ab-bub--out'); await sleep(900);
          } else {
            typing.textContent = '📎 ' + txt; await sleep(900); send.classList.add('press'); await sleep(160); send.classList.remove('press'); typing.textContent = '';
            add(`<div class="ab-media"><span class="shine"></span></div><p>${txt}</p><small>MMS · Delivered</small>`, 'ab-bub--out ab-bub--mms'); await sleep(1300);
          }
        }
        await sleep(3200);
      }
      running = false;
    };
    if (reduced) staticView();
    else new IntersectionObserver((es) => { visible = es[0].isIntersecting; if (visible) run(); }, { threshold: 0.25 }).observe(chat);
  }

  /* ---------- Pricing: SMS & MMS credit estimator ---------- */
  const est = $('[data-sms-est]');
  if (est) {
    const cfg = JSON.parse(est.dataset.sms), v = {};
    const fmt = (n) => n.toLocaleString('en-IN');
    const calcEst = () => {
      $$('input[data-k]', est).forEach((i) => { v[i.dataset.k] = +i.value; $(`[data-v="${i.dataset.k}"]`, est).textContent = fmt(+i.value); });
      const credits = v.sms * v.seg * cfg.credits.smsSegment + v.mms * cfg.credits.mms;
      const fit = cfg.plans.find((p) => p.credits >= credits);
      $('[data-credits]', est).textContent = `${fmt(credits)} credits`;
      $('[data-fit]', est).textContent = fit ? `${fit.name} plan fits (${fmt(fit.credits)} credits, ${CUR.show(fit.price, 'INR')}/month)` : 'More than Enterprise: add top-ups or talk to us';
    };
    $$('input[data-k]', est).forEach((i) => i.addEventListener('input', calcEst));
    CUR.on(calcEst);
    calcEst();
  }

  /* ---------- Phone intro: two phones merge into one, then the loop starts ---------- */
  const pstage = $('[data-phone-stage]');
  // Phones, tablets and small screens skip the two-phone intro (too heavy for iOS Safari's graphics memory).
  const phoneLite = window.matchMedia('(hover: none), (max-width: 1000px)').matches;
  if (pstage && !reduced && !phoneLite && 'IntersectionObserver' in window) {
    const phoneAnims = () => $$('*', pstage).filter((n) => !n.closest('.ph-ghost, .ph-burst')).flatMap((n) => n.getAnimations ? n.getAnimations().filter((a) => !/ph-merge/.test(a.animationName || '')) : []);
    pstage.classList.add('intro-wait');
    const io = new IntersectionObserver((es) => {
      if (!es[0].isIntersecting) return;
      io.disconnect();
      phoneAnims().forEach((a) => { a.currentTime = 0; a.pause(); });
      pstage.classList.remove('intro-wait'); pstage.classList.add('intro-run');
      setTimeout(() => phoneAnims().forEach((a) => { a.currentTime = 0; a.play(); }), 1550);
      setTimeout(() => pstage.classList.remove('intro-run'), 2500);
    }, { threshold: 0.35 });
    io.observe(pstage);
  }

  /* ---------- The Good Stuff: each card shrinks and dims as the next one covers it ---------- */
  const gs = $('[data-gs]');
  if (gs && !reduced) {
    const cards = $$('.gs-card', gs); let ticking = false;
    const run = () => {
      ticking = false;
      const sticky = getComputedStyle(cards[0]).position === 'sticky';
      cards.forEach((card, i) => {
        const inner = card.firstElementChild, next = cards[i + 1];
        if (!sticky || !next) { inner.style.transform = ''; inner.style.setProperty('--dim', 0); return; }
        const top = parseFloat(getComputedStyle(card).top) || 0, h = inner.offsetHeight;
        const p = clamp((top + h - next.getBoundingClientRect().top) / h, 0, 1);
        inner.style.transform = p ? `scale(${(1 - p * 0.06).toFixed(4)})` : '';
        inner.style.setProperty('--dim', (p * 0.45).toFixed(3));
      });
    };
    const req = () => { if (!ticking) { ticking = true; requestAnimationFrame(run); } };
    addEventListener('scroll', req, { passive: true }); addEventListener('resize', req); run();
  }

  /* ---------- Google reviews (rendered from /reviews.php; hidden when there are none) ---------- */
  const rv = $('[data-reviews]');
  if (rv) {
    const escH = (t) => String(t || '').replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
    const card = (r, sample) => `<figure class="rv-card">${sample ? '<span class="rv-sample">Sample</span>' : ''}
      <figcaption class="rv-who">${r.photo ? `<img src="${escH(r.photo)}" alt="" width="40" height="40" loading="lazy" referrerpolicy="no-referrer">` : `<span class="rv-av">${escH((r.name || '?').trim().charAt(0))}</span>`}
      <span><b>${escH(r.name)}</b><small>${escH(r.when)}</small></span><span class="rv-g rv-g--sm" aria-label="Google review">G</span></figcaption>
      <span class="rv-stars" aria-label="${r.rating} out of 5 stars">${'★'.repeat(Math.round(r.rating))}<i>${'★'.repeat(5 - Math.round(r.rating))}</i></span>
      <blockquote>${escH(r.text)}</blockquote></figure>`;
    const render = (d) => {
      const list = (d && d.reviews || []).filter((r) => r && r.text);
      if (!list.length) return;
      const sample = !!d.sample;
      $('[data-rv-rating]', rv).textContent = Number(d.rating || 0).toFixed(1);
      $('[data-rv-total]', rv).textContent = d.total ? `${d.total} review${d.total > 1 ? 's' : ''} on Google` : 'on Google';
      const link = $('[data-rv-link]', rv); if (d.url) link.href = d.url; else link.removeAttribute('href');
      let pool = list.slice(); while (pool.length < 10) pool = pool.concat(list);
      const half = Math.ceil(pool.length / 2), rows = [pool.slice(0, half), pool.slice(half).concat(pool.slice(0, Math.max(0, half - (pool.length - half))))];
      $('[data-rv-rows]', rv).innerHTML = rows.map((row, i) => `<div class="rv-row${i ? ' rv-row--rev' : ''}"><div class="rv-track">${row.map((r) => card(r, sample)).join('')}${row.map((r) => card(r, sample)).join('').replace(/<figure /g, '<figure aria-hidden="true" ')}</div></div>`).join('');
      if (sample) rv.insertAdjacentHTML('afterbegin', '<p class="rv-preview">Preview only · sample reviews · this section stays hidden on the live site until real Google reviews are connected</p>');
      rv.hidden = false;
    };
    const inline = $('[data-rv-sample]', rv);
    if (inline) { try { render(JSON.parse(inline.textContent)); } catch (e) {} }
    else if (rv.dataset.reviewsSrc) fetch(rv.dataset.reviewsSrc, { headers: { Accept: 'application/json' } }).then((r) => r.ok ? r.json() : null).then(render).catch(() => {});
  }

  /* ---------- Speed: pause animations that are off screen (CSS + SVG/SMIL) ---------- */
  if ('IntersectionObserver' in window) {
    const heavy = $$('.mbk-wrap, .iph, .ag, .rv-rows, .phone-sec, .gs-card, .sv-visual, .xt-grid');
    const setPaused = (el, paused) => {
      el.classList.toggle('is-paused', paused);
      el.querySelectorAll('svg').forEach((s) => { try { paused ? s.pauseAnimations() : s.unpauseAnimations(); } catch (e) {} });
    };
    const io = new IntersectionObserver((entries) => entries.forEach((en) => setPaused(en.target, !en.isIntersecting)), { rootMargin: '200px 0px' });
    heavy.forEach((el) => io.observe(el));
  }

  /* Footer wordmark: a glow drifts along the letters; it follows the pointer when it moves over the footer. */
  const mark = $('[data-glow]');
  if (mark && !matchMedia('(prefers-reduced-motion: reduce)').matches) {
    const foot = mark.closest('footer') || mark;
    let visible = false, follow = 0, raf = 0, t0 = performance.now();
    const set = (x, y) => { mark.style.setProperty('--gx', x.toFixed(1) + '%'); mark.style.setProperty('--gy', y.toFixed(1) + '%'); };
    const tick = (now) => {
      if (!visible) { raf = 0; return; }
      if (now > follow) { const t = (now - t0) / 1000; set(50 + 44 * Math.sin(t / 2.6), 52 + 22 * Math.sin(t / 1.7)); }
      raf = requestAnimationFrame(tick);
    };
    new IntersectionObserver(([en]) => { visible = en.isIntersecting; if (visible && !raf) raf = requestAnimationFrame(tick); }).observe(mark);
    foot.addEventListener('pointermove', (e) => {
      const r = mark.getBoundingClientRect();
      if (!r.width) return;
      follow = performance.now() + 1800;
      set(Math.max(0, Math.min(100, (e.clientX - r.left) / r.width * 100)), Math.max(0, Math.min(100, (e.clientY - r.top) / r.height * 100)));
    }, { passive: true });
  }

  /* Homepage headline types itself out. The words are already in the page; only their visibility changes. */
  const typeIt = (typed) => {
    const chars = [];
    const walk = (node) => {
      [...node.childNodes].forEach((n) => {
        if (n.nodeType === 3) {
          const frag = document.createDocumentFragment();
          [...n.textContent].forEach((ch) => { const c = document.createElement('span'); c.className = 'tw-c'; c.textContent = ch; frag.appendChild(c); chars.push(c); });
          n.replaceWith(frag);
        } else if (n.nodeType === 1) walk(n);
      });
    };
    typed.setAttribute('aria-label', typed.textContent.trim());
    walk(typed);
    const caret = document.createElement('span');
    caret.className = 'tw-caret'; caret.setAttribute('aria-hidden', 'true');
    chars[0] && chars[0].before(caret);
    let i = 0;
    const step = () => {
      if (i >= chars.length) { caret.classList.add('done'); return; }
      const c = chars[i++]; c.classList.add('on'); c.after(caret);
      setTimeout(step, c.textContent === ' ' ? 30 : 38 + Math.random() * 42);
    };
    setTimeout(step, 450);
  };
  if (!matchMedia('(prefers-reduced-motion: reduce)').matches) {
    const tio = new IntersectionObserver((ens) => ens.forEach((en) => { if (en.isIntersecting) { tio.unobserve(en.target); typeIt(en.target); } }), { threshold: 0.6 });
    $$('[data-type]').forEach((el) => tio.observe(el));
  }

  /* Feature carousel: arrow buttons scroll one card; they grey out at the ends. */
  $$('[data-xc-track]').forEach((track) => {
    const sec = track.closest('section');
    const prev = sec.querySelector('[data-xc-prev]'), next = sec.querySelector('[data-xc-next]');
    const step = () => { const c = track.querySelector('.xc-card'); return c ? c.getBoundingClientRect().width + 20 : 400; };
    const sync = () => { if (!prev) return; prev.disabled = track.scrollLeft < 8; next.disabled = track.scrollLeft + track.clientWidth > track.scrollWidth - 8; };
    prev && prev.addEventListener('click', () => track.scrollBy({ left: -step(), behavior: 'smooth' }));
    next && next.addEventListener('click', () => track.scrollBy({ left: step(), behavior: 'smooth' }));
    track.addEventListener('scroll', sync, { passive: true }); addEventListener('resize', sync); sync();
  });
})();

// Back-to-top button: appears after scrolling down, smooth-scrolls to the top (plain jump for reduced motion).
(() => {
  const b = document.querySelector('[data-to-top]');
  if (!b) return;
  b.hidden = false;
  const show = () => b.classList.toggle('is-on', window.scrollY > 600);
  show();
  window.addEventListener('scroll', show, { passive: true });
  b.addEventListener('click', () => {
    const still = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    window.scrollTo({ top: 0, behavior: still ? 'auto' : 'smooth' });
    const t = document.querySelector('#main'); if (t) { t.setAttribute('tabindex', '-1'); t.focus({ preventScroll: true }); }
  });
})();
