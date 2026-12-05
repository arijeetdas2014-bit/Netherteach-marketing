# NetherTech Website Visual System & About Us Page
## Design and implementation brief for Claude

**Purpose:** Apply a cohesive glassmorphism treatment across the existing NetherTech marketing website, add the requested partner-logo marquee, update the admin-agent display name, and create a separate About Us page. Preserve the existing NetherTech identity and all previously approved content.

## 1. Non-negotiable implementation principles

- Do not replace the NetherTech brand identity. Retain the existing logo, midnight/black foundation, deep-purple surfaces, violet and magenta accents, typography, navigation, footer and established visual language.
- Apply glassmorphism as a visual treatment layered onto the existing theme, not as a new theme. Use translucent dark surfaces, restrained backdrop blur, fine low-contrast borders, subtle inner highlights and controlled violet/magenta glow.
- Do not make every element a glass card. Use glass selectively for navigation surfaces, feature panels, floating interface elements, pricing/team cards and selected content containers. Keep editorial text sections clean and spacious.
- Preserve every existing homepage section, topic, order and approved copy unless this brief specifically requires an addition or targeted change. Do not remove, rename or duplicate existing sections.
- Inspect the repository, live page structure, shared components, CSS tokens and responsive behaviour before implementation. Reuse existing components and design tokens.
- Avoid broad global CSS changes. Test desktop, tablet and mobile. Do not break existing tabs, menus, sliders, pricing interactions, phone animations or service-stack interactions.

## 2. Site-wide glassmorphism visual treatment

Visual intent: premium, slick, next-generation communications technology. The result should feel spacious and intentional, not congested or over-decorated.

### Glass surface recipe
- Base surface: translucent near-black/deep-purple tint consistent with current NetherTech backgrounds.
- Border: thin, subtle white or violet-tinted edge with restrained opacity.
- Blur: backdrop blur only where it improves depth and hierarchy; avoid excessive blur or unreadable text.
- Lighting: small violet/magenta edge glows and soft highlights. Do not add bright neon outlines to every component.
- Depth: layered translucent planes, restrained shadows and clear foreground/background separation.
- Follow the existing radius system. Do not introduce oversized pill-shaped cards or inconsistent corner radii.
- Maintain text/control contrast and provide an opaque fallback when `backdrop-filter` is unsupported.

### Motion and performance
- Use subtle scroll reveals, hover depth and short transitions; motion should clarify hierarchy rather than distract.
- Respect `prefers-reduced-motion`. Avoid scroll-jacking and avoid trapping visitors in pinned sections.
- Keep page content crawlable HTML, not baked into images. Lazy-load non-critical media.
- Optimise blur layers and large effects for mobile and low-power devices.

## 3. Partner logo marquee on the homepage

Add a horizontally moving partner/ecosystem logo marquee immediately **BEFORE** the existing section titled **“One call, start to finish”**. This placement is intentional.

### Required logos
1. Twilio
2. Plivo
3. Exotel
4. Telnyx
5. Beeq Media Labs
6. Admavic
7. Skynet ERP

### Logo asset and presentation rules
- Use the real, official logo assets for every listed brand. Do not recreate logos with text, approximate them with icons or generate substitute marks.
- Use assets already in the repository or obtain official assets from authoritative brand/media resources. If an authentic asset cannot be found or its use cannot be verified, flag it for the owner rather than inventing one.
- Preserve original proportions. Use `object-fit: contain` and a consistent visual height with width determined by aspect ratio. Logos must be clearly visible, not tiny, stretched, clipped or misaligned.
- Use a jQuery marquee-style continuous horizontal loop, matching existing project conventions. First inspect whether jQuery is already loaded. Do not add a second jQuery copy.
- Make motion smooth, avoid visible gaps and horizontal page overflow, and provide pause-on-hover/focus and reduced-motion/static fallback behaviour.

## 4. Admin agent display-name update

Update the admin agent's displayed name from **“Priya”** to **“Priyanka Boral”**.

- Search exact and case-insensitive occurrences and identify references belonging to this admin agent.
- Change only relevant user-facing agent labels, greetings and profile/display name. Do not rename unrelated people or users.
- Do not change authentication IDs, database keys, API identifiers or internal machine names unless a separate migration is required and approved.
- Verify the greeting and all relevant admin surfaces display “Priyanka Boral” consistently.

