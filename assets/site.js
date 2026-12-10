/* Hero intro: dark, the video lights come up at 1s, then each element fades up in order. */
{
  const hero = document.querySelector('.hero.intro');
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (hero && !reduce) {
    let started;
    window.__heroSweep = new Promise(res => { started = res; });
    const countUp = el => {
      const to = parseFloat(el.dataset.count), dec = (el.dataset.count.split('.')[1] || '').length, t0 = performance.now();
      const tick = now => { const p = Math.min((now - t0) / 1400, 1), e = 1 - Math.pow(1 - p, 3);
        el.textContent = (to * e).toLocaleString('en-US', { minimumFractionDigits: dec, maximumFractionDigits: dec });
        if (p < 1) requestAnimationFrame(tick); };
      requestAnimationFrame(tick);
    };
    hero.querySelectorAll('.hs-grid [data-count]').forEach(el => el.textContent = '0');
    const show = (sel, at, then) => setTimeout(() => {
      const el = hero.querySelector(sel); if (!el) return;
      el.classList.add('in'); then && then(el);
    }, at);
    show('.kicker', 1500);
    show('.type-h1', 1700, () => started());
    show('.lead', 2100);
    show('.hero-acts', 2300);
    show('.hs-grid', 2600, el => el.querySelectorAll('[data-count]').forEach(countUp));
    setTimeout(() => hero.classList.remove('intro'), 4200);
  }
}

