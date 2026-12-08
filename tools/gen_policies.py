"""Policy pages: refund, delivery, acceptable use, cookie. Re-run: python3 tools/gen_policies.py"""
import json
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "src/pages"


def page(slug, title, desc, crumb, h1, short, toc, body, faqs, about):
    meta = {"title": f"{title} | NetherTech", "description": desc, "path": f"/{slug}", "out": f"{slug}.html",
            "crumb": crumb, "about": about, "bodyClass": "page-legal"}
    toc_html = "".join(f'<a href="#{i}">{t}</a>' for i, t in toc)
    faq_html = "\n        ".join(f'<details class="faq-item"><summary>{q}</summary><div class="faq-a"><p>{a}</p></div></details>' for q, a in faqs)
    return f'''<!--meta {json.dumps(meta, ensure_ascii=False, indent=2)} -->
<article class="article legal">
  <div class="container article-wrap">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a> / Legal</nav>
    <p class="eyebrow">Legal</p>
    <h1>{h1}</h1>
    <div class="meta"><span>Last updated {{{{site.updatedLabel}}}}</span><span>Applies to NetherTech, a product of {{{{site.company.name}}}}</span></div>
    <div class="answer-box"><b>In short</b><p>{short}</p></div>
    <nav class="toc" aria-label="On this page"><b>On this page</b>{toc_html}</nav>
    <div class="prose">
{body}
    </div>
    <section class="legal-faq" aria-labelledby="pol-faq">
      <h2 id="pol-faq">Quick questions</h2>
      <div class="faq">
        {faq_html}
      </div>
    </section>
    <p class="legal-rel">Related: <a href="/terms">Terms of service</a> · <a href="/privacy">Privacy policy</a> · <a href="/refund-policy">Refund policy</a> · <a href="/acceptable-use">Acceptable use</a> · <a href="/cookie-policy">Cookie policy</a> · <a href="/delivery-policy">Delivery policy</a></p>
  </div>
</article>
'''


