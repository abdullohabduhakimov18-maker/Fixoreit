"""Generates the Fixore IT Global Services site into ./site from shared partials."""
import json

OUT = 'site'
DOMAIN = 'https://fixoreit.com'

# ------------------------------------------------------------------ icons
P = {
 'arrow': '<path d="M5 12h14M13 6l6 6-6 6"/>',
 'check': '<circle cx="12" cy="12" r="9"/><path d="m8 12 3 3 5-6"/>',
 'tick': '<path d="m5 12.5 4.5 4.5L19 7"/>',
 'deploy': '<rect x="3" y="3" width="18" height="7" rx="2"/><rect x="3" y="14" width="18" height="7" rx="2"/><path d="M7 6.5h.01M7 17.5h.01M11 6.5h6M11 17.5h6"/>',
 'infra': '<circle cx="12" cy="5" r="2"/><circle cx="5" cy="19" r="2"/><circle cx="19" cy="19" r="2"/><path d="M12 7v5M12 12l-6 5M12 12l6 5"/>',
 'support': '<path d="M4 14v-2a8 8 0 0 1 16 0v2"/><rect x="2" y="14" width="5" height="6" rx="2"/><rect x="17" y="14" width="5" height="6" rx="2"/>',
 'imac': '<path d="M14.7 6.3a4 4 0 0 0-5.4 5.4L3 18l3 3 6.3-6.3a4 4 0 0 0 5.4-5.4l-2.5 2.5-2.5-.5-.5-2.5z"/>',
 'assets': '<path d="M7 19H4.8a1.8 1.8 0 0 1-1.6-2.7L5.4 12"/><path d="m8.6 7.8 1.9-3.3a1.8 1.8 0 0 1 3.1 0l1.1 1.9"/><path d="M14 19h5.2a1.8 1.8 0 0 0 1.6-2.7l-1.4-2.4"/><path d="m11 16-3 3 3 3M16.2 4.9l1.1 4-4 1M3.6 11.1l1.8 3.8 3.7-1.7"/>',
 'globe': '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/>',
 'clock': '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 'user': '<circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/>',
 'star': '<path d="m12 3 2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1-4.4-4.3 6.1-.9z"/>',
 'shield': '<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="m9 12 2 2 4-4"/>',
 'chat': '<path d="M21 12a8 8 0 0 1-11.6 7.1L4 20l1-4.6A8 8 0 1 1 21 12z"/>',
 'target': '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1"/>',
 'eye': '<path d="M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
 'bolt': '<path d="M13 2 4 14h7l-1 8 9-12h-7z"/>',
 'handshake': '<path d="m11 17 2 2a1 1 0 1 0 3-3"/><path d="m14 14 2.5 2.5a1 1 0 1 0 3-3l-3.9-3.9a3 3 0 0 0-4.2 0l-.9.9a1 1 0 1 1-3-3l2.8-2.8a5 5 0 0 1 6 .8L21 10"/><path d="m3 10 4-4 4 1"/><path d="m7 17 1.5 1.5a1 1 0 1 0 3-3"/>',
 'layers': '<path d="m12 3 9 5-9 5-9-5z"/><path d="m3 13 9 5 9-5"/>',
 'mail': '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
 'phone': '<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/>',
 'pin': '<circle cx="12" cy="10" r="3"/><path d="M12 21s-7-6.2-7-11a7 7 0 0 1 14 0c0 4.8-7 11-7 11z"/>',
 'cart': '<circle cx="9" cy="20" r="1.5"/><circle cx="18" cy="20" r="1.5"/><path d="M3 4h2l2.4 11h11l2-8H6.2"/>',
 'server': '<rect x="3" y="4" width="18" height="6" rx="1.5"/><rect x="3" y="14" width="18" height="6" rx="1.5"/><path d="M7 7h.01M7 17h.01"/>',
 'cloud': '<path d="M17.5 19a4.5 4.5 0 1 0-1.4-8.8A6 6 0 0 0 4 12a4 4 0 0 0 1 7.9z"/>',
 'antenna': '<path d="M5 12.5a10 10 0 0 1 14 0M8.5 16a5 5 0 0 1 7 0M2 9a14 14 0 0 1 20 0"/><circle cx="12" cy="19" r="1"/>',
 'chev': '<path d="m9 6 6 6-6 6"/>',
 'building': '<rect x="4" y="3" width="16" height="18" rx="1.5"/><path d="M9 7h.01M15 7h.01M9 11h.01M15 11h.01M9 15h.01M15 15h.01M10 21v-3h4v3"/>',
 'coins': '<circle cx="9" cy="9" r="6"/><path d="M15.5 9.5a6 6 0 1 1-6 6"/>',
 'cog': '<circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.7 1.7 0 0 0 .3 1.8l.1.1a2 2 0 1 1-2.8 2.8l-.1-.1a1.7 1.7 0 0 0-1.8-.3 1.7 1.7 0 0 0-1 1.5V21a2 2 0 1 1-4 0v-.1a1.7 1.7 0 0 0-1.1-1.5 1.7 1.7 0 0 0-1.8.3l-.1.1a2 2 0 1 1-2.8-2.8l.1-.1a1.7 1.7 0 0 0 .3-1.8 1.7 1.7 0 0 0-1.5-1H3a2 2 0 1 1 0-4h.1a1.7 1.7 0 0 0 1.5-1.1 1.7 1.7 0 0 0-.3-1.8l-.1-.1a2 2 0 1 1 2.8-2.8l.1.1a1.7 1.7 0 0 0 1.8.3H9a1.7 1.7 0 0 0 1-1.5V3a2 2 0 1 1 4 0v.1a1.7 1.7 0 0 0 1 1.5 1.7 1.7 0 0 0 1.8-.3l.1-.1a2 2 0 1 1 2.8 2.8l-.1.1a1.7 1.7 0 0 0-.3 1.8V9a1.7 1.7 0 0 0 1.5 1H21a2 2 0 1 1 0 4h-.1a1.7 1.7 0 0 0-1.5 1z"/>',
 'file': '<path d="M14 3H6a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V9z"/><path d="M14 3v6h6M8 13h8M8 17h5"/>',
 'briefcase': '<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M8 7V5a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2M3 13h18"/>',
 'users': '<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.9M16 3.1a4 4 0 0 1 0 7.8"/>',
 'inbox': '<path d="M22 12h-6l-2 3h-4l-2-3H2"/><path d="M5.5 5.1 2 12v6a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2v-6l-3.5-6.9A2 2 0 0 0 16.8 4H7.2a2 2 0 0 0-1.7 1.1z"/>',
 'route': '<circle cx="6" cy="19" r="3"/><path d="M9 19h8.5a3.5 3.5 0 0 0 0-7h-11a3.5 3.5 0 0 1 0-7H15"/><circle cx="18" cy="5" r="3"/>',
 'help': '<circle cx="12" cy="12" r="10"/><path d="M9.1 9a3 3 0 0 1 5.8 1c0 2-3 3-3 3M12 17h.01"/>',
 'plus': '<path d="M12 5v14M5 12h14"/>',
 'arrowl': '<path d="M19 12H5M12 19l-7-7 7-7"/>',
}
def ic(name, sw='1.9'):
    return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{P[name]}</svg>'
