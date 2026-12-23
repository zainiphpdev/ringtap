"""Builds the Ringtap SEO pages (features, pricing) from one shared layout.

Run:  python _src/build_pages.py   (from the ringtap-site folder)

GitHub Pages (Jekyll) does not publish folders that start with "_", so this
script stays out of the live site. Edit copy here, then run it again.
"""
import json
import pathlib
import re

# The site's public address. While the site lives on GitHub Pages it is the
# project folder; once ringtap.pro points here, set SITE = "https://ringtap.pro"
# and run this script again (it also rewrites the home page and 404 page).
SITE = "https://zainiphpdev.github.io/ringtap"
BASE_PATH = re.sub(r"^https?://[^/]+", "", SITE).rstrip("/") + "/"  # "/ringtap/" or "/"
ROOT = pathlib.Path(__file__).resolve().parent.parent
VERSION = "4"
# The app address from config.js, so links work before main.js runs.
APP_URL = re.search(r'"(https://[^"]+)"', (ROOT / "config.js").read_text(encoding="utf-8")).group(1)

MARK = ('<svg class="mark" viewBox="6 6 52 52" aria-hidden="true"><g fill="none" stroke="currentColor" stroke-width="5" '
        'stroke-linecap="round"><path d="M52.67 24.48 A22 22 0 1 1 39.52 11.33"/><path d="M20.72 36.10 A12 12 0 1 1 27.90 43.28"/>'
        '</g><circle cx="32" cy="32" r="4.2" fill="var(--accent)"/></svg>')

FEATURE_PAGES = [
    ("ai-voice-agents", "AI voice agents", "ph-robot", "Agents that answer calls, call leads from a queue, book meetings and hand over to a person."),
    ("business-phone", "Business phone", "ph-phone", "US numbers, browser calling, ring groups, live calls and a team board."),
    ("business-texting", "Business texting", "ph-chat-circle-text", "Two way texts on your numbers, booking reminders and 10DLC registration."),
    ("email-marketing", "Email marketing", "ph-envelope-simple", "Campaigns, A/B tests, automations, deliverability checks and a shared inbox."),
    ("sales-crm", "Sales CRM", "ph-address-book", "Leads, one timeline per lead, forms, API, bookings and analytics."),
]


def nav(current: str) -> str:
    def link(href, label, key):
        cur = ' class="is-current" aria-current="page"' if key == current else ""
        return f'<a href="{href}"{cur}>{label}</a>'

    return f"""  <a class="skip-link" href="#main">Skip to content</a>

  <header class="nav" data-nav>
    <div class="nav__bar">
      <a class="nav__brand" href="/" aria-label="Ringtap home">
        {MARK}
        <span class="wordmark">ringtap</span>
      </a>
      <nav class="nav__links" aria-label="Main">
        {link("/features/", "Features", "features")}
        {link("/features/ai-voice-agents/", "AI agents", "ai-voice-agents")}
        {link("/pricing/", "Pricing", "pricing")}
        {link("/#faq", "FAQ", "faq")}
      </nav>
      <div class="nav__actions">
        <button class="icon-btn" type="button" data-theme-toggle aria-label="Switch to light theme">
          <i class="ph ph-sun theme-icon theme-icon--sun" aria-hidden="true"></i>
          <i class="ph ph-moon theme-icon theme-icon--moon" aria-hidden="true"></i>
        </button>
        <a class="nav__signin" href="{APP_URL}/app/login" data-app-path="/app/login">Sign in</a>
        <a class="btn btn--sm" href="{APP_URL}/app/register" data-app-path="/app/register">Create your account</a>
        <button class="menu-btn" type="button" aria-expanded="false" aria-controls="mobile-menu" aria-label="Open menu" data-menu-toggle>
          <span></span><span></span>
        </button>
      </div>
    </div>
  </header>

  <div class="mobile-menu" id="mobile-menu" data-mobile-menu hidden>
    <nav aria-label="Mobile">
      <a href="/features/">Features</a>
      <a href="/features/ai-voice-agents/">AI agents</a>
      <a href="/pricing/">Pricing</a>
      <a href="/#faq">FAQ</a>
      <a href="{APP_URL}/app/login" data-app-path="/app/login">Sign in</a>
      <a class="btn" href="{APP_URL}/app/register" data-app-path="/app/register">Create your account</a>
    </nav>
  </div>
"""


def footer() -> str:
    product = "\n".join(f'          <li><a class="body-6" href="/features/{slug}/">{name}</a></li>' for slug, name, _, _ in FEATURE_PAGES)
    return f"""  <footer class="footer">
    <div class="container">
      <div class="footer__cols">
        <div class="footer__brand">
          <a class="nav__brand" href="/" aria-label="Ringtap home">
            {MARK}
            <span class="wordmark">ringtap</span>
          </a>
          <p class="body-6 muted">Business phone, texting, email and AI voice agents for small sales teams, in the browser.</p>
        </div>
        <nav aria-label="Product">
          <p class="title-4">Product</p>
          <ul>
          <li><a class="body-6" href="/features/">All features</a></li>
{product}
          <li><a class="body-6" href="/pricing/">Pricing</a></li>
          </ul>
        </nav>
        <nav aria-label="Contact">
          <p class="title-4">Contact</p>
          <ul>
          <li><a class="body-6" href="mailto:zainiphpdev@gmail.com">Email us</a></li>
          <li><a class="body-6" href="https://wa.me/923329593441" rel="noopener">WhatsApp</a></li>
          <li><a class="body-6" href="{APP_URL}/app/login" data-app-path="/app/login">Sign in</a></li>
          </ul>
        </nav>
        <nav aria-label="Legal">
          <p class="title-4">Legal</p>
          <ul>
          <li><a class="body-6" href="/privacy.html">Privacy</a></li>
          <li><a class="body-6" href="/terms.html">Terms</a></li>
          </ul>
        </nav>
      </div>
      <p class="caption-5 muted footer__copy">© <span data-year>2026</span> Ringtap</p>
    </div>
  </footer>
"""