/* Fixore IT Global Services — shared site script */
{
  /* ---------------- Navbar ---------------- */
  const navbar = document.getElementById('navbar');
  const toggle = navbar.querySelector('.toggle');
  const mobileInner = navbar.querySelector('.mobile-inner');
  ['.nb-search', '.nav-links', '.nb-cta'].forEach(sel =>
    mobileInner.appendChild(navbar.querySelector('.nav-shell ' + sel).cloneNode(true)));

  const deskLinks = navbar.querySelector('.nav-shell .nav-links');
  const pill = deskLinks.querySelector('.pill');
  const movePill = el => {
    deskLinks.querySelectorAll('a').forEach(x => x.classList.toggle('lit', x === el));
    if (!el) { pill.style.opacity = 0; return; }
    pill.style.opacity = 1;
    pill.style.left = el.offsetLeft + 'px';
    pill.style.width = el.offsetWidth + 'px';
  };
  const activeLink = () => deskLinks.querySelector('a.active');
  deskLinks.querySelectorAll('a').forEach(a => a.addEventListener('mouseenter', () => movePill(a)));
  deskLinks.addEventListener('mouseleave', () => movePill(activeLink()));
  addEventListener('resize', () => movePill(activeLink()));
  (document.fonts ? document.fonts.ready : Promise.resolve()).then(() => movePill(activeLink()));
  movePill(activeLink());

  const onScroll = () => navbar.classList.toggle('scrolled', scrollY > 10);
  addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  const setMenu = open => {
    navbar.classList.toggle('open', open);
    toggle.setAttribute('aria-expanded', open);
    toggle.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
  };
  toggle.addEventListener('click', () => setMenu(!navbar.classList.contains('open')));
  mobileInner.addEventListener('click', e => { if (e.target.closest('a')) setMenu(false); });

  /* ---------------- Live search ---------------- */
  const INDEX = [
    { t: 'Home', d: 'Global IT field services and infrastructure support', u: 'index.html', c: 'Page', k: 'start main' },
    { t: 'About Us', d: 'Who we are, our mission, vision and global hubs', u: 'about.html', c: 'Page', k: 'company story team history' },
    { t: 'Mission & vision', d: 'What drives Fixore IT Global Services', u: 'about.html#mission', c: 'About', k: 'goals purpose' },
    { t: 'Global hubs', d: 'London, Philippines, Uzbekistan and Pakistan', u: 'about.html#hubs', c: 'About', k: 'offices locations uk asia namangan manila lahore' },
    { t: 'Our departments', d: 'Support, Operations, Finance, Technical Team, Administration', u: 'about.html#teams', c: 'About', k: 'team people structure' },
    { t: 'Services', d: 'Everything we deliver, on-site and remote', u: 'services.html', c: 'Page', k: 'offer solutions' },
    { t: 'IT Management & Deployment', d: 'Deployments, upgrades and on-site relocations without disruption', u: 'services.html#deployment', c: 'Service', k: 'rollout install migration monitoring' },
    { t: 'Infrastructure Build & Configuration', d: 'Network design, build-out and performance tuning', u: 'services.html#infrastructure', c: 'Service', k: 'network design cabling rack scalability server data centre' },
    { t: 'End-User & Network Support', d: 'On-site, remote and network support, 24/7', u: 'services.html#support', c: 'Service', k: 'helpdesk desktop dss remote onsite field engineer smart hands' },
    { t: 'Maintenance & IMAC Services', d: 'Break-fix repairs plus install, move, add, change', u: 'services.html#imac', c: 'Service', k: 'repair hardware preventive break fix' },
    { t: 'Asset Lifecycle & Recycling', d: 'Secure IT asset removal, reuse, disposal and resale', u: 'services.html#assets', c: 'Service', k: 'itad disposal recycling data wipe eco' },
    { t: 'Service levels (SLAs)', d: 'Same business day, next business day and scheduled work', u: 'services.html#models', c: 'Services', k: 'sla nbd sbd response time' },
    { t: 'FAQ', d: 'Common questions about working with us', u: 'services.html#faq', c: 'Services', k: 'questions help' },
    { t: 'Portfolio', d: 'Case studies from projects across Europe', u: 'portfolio.html', c: 'Page', k: 'projects work case studies clients' },
    { t: 'JD Sports — Germany', d: 'IT dispatch & office setup, next business day', u: 'portfolio.html#jd-sports', c: 'Case study', k: 'retail dispatch office setup' },
    { t: 'Ralph Lauren — France', d: 'Ad-hoc IT support & printer assessment', u: 'portfolio.html#ralph-lauren', c: 'Case study', k: 'retail printer assessment inventory' },
    { t: 'Nike — Poland', d: 'Equipment replacement & network setup, same business day', u: 'portfolio.html#nike', c: 'Case study', k: 'retail network replacement' },
    { t: 'Contact', d: 'Talk to our team or request a quote', u: 'contact.html', c: 'Page', k: 'quote email phone message form' },
    { t: 'Request a quote', d: 'Tell us about your project', u: 'contact.html#form', c: 'Contact', k: 'price estimate proposal' },
    { t: 'Office addresses', d: 'London (UK) and Namangan (Uzbekistan)', u: 'contact.html#offices', c: 'Contact', k: 'address location visit' },
    { t: 'Support email', d: 'support@fixoreit.com', u: 'contact.html#details', c: 'Contact', k: 'help ticket' }
  ];
  const esc = s => s.replace(/[&<>"']/g, ch => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[ch]));
  const mark = (txt, q) => {
    const i = txt.toLowerCase().indexOf(q);
    return i < 0 ? esc(txt) : esc(txt.slice(0, i)) + '<mark>' + esc(txt.slice(i, i + q.length)) + '</mark>' + esc(txt.slice(i + q.length));
  };
  const find = q => {
    const words = q.split(/\s+/).filter(Boolean);
    return INDEX.map(it => {
      const hay = (it.t + ' ' + it.d + ' ' + it.k + ' ' + it.c).toLowerCase();
      if (!words.every(w => hay.includes(w))) return null;
      const score = (it.t.toLowerCase().startsWith(q) ? 3 : 0) + (it.t.toLowerCase().includes(q) ? 2 : 0) + (it.c === 'Service' ? 1 : 0);
      return { it, score };
    }).filter(Boolean).sort((a, b) => b.score - a.score).slice(0, 7).map(x => x.it);
  };
  document.querySelectorAll('.nb-search').forEach(form => {
    const input = form.querySelector('input');
    const pop = document.createElement('div');
    pop.className = 'sr-pop';
    pop.setAttribute('role', 'listbox');
    form.appendChild(pop);
    let hits = [], sel = -1;
    const render = () => {
      const q = input.value.trim().toLowerCase();
      form.classList.toggle('has', q.length > 0);
      if (!q) { pop.innerHTML = ''; return; }
      hits = find(q); sel = -1;
      pop.innerHTML = hits.length
        ? hits.map((h, i) => `<a href="${h.u}" data-i="${i}" role="option"><strong>${mark(h.t, q)}</strong><small><em>${esc(h.c)}</em>${esc(h.d)}</small></a>`).join('')
        : `<div class="none">No results for “${esc(input.value.trim())}”. Try “network”, “IMAC” or “support”.</div>`;
    };
    const highlight = () => pop.querySelectorAll('a').forEach((a, i) => a.classList.toggle('on', i === sel));
    input.addEventListener('input', render);
    input.addEventListener('focus', render);
    input.addEventListener('keydown', e => {
      if (!hits.length) return;
      if (e.key === 'ArrowDown') { e.preventDefault(); sel = (sel + 1) % hits.length; highlight(); }
      if (e.key === 'ArrowUp') { e.preventDefault(); sel = (sel - 1 + hits.length) % hits.length; highlight(); }
    });
    form.addEventListener('submit', e => {
      e.preventDefault();
      const q = input.value.trim().toLowerCase();
      if (!q) { input.focus(); return; }
      const res = find(q);
      if (res.length) location.href = res[Math.max(sel, 0)] ? res[Math.max(sel, 0)].u : res[0].u;
    });
    document.addEventListener('click', e => { if (!form.contains(e.target)) form.classList.remove('has'); });
  });

  addEventListener('keydown', e => {
    if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 'k') {
      e.preventDefault();
      const inp = innerWidth < 1200 ? (setMenu(true), mobileInner.querySelector('.nb-search input')) : navbar.querySelector('.nav-shell .nb-search input');
      inp && inp.focus();
    }
    if (e.key === 'Escape') {
      setMenu(false);
      document.querySelectorAll('.nb-search.has').forEach(f => f.classList.remove('has'));
    }
  });

  /* ---------------- Home: typing headline ---------------- */
  const bEl = document.querySelector('.t-base');
  if (bEl) {
    const base = 'Infrastructure that keeps your business';
    const words = ['powered.', 'secure.', 'scalable.', 'connected.'];
    const wEl = document.querySelector('.t-word'), caret = document.querySelector('.caret');
    const wait = ms => new Promise(r => setTimeout(r, ms));
    const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
    (async () => {
      if (reduce) { bEl.textContent = base; wEl.textContent = words[0]; return; }
      await (window.__heroSweep || wait(500));
      caret.classList.add('busy');
      for (let i = 1; i <= base.length; i++) { bEl.textContent = base.slice(0, i); await wait(base[i - 1] === ' ' ? 70 : 42); }
      for (let k = 0; ; k++) {
        const w = words[k % words.length];
        caret.classList.add('busy');
        for (let i = 1; i <= w.length; i++) { wEl.textContent = w.slice(0, i); await wait(85); }
        caret.classList.remove('busy'); await wait(2200);
        caret.classList.add('busy');
        for (let i = w.length; i >= 0; i--) { wEl.textContent = w.slice(0, i); await wait(40); }
        caret.classList.remove('busy'); await wait(300);
      }
    })();
  }

  /* ---------------- Reveal on scroll + counters ---------------- */
  const countUp = el => {
    const to = parseFloat(el.dataset.count), dec = (el.dataset.count.split('.')[1] || '').length;
    const t0 = performance.now(), dur = 1400;
    const tick = now => {
      const p = Math.min((now - t0) / dur, 1), e = 1 - Math.pow(1 - p, 3);
      el.textContent = (to * e).toLocaleString('en-US', { minimumFractionDigits: dec, maximumFractionDigits: dec });
      if (p < 1) requestAnimationFrame(tick);
    };
    requestAnimationFrame(tick);
  };
  /* reveal on the way in, reset once fully off screen, so it replays scrolling either way */
  const revealObs = new IntersectionObserver(entries => entries.forEach(en => {
    const t = en.target;
    if (en.isIntersecting && en.intersectionRatio >= .12) {
      if (!t.classList.contains('in')) { t.classList.add('in'); t.querySelectorAll('[data-count]').forEach(countUp); }
    } else if (!en.isIntersecting) t.classList.remove('in');
  }), { threshold: [0, .12] });
  document.querySelectorAll('.rv').forEach(el => {
    const grp = el.parentElement.querySelectorAll(':scope > .rv');
    if (grp.length > 1) el.style.transitionDelay = ([...grp].indexOf(el) % 4) * 90 + 'ms';
    revealObs.observe(el);
  });

  /* ---------------- Cursor spotlight on cards ---------------- */
  document.querySelectorAll('.svc-card').forEach(c => c.addEventListener('pointermove', e => {
    const r = c.getBoundingClientRect();
    c.style.setProperty('--x', (e.clientX - r.left) + 'px');
    c.style.setProperty('--y', (e.clientY - r.top) + 'px');
  }));

  /* ---------------- Live office clocks ---------------- */
  const clocks = document.querySelectorAll('time[data-tz]');
  if (clocks.length) {
    const fmt = {};
    const tickClocks = () => clocks.forEach(t => {
      const tz = t.dataset.tz;
      try {
        fmt[tz] = fmt[tz] || new Intl.DateTimeFormat('en-GB', { timeZone: tz, hour: '2-digit', minute: '2-digit' });
        t.textContent = (t.dataset.prefix || '') + fmt[tz].format(new Date()) + ' local time';
      } catch (err) { t.textContent = ''; }
    });
    tickClocks(); setInterval(tickClocks, 20000);
  }

  /* ---------------- Portfolio filter ---------------- */
  const filterBtns = document.querySelectorAll('.filters button');
  filterBtns.forEach(b => b.addEventListener('click', () => {
    filterBtns.forEach(x => { x.classList.toggle('on', x === b); x.setAttribute('aria-pressed', x === b); });
    document.querySelectorAll('.study').forEach(s =>
      s.classList.toggle('hide', b.dataset.f !== 'all' && !s.dataset.c.split(' ').includes(b.dataset.f)));
  }));

  /* ---------------- Contact form ----------------
     No server is connected yet: connect this to your mail service or form
     backend (for example by posting the fields to your own endpoint). */
  const form = document.querySelector('#quote-form');
  if (form) {
    form.addEventListener('submit', e => {
      e.preventDefault();
      if (!form.reportValidity()) return;
      const box = form.closest('.form');
      box.classList.add('done');
      box.querySelector('.sent-name').textContent = (form.elements.name.value.split(' ')[0] || 'there');
      box.scrollIntoView({ behavior: 'smooth', block: 'center' });
    });
    const again = document.querySelector('.send-again');
    again && again.addEventListener('click', () => { form.reset(); form.closest('.form').classList.remove('done'); });
  }

  /* ---------------- Footer year ---------------- */
  document.querySelectorAll('.yr').forEach(y => y.textContent = new Date().getFullYear());
}

/* Hero video pause/play (also respects reduced-motion) */
{
  const v = document.getElementById('hero-video'), t = document.getElementById('vid-toggle');
  if (v && t) {
    const set = paused => {
      t.classList.toggle('paused', paused);
      t.setAttribute('aria-label', paused ? 'Play background video' : 'Pause background video');
    };
    if (matchMedia('(prefers-reduced-motion: reduce)').matches) { v.pause(); set(true); }
    t.addEventListener('click', () => { if (v.paused) { v.play(); set(false); } else { v.pause(); set(true); } });
  }
}

/* Photo strip: a blue blur grows in from the border the pointer crosses */
{
  const cards = document.querySelectorAll('.gal');
  /* nearest corner of the card to the pointer */
  const edgePoint = (card, x, y) => {
    const w = card.offsetWidth, h = card.offsetHeight;
    return [x < w / 2 ? 0 : w, y < h / 2 ? 0 : h];
  };
  const setOrigin = (card, [ox, oy]) => {
    const w = card.offsetWidth, h = card.offsetHeight;
    const r = Math.hypot(Math.max(ox, w - ox), Math.max(oy, h - oy)) + 40;
    const cover = card.querySelector('.gal-cover');
    cover.style.transition = 'none';            /* snap the origin, animate only the radius */
    card.style.setProperty('--ox', ox + 'px');
    card.style.setProperty('--oy', oy + 'px');
    card.style.setProperty('--r', r + 'px');
    void cover.offsetWidth;
    cover.style.transition = '';
  };
  const pos = (card, e) => { const r = card.getBoundingClientRect(); return [e.clientX - r.left, e.clientY - r.top]; };

  cards.forEach(card => {
    card.addEventListener('pointerenter', e => {
      if (e.pointerType !== 'mouse') return;
      cards.forEach(c => c !== card && c.classList.remove('on'));
      card.classList.remove('on');
      setOrigin(card, edgePoint(card, ...pos(card, e)));
      requestAnimationFrame(() => requestAnimationFrame(() => card.classList.add('on')));
    });
    card.addEventListener('pointerleave', e => {
      if (e.pointerType !== 'mouse') return;
      setOrigin(card, edgePoint(card, ...pos(card, e)));
      card.classList.remove('on');
    });
    card.addEventListener('focus', () => { if (!card.matches(':focus-visible')) return; setOrigin(card, [0, card.offsetHeight]); card.classList.add('on'); });
    card.addEventListener('blur', () => card.classList.remove('on'));
  });

  /* Touch screens: first tap grows the blue in from the nearest border, second tap opens the service */
  let lastPointer = 'mouse';
  addEventListener('pointerdown', e => { lastPointer = e.pointerType; }, { capture: true, passive: true });
  cards.forEach(card => card.addEventListener('click', e => {
    if (lastPointer === 'mouse' || card.classList.contains('on')) return;
    e.preventDefault();
    cards.forEach(c => c !== card && c.classList.remove('on'));
    setOrigin(card, edgePoint(card, ...pos(card, e)));
    requestAnimationFrame(() => requestAnimationFrame(() => card.classList.add('on')));
  }));
  document.addEventListener('click', e => { if (lastPointer !== 'mouse' && !e.target.closest('.gal')) cards.forEach(c => c.classList.remove('on')); });
}

/* Who we are: the card zooms in with scrolling, the video appears, then the text types itself */
{
  const sec = document.querySelector('.who');
  if (sec) {
    document.documentElement.classList.add('js');
    const video = sec.querySelector('.who-video');
    const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
    const typed = [...sec.querySelectorAll('.wtype')];
    const fades = [...sec.querySelectorAll('.wfade')];

    /* split each typed element into per-character spans (layout stays fixed) */
    const split = el => {
      const walk = node => [...node.childNodes].forEach(n => {
        if (n.nodeType === 3) {
          const frag = document.createDocumentFragment();
          for (const ch of n.textContent) { const s = document.createElement('span'); s.className = 'tch'; s.textContent = ch; frag.appendChild(s); }
          n.replaceWith(frag);
        } else if (n.nodeType === 1) walk(n);
      });
      el.setAttribute('aria-label', el.textContent.trim());
      walk(el);
    };
    if (!reduce) typed.forEach(split);

    let played = false, typedOnce = false, run = 0;
    const wait = ms => new Promise(r => setTimeout(r, ms));
    const resetWho = () => {
      run++; typedOnce = false; played = false;
      sec.querySelectorAll('.tch').forEach(c => c.classList.remove('on', 'cur'));
      fades.forEach(f => f.classList.remove('in'));
    };
    const runTyping = async () => {
      typedOnce = true; const my = ++run;
      fades[0] && fades[0].classList.add('in');               /* kicker */
      await wait(250);
      for (const el of typed) {
        const chars = el.querySelectorAll('.tch'), speed = +el.dataset.speed || 20;
        let prev = null;
        for (const c of chars) {
          prev && prev.classList.remove('cur');
          if (my !== run) return;
          c.classList.add('on', 'cur'); prev = c;
          if (c.textContent.trim()) await wait(speed);
        }
        if (my !== run) return;
        await wait(160);
        prev && prev.classList.remove('cur');
      }
      fades.slice(1).forEach((f, i) => setTimeout(() => { if (my === run) f.classList.add('in'); }, i * 220));
    };

    const clamp = (v, a, b) => Math.min(b, Math.max(a, v));
    const ease = t => 1 - Math.pow(1 - t, 3);
    const update = () => {
      const r = sec.getBoundingClientRect(), vh = innerHeight;
      const p = ease(clamp((vh - r.top) / (vh * 0.75), 0, 1));       /* 0 when below the fold, 1 when well in view */
      sec.style.setProperty('--z', (0.84 + 0.16 * p).toFixed(4));
      sec.style.setProperty('--vo', clamp((p - 0.15) / 0.6, 0, 1).toFixed(3));
      sec.style.setProperty('--vs', (1.35 - 0.35 * p).toFixed(4));
      if (p > 0.25 && !played) { played = true; video.currentTime = 0; const pr = video.play(); pr && pr.catch(() => {}); }
      if (p > 0.85 && !typedOnce) runTyping();
      if ((r.top > vh || r.bottom < 0) && (typedOnce || played)) { resetWho(); video.pause(); }
    };
    if (reduce) {
      video.play().catch(() => {});
      fades.forEach(f => f.classList.add('in'));
    } else {
      addEventListener('scroll', () => requestAnimationFrame(update), { passive: true });
      addEventListener('resize', update);
      update();
    }
  }
}

/* How it works: connector lines drawn on scroll, cards revealed as the line reaches them */
(function(){
  const flow=document.querySelector('.proc-flow'); if(!flow) return;
  const svg=flow.querySelector('.proc-lines'), trk=svg.querySelector('.trk'), run=svg.querySelector('.run'), head=svg.querySelector('.head');
  const cards=[...flow.querySelectorAll('.pcard')];
  let marks=[], len=0, samples=[];
  function build(){
    const fr=flow.getBoundingClientRect();
    const R=cards.map(c=>{const l=c.offsetLeft,t=c.offsetTop,w=c.offsetWidth,h=c.offsetHeight;return {l,t,r:l+w,b:t+h,cx:l+w/2,cy:t+h/2}});
    const mobile=matchMedia('(max-width:900px)').matches;
    let d='', segs=[];
    const rad=18;
    function elbow(x1,y1,x2,y2,first){ // vertical-horizontal-vertical with rounded corners
      const my=(y1+y2)/2, dir=Math.sign(x2-x1)||1, r=Math.min(rad,Math.abs(x2-x1)/2,Math.abs(my-y1));
      return `${first?`M${x1},${y1}`:`L${x1},${y1}`} L${x1},${my-r} Q${x1},${my} ${x1+dir*r},${my} L${x2-dir*r},${my} Q${x2},${my} ${x2},${my+r} L${x2},${y2}`;
    }
    if(mobile){
      const x=12;
      d=`M${x},${R[0].t+20} L${x},${R[R.length-1].t+40}`;
      marks=R.map(r=>r.t+20-(R[0].t+20));
    }else{
      // 1 -> 2: from right side of card 1, across, then down into top of card 2
      const a=R[0], b=R[1], c=R[2], e=R[3];
      const y1=a.cy, x2=b.cx, r=rad;
      d=`M${a.r},${y1} L${x2-r},${y1} Q${x2},${y1} ${x2},${y1+r} L${x2},${b.t}`;
      d+=' '+elbow(b.cx,b.b,c.cx,c.t,false);
      d+=' '+elbow(c.cx,c.b,e.cx,e.t,false);
      marks=null;
    }
    trk.setAttribute('d',d); run.setAttribute('d',d);
    len=run.getTotalLength();
    run.style.strokeDasharray=len;
    samples=[]; for(let q=0;q<=len;q+=3){samples.push([q,run.getPointAtLength(q).y])} samples.push([len,run.getPointAtLength(len).y]);
    // keep y non-decreasing so horizontal runs are drawn when reached
    for(let k=1;k<samples.length;k++) if(samples[k][1]<samples[k-1][1]) samples[k][1]=samples[k-1][1];
    if(!mobile){
      // length at which each card's entry point is reached: sample path
      const targets=[null,[R[1].cx,R[1].t],[R[2].cx,R[2].t],[R[3].cx,R[3].t]];
      marks=[0];
      for(let k=1;k<4;k++){
        let best=0,bd=1e9;
        for(let s=0;s<=len;s+=4){const p=run.getPointAtLength(s);const dd=Math.hypot(p.x-targets[k][0],p.y-targets[k][1]);if(dd<bd){bd=dd;best=s}}
        marks.push(best);
      }
    }
    update();
  }
  function update(){
    if(!len) return;
    const fr=flow.getBoundingClientRect(), vh=innerHeight;
    // the line's head follows a point at 62% of the viewport
    const ty=vh*0.72-fr.top; let drawn=0;
    for(const [l,y] of samples){ if(y<=ty) drawn=l; else break; }
    if(ty>=samples[samples.length-1][1]) drawn=len;
    target=drawn; if(!raf) raf=requestAnimationFrame(tick);
    const fi=cards[0].getBoundingClientRect().top<innerHeight*0.88; cards[0].classList.toggle('in',fi);
  }
  let target=0, cur=0, raf=0;
  function tick(){
    raf=0; cur+= (target-cur)*0.14; if(Math.abs(target-cur)<0.5) cur=target;
    run.style.strokeDashoffset=len-cur;
    const p=run.getPointAtLength(cur); head.setAttribute('cx',p.x); head.setAttribute('cy',p.y);
    svg.classList.toggle('drawing',cur>2&&cur<len-2);
    const vh=innerHeight, firstIn=cards[0].getBoundingClientRect().top<vh*0.88;
    cards.forEach((c,i)=>c.classList.toggle('in', i===0?firstIn:cur>=marks[i]-6));
    if(cur!==target) raf=requestAnimationFrame(tick);
  }
  if(matchMedia('(prefers-reduced-motion:reduce)').matches){cards.forEach(c=>c.classList.add('in'));}
  addEventListener('scroll',update,{passive:true});
  addEventListener('resize',build);
  if(document.fonts&&document.fonts.ready) document.fonts.ready.then(build);
  addEventListener('load',build); build();
})();

/* sticky hero: if it is taller than the screen, stick it so its bottom edge stays visible */
(function(){
  const h=document.querySelector('.hero'); if(!h) return;
  const set=()=>h.style.setProperty('--hero-top',Math.min(0,innerHeight-h.offsetHeight)+'px');
  set(); addEventListener('resize',set); addEventListener('load',set);
})();

/* once the next section fully covers the pinned hero, hide it and pause its video */
(function(){
  const h=document.querySelector('.hero'), nx=h&&h.nextElementSibling, v=document.getElementById('hero-video'); if(!h||!nx) return;
  let on=false;
  function chk(){
    const covered=nx.getBoundingClientRect().top<=0;
    if(covered!==on){on=covered;h.classList.toggle('covered',covered);
      if(v){covered?v.pause():v.play().catch(()=>{});}}
  }
  addEventListener('scroll',chk,{passive:true}); chk();
})();

/* Why Fixore: photo widens 2.5x while the copy glides to its centre as a card */
(function(){
  const track=document.querySelector('.why-track'); if(!track) return;
  const stage=track.querySelector('.why-stage'), pic=track.querySelector('.why-pic'), copy=track.querySelector('.why-copy'), dim=track.querySelector('.why-dim');
  const mq=matchMedia('(max-width:900px)'), reduce=matchMedia('(prefers-reduced-motion:reduce)').matches;
  const ease=t=>t<.5?4*t*t*t:1-Math.pow(-2*t+2,3)/2;
  function frame(){
    if(mq.matches){pic.style.width='';pic.style.left='';copy.style.left='';copy.style.background='';copy.style.boxShadow='';dim.style.opacity='';return}
    const W=stage.clientWidth, dist=track.offsetHeight-stage.offsetHeight;
    const stickTop=parseFloat(getComputedStyle(track.firstElementChild).top)||0;
    let p=(stickTop-track.getBoundingClientRect().top)/dist; p=reduce?1:Math.max(0,Math.min(1,p)); const e=ease(p);
    const cs=getComputedStyle(stage), pl=parseFloat(cs.paddingLeft)||0, Wc=W-pl-(parseFloat(cs.paddingRight)||0);
    pic.style.left=(pl*(1-e))+'px';
    pic.style.width=(Wc*0.4+(W-Wc*0.4)*e)+'px';
    const cw=copy.offsetWidth, x0=pl+Wc*0.4+56-46, x1=(W-cw)/2;
    copy.style.left=(x0+(x1-x0)*e)+'px';
    copy.style.background=`rgba(255,255,255,${(0.94*e).toFixed(3)})`;
    copy.style.boxShadow=`0 30px 70px rgba(10,20,45,${(0.22*e).toFixed(3)})`;
    copy.style.backdropFilter=copy.style.webkitBackdropFilter=e>0.02?`blur(${(14*e).toFixed(1)}px)`:'none';
    dim.style.opacity=e.toFixed(3);
  }
  let raf=0; const req=()=>{if(!raf)raf=requestAnimationFrame(()=>{raf=0;frame()})};
  addEventListener('scroll',req,{passive:true}); addEventListener('resize',req); frame();
})();

/* Why Fixore v3: widen the photo once it arrives on screen; tap a card to open it on touch screens */
(function(){
  const wx=document.querySelector('.wx'); if(!wx) return;
  if('IntersectionObserver' in window){
    const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting&&e.intersectionRatio>=.35)wx.classList.add('wx-on');else if(!e.isIntersecting){wx.classList.remove('wx-on');wx.querySelectorAll('.wx-card.open').forEach(o=>o.classList.remove('open'))}}),{threshold:[0,.35]});
    io.observe(wx);
  } else wx.classList.add('wx-on');
  wx.querySelectorAll('.wx-card').forEach(c=>c.addEventListener('click',()=>{
    if(matchMedia('(hover:hover)').matches) return;
    const was=c.classList.contains('open');
    wx.querySelectorAll('.wx-card.open').forEach(o=>o.classList.remove('open'));
    if(!was) c.classList.add('open');
  }));
})();

