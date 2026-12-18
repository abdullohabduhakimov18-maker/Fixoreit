"""Build the lean deploy folder from site/: WebP images, lazy backgrounds and videos, mobile video variants,
minified CSS/JS with cache-busting. Run after build.py. Usage: python3 optimize.py"""
import os, re, shutil, hashlib, subprocess, glob, json
from PIL import Image
SRC, OUT, VOPT = 'site', 'deploy', 'gen/vopt'
PAGES = ['index.html', 'about.html', 'services.html', 'portfolio.html', 'contact.html']
KEEP = {'sw.js_keep', '.git', 'vercel.json', 'README.md', '.vercelignore', '.gitignore', '_source'}
for n in os.listdir(OUT):
    if n not in KEEP:
        p = os.path.join(OUT, n); shutil.rmtree(p) if os.path.isdir(p) else os.remove(p)

def h8(b): return hashlib.sha1(b).hexdigest()[:8]
img_map = {}   # 'assets/img/x-lg.jpg' -> 'assets/img/x-lg.webp'
def webp(rel):
    if rel in img_map: return img_map[rel]
    src = os.path.join(SRC, rel)
    if not os.path.isfile(src): return rel
    new = re.sub(r'\.(jpe?g|png)$', '.webp', rel)
    dst = os.path.join(OUT, new); os.makedirs(os.path.dirname(dst) or OUT, exist_ok=True)
    im = Image.open(src); im = im.convert('RGBA' if im.mode in ('RGBA', 'LA', 'P') else 'RGB')
    if im.width > 1920: im = im.resize((1920, round(im.height * 1920 / im.width)), Image.LANCZOS)
    im.save(dst, 'WEBP', quality=74, method=5)
    img_map[rel] = new; return new

def mvar(rel):
    """phone-sized sibling of an output image: x-lg.webp -> x-md.webp (960w), other wide images -> x-m.webp (760w)"""
    src = os.path.join(OUT, rel)
    if not os.path.isfile(src) or not rel.endswith('.webp') or rel.endswith('-md.webp'): return None
    if rel.endswith('-lg.webp'): new, w, q = rel[:-8] + '-md.webp', 960, 70
    else: new, w, q = rel[:-5] + '-m.webp', 760, 64
    dst = os.path.join(OUT, new)
    if not os.path.isfile(dst):
        im = Image.open(src)
        if im.width <= w + 100: return None
        im.resize((w, round(im.height * w / im.width)), Image.LANCZOS).save(dst, 'WEBP', quality=q, method=5)
    return new

def copy(rel):
    s, d = os.path.join(SRC, rel), os.path.join(OUT, rel)
    if os.path.isfile(s): os.makedirs(os.path.dirname(d) or OUT, exist_ok=True); shutil.copy2(s, d)

IMG_RE = re.compile(r'((?:assets/)?(?:img/)?[A-Za-z0-9_./-]+\.(?:jpe?g|png))')
def swap_imgs(text, base=''):
    def r(m):
        p = m.group(1)
        rel = os.path.normpath(os.path.join(base, p)) if base else p
        if not os.path.isfile(os.path.join(SRC, rel)): return p
        if re.search(r'(favicon|apple-touch-icon)', rel): copy(rel); return p   # icons stay PNG for iOS
        new = webp(rel)
        return os.path.relpath(new, base) if base else new
    return IMG_RE.sub(r, text)

