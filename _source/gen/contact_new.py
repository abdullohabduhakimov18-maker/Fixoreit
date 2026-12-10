# Contact v2: real video hero, route cards, photo-backed details panel, on-site video band, city offices
def contact():
    items = [
        ('mailto:support@fixoreit.com', 'support', 'Technical support', 'support@fixoreit.com'),
        ('mailto:WeCare@fixoreit.com', 'mail', 'General enquiries', 'WeCare@fixoreit.com'),
        ('mailto:official@fixoreit.com', 'building', 'Business & partnerships', 'official@fixoreit.com'),
        ('tel:+420608095096', 'phone', 'Phone', '+420 608 095 096'),
        ('https://wa.me/48730953744', 'chat', 'WhatsApp', '+48 730 953 744'),
    ]
    c_html = '\n'.join(f'''          <a class="c-item" href="{h}"{' target="_blank" rel="noopener"' if h.startswith('http') else ''}><div class="icn">{ic(i)}</div><div><small>{l}</small><strong>{v}</strong></div></a>''' for h, i, l, v in items)
    svc_opts = ''.join(f'<option>{s["name"]}</option>' for s in SERVICES)
    topics = [('New project', 'briefcase', 'Rollouts, office setups, refreshes or a recurring service.'),
              ('Support request', 'support', 'Something isn’t working and you need an engineer.'),
              ('Partnership', 'building', 'You’re an IT company looking for a delivery partner.'),
              ('Join as an engineer', 'users', 'You’re a qualified engineer who wants to work with us.')]
    topic_tiles = ''.join(f'<input type="radio" name="topic" id="t{i}" value="{t}"><label class="rq-tile" for="t{i}"><span class="rq-ti">{ic(icn)}</span><b>{t}</b><small>{d}</small><i class="rq-tick">{ic('check','3')}</i></label>' for i, (t, icn, d) in enumerate(topics))
    svc_tiles = ''.join(f'<input type="checkbox" name="service" id="sv{i}" value="{sv["name"]}"><label class="rq-tile sm" for="sv{i}"><span class="rq-ti">{ic(sv["icon"])}</span><b>{sv["name"]}</b><i class="rq-tick">{ic('check','3')}</i></label>' for i, sv in enumerate(SERVICES))
    svc_tiles += f'<input type="checkbox" name="service" id="sv9" value="Not sure yet"><label class="rq-tile sm rq-unsure" for="sv9"><span class="rq-ti">{ic('help')}</span><b>Not sure yet</b><i class="rq-tick">{ic('check','3')}</i></label>'
    slas = [('Same business day', 'An engineer on site the same day'), ('Next business day', 'On site the next working day'), ('Scheduled project', 'Planned dates and a rollout plan'), ('Not sure yet', 'We’ll recommend the right level')]
    sla_cards = ''.join(f'<input type="radio" name="sla" id="sl{i}" value="{t}"{" checked" if i == 3 else ""}><label for="sl{i}"><b>{t}</b><small>{d}</small></label>' for i, (t, d) in enumerate(slas))
    seg_html = lambda name, opts, chk: ''.join(f'<input type="radio" name="{name}" id="{name}{i}" value="{o}"{" checked" if i == chk else ""}><label for="{name}{i}">{o}</label>' for i, o in enumerate(opts))
    count_seg = seg_html('sites', ['1 site', '2–5', '6–20', '20+', 'Not sure'], 0)
    when_seg = seg_html('when', ['As soon as possible', 'Within 2 weeks', 'Within a month', 'Flexible'], 3)
    pref_seg = seg_html('pref', ['Email', 'Phone'], 0)

    routes = [
        ('ct-support', 'A support agent with a headset working on a laptop', 'support', 'I need technical support',
         'Something isn’t working at one of your sites. Our support desk logs it, triages it and dispatches the right engineer.',
         'support@fixoreit.com', 1, 'Log a support request'),
        ('ct-project', 'Two business people shaking hands in a meeting room', 'briefcase', 'I’m planning a project',
         'Rollouts, office setups, refreshes or a recurring service. Tell us the scope and we’ll come back with a plan and a quote.',
         'WeCare@fixoreit.com', 0, 'Request a quote'),
        ('ct-field', 'Field engineers working on a telecoms mast with a laptop', 'users', 'Partner or join as an engineer',
         'IT companies looking for a delivery partner, and qualified engineers who want to work with us around the world.',
         'official@fixoreit.com', 2, 'Get in touch'),
    ]
    route_html = '\n'.join(f'''      <article class="rt rv" style="--d:{k * 110}ms">
        <div class="rt-media"><img src="assets/img/{img}-md.jpg" srcset="assets/img/{img}-md.jpg 900w, assets/img/{img}-lg.jpg 1600w" sizes="(max-width:900px) 100vw, 33vw" alt="{alt}" loading="lazy" decoding="async"><span class="rt-n">0{k + 1}</span></div>
        <div class="rt-body">
          <div class="rt-ic">{ic(icon)}</div>
          <h3>{title}</h3>
          <p>{desc}</p>
          <a class="rt-mail" href="mailto:{mail}">{ic('mail')}{mail}</a>
          <a class="rt-go" href="#form" data-topic="{topic}">{cta} {ARROW}</a>
        </div>
      </article>''' for k, (img, alt, icon, title, desc, mail, topic, cta) in enumerate(routes))

    offices = [
        ('Europe headquarters', 'London', 'United Kingdom', '71–75 Shelton Street, Covent Garden, London', 'Europe/London', 'city-london', 'The Shard and the London skyline'),
        ('Middle East office', 'Dubai', 'UAE', 'Dubai, United Arab Emirates', 'Asia/Dubai', 'city-dubai', 'Dubai Marina towers by day'),
        ('Central Asia office', 'Uzbekistan', 'Namangan', 'Obi-Hayot, Namangan, Uzbekistan', 'Asia/Tashkent', 'city-uz', 'A landmark building in Uzbekistan under a blue sky'),
        ('Asia-Pacific hub', 'Philippines', 'Manila', 'Supporting clients and engineers across Asia-Pacific.', 'Asia/Manila', 'city-manila', 'The Manila skyline at sunset'),
        ('South Asia center', 'Pakistan', 'Karachi', 'Supporting delivery and operations across South Asia.', 'Asia/Karachi', 'city-karachi', 'High-rise buildings in Karachi'),
    ]
    off_html = '\n'.join(f'''      <article class="oc{' oc-hq' if k == 0 else ''} rv" style="--d:{k * 80}ms">
        <img src="assets/img/{img}-md.jpg" srcset="assets/img/{img}-md.jpg 900w, assets/img/{img}-lg.jpg 1600w" sizes="(max-width:900px) 100vw, {'50vw' if k == 0 else '25vw'}" alt="{alt}" loading="lazy" decoding="async">
        <div class="oc-in">
          <span class="oc-role">{role}</span>
          <h3>{city}</h3>
          <p>{addr}</p>
          <div class="oc-foot"><span class="oc-clock">{ic('clock')}<b data-tz="{tz}" class="oc-t">--:--</b> local time</span><span class="oc-sub">{sub}</span></div>
        </div>
      </article>''' for k, (role, city, sub, addr, tz, img, alt) in enumerate(offices))

    steps = [
        ('inbox', 'We read every request', 'Your message reaches the right team: support, projects or partnerships.'),
        ('route', 'We scope it with you', 'We confirm locations, timings and the service level you need.'),
        ('users', 'The right engineer is matched', 'Operations assigns a vetted engineer for each site and briefs them.'),
        ('check', 'Work is delivered and closed', 'We keep you updated until the job is complete and signed off.'),
    ]
    step_html = '\n'.join(f'''        <li class="nx-s rv" style="--d:{k * 120}ms"><span class="nx-n">0{k + 1}</span><div class="nx-ic">{ic(i)}</div><h3>{t}</h3><p>{d}</p></li>''' for k, (i, t, d) in enumerate(steps))

    return head('Contact | Fixore IT Global Services',
                'Contact Fixore IT Global Services for a quote or support. Email support@fixoreit.com or WeCare@fixoreit.com, or visit our London office.',
                'contact.html') + header('contact.html') + f'''
<main>
<!-- ================= HERO ================= -->
<section class="ct-hero">
  <video class="cth-video" muted loop playsinline autoplay preload="auto" poster="assets/ct-hero-poster.jpg" aria-hidden="true"><source src="ct-hero.mp4" type="video/mp4"></video>
  <span class="cth-shade" aria-hidden="true"></span>
  <div class="wrap cth-in">
    <div class="crumbs"><a href="index.html">Home</a>{ic('chev','2.2')}<span>Contact</span></div>
    <span class="kicker">Contact</span>
    <h1><span class="ln"><span>Let’s talk about</span></span><span class="ln"><span><em>your next project.</em></span></span></h1>
    <p class="cth-sub">Tell us what you need and where. Our team reads every enquiry, and urgent support requests go straight to the support desk.</p>
    <div class="cth-acts">
      <a href="#form" class="btn btn-blue">Request a quote {ARROW}</a>
      <a href="mailto:support@fixoreit.com" class="cth-pill">{ic('support')}<span><small>Support desk</small>support@fixoreit.com</span></a>
      <a href="tel:+420608095096" class="cth-pill">{ic('phone')}<span><small>Call us</small>+420 608 095 096</span></a>
    </div>
  </div>
  <div class="cth-card" aria-hidden="true">
    <span class="cth-live"><i></i>Support desk</span>
    <b class="cth-t" data-tz="Europe/London">--:--</b>
    <small>London time</small>
  </div>
</section>

<!-- ================= ROUTES ================= -->
<section class="sec rts-sec">
  <div class="wrap">
{sec_head('How can we help?', 'Choose the right <em>route.</em>', 'Pick what fits and we’ll put you straight through to the people who handle it.')}
    <div class="rts">
{route_html}
    </div>
  </div>
</section>

<!-- ================= FORM ================= -->
<section class="sec ct-form-sec" id="form">
  <div class="wrap contact-grid ct-grid">
    <div class="ct-side rv" id="details">
      <img class="ct-side-img" src="assets/img/ct-form-lg.jpg" srcset="assets/img/ct-form-md.jpg 900w, assets/img/ct-form-lg.jpg 1600w" sizes="(max-width:1000px) 100vw, 45vw" alt="An engineer reviewing systems on a laptop in a server room" loading="lazy" decoding="async">
      <div class="ct-side-in">
        <span class="kicker">Get in touch</span>
        <h2>Reach the right <em>team, fast.</em></h2>
        <div class="c-list">
{c_html}
        </div>
      </div>
    </div>
    <div class="rq rv" id="rq">
      <form id="rq-form" novalidate>
        <div class="rq-top">
          <div class="rq-head"><h2>Request a quote</h2><span class="rq-meta"><b class="rq-stepno">Step 1 of 4</b> · about a minute</span></div>
          <ol class="rq-prog" aria-hidden="true"><li class="on"><i>1</i><span>Need</span></li><li><i>2</i><span>Services</span></li><li><i>3</i><span>Sites</span></li><li><i>4</i><span>Details</span></li><li><i>{ic('check','2.6')}</i><span>Review</span></li></ol>
          <div class="rq-bar"><span></span></div>
        </div>
        <div class="rq-viewport">
          <div class="rq-track">
            <!-- step 1 -->
            <fieldset class="rq-step" data-step="1">
              <legend>What can we help you with?</legend>
              <p class="rq-hint">Pick the option closest to what you need. You can add detail later.</p>
              <div class="rq-tiles t4">{topic_tiles}</div>
              <p class="rq-err" data-for="topic">Choose one option to continue.</p>
            </fieldset>
            <!-- step 2 -->
            <fieldset class="rq-step" data-step="2">
              <legend class="rq-l2">Which services do you need?</legend>
              <p class="rq-hint">Select all that apply, or choose “Not sure yet” and we’ll advise.</p>
              <div class="rq-tiles t3 rq-svc">{svc_tiles}</div>
              <p class="rq-err" data-for="service">Choose at least one service, or “Not sure yet”.</p>
              <div class="rq-sla-wrap">
                <h3 class="rq-sub">Service level</h3>
                <div class="rq-sla">{sla_cards}</div>
              </div>
            </fieldset>
            <!-- step 3 -->
            <fieldset class="rq-step" data-step="3">
              <legend>Where and when?</legend>
              <p class="rq-hint">Add each city or site and press Enter. Leave it empty if you’re not sure yet.</p>
              <div class="rq-sites" id="rq-sites">
                <div class="rq-chips"></div>
                <input id="f-loc" class="rq-site-in" placeholder="e.g. Berlin, Germany" maxlength="60" autocomplete="off" aria-label="Add a site location">
                <button type="button" class="rq-add" aria-label="Add site">{ic('plus','2.4')}</button>
              </div>
              <input type="hidden" name="location" id="f-loc-all">
              <h3 class="rq-sub">How many sites?</h3>
              <div class="rq-seg">{count_seg}</div>
              <h3 class="rq-sub">When should we start?</h3>
              <div class="rq-seg">{when_seg}</div>
            </fieldset>
            <!-- step 4 -->
            <fieldset class="rq-step" data-step="4">
              <legend>How can we reach you?</legend>
              <p class="rq-hint">We only use these details to reply to your request.</p>
              <div class="rq-grid">
                <label class="rq-f"><input name="name" id="f-name" autocomplete="name" placeholder=" " required><span>Full name <b>*</b></span></label>
                <label class="rq-f"><input name="email" id="f-email" type="email" autocomplete="email" placeholder=" " required><span>Work email <b>*</b></span></label>
                <label class="rq-f"><input name="company" id="f-company" autocomplete="organization" placeholder=" "><span>Company</span></label>
                <label class="rq-f"><input name="phone" id="f-phone" type="tel" autocomplete="tel" placeholder=" "><span>Phone</span></label>
                <label class="rq-f rq-wide"><textarea name="message" id="f-msg" maxlength="1500" placeholder=" " required></textarea><span>Tell us about the scope, timings and anything else <b>*</b></span><small class="rq-count">0 / 1500</small></label>
              </div>
              <div class="rq-pref"><span>Preferred contact</span><div class="rq-seg sm">{pref_seg}</div></div>
              <label class="rq-check"><input type="checkbox" name="consent" id="f-consent" required><i>{ic('check','3')}</i><span>I agree that Fixore IT may contact me about this request.</span></label>
              <p class="rq-err" data-for="details">Please fill in the highlighted fields.</p>
            </fieldset>
            <!-- review -->
            <section class="rq-step rq-review" data-step="5" aria-label="Review your request">
              <h3 class="rq-rt">Check your request</h3>
              <dl class="rq-sum"></dl>
              <a class="rq-mailto" href="mailto:WeCare@fixoreit.com">{ic('mail')}Prefer email? Open this request in your email app</a>
            </section>
          </div>
        </div>
        <div class="rq-nav">
          <button type="button" class="rq-back" disabled>{ic('arrowl','2.2')}Back</button>
          <button type="button" class="btn btn-blue rq-next">Continue {ARROW}</button>
          <button type="submit" class="btn btn-blue rq-send">Send request {ARROW}</button>
        </div>
      </form>
      <div class="rq-done" role="status" aria-live="polite">
        <div class="rq-ok"><svg viewBox="0 0 52 52" aria-hidden="true"><circle cx="26" cy="26" r="24"/><path d="M15 27l7 7 15-16"/></svg></div>
        <h3>Thanks, <span class="rq-nm">there</span>. Your request is in.</h3>
        <p class="rq-ref">Reference <b class="rq-refno">FX-00000</b></p>
        <ol class="rq-next-steps"><li><b>Today</b>Our team reviews your request and checks the details.</li><li><b>Next</b>We confirm scope, sites and service level with you.</li><li><b>Then</b>You receive a plan and a quote, and we get to work.</li></ol>
        <div class="rq-done-acts"><a class="btn btn-blue rq-mailto2" href="mailto:WeCare@fixoreit.com">{ic('mail')} Also send by email</a><button type="button" class="btn btn-line rq-again">Start a new request</button></div>
        <p class="rq-note">For urgent issues, email <a href="mailto:support@fixoreit.com">support@fixoreit.com</a>.</p>
      </div>
    </div>
    </div>
  </div>
</section>

<!-- ================= WHAT HAPPENS NEXT ================= -->
<section class="nx">
  <video class="nx-video" muted loop playsinline preload="metadata" poster="assets/ct-onsite-poster.jpg" aria-hidden="true"><source src="ct-onsite.mp4" type="video/mp4"></video>
  <span class="nx-shade" aria-hidden="true"></span>
  <div class="wrap">
{sec_head('After you hit send', 'What happens <em>next.</em>', 'From your first message to a closed job, here’s how a request moves through our team.', dark=True)}
    <ol class="nx-steps">
{step_html}
    </ol>
  </div>
</section>

<!-- ================= OFFICES ================= -->
<section class="sec soft" id="offices">
  <div class="wrap">
{sec_head('Our offices', 'Where to <em>find us.</em>', 'Our hubs coordinate work across four regions, and our partner network covers the countries in between.')}
    <div class="ocs">
{off_html}
    </div>
  </div>
</section>
</main>
''' + footer()