## 5. Separate About Us page

Create a dedicated About Us route/page, linked from existing navigation/footer as appropriate. It must be separate and must not replace or restructure the homepage.

### Page visual concept and section order

**01. Hero — The people behind the technology**

Headline: **“Big business communication. Without the big-business setup.”**

Supporting copy: “NetherTech is building a smarter way for businesses to connect with customers. From cloud calling and business messaging to AI-powered lead engagement, we're making business communication more accessible.”

Show a cinematic communication visual with restrained animated signals. Include the approved “Built in India” statement.

**02. The problem that started everything**

Headline: **“Starting small shouldn't mean thinking small.”**

Explain that small teams seeking to serve US customers can face barriers involving US company details, banking/payment arrangements and complex communication infrastructure. Position NetherTech as an effort to make professional business communication more accessible. Do not promise NetherTech removes every legal, banking or regulatory requirement.

**03. Beyond voice: SMS and MMS**

Headline: **“A phone system should do more than make phone calls.”**

Explain the product rationale for business SMS and MMS. Show messaging animation: typing, sending, receiving and a media attachment. Do not claim universal MMS availability or imply unshipped features are live.

**04. The future: AI-powered lead engagement**

Headline: **“Your next customer shouldn't get lost in a spreadsheet.”**

Present planned V2 direction:
- Google Sheets lead workflows.
- Planned HubSpot, Pipedrive and Salesforce integrations.
- Meta Ads and Google Ads lead workflows.
- AI-assisted follow-up through Voice, WhatsApp and SMS.

Label clearly **“V2 planned — target June 2027”**. Do not depict unconfirmed automated qualification, CRM write-back, bookings or campaign optimisation as committed features.

**05. Our journey**

Use an editorial horizontal timeline:
- **2017:** Original idea planned.
- **Rethink:** Scope revisited and product direction revised.
- **30 November 2026:** Development started.
- **March 2027:** V1 target.
- **June 2027:** V2 target.

Do not state a product launched before it has launched. Exact intermediate dates are not supplied.

**06. Meet the founding team**

Headline: **“Built by people who believe technology should work for people.”**

Create two large, spacious editorial team cards, not small crowded tiles.

- **Arijeet Das — Technical Head**
  - LinkedIn: https://www.linkedin.com/in/imarijeet/
  - Facebook: https://www.facebook.com/arijeet.das.9465
- **Priyanka Boral — UI/UX Developer**
  - LinkedIn: https://www.linkedin.com/in/priyanka-boral/
  - Facebook: https://www.facebook.com/priyanka.boral.5

Use the exact two original photographs supplied by the owner. Arijeet's photo includes his dog Teja and must remain authentic.

**Photo handling is strict:**
- Do not regenerate, retouch, enhance, recolour, face-edit, replace backgrounds or otherwise alter either image.
- Preserve original files/pixels; CSS layout cropping is allowed only if needed and must not modify the source asset. Prefer original aspect ratio.
- If the originals are not in the repository, ask the owner to add the exact files. Do not substitute stock or AI images.

**07. Mission, vision and values**

Mission: “To make business communication simpler, more accessible and more intelligent, helping businesses connect with their customers without unnecessary operational complexity.”

Vision: “To build a unified communications platform where business calling, messaging and AI-powered customer engagement work together in one connected environment.”

Values: Accessibility, practical innovation, simplicity, customer connection, reliability and continuous evolution.

**08. Built in India. Designed for global communication**

Headline: **“Built in India. Ready for a connected world.”**

State that NetherTech is a product of **Beeq Media Labs (OPC) Pvt Ltd, India**. “Built in India” is approved. Describe the global ambition, starting with businesses serving US customers, without implying US incorporation or US ownership.

**09. Closing CTA**

Headline: **“Your business is ready to connect. Are you?”**

Provide **Explore NetherTech** and **Get Started** actions.

## 6. Company identity and factual guardrails

