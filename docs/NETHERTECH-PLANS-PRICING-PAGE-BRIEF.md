# NetherTech Plans & Pricing Page
## Design & Implementation Brief

**Cinematic, conversion-focused pricing · Existing NetherTech theme · Voice + SMS/MMS + V2 roadmap**

## 1. Non-negotiable: preserve the existing NetherTech theme

This is a new/updated pricing-page experience inside the existing NetherTech website, not a brand refresh.

- Preserve the current midnight-black / deep-purple foundation with NetherTech violet and neon-magenta accents.
- Use the existing NetherTech logo exactly as supplied. Do not redraw, recolour or replace it.
- Reuse the existing font families, typography scale, header, footer, navigation, button styles, spacing conventions, border treatment, card styles, responsive breakpoints and design tokens wherever possible.
- Do not introduce the mock-up's unrelated colours or create a second visual identity.
- Do not redesign the global header or footer.
- The generated pricing mock-up is a page hierarchy and composition reference, not a pixel-perfect template. Adapt it to the live site's actual design system.
- Before coding, inspect the current marketing pricing page, shared components, CSS variables and the product billing/entitlement implementation.

**The final page must look like it belongs to the existing NetherTech website.**

## 2. Page objective and positioning

Help visitors understand the two current subscription categories (business voice and optional SMS/MMS), compare packages, estimate the right option and take a clear next step. Introduce NetherTech V2 as a separately labelled roadmap, not as a feature set currently included in purchasable plans.

Suggested H1: **Simple Plans for Modern Business Communication**

Suggested supporting copy: “A business calling platform for your team, with optional SMS and MMS packages and an AI-powered communications roadmap.” Refine claims to match released functionality.

## 3. Complete page order

1. **Pricing hero:** Headline, concise explanation, primary “Choose a Plan” CTA and secondary “Talk to Sales” CTA. Use a restrained communications visual in the existing theme.
2. **Voice plans:** Starter, Business and Enterprise pricing cards. Business may be visually emphasised, but all plans remain clear and selectable. Show per-user monthly price, included minutes per user, number allocation and confirmed differentiators.
3. **Voice plan comparison:** Accessible feature-by-feature comparison table.
4. **Voice team-size / price calculator:** If supported by actual billing rules, allow plan and user selection and show transparent estimated recurring price and included minutes.
5. **SMS/MMS packages:** Four optional company-level messaging subscriptions, clearly separate from voice.
6. **SMS/MMS comparison and top-ups:** Credit allowance, shared company balance, SMS segment consumption, MMS consumption, top-ups and A2P requirement.
7. **NetherTech V2 roadmap:** Planned AI-powered lead engagement and connected communications, visually distinct from current plans.
8. **Billing, payment and verification:** Plain-language explanation of billing, currency, taxes, payment and messaging verification, only where confirmed.
9. **FAQs:** Answer-first pricing and billing answers.
10. **Closing CTA:** “Ready to modernise your business communication?” with “Get Started” and “Talk to Sales”. Retain the existing footer.

## 4. Voice subscription plans: published figures to verify

These are the figures identified in the existing marketing content and earlier pricing discussion. Treat them as published values pending confirmation against the live billing engine.

| Plan | Published price | Published allowance |
|---|---:|---:|
| Starter | $25 / user / month | 2,000 minutes / user / month |
| Business | $49 / user / month | 5,000 minutes / user / month |
| Enterprise | $99 / user / month | 10,000 minutes / user / month |

The visual mock-up also depicts example number allocations and tier feature differences. Do not implement these as contractual entitlements until the product owner confirms exact limits and billing code supports them.

### Voice comparison feature categories

Compare, where supported by each plan:

- Monthly price per user and included calling minutes per user.
- Business phone number allocation and additional-number pricing.
- Browser calling / WebRTC and extension availability.
- Departments, users, ring groups and call queues.
- Visual call flows, IVR, business hours and call routing.
- Voicemail, hold, mute, transfer, conference and external forwarding.
- SMS template access and restrictions, if part of the voice product.
- Administration, roles, audit history, support and integrations.

The final matrix must be sourced from the current product entitlement matrix. Do not assume every V1 capability is production-ready or included in every plan.

