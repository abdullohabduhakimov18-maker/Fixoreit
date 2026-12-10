# Isometric scene builder for the portfolio case files.
# Elements carry classes that CSS animates by step: s1 (brief), s2 (delivered), s3 (results).
IC_, IS_ = 0.8660254, 0.5
OX, OY = 320, 196


def IP(x, y, z=0):
    return (OX + (x - y) * IC_, OY + (x + y) * IS_ - z)


def pts(*ps):
    return ' '.join(f'{a:.1f},{b:.1f}' for a, b in ps)


def poly(ps, fill, cls='', extra=''):
    c = f' class="{cls}"' if cls else ''
    return f'<polygon{c} points="{pts(*ps)}" fill="{fill}"{extra}/>'


def box(x, y, z, w, d, h, top, left, right, cls='', stroke=None):
    st = f' stroke="{stroke}" stroke-width=".6" stroke-linejoin="round"' if stroke else ''
    t = poly([IP(x, y, z + h), IP(x + w, y, z + h), IP(x + w, y + d, z + h), IP(x, y + d, z + h)], top, extra=st)
    l = poly([IP(x, y + d, z), IP(x + w, y + d, z), IP(x + w, y + d, z + h), IP(x, y + d, z + h)], left, extra=st)
    r = poly([IP(x + w, y, z), IP(x + w, y + d, z), IP(x + w, y + d, z + h), IP(x + w, y, z + h)], right, extra=st)
    c = f' class="{cls}"' if cls else ''
    return f'<g{c}>{l}{r}{t}</g>'


def face_y(y, x0, z0, x1, z1, fill, cls='', extra=''):
    """rectangle on a plane y=const (the left-facing side)"""
    return poly([IP(x0, y, z0), IP(x1, y, z0), IP(x1, y, z1), IP(x0, y, z1)], fill, cls, extra)


def face_x(x, y0, z0, y1, z1, fill, cls='', extra=''):
    """rectangle on a plane x=const (the right-facing side)"""
    return poly([IP(x, y0, z0), IP(x, y1, z0), IP(x, y1, z1), IP(x, y0, z1)], fill, cls, extra)


def floor_rect(x0, y0, x1, y1, fill, z=0, cls='', extra=''):
    return poly([IP(x0, y0, z), IP(x1, y0, z), IP(x1, y1, z), IP(x0, y1, z)], fill, cls, extra)


def path_pts(ps):
    return 'M' + ' L'.join(f'{a:.1f} {b:.1f}' for a, b in ps)


# shared palette
FLOOR = ('#eef2fa', '#d4dcec', '#c3cee4')
WALL_L, WALL_B = '#e3e9f5', '#f2f5fb'
WHITE = ('#ffffff', '#dfe6f3', '#c9d4e9')
NAVY = ('#2a3a5e', '#15213d', '#0e1830')
SCREEN_OFF = '#0f1a33'


def room(accent):
    o = []
    # walls
    o.append(box(-10, 0, 0, 10, 260, 170, '#dde4f1', '#cfd8ea', WALL_L))
    o.append(box(0, -10, 0, 260, 10, 170, '#dde4f1', WALL_B, '#cfd8ea'))
    # skirting line
    o.append(face_x(0, 0, 0, 260, 5, '#d2dbec'))
    o.append(face_y(0, 0, 0, 260, 5, '#e2e8f4'))
    # floor slab
    o.append(box(0, 0, -14, 260, 260, 14, *FLOOR))
    # floor grid
    for k in range(1, 6):
        a = k * 260 / 6
        o.append(f'<path d="{path_pts([IP(a, 0), IP(a, 260)])}" stroke="#dfe6f3" stroke-width="1"/>')
        o.append(f'<path d="{path_pts([IP(0, a), IP(260, a)])}" stroke="#dfe6f3" stroke-width="1"/>')
    return o


def bubble(x, y, z, text, color, cls):
    X, Y = IP(x, y, z)
    w = 12 + 7.2 * len(text)
    return (f'<g class="{cls}" style="transform-origin:{X:.0f}px {Y:.0f}px">'
            f'<rect x="{X - w / 2:.1f}" y="{Y - 34:.1f}" width="{w:.1f}" height="26" rx="13" fill="{color}"/>'
            f'<path d="M{X - 6:.1f} {Y - 9:.1f} L{X:.1f} {Y - 1:.1f} L{X + 6:.1f} {Y - 9:.1f}Z" fill="{color}"/>'
            f'<text x="{X:.1f}" y="{Y - 16.5:.1f}" text-anchor="middle" font-size="12" font-weight="700" fill="#fff">{text}</text></g>')


