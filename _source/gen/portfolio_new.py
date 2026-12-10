# Portfolio v2: dispatch board hero, isometric case files, industries panels, client spotlight, ticket builder
exec(open('gen/iso.py').read())

PF = [
    dict(id='jd-sports', no='01', flag='de', tz='Europe/Berlin', ac='#2f6bff', scene=scene_office, sla_s='NBD', ph=[('pf-jd-1','A bright, empty open-plan office ready for setup'),('pf-jd-2','An IT engineer building and testing a workstation'),('pf-jd-3','Finished workstations with dual monitors, ready for staff')],
         board=['JD SPORTS', 'GERMANY', 'OFFICE SETUP', 'NBD', 'CLOSED'], stamp='Next business day'),
    dict(id='ralph-lauren', no='02', flag='fr', tz='Europe/Paris', ac='#7c5cff', scene=scene_printer, sla_s='NBD', ph=[('pf-rl-1','A staff member using an office printer'),('pf-rl-2','A technician servicing a printer toner unit'),('pf-rl-3','Colleagues working at a computer after support was completed')],
         board=['RALPH LAUREN', 'FRANCE', 'IT SUPPORT', 'NBD', 'CLOSED'], stamp='Next business day'),
    dict(id='nike', no='03', flag='pl', tz='Europe/Warsaw', ac='#0ea5c6', scene=scene_network, sla_s='SBD', ph=[('pf-nk-1','A sportswear store wall of trainers'),('pf-nk-2','An engineer patching network cables into a switch'),('pf-nk-3','Network switch with every port lit and connected')],
         board=['NIKE', 'POLAND', 'NETWORK SETUP', 'SAME DAY', 'SLA MET'], stamp='SLA met · same day'),
]
BOARD_COLS = [('Client', 12), ('Location', 8), ('Service', 13), ('SLA', 8), ('Status', 7)]


def uniq_ids(svg_str, sid):
    for k in ('scrGrad', 'sky', 'soft'):
        svg_str = svg_str.replace(f'id="{k}"', f'id="{k}{sid}"').replace(f'url(#{k})', f'url(#{k}{sid})')
    return svg_str


