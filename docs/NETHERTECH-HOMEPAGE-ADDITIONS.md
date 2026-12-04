# NetherTech Homepage Additions Documentation

**Fresh content, service experience and interactive visual implementation brief**  
**Status:** Documentation branch for Claude to read. This is a specification only. Do not treat it as permission to deploy or alter the live site without the owner's separate instruction.

## 1. Purpose and non-negotiable direction

This brief proposes additions to the existing NetherTech homepage. It is additive only. The current homepage sections, topics, order and overall design direction must remain intact.

- Do not delete, replace, rename, rewrite or rearrange any existing homepage section.
- Do not redesign the website or replace its current visual identity.
- The Channel Partners section is already included in a separate Claude instruction. Do not duplicate it.
- Only add approved content and visual treatments described here.
- Use a modern, Gen Z-friendly, conversational and energetic voice without forced slang. Businesses buy the product; young teams use it.
- All additions must be responsive across desktop, tablet and mobile.

## 2. Confirmed Services experience: Sticky Full-Cover Stacking

**Design decision: Option A, Full Cover Stacking.** Each new service panel slides over the previous panel and fully covers it. Do not use the layered-depth alternative where earlier cards remain visibly exposed.

### Scroll behaviour

1. When the visitor reaches the Services experience, pin the Services container to the viewport.
2. The visitor's normal scroll input advances the service sequence one layer at a time.
3. Service 01 appears first and holds.
4. Service 02 slides in and fully covers Service 01.
5. Service 03 slides in and fully covers Service 02.
6. Continue in the same way for every approved service.
7. After the final service layer has completed its entrance and display sequence, release the pinned container. Normal page scrolling must resume naturally into the next existing homepage section.

This is a scroll-controlled, pinned sequence, not an autoplay carousel. The visitor controls progress with the mouse wheel, trackpad, keyboard or touch scrolling. Do not hijack scroll in a way that prevents normal browser navigation or accessibility.

### Required content on every service panel

Each service panel must include:
- Service name/headline.
- Concise, benefit-led description.
- Relevant service visual or animation.
- Individual CTA button labelled **View More**, **Read More**, or a context-appropriate equivalent such as **Explore V2**.

### CTA navigation

Each service CTA must link to that service's dedicated detail page. Clicking a CTA must navigate immediately; it must not require the visitor to scroll through the remaining service layers first. Use real internal links and preserve normal browser navigation behaviour.

Suggested service detail-page URL slugs (proposals only; confirm page architecture before implementation):
- `/services/cloud-calling`
- `/services/call-routing`
- `/services/business-messaging`
- `/services/ai-lead-engagement`

Do not create duplicate pages if equivalent pages already exist. If a detail page does not yet exist, report it as a dependency and do not silently link to an unrelated page or fabricate a completed destination.

### Responsive and accessibility behaviour

- Preserve the same content hierarchy and CTA availability on desktop and mobile.
- On touch devices, use a touch-friendly implementation.
- If the pinned multi-layer interaction harms usability or performance on small screens, provide a simplified, accessible stacked or scroll-progress version rather than forcing a broken desktop interaction.
- The pinned sequence must have a clear start, one-by-one full-cover transitions, a clear final state and a natural release back to normal page scrolling.
- CTAs must remain clickable and keyboard accessible, with visible focus states and descriptive accessible names.
- Respect `prefers-reduced-motion`. Provide a usable reduced-motion experience without requiring animated transitions.
- Test mouse wheel, trackpad, keyboard scrolling, touch scrolling, browser back/forward navigation, reduced-motion settings and narrow mobile viewports.

**Visual reference:** The owner selected **A. Full Cover Stacking**. Each incoming panel must cover the previous panel completely, with the active service occupying the main visual focus. Retain NetherTech's existing dark/purple visual identity and current design system.

## 3. Existing homepage sections to preserve

The reviewed homepage source contains the following sections. Keep every one of them and retain its topic:

