"""Dotted world map with glowing hub-to-city connections (seamless loop).
python3 world.py preview | render
"""
import json, re, sys, math, os, subprocess
import numpy as np, cv2

W, H, FPS, SECS = 1920, 1080, 30, 14
N = FPS * SECS
SCALE = 7.2                      # px per degree
LON0, LAT_TOP, LAT_BOT = -170, 76, -58
MW, MH = int(360 * SCALE), int((LAT_TOP - LAT_BOT) * SCALE)
Y0 = (H - MH) // 2 + 20          # vertical placement of the map in frame

# ---------- land mask from topojson ----------
raw = open('/tmp/claude-tool-results/feaa8136-91a8-57c4-8f7d-71a1e8806451/toolu_01VQntB4fpRys1mPu2YMGec4-3bf787b8.json').read()
d = json.loads(raw)
t = ''.join(x.get('text', '') for x in d)
t = json.JSONDecoder().raw_decode(t)[0] if t.startswith('"') else t
topo = json.loads(re.search(r'TOPO:(.*)\|END', t, re.S).group(1))
sx, sy = topo['transform']['scale']; tx, ty = topo['transform']['translate']
arcs = []
for a in topo['arcs']:
    x = y = 0; pts = []
    for dx, dy in a:
        x += dx; y += dy; pts.append((x * sx + tx, y * sy + ty))
    arcs.append(pts)
def arc_pts(i):
    return arcs[i] if i >= 0 else arcs[~i][::-1]
def proj(lon, lat):
    lon2 = lon if lon >= LON0 else lon + 360
    return ((lon2 - LON0) * SCALE, (LAT_TOP - lat) * SCALE)
mask = np.zeros((MH, MW), np.uint8)
for geom in topo['objects']['land']['geometries']:
    polys = geom['arcs'] if geom['type'] == 'MultiPolygon' else [geom['arcs']]
    for poly in polys:
        for ring in poly:
            pts = []
            for ai in ring:
                pts.extend(arc_pts(ai))
            # split rings that cross the seam by projecting each point
            p = np.array([proj(lo, la) for lo, la in pts], np.float32)
            # handle wrap: if a ring jumps across the map, draw both shifted copies
            for shift in (0, -360 * SCALE, 360 * SCALE):
                q = p.copy(); q[:, 0] += shift
                jumps = np.abs(np.diff(q[:, 0])) > MW * 0.5
                if jumps.any():
                    # unwrap so the polygon is continuous, then draw it and its shifted twin
                    q2 = q.copy()
                    for k in range(1, len(q2)):
                        while q2[k, 0] - q2[k - 1, 0] > MW * .5: q2[k:, 0] -= MW
                        while q2[k, 0] - q2[k - 1, 0] < -MW * .5: q2[k:, 0] += MW
                    for s2 in (0, MW, -MW):
                        q3 = q2.copy(); q3[:, 0] += s2
                        cv2.fillPoly(mask, [q3.astype(np.int32)], 255)
                    break
                cv2.fillPoly(mask, [q.astype(np.int32)], 255)
                break