/* Home quick request: chips, cutoff countdown, reveal (replays) */
(function(){
  const box=document.querySelector('.qcta'); if(!box) return;
  const form=box.querySelector('.qc-panel'), hidden=form.querySelector('input[name=service]');
  box.querySelectorAll('.qc-chip').forEach(ch=>ch.addEventListener('click',()=>{
    box.querySelectorAll('.qc-chip').forEach(o=>{o.classList.remove('on');o.setAttribute('aria-pressed','false')});
    ch.classList.add('on');ch.setAttribute('aria-pressed','true');hidden.value=ch.dataset.v;
  }));
  form.addEventListener('submit',e=>{
    e.preventDefault();
    const q=new URLSearchParams(new FormData(form));
    location.href='contact.html?'+q.toString()+'#form';
  });
  // countdown to the next working-day 17:00 in London
  const fmt=new Intl.DateTimeFormat('en-GB',{timeZone:'Europe/London',year:'numeric',month:'2-digit',day:'2-digit',hour:'2-digit',minute:'2-digit',second:'2-digit',hourCycle:'h23',weekday:'short'});
  const els={h:box.querySelector('[data-u=h]'),m:box.querySelector('[data-u=m]'),s:box.querySelector('[data-u=s]')};
  const pad=n=>String(n).padStart(2,'0');
  function tick(){
    const p=Object.fromEntries(fmt.formatToParts(new Date()).map(x=>[x.type,x.value]));
    const now=Date.UTC(+p.year,+p.month-1,+p.day,+p.hour,+p.minute,+p.second);
    let t=Date.UTC(+p.year,+p.month-1,+p.day,17,0,0);
    const wd=d=>new Date(d).getUTCDay();
    if(now>=t||wd(t)===0||wd(t)===6){ do{ t+=86400000 }while(wd(t)===0||wd(t)===6) }
    let d=Math.max(0,Math.floor((t-now)/1000));
    els.h.textContent=pad(Math.floor(d/3600));els.m.textContent=pad(Math.floor(d%3600/60));els.s.textContent=pad(d%60);
  }
  tick(); setInterval(tick,1000);
  if('IntersectionObserver' in window){
    new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting&&e.intersectionRatio>=.2)box.classList.add('in');else if(!e.isIntersecting)box.classList.remove('in')}),{threshold:[0,.2]}).observe(box);
  } else box.classList.add('in');
})();

/* Contact page: prefill from the home quick request */
(function(){
  const f=document.getElementById('quote-form'); if(!f) return;
  const q=new URLSearchParams(location.search);
  const set=(sel,v)=>{const el=f.querySelector(sel); if(!el||!v) return;
    if(el.tagName==='SELECT'){const o=[...el.options].find(o=>o.text===v||o.value===v); if(o) el.value=o.value||o.text;} else el.value=v;};
  set('[name=service]',q.get('service')); set('[name=sla]',q.get('sla')); set('[name=location]',q.get('location'));
})();

/* Home closing section: reveal each time it enters, pause the video when it is off screen */
(function(){
  const s=document.querySelector('.fcta'); if(!s) return;
  const v=s.querySelector('video');
  new IntersectionObserver(es=>es.forEach(e=>{
    if(e.isIntersecting&&e.intersectionRatio>=.3){s.classList.add('in');v&&v.play().catch(()=>{})}
    else if(!e.isIntersecting){s.classList.remove('in');v&&v.pause()}
  }),{threshold:[0,.3]}).observe(s);
})();

