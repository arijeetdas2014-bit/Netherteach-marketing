(() => {
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];

  // Header shadow on scroll
  const header = $('[data-header]');
  const onScroll = () => header && header.classList.toggle('is-scrolled', window.scrollY > 8);
  onScroll();
  window.addEventListener('scroll', onScroll, { passive: true });

  // Mobile nav
  const toggle = $('[data-nav-toggle]');
  const nav = $('#site-nav');
  if (toggle && nav) {
    toggle.addEventListener('click', () => {
      const open = nav.classList.toggle('is-open');
      toggle.setAttribute('aria-expanded', String(open));
      toggle.querySelector('use').setAttribute('href', open ? '#i-close' : '#i-menu');
      document.body.style.overflow = open ? 'hidden' : '';
    });
  }

  // Dropdown menus: click everywhere, hover on wide screens
  const items = $$('.nav__item--menu');
  const closeAll = (except) => items.forEach((i) => {
    if (i === except) return;
    i.classList.remove('is-open');
    i.querySelector('[data-menu]').setAttribute('aria-expanded', 'false');
  });
  const wide = window.matchMedia('(min-width: 961px)');
  items.forEach((item) => {
    const btn = item.querySelector('[data-menu]');
    const set = (open) => { item.classList.toggle('is-open', open); btn.setAttribute('aria-expanded', String(open)); };
    btn.addEventListener('click', () => { const open = !item.classList.contains('is-open'); closeAll(item); set(open); });
    let t;
    item.addEventListener('mouseenter', () => { if (!wide.matches) return; clearTimeout(t); closeAll(item); set(true); });
    item.addEventListener('mouseleave', () => { if (!wide.matches) return; t = setTimeout(() => set(false), 140); });
  });
  document.addEventListener('click', (e) => { if (!e.target.closest('.nav__item--menu')) closeAll(); });
  document.addEventListener('keydown', (e) => { if (e.key === 'Escape') closeAll(); });

  // Tabs
  $$('[data-tabs]').forEach((root) => {
    const tabs = $$('[role="tab"]', root);
    const select = (tab, focus) => {
      tabs.forEach((t) => {
        const on = t === tab;
        t.setAttribute('aria-selected', String(on));
        t.tabIndex = on ? 0 : -1;
        $('#' + t.getAttribute('aria-controls')).hidden = !on;
      });
      if (focus) tab.focus();
    };
    tabs.forEach((t, i) => {
      t.addEventListener('click', () => select(t));
      t.addEventListener('keydown', (e) => {
        const d = e.key === 'ArrowRight' ? 1 : e.key === 'ArrowLeft' ? -1 : 0;
        if (d) { e.preventDefault(); select(tabs[(i + d + tabs.length) % tabs.length], true); }
      });
    });
  });

  // Reveal on scroll
  const reveals = $$('.reveal');
  if ('IntersectionObserver' in window) {
    const io = new IntersectionObserver((entries) => entries.forEach((en) => {
      if (en.isIntersecting) { en.target.classList.add('is-visible'); io.unobserve(en.target); }
    }), { rootMargin: '0px 0px -8% 0px' });
    reveals.forEach((el) => io.observe(el));
  } else reveals.forEach((el) => el.classList.add('is-visible'));

  // Live call timer in the hero illustration
  const timer = $('[data-call-timer]');
  if (timer) {
    let s = 154;
    setInterval(() => { s++; timer.textContent = `${String(Math.floor(s / 60)).padStart(2, '0')}:${String(s % 60).padStart(2, '0')}`; }, 1000);
  }

  // Scroll progress bar
  const bar = $('[data-progress]');
  if (bar) {
    const upd = () => { const h = document.documentElement; const max = h.scrollHeight - h.clientHeight; bar.style.transform = `scaleX(${max > 0 ? h.scrollTop / max : 0})`; };
    upd(); window.addEventListener('scroll', upd, { passive: true }); window.addEventListener('resize', upd);
  }

  // "Send this to my boss" pitch
  const pitch = $('[data-pitch]');
  if (pitch) {
    const text = pitch.textContent.trim();
    const mail = $('[data-mail-pitch]');
    if (mail) mail.href = 'mailto:?subject=' + encodeURIComponent('Can we try NetherTech for our calls?') + '&body=' + encodeURIComponent(text);
    const btn = $('[data-copy-pitch]'); const done = $('[data-copy-done]');
    if (btn) btn.addEventListener('click', async () => {
      try { await navigator.clipboard.writeText(text); }
      catch { const r = document.createRange(); r.selectNodeContents(pitch); const sel = getSelection(); sel.removeAllRanges(); sel.addRange(r); document.execCommand('copy'); sel.removeAllRanges(); }
      done.textContent = 'Copied! Now paste it to your boss 🚀';
      setTimeout(() => { done.textContent = ''; }, 4000);
    });
  }

  // Pricing calculator (plans come from site.json at build time)
  const calc = $('[data-calc]');
  if (calc) {
    const plans = JSON.parse(calc.dataset.plans);
    let plan = plans.find((p) => p.code === 'business') || plans[0];
    let users = plan.minUsers;
    const out = {
      users: $('[data-users]', calc), total: $('[data-total]', calc), plan: $('[data-plan-name]', calc),
      packs: $('[data-packs]', calc), numbers: $('[data-numbers]', calc), rate: $('[data-rate]', calc),
      minus: $('[data-minus]', calc), plus: $('[data-plus]', calc), hint: $('[data-hint]', calc), cta: $('[data-cta]', calc),
    };
    const render = () => {
      users = Math.min(Math.max(users, plan.minUsers), plan.maxUsers);
      const packs = users / 3;
      out.users.textContent = `${users} users`;
      out.total.textContent = `$${(users * plan.price).toLocaleString('en-US')}`;
      out.plan.textContent = plan.name;
      out.packs.textContent = `${packs} pack${packs > 1 ? 's' : ''} of 3`;
      out.numbers.textContent = `${packs * plan.numbersPerPack} included`;
      out.rate.textContent = `$${plan.price} × ${users} users`;
      out.minus.disabled = users <= plan.minUsers;
      out.plus.disabled = users >= plan.maxUsers;
      out.hint.textContent = plan.minUsers === plan.maxUsers ? `${plan.name} is for exactly ${plan.minUsers} users.` : `${plan.name}: ${plan.minUsers} to ${plan.maxUsers} users, in packs of 3.`;
      out.cta.href = out.cta.dataset.base + '?plan=' + plan.code;
      out.cta.querySelector('span').textContent = `Get ${plan.name}`;
      $$('[data-plan]', calc).forEach((b) => b.setAttribute('aria-pressed', String(b.dataset.plan === plan.code)));
    };
    $$('[data-plan]', calc).forEach((b) => b.addEventListener('click', () => { plan = plans.find((p) => p.code === b.dataset.plan); render(); }));
    out.minus.addEventListener('click', () => { users -= 3; render(); });
    out.plus.addEventListener('click', () => { users += 3; render(); });
    render();
  }

  // Contact form: send without leaving the page; falls back to a normal POST without JS
  const form = $('[data-contact-form]');
  if (form) {
    const status = $('[data-form-status]', form);
    const show = (ok, msg) => { status.hidden = false; status.className = `form__status form__status--${ok ? 'ok' : 'err'}`; status.textContent = msg; };
    const params = new URLSearchParams(location.search);
    if (params.get('sent') === '1') show(true, "Thanks! Your message is in. We'll get back to you within one business day.");
    if (params.get('sent') === '0') show(false, 'Sorry, your message could not be sent. Please check the fields and try again.');
    form.addEventListener('submit', async (e) => {
      e.preventDefault();
      const btn = form.querySelector('button[type="submit"]');
      btn.disabled = true;
      try {
        const res = await fetch(form.action, { method: 'POST', body: new FormData(form), headers: { Accept: 'application/json' } });
        const data = await res.json().catch(() => ({}));
        if (res.ok && data.ok) { form.reset(); show(true, "Thanks! Your message is in. We'll get back to you within one business day."); }
        else show(false, data.error || 'Sorry, your message could not be sent. Please try again.');
      } catch { show(false, 'Sorry, your message could not be sent. Please check your connection and try again.'); }
      btn.disabled = false;
    });
  }
})();