def head(title, desc, path, schema) -> str:
    url = SITE + path
    ld = "\n".join(f'  <script type="application/ld+json">{json.dumps(s, ensure_ascii=False)}</script>' for s in schema)
    return f"""<!doctype html>
<html lang="en" data-theme="dark">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{desc}">
  <meta name="theme-color" content="#000000">
  <link rel="canonical" href="{url}">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="Ringtap">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{desc}">
  <meta property="og:url" content="{url}">
  <meta property="og:image" content="{SITE}/assets/og.jpg">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="icon" href="/favicon.svg" type="image/svg+xml">
  <script>(function(){{var t=null;try{{t=localStorage.getItem("rt-theme")}}catch(e){{}}var d=document.documentElement;d.classList.add("js");d.dataset.theme=t==="light"?"light":"dark"}})();</script>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Geist:wght@400;500;600;700&family=Geist+Mono:wght@400;500&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="https://unpkg.com/@phosphor-icons/web@2.1.1/src/regular/style.css">
  <link rel="stylesheet" href="/styles.css?v={VERSION}">
{ld}
</head>
<body>
"""


def crumbs_schema(crumbs):
    return {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + p} for i, (n, p) in enumerate(crumbs)],
    }


def faq_schema(faqs):
    return {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs],
    }


def breadcrumb_html(crumbs):
    parts = []
    for i, (name, path) in enumerate(crumbs):
        if i == len(crumbs) - 1:
            parts.append(f'<li aria-current="page">{name}</li>')
        else:
            parts.append(f'<li><a href="{path}">{name}</a></li>')
    return '<nav class="breadcrumb caption-2" aria-label="Breadcrumb"><ol>' + "".join(parts) + "</ol></nav>"


def page_hero(crumbs, icon, eyebrow, h1, sub):
    return f"""    <section class="page-hero">
      <div class="container page-hero__inner">
        <div data-hero-in>{breadcrumb_html(crumbs)}</div>
        <h1 class="heading-1 gradient-text page-hero__title" data-hero-in>{h1}</h1>
        <p class="hero__sub page-hero__sub" data-hero-in>{sub}</p>
        <div class="hero__cta" data-hero-in>
          <a class="btn btn--lg" href="{APP_URL}/app/register" data-app-path="/app/register">Create your account <i class="ph ph-arrow-right" aria-hidden="true"></i></a>
        </div>
      </div>
    </section>
"""


def detail(h2, paras, points, flip=False, anchor=None):
    """A text column beside a card of points. Points: (icon, title, text)."""
    p_html = "\n".join(f'          <p class="body-3 muted pretty">{p}</p>' for p in paras)
    pts = "\n".join(
        f'            <li class="spec__item"><span class="spec__icon"><i class="ph {ic}" aria-hidden="true"></i></span>'
        f'<div><h3 class="title-3">{t}</h3><p class="body-6 muted">{x}</p></div></li>'
        for ic, t, x in points
    )
    aid = f' id="{anchor}"' if anchor else ""
    flip_cls = " detail--flip" if flip else ""
    return f"""    <section class="section detail{flip_cls}"{aid}>
      <div class="container split">
        <div class="split__text" data-reveal>
          <h2 class="heading-3 balance">{h2}</h2>
{p_html}
        </div>
        <ul class="spec" data-reveal>
{pts}
        </ul>
      </div>
    </section>
"""


def faq_block(faqs, heading="Questions about this"):
    items = "\n".join(
        f"""          <details>
            <summary class="title-2">{q}<i class="ph ph-plus" aria-hidden="true"></i></summary>
            <p class="body-3 muted">{a}</p>
          </details>"""
        for q, a in faqs
    )
    return f"""    <section class="section" id="faq">
      <div class="container faq-wrap">
        <div class="section-head section-head--left" data-reveal>
          <h2 class="heading-2 balance">{heading}</h2>
          <p class="body-3 muted pretty">Something else on your mind? Message us on <a class="link" href="https://wa.me/923329593441" rel="noopener">WhatsApp</a> or <a class="link" href="mailto:zainiphpdev@gmail.com">email</a>.</p>
        </div>
        <div class="faq" data-reveal>
{items}
        </div>
      </div>
    </section>
"""


def related(exclude):
    cards = "\n".join(
        f'          <li data-reveal><a class="mini mini--link" href="/features/{slug}/"><i class="ph {icon}" aria-hidden="true"></i>'
        f'<h3 class="title-3">{name}</h3><p class="body-6 muted">{text}</p><span class="mini__more caption-1">Read more <i class="ph ph-arrow-right" aria-hidden="true"></i></span></a></li>'
        for slug, name, icon, text in FEATURE_PAGES
        if slug != exclude
    )
    return f"""    <section class="section">
      <div class="container">
        <div class="section-head" data-reveal>
          <h2 class="heading-3 balance">Works with the rest of Ringtap</h2>
          <p class="body-3 muted pretty">Every part shares the same leads, the same team and the same wallet.</p>
        </div>
        <ul class="mini-grid mini-grid--links">
{cards}
        </ul>
      </div>
    </section>
"""


CTA = """    <section class="section cta">
      <div class="container">
        <div class="cta__box" data-reveal>
          <svg class="cta__mark" viewBox="6 6 52 52" aria-hidden="true"><g fill="none" stroke="currentColor" stroke-width="5" stroke-linecap="round"><path d="M52.67 24.48 A22 22 0 1 1 39.52 11.33"/><path d="M20.72 36.10 A12 12 0 1 1 27.90 43.28"/></g><circle cx="32" cy="32" r="4.2" fill="var(--accent)"/></svg>
          <h2 class="heading-2 balance">Start calling from your browser</h2>
          <p class="body-3 muted pretty">US numbers, texts, email and AI agents for your whole team, from $10 a month.</p>
          <a class="btn btn--lg" href="{APP_URL}/app/register" data-app-path="/app/register">Create your account <i class="ph ph-arrow-right" aria-hidden="true"></i></a>
          <p class="caption-2 muted">No desk phones or downloads. Top up a prepaid wallet and pay for what you use.</p>
        </div>
      </div>
    </section>
"""


