#!/usr/bin/env python3
"""Builds the AccelSmith static site into ./site (HTML pages). Run: python3 build.py"""
import html, json, os

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'public')
DOMAIN = 'https://accelsmith.com'
NEWSLETTER = 'https://vividha-command-centre.vercel.app/subscribe'
EMAIL = 'info@accelsmith.com'
LEGAL = 'Vividha Enterprise Private Limited'
ADDRESS = '390 S N Roy Road, Kolkata 700038'
PHONE = '+91 93303 52283'  # phone and WhatsApp
PHONE_DIGITS = '919330352283'

# Insights is left out until it has articles (AS-01). To restore it, add ('insights.html', 'Insights') here,
# add it to the footer list and empty HIDDEN.
HIDDEN = {'insights.html'}
NAV = [('/', 'Home'), ('services.html', 'Services'), ('how-we-work.html', 'How we work'),
       ('about.html', 'About'), ('contact.html', 'Contact')]

# Structured data for the home page (ALL-05)
ORG = {
    '@context': 'https://schema.org', '@type': 'Organization', '@id': 'https://accelsmith.com/#org',
    'name': 'AccelSmith', 'url': 'https://accelsmith.com/', 'logo': 'https://accelsmith.com/img/accelsmith-logo.webp',
    'description': 'AI and automation consulting for growing businesses and large companies, in India and abroad.',
    'email': 'info@accelsmith.com',
    'address': {'@type': 'PostalAddress', 'streetAddress': '390 S N Roy Road', 'addressLocality': 'Kolkata',
                'postalCode': '700038', 'addressCountry': 'IN'},
    'founder': {'@type': 'Person', 'name': 'Amit Chakraborty', 'sameAs': 'https://linkedin.com/in/amitchcal'},
    'parentOrganization': {'@type': 'Organization', '@id': 'https://vividhaenterprise.com/#org',
                           'name': 'Vividha Enterprise Private Limited', 'url': 'https://vividhaenterprise.com/'},
}

ICON = {
 'auto': '<svg viewBox="0 0 24 24"><circle cx="6" cy="6" r="2.4"/><circle cx="18" cy="12" r="2.4"/><circle cx="6" cy="18" r="2.4"/><path d="M8.2 7l7.6 3.8M8.2 17l7.6-3.8"/></svg>',
 'agent': '<svg viewBox="0 0 24 24"><rect x="4" y="7" width="16" height="12" rx="3"/><path d="M12 3v4M9 12.5v1M15 12.5v1M9.5 16.5h5"/></svg>',
 'train': '<svg viewBox="0 0 24 24"><path d="M2.5 9.5L12 5l9.5 4.5L12 14z"/><path d="M6.5 11.5v4.5c0 1.2 2.5 2.5 5.5 2.5s5.5-1.3 5.5-2.5v-4.5"/></svg>',
}

def esc(s): return html.escape(s, quote=True)

def head(page, title, desc, extra=''):
    return f'''<!doctype html>
<html lang="en" class="nojs">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="theme-color" content="#0e0d0c">
<link rel="canonical" href="{DOMAIN}/{'' if page == 'index.html' else page}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="AccelSmith">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{DOMAIN}/{'' if page == 'index.html' else page}">
<meta property="og:image" content="{DOMAIN}/img/share.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="AccelSmith: free AI audit for your business">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" href="img/favicon.png">
<link rel="apple-touch-icon" href="img/apple-touch-icon.png">
<link rel="stylesheet" href="styles.css">
<script>document.documentElement.classList.remove('nojs')</script>
{extra}</head>
<body>
<a class="skip" href="#main">Skip to content</a>
'''

def header(page):
    cur = ' aria-current="page"'
    links = ''.join('<a href="%s"%s>%s</a>' % (h, cur if h == ('/' if page == 'index.html' else page) else '', t) for h, t in NAV)
    return f'''<header class="top"><div class="wrap in">
  <a class="brand" href="/" aria-label="AccelSmith home"><img src="img/accelsmith-mark.webp" alt="" width="51" height="44"><span><b>AccelSmith</b><small>the tech forge</small></span></a>
  <button class="burger" aria-label="Menu" aria-expanded="false" aria-controls="nav"><span></span></button>
  <nav class="main" id="nav" aria-label="Main">{links}<a class="btn" href="free-ai-audit.html">Free AI audit</a></nav>
</div></header>
<main id="main">
'''

