// NetherTech marketing site builder. No dependencies: run `node build.mjs`.
// Reads src/pages/*.html, wraps each in src/partials, fills {{tokens}} from site.json,
// and writes the finished static pages to the repository root (the Hostinger document root).
import { readFileSync, writeFileSync, readdirSync, mkdirSync, statSync, existsSync } from 'node:fs';

// Prices written straight into page text ("$30 per license", "₹2,499") get the currency switch too:
// each amount is wrapped in a span the site script converts. Amounts already in a price span, in
// scripts, styles or attributes are left alone. Mark an element data-no-cur to keep its text as is.
function wrapMoney(html) {
  const at = html.indexOf('<body');
  if (at < 0) return html;
  const head = html.slice(0, at), body = html.slice(at);
  const SKIP = /^<(script|style|textarea|noscript|title|code|pre)\b/i;
  const PRICE_TAG = /data-(usd|inr|plan-usd|plan-was|no-cur)\b/;
  let skipUntil = null, prevTag = '';
  const num = (n, d) => String(Number(n.replace(/,/g, '') + (d || '')));
  return head + body.replace(/<[^>]*>|[^<]+/g, (tok) => {
    if (tok[0] === '<') {
      if (skipUntil) { if (new RegExp('^</' + skipUntil + '\\s*>', 'i').test(tok)) skipUntil = null; return tok; }
      const m = tok.match(SKIP); if (m && !tok.endsWith('/>')) skipUntil = m[1];
      prevTag = tok; return tok;
    }
    if (skipUntil) return tok;
    // founder, 24 Dec 2026: the trade mark sign after every NetherTech in page text
    if (!/data-no-tm\b/.test(prevTag)) tok = tok.replace(/(?<![A-Za-z])NetherTech(?![A-Za-z0-9™])/g, 'NetherTech™');
    if (PRICE_TAG.test(prevTag)) return tok;
    return tok
      .replace(/(^|[^\w$&])\$(\d{1,3}(?:,\d{3})+|\d+)(\.\d+)?(?![\d,]*\d)/g, (all, pre, n, d) => `${pre}<span data-usd="${num(n, d)}" data-auto>$${n}${d || ''}</span>`)
      .replace(/₹ ?(\d{1,3}(?:,\d{2,3})+|\d+)(\.\d+)?(?![\d,]*\d)(?![ -]per[ -](US )?dollar)/g, (all, n, d) => `<span data-inr="${num(n, d)}" data-auto>${all}</span>`);
  });
}
import { createHmac } from 'node:crypto';
import { join, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';

const root = dirname(fileURLToPath(import.meta.url));
const site = JSON.parse(readFileSync(join(root, 'site.json'), 'utf8'));
const partial = (name) => readFileSync(join(root, 'src/partials', `${name}.html`), 'utf8');

const esc = (s) => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
const strip = (s) => s.replace(/<[^>]+>/g, '').replace(/\s+/g, ' ').trim();
const lookup = (path, ctx) => path.split('.').reduce((o, k) => (o == null ? undefined : o[k]), ctx);

// Signed sign-up links (signup?c=<token>): plan + billing period, HMAC-signed so the dashboard can
// trust them (see the dashboard's packages/billing/src/signupLink.ts). The secret comes from
// SIGNUP_LINK_SECRET or the gitignored signup-link-secret.txt and is never written to the site.
const linkSecret = (process.env.SIGNUP_LINK_SECRET || (existsSync(join(root, 'signup-link-secret.txt')) ? readFileSync(join(root, 'signup-link-secret.txt'), 'utf8') : '')).trim();
if (!linkSecret) console.warn('! No SIGNUP_LINK_SECRET: sign-up links will not carry the plan.');
const signupToken = (plan, per) => {
  const payload = Buffer.from(JSON.stringify({ v: 1, p: plan, b: per === 'yearly' ? 'y' : 'm' })).toString('base64url');
  return `${payload}.${createHmac('sha256', linkSecret).update(payload).digest().subarray(0, 16).toString('base64url')}`;
};
const signupHref = (plan, per = site.billing?.default || 'yearly') => (linkSecret ? `${site.signupUrl}?c=${signupToken(plan, per)}` : site.signupUrl);

const numbersText = (p) => `${p.numbers} free business number${p.numbers > 1 ? 's' : ''}`;

// Helpers usable in pages as {{@name}}.
const helpers = {
  pricingCards() {
    return site.plans.map((p) => `
      <article class="plan${p.recommended ? ' plan--featured' : ''}">
        ${p.recommended ? '<span class="plan__flag">Most popular</span>' : ''}
        <h3 class="plan__name">${esc(p.name)}</h3>
        <p class="plan__tagline">${esc(p.tagline)}</p>
        <p class="plan__price"><s class="plan__was" data-plan-was="${p.price}">$${p.price}</s><span class="plan__amount" data-plan-usd="${p.price}">$${p.price}</span><span class="plan__per">/ user / month</span></p>
        <p class="plan__bill" data-bill-y="Billed yearly · you save ${site.billing.yearlyDiscountPct}%" data-bill-m="Billed monthly · switch to yearly to save ${site.billing.yearlyDiscountPct}%">Billed yearly · you save ${site.billing.yearlyDiscountPct}%</p>
        <a class="btn ${p.recommended ? 'btn--primary' : 'btn--secondary'} btn--block" href="${signupHref(p.code)}" data-signup-plan="${p.code}">Get ${esc(p.name)}</a>
        <ul class="check-list">
          <li><strong>${esc(p.users)}</strong>, each extra user $${p.price} a month</li>
          <li><strong>${p.minutes} minutes</strong> per user / month</li>
          <li><strong>${numbersText(p)}</strong></li>
          <li>Visual call flows and IVR</li>
          <li>Extensions, departments and user groups</li>
          <li>Add the SMS &amp; MMS plan anytime</li>
          <li>Admin two-factor sign-in and audit log</li>
        </ul>
      </article>`).join('\n');
  },
  pricingTeaser() {
    return site.plans.map((p) => `
      <a class="mini-plan${p.recommended ? ' mini-plan--featured' : ''}" href="/pricing#${p.code}">
        <span class="mini-plan__name">${esc(p.name)}${p.recommended ? ' <span class="badge badge--brand">Popular</span>' : ''}</span>
        <span class="mini-plan__price"><span data-plan-usd="${p.price}">$${p.price}</span><small>/user/mo</small></span>
        <span class="mini-plan__meta">${p.minutes} min per user · ${numbersText(p)}</span>
      </a>`).join('\n');
  },
  smsCards() {
    const inr = (n) => '₹' + n.toLocaleString('en-IN');
    return site.smsPlans.map((p) => `
      <article class="plan plan--sms${p.recommended ? ' plan--featured' : ''}" id="${p.code}">
        ${p.recommended ? '<span class="plan__flag">Most popular</span>' : ''}
        <h3 class="plan__name">${esc(p.name)}</h3>
        <p class="plan__tagline">${esc(p.tagline)}</p>
        <p class="plan__price"><span class="plan__amount plan__amount--sms" data-inr="${p.price}">${inr(p.price)}</span><span class="plan__per">/ company / month</span></p>
        <ul class="check-list">
          <li><strong>${p.credits.toLocaleString('en-IN')} credits</strong> every month</li>
          <li>Shared by your whole company</li>
          <li>Up to ${p.credits.toLocaleString('en-IN')} SMS segments or ${Math.floor(p.credits / site.smsCredits.mms).toLocaleString('en-IN')} MMS</li>
          <li>About <span data-inr="${(p.price / p.credits).toFixed(2)}">${inr(Math.round(p.price / p.credits * 100) / 100)}</span> per credit</li>
        </ul>
      </article>`).join('\n');
  },
  smsTopups() {
    const inr = (n) => '₹' + n.toLocaleString('en-IN');
    return site.smsTopups.map((t) => `<li><b>${t.credits.toLocaleString('en-IN')} credits</b><span data-inr="${t.price}">${inr(t.price)}</span></li>`).join('');
  },
  smsJson() {
    return esc(JSON.stringify({ plans: site.smsPlans.map(({ name, credits, price }) => ({ name, credits, price })), credits: site.smsCredits }));
  },
  currencySwitch() {
    return `<div class="cur" data-cur-wrap>
      <div class="cur-switch" role="group" aria-label="Show prices in">
        <button type="button" data-cur="USD" aria-pressed="true"><b>$ USD</b><small>Pay with PayPal</small></button>
        <button type="button" data-cur="INR" aria-pressed="false"><b>₹ INR</b><small>Pay with Razorpay</small></button>
      </div>
      <p class="cur-note" data-cur-note aria-live="polite">Prices in US dollars. You pay through PayPal, and a payment processing fee is added at checkout.</p>
    </div>`;
  },
  fxJson() { return esc(JSON.stringify(site.fx)); },
  billJson() { return esc(JSON.stringify(site.billing)); },
  signupJson() {
    if (!linkSecret) return '{}';
    return esc(JSON.stringify(Object.fromEntries(site.plans.map((p) => [p.code, { monthly: signupToken(p.code, 'monthly'), yearly: signupToken(p.code, 'yearly') }]))));
  },
  billSwitch() {
    return `<div class="bill" role="group" aria-label="Billing period"><button type="button" data-bill-pick="monthly" aria-pressed="false">Monthly</button><button type="button" data-bill-pick="yearly" aria-pressed="true">Yearly <span class="bill__save">save ${site.billing.yearlyDiscountPct}%</span></button></div>`;
  },
  plansJson() {
    return esc(JSON.stringify(site.plans.map(({ code, name, price, numbers, minUsers, maxUsers, minutes }) => ({ code, name, price, numbers, minUsers, maxUsers, minutes: Number(String(minutes).replace(/,/g, '')) }))));
  },
  contactLines() {
    const out = [];
    if (site.contact.phone) out.push(`<li><span class="contact-line__label">Call sales</span><a href="tel:${esc(site.contact.phoneHref || site.contact.phone)}">${esc(site.contact.phone)}</a></li>`);
    if (site.contact.email) out.push(`<li><span class="contact-line__label">Email</span><a href="mailto:${esc(site.contact.email)}">${esc(site.contact.email)}</a></li>`);
    out.push(`<li><span class="contact-line__label">Existing customers</span><a href="${site.loginUrl}">Log in to your dashboard</a></li>`);
    return `<ul class="contact-lines">${out.join('')}</ul>`;
  },
  headerPhone() {
    return site.contact.phone ? `<a class="nav__phone" href="tel:${esc(site.contact.phoneHref || site.contact.phone)}">${esc(site.contact.phone)}</a>` : '';
  },
  partnersMarquee() {
    const item = (p, hidden) => `<li class="partners__item"${hidden ? ' aria-hidden="true"' : ''}>${p.url ? `<a href="${p.url}" target="_blank" rel="noopener"${hidden ? ' tabindex="-1"' : ''} title="${p.name}">` : `<span class="partners__logo" title="${p.name}">`}${p.logoDark ? `<img src="${p.logoDark}" alt="${hidden ? '' : p.name}" width="${p.w}" height="${p.h}" style="height:${p.h}px" class="keep logo-on-dark" loading="lazy" decoding="async"><img src="${p.logo}" alt="" width="${p.w}" height="${p.h}" style="height:${p.h}px" class="keep logo-on-light" loading="lazy" decoding="async">` : `<img src="${p.logo}" alt="${hidden ? '' : p.name}" width="${p.w}" height="${p.h}" style="height:${p.h}px" class="${p.keepColor ? 'keep' : 'mono'}" loading="lazy" decoding="async">`}${p.url ? '</a>' : '</span>'}</li>`;
    const row = (hidden) => site.partners.map((p) => item(p, hidden)).join('');
    return `<ul class="partners__track" data-marquee>${row(false)}${row(true)}${row(true)}${row(true)}</ul>`;
  },
  blogHome() {
    const [a, ...rest] = site.posts.slice(0, 3);
    const card = (p, cls, i) => `
      <article class="post-card ${cls} reveal" data-delay="${i}">
        <div class="thumb"><img src="${p.image}" alt="" loading="lazy" width="1200" height="675"></div>
        <div class="body">
          <div class="meta"><span class="cat">${esc(p.category)}</span><span>${esc(p.dateLabel)} · ${esc(p.read)}</span></div>
          <h3>${esc(p.title)}</h3>
          <p>${esc(p.excerpt)}</p>
          <span class="text-link">Read the article</span>
        </div>
        <a class="cover-link" href="/blog/${p.slug}" aria-label="${esc(p.title)}"></a>
      </article>`;
    return `<div class="blog-grid">${card(a, 'post-card--feature', 0)}<div class="blog-side">${rest.map((p, i) => card(p, 'post-card--row', i + 1)).join('')}</div></div>`;
  },
  blogList() {
    return `<div class="blog-list">${site.posts.map((p, i) => `
      <article class="post-card reveal" data-delay="${i % 3}">
        <div class="thumb"><img src="${p.image}" alt="" loading="lazy" width="1200" height="675"></div>
        <div class="body">
          <div class="meta"><span class="cat">${esc(p.category)}</span><span>${esc(p.dateLabel)} · ${esc(p.read)}</span></div>
          <h3>${esc(p.title)}</h3>
          <p>${esc(p.excerpt)}</p>
          <span class="text-link">Read the article</span>
        </div>
        <a class="cover-link" href="/blog/${p.slug}" aria-label="${esc(p.title)}"></a>
      </article>`).join('')}</div>`;
  },
  reviewsSection() {
    const preview = process.env.PREVIEW_REVIEWS === '1';
    if (!(site.reviews && site.reviews.live) && !preview) {
      const w = site.reviews && site.reviews.writeUrl;
      return w ? `<section class="section rv-ask" id="reviews" aria-labelledby="rv-ask-h">
  <div class="container">
    <div class="rv-ask__card reveal">
      <span class="rv-g" aria-hidden="true">G</span>
      <div class="rv-ask__txt">
        <p class="eyebrow">Fresh on Google</p>
        <h2 class="h3" id="rv-ask-h">Used NetherTech? <span class="serif">Spill the tea.</span></h2>
        <p>We're new here, so your review really counts. Good, bad or "it's giving potential", tell people how your calls are going. Reviews go to the Google profile of BeeQ Media Labs, the company behind NetherTech.</p>
      </div>
      <a class="btn btn--solid" href="${w}" target="_blank" rel="noopener">Write a Google review →</a>
    </div>
  </div>
</section>` : '';
    }
    let html = partial('reviews');
    if (preview) {
      const data = readFileSync(join(root, 'src/partials', 'reviews-sample.json'), 'utf8');
      html = html.replace('data-reviews-src="/reviews.php"', 'data-reviews-src="" data-reviews-preview')
        .replace('</section>', `<script type="application/json" data-rv-sample>${data.replace(/</g, '\\u003c')}</script>\n</section>`);
    }
    return html;
  },
  social() {
    // Follow-us icons appear only for networks with a real URL in site.json "social".
    const icons = {
      linkedin: '<path d="M4 9h4v11H4zM6 3a2 2 0 1 1 0 4 2 2 0 0 1 0-4zM10 9h4v1.6c.6-1 1.9-1.9 3.6-1.9 3.2 0 4.4 2 4.4 5.3V20h-4v-5.3c0-1.5-.4-2.6-1.9-2.6s-2.1 1.1-2.1 2.6V20h-4z"/>',
      youtube: '<path d="M22 8.2c0-1.6-1.3-2.9-2.9-3C17 5 14.5 5 12 5s-5 0-7.1.2C3.3 5.3 2 6.6 2 8.2v7.6c0 1.6 1.3 2.9 2.9 3 2.1.2 4.6.2 7.1.2s5 0 7.1-.2c1.6-.1 2.9-1.4 2.9-3z"/><path d="M10 9l5 3-5 3z" fill="var(--bg,#0b0716)"/>',
      instagram: '<rect x="3" y="3" width="18" height="18" rx="5" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="12" cy="12" r="4" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="17.5" cy="6.5" r="1.2"/>',
      facebook: '<path d="M14 8h3V4h-3a4 4 0 0 0-4 4v2H7v4h3v8h4v-8h3l1-4h-4V8z"/>',
      x: '<path d="M4 4l16 16M20 4L4 20" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"/>',
    };
    const names = { linkedin: 'LinkedIn', youtube: 'YouTube', instagram: 'Instagram', facebook: 'Facebook', x: 'X' };
    const s = site.social || {};
    const links = Object.keys(icons).filter((k) => typeof s[k] === 'string' && /^https:\/\//.test(s[k]))
      .map((k) => `<a href="${s[k]}" target="_blank" rel="noopener" aria-label="NetherTech on ${names[k]}"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">${icons[k]}</svg></a>`);
    return links.length ? `<div class="nf-follow"><b>Follow us</b><div>${links.join('')}</div></div>` : '';
  },
  // D-118: the yearly discount is set in SKYNET; pages are built with site.json's value and site.js swaps in the live one.
  pct() { return `<span data-yearly-pct>${site.billing.yearlyDiscountPct}</span>`; },
  yearly(code) {
    const p = site.plans.find((x) => x.code === code);
    if (!p) throw new Error(`Unknown plan ${code}`);
    const v = Math.round(p.price * (100 - site.billing.yearlyDiscountPct)) / 100;
    return `<span data-yearly-usd="${p.price}">$${v.toFixed(2)}</span>`;
  },
  lowPrice() { return String(Math.min(...site.plans.map((p) => p.price))); },
  highPrice() { return String(Math.max(...site.plans.map((p) => p.price))); },
};

function fill(text, ctx) {
  return text
    .replace(/\{\{>\s*([\w-]+)\s*\}\}/g, (_, n) => fill(partial(n), ctx))
    .replace(/\{\{@(\w+)(?::([\w-]+))?\}\}/g, (_, n, arg) => {
      if (!helpers[n]) throw new Error(`Unknown helper @${n}`);
      return helpers[n](arg);
    })
    .replace(/\{\{\s*([\w.]+)\s*\}\}/g, (m, p) => {
      const v = lookup(p, ctx);
      if (v === undefined) throw new Error(`Unknown token ${m}`);
      return String(v);
    });
}

function faqSchema(body) {
  const items = [...body.matchAll(/<details class="faq-item"[^>]*>\s*<summary>([\s\S]*?)<\/summary>\s*<div class="faq-a">([\s\S]*?)<\/div>\s*<\/details>/g)];
  if (!items.length) return null;
  return {
    '@type': 'FAQPage',
    mainEntity: items.map(([, q, a]) => ({ '@type': 'Question', name: strip(q), acceptedAnswer: { '@type': 'Answer', text: strip(a) } })),
  };
}

const organization = {
  '@type': 'Organization',
  '@id': `${site.baseUrl}/#organization`,
  name: site.name,
  url: `${site.baseUrl}/`,
  logo: `${site.baseUrl}/assets/img/logo.png`,
  slogan: site.tagline,
  description: 'NetherTech is a browser-based cloud phone system (cloud PBX) for businesses: virtual numbers, extensions, visual call flows and business SMS, managed from one dashboard.',
  brand: { '@type': 'Brand', name: site.name },
  ...(Object.values(site.social || {}).length ? { sameAs: Object.values(site.social) } : {}),
  parentOrganization: { '@type': 'Organization', '@id': `${site.company.url}/#organization`, name: site.company.name, legalName: site.company.legalName, url: site.company.url, address: { '@type': 'PostalAddress', addressCountry: 'IN' } },
  knowsAbout: ['Cloud telephony', 'Cloud PBX', 'Hosted PBX', 'Business phone systems', 'VoIP', 'Call center software', 'Contact center software', 'BPO telephony', 'IVR phone menus', 'Call routing', 'Call recording', 'Business SMS', 'Virtual phone numbers'],
  areaServed: [{ '@type': 'Country', name: 'India' }, { '@type': 'Country', name: 'United States' }, { '@type': 'Country', name: 'Philippines' }, { '@type': 'Country', name: 'Vietnam' }],
  ...(site.contact.email || site.contact.phone
    ? { contactPoint: { '@type': 'ContactPoint', contactType: 'sales', ...(site.contact.email && { email: site.contact.email }), ...(site.contact.phone && { telephone: site.contact.phone }) } }
    : {}),
};

const pages = readdirSync(join(root, 'src/pages'), { recursive: true }).filter((f) => f.endsWith('.html'));
const sitemap = [];
// D-137: what the live chat AI agent knows: the plain text of every public page and help article, rebuilt with the
// site, so the agent learns a change as soon as it is published. Read by the NetherTech server (cached for an hour).
const knowledge = [];
const pageText = (html) => html
  .replace(/<(script|style|svg|noscript|template)\b[\s\S]*?<\/\1>/gi, ' ')
  .replace(/<(br|\/p|\/li|\/h[1-6]|\/tr|\/div|\/section|\/dt|\/dd)\b[^>]*>/gi, '\n')
  .replace(/<[^>]+>/g, ' ')
  .replace(/&#x([0-9a-f]+);/gi, (_, h) => String.fromCodePoint(parseInt(h, 16))).replace(/&#(\d+);/g, (_, d) => String.fromCodePoint(Number(d)))
  .replace(/&nbsp;/g, ' ').replace(/&amp;/g, '&').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&quot;/g, '"').replace(/&#39;|&rsquo;|&lsquo;/g, "'").replace(/&ldquo;|&rdquo;/g, '"').replace(/&mdash;/g, '—').replace(/&ndash;/g, '–').replace(/&hellip;/g, '…').replace(/&rarr;/g, '→').replace(/&[a-z]+;/g, ' ')
  .split('\n').map((l) => l.replace(/\s+/g, ' ').trim()).filter(Boolean).join('\n');
for (const file of pages) {
  const raw = readFileSync(join(root, 'src/pages', file), 'utf8');
  const m = raw.match(/^<!--meta\s*([\s\S]*?)-->\s*/);
  if (!m) throw new Error(`${file}: missing <!--meta {...} --> header`);
  const meta = JSON.parse(m[1]);
  const body = fill(raw.slice(m[0].length), { site, page: meta });
  const url = `${site.baseUrl}${meta.path}`;
  if (!meta.noindex && meta.path !== '/404') {
    const text = pageText(body.replace(/<aside class="kb-side"[\s\S]*?<\/aside>/, ''));
    if (text.length > 80) knowledge.push({ url, title: (meta.ogTitle || meta.title).replace(/\s*\|\s*NetherTech( Help)?\s*$/, ''), help: meta.path.startsWith('/help/'), text: text.slice(0, 20000) });
  }

  const webpage = {
    '@type': meta.pageType || 'WebPage', '@id': `${url}#webpage`, url, name: meta.title, description: meta.description, inLanguage: 'en',
    isPartOf: { '@id': `${site.baseUrl}/#website` }, publisher: { '@id': `${site.baseUrl}/#organization` },
    dateModified: meta.updated || site.updated,
    primaryImageOfPage: `${site.baseUrl}${meta.image || '/assets/img/og.png'}`,
    speakable: { '@type': 'SpeakableSpecification', cssSelector: ['h1', '.answer-box p'] },
    ...(meta.about && { about: meta.about.map((name) => ({ '@type': 'Thing', name })) }),
  };
  const graph = [organization, webpage];
  if (meta.people) {
    for (const p of site.team) graph.push({ '@type': 'Person', '@id': `${site.baseUrl}/about#${p.id}`, name: p.name, jobTitle: p.role, image: `${site.baseUrl}${p.photo}`, sameAs: p.links, worksFor: { '@id': `${site.baseUrl}/#organization` } });
  }
  if (meta.path === '/') graph.push({ '@type': 'WebSite', '@id': `${site.baseUrl}/#website`, url: `${site.baseUrl}/`, name: site.name, publisher: { '@id': `${site.baseUrl}/#organization` } });
  if (meta.path !== '/' && meta.crumb) {
    const items = [{ '@type': 'ListItem', position: 1, name: 'Home', item: `${site.baseUrl}/` }];
    if (meta.post) items.push({ '@type': 'ListItem', position: 2, name: "What's Poppin'", item: `${site.baseUrl}/blog/` });
    if (meta.parent) items.push({ '@type': 'ListItem', position: items.length + 1, name: meta.parent.name, item: `${site.baseUrl}${meta.parent.path}` });
    items.push({ '@type': 'ListItem', position: items.length + 1, name: meta.crumb, item: url });
    graph.push({ '@type': 'BreadcrumbList', itemListElement: items });
  }
  if (meta.product) {
    graph.push({
      '@type': 'SoftwareApplication',
      name: 'NetherTech Business Phone',
      applicationCategory: 'BusinessApplication',
      applicationSubCategory: 'Cloud PBX',
      operatingSystem: 'Web browser',
      url: `${site.baseUrl}/pricing`,
      publisher: { '@id': `${site.baseUrl}/#organization` },
      offers: site.plans.map((p) => ({ '@type': 'Offer', name: p.name, price: String(p.price), priceCurrency: 'USD', url: `${site.baseUrl}/pricing#${p.code}`, description: `Per user per month. ${p.users}, ${p.minutes} minutes per user, ${numbersText(p)}.` })),
    });
  }
  if (meta.service) {
    graph.push({
      '@type': 'Service', '@id': `${url}#service`, name: meta.service.name, serviceType: meta.service.type, description: meta.description, url,
      provider: { '@id': `${site.baseUrl}/#organization` }, brand: { '@type': 'Brand', name: site.name },
      areaServed: [{ '@type': 'Country', name: 'United States' }, { '@type': 'Country', name: 'India' }],
      offers: { '@type': 'Offer', url: `${site.baseUrl}${meta.service.offerPath || '/pricing'}`, priceCurrency: meta.service.currency || 'USD', ...(meta.service.price && { price: String(meta.service.price) }), description: meta.service.offer },
    });
  }
  if (meta.post) {
    const p = site.posts.find((x) => x.slug === meta.post);
    graph.push({ '@type': 'BlogPosting', headline: p.title, description: p.excerpt, image: `${site.baseUrl}${p.image}`, datePublished: p.date, dateModified: p.date, author: { '@type': 'Organization', name: site.name }, publisher: { '@id': `${site.baseUrl}/#organization` }, mainEntityOfPage: url });
    meta.image = p.image; meta.ogType = 'article';
  }
  if (meta.path === '/blog/') {
    graph.push({ '@type': 'ItemList', name: "What's Poppin' at NetherTech", itemListElement: site.posts.map((p, i) => ({ '@type': 'ListItem', position: i + 1, url: `${site.baseUrl}/blog/${p.slug}`, name: p.title })) });
  }
  const faq = faqSchema(body);
  if (faq) graph.push(faq);

  // Open Graph: a short share title (no "| NetherTech") and the page's description unless the page sets its own.
  const ogTitle = meta.ogTitle || meta.title.replace(/\s*\|\s*NetherTech\s*$/, '');
  const ogDescription = meta.ogDescription || meta.description;
  let html = fill(partial('layout'), { site, page: { ogType: 'website', image: '/assets/img/og.png', bodyClass: '', ...meta, ogTitle, ogDescription, url, body, schema: JSON.stringify({ '@context': 'https://schema.org', '@graph': graph }).replace(/</g, '\\u003c'), robots: meta.noindex ? 'noindex, follow' : 'index, follow' } });
  html = wrapMoney(html);
  if (meta.nav) html = html.replaceAll(`data-nav="${meta.nav}"`, `data-nav="${meta.nav}" aria-current="page"`);
  mkdirSync(dirname(join(root, meta.out)), { recursive: true });
  writeFileSync(join(root, meta.out), html);
  // /help/ pages are served from knowledgebase.nethertech.io (the live server redirects them there and
  // Google indexes them on that host), so they stay out of this sitemap: a sitemap should list final URLs only.
  if (!meta.noindex && !meta.path.startsWith('/help/')) sitemap.push([url, meta.updated || site.updated]);
  console.log(`built ${meta.out}`);
}

writeFileSync(join(root, 'sitemap.xml'), `<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
${sitemap.sort((a, b) => a[0].localeCompare(b[0])).map(([u, d]) => `  <url><loc>${u}</loc><lastmod>${d}</lastmod></url>`).join('\n')}
</urlset>
`);
console.log('built sitemap.xml');

// D-137: the live chat AI agent's knowledge (see above), plus the plan facts straight from site.json.
const planFacts = [
  'NetherTech plans (prices in US dollars per user per month, billed monthly or yearly; prices are also shown in rupees on the website):',
  ...site.plans.map((p) => `- ${p.name}: $${p.price} per user per month. ${p.users} (up to ${p.maxUsers}). ${p.minutes} minutes per user per month. ${numbersText(p)}. ${p.tagline}.`),
  `Yearly billing saves ${site.billing?.yearlyDiscountPct ?? 0}% on ${site.billing?.appliesTo ?? 'voice plans'}.`,
  `Sign up: ${site.signupUrl}. Sign in: ${site.loginUrl}. Book a demo: ${site.baseUrl}/book-a-demo. Pricing: ${site.baseUrl}/pricing. Help centre: https://knowledgebase.nethertech.io.`,
  `NetherTech is built by ${site.company?.legalName || 'BeeQ Media Labs (OPC) Pvt Ltd'}, India.`,
].join('\n');
knowledge.unshift({ url: `${site.baseUrl}/pricing`, title: 'Plans and prices (facts)', help: false, facts: true, text: planFacts });
writeFileSync(join(root, 'assets', 'ai-knowledge.json'), JSON.stringify({ version: site.version, updated: site.updated, pages: knowledge }));
console.log(`built assets/ai-knowledge.json (${knowledge.length} pages)`);