ARROW = ic('arrow', '2.4')

# ------------------------------------------------------------------ data
SERVICES = [
 dict(id='deployment', img='tech-server', icon='deploy', name='IT Management & Deployment',
      short='End-to-end management of IT systems, including deployments, upgrades and on-site infrastructure moves, with no interruption to your business.',
      long='We manage IT systems from start to finish. Our engineers plan and carry out deployments, upgrades and on-site infrastructure moves so your business keeps running the whole time.',
      tags=['System Deployment', 'Infrastructure Management', 'Continuous Monitoring'],
      incl=['Multi-site hardware rollouts', 'System upgrades & refreshes', 'Office setups & relocations', 'On-site infrastructure moves', 'Continuous monitoring', 'Multi-country project coordination']),
 dict(id='infrastructure', img='server-rack', icon='infra', name='Infrastructure Build & Configuration',
      short='IT infrastructure designed, built and optimised around your goals: high performance, easy growth and compliance with standards.',
      long='We design, build and optimise IT infrastructure around your business goals. The result performs well, grows easily and meets industry standards.',
      tags=['Network Design', 'Performance Optimization', 'Scalability'],
      incl=['Network design & installation', 'Rack, stack & structured cabling', 'Switch, router & firewall setup', 'Server & data centre support', 'Performance optimisation', 'Backup & recovery setup']),
 dict(id='support', img='support-headset', icon='support', name='End-User & Network Support',
      short='Multi-level support across on-site, remote and network services, for fast response and reliable day-to-day operations.',
      long='We provide multi-level support across on-site, remote and network services, so your users get a fast response and your operations stay reliable day to day.',
      tags=['24/7 Support', 'Remote Assistance', 'On-site Response'],
      incl=['24/7 helpdesk & ticketing', 'Remote troubleshooting', 'On-site desk-side support', 'Hardware troubleshooting', 'Network fault diagnosis', 'Smart hands for remote teams']),
 dict(id='imac', img='laptop-repair', icon='imac', name='Maintenance & IMAC Services',
      short='Break-fix repairs and Install, Move, Add, Change work that keeps equipment healthy and downtime to a minimum.',
      long='We handle break-fix repairs and Install, Move, Add, Change (IMAC) work. Your equipment stays healthy and downtime stays to a minimum.',
      tags=['Hardware Repair', 'System Updates', 'Preventive Maintenance'],
      incl=['Break-fix hardware repair', 'Install, move, add & change', 'Preventive maintenance', 'System & firmware updates', 'Printer & peripheral support', 'Spare-part replacement']),
 dict(id='assets', img='recycling', icon='assets', name='Asset Lifecycle & Recycling',
      short='Secure removal, reuse, disposal and resale of IT equipment, following data security and environmental standards.',
      long='We handle the secure removal, reuse, disposal and resale of IT equipment, following data security and environmental standards at every step.',
      tags=['Asset Tracking', 'Data Security', 'Eco-Friendly Disposal'],
      incl=['Asset tracking & inventory', 'Secure collection & removal', 'Data-bearing device handling', 'Reuse & redeployment', 'Resale of retired equipment', 'Eco-friendly disposal']),
]

CASES = [
 dict(id='jd-sports', img='office-team', client='JD Sports', country='Germany', service='IT Dispatch & Office Setup', sla='Next business day', cats='dispatch support',
      summary='On-site IT dispatch and office setup in Germany.',
      brief='JD Sports needed dependable on-site IT dispatch and a full office setup in Germany, delivered to a next-business-day service level.',
      did='Our engineers carried out the on-site dispatch and office IT setup, working to the agreed next-business-day SLA from request to completion.',
      results=['99% system uptime', 'Faster response and better productivity', 'Lower IT operating costs']),
 dict(id='ralph-lauren', img='macbook-repair', client='Ralph Lauren', country='France', service='Ad-hoc IT Support & Printer Assessment', sla='Next business day', cats='support',
      summary='Ad-hoc IT support and a printer assessment in France.',
      brief='Ralph Lauren needed flexible, ad-hoc IT support in France, along with an assessment of the printers in use, on a next-business-day service level.',
      did='We provided on-demand support visits and assessed the printer estate, giving the local team a clearer picture of their IT equipment.',
      results=['Better uptime for meeting rooms and systems', 'Faster turnaround of IT assets', 'Better visibility and control of local IT inventory']),
 dict(id='nike', img='patch-panel', client='Nike', country='Poland', service='Equipment Replacement & Network Setup', sla='Same business day', cats='network dispatch',
      summary='Equipment replacement and network setup in Poland.',
      brief='Nike needed equipment replaced and network connections set up in Poland, completed within the same business day.',
      did='Our engineer replaced the equipment and set up the network on the same day, following a compliant process for network placement and logistics.',
      results=['SLA met with same-day completion', 'Zero downtime during installation', 'Compliant process with correct network placement and logistics']),
]