videos = set()
def video_tag(m, eager):
    tag, body = m.group(1), m.group(2)
    srcs = re.findall(r'<source src="([^"]+\.mp4)"', body)
    for s in srcs: videos.add(s)
    if not srcs: return m.group(0)
    s = srcs[0]; mob = s[:-4] + '-m.mp4'
    tag = re.sub(r'\spreload="[^"]*"', '', tag)
    pm = re.search(r'\sposter="([^"]+)"', tag); poster = pm.group(1) if pm else None
    pmob = mvar(poster) if poster else None
    if poster: tag = tag.replace(pm.group(0), '')
    if eager:
        # poster drawn as a CSS background (phone-sized on phones); the video itself loads after the page is ready
        tag = tag.replace('<video', '<video data-hero preload="none"', 1)
        if poster:
            hero_posters.append((poster, pmob or poster))
            tag = tag.replace('<video', f'<video style="--bg:url(/{poster});--bgm:url(/{pmob or poster})"', 1)
    else:
        auto = ' autoplay' in tag
        tag = tag.replace(' autoplay', '')
        tag = tag.replace('<video', '<video data-lazy preload="none"' + (' data-autoplay' if auto else ''), 1)
        if poster:
            tag = tag.replace('<video', f'<video data-poster="{poster}"' + (f' data-posterm="{pmob}"' if pmob else ''), 1)
    body = f'<source data-src="{mob}" type="video/mp4" media="(max-width:700px)"><source data-src="{s}" type="video/mp4">'
    return tag + body + '</video>'

# self-hosted font (was Google Fonts: two extra servers and a render-blocking request)
os.makedirs(os.path.join(OUT, 'assets/fonts'), exist_ok=True)
for f in ('pjs-latin.woff2', 'pjs-latin-ext.woff2'): shutil.copy2(os.path.join('gen/fonts', f), os.path.join(OUT, 'assets/fonts', f))
FF = '@font-face{font-family:"Plus Jakarta Sans";font-style:normal;font-display:swap;font-weight:200 800;src:url(fonts/%s) format("woff2");unicode-range:%s}\n'
FONT_CSS = (FF % ('pjs-latin.woff2', 'U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD')
          + FF % ('pjs-latin-ext.woff2', 'U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+1D00-1DBF,U+1E00-1E9F,U+1EF2-1EFF,U+2020,U+20A0-20AB,U+20AD-20C0,U+2113,U+2C60-2C7F,U+A720-A7FF'))
EXTRA_CSS = '''
/* deploy: above-the-fold backgrounds and hero posters, phone-sized on phones */
[style*="--bg:"]{background-image:var(--bg)!important}
@media (max-width:700px){[style*="--bgm:"]{background-image:var(--bgm)!important}}
video[style*="--bg:"]{background-size:cover;background-position:center;background-repeat:no-repeat}
.lite #vid-toggle{display:none}
'''
hero_posters = []

# CSS / JS: minify + hash
assets = {}
for rel, loader in (('assets/site.css', 'css'), ('assets/site.js', 'js')):
    txt = open(os.path.join(SRC, rel), encoding='utf-8').read()
    if loader == 'css': txt = FONT_CSS + swap_imgs(txt, 'assets') + EXTRA_CSS
    tmp = os.path.join(OUT, rel); os.makedirs(os.path.dirname(tmp), exist_ok=True)
    os.makedirs('gen/min', exist_ok=True); srcf = os.path.join('gen/min', os.path.basename(rel))
    open(srcf, 'w', encoding='utf-8').write(txt)
    subprocess.run(['/opt/npm-tools/node_modules/.bin/esbuild', srcf, '--minify',
                    '--target=es2020' if loader == 'js' else '--target=chrome100,safari15,firefox100',
                    '--log-level=warning', f'--outfile={tmp}'], check=True)
    if loader == 'css':
        import purgecss
        known = purgecss.known_tokens([os.path.join(SRC, p) for p in PAGES], [os.path.join(SRC, 'assets/site.js')])
        before = os.path.getsize(tmp)
        _css = open(tmp, encoding='utf-8').read()
        open(tmp, 'w', encoding='utf-8').write(purgecss.purge(_css, known))
        print('css', before, '->', os.path.getsize(tmp))
    assets[rel] = rel + '?v=' + h8(open(tmp, 'rb').read())
# CSS may reference images in assets/ (posters, page-hero)
for f in re.findall(r'url\(([^)#]+)\)', open(os.path.join(OUT, 'assets/site.css')).read()):
    f = f.strip('\'"')
    rel = os.path.normpath(os.path.join('assets', f))
    if os.path.isfile(os.path.join(OUT, rel)) or f.startswith('data:') or f.startswith('http'): continue
    if os.path.isfile(os.path.join(SRC, rel)): copy(rel)