def footer():
    return f'''</main>
<footer class="site"><div class="wrap">
  <div class="cols">
    <div><img class="logo" src="img/accelsmith-logo.webp" alt="AccelSmith, the tech forge" width="210" height="85">
      <p class="about">AI and automation consulting for growing businesses and large companies, in India and abroad.</p></div>
    <div><h4>Pages</h4><ul><li><a href="services.html">Services</a></li><li><a href="how-we-work.html">How we work</a></li><li><a href="free-ai-audit.html">Free AI audit</a></li><li><a href="about.html">About</a></li><li><a href="contact.html">Contact</a></li></ul></div>
    <div><h4>Legal</h4><ul><li><a href="privacy.html">Privacy policy</a></li><li><a href="terms.html">Terms</a></li></ul></div>
    <div><h4>Stay in touch</h4><ul><li><a href="mailto:{EMAIL}">{EMAIL}</a></li><li><a href="{NEWSLETTER}" target="_blank" rel="noopener">Newsletter sign-up</a></li></ul>
      <p class="sis" style="margin-top:22px">Our training brand: <a href="https://accelpro.academy" target="_blank" rel="noopener">AccelPro Academy</a></p></div>
  </div>
  <div class="fine"><span>© 2026 {LEGAL}. AccelSmith is a brand of {LEGAL}.</span><span>the tech forge</span></div>
</div></footer>
<script src="script.js" defer></script>
</body>
</html>
'''

def phead(label, h1, lead):
    return f'''<section class="phead dark grain"><div class="wrap">
  <span class="label">{label}</span>
  <h1>{h1}</h1>
  <p class="lead">{lead}</p>
</div></section>
'''

def cta(h, p):
    return f'''<section class="cta alt grain"><div class="wrap rv">
  <h2>{h}</h2>
  <p>{p}</p>
  <div class="btns"><a class="btn" href="free-ai-audit.html">Book a free AI audit <span class="arr">→</span></a><a class="btn ghost" href="contact.html">Contact us</a></div>
</div></section>
'''

def write(name, content):
    with open(os.path.join(OUT, name), 'w', encoding='utf-8') as f: f.write(content)

