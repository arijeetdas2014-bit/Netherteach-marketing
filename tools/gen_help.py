"""Knowledge base generator: src/pages/help/index.html (hub) and one page per article.

V1 = available in today's plans. V2 = planned, target June 2027, no price, details can change.
Only facts already published on the site or in the product are used. Re-run: python3 tools/gen_help.py
"""
import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "src/pages/help"

ICONS = {
    "rocket": '<path d="M5 15c-1.5 1.5-2 5-2 5s3.5-.5 5-2"/><path d="M9 15l-3-3c1-4 4-8 9-9 1 0 2 0 3 1 1 1 1 2 1 3-1 5-5 8-9 9z"/><circle cx="15" cy="9" r="1.6"/>',
    "shield": '<path d="M12 3l7 3v6c0 4.5-3 7.5-7 9-4-1.5-7-4.5-7-9V6z"/><path d="M9 12l2 2 4-4"/>',
    "hash": '<path d="M5 9h14M5 15h14M10 4L8 20M16 4l-2 16"/>',
    "phone": '<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/>',
    "flow": '<rect x="3" y="3" width="7" height="5" rx="1"/><rect x="14" y="16" width="7" height="5" rx="1"/><rect x="14" y="3" width="7" height="5" rx="1"/><path d="M6.5 8v4.5h11V16M10 5.5h4"/>',
    "users": '<circle cx="9" cy="8" r="3.2"/><path d="M3 20c0-3.3 2.7-6 6-6s6 2.7 6 6"/><path d="M16 4.5a3 3 0 010 6M18 14.5c1.8.8 3 2.7 3 5"/>',
    "mic": '<rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5 11a7 7 0 0014 0M12 18v3"/>',
    "sms": '<path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/><path d="M8 9h8M8 13h5"/>',
    "card": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 10h18M7 15h4"/>',
    "lock": '<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V8a4 4 0 018 0v3"/>',
    "chart": '<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>',
    "spark": '<path d="M12 3l1.8 5.2L19 10l-5.2 1.8L12 17l-1.8-5.2L5 10l5.2-1.8z"/><path d="M19 15l.8 2.2L22 18l-2.2.8L19 21l-.8-2.2L16 18l2.2-.8z"/>',
}


def svg(k, w="1.8"):
    return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[k]}</svg>'