for pg in PAGES:
    html = open(os.path.join(SRC, pg), encoding='utf-8').read()
    # absolute social-preview URLs keep jpg
    html = html.replace('https://fixoreit.com/hero-poster.jpg', '@@OG@@')
    html = swap_imgs(html)
    html = html.replace('@@OG@@', 'https://fixoreit.com/hero-poster.jpg')
    mi = html.find('<main'); s1 = html.find('<section', mi); s2 = html.find('<section', s1 + 8)
    if mi < 0 or s1 < 0: s2 = -1
    fold = s2 if s2 > 0 else len(html)
    top, rest = html[:fold], html[fold:]
    # video tags
    vre = re.compile(r'(<video\b[^>]*>)(.*?)</video>', re.S)
    top = vre.sub(lambda m: video_tag(m, True), top)
    rest = vre.sub(lambda m: video_tag(m, False), rest)
    # below the fold: background images load lazily, <img> lazy
    def bgtop(m):
        mv = mvar(m.group(1)); return f'style="--bg:url(/{m.group(1)});--bgm:url(/{mv})"' if mv else m.group(0)
    def bgrest(m):
        mv = mvar(m.group(1)); return f'data-bg="{m.group(1)}"' + (f' data-bgm="{mv}"' if mv else '')
    top = re.sub(r'style="background-image:url\(([^)]+)\)"', bgtop, top)
    rest = re.sub(r'style="background-image:url\(([^)]+)\)"', bgrest, rest)
    rest = re.sub(r'<img(?![^>]*\bloading=)', '<img loading="lazy" decoding="async"', rest)
    html = top + rest
    for rel, v in assets.items(): html = html.replace(f'"{rel}"', f'"{v}"')
    # head: no Google Fonts; preload the font and the first screen's picture; flag slow connections before anything loads
    html = re.sub(r'<link rel="preconnect" href="https://fonts\.[^>]*>\s*', '', html)
    html = re.sub(r'<link href="https://fonts\.googleapis\.com[^>]*>\s*', '', html)
    pre = ['<script>!function(){var c=navigator.connection;if(c&&(c.saveData||/2g|3g/.test(c.effectiveType||"")))document.documentElement.classList.add("lite")}()</script>',
           '<link rel="preload" href="assets/fonts/pjs-latin.woff2" as="font" type="font/woff2" crossorigin>']
    if hero_posters:
        d, m_ = hero_posters[0]
        if m_ != d:
            pre.append(f'<link rel="preload" href="{m_}" as="image" media="(max-width:700px)" fetchpriority="high">')
            pre.append(f'<link rel="preload" href="{d}" as="image" media="(min-width:701px)" fetchpriority="high">')
        else: pre.append(f'<link rel="preload" href="{d}" as="image" fetchpriority="high">')
    else:
        bm = re.search(r'style="--bg:url\(/([^)]+)\);--bgm:url\(/([^)]+)\)"', top)
        if bm:
            pre.append(f'<link rel="preload" href="{bm.group(2)}" as="image" media="(max-width:700px)" fetchpriority="high">')
            pre.append(f'<link rel="preload" href="{bm.group(1)}" as="image" media="(min-width:701px)" fetchpriority="high">')
    hero_posters.clear()
    html = html.replace('<link rel="stylesheet"', '\n'.join(pre) + '\n<link rel="stylesheet"', 1)
    html = re.sub(r'<script src="(assets/site\.js[^"]*)"></script>', r'<script defer src="\1"></script>', html)
    # prefetch a page when the reader hovers or touches its link (Chrome/Edge); the service worker covers the rest
    html = html.replace('</body>', '<script type="speculationrules">{"prefetch":[{"source":"document","where":{"href_matches":"/*"},"eagerness":"moderate"}]}</script>\n</body>', 1)
    # links straight to the clean address Vercel serves (about.html would cost a redirect round trip)
    def clean(m):
        page, tail = m.group(1), m.group(2) or ''
        return f'href="{"/" if page == "index" else "/" + page}{tail}"'
    html = re.sub(r'href="(index|about|services|portfolio|contact)\.html([?#][^"]*)?"', clean, html)
    # poster / og copies
    open(os.path.join(OUT, pg), 'w', encoding='utf-8').write(html)