# ------------------------------------------------------------------ HOME
def home():
    ld = '<script type="application/ld+json">\n' + json.dumps(ORG, ensure_ascii=False, indent=2) + '\n</script>\n'
    lanes_l = [('New request arrives', 40), ('Copy into a sheet', 115), ('Chase an approval', 190), ('Send the update', 265)]
    lanes_r = ['Sorted and logged', 'Record updated', 'Approval routed', 'Update sent']
    svg = ['<svg viewBox="0 0 460 305" role="img" aria-label="Example workflow: manual steps on the left pass through an AccelSmith system and come out as automated steps on the right">',
           '<defs><linearGradient id="gold" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f4d37f"/><stop offset=".5" stop-color="#e5b55b"/><stop offset="1" stop-color="#b6772c"/></linearGradient></defs>']
    for i, ((t, y), r) in enumerate(zip(lanes_l, lanes_r)):
        yc = y + 17
        pl = f'M122,{yc} C172,{yc} 172,152 198,152'
        pr = f'M262,152 C288,152 288,{yc} 338,{yc}'
        svg.append(f'<path class="lane" d="{pl}"/><path class="lane o" d="{pr}"/>')
        svg.append(f'<circle class="dot" r="3.2"><animateMotion dur="3.4s" begin="{i*0.55:.2f}s" repeatCount="indefinite" path="{pl}"/></circle>')
        svg.append(f'<circle class="dot" r="3.2"><animateMotion dur="2.6s" begin="{i*0.55+1.3:.2f}s" repeatCount="indefinite" path="{pr}"/></circle>')
        svg.append(f'<g class="chip"><rect x="0" y="{y}" width="122" height="34" rx="10"/><text x="12" y="{y+21}">{t}</text></g>')
        svg.append(f'<g class="chip out"><rect x="338" y="{y}" width="122" height="34" rx="10"/><text x="350" y="{y+21}">{r}</text></g>')
    svg.append('<circle class="halo" cx="230" cy="152" r="38"/><circle class="core" cx="230" cy="152" r="38"/>'
               '<image href="img/accelsmith-mark.webp" x="209" y="133" width="42" height="38"/></svg>')
    forge = ''.join(svg)
    marq = ''.join(f'<span>{t}</span>' for t in ['Process automation', 'AI agents', 'Build or buy advice', 'AI governance', 'Team training']) * 2
    return head('index.html', 'AI and Automation Consulting in Kolkata | AccelSmith',
                'We automate the work that slows your team down, and train your people to run it. AI and automation consulting from AccelSmith. Book a free AI audit.', ld) + header('index.html') + f'''
<section class="hero dark grain">
  <canvas id="embers" aria-hidden="true"></canvas>
  <div class="wrap grid">
    <div>
      <span class="pill mono rv"><i></i>AI and automation consulting</span>
      <h1 class="rv d1">We automate the work that slows your team down. <span class="gtext">And train your people to run it.</span></h1>
      <p class="lead rv d2">AccelSmith, based in Kolkata, helps growing businesses and large companies move repeated work onto simple, safe systems. Your own people are trained to run them, so you do not depend on us.</p>
      <div class="btns rv d3"><a class="btn" href="free-ai-audit.html">Book a free AI audit <span class="arr">→</span></a><a class="btn ghost" href="services.html">See our services</a></div>
      <p class="note rv d3">The audit is free. No demos or build work start before a signed statement of work (SoW) and NDA.</p>
    </div>
    <div class="rv d2"><div class="forge"><span class="tag mono">Example workflow</span>{forge}<div class="cap mono"><span>Manual steps in</span><b>Automated steps out</b></div></div></div>
  </div>
  <div class="scrollcue mono" aria-hidden="true"><span>Scroll</span><i></i></div>
</section>
<div class="marq" aria-hidden="true"><div class="track">{marq}</div></div>

<section class="sec alt grain"><div class="wrap">
  <div class="head rv"><span class="label">What we do</span><h2>Three ways we take work off your team</h2><p>We cover the full set of services on the <a class="lnk" href="services.html">services page</a>. These three are where most projects start.</p></div>
  <div class="cards">
    <article class="card rv"><div class="ico">{ICON['auto']}</div><span class="k mono">01</span><h3>Business process automation</h3><p>Sales, HR, operations and training workflows, moved from email threads and spreadsheets onto systems that run the steps for you.</p><a class="more" href="services.html#automation">Read more <span>→</span></a></article>
    <article class="card rv d1"><div class="ico">{ICON['agent']}</div><span class="k mono">02</span><h3>AI agents for repeated tasks</h3><p>Software agents that take on a task your team repeats every day, such as sorting requests or drafting replies. A person reviews what matters.</p><a class="more" href="services.html#agents">Read more <span>→</span></a></article>
    <article class="card rv d2"><div class="ico">{ICON['train']}</div><span class="k mono">03</span><h3>Team training</h3><p>We train your key people and the staff who will maintain the systems. After handover, your team runs them.</p><a class="more" href="services.html#training">Read more <span>→</span></a></article>
  </div>
</div></section>

<section class="sec dark grain"><div class="wrap">
  <div class="head rv"><span class="label">How we work</span><h2>Four steps, from audit to handover</h2></div>
  <div class="steps" id="steps"><div class="prog" id="prog"></div>
    <div class="step rv"><div class="num">1</div><h3>Free AI audit</h3><p>You complete a detailed questionnaire. We study your processes. No demos or build work before a signed SoW and NDA.</p></div>
    <div class="step rv d1"><div class="num">2</div><h3>Training</h3><p>We train your key people and the staff who will maintain the systems.</p></div>
    <div class="step rv d2"><div class="num">3</div><h3>Proposal and build</h3><p>Your top 3 problems become a technical proposal. After sign-off you get a commercial quote. Then we build.</p></div>
    <div class="step rv d3"><div class="num">4</div><h3>Run and hand over</h3><p>Systems run on your own infrastructure, with separate staging and production environments. Handover comes with an optional support package.</p></div>
  </div>
  <div class="btns rv" style="margin-top:56px"><a class="btn ghost" href="how-we-work.html">Read the full process <span class="arr">→</span></a></div>
</div></section>

<section class="sec alt grain"><div class="wrap">
  <div class="head rv"><span class="label">Ground rules</span><h2>How we protect your business</h2></div>
  <div class="rules rv">
    <div class="rule"><span class="n">01</span><div><h3>Audit first</h3><p>We start with the free audit, based on a detailed questionnaire.</p></div></div>
    <div class="rule"><span class="n">02</span><div><h3>Paperwork before work</h3><p>No demos or build work before a signed SoW and NDA.</p></div></div>
    <div class="rule"><span class="n">03</span><div><h3>Your infrastructure</h3><p>Systems run on your own infrastructure.</p></div></div>
    <div class="rule"><span class="n">04</span><div><h3>Safe release</h3><p>Staging and production environments are kept separate.</p></div></div>
  </div>
</div></section>
''' + cta('Find out what to automate first', 'Tell us about the three processes that take most of your team’s time. We will review them in a free AI audit.') + footer()