/* ===================== ABOUT: two-city hero + London -> Dubai route ===================== */
(function(){
  const hero=document.querySelector('.ab-hero'); if(!hero) return;
  requestAnimationFrame(()=>setTimeout(()=>hero.classList.add('on'),80));
  // focus a city on hover
  hero.querySelectorAll('.abh-city').forEach(c=>{
    const k=c.classList.contains('abh-lon')?'f-lon':'f-dxb';
    c.addEventListener('pointerenter',()=>{ if(matchMedia('(hover:hover)').matches) hero.classList.add(k) });
    c.addEventListener('pointerleave',()=>hero.classList.remove(k));
  });
  // live clocks (seconds in the hero, minutes in the route panels)
  const fm={}, f=(tz,s)=>(fm[tz+s]=fm[tz+s]||new Intl.DateTimeFormat('en-GB',{timeZone:tz,hour:'2-digit',minute:'2-digit',...(s?{second:'2-digit'}:{}),hourCycle:'h23'}));
  const tick=()=>{
    document.querySelectorAll('.abh-clock[data-tz]').forEach(e=>e.textContent=f(e.dataset.tz,1).format(new Date()));
    document.querySelectorAll('.rt-time[data-tz]').forEach(e=>e.textContent=f(e.dataset.tz,0).format(new Date()));
  };
  tick(); setInterval(tick,1000);
  // time difference London -> Dubai
  try{
    const off=tz=>{const p=Object.fromEntries(new Intl.DateTimeFormat('en-GB',{timeZone:tz,hourCycle:'h23',year:'numeric',month:'2-digit',day:'2-digit',hour:'2-digit',minute:'2-digit'}).formatToParts(new Date()).map(x=>[x.type,x.value]));
      return Date.UTC(+p.year,+p.month-1,+p.day,+p.hour,+p.minute)};
    const h=Math.round((off('Asia/Dubai')-off('Europe/London'))/3600000);
    const d=document.querySelector('.rt-diff'); if(d) d.textContent='+'+h+' h';
  }catch(e){}

  // route story
  const route=document.querySelector('.route'); if(!route) return;
  const line=route.querySelector('.rt-line'), plane=route.querySelector('.rt-plane'), bgD=route.querySelector('.rt-bg-dxb'), bgL=route.querySelector('.rt-bg-lon');
  const pL=route.querySelector('.p-lon'), pD=route.querySelector('.p-dxb'), steps=route.querySelectorAll('.rt-steps b'), bar=route.querySelector('.rt-steps');
  const len=line.getTotalLength(); line.style.strokeDasharray=len; line.style.strokeDashoffset=len;
  const sm=(a,b,x)=>{const t=Math.max(0,Math.min(1,(x-a)/(b-a)));return t*t*(3-2*t)};
  let cur=0,target=0,raf=0;
  function measure(){
    const r=route.getBoundingClientRect(), span=route.offsetHeight-innerHeight;
    const p=Math.max(0,Math.min(1,-r.top/span));
    target=sm(.22,.78,p);
    if(!raf) raf=requestAnimationFrame(step);
  }
  function step(){
    raf=0; cur+=(target-cur)*.12; if(Math.abs(target-cur)<.0008) cur=target;
    const q=cur;
    line.style.strokeDashoffset=len*(1-q);
    const a=line.getPointAtLength(len*q), b=line.getPointAtLength(Math.min(len,len*q+1)), a0=line.getPointAtLength(Math.max(0,len*q-1));
    const ang=Math.atan2(b.y-a0.y,b.x-a0.x)*180/Math.PI;
    plane.setAttribute('transform',`translate(${a.x} ${a.y}) rotate(${ang}) scale(1.6)`);
    plane.classList.toggle('show',q>.02&&q<.98);
    bgD.style.opacity=q.toFixed(3); bgL.style.opacity=(1-q).toFixed(3);
    bgL.style.transform=`scale(${1.05+q*.06})`; bgD.style.transform=`scale(${1.11-q*.06})`;
    const dubai=q>=.5;
    if(dubai!==route._city){route._city=dubai;route.dispatchEvent(new CustomEvent('rtcity',{detail:dubai?'dxb':'lon'}))}
    pL.classList.toggle('show',!dubai); pL.classList.toggle('gone',dubai);
    pD.classList.toggle('show',dubai);
    steps[0].classList.toggle('on',!dubai); steps[1].classList.toggle('on',dubai);
    bar.style.setProperty('--q',q.toFixed(3));
    if(cur!==target) raf=requestAnimationFrame(step);
  }
  addEventListener('scroll',measure,{passive:true}); addEventListener('resize',measure); measure();
})();

/* ===================== ABOUT v2 interactions ===================== */
(function(){
  if(!document.querySelector('.ab-story')) return;
  const reduce=matchMedia('(prefers-reduced-motion:reduce)').matches;
  const clamp=(v,a,b)=>Math.max(a,Math.min(b,v));
  const inView=(el,cb,th=.3)=>new IntersectionObserver(es=>es.forEach(e=>cb(e.isIntersecting&&e.intersectionRatio>=th,e)),{threshold:[0,th]}).observe(el);

  /* 1. statement: words light up as it scrolls through the viewport */
  const st=document.querySelector('.st-statement');
  const wrapWords=node=>{[...node.childNodes].forEach(n=>{
    if(n.nodeType===3){const f=document.createDocumentFragment();n.textContent.split(/(\s+)/).forEach(t=>{if(!t)return;if(/^\s+$/.test(t))f.appendChild(document.createTextNode(t));else{const s=document.createElement('span');s.className='w';s.textContent=t;f.appendChild(s)}});n.replaceWith(f)}
    else if(n.nodeType===1) wrapWords(n);})};
  wrapWords(st);
  const words=[...st.querySelectorAll('.w')];
  /* typing: every character is laid out from the start (no reflow), then revealed one by one with a caret */
  words.forEach(w=>{const t=w.textContent;w.textContent='';[...t].forEach(ch=>{const c=document.createElement('span');c.className='c';c.textContent=ch;w.appendChild(c)})});
  const chars=[...st.querySelectorAll('.c')];
  const caret=document.createElement('span');caret.className='st-caret';caret.setAttribute('aria-hidden','true');st.appendChild(caret);
  let typed=0,typing=0,last=0,acc=0;
  const place=()=>{const el=chars[Math.max(0,typed-1)];if(!el)return;
    caret.style.transform=`translate(${typed?el.offsetLeft+el.offsetWidth:chars[0].offsetLeft}px,${el.offsetTop}px)`;caret.style.height=el.offsetHeight+'px'};
  function step(ts){
    if(!last)last=ts; acc+=ts-last; last=ts;
    while(acc>0&&typed<chars.length){
      const ch=chars[typed].textContent; chars[typed].classList.add('on'); typed++;
      acc-= /[.,:]/.test(ch)?150:(ch===' '?14:17+Math.random()*10);
    }
    place();
    if(typed<chars.length) typing=requestAnimationFrame(step); else {typing=0;st.classList.add('done')}
  }
  const startType=()=>{if(typing||typed>=chars.length)return;st.classList.add('typing');last=0;acc=0;typing=requestAnimationFrame(step)};
  const resetType=()=>{cancelAnimationFrame(typing);typing=0;typed=0;chars.forEach(c=>c.classList.remove('on'));st.classList.remove('done','typing');place()};
  if(reduce){chars.forEach(c=>c.classList.add('on'));typed=chars.length;st.classList.add('done')}
  else new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting&&e.intersectionRatio>=.5)startType();else if(!e.isIntersecting)resetType()}),{threshold:[0,.5]}).observe(st);
  addEventListener('resize',place); place();
  /* 2. collage parallax */
  const par=[...document.querySelectorAll('.st-collage [data-speed]')];
  let raf=0;
  function frame(){
    raf=0; const vh=innerHeight;
    const r=st.getBoundingClientRect();
    const p=reduce?1:clamp((vh*0.88-r.top)/(vh*0.88-vh*0.3+r.height*0.6),0,1);
    par.forEach(el=>{const b=el.parentElement.getBoundingClientRect();const c=(b.top+b.height/2-vh/2);el.style.transform=`translate3d(0,${(c*+el.dataset.speed).toFixed(1)}px,0)`});
  }
  const req=()=>{if(!raf)raf=requestAnimationFrame(frame)};
  addEventListener('scroll',req,{passive:true});addEventListener('resize',req);frame();

  /* 3. mission / vision / promise panels */
  const mvp=[...document.querySelectorAll('.mvp')];
  const setMv=el=>mvp.forEach(p=>p.classList.toggle('on',p===el));
  mvp.forEach(p=>{p.addEventListener('mouseenter',()=>{if(matchMedia('(hover:hover) and (min-width:901px)').matches)setMv(p)});
    p.addEventListener('click',()=>setMv(p));p.addEventListener('focus',()=>setMv(p));
    p.addEventListener('keydown',e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();setMv(p)}})});

  /* 4. values orbit */
  const orb=document.querySelector('.vo-orbit');
  if(orb){
    const nodesWrap=orb.querySelector('.vo-nodes'), nodes=[...orb.querySelectorAll('.vo-node')], cores=[...orb.querySelectorAll('.vo-c')], cnt=document.querySelector('.vo-count b');
    let i=0, rot=0, timer=0, visible=false, hover=false; const DUR=5200; orb.style.setProperty('--dur',DUR+'ms');
    const size=()=>{orb.style.setProperty('--Rpx',(orb.clientWidth*232/600)+'px')};
    size(); addEventListener('resize',size);
    function go(n,user){
      n=(n+6)%6; let target=-n*60, delta=((target-rot)%360+540)%360-180; rot+=delta; i=n;
      nodesWrap.style.setProperty('--rot',rot+'deg'); orb.style.setProperty('--rot',rot+'deg');
      nodes.forEach((x,k)=>x.classList.toggle('on',k===n)); cores.forEach((x,k)=>x.classList.toggle('on',k===n));
      cnt.textContent='0'+(n+1); restart();
    }
    function restart(){clearTimeout(timer);orb.classList.remove('run');void orb.offsetWidth;
      if(visible&&!hover&&!reduce){orb.classList.add('run');timer=setTimeout(()=>go(i+1),DUR)}}
    nodes.forEach((x,k)=>x.addEventListener('click',()=>go(k,1)));
    document.querySelector('.vo-prev').addEventListener('click',()=>go(i-1,1));
    document.querySelector('.vo-next').addEventListener('click',()=>go(i+1,1));
    orb.addEventListener('mouseenter',()=>{hover=true;restart()});orb.addEventListener('mouseleave',()=>{hover=false;restart()});
    inView(orb,v=>{visible=v;restart()},.4);
  }

  /* 5. world map */
  const gm=document.querySelector('.gm');
  if(gm){
    const items=[...gm.querySelectorAll('.gm-item')], pins=[...gm.querySelectorAll('.gm-pin')], arcs=[...gm.querySelectorAll('.gm-arc')], infos=[...gm.querySelectorAll('.gm-info')], card=gm.querySelector('.gm-card');
    let cur=0, auto=0, touched=false, vis=false;
    function sel(n){
      cur=n; const it=items[n]; const x=+it.dataset.x, y=+it.dataset.y;
      items.forEach((e,k)=>{e.classList.toggle('on',k===n);e.setAttribute('aria-selected',k===n)});
      pins.forEach((e,k)=>e.classList.toggle('on',k===n));
      arcs.forEach(a=>a.classList.toggle('on',n===0||+a.dataset.i===n));
      infos.forEach((e,k)=>e.classList.toggle('on',k===n));
      const mw=card.parentElement.clientWidth, cw=card.offsetWidth||280, px=clamp(x/100*mw,cw/2+6,mw-cw/2-6);
      card.style.setProperty('--cx',px+'px'); card.style.setProperty('--cy',y+'%');
      card.classList.toggle('below',y<45);
    }
    const stop=()=>{touched=true;clearInterval(auto)};
    items.forEach((e,k)=>{e.addEventListener('click',()=>{stop();sel(k)});e.addEventListener('mouseenter',()=>{if(matchMedia('(hover:hover)').matches){stop();sel(k)}})});
    pins.forEach((e,k)=>{e.addEventListener('click',()=>{stop();sel(k)});e.addEventListener('mouseenter',()=>{stop();sel(k)})});
    sel(0);
    inView(gm,v=>{vis=v;clearInterval(auto);if(v&&!touched&&!reduce)auto=setInterval(()=>sel((cur+1)%items.length),4200)},.35);
  }

  /* 6. teams tabs */
  const tm=document.querySelector('.tm');
  if(tm){
    const tabs=[...tm.querySelectorAll('.tm-tab')], panels=[...tm.querySelectorAll('.tm-panel')];
    let k=0,t=0,vis=false,hov=false,paused=false; const DUR=3500; tm.style.setProperty('--dur',DUR+'ms');
    function show(n,user){k=(n+tabs.length)%tabs.length;
      tabs.forEach((e,j)=>{e.classList.toggle('on',j===k);e.setAttribute('aria-selected',j===k)});
      panels.forEach((e,j)=>e.classList.toggle('on',j===k));
      const cnt=tm.querySelector('.tm-count b'); if(cnt) cnt.textContent=String(k+1).padStart(2,'0');
      if(user&&matchMedia('(max-width:1000px)').matches) tabs[k].scrollIntoView({behavior:'smooth',block:'nearest',inline:'center'});
      run();}
    function run(){clearTimeout(t);tm.classList.remove('run');void tm.offsetWidth;
      if(vis&&!hov&&!reduce&&!paused){tm.classList.add('run');t=setTimeout(()=>show(k+1),DUR)}}
    tabs.forEach((e,j)=>e.addEventListener('click',()=>show(j,1)));
    const nav=tm.querySelector('.tm-nav');
    if(nav){
      nav.querySelector('.tm-prev').addEventListener('click',()=>show(k-1,1));
      nav.querySelector('.tm-next').addEventListener('click',()=>show(k+1,1));
      const pb=nav.querySelector('.tm-play');
      pb.addEventListener('click',()=>{paused=!paused;nav.classList.toggle('paused',paused);pb.setAttribute('aria-label',paused?'Resume auto-play':'Pause auto-play');run()});
      tm.addEventListener('keydown',e=>{if(e.key==='ArrowRight'){show(k+1,1);e.preventDefault()}else if(e.key==='ArrowLeft'){show(k-1,1);e.preventDefault()}});
      let sx=null;const st=tm.querySelector('.tm-stage');
      st.addEventListener('touchstart',e=>{sx=e.touches[0].clientX},{passive:true});
      st.addEventListener('touchend',e=>{if(sx==null)return;const dx=e.changedTouches[0].clientX-sx;if(Math.abs(dx)>50)show(k+(dx<0?1:-1),1);sx=null});
    }
    const stage=tm.querySelector('.tm-stage');
    stage.addEventListener('mouseenter',()=>{hov=true;run()});stage.addEventListener('mouseleave',()=>{hov=false;run()});
    inView(tm,v=>{vis=v;run()},.35);
  }

  /* 7. closing section + clocks */
  const cta=document.querySelector('.ab-cta');
  if(cta){const cv=cta.querySelector('video');inView(cta,v=>{if(v){cta.classList.add('in');cv&&cv.play().catch(()=>{})}else{cta.classList.remove('in');cv&&cv.pause()}},.3);}
  const fm={}, f=tz=>(fm[tz]=fm[tz]||new Intl.DateTimeFormat('en-GB',{timeZone:tz,hour:'2-digit',minute:'2-digit',hourCycle:'h23'}));
  const tick=()=>document.querySelectorAll('.gm-t[data-tz],.gm-lt[data-tz],.abc-t[data-tz]').forEach(e=>{try{e.textContent=f(e.dataset.tz).format(new Date())}catch(_){}} );
  tick(); setInterval(tick,15000);
})();

