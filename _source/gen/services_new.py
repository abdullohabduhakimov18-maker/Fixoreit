SV_ACC = [('#2d6bff', '#7fb2ff'), ('#0ea5c6', '#67e8f9'), ('#7c5cff', '#b9a8ff'), ('#f59e0b', '#fcd34d'), ('#16a34a', '#86efac')]

def sv_widget(k):
    if k == 0:
        rows = ''.join(f'<li><span>Site 0{j+1}</span><i style="--w:{w}%;--dl:{j*.35}s"></i><b>{w}%</b></li>' for j, w in enumerate([100, 86, 64, 38]))
        return f'<div class="sw w-deploy"><div class="sw-h"><span class="sw-live"></span>Rollout tracker<small>4 sites</small></div><ul>{rows}</ul></div>'
    if k == 1:
        units = ''.join(f'<li><span>U{j+1:02d}</span><em></em>{"".join(f"<i style=--d:{(j*3+q)%7*.23:.2f}s></i>" for q in range(3))}</li>' for j in range(6))
        return f'<div class="sw w-rack"><div class="sw-h"><span class="sw-live"></span>Rack 01<small>Configured</small></div><ul>{units}</ul><div class="sw-link"><span>Uplink</span><b><i></i></b></div></div>'
    if k == 2:
        steps = ''.join(f'<li style="--n:{j}"><span></span><b>{t}</b></li>' for j, t in enumerate(['Request logged', 'Engineer assigned', 'On site', 'Resolved']))
        return f'<div class="sw w-ticket"><div class="sw-h"><span class="sw-live"></span>Support request<small>Priority</small></div><ol>{steps}</ol></div>'
    if k == 3:
        items = ''.join(f'<li style="--n:{j}"><span>{ic("tick","3")}</span>{t}</li>' for j, t in enumerate(['Install', 'Move', 'Add', 'Change']))
        return f'<div class="sw w-imac"><div class="sw-h"><span class="sw-live"></span>Work order<small>IMAC</small></div><ul>{items}</ul></div>'
    stages = ''.join(f'<span class="st s{j}">{t}</span>' for j, t in enumerate(['Collect', 'Wipe', 'Reuse', 'Recycle']))
    return f'<div class="sw w-life"><div class="sw-h"><span class="sw-live"></span>Asset lifecycle<small>Tracked</small></div><div class="lf"><svg viewBox="0 0 120 120"><circle cx="60" cy="60" r="46"/><circle class="arc" cx="60" cy="60" r="46" pathLength="100"/></svg><i class="lf-dot"></i>{stages}<b>{ic("assets","1.8")}</b></div></div>'