# ------------------------------------------------------------------ SERVICES
def services():
    def svc(id_, n, title, lead, right):
        return f'''<div class="svc" id="{id_}"><div class="l rv"><span class="n">{n}</span><h2>{title}</h2><p>{lead}</p></div><div class="r rv d1">{right}</div></div>
'''
    def ticks(items): return '<ul class="ticks">' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>'
    body = ''
    body += svc('automation', '01', 'Business process automation',
        'We map a process, remove the steps a system can do, and build the workflow that runs it. We work on four areas.',
        '<h3>Areas we automate</h3><ul class="chips"><li>Sales</li><li>HR</li><li>Operations</li><li>Training</li></ul><h3>Examples of tasks</h3>' +
        ticks(['<b>Sales:</b> follow-ups, quote preparation, pipeline updates', '<b>HR:</b> onboarding steps, leave and document requests',
               '<b>Operations:</b> orders, approvals, status updates, reports', '<b>Training:</b> enrolment, reminders, materials, feedback']) +
        '<p class="eg">Examples only. The audit decides what fits your business.</p>')
    body += svc('agents', '02', 'AI agents for repeated tasks',
        'An AI agent takes on one task your team does again and again. Examples are sorting incoming requests, drafting replies for review and preparing a weekly report. People stay in charge of decisions and approvals.',
        '<h3>A good fit when</h3>' + ticks(['The task repeats often', 'The steps are clear enough to write down', 'A person can check the result']))
    body += svc('build-vs-buy', '03', 'Build-versus-buy advice',
        'Before anything is built, we compare building your own system, buying a ready-made tool, and a mix of the two. You get a written recommendation with the reasons.',
        '<h3>What you receive</h3>' + ticks(['The options compared side by side', 'How each option fits your current tools and data', 'A recommendation and the main risks']))
    body += svc('governance', '04', 'AI governance and safe use',
        'Clear rules for how your people use AI: which tools are approved, what data may go in, and who reviews the output.',
        '<h3>What we put in place</h3>' + ticks(['A short AI-use policy', 'Data handling rules, by data sensitivity', 'Review and approval steps', 'Guidance for your staff']) +
        '<p class="eg">We are not a law firm. Legal questions go to your own counsel.</p>')
    body += svc('training', '05', 'Team training, so you are not dependent on us',
        'We train your key people and the staff who will maintain the systems. After handover, your team can run them, adjust them and fix them.',
        '<h3>What we train</h3>' + ticks(['Key people, who decide how the systems are used', 'The staff who will maintain the systems', 'Handover notes for every system we build']))
    return head('services.html', 'AI Automation and AI Agent Services | AccelSmith',
                'Business process automation, AI agents for repeated tasks, build-versus-buy advice, AI governance and safe use, and team training from AccelSmith.') + header('services.html') + \
        phead('Services', 'Five services. One aim: less manual work for your team.',
              'We automate the work, advise on how to do it safely, and train your people so the systems stay in your hands.') + \
        f'<section class="sec dark grain" style="padding-top:60px"><div class="wrap">{body}</div></section>\n' + \
        cta('Not sure where to start?', 'The free AI audit shows which of these services fit your business, and in what order.') + footer()