CLIENTS = ['Nike', 'Ralph Lauren', 'JD Sports', 'Tesco', 'Primark', 'Adidas', 'Pandora', 'Giorgio Armani', 'Versace', 'Segro', 'RetailNext']

HUBS = [
 dict(city='London', country='United Kingdom', role='Europe headquarters', tz='Europe/London', hq=True,
      text='Our headquarters at 71–75 Shelton Street, Covent Garden, coordinating delivery across Europe.'),
 dict(city='Dubai', country='United Arab Emirates', role='Middle East office', tz='Asia/Dubai', hq=False, new=True,
      text='Our Middle East office, serving clients across the UAE and the wider region.'),
 dict(city='Philippines', country='Asia-Pacific', role='Asia-Pacific hub', tz='Asia/Manila', hq=False,
      text='Supporting clients and engineers across the Asia-Pacific region.'),
 dict(city='Uzbekistan', country='Central Asia', role='Central Asia office', tz='Asia/Tashkent', hq=False,
      text='Our office in Namangan, supporting operations across Central Asia.'),
 dict(city='Pakistan', country='South Asia', role='South Asia center', tz='Asia/Karachi', hq=False,
      text='Supporting delivery and operations across South Asia.'),
]

NAV = [('index.html', 'Home'), ('about.html', 'About Us'), ('services.html', 'Services'), ('portfolio.html', 'Portfolio'), ('contact.html', 'Contact')]

def bg(name, size='md'):
    return f' style="background-image:url(assets/img/{name}-{size}.jpg)"'

# ------------------------------------------------------------------ partials
def head(title, desc, page, extra=''):
    url = DOMAIN + ('/' if page == 'index.html' else '/' + page.replace('.html', ''))
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#050b18">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Fixore IT Global Services">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{DOMAIN}/hero-poster.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" href="assets/favicon.png">
<link rel="apple-touch-icon" href="assets/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/site.css">
{extra}</head>
<body>
'''

def header(active):
    act = ' class="active" aria-current="page"'
    links = '\n'.join(f'      <li><a href="{h}"{act if h == active else ""}>{n}</a></li>' for h, n in NAV)
    return f'''<header class="navbar" id="navbar">
  <nav class="nav-shell" aria-label="Main navigation">
    <a href="index.html" class="nb-brand" aria-label="Fixore IT Global Services – Home"><img class="logo-dark" src="assets/logo.png" alt="Fixore IT Global Services" width="400" height="193"><img class="logo-light" src="assets/logo-light.png" alt="" aria-hidden="true" width="400" height="193"></a>
    <ul class="nav-links">
      <span class="pill" aria-hidden="true"></span>
{links}
    </ul>
    <form class="nb-search" role="search">
      <input type="search" name="q" placeholder="Search services…" aria-label="Search the site" autocomplete="off">
      <svg class="ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>
      <button class="go" type="submit" aria-label="Search">{ARROW}</button>
    </form>
    <a href="contact.html#form" class="nb-cta">Get a Quote {ARROW}</a>
    <button class="toggle" type="button" aria-label="Open menu" aria-expanded="false" aria-controls="mobile-panel"><span></span><span></span><span></span></button>
  </nav>
  <div class="mobile-panel" id="mobile-panel"><div class="mobile-inner"></div></div>
</header>
'''

def cta(title='Need engineers on site next business day?', text='Tell us about your sites, scope and timelines, and we’ll come back with a delivery plan and a quote.'):
    return f'''
<section class="sec tight">
  <div class="wrap">
    <div class="cta rv"{bg('server-fans','lg')}>
      <div>
        <h2>{title}</h2>
        <p>{text}</p>
        <div class="cta-direct"><a href="mailto:support@fixoreit.com">{ic('mail')}support@fixoreit.com</a><a href="tel:+420608095096">{ic('phone')}+420 608 095 096</a></div>
      </div>
      <div class="acts">
        <a href="contact.html#form" class="btn btn-white">Request a quote {ARROW}</a>
        <a href="services.html" class="btn btn-ghost">Explore services</a>
      </div>
    </div>
  </div>
</section>
'''

def quick_cta():
    return f'''
<section class="fcta">
  <video class="fcta-video" muted loop playsinline autoplay preload="metadata" poster="assets/cta-poster.jpg" aria-hidden="true"><source src="cta-bg.mp4" type="video/mp4"></video>
  <span class="fcta-shade" aria-hidden="true"></span>
  <div class="wrap fcta-in">
    <span class="kicker fc-k">Get started</span>
    <h2 class="fc-h"><span class="ln"><span>Need engineers on site</span></span><span class="ln"><span><em>next business day?</em></span></span></h2>
    <p class="fc-p">Tell us about your sites, scope and timelines, and we’ll come back with a delivery plan and a quote.</p>
    <div class="fc-acts">
      <a href="contact.html#form" class="btn btn-white">Request a quote {ARROW}</a>
      <a href="services.html" class="btn btn-ghost">Explore services</a>
    </div>
    <div class="fc-direct"><a href="mailto:support@fixoreit.com">{ic('mail')}support@fixoreit.com</a><span></span><a href="tel:+420608095096">{ic('phone')}+420 608 095 096</a></div>
  </div>
</section>
'''

def footer():
    svc_links = '\n'.join(f'          <li><a href="services.html#{s["id"]}">{s["name"]}</a></li>' for s in SERVICES)
    return f'''