def relativize(html, prefix):
    """Turns root links (href="/x") into relative ones, so the same files work
    in a GitHub Pages project folder and at the root of a custom domain."""
    return re.sub(r'(href|src)="/(?!/)', lambda m: f'{m.group(1)}="{prefix}', html)


def write_page(path, title, desc, current, crumbs, body, faqs=None, extra_schema=None):
    schema = [crumbs_schema(crumbs)]
    if faqs:
        schema.append(faq_schema(faqs))
    schema += extra_schema or []
    html = (
        head(title, desc, path, schema)
        + nav(current)
        + '  <main id="main">\n'
        + body
        + "  </main>\n\n"
        + footer()
        + f'\n  <script src="/config.js?v={VERSION}"></script>\n  <script src="/main.js?v={VERSION}"></script>\n</body>\n</html>\n'
    )
    depth = len([x for x in path.strip("/").split("/") if x])
    html = relativize(html, "../" * depth if depth else "./")
    out = ROOT / path.strip("/") / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    html = html.replace("{APP_URL}", APP_URL)  # bodies written as plain strings
    out.write_text(html, encoding="utf-8")
    print("wrote", out.relative_to(ROOT))


HOME = ("Home", "/")
FEATURES = ("Features", "/features/")

# ---------------------------------------------------------------- AI voice agents
ai_faqs = [
    ("Will the AI agent call people who never agreed to hear from us?",
     "No. Before Ringtap dials an outbound AI call it checks that the lead has given consent, is not on your do not call list, has not reached the attempt limit and is inside the agent's calling hours. If any check fails, the call is logged with the reason and never dialled."),
    ("When does the agent place calls?",
     "Inside the calling hours you set for each agent. The default is 9 AM to 8 PM, Monday to Saturday. A call that falls outside those hours waits for the next allowed time."),
    ("Can a person join or take over an AI call?",
     "Yes. Press Take over on the live call and Ringtap rings whoever on your team is free, skipping anyone offline or already on a call. When they accept, the agent leaves the call."),
    ("What does an AI call cost?",
     "AI voice time costs 12¢ a minute, paid from your prepaid wallet. You can set a monthly cap on AI spend for the workspace."),
    ("Which AI models can the agent use?",
     "Claude is the default. OpenAI, Groq and OpenRouter work with Ringtap's keys, and DeepSeek, Together and Fireworks work with a key your workspace saves. An admin picks the model for each agent."),
    ("Where do the transcripts go?",
     "Every AI call's transcript and outcome land on the lead's timeline, next to their texts, emails and other calls."),
]
write_page(
    "/features/ai-voice-agents/",
    "AI voice agents that answer and place calls | Ringtap",
    "Ringtap AI voice agents answer inbound calls, call leads from a queue, book meetings and hand calls to your team. Every outbound call checks consent, do not call lists and calling hours first.",
    "ai-voice-agents",
    [HOME, FEATURES, ("AI voice agents", "/features/ai-voice-agents/")],
    page_hero(
        [HOME, FEATURES, ("AI voice agents", "/features/ai-voice-agents/")],
        "ph-robot", "AI voice agents",
        "AI voice agents that answer your phone and call your leads",
        "Give an agent a voice, your documents and a goal. It picks up calls on your Ringtap numbers, calls leads from your automations, books meetings and passes the call to a person when one is needed.",
    )
    + detail(
        "Answer every inbound call, day or night",
        ["Point any Ringtap number at an agent. When someone calls, the agent greets them, finds the caller in your leads by their number and answers questions from the documents and websites you gave it.",
         "If the caller wants a meeting, the agent offers open times and books one on your calendar. Everything it says is written to the lead's timeline, so whoever picks up the follow up knows what was promised."],
        [("ph-phone-incoming", "Picks up on your numbers", "Route one number or several to an agent from the number's settings."),
         ("ph-magnifying-glass", "Knows who is calling", "Looks up the caller as a lead before it starts talking."),
         ("ph-books", "Answers from your knowledge", "Uses the text, PDFs and verified websites you attach."),
         ("ph-calendar-check", "Books meetings", "Offers free times and books them for your team.")],
    )
    + detail(
        "Call your leads from a queue",
        ["Add an AI call step to any automation. You choose the agent, the goal for that call, whether to leave a voicemail and how many times to try, from one to three.",
         "Ringtap queues the calls and keeps to your limit on calls at once, so a list of four hundred leads never turns into four hundred calls in the same minute. When a call ends, the automation branches on how it went: booked, voicemail, no answer or not interested."],
        [("ph-list-checks", "A step in your automations", "Mix AI calls with emails, waits and branches."),
         ("ph-gauge", "A limit on calls at once", "The queue never dials more than you allow."),
         ("ph-voicemail", "Voicemail on or off", "Leave a message, or hang up and try later."),
         ("ph-git-branch", "Branches on the outcome", "Send a booked lead one way and a missed one another.")],
        flip=True,
    )
    + detail(
        "Outbound calls with the rules built in",
        ["Every outbound AI call passes a set of checks before Ringtap dials. The lead must have given consent, must not be on your do not call list, must be inside the agent's calling hours and must be under the attempt limit. Your wallet must have funds and AI must be switched on for the workspace.",
         "These checks live in the code, not in a setting someone can switch off. A blocked call is logged with its reason and never dialled. Calls a person places by hand, and inbound calls the agent answers, are not affected."],
        [("ph-handshake", "Consent first", "No consent on the lead, no AI call."),
         ("ph-prohibit", "Do not call list", "Numbers on your list are never dialled by an agent."),
         ("ph-clock", "Calling hours", "9 AM to 8 PM, Monday to Saturday by default, set per agent."),
         ("ph-repeat", "Attempt limits", "An agent stops after the number of tries you set.")],
    )
    + detail(
        "A person can take over at any moment",
        ["Some calls need a person. Press Take over on any live AI call and Ringtap rings the teammates who are free right now, skipping anyone offline or already on a call.",
         "The first person to accept within 30 seconds joins the caller, and the agent leaves the call. The caller hears one conversation continue, and the transcript so far is already on screen for the person who took it."],
        [("ph-hand-grabbing", "One click to take over", "From the Live calls page or the call itself."),
         ("ph-users-three", "Rings who is free", "Offline and busy teammates are skipped."),
         ("ph-timer", "30 seconds to accept", "If nobody accepts in time, the agent stays on.")],
        flip=True,
    )
    + detail(
        "Supervisors read along live",
        ["The Live calls page shows every AI call in progress with its transcript updating as people speak. A supervisor can translate the transcript into 16 languages while the call is still running. The translation is for the supervisor only; the caller hears no change.",
         "The team board above it shows who has Ringtap open, who is on a call and with whom, and each person's calls, missed calls and talk time today."],
        [("ph-broadcast", "Live transcripts", "Read every word as the call happens."),
         ("ph-translate", "Translate into 16 languages", "Spanish, French, Arabic, Hindi, Chinese and more."),
         ("ph-presentation-chart", "Team board", "Presence and today's numbers for every teammate.")],
    )
    + detail(
        "Choose the model and set the budget",
        ["Claude is the default model, and OpenAI, Groq and OpenRouter are available on Ringtap's keys. DeepSeek, Together and Fireworks work with a key your workspace saves. Your admin picks the provider for each agent, because the lead data a task needs goes to that provider.",
         "AI voice time costs 12¢ a minute from your prepaid wallet. Owners and admins set a monthly cap, and agents stop placing paid calls when the wallet or the cap runs out."],
        [("ph-cpu", "Seven model providers", "Pick per agent."),
         ("ph-wallet", "12¢ a minute", "Paid from the wallet as it happens."),
         ("ph-chart-line-down", "Monthly AI cap", "A ceiling on what agents can spend.")],
        flip=True,
    )
    + faq_block(ai_faqs, "Questions about AI voice agents")
    + related("ai-voice-agents")
    + CTA,
    ai_faqs,
)

