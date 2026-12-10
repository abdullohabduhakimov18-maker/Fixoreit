"""Build the lean deploy folder from site/: WebP images, lazy backgrounds and videos, mobile video variants,
minified CSS/JS with cache-busting. Run after build.py. Usage: python3 optimize.py"""
import os, re, shutil, hashlib, subprocess, glob
from PIL import Image
SRC, OUT, VOPT = 'site', 'deploy', 'gen/vopt'
PAGES = ['index.html', 'about.html', 'services.html', 'portfolio.html', 'contact.html']
KEEP = {'.git', 'vercel.json', 'README.md', '.vercelignore', '.gitignore', '_source'}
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
    if eager:
        tag = tag.replace('<video', '<video preload="auto"', 1)
        body = f'<source src="{mob}" type="video/mp4" media="(max-width:700px)"><source src="{s}" type="video/mp4">'
    else:
        auto = ' autoplay' in tag
        tag = tag.replace(' autoplay', '')
        tag = tag.replace('<video', '<video data-lazy preload="none"' + (' data-autoplay' if auto else ''), 1)
        body = f'<source data-src="{mob}" type="video/mp4" media="(max-width:700px)"><source data-src="{s}" type="video/mp4">'
    return tag + body + '</video>'

# CSS / JS: minify + hash
assets = {}
for rel, loader in (('assets/site.css', 'css'), ('assets/site.js', 'js')):
    txt = open(os.path.join(SRC, rel), encoding='utf-8').read()
    if loader == 'css': txt = swap_imgs(txt, 'assets')
    tmp = os.path.join(OUT, rel); os.makedirs(os.path.dirname(tmp), exist_ok=True)
    os.makedirs('gen/min', exist_ok=True); srcf = os.path.join('gen/min', os.path.basename(rel))
    open(srcf, 'w', encoding='utf-8').write(txt)
    subprocess.run(['/opt/npm-tools/node_modules/.bin/esbuild', srcf, '--minify',
                    '--target=es2020' if loader == 'js' else '--target=chrome100,safari15,firefox100',
                    '--log-level=warning', f'--outfile={tmp}'], check=True)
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
    rest = re.sub(r'style="background-image:url\(([^)]+)\)"', r'data-bg="\1"', rest)
    rest = re.sub(r'<img(?![^>]*\bloading=)', '<img loading="lazy" decoding="async"', rest)
    html = top + rest
    for rel, v in assets.items(): html = html.replace(f'"{rel}"', f'"{v}"')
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