<footer class="footer">
  <div class="wrap">
    <div class="f-grid">
      <div class="f-brand">
        <img src="assets/logo-light.png" alt="Fixore IT Global Services" width="400" height="193" loading="lazy">
        <p>IT, network and desktop support for enterprises, delivered on-site and remotely across APAC, EMEA, LATAM and North America.</p>
      </div>
      <div class="f-col">
        <h4>Company</h4>
        <ul>
          <li><a href="index.html">Home</a></li>
          <li><a href="about.html">About Us</a></li>
          <li><a href="portfolio.html">Portfolio</a></li>
          <li><a href="contact.html">Contact</a></li>
        </ul>
      </div>
      <div class="f-col">
        <h4>Services</h4>
        <ul>
{svc_links}
        </ul>
      </div>
      <div class="f-col">
        <h4>Get in touch</h4>
        <ul>
          <li><a href="mailto:support@fixoreit.com">support@fixoreit.com</a></li>
          <li><a href="mailto:WeCare@fixoreit.com">WeCare@fixoreit.com</a></li>
          <li><a href="tel:+420608095096">+420 608 095 096</a></li>
          <li class="addr"><b>London HQ</b>71–75 Shelton Street, Covent Garden, London, UK</li>
        </ul>
      </div>
    </div>
    <div class="f-bottom">
      <span>© <span class="yr">2026</span> Fixore IT Global Services. All rights reserved.</span>
      <span class="regions"><span>APAC</span><span>EMEA</span><span>LATAM</span><span>North America</span></span>
    </div>
  </div>
</footer>
<script src="assets/site.js"></script>
</body>
</html>
'''

def page_hero(crumb, h1, p, img='server-room'):
    return f'''
<main>
<section class="page-hero"{bg(img,'lg')}>
  <div class="wrap">
    <div class="crumbs fade"><a href="index.html">Home</a>{ic('chev','2.2')}<span>{crumb}</span></div>
    <h1 class="fade d1">{h1}</h1>
    <p class="fade d1">{p}</p>
  </div>
</section>
'''

def sec_head(kicker, title, sub='', link=None, center=False, dark=False):
    k = f'<span class="kicker{"" if dark else " dk"}">{kicker}</span>'
    if center:
        return f'''    <div class="sec-head center rv">
      {k}
      <h2 class="title">{title}</h2>
      {f'<p class="sub">{sub}</p>' if sub else ''}
    </div>'''
    lk = f'<a href="{link[0]}" class="link-arrow">{link[1]} {ic("arrow","2.4")}</a>' if link else ''
    return f'''    <div class="sec-head">
      <div class="rv">{k}<h2 class="title">{title}</h2></div>
      <div class="rv">{f'<p class="sub">{sub}</p>' if sub else ''}{f'<div style="margin-top:20px">{lk}</div>' if lk else ''}</div>
    </div>'''

def svc_cards():
    out = []
    for i, s in enumerate(SERVICES):
        wide = ' wide' if i >= 3 else ''
        tags = ''.join(f'<span>{t}</span>' for t in s['tags'])
        out.append(f'''      <a href="services.html#{s["id"]}" class="svc-card{wide} rv">
        <div class="svc-img"{bg(s["img"])}><span class="no">0{i+1}</span></div>
        <div class="svc-lower">
          <div class="icn">{ic(s["icon"])}</div>
          <div class="svc-text"><h3>{s["name"]}</h3><p>{s["short"]}</p></div>
        </div>
        <span class="svc-arrow" aria-hidden="true"><i class="ln"></i><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M9 5l7 7-7 7"/></svg></span>
      </a>''')
    return '\n'.join(out)

def case_cards():
    out = []
    for c in CASES:
        res = ''.join(f'<li>{ic("check","2")}{r}</li>' for r in c['results'])
        out.append(f'''      <a href="portfolio.html#{c["id"]}" class="case rv">
        <div class="case-top"{bg(c["img"])}>
          <div class="meta"><span>{c["country"]}</span><span class="sla">{c["sla"]}</span></div>
          <h3>{c["client"]}</h3>
          <p>{c["service"]}</p>
        </div>
        <div class="case-body">
          <h4>Results</h4>
          <ul class="results">{res}</ul>
        </div>
      </a>''')
    return '\n'.join(out)

# ------------------------------------------------------------------ HOME
def home():
    org = json.dumps({
        "@context": "https://schema.org", "@type": "Organization", "name": "Fixore IT Global Services",
        "url": DOMAIN, "logo": DOMAIN + "/assets/logo.png",
        "email": "official@fixoreit.com", "telephone": "+420 608 095 096",
        "address": {"@type": "PostalAddress", "streetAddress": "71-75 Shelton Street, Covent Garden", "addressLocality": "London", "addressCountry": "GB"},
        "areaServed": ["APAC", "EMEA", "LATAM", "North America"]
    })
    names = ''.join(f'<span>{n}</span>' for n in CLIENTS)
    hubs = ''.join(f'''
          <div class="hub{' hq' if h['hq'] else ''}"><span class="dot"></span><div><strong>{h['city']}</strong><small>{h['role']}</small></div><time data-tz="{h['tz']}"></time></div>''' for h in HUBS)
    feats = [
        ('globe', 'Global reach, local hands', '3,000+ engineers across our own hubs and a vetted partner network, close to wherever your sites are.'),
        ('clock', 'SLA-driven delivery', 'Same-business-day and next-business-day options, with every job tracked against the agreed service level.'),
        ('user', 'One point of contact', 'One team coordinates your work in every country, so you never chase multiple suppliers.'),
        ('star', 'Highly rated engineers', 'Our engineers hold a 4.8/5 average rating, and we brief every engineer before they arrive on site.'),
        ('support', '24/7 support desk', 'Raise remote or on-site requests at any hour and get a response from people who know your setup.'),
        ('shield', 'Secure & compliant', 'Documented processes and data-security standards for every site visit and every device we handle.'),
    ]
    why_cards = '\n'.join(f'''          <div class="wx-slot"><div class="wx-card" tabindex="0"><div class="wx-t"><span class="wx-n">0{k+1}</span><h3>{t}</h3><i class="wx-plus" aria-hidden="true"></i></div><div class="wx-more"><div><p>{d}</p></div></div></div></div>''' for k, (i, t, d) in enumerate(feats))
    why_html = '\n'.join(f'''        <div class="why-item rv"><div class="icn">{ic(i)}</div><div><h3>{t}</h3><p>{d}</p></div></div>''' for i, t, d in feats)
    steps = [
        ('Share your brief', 'Tell us the scope, sites and service level. We confirm requirements, access and timings.'),
        ('Match & dispatch', 'We assign a vetted engineer near your site and brief them before they arrive.'),
        ('Deliver on site', 'The work is carried out to your instructions, with updates to your team as it happens.'),
        ('Report & close', 'You receive completion notes and sign-off, ready for your records and billing.'),
    ]
    picons = ['file', 'pin', 'cog', 'tick']
    steps_html = '\n'.join(f'''      <div class="pcard pc{i+1}"><div class="pc-top"><span class="pc-n">0{i+1}</span><span class="pc-ic">{ic(picons[i])}</span></div><h3>{t}</h3><p>{d}</p></div>''' for i, (t, d) in enumerate(steps))
    return head('Fixore IT Global Services | Global IT Field Services & Infrastructure Support',
                'Fixore IT Global Services delivers on-site and remote IT, network and desktop support for enterprises across APAC, EMEA, LATAM and North America.',
                'index.html', f'<script type="application/ld+json">{org}</script>\n') + header('index.html') + f'''