# ---------------------------------------------------------------- Business phone
phone_faqs = [
    ("Do I need a desk phone or an app?", "No. Ringtap runs in your browser. A headset gives the best sound."),
    ("How much do calls cost?", "US calls cost 2¢ a minute, paid from your prepaid wallet, on top of the plan's seat price."),
    ("What is a ring group?", "A set of teammates who share incoming calls. Ringtap rings them one at a time, in a fixed order or taking turns, skips anyone offline or on a call, and sends the caller to voicemail if nobody answers."),
    ("Can an AI agent answer some of my numbers?", "Yes. Each number can ring a person, a ring group or an AI agent, and you can change that at any time."),
    ("Can I see how my team's calls went?", "Yes. Analytics shows answered and missed calls, talk time, a weekday by hour view and tables per person and per number, in your own time zone, with CSV export."),
]
write_page(
    "/features/business-phone/",
    "Browser business phone system for small teams | Ringtap",
    "Ringtap is a business phone system that runs in your browser: US numbers, calling from any tab, ring groups, live call monitoring, a team board and call analytics. US calls from 2¢ a minute.",
    "features",
    [HOME, FEATURES, ("Business phone", "/features/business-phone/")],
    page_hero(
        [HOME, FEATURES, ("Business phone", "/features/business-phone/")],
        "ph-phone", "Business phone",
        "A business phone system that runs in your browser",
        "Pick a US number, make and take calls from any browser tab, and send each incoming call to the right person. No desk phones and nothing to install.",
    )
    + detail(
        "Calls from any browser tab",
        ["Sign in to Ringtap and you can call. Calls run in the browser over the internet, so a laptop and a headset are all a teammate needs, whether they are in the office or at home.",
         "Every call is logged on the lead's timeline with who answered and how long it lasted. A call to a number Ringtap has never seen creates a new lead, so nobody has to type it in later."],
        [("ph-browser", "No hardware", "Calling works in the browser you already use."),
         ("ph-hash", "US numbers", "Pick the US numbers your workspace needs."),
         ("ph-clock-counter-clockwise", "Call history", "Who called, who answered and for how long."),
         ("ph-currency-dollar", "2¢ a minute", "US calls paid from the prepaid wallet.")],
    )
    + detail(
        "Send every call to the right place",
        ["Each number has a route. It can ring one teammate's browser, a ring group or an AI agent, and you can switch it whenever your day changes.",
         "A ring group rings its members one at a time, in a fixed order or taking turns so calls are shared fairly. Anyone offline or already on a call is skipped, and if nobody picks up the caller reaches voicemail."],
        [("ph-arrows-split", "Route per number", "A person, a ring group or an AI agent."),
         ("ph-users-three", "Ring groups", "In order, or taking turns between members."),
         ("ph-user-circle-minus", "Skips busy people", "Offline and busy members are passed over."),
         ("ph-voicemail", "Voicemail at the end", "No caller is left ringing forever.")],
        flip=True,
    )
    + detail(
        "See the whole team at a glance",
        ["The team board shows who has Ringtap open, who is on a call and with whom, and how each person's day is going: calls, missed calls, talk time and texts today.",
         "The Live calls page lists every call in progress. For AI calls you can read the transcript as it happens and take the call over with one click."],
        [("ph-circle-half", "Presence", "Online, on a call or offline, for every teammate."),
         ("ph-presentation-chart", "Today's numbers", "Calls, missed calls, talk time and texts per person."),
         ("ph-broadcast", "Live calls", "Every call in progress, with AI transcripts.")],
    )
    + detail(
        "Know how your calls are going",
        ["Analytics breaks calls down by direction, answered and missed, and total and average talk time. A weekday by hour view shows when calls actually happen, and tables split everything by teammate and by number.",
         "Days and weeks are counted in your own time zone. Every chart exports to CSV, and agents see only their own numbers while owners, admins and supervisors see the whole workspace."],
        [("ph-chart-bar", "Answered and missed", "Plus talk time, total and average."),
         ("ph-squares-four", "Weekday by hour", "See your busiest hours."),
         ("ph-file-csv", "CSV export", "Every chart and table.")],
        flip=True,
    )
    + faq_block(phone_faqs, "Questions about the phone system")
    + related("business-phone")
    + CTA,
    phone_faqs,
)