| Existing section | Current purpose |
|---|---|
| Hero | Main product introduction and animated dashboard / live desk visual |
| Moving feature strip | Browser calling, IVR, ring groups, queues, voicemail, SMS and related capabilities |
| The work phone, finally fixed | Problem-and-solution storytelling |
| One call, start to finish | Three-step customer call journey with 3D phone visual |
| Call flow builder | Drag-and-drop call-flow demonstration |
| Under the hood | Animated PBX routing architecture |
| Everything in one tab | Existing feature cards |
| Pricing | Starter, Business and Enterprise plans |
| From the blog | Featured articles |
| Quick answers | FAQ |
| The part you send to your boss | Employee and buyer benefits |
| Final CTA | Pricing and sales conversion |
| Footer | Navigation, company and legal links |

### Existing section enhancement: “One call, start to finish”

This is an enhancement to the existing section, not a new homepage section. Preserve the current three-step layout, copy structure, phone mock-up and overall composition.

- Use the conversation area inside the existing mobile phone visual to demonstrate live business SMS and MMS.
- Show a message being typed character by character, then sent and received.
- Where an MMS example is shown, animate a media attachment appearing in the conversation.
- The animation should feel like a real, active conversation: typing indicator or progressive text entry, message send/arrival state, and a subtle received-message transition.
- Keep the sequence legible and paced so visitors can read it.

**Non-negotiable phone-animation rule:** Do not alter, replace, re-time, reposition, resize or redesign the existing mobile phone animation. The phone itself must continue moving exactly as it does now. Apply the new SMS/MMS typing, sending, receiving and media-attachment effects only within the phone's screen/conversation content.

- Do not add a second phone, change the phone's entrance/exit or movement, or introduce a competing animation that disrupts the existing sequence.
- Keep the animation responsive and lightweight.
- On mobile or reduced-motion settings, retain a clear static or simplified conversation state.
- Use only messaging states and MMS behaviour that the product can genuinely support.

**Visual baseline:** The owner supplied a screenshot of the current “One call, start to finish” section, showing step 03 and the existing phone visual. Treat that screenshot as the visual baseline for this enhancement.

## 4. Proposed additional homepage sections

### Addition 01: SMS + MMS, beyond voice calls

**Suggested headline:** “Calls are just the start. Keep the conversation going.”

**Purpose:** Make it clear that NetherTech covers business messaging as well as voice. The current feature strip mentions Business SMS; this gives messaging a fuller showcase.

- Business SMS and MMS messaging.
- Show a realistic business conversation with a text and a media attachment.
- Explain how messaging complements the team's calling workflow.
- Keep copy short, useful and conversational.

**Visual:** A desktop-to-mobile conversation scene. A message appears in the desktop interface, then the conversation is shown on a phone with a media attachment. Avoid generic chat-bubble artwork.

**Accuracy check:** Confirm MMS implementation, carrier support and regional availability before claiming universal availability. The owner has explicitly requested SMS and MMS to be mentioned.

### Addition 02: Distributed teams, one connected business

**Suggested headline:** “Different locations. Same team. One connected line.”

**Purpose:** Show how a cloud phone system supports teams working from different offices or locations.

- A business number can be routed to the right department or team member.
- Use extensions, ring groups, queues and call routing to organise incoming calls.
- Show team members answering through the browser-based experience.

**Visual:** A stylised cinematic team environment. A call signal enters, travels through the business routing layer and reaches the selected team member. Avoid a conventional map with pins and glowing connector lines.

### Addition 03: Security and business control

**Suggested headline:** “Your business conversations. Your control.”

**Purpose:** Build confidence with business owners and IT / operations decision-makers without creating a dense security brochure.

Potential content to verify against the deployed product:
- Organisation-level data separation.
- Admin two-factor authentication.
- Audit logs for important actions.
- State data-storage information precisely and only as verified in the deployed product.

**Visual:** A refined security-control interface with animated layers for access permissions, admin verification and audit history. Avoid oversized shield icons and stock cybersecurity artwork.