def check(x, y, z, color, cls, delay=0):
    X, Y = IP(x, y, z)
    return (f'<g class="{cls} pop" style="transform-origin:{X:.0f}px {Y:.0f}px;--d:{delay}ms">'
            f'<circle cx="{X:.1f}" cy="{Y:.1f}" r="13" fill="{color}"/>'
            f'<circle cx="{X:.1f}" cy="{Y:.1f}" r="18" fill="none" stroke="{color}" stroke-opacity=".35" stroke-width="3"/>'
            f'<path d="M{X - 5.5:.1f} {Y:.1f} l3.8 3.8 l7 -7.6" fill="none" stroke="#fff" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></g>')


def tag(x, y, z, color, cls, delay=0, label='ASSET'):
    X, Y = IP(x, y, z)
    return (f'<g class="{cls} pop" style="transform-origin:{X:.0f}px {Y:.0f}px;--d:{delay}ms">'
            f'<path d="M{X:.1f} {Y:.1f} l10 -10 h50 a4 4 0 0 1 4 4 v12 a4 4 0 0 1 -4 4 h-50 z" fill="#fff" stroke="{color}" stroke-width="1.5"/>'
            f'<circle cx="{X + 9:.1f}" cy="{Y:.1f}" r="2" fill="{color}"/>'
            f'<text x="{X + 16:.1f}" y="{Y + 3.6:.1f}" font-size="9" font-weight="800" letter-spacing=".08em" fill="{color}">{label}</text></g>')


def monitor(x, y, z, w=64, h=40, scr_cls='s2 scr', accent='#2f6bff', delay=0):
    o = []
    cx = x + w / 2
    o.append(box(cx - 6, y - 2, z, 12, 10, 2, *NAVY))                 # foot
    o.append(box(cx - 2, y + 1, z + 2, 4, 4, 14, *NAVY))              # neck
    o.append(box(x, y, z + 14, w, 4, h, *NAVY))                       # panel
    o.append(face_y(y + 4, x + 2.5, z + 16.5, x + w - 2.5, z + 14 + h - 2.5, SCREEN_OFF))
    # screen content (lit at s2)
    o.append(f'<g class="{scr_cls}" style="--d:{delay}ms">' +
             face_y(y + 4.2, x + 2.5, z + 16.5, x + w - 2.5, z + 14 + h - 2.5, 'url(#scrGrad)') +
             face_y(y + 4.4, x + 7, z + 14 + h - 9, x + w * .55, z + 14 + h - 12, '#fff', extra=' opacity=".9"') +
             face_y(y + 4.4, x + 7, z + 14 + h - 16, x + w * .75, z + 14 + h - 18, '#fff', extra=' opacity=".45"') +
             face_y(y + 4.4, x + 7, z + 21, x + 7 + w * .18, z + 30, accent) +
             face_y(y + 4.4, x + 10 + w * .18, z + 21, x + 10 + w * .36, z + 34, '#7ff0c9') +
             face_y(y + 4.4, x + 13 + w * .36, z + 21, x + 13 + w * .54, z + 27, '#ffd37a') +
             '</g>')
    return ''.join(o)


def desk(x, y, z, w, d, top=WHITE):
    o = []
    for (a, b) in ((x + 3, y + 3), (x + w - 7, y + 3), (x + 3, y + d - 7), (x + w - 7, y + d - 7)):
        o.append(box(a, b, 0, 4, 4, z - 5, '#b9c5dd', '#9fadca', '#8d9cbc'))
    o.append(box(x, y, z - 5, w, d, 5, *top))
    return ''.join(o)


def chair(x, y, color):
    o = []
    o.append(box(x + 10, y + 10, 0, 6, 6, 26, '#5b6b8c', '#44547a', '#3a4868'))
    o.append(box(x, y, 26, 26, 26, 6, color[0], color[1], color[2]))
    o.append(box(x, y + 22, 32, 26, 4, 28, color[0], color[1], color[2]))
    return ''.join(o)