# ---------------------------------------------------------------- Business texting
sms_faqs = [
    ("Which plan includes texting?", "Dialer + SMS, at $15 per seat a month. Texts cost 1¢ each from your prepaid wallet."),
    ("Do I need 10DLC registration?", "Yes, to text US numbers at scale. US carriers ask every business to register its brand and the kind of messages it sends. Ringtap's registration form flags the details carriers most often reject before you submit."),
    ("Can my whole team see incoming texts?", "Yes. A text shows up for everyone in the workspace the moment it arrives, and it is saved on the lead's timeline."),
    ("What happens when an unknown number texts us?", "Ringtap creates a lead for that number, so the conversation is never lost."),
]
write_page(
    "/features/business-texting/",
    "Business texting (SMS) for sales teams | Ringtap",
    "Text leads from the same Ringtap number you call from. Two way business SMS your whole team sees live, booking reminders by text, and a 10DLC registration form with checks. Texts cost 1¢ each.",
    "features",
    [HOME, FEATURES, ("Business texting", "/features/business-texting/")],
    page_hero(
        [HOME, FEATURES, ("Business texting", "/features/business-texting/")],
        "ph-chat-circle-text", "Business texting",
        "Business texting on the number your leads already know",
        "Send and receive texts from the same Ringtap number you call from. Every message lands on the lead's timeline and appears for your team the moment it arrives.",
    )
    + detail(
        "Two way texting your team can see",
        ["Texts arrive in Ringtap in real time, with no refresh. Everyone in the workspace sees a new message as soon as it comes in, so a reply never waits for the one person who happened to send the first text.",
         "Each conversation is saved on the lead's timeline beside their calls and emails. When a number Ringtap has never seen sends a text, it becomes a new lead automatically."],
        [("ph-chats", "Real time", "New texts appear without reloading."),
         ("ph-user-plus", "New numbers become leads", "Nothing gets lost in a phone."),
         ("ph-clock-counter-clockwise", "On the timeline", "Next to calls, emails and notes.")],
    )
    + detail(
        "Text reminders for every booking",
        ["When a meeting is booked, by a teammate or by an AI agent, Ringtap can text the lead a reminder before it starts. Fewer people forget, and nobody on your team has to remember to send it."],
        [("ph-calendar-check", "Booked by people or agents", "Reminders follow every booking."),
         ("ph-bell-ringing", "Sent automatically", "Before the meeting starts.")],
        flip=True,
    )
    + detail(
        "Get your 10DLC registration right the first time",
        ["US carriers ask every business that texts at scale to register a brand and a campaign, a process called 10DLC. Rejections usually come from a handful of mistakes, such as vague sample messages or a missing opt out line.",
         "Ringtap's US texting form under Settings collects your brand and campaign details and checks them for the reasons reviewers most often reject, before you submit."],
        [("ph-identification-card", "Brand and campaign", "All the details in one form."),
         ("ph-check-square", "Checks before you submit", "Flags the common rejection reasons."),
         ("ph-shield-check", "Built for US carriers", "The rules come from carrier reviews.")],
    )
    + detail(
        "Simple pricing",
        ["Texting comes with the Dialer + SMS plan at $15 per seat a month. Each text costs 1¢, paid from your prepaid wallet, so you always know what a conversation costs."],
        [("ph-currency-dollar", "1¢ per text", "Paid from the wallet."),
         ("ph-tag", "$15 per seat", "Calls and texts in one plan.")],
        flip=True,
    )
    + faq_block(sms_faqs, "Questions about texting")
    + related("business-texting")
    + CTA,
    sms_faqs,
)

