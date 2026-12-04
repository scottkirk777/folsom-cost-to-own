# Builds the South of 50 map as an SVG from OpenStreetMap data (osm/osm.pkl).
import pickle, math, sys
import gzip, os
HERE = os.path.dirname(os.path.abspath(__file__))
nodes, ways, rels = pickle.load(gzip.open(os.path.join(HERE, 'osm', 'osm-slim.pkl.gz'), 'rb'))
PHONE = len(sys.argv) > 2 and sys.argv[2] == 'phone'
W, E, S, N = (-121.160, -121.078, 38.6065, 38.6535) if PHONE else (-121.166, -121.074, 38.6055, 38.6605)
K = 1.75 if PHONE else 1.0
PW = 1200; KX = PW / (E - W); KY = KX / math.cos(math.radians((S + N) / 2)); PH = round((N - S) * KY)
def xy(lon, lat): return ((lon - W) * KX, (N - lat) * KY)
def pts(wid): return [nodes[k][:2] for k in ways[wid][0] if k in nodes]
def path(ll, close=False, tol=1.2):
    out = []; last = None
    for i, (lo, la) in enumerate(ll):
        x, y = xy(lo, la)
        if last and i != len(ll) - 1 and abs(x - last[0]) + abs(y - last[1]) < tol: continue
        out.append(f"{x:.1f},{y:.1f}"); last = (x, y)
    return "M" + "L".join(out) + ("Z" if close else "")
def inview(ll, pad=0.004): return any(W - pad < lo < E + pad and S - pad < la < N + pad for lo, la in ll)
# Highway 50 centre line: mean latitude per longitude bin
bins = {}
for nd, t in ways.values():
    if t.get('highway') == 'motorway':
        for k in nd:
            lo, la, _ = nodes[k]; bins.setdefault(round(lo, 3), []).append(la)
h50 = sorted((lo, sum(v) / len(v)) for lo, v in bins.items())
def lat50(lon):
    for (a, la), (b, lb) in zip(h50, h50[1:]):
        if a <= lon <= b: return la + (lb - la) * (lon - a) / (b - a) if b > a else la
    return h50[0][1] if lon < h50[0][0] else h50[-1][1]
# Area: Folsom city limit south of Highway 50
chain = pts('1427173283') + pts('1427173284')[1:]
west = []
for lo, la in pts('800887242')[1:]:
    if la >= lat50(lo): break
    west.append((lo, la))
chain += west
wl, el = chain[-1][0], chain[0][0]
top = [(lo, la) for lo, la in h50 if wl <= lo <= el]
area = chain + [(wl, lat50(wl))] + top + [(el, lat50(el))]
# area in acres (shoelace on metres) as a sanity check against the city figure of 3,520
mx = 111320 * math.cos(math.radians(38.63)); my = 110950
A = abs(sum(a[0] * mx * b[1] * my - b[0] * mx * a[1] * my for a, b in zip(area, area[1:] + area[:1]))) / 2 / 4046.86
print("area acres from map data:", round(A), file=sys.stderr)
def roads(kinds, south_only=False):
    d = []
    for nd, t in ways.values():
        if t.get('highway') in kinds:
            ll = [nodes[k][:2] for k in nd if k in nodes]
            if not inview(ll): continue
            if south_only and sum(la for _, la in ll) / len(ll) > lat50(sum(lo for lo, _ in ll) / len(ll)): continue
            d.append(path(ll))
    return "".join(d)
def named(name):
    return [[nodes[k][:2] for k in nd if k in nodes] for nd, t in ways.values() if t.get('name') == name and t.get('highway')]
def nearest50(name):
    p = min((q for ll in named(name) for q in ll), key=lambda q: abs(q[1] - lat50(q[0])))
    return (p[0], lat50(p[0]))
def cross(n1, n2):
    a = [q for ll in named(n1) for q in ll]; b = [q for ll in named(n2) for q in ll]
    return min(((p, q) for p in a for q in b), key=lambda pq: (pq[0][0] - pq[1][0]) ** 2 + (pq[0][1] - pq[1][1]) ** 2)[0]
