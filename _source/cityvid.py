"""About hero: turn the London and Dubai stills into seamless 12 s cinemagraph loops.
London: drifting cloud wisps, shimmering Thames, flickering windows, a plane crossing.
Dubai: drifting cloud and haze, twinkling city lights, traffic streaming on the highway, Burj beacon."""
import sys, subprocess
import numpy as np, cv2

FPS, SECS = 30, 12
N = FPS * SECS
TAU = 2 * np.pi


def pnoise(h, w, seed, beta=2.4, lo=3):
    """Periodic fractal noise (tileable both ways), range ~[-1,1]."""
    r = np.random.default_rng(seed)
    fy = np.fft.fftfreq(h)[:, None] * h
    fx = np.fft.fftfreq(w)[None, :] * w
    f = np.sqrt(fx ** 2 + fy ** 2)
    f[0, 0] = 1
    amp = 1 / f ** (beta / 2)
    amp[f < lo] = 0
    ph = np.exp(1j * r.uniform(0, TAU, (h, w)))
    n = np.real(np.fft.ifft2(amp * ph))
    return (n / (np.abs(n).max() + 1e-9)).astype(np.float32)


def sky_mask(img, thr):
    g = cv2.medianBlur(cv2.cvtColor(img, cv2.COLOR_BGR2GRAY), 5)
    h, w = g.shape
    m = np.zeros((h, w), np.float32)
    below = g < thr
    first = np.where(below.any(0), below.argmax(0), h)
    for x in range(w):
        m[: max(first[x] - 6, 0), x] = 1
    raw = m.copy()
    gf = cv2.GaussianBlur(cv2.medianBlur(cv2.cvtColor(img, cv2.COLOR_BGR2GRAY), 5), (5, 5), 0).astype(np.float32)
    mu = cv2.blur(gf, (9, 9)); sd = np.sqrt(np.maximum(cv2.blur(gf * gf, (9, 9)) - mu * mu, 0))
    detail = cv2.dilate((sd > 9).astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (13, 13))).astype(np.float32)
    m = m * (1 - detail)
    return cv2.GaussianBlur(m, (0, 0), 6), raw


def lights_mask(img, sky, thr=175):
    f = img.astype(np.float32)
    g = f.mean(2)
    local = cv2.blur(g, (31, 31))
    above = cv2.dilate(sky, np.ones((25, 25), np.uint8))
    m = ((g > 110) & (g - local > 30)).astype(np.float32) * (1 - above)
    return cv2.GaussianBlur(m, (3, 3), 0)


def glow(canvas, x, y, col, r, a):
    h, w = canvas.shape[:2]
    x0, x1, y0, y1 = int(max(x - r * 3, 0)), int(min(x + r * 3, w)), int(max(y - r * 3, 0)), int(min(y + r * 3, h))
    if x1 <= x0 or y1 <= y0:
        return
    yy, xx = np.mgrid[y0:y1, x0:x1].astype(np.float32)
    k = np.exp(-((xx - x) ** 2 + (yy - y) ** 2) / (2 * r * r)) * a
    canvas[y0:y1, x0:x1] += k[..., None] * np.array(col, np.float32)