def defs(accent):
    return (f'<defs><linearGradient id="scrGrad" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#1d3f8f"/><stop offset="1" stop-color="{accent}"/></linearGradient>'
            '<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9cc2ff"/><stop offset="1" stop-color="#e7f0ff"/></linearGradient>'
            '<filter id="soft" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="6"/></filter></defs>')


def shadow(x, y, w, d, op=.12):
    return floor_rect(x - 4, y - 4, x + w + 6, y + d + 8, '#0b1730', extra=f' opacity="{op}" filter="url(#soft)"')


def svg(inner, label):
    return f'<svg class="iso" viewBox="0 0 640 480" role="img" aria-label="{label}">{inner}</svg>'


# ------------------------------------------------------------------ scene 1: office setup (JD Sports)
def scene_office():
    A = '#2f6bff'
    o = [defs(A)] + room(A)
    # window on the back wall
    o.append(face_y(0, 150, 70, 238, 140, '#c8d4ea'))
    o.append(face_y(0.2, 154, 74, 234, 136, 'url(#sky)'))
    o.append(face_y(0.4, 192, 74, 196, 136, '#c8d4ea'))
    o.append(face_y(0.4, 154, 103, 234, 107, '#c8d4ea'))
    # access point on the left wall + signal rings
    X, Y = IP(0, 120, 150)
    o.append(box(0, 108, 146, 6, 24, 6, '#ffffff', '#dfe6f3', '#c9d4e9'))
    o.append(f'<g class="s2 wifi" style="transform-origin:{X + 5:.0f}px {Y + 4:.0f}px">' + ''.join(
        f'<ellipse cx="{X + 5:.1f}" cy="{Y + 6:.1f}" rx="{r}" ry="{r * .58:.1f}" fill="none" stroke="{A}" stroke-width="2" style="--k:{k}"/>' for k, r in enumerate((16, 30, 44))) + '</g>')
    # back desk row
    o.append(shadow(50, 52, 150, 62))
    o.append(desk(50, 52, 72, 150, 62))
    o.append(monitor(60, 58, 72, accent=A, delay=0))
    o.append(monitor(128, 58, 72, accent=A, delay=250))
    o.append(box(70, 92, 72, 46, 14, 2, '#ffffff', '#c9d4e9', '#b7c4de'))   # keyboard
    o.append(box(138, 92, 72, 46, 14, 2, '#ffffff', '#c9d4e9', '#b7c4de'))
    o.append(chair(80, 126, ('#3d5a9e', '#2c4682', '#233a6e')))
    o.append(chair(150, 126, ('#3d5a9e', '#2c4682', '#233a6e')))
    # front desk row
    o.append(shadow(50, 170, 150, 62))
    o.append(desk(50, 170, 72, 150, 62))
    o.append(monitor(60, 176, 72, accent=A, delay=500))
    o.append(monitor(128, 176, 72, accent=A, delay=750))
    o.append(box(70, 210, 72, 46, 14, 2, '#ffffff', '#c9d4e9', '#b7c4de'))
    o.append(box(138, 210, 72, 46, 14, 2, '#ffffff', '#c9d4e9', '#b7c4de'))
    # plant
    o.append(box(222, 30, 0, 22, 22, 26, '#ffffff', '#dfe6f3', '#c9d4e9'))
    for dx, dy, h in ((233, 41, 64), (229, 37, 52), (238, 44, 56)):
        X, Y = IP(dx, dy, 26)
        o.append(f'<ellipse cx="{X:.1f}" cy="{Y - h / 2:.1f}" rx="9" ry="{h / 2:.1f}" fill="#3fbf8f" opacity=".85"/>')
    # delivery cartons (arrive at s1, go at s2)
    o.append('<g class="cartons">' +
             box(200, 196, 0, 40, 34, 30, '#e8c99a', '#d1ab72', '#bf985e') +
             face_y(230, 216, 0, 224, 30, '#f3e2c2') +
             box(206, 200, 30, 30, 26, 22, '#e8c99a', '#d1ab72', '#bf985e') +
             floor_rect(218, 200, 224, 226, '#f3e2c2', z=52) + '</g>')
    # network beams from the access point to each workstation (s2)
    ap = IP(3, 120, 149)
    for k, (mx, my) in enumerate(((92, 60), (160, 60), (92, 178), (160, 178))):
        t = IP(mx, my, 128)
        o.append(f'<path class="s2 beam" style="--d:{300 + k * 200}ms" d="M{ap[0]:.1f} {ap[1]:.1f} Q{(ap[0] + t[0]) / 2:.1f} {min(ap[1], t[1]) - 40:.1f} {t[0]:.1f} {t[1]:.1f}" fill="none" stroke="{A}" stroke-width="1.8" stroke-dasharray="3 6" stroke-linecap="round"/>')
    o.append(bubble(125, 60, 150, 'New office · Germany', '#0b1730', 's1 bub'))
    o.append(check(92, 60, 138, '#16a34a', 's3', 0))
    o.append(check(160, 60, 138, '#16a34a', 's3', 120))
    o.append(check(92, 178, 138, '#16a34a', 's3', 240))
    o.append(check(160, 178, 138, '#16a34a', 's3', 360))
    return svg(''.join(o), 'Illustration: an office being set up with desks, monitors and network cabling')


