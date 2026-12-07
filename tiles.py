import json, math, subprocess, os, sys
from PIL import Image
SID = json.load(open('reg.json'))['searchid']
W, S, E, N = -121.156, 38.6105, -121.079, 38.6585
Z = 15; n = 2 ** Z
def tx(lon): return (lon + 180) / 360 * n
def ty(lat): return (1 - math.asinh(math.tan(math.radians(lat))) / math.pi) / 2 * n
x0, x1 = int(tx(W)), int(tx(E)); y0, y1 = int(ty(N)), int(ty(S))
print('tiles', x0, x1, y0, y1, (x1 - x0 + 1) * (y1 - y0 + 1))
Q = '?collection=naip&assets=image&asset_bidx=image%7C1,2,3&format=jpeg'
pats = ['mosaic/{s}/tiles/WebMercatorQuad/{z}/{x}/{y}@1x.jpg', 'mosaic/{s}/tiles/WebMercatorQuad/{z}/{x}/{y}', 'mosaic/tiles/{s}/WebMercatorQuad/{z}/{x}/{y}', 'mosaic/{s}/tiles/{z}/{x}/{y}']
good = None
for p in pats:
    u = 'https://planetarycomputer.microsoft.com/api/data/v1/' + p.format(s=SID, z=Z, x=x0 + 2, y=y0 + 2) + Q
    r = subprocess.run(['curl', '-sS', '-m', '60', '-o', 't.bin', '-w', '%{http_code} %{content_type}', u], capture_output=True, text=True).stdout
    print(p, r)
    if r.startswith('200 image'): good = p; break
if not good: print(open('t.bin', 'rb').read()[:200]); sys.exit(1)
os.makedirs('t12', exist_ok=True)
mos = Image.new('RGB', ((x1 - x0 + 1) * 256, (y1 - y0 + 1) * 256))
for x in range(x0, x1 + 1):
    for y in range(y0, y1 + 1):
        f = f't12/{x}_{y}.jpg'
        if not os.path.exists(f) or os.path.getsize(f) < 500:
            u = 'https://planetarycomputer.microsoft.com/api/data/v1/' + good.format(s=SID, z=Z, x=x, y=y) + Q
            subprocess.run(['curl', '-sS', '-m', '90', '-o', f, u])
        try: mos.paste(Image.open(f).convert('RGB').resize((256, 256)), ((x - x0) * 256, (y - y0) * 256))
        except Exception as e: print('bad tile', x, y)
OW, OH = 1600, 1280
out = Image.new('RGB', (OW, OH)); src = mos.load(); dst = out.load()
for j in range(OH):
    lat = N - (j + .5) / OH * (N - S); py = (ty(lat) - y0) * 256
    for i in range(OW):
        px = (tx(W + (i + .5) / OW * (E - W)) - x0) * 256
        dst[i, j] = src[min(int(px), mos.width - 1), min(int(py), mos.height - 1)]
out.save('south-of-50-aerial-2012.jpg', quality=80, optimize=True); print('saved', out.size, os.path.getsize('south-of-50-aerial-2012.jpg'))