### Addition 04: Old-school phone setup vs NetherTech

**Suggested headline:** “Your team's too modern for a phone setup stuck in the past.”

**Purpose:** Explain the value quickly by contrasting scattered, hardware-heavy communication with a browser-based business phone system.

- Traditional setup: desk-phone dependence, scattered personal numbers and difficult-to-manage call handling.
- NetherTech: browser-based calling, team extensions, organised call flows and business messaging.
- Keep comparisons factual; do not imply every legacy phone system has identical limitations.

**Visual:** A split-scene transformation. One side feels cluttered and disconnected; the other organised and calm. Make it a visual transformation, not a generic comparison table.

### Addition 05: NetherTech V2, AI-powered lead engagement

**Suggested headline:** “Your next lead shouldn't have to wait for a follow-up.”

**Release statement:** “NetherTech V2 — Target release: March 2027.”

**Purpose:** Present the next-generation direction of NetherTech as a major product story. Clearly distinguish planned V2 capabilities from current V1 functionality.

Planned capabilities described by the owner:
- Planned connections with HubSpot, Pipedrive and Salesforce.
- Google Sheets connection for lead workflows.
- Lead workflows involving leads generated through Meta Ads and Google Ads.
- An AI agent that can initiate calls and follow up through Voice, WhatsApp and SMS.
- Position the evolution as an AI-driven PBX and lead-engagement platform capable of handling multiple communication tasks.

**Signature visual: “The AI Lead Factory”.** Build a large sculptural digital machine from translucent glass-like components and moving data capsules. Raw lead capsules enter from different sources; the system processes and organises a sample lead; the AI agent takes over; then Voice, WhatsApp or SMS follow-up channels activate. Visitors can start the sequence and watch it progress.

Rules:
- Do not show integrations as the usual row of logos connected by glowing lines.
- Do not present V2 features as currently available.
- Do not use the phrase “Coming soon”. Use the March 2027 target release.
- Do not invent CRM sync direction, lead ingestion method, field mapping, lead qualification, booking or CRM-update actions. Those details are not confirmed.

### Addition 06: Product evolution timeline

**Suggested headline:** “Built for the calls you make today. Ready for what comes next.”

**Purpose:** Show the journey from cloud PBX foundations to AI-powered lead engagement.

**Visual:** A compact cinematic timeline with NetherTech V1 and NetherTech V2 (Target release: March 2027). Transition from organised call routing to intelligent multi-channel lead engagement. Do not imply planned V2 features are live.

## 5. Signature interactive visual concepts

These are the recommended signature experiences. They replace the earlier generic clickable call-routing dashboard and integration-logo network concepts.

### C. The Communication Control Room

**Role:** Interactive visual for the current V1 call-handling story.

**Concept:** A cinematic futuristic control room with a large circular communication interface. Incoming calls appear as live signals. Visitors choose Sales, Support or Accounts and watch the signal travel through the routing environment. The relevant agent panel activates when the call reaches its destination.

**Interaction sequence:**
1. An incoming call signal appears.
2. The visitor chooses Sales, Support or Accounts.
3. The scene transforms as the call passes through relevant routing steps.
4. The destination team / agent panel activates.
5. A completed call leaves a subtle visual trace.

**Design direction:** Premium, cinematic, spatial and tactile. It should feel like operating a communication environment, not looking at a standard analytics dashboard.

### D. The AI Lead Factory

**Role:** Signature interactive visual for NetherTech V2.

**Concept:** A large digital machine or kinetic sculpture processes leads. It should feel like an imaginative physical object made from translucent glass, precision components and moving data capsules, not a familiar SaaS workflow diagram.

**Interaction sequence:**
1. The visitor starts the experience.
2. Lead capsules enter from Meta Ads, Google Ads, Google Sheets or a connected CRM.
3. The machine sorts and processes a sample lead.
4. The AI agent takes over the follow-up step.
5. Voice, WhatsApp and SMS appear as possible follow-up channels.
6. The sequence ends with a lead-engagement outcome visual, without inventing unconfirmed qualification or booking features.

