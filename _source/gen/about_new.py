def about():
    values = [
        ('shield', 'Reliability', 'We show up when we say we will and finish the job to the agreed standard.'),
        ('target', 'Accountability', 'One team owns your request from first message to final sign-off.'),
        ('bolt', 'Speed', 'Same-day and next-business-day delivery, because downtime costs money.'),
        ('eye', 'Transparency', 'Clear updates, clear reporting and no surprises on scope or cost.'),
        ('layers', 'Expertise', 'Engineers briefed and prepared for the specific work before every visit.'),
        ('handshake', 'Partnership', 'We work as an extension of your IT team, not just another supplier.'),
    ]
    vals = '\n'.join(f'      <div class="vcard rv"><span class="vc-n">0{k+1}</span><div class="icn">{ic(i)}</div><h3>{t}</h3><p>{d}</p></div>' for k, (i, t, d) in enumerate(values))
    hubs = '\n'.join(f'''      <div class="hub-card rv{' hub-new' if h.get('new') else ''}"><span class="role">{h['role']}</span>{'<span class="hub-badge">New</span>' if h.get('new') else ''}<h3>{h['city']}</h3><p>{h['text']}</p><time data-tz="{h['tz']}"></time></div>''' for h in HUBS)
    depts = [
        ('support', 'Support', ['24/7 technical help', 'Helpdesk & ticketing', 'Remote & on-site support']),
        ('cog', 'Operations', ['Day-to-day service delivery', 'Systems & vendor coordination', 'Service quality']),
        ('coins', 'Finance', ['Billing & invoicing', 'Budgets & reporting', 'UK accounting standards']),
        ('infra', 'Technical Team', ['Consultancy & on-site advice', 'Engineer preparation', 'IT project execution']),
        ('file', 'Administration', ['HR & contracts', 'Policies & compliance', 'Registrations & certifications']),
    ]
    dept_html = '\n'.join(f'''      <div class="dept rv"><div class="icn">{ic(i)}</div><h3>{t}</h3><ul>{''.join(f'<li>{x}</li>' for x in items)}</ul></div>''' for i, t, items in depts)
    return head('About Us | Fixore IT Global Services',
                'Fixore IT Global Services is headquartered in London and has recently opened an office in Dubai. Learn about our story, our offices and the teams behind our service.',
                'about.html') + header('about.html') + f'''
<main>
<!-- ================= HERO: two cities ================= -->
<section class="ab-hero" aria-label="Our offices in London and Dubai">
  <div class="abh-city abh-lon"><div class="abh-img"{bg('london','lg')} role="img" aria-label="Big Ben and Westminster Bridge in London at dusk"></div>
    <div class="abh-meta"><span class="abh-tag">Headquarters</span><h2>London</h2><p>United Kingdom</p><span class="abh-clock" data-tz="Europe/London">--:--:--</span></div></div>
  <div class="abh-city abh-dxb"><div class="abh-img"{bg('dubai','lg')} role="img" aria-label="Burj Khalifa and the Dubai skyline at dusk"></div>
    <div class="abh-meta"><span class="abh-tag new">New office</span><h2>Dubai</h2><p>United Arab Emirates</p><span class="abh-clock" data-tz="Asia/Dubai">--:--:--</span></div></div>
  <svg class="abh-seam" viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true"><line x1="58" y1="0" x2="42" y2="100"/></svg>
  <div class="abh-center">
    <div class="crumbs"><a href="index.html">Home</a>{ic('chev','2.2')}<span>About Us</span></div>
    <span class="kicker">About Fixore IT</span>
    <h1><span class="ln"><span>Two cities.</span></span><span class="ln"><span><em>One standard.</em></span></span></h1>
    <p>An IT, network and desktop support company headquartered in London, now with a new office in Dubai, and a vetted engineer network wherever our clients need us.</p>
  </div>
  <a href="#route" class="abh-cue" aria-label="Scroll to our offices"><span></span></a>
</section>

<!-- ================= STORY ================= -->
<section class="sec">
  <div class="wrap split">
    <div class="rv">
      <span class="kicker dk">Our story</span>
      <h2 class="title">Born in London. <em>Growing into Dubai.</em></h2>
      <p class="sub" style="margin-top:22px">Fixore IT Global Services grew out of the IT industry with one goal: to make technology simpler for the businesses that depend on it. From our London headquarters we coordinate on-site and remote IT work for enterprise clients, backed by a vetted partner network.</p>
      <p class="sub">Our new Dubai office is the next step: a team on the ground in the Gulf, closer to clients across the UAE and the wider Middle East, working to the same playbook and the same service levels as London.</p>
    </div>
    <div class="story-media rv">
      <div class="story-photo"{bg('office-team','lg')} role="img" aria-label="The Fixore IT team working in the office"></div>
      <div class="kpis">
      <div class="kpi"><b><span data-count="105">105</span><i>+</i></b><span class="lbl">Team members</span></div>
      <div class="kpi"><b><span data-count="10">10</span><i>k+</i></b><span class="lbl">Completed projects</span></div>
      <div class="kpi"><b><span data-count="850">850</span><i>+</i></b><span class="lbl">Client reviews</span></div>
      <div class="kpi"><b><span data-count="15">15</span><i>+</i></b><span class="lbl">Awards</span></div>
      </div>
    </div>
  </div>
</section>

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
        </div>
        <div class="rt-facts"><div><b>≈ 5,500 km</b><span>between our offices</span></div><div><b class="rt-diff">+4 h</b><span>Dubai ahead of London</span></div><div><b>2</b><span>offices, one service standard</span></div></div>
      </div>
      <div class="rt-panels">
        <article class="rt-panel p-lon">
          <span class="rt-tag">Headquarters · Since day one</span>
          <h2>London</h2>
          <p>Where Fixore IT began. Our headquarters in Covent Garden coordinates delivery for clients across the UK and Europe.</p>
          <ul><li>{ic('pin')}71–75 Shelton Street, Covent Garden, London, UK</li><li>{ic('clock')}<span class="rt-time" data-tz="Europe/London">--:--</span> local time</li></ul>
        </article>
        <article class="rt-panel p-dxb">
          <span class="rt-tag gold">New office · Middle East</span>
          <h2>Dubai</h2>
          <p>Our newest office brings Fixore IT closer to clients in the UAE and across the Middle East, with the same people-first service our London clients rely on.</p>
          <ul><li>{ic('pin')}Dubai, United Arab Emirates</li><li>{ic('clock')}<span class="rt-time" data-tz="Asia/Dubai">--:--</span> local time</li></ul>
        </article>
      </div>
    </div>
  </div>
</section>

<section class="sec soft" id="mission">
  <div class="wrap">
{sec_head('Mission & vision', 'What drives <em>everything we do.</em>', center=True)}
    <div class="mv">
      <div class="mv-card dk rv"><div class="icn">{ic('target')}</div><h3>Our mission</h3><p>To consistently meet our clients’ IT needs and be a top performer in the global market, known for expertise, reliability and customer satisfaction.</p></div>
      <div class="mv-card rv"><div class="icn">{ic('eye')}</div><h3>Our vision</h3><p>To be the leading IT service provider worldwide: the first partner enterprises call when IT work needs doing anywhere.</p></div>
    </div>
  </div>
</section>

<section class="sec">
  <div class="wrap">
{sec_head('What we stand for', 'The standards behind <em>every visit.</em>', 'Six principles guide how we work with clients, partners and each other, in London, in Dubai and on every site in between.')}
    <div class="vgrid">
{vals}
    </div>
  </div>
</section>

<section class="sec dark" id="hubs">
  <div class="wrap">
{sec_head('Global presence', 'Our offices and hubs, <em>one standard of delivery.</em>', 'Our own offices coordinate the work. Our vetted partner network delivers it locally, in countries where we don’t have an office.', dark=True)}
    <div class="hub-cards">
{hubs}
    </div>
  </div>
</section>

<section class="sec soft" id="teams">
  <div class="wrap">
{sec_head('Our teams', 'The people who keep <em>your service running.</em>', 'Five departments work together on every engagement, from the first ticket to the final invoice.')}
    <div class="dept-grid">
{dept_html}
    </div>
  </div>
</section>
{cta('Ready to work with a team that owns the outcome?', 'Tell us what you need and where. We’ll show you how we’d deliver it and what it would cost.')}
</main>
''' + footer()