# ------------------------------------------------------------------ HOW WE WORK
def how():
    faq = [
      ('Does the audit cost anything?', 'No. The AI audit is free.'),
      ('Will you show a demo before we sign anything?', 'No. We do not do demos or build work before a signed SoW and NDA.'),
      ('Where do the systems run?', 'On your own infrastructure. Staging and production environments are kept separate.'),
      ('What happens after handover?', 'Your trained staff run the systems. You can add an optional support package if you want continued support from us.'),
    ]
    faqh = ''.join(f'<details><summary>{q}<i></i></summary><p>{a}</p></details>' for q, a in faq)
    return head('how-we-work.html', 'How We Work: Audit, Training, Build, Handover | AccelSmith',
                'Four steps: a free AI audit, training, a proposal and build, then handover on your own infrastructure. No demos or build work before a signed SoW and NDA.') + header('how-we-work.html') + \
        phead('How we work', 'Four steps, from audit to handover.', 'A clear order of work. Nothing is built until you sign off.') + f'''
<section class="sec alt grain" style="padding-top:70px"><div class="wrap"><div class="flow">
  <div class="fstep rv"><div class="num">1</div><div><h2>Free AI audit</h2>
    <p>You complete a detailed questionnaire about your business, your processes and your tools. We study your answers and report what we find.</p>
    <div class="callout"><b>No demos or build work before a signed SoW and NDA.</b> SoW means statement of work. It sets out what we will do for you.</div>
    <div class="btns" style="margin-top:22px"><a class="btn" href="free-ai-audit.html">Start the audit questionnaire <span class="arr">→</span></a></div></div></div>
  <div class="fstep rv"><div class="num">2</div><div><h2>Training</h2>
    <p>We train two groups. The first is your key people. The second is the staff who will maintain the systems after we leave.</p></div></div>
  <div class="fstep rv"><div class="num">3</div><div><h2>From your top 3 problems to a build</h2>
    <p>You tell us your three biggest problems. We turn them into a technical proposal. Once you sign off, you receive a commercial quote. Then we build.</p>
    <ol class="seq"><li>Your top 3 problems</li><li>Technical proposal</li><li>Sign-off</li><li>Commercial quote</li><li>Build</li></ol></div></div>
  <div class="fstep rv"><div class="num">4</div><div><h2>Run and hand over</h2>
    <p>The systems run on your own infrastructure. We keep staging and production environments separate. Then we hand over to your team.</p>
    <ul class="ticks" style="max-width:34em"><li>Systems run on your own infrastructure</li><li>Separate staging and production environments</li><li>Handover to your trained staff</li><li>An optional support package</li></ul></div></div>
</div></div></section>
<section class="sec dark grain"><div class="wrap faqcols">
  <div class="rv"><span class="label">Questions</span><h2>Before you start</h2></div>
  <div class="faq rv d1">{faqh}</div>
</div></section>
''' + cta('Start with the free audit', 'Complete the questionnaire. We review it and reply to the email address you give.') + footer()

