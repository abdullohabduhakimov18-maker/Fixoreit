import json
_hp = json.load(open('gen/hubpos.json'))

def about_prep():
    values = [
        ('shield', 'Reliability', 'We show up when we say we will and finish the job to the agreed standard, on every site and every visit.'),
        ('target', 'Accountability', 'One team owns your request from the first message to the final sign-off. No hand-offs, no finger-pointing.'),
        ('bolt', 'Speed', 'Same-day and next-business-day delivery, because every hour of downtime costs your business money.'),
        ('eye', 'Transparency', 'Clear updates while the work happens, clear reports when it’s done, and no surprises on scope or cost.'),
        ('layers', 'Expertise', 'Every engineer is briefed and prepared for the specific job before they arrive on site.'),
        ('handshake', 'Partnership', 'We work as an extension of your IT team, not as just another supplier on the list.'),
    ]
    nodes = '\n'.join(f'''        <button class="vo-node{' on' if k==0 else ''}" type="button" style="--a:{k*60}deg" data-i="{k}" aria-label="{t}"><span class="vo-ic">{ic(i)}</span><b>{t}</b></button>''' for k, (i, t, d) in enumerate(values))
    cores = '\n'.join(f'''        <div class="vo-c{' on' if k==0 else ''}" data-i="{k}"><span class="vo-num">0{k+1}<i>/06</i></span><h3>{t}</h3><p>{d}</p></div>''' for k, (i, t, d) in enumerate(values))

    # map
    hp = _hp['hubs']; vh = _hp['vh']
    lx, ly = hp['London']
    arcs, pins, items, cards = [], [], [], []
    for k, h in enumerate(HUBS):
        x, y = hp[h['city']]
        if k:
            mx, my = (lx + x) / 2, (ly + y) / 2
            d = ((x - lx) ** 2 + (y - ly) ** 2) ** .5
            arcs.append(f'<path class="gm-arc" data-i="{k}" d="M{lx} {ly} Q{mx:.1f} {my - d * .28:.1f} {x} {y}"/>')
        gold = ' gold' if h.get('new') else ''
        pins.append(f'<g class="gm-pin{gold}{" on" if k==0 else ""}" data-i="{k}" transform="translate({x} {y})"><circle class="pulse" r="9"/><circle class="ring" r="13"/><circle class="dot" r="5.5"/></g>')
        items.append(f'''<button type="button" class="gm-item{' on' if k==0 else ''}{gold}" data-i="{k}" data-x="{x/10:.2f}" data-y="{y/vh*100:.2f}"><span class="gm-dot"></span><span class="gm-name"><b>{h['city']}</b><small>{h['role']}</small></span><span class="gm-t" data-tz="{h['tz']}"></span></button>''')
        cards.append(f'''<div class="gm-info{' on' if k==0 else ''}" data-i="{k}"><span class="gm-role">{h['role']}</span><h3>{h['city']}</h3><p>{h['text']}</p><span class="gm-local"><span class="gm-live"></span><span class="gm-lt" data-tz="{h['tz']}">--:--</span> local time</span></div>''')

    depts = [
        ('support', 'Support', 'support-headset', 'The first voice our clients hear.', 'Our support desk takes every request, remote or on-site, at any hour, and stays with it until it’s resolved.', ['24/7 technical help', 'Helpdesk & ticketing', 'Remote & on-site support']),
        ('cog', 'Operations', 'server-room', 'Turning requests into finished jobs.', 'Operations schedules the work, matches the right engineer to every site and keeps each job on track against its service level.', ['Day-to-day service delivery', 'Systems & vendor coordination', 'Service quality']),
        ('infra', 'Technical Team', 'tech-server', 'The experts behind every visit.', 'Our technical leads scope the work, brief engineers before they arrive and step in on complex projects.', ['Consultancy & on-site advice', 'Engineer preparation', 'IT project execution']),
        ('coins', 'Finance', 'presentation', 'Clear numbers, no surprises.', 'Finance keeps quotes, invoices and reporting simple, accurate and matched to the work delivered.', ['Billing & invoicing', 'Budgets & reporting', 'UK accounting standards']),
        ('file', 'Administration', 'office-team', 'Everything above board.', 'Administration handles the contracts, compliance and registrations that keep every engagement running smoothly.', ['HR & contracts', 'Policies & compliance', 'Registrations & certifications']),
    ]
    tabs = '\n'.join(f'''        <button type="button" class="tm-tab{' on' if k==0 else ''}" role="tab" aria-selected="{'true' if k==0 else 'false'}" data-i="{k}"><span class="tm-ic">{ic(i)}</span><span class="tm-tt"><b>{t}</b><small>{tag}</small></span><span class="tm-bar"><i></i></span></button>''' for k, (i, t, img, tag, d, items_) in enumerate(depts))
    panels = '\n'.join(f'''        <div class="tm-panel{' on' if k==0 else ''}" data-i="{k}" role="tabpanel">
          <div class="tm-img"{bg(img,'lg')}></div><span class="tm-shade"></span>
          <div class="tm-body"><span class="tm-k">Department 0{k+1}</span><h3>{t}</h3><p>{d}</p><ul>{''.join(f'<li>{ic("check")}{x}</li>' for x in items_)}</ul></div>
        </div>''' for k, (i, t, img, tag, d, items_) in enumerate(depts))
    return dict(nodes=nodes, cores=cores, arcs='\n          '.join(arcs), pins='\n          '.join(pins),
                items='\n        '.join(items), cards='\n        '.join(cards), vh=vh, tabs=tabs, panels=panels)