def portfolio():
    import json
    cases = {c['id']: c for c in CASES}
    # ---------- board
    rows = []
    for p in PF:
        c = cases[p['id']]
        label = f'{c["client"]}, {c["country"]}, {c["service"]}, {c["sla"]}, closed'
        rows.append(f'''        <a class="fb-row" href="#{p['id']}" data-cells='{json.dumps(p['board'])}' aria-label="{label}. Open the case file"><span class="fb-no">{p['no']}</span></a>''')
    rows.append('''        <a class="fb-row fb-you" href="#ticket" data-cells='["YOUR COMPANY","ANYWHERE","ANY SERVICE","SBD/NBD","OPEN"]' aria-label="Your company, next on the board. Open a ticket"><span class="fb-no">04</span></a>''')
    cls = ['fb-cli', 'fb-loc', 'fb-svc', 'fb-sla', 'fb-st']
    cols = ''.join(f'<span class="fb-h {c}" style="--n:{n}">{t}</span>' for c, (t, n) in zip(cls, BOARD_COLS))

    # ---------- case files
    arts = []
    for k, p in enumerate(PF):
        c = cases[p['id']]
        outs = ''.join(f'<li style="--k:{j}">{ic("check","2.4")}<span>{r}</span></li>' for j, r in enumerate(c['results']))
        caps = ('The brief', 'On site', 'Closed')
        art = ''.join(f'<figure class="cv-ph{" on" if j == 0 else ""}" data-s="{j + 1}"><img src="assets/img/{n}-lg.jpg" srcset="assets/img/{n}-md.jpg 900w, assets/img/{n}-lg.jpg 1600w" sizes="(max-width:1000px) 100vw, 640px" alt="{a}" loading="lazy" decoding="async"><figcaption><i>0{j + 1}</i>{caps[j]}</figcaption></figure>' for j, (n, a) in enumerate(p['ph']))
        arts.append(f'''  <article class="pfc" id="{p['id']}" style="--ac:{p['ac']}" data-c="{c['cats']}">
    <div class="case-vis">
      <div class="cv-card">
        <div class="cv-head"><span class="cv-no">Case {p['no']}</span><span class="cv-place"><i class="flag flag-{p['flag']}" aria-hidden="true"></i>{c['country']}</span><span class="cv-clock">{ic('clock')}<b class="cv-t" data-tz="{p['tz']}">--:--</b> local</span></div>
        <div class="cv-art">{art}
          <div class="cv-stamp" aria-hidden="true"><b>Closed</b><small>{p['stamp']}</small></div>
        </div>
        <div class="cv-foot">
          <div class="cv-ring"><svg viewBox="0 0 44 44" aria-hidden="true"><circle cx="22" cy="22" r="18"/><circle class="pr" cx="22" cy="22" r="18" pathLength="1"/></svg><b>{p['sla_s']}</b></div>
          <div class="cv-sla"><small>Service level</small><strong>{c['sla']}</strong></div>
          <ol class="cv-steps" aria-hidden="true"><li>Brief</li><li>Delivered</li><li>Results</li></ol>
        </div>
      </div>
    </div>
    <div class="case-steps">
      <div class="cs-intro">
        <span class="cs-cat">{c['service']}</span>
        <h2>{c['client']}</h2>
        <p>{c['summary']}</p>
        <div class="cs-chips"><span>Retail</span><span>On-site</span><span>{c['sla']}</span></div>
      </div>
      <div class="cs-step" data-step="1"><span class="cs-k"><i>01</i>The brief</span><p>{c['brief']}</p></div>
      <div class="cs-step" data-step="2"><span class="cs-k"><i>02</i>What we delivered</span><p>{c['did']}</p></div>
      <div class="cs-step" data-step="3"><span class="cs-k"><i>03</i>Results</span><ul class="cs-res">{outs}</ul></div>
    </div>
  </article>''')

    # ---------- industries
    inds = [
        ('cart', 'Retail', 'Store, office and back-office IT for multi-site retail brands across Europe.', 'retail', 'ix-retail'),
        ('antenna', 'Networking & telecoms', 'Network installs, upgrades and fault response for connected operations.', 'net', 'ix-net'),
        ('server', 'Data centres & servers', 'Server installation, maintenance, backup and recovery support.', 'dc', 'ix-dc'),
        ('cloud', 'Technology & digital infrastructure', 'Hands-on support for cloud, digital transformation and IT operations teams.', 'tech', 'ix-tech'),
    ]
    def motif(kind):
        if kind == 'retail':
            bars = ''.join(f'<rect x="{20 + i * 9}" y="40" width="{(2, 4, 1, 3, 2, 5, 1, 2, 4, 1, 3, 2, 1, 4, 2, 3, 1, 5, 2, 1, 3, 2)[i]}" height="120"/>' for i in range(22))
            return f'<svg viewBox="0 0 240 200" aria-hidden="true"><g class="m-bars">{bars}</g><rect class="m-scan" x="10" y="98" width="220" height="3" rx="1.5"/></svg>'
        if kind == 'net':
            return '<svg viewBox="0 0 240 200" aria-hidden="true"><circle class="m-dot" cx="120" cy="150" r="7"/>' + ''.join(f'<path class="m-arc" style="--k:{k}" d="M{120 - r} 150 A{r} {r} 0 0 1 {120 + r} 150"/>' for k, r in enumerate((30, 58, 86, 114))) + '</svg>'
        if kind == 'dc':
            return '<svg viewBox="0 0 240 200" aria-hidden="true">' + ''.join(
                f'<rect class="m-u" x="40" y="{24 + r * 26}" width="160" height="18" rx="3"/>' + ''.join(f'<circle class="m-led" style="--d:{(r * 3 + j * 7) % 11 * 170}ms" cx="{150 + j * 12}" cy="{33 + r * 26}" r="3"/>' for j in range(4)) for r in range(6)) + '</svg>'
        nodes = [(50, 60), (120, 40), (190, 70), (80, 130), (160, 140), (120, 95)]
        links = [(0, 1), (1, 2), (0, 5), (1, 5), (2, 5), (3, 5), (4, 5), (3, 4), (0, 3), (2, 4)]
        return ('<svg viewBox="0 0 240 200" aria-hidden="true">' + ''.join(f'<line class="m-l" x1="{nodes[a][0]}" y1="{nodes[a][1]}" x2="{nodes[b][0]}" y2="{nodes[b][1]}"/>' for a, b in links) +
                ''.join(f'<circle class="m-pk" style="--k:{k}" r="3"><animateMotion dur="{2.4 + k * .4}s" repeatCount="indefinite" path="M{nodes[a][0]} {nodes[a][1]} L{nodes[b][0]} {nodes[b][1]}"/></circle>' for k, (a, b) in enumerate(links[:6])) +
                ''.join(f'<circle class="m-n" cx="{x}" cy="{y}" r="{9 if i == 5 else 6}"/>' for i, (x, y) in enumerate(nodes)) + '</svg>')
    ind_html = '\n'.join(f'''      <div class="ix-p{' on' if k == 0 else ''}" tabindex="0" data-k="{kind}">
        <img class="ix-img" src="assets/img/{im}-md.jpg" srcset="assets/img/{im}-md.jpg 900w, assets/img/{im}-lg.jpg 1600w" sizes="(max-width:900px) 100vw, 50vw" alt="" loading="lazy" decoding="async">
        <div class="ix-motif">{motif(kind)}</div>
        <span class="ix-n">0{k + 1}</span>
        <div class="ix-body"><div class="ix-ic">{ic(i)}</div><h3>{t}</h3><p>{d}</p></div>
      </div>''' for k, (i, t, d, kind, im) in enumerate(inds))

    # ---------- clients
    def row(names):
        s = ''.join(f'<span>{n}</span><i aria-hidden="true">✦</i>' for n in names)
        return s + s
    r1 = row(CLIENTS[:6]); r2 = row(CLIENTS[6:] + CLIENTS[:1])

    # ---------- ticket builder
    svc_chips = ''.join(f'<button type="button" class="tk-chip{" on" if k == 0 else ""}" data-v="{s["name"]}" aria-pressed="{"true" if k == 0 else "false"}">{s["name"]}</button>' for k, s in enumerate(SERVICES))
    sla_chips = ''.join(f'<button type="button" class="tk-chip{" on" if k == 1 else ""}" data-v="{v}" aria-pressed="{"true" if k == 1 else "false"}">{v}</button>' for k, v in enumerate(['Same business day', 'Next business day', 'Scheduled project']))

    return head('Portfolio | Fixore IT Global Services',
                'Case studies from Fixore IT Global Services: IT dispatch, support and network projects for JD Sports, Ralph Lauren and Nike across Europe.',
                'portfolio.html',
                '<link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@700;800&display=swap" rel="stylesheet">') + header('portfolio.html') + f'''
<main>
<!-- ================= HERO: dispatch board ================= -->
<section class="pf-hero">
  <video class="pfh-video" muted loop playsinline autoplay preload="auto" poster="assets/pf-hero-poster.jpg" aria-hidden="true"><source src="pf-hero.mp4" type="video/mp4"></video>
  <span class="pfh-shade" aria-hidden="true"></span>
  <span class="pfh-grid" aria-hidden="true"></span>
  <div class="wrap">
    <div class="pfh-top">
      <div>
        <div class="crumbs"><a href="index.html">Home</a>{ic('chev','2.2')}<span>Portfolio</span></div>
        <span class="kicker">Portfolio</span>
        <h1><span class="ln"><span>Results delivered</span></span><span class="ln"><span><em>on site, on time.</em></span></span></h1>
      </div>
      <p>Recent projects for global retail brands across Europe, each delivered to an agreed same-day or next-business-day service level.</p>
    </div>
  </div>
</section>

<!-- ================= CASE FILES ================= -->
<section class="pf-cases" id="cases">
  <div class="wrap">
{sec_head('Case files', 'Three jobs, <em>start to finish.</em>', 'Scroll through each case to follow the job from the first request to the moment it was closed.')}
{chr(10).join(arts)}
  </div>
</section>

<!-- ================= INDUSTRIES ================= -->
<section class="sec ix-sec">
  <div class="wrap">
{sec_head('Industries', 'Where our engineers <em>make a difference.</em>', 'We support organisations whose operations depend on IT working at every location.', dark=True)}
    <div class="ix">
{ind_html}
    </div>
  </div>
</section>

<!-- ================= CLIENTS ================= -->
<section class="cw" aria-label="Clients">
  <div class="wrap">{sec_head('Clients', 'Trusted by <em>global brands.</em>', center=True)}</div>
  <div class="cw-stage">
    <div class="cw-rows" aria-hidden="true"><div class="cw-row"><div class="cw-track">{r1}</div></div><div class="cw-row rev"><div class="cw-track">{r2}</div></div></div>
    <div class="cw-rows cw-fill" aria-hidden="true"><div class="cw-row"><div class="cw-track">{r1}</div></div><div class="cw-row rev"><div class="cw-track">{r2}</div></div></div>
    <p class="sr-only">Clients include {', '.join(CLIENTS)}.</p>
  </div>
</section>

<!-- ================= OPEN A TICKET ================= -->
<section class="tk" id="ticket">
  <div class="wrap tk-in">
    <div class="tk-form">
      <span class="kicker dk">Open a ticket</span>
      <h2>Your project, <em>next on the board.</em></h2>
      <p class="tk-sub">Pick a service, a service level and where you need us. Your ticket prints as you go, and we’ll carry it over to the request form.</p>
      <div class="tk-group"><span class="tk-l">Service</span><div class="tk-chips" data-f="service">{svc_chips}</div></div>
      <div class="tk-group"><span class="tk-l">Service level</span><div class="tk-chips" data-f="sla">{sla_chips}</div></div>
      <div class="tk-group"><label class="tk-l" for="tk-loc">Site location</label><input id="tk-loc" class="tk-input" placeholder="City, country" maxlength="60" autocomplete="off"></div>
      <div class="tk-acts"><a href="contact.html#form" class="btn btn-blue tk-send">Send to our dispatch team {ARROW}</a><a href="mailto:support@fixoreit.com" class="tk-mail">{ic('mail')}support@fixoreit.com</a></div>
    </div>
    <div class="tk-printer" aria-live="polite">
      <div class="tk-slot" aria-hidden="true"><span></span></div>
      <div class="tk-paper">
        <div class="tk-ticket">
          <div class="tk-h"><b>Fixore IT</b><span>Dispatch ticket</span></div>
          <div class="tk-ref"><small>Reference</small><b class="tk-no">FX-00000</b></div>
          <dl>
            <div><dt>Service</dt><dd data-o="service"></dd></div>
            <div><dt>Service level</dt><dd data-o="sla"></dd></div>
            <div><dt>Location</dt><dd data-o="loc">To be confirmed</dd></div>
            <div><dt>Status</dt><dd><span class="tk-open">Open</span></dd></div>
          </dl>
          <svg class="tk-bar" viewBox="0 0 240 46" preserveAspectRatio="none" aria-hidden="true"></svg>
          <p class="tk-foot">Preview only. Your reference is confirmed when we reply.</p>
        </div>
      </div>
    </div>
  </div>
</section>
</main>
''' + footer()