# ------------------------------------------------------------------ AUDIT
def audit():
    def opts(lst): return '<option value="">Select…</option>' + ''.join(f'<option>{o}</option>' for o in lst)
    size = opts(['1 to 10 people', '11 to 50 people', '51 to 200 people', '201 to 1,000 people', 'More than 1,000 people'])
    sens = opts(['Mostly public or low-risk data', 'Internal business data', 'Personal data about customers or staff', 'Regulated or highly confidential data', 'Not sure'])
    when = opts(['Within 1 month', 'In 1 to 3 months', 'In 3 to 6 months', 'More than 6 months away', 'Just exploring'])
    return head('free-ai-audit.html', 'Free AI Audit for Your Business | AccelSmith',
                'Book a free AI audit. Complete a short questionnaire about your business, your three most time-consuming processes and your tools. We review it and reply.') + header('free-ai-audit.html') + \
        phead('Free AI audit', 'Tell us where your team’s time goes.', 'Complete the questionnaire below. We review your answers and reply to the email address you give.') + f'''
<section class="sec alt grain" style="padding-top:70px"><div class="wrap auditgrid">
  <aside class="aside rv"><h2>What happens next</h2>
    <ul class="ticks"><li>You send the questionnaire.</li><li>We review your answers.</li><li>We contact you with our findings and the next step.</li></ul>
    <div class="callout"><b>Please do not include confidential details.</b> A signed NDA comes before any detailed work. We do not run demos or build work before a signed SoW and NDA.</div>
    <p style="margin-top:22px;font-size:.95rem">Prefer email? Write to <a class="lnk" href="mailto:{EMAIL}">{EMAIL}</a>.</p></aside>
  <form class="cf rv d1" id="cf" data-form="audit" novalidate>
    <fieldset><legend>About your company</legend>
      <div><label for="f-company">Company name <em>*</em></label><input id="f-company" name="company" autocomplete="organization" required></div>
      <div><label for="f-size">Company size <em>*</em></label><select id="f-size" name="size" required>{size}</select></div>
      <div><label for="f-industry">Industry <em>*</em></label><input id="f-industry" name="industry" required></div>
      <div><label for="f-country">Country <em>*</em></label><input id="f-country" name="country" autocomplete="country-name" required></div>
    </fieldset>
    <fieldset><legend>Your top 3 time-consuming processes</legend>
      <div class="full"><label for="f-p1">Process 1 <em>*</em></label><textarea id="f-p1" name="process1" rows="2" required></textarea><p class="hint">Describe what happens and who does it.</p></div>
      <div class="full"><label for="f-p2">Process 2</label><textarea id="f-p2" name="process2" rows="2"></textarea></div>
      <div class="full"><label for="f-p3">Process 3</label><textarea id="f-p3" name="process3" rows="2"></textarea></div>
      <div class="full"><label for="f-tools">Tools you use today <em>*</em></label><textarea id="f-tools" name="tools" rows="2" required></textarea><p class="hint">For example email, spreadsheets, a CRM, accounting or HR software.</p></div>
      <div><label for="f-sens">Data sensitivity <em>*</em></label><select id="f-sens" name="sensitivity" required>{sens}</select></div>
      <div><label for="f-when">Timeline <em>*</em></label><select id="f-when" name="timeline" required>{when}</select></div>
    </fieldset>
    <fieldset><legend>Your contact details</legend>
      <div><label for="f-name">Your name <em>*</em></label><input id="f-name" name="name" autocomplete="name" required></div>
      <div><label for="f-email">Work email <em>*</em></label><input id="f-email" name="email" type="email" autocomplete="email" required></div>
      <div class="full"><label for="f-phone">Phone, with country code</label><input id="f-phone" name="phone" type="tel" autocomplete="tel"></div>
    </fieldset>
    <div class="hp" aria-hidden="true"><label>Leave this field empty<input name="website" tabindex="-1" autocomplete="off"></label></div>
    <div class="ck full"><input type="checkbox" id="f-ok" name="consent" required><label for="f-ok">I agree that AccelSmith may use these details to reply to me, as described in the <a href="privacy.html">privacy policy</a>.</label></div>
    <div class="sendrow full"><button class="btn" type="submit">Send my audit request <span class="arr">→</span></button><p id="cf-msg" role="status" aria-live="polite"></p></div>
  </form>
</div></section>
''' + footer()

# ------------------------------------------------------------------ INSIGHTS
def insights():
    return head('insights.html', 'Insights | AccelSmith', 'Articles on AI and automation in business from AccelSmith.') + header('insights.html') + \
        phead('Insights', 'Articles on AI and automation in business.', 'Our articles will be listed here.') + f'''
<section class="sec alt grain" style="padding-top:70px"><div class="wrap">
  <div id="articles" class="articles" hidden></div>
  <div id="soon" class="soon rv"><span class="label">Coming soon</span><h2>Our first articles are on the way</h2>
    <p>We are preparing articles on AI and automation for business. They will appear on this page.</p>
    <div class="btns"><a class="btn" href="{NEWSLETTER}" target="_blank" rel="noopener">Get new articles by email <span class="arr">→</span></a></div></div>
</div></section>
''' + footer()