**Design direction:** 3D, cinematic and memorable. The machine itself is the metaphor for lead processing. Do not use a row of integration logos and animated connector lines as the main experience.

## 6. Suggested placement

Insert additions where they extend the story naturally. Keep all existing sections in their current order and do not remove or rename them.

| Suggested placement | New addition |
|---|---|
| After “Everything in one tab” feature cards | 01: SMS + MMS showcase |
| After SMS + MMS | 02: Distributed teams |
| After distributed teams | 03: Security and business control |
| After security | 04: Old-school setup vs NetherTech |
| After comparison | 05: NetherTech V2 / AI Lead Factory |
| After V2 showcase | 06: Product evolution timeline |
| Existing sections continue | Pricing, Blog, FAQ, Boss pitch, Final CTA and Footer remain intact |
| Already instructed separately | Channel Partners section. Do not duplicate. |

## 7. Motion, performance and accessibility

- Motion must explain a product action, not merely decorate the page.
- Do not animate every section. Preserve visual breathing room.
- Use Three.js / WebGL only where genuine 3D interaction adds value; use CSS, SVG or lightweight canvas for simpler motion.
- Lazy-load heavy scenes and assets near the viewport.
- Provide lightweight fallbacks for mobile and lower-powered devices.
- Respect reduced-motion preferences and keep the page usable without animation.
- Keep important copy as real HTML for SEO, accessibility and responsive behaviour.
- Preserve the existing responsive behaviour and design system.

## 8. Copy and brand voice

- Conversational, sharp, confident and easy to understand.
- Short headlines and clear explanations.
- Relatable situations and benefits instead of generic enterprise claims.
- Avoid forced slang, meme language and exaggerated promises.
- Clearly distinguish current V1 functionality from planned V2 functionality.

## 9. Items to verify before publication

- MMS availability by carrier, country and number type.
- Whether March 2027 should be described as a target release date or a confirmed release commitment.
- Which CRM integration actions V2 will support and whether sync is one-way or two-way.
- How Meta Ads and Google Ads leads will enter the platform.
- What the AI agent can do after contacting a lead, beyond initiating calls and follow-ups through Voice, WhatsApp and SMS.
- All security and data-residency claims against the deployed product and current infrastructure.

## 10. SEO, AEO and GEO content optimisation requirements

All new homepage content and every new service detail page must be written and structured for **SEO (Search Engine Optimisation), AEO (Answer Engine Optimisation) and GEO (Generative Engine Optimisation)**. This is a mandatory content requirement, not an optional final polish.

### SEO: Search Engine Optimisation

- Use clear search-intent-led page titles, unique meta descriptions, one descriptive H1 per page, logically nested H2/H3 headings, natural primary and supporting keyword coverage, descriptive image alt text, clean readable URLs, internal links and relevant canonical tags.
- Avoid keyword stuffing, duplicate copy and doorway-page content.

### AEO: Answer Engine Optimisation

- Write concise, direct answers to the questions prospective buyers actually ask.
- Use descriptive question-based headings where appropriate, short answer-first paragraphs, clear feature explanations, practical use cases and FAQs.
- Make service capabilities, limitations, intended users and benefits easy to extract and understand.

### GEO: Generative Engine Optimisation

- Make content clear, specific, factual and self-contained so AI-powered search and answer systems can accurately understand and reference it.
- Use consistent product and brand naming, explicit descriptions of what NetherTech does, who it serves, how each service works, and which capabilities are available now versus planned.
- Include verifiable facts and avoid vague superlatives or unsupported claims.

### Service detail-page content requirements

Each service detail page must have its own distinct search intent, topic focus, page title, meta description, H1, supporting headings, FAQs and contextual internal links. Do not create near-identical pages that merely swap service keywords.