def services():
    n = len(SERVICES)
    deck = '\n'.join(f'''        <a href="#{s["id"]}" class="svh-card" style="--i:{i};--ac:{SV_ACC[i][0]}"><span class="svh-img"{bg(s["img"])}></span><span class="svh-n">0{i+1}</span><b>{s["name"]}</b></a>''' for i, s in enumerate(SERVICES))
    index = ''.join(f'<a href="#{s["id"]}" style="--ac:{SV_ACC[i][0]}"><b>0{i+1}</b><span>{s["name"]}</span></a>' for i, s in enumerate(SERVICES))
    cards = []
    for i, s in enumerate(SERVICES):
        a1, a2 = SV_ACC[i]
        incl = ''.join(f'<li>{ic("tick","2.6")}{x}</li>' for x in s['incl'])
        tags = ''.join(f'<span>{t}</span>' for t in s['tags'])
        cards.append(f'''      <article class="scard" id="{s["id"]}" style="--i:{i};--ac:{a1};--ac2:{a2}">
        <div class="sc-inner">
          <div class="sc-copy">
            <div class="sc-top"><span class="sc-ic">{ic(s["icon"],"1.8")}</span><span class="sc-count"><b>0{i+1}</b> / 0{n}</span></div>
            <h2>{s["name"]}</h2>
            <p class="sc-long">{s["long"]}</p>
            <p class="sc-short">{s["short"]}</p>
            <span class="sc-lbl">What’s included</span>
            <ul class="sc-incl">{incl}</ul>
            <div class="sc-foot"><a href="contact.html?service={s['name'].replace(' ','+').replace('&','%26')}#form" class="sc-btn">Request this service {ARROW}</a><div class="sc-tags">{tags}</div></div>
          </div>
          <div class="sc-vis"{bg(s["img"],"lg")}>
            <span class="sc-vshade"></span>
            <span class="sc-big" aria-hidden="true">0{i+1}</span>
{sv_widget(i)}
          </div>
        </div>
        <span class="sc-dim" aria-hidden="true"></span>
      </article>''')
    faqs = [
        ('Which countries do you cover?', 'We support clients worldwide. Our own offices and hubs are in London, Dubai, the Philippines, Uzbekistan and Pakistan. In other countries we deliver through our vetted partner network, so you still get one point of contact and one standard of service.'),
        ('How quickly can an engineer be on site?', 'It depends on the service level you choose and the location. We offer same-business-day dispatch for urgent work and next-business-day as our standard. Share your site address and timing, and we’ll confirm what’s possible.'),
        ('Is your support available 24/7?', 'Yes. Our support desk takes remote and on-site requests around the clock, so issues can be logged and triaged at any hour.'),
        ('Can your engineers work under our instructions?', 'Yes. Our engineers can act as smart hands for your remote IT team, following your instructions and procedures on site while your team stays in control.'),
        ('How do you handle devices that store data?', 'For asset removal, reuse and disposal we follow data security and environmental standards, and track equipment from collection to its final outcome.'),
        ('How do we get a quote?', 'Send us your scope, sites and preferred service level through the contact form. We’ll reply with a delivery plan and a quote.'),
    ]
    faq_html = '\n'.join(f'''      <details class="fq rv"{" open" if i == 0 else ""}><summary><span class="fq-n">0{i+1}</span><span class="fq-q">{q}</span><i></i></summary><div class="fq-a"><p>{a}</p></div></details>''' for i, (q, a) in enumerate(faqs))
    return head('Services | Fixore IT Global Services',
                'IT deployment, infrastructure build, end-user and network support, IMAC and asset lifecycle services, delivered on-site and remotely worldwide.',
                'services.html') + header('services.html') + f'''
<main>
<!-- ================= HERO ================= -->
<section class="sv-hero">
  <canvas class="svh-net" aria-hidden="true"></canvas>
  <span class="svh-hint" aria-hidden="true"><i></i>Move, drag or click the network</span>
  <span class="svh-shade" aria-hidden="true"></span>
  <div class="wrap sv-hero-in">
    <div class="svh-copy">
      <div class="crumbs"><a href="index.html">Home</a>{ic('chev','2.2')}<span>Services</span></div>
      <span class="kicker">Our services</span>
      <h1><span class="ln"><span>Five services.</span></span><span class="ln"><span><em>One accountable team.</em></span></span></h1>
      <p>Deployment, infrastructure, support, maintenance and asset lifecycle, delivered on-site and remotely to the service levels you set.</p>
      <div class="svh-acts"><a href="#stack" class="btn btn-white">Explore the services {ARROW}</a><a href="contact.html#form" class="btn btn-ghost">Request a quote</a></div>
      <div class="svh-meta"><span><b>24/7</b> support desk</span><span><b>SBD · NBD</b> dispatch</span><span><b>3,000+</b> engineers</span></div>
    </div>
  </div>
</section>

<nav class="sv-index" aria-label="Jump to a service"><div class="wrap"><div class="svi">{index}</div></div></nav>

<!-- ================= STACK ================= -->
<section class="sstack" id="stack">
  <div class="wrap">
    <div class="ss-head">
      <span class="kicker dk">What we do</span>
      <h2 class="title">Everything your sites need, <em>from rollout to recycling.</em></h2>
    </div>
    <div class="ss-list">
{chr(10).join(cards)}
    </div>
  </div>
</section>

<!-- ================= SERVICE LEVELS ================= -->
<section class="sl3" id="models">
  <video class="sl3-video" muted loop playsinline autoplay preload="metadata" poster="assets/levels-poster.jpg" aria-hidden="true"><source src="levels-bg.mp4" type="video/mp4"></video>
  <span class="sl3-shade" aria-hidden="true"></span>
  <div class="wrap">
    <div class="sl3-head">
      <div><span class="kicker">Service levels</span><h2 class="title">Response times that <em>fit the job.</em></h2></div>
      <p>Choose the level of urgency for each request. We dispatch through our own hubs and a vetted partner network, so coverage doesn’t depend on having an office in every country.</p>
    </div>
    <div class="sl3-grid">
      <article class="slc t0">
        <div class="slc-top"><span class="slc-ic">{ic('bolt','1.8')}</span><span class="slc-tag">Urgent</span></div>
        <h3>Same business day</h3>
        <p>For work where every hour counts: a failed device, a store that can’t trade, a network that’s down.</p>
        <ul><li>{ic('tick','2.6')}Failed devices and outages</li><li>{ic('tick','2.6')}Sites that can’t operate</li><li>{ic('tick','2.6')}Critical network faults</li></ul>
      </article>
      <article class="slc t1 feat">
        <span class="slc-badge">Our standard</span>
        <div class="slc-top"><span class="slc-ic">{ic('clock','1.8')}</span><span class="slc-tag">Standard</span></div>
        <h3>Next business day</h3>
        <p>Planned visits and ad-hoc support, with an engineer briefed and on site the next working day.</p>
        <ul><li>{ic('tick','2.6')}Planned visits and IMAC work</li><li>{ic('tick','2.6')}Ad-hoc support requests</li><li>{ic('tick','2.6')}Hardware replacements</li></ul>
      </article>
      <article class="slc t2">
        <div class="slc-top"><span class="slc-ic">{ic('deploy','1.8')}</span><span class="slc-tag">Planned</span></div>
        <h3>Scheduled projects</h3>
        <p>Deployments, relocations and multi-site programmes, planned around your calendar and coordinated across countries.</p>
        <ul><li>{ic('tick','2.6')}Rollouts and refreshes</li><li>{ic('tick','2.6')}Office moves and relocations</li><li>{ic('tick','2.6')}Multi-site programmes</li></ul>
      </article>
    </div>
    <div class="sl3-note"><span>{ic('chat','1.8')}Not sure which level you need? Tell us about the job and we’ll recommend one.</span><a href="contact.html#form">Ask our team {ARROW}</a></div>
  </div>
</section>

<!-- ================= FAQ ================= -->
<section class="sec soft" id="faq">
  <div class="wrap fq-wrap">
    <div class="fq-side">
      <span class="kicker dk">FAQ</span>
      <h2 class="title">Questions we <em>hear most often.</em></h2>
      <p class="sub">Can’t find what you’re looking for? Send us your question and our team will get back to you.</p>
      <a href="contact.html#form" class="btn btn-blue">Ask a question {ARROW}</a>
    </div>
    <div class="fq-list">
{faq_html}
    </div>
  </div>
</section>

<!-- ================= CLOSING ================= -->
<section class="sv-cta">
  <video class="svc-video" muted loop playsinline autoplay preload="metadata" poster="assets/services-cta-poster.jpg" aria-hidden="true"><source src="services-cta.mp4" type="video/mp4"></video>
  <span class="svc-shade" aria-hidden="true"></span>
  <div class="wrap svc-in">
    <span class="kicker">Not sure where to start?</span>
    <h2><span class="ln"><span>Tell us the problem.</span></span><span class="ln"><span><em>We’ll find the right service.</em></span></span></h2>
    <p>Describe the issue or the project and we’ll recommend the right approach, whether that’s a single visit or a full rollout.</p>
    <div class="svc-acts"><a href="contact.html#form" class="btn btn-white">Request a quote {ARROW}</a><a href="mailto:support@fixoreit.com" class="btn btn-ghost">{ic('mail')} support@fixoreit.com</a></div>
  </div>
</section>
</main>
''' + footer()