## 5. Voice calculator requirements

The calculator may allow visitors to select a voice tier and number of users, then show estimated recurring price and included minutes.

The mock-up and earlier discussion refer to user packs of three. Confirm minimum users, increments, number allocation and calculation rules against the actual billing implementation before coding. Do not infer or invent a formula.

## 6. SMS/MMS: separate company-wide subscription

Messaging is an optional subscription separate from per-user voice plans. Credits are shared by the company account, not allocated individually to employees.

### Proposed monthly packages

| Package | Monthly credits | Proposed monthly price |
|---|---:|---:|
| Starter | 500 | ₹999 |
| Growth | 1,500 | ₹2,799 |
| Professional | 5,000 | ₹8,999 |
| Enterprise | 15,000 | ₹24,999 |

### Proposed credit consumption

| Message usage | Credits |
|---|---:|
| SMS, first segment | 1 credit |
| Each additional SMS segment | 1 additional credit |
| MMS | 4 credits |

### Proposed top-ups

| Top-up | Proposed price |
|---|---:|
| 500 credits | ₹1,099 |
| 1,000 credits | ₹1,999 |
| 5,000 credits | ₹9,499 |
| 10,000 credits | ₹18,499 |

**Commercial status:** These SMS/MMS figures are proposed values pending final approval. Do not silently present them as approved/final rates.

### Messaging comparison dimensions

Compare across Starter, Growth, Professional and Enterprise:

- Monthly credit allowance and recurring package price.
- Shared company-wide balance.
- SMS sending and segment-based credit consumption.
- MMS sending and credit consumption.
- Additional credit top-ups and pricing.
- A2P registration / verification requirement and supported routing geography.
- Usage visibility, message history, templates and administrative controls where implemented.

Keep recurring packages and top-ups distinct. Explain that SMS segment count affects consumption and MMS has a separate credit cost. Do not imply worldwide availability unless actual carrier routing supports it.

Earlier discussion specified US routing and Twilio/A2P verification. Reconfirm current provider, geography, registration requirements and fee before publishing.

## 7. NetherTech V2 roadmap

Present V2 as a clearly labelled **roadmap / planned evolution**. Do not represent it as live, included in current plans or available for immediate purchase unless release status is confirmed.

| V2 capability | Presentation guidance |
|---|---|
| AI-powered lead engagement | Planned AI-assisted follow-up through Voice, WhatsApp and SMS; avoid unconfirmed workflow promises. |
| CRM integrations | HubSpot, Pipedrive and Salesforce are planned integrations. |
| Google Sheets workflows | Planned lead workflow connection. |
| Advertising lead workflows | Meta Ads and Google Ads lead workflows are planned. |
| Predictive dialler | Planned V2 capability. |
| Desktop and mobile apps | Planned desktop and iOS / Android app direction. |
| Carrier expansion | Telnyx and Exotel are in the documented V2 carrier expansion direction. |

Suggested headline: **The Next Generation: AI-Powered Communication**

Suggested CTA: “Explore the V2 Roadmap” or “Talk to Us About V2”. Do not attach an unapproved V2 price.

Do not imply CRM records are automatically updated, leads are qualified, meetings are booked, campaigns are optimised or integrations are bidirectional unless those behaviours are explicitly specified and implemented.

## 8. Billing, payment and verification

- Separate recurring voice subscription billing from optional SMS/MMS subscription billing.
- Explain per-user voice billing and company-wide messaging credits in plain language.
- State displayed currency, billing interval, taxes and currency conversion conditions accurately.
- Explain plan changes, seat additions, cancellation and top-up purchase rules only where confirmed.
- Show A2P registration requirements and fees only after verifying current provider rules and exact fee. Any previously discussed US$5 amount is illustrative and must be verified before publication.
- Do not promise payment methods, regional availability or tax treatment without confirmation.

## 9. Visual and interaction requirements