Use natural language that is conversational, benefit-led and conversion-focused while retaining the terminology buyers use when searching for business phone systems, cloud calling, call routing, business SMS/MMS and AI lead engagement. Integrate keywords naturally; readability and accuracy come first.

### Structured data and crawlability

- Where appropriate, implement structured data using valid schema types that genuinely match the page content, such as Organization, WebSite, Service and BreadcrumbList.
- Use FAQPage markup only when the visible page content and current search-engine eligibility rules support it.
- Never add fabricated reviews, ratings, prices, availability or claims.
- Ensure important content is present in crawlable HTML and not embedded only in images, videos, animation or canvas.
- Add descriptive link text, meaningful image alt text, accessible headings and crawlable internal links.
- Do not make search-critical service information dependent on the scroll animation executing.

### GEO trust and product accuracy

- Clearly identify NetherTech as the product/brand and provide consistent, verifiable company and contact information where approved.
- Do not invent customer names, case studies, statistics, certifications, locations, integrations or performance claims.
- Keep V1 and V2 status explicit across all search-facing content.
- Planned V2 capabilities must be labelled as planned with the stated March 2027 target release, not described as currently available.
- Verify MMS availability and all security, data handling and integration claims before publication.

### Pre-launch search-quality checks

Review page titles, metadata, heading hierarchy, indexability, canonical URLs, sitemap inclusion, internal links, structured-data validity, mobile usability, page performance and rendered HTML. Validate that the animated sticky Services section does not hide content from crawlers or accessibility tools.

## 11. Implementation boundaries and acceptance criteria

- All new and revised website copy must meet the SEO, AEO and GEO requirements in Section 10, including unique service-page intent, crawlable HTML content, answer-first explanations, accurate product status and valid structured data where applicable.
- Preserve every existing homepage section, topic, order, content purpose and design direction. Do not delete, replace, rename, rewrite or rearrange existing sections.
- The new sticky Services experience must be added as an additive section or enhancement at the agreed insertion point. Do not convert unrelated homepage sections into pinned panels.
- The Channel Partners section is already covered by a separate instruction. Do not duplicate it.
- Do not redesign the global navigation, hero, pricing, blog, FAQ, final CTA or footer as part of this task.
- Do not invent product capabilities. Clearly distinguish verified V1 functionality from planned V2 functionality, and retain the stated March 2027 target release wording unless the owner updates it.
- All service CTA destinations must resolve to the correct dedicated service detail pages. If a detail page does not yet exist, report it as a dependency and do not silently link to an unrelated page or fabricate a completed destination.
- The pinned sequence must have a clear start, one-by-one full-cover transitions, a clear final state and a natural release back to normal page scrolling.
- The CTA on every service layer must remain clickable and keyboard accessible, with visible focus states and descriptive accessible names.
- Respect `prefers-reduced-motion`. Provide a usable reduced-motion experience without requiring animated transitions.
- Keep service copy as real HTML text. Ensure semantic headings, descriptive links, suitable contrast, responsive layouts and sensible loading behaviour.
- Test with mouse wheel, trackpad, keyboard scrolling, touch scrolling, browser back/forward navigation, reduced-motion settings and narrow mobile viewports.
- Do not claim implementation is complete until the above behaviours have been tested on the live preview and existing homepage sections have been regression-checked.

## 12. Approval checklist

- Approve the proposed six homepage additions.
- Approve the sticky Services interaction using Option A: Full Cover Stacking.
- Approve the service-by-service View More / Read More CTA requirement and dedicated detail-page navigation.
- Approve the SMS/MMS live typing and receiving animation inside the existing phone screen, with the phone animation completely unchanged.
- Approve the proposed insertion points and proposed URL slugs, subject to checking existing routes.
- Approve the performance, accessibility, responsive and product-accuracy requirements.
- Approve the SEO, AEO and GEO content requirements for all new homepage and service detail-page content.

---

**END OF FRESH HOMEPAGE ADDITIONS DOCUMENTATION**