# ------------------------------------------------------------------ scene 2: printer assessment (Ralph Lauren)
def scene_printer():
    A = '#7c5cff'
    o = [defs(A)] + room(A)
    # meeting-room display on the back wall
    o.append(box(60, 0, 70, 120, 4, 70, *NAVY))
    o.append(face_y(4.1, 64, 74, 176, 136, SCREEN_OFF))
    o.append('<g class="s2 scr" style="--d:300ms">' + face_y(4.2, 64, 74, 176, 136, 'url(#scrGrad)') +
             face_y(4.4, 74, 118, 130, 126, '#fff', extra=' opacity=".9"') +
             face_y(4.4, 74, 106, 150, 110, '#fff', extra=' opacity=".45"') +
             ''.join(face_y(4.4, 74 + k * 16, 82, 86 + k * 16, 82 + hh, c) for k, (hh, c) in enumerate(((14, '#fff'), (20, '#c9b8ff'), (10, '#fff'), (17, '#7ff0c9')))) + '</g>')
    o.append('<g class="s1 nosig">' + face_y(4.3, 100, 98, 140, 112, '#3b4a6b') + '</g>')
    # shelf with binders on the left wall
    o.append(box(0, 150, 96, 14, 80, 3, '#ffffff', '#dfe6f3', '#c9d4e9'))
    for k, c in enumerate(('#7c5cff', '#2f6bff', '#16a34a', '#ffb020')):
        o.append(box(2, 156 + k * 16, 99, 10, 12, 26, c, c, c))
    # meeting table + chairs
    o.append(chair(150, 70, ('#7c5cff', '#6447e0', '#5236c4')))
    o.append(shadow(90, 110, 120, 70))
    o.append(desk(90, 110, 70, 120, 70))
    # laptop on the table
    o.append(box(120, 130, 70, 44, 30, 2, '#d7deec', '#aeb9d1', '#9aa7c3'))
    o.append(box(120, 128, 72, 44, 3, 30, *NAVY))
    o.append(face_y(131.2, 123, 75, 161, 99, SCREEN_OFF))
    o.append('<g class="s2 scr" style="--d:600ms">' + face_y(131.3, 123, 75, 161, 99, 'url(#scrGrad)') +
             face_y(131.5, 127, 90, 150, 93, '#fff', extra=' opacity=".85"') + '</g>')
    o.append(chair(118, 186, ('#7c5cff', '#6447e0', '#5236c4')))
    # the printer
    o.append(shadow(26, 186, 62, 58, .16))
    o.append(box(26, 186, 0, 62, 58, 64, '#f7f9fd', '#dfe6f3', '#c4cfe5'))
    o.append(face_y(244.1, 32, 10, 82, 28, '#cfd8ea'))          # paper drawers
    o.append(face_y(244.1, 32, 32, 82, 48, '#cfd8ea'))
    o.append(face_y(244.2, 50, 18, 64, 20, '#9aa7c3'))
    o.append(face_y(244.2, 50, 40, 64, 42, '#9aa7c3'))
    o.append(box(26, 186, 64, 62, 58, 10, '#3a4868', '#2a3a5e', '#1f2c4a'))   # scanner lid
    o.append(box(66, 232, 64, 18, 12, 4, '#15213d', '#0e1830', '#0b1428'))  # control panel
    X, Y = IP(72, 244, 70)
    o.append(f'<circle class="led-red" cx="{X:.1f}" cy="{Y:.1f}" r="2.6" fill="#ef4444"/>')
    o.append(f'<circle class="led-green" cx="{X:.1f}" cy="{Y:.1f}" r="2.6" fill="#22c55e"/>')
    # paper sliding out at s2
    o.append('<g class="s2 paper">' + floor_rect(34, 236, 64, 262, '#ffffff', z=54, extra=' stroke="#c9d4e9" stroke-width=".6"') +
             ''.join(f'<path d="{path_pts([IP(40, 242 + k * 5, 54.2), IP(58, 242 + k * 5, 54.2)])}" stroke="#9aa7c3" stroke-width="1"/>' for k in range(3)) + '</g>')
    # assessment clipboard floating card
    cx, cy = 446, 286
    items = ['Printer model & age', 'Toner & consumables', 'Network & drivers', 'Usage & placement']
    rows = ''.join(f'<g class="ck" style="--d:{300 + k * 260}ms"><rect x="{cx + 16}" y="{cy + 44 + k * 26}" width="14" height="14" rx="4" fill="#f1edff" stroke="{A}" stroke-width="1.4"/>'
                   f'<path class="tick" pathLength="1" d="M{cx + 19} {cy + 51 + k * 26} l3 3 l5 -6" fill="none" stroke="{A}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>'
                   f'<text x="{cx + 38}" y="{cy + 55 + k * 26}" font-size="11" font-weight="600" fill="#1b2b4d">{t}</text></g>' for k, t in enumerate(items))
    o.append(f'<g class="s2 card" style="transform-origin:{cx + 80}px {cy + 80}px"><rect x="{cx}" y="{cy}" width="168" height="160" rx="14" fill="#fff" stroke="#e3e8f3"/>'
             f'<rect x="{cx + 62}" y="{cy - 6}" width="44" height="14" rx="5" fill="{A}"/>'
             f'<text x="{cx + 16}" y="{cy + 30}" font-size="12" font-weight="800" fill="{A}" letter-spacing=".04em">Printer assessment</text>{rows}</g>')
    o.append(bubble(57, 215, 100, 'Printer issue · France', '#0b1730', 's1 bub'))
    o.append(tag(57, 215, 84, A, 's3', 0, 'ASSET 01'))
    o.append(tag(142, 130, 112, A, 's3', 180, 'ASSET 02'))
    o.append(tag(120, 2, 150, A, 's3', 360, 'ASSET 03'))
    return svg(''.join(o), 'Illustration: a meeting room with a printer being assessed and devices tagged in an inventory')