# ---------------------------------------------------------------- Email marketing
email_faqs = [
    ("Do I need my own email service?", "Ringtap sends through your own account: any SMTP server or a SendGrid key. Each from address is verified with a code before it can send, and credentials are encrypted at rest."),
    ("How do replies come back into Ringtap?", "Through IMAP, which checks your inbox every minute, or through SendGrid Inbound Parse. Either way the reply joins the right thread in the shared inbox."),
    ("What happens if a campaign starts bouncing?", "After 200 sends, a campaign pauses itself if bounces pass 5% or spam complaints pass 0.1%. The review step also warns about a missing DMARC record and blocks accounts above a 0.3% spam rate."),
    ("Can AI help with email?", "Yes. The AI email agent drafts replies from your documents and website for you to review, and the campaign builder can write text blocks with AI."),
    ("How much does email cost?", "Campaign email costs $1 per 1,000 messages, charged when sending starts, with anything that fails refunded. A one off email or reply costs 1¢."),
]
write_page(
    "/features/email-marketing/",
    "Email campaigns, automations and shared inbox | Ringtap",
    "Send email campaigns from your own domain with A/B subject tests, run drip automations that also place AI calls, check SPF, DKIM and DMARC, and answer every reply from one shared inbox. $1 per 1,000 emails.",
    "features",
    [HOME, FEATURES, ("Email marketing", "/features/email-marketing/")],
    page_hero(
        [HOME, FEATURES, ("Email marketing", "/features/email-marketing/")],
        "ph-envelope-simple", "Email marketing",
        "Email campaigns, automations and one shared inbox",
        "Send from your own domain, test your subject lines, run drips that can also place AI calls, and answer every reply from one inbox your team shares.",
    )
    + detail(
        "Build a campaign in minutes",
        ["Pick your lists and segments, leave out anyone who should not get it, and design the email from blocks: headings, text, buttons, images, two columns, dividers and raw HTML. Merge tags fill in each lead's name, with a fallback when it is missing.",
         "Before anything sends, the review step lists blocking issues, shows the cost and lets you send a test. Then send now or schedule it. Reports show delivered, opened, clicked, unsubscribed and bounced, per link and per recipient, updating live."],
        [("ph-squares-four", "Block builder", "Desktop and mobile preview."),
         ("ph-brackets-curly", "Merge tags", "Personal fields with fallbacks."),
         ("ph-list-magnifying-glass", "Review before sending", "Issues, cost and a test send."),
         ("ph-chart-line-up", "Live reports", "Per link and per recipient.")],
    )
    + detail(
        "Test subject lines on a sample first",
        ["Write up to six subject lines or designs. Ringtap sends them to a sample of 5 to 50 percent of the list, split evenly, then sends the winner by unique opens or clicks to everyone else. You can also pick the winner yourself."],
        [("ph-flask", "Up to six variants", "Subject lines or whole designs."),
         ("ph-trophy", "Winner goes to the rest", "By opens or by clicks.")],
        flip=True,
    )
    + detail(
        "Automations that email and call",
        ["A drip starts when a lead joins a list, signs up on a form or is created. Each step can send an email, wait, place an AI call or branch on what happened, so a lead who books on the call stops getting follow ups.",
         "A lead leaves the automation when they reply, unsubscribe or bounce, or when they are removed from the trigger list. Leads who signed up with double opt in wait until they confirm."],
        [("ph-flow-arrow", "Email, wait, call, branch", "Steps you can mix in any order."),
         ("ph-sign-out", "Stops on a reply", "Real replies end the drip, auto replies do not."),
         ("ph-envelope-open", "Double opt in", "Unconfirmed leads wait.")],
    )
    + detail(
        "Deliverability you can see",
        ["Settings checks SPF, DKIM and DMARC on your sending domain and tells you how to fix what is missing. It also shows your bounce and spam rates for the last 30 days.",
         "Every campaign carries an unsubscribe link and your postal address, with one click unsubscribe headers. Anyone who unsubscribes, bounces or reports spam is suppressed automatically, and a campaign pauses itself if bounces or complaints climb."],
        [("ph-shield-check", "SPF, DKIM, DMARC", "Checks with fixes."),
         ("ph-hand", "Automatic suppression", "Unsubscribes, bounces and spam reports."),
         ("ph-pause-circle", "Self pausing campaigns", "When bounces or complaints climb.")],
        flip=True,
    )
    + detail(
        "One shared inbox for every reply",
        ["Every email to a lead and every reply from them lives in one thread, in the shared inbox and on the lead's timeline. Threads are assigned to the lead's owner automatically, and can be reassigned, marked done or unread, and answered.",
         "Incoming HTML is cleaned and shown with remote images blocked until you choose to show them. Out of office replies are flagged and bounce reports mark the original email as bounced."],
        [("ph-tray", "Threads per lead", "Assigned to the lead's owner."),
         ("ph-image-broken", "Safe by default", "Remote images blocked until you allow them."),
         ("ph-robot", "AI drafted replies", "The email agent writes drafts for you to review.")],
    )
    + faq_block(email_faqs, "Questions about email")
    + related("email-marketing")
    + CTA,
    email_faqs,
)

# ---------------------------------------------------------------- Sales CRM
crm_faqs = [
    ("Can I import leads from another CRM?", "Yes. Upload a CSV, map its columns, choose to skip or update duplicates and download a report of any rows that failed."),
    ("Does Ringtap have an API?", "Yes. Create an API key in Settings and send leads to the leads endpoint. It creates or updates a lead by email or phone, up to 60 requests a minute per key."),
    ("Who can see what?", "Owners, admins and supervisors see the whole workspace. Agents see their own activity in analytics, and their own, their leads' and unassigned conversations in the inbox."),
    ("How do bookings avoid double booking?", "Each booking checks the host's calendar with a buffer and takes a lock, so two people can never book the same time. The lead gets a confirmation email with a calendar invite."),
]
write_page(
    "/features/sales-crm/",
    "Simple sales CRM with calls, texts and email built in | Ringtap",
    "Ringtap's sales CRM keeps one timeline per lead with every call, text, email and note logged automatically. CSV import, signup forms, a leads API, segments, pipeline stages, bookings and analytics.",
    "features",
    [HOME, FEATURES, ("Sales CRM", "/features/sales-crm/")],
    page_hero(
        [HOME, FEATURES, ("Sales CRM", "/features/sales-crm/")],
        "ph-address-book", "Sales CRM",
        "A sales CRM that fills itself in",
        "Leads, pipeline stages, notes and a full timeline, kept up to date by Ringtap's own calling, texting and email. Nobody has to log a call again.",
    )
    + detail(
        "One timeline for every lead",
        ["Every call, text, email, note and stage change lands on the lead's page as it happens, along with email opens and clicks. Anyone on the team can open a lead and see what was said last, then call, text or email from the same screen."],
        [("ph-clock-counter-clockwise", "Everything in order", "Calls, texts, emails and notes together."),
         ("ph-phone", "Act from the lead", "Call, text or email in one click."),
         ("ph-flag", "Stages with history", "See when each lead changed stage.")],
    )
    + detail(
        "Leads come in on their own",
        ["Import a CSV with column mapping and a report of any rows that failed. Embed a signup form on your site as a hosted page, an iframe or plain HTML, with spam protection and optional double opt in. Or send leads from your own systems through the API.",
         "A call or text from an unknown number creates a lead too, so nothing slips through."],
        [("ph-file-csv", "CSV import", "Map columns, skip or update duplicates."),
         ("ph-cursor-click", "Signup forms", "Hosted, iframe or plain HTML."),
         ("ph-plugs-connected", "Leads API", "Create or update by email or phone."),
         ("ph-phone-incoming", "Unknown callers", "Become leads automatically.")],
        flip=True,
    )
    + detail(
        "Organise leads your way",
        ["Add custom fields for whatever your team tracks. Group leads into lists, and build segments from rules that stay up to date by themselves, so a campaign or automation always reaches the right people."],
        [("ph-textbox", "Custom fields", "Track what matters to you."),
         ("ph-list-bullets", "Lists", "Hand picked groups."),
         ("ph-funnel", "Live segments", "Rule based and always current.")],
    )
    + detail(
        "Bookings without the back and forth",
        ["Set up booking types and hosts, and Ringtap offers only the times that are actually free. Meetings can be shared across hosts by giving each booking to whoever has the fewest upcoming meetings.",
         "Every booking checks for clashes with a buffer, so the same time is never booked twice. The lead gets a confirmation email with a calendar invite, and a text reminder before the meeting."],
        [("ph-calendar-dots", "Booking types", "Length, hosts and buffers."),
         ("ph-arrows-clockwise", "Shared fairly", "Fewest upcoming meetings goes first."),
         ("ph-calendar-check", "Invite and reminder", "Calendar invite by email, reminder by text.")],
        flip=True,
    )
    + detail(
        "Analytics for the whole pipeline",
        ["See new leads by source over time, how your pipeline is spread across stages and how leads move between them. Ringtap measures the median time to first contact and lists the leads nobody has contacted yet, where contacted always means a real call, text or email.",
         "A spend tab shows wallet top ups and costs over time for owners and admins. Everything exports to CSV."],
        [("ph-chart-pie-slice", "Pipeline", "Leads by stage, and stage changes over time."),
         ("ph-timer", "Time to first contact", "The median, and who is still waiting."),
         ("ph-wallet", "Spend", "Costs by kind and the balance over time.")],
    )
    + faq_block(crm_faqs, "Questions about the CRM")
    + related("sales-crm")
    + CTA,
    crm_faqs,
)