# ---------------------------------------------------------------------------------------------------------------
# Content. Each article: slug, title, summary (one-sentence answer), body (HTML), optional keywords.
# ---------------------------------------------------------------------------------------------------------------
CATS = [
    {
        "id": "start", "v": 1, "icon": "rocket", "name": "Getting started",
        "desc": "What you need, how sign-up works and your first call.",
        "articles": [
            {
                "slug": "what-you-need",
                "title": "What do I need to use NetherTech?",
                "summary": "A computer with Google Chrome or Microsoft Edge, a stable internet connection and a headset. There's nothing to install and no desk phone to buy.",
                "keywords": "requirements browser chrome edge headset hardware install",
                "body": """
<h2>The checklist</h2>
<ul>
  <li><strong>A browser:</strong> Google Chrome or Microsoft Edge on a computer.</li>
  <li><strong>Internet:</strong> a steady connection. Stability matters more than raw speed.</li>
  <li><strong>A headset:</strong> any USB or Bluetooth headset with a microphone. Laptop speakers work, but callers hear you better with a headset.</li>
</ul>
<p>Your team signs in at <a href="https://dashboard.nethertech.io">dashboard.nethertech.io</a> and makes and takes calls in a browser tab.</p>
<h2>Good to know</h2>
<ul>
  <li>Desktop, iOS and Android apps are planned for NetherTech V2. Today, NetherTech runs in the browser. See <a href="/help/v2-apps">apps for desktop and mobile</a>.</li>
  <li>Emergency calls (911) work from US and Canadian numbers only after you register an emergency address on the number. See <a href="/help/emergency-calls">emergency calling</a>. Keep another way to reach emergency services.</li>
</ul>""",
            },
            {
                "slug": "sign-up",
                "title": "How do I sign up for NetherTech?",
                "summary": "Pick a plan and the number of users, reserve your first business number, pay, then verify your business. Calls go live once verification is approved.",
                "keywords": "signup register account create plan checkout start",
                "body": """
<h2>Step by step</h2>
<ol>
  <li><strong>Choose a plan</strong> on the <a href="/pricing">pricing page</a>: Starter, Business or Enterprise, monthly or yearly.</li>
  <li><strong>Set your team size:</strong> at least 3 users on Starter, 5 on Business or 10 on Enterprise. You can add users one at a time later.</li>
  <li><strong>Create your account</strong> and verify your email address.</li>
  <li><strong>Choose your number and pay.</strong> The number is reserved for you while your business is verified. Pay in rupees through Razorpay or in US dollars through PayPal.</li>
  <li><strong>Upload your business documents</strong> for verification (KYC). See <a href="/help/verification-documents">which documents you need</a>.</li>
  <li><strong>Start calling</strong> once verification is approved.</li>
</ol>
<h2>Good to know</h2>
<ul>
  <li>You have 30 days from payment to complete verification. If it's rejected, you get a full refund.</li>
  <li>The dashboard shows a <strong>Getting started</strong> checklist so you can pick up where you left off.</li>
</ul>""",
            },
            {
                "slug": "getting-started-checklist",
                "title": "What's on the Getting started checklist?",
                "summary": "The dashboard walks your admin through the setup tasks in order, from verifying your email to making a test call. You can skip it and come back later.",
                "keywords": "onboarding checklist first login setup tasks",
                "body": """
<h2>The tasks</h2>
<ol>
  <li>Verify your email address</li>
  <li>Choose your number and pay</li>
  <li>Upload business documents (KYC)</li>
  <li>Verification approved</li>
  <li>Turn on two-factor sign-in</li>
  <li>Invite your team</li>
  <li>Make a test call from your browser</li>
</ol>
<p>A task is ticked off only when it's actually done, not when you open the page. Skipping the checklist keeps your progress.</p>
<h2>What's already set up for you</h2>
<p>Every new company starts with a <strong>General</strong> department and <strong>extension 101</strong>. A number without a published call flow rings extension 101, so you won't miss calls while you set things up.</p>""",
            },
            {
                "slug": "first-test-call",
                "title": "How do I make my first test call?",
                "summary": "Sign in to the dashboard in Chrome or Edge, allow microphone access when the browser asks, plug in your headset and call your own mobile from the dialler.",
                "keywords": "test call microphone permission headset audio first call",
                "body": """
<h2>Step by step</h2>
<ol>
  <li>Sign in at <a href="https://dashboard.nethertech.io">dashboard.nethertech.io</a> in Chrome or Edge.</li>
  <li>When the browser asks to use your microphone, choose <strong>Allow</strong>.</li>
  <li>Open the dialler, enter your own mobile number and press call.</li>
  <li>Answer on your mobile and check you can hear each other.</li>
  <li>Now call your business number from your mobile to check incoming calls ring in the browser.</li>
</ol>
<h2>No sound?</h2>
<ul>
  <li>Check the microphone permission in the address bar (the lock or camera icon) and set it to Allow.</li>
  <li>Make sure the right headset is selected as the input and output device in your computer's sound settings.</li>
  <li>Keep the dashboard tab open. Closing it means calls can't reach you in the browser.</li>
</ul>""",
            },
        ],
    },
    {
        "id": "verify", "v": 1, "icon": "shield", "name": "Business verification",
        "desc": "KYC documents, deadlines and what happens if it's rejected.",
        "articles": [
            {
                "slug": "why-verify",
                "title": "Why do I have to verify my business?",
                "summary": "Phone carriers require every business to prove who it is before it uses business numbers. This know-your-customer (KYC) check helps stop spam and fraud.",
                "keywords": "kyc verification why carrier compliance",
                "body": """
<p>Carriers such as Twilio and Plivo, which provide NetherTech's numbers, must know which business is behind each number. Without verification, numbers can't be activated for calls or messages.</p>
<h2>What it means for you</h2>
<ul>
  <li>You verify once, when you sign up.</li>
  <li>Your number stays reserved while the check runs.</li>
  <li>If verification is rejected, you get a full refund.</li>
</ul>""",
            },
            {
                "slug": "verification-documents",
                "title": "Which documents do I need for verification?",
                "summary": "Business proof (such as GST, incorporation or US formation documents), a PAN for Indian businesses and photo ID of the authorised person. Address proof is optional.",
                "keywords": "documents kyc gst pan aadhaar id proof upload pdf",
                "body": """
<h2>The documents</h2>
<ul>
  <li><strong>Business proof:</strong> for example a GST certificate, certificate of incorporation or US formation documents.</li>
  <li><strong>PAN</strong> for businesses registered in India.</li>
  <li><strong>Photo ID</strong> of the person authorised to act for the business. If you use Aadhaar, upload a masked copy only.</li>
  <li><strong>Address proof</strong> is optional.</li>
</ul>
<h2>File rules</h2>
<p>PDF, JPG or PNG, up to 5 MB each. Documents are stored in India (Mumbai) and only used for verification.</p>""",
            },
            {
                "slug": "verification-deadline",
                "title": "How long do I have to complete verification?",
                "summary": "30 days from payment. Your number is reserved in the meantime. If nothing is submitted within 30 days, the number is released and your payment is refunded.",
                "keywords": "deadline 30 days time limit reserved number refund",
                "body": """
<ul>
  <li>The 30 days start when you pay.</li>
  <li>Your chosen number is held for you during that time.</li>
  <li>If no documents arrive in 30 days, the number is released and you're refunded in full.</li>
</ul>
<p>Tip: upload your documents straight after paying. Approval timing depends on the carrier.</p>""",
            },
            {
                "slug": "verification-rejected",
                "title": "What if my verification is rejected?",
                "summary": "The reserved number is released and your payment is refunded in full to the original payment method. If the reviewer only asks for changes, you can fix and resubmit within the 30 days.",
                "keywords": "rejected refund resubmit changes requested",
                "body": """
<h2>Two possible outcomes</h2>
<ul>
  <li><strong>Changes requested:</strong> the dashboard tells you what to fix. Upload the corrected documents within the original 30 days.</li>
  <li><strong>Rejected:</strong> the number is released and you get a full refund through Razorpay or PayPal, whichever you paid with.</li>
</ul>""",
            },
        ],
    },
    {
        "id": "numbers", "v": 1, "icon": "hash", "name": "Phone numbers",
        "desc": "Included numbers, Indian and US numbers, releasing numbers.",
        "articles": [
            {
                "slug": "included-numbers",
                "title": "How many numbers come with my plan?",
                "summary": "Every plan includes number credits for your company: 1 on Starter, 2 on Business and 5 on Enterprise. Each number you get, a replacement number and a number you bring in uses one credit. Released numbers keep their credit.",
                "keywords": "how many numbers included plan extra ported credits release replace swap",
                "body": """
<table>
  <thead><tr><th>Plan</th><th>Free numbers per company</th></tr></thead>
  <tbody><tr><td>Starter</td><td>1</td></tr><tr><td>Business</td><td>2</td></tr><tr><td>Enterprise</td><td>5</td></tr></tbody>
</table>
<p>You pick one number at checkout and the rest after your business is verified. Each number can have its own call flow. We buy a number only after it is paid for: your plan pays for numbers on a credit, and your <a href="/help/wallet">Wallet</a> pays for extra numbers.</p>
<h2>Number credits</h2>
<ul>
  <li>Each number you get uses one credit: the number you pick at checkout, numbers you add later, a new number that replaces one phones flag as spam, and a number you <a href="/help/port-numbers">bring from another carrier</a>.</li>
  <li><strong>Releasing or replacing a number does not give its credit back.</strong> For example, with 3 credits: 2 numbers in your first month, then one is replaced, means all 3 credits are used.</li>
  <li>You see how many you have used in Call flows → Buy number. A bigger plan gives you more credits.</li>
</ul>
<h2>Numbers beyond your credits</h2>
<ul>
  <li>Extra numbers cost $7 a month (local) or $9.99 a month (toll-free). The rest of the current billing period is paid from your Wallet straight away, then each extra number is billed with your plan.</li>
  <li>If your Wallet is too low, top it up first: nothing is bought until it is paid.</li>
</ul>""",
            },
            {
                "slug": "indian-numbers",
                "title": "Can I get an Indian phone number?",
                "summary": "Yes, if your business is registered in India. Indian numbers come through Plivo, which must approve your verification before the number is activated.",
                "keywords": "india indian number plivo local",
                "body": """
<ul>
  <li>Indian numbers are for businesses registered in India.</li>
  <li>They're provided by Plivo and activated after Plivo approves your KYC.</li>
  <li>Numbers in other countries, such as US local numbers, come through Twilio.</li>
</ul>
<p>You can have Indian and US numbers in the same company dashboard.</p>""",
            },
            {
                "slug": "us-number-from-india",
                "title": "Can my team in India answer a US number?",
                "summary": "Yes. US customers dial a local US business number, and the call rings your team in India in their browser. Outbound calls show the US number as caller ID.",
                "keywords": "us number india answer caller id local",
                "body": """
<ol>
  <li>Choose a US local number at checkout.</li>
  <li>Set business hours in a US time zone in your call flow.</li>
  <li>Ring a department or user group of agents in India.</li>
</ol>
<p>Read more on <a href="/us-number-for-indian-business">US numbers for Indian businesses</a> or the guide <a href="/blog/us-business-number-for-teams-in-india">how a team in India can answer a US number</a>.</p>""",
            },
            {
                "slug": "port-numbers",
                "title": "Can I bring my existing number to NetherTech?",
                "summary": "Yes, for US local numbers. In Call Management → Numbers & Devices, enter the numbers and your current carrier's account details, upload a recent bill and send the request. The fee comes from your Wallet.",
                "keywords": "port porting transfer bring existing number carrier loa",
                "body": """
<h2>What you need</h2>
<ul>
  <li>The numbers to move (US local numbers, up to 50 in one request, all on the same account).</li>
  <li>The account details exactly as your current carrier has them: account name, account number, main number and service address.</li>
  <li>The port-out PIN, if your carrier uses one (mobile numbers always do).</li>
  <li>A recent bill (from the last 30 days) as a PDF, PNG or JPG.</li>
  <li>The name and email of the person allowed to sign for the account.</li>
</ul>
<h2>Step by step</h2>
<ol>
  <li>Open <strong>Call Management → Numbers &amp; Devices → Bring your numbers</strong> and choose <strong>Move numbers</strong>.</li>
  <li>Fill in the form and attach the bill. NetherTech first checks that each number can move.</li>
  <li>Send the request. The porting fee is taken from your <a href="/help/wallet">Wallet</a>.</li>
  <li>The person you named gets an email to sign the letter of authorisation. Nothing moves until it's signed (within 30 days).</li>
  <li>Follow the status on the same page: checking → waiting for signature → moving → done. Each number shows its move date.</li>
</ol>
<p>Calls keep working on your old carrier until the move date. Moved numbers then appear with your other numbers, ready for a call flow.</p>
<h2>Cost</h2>
<ul>
  <li>A one-time porting fee per number, shown on the page before you send. Rupee wallets pay the rupee amount.</li>
  <li>Each moved number uses one of your plan's included numbers. Beyond those, it's an extra number: the rest of this billing period is taken with the fee, then it's billed with your plan.</li>
  <li>If you cancel before the numbers start moving, or the request is rejected before any number moves, the whole amount goes back to your Wallet.</li>
</ul>
<h2>Good to know</h2>
<ul>
  <li>Toll-free numbers and numbers outside the US can't be moved this way yet. <a href="/contact">Contact support</a>.</li>
  <li>Only the Owner, Company Admins and custom roles with billing access can send porting requests.</li>
</ul>""",
            },
            {
                "slug": "caller-name",
                "title": "How do I show my business name on calls?",
                "summary": "Turn on Caller name and verified calls in Call Management → Numbers & Devices. Your US local numbers then show your business name (up to 15 characters) and your calls are signed as verified, so carriers are less likely to label them as spam. It's free.",
                "keywords": "caller name cnam caller id display name stir shaken verified calls spam likely",
                "body": """
<h2>What you get</h2>
<ul>
  <li><strong>Caller name (CNAM):</strong> people you call in the US can see your business name, not just the number.</li>
  <li><strong>Verified calls (STIR/SHAKEN):</strong> your calls are signed by the carrier as coming from a verified business, which helps keep them from being marked as spam.</li>
</ul>
<h2>How to set it up</h2>
<ol>
  <li>Open <strong>Call Management → Numbers &amp; Devices → Caller name and verified calls</strong> and choose <strong>Set up</strong>.</li>
  <li>Check your business details. We fill them in from your business verification; add anything missing, such as your industry and the authorised person's position and phone.</li>
  <li>Choose the caller name: up to 15 letters, digits, periods, commas or spaces, starting with a letter. It must match your business.</li>
  <li>Send it. The carrier network reviews your business first, then the caller name and verified calls. This usually takes a few days.</li>
</ol>
<p>When it's active, new US local numbers you add are included automatically. Phone carriers can take 2 to 3 days to start showing a new name.</p>
<h2>Good to know</h2>
<ul>
  <li>Works for US local numbers. Canadian and toll-free numbers aren't covered yet.</li>
  <li>Whether the name shows depends on the phone and carrier of the person you call.</li>
  <li>If the review asks for changes, the page shows the reason; fix the details and send them again.</li>
</ul>""",
            },
            {
                "slug": "releasing-numbers",
                "title": "What happens if we release several numbers?",
                "summary": "If a company releases 3 or more numbers within 30 days, calling, SMS and number changes are paused for a short review to prevent abuse. Your data stays available.",
                "keywords": "release number cancel review paused abuse",
                "body": """
<ul>
  <li>The review protects the phone network from number churning, which is a common spam pattern.</li>
  <li>During the review, your dashboard, data and recordings stay available.</li>
  <li>You can answer the review from the dashboard.</li>
  <li>A released number keeps its <a href="/help/included-numbers">number credit</a>: a new number afterwards uses another credit, or is paid from your Wallet as an extra number once your credits are used.</li>
</ul>""",
            },
        ],
    },
    {
        "id": "calls", "v": 1, "icon": "phone", "name": "Making & taking calls",
        "desc": "The browser phone, extensions, transfers and minutes.",
        "articles": [
            {
                "slug": "browser-phone",
                "title": "How do calls work in the browser?",
                "summary": "NetherTech is a cloud phone system. Your team makes and answers calls in a Chrome or Edge tab with a headset, using your business numbers.",
                "keywords": "softphone browser calls answer make outbound inbound",
                "body": """
<ul>
  <li><strong>Outbound:</strong> dial from the dashboard. Customers see your business number as caller ID.</li>
  <li><strong>Inbound:</strong> calls follow your published call flow and ring the people or teams it names.</li>
  <li><strong>Recent calls:</strong> incoming, outgoing, internal and missed calls are listed in the dashboard.</li>
</ul>
<p>Keep the dashboard tab open while you're working so calls can reach you.</p>""",
            },
            {
                "slug": "extensions",
                "title": "What are extensions and departments?",
                "summary": "Every team member gets their own extension, and you can sort people into departments so Sales rings Sales and Support rings Support. Internal calls between extensions are included.",
                "keywords": "extension department internal call general 101",
                "body": """
<ul>
  <li>Each company starts with a <strong>General</strong> department and <strong>extension 101</strong>.</li>
  <li>Give each team member an extension and a department on the <strong>Team</strong> page (<strong>Contacts &amp; Team → Team</strong>).</li>
  <li>Call a teammate by dialling their extension.</li>
  <li>A call flow can ring a single extension, a department or a <a href="/help/user-groups">user group</a>.</li>
</ul>""",
            },
            {
                "slug": "hold-transfer-conference",
                "title": "Can I hold, mute, transfer and conference calls?",
                "summary": "Yes. During a call you can hold, mute, transfer the caller to a teammate or pull a teammate into a conference call.",
                "keywords": "hold mute transfer conference merge",
                "body": """
<ul>
  <li><strong>Hold</strong> pauses the call for the caller.</li>
  <li><strong>Mute</strong> turns off your microphone.</li>
  <li><strong>Transfer</strong> passes the caller to another teammate. The list shows who's available.</li>
  <li><strong>Conference</strong> brings a teammate into the call with the caller.</li>
</ul>""",
            },
            {
                "slug": "desk-phones",
                "title": "Can I use a desk phone?",
                "summary": "Yes. Any SIP desk phone or softphone app works. An admin adds it in Call Management → Numbers & Devices → Desk phones and gets its sign-in details. It rings together with the person's browser phone and calls out from their usual number. Desk phones are free.",
                "keywords": "desk phone sip ip phone yealink polycom softphone hardware handset register",
                "body": """
<h2>Add a desk phone</h2>
<ol>
  <li>Open <strong>Call Management → Numbers &amp; Devices → Desk phones</strong> and choose <strong>Add desk phone</strong>.</li>
  <li>Pick who uses it and give it a name, such as Reception desk.</li>
  <li>Enter the details shown on the phone's SIP account settings: <strong>SIP server</strong>, <strong>user name</strong> (also the auth user name) and <strong>password</strong>. The password is shown only once; choose <strong>New password</strong> if you lose it.</li>
</ol>
<p>The page also lists nearer servers (Singapore, Ireland) if your team is far from North America. Use UDP or TCP on port 5060, or TLS on 5061.</p>
<h2>How it works</h2>
<ul>
  <li>The desk phone rings at the same time as the person's browser phone, for call flows and queues. Answering on one stops the others.</li>
  <li>Calls from the desk phone go out from the person's default number, with the same rules as the browser phone (outgoing calls, countries, Wallet for calls abroad).</li>
  <li>Dial 2 to 6 digits to ring a colleague's extension.</li>
  <li>Each person can have up to 3 desk phones.</li>
</ul>
<h2>Good to know</h2>
<p>Hold, transfer, park and conference work from the browser phone. On a desk phone, use the browser for those.</p>""",
            },
            {
                "slug": "minutes",
                "title": "How do calling minutes work?",
                "summary": "Each user gets calling minutes every month: 2,000 on Starter, 5,000 on Business and 10,000 on Enterprise. Minutes are checked when each call starts.",
                "keywords": "minutes usage allowance run out limit",
                "body": """
<table>
  <thead><tr><th>Plan</th><th>Minutes per user per month</th></tr></thead>
  <tbody><tr><td>Starter</td><td>2,000</td></tr><tr><td>Business</td><td>5,000</td></tr><tr><td>Enterprise</td><td>10,000</td></tr></tbody>
</table>
<p>You can see usage for the current cycle in <strong>Billing → Subscription</strong>. A call can be ended when the allowance runs out, so upgrade or add packs before you hit the limit.</p>""",
            },
        ],
    },
    {
        "id": "flows", "v": 1, "icon": "flow", "name": "Call flows & IVR",
        "desc": "Build, test and publish the path every call takes.",
        "articles": [
            {
                "slug": "what-is-a-call-flow",
                "title": "What is a call flow?",
                "summary": "A call flow is the set of steps a call follows when someone dials your number. You build it by dragging boxes on a canvas in the dashboard. Each number uses one published flow.",
                "keywords": "call flow builder canvas drag drop",
                "body": """
<p>Open <strong>Call flows</strong> in the dashboard, create a flow, drag in steps and connect them. Drafts save automatically. Calls only follow a flow once an admin publishes it.</p>
<p>Until a number has a published flow, its calls ring extension 101.</p>
<p>See also: <a href="/call-flows-ivr">Call Flows &amp; IVR</a>.</p>""",
            },
            {
                "slug": "call-flow-steps",
                "title": "Which steps can a call flow use?",
                "summary": "Business hours, IVR menus, ringing an extension, department or user group, queues, voicemail, forwarding to an outside number, a played message and hang up.",
                "keywords": "steps business hours ivr ring group queue voicemail forward message hang up",
                "body": """
<table>
  <thead><tr><th>Step</th><th>What it does</th></tr></thead>
  <tbody>
    <tr><td>Business hours</td><td>Splits calls by open and closed times, with your time zone, several periods a day and holidays.</td></tr>
    <tr><td>Menu (IVR)</td><td>"Press 1 for…" using keys 0–9, * and #, with timeouts and repeats.</td></tr>
    <tr><td>Ring</td><td>Rings an extension, a department or a user group, all at once or in turns.</td></tr>
    <tr><td>Queue</td><td>Holds callers with music, tells them their place in line and stops at the maximum wait you set.</td></tr>
    <tr><td>Voicemail</td><td>Records a message and emails it to the people you choose.</td></tr>
    <tr><td>Forward</td><td>Sends the call to an outside number.</td></tr>
    <tr><td>Message</td><td>Plays a greeting or announcement.</td></tr>
    <tr><td>Hang up</td><td>Ends the call.</td></tr>
  </tbody>
</table>""",
            },
            {
                "slug": "business-hours",
                "title": "How do I set business hours and holidays?",
                "summary": "Add a Business hours step at the start of your flow, choose your time zone, add one or more open periods per day and list your holidays. Closed-hours calls follow the closed branch.",
                "keywords": "business hours holidays time zone open closed",
                "body": """
<ol>
  <li>Drag a <strong>Business hours</strong> step to the start of your flow.</li>
  <li>Choose the time zone your customers expect, for example US Eastern for a US support line.</li>
  <li>Add open periods for each day. You can add several, such as a lunch break.</li>
  <li>Add holidays.</li>
  <li>Connect the <strong>open</strong> branch to your menu or ring step, and the <strong>closed</strong> branch to voicemail or a message.</li>
</ol>""",
            },
            {
                "slug": "ivr-menu",
                "title": "How do I set up a good IVR menu?",
                "summary": "Keep it to 3 or 4 options, put the most common choice first and always give callers a way to reach a person, for example by pressing 0.",
                "keywords": "ivr menu press 1 options script",
                "body": """
<ul>
  <li>Say your business name first.</li>
  <li>Say the reason, then the key: "For billing, press 2."</li>
  <li>Decide what happens if the caller presses nothing: repeat once, then send them to a person.</li>
</ul>
<p>Ready-made scripts: <a href="/blog/ivr-scripts-by-industry">IVR scripts by industry</a> and <a href="/blog/how-to-set-up-an-ivr-menu">how to set up an IVR menu</a>.</p>""",
            },
            {
                "slug": "greetings-hold-music",
                "title": "Can I use my own greetings and hold music?",
                "summary": "Yes. Type a greeting and have it read aloud in English (India, US or UK) or Hindi, or upload an MP3 or WAV up to 5 MB. Queues can use NetherTech's hold music or yours.",
                "keywords": "greeting text to speech hindi upload mp3 wav hold music",
                "body": """
<ul>
  <li><strong>Typed greeting:</strong> read by a voice in English (India, US or UK) or Hindi.</li>
  <li><strong>Your recording:</strong> MP3 or WAV, up to 5 MB.</li>
  <li><strong>Hold music:</strong> NetherTech's or your own tune.</li>
</ul>""",
            },
            {
                "slug": "test-and-publish",
                "title": "How do I test and publish a call flow?",
                "summary": "Run the test-call simulator to walk a pretend call through every branch, then publish. Only an admin with two-factor sign-in can publish, and calls already in progress keep the version they started on.",
                "keywords": "test simulator publish version history",
                "body": """
<ol>
  <li>Open the flow and start the <strong>test call</strong> simulator.</li>
  <li>Try every branch, including wrong keys and closed hours.</li>
  <li>Fix anything the validation flags.</li>
  <li>Publish. You'll be asked for two-factor sign-in.</li>
</ol>
<p>Published versions are kept, and changes are written to the audit log.</p>""",
            },
        ],
    },
    {
        "id": "team", "v": 1, "icon": "users", "name": "Team & roles",
        "desc": "Inviting people, roles, departments and user groups.",
        "articles": [
            {
                "slug": "invite-team",
                "title": "How do I add people to my team?",
                "summary": "Go to Contacts & Team → Team → Team Members, add the person, choose their role and department, and give them an extension. Add users one at a time after your plan's minimum.",
                "keywords": "invite add user team member seat",
                "body": """
<ol>
  <li>Open <strong>Contacts &amp; Team → Team</strong> and choose <strong>Add Team Member</strong>.</li>
  <li>Add the team member and choose their <strong>role</strong> and <strong>department</strong>.</li>
  <li>They sign in at the dashboard and can take calls once your business is verified.</li>
</ol>
<h2>Need more seats?</h2>
<p>Add users in <strong>Billing → Subscription → Change plan</strong>. Starter starts at 3 users, Business at 5 and Enterprise at 10; after that you add users one at a time, up to 100.</p>""",
            },
            {
                "slug": "roles",
                "title": "What roles are there?",
                "summary": "There are four fixed roles: Owner, Company Admin, Manager and Agent. Admins can also create custom roles that tick exactly what a person may do.",
                "keywords": "roles owner admin manager supervisor agent permissions",
                "body": """
<table>
  <thead><tr><th>Role</th><th>Can</th></tr></thead>
  <tbody>
    <tr><td>Owner</td><td>Everything, including live-call listening permissions for others. The company always keeps its Owner.</td></tr>
    <tr><td>Company Admin</td><td>Manage the account, team, numbers, call flows, billing, Wallet and security settings.</td></tr>
    <tr><td>Manager</td><td>Look after a team: company reports and wallboard, live calls, everyone's recordings.</td></tr>
    <tr><td>Agent</td><td>Make and take calls; sees their own calls, texts and reports.</td></tr>
  </tbody>
</table>
<p>Need something in between? See <a href="/help/custom-roles">custom roles</a>.</p>
<p>Sensitive actions, such as publishing a call flow or changing plans, need two-factor sign-in.</p>""",
            },
            {
                "slug": "custom-roles",
                "title": "Can I create my own roles?",
                "summary": "Yes. In Team → Roles & Permissions, the Owner and Company Admins can create custom roles and tick exactly what each may do, from 19 permissions in 4 groups.",
                "keywords": "custom role permissions create role access rights",
                "body": """
<h2>Create a role</h2>
<ol>
  <li>Open <strong>Team → Roles &amp; Permissions</strong> and create a role. Every permission starts off.</li>
  <li>Tick what the role may do. Permissions come in four groups: <strong>Calls &amp; texts</strong>, <strong>Reports</strong>, <strong>Team &amp; contacts</strong> and <strong>Setup &amp; money</strong>.</li>
  <li>Give the role to people from the role menu on the Team page, or invite someone straight into it.</li>
</ol>
<h2>Good to know</h2>
<ul>
  <li>A custom role starts from Agent: anything you don't tick is off, including outgoing calls and texts.</li>
  <li>Nobody can give a permission they don't have themselves. Only the Owner can give live-call listening permissions.</li>
  <li>Roles that handle setup, money or invitations need two-factor sign-in.</li>
  <li>Creating and changing roles needs two-factor sign-in.</li>
</ul>""",
            },
            {
                "slug": "user-groups",
                "title": "What are user groups?",
                "summary": "A user group is a named set of team members, such as \"Weekend support\". A call flow can ring a whole group. A company can have up to 50 groups of up to 200 members each.",
                "keywords": "user group ring group weekend",
                "body": """
<ul>
  <li>Create groups on the <strong>Team</strong> page, in the <strong>User Groups</strong> tab.</li>
  <li>In a call flow, a Ring step can ring every active member of a group.</li>
</ul>""",
            },
        ],
    },
    {
        "id": "recordings", "v": 1, "icon": "mic", "name": "Recordings & voicemail",
        "desc": "Turning recording on, how long it's kept, voicemail.",
        "articles": [
            {
                "slug": "call-recording",
                "title": "Does NetherTech record calls?",
                "summary": "Only if you turn it on. Recording is off by default. In Call Management → Call Settings → Call recording, an admin chooses which calls are recorded and what callers hear first.",
                "keywords": "recording record consent announcement who can listen",
                "body": """
<h2>Choose which calls</h2>
<ul>
  <li><strong>Incoming</strong>, <strong>outgoing</strong> or both (callbacks count as outgoing).</li>
  <li><strong>All calls</strong>, <strong>chosen numbers</strong> or <strong>chosen people</strong>.</li>
  <li>Recording starts when someone answers and covers the whole call.</li>
</ul>
<h2>The announcement</h2>
<ul>
  <li>Turn it on or off. Use the standard sentence, type your own words to be read aloud, or upload your own recording.</li>
  <li>Incoming callers hear it first; on outgoing calls the person you call hears it when they answer.</li>
  <li>Check the recording rules that apply to your business and your callers' locations.</li>
</ul>
<h2>Who can listen</h2>
<p>The Owner, Company Admins and Managers can hear every recording. Everyone else hears only calls they answered, placed or recorded. Recordings are in <strong>Conversations</strong>.</p>""",
            },
            {
                "slug": "recording-retention",
                "title": "How long are recordings kept?",
                "summary": "90 days by default. In Call Settings → Call recording you can choose 30, 90, 180 or 365 days, or keep recordings. They're stored privately in India.",
                "keywords": "retention delete 30 90 180 365 days keep storage",
                "body": """<p>Recordings, voicemail and verification documents are stored in India (Mumbai). Recordings older than your chosen period are deleted automatically.</p>""",
            },
            {
                "slug": "voicemail",
                "title": "Where does voicemail go?",
                "summary": "Voicemail is emailed to the account owner or the admins you choose, and stored privately in the dashboard.",
                "keywords": "voicemail email after hours",
                "body": """<p>Add a <strong>Voicemail</strong> step to your call flow, usually on the closed-hours branch or after a queue's maximum wait. Choose who gets the email.</p>""",
            },
        ],
    },
    {
        "id": "sms", "v": 1, "icon": "sms", "name": "Business SMS & MMS",
        "desc": "The add-on, credits, templates, safety checks and US registration.",
        "articles": [
            {
                "slug": "sms-add-on",
                "title": "How does the Business SMS & MMS add-on work?",
                "summary": "It adds text and picture messaging from your business number on top of any voice plan, from ₹999 per company per month, with credits shared by the whole company.",
                "keywords": "sms mms add-on plans credits price",
                "body": """
<table>
  <thead><tr><th>Plan</th><th>Credits per month</th></tr></thead>
  <tbody><tr><td>₹999</td><td>500</td></tr><tr><td>₹2,799</td><td>1,500</td></tr><tr><td>₹8,999</td><td>5,000</td></tr><tr><td>₹24,999</td><td>15,000</td></tr></tbody>
</table>
<p>Prices are per company per month, before fees and tax. One credit sends one SMS segment; each extra segment of a long SMS uses one more, and an MMS uses 4. Top-ups of 500, 1,000, 5,000 or 10,000 credits are available.</p>
<p>You need a Starter, Business or Enterprise voice plan first. Availability depends on the destination country, number type and carrier registration.</p>""",
            },
            {
                "slug": "sms-templates",
                "title": "How do message templates get approved?",
                "summary": "Write a template with blanks like {first_name}, pick a category (Transactional, OTP / Verification, Service or Promotional) and submit it. Approval usually takes 1 to 2 business days.",
                "keywords": "template approval category placeholder",
                "body": """
<ol>
  <li>Open <strong>Messages → Templates &amp; Application</strong>.</li>
  <li>Name the template, choose a category and write the message with placeholders.</li>
  <li>Submit it. Its status moves from Draft to Waiting for approval, then Approved or Rejected.</li>
  <li>Send from <strong>Approved Templates</strong>, filling in the blanks.</li>
</ol>""",
            },
            {
                "slug": "sms-safety-check",
                "title": "Why was my message blocked or held?",
                "summary": "Every message is checked before it's sent. If something breaks the rules, you see the reason and an error code straight away and the message isn't sent. Shortened links are held for review.",
                "keywords": "blocked held safety check error code rejected",
                "body": """
<h2>Always blocked</h2>
<ul>
  <li>Another company's or a government body's brand</li>
  <li>Personal or banking details, or asking for OTPs and PINs</li>
  <li>Abusive language, political messages, loans and money lending</li>
  <li>Known scam wording</li>
  <li>The same text to more than 3 people in 5 minutes</li>
</ul>
<p>Messages with shortened links are held for review instead. Every message, with its outcome, is listed in <strong>Messages → Message History</strong>.</p>""",
            },
            {
                "slug": "a2p-10dlc",
                "title": "Do I need A2P 10DLC registration to text US numbers?",
                "summary": "Yes. Business texting to US numbers needs A2P 10DLC registration, which you submit from the dashboard as a separate paid application. The fee is shown before you submit.",
                "keywords": "a2p 10dlc us texting registration brand campaign",
                "body": """<p>10DLC registration tells US carriers who your business is and what you'll send. Read the plain-English guide: <a href="/blog/dlt-and-10dlc-explained">DLT and 10DLC explained</a>.</p>""",
            },
        ],
    },
    {
        "id": "billing", "v": 1, "icon": "card", "name": "Billing & plans",
        "desc": "Prices, yearly billing, rupees, invoices and changing plans.",
        "articles": [
            {
                "slug": "pricing",
                "title": "How much does NetherTech cost?",
                "summary": "Starter $25, Business $49 and Enterprise $99 per user per month (at least 3, 5 or 10 users), with calling minutes and business numbers included.",
                "keywords": "price cost plans starter business enterprise",
                "body": """<p>Pay yearly and every voice plan is 10% off. See the full comparison on the <a href="/pricing">pricing page</a>.</p>""",
            },
            {
                "slug": "pay-in-rupees",
                "title": "Can I pay in rupees? Who bills me?",
                "summary": "Yes. Customers in India pay in INR through Razorpay, on an Axis Bank merchant account, with GST added. Others pay in US dollars through PayPal. Every invoice comes from BeeQ Media Labs (OPC) Pvt Ltd, India.",
                "keywords": "inr rupees razorpay paypal usd gst invoice axis bank",
                "body": """
<ul>
  <li><strong>INR:</strong> Razorpay, with GST and a payment processing fee added at checkout. The rupee price uses the day's reference rate plus ₹3 per US dollar.</li>
  <li><strong>USD:</strong> PayPal.</li>
  <li><strong>Invoices:</strong> in <strong>Billing → Subscription → Invoices</strong>.</li>
</ul>""",
            },
            {
                "slug": "wallet",
                "title": "What is the Wallet?",
                "summary": "Your company's prepaid balance in Billing → Wallet. It pays for calls abroad, number porting, emergency calling (911) and extra numbers. It's in your account's currency: rupees topped up through Razorpay, or US dollars through PayPal.",
                "keywords": "wallet balance top up prepaid international calls abroad porting 911 rupees dollars",
                "body": """
<h2>What it pays for</h2>
<ul>
  <li><strong>Calls to other countries</strong>, at the price per minute shown before you dial.</li>
  <li><strong><a href="/help/port-numbers">Number porting</a></strong> fees.</li>
  <li><strong><a href="/help/emergency-calls">Emergency calling (911)</a></strong>, a monthly fee per number.</li>
  <li><strong><a href="/help/included-numbers">Extra numbers</a></strong> once your number credits are used, including numbers in other countries and replacement numbers, for the rest of the billing period.</li>
</ul>
<h2>Topping up</h2>
<ul>
  <li><strong>Rupee wallets:</strong> top up ₹500 to ₹50,000 at a time through Razorpay.</li>
  <li><strong>US dollar wallets:</strong> top up $10 to $500 at a time through PayPal.</li>
  <li>Prices set in US dollars are converted to rupees at your subscription rate, so you always see the rupee amount before you pay.</li>
</ul>
<p>Admins, and custom roles with the top-up permission, can top up. Every top-up and charge is listed on the Wallet page.</p>""",
            },
            {
                "slug": "yearly-billing",
                "title": "How does yearly billing work?",
                "summary": "Pay for 12 months upfront and every voice plan is 10% off. Add-ons such as SMS & MMS aren't discounted. If you cancel a yearly plan, there's no refund for the rest of the year.",
                "keywords": "yearly annual discount cancel refund",
                "body": """<p>Your plan keeps working until the end of the year you paid for.</p>""",
            },
            {
                "slug": "change-plan",
                "title": "How do I change my plan or add users?",
                "summary": "Go to Billing → Subscription → Change plan. An upgrade applies at once and you pay only the difference for the rest of your billing period. A downgrade applies when the paid period ends.",
                "keywords": "upgrade downgrade change plan add users packs",
                "body": """<p>Changing plans needs two-factor sign-in. Add or remove users in the same place.</p>""",
            },
        ],
    },
    {
        "id": "reports", "v": 1, "icon": "chart", "name": "Reports & support",
        "desc": "Reports, the wallboard and getting help.",
        "articles": [
            {
                "slug": "reports",
                "title": "Which reports can I see?",
                "summary": "In Reports → Reports: call volume, team productivity, queues, outcomes and dialler campaigns, and text messages, for up to a year. Download any report as CSV or PDF.",
                "keywords": "reports analytics csv pdf download call volume productivity queues service level",
                "body": """
<h2>The reports</h2>
<ul>
  <li><strong>Call volume:</strong> calls by day and hour, answered and missed.</li>
  <li><strong>Team productivity:</strong> calls and talk time per person.</li>
  <li><strong>Queues:</strong> waits, abandoned calls and service level against the answer target you choose.</li>
  <li><strong>Outcomes &amp; dialler campaigns</strong> and <strong>Text messages</strong>.</li>
</ul>
<p>Dates and hours follow your company's time zone. Filter by person or number.</p>
<h2>Who sees what</h2>
<p>The Owner, Company Admins and Managers see the whole company. Agents see only their own calls, texts and numbers.</p>
<h2>Downloads</h2>
<p><strong>CSV</strong> opens straight in Excel. <strong>PDF</strong> is laid out like a statement, with your company logo and details at the top.</p>""",
            },
            {
                "slug": "wallboard",
                "title": "What is the wallboard?",
                "summary": "A live screen for the Owner, Admins and Managers in Reports → Wallboard: callers waiting and the longest wait, who's on a call, free or away, and today's figures. It refreshes every 5 seconds and can go full screen.",
                "keywords": "wallboard live dashboard tv screen queue waiting agents",
                "body": """<p>Put it on a TV in the office: open <strong>Reports → Wallboard</strong> and choose full screen. Queue names are shown in plain words.</p>""",
            },
            {
                "slug": "contact-support",
                "title": "How do I get help from support?",
                "summary": "Open a ticket from Support in the dashboard menu, from support.nethertech.io, or by emailing support. You can reply by email or in the dashboard, and every reply shows in both places.",
                "keywords": "support ticket help contact email",
                "body": """
<ul>
  <li><strong>In the dashboard:</strong> choose <strong>Support</strong> in the menu, then open a new ticket. Attach screenshots if they help.</li>
  <li><strong>Without signing in:</strong> use <a href="https://support.nethertech.io">support.nethertech.io</a>.</li>
  <li>Replies go to the person who opened the ticket and to your company email. Answer by email or in the dashboard; the conversation stays in one place.</li>
</ul>""",
            },
        ],
    },
    {
        "id": "security", "v": 1, "icon": "lock", "name": "Security & privacy",
        "desc": "Where data lives, two-factor sign-in, audit logs and emergency calls.",
        "articles": [
            {
                "slug": "data-storage",
                "title": "Where is my data stored?",
                "summary": "In India. Account data, recordings, voicemail and verification documents are stored in Mumbai, and each company can only see its own data.",
                "keywords": "data storage india mumbai privacy",
                "body": """<p>Read more on the <a href="/security">data security</a> page and in our <a href="/privacy">privacy policy</a>.</p>""",
            },
            {
                "slug": "two-factor",
                "title": "How do I turn on two-factor sign-in?",
                "summary": "Go to Settings → Security → Two-Factor Authentication and scan the code with an authenticator app. Admins need it for sensitive actions.",
                "keywords": "2fa two factor totp authenticator security",
                "body": """
<ol>
  <li>Open <strong>Settings → Security</strong>.</li>
  <li>Under <strong>Two-Factor Authentication (2FA)</strong>, set up an authenticator app.</li>
  <li>Enter the 6-digit code to confirm.</li>
</ol>
<p>The same page shows active sessions and lets you change your password.</p>""",
            },
            {
                "slug": "audit-log",
                "title": "Can I see who changed what?",
                "summary": "Yes. Settings → Audit & Activity shows login history, account changes and important actions across your company.",
                "keywords": "audit log activity login history changes",
                "body": """<p>Important actions, such as publishing call flows and changing plans, are always recorded.</p>""",
            },
            {
                "slug": "emergency-calls",
                "title": "Can I call emergency services with NetherTech?",
                "summary": "Yes, from US and Canadian numbers, once you register an emergency address on the number in Call Management → Numbers & Devices. Without an address, 911 can't be dialled from NetherTech. Always keep another way to reach emergency services.",
                "keywords": "emergency 911 933 e911 address 112 services",
                "body": """
<h2>Turn on 911 for a number</h2>
<ol>
  <li>Open <strong>Call Management → Numbers &amp; Devices → Emergency calling (911)</strong>.</li>
  <li>Add the street address where the number is used. It's checked against the official address database.</li>
  <li>Choose the address for each US or Canadian number. The status changes to <strong>911 ready</strong>, usually within minutes.</li>
  <li>Dial <strong>933</strong> to hear the address registered on your number. It's a free test; please don't test with 911.</li>
</ol>
<h2>What happens on a 911 call</h2>
<ul>
  <li>Anyone in your company can dial 911, even without outgoing calls turned on.</li>
  <li>The dispatcher gets the number's registered address. If you're somewhere else, such as working from home, tell them where you are.</li>
  <li>The company Owner and Admins get an email for each 911 call.</li>
</ul>
<h2>Cost</h2>
<p>Emergency calling is optional, number by number. Each number with an address has a small monthly fee, taken from your <a href="/help/wallet">Wallet</a> when you register it and then every month. If the Wallet can't pay at renewal, the address comes off the number and 911 stops; you get an email, and you can turn it back on after topping up.</p>
<h2>Other countries</h2>
<p>Emergency numbers in other countries (such as 112) can't be dialled from NetherTech. If you run a clinic or similar business, your greeting can tell callers to contact local emergency services.</p>""",
            },
        ],
    },
    # ------------------------------------------------------------------ V2
    {
        "id": "v2", "v": 2, "icon": "spark", "name": "Coming next",
        "desc": "Coming soon, and planned for V2 (target June 2027). Not in today's plans and not priced yet.",
        "articles": [
            {
                "slug": "v2-ai-agent",
                "title": "AI agent for lead calls and follow-ups",
                "summary": "Planned: an AI agent that calls new leads and follows up by voice, WhatsApp and SMS, working with your lead sources and CRM.",
                "keywords": "ai agent leads follow up whatsapp voice sms",
                "body": """
<h2>What's planned</h2>
<ul>
  <li>Automatically start calls to new leads.</li>
  <li>Follow up by voice, WhatsApp and SMS.</li>
  <li>Work with connected lead sources, Google Sheets and CRMs.</li>
</ul>
<h2>Still being decided</h2>
<p>Exactly what the agent will do beyond contact and follow-up, the languages it speaks, contact windows, opt-outs and how conversations are logged.</p>
<h2>What you can do today</h2>
<p>Ring new enquiries to a sales group, and follow up with approved SMS templates. See <a href="/for/sales-teams">NetherTech for sales teams</a>.</p>""",
            },
            {
                "slug": "v2-crm",
                "title": "HubSpot, Pipedrive and Salesforce connections",
                "soon": True,
                "summary": "Coming soon, ahead of V2: connect NetherTech with HubSpot, Pipedrive and Salesforce. The V2 dialler and AI agent will use these connections too.",
                "keywords": "crm hubspot pipedrive salesforce integration",
                "body": """
<p>Field mapping, sync direction and duplicate handling will be set out before release.</p>
<h2>What you can do today</h2>
<p>NetherTech doesn't connect to CRMs yet. Calls and messages are listed in the dashboard.</p>""",
            },
            {
                "slug": "v2-lead-sources",
                "title": "Google Sheets, Meta Ads and Google Ads leads",
                "summary": "Planned: bring leads from Meta Ads and Google Ads into NetherTech through Google Sheets.",
                "keywords": "google sheets meta ads google ads leads",
                "body": """<p>The exact way leads are captured (lead forms, webhooks or Sheets) hasn't been chosen yet.</p>""",
            },
            {
                "slug": "v2-predictive-dialler",
                "title": "Predictive and progressive dialler",
                "summary": "Planned: a predictive and progressive dialler that works through your lead lists, connected to your CRM and Google Sheets, with calling windows set by your admin and a press-1 menu.",
                "keywords": "predictive progressive dialer dialler outbound campaign crm google sheets",
                "body": """<h2>What you can do today</h2><p>Reps call leads one by one from the browser with your business number as caller ID.</p>""",
            },
            {
                "slug": "v2-apps",
                "title": "Desktop, iOS and Android apps",
                "summary": "Planned: desktop, iOS and Android apps alongside the browser.",
                "keywords": "app mobile ios android desktop",
                "body": """<h2>What you can do today</h2><p>Use NetherTech in Chrome or Edge on a computer. A call flow can also forward calls to an outside number.</p>""",
            },
            {
                "slug": "v2-carriers",
                "title": "More carriers: Telnyx and Exotel",
                "summary": "Planned: Telnyx and Exotel alongside today's carriers, Twilio and Plivo.",
                "keywords": "carriers telnyx exotel twilio plivo",
                "body": """<p>Today, US and other international numbers come through Twilio and Indian numbers through Plivo.</p>""",
            },
            {
                "slug": "v2-ai-call-tools",
                "title": "AI call tools: summaries, voicemail-to-text, answering-machine detection",
                "summary": "Planned: AI call summaries, voicemail transcribed to text and answering-machine detection for outbound calls, built into NetherTech's own AI agent.",
                "keywords": "ai summary transcription voicemail to text answering machine detection amd",
                "body": """<h2>What you can do today</h2><p>Voicemail is emailed to you as audio, and call recordings (when turned on) are kept in the dashboard.</p>""",
            },
            {
                "slug": "v2-ai-sms-safety",
                "title": "AI check for business messages",
                "summary": "Planned: an AI check added on top of today's message safety rules, with borderline messages held for review.",
                "keywords": "ai sms safety classifier review",
                "body": """<p>Today's rule-based safety check stays as the first layer. See <a href="/help/sms-safety-check">why a message is blocked or held</a>.</p>""",
            },
        ],
    },
]