creek = "".join(path([nodes[k][:2] for k in nd if k in nodes]) for nd, t in ways.values()
                if t.get('waterway') and t.get('name') == 'Alder Creek' and inview([nodes[k][:2] for k in nd if k in nodes]))
county = path(pts('528916838')) + path(pts('747887308'))
X = cross('East Bidwell Street', 'Alder Creek Parkway')
def centroid(wid):
    q = pts(wid); return (sum(a for a, _ in q) / len(q), sum(b for _, b in q) / len(q))
SH = centroid('1525332923'); AC = centroid('1343222598')   # The Shops retail area and the school grounds, both from OpenStreetMap
MARK = [(1, SH[0], SH[1], "The Shops at Folsom Ranch", "Open"),
        (2, X[0] - 0.0016, X[1] - 0.0011, "Alder Creek Marketplace and Safeway", "Planned, fall 2027"),
        (3, -121.12021, 38.64117, "UC Davis Health clinic", "Open"),
        (4, AC[0], AC[1], "Alder Creek Elementary", "Open"),
        (5, -121.10266, 38.62698, "Mangini Ranch Elementary", "Open"),
        (6, -121.10594, 38.62722, "Prospector Park", "Open")]
PROP = [("Oak Avenue Parkway", nearest50('Oak Avenue Parkway')), ("Empire Ranch Road", nearest50('Empire Ranch Road'))]
def label(lon, lat, text, dx=0, dy=0, cls="rl", anchor="middle"):
    x, y = xy(lon, lat)
    return f'<text class="{cls}" x="{x+dx:.0f}" y="{y+dy:.0f}" text-anchor="{anchor}">{text}</text>'
def mid(name, frac=0.5, south=True):
    q = sorted(p for ll in named(name) for p in ll if W < p[0] < E and S < p[1] < N and (not south or p[1] < lat50(p[0])))
    return q[int(len(q) * frac)]
svg = [f'<svg class="s50map" width="{PW}" height="{PH}" viewBox="0 0 {PW} {PH}" xmlns="http://www.w3.org/2000/svg" role="img" aria-labelledby="s50map-t s50map-d">',
       '<title id="s50map-t">Map of Folsom south of Highway 50</title>',
       '<desc id="s50map-d">The Folsom city limit south of Highway 50, bounded by Highway 50 on the north, White Rock Road on the south, Prairie City Road on the west and the El Dorado County line on the east, with main roads, built streets and six numbered places.</desc>',
       f'<style>.s50map{{background:#f6f5f1}}.s50map text{{font-family:Inter,system-ui,sans-serif}}.s50map .rl{{font-size:{15*K:.0f}px;font-weight:600;fill:#1b1b1c;paint-order:stroke;stroke:#f6f5f1;stroke-width:5px;stroke-linejoin:round}}.s50map .big{{font-size:{19*K:.0f}px;font-weight:800;letter-spacing:.02em}}.s50map .sm{{font-size:{13*K:.0f}px;font-weight:500;fill:#5c5c5c;paint-order:stroke;stroke:#f6f5f1;stroke-width:4px}}.s50map .num{{font-size:{15*K:.0f}px;font-weight:800;fill:#1b1b1c}}</style>',
       f'<path d="{path(area, True)}" fill="#fff6bf" stroke="#c9a800" stroke-width="2.5" stroke-dasharray="9 6" stroke-linejoin="round"/>',
       f'<path d="{creek}" fill="none" stroke="#7fb4d6" stroke-width="2"/>',
       f'<path d="{roads(("residential", "unclassified", "living_street"), True)}" fill="none" stroke="#c9c6bb" stroke-width="1.1"/>',
       f'<path d="{roads(("residential", "unclassified", "tertiary", "secondary", "primary"))}" fill="none" stroke="#dedbd1" stroke-width=".8"/>',
       f'<path d="{county}" fill="none" stroke="#8a8a8a" stroke-width="1.6" stroke-dasharray="3 5"/>',
       f'<path d="{roads(("tertiary",), True)}" fill="none" stroke="#6f6f6f" stroke-width="2.4" stroke-linecap="round"/>',
       f'<path d="{roads(("primary", "secondary"))}" fill="none" stroke="#3a3a3a" stroke-width="3.6" stroke-linecap="round"/>',
       f'<path d="{roads(("motorway",))}" fill="none" stroke="#1b1b1c" stroke-width="5" stroke-linecap="round"/>']