# ---------------------------------------------------------------- Features hub
hub_cards = "\n".join(
    f"""          <li data-reveal><a class="hub-card" href="/features/{slug}/">
            <span class="hub-card__icon"><i class="ph {icon}" aria-hidden="true"></i></span>
            <h2 class="heading-5">{name}</h2>
            <p class="body-6 muted">{text}</p>
            <span class="mini__more caption-1">Read more <i class="ph ph-arrow-right" aria-hidden="true"></i></span>
          </a></li>"""
    for slug, name, icon, text in FEATURE_PAGES
)
all_features = [
    ("Calling", ["US numbers", "Calls from the browser", "Call history on the timeline", "Ring groups", "Team board and presence", "Live calls", "Call analytics"]),
    ("AI", ["AI voice agents for inbound calls", "AI calls from automations", "Take over a live AI call", "Live transcript translation", "AI email agent", "AI written email blocks", "Knowledge from documents and websites"]),
    ("Messaging", ["Two way texting", "Booking reminders by text", "10DLC registration form", "Email campaigns", "A/B tests", "Automations", "Shared inbox"]),
    ("Leads and team", ["One timeline per lead", "CSV import", "Signup forms", "Leads API", "Custom fields, lists and segments", "Bookings", "Roles and Google sign in"]),
]
groups = "\n".join(
    f"""          <div class="all-features__group" data-reveal>
            <h3 class="title-2">{g}</h3>
            <ul class="ticks">
{chr(10).join(f'              <li class="body-6"><i class="ph ph-check" aria-hidden="true"></i>{x}</li>' for x in items)}
            </ul>
          </div>"""
    for g, items in all_features
)
write_page(
    "/features/",
    "Ringtap features: phone, texting, email, CRM and AI agents",
    "Everything in Ringtap: a browser business phone, business texting, email campaigns and automations, a sales CRM, and AI voice agents that answer and place calls. One workspace, one wallet.",
    "features",
    [HOME, FEATURES],
    page_hero(
        [HOME, FEATURES],
        "ph-squares-four", "Features",
        "Everything a small sales team uses in a day",
        "Calling, texting, email, a CRM and AI agents that share the same leads, the same team and the same prepaid wallet.",
    )
    + f"""    <section class="section">
      <div class="container">
        <ul class="hub">
{hub_cards}
        </ul>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <div class="section-head" data-reveal>
          <h2 class="heading-3 balance">The full list</h2>
        </div>
        <div class="all-features">
{groups}
        </div>
      </div>
    </section>
"""
    + CTA,
)