<main>
<!-- ================= HERO ================= -->
<section class="hero intro">
  <video id="hero-video" autoplay muted loop playsinline preload="auto" poster="hero-poster.jpg" aria-hidden="true">
    <source src="hero-bg.mp4" type="video/mp4">
  </video>
  <div class="shade"></div>
  <div class="container">
    <div class="hero-copy">
      <span class="kicker lr">Enterprise IT Infrastructure</span>
      <h1 class="type-h1 lr" aria-label="Infrastructure that keeps your business powered.">
        <span class="ghost" aria-hidden="true">Infrastructure that keeps your business<br><span>connected.</span></span>
        <span class="typed" aria-hidden="true"><span class="t-base"></span><br><span class="t-word"></span><i class="caret"></i></span>
      </h1>
      <p class="lead lr">Secure, scalable systems backed by worldwide expertise — delivering mission-critical IT infrastructure across APAC, EMEA, LATAM and North America.</p>
      <div class="hero-acts lr">
        <a href="contact.html#form" class="start">Start your project {ARROW}</a>
        <a href="services.html" class="btn btn-ghost">Explore services</a>
      </div>
    </div>
  </div>
  <div class="hero-stats">
    <div class="wrap hs-grid lr">
      <div class="hs"><b><span data-count="3000">3,000</span><i>+</i></b><span class="lbl">Engineers worldwide</span></div>
      <div class="hs"><b><span data-count="20">20</span><i>+</i></b><span class="lbl">Countries with active clients</span></div>
      <div class="hs"><b><span data-count="4.8">4.8</span><i>/5</i></b><span class="lbl">Average engineer rating</span></div>
      <div class="hs"><b><span data-count="10">10</span><i>k+</i></b><span class="lbl">Completed projects</span></div>
    </div>
  </div>
</section>

<div class="over">
<!-- ================= PHOTO STRIP ================= -->
<section class="gallery" aria-label="Our work in the field">
  <div class="wrap gal-grid">
    <a href="services.html#deployment" class="gal rv">
      <span class="gal-photo" aria-hidden="true"{bg('tech-server')}></span>
      <span class="gal-cover" aria-hidden="true"></span>
      <span class="gal-cap"><b>On-site engineering</b><span class="sub">Installs, break-fix and smart hands</span><span class="xtra"><span class="xin"><span class="desc">Vetted field engineers for installs, repairs and smart-hands work, dispatched same or next business day.</span><span class="go">Explore service {ic('arrow','2.4')}</span></span></span></span>
    </a>
    <a href="services.html#infrastructure" class="gal rv">
      <span class="gal-photo" aria-hidden="true"{bg('server-room')}></span>
      <span class="gal-cover" aria-hidden="true"></span>
      <span class="gal-cap"><b>Data centre support</b><span class="sub">Rack, stack, cabling and migrations</span><span class="xtra"><span class="xin"><span class="desc">Rack and stack, structured cabling, migrations and decommissioning, completed with minimal downtime.</span><span class="go">Explore service {ic('arrow','2.4')}</span></span></span></span>
    </a>
    <a href="services.html#infrastructure" class="gal rv">
      <span class="gal-photo" aria-hidden="true"{bg('fiber-switch')}></span>
      <span class="gal-cover" aria-hidden="true"></span>
      <span class="gal-cap"><b>Network infrastructure</b><span class="sub">Switching, fibre and structured cabling</span><span class="xtra"><span class="xin"><span class="desc">Switching, routing, fibre and structured cabling, designed and installed to your standards.</span><span class="go">Explore service {ic('arrow','2.4')}</span></span></span></span>
    </a>
    <a href="services.html#support" class="gal rv">
      <span class="gal-photo" aria-hidden="true"{bg('support-headset')}></span>
      <span class="gal-cover" aria-hidden="true"></span>
      <span class="gal-cap"><b>24/7 support desk</b><span class="sub">Remote help whenever you need it</span><span class="xtra"><span class="xin"><span class="desc">Raise remote or on-site requests at any hour and get help from people who know your setup.</span><span class="go">Explore service {ic('arrow','2.4')}</span></span></span></span>
    </a>
  </div>
</section>

<!-- ================= WHO WE ARE ================= -->
<section class="who">
  <video class="who-video" muted loop playsinline preload="metadata" poster="assets/world-poster.jpg" aria-hidden="true" tabindex="-1" disablepictureinpicture>
    <source src="world-bg.mp4" type="video/mp4">
  </video>
  <div class="who-shade"></div>
  <div class="wrap who-inner">
    <span class="kicker wfade">Who we are</span>
    <h2 class="title wtype" data-speed="34">One accountable partner for IT work <em>wherever you operate.</em></h2>
    <p class="sub wtype" data-speed="7">Fixore IT Global Services delivers IT, network and desktop support to enterprises worldwide. We were founded to make technology simpler for businesses, and from our London headquarters we coordinate on-site and remote work across four regions.</p>
    <p class="sub wtype" data-speed="7">Our hubs in Europe and Asia work alongside a vetted network of field engineers. You get local hands on the ground, with one point of contact and one standard of delivery.</p>
    <ul class="checks wfade">
      <li>{ic('check','2')}On-site &amp; remote support</li>
      <li>{ic('check','2')}Same &amp; next business day SLAs</li>
      <li>{ic('check','2')}Vetted, rated engineers</li>
      <li>{ic('check','2')}Single point of contact</li>
    </ul>
    <a href="about.html" class="btn btn-white wfade">More about us {ARROW}</a>
  </div>