def about_story():
    return f'''
<!-- ================= STORY ================= -->
<section class="ab-story">
  <div class="wrap">
    <span class="kicker dk">Our story</span>
    <p class="st-statement">We started with a simple idea: enterprise IT work should be easy to request, reliably delivered and clearly reported, <em>wherever it happens.</em> Today that idea runs from our offices in London and Dubai, and a vetted network of engineers in between.</p>
    <div class="st-grid">
      <div class="st-collage">
        <div class="stc stc1" data-speed="-0.06"{bg('office-team','lg')} role="img" aria-label="The Fixore IT team in the office"></div>
        <div class="stc stc2" data-speed="0.10"{bg('presentation','md')} role="img" aria-label="A team meeting reviewing service performance"></div>
        <div class="stc stc3" data-speed="0.18"{bg('support-headset','md')} role="img" aria-label="A support desk agent helping a client"></div>
        <div class="st-route" data-speed="0.04"><span class="sr-dot"></span><b>London</b><span class="sr-line"><i></i></span><b>Dubai</b><span class="sr-dot gold"></span></div>
      </div>
      <div class="st-copy">
        <h2 class="title">London and Dubai. <em>One way of working.</em></h2>
        <p class="sub">Fixore IT Global Services grew out of the IT industry with one goal: to make technology simpler for the businesses that depend on it. From London we coordinate on-site and remote IT work for enterprise clients, backed by a vetted partner network.</p>
        <p class="sub">Our Dubai office puts a team on the ground in the Gulf, close to clients across the UAE and the wider Middle East, working to the same playbook and the same service levels as London.</p>
        <div class="st-kpis">
          <div class="st-kpi rv"><b><span data-count="105">105</span>+</b><span>Team members</span><i style="--w:72%"></i></div>
          <div class="st-kpi rv"><b><span data-count="10">10</span>k+</b><span>Completed projects</span><i style="--w:94%"></i></div>
          <div class="st-kpi rv"><b><span data-count="850">850</span>+</b><span>Client reviews</span><i style="--w:86%"></i></div>
          <div class="st-kpi rv"><b><span data-count="15">15</span>+</b><span>Awards</span><i style="--w:58%"></i></div>
        </div>
      </div>
    </div>
  </div>
</section>
<div class="ab-marquee" aria-hidden="true"><div class="mq-track">{''.join(f'<span>{w}</span><i></i>' for w in ['Reliability','Accountability','Speed','Transparency','Expertise','Partnership']*2)}</div></div>
'''