# ------------------------------------------------------------------ ABOUT
def about():
    return head('about.html', 'About AccelSmith and Founder Amit Chakraborty',
                'AccelSmith is the AI and automation consulting arm of Vividha Enterprise Private Limited, founded by Amit Chakraborty.') + header('about.html') + \
        phead('About', 'About AccelSmith', f'AccelSmith is the AI and automation consulting arm of {LEGAL}. We serve small and mid-size businesses and large companies, in India and abroad.') + f'''
<section class="sec alt grain" style="padding-top:70px"><div class="wrap aboutgrid">
  <div class="photo rv"><img src="img/amit.jpg" alt="Amit Chakraborty, founder of AccelSmith" width="413" height="531" loading="lazy"></div>
  <div class="rv d1"><span class="label">Founder</span><h2>Amit Chakraborty</h2><p class="role">Founder, AccelSmith</p>
    <p>Amit has worked in IT for 25 years. About 15 of those years were in project and product management. His background covers BFSI (banking, financial services and insurance) and engineering projects.</p>
    <p>That background shapes how AccelSmith works. We start from the business problem. We agree the plan, the sign-off and the handover before anything is built.</p>
    <ul class="facts"><li><b>25 years</b><span>in IT</span></li><li><b>About 15 years</b><span>in project and product management</span></li><li><b>BFSI and engineering</b><span>industry background</span></li></ul>
    <p style="margin-top:22px"><a class="lnk" href="https://linkedin.com/in/amitchcal" target="_blank" rel="noopener">Amit on LinkedIn →</a></p>
  </div>
</div></section>
<section class="sec dark grain" style="padding:80px 0"><div class="wrap">
  <div class="entity rv"><img src="img/accelsmith-mark.webp" alt="" width="96" height="83" loading="lazy">
    <div><h3 style="margin-bottom:8px">Part of {LEGAL}</h3><p>AccelSmith is the solutions brand. AccelPro Academy is the training brand. Both belong to {LEGAL}.</p></div></div>
</div></section>
''' + cta('Talk to us about your business', 'Start with the free AI audit. It is free, and it shows where automation can help first.') + footer()

# ------------------------------------------------------------------ CONTACT
def contact():
    return head('contact.html', 'Contact AccelSmith | AI and Automation Consulting', 'Contact AccelSmith in Kolkata by phone, WhatsApp or email, or start with the free AI audit questionnaire.') + header('contact.html') + \
        phead('Contact', 'Contact us', 'The quickest way to start is the free AI audit. You can also write to us.') + f'''
<section class="sec alt grain" style="padding-top:70px"><div class="wrap">
  <div class="contactgrid">
    <div class="cbox rv"><span class="label">Email</span><h2>Write to us</h2><p>For general questions and for anything the audit form does not cover.</p><a class="mail" href="mailto:{EMAIL}">{EMAIL}</a></div>
    <div class="cbox rv d1"><span class="label">Free AI audit</span><h2>Start with the questionnaire</h2><p>Tell us about your company and your three most time-consuming processes.</p><a class="btn" href="free-ai-audit.html">Go to the audit form <span class="arr">→</span></a></div>
    <div class="cbox rv"><span class="label">Phone and WhatsApp</span><h2>Call or message us</h2><p><a class="mail" href="tel:+{PHONE_DIGITS}">{PHONE}</a></p><a class="btn ghost" href="https://wa.me/{PHONE_DIGITS}?text=Hello%20AccelSmith" target="_blank" rel="noopener">Message on WhatsApp <span class="arr">→</span></a></div>
    <div class="cbox rv d1"><span class="label">Address</span><h2>Our address</h2><address style="font-style:normal;opacity:.82">{LEGAL}<br>390 S N Roy Road<br>Kolkata 700038, India</address></div>
  </div>
  <p class="rv" style="margin-top:34px;opacity:.7">AccelSmith is a brand of {LEGAL}.</p>
</div></section>
''' + footer()

# ------------------------------------------------------------------ LEGAL
def doc(page, title, desc, h1, body):
    return head(page, title, desc) + header(page) + f'''<section class="doc dark"><div class="wrap">
<h1>{h1}</h1><p class="when">Last updated: 21 December 2026</p>

{body}
</div></section>
''' + footer()