/* ===================== SERVICES v2 ===================== */
(function(){
  const list=document.querySelector('.ss-list'); if(!list) return;
  const cards=[...list.querySelectorAll('.scard')];
  const deck=document.querySelector('.svh-deck');
  if(deck) setTimeout(()=>deck.classList.add('ready'),1700);
  const idx=[...document.querySelectorAll('.svi a')];
  let raf=0;
  function frame(){
    raf=0; const vh=innerHeight;
    const tops=cards.map(c=>parseFloat(getComputedStyle(c).top)||0);
    const rects=cards.map(c=>c.getBoundingClientRect());
    let active=0;
    cards.forEach((c,i)=>{
      let depth=0;
      for(let j=i+1;j<cards.length;j++){
        // how far card j has travelled from the bottom of the screen to its sticky spot
        const p=(vh-rects[j].top)/(vh-tops[j]);
        depth+=Math.max(0,Math.min(1,p));
      }
      c.style.setProperty('--sc',(1-depth*.045).toFixed(4));
      c.style.setProperty('--dim',Math.min(.55,depth*.22).toFixed(3));
      if(rects[i].top<vh*.6) active=i;
    });
    idx.forEach((a,k)=>a.classList.toggle('on',k===active&&rects[0].top<vh*.8));
  }
  const req=()=>{if(!raf)raf=requestAnimationFrame(frame)};
  addEventListener('scroll',req,{passive:true});addEventListener('resize',req);frame();
  // service levels bars
  document.querySelectorAll('.slc').forEach(s=>new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting)s.classList.add('in');else if(e.boundingClientRect.top>0)s.classList.remove('in')}),{threshold:.3}).observe(s));
  {const lv=document.querySelector('.sl3-video');if(lv)new IntersectionObserver(es=>es.forEach(e=>e.isIntersecting?lv.play().catch(()=>{}):lv.pause())).observe(lv)}
  document.querySelectorAll('.sl').forEach(s=>new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting)s.classList.add('in');else if(!e.isIntersecting&&e.boundingClientRect.top>0)s.classList.remove('in')}),{threshold:.4}).observe(s));
  // closing
  const cta=document.querySelector('.sv-cta');
  if(cta){const v=cta.querySelector('video');new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting&&e.intersectionRatio>=.3){cta.classList.add('in');v&&v.play().catch(()=>{})}else if(!e.isIntersecting){cta.classList.remove('in');v&&v.pause()}}),{threshold:[0,.3]}).observe(cta)}
})();

/* ===================== ABOUT: real interactive offices map (ECharts) ===================== */
(function(){
  const box=document.querySelector('.rt-geo'); if(!box) return;
  const cv=box.parentElement, route=document.querySelector('.route');
  const LON=[-0.1276,51.5072], DXB=[55.2708,25.2048];
  const VIEW={fit:{center:[27,40],zoom:3.6},lon:{center:[2,51],zoom:9},dxb:{center:[54.6,25],zoom:9}};
  const load=src=>new Promise((ok,no)=>{const s=document.createElement('script');s.src=src;s.async=true;s.onload=ok;s.onerror=no;document.head.appendChild(s)});
  let chart=null, started=false;
  const PLANE='path://M1705.06,1318.313v-89.254l-319.9-221.799l0.073-208.063c0.521-84.662-26.629-121.796-63.961-121.491c-37.332-0.305-64.482,36.829-63.961,121.491l0.073,208.063l-319.9,221.799v89.254l330.343-157.288l12.238,241.308l-134.449,92.931l0.531,42.034l175.125-42.917l175.125,42.917l0.531-42.034l-134.449-92.931l12.238-241.308L1705.06,1318.313z';
  function build(){
    const ec=window.echarts; if(!ec||!ec.getMap||!ec.getMap('world')) throw new Error('map');
    chart=ec.init(box,null,{renderer:'canvas'});
    const coarse=matchMedia('(hover:none)').matches;
    chart.setOption({
      backgroundColor:'transparent',
      animationDurationUpdate:900, animationEasingUpdate:'cubicInOut',
      tooltip:{trigger:'item',backgroundColor:'rgba(8,18,40,.92)',borderColor:'rgba(143,192,255,.35)',textStyle:{color:'#fff',fontSize:12},
        formatter:p=>p.seriesType==='effectScatter'?`<b>${p.name}</b><br>${p.data.sub}`:(p.name||'')},
      geo:{map:'world',roam:coarse?false:'move',center:VIEW.fit.center,zoom:VIEW.fit.zoom,scaleLimit:{min:1.2,max:40},
        itemStyle:{areaColor:'#142a52',borderColor:'rgba(143,192,255,.38)',borderWidth:.7},
        emphasis:{itemStyle:{areaColor:'#22417c'},label:{show:true,color:'#fff',fontSize:11,fontWeight:600}},
        select:{disabled:true},
        regions:[{name:'United Kingdom',itemStyle:{areaColor:'#2456c9',borderColor:'#8fc0ff'}},{name:'United Arab Emirates',itemStyle:{areaColor:'#b78a33',borderColor:'#ffd37a'}}]},
      series:[
        {type:'lines',coordinateSystem:'geo',zlevel:2,data:[{coords:[LON,DXB]}],
         lineStyle:{color:'#9cc2ff',width:1.6,opacity:.75,curveness:-.28,type:'dashed'},
         effect:{show:true,period:6,symbol:PLANE,symbolSize:16,color:'#fff',trailLength:0.35}},
        {type:'effectScatter',coordinateSystem:'geo',zlevel:3,rippleEffect:{scale:4.2,brushType:'stroke'},symbolSize:11,
         label:{show:true,position:'top',distance:10,color:'#fff',fontSize:12,fontWeight:700,formatter:p=>p.name.toUpperCase()},
         data:[{name:'London',value:LON,sub:'Headquarters · Covent Garden',itemStyle:{color:'#7fb2ff'}},
               {name:'Dubai',value:DXB,sub:'Middle East office',itemStyle:{color:'#ffd37a'}}]}
      ]});
    cv.classList.add('geo-on');
    const zoomBy=f=>{const g=chart.getOption().geo[0];chart.setOption({geo:{zoom:Math.max(1.2,Math.min(40,g.zoom*f))}})};
    const go=k=>chart.setOption({geo:VIEW[k]});
    cv.querySelectorAll('.rt-zoom button').forEach(b=>b.addEventListener('click',()=>{const z=b.dataset.z;if(z==='in')zoomBy(1.6);else if(z==='out')zoomBy(1/1.6);else{go(z);user=true}}));
    chart.on('click',p=>{if(p.seriesType==='effectScatter'){go(p.name==='London'?'lon':'dxb');user=true}});
    let user=false;
    route&&route.addEventListener('rtcity',e=>{if(!user)chart.setOption({geo:{center:e.detail==='dxb'?[38,36]:[18,44],zoom:3.9}})});
    new ResizeObserver(()=>chart&&chart.resize()).observe(box);
  }
  async function start(){
    if(started) return; started=true;
    try{
      if(!window.echarts) await load('https://cdnjs.cloudflare.com/ajax/libs/echarts/5.5.0/echarts.min.js');
      if(!window.echarts.getMap('world')) await load('https://cdn.jsdelivr.net/npm/echarts@4.9.0/map/js/world.js');
      build();
    }catch(e){ /* keep the drawn map as a fallback */ }
  }
  const io=new IntersectionObserver(es=>{if(es.some(e=>e.isIntersecting)){io.disconnect();start()}},{rootMargin:'600px 0px'});
  io.observe(route||box);
})();