# ---------------------------------------------------------------- Pricing
price_faqs = [
    ("What is included in the seat price?", "The seat gives a teammate access to Ringtap: calling, leads, email and AI agents. Dialer + SMS adds two way texting. Usage such as call minutes, texts, emails and AI is paid separately from the wallet."),
    ("How does the prepaid wallet work?", "You add credit, and calls, texts, email and AI use draw from it as they happen. When the balance runs out, paid usage stops until you top up, so a bill never surprises you."),
    ("Can I limit AI spending?", "Yes. Owners and admins set a monthly cap on AI spend for the workspace."),
    ("Are failed emails charged?", "No. Campaign emails are charged when sending starts, and anything that fails to send is refunded."),
    ("Are these prices for the US?", "Yes. Ringtap numbers and the usage rates on this page are for the US."),
]
plans_ld = {
    "@context": "https://schema.org",
    "@type": "SoftwareApplication",
    "name": "Ringtap",
    "applicationCategory": "BusinessApplication",
    "operatingSystem": "Web browser",
    "url": SITE + "/",
    "offers": [
        {"@type": "Offer", "name": "Personal", "price": "10.00", "priceCurrency": "USD", "description": "One seat, billed monthly"},
        {"@type": "Offer", "name": "Dialer", "price": "10.00", "priceCurrency": "USD", "description": "Per seat, billed monthly"},
        {"@type": "Offer", "name": "Dialer + SMS", "price": "15.00", "priceCurrency": "USD", "description": "Per seat, billed monthly"},
    ],
}
pricing_body = (
    page_hero(
        [HOME, ("Pricing", "/pricing/")],
        "ph-wallet", "Pricing",
        "Pay per seat, then only for what you use",
        "Plans start at $10 a month. Calls, texts, email and AI are paid from a prepaid wallet, so you always see what each conversation costs.",
    )
    + """    <section class="section">
      <div class="container">
        <div class="plans">
          <article class="plan" data-reveal>
            <h2 class="title-1">Personal</h2>
            <p class="plan__price"><span class="heading-2">$10</span><span class="body-6 muted">a month</span></p>
            <p class="body-6 muted">For one person who wants a business number in the browser.</p>
            <ul class="ticks">
              <li class="body-6"><i class="ph ph-check" aria-hidden="true"></i>One seat</li>
              <li class="body-6"><i class="ph ph-check" aria-hidden="true"></i>Calls, email and leads</li>
              <li class="body-6"><i class="ph ph-check" aria-hidden="true"></i>AI agents, paid by use</li>
            </ul>
            <a class="btn btn--outline" href="{APP_URL}/app/register" data-app-path="/app/register">Create your account</a>
          </article>
          <article class="plan" data-reveal>
            <h2 class="title-1">Dialer</h2>
            <p class="plan__price"><span class="heading-2">$10</span><span class="body-6 muted">per seat a month</span></p>
            <p class="body-6 muted">For teams that live on the phone.</p>
            <ul class="ticks">
              <li class="body-6"><i class="ph ph-check" aria-hidden="true"></i>A seat for each teammate</li>
              <li class="body-6"><i class="ph ph-check" aria-hidden="true"></i>Calls, email and leads</li>
              <li class="body-6"><i class="ph ph-check" aria-hidden="true"></i>AI agents, paid by use</li>
            </ul>
            <a class="btn btn--outline" href="{APP_URL}/app/register" data-app-path="/app/register">Create your account</a>
          </article>
          <article class="plan plan--featured" data-reveal>
            <span class="chip chip--accent caption-3 plan__tag">Calls and texts</span>
            <h2 class="title-1">Dialer + SMS</h2>
            <p class="plan__price"><span class="heading-2">$15</span><span class="body-6 muted">per seat a month</span></p>
            <p class="body-6 muted">For teams that call and text their leads.</p>
            <ul class="ticks">
              <li class="body-6"><i class="ph ph-check" aria-hidden="true"></i>Everything in Dialer</li>
              <li class="body-6"><i class="ph ph-check" aria-hidden="true"></i>Two way texting on your numbers</li>
              <li class="body-6"><i class="ph ph-check" aria-hidden="true"></i>Text reminders for bookings</li>
            </ul>
            <a class="btn" href="{APP_URL}/app/register" data-app-path="/app/register">Create your account</a>
          </article>
        </div>

        <div class="rates" data-reveal>
          <h2 class="title-2">Usage rates</h2>
          <dl class="rates__grid">
            <div><dt class="body-6 muted">US calls</dt><dd class="title-2">2¢ a minute</dd></div>
            <div><dt class="body-6 muted">Texts</dt><dd class="title-2">1¢ each</dd></div>
            <div><dt class="body-6 muted">One email</dt><dd class="title-2">1¢</dd></div>
            <div><dt class="body-6 muted">Campaign email</dt><dd class="title-2">$1 per 1,000</dd></div>
            <div><dt class="body-6 muted">AI voice</dt><dd class="title-2">12¢ a minute</dd></div>
            <div><dt class="body-6 muted">AI drafts</dt><dd class="title-2">2¢ each</dd></div>
          </dl>
          <p class="rates__note body-6"><i class="ph ph-shield-check" aria-hidden="true"></i> You top up first, so a bill never surprises you. Paid usage stops when the wallet is empty, AI spend has a monthly cap you set, and failed campaign sends are refunded.</p>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <div class="section-head" data-reveal>
          <h2 class="heading-3 balance">What a month can look like</h2>
          <p class="body-3 muted pretty">An example for a team of three on Dialer + SMS. Your numbers will differ; the rates are the ones above.</p>
        </div>
        <div class="example" data-reveal>
          <dl class="example__rows">
            <div><dt class="body-6">3 seats on Dialer + SMS</dt><dd class="title-3">$45.00</dd></div>
            <div><dt class="body-6">1,500 minutes of US calls at 2¢</dt><dd class="title-3">$30.00</dd></div>
            <div><dt class="body-6">800 texts at 1¢</dt><dd class="title-3">$8.00</dd></div>
            <div><dt class="body-6">5,000 campaign emails at $1 per 1,000</dt><dd class="title-3">$5.00</dd></div>
            <div><dt class="body-6">200 minutes of AI voice at 12¢</dt><dd class="title-3">$24.00</dd></div>
            <div class="example__total"><dt class="title-3">Total</dt><dd class="heading-5">$112.00</dd></div>
          </dl>
        </div>
      </div>
    </section>
"""
    + faq_block(price_faqs, "Questions about pricing")
    + CTA
)
write_page(
    "/pricing/",
    "Ringtap pricing: from $10 a month, pay as you go usage",
    "Ringtap plans start at $10 a month: Personal, Dialer at $10 per seat and Dialer + SMS at $15 per seat. US calls 2¢ a minute, texts 1¢, campaign email $1 per 1,000, AI voice 12¢ a minute, from a prepaid wallet.",
    "pricing",
    [HOME, ("Pricing", "/pricing/")],
    pricing_body,
    price_faqs,
    [plans_ld],
)

# ---------------------------------------------------------------- sitemap and robots
urls = ["/", "/features/"] + [f"/features/{s}/" for s, *_ in FEATURE_PAGES] + ["/pricing/", "/privacy.html", "/terms.html"]
sitemap = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
for u in urls:
    pr = "1.0" if u == "/" else "0.3" if u.endswith(".html") else "0.8"
    sitemap.append(f"  <url><loc>{SITE}{u}</loc><lastmod>2026-12-05</lastmod><priority>{pr}</priority></url>")
sitemap.append("</urlset>")
(ROOT / "sitemap.xml").write_text("\n".join(sitemap) + "\n", encoding="utf-8")
(ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n", encoding="utf-8")
print("wrote sitemap.xml, robots.txt")

# ---------------------------------------------------------------- home page and 404
home = ROOT / "index.html"
h = home.read_text(encoding="utf-8")
h = h.replace("https://ringtap.pro", SITE).replace("https://zainiphpdev.github.io/ringtap", SITE)
h = re.sub(r'  <footer class="footer">.*?</footer>\n', lambda m: footer(), h, flags=re.S)
h = relativize(h, "./")
home.write_text(h, encoding="utf-8")
print("updated index.html")

nf = ROOT / "404.html"
t = nf.read_text(encoding="utf-8")
t = re.sub(r'(href|src)="(?:/ringtap)?/(?!/)', lambda m: f'{m.group(1)}="{BASE_PATH}', t)
nf.write_text(t, encoding="utf-8")
print("updated 404.html")