V2_NOTE = "Roadmap, not the menu: V2 isn't in today's plans, has no price yet, and details can change before release. Target: June 2027."


def esc(s):
    return html.escape(s, quote=True)


def all_articles():
    for c in CATS:
        for a in c["articles"]:
            yield c, a


def article_page(cat, art):
    v2 = cat["v"] == 2
    soon = art.get("soon")
    badge = ('<span class="kb-badge kb-badge--soon">Coming soon</span>' if soon
             else '<span class="kb-badge kb-badge--v2">Planned · NetherTech V2</span>' if v2
             else '<span class="kb-badge">Available now · V1</span>')
    side = "".join(
        f'<li><a href="/help/{a["slug"]}"{" aria-current=\"page\"" if a["slug"] == art["slug"] else ""}>{esc(a["title"])}</a></li>'
        for a in cat["articles"])
    others = "".join(
        f'<li><a href="/help/#{c["id"]}">{svg(c["icon"])}<span>{esc(c["name"])}</span></a></li>'
        for c in CATS if c["id"] != cat["id"])
    idx = cat["articles"].index(art)
    rel = [a for a in cat["articles"] if a is not art][:3]
    related = "".join(f'<a class="kb-rel" href="/help/{a["slug"]}"><b>{esc(a["title"])}</b><span>{esc(a["summary"][:110])}{"…" if len(a["summary"]) > 110 else ""}</span></a>' for a in rel)
    nxt = cat["articles"][idx + 1] if idx + 1 < len(cat["articles"]) else None
    v2box = ('<div class="kb-v2note">Not available yet and not in today&#39;s plans. We&#39;ll announce it here when it&#39;s ready.</div>' if soon
             else f'<div class="kb-v2note">{esc(V2_NOTE)} <a href="/pricing#v2">See the V2 roadmap →</a></div>' if v2 else "")
    title = art["title"]
    if len(title) > 47 and ":" in title:
        title = title.split(":")[0]
    title = next((t for t in (f"{title} | NetherTech Help", f"{title} | NetherTech") if len(t) <= 60), title)
    desc = art["summary"]
    if len(desc) > 160:
        cut = desc[:157]
        desc = cut[:cut.rfind(" ")].rstrip(",;:") + "…"
    elif len(desc) < 120:
        for tail in (" A short answer from the NetherTech help centre, with steps and links.", " Answer from the NetherTech help centre.", " NetherTech help."):
            if len(desc) + len(tail) <= 160:
                desc += tail
                break
    paa = "\n      ".join(
        f'<details class="faq-item"><summary>{esc(a["title"])}</summary><div class="faq-a"><p>{esc(a["summary"])} <a href="/help/{a["slug"]}">Read the full answer →</a></p></div></details>'
        for a in rel)
    meta = {
        "title": title,
        "description": desc,
        "ogTitle": art["title"],
        "path": f'/help/{art["slug"]}',
        "out": f'help/{art["slug"]}.html',
        "crumb": art["title"],
        "about": ["NetherTech help", cat["name"]],
        "bodyClass": "page-help page-kb",
    }
    return f'''<!--meta {json.dumps(meta, ensure_ascii=False, indent=2)} -->
<section class="kb-article">
  <div class="container kb-layout">
    <aside class="kb-side" aria-label="{esc(cat["name"])} articles">
      <a class="kb-side__home" href="/help/">← Help centre</a>
      <p class="kb-side__h">{svg(cat["icon"])}<span>{esc(cat["name"])}</span></p>
      <ul class="kb-side__list">{side}</ul>
      <p class="kb-side__h kb-side__h--sm">Other topics</p>
      <ul class="kb-side__topics">{others}</ul>
    </aside>
    <article class="kb-main">
      <nav class="crumbs" aria-label="Breadcrumb"><a href="/help/">Help centre</a> / <a href="/help/#{cat["id"]}">{esc(cat["name"])}</a></nav>
      {badge}
      <h1>{esc(art["title"])}</h1>
      <div class="answer-box"><b>The short answer</b><p>{esc(art["summary"])}</p></div>
      {v2box}
      <div class="prose kb-prose">{art["body"].strip()}</div>
      {f'<a class="kb-next" href="/help/{nxt["slug"]}"><small>Next in {esc(cat["name"])}</small><b>{esc(nxt["title"])} →</b></a>' if nxt else ''}
      {f'<section class="kb-paa" id="faq"><h2 class="kb-rel__h">People also ask</h2><div class="faq">{paa}</div></section>' if paa else ''}
      <div class="kb-help">
        <div><b>Still stuck?</b><p>Tell us what you tried and we'll help you sort it.</p></div>
        <a class="btn btn--solid" href="/contact">Contact support →</a>
      </div>
    </article>
  </div>
</section>
'''


