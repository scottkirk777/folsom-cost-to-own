import re, os, glob, shutil, json

SRC = '/home/claude/folsom-cost-to-own/south-of-50'
OUT = '/tmp/claude-0/s/308332372302/scratchpad/s50preview'
os.makedirs(OUT + '/assets', exist_ok=True)
for a in ['logo-color-900.png', 'scott-kirk.jpg']:
    shutil.copy(SRC + '/../' + a, OUT + '/assets/' + a)
for a in sorted(x for x in os.listdir(SRC) if x.endswith(('.svg', '.jpg'))):
    shutil.copy(SRC + '/' + a, OUT + '/assets/' + a)

BANNER = ('<div style="background:#111;color:#fff;font:600 13px/1.4 \'Helvetica Neue\',Helvetica,Arial,sans-serif;'
          'padding:8px max(16px, env(safe-area-inset-right, 0px)) 8px max(16px, env(safe-area-inset-left, 0px));text-align:center">'
          'Private preview. Not on the live site. Built Dec 8, 2026. The contact form and tracking are turned off here. <a style="color:#ffe100" href="MOCKHREF">See the photo card mockup</a></div>')

pages = [''] + sorted(os.path.basename(os.path.dirname(p)) for p in glob.glob(SRC + '/*/index.html'))
files = {}
for d in pages:
    h = open(os.path.join(SRC, d, 'index.html')).read()
    pre = '' if d == '' else '../'
    h = re.sub(r'<script\b(?! data-s50).*?</script>', '', h, flags=re.S)
    h = re.sub(r'<link rel="(canonical|icon|apple-touch-icon|manifest)"[^>]*>', '', h)
    h = re.sub(r'<meta (property|name)="(og:[^"]*|twitter:[^"]*|robots)"[^>]*>', '', h)

    def link(m):
        attr, u = m.group(1), m.group(2)
        if u.startswith('/south-of-50/'):
            rest = u[len('/south-of-50/'):]
            if rest.endswith(('.svg', '.jpg')):
                return f'{attr}="{pre}assets/{rest}"'
            path, _, frag = rest.partition('#')
            tgt = (path + 'index.html') if path else 'index.html'
            return f'{attr}="{pre}{tgt}' + ('#' + frag if frag else '') + '"'
        if u in ('/logo-color-900.png', '/scott-kirk.jpg'):
            return f'{attr}="{pre}assets{u}"'
        if u.startswith('/') and not u.startswith('//'):
            return f'{attr}="https://folsomcosttoown.com{u}"' + (' target="_blank" rel="noopener"' if attr == 'href' else '')
        return m.group(0)

    h = re.sub(r'\b(href|src|srcset)="([^"]*)"', link, h)
    h = re.sub(r"<form action='[^']*'([^>]*) method='POST'", "<form onsubmit=\"return false\"\\1", h)
    h = h.replace('type="submit">Send it to Scott',
                  'type="button" disabled style="opacity:.55;cursor:not-allowed">Send it to Scott (off in preview)')
    h = h.replace('type="submit">Sign me up', 'type="button" disabled style="opacity:.55;cursor:not-allowed">Sign me up (off in preview)')
    if d == '':
        styles = ''.join(re.findall(r'<style>.*?</style>', h, re.S))
        body = h[h.index('<body>') + 6:h.rindex('</body>')]
        out = ('<title>South of 50 Preview</title>\n<meta name="robots" content="noindex,nofollow">\n'
               + styles + '\n' + BANNER.replace('MOCKHREF', 'directory-photo-mockup/index.html') + body)
        open(OUT + '/index.html', 'w').write(out)
    else:
        h = h.replace('<head>', '<head><meta name="robots" content="noindex,nofollow">', 1).replace('<body>', '<body>' + BANNER.replace('MOCKHREF', '../directory-photo-mockup/index.html'), 1)
        os.makedirs(OUT + '/' + d, exist_ok=True)
        open(f'{OUT}/{d}/index.html', 'w').write(h)
        files[f'{d}/index.html'] = f'{d}/index.html'
for a in os.listdir(OUT + '/assets'):
    files['assets/' + a] = 'assets/' + a
json.dump(files, open(OUT + '/../s50preview_files.json', 'w'), indent=1)

bad = []
for f in ['index.html'] + [k for k in files if k.endswith('.html')]:
    h = open(OUT + '/' + f).read()
    base = os.path.dirname(f)
    for u in re.findall(r'\b(?:href|src|srcset)="([^"]*)"', h):
        if re.match(r'(https?:|mailto:|tel:|sms:|#|data:)', u):
            continue
        p = os.path.normpath(os.path.join(OUT, base, u.split('#')[0]))
        if not os.path.exists(p):
            bad.append((f, u))
        elif '#' in u and p.endswith('.html') and f'id="{u.split("#")[1]}"' not in open(p).read():
            bad.append((f, u, 'frag'))
    for w in ['web3forms', '/hit/', '<script>', '<script type', '<script src', '<script async']:
        if w in h:
            bad.append((f, 'contains', w))
print(len(pages), 'pages', len(files), 'files', 'bad:', bad[:10])
print(sum(os.path.getsize(os.path.join(dp, x)) for dp, _, fs in os.walk(OUT) for x in fs) // 1024, 'KB')
print(json.dumps(files))