PAGES = [
    dict(slug="refund-policy", title="Cancellation and Refund Policy", crumb="Refund policy",
         desc="When NetherTech refunds a payment and when it doesn't: full refund if business verification is rejected or not completed in 30 days; no refunds for a month or year already started; SMS credits and 10DLC fees are final.",
         h1="Cancellation and refund policy", about=["Refund policy", "Cancellation policy", "Subscription billing"],
         short="If your business verification is rejected, or you don't complete it within 30 days, you get a full refund. Otherwise, payments for a month or year that has already started aren't refunded, and SMS &amp; MMS credits, top-ups and A2P 10DLC fees are final. You can cancel any time, and your plan keeps working until the end of the period you paid for.",
         toc=[("full", "Full refunds"), ("no", "What isn't refunded"), ("cancel", "Cancelling"), ("changes", "Upgrades and downgrades"), ("how", "How refunds are paid"), ("ask", "Questions and disputes")],
         body='''      <h2 id="full">When you get a full refund</h2>
      <ul>
        <li><strong>Verification rejected.</strong> If NetherTech or the carrier rejects your business verification (KYC), the reserved number is released and your payment is refunded in full.</li>
        <li><strong>Verification not completed.</strong> If you don't submit your verification documents within 30 days of paying, the reserved number is released and your payment is refunded in full.</li>
        <li><strong>Where the law requires it.</strong> Nothing in this policy takes away a refund the law gives you.</li>
      </ul>
      <p>If the reviewer only asks for changes, you can fix and resubmit within the original 30 days.</p>

      <h2 id="no">What isn't refunded</h2>
      <ul>
        <li><strong>A month or year already started.</strong> Once a billing period has begun, its payment isn't refunded, including when you cancel or downgrade.</li>
        <li><strong>Yearly plans.</strong> Yearly billing is paid 12 months upfront at 15% off. If you cancel a yearly plan, there's no refund for the rest of the year; your plan keeps working until the year ends.</li>
        <li><strong>SMS &amp; MMS credits and top-ups.</strong> Credits are final once bought, used or not.</li>
        <li><strong>A2P 10DLC registration fees.</strong> These are carrier and registry fees, shown before you submit, and are final once paid.</li>
        <li><strong>Minutes you didn't use.</strong> Monthly calling minutes don't carry over and aren't refunded.</li>
        <li><strong>Payment processing fees and taxes</strong> charged at checkout, except where a full refund above applies or the law says otherwise.</li>
      </ul>

      <h2 id="cancel">Cancelling</h2>
      <p>You can cancel at any time by <a href="/contact">contacting support</a> (the option is listed under <strong>Settings → Billing</strong> in the dashboard). Your plan, numbers and data stay available until the end of the month or year you've paid for. After that, numbers can go back to the carrier, so move or port any number you want to keep before then.</p>

      <h2 id="changes">Upgrades and downgrades</h2>
      <ul>
        <li><strong>Upgrades</strong> apply straight away. You pay only the difference for the time left in your current month or year.</li>
        <li><strong>Downgrades</strong> apply when your paid period ends. There's no refund for the current period, and you can cancel a scheduled downgrade before it happens.</li>
      </ul>

      <h2 id="how">How refunds are paid</h2>
      <p>Refunds go back to the original payment method: Razorpay for payments in rupees, PayPal for payments in US dollars. How long the money takes to reach your account depends on your bank or PayPal. Invoices and refunds are issued by BeeQ Media Labs (OPC) Pvt Ltd, India.</p>

      <h2 id="ask">Questions and disputes</h2>
      <p>If you think you've been charged by mistake, <a href="/contact">contact us</a> before raising a dispute with your bank or PayPal, and tell us the invoice details. We'll look into it and reply.</p>''',
         faqs=[("Is there a free trial or money-back guarantee?", "No. The full refunds are the ones for business verification described above."),
               ("Can I get a refund if I cancel a yearly plan?", "No. A yearly plan keeps working until the end of the year you paid for, and the rest of the year isn't refunded."),
               ("Are unused SMS credits refunded?", "No. SMS &amp; MMS credits and top-ups are final once bought.")]),
    dict(slug="delivery-policy", title="Service Delivery Policy", crumb="Delivery policy",
         desc="NetherTech is an online service with nothing shipped. How and when you get access: account straight away, calling after business verification, numbers after carrier approval.",
         h1="Service delivery policy", about=["Delivery policy", "Digital service delivery"],
         short="NetherTech is an online service, so nothing is shipped. You can sign in to the dashboard as soon as you sign up. Calls and messages go live after your business verification is approved and your number is activated by the carrier.",
         toc=[("what", "What you get"), ("when", "When it's ready"), ("where", "Where it works"), ("issues", "If something's missing")],
         body='''      <h2 id="what">What you get</h2>
      <p>NetherTech is a cloud phone system delivered online at <a href="https://dashboard.netherteach.com">dashboard.netherteach.com</a>. There are no physical goods and nothing is shipped. Your team uses it in Google Chrome or Microsoft Edge on a computer.</p>

      <h2 id="when">When it's ready</h2>
      <ol>
        <li><strong>Straight after sign-up:</strong> your account and dashboard, once you've verified your email address.</li>
        <li><strong>After payment:</strong> your chosen number is reserved for you.</li>
        <li><strong>After verification:</strong> once your business verification is approved and the carrier activates your number, your team can make and take calls. Approval times depend on the carrier.</li>
        <li><strong>Add-ons:</strong> Business SMS &amp; MMS starts once the add-on is active and your message templates are approved, usually within 1 to 2 business days.</li>
      </ol>

      <h2 id="where">Where it works</h2>
      <p>NetherTech can be used from any country with a stable internet connection. Number types depend on your business and the carrier: Indian numbers are for businesses registered in India, and US local numbers are available to businesses that pass verification.</p>

      <h2 id="issues">If something's missing</h2>
      <p>If your dashboard or number isn't ready when it should be, <a href="/contact">contact us</a> with your company name and we'll check its status. If your verification is rejected or not completed in 30 days, you get a full refund under the <a href="/refund-policy">refund policy</a>.</p>''',
         faqs=[("Do you ship any hardware?", "No. NetherTech runs in the browser, so there's nothing to ship. You only need a headset."),
               ("How soon can I make calls?", "As soon as your business verification is approved and the carrier activates your number. The timing depends on the carrier.")]),
    dict(slug="acceptable-use", title="Acceptable Use Policy", crumb="Acceptable use",
         desc="What you can't use NetherTech for: spam, robocalls, caller ID spoofing, harassment, fraud and breaking telemarketing, DND or SMS consent rules, plus the message rules every text is checked against.",
         h1="Acceptable use policy", about=["Acceptable use policy", "Anti-spam", "Telemarketing rules"],
         short="Use NetherTech for real business calls and messages with people who expect to hear from you. No spam, robocalls, spoofing, harassment or fraud, and follow the calling and texting rules where you and the people you contact are.",
         toc=[("not", "Not allowed"), ("msg", "Message rules"), ("rec", "Recording"), ("numbers", "Numbers"), ("enforce", "What we do about it")],
         body='''      <h2 id="not">Not allowed</h2>
      <ul>
        <li>Spam, unwanted marketing calls or messages, and robocalls.</li>
        <li>Breaking telemarketing, "do not call", DND, SMS consent or anti-spam rules where you or the people you contact are, including India's TRAI rules and US rules.</li>
        <li>Pretending to be someone else, spoofing caller ID or misleading people about who's calling.</li>
        <li>Harassing, threatening or defrauding anyone, or carrying illegal content.</li>
        <li>Interfering with the service, testing its security without permission, or reselling it without our written agreement.</li>
      </ul>

      <h2 id="msg">Message rules</h2>
      <p>Every Business SMS &amp; MMS message is checked before it's sent. These are always blocked:</p>
      <ul>
        <li>another company's or a government body's brand;</li>
        <li>personal or banking details, or asking for OTPs and PINs;</li>
        <li>abusive language, political messages, loans and money lending;</li>
        <li>known scam wording;</li>
        <li>the same text to more than 3 people in 5 minutes.</li>
      </ul>
      <p>Messages with shortened links are held for review. Templates must be approved before they're used, and US texting needs A2P 10DLC registration.</p>

      <h2 id="rec">Recording</h2>
      <p>Call recording is off by default. If you turn it on, you're responsible for getting any consent the law requires. NetherTech plays a consent announcement to help.</p>

      <h2 id="numbers">Numbers</h2>
      <p>To protect the phone network, a company that releases 3 or more numbers within 30 days is paused for a short review. Calls, SMS and number changes stop until it's done; the dashboard, data and recordings stay available.</p>

      <h2 id="enforce">What we do about it</h2>
      <p>We may block a message, pause calling or messaging, or close an account that breaks this policy or puts the service or the phone network at risk. Where we can, we'll warn you first and give you a chance to fix it. Report misuse through our <a href="/contact">contact page</a>.</p>''',
         faqs=[("Can I send marketing texts?", "Yes, to people who agreed to hear from you, with an approved Promotional template and a way to opt out, following the rules where they are."),
               ("Why was my message blocked?", "It matched one of the message rules above. The dashboard shows the reason and an error code straight away.")]),
    dict(slug="cookie-policy", title="Cookie Policy", crumb="Cookie policy",
         desc="What netherteach.com stores in your browser: theme and currency choices, your tracking choice and, only if you accept, a random visit ID. No third-party advertising or analytics cookies.",
         h1="Cookie policy", about=["Cookie policy", "Browser storage", "Consent"],
         short="netherteach.com uses no third-party advertising or analytics cookies. It remembers your theme and currency, and your tracking choice. Only if you click Accept does it store a random visit ID to measure your visit. The dashboard stores what it needs to keep you signed in.",
         toc=[("what", "What we store"), ("consent", "Your choice"), ("dashboard", "The dashboard"), ("control", "Controlling it")],
         body='''      <h2 id="what">What we store on netherteach.com</h2>
      <table>
        <thead><tr><th>Item</th><th>What it's for</th><th>How long</th></tr></thead>
        <tbody>
          <tr><td>Theme and currency choice</td><td>Remembers light or dark mode and USD or INR prices.</td><td>Until you clear it</td></tr>
          <tr><td>Tracking choice</td><td>Remembers whether you clicked Accept or Decline on the banner.</td><td>Until you change it</td></tr>
          <tr><td>Visit ID (only if you accept)</td><td>A random ID that links the pages and sign-up buttons you click in one visit.</td><td>90 days</td></tr>
          <tr><td>Landing details (this tab only)</td><td>The ad or link that brought you, kept while the tab is open and sent only if you accept.</td><td>Until you close the tab</td></tr>
        </tbody>
      </table>
      <p>These are stored in your browser's local storage, not shared with advertising or analytics companies.</p>

      <h2 id="consent">Your choice</h2>
      <p>Nothing about your visit is collected until you click <strong>Accept</strong>. If you click <strong>Decline</strong>, nothing is collected. You can change your choice any time with <a href="#" data-consent-open>Tracking settings</a>, also linked in the footer. What we collect when you accept is described in the <a href="/privacy#cookies">privacy policy</a>.</p>

      <h2 id="dashboard">The dashboard</h2>
      <p>dashboard.netherteach.com uses the storage it needs to keep you signed in and secure. It doesn't use advertising cookies.</p>

      <h2 id="control">Controlling it</h2>
      <p>You can clear site data in your browser settings at any time. If you do, the site forgets your theme, currency and tracking choice.</p>''',
         faqs=[("Do you use Google Analytics or Facebook Pixel?", "No. netherteach.com doesn't use third-party advertising or analytics cookies."),
               ("How do I change my tracking choice?", "Click Tracking settings in the footer and choose again.")]),
]

if __name__ == "__main__":
    for p in PAGES:
        (OUT / f'{p["slug"]}.html').write_text(page(**p))
    print("wrote", len(PAGES), "policy pages")