- Use existing NetherTech design tokens and shared components. No new theme.
- Keep the page spacious and premium. Avoid congested cards and tiny text.
- Use restrained violet/magenta glow for emphasis, not as a blanket effect.
- Use subtle card entrance and scroll-reveal animations consistent with the rest of the website.
- Desktop comparison tables must be readable. On mobile, use deliberate horizontal scrolling or labelled stacked comparison rows; never shrink text until unreadable.
- Plan selection, calculators, FAQ accordions and CTAs must work.
- Support keyboard access, visible focus, sufficient contrast and reduced motion.
- Animations must not delay access to prices, hide terms or interfere with scrolling.
- Keep all pricing and feature text as crawlable HTML, not embedded in images.

## 10. SEO, AEO and GEO requirements

All page content must be optimised for **SEO (Search Engine Optimisation), AEO (Answer Engine Optimisation) and GEO (Generative Engine Optimisation)**.

### SEO
- Unique title tag, meta description, canonical URL and one clear H1.
- Logical H2/H3 headings for voice plans, SMS/MMS plans, comparisons, V2 roadmap, billing and FAQs.
- Use relevant phrases naturally, such as business phone plans, cloud business calling, business SMS plans and MMS messaging packages, only where accurate.
- Descriptive alt text for meaningful visuals and internal links to relevant product, contact and signup pages.
- Avoid keyword stuffing and duplicate copy.

### AEO
- Answer pricing questions directly: what each plan costs, how billing works, included minutes and whether SMS/MMS is separate.
- Use concise, answer-first FAQ responses.
- Explain credit consumption with clear examples where possible.
- Make limitations, eligibility and additional charges easy to find.

### GEO
- Use consistent NetherTech naming and self-contained descriptions of each subscription.
- Clearly distinguish current V1 capabilities, proposed commercial prices and planned V2 roadmap features.
- Ensure visible pricing and any structured data match exactly.
- Use structured data only when valid and supported by visible page content. Do not fabricate ratings, reviews or offers.

## 11. Implementation boundaries

- Update the existing pricing page rather than creating a duplicate pricing destination, unless current routing requires otherwise.
- Do not alter the homepage, About Us page or global design system.
- Do not replace the logo, global header, footer or navigation.
- Inspect the current pricing page, product entitlements and billing implementation before coding.
- Reuse existing components and CSS variables; avoid broad global CSS changes.
- Do not hard-code unverified plan limits, user-pack calculations, taxes, carrier coverage or payment options.
- Do not merge this documentation branch into main or deploy without explicit approval.

## 12. Required verification before publication

| Item to confirm | Why it matters |
|---|---|
| Voice plan prices and included minutes | Public pricing must match billing. |
| Minimum users and seat increments | Required for calculator and eligibility. |
| Business number allocation per plan | Must match actual entitlements. |
| Exact feature availability per tier | Avoid selling unavailable features. |
| SMS/MMS package prices and credit amounts | Proposed figures require approval. |
| SMS segment and MMS credit rules | Must match actual metering. |
| Provider, supported countries and A2P fee | Avoid outdated carrier/compliance claims. |
| Payment methods, taxes and currencies | Must match checkout and billing. |
| V2 release scope and dates | Roadmap must not imply current availability. |

## 13. Acceptance checklist

- [ ] Page matches current NetherTech theme on desktop and mobile.
- [ ] Existing header, footer, logo and global styles remain unchanged.
- [ ] Voice and SMS/MMS subscriptions are clearly separate.
- [ ] Both plan comparison sections are present and readable.
- [ ] V2 is clearly labelled as roadmap / planned scope.
- [ ] Calculators, buttons, links and accordions work.
- [ ] Commercial figures and entitlements are verified.
- [ ] SEO, AEO and GEO requirements are satisfied.
- [ ] Accessibility, reduced motion and responsive behaviour are tested.
- [ ] No unrelated homepage or About Us changes are introduced.

## 14. Draft metadata

- **Suggested URL:** `/pricing`
- **Suggested title:** NetherTech Pricing | Business Calling and SMS/MMS Plans
- **Suggested meta description:** Compare NetherTech business calling plans and optional SMS/MMS packages. Explore features, shared messaging credits and the roadmap for AI-powered business communication.

Refine metadata against final keyword research and confirmed commercial terms.

---
**END OF PLANS & PRICING PAGE DESIGN & IMPLEMENTATION BRIEF**