/* ===================== SERVICES hero: interactive 3D network ===================== */
(function(){
  const cv=document.querySelector('.svh-net'); if(!cv) return;
  const hero=cv.closest('.sv-hero'), ctx=cv.getContext('2d');
  const reduce=matchMedia('(prefers-reduced-motion:reduce)').matches;
  const small=()=>innerWidth<700;
  // seeded random so the network looks the same on every visit
  let seed=21; const rnd=()=>(seed=(seed*16807)%2147483647)/2147483647;
  const gauss=()=>{let u=0,v=0;while(!u)u=rnd();while(!v)v=rnd();return Math.sqrt(-2*Math.log(u))*Math.cos(2*Math.PI*v)};
  const M=small()?120:210, TAU=Math.PI*2;
  const LABELS=['Service desk','Field engineer','Data centre','Retail store','Head office','Warehouse','Branch office','Network core','Cloud','Deployment hub','Support queue','Spares depot','NOC','Remote site','Client site','Rollout team','Asset store','Recycling centre','Lab','Dispatch'];
  const N=[];
  for(let i=0;i<M;i++){
    let x=gauss(),y=gauss(),z=gauss();const l=Math.hypot(x,y,z)||1;const r=Math.sqrt(.35+.65*rnd());
    N.push({p:[x/l*r*1.55+(small()?0:.35),y/l*r*.78,z/l*r*.95],ph:[rnd()*TAU,rnd()*TAU,rnd()*TAU],hub:rnd()<.09,ox:0,oy:0,sx:0,sy:0,d:0,lit:0,nb:[]});
  }
  let li=0; N.forEach(n=>{if(n.hub)n.label=LABELS[li++%LABELS.length]});
  const E=[], seen=new Set();
  N.forEach((a,i)=>{
    const ds=N.map((b,j)=>[Math.hypot(a.p[0]-b.p[0],a.p[1]-b.p[1],a.p[2]-b.p[2]),j]).sort((x,y)=>x[0]-y[0]);
    for(let k=1;k<=3;k++){const [d,j]=ds[k];if(d<.42){const key=i<j?i+'-'+j:j+'-'+i;if(!seen.has(key)){seen.add(key);E.push([Math.min(i,j),Math.max(i,j)]);a.nb.push(j);N[j].nb.push(i)}}}
  });
  const pulses=[]; for(let k=0;k<(small()?40:80);k++) pulses.push({e:Math.floor(rnd()*E.length),s:rnd(),v:.12+rnd()*.25,dir:rnd()<.5});
  // glow sprite
  const spr=document.createElement('canvas');spr.width=spr.height=64;{const g=spr.getContext('2d'),gr=g.createRadialGradient(32,32,0,32,32,32);gr.addColorStop(0,'rgba(255,255,255,1)');gr.addColorStop(.25,'rgba(255,255,255,.45)');gr.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=gr;g.fillRect(0,0,64,64)}
  const tint={};const sprite=c=>{if(tint[c])return tint[c];const t=document.createElement('canvas');t.width=t.height=64;const g=t.getContext('2d');g.drawImage(spr,0,0);g.globalCompositeOperation='source-in';g.fillStyle=c;g.fillRect(0,0,64,64);return tint[c]=t};
  const col=(x,W)=>{const t=Math.max(0,Math.min(1,x/W));const A=[160,130,255],B=[60,140,255],C=[110,225,245];const m=t<.5?[A,B,t*2]:[B,C,t*2-1];return m[0].map((v,i)=>Math.round(v+(m[1][i]-v)*m[2]))};
  let W=0,H=0,dpr=1;
  function size(){const r=hero.getBoundingClientRect();dpr=Math.min(2,devicePixelRatio||1);W=r.width;H=r.height;cv.width=W*dpr;cv.height=H*dpr;ctx.setTransform(dpr,0,0,dpr,0,0)}
  size(); new ResizeObserver(size).observe(hero);
  // pointer state
  const mouse={x:-1e4,y:-1e4,in:false}; let yawU=0,pitchU=0,vy=0,vp=0,drag=null,moved=0,hover=-1;
  const waves=[];
  const local=e=>{const r=cv.getBoundingClientRect();return[e.clientX-r.left,e.clientY-r.top]};
  const onUI=e=>e.target.closest('a,button,input,.svh-copy h1,.svh-copy p');
  hero.classList.add('grab');
  hero.addEventListener('pointermove',e=>{const [x,y]=local(e);mouse.x=x;mouse.y=y;mouse.in=true;
    if(drag){const dx=x-drag.x,dy=y-drag.y;moved+=Math.abs(dx)+Math.abs(dy);vy=dx*.004;vp=dy*.003;yawU+=vy;pitchU=Math.max(-.6,Math.min(.6,pitchU+vp));drag.x=x;drag.y=y}});
  hero.addEventListener('pointerleave',()=>{mouse.in=false;mouse.x=mouse.y=-1e4;drag=null;hero.classList.remove('grabbing')});
  hero.addEventListener('pointerdown',e=>{if(onUI(e)||e.pointerType==='touch')return;const [x,y]=local(e);drag={x,y};moved=0;hero.classList.add('grabbing','touched')});
  addEventListener('pointerup',e=>{if(!drag)return;hero.classList.remove('grabbing');const was=moved;drag=null;
    if(was<6){const [x,y]=local(e);burst(x,y)}});
  hero.addEventListener('click',e=>{if(e.pointerType==='touch'||(e.pointerType===''&&!onUI(e))){if(onUI(e))return;const [x,y]=local(e);burst(x,y);hero.classList.add('touched')}});
  function nearest(x,y,max){let b=-1,bd=max*max;N.forEach((n,i)=>{const d=(n.sx-x)**2+(n.sy-y)**2;if(d<bd){bd=d;b=i}});return b}
  function burst(x,y){const s=nearest(x,y,220);if(s<0)return;
    const dist=new Array(M).fill(-1);dist[s]=0;const q=[s];while(q.length){const a=q.shift();for(const b of N[a].nb)if(dist[b]<0){dist[b]=dist[a]+1;q.push(b)}}
    waves.push({t0:performance.now(),dist,x,y})}
  // render
  let run=true,last=performance.now(),T=0;
  new IntersectionObserver(es=>{run=es[0].isIntersecting;if(run){last=performance.now();requestAnimationFrame(tick)}}).observe(hero);
  document.addEventListener('visibilitychange',()=>{if(!document.hidden&&run){last=performance.now();requestAnimationFrame(tick)}});
  function tick(now){
    if(!run||document.hidden) return;
    const dt=Math.min(.05,(now-last)/1000);last=now; if(!reduce) T+=dt;
    if(!drag){yawU+=vy;pitchU+=vp;vy*=.94;vp*=.94;pitchU*=.985}
    const yaw=(reduce?0:.42*Math.sin(TAU*T/16))+yawU, pitch=(reduce?0:.16*Math.sin(TAU*T/16+1.1))-.08+pitchU;
    const cy=Math.cos(yaw),sy=Math.sin(yaw),cp=Math.cos(pitch),sp=Math.sin(pitch);
    const f=Math.min(1.35*H,.85*W), cx=W*(small()?.5:.56), cyy=H*.5;
    const R=small()?90:150;
    for(const n of N){
      const j=reduce?0:.018;
      const X=n.p[0]+j*Math.sin(T*.4+n.ph[0]),Y=n.p[1]+j*Math.sin(T*.35+n.ph[1]),Z=n.p[2]+j*Math.sin(T*.3+n.ph[2]);
      let x=X*cy+Z*sy, z=-X*sy+Z*cy; const y=Y*cp-z*sp; z=Y*sp+z*cp;
      const zc=z+3; let px=cx+x*f/zc, py=cyy+y*f/zc; n.d=Math.max(0,Math.min(1,(3.9-zc)/1.8));
      // cursor pushes nodes gently away
      let tx=0,ty=0; if(mouse.in){const dx=px-mouse.x,dy=py-mouse.y,dd=Math.hypot(dx,dy);if(dd<R&&dd>.01){const k=(1-dd/R)**2*52;tx=dx/dd*k;ty=dy/dd*k}}
      n.ox+=(tx-n.ox)*.12;n.oy+=(ty-n.oy)*.12; n.sx=px+n.ox;n.sy=py+n.oy; n.c=col(n.sx,W);
      n.lit*=Math.pow(.04,dt);
    }
    // waves light nodes in rings
    for(let k=waves.length-1;k>=0;k--){const w=waves[k],age=(now-w.t0)/1000;let alive=false;
      w.dist.forEach((d,i)=>{if(d<0)return;const at=d*.09;if(age>=at&&age<at+.12)N[i].lit=1;if(age<at+.2)alive=true});
      if(!alive)waves.splice(k,1)}
    hover=mouse.in&&!drag?nearest(mouse.x,mouse.y,22):-1;
    const hl=new Set(hover>=0?[hover,...N[hover].nb]:[]);
    ctx.clearRect(0,0,W,H);
    ctx.globalCompositeOperation='lighter';
    // links
    ctx.lineWidth=1;
    for(const [a,b] of E){const A=N[a],B=N[b];const d=(A.d+B.d)/2;const lit=Math.max(A.lit,B.lit);const h=hl.has(a)&&hl.has(b)&&(a===hover||b===hover);
      const c=A.c;ctx.strokeStyle=`rgba(${c[0]},${c[1]},${c[2]},${(h?.9:.1+.3*d)+lit*.6})`;ctx.lineWidth=h?1.6:1;
      ctx.beginPath();ctx.moveTo(A.sx,A.sy);ctx.lineTo(B.sx,B.sy);ctx.stroke()}
    // lines to cursor
    if(mouse.in&&!drag){for(const n of N){const dd=Math.hypot(n.sx-mouse.x,n.sy-mouse.y);if(dd<R*1.1){const c=n.c;ctx.strokeStyle=`rgba(${c[0]},${c[1]},${c[2]},${(1-dd/(R*1.1))*.55})`;ctx.lineWidth=1;ctx.beginPath();ctx.moveTo(mouse.x,mouse.y);ctx.lineTo(n.sx,n.sy);ctx.stroke()}}
      const g=sprite('rgb(120,200,255)');ctx.globalAlpha=.5;ctx.drawImage(g,mouse.x-20,mouse.y-20,40,40);ctx.globalAlpha=1}
    // pulses travelling along links
    for(const p of pulses){if(!reduce)p.s+=p.v*dt;if(p.s>1){p.s=0;p.e=Math.floor(Math.random()*E.length);p.dir=Math.random()<.5}
      let [a,b]=E[p.e];if(p.dir)[a,b]=[b,a];const A=N[a],B=N[b];const fade=Math.sin(Math.PI*p.s);const d=(A.d+B.d)/2;
      for(let k=0;k<4;k++){const s=Math.max(0,p.s-k*.05);const x=A.sx+(B.sx-A.sx)*s,y=A.sy+(B.sy-A.sy)*s;const r=(5+d*6)*(1-k*.2);ctx.globalAlpha=fade*(1-k*.25)*(.5+.5*d);ctx.drawImage(sprite('rgb(235,245,255)'),x-r,y-r,r*2,r*2)}}
    ctx.globalAlpha=1;
    // nodes
    for(const [i,n] of N.entries()){const h=hl.has(i);const big=i===hover;const c=n.c,cs=`rgb(${c[0]},${c[1]},${c[2]})`;
      const r=(n.hub?2.4:1.3)+2.2*n.d+(h?1.5:0)+(big?2:0)+n.lit*2.5;
      const a=Math.min(1,.45+.6*n.d+(h?.4:0)+n.lit);
      ctx.globalAlpha=a*(n.hub?.9:.55);const gr=r*(n.hub?6:4.5)+n.lit*16;ctx.drawImage(sprite(cs),n.sx-gr,n.sy-gr,gr*2,gr*2);
      ctx.globalAlpha=a;ctx.fillStyle=n.lit>.3?'#fff':cs;ctx.beginPath();ctx.arc(n.sx,n.sy,r,0,TAU);ctx.fill();
      if(n.hub){ctx.globalAlpha=a*.5;ctx.strokeStyle=cs;ctx.lineWidth=1;ctx.beginPath();ctx.arc(n.sx,n.sy,r+5+3*Math.sin(T*2+i),0,TAU);ctx.stroke()}}
    ctx.globalAlpha=1;ctx.globalCompositeOperation='source-over';
    // hover label
    if(hover>=0){const n=N[hover];const t=n.label||`Node ${String(hover+1).padStart(3,'0')} · ${n.nb.length} links`;
      ctx.font='600 12px Inter,system-ui,sans-serif';const w=ctx.measureText(t).width+20;let x=n.sx+14,y=n.sy-34;if(x+w>W-8)x=n.sx-14-w;if(y<8)y=n.sy+14;
      ctx.fillStyle='rgba(8,18,40,.88)';ctx.strokeStyle='rgba(143,192,255,.45)';ctx.beginPath();ctx.roundRect?ctx.roundRect(x,y,w,26,13):ctx.rect(x,y,w,26);ctx.fill();ctx.stroke();
      ctx.fillStyle='#fff';ctx.fillText(t,x+10,y+17)}
    requestAnimationFrame(tick);
  }
  requestAnimationFrame(tick);
})();