def build(name, src, W, H, out, cfg):
    img = cv2.imread(src)
    img = cv2.resize(img, (W, H), interpolation=cv2.INTER_AREA)
    base = img.astype(np.float32) / 255
    sky, raw = sky_mask(img, cfg['sky_thr'])
    lights = lights_mask(img, raw)
    # clouds: periodic noise, scrolled exactly one tile per loop
    cl = pnoise(H // 4, W // 4, 3, beta=4.0, lo=1)
    cl = cv2.resize(cl, (W, H), interpolation=cv2.INTER_CUBIC)
    cl2 = cv2.resize(pnoise(H // 4, W // 4, 9, beta=3.4, lo=2), (W, H), interpolation=cv2.INTER_CUBIC)
    # twinkle phase per 6px cell
    r = np.random.default_rng(11)
    cells = r.uniform(0, 1, (H // 6 + 1, W // 6 + 1)).astype(np.float32)
    cph = cv2.resize(cells, (W, H), interpolation=cv2.INTER_NEAREST)
    cspd = cv2.resize(r.integers(1, 4, cells.shape).astype(np.float32), (W, H), interpolation=cv2.INTER_NEAREST)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    skyH = cfg.get('sky_fade', 1.0)
    vfade = np.clip(1 - yy / (H * skyH), 0.15, 1)
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}',
                          '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '24',
                          '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out + '.tmp.mp4'], stdin=subprocess.PIPE)
    frames = range(N) if len(sys.argv) < 3 else [int(a) for a in sys.argv[2].split(',')]
    for i in frames:
        t = i / N
        f = base.copy()
        # drifting clouds (two layers, different speeds, both whole tiles per loop)
        c1 = np.roll(cl, int(round(t * W)), axis=1)
        c2 = np.roll(cl2, int(round(-t * W)) * 1, axis=1)
        c = np.clip(c1 * 1.6, -1, 1) * 0.75 + np.clip(c2*1.4,-1,1) * 0.25
        k = 1 + cfg['cloud'] * c * vfade
        f = f * (1 - sky[..., None]) + np.clip(f * k[..., None] + cfg['cloud'] * 0.25 * np.clip(c, 0, 1)[..., None] * vfade[..., None], 0, 1) * sky[..., None]
        # haze band drifting along the horizon
        if 'haze' in cfg:
            y0, y1 = cfg['haze']
            band = np.exp(-((yy - (y0 + y1) / 2) / ((y1 - y0) / 2)) ** 2)
            hz = np.clip(np.roll(cl2, int(round(t * W * 2)), axis=1), 0, 1) * band * 0.18
            f = f + hz[..., None] * np.array(cfg['haze_col'], np.float32)
        # twinkling lights
        tw = 1 + cfg['tw'] * np.sin(TAU * (t * cspd + cph))
        f = f * (1 + (tw - 1) * lights)[..., None]
        # water shimmer
        if 'water' in cfg:
            wy = cfg['water']
            dy = np.clip((yy - wy) / (H - wy), 0, 1)
            dx = (np.sin(yy * 0.9 + TAU * t * 6) * 2.2 + np.sin(yy * 0.37 - TAU * t * 3 + xx * 0.01) * 3.0) * dy
            dyy = np.sin(xx * 0.05 + TAU * t * 4) * 0.8 * dy
            warp = cv2.remap(f, xx + dx, yy + dyy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
            sp = np.clip(np.sin(xx * 0.21 + yy * 0.7 - TAU * t * 8) * np.sin(xx * 0.05 - TAU * t * 5), 0, 1) ** 6
            warp = warp * (1 + sp * 0.35 * (warp.mean(2) > 0.18))[..., None]
            wm = (yy >= wy).astype(np.float32)[..., None]
            f = f * (1 - wm) + warp * wm
        canvas = np.zeros_like(f)
        # traffic streaming along a fitted road curve
        if 'road' in cfg:
            pc, xa, xb = cfg['road']
            rr = np.random.default_rng(4)
            for j in range(26):
                d = 1 if j % 2 else -1
                s = (rr.uniform() + d * t * rr.choice([1, 2])) % 1
                x = xa + (xb - xa) * s
                y = np.polyval(pc, x) + (1.5 if d > 0 else -1.5)
                col = (0.55, 0.8, 1.0) if d > 0 else (0.25, 0.35, 1.0)
                glow(canvas, x, y, col, 1.6, 0.9)
        # blinking beacon
        if 'beacon' in cfg:
            bx, by = cfg['beacon']
            on = max(0, np.sin(TAU * t * 8)) ** 8
            glow(canvas, bx, by, (0.15, 0.15, 1.0), 2.5, 1.2 * on)
            glow(canvas, bx, by, (0.2, 0.2, 1.0), 9, 0.25 * on)
        # plane crossing the sky
        if 'plane' in cfg:
            (ax, ay), (bx, by) = cfg['plane']
            s = (t - 0.1) / 0.75
            if 0 <= s <= 1:
                x, y = ax + (bx - ax) * s, ay + (by - ay) * s
                glow(canvas, x, y, (0.9, 0.95, 1.0), 1.1, 0.8)
                blink = max(0, np.sin(TAU * t * 12)) ** 10
                glow(canvas, x + 3, y, (0.2, 0.2, 1.0), 1.8, blink * 1.1)
        f = np.clip(f + canvas, 0, 1)
        fr = (f * 255).astype(np.uint8)
        if len(sys.argv) >= 3:
            cv2.imwrite(f'gen/{name}_{i}.jpg', fr)
        else:
            p.stdin.write(fr.tobytes())
    p.stdin.close()
    p.wait()
    import os
    if len(sys.argv) < 3:
        os.replace(out + '.tmp.mp4', out)
        cv2.imwrite(f'site/assets/{name}-poster.jpg', (base * 255).astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 82])
    elif os.path.exists(out + '.tmp.mp4'):
        os.remove(out + '.tmp.mp4')


which = sys.argv[1]
if which in ('london', 'all'):
    W, H = 1600, 1066
    s = W / 2000
    build('ab-london', 'site/assets/img/london-lg.jpg', W, H, 'site/ab-london.mp4', dict(
        sky_thr=90, cloud=0.16, tw=0.22, water=int(1262 * s),
        plane=((1180 * s, 150 * s), (1950 * s, 260 * s))))
if which in ('dubai', 'all'):
    W, H = 1080, 1350
    s = W / 1400
    pc = np.array([-1.30508280e-03, 2.75441731e+00, -3.65410971e+02])
    # rescale polynomial y(x) into the new size: y' = s*P(x'/s)
    pc2 = np.array([pc[0] / s, pc[1], pc[2] * s])
    build('ab-dubai', 'site/assets/img/dubai-lg.jpg', W, H, 'site/ab-dubai.mp4', dict(
        sky_thr=95, cloud=0.13, tw=0.28, sky_fade=0.75,
        haze=(int(960 * s), int(1060 * s)), haze_col=(0.35, 0.5, 0.75),
        road=(pc2, 905 * s, 1110 * s), beacon=(815 * s, 33 * s),
        plane=((80 * s, 420 * s), (640 * s, 360 * s))))