svg.append(label(-121.128, lat50(-121.128), "HIGHWAY 50", dy=-14, cls="rl big"))
svg.append(label(*mid('White Rock Road', .45, False), "White Rock Road", dy=24))
svg.append(label(*mid('Prairie City Road', .4), "Prairie City Road", dx=14 if PHONE else -12, anchor="start" if PHONE else "end"))
_eb = min((p for ll in named('East Bidwell Street') for p in ll), key=lambda p: abs(p[1] - 38.6225))
svg.append(label(*_eb, "East Bidwell Street", dx=-12, anchor="end"))
if not PHONE: svg.append(label(*mid('Alder Creek Parkway', .2), "Alder Creek Parkway", dy=-12, anchor="end"))
if not PHONE: svg.append(label(*mid('Mangini Parkway', .12), "Mangini Parkway", dy=-10))
if not PHONE: svg.append(label(-121.0808, 38.6558, "El Dorado County", cls="sm", anchor="middle"))
if not PHONE: svg.append(label(-121.13, 38.6665 - 0.0085, "Folsom, north of 50", cls="sm"))
for name, (lo, la) in PROP:
    x, y = xy(lo, la)
    svg.append(f'<rect x="{x-8:.0f}" y="{y-8:.0f}" width="16" height="16" transform="rotate(45 {x:.0f} {y:.0f})" fill="#f6f5f1" stroke="#1b1b1c" stroke-width="2.5"/>')
    svg.append(f'<text class="sm" x="{x:.0f}" y="{y+30*K:.0f}" text-anchor="middle">Proposed, approx.</text>' if PHONE else f'<text class="sm" x="{x:.0f}" y="{y+30:.0f}" text-anchor="middle">Proposed interchange, approx.</text><text class="sm" x="{x:.0f}" y="{y+46:.0f}" text-anchor="middle">{name}</text>')
for n, lo, la, name, st in MARK:
    x, y = xy(lo, la)
    fill = "#ffe100" if st == "Open" else "#fff"
    svg.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{13*K:.0f}" fill="{fill}" stroke="#1b1b1c" stroke-width="2.5"/><text class="num" x="{x:.0f}" y="{y+5*K:.0f}" text-anchor="middle">{n}</text>')
# north arrow and scale bar (1 mile)
mile_px = 1609.344 / mx * KX
svg.append(f'<g transform="translate({PW-70},{PH-150})"><path d="M0,34 L0,-6 M-8,6 L0,-8 L8,6" fill="none" stroke="#1b1b1c" stroke-width="2.5"/><text class="rl" x="0" y="-16" text-anchor="middle">N</text></g>')
svg.append(f'<g transform="translate({PW-40-mile_px:.0f},{PH-64})"><path d="M0,0 H{mile_px:.0f} M0,-6 V6 M{mile_px:.0f},-6 V6 M{mile_px/2:.0f},-4 V4" stroke="#1b1b1c" stroke-width="2.5" fill="none"/><text class="sm" x="{mile_px/2:.0f}" y="22" text-anchor="middle">1 mile</text></g>')
svg.append(f'<text class="sm" x="16" y="{PH-14}">Map data © OpenStreetMap contributors. Drawn for folsomcosttoown.com.</text></svg>')
open(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, 'map.svg'), 'w', encoding='utf-8').write("\n".join(svg))
print(len("\n".join(svg)), PH, file=sys.stderr)
