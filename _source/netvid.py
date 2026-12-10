"""Services hero: a slowly swaying 3D network of nodes; data pulses travel along its links.
Seamless 16 s loop. python3 netvid.py preview | render"""
import sys, os, subprocess
import numpy as np, cv2

W, H, FPS, SECS = 1920, 1080, 30, 16
N = FPS * SECS
TAU = 2 * np.pi
r = np.random.default_rng(21)

# nodes in a wide, flattened ellipsoid, biased to the right half of the frame
M = 260
u = r.normal(size=(M, 3)); u /= np.linalg.norm(u, axis=1, keepdims=True)
rad = r.uniform(.35, 1, M) ** .5
P = u * rad[:, None] * np.array([1.55, .78, .95])
P[:, 0] += .35
# hub nodes (bigger, brighter)
hub = r.uniform(size=M) < .09
jit_a = r.normal(0, .018, (M, 3)); jit_ph = r.uniform(0, TAU, (M, 3)); jit_k = r.integers(1, 3, (M, 3))

# fixed links: k nearest neighbours under a distance cap (no popping)
D = np.linalg.norm(P[:, None] - P[None], axis=2)
edges = set()
for i in range(M):
    for j in np.argsort(D[i])[1:4]:
        if D[i, j] < .42:
            edges.add((min(i, j), max(i, j)))
edges = np.array(sorted(edges))
E = len(edges)
# pulses: a subset of links carry data, each pulse loops k times per video
pe = r.choice(E, 90, replace=False)
p_ph = r.uniform(0, 1, 90); p_k = r.integers(1, 3, 90); p_dir = r.integers(0, 2, 90)

C_BLUE = np.array([255, 140, 60], np.float32) / 255     # BGR
C_VIOL = np.array([255, 130, 160], np.float32) / 255
C_CYAN = np.array([245, 225, 110], np.float32) / 255


def colour(x):
    """by screen x: violet on the left, blue in the middle, cyan on the right"""
    t = np.clip(x / W, 0, 1)[:, None]
    a = np.clip(t * 2, 0, 1); b = np.clip(t * 2 - 1, 0, 1)
    return C_VIOL * (1 - a) + C_BLUE * a * (1 - b) + C_CYAN * b


yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
BG = np.zeros((H, W, 3), np.float32)
BG[:] = np.array([24, 11, 5], np.float32) / 255
BG += np.exp(-(((xx - W * .7) / (W * .5)) ** 2 + ((yy - H * .4) / (H * .6)) ** 2))[..., None] * np.array([.16, .07, .02])
BG += np.exp(-(((xx - W * .25) / (W * .35)) ** 2 + ((yy - H * .9) / (H * .4)) ** 2))[..., None] * np.array([.10, .03, .05])
grain = r.normal(0, 1, (H, W)).astype(np.float32)


def project(t):
    yaw = .42 * np.sin(TAU * t)
    pitch = .16 * np.sin(TAU * t + 1.1) - .08
    Q = P + jit_a * np.sin(TAU * t * jit_k + jit_ph)
    cy, sy, cp, sp = np.cos(yaw), np.sin(yaw), np.cos(pitch), np.sin(pitch)
    x = Q[:, 0] * cy + Q[:, 2] * sy
    z = -Q[:, 0] * sy + Q[:, 2] * cy
    y = Q[:, 1] * cp - z * sp
    z = Q[:, 1] * sp + z * cp
    zc = z + 3.0
    f = 1.35 * H
    sx = W * .54 + x * f / zc
    syy = H * .5 + y * f / zc
    depth = np.clip((3.9 - zc) / 1.8, 0, 1)   # 1 near, 0 far
    return sx, syy, depth


def frame(i):
    t = i / N
    sx, sy, dp = project(t)
    col = colour(sx)
    S = 4  # fixed-point subpixel shift
    lines = np.zeros((H, W, 3), np.float32)
    for (a, b) in edges:
        d = (dp[a] + dp[b]) / 2
        c = (col[a] + col[b]) / 2 * (.10 + .30 * d)
        cv2.line(lines, (int(sx[a] * 16), int(sy[a] * 16)), (int(sx[b] * 16), int(sy[b] * 16)), c.tolist(), 1, cv2.LINE_AA, S)
    dots = np.zeros((H, W, 3), np.float32)
    order = np.argsort(dp)
    for k in order:
        d = dp[k]
        rr = (2.2 if hub[k] else 1.2) + 2.2 * d
        c = col[k] * (.45 + .75 * d) * (1.5 if hub[k] else 1)
        cv2.circle(dots, (int(sx[k] * 16), int(sy[k] * 16)), int(rr * 16), c.tolist(), -1, cv2.LINE_AA, S)
        if hub[k]:
            cv2.circle(dots, (int(sx[k] * 16), int(sy[k] * 16)), int((rr + 5 + 3 * np.sin(TAU * (t * 2 + k * .13))) * 16), (c * .5).tolist(), 1, cv2.LINE_AA, S)
    pulses = np.zeros((H, W, 3), np.float32)
    for n, e in enumerate(pe):
        a, b = edges[e]
        if p_dir[n]: a, b = b, a
        s = (p_ph[n] + t * p_k[n] * 3) % 1
        x = sx[a] + (sx[b] - sx[a]) * s; y = sy[a] + (sy[b] - sy[a]) * s
        fade = np.sin(np.pi * s)
        d = (dp[a] + dp[b]) / 2
        for k2, tail in enumerate((0, .06, .12, .18)):
            s2 = max(s - tail, 0)
            x2 = sx[a] + (sx[b] - sx[a]) * s2; y2 = sy[a] + (sy[b] - sy[a]) * s2
            cv2.circle(pulses, (int(x2 * 16), int(y2 * 16)), int((2.4 - k2 * .5 + d) * 16), (np.array([1, .95, .85]) * fade * (1 - k2 * .24) * (.6 + .6 * d)).tolist(), -1, cv2.LINE_AA, S)
    glow = cv2.GaussianBlur(dots + pulses, (0, 0), 9) * 1.6 + cv2.GaussianBlur(pulses, (0, 0), 3) * 1.2 + cv2.GaussianBlur(lines, (0, 0), 4) * .8
    img = BG + lines + dots + pulses + glow
    # slow light sweep across the volume
    sw = np.exp(-((xx - W * (.2 + .7 * (.5 + .5 * np.sin(TAU * t - 1)))) / (W * .25)) ** 2) * .05
    img += sw[..., None] * np.array([1, .5, .2])
    img += grain[..., None] * .006
    vig = 1 - .35 * (((xx - W / 2) / (W * .75)) ** 2 + ((yy - H / 2) / (H * .8)) ** 2)
    img *= vig[..., None]
    return (np.clip(img, 0, 1) * 255).astype(np.uint8)


if sys.argv[1] == 'preview':
    for i in (0, N // 3):
        cv2.imwrite(f'gen/net_{i}.jpg', frame(i))
else:
    out = 'site/services-hero.mp4'
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '25', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out + '.tmp.mp4'], stdin=subprocess.PIPE)
    for i in range(N):
        fr = frame(i)
        if i == 0:
            cv2.imwrite('site/assets/services-hero-poster.jpg', fr, [cv2.IMWRITE_JPEG_QUALITY, 82])
        p.stdin.write(fr.tobytes())
    p.stdin.close(); p.wait()
    if p.returncode == 0:
        os.replace(out + '.tmp.mp4', out)