# ------------------------------------------------------------------ scene 3: equipment replacement + network (Nike)
def scene_network():
    A = '#0ea5c6'
    o = [defs(A)] + room(A)
    # patch panel on the left wall
    o.append(box(0, 40, 112, 8, 90, 22, '#2a3a5e', '#15213d', '#22304f'))
    for k in range(10):
        X, Y = IP(8.2, 46 + k * 8.2, 118)
        o.append(f'<rect x="{X - 2.2:.1f}" y="{Y - 2.6:.1f}" width="4.4" height="5" fill="#0b1428"/>')
        o.append(f'<circle class="pled" style="--d:{k * 90}ms" cx="{X:.1f}" cy="{Y - 6:.1f}" r="1.3" fill="#22c55e"/>')
    # the rack
    rx, ry, rw, rd, rh = 120, 30, 64, 60, 168
    o.append(shadow(rx, ry, rw, rd, .2))
    o.append(box(rx, ry, 0, rw, rd, rh, '#2a3a5e', '#15213d', '#0e1830'))
    fy = ry + rd + .2
    o.append(face_y(fy, rx + 5, 8, rx + rw - 5, rh - 8, '#0b1428'))
    units = [(14, 'srv'), (40, 'srv'), (66, 'old'), (92, 'srv'), (118, 'srv'), (144, 'srv')]
    for z0, kind in units:
        if kind == 'old':
            continue
        o.append(face_y(fy + .2, rx + 7, z0, rx + rw - 7, z0 + 20, '#1c2b4b'))
        o.append(face_y(fy + .3, rx + 10, z0 + 8, rx + 36, z0 + 10, '#2a3a5e'))
        for j in range(3):
            X, Y = IP(rx + 44 + j * 4.5, fy + .4, z0 + 10)
            o.append(f'<circle class="uled" style="--d:{(z0 * 7 + j * 140) % 900}ms" cx="{X:.1f}" cy="{Y:.1f}" r="1.4" fill="#22c55e"/>')
    # the old unit (slides out at s2) and the new one (slides in)
    old = (face_y(fy + .2, rx + 7, 66, rx + rw - 7, 86, '#5d6680') +
           face_y(fy + .3, rx + 10, 74, rx + 36, 76, '#79829b'))
    X, Y = IP(rx + 50, fy + .4, 76)
    old += f'<circle class="blink-red" cx="{X:.1f}" cy="{Y:.1f}" r="1.8" fill="#ef4444"/>'
    o.append(f'<g class="old-unit">{old}</g>')
    new = (face_y(fy + .2, rx + 7, 66, rx + rw - 7, 86, A) +
           face_y(fy + .3, rx + 10, 74, rx + 36, 76, '#bdf3ff'))
    for j in range(3):
        X, Y = IP(rx + 44 + j * 4.5, fy + .4, 76)
        new += f'<circle cx="{X:.1f}" cy="{Y:.1f}" r="1.5" fill="#eafff4"/>'
    dx, dy = IP(0, 40, 0)[0] - IP(0, 0, 0)[0], IP(0, 40, 0)[1] - IP(0, 0, 0)[1]
    o.append(f'<g class="new-unit" style="--tx:{dx:.1f}px;--ty:{dy:.1f}px">{new}</g>')
    # patch cables from the wall panel into the rack (draw at s2)
    for k, (pk, z0, col) in enumerate(((2, 100, A), (5, 48, '#7c5cff'), (8, 126, '#ffb020'))):
        a = IP(8.4, 46 + pk * 8.2, 116)
        b = IP(rx + 20, fy + .5, z0)
        m1 = (a[0] + 30, a[1] + 40 + k * 8)
        m2 = (b[0] - 40, b[1] + 30)
        o.append(f'<path class="s2 cable" pathLength="1" style="--d:{k * 220}ms" d="M{a[0]:.1f} {a[1]:.1f} C{m1[0]:.1f} {m1[1]:.1f} {m2[0]:.1f} {m2[1]:.1f} {b[0]:.1f} {b[1]:.1f}" fill="none" stroke="{col}" stroke-width="2.4" stroke-linecap="round"/>')
    # store counter with a till
    o.append(shadow(150, 170, 90, 56))
    o.append(box(150, 170, 0, 90, 56, 62, '#ffffff', '#dfe6f3', '#c9d4e9'))
    o.append(face_y(226.2, 156, 8, 234, 50, '#eef2fa'))
    o.append(box(176, 182, 62, 34, 26, 4, *NAVY))
    o.append(box(182, 186, 66, 22, 4, 22, *NAVY))
    o.append(face_y(190.2, 184, 68, 202, 86, SCREEN_OFF))
    o.append('<g class="s3 scr" style="--d:200ms">' + face_y(190.3, 184, 68, 202, 86, 'url(#scrGrad)') +
             ''.join(face_y(190.5, 186 + k * 4, 70, 188.5 + k * 4, 72 + (k + 1) * 3, '#fff') for k in range(4)) + '</g>')
    # equipment box on the floor (the replacement arriving)
    o.append('<g class="cartons">' + box(40, 196, 0, 44, 40, 28, '#e8c99a', '#d1ab72', '#bf985e') +
             face_y(236, 58, 0, 66, 28, '#f3e2c2') + '</g>')
    o.append(bubble(152, 60, 190, 'Replace & connect · Poland', '#0b1730', 's1 bub'))
    o.append(check(152, 60, 196, '#16a34a', 's3', 0))
    o.append(check(4, 85, 150, '#16a34a', 's3', 160))
    o.append(check(194, 196, 116, '#16a34a', 's3', 320))
    return svg(''.join(o), 'Illustration: a store network rack where an old unit is replaced and patch cables are connected')