</section>

<!-- ================= SERVICES ================= -->
<section class="sec soft">
  <div class="wrap">
{sec_head('What we do', 'Services that cover <em>the full IT lifecycle.</em>', 'From the first deployment to final disposal, our engineers handle the hands-on work so your team can focus on the business.', ('services.html', 'Explore all services'))}
    <div class="svc-grid">
{svc_cards()}
    </div>
  </div>
</section>

<!-- ================= PROCESS ================= -->
<section class="sec dark proc-sec">
  <video class="proc-video" muted loop playsinline autoplay preload="metadata" poster="assets/process-poster.jpg" aria-hidden="true"><source src="process-bg.mp4" type="video/mp4"></video>
  <div class="proc-shade"></div>
  <div class="wrap">
{sec_head('How it works', 'From request to resolution, <em>one standard every time.</em>', 'Whether it’s one urgent visit or a rollout across dozens of sites, every job follows the same four steps.', dark=True)}
    <div class="proc-flow">
      <svg class="proc-lines" aria-hidden="true"><path class="trk"/><path class="run"/><circle class="head" r="5"/></svg>
{steps_html}
    </div>
  </div>
</section>

<!-- ================= WHY US ================= -->
<section class="sec soft why3">
  <div class="wrap">
    <div class="wx">
      <div class="wx-bg"{bg('presentation','lg')} role="img" aria-label="IT team meeting reviewing service performance"></div>
      <span class="wx-dim" aria-hidden="true"></span>
      <div class="wx-in">
        <div class="wx-head">
          <span class="kicker">Why Fixore IT</span>
          <h2 class="title">Built for <em>enterprise IT teams.</em></h2>
          <p class="sub">We work as an extension of your IT department: briefed, accountable and measured on the service levels you set.</p>
        </div>
        <div class="wx-cards">
{why_cards}
        </div>
      </div>
    </div>
  </div>
</section>
{quick_cta()}
</div>
</main>
''' + footer()

# ------------------------------------------------------------------ ABOUT
exec(open('gen/about_parts.py').read())

def about():
    d = about_prep()
    return head('About Us | Fixore IT Global Services',
                'Fixore IT Global Services is headquartered in London with an office in Dubai. Learn about our story, our offices and the teams behind our service.',
                'about.html') + header('about.html') + f'''
<main>
<!-- ================= HERO: two cities ================= -->
<section class="ab-hero" aria-label="Our offices in London and Dubai">
  <div class="abh-city abh-lon"><div class="abh-img"{bg('london','lg')} role="img" aria-label="Big Ben and Westminster Bridge in London at dusk"><video class="abh-vid" muted loop playsinline autoplay preload="auto" poster="assets/ab-london-poster.jpg" aria-hidden="true"><source src="ab-london.mp4" type="video/mp4"></video></div>
    <div class="abh-meta"><span class="abh-tag">Headquarters</span><h2>London</h2><p>United Kingdom</p><span class="abh-clock" data-tz="Europe/London">--:--:--</span></div></div>
  <div class="abh-city abh-dxb"><div class="abh-img"{bg('dubai','lg')} role="img" aria-label="Burj Khalifa and the Dubai skyline at dusk"><video class="abh-vid" muted loop playsinline autoplay preload="auto" poster="assets/ab-dubai-poster.jpg" aria-hidden="true"><source src="ab-dubai.mp4" type="video/mp4"></video></div>
    <div class="abh-meta"><span class="abh-tag new">Middle East office</span><h2>Dubai</h2><p>United Arab Emirates</p><span class="abh-clock" data-tz="Asia/Dubai">--:--:--</span></div></div>
  <svg class="abh-seam" viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true"><line class="sd" pathLength="100" x1="58" y1="0" x2="42" y2="100"/><line class="sm" pathLength="100" x1="0" y1="52" x2="100" y2="40"/></svg>
  <div class="abh-center">
    <div class="crumbs"><a href="index.html">Home</a>{ic('chev','2.2')}<span>About Us</span></div>
    <span class="kicker">About Fixore IT</span>
    <h1><span class="ln"><span>Two cities.</span></span><span class="ln"><span><em>One standard.</em></span></span></h1>
    <p>An IT, network and desktop support company with offices in London and Dubai, and a vetted engineer network wherever our clients need us.</p>
  </div>
  <a href="#route" class="abh-cue" aria-label="Scroll to our offices"><span></span></a>
</section>