def privacy():
    b = f'''
<h2>1. Who we are</h2><p>This website is run by {LEGAL}, {ADDRESS} (“we”, “us”). AccelSmith is our brand for AI and automation consulting. Contact: <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
<h2>2. What we collect</h2><p>When you send the free AI audit questionnaire, we receive what you type into it: company name, company size, industry, country, your three most time-consuming processes, the tools you use, data sensitivity, timeline, your name, your work email and, if you give it, your phone number. If you email us, we receive your email address and your message.</p>
<p>Please do not put confidential business details or personal data of other people in the form. A signed NDA comes before any detailed work.</p>
<h2>3. Why we use it</h2><p>We use these details to review your request, reply to you and, if you go ahead, prepare a proposal. We do not use them for anything else without asking you.</p>
<h2>4. Our legal basis</h2><p>Where data protection law such as the GDPR applies, we rely on your consent when you tick the box on the form, and on our legitimate interest in answering business enquiries.</p>
<h2>5. Who sees it</h2><p>Your details are emailed to our inbox. They are handled by our email and website hosting providers, who process them for us. We do not sell your data. Hosting and email are provided by Hostinger.</p>
<h2>6. How long we keep it</h2><p>We keep an enquiry for as long as it takes to answer it and follow up, and delete it when you ask, unless you become a client. Client records are kept as the contract and the law require.</p>
<h2>7. Cookies</h2><p>This site does not use advertising or analytics cookies.</p>
<h2>8. Your rights</h2><p>Depending on where you live, you may ask to see, correct, delete or move your data, or withdraw your consent. Write to <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
<h2>9. Links to other sites</h2><p>The newsletter sign-up and some links go to other websites. Their own privacy notices apply there.</p>
<h2>10. Security</h2><p>We take reasonable steps to protect your data. No online form is completely secure, which is why we ask you not to send confidential details.</p>
<h2>11. Changes</h2><p>We may update this policy. The date at the top shows the latest version.</p>'''
    return doc('privacy.html', 'Privacy policy | AccelSmith', 'How AccelSmith collects, uses and protects the details you send us.', 'Privacy policy', b)

def terms():
    b = f'''
<h2>1. About these terms</h2><p>These terms cover your use of this website. The site is run by {LEGAL}, {ADDRESS}. By using it, you accept them.</p>
<h2>2. What this site is</h2><p>The site describes AccelSmith’s services. It is general information, not advice for your situation. Nothing here is legal, financial or investment advice.</p>
<h2>3. Our services</h2><p>We provide services only under a signed statement of work (SoW) and NDA. The free AI audit questionnaire does not create a contract for services. Demos and build work start only after the SoW and NDA are signed.</p>
<h2>4. What you send us</h2><p>You are responsible for what you submit. Please do not send confidential information through the website form.</p>
<h2>5. Intellectual property</h2><p>The text, design and logos on this site belong to {LEGAL} or its licensors. You may view and share pages for your own business use. You may not copy or reuse the site’s content or branding without our written permission. Ownership of work we deliver is set in the SoW.</p>
<h2>6. No guarantee</h2><p>We work to keep the site accurate and available. We provide it “as is”, without promises that it will always be complete, current or free of errors.</p>
<h2>7. Limit of liability</h2><p>To the extent the law allows, we are not liable for loss arising from use of this website.</p>
<h2>8. Links to other sites</h2><p>We link to other websites. We do not control them and are not responsible for them.</p>
<h2>9. Governing law</h2><p>These terms are governed by the laws of India. The courts at Kolkata have jurisdiction.</p>
<h2>10. Changes and contact</h2><p>We may change these terms. The date at the top shows the latest version. Questions: <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>'''
    return doc('terms.html', 'Terms | AccelSmith', 'Terms for using the AccelSmith website.', 'Terms', b)

os.makedirs(OUT, exist_ok=True)
pages = {'index.html': home, 'services.html': services, 'how-we-work.html': how, 'free-ai-audit.html': audit,
         'insights.html': insights, 'about.html': about, 'contact.html': contact, 'privacy.html': privacy, 'terms.html': terms}
for n, fn in pages.items(): write(n, fn())

# sitemap + robots
write('sitemap.xml', '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
      ''.join(f'<url><loc>{DOMAIN}/{"" if n == "index.html" else n}</loc></url>\n' for n in pages if n not in HIDDEN) + '</urlset>\n')
write('robots.txt', f'User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\n')
print('built', len(pages), 'pages')