# media files
for v in videos:
    for name in (v, v[:-4] + '-m.mp4'):
        src = os.path.join(VOPT, os.path.basename(name)); orig = os.path.join(SRC, v)
        if not os.path.isfile(src) or (name == v and os.path.getsize(src) > os.path.getsize(orig)): src = orig   # keep whichever is smaller
        shutil.copy2(src, os.path.join(OUT, name))
shutil.copy2(os.path.join(SRC, 'hero-poster.jpg'), os.path.join(OUT, 'hero-poster.jpg'))  # social preview
# any other file referenced by the pages (svg etc.)
for pg in PAGES:
    t = open(os.path.join(OUT, pg), encoding='utf-8').read()
    for f in set(re.findall(r'(?:src|href|data-src|data-bg|poster)="([^"#:?]+\.(?:svg|webp|ico|png|json|jpg))"', t)):
        if not os.path.isfile(os.path.join(OUT, f)): copy(f)
tot = sum(os.path.getsize(p) for p in glob.glob(OUT + '/**/*', recursive=True) if os.path.isfile(p) and '/.git/' not in p and '/_source/' not in p)
print('images', len(img_map), 'videos', len(videos), 'deploy MB', round(tot / 1e6, 1))

# service worker: repeat visits come from the device; pages still open with no connection
CORE = ['/'] + [v for v in assets.values()] + ['assets/fonts/pjs-latin.woff2', 'assets/logo.webp', 'assets/logo-light.webp']
_hh = hashlib.sha1('|'.join(CORE).encode())
for _f in sorted(glob.glob(OUT + '/**/*', recursive=True)):
    if os.path.isfile(_f) and re.search(r'\.(webp|png|jpg|svg|woff2|css|js)$', _f) and '/.git/' not in _f and '/_source/' not in _f and not _f.endswith('sw.js'):
        _hh.update(open(_f, 'rb').read())
ver = _hh.hexdigest()[:8]
SW = r'''/* Fixore IT service worker (generated by optimize.py) */
const V='fx-%s', CORE=%s;
self.addEventListener('install',e=>{e.waitUntil(caches.open(V).then(c=>c.addAll(CORE)).catch(()=>{}).then(()=>self.skipWaiting()))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==V).map(k=>caches.delete(k)))).then(()=>self.clients.claim()))});
const put=(req,res)=>{if(res&&res.ok&&res.type==='basic'){const c=res.clone();caches.open(V).then(x=>x.put(req,c))}return res};
self.addEventListener('fetch',e=>{
  const r=e.request, u=new URL(r.url);
  if(r.method!=='GET'||u.origin!==location.origin||/\.mp4$/.test(u.pathname)||r.headers.has('range')) return;
  if(r.mode==='navigate'){
    // newest page from the network; if the line is slow or down, the copy saved on this device
    e.respondWith(new Promise(done=>{
      let settled=false; const fin=x=>{if(!settled&&x){settled=true;done(x)}};
      const net=fetch(r).then(res=>{put(r,res.clone());fin(res);return res}).catch(()=>null);
      setTimeout(()=>caches.match(r,{ignoreSearch:true}).then(fin),3500);
      net.then(res=>{if(!res)caches.match(r,{ignoreSearch:true}).then(c=>c||caches.match('/')).then(c=>{if(c)fin(c);else if(!settled){settled=true;done(Response.error())}})});
    }));
    return;
  }
  if(/\.(css|js|woff2|webp|png|jpg|svg)$/.test(u.pathname)){
    // files whose content never changes under the same address: device copy first
    e.respondWith(caches.match(r).then(c=>c||fetch(r).then(res=>put(r,res))));
  }
});
''' % (ver, json.dumps(['/' + c if not c.startswith('/') else c for c in CORE]))
open(os.path.join(OUT, 'sw.js'), 'w').write(SW)