{about_story()}
<!-- ================= ROUTE: London -> Dubai (scroll story) ================= -->
<section class="route" id="route" aria-label="From London to Dubai">
  <div class="rt-sticky">
    <div class="rt-bg rt-bg-lon"{bg('london2','lg')}></div>
    <div class="rt-bg rt-bg-dxb"{bg('dubai2','lg')}></div>
    <span class="rt-shade"></span>
    <div class="wrap rt-stage">
      <div class="rt-map">
        <div class="rt-map-head"><span>Our offices</span><span class="rt-steps"><b class="on">01 London</b><i></i><b>02 Dubai</b></span></div>
        <div class="rt-canvas">
          <img src="assets/route-dots.svg" alt="" aria-hidden="true">
          <svg viewBox="0 0 1000 580" aria-hidden="true">
            <defs><linearGradient id="rtg" x1="0" x2="1"><stop offset="0" stop-color="#7fb2ff"/><stop offset="1" stop-color="#ffd37a"/></linearGradient></defs>
            <path class="rt-track" d="M248.7 144.9 Q 560 40 802.7 408"/>
            <path class="rt-line" d="M248.7 144.9 Q 560 40 802.7 408"/>
            <g class="rt-pin lon" transform="translate(248.7 144.9)"><circle class="pulse" r="10"/><circle r="6"/></g>
            <g class="rt-pin dxb" transform="translate(802.7 408)"><circle class="pulse" r="10"/><circle r="6"/></g>
            <text x="248.7" y="118" text-anchor="middle">LONDON</text>
            <text x="802.7" y="445" text-anchor="middle">DUBAI</text>
            <g class="rt-plane"><path d="M-13 0 L9 -2.6 L14 0 L9 2.6 Z M-2 0 L-8 -11 L-4 -11 L5 -1 Z M-2 0 L-8 11 L-4 11 L5 1 Z M-12 0 L-15 -5 L-13 -5 L-9 -1 Z M-12 0 L-15 5 L-13 5 L-9 1 Z"/></g>
          </svg>
          <div class="rt-geo" role="application" aria-label="Interactive map of our London and Dubai offices. Drag to pan, use the buttons to zoom."></div>
          <div class="rt-zoom" aria-label="Map controls"><button type="button" data-z="in" aria-label="Zoom in">+</button><button type="button" data-z="out" aria-label="Zoom out">&minus;</button><button type="button" data-z="lon" class="zc">London</button><button type="button" data-z="dxb" class="zc">Dubai</button><button type="button" data-z="fit" aria-label="Show both offices"><svg viewBox="0 0 24 24"><path d="M4 9V4h5M20 9V4h-5M4 15v5h5M20 15v5h-5"/></svg></button></div>
        </div>
        <div class="rt-facts"><div><b>≈ 5,500 km</b><span>between our offices</span></div><div><b class="rt-diff">+4 h</b><span>Dubai ahead of London</span></div><div><b>1</b><span>service standard in every city</span></div></div>
      </div>
      <div class="rt-panels">
        <article class="rt-panel p-lon">
          <span class="rt-tag">Headquarters · Since day one</span>
          <h2>London</h2>
          <p>Where Fixore IT began. Our headquarters in Covent Garden coordinates delivery for clients across the UK and Europe.</p>
          <ul><li>{ic('pin')}71–75 Shelton Street, Covent Garden, London, UK</li><li>{ic('clock')}<span class="rt-time" data-tz="Europe/London">--:--</span> local time</li></ul>
        </article>
        <article class="rt-panel p-dxb">
          <span class="rt-tag gold">Middle East office</span>
          <h2>Dubai</h2>
          <p>Our Dubai office keeps Fixore IT close to clients in the UAE and across the Middle East, with the same people-first service our London clients rely on.</p>
          <ul><li>{ic('pin')}Dubai, United Arab Emirates</li><li>{ic('clock')}<span class="rt-time" data-tz="Asia/Dubai">--:--</span> local time</li></ul>
        </article>
      </div>
    </div>
  </div>
</section>

{about_rest(d)}
</main>
''' + footer()

# ------------------------------------------------------------------ SERVICES
exec(open('gen/services_new.py').read())

# ------------------------------------------------------------------ PORTFOLIO
def portfolio():
    studies = []
    for c in CASES:
        outs = ''.join(f'<div class="outcome">{ic("check","2")}<p>{r}</p></div>' for r in c['results'])
        studies.append(f'''    <article class="study rv" id="{c["id"]}" data-c="{c["cats"]}">
      <div class="study-side"{bg(c["img"],'lg')}>
        <span class="cat">{c["service"]}</span>
        <h2>{c["client"]}</h2>
        <p>{c["summary"]}</p>
        <div class="facts">
          <div><small>Location</small><strong>{c["country"]}</strong></div>
          <div><small>Service level</small><strong>{c["sla"]}</strong></div>
          <div><small>Sector</small><strong>Retail</strong></div>
          <div><small>Delivery</small><strong>On-site</strong></div>
        </div>
      </div>
      <div class="study-main">
        <div class="blk"><h3>The brief</h3><p>{c["brief"]}</p></div>
        <div class="blk"><h3>What we delivered</h3><p>{c["did"]}</p></div>
        <div class="blk"><h3>Results</h3><div class="outcomes">{outs}</div></div>
      </div>
    </article>''')
    inds = [
        ('cart', 'Retail', 'Store, office and back-office IT for multi-site retail brands across Europe.'),
        ('antenna', 'Networking & telecoms', 'Network installs, upgrades and fault response for connected operations.'),
        ('server', 'Data centres & servers', 'Server installation, maintenance, backup and recovery support.'),
        ('cloud', 'Technology & digital infrastructure', 'Hands-on support for cloud, digital transformation and IT operations teams.'),
    ]
    ind_html = '\n'.join(f'      <div class="ind rv"><div class="icn">{ic(i)}</div><h3>{t}</h3><p>{d}</p></div>' for i, t, d in inds)
    wall = ''.join(f'<span>{n}</span>' for n in CLIENTS) + '<a href="contact.html#form" style="display:grid;place-items:center;background:#0b1730;color:#fff;font-weight:700;font-size:15px;min-height:96px;padding:16px;text-align:center">Your company next? →</a>'
    return head('Portfolio | Fixore IT Global Services',
                'Case studies from Fixore IT Global Services: IT dispatch, support and network projects for JD Sports, Ralph Lauren and Nike across Europe.',
                'portfolio.html') + header('portfolio.html') + page_hero('Portfolio', 'Results delivered on site, <em>on time.</em>',
                'Recent projects for global retail brands across Europe, each delivered to an agreed same-day or next-business-day service level.', 'server-rack') + f'''
<section class="sec">
  <div class="wrap">
    <div class="filters rv" role="group" aria-label="Filter case studies">
      <button type="button" class="on" data-f="all" aria-pressed="true">All projects</button>
      <button type="button" data-f="dispatch" aria-pressed="false">IT dispatch</button>
      <button type="button" data-f="support" aria-pressed="false">Support</button>
      <button type="button" data-f="network" aria-pressed="false">Network</button>
    </div>
{chr(10).join(studies)}
  </div>
</section>

<section class="sec soft">
  <div class="wrap">
{sec_head('Industries', 'Where our engineers <em>make a difference.</em>', 'We support organisations whose operations depend on IT working at every location.')}
    <div class="industries">
{ind_html}
    </div>
  </div>
</section>