/* ===================== PORTFOLIO v2 ===================== */
(function(){
  if(!document.querySelector('.pfc')) return;
  const board=document.querySelector('.fb')||document.createElement('div');
  const reduce=matchMedia('(prefers-reduced-motion:reduce)').matches;
  const ABC=' ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789/&·.';
  const COLS=[['fb-cli',12],['fb-loc',8],['fb-svc',13],['fb-sla',8],['fb-st',7]];

  /* ---- 1. split-flap board ---- */
  const rows=[...board.querySelectorAll('.fb-row')].map(r=>{
    const groups=COLS.map(([cls,n])=>{const g=document.createElement('span');g.className='fb-f '+cls;g.setAttribute('aria-hidden','true');
      const cells=[];for(let i=0;i<n;i++){const c=document.createElement('span');c.className='fb-c';const s=document.createElement('span');s.textContent=' ';c.appendChild(s);g.appendChild(c);cells.push(s)}
      r.appendChild(g);return {cells,n}});
    return {el:r,groups,data:JSON.parse(r.dataset.cells)}});
  function flipTo(span,ch,delay){
    if(reduce){span.textContent=ch;return}
    const cur=span.textContent; if(cur===ch&&!span._busy) return;
    span._busy=true; let steps=4+Math.floor(Math.random()*7); const box=span.parentElement;
    setTimeout(function tick(){
      const next=steps<=0?ch:ABC[Math.floor(Math.random()*ABC.length)];
      span.textContent=next; box.classList.remove('fl'); void box.offsetWidth; box.classList.add('fl');
      if(steps-->0) setTimeout(tick,55); else span._busy=false;
    },delay);
  }
  function setRow(r,vals,base=0){r.groups.forEach((g,k)=>{const v=(vals[k]||'').toUpperCase().padEnd(g.n).slice(0,g.n);
    g.cells.forEach((s,i)=>flipTo(s,v[i],base+k*90+i*28))})}
  let started=false;
  const io=new IntersectionObserver(es=>{if(es[0].isIntersecting&&!started){started=true;rows.forEach((r,i)=>setRow(r,r.data,600+i*260));setTimeout(loop,6500)}},{threshold:.2});
  if(board.isConnected) io.observe(board);
  // every few seconds one row re-flips its status, like a live board
  const ALT={'CLOSED':'DONE','SLA MET':'CLOSED','OPEN':'NEXT'};
  let li=0;
  function loop(){
    if(!document.hidden){
      const r=rows[li%rows.length]; li++;
      const v=[...r.data]; if(!r._alt) v[4]=ALT[v[4]]||v[4];
      r._alt=!r._alt; setRow(r,v);
    }
    setTimeout(loop,3200);
  }
  rows.forEach(r=>r.el.addEventListener('mouseenter',()=>{if(!reduce)setRow(r,r.data)}));

  /* ---- clocks ---- */
  const fm={},f=tz=>(fm[tz]=fm[tz]||new Intl.DateTimeFormat('en-GB',{timeZone:tz,hour:'2-digit',minute:'2-digit',hourCycle:'h23'}));
  const tick=()=>document.querySelectorAll('.fb-t[data-tz],.cv-t[data-tz]').forEach(e=>{try{e.textContent=f(e.dataset.tz).format(new Date())}catch(_){}});
  tick(); setInterval(tick,15000);

  /* ---- 2. case files: scroll drives the story ---- */
  const cases=[...document.querySelectorAll('.pfc')];
  function upd(){
    const vh=innerHeight;
    cases.forEach(c=>{
      const steps=[...c.querySelectorAll('.cs-step')];
      let st=0;
      steps.forEach((s,i)=>{const r=s.getBoundingClientRect();const on=r.top<vh*.62&&r.bottom>vh*.2;s.classList.toggle('on',on||(i===steps.length-1&&r.top<vh*.62));if(r.top<vh*.62)st=i+1});steps.forEach((s,i)=>s.classList.toggle('done',i<st-1||(i===st-1&&st===steps.length)));
      const cr=c.getBoundingClientRect(); if(cr.top<vh*.8&&st===0) st=1;
      if(st!==c._st){c._st=st;c.classList.toggle('st1',st>=1);c.classList.toggle('st2',st>=2);c.classList.toggle('st3',st>=3);c.querySelectorAll('.cv-ph').forEach(f=>f.classList.toggle('on',+f.dataset.s===Math.max(1,st)))}
      const first=steps[0].getBoundingClientRect(),last=steps[steps.length-1].getBoundingClientRect();
      const p=Math.max(0,Math.min(1,(vh*.62-first.top)/(last.top-first.top||1)));
      c.querySelector('.cv-ring').style.setProperty('--p',(st>=3?1:p*.999).toFixed(3));
    });
  }
  let raf=0; const req=()=>{if(!raf)raf=requestAnimationFrame(()=>{raf=0;upd()})};
  addEventListener('scroll',req,{passive:true}); addEventListener('resize',req); upd();

  /* ---- 3. industries panels ---- */
  const ps=[...document.querySelectorAll('.ix-p')];
  const open=p=>ps.forEach(x=>x.classList.toggle('on',x===p));
  ps.forEach(p=>{p.addEventListener('mouseenter',()=>{if(matchMedia('(hover:hover)').matches)open(p)});p.addEventListener('focus',()=>open(p));p.addEventListener('click',()=>open(p))});

  /* ---- 4. client spotlight ---- */
  const stage=document.querySelector('.cw-stage');
  if(stage&&matchMedia('(hover:hover)').matches){
    const fill=stage.querySelector('.cw-fill'); let tr=0,cr=0,tx=0,ty=0,cx=0,cy=0,a=0;
    stage.addEventListener('pointermove',e=>{const r=stage.getBoundingClientRect();tx=e.clientX-r.left;ty=e.clientY-r.top;tr=Math.min(220,r.width*.18);if(!a)a=requestAnimationFrame(anim)});
    stage.addEventListener('pointerleave',()=>{tr=0;if(!a)a=requestAnimationFrame(anim)});
    function anim(){a=0;cx+=(tx-cx)*.18;cy+=(ty-cy)*.18;cr+=(tr-cr)*.14;
      fill.style.setProperty('--mx',cx.toFixed(1)+'px');fill.style.setProperty('--my',cy.toFixed(1)+'px');fill.style.setProperty('--r',cr.toFixed(1)+'px');
      if(Math.abs(tx-cx)>.5||Math.abs(ty-cy)>.5||Math.abs(tr-cr)>.5)a=requestAnimationFrame(anim)}
  }

  /* ---- 5. ticket builder ---- */
  const tk=document.querySelector('.tk'); if(!tk) return;
  const state={service:'',sla:'',loc:''};
  const out=k=>tk.querySelector(`[data-o="${k}"]`), ticket=tk.querySelector('.tk-ticket'), bar=tk.querySelector('.tk-bar'), no=tk.querySelector('.tk-no');
  const hash=s=>{let h=2166136261;for(const ch of s){h^=ch.charCodeAt(0);h=Math.imul(h,16777619)}return h>>>0};
  function barcode(str){let h=hash(str),x=4,html='';
    while(x<236){h=Math.imul(h^(h>>>13),1597334677)>>>0;const w=1+(h%4),gap=1+((h>>>4)%3);if(x+w>236)break;html+=`<rect x="${x}" y="0" width="${w}" height="46"/>`;x+=w+gap}
    bar.innerHTML=html}
  function render(print){
    out('service').textContent=state.service; out('sla').textContent=state.sla;
    out('loc').textContent=state.loc.trim()||'To be confirmed';
    const key=state.service+'|'+state.sla+'|'+state.loc.trim().toLowerCase();
    no.textContent='FX-'+String(hash(key)%100000).padStart(5,'0'); barcode(key);
    if(print&&!reduce){ticket.classList.remove('print');void ticket.offsetWidth;ticket.classList.add('print')}
  }
  tk.querySelectorAll('.tk-chips').forEach(g=>{const k=g.dataset.f;const on=g.querySelector('.on');state[k]=on?on.dataset.v:'';
    g.addEventListener('click',e=>{const b=e.target.closest('.tk-chip');if(!b)return;
      g.querySelectorAll('.tk-chip').forEach(x=>{x.classList.toggle('on',x===b);x.setAttribute('aria-pressed',x===b)});state[k]=b.dataset.v;render(true)})});
  const loc=tk.querySelector('#tk-loc'); let lt=0;
  loc.addEventListener('input',()=>{state.loc=loc.value;render(false);clearTimeout(lt);lt=setTimeout(()=>render(true),700)});
  tk.querySelector('.tk-send').addEventListener('click',()=>{try{sessionStorage.setItem('fxTicket',JSON.stringify({service:state.service,sla:state.sla,loc:state.loc.trim()}))}catch(_){}});
  render(false);
  new IntersectionObserver((es,o)=>{if(es[0].isIntersecting){render(true);o.disconnect()}},{threshold:.4}).observe(ticket);
})();

/* contact form: pick up a ticket opened on the portfolio page */
(function(){
  const sv=document.getElementById('f-service'); if(!sv) return;
  let t=null; try{t=JSON.parse(sessionStorage.getItem('fxTicket')||'null');sessionStorage.removeItem('fxTicket')}catch(_){}
  if(!t) return;
  const pick=(sel,v)=>{if(!sel||!v)return;const o=[...sel.options].find(o=>o.textContent.trim()===v);if(o)sel.value=o.value};
  pick(sv,t.service); pick(document.getElementById('f-sla'),t.sla);
  const l=document.getElementById('f-loc'); if(l&&t.loc) l.value=t.loc;
})();

/* ===================== CONTACT v2 ===================== */
(function(){
  const hero=document.querySelector('.ct-hero'); if(!hero) return;
  // live clocks (hero card + office cards)
  const fm={},f=tz=>(fm[tz]=fm[tz]||new Intl.DateTimeFormat('en-GB',{timeZone:tz,hour:'2-digit',minute:'2-digit',hourCycle:'h23'}));
  const tick=()=>document.querySelectorAll('.cth-t[data-tz],.oc-t[data-tz]').forEach(e=>{try{e.textContent=f(e.dataset.tz).format(new Date())}catch(_){}});
  tick(); setInterval(tick,15000);
  // route cards preselect the topic in the form
  document.querySelectorAll('.rt-go[data-topic]').forEach(a=>a.addEventListener('click',()=>{
    const r=document.getElementById('t'+a.dataset.topic); if(r){r.checked=true;r.dispatchEvent(new Event('change',{bubbles:true}))}
  }));
  // play background videos only while on screen
  document.querySelectorAll('.nx-video,.cth-video').forEach(v=>{
    new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){const p=v.play();p&&p.catch(()=>{})}else v.pause()}),{threshold:.05}).observe(v);
  });
})();