def hub():
    index = [{"t": a["title"], "u": f'/help/{a["slug"]}', "c": c["name"], "v": c["v"],
              "k": f'{a["summary"]} {a.get("keywords", "")}'} for c, a in all_articles()]
    v1 = [c for c in CATS if c["v"] == 1]
    v2 = [c for c in CATS if c["v"] == 2][0]
    n1 = sum(len(c["articles"]) for c in v1)
    by_slug = {a["slug"]: a for _, a in all_articles()}
    top_faq = "\n      ".join(
        f'<details class="faq-item"><summary>{esc(by_slug[x]["title"])}</summary><div class="faq-a"><p>{esc(by_slug[x]["summary"])} <a href="/help/{x}">Read more →</a></p></div></details>'
        for x in ("pricing", "sign-up", "us-number-from-india", "what-you-need", "data-storage", "emergency-calls") if x in by_slug)

    def card(c, i):
        links = "".join(f'<li><a href="/help/{a["slug"]}">{esc(a["title"])}</a></li>' for a in c["articles"])
        return f'''
      <section class="kb-cat reveal" data-delay="{i % 3}" id="{c["id"]}" aria-labelledby="h-{c["id"]}">
        <header><span class="kb-cat__ic">{svg(c["icon"])}</span><div><h3 id="h-{c["id"]}">{esc(c["name"])}</h3><p>{esc(c["desc"])}</p></div></header>
        <ul>{links}</ul>
      </section>'''

    cards = "".join(card(c, i) for i, c in enumerate(v1))
    popular = ["sign-up", "verification-documents", "us-number-from-india", "call-flow-steps", "pay-in-rupees", "sms-add-on"]
    lookup = {a["slug"]: (c, a) for c, a in all_articles()}
    pop = "".join(f'<a class="kb-pop" href="/help/{s}"><span>{svg(lookup[s][0]["icon"])}</span><b>{esc(lookup[s][1]["title"])}</b></a>' for s in popular)
    v2cards = "".join(f'<a class="kb-v2card reveal" data-delay="{i % 3}" href="/help/{a["slug"]}">{'<span class="kb-badge kb-badge--soon">Coming soon</span>' if a.get("soon") else '<span class="kb-badge kb-badge--v2">Planned</span>'}<b>{esc(a["title"])}</b><span>{esc(a["summary"])}</span></a>' for i, a in enumerate(v2["articles"]))
    meta = {
        "title": "Help Centre | NetherTech Knowledge Base: Setup, Calls, Numbers, SMS and Billing",
        "description": f"{n1} answers on setting up and running NetherTech today (V1): sign-up, verification, numbers, browser calls, call flows, team, recordings, SMS, billing and security, plus what's planned for V2.",
        "path": "/help/",
        "out": "help/index.html",
        "crumb": "Help centre",
        "about": ["NetherTech help", "Cloud phone system setup", "IVR call flows", "Business phone numbers"],
        "bodyClass": "page-help page-kb",
    }
    data = json.dumps(index, ensure_ascii=False).replace("</", "<\\/")
    return f'''<!--meta {json.dumps(meta, ensure_ascii=False, indent=2)} -->
<section class="hc-hero kb-hero">
  <div class="container">
    <p class="eyebrow">Help centre</p>
    <h1>Hey 👋 What can we <span class="serif">help you with?</span></h1>
    <p class="lead">Straight answers about setting up and running NetherTech, the cloud phone system that works in your browser.</p>
    <div class="kb-search" data-kbh>
      <label class="sr-only" for="kbq">Search the help centre</label>
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5"/></svg>
      <input id="kbq" type="search" placeholder="Try &quot;verification&quot;, &quot;US number&quot; or &quot;refund&quot;" autocomplete="off" data-kbh-q>
      <ul class="kb-results" data-kbh-results hidden></ul>
      <script type="application/json" data-kbh-index>{data}</script>
    </div>
    <div class="kb-ver" role="navigation" aria-label="Versions">
      <a href="#v1" class="kb-ver__on">Available now · V1 <em>{n1}</em></a>
      <a href="#v2">Coming next <em>{len(v2["articles"])}</em></a>
    </div>
  </div>
</section>

<section class="section kb-popular" aria-labelledby="kb-pop-h">
  <div class="container">
    <h2 class="hc-label" id="kb-pop-h">Popular right now</h2>
    <div class="kb-pops">{pop}</div>
  </div>
</section>

<section class="section kb-v1" id="v1" aria-labelledby="kb-v1-h">
  <div class="container">
    <div class="kb-head reveal"><span class="kb-badge">Available now · V1</span><h2 class="h2" id="kb-v1-h">Everything in <span class="serif">today's plans.</span></h2></div>
    <div class="kb-grid">{cards}
    </div>
  </div>
</section>

<section class="section section--alt kb-v2" id="v2" aria-labelledby="kb-v2-h">
  <div class="container">
    <div class="kb-head reveal"><span class="kb-badge kb-badge--v2">Planned · NetherTech V2 · target June 2027</span><h2 class="h2" id="kb-v2-h">What's <span class="serif">coming next.</span></h2><p class="lead">{esc(V2_NOTE)}</p></div>
    <div class="kb-v2cards">{v2cards}</div>
  </div>
</section>

<section class="section" id="faq" aria-labelledby="kb-faq">
  <div class="container">
    <div class="sv-section-head center reveal"><p class="eyebrow">Most asked</p><h2 class="h2" id="kb-faq">Top <span class="serif">questions.</span></h2></div>
    <div class="faq">
      {top_faq}
    </div>
  </div>
</section>

<section class="cta">
  <div class="container">
    <h2 class="reveal">Didn't find it? <span class="serif">Ask a human.</span></h2>
    <div class="hero-ctas"><a class="btn btn--solid" href="/contact">Contact support →</a><a class="btn btn--outline" href="/blog/">Read the guides</a></div>
  </div>
</section>
'''


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for f in OUT.glob("*.html"):
        f.unlink()
    slugs = set()
    for c, a in all_articles():
        assert a["slug"] not in slugs, a["slug"]
        slugs.add(a["slug"])
        (OUT / f'{a["slug"]}.html').write_text(article_page(c, a))
    (OUT / "index.html").write_text(hub())
    print(len(slugs), "articles + hub")