<section class="sec">
  <div class="wrap">
{sec_head('Clients', 'Trusted by <em>global brands.</em>', center=True)}
    <div class="wall rv">{wall}</div>
  </div>
</section>
{cta('Have a project like these?', 'Tell us where and when. We’ll match the right engineers and agree the service level before any work begins.')}
</main>
''' + footer()

exec(open('gen/portfolio_new.py').read())

# ------------------------------------------------------------------ CONTACT
def contact():
    items = [
        ('mailto:support@fixoreit.com', 'support', 'Technical support', 'support@fixoreit.com'),
        ('mailto:WeCare@fixoreit.com', 'mail', 'General enquiries', 'WeCare@fixoreit.com'),
        ('mailto:official@fixoreit.com', 'building', 'Business & partnerships', 'official@fixoreit.com'),
        ('tel:+420608095096', 'phone', 'Phone', '+420 608 095 096'),
        ('https://wa.me/48730953744', 'chat', 'WhatsApp', '+48 730 953 744'),
    ]
    c_html = '\n'.join(f'''        <a class="c-item" href="{h}"{' target="_blank" rel="noopener"' if h.startswith('http') else ''}><div class="icn">{ic(i)}</div><div><small>{l}</small><strong>{v}</strong></div></a>''' for h, i, l, v in items)
    svc_opts = ''.join(f'<option>{s["name"]}</option>' for s in SERVICES)
    offices = [
        ('Europe headquarters', 'London', '71–75 Shelton Street, Covent Garden, London, United Kingdom', 'Europe/London'),
        ('Middle East office', 'Dubai', 'Dubai, United Arab Emirates.', 'Asia/Dubai'),
        ('Central Asia office', 'Uzbekistan', 'Obi-Hayot, Namangan, Uzbekistan', 'Asia/Tashkent'),
        ('Asia-Pacific hub', 'Philippines', 'Supporting clients and engineers across Asia-Pacific.', 'Asia/Manila'),
        ('South Asia center', 'Pakistan', 'Supporting delivery and operations across South Asia.', 'Asia/Karachi'),
    ]
    off_html = '\n'.join(f'      <div class="office rv"><span class="role">{r}</span><h3>{c}</h3><p>{a}</p><time data-tz="{tz}"></time></div>' for r, c, a, tz in offices)
    topics = ['New project', 'Support request', 'Partnership', 'Join as an engineer']
    seg = ''.join(f'<input type="radio" name="topic" id="t{i}" value="{t}"{" checked" if i == 0 else ""}><label for="t{i}">{t}</label>' for i, t in enumerate(topics))
    return head('Contact | Fixore IT Global Services',
                'Contact Fixore IT Global Services for a quote or support. Email support@fixoreit.com or WeCare@fixoreit.com, or visit our London office.',
                'contact.html') + header('contact.html') + page_hero('Contact', 'Let’s talk about <em>your next project.</em>',
                'Tell us what you need and where. Our team reads every enquiry, and urgent support requests go straight to the support desk.', 'support-headset') + f'''
<section class="sec" id="form">
  <div class="wrap contact-grid">
    <div class="rv" id="details">
      <span class="kicker dk">Get in touch</span>
      <h2 class="title" style="margin-bottom:30px">Reach the right <em>team, fast.</em></h2>
      <div class="c-list">
{c_html}
      </div>
    </div>
    <div class="form rv">
      <form id="quote-form" novalidate>
        <h2>Request a quote</h2>
        <p class="intro">Share a few details and we’ll get back to you with next steps.</p>
        <div class="field"><label>I’m contacting you about</label><div class="seg">{seg}</div></div>
        <div class="row">
          <div class="field"><label for="f-name">Full name <b>*</b></label><input id="f-name" name="name" autocomplete="name" required></div>
          <div class="field"><label for="f-email">Work email <b>*</b></label><input id="f-email" name="email" type="email" autocomplete="email" required></div>
        </div>
        <div class="row">
          <div class="field"><label for="f-phone">Phone</label><input id="f-phone" name="phone" type="tel" autocomplete="tel"></div>
          <div class="field"><label for="f-company">Company</label><input id="f-company" name="company" autocomplete="organization"></div>
        </div>
        <div class="row">
          <div class="field"><label for="f-service">Service</label><select id="f-service" name="service"><option>Not sure yet</option>{svc_opts}</select></div>
          <div class="field"><label for="f-sla">Service level</label><select id="f-sla" name="sla"><option>Not sure yet</option><option>Same business day</option><option>Next business day</option><option>Scheduled project</option></select></div>
        </div>
        <div class="field"><label for="f-loc">Site location(s)</label><input id="f-loc" name="location" placeholder="City, country"></div>
        <div class="field"><label for="f-msg">Message <b>*</b></label><textarea id="f-msg" name="message" required maxlength="2000" placeholder="Tell us about the scope, timings and anything else we should know"></textarea></div>
        <button class="btn btn-blue" type="submit">Send message {ARROW}</button>
        <p class="fine">We only use your details to respond to your enquiry.</p>
      </form>
      <div class="sent" role="status">
        <div class="icn">{ic('tick','2.4')}</div>
        <h3>Thanks, <span class="sent-name">there</span>!</h3>
        <p>Your message has been received. Our team will be in touch shortly. For urgent issues, email <a href="mailto:support@fixoreit.com" style="color:var(--accent);font-weight:700">support@fixoreit.com</a>.</p>
        <button type="button" class="btn btn-line send-again" style="margin-top:22px;width:auto">Send another message</button>
      </div>
    </div>
  </div>
</section>

<section class="sec soft" id="offices">
  <div class="wrap">
{sec_head('Our offices', 'Where to <em>find us.</em>', 'Our hubs coordinate work across four regions, and our partner network covers the countries in between.')}
    <div class="offices">
{off_html}
    </div>
  </div>
</section>
</main>
''' + footer()

exec(open('gen/contact_new.py').read())

if __name__ == '__main__':
    for name, fn in [('index.html', home), ('about.html', about), ('services.html', services), ('portfolio.html', portfolio), ('contact.html', contact)]:
        open(f'{OUT}/{name}', 'w').write(fn())
        print('wrote', name)