- Legal entity/operating company name supplied by owner: Beeq Media Labs (OPC) Pvt Ltd.
- “Built in India” wording is approved by the owner.
- Team: two named members only, as currently supplied.
- Development start date: 30 November 2026.
- V1 target: March 2027. V2 target: June 2027. These are target dates, not completed launches.
- Original concept planned in 2017; project scope was later reconsidered and revised.
- Do not publish the allegation that rival companies took earlier ideas or documentation. Describe the neutral, verifiable story as a rethink and revised product scope.
- If mentioning AI tooling, use cautious wording such as “AI-assisted planning and design workflows, with development supported by Claude.” Do not imply OpenAI or Anthropic officially developed, endorsed or owns NetherTech.
- Do not use unsupported market statistics such as “99.99% of cloud PBX providers do not provide SMS”.
- Do not claim NetherTech eliminates the need for US legal entities, banking, tax, carrier compliance or regulatory obligations.

## 7. SEO, AEO and GEO requirements

- Create a unique title tag, meta description, canonical URL and one clear H1 for About Us.
- Use descriptive H2/H3 headings and natural phrases around business communication, cloud PBX, business calling, SMS/MMS and AI-powered lead engagement where factually relevant.
- Use self-contained, answer-first paragraphs explaining who NetherTech is, who operates it, what problem it addresses and what is planned.
- Use accurate internal links to Product, Pricing, Contact and Get Started pages.
- Use descriptive alt text for meaningful imagery. Do not identify a team member in alt text unless the image is genuinely theirs.
- Keep important copy as crawlable HTML. Use valid structured data only when supported by visible facts. Do not fabricate awards, reviews, ratings, offices, employee counts or launch status.

## 8. Technical, accessibility and quality assurance

- Build About Us using existing component and routing conventions.
- Do not break the homepage, pricing page, navigation or approved interactive behaviour.
- Test partner marquee on desktop, tablet and mobile, including reduced-motion mode and keyboard focus.
- Test the agent name in all relevant user-facing contexts.
- Check glassmorphism contrast and fallback when `backdrop-filter` is unavailable.
- Test keyboard navigation, focus visibility, semantic headings, image alt text and screen-reader labels.
- Verify no horizontal overflow, layout shift, broken image, console error or missing asset.
- Check original team images are used byte-for-byte unchanged.
- Run existing lint, build and test commands and report results.
- Do not deploy or merge into main without explicit owner approval.

## 9. Required workflow for Claude

1. Inspect the marketing repository and identify the homepage section “One call, start to finish”, admin-agent implementation, global theme tokens and routing conventions.
2. Prepare a concise implementation plan listing files/components to change and any missing logo or portrait assets.
3. Locate and verify authentic assets for Twilio, Plivo, Exotel, Telnyx, Beeq Media Labs, Admavic and Skynet ERP.
4. Implement glassmorphism on the existing theme without replacing the brand identity.
5. Insert the jQuery-style partner logo marquee immediately before “One call, start to finish”.
6. Rename the admin agent display label from “Priya” to “Priyanka Boral”, only in the relevant agent experience.
7. Create the separate About Us page using the specified section order and content direction.
8. Use only the exact original team photographs. If not available in the repository, request the exact files.
9. Run responsive, accessibility, interaction and build checks. Provide a change summary and screenshots/preview for approval.
10. Do not deploy or merge until the owner approves.

## 10. Acceptance checklist

- [ ] Existing NetherTech theme and brand identity remain intact.
- [ ] Glassmorphism is consistent, restrained, legible and responsive.
- [ ] All seven authentic partner logos appear in a smooth marquee before “One call, start to finish”.
- [ ] Logo proportions and visual sizes are consistent and clearly visible.
- [ ] Admin agent displays “Priyanka Boral” in the relevant UI.
- [ ] A separate About Us page is created with the specified story, timeline, team, mission, vision, values and CTA.
- [ ] The two original team photos are used without alteration.
- [ ] Built in India is included.
- [ ] V1 and V2 are labelled as targets, not launched products.
- [ ] SEO, AEO and GEO requirements are implemented.
- [ ] Existing homepage, pricing page, navigation and interactions remain functional.
- [ ] No deployment or merge occurs without owner approval.

---
**END OF IMPLEMENTATION BRIEF**