/* ===================== CONTACT: guided request builder ===================== */
(function(){
  const box=document.getElementById('rq'); if(!box) return;
  const f=box.querySelector('#rq-form'), track=box.querySelector('.rq-track'), vp=box.querySelector('.rq-viewport');
  const steps=[...box.querySelectorAll('.rq-step')], prog=[...box.querySelectorAll('.rq-prog li')];
  const back=box.querySelector('.rq-back'), next=box.querySelector('.rq-next'), no=box.querySelector('.rq-stepno'), bar=box.querySelector('.rq-bar');
  const reduce=matchMedia('(prefers-reduced-motion:reduce)').matches;
  let cur=0;
  const val=n=>{const el=f.querySelector(`[name="${n}"]:checked`);return el?el.value:''};
  const vals=n=>[...f.querySelectorAll(`[name="${n}"]:checked`)].map(e=>e.value);
  const isPartner=()=>/Partnership|engineer/.test(val('topic'));

  function fit(){vp.style.height=steps[cur].offsetHeight+'px'}
  function go(i,focus=true){
    cur=Math.max(0,Math.min(steps.length-1,i));
    track.style.transform=`translateX(${-cur*100}%)`;
    steps.forEach((s,k)=>{s.classList.toggle('cur',k===cur);s.inert=k!==cur;s.classList.remove('err')});
    prog.forEach((p,k)=>{p.classList.toggle('on',k===cur);p.classList.toggle('done',k<cur)});
    bar.style.setProperty('--p',((cur+1)/steps.length*100)+'%');
    no.textContent=cur<4?`Step ${cur+1} of 4`:'Review';
    back.disabled=cur===0; box.classList.toggle('last',cur===steps.length-1);
    if(cur===4) review();
    fit();
    if(focus){const r=box.getBoundingClientRect();if(r.top<70||r.top>innerHeight*.5)box.scrollIntoView({behavior:reduce?'auto':'smooth',block:'start'});
      const first=steps[cur].querySelector('input:not([type=hidden]),textarea,button');setTimeout(()=>{try{first&&first.focus({preventScroll:true})}catch(_){}},reduce?0:450)}
  }
  function check(i){
    const st=steps[i];let ok=true;
    if(i===0) ok=!!val('topic');
    if(i===1) ok=isPartner()||vals('service').length>0;
    if(i===3){
      st.querySelectorAll('.rq-f,.rq-check').forEach(x=>x.classList.remove('bad'));
      [['name',v=>v.trim().length>1],['email',v=>/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v.trim())],['message',v=>v.trim().length>4]].forEach(([n,t])=>{const el=f.elements[n];if(!t(el.value)){ok=false;el.closest('.rq-f').classList.add('bad')}});
      if(!f.elements.consent.checked){ok=false;f.elements.consent.closest('.rq-check').classList.add('bad')}
    }
    st.classList.toggle('err',!ok);
    if(!ok){fit();const b=st.querySelector('.bad input,.bad textarea');b&&b.focus()}
    return ok;
  }
  next.addEventListener('click',()=>{if(check(cur))go(cur+1)});
  back.addEventListener('click',()=>go(cur-1));
  f.addEventListener('keydown',e=>{if(e.key==='Enter'&&e.target.tagName==='INPUT'&&!e.target.classList.contains('rq-site-in')){e.preventDefault();cur<4?next.click():f.requestSubmit()}});
  // topic: adapt step 2, then move on
  f.querySelectorAll('[name=topic]').forEach(r=>r.addEventListener('change',()=>{
    const p=isPartner();box.querySelector('.rq-l2').textContent=p?'Which areas interest you?':'Which services do you need?';
    box.querySelector('.rq-sla-wrap').hidden=p;
    if(cur===0&&!r._silent) setTimeout(()=>go(1),reduce?0:320);
  }));
  // "Not sure yet" is exclusive
  f.querySelectorAll('[name=service]').forEach(c=>c.addEventListener('change',()=>{
    if(!c.checked) return;
    if(c.value==='Not sure yet') f.querySelectorAll('[name=service]').forEach(o=>{if(o!==c)o.checked=false});
    else {const u=f.querySelector('[name=service][value="Not sure yet"]');u.checked=false}
    steps[1].classList.remove('err');
  }));
  // sites as chips
  const chips=box.querySelector('.rq-chips'), sin=box.querySelector('.rq-site-in'), all=box.querySelector('#f-loc-all');
  const sites=[];
  const esc=t=>t.replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
  function draw(){chips.innerHTML=sites.map((t,i)=>`<span class="rq-chip">${esc(t)}<button type="button" data-i="${i}" aria-label="Remove ${esc(t)}"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round"><path d="M6 6l12 12M18 6 6 18"/></svg></button></span>`).join('');all.value=sites.join('; ');fit()}
  function add(){const t=sin.value.replace(/[,;]+$/,'').trim();if(t&&!sites.includes(t)&&sites.length<20){sites.push(t);draw()}sin.value=''}
  sin.addEventListener('keydown',e=>{if(e.key==='Enter'||e.key===','){e.preventDefault();add()}else if(e.key==='Backspace'&&!sin.value&&sites.length){sites.pop();draw()}});
  sin.addEventListener('blur',add);
  box.querySelector('.rq-add').addEventListener('click',()=>{add();sin.focus()});
  chips.addEventListener('click',e=>{const b=e.target.closest('button[data-i]');if(b){sites.splice(+b.dataset.i,1);draw();sin.focus()}});
  // message counter
  const msg=f.elements.message, cnt=box.querySelector('.rq-count');
  msg.addEventListener('input',()=>{cnt.textContent=`${msg.value.length} / 1500`;msg.closest('.rq-f').classList.remove('bad')});
  f.querySelectorAll('.rq-f input').forEach(i=>i.addEventListener('input',()=>i.closest('.rq-f').classList.remove('bad')));
  f.elements.consent.addEventListener('change',()=>f.elements.consent.closest('.rq-check').classList.remove('bad'));
  // review
  function data(){
    const p=isPartner();
    const rows=[[0,'Request',val('topic')],[1,p?'Areas':'Services',vals('service').join(', ')||'—']];
    if(!p) rows.push([1,'Service level',val('sla')]);
    rows.push([2,'Sites',sites.join(' · ')||'To be confirmed'],[2,'Number of sites',val('sites')],[2,'Start',val('when')]);
    const e=f.elements;
    rows.push([3,'Contact',[e.name.value.trim(),e.email.value.trim(),e.company.value.trim(),e.phone.value.trim()].filter(Boolean).join('\n')+`\nPrefers ${val('pref').toLowerCase()}`],[3,'Message',e.message.value.trim()]);
    return rows;
  }
  function mailto(){
    const rows=data(), body=rows.map(([,k,v])=>`${k}: ${v}`).join('\n');
    return `mailto:WeCare@fixoreit.com?subject=${encodeURIComponent('Quote request: '+(val('topic')||'New request')+' ('+(f.elements.company.value.trim()||f.elements.name.value.trim())+')')}&body=${encodeURIComponent(body)}`;
  }
  function review(){
    const dl=box.querySelector('.rq-sum');
    dl.innerHTML=data().map(([s,k,v])=>`<div><dt>${esc(k)}</dt><dd>${esc(k==='Message'&&v.length>220?v.slice(0,220)+'…':v)}</dd><button type="button" data-go="${s}">Edit</button></div>`).join('');
    box.querySelector('.rq-mailto').href=mailto();
  }
  box.querySelector('.rq-sum').addEventListener('click',e=>{const b=e.target.closest('[data-go]');if(b)go(+b.dataset.go)});
  // send (no server is connected yet: post the fields to your form backend here)
  const hash=s=>{let h=2166136261;for(const c of s){h^=c.charCodeAt(0);h=Math.imul(h,16777619)}return h>>>0};
  f.addEventListener('submit',e=>{
    e.preventDefault(); for(let i=0;i<4;i++){if(!check(i)){go(i);check(i);return}}
    box.querySelector('.rq-nm').textContent=f.elements.name.value.trim().split(/\s+/)[0]||'there';
    box.querySelector('.rq-refno').textContent='FX-'+String(hash(f.elements.email.value+Date.now())%100000).padStart(5,'0');
    box.querySelector('.rq-mailto2').href=mailto();
    box.classList.add('is-sent'); vp.style.height=''; box.scrollIntoView({behavior:reduce?'auto':'smooth',block:'center'});
  });
  box.querySelector('.rq-again').addEventListener('click',()=>{f.reset();sites.length=0;draw();cnt.textContent='0 / 1500';box.classList.remove('is-sent');go(0)});
  // route cards on this page choose the topic and open step 2
  document.querySelectorAll('.rt-go[data-topic]').forEach(a=>a.addEventListener('click',()=>{const r=document.getElementById('t'+a.dataset.topic);if(r){r._silent=true;r.checked=true;r.dispatchEvent(new Event('change'));r._silent=false;setTimeout(()=>go(1,false),500)}}));
  // prefill: portfolio ticket (sessionStorage) or ?service=&sla=&location=
  let t=null; try{t=JSON.parse(sessionStorage.getItem('fxTicket')||'null');sessionStorage.removeItem('fxTicket')}catch(_){}
  const q=new URLSearchParams(location.search); t=t||{service:q.get('service'),sla:q.get('sla'),loc:q.get('location')};
  if(t&&(t.service||t.sla||t.loc)){
    const tick=(n,v)=>{const el=v&&[...f.querySelectorAll(`[name="${n}"]`)].find(o=>o.value===v);if(el)el.checked=true;return !!el};
    const r=f.querySelector('#t0'); r._silent=true; r.checked=true; r.dispatchEvent(new Event('change')); r._silent=false;
    tick('service',t.service); tick('sla',t.sla);
    if(t.loc){sites.push(...String(t.loc).split(/[;]+/).map(x=>x.trim()).filter(Boolean));draw()}
  }
  new ResizeObserver(()=>{if(!box.classList.contains('is-sent'))fit()}).observe(steps[0].parentElement);
  addEventListener('resize',fit);
  go(0,false);
})();

/* ===================== ABOUT: story text types itself out (replays on each entry) ===================== */
(function(){
  const wrap=document.querySelector('.st-copy'); if(!wrap) return;
  const reduce=matchMedia('(prefers-reduced-motion:reduce)').matches; if(reduce) return;
  const els=[wrap.querySelector('.title'),...wrap.querySelectorAll(':scope > p.sub')].filter(Boolean);
  const speeds=[42,9,9];
  const groups=els.map((el,k)=>{
    el.classList.add('tw');
    const chars=[];
    const walk=n=>{[...n.childNodes].forEach(c=>{
      if(c.nodeType===3){const frag=document.createDocumentFragment();
        for(const ch of c.textContent){const s=document.createElement('span');s.className='tc';s.textContent=ch;frag.appendChild(s);chars.push(s)}
        c.replaceWith(frag)}
      else if(c.nodeType===1) walk(c)})};
    walk(el); el.setAttribute('aria-label',el.textContent);
    return {chars,speed:speeds[k]||10};
  });
  let raf=0,gi=0,ci=0,acc=0,last=0,running=false,cur=null;
  const setCur=s=>{if(cur)cur.classList.remove('cur');cur=s;s&&s.classList.add('cur')};
  function step(t){
    if(!last)last=t; acc+=t-last; last=t;
    while(gi<groups.length){
      const g=groups[gi];
      if(ci>=g.chars.length){gi++;ci=0;acc=-260;continue}
      if(acc<g.speed)break;
      acc-=g.speed; const s=g.chars[ci++]; s.classList.add('on'); setCur(s);
    }
    if(gi<groups.length) raf=requestAnimationFrame(step); else {running=false;wrap.classList.add('tw-done')}
  }
  const start=()=>{if(running||gi>=groups.length)return;running=true;last=0;raf=requestAnimationFrame(step)};
  const reset=()=>{cancelAnimationFrame(raf);running=false;gi=0;ci=0;acc=0;setCur(null);wrap.classList.remove('tw-done');groups.forEach(g=>g.chars.forEach(c=>c.classList.remove('on')))};
  new IntersectionObserver(es=>es.forEach(e=>{if(e.intersectionRatio>=.3)start();else if(!e.isIntersecting)reset()}),{threshold:[0,.3]}).observe(wrap);
})();
