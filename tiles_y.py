import json, math, subprocess, os, sys
from PIL import Image
import numpy as np
Y = sys.argv[1]
W, S, E, N = -121.156, 38.6105, -121.079, 38.6585
r = subprocess.run(['curl', '-sS', '-m', '40', '-H', 'Content-Type: application/json', '-d', json.dumps({"collections": ["naip"], "bbox": [W, S, E, N], "datetime": f"{Y}-01-01/{Y}-12-31", "filter-lang": "cql2-json"}), 'https://planetarycomputer.microsoft.com/api/data/v1/mosaic/register'], capture_output=True, text=True).stdout
SID = json.loads(r)['searchid']
d = subprocess.run(['curl', '-sS', '-m', '40', '-H', 'Content-Type: application/json', '-d', json.dumps({"collections": ["naip"], "bbox": [W, S, E, N], "datetime": f"{Y}-01-01/{Y}-12-31", "limit": 20}), 'https://planetarycomputer.microsoft.com/api/stac/v1/search'], capture_output=True, text=True).stdout
dates = sorted({f['properties']['datetime'][:10] for f in json.loads(d).get('features', [])}); print(Y, 'dates', dates)
if not dates: sys.exit(1)
Z = 15; n = 2 ** Z
tx = lambda lon: (lon + 180) / 360 * n
ty = lambda lat: (1 - math.asinh(math.tan(math.radians(lat))) / math.pi) / 2 * n
x0, x1 = int(tx(W)), int(tx(E)); y0, y1 = int(ty(N)), int(ty(S))
os.makedirs('t' + Y, exist_ok=True)
mos = Image.new('RGB', ((x1 - x0 + 1) * 256, (y1 - y0 + 1) * 256)); bad = 0
for x in range(x0, x1 + 1):
    for y in range(y0, y1 + 1):
        f = f't{Y}/{x}_{y}.jpg'
        for _ in range(3):
            if os.path.exists(f) and os.path.getsize(f) > 500: break
            subprocess.run(['curl', '-sS', '-m', '90', '-o', f, f'https://planetarycomputer.microsoft.com/api/data/v1/mosaic/{SID}/tiles/WebMercatorQuad/{Z}/{x}/{y}@1x.jpg?collection=naip&assets=image&asset_bidx=image%7C1,2,3&format=jpeg'])
        try: mos.paste(Image.open(f).convert('RGB').resize((256, 256)), ((x - x0) * 256, (y - y0) * 256))
        except Exception: bad += 1
OW, OH = 1200, 960
a = np.asarray(mos)
px = np.clip(((tx(W + (np.arange(OW) + .5) / OW * (E - W)) - x0) * 256).astype(int), 0, mos.width - 1)
lats = N - (np.arange(OH) + .5) / OH * (N - S)
py = np.clip(((np.array([ty(l) for l in lats]) - y0) * 256).astype(int), 0, mos.height - 1)
out = Image.fromarray(a[py][:, px])
out.save(f'south-of-50-aerial-{Y}-s.jpg', quality=76, optimize=True); print(Y, 'saved', out.size, os.path.getsize(f'south-of-50-aerial-{Y}-s.jpg'), 'bad tiles', bad, json.dumps(dates))