def about_rest(d):
    return f'''
<!-- ================= MISSION / VISION / PROMISE ================= -->
<section class="sec mv2" id="mission">
  <div class="wrap">
{sec_head('Mission & vision', 'What drives <em>everything we do.</em>', 'Three commitments sit behind every ticket we take and every engineer we send.', center=True)}
    <div class="mvx">
      <article class="mvp on" tabindex="0" data-i="0">
        <div class="mvp-bg"{bg('server-room','lg')}></div><span class="mvp-shade"></span>
        <span class="mvp-v">Mission</span>
        <div class="mvp-body"><span class="mvp-k"><b>01</b> Our mission</span><h3>Meet every IT need, <em>every time.</em></h3><p>To consistently meet our clients’ IT needs and be a top performer in the global market, known for expertise, reliability and customer satisfaction.</p></div>
      </article>
      <article class="mvp" tabindex="0" data-i="1">
        <div class="mvp-bg" style="background-image:url(assets/world-poster.jpg)"></div><span class="mvp-shade"></span>
        <span class="mvp-v">Vision</span>
        <div class="mvp-body"><span class="mvp-k"><b>02</b> Our vision</span><h3>The first call, <em>anywhere in the world.</em></h3><p>To be the leading IT service provider worldwide: the partner enterprises call first when IT work needs doing, wherever their sites are.</p></div>
      </article>
      <article class="mvp" tabindex="0" data-i="2">
        <div class="mvp-bg"{bg('patch-panel','lg')}></div><span class="mvp-shade"></span>
        <span class="mvp-v">Promise</span>
        <div class="mvp-body"><span class="mvp-k"><b>03</b> Our promise</span><h3>One partner, <em>one standard.</em></h3><p>One accountable team for IT work wherever you operate, with the same service levels in London, in Dubai and on every site in between.</p></div>
      </article>
    </div>
  </div>
</section>

<!-- ================= VALUES ORBIT ================= -->
<section class="sec soft vals2">
  <div class="wrap vo-wrap">
    <div class="vo-left">
      <span class="kicker dk">What we stand for</span>
      <h2 class="title">Six standards behind <em>every visit.</em></h2>
      <p class="sub">The principles our people work by, with clients, partners and each other. Pick one to see what it means in practice.</p>
      <div class="vo-ctrl"><button type="button" class="vo-prev" aria-label="Previous value">{ic('chev','2.2')}</button><span class="vo-count"><b>01</b> / 06</span><button type="button" class="vo-next" aria-label="Next value">{ic('chev','2.2')}</button></div>
    </div>
    <div class="vo-orbit">
      <svg class="vo-ring" viewBox="0 0 600 600" aria-hidden="true">
        <circle class="r0" cx="300" cy="300" r="290"/><circle class="r1" cx="300" cy="300" r="232"/><circle class="r2" cx="300" cy="300" r="165"/>
        <circle class="prog" cx="300" cy="300" r="232" pathLength="100" transform="rotate(-90 300 300)"/>
      </svg>
      <div class="vo-nodes">
{d['nodes']}
      </div>
      <div class="vo-core">
{d['cores']}
      </div>
    </div>
  </div>
</section>

<!-- ================= TEAMS ================= -->
<section class="sec teams2" id="teams">
  <div class="wrap">
{sec_head('Our teams', 'The people who keep <em>your service running.</em>', 'Five departments work together on every engagement, from the first ticket to the final invoice.')}
    <div class="tm">
      <div class="tm-tabs" role="tablist">
{d['tabs']}
      </div>
      <div class="tm-stage">
{d['panels']}
        <div class="tm-nav" aria-label="Browse departments">
          <button type="button" class="tm-prev" aria-label="Previous department"><svg viewBox="0 0 24 24"><path d="M15 5l-7 7 7 7"/></svg></button>
          <span class="tm-count"><b>01</b> / 0{len(d['depts']) if 'depts' in d else 5}</span>
          <button type="button" class="tm-play" aria-label="Pause auto-play"><svg class="i-pause" viewBox="0 0 24 24"><path d="M9 5v14M15 5v14"/></svg><svg class="i-play" viewBox="0 0 24 24"><path d="M8 5l11 7-11 7z"/></svg></button>
          <button type="button" class="tm-next" aria-label="Next department"><svg viewBox="0 0 24 24"><path d="M9 5l7 7-7 7"/></svg></button>
        </div>
      </div>
    </div>
  </div>
</section>

<!-- ================= CLOSING ================= -->
<section class="ab-cta">
  <video class="abc-video" muted loop playsinline autoplay preload="metadata" poster="assets/about-cta-poster.jpg" aria-hidden="true"><source src="about-cta.mp4" type="video/mp4"></video>
  <span class="abc-shade" aria-hidden="true"></span>
  <div class="wrap abc-in">
    <span class="kicker">Let’s talk</span>
    <h2><span class="ln"><span>Wherever you operate,</span></span><span class="ln"><span><em>we’re one call away.</em></span></span></h2>
    <p>Tell us what you need and where. We’ll show you how we’d deliver it and what it would cost.</p>
    <div class="abc-acts"><a href="contact.html#form" class="btn btn-white">Request a quote {ARROW}</a><a href="tel:+420608095096" class="btn btn-ghost">{ic('phone')} +420 608 095 096</a></div>
    <div class="abc-cities"><span><i></i>London <b data-tz="Europe/London" class="abc-t">--:--</b></span><span><i class="gold"></i>Dubai <b data-tz="Asia/Dubai" class="abc-t">--:--</b></span></div>
  </div>
</section>
'''
