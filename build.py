import re
#!/usr/bin/env python3
"""Builds the South of 50 section into the folsom-cost-to-own repo.
Reuses the head CSS, tracking script, footer and org/person schema from the live
russell-ranch page so the new pages match the site exactly."""
import json, os, re, sys, html

REPO = sys.argv[1]
SITE = "https://folsomcosttoown.com"
TODAY = "2026-12-03"
TODAY_TXT = "Dec 3, 2026"

src = open(os.path.join(REPO, "russell-ranch/index.html"), encoding="utf-8").read()
i = src.find("<style"); j = src.find("</style>") + len("</style>")
CSS = src[i:j]
k = src.find("<script>(function(){var me=false")
TRACK = src[k:src.find("</head>")]
FOOT = src[src.find('<style>.fg-more'):]
ld = json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', src, re.S).group(1))
ORG, PERSON = ld["@graph"][0], ld["@graph"][1]
PERSON["knowsAbout"] = PERSON["knowsAbout"] + ["Folsom Ranch", "Folsom Plan Area", "South of Highway 50 in Folsom"]

EXTRA_CSS = """<style>
.s50nav{border-bottom:1px solid var(--line);background:var(--stone)}
.s50nav .wrap{display:flex;flex-wrap:wrap;gap:0 26px;align-items:center}
.s50nav b{font-size:14px;color:var(--mute);font-weight:600;margin-right:4px}
.s50nav a{font-size:15px;font-weight:600;min-height:46px;display:inline-flex;align-items:center;text-decoration:none;color:var(--ink)}
.s50nav a:hover{text-decoration:underline}
.s50nav a[aria-current=page]{box-shadow:inset 0 -3px 0 var(--yel)}
.s50tiles{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px;margin:8px 0 6px;max-width:none !important}
.s50tile{background:var(--stone);border:1px solid var(--line);border-radius:8px;padding:18px 18px 16px;position:relative}
.s50tile::before{content:"";position:absolute;left:18px;top:0;width:28px;height:3px;background:var(--yel)}
.s50tile b{display:block;font-size:40px;line-height:1;letter-spacing:-.03em;font-variant-numeric:tabular-nums}
.s50tile span{display:block;font-size:14px;color:var(--mute);margin-top:8px;line-height:1.35}
.s50bars{margin:18px 0 6px;border:1px solid var(--line);border-radius:8px;padding:20px 20px 14px;background:#fff}
.s50bar{display:grid;grid-template-columns:190px minmax(0,1fr) 120px;gap:14px;align-items:center;padding:7px 0}
.s50bar .lab{font-size:15px;font-weight:600;line-height:1.25}
.s50bar .trk{display:flex;height:22px;background:#ecebe6;border-radius:3px;overflow:hidden}
.s50bar .trk i{display:block;height:100%}
.s50bar .trk .f{background:var(--ink)}.s50bar .trk .u{background:var(--yel)}
.s50bar .val{white-space:nowrap;font-size:14px;text-align:right;font-variant-numeric:tabular-nums;color:var(--mute)}
.s50bar .val b{color:var(--ink);font-size:15px}
.s50key{display:flex;flex-wrap:wrap;gap:6px 18px;font-size:13px;color:var(--mute);margin:10px 0 0;padding-top:12px;border-top:1px solid var(--line)}
.s50key i{display:inline-block;width:12px;height:12px;border-radius:2px;margin-right:6px;vertical-align:-1px}
.s50tl{list-style:none;margin:20px 0 6px;padding:0;position:relative}
.s50tl::before{content:"";position:absolute;left:83px;top:8px;bottom:8px;width:2px;background:var(--line)}
.s50tl li{display:grid;grid-template-columns:64px 40px minmax(0,1fr);align-items:start;padding:0 0 22px}
.s50tl li:last-child{padding-bottom:0}
.s50tl .yr{font-weight:700;font-size:19px;letter-spacing:-.01em;font-variant-numeric:tabular-nums;line-height:1.35}
.s50tl .dot{width:14px;height:14px;border-radius:50%;background:#fff;border:3px solid var(--ink);margin:6px 0 0 13px;position:relative;z-index:1}
.s50tl li.key .dot{background:var(--yel)}
.s50tl p{margin:0;font-size:17px;line-height:1.5}
.s50tl p strong{display:block}
.s50rules{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;margin:20px 0 8px;max-width:none !important}
.s50rule{border:1px solid var(--line);border-radius:8px;padding:20px;background:#fff}
.s50let{display:flex;align-items:center;justify-content:center;width:44px;height:44px;border-radius:50%;background:var(--yel);font-weight:700;font-size:20px;margin-bottom:12px}
.s50rule svg{width:54px;height:54px;display:block;margin-bottom:12px}
.s50rule h3{margin:0 0 6px !important;font-size:19px !important}
.s50rule p{margin:0;font-size:16px;line-height:1.5}
.s50cards{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px;margin:8px 0 0;max-width:none !important}
.s50dots{display:flex;flex-wrap:wrap;gap:10px;align-items:center;margin:18px 0 6px}.s50dots i{width:34px;height:34px;border-radius:50%;border:3px solid var(--ink);background:#fff;display:block}.s50dots i.on{background:var(--yel)}.s50dots span{font-size:15px;color:var(--mute);margin-left:6px}
.s50mapfig{margin:18px 0 10px;max-width:none !important}.s50mapfig img{width:100%;height:auto;display:block;border:1px solid var(--line,#e2e0d8);border-radius:14px;background:#f6f5f1}.s50mapfig figcaption{font-size:14px;color:var(--mute);margin-top:8px}.s50legend{list-style:none;counter-reset:m;padding:0;margin:14px 0;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px 20px}.s50legend li{counter-increment:m;display:flex;gap:10px;align-items:baseline;font-size:16px}.s50legend li:before{content:counter(m);flex:0 0 26px;height:26px;border-radius:50%;border:2px solid var(--ink);background:var(--yel);font-weight:800;font-size:13px;display:grid;place-items:center;align-self:center}.s50legend li:nth-child(2):before{background:#fff}.s50legend span{color:var(--mute);font-size:14px}@media (max-width:760px){.s50legend{grid-template-columns:1fr}}
.s50more{margin:14px 0}.s50more>summary{cursor:pointer;font-weight:700;padding:14px 16px;border:1px solid var(--line,#e2e0d8);border-radius:10px;background:#f6f5f1;list-style:none}.s50more>summary::-webkit-details-marker{display:none}.s50more>summary:after{content:' +';font-weight:800}.s50more[open]>summary:after{content:' \\2212'}
.s50src{font-size:14px;color:var(--mute);margin-top:10px}
.s50src a{color:inherit}
td a,.facts a{text-underline-offset:3px}
.s50dir td:last-child{white-space:nowrap}
@media (max-width:900px){.s50tiles,.s50cards{grid-template-columns:repeat(2,minmax(0,1fr))}.s50rules{grid-template-columns:1fr}}
@media (max-width:760px){
.s50nav .wrap{flex-wrap:nowrap;overflow-x:auto;scrollbar-width:none;gap:0 20px}
.s50nav .wrap::-webkit-scrollbar{display:none}.s50nav a{white-space:nowrap}.s50nav b{display:none}
.s50tile b{font-size:30px}
.s50bars{padding:14px 14px 10px}
.s50bar{grid-template-columns:1fr auto;gap:4px 10px;padding:9px 0}
.s50bar .trk{grid-column:1/-1;order:3;height:18px}
.s50tl::before{left:67px}.s50tl li{grid-template-columns:52px 32px minmax(0,1fr)}
.s50tl .yr{font-size:17px}.s50tl .dot{margin-left:9px}
.s50dir td:last-child{white-space:normal}
.s50stk thead{display:none}
.s50stk tr{display:block;padding:12px 14px;border-bottom:1px solid var(--line)}
.s50stk tbody tr:last-child{border-bottom:0}
.s50stk th,.s50stk td{display:block;border:0;padding:1px 0;text-align:left}
.s50stk tbody th{font-size:16px}
.s50stk td a{display:inline-flex;align-items:center;min-height:40px}
}
@media (max-width:480px){.s50cards{grid-template-columns:1fr}}
</style>"""

SUBNAV = [("/south-of-50/", "Overview"), ("/south-of-50/history/", "History"), ("/south-of-50/whats-built/", "What's built"),
          ("/south-of-50/villages/", "Villages"), ("/south-of-50/whats-coming/", "What's coming"), ("/south-of-50/schools/", "Schools"),
          ("/south-of-50/parks-and-trails/", "Parks"), ("/south-of-50/roads/", "Roads"), ("/south-of-50/shopping-and-dining/", "Shopping"),
          ("/south-of-50/health-care/", "Health care"), ("/south-of-50/directory/", "Directory")]
REG = []

def esc(t):
    return html.escape(t, quote=True)

def a(url, text):
    ext = url.startswith("http")
    return f'<a href="{esc(url)}"' + (' rel="noopener"' if ext else '') + f'>{text}</a>'

def stamp(text):
    return f'<p class="stamp">{text}</p>'

def table(caption, head, rows, cls="", minw=None, numcols=()):
    st = f' style="min-width:{minw}px"' if minw else ""
    h = "".join(f'<th scope="col"{" class=num" if n in numcols else ""}>{c}</th>' for n, c in enumerate(head))
    body = ""
    for r in rows:
        body += "<tr>" + "".join(
            (f'<th scope="row">{c}</th>' if n == 0 else f'<td{" class=num" if n in numcols else ""}>{c}</td>')
            for n, c in enumerate(r)) + "</tr>"
    cl = f' class="{cls}"' if cls else ""
    return (f'<div class="tblwrap"><table{cl}{st}><caption>{caption}</caption>'
            + (f'<thead><tr>{h}</tr></thead>' if head else '') + f'<tbody>{body}</tbody></table></div>')

def blk(inner, first=False):
    return f'<section class="blk"{" style=border-top:0" if first else ""}><div class="wrap narrow">\n{inner}\n</div></section>'

def faq_html(faqs):
    out = '<h2 id="common-questions">Common questions</h2><div class="faq">'
    for q, ans_html, _ in faqs:
        out += f'<details><summary>{q}</summary><div class="a">{ans_html}</div></details>'
    return out + "</div>"

QUEUE = {}
DROP = {"/south-of-50/water/", "/south-of-50/builders/", "/south-of-50/questions/", "/south-of-50/map/"}
def page(path, title, desc, crumb, eyebrow, h1, answer, facts, panel, sections, faqs,
         cta_h2, cta_p, btn1=("#contact", "Ask Scott about a house"), btn2=None):
    if path not in DROP:
        QUEUE[path] = dict(path=path, title=title, desc=desc, crumb=crumb, eyebrow=eyebrow, h1=h1, answer=answer, facts=facts, panel=panel, sections=sections, faqs=list(faqs), cta_h2=cta_h2, cta_p=cta_p, btn1=btn1, btn2=btn2)
def settle_2027(h):
    # Two reports disagree on when Alder Creek Marketplace opens (first half of 2027 vs fall 2027).
    # Every mention says 2027, except the one paragraph that sets out both reports, and Dignity Health.
    keep = ["Connect CRE reported a fall 2027 opening", "due in fall 2027"]
    for i, k in enumerate(keep): h = h.replace(k, "@@K%d@@" % i)
    for o, n in [("Planned fall 2027", "Planned for 2027"), ("Fall 2027, planned", "2027, planned"), (", fall 2027", ", 2027"),
                 ("in fall 2027", "in 2027"), ("for fall 2027", "for 2027"), ("Fall 2027", "2027"), ("fall 2027", "2027")]:
        h = h.replace(o, n)
    for i, k in enumerate(keep): h = h.replace("@@K%d@@" % i, k)
    return h

def render(path, title, desc, crumb, eyebrow, h1, answer, facts, panel, sections, faqs,
         cta_h2, cta_p, btn1=("#contact", "Ask Scott about a house"), btn2=None):
    url = SITE + path
    graph = [ORG, PERSON,
        {"@type": "WebPage", "@id": url, "url": url, "name": title, "description": desc,
         "inLanguage": "en-US", "dateModified": TODAY,
         "author": {"@id": PERSON["@id"]}, "publisher": {"@id": ORG["@id"]},
         "about": {"@type": "Place", "name": "Folsom Plan Area (Folsom Ranch), Folsom, CA"}},
        {"@type": "BreadcrumbList", "itemListElement":
            [{"@type": "ListItem", "position": 1, "name": "Folsom Cost to Own", "item": SITE + "/"}] +
            ([{"@type": "ListItem", "position": 2, "name": "South of 50", "item": SITE + "/south-of-50/"}] if path != "/south-of-50/" else
             [{"@type": "ListItem", "position": 2, "name": "South of 50", "item": url}]) +
            ([{"@type": "ListItem", "position": 3, "name": crumb, "item": url}] if path != "/south-of-50/" else [])},
        {"@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": plain}}
            for q, _, plain in faqs]}]
    sub = "".join(f'<a href="{u}"' + (' aria-current="page"' if u == path else '') + f'>{t}</a>' for u, t in SUBNAV)
    facts_html = "".join(f"<li>{f}</li>" for f in facts)
    b2 = f'<a class="btn btn-line" href="{btn2[0]}">{btn2[1]}</a>' if btn2 else ""
    out = f"""<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="robots" content="index,follow,max-snippet:-1,max-image-preview:large">
<link rel="canonical" href="{url}">
<meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{SITE}/share.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:type" content="website"><meta property="og:site_name" content="Folsom Cost to Own"><meta name="twitter:card" content="summary_large_image">
{CSS}
{EXTRA_CSS}
<script type="application/ld+json">{json.dumps({"@context": "https://schema.org", "@graph": graph})}</script>
{TRACK}</head><body>
<a class="skip" href="#main">Skip to content</a>

<div class="topline"><div class="wrap"><span>Scott Kirk, Broker/Owner, <a href="https://www.wrspg.com/">Weichert, Realtors&reg; - Sierra Pacific Group</a>. 705 Gold Lake Dr., Suite 250, Folsom</span><span>Call or text Scott: <a href="tel:9168475822">916-847-5822</a> &nbsp; <a href="mailto:scott@wrspg.com">scott@wrspg.com</a></span></div></div>
<header class="top"><div class="wrap hdr">
<a class="brand" href="/"><img src="/logo-color-900.png" alt="Weichert, Realtors® - Sierra Pacific Group"><span>Folsom Cost to Own</span></a>
<a class="btn btn-primary" href="tel:9168475822" style="min-height:44px;font-size:15px" aria-label="Call 916-847-5822">Call<span class="hide-sm">&nbsp;916-847-5822</span></a>
</div><nav class="guides" aria-label="Pages"><div class="wrap navrow"><a class="navlink" href="/">Cost to own</a><a class="navlink" href="/south-of-50/" aria-current="page">South of 50</a><a class="navlink" href="/mello-roos/">Mello-Roos</a><a class="navlink" href="/hoa-dues/">HOA dues</a><a class="navlink" href="/questions/">Common questions</a><a class="navlink" href="/numbers/">By the numbers</a><a class="navlink" href="/method/">Sources and method</a></div></nav></header>
<nav class="s50nav" aria-label="South of 50 guide"><div class="wrap"><b>South of 50 guide</b>{sub}</div></nav>
<main id="main">

{_band(path)}<div class="wrap hero2">
<div>
<span class="eyebrow">{eyebrow}</span>
<h1>{h1}</h1>
<p class="answer2">{answer}</p>
<ul class="facts">{facts_html}</ul>
<p class="btnrow" style="margin-top:20px"><a class="btn btn-primary" href="{btn1[0]}">{btn1[1]}</a>{b2}</p>
<div class="byline"><img src="/scott-kirk.jpg" alt="Scott Kirk" width="56" height="56">
<p><strong><a href="https://www.wrspg.com/pages/about-scott-kirk" rel="author" style="color:inherit">Scott Kirk</a></strong>, Broker/Owner, Weichert, Realtors® - Sierra Pacific Group<br>CA DRE 01879787 · 705 Gold Lake Dr., Folsom
<span class="chips"><span class="chip">Licensed in California since 2009</span><span class="chip">500+ closed transactions</span><span class="chip">City, school district and county records</span><span class="chip">Updated <time datetime="{TODAY}">{TODAY_TXT}</time></span></span></p></div>
</div>
<div class="panel">{panel}</div>
</div>
{sections}
{blk(faq_html(faqs))}
<section class="cta" id="contact"><div class="wrap ctagrid"><div><h2 id="ask-scott">{cta_h2}</h2><p>{cta_p}</p>
<div class="ctame"><img src="/scott-kirk.jpg" alt="Scott Kirk" width="64" height="64" loading="lazy"><p><strong>Scott Kirk</strong>, Broker/Owner<br>CA DRE&nbsp;01879787</p></div>
<p style="margin-top:18px;display:flex;flex-wrap:wrap;gap:12px"><a class="btn btn-out" href="tel:9168475822">Call 916-847-5822</a><a class="btn btn-out" href="sms:9168475822">Text&nbsp;916-847-5822</a></p></div>
<form action='https://api.web3forms.com/submit' class='lead' method='POST' name='south-of-50'><input type="hidden" name="access_key" value="15d8a1cf-91e6-41c7-a007-feb5318450eb"><input type="hidden" name="subject" value="South of 50 lead"><input type="hidden" name="from_name" value="folsomcosttoown.com"><input type="hidden" name="redirect" value="https://folsomcosttoown.com/thanks/"><input type="checkbox" name="botcheck" style="display:none" tabindex="-1" autocomplete="off"><input type="hidden" name="source" value=""><script>(function(f){{try{{var q=new URLSearchParams(location.search);var r=document.referrer?new URL(document.referrer).hostname:"direct";var s=[q.get("utm_source")||q.get("ref")||"",q.get("utm_campaign")||"",r,location.pathname].filter(Boolean).join(" | ");f.querySelectorAll('input[name=source]').forEach(function(i){{i.value=s}})}}catch(e){{}}}})(document.currentScript.parentNode)</script><p class="hp" aria-hidden="true"><label>Leave&nbsp;blank <input name="company" tabindex="-1" autocomplete="off"></label></p>
<div><label for="s50-n">Name</label><input id="s50-n" name="name" required autocomplete="name"></div>
<div><label for="s50-c">Phone or email</label><input id="s50-c" name="contact" required></div>
<div class="full"><label for="s50-a">Home address, neighborhood or question</label><input id="s50-a" name="address"></div>
<div class="full"><button class="btn btn-primary" type="submit">Send it to Scott</button><p style="color:#ddd;font-size:14px;margin:10px 0 0">Scott answers personally. No mailing list. <a href="/privacy/" style="color:#fff">Privacy&nbsp;policy</a></p></div>
</form></div></section>
</main>
{FOOT}"""
    d = os.path.join(REPO, path.strip("/"))
    os.makedirs(d, exist_ok=True)
    out = settle_2027(out)
    # Scott, Dec 4: no "Folsom broker Scott Kirk pulled this from..." sentence in the lead. The author card carries the byline.
    out = re.sub(r' ?Folsom broker Scott Kirk [^.<]*\.', '', out)
    open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(out)
    REG.append((path, crumb, faqs))
    print("wrote", path, len(out))

# ---------------------------------------------------------------- sources
S = {
 "bldg": "https://www.folsom.ca.us/home/showpublisheddocument/26837/639294795638100000",
 "bldgfolder": "https://www.folsom.ca.us/government/community-development/planning-services/folsom-plan-area/maps-and-documents/-folder-161",
 "hist": "https://www.folsom.ca.us/government/community-development/planning-services/folsom-plan-area/history",
 "annex": "https://folsom.ca.us/home/showpublisheddocument/17198/638495686940300000",
 "mw": "https://folsom.ca.us/home/showpublisheddocument/330/637463194743500000",
 "tm": "https://newsroom.taylormorrison.com/2018-09-05-Taylor-Morrison-Debuts-First-Model-Homes-at-Highly-Anticipated-Folsom-Ranch",
 "conn": "https://www.ranchocordovaindependent.com/2022/11/03/459141/capital-southeast-connector-ahead",
 "cap": "https://abc10.com/article/news/local/habit-burger-grill-to-open-folsom-ranch-2024/103-411883a6-93b8-4adb-a888-eb0763cd4b56",
 "slice": "https://www.pizzamarketplace.com/news/slice-house-by-tony-gemignani-to-host-grand-opening-at-folsom-california-location",
 "fs34": "https://www.folsom.ca.us/Home/Components/News/News/3728/211",
 "park": "https://abc10.com/article/news/local/prospector-park-opens-folsom/103-775f3aae-42e0-4f6e-965d-5c950150e40e",
 "g1": "https://www.golden1.com/blog/golden-1-offers-comprehensive-financial-services-at-new-folsom-ranch-branch",
 "ucd": "https://health.ucdavis.edu/vprp/news/headlines/a-beacon-for-our-community-uc-davis-health-unveils-folsom-medical-care-clinic/2025/08",
 "ucdclinic": "https://health.ucdavis.edu/patients-visitors/locations/primary-care/folsom-14264-innovation-drive",
 "safeway": "https://www.connectcre.com/stories/grocery-anchored-folsom-center-90-pre-leased-a-year-ahead-of-opening/",
 "fcusd": "https://www.fcusd.org/departments/facilities-planning/school-attendance-boundaries/folsom-ranch",
 "bento": "https://abc10.com/article/news/local/bento-box-opens-folsom-sushi-business-money-economy/103-4b8dfdf6-b338-404a-a2c6-b9e8d94a34cf",
 "plan": "https://www.folsom.ca.us/home/showpublisheddocument/18518/639035560386000000",
 "fpa": "https://www.folsom.ca.us/government/community-development/planning-services/folsom-plan-area",
}
BLDG_STAMP = stamp(f'City of Folsom building report as of <time datetime="2026-11-01">Nov 1, 2026</time>, read <time datetime="{TODAY}">{TODAY_TXT}</time>')
CTA_H2 = "Looking at a home south of 50?"
CTA_P = "Send me the address or the neighborhood. I'll pull the tax bill, the Mello-Roos and the HOA dues and send you the yearly cost on one page. No charge."

# ---------------------------------------------------------------- data
COMM = [  # name, mapped, finished, under construction
 ("Mangini Ranch", 2949, 2554, 55), ("Toll Brothers phases", 1130, 918, 123),
 ("Russell Ranch", 1025, 907, 36), ("White Rock Springs Ranch", 395, 395, 0),
 ("Enclave at Folsom Ranch", 111, 111, 0), ("Broadstone Estates", 81, 49, 13), ("Carr Trust", 28, 28, 0)]
assert sum(c[1] for c in COMM) == 5719 and sum(c[2] for c in COMM) == 4962 and sum(c[3] for c in COMM) == 227

def bars():
    mx = max(c[1] for c in COMM)
    out = '<figure class="s50bars" role="img" aria-label="Homes and apartments finished and under construction in each South of 50 community, as of Nov 1, 2026">'
    for n, m, f, u in COMM:
        w = m / mx * 100
        out += (f'<div class="s50bar"><span class="lab">{n}</span>'
                f'<span class="trk" style="width:{max(w,3):.1f}%"><i class="f" style="width:{f/m*100:.1f}%"></i><i class="u" style="width:{u/m*100:.1f}%"></i></span>'
                f'<span class="val"><b>{f:,}</b> of {m:,}</span></div>')
    out += ('<figcaption class="s50key"><span><i style="background:#1b1b1c"></i>Finished</span>'
            '<span><i style="background:#ffe100"></i>Under construction</span>'
            '<span><i style="background:#ecebe6"></i>Mapped, not started</span>'
            '<span>Bar length shows the size of each community.</span></figcaption></figure>')
    return out

def tiles(items):
    return '<div class="s50tiles">' + "".join(f'<div class="s50tile"><b>{b}</b><span>{s}</span></div>' for b, s in items) + "</div>"

COST = [("Regency at Folsom Ranch", "/regency-folsom-ranch/", "$1,565"), ("Russell Ranch", "/russell-ranch/", "$2,942"),
        ("Mangini Ranch", "/mangini-ranch/", "$3,330"), ("White Rock Springs Ranch", "/white-rock-springs-ranch/", "$4,344")]
def cost_table():
    return (stamp('2026-27 county tax bills, read <time datetime="2026-11-04">Nov 4, 2026</time>') +
            table("Mello-Roos and district charges on one real 2026-27 bill", ["Neighborhood", "Sample bill, per year", ""],
                  [(n, v, a(u, "See the bill, line by line")) for n, u, v in COST], numcols=(1,)) +
            '<p class="note">One real Sacramento County bill per neighborhood. Mello-Roos is set by home size and type, so a bigger or smaller home can pay more or less. The base tax rate south of 50 is 1.1921%, against 1.0831% north of 50.</p>')

# ================================================================ HUB
import json, subprocess, os
_mp = os.path.join(os.path.dirname(os.path.abspath(__file__)), "map.py")
if os.path.exists(_mp):
    subprocess.run([sys.executable, _mp, os.path.join(REPO, "south-of-50", "south-of-50-map.svg")], check=True)
    subprocess.run([sys.executable, _mp, os.path.join(REPO, "south-of-50", "south-of-50-map-phone.svg"), "phone"], check=True)
MARKS = [(1, "The Shops at Folsom Ranch", "Open", "/south-of-50/shopping-and-dining/"), (2, "Alder Creek Marketplace and Safeway", "Planned for fall 2027", "/south-of-50/shopping-and-dining/#alder-creek-marketplace"),
         (3, "UC Davis Health Folsom Medical Care Clinic", "Open", "/south-of-50/health-care/"), (4, "Alder Creek Elementary", "Open", "/south-of-50/schools/"),
         (5, "Mangini Ranch Elementary", "Open", "/south-of-50/schools/"), (6, "Prospector Park", "Open", "/south-of-50/parks-and-trails/")]
MAPTEXT = ('<p><strong>East of East Bidwell Street</strong> is where most of the homes are today: Mangini Ranch, Russell Ranch, White Rock Springs Ranch, Enclave and Broadstone Estates, plus both elementary schools, the park and Fire Station 34 on Westwood Drive.</p>'
           '<p><strong>West of East Bidwell Street</strong> is mostly open on the map. The UC Davis Health clinic is here, near the freeway. Most of the land between here and Prairie City Road has no streets yet.</p>'
           '<p class="note">The shaded shape is the city limit south of the freeway. It takes in the freeway edge and a small piece south of White Rock Road, so it is a little larger than the 3,520 acre plan area. The street lines come from OpenStreetMap, which volunteers update, so a street built in the last few months may not be drawn yet.</p>')
S["osm"] = "https://www.openstreetmap.org/copyright"
S.update({"dignity": "https://www.dignityhealth.org/sacramento/about-us/press-center/dignity-health-breaks-ground-on-advanced-ambulatory-care-center-at-folsom-ranch",
 "dignityxl": "https://www.xlconstruction.com/news/beaming-up-dignity-healths-new-folsom-ranch-facility-reaches-new-heights/",
 "size2023": "https://www.abc10.com/article/news/local/folsom-orangevale/folsom-ranch-construction-progresses-2023/103-29eef939-d037-4dcc-8844-12a7415eff74",
 "eid": "https://www.eid.org/doing-business-with-eid/design-and-construction-standards/folsom-heights",
 "area40": "https://www.folsom.ca.us/government/community-development/planning-services/folsom-plan-area/aerojet-s-area-40",
 "area40wb": "https://www.waterboards.ca.gov/rwqcb5/water_issues/site_cleanup/aerojet/aerojet2026july_update.pdf",
 "undercross": "https://www.cbsnews.com/sacramento/news/folsom-highway-50-trail-undercrossing-bike-trail-gap",
 "corpyard": "https://www.folsom.ca.us/Home/Components/News/News/4570/211",
 "pasp": "https://web.archive.org/web/20250418094229/https://saclafco.saccounty.gov/SphereofInfluenceInformation/Documents/CityofFolsom-DEIR/N_Folsom_PASP.pdf",
 "densitynod": "https://ceqanet.lci.ca.gov/2023070470/4", "sacrt": "https://www.sacrt.com/folsom/",
 "ucd2021": "https://health.ucdavis.edu/news/headlines/uc-davis-health-expands-care-for-patients-in-folsom/2021/10",
 "akt": "https://www.yahoo.com/news/thousands-homes-200-acre-medical-130000322.html",
 "update2024": "https://abc10.com/article/news/local/folsom-plan-area-receives-update-elementary-school-fire-station-open-fall-2024/103-bcf1d1e2-6ebc-49cf-bda0-976d901203ff",
 "regency": "https://www.tollbrothers.com/blog/regency-at-folsom-ranch-clubhouse-opening",
 "fs34abc": "https://abc10.com/article/news/local/folsom-orangevale/new-folsom-fire-station-34-plan-area-firefighter/103-c9e2d60f-7363-41fc-bc3a-8e2b04259589",
 "names": "https://www.folsom.ca.us/residents/names-about-town", "projinfo": "https://www.folsom.ca.us/government/parks-recreation/parks-and-trails/current-project-information",
 "parkplan": "https://folsom.ca.us/government/parks-recreation/resources-and-services/park-planning",
 "ft_trails": "https://folsomtimes.com/folsom-opens-three-miles-of-new-trails-at-mangini-ranch-south-of-us50/",
 "ft_walls": "https://folsomtimes.com/walls-rising-fast-at-south-folsoms-alder-creek-marketplace-multiple-businesses-already-signed/",
 "ft_safeway": "https://folsomtimes.com/safeway-signs-on-to-become-first-folsom-ranch-supermarket/",
 "ft_swap": "https://folsomtimes.com/city-green-lights-park-site-housing-swap-in-folsom-plan-area/",
 "ft_np1": "https://folsomtimes.com/city-approves-design-funding-for-next-folsom-plan-area-park/",
 "ft_jack": "https://folsomtimes.com/jackrabbit-hill-park-chosen-as-name-for-new-folsom-ranch-area-park/",
 "ft_alder": "https://folsomtimes.com/folsom-council-approves-plans-for-1424-home-alder-creek-community-in-4-1-vote/",
 "ft_heights": "https://folsomtimes.com/273-home-folsom-heights-community-gets-ok-by-planning-commission/",
 "ft_49": "https://folsomtimes.com/city-approves-final-map-for-49-home-subdivision-in-folsom-ranch/",
 "ft_sports": "https://folsomtimes.com/application-submitted-for-21-acre-folsom-ranch-sports-complex/",
 "pcrbp": "https://ceqanet.lci.ca.gov/2008092051/41", "javan": "https://ceqanet.lci.ca.gov/2008092051/43",
 "gfb": "https://goodfellowbros.com/?p=1169",
 "lafco_min": "https://saclafco.saccounty.gov/Meetings/Documents/2012/minutes/sac_031322.pdf",
 "lafco_find": "https://web.archive.org/web/20250417141424/https://saclafco.saccounty.gov/SphereofInfluenceInformation/Documents/FolsomAnnex_SOI/sac_030786.pdf",
 "mse": "https://web.archive.org/web/20240919203047/https://saclafco.saccounty.gov/Documents/sac_028976.pdf",
 "res8879": "https://saclafco.saccounty.gov/Documents/sac_028973.pdf",
 "vision05": "https://web.archive.org/web/20250507164225/https://saclafco.saccounty.gov/Meetings/Documents/2005/october/sac_006174.pdf",
 "soi98": "https://ceqanet.lci.ca.gov/1997042050/4", "corpyard18": "https://ceqanet.lci.ca.gov/2017112020/5", "habit": "https://www.verdictfoodservice.com/newsletters/habit-burger-grill-california-2", "sbux": "https://whatnow.com/sacramento/restaurants/starbucks-to-open-in-the-shops-at-folsom-ranch-in-2024/", "nwhm": "https://www.builderonline.com/?p=41227",
 "tmblog": "https://web.archive.org/web/20250620005739/https://blog.taylormorrison.com/2018/08/folsom-ranch-grand-opening/",
 "kbesq": "https://www.businesswire.com/news/home/20240322147108/en/KB-Home-Announces-the-Grand-Opening-of-Its-Newest-Community-Within-Folsom-Ranch-a-Premier-Master-Plan-in-Folsom-California",
 "tollpres": "https://www.tollbrothers.com/blog/toll-brothers-announces-new-luxury-home-community-in-folsom-california",
 "tollmodels": "https://www.tollbrothers.com/blog/folsom-california-model-home-grand-openings", "manginitrails": "https://ceqanet.lci.ca.gov/2025060500"})
def mapfig(lead=""):
    return (lead + '<figure class="s50mapfig"><a href="/south-of-50/south-of-50-map.svg"><picture><source media="(max-width:760px)" srcset="/south-of-50/south-of-50-map-phone.svg"><img src="/south-of-50/south-of-50-map.svg" width="1200" height="918" loading="lazy" '
            'alt="Map of Folsom south of Highway 50. The area runs from Highway 50 south to White Rock Road and from Prairie City Road east to the El Dorado County line. East Bidwell Street crosses it north to south. Six numbered places are listed below the map."></picture></a>'
            '<figcaption>Shaded: the Folsom city limit south of Highway 50. Yellow dots are open. The white dot is planned. Diamonds show about where the two proposed interchanges would go. The dotted line on the east side is the El Dorado County line. Tap the map to open it full size.</figcaption></figure>'
            '<ol class="s50legend">' + "".join(f'<li><a href="{u}">{n}</a><span>{st}</span></li>' for _, n, st, u in MARKS) + '</ol>'
            f'<p class="s50src">Map drawn from {a(S["osm"], "OpenStreetMap")} data, read {TODAY_TXT}. Every dot is placed from the map data. The marker for place 2 shows the corner the center is planned for.</p>')

hub_sections = blk(
 '<h2 id="start-here">Start here</h2>'
 '<div class="s50cards">'
 '<a class="seg-card" href="/south-of-50/history/"><strong>History</strong><span>How voters approved it in 2004, what Measure W required, and every first since.</span></a>'
 '<a class="seg-card" href="/south-of-50/measure-w/"><strong>Measure W and water</strong><span>The 2004 vote, the seven conditions it set, and where the water comes from.</span></a>'
 '<a class="seg-card" href="/south-of-50/annexation/"><strong>Annexation</strong><span>How the land became part of Folsom, step by step, from 1998 to the 2012 vote.</span></a>'
 '<a class="seg-card" href="/south-of-50/whats-built/"><strong>What\'s built</strong><span>Homes by community, who built them, and the schools, shops and services open now.</span></a>'
 '<a class="seg-card" href="/south-of-50/whats-coming/"><strong>What\'s coming</strong><span>The supermarket, three schools, more homes and the road work, each with its stage and source.</span></a>'
 '<a class="seg-card" href="/south-of-50/schools/"><strong>Schools</strong><span>Which schools serve the area now, and what opens when.</span></a>'
 '<a class="seg-card" href="/south-of-50/villages/"><strong>Villages and builders</strong><span>Every village the city lists, all 13 homebuilders, lot counts and status.</span></a>'
 '<a class="seg-card" href="/south-of-50/parks-and-trails/"><strong>Parks and trails</strong><span>The one park open, the eight planned, and more than 1,000 acres of protected open space.</span></a>'
 '<a class="seg-card" href="/south-of-50/roads/"><strong>Roads</strong><span>The Highway 50 interchanges, the White Rock Road expressway and what is proposed.</span></a>'
 '<a class="seg-card" href="/south-of-50/health-care/"><strong>Health care</strong><span>The UC Davis Health clinic, what Dignity Health plans, and the nearest hospital.</span></a>'
 '<a class="seg-card" href="/south-of-50/shopping-and-dining/"><strong>Shopping and dining</strong><span>What is open at The Shops, and what is coming with Safeway in 2027.</span></a>'
 '<a class="seg-card" href="/south-of-50/directory/"><strong>Directory</strong><span>Links to the builders, schools, shops and city records, each one opened and checked.</span></a>'
 '<a class="seg-card" href="/mello-roos/"><strong>Cost to own</strong><span>Mello-Roos, base tax and HOA dues, from real county tax bills.</span></a>'
 '<a class="seg-card" href="/south-of-50/sources/"><strong>Sources</strong><span>Every record this guide is built from, and the date each was checked.</span></a>'
 '</div>', first=True) + blk(
 '<h2 id="by-the-numbers">South of 50 by the numbers</h2>' + BLDG_STAMP +
 tiles([("4,962", "Homes and apartments finished"), ("227", "More under construction"),
        ("13", "Homebuilders with for-sale homes"), ("30%", "Of the land kept as natural open space, by city charter")]) +
 '<h3>Finished and still building, by community</h3>' + bars() +
 f'<p class="s50src">Source: {a(S["bldg"], "City of Folsom, 10-2026 Building Activity report")}. Finished means the city has issued a certificate of occupancy.</p>'
 '<p><a class="fs" href="/south-of-50/whats-built/">See who built what &rarr;</a></p>') + blk(
 '<h2 id="what-it-costs">What it costs to own south of 50</h2>'
 '<p>Every home south of 50 pays Mello-Roos. That is how the new roads, water lines and schools get paid for without billing the rest of Folsom. On sample 2026-27 bills, the district charges ran from $1,565 to $4,344 a year.</p>'
 + cost_table()) + blk(
 '<h2 id="where-it-is">Where it is</h2>' + mapfig() + MAPTEXT +
 '<h2 id="what-to-call-it" style="margin-top:44px">South of 50, Folsom Ranch or the Folsom Plan Area?</h2>'
 '<p>They are the same place. <strong>South of 50</strong> is what longtime Folsom residents say. <strong>Folsom Ranch</strong> is the name most builders and new residents use. <strong>Folsom Plan Area</strong> is the city\'s formal name, and the one you will see on council agendas and tax documents.</p>'
 f'<p>The area runs from Highway 50 south to White Rock Road, and from Prairie City Road east to the El Dorado County line. The city puts it at 3,520 acres. Source: {a(S["fpa"], "City of Folsom, Folsom Plan Area")}.</p>')

hub_faqs = [
 ("What is South of 50 in Folsom?",
  "It is the part of Folsom south of Highway 50, about 3,500 acres between Highway 50, White Rock Road, Prairie City Road and the El Dorado County line. Builders call it Folsom Ranch. The city calls it the Folsom Plan Area."),
 ("Is Folsom Ranch the same as South of 50?",
  "In everyday use, yes. The city's formal name for the whole area is the Folsom Plan Area. Folsom Ranch is the name most builders and residents use."),
 ("How many homes are south of Highway 50 in Folsom?",
  "4,962 homes and apartments were finished as of Nov 1, 2026, and 227 more were under construction, by the City of Folsom's monthly building report."),
 ("Do homes south of 50 in Folsom pay Mello-Roos?",
  "Yes. Every home south of 50 pays Mello-Roos. On sample 2026-27 Sacramento County bills, the district charges ran from $1,565 a year in Regency at Folsom Ranch to $4,344 in White Rock Springs Ranch. The amount depends on home size, type and phase."),
 ("Is there a grocery store south of 50 in Folsom?",
  "Not yet. Safeway is signed as the anchor of Alder Creek Marketplace at East Bidwell Street and Alder Creek Parkway. The developer plans to open in fall 2027."),
 ("Are there schools south of 50 in Folsom?",
  "Two elementary schools are open, Mangini Ranch Elementary and Alder Creek Elementary. Middle school students go to Folsom Middle and high school students go to Folsom High until new campuses open."),
]
hub_faqs = [(q, x, x) for q, x in hub_faqs]

page("/south-of-50/",
 "South of 50 in Folsom: History, What's Built and What It Costs",
 "A plain guide to Folsom south of Highway 50, also called Folsom Ranch: how it started, what is built, who built it and what it costs to own, from city and county records.",
 "South of 50", "Folsom · South of 50", "What is South of 50 in Folsom?",
 "<strong>It is Folsom's newest part of town, about 3,500 acres south of Highway 50.</strong> Builders and residents call it Folsom Ranch. The city calls it the Folsom Plan Area. 4,962 homes and apartments were finished as of Nov 1, 2026. Folsom broker Scott Kirk keeps this guide from city, school district and county records.",
 ["<strong>Where:</strong> between Highway 50, White Rock Road, Prairie City Road and the El Dorado County line.",
  "<strong>When:</strong> voters cleared the way in 2004. The first family moved in during 2018.",
  "<strong>Cost:</strong> every home pays Mello-Roos. Sample bills ran $1,565 to $4,344 a year."],
 '<h2 id="at-a-glance">South of 50 at a glance</h2>' + BLDG_STAMP +
 table("What is open and built today", [], [
  ("Homes and apartments finished", "4,962"), ("Under construction", "227"), ("Homebuilders", "13"),
  ("Elementary schools open", "2"), ("Parks open", "1 of 9 planned"), ("Fire stations open", "1 of 2 planned"),
  ("First supermarket", "Planned fall 2027")], numcols=(1,)) +
 f'<p class="note">Home counts from the {a(S["bldg"], "city building report")}. Park and fire station plans from the {a("https://www.folsom.ca.us/Home/Components/News/News/3254/211?npage=4", "City of Folsom")}.</p>',
 hub_sections, hub_faqs, CTA_H2, CTA_P, btn2=("/south-of-50/whats-built/", "See what's built"))

# ================================================================ HISTORY
ICON_WATER = '<svg viewBox="0 0 64 64" aria-hidden="true"><circle cx="32" cy="32" r="30" fill="#f4f3ef"/><path d="M32 13 C24 25 19 31 19 38 a13 13 0 0 0 26 0 C45 31 40 25 32 13z" fill="#ffe100" stroke="#1b1b1c" stroke-width="2.4" stroke-linejoin="round"/></svg>'
ICON_PAY = '<svg viewBox="0 0 64 64" aria-hidden="true"><circle cx="32" cy="32" r="30" fill="#f4f3ef"/><path d="M14 34 L32 19 L50 34" fill="none" stroke="#1b1b1c" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/><rect x="19" y="33" width="26" height="16" fill="#fff" stroke="#1b1b1c" stroke-width="2.4" stroke-linejoin="round"/><circle cx="32" cy="41" r="5" fill="#ffe100" stroke="#1b1b1c" stroke-width="2"/></svg>'
ICON_OAK = '<svg viewBox="0 0 64 64" aria-hidden="true"><circle cx="32" cy="32" r="30" fill="#f4f3ef"/><path d="M32 50 V35" stroke="#1b1b1c" stroke-width="2.6" stroke-linecap="round"/><path d="M20 34 a8 8 0 0 1 2-15 a11 11 0 0 1 20 0 a8 8 0 0 1 2 15z" fill="#ffe100" stroke="#1b1b1c" stroke-width="2.4" stroke-linejoin="round"/><path d="M16 50 H48" stroke="#1b1b1c" stroke-width="2.4" stroke-linecap="round"/></svg>'

TL = [("1999", False, "The city starts studying growth south of 50.", ""),
      ("2001", False, "The land joins Folsom's sphere of influence.", "The county boundary commission, LAFCO, set one condition. The whole area had to be planned as one piece, not built a parcel at a time."),
      ("2004", True, "Voters pass Measure W.", "About two-thirds vote yes. The measure sets the rules for building."),
      ("2005", False, "Planning begins.", "The City Council reviews five possible layouts on Jan 25."),
      ("2011", False, "The council adopts the Folsom Plan Area Specific Plan.", "The plan and its environmental report set where homes, shops, schools and open space go."),
      ("2012", True, "LAFCO approves the annexation.", "The land becomes part of the City of Folsom."),
      ("2015", False, "$250 million goes into main roads, water and sewer.", "That is the city's count of the backbone work."),
      ("2017", False, "The city issues the first home building permit.", ""),
      ("2018", True, "The first home is occupied.", "Taylor Morrison opens its first model homes here, Azure and Dakota, in September.")]
tl_html = '<ol class="s50tl">' + "".join(
    f'<li{" class=key" if k else ""}><span class="yr">{y}</span><span class="dot" aria-hidden="true"></span><p><strong>{t}</strong>{d}</p></li>'
    for y, k, t, d in TL) + "</ol>"

FIRSTS = [("Oct 26, 2022", "White Rock Road reopens as a four-lane expressway from Prairie City Road to East Bidwell Street, part of the Capital SouthEast Connector", a(S["conn"], "Rancho Cordova Independent")),
          ("Dec 7, 2023", "First business: Capriotti's Sandwich Shop at The Shops at Folsom Ranch", a(S["cap"], "ABC10")),
          ("Feb 3, 2024", "Slice House by Tony Gemignani opens", a(S["slice"], "Pizza Marketplace")),
          ("Sept 26, 2024", "Fire Station 34 opens at 3255 Westwood Drive", a(S["park"], "ABC10")),
          ("Dec 20, 2024", "First credit union branch: Golden 1", a(S["g1"], "Golden 1")),
          ("Sept 2, 2025", "UC Davis Health opens its Folsom Medical Care Clinic to patients", a(S["ucd"], "UC Davis Health")),
          ("Fall 2027, planned", "First supermarket: Safeway at Alder Creek Marketplace", a(S["safeway"], "Connect CRE"))]

def tl(items):
    return '<ol class="s50tl">' + "".join(
        f'<li{" class=key" if k else ""}><span class="yr">{y}</span><span class="dot" aria-hidden="true"></span><p><strong>{t}</strong>{d}</p></li>'
        for y, k, t, d in items) + "</ol>"

hist_sections = blk(
 '<h2 id="the-short-version">The short version</h2>'
 '<p>For most of Folsom\'s history, Highway 50 was the south edge of town. The land past it sat outside the city limits. In 1999 the city started asking whether Folsom should grow there, and who should control it if it did.</p>'
 '<p>In 2001 the county boundary commission, called LAFCO, put the land in Folsom\'s sphere of influence. Three years later the question went to the voters.</p>', first=True) + blk(
 '<h2 id="before-the-plan">Before the plan: gold, then cattle</h2>' + stamp(f'Folsom Plan Area Specific Plan and state landmark records, read <time datetime="{TODAY}">{TODAY_TXT}</time>') +
 tl([("1850s", True, "Gold brings settlers.", "Prairie City, a mining town at what is now Prairie City Road and Highway 50, had 15 stores and 10 hotels and boarding houses in July 1853. The state landmark sits just north of the freeway."),
     ("1856", False, "The first railroad from Sacramento reaches Folsom.", ""),
     ("To 1860", False, "White Rock Road carries freight.", "The city plan says the road was also a Pony Express route until 1860."),
     ("After", False, "Mining gives way to ranching.", "Settlers turned large tracts into family farms and cattle ranches. The plan says the land was used for grazing, because poor soil and little groundwater ruled out full-scale farming."),
     ("To 2012", False, "Zoned for agriculture.", "Sacramento County zoned the land for agriculture. The plan counted 24 parcels held by 12 owners, with one house near the middle and radio towers on the highest hill.")]) +
 f'<p class="s50src">Sources: {a("https://web.archive.org/web/20250418094229/https://saclafco.saccounty.gov/SphereofInfluenceInformation/Documents/CityofFolsom-DEIR/N_Folsom_PASP.pdf", "Folsom Plan Area Specific Plan, on file with Sacramento LAFCO")}. {a("https://ohp.parks.ca.gov/ListedResources/Detail/464", "California Historical Landmark 464, Prairie City")}.</p>') + blk(
 '<h2 id="what-measure-w-required">What Measure W required</h2>' +
 stamp(f'City of Folsom, Folsom Plan Area history page, read <time datetime="{TODAY}">{TODAY_TXT}</time>') +
 '<p>Measure W went to Folsom voters in November 2004. It did more than say yes to annexation. It wrote seven conditions into the city charter, covering water, transportation, open space, schools, the development plan, public notice and how the measure is carried out. The city history page highlights three.</p>'
 '<div class="s50rules">'
 f'<div class="s50rule">{ICON_WATER}<h3>New water</h3><p>The city had to secure a new water supply for the area. It could not come out of the supply for homes north of 50.</p></div>'
 f'<div class="s50rule">{ICON_PAY}<h3>Growth pays its own way</h3><p>People already living in Folsom would not pay for the new roads, schools and pipes.</p></div>'
 f'<div class="s50rule">{ICON_OAK}<h3>30% stays open</h3><p>Thirty percent of the land had to stay natural open space, to protect oak woodland and habitat.</p></div>'
 '</div>'
 '<p>Those rules still shape what you see south of 50. The second one is why the area has its own Mello-Roos districts. New homes pay for the new roads, water and schools. <a href="/mello-roos/">See what Mello-Roos costs by neighborhood</a>.</p>'
 f'<p class="s50src">Sources: {a(S["hist"], "City of Folsom, Folsom Plan Area history")} and the {a(S["mw"], "city summary of Measure W")}.</p>') + blk(
 '<h2 id="from-plan-to-first-house">From plan to first house</h2>' +
 stamp(f'City of Folsom records, read <time datetime="{TODAY}">{TODAY_TXT}</time>') + tl_html +
 f'<p class="s50src">Sources: {a(S["annex"], "City of Folsom annexation history presentation, April 2024")}. {a(S["hist"], "City of Folsom, Folsom Plan Area history")}. {a(S["tm"], "Taylor Morrison news release, Sept 5, 2018")}.</p>') + blk(
 '<h2 id="the-firsts-since-then">The firsts since then</h2>' +
 table("Dated firsts south of 50", ["Date", "First", "Source"], FIRSTS, cls="s50stk") +
 '<p><a class="fs" href="/south-of-50/whats-built/">See everything that is built now &rarr;</a></p>')

hist_faqs = [
 ("When was the land south of Highway 50 annexed into Folsom?", "LAFCO approved the annexation in 2012. Voters had cleared the way in 2004 with Measure W, and the City Council adopted the plan for the area in 2011."),
 ("What is Measure W in Folsom?", "A 2004 city charter measure. It cleared the way for Folsom to annex the land south of Highway 50 on seven conditions. They include a new water supply, no cost to existing residents for the new roads and schools, and 30% of the land kept as natural open space."),
 ("Is Folsom Ranch the same as South of 50?", "In everyday use, yes. The city's formal name for the whole area is the Folsom Plan Area. Folsom Ranch is the name most builders and residents use."),
 ("When did people start living south of 50 in Folsom?", "In 2018. The city issued the first home building permit in 2017 and the first home was occupied the next year."),
 ("How many homes are south of 50 now?", "4,962 homes and apartments had a certificate of occupancy as of Nov 1, 2026, by the City of Folsom's monthly building report."),
]
hist_faqs = [(q, x, x) for q, x in hist_faqs]

page("/south-of-50/history/",
 "History of South of 50 in Folsom: Measure W to the First Homes",
 "How Folsom came to build south of Highway 50: the 2004 Measure W vote, what it required, the 2012 annexation, the first homes in 2018 and every first since.",
 "History", "South of 50 · History", "How did Folsom end up building south of Highway 50?",
 "<strong>Folsom voters chose it in 2004.</strong> About two-thirds of them passed Measure W, which cleared the way for the city to annex the land south of Highway 50 and set the rules for building there. The first family moved in 14 years later, in 2018. Folsom broker Scott Kirk put this timeline together from city records.",
 ["<strong>Size:</strong> about 3,500 acres between Highway 50, White Rock Road, Prairie City Road and the El Dorado County line.",
  "<strong>Today:</strong> 4,962 homes and apartments finished as of Nov 1, 2026.",
  "<strong>Names you will hear:</strong> South of 50, Folsom Ranch and the Folsom Plan Area. They all mean the same place."],
 '<h2 id="key-dates">The five dates that matter</h2>' + stamp(f'City of Folsom records, read <time datetime="{TODAY}">{TODAY_TXT}</time>') +
 table("From the vote to the first front door", [], [
  ("2004", "Voters pass Measure W"), ("2011", "City Council adopts the plan"), ("2012", '<a href="/south-of-50/annexation/">Annexation approved</a>'),
  ("2017", "First home building permit"), ("2018", "First home occupied")]) +
 f'<p class="note">Source: {a(S["annex"], "City of Folsom annexation history, April 2024")}.</p>',
 hist_sections, hist_faqs, CTA_H2, CTA_P, btn2=("#from-plan-to-first-house", "See the timeline"))

# ================================================================ WHAT'S BUILT
BUILDERS = [("Taylor Morrison", "Mangini Ranch: Azure, Dakota, Villages 6 and 7, and all of Phase 3"),
 ("Tri Pointe Homes", "Mangini Ranch: Brookstone, Waterstone, Creekstone, Sendero and five more villages"),
 ("Lennar", "Mangini Ranch: Oakleaf, Copperwood and Rockcress. Russell Ranch Phases 2 and 3. White Rock Springs Ranch Villages 4 to 7"),
 ("KB Home", "Mangini Ranch Phase 2 and Enclave at Folsom Ranch"),
 ("The New Home Company", "Russell Ranch: Golden Hills and Silver Crest"),
 ("Meritage Homes", "Russell Ranch: Steel Canyon"), ("Anthem United Homes", "Russell Ranch: Iron Ridge"),
 ("Richmond American Homes", "White Rock Springs Ranch and Carr Trust"),
 ("John Mourier Construction", "White Rock Springs Ranch Village 9"),
 ("Beazer Homes", "Mangini Ranch Phase 2, Village 3"), ("Signature Homes", "Mangini Ranch Phase 2, Village 7"),
 ("Shawood", "Broadstone Estates"), ("Toll Brothers", "Its own twelve phases")]
assert len(BUILDERS) == 13

built_sections = blk(
 '<h2 id="homes-by-community">Homes by community</h2>' + BLDG_STAMP +
 tiles([("4,962", "Homes and apartments finished"), ("227", "Under construction"), ("5,719", "Lots and units mapped so far"), ("87%", "Of mapped homes finished")]) +
 bars() +
 table("Lots and units by community, as of Nov 1, 2026", ["Community", "Mapped", "Finished", "Under construction"],
       [(n, f"{m:,}", f"{f:,}", f"{u:,}") for n, m, f, u in COMM] + [("<strong>Total</strong>", "<strong>5,719</strong>", "<strong>4,962</strong>", "<strong>227</strong>")],
       numcols=(1, 2, 3)) +
 f'<p class="note">Source: {a(S["bldg"], "City of Folsom, 10-2026 Building Activity report")}. "Finished" means the city has issued a certificate of occupancy. Mangini Ranch includes 265 planned apartments with no permits yet. The city posts a new report each month in its {a(S["bldgfolder"], "building activity folder")}.</p>', first=True) + blk(
 '<h2 id="who-built-what">Who built what</h2>' + BLDG_STAMP +
 '<p>Thirteen homebuilders have built for-sale homes south of 50. Lennar, Toll Brothers and Tri Pointe Homes have the most lots.</p>'
 '<p><a class="fs" href="/south-of-50/villages/#builders">See all 13 builders &rarr;</a></p><p><a class="fs" href="/south-of-50/villages/">See every village &rarr;</a></p>'
 '<p>Apartments: Mangini Place, 152 affordable units by St. Anton Communities. Atwell at Folsom Ranch, 278 units by Van Daele Homes.</p>'
 f'<p class="s50src">Source: {a(S["bldg"], "City of Folsom, 10-2026 Building Activity report")}.</p>') + blk(
 '<h2 id="still-building">Still building</h2>' + BLDG_STAMP +
 '<p>Most villages are done. As of Nov 1, 2026 the city showed homes under construction in five places.</p>' +
 table("Homes under construction", ["Where", "Builder", "Homes"], [
  ("Toll Brothers phases", "Toll Brothers", "123 homes"), ("Russell Ranch Phase 2, Village 5", "Lennar", "36 homes"),
  ("Mangini Ranch Phase 2, Villages 5 and 6", "KB Home", "33 homes"), ("Sendero, Mangini Ranch", "Tri Pointe Homes", "21 homes"),
  ("Broadstone Estates", "Shawood", "13 homes")], cls="s50stk") +
 '<p class="note">These add to 226. The city total of 227 includes one more home in Mangini Ranch Phase 1C.</p>') + blk(
 '<h2 id="schools-parks-and-safety">Schools, parks and safety</h2>' +
 table("Open now", ["Place", "Address", "Source"], [
  (a("https://mre.fcusd.org/", "Mangini Ranch Elementary"), "4640 Sparrow Dr", a(S["fcusd"], "FCUSD")),
  (a("https://ace.fcusd.org/", "Alder Creek Elementary"), "4545 Old Ranch Way", a(S["fcusd"], "FCUSD")),
  ("Prospector Park, 11.8 acres, open since December 2024", "4578 Sparrow Dr", a(S["park"], "ABC10")),
  ("Mangini Ranch trails, about three miles, open since Oct 28, 2026", "Start at Prospector Park", a(S["ft_trails"], "Folsom Times")),
  ("Fire Station 34, opened Sept 26, 2024", "3255 Westwood Dr", a(S["fs34"], "City of Folsom") + ". Date from " + a(S["park"], "ABC10"))], cls="s50stk") +
 '<p>Middle school students go to Folsom Middle and high school students go to Folsom High, both north of 50, until new campuses open. The school district plans a third elementary school, Rocky Ridge, for 2028. Its dates depend on home sales and funding.</p>'
 f'<p class="s50src">Source: {a(S["fcusd"], "Folsom Cordova Unified School District, Folsom Ranch page")}.</p>') + blk(
 '<h2 id="health-care-shops-and-services">Health care, shops and services</h2>' +
 table("Open now", ["Place", "Address", "Opened"], [
  (a(S["ucdclinic"], "UC Davis Health Folsom Medical Care Clinic"), "14264 Innovation Dr", "Sept 2, 2025"),
  (a("https://capriottis.com/locations/ca/folsom/bidwell-folsom-26234909", "Capriotti's Sandwich Shop"), "3230 E Bidwell St", "Dec 7, 2023"),
  (a("https://slicehouse.com/folsom", "Slice House by Tony Gemignani"), "3210 E Bidwell St #100", "Feb 3, 2024"),
  (a("https://www.bentoboxrestaurants.com/", "Bento Box"), "3210 E Bidwell St #120", "2024"),
  (a(S["g1"], "Golden 1 Credit Union"), "3230 E Bidwell St #140", "Dec 20, 2024"),
  (a(S["habit"], "Habit Burger and Grill"), "3290 E Bidwell St", "July 16, 2025"),
  ("Starbucks", "3250 E Bidwell St", "Open. Date not on file"),
  ("Chevron with ExtraMile", "3240 E Bidwell St", "Open. Date not on file"),
  (a("https://folsomranchvet.com/", "Folsom Ranch Veterinary Hospital and Urgent Care"), "3260 E Bidwell St", "Open. Date not on file")], cls="s50stk") +
 '<p>All but the clinic are at The Shops at Folsom Ranch, on East Bidwell Street at Alder Creek Parkway. <a href="/south-of-50/directory/">The directory</a> has every link in one place.</p>'
 f'<p>The first supermarket is still to come. Safeway is signed as the anchor of Alder Creek Marketplace, across the street, with opening planned for fall 2027. Source: {a(S["safeway"], "Connect CRE, May 2026")}.</p>') + blk(
 '<h2 id="roads">Roads</h2>'
 f'<p>White Rock Road, the south edge of the area, was rebuilt as a four-lane expressway from Prairie City Road to East Bidwell Street. It opened Oct 26, 2022 as part of the Capital SouthEast Connector. Source: {a(S["conn"], "Rancho Cordova Independent")}.</p>'
 f'<p>Inside the area, the city counts a $250 million investment in the main roads, water and sewer, dated 2015. Source: {a(S["annex"], "City of Folsom, April 2024")}.</p>') + blk(
 '<h2 id="what-it-costs-to-own-here">What it costs to own here</h2>'
 '<p>Every home south of 50 pays Mello-Roos. On sample 2026-27 bills, the district charges ran from $1,565 to $4,344 a year. <a href="/south-of-50/#what-it-costs">See the sample bill for each neighborhood</a>.</p>')

built_faqs = [
 ("How many homes are south of Highway 50 in Folsom?", "4,962 homes and apartments were finished as of Nov 1, 2026, and 227 more were under construction, by the City of Folsom's monthly building report."),
 ("Which builders build in Folsom Ranch?", "Thirteen have built for-sale homes: Taylor Morrison, Tri Pointe Homes, Lennar, KB Home, The New Home Company, Meritage Homes, Anthem United Homes, Richmond American Homes, John Mourier Construction, Beazer Homes, Signature Homes, Shawood and Toll Brothers."),
 ("What are the neighborhoods south of 50 in Folsom?", "The city tracks seven: Mangini Ranch, Russell Ranch, White Rock Springs Ranch, Enclave at Folsom Ranch, Broadstone Estates, Carr Trust and the Toll Brothers phases. Each has smaller villages inside it."),
 ("Is there a grocery store south of 50 in Folsom?", "Not yet. Safeway is signed as the anchor of Alder Creek Marketplace, with opening planned for fall 2027."),
 ("Are there schools south of 50 in Folsom?", "Two elementary schools are open, Mangini Ranch Elementary and Alder Creek Elementary. A third elementary, a middle school and a high school are planned."),
]
built_faqs = [(q, x, x) for q, x in built_faqs]

page("/south-of-50/whats-built/",
 "What's Built South of 50 in Folsom: Homes, Builders, Schools and Shops",
 "4,962 homes and apartments are finished south of Highway 50 in Folsom as of Nov 1, 2026. Homes by community, the 13 builders, schools, parks, shops and services.",
 "What's built", "South of 50 · What's built", "What has been built south of Highway 50 in Folsom?",
 "<strong>4,962 homes and apartments are finished.</strong> That is the city's count as of Nov 1, 2026, with 227 more under construction. Thirteen homebuilders have built here since the first permit in 2017. Folsom broker Scott Kirk read these numbers from the City of Folsom's monthly building report.",
 ["<strong>Mapped so far:</strong> 5,719 lots and units, so about 87% are finished.",
  "<strong>Open now:</strong> two elementary schools, a fire station, a park, a UC Davis Health clinic and one shopping center.",
  "<strong>Still to come:</strong> the first supermarket, planned for fall 2027, and three more schools."],
 '<h2 id="the-count">The count, by community</h2>' + BLDG_STAMP +
 table("Homes and apartments finished", [], [(n, f"{f:,}") for n, m, f, u in COMM] + [("<strong>Total</strong>", "<strong>4,962</strong>")], numcols=(1,)) +
 f'<p class="note">Source: {a(S["bldg"], "City of Folsom, 10-2026 Building Activity report")}.</p>',
 built_sections, built_faqs, CTA_H2, CTA_P, btn2=("#who-built-what", "See who built what"))

# ================================================================ DIRECTORY
def dtable(cap, rows):
    return table(cap, ["Name", "What and where", "Link"], rows, cls="s50dir s50stk")

dir_sections = blk(
 '<h2 id="homes-selling-now">New homes selling now</h2>' +
 dtable("Builder communities with their own page", [
  ("Preserve at Folsom Ranch", "Toll Brothers. Sales office at 4005 Boulder Creek Way", a("https://www.tollbrothers.com/luxury-homes-for-sale/California/Preserve-at-Folsom-Ranch", "Toll Brothers")),
  ("Regency at Folsom Ranch", "Toll Brothers, 55 and over. Sales office at 3561 Olive Orchard Dr", a("https://www.tollbrothers.com/luxury-homes-for-sale/California/Regency-at-Folsom-Ranch", "Toll Brothers")),
  ("Esquire at Folsom Ranch", "KB Home. Sales office at 4576 Blacktail Way", a("https://www.kbhome.com/new-homes-sacramento/esquire-at-folsom-ranch", "KB Home")),
  ("Sendero at Folsom Ranch", "Tri Pointe Homes, condos. Sales office at 14545 Southpointe Dr", a("https://www.tripointehomes.com/ca/sacramento/sendero-at-folsom-ranch", "Tri Pointe Homes")),
  ("Folsom by Shawood", "Shawood, in Broadstone Estates. 4641 Dehone Cir", a("https://shawood.com/community/folsom/", "Shawood")),
  ("The Trails at Broadstone Estates", "Woodside Homes. Sales office at 4613 Dewey Oak Dr", a("https://www.woodsidehomes.com/findmyhome/northern-california/folsom/the-trails", "Woodside Homes")),
  ("Copper Vue at Russell Ranch", "Lennar, gated townhomes. Listed as coming soon", a("https://www.lennar.com/new-homes/california/sacramento/folsom/copper-vue-at-russell-ranch", "Lennar"))]) +
 '<p class="note">Builders change what is for sale week to week. Check the builder page for today\'s homes and prices. For the cost to own in each area, see <a href="/regency-folsom-ranch/">Regency</a>, <a href="/russell-ranch/">Russell Ranch</a>, <a href="/mangini-ranch/">Mangini Ranch</a> and <a href="/white-rock-springs-ranch/">White Rock Springs Ranch</a>.</p>', first=True) + blk(
 '<h2 id="apartments">Apartments</h2>' +
 dtable("Apartment communities", [
  ("Atwell at Folsom Ranch", "278 apartments. 14481 Southpointe Dr", a("https://atwellatfolsomranch.com/", "atwellatfolsomranch.com")),
  ("Mangini Place", "152 affordable apartments. 14776 Mangini Pkwy", a("https://www.manginiplace.com/", "manginiplace.com"))])) + blk(
 '<h2 id="schools">Schools</h2>' +
 dtable("Public schools serving South of 50", [
  ("Mangini Ranch Elementary", "Open. 4640 Sparrow Dr", a("https://mre.fcusd.org/", "mre.fcusd.org")),
  ("Alder Creek Elementary", "Open. 4545 Old Ranch Way", a("https://ace.fcusd.org/", "ace.fcusd.org")),
  ("Rocky Ridge Elementary", "Scheduled for 2028. 3316 Rock Springs Ranch Dr", a(S["fcusd"], "FCUSD")),
  ("Buffalo Creek High School", "Tentative, Phase 1 in 2031", a(S["fcusd"], "FCUSD")),
  ("Prairie City Middle School", "Tentative, Phase 1 in 2033", a(S["fcusd"], "FCUSD"))]) +
 '<p class="note">The school district says the planned dates depend on home sales, buildout and funding.</p>') + blk(
 '<h2 id="eat-shop-and-bank">Eat, shop and bank</h2>' +
 dtable("The Shops at Folsom Ranch, East Bidwell St at Alder Creek Pkwy", [
  ("Capriotti's Sandwich Shop", "Sandwiches. 3230 E Bidwell St", a("https://capriottis.com/locations/ca/folsom/bidwell-folsom-26234909", "capriottis.com")),
  ("Slice House by Tony Gemignani", "Pizza. 3210 E Bidwell St #100", a("https://slicehouse.com/folsom", "slicehouse.com")),
  ("Bento Box", "Sushi and Japanese. 3210 E Bidwell St #120", a("https://www.bentoboxrestaurants.com/", "bentoboxrestaurants.com")),
  ("Golden 1 Credit Union", "Folsom Ranch branch. 3230 E Bidwell St #140", a(S["g1"], "golden1.com")),
  ("Habit Burger and Grill", "Burgers, with a drive-thru. 3290 E Bidwell St", a("https://www.habitburger.com/", "habitburger.com")),
  ("Folsom Ranch Veterinary Hospital and Urgent Care", "Vet. 3260 E Bidwell St", a("https://folsomranchvet.com/", "folsomranchvet.com"))]) +
 '<h3>Coming: Alder Creek Marketplace</h3>'
 f'<p>The first supermarket south of 50 is planned here, across East Bidwell Street from The Shops. The developer plans to open in fall 2027 and has announced these tenants: Safeway and a Safeway fuel station, Chipotle, MOD Pizza, Jersey Mike\'s, Paris Baguette, Nail Chateau II, Jet Set Pilates, Next Health, SAFE Credit Union, BMO and Pacific Dental Services. None are open yet. Source: {a(S["safeway"], "Connect CRE, May 2026")}.</p>') + blk(
 '<h2 id="health-care">Health care</h2>' +
 dtable("Open now", [
  ("UC Davis Health Folsom Medical Care Clinic", "Primary and specialty care. 14264 Innovation Dr", a(S["ucdclinic"], "health.ucdavis.edu"))])) + blk(
 '<h2 id="parks-fire-and-city">Parks, fire and city services</h2>' +
 dtable("City places", [
  ("Prospector Park", "11.8 acres, the first of nine planned parks. 4578 Sparrow Dr", a(S["park"], "ABC10 story")),
  ("Mangini Ranch trails", "About three miles of paved trail, open since Oct 28, 2026. Start at Prospector Park", a(S["ft_trails"], "Folsom Times")),
  ("Jackrabbit Hill Park", "Planned. Empire Ranch Rd at Mangini Pkwy. City target is July 2028", a(S["projinfo"], "City of Folsom")),
  ("City parks and trails projects", "The city's running list, with schedules", a(S["projinfo"], "City of Folsom")),
  ("Fire Station 34", "Opened Sept 26, 2024. 3255 Westwood Dr", a(S["fs34"], "City of Folsom") + ". Date from " + a(S["park"], "ABC10")),
  ("Police records counter", "At Fire Station 34. Tuesday to Thursday, 8 a.m. to noon", a("https://www.folsom.ca.us/Home/Components/News/News/4122/211", "City of Folsom"))])) + blk(
 '<h2 id="community">Community</h2>' +
 dtable("Churches and groups", [
  ("Beacon Church", "Meets at 4640 Sparrow Dr", a("https://www.beaconfolsom.com/", "beaconfolsom.com"))])) + blk(
 '<h2 id="city-records">City and district records</h2>'
 '<p>These are the records this guide is built from. They are the best place to check anything for yourself.</p>' +
 dtable("Public records", [
  ("Folsom Plan Area", "The city's home page for South of 50", a(S["fpa"], "City of Folsom")),
  ("Monthly building reports", "Homes permitted and finished, by village and builder", a(S["bldgfolder"], "City of Folsom")),
  ("Plan area history", "Measure W and the planning timeline", a(S["hist"], "City of Folsom")),
  ("Schools for Folsom Ranch", "Which schools serve the area now, and what is planned", a(S["fcusd"], "FCUSD")),
  ("Capital SouthEast Connector", "The White Rock Road expressway", a("https://www.connectorjpa.com/project-overview", "Connector JPA"))]))

_n = dir_sections.count('<tr') - dir_sections.count('<thead')
_secs = re.findall(r'<h2 id="([^"]+)">([^<]+)</h2>', dir_sections)
dir_sections = dir_sections.replace('<h2 id="homes-selling-now">', '<h2 id="whats-listed">What is listed</h2>' + tiles([(str(dir_sections.count('rel="noopener"')), "Outside links in the tables, each one opened and checked"), (str(len(_secs)), "Sections"), ("0", "Home-based businesses. They are left out"), (TODAY_TXT, "Last checked")]) +
  '<div class="s50cards">' + "".join(f'<a class="seg-card" href="#{i}"><strong>{t}</strong><span>Jump to this list.</span></a>' for i, t in _secs) + '</div></div></section><section class="blk"><div class="wrap narrow">\n<h2 id="homes-selling-now">', 1)
dir_faqs = [
 ("What restaurants are south of 50 in Folsom?", "Capriotti's Sandwich Shop, Slice House by Tony Gemignani and Bento Box are open at The Shops at Folsom Ranch, on East Bidwell Street at Alder Creek Parkway. More are announced for Alder Creek Marketplace, planned to open in fall 2027."),
 ("Which builders are selling new homes south of 50 in Folsom?", "Toll Brothers, KB Home, Tri Pointe Homes, Shawood, Woodside Homes and Lennar all have community pages for homes south of 50. Builders change what is for sale often, so check each builder's page."),
 ("Is there a hospital or clinic south of 50 in Folsom?", "The UC Davis Health Folsom Medical Care Clinic opened to patients on Sept 2, 2025 at 14264 Innovation Drive. It offers primary and specialty care."),
 ("How is this directory checked?", "Every link was opened on the date shown at the top of the page. A place is listed only when it has a public storefront or an official page. Home-based businesses are not listed."),
]
dir_faqs = [(q, x, x) for q, x in dir_faqs]

page("/south-of-50/directory/",
 "South of 50 Folsom Directory: Builders, Schools, Shops and City Links",
 "Checked links for Folsom south of Highway 50: new home builders, apartments, schools, restaurants, health care, parks and the city records behind them.",
 "Directory", "South of 50 · Directory", "Where do I find everything south of 50 in Folsom?",
 f"<strong>Here, in one list.</strong> Builders, apartments, schools, places to eat, health care, parks and the city records, each with a link to its own page. Folsom broker Scott Kirk keeps the list. Every link was opened and checked on {TODAY_TXT}.",
 ["<strong>Listed:</strong> places with a public storefront or an official page.",
  "<strong>Not listed:</strong> home-based businesses, and anything not confirmed open.",
  "<strong>Missing something?</strong> Tell Scott and it gets checked and added."],
 '<h2 id="jump">Jump to</h2>'
 '<ul class="srcs">' + "".join(f'<li><a href="#{i}">{t}</a></li>' for i, t in [
  ("homes-selling-now", "New homes selling now"), ("apartments", "Apartments"), ("schools", "Schools"),
  ("eat-shop-and-bank", "Eat, shop and bank"), ("health-care", "Health care"),
  ("parks-fire-and-city", "Parks, fire and city services"), ("city-records", "City and district records")]) + '</ul>',
 dir_sections, dir_faqs, "Know a place that should be here?",
 "Send me the name and I'll check it and add it. And if you are looking at a home south of 50, send the address. I'll pull the tax bill, the Mello-Roos and the HOA dues. No charge.",
 btn1=("#contact", "Suggest a place"), btn2=("/south-of-50/whats-built/", "See what's built"))


# ================================================================ shared for new pages
S.update({
 "council": "https://www.folsom.ca.us/government/city-council-and-commissions/council-meetings-agendas-and-minutes",
 "semi": "https://www.folsom.ca.us/home/showpublisheddocument/20730/638803242484000000",
 "veranda_pp": "https://www.folsom.ca.us/home/showpublisheddocument/22618/638944036065930000",
 "tcn_pp": "https://www.folsom.ca.us/home/showpublisheddocument/19965/638737577629700000",
 "hills_pp": "https://www.folsom.ca.us/home/showpublisheddocument/19629/638695052707200000",
 "tollnoe": "https://ceqanet.lci.ca.gov/2008092051/44",
 "tollstaff": "https://mccmeetingspublic.blob.core.usgovcloudapi.net/folsomca-meet-8dd88e3260824242a8ac2d1cac741b89/ITEM-Attachment-001-995efaa297f440e9b0c0458f7b01c850.pdf",
 "density": "https://folsom.ca.us/government/community-development/housing-services/targeted-multi-family-and-mixed-use-housing-study",
 "jpa": "https://www.connectorjpa.com/project-overview",
 "transport": "https://www.folsom.ca.us/government/community-development/planning-services/folsom-plan-area/transportation-and-infrastructure",
 "erri": "https://folsomca.portal.civicclerk.com/event/132/files/report/94",
 "erri_pp": "https://folsomca.portal.civicclerk.com/event/132/files/attachment/168",
 "ft_erri": "https://folsomtimes.com/folsom-approves-10-72m-design-agreement-for-empire-ranch-road-interchange-project/",
 "parks": "https://www.folsom.ca.us/Home/Components/News/News/3254/211?npage=4",
 "aces": "https://www.abc10.com/article/news/local/fcusd-board-approves-construction-of-alder-creek-elementary-school-folsom/103-b9d8e321-cc1f-4f68-aa87-7fefd1c25fec",
 "kfbk": "https://kfbk.iheart.com/featured/the-afternoon-news-with-kitty-o-neal/content/2020-02-11-folsom-cordova-will-break-ground-on-first-new-school-in-over-a-decade/",
 "copper": "https://www.lennar.com/new-homes/california/sacramento/folsom/copper-vue-at-russell-ranch",
 "lafco": "https://folsom.ca.us/home/showpublisheddocument/322/637463192090100000",
})
def pairs(lst):
    return [(q, x, x) for q, x in lst]

# ================================================================ MEASURE W
MW = [("A", "Water supply", "The city must secure a water supply for the area. It cannot reduce the supply for existing users north of Highway 50, and north-side residents cannot be charged for it."),
      ("B", "Transportation", "The city must adopt a funding and phasing plan for roads and other transportation work, timed to growth. North-side residents may not pay fees for the new improvements that serve the area."),
      ("C", "Open space", "Thirty percent of the area stays natural open space, to preserve oak woodlands and sensitive habitat. Active parks, yards, golf courses and parking lots do not count toward the 30 percent."),
      ("D", "Schools", "A plan goes to the Folsom Cordova Unified School District to fund and build the schools the area needs, so north-side residents do not pay for them and existing schools are not overcrowded."),
      ("E", "Development plan", "The city adopts a General Plan Amendment as the blueprint for the area, and only after a certified Environmental Impact Report."),
      ("F", "Public notice", "Full public hearings before the Planning Commission and the City Council, with notice mailed to every registered voter."),
      ("G", "Implementation", "City plans and ordinances get amended to match, as state law requires. The plans under A through E take precedence over other plans for the area.")]
mw_cards = '<div class="s50rules">' + "".join(
    f'<div class="s50rule"><span class="s50let" aria-hidden="true">{l}</span><h3>{t}</h3><p>{d}</p></div>' for l, t, d in MW) + "</div>"
mw_sections = blk(
 '<h2 id="the-seven-conditions">The seven conditions</h2>' +
 stamp(f'City of Folsom summary of Measure W, read <time datetime="{TODAY}">{TODAY_TXT}</time>') +
 '<p>Measure W did not approve a single house. It said what the city had to do before the county boundary commission, LAFCO, could approve annexing the land. Here are the seven conditions.</p>' +
 mw_cards +
 f'<p class="s50src">Source: {a(S["mw"], "City of Folsom, Measure W 2004 summary")}. This is a plain-language summary. Read the city document for the exact wording.</p>', first=True) + blk(
 '<h2 id="what-it-means-for-a-homeowner">What it means if you own a home there</h2>'
 '<p><strong>You pay for your own roads, water and schools.</strong> Conditions A, B and D say the rest of Folsom cannot be billed for the new area. That is why homes south of 50 carry Mello-Roos districts. On sample 2026-27 bills, those charges ran from $1,565 to $4,344 a year.</p>'
 '<p><strong>The open hills are meant to stay.</strong> Condition C sets aside 30 percent of the land as natural open space. Parks and yards do not count toward it, so the open space is on top of the parks.</p>'
 '<p><strong>The plan is public.</strong> Conditions E and F required an environmental report and full hearings before anything was adopted. The plan the City Council adopted in 2011 is the Folsom Plan Area Specific Plan.</p>'
 '<p><a class="fs" href="/south-of-50/#what-it-costs">See the sample tax bill for each neighborhood &rarr;</a></p>') + blk(
 '<h2 id="how-the-vote-went">How the vote went</h2>' +
 tiles([("2004", "The year Folsom voters decided"), ("69%", "Voted yes, by the city's Measure W summary"), ("7", "Conditions written into the city charter"), ("30%", "Of the land kept as natural open space")]) +
 f'<p>The city\'s own records give two figures for the yes vote. The {a(S["mw"], "Measure W summary")} says 69 percent. A {a(S["lafco"], "2011 city presentation to LAFCO")} says 68 percent. Either way, about two of every three voters said yes.</p>'
 '<p>After the vote, the city spent seven years on the plan. The council adopted it in 2011, and LAFCO approved the annexation in 2012. <a href="/south-of-50/history/">See the full timeline</a>.</p>')
mw_faqs = pairs([
 ("What is Measure W in Folsom?", "Measure W is a 2004 amendment to the Folsom city charter. It set seven conditions the city had to meet before the land south of Highway 50 could be annexed, covering water, transportation, open space, schools, the development plan, public notice and implementation."),
 ("Did Measure W pass?", "Yes. Folsom voters passed it in 2004. The city's Measure W summary puts the yes vote at 69 percent, and a 2011 city presentation says 68 percent."),
 ("Why do homes south of 50 in Folsom pay Mello-Roos?", "Measure W says residents north of Highway 50 cannot be charged for the new area's water supply, transportation improvements or schools. The new neighborhoods pay for them through Mello-Roos districts. Sample 2026-27 bills ran from $1,565 to $4,344 a year."),
 ("How much open space does Measure W require south of 50?", "Thirty percent of the area must stay natural open space to preserve oak woodlands and sensitive habitat. Active parks, yards, golf courses and parking lots do not count toward the 30 percent."),
])
page("/south-of-50/measure-w/",
 "Measure W in Folsom: The 2004 Vote and Its Seven Conditions",
 "What Folsom's Measure W required before building south of Highway 50: water, roads, 30% open space, schools and more, and why those homes pay Mello-Roos.",
 "Measure W", "South of 50 · Measure W", "What did Measure W require south of 50 in Folsom?",
 "<strong>Seven things, written into the city charter in 2004.</strong> The big three for a homeowner: a new water supply, no bill to the rest of Folsom for the new roads and schools, and 30 percent of the land kept as natural open space. Folsom broker Scott Kirk summarized the conditions from the city's own Measure W document.",
 ["<strong>Passed:</strong> 2004, by about two of every three voters.",
  "<strong>Why it matters to buyers:</strong> it is the reason homes south of 50 pay Mello-Roos.",
  "<strong>What it covers:</strong> the land between Highway 50, White Rock Road, Prairie City Road and the El Dorado County line."],
 '<h2 id="at-a-glance">Measure W at a glance</h2>' + stamp(f'City of Folsom records, read <time datetime="{TODAY}">{TODAY_TXT}</time>') +
 table("The seven conditions", [], [(f"{l}. {t}", "") for l, t, d in MW][:0] + [(l, t) for l, t, d in MW]) +
 f'<p class="note">Source: {a(S["mw"], "City of Folsom, Measure W 2004 summary")}.</p>',
 mw_sections, mw_faqs, CTA_H2, CTA_P, btn2=("#the-seven-conditions", "Read the seven conditions"))

# ================================================================ SCHOOLS
sch_sections = blk(
 '<h2 id="open-now">Open now</h2>' + stamp(f'Folsom Cordova Unified School District, read <time datetime="{TODAY}">{TODAY_TXT}</time>') +
 tiles([("2", "Elementary schools open south of 50"), ("2028", "Third elementary school, scheduled"), ("2031", "High school, Phase 1. Tentative"), ("2033", "Middle school, Phase 1. Tentative")]) +
 table("Schools serving South of 50 today", ["School", "Grades and address", "Notes"], [
  (a("https://mre.fcusd.org/", "Mangini Ranch Elementary"), "Elementary. 4640 Sparrow Dr", "The district broke ground on Feb 12, 2020. It was the district's first new school in over a decade."),
  (a("https://ace.fcusd.org/", "Alder Creek Elementary"), "Elementary. 4545 Old Ranch Way", "Two stories, about 71,000 square feet, planned for 764 students."),
  ("Folsom Middle School", "Middle school. North of 50", "Serves the area until capacity is reached."),
  ("Folsom High School", "High school. North of 50", "Serves the area until the new high school opens.")], cls="s50stk") +
 '<p>If an elementary school fills up, the district says overflow students are bused to another district elementary school with room.</p>'
 f'<p class="s50src">Sources: {a(S["fcusd"], "FCUSD, Folsom Ranch page")}. {a(S["aces"], "ABC10 on Alder Creek Elementary")}. {a(S["kfbk"], "KFBK on the Mangini Ranch groundbreaking")}.</p>', first=True) + blk(
 '<h2 id="what-opens-when">What opens when</h2>' + stamp(f'FCUSD tentative dates, read <time datetime="{TODAY}">{TODAY_TXT}</time>') +
 tl([("Now", True, "Mangini Ranch Elementary and Alder Creek Elementary are open.", ""),
     ("2028", False, "Rocky Ridge Elementary.", "The third elementary school, at 3316 Rock Springs Ranch Drive. The district lists it as scheduled to open in 2028."),
     ("2031", False, "Buffalo Creek High School, Phase 1.", "Tentative."),
     ("2033", False, "Prairie City Middle School, Phase 1.", "Tentative. In December 2025 the City Council took up moving the middle school site next to the high school site.")]) +
 '<p class="note">The district says every planned date depends on home sales, buildout and funding. Treat them as targets, not promises.</p>'
 f'<p class="s50src">Sources: {a(S["fcusd"], "FCUSD, Folsom Ranch page")}. {a(S["council"], "City of Folsom council presentations, Dec 9, 2025, Resolution 11512")}.</p>') + blk(
 '<h2 id="who-pays-for-the-schools">Who pays for the new schools</h2>'
 '<p>Measure W, the 2004 charter measure, required a plan to fund and build the schools the new area needs. It says residents north of Highway 50 are not to pay for them, and existing schools are not to be overcrowded. <a href="/south-of-50/measure-w/">Read what Measure W required</a>.</p>'
 '<p>For a buyer, that shows up on the tax bill. <a href="/mello-roos/">See Mello-Roos by neighborhood</a>.</p>') + blk(
 '<h2 id="before-you-buy">Before you buy for a school</h2>'
 '<p>School assignments can change as new schools open and others fill. Do not rely on a listing or a builder flyer. Check the address with the district before you write an offer.</p>'
 f'<p>{a("https://www.fcusd.org/", "Folsom Cordova Unified School District")} sets the boundaries. Its {a(S["fcusd"], "Folsom Ranch page")} is the place to start.</p>')
sch_faqs = pairs([
 ("What schools serve Folsom Ranch?", "Mangini Ranch Elementary and Alder Creek Elementary are open south of Highway 50. Middle school students go to Folsom Middle School and high school students go to Folsom High School, both north of 50, until new campuses open."),
 ("Is there a high school south of 50 in Folsom?", "Not yet. The Folsom Cordova Unified School District lists Buffalo Creek High School, Phase 1, with a tentative opening of 2031. Until then, students attend Folsom High School."),
 ("When will the new middle school open in Folsom Ranch?", "The school district lists Prairie City Middle School, Phase 1, with a tentative opening of 2033. The date depends on home sales, buildout and funding."),
 ("What happens if a Folsom Ranch elementary school is full?", "The school district says overflow students are bused to another elementary school in the district that has room."),
 ("When does Rocky Ridge Elementary open?", "The school district lists Rocky Ridge Elementary, at 3316 Rock Springs Ranch Drive, as scheduled to open in 2028. The date depends on home sales, buildout and funding."),
])
page("/south-of-50/schools/",
 "Schools South of 50 in Folsom: What's Open and What Opens When",
 "Mangini Ranch and Alder Creek elementary schools are open south of Highway 50 in Folsom. A third elementary, a high school and a middle school are planned for 2028 to 2033.",
 "Schools", "South of 50 · Schools", "Which schools serve South of 50 in Folsom?",
 "<strong>Two elementary schools are open: Mangini Ranch and Alder Creek.</strong> Middle school students go to Folsom Middle and high school students go to Folsom High, both north of 50, until new campuses open. Folsom broker Scott Kirk pulled this from the Folsom Cordova Unified School District.",
 ["<strong>Next to open:</strong> Rocky Ridge Elementary, scheduled for 2028.",
  "<strong>High school:</strong> Buffalo Creek High School, Phase 1, tentative for 2031.",
  "<strong>Middle school:</strong> Prairie City Middle School, Phase 1, tentative for 2033."],
 '<h2 id="at-a-glance">Schools at a glance</h2>' + stamp(f'Folsom Cordova Unified School District, read <time datetime="{TODAY}">{TODAY_TXT}</time>') +
 table("Open and planned", [], [("Mangini Ranch Elementary", "Open"), ("Alder Creek Elementary", "Open"), ("Rocky Ridge Elementary", "2028"),
  ("Buffalo Creek High School", "2031, tentative"), ("Prairie City Middle School", "2033, tentative")], numcols=(1,)) +
 f'<p class="note">Source: {a(S["fcusd"], "FCUSD, Folsom Ranch page")}. Planned dates depend on home sales, buildout and funding.</p>',
 sch_sections, sch_faqs, "Buying for a school south of 50?",
 "Send me the address. I'll tell you which schools the district lists for it today, and pull the tax bill, the Mello-Roos and the HOA dues. No charge.",
 btn2=("#what-opens-when", "See what opens when"))

# ================================================================ WHAT'S COMING
def ctable(cap, rows):
    return table(cap, ["What", "Stage", "Source"], rows, cls="s50stk")
C = lambda t: a(S["council"], t)
coming_sections = blk(
 '<h2 id="dated-openings">The dated openings</h2>' + stamp(f'Checked <time datetime="{TODAY}">{TODAY_TXT}</time>') +
 tiles([("227", "Homes under construction on Nov 1, 2026"), ("Fall 2027", "Safeway, the first supermarket. Planned"), ("2028", "Third elementary school. Scheduled"), ("8", "Parks still to come")]) +
 tl([("2027", True, "The first supermarket.", "Safeway, anchoring Alder Creek Marketplace at East Bidwell Street and Alder Creek Parkway. The developer plans to open in fall 2027."),
     ("2028", False, "Rocky Ridge Elementary.", "The third elementary school, at 3316 Rock Springs Ranch Drive."),
     ("2031", False, "Buffalo Creek High School, Phase 1.", "Tentative, by the school district."),
     ("2033", False, "Prairie City Middle School, Phase 1.", "Tentative, by the school district.")]) +
 '<p class="note">Developers and the school district set these dates, and they can move. Each row on this page shows its stage and where it came from.</p>'
 f'<p class="s50src">Sources: {a(S["ft_walls"], "Folsom Times, Nov 4, 2026")}. {a(S["safeway"], "Connect CRE, May 26, 2026")}. {a(S["fcusd"], "FCUSD, Folsom Ranch page")}.</p>', first=True) + blk(
 '<h2 id="homes">More homes</h2>' +
 ctable("Homes approved or on the way", [
  ("Toll Brothers at Alder Creek. 1,424 home lots in 18 villages, on about 464 acres west of East Bidwell Street", "The City Council heard it June 23, 2026. The city filed its notice of exemption the next day", a(S["ft_alder"], "Folsom Times") + ". " + a(S["tollnoe"], "State CEQA record")),
  ("Copper Vue at Russell Ranch. Gated townhomes by Lennar", "Listed by the builder as coming soon", a(S["copper"], "Lennar")),
  ("Alder Creek Apartments. 265 apartments", "Mapped. No building permits as of Nov 1, 2026", a(S["bldg"], "City building report")),
  ("Folsom Heights, Villages 4 to 8. 273 detached homes on about 53 acres, east of Empire Ranch Road. Applicant: Elliott Homes", "Design approved by the Planning Commission, reported Apr 29, 2026", a(S["ft_heights"], "Folsom Times")),
  ("Toll Brothers at Folsom Ranch, Phase 1A. 49 lots on about 8.8 acres, south of Mangini Parkway and west of East Bidwell Street", "Final map approved by the City Council in March 2026", a(S["ft_49"], "Folsom Times, Mar 12, 2026")),
  ("Javanifard and Zarghami project. A residential community on about 30 acres near 13953 Mangini Parkway", "State notice of determination filed Mar 20, 2026", a(S["javan"], "State CEQA record")),
  ("Veranda at Folsom Heights. Part of the Folsom Heights subdivision", "Small-lot map went to the City Council Sept 23, 2025, as Resolution 11461", a(S["veranda_pp"], "City council slides")),
  ("Town Center North. Taylor Morrison and Build SF", "Large-lot map went to the City Council Jan 28, 2025. The city lists it as approved", a(S["tcn_pp"], "City council slides") + ", " + a(S["semi"], "City update, Mar 2025")),
  ("Hillsborough, Area 40. Seven large lots near Prairie City Road and Mangini Parkway", "Large-lot map went to the City Council Dec 10, 2024. The city lists it as approved", a(S["hills_pp"], "City council slides") + ", " + a(S["semi"], "City update, Mar 2025"))]) +
 f'<p>The city also raised how much housing the plan allows. On Aug 27, 2024 the City Council approved changes that allow more homes in the Town Center and other targeted spots. Source: {a(S["density"], "City of Folsom housing study page")}.</p>'
 '<p>227 homes were already under construction as of Nov 1, 2026. <a href="/south-of-50/whats-built/#still-building">See where</a>.</p>') + blk(
 '<h2 id="shops-and-services">Shops and services</h2>' +
 ctable("Retail and health care on the way", [
  ("Alder Creek Marketplace. 95,000 square feet, anchored by Safeway with a fuel station", "Walls going up as of Nov 4, 2026. 90% leased as of May 2026. First tenants expected in 2027", a(S["ft_walls"], "Folsom Times") + ". " + a(S["safeway"], "Connect CRE")),
  ("Dignity Health Advanced Ambulatory Care Center. Three stories, 90,000 square feet, at Alder Creek Parkway and McCarthy Way", "Under construction. The steel frame was finished in July 2026. First patients expected September 2027", a(S["dignityxl"], "XL Construction, July 2026")),
  ("UC Davis Health Folsom Center for Health", "First building open. The health system says more facilities are planned on the campus", a(S["ucd"], "UC Davis Health")),
  ("Folsom Ranch Sports Complex. Nearly 21 acres, with a 3,000 seat arena and three ice sheets. The Mettle Shop put the cost at $90 million", "Application filed, reported May 5, 2025. I found no newer record", a(S["ft_sports"], "Folsom Times")),
  ("Prairie City Road Business Park. An industrial office park and high-density apartments on 74 acres", "State water board notice filed Feb 9, 2026", a(S["pcrbp"], "State CEQA record"))]) +
 '<p>Announced for Alder Creek Marketplace besides Safeway: Chipotle, MOD Pizza, Jersey Mike\'s, Paris Baguette, Nail Chateau II, Jet Set Pilates, Next Health, SAFE Credit Union, BMO and Pacific Dental Services.</p>') + blk(
 '<h2 id="schools-and-parks">Schools and parks</h2>' +
 ctable("Public places on the way", [
  ("Rocky Ridge Elementary", "Scheduled to open in 2028", a(S["fcusd"], "FCUSD")),
  ("Buffalo Creek High School, Phase 1", "Tentative, 2031", a(S["fcusd"], "FCUSD")),
  ("Prairie City Middle School, Phase 1", "Tentative, 2033. A move of the site next to the high school site went to the City Council Dec 9, 2025", C("City council records")),
  ("Jackrabbit Hill Park. Empire Ranch Road at Mangini Parkway", "In design. The city lists construction from May 2027 and an opening in July 2028", a(S["projinfo"], "City of Folsom")),
  ("Community Park West. 48 acres on the west edge", "Still planned at its first site. Two backup sites approved on first reading in April 2026, because the Area 40 cleanup could take two to three more years", a(S["ft_swap"], "Folsom Times, Apr 16, 2026")),
  ("Eight more parks and a second fire station", "Planned. Prospector Park is the first of nine parks, and Fire Station 34 the first of two stations", a(S["parks"], "City of Folsom"))]) +
 '<p><a class="fs" href="/south-of-50/schools/">See the schools page &rarr;</a></p>') + blk(
 '<h2 id="roads">Roads</h2>' +
 ctable("Road work on the way", [
  ("White Rock Road expressway, Phase 2. East Bidwell Street to Latrobe Road, 2.5 miles", "Active project, budgeted at $40 million", a(S["jpa"], "Connector JPA")),
  ("New Highway 50 interchange at Empire Ranch Road", "In final design. The city's timeline shows bids in August 2028 and construction in 2029 to 2030, pending funding", a(S["erri_pp"], "City of Folsom, Dec 8, 2026")),
  ("New Highway 50 interchange at Oak Avenue Parkway", "Planned by the city. No date", a(S["transport"], "City of Folsom"))]) +
 '<p class="note">Road projects depend on funding. The city and the Connector agency post updates as money is secured.</p>')
coming_faqs = pairs([
 ("When is the Safeway opening in Folsom Ranch?", "The developer of Alder Creek Marketplace plans to open in fall 2027. Safeway is the anchor, with a fuel station. The center is at East Bidwell Street and Alder Creek Parkway."),
 ("What is being built south of 50 in Folsom?", "As of Nov 1, 2026, 227 homes were under construction. Alder Creek Marketplace, with the first supermarket, is planned to open in fall 2027. A third elementary school is scheduled for 2028."),
 ("How many more homes are coming to Folsom Ranch?", "The largest project on the way is Toll Brothers at Alder Creek, with 1,424 home lots on about 464 acres. The city has mapped 5,719 lots and units so far."),
 ("Will there be a new freeway interchange for Folsom Ranch?", "Two are planned, at Empire Ranch Road and Oak Avenue Parkway. Empire Ranch is in final design. The city's timeline shows bids in August 2028 and construction in 2029 to 2030, pending funding. Oak Avenue Parkway has no date."),
])
page("/south-of-50/whats-coming/",
 "What's Coming South of 50 in Folsom: Safeway, Schools, Homes and Roads",
 "What is planned south of Highway 50 in Folsom: the first supermarket in fall 2027, three more schools, 1,424 Toll Brothers home lots, parks and road work, each with its source.",
 "What's coming", "South of 50 · What's coming", "What is going to be built south of 50 in Folsom?",
 "<strong>The first supermarket, three more schools and more than 1,400 new home lots.</strong> Safeway is planned for fall 2027. A third elementary school is scheduled for 2028, with a high school and a middle school to follow. Folsom broker Scott Kirk tracks each project by its city or district record.",
 ["<strong>Soonest:</strong> Safeway at Alder Creek Marketplace, planned for fall 2027.",
  "<strong>Biggest:</strong> Toll Brothers at Alder Creek, 1,424 home lots on about 464 acres.",
  "<strong>Still unfunded or undated:</strong> two new Highway 50 interchanges."],
 '<h2 id="at-a-glance">What\'s coming at a glance</h2>' + stamp(f'Checked <time datetime="{TODAY}">{TODAY_TXT}</time>') +
 table("Planned, with the date on record", [], [("Safeway and Alder Creek Marketplace", "Fall 2027"), ("Rocky Ridge Elementary", "2028"),
  ("Buffalo Creek High School", "2031, tentative"), ("Prairie City Middle School", "2033, tentative"),
  ("Toll Brothers at Alder Creek", "1,424 lots"), ("Homes under construction now", "227")], numcols=(1,)) +
 '<p class="note">Dates come from the developer or the school district and can move.</p>',
 coming_sections, coming_faqs, "Want to know what is planned near one house?",
 "Send me the address. I'll tell you what is approved or planned around it, and pull the tax bill, the Mello-Roos and the HOA dues. No charge.",
 btn2=("#dated-openings", "See the dated openings"))


# ================================================================ more sources
S.update({
 "open": "https://www.folsom.ca.us/government/community-development/planning-services/folsom-plan-area/open-space-trails-and-parks",
 "water": "https://www.folsom.ca.us/government/community-development/planning-services/folsom-plan-area/water",
 "kaiser": "https://healthy.kaiserpermanente.org/northern-california/facilities/folsom-medical-offices-100365",
 "acm_abc": "https://abc10.com/article/news/local/folsom-orangevale/folsom-ranch-alder-creek-marketplace-shopping/103-44ae1f6a-6964-496e-bc4f-8e9c215ae658",
 "southpointe": "https://www.rosevilletoday.com/news/folsom/southpointe-at-folsom-ranch-tenants/",
})
def steps(items):
    return '<div class="s50rules">' + "".join(
        f'<div class="s50rule"><span class="s50let" aria-hidden="true">{n}</span><h3>{t}</h3><p>{d}</p></div>' for n, t, d in items) + "</div>"

# ================================================================ ANNEXATION
ann_sections = blk(
 '<h2 id="how-it-works">How land joins a city</h2>'
 '<p>A city cannot just take in land. In California a county commission called LAFCO decides. It takes two votes, years apart.</p>' +
 steps([("1", "Sphere of influence", "LAFCO first says the land is where the city is expected to grow. Nothing changes on the ground. The county still runs it."),
        ("2", "A plan and an environmental report", "The city has to show what would be built and how it would be served with water, roads, sewer, fire and schools."),
        ("3", "Annexation", "LAFCO votes again. If it says yes, the land moves inside the city limits and the city takes over.")]) +
 '<p>South of 50 took almost 11 years to get from the first vote to the second. Folsom voters added a step of their own in between. That was Measure W. <a href="/south-of-50/measure-w/">See what it required</a>.</p>', first=True) + blk(
 '<h2 id="timeline">The record, date by date</h2>' + stamp(f'LAFCO, city and state records, read <time datetime="{TODAY}">{TODAY_TXT}</time>') +
 tl([("1988", False, "Folsom adopts a general plan.", "It guided the city for 30 years. Highway 50 was the south edge."),
     ("1998", False, "The study begins.", "A state filing dated May 19, 1998 shows LAFCO studying a 3,584 acre addition to Folsom\'s sphere of influence, south of the freeway."),
     ("2000", False, "The city and the county sign an agreement.", "A memorandum of understanding on the sphere proposal, dated Nov 14, 2000."),
     ("2001", True, "LAFCO approves the sphere of influence.", "June 6, 2001, by Resolutions 1193 to 1196. The land is now where Folsom is expected to grow. It is still county land."),
     ("2003", False, "Residents weigh in.", "Community visioning workshops run from fall 2003 to early 2004."),
     ("2004", True, "Voters pass Measure W.", "Nov 2, 2004. It writes conditions into the city charter that must be met before annexation."),
     ("2005", False, "The council picks a direction.", "Five layouts on Jan 25. On June 28 the council directs staff to pursue annexation. The city presents the vision to LAFCO on Oct 5."),
     ("2007", False, "The land use plan goes public.", "A joint council and Planning Commission workshop on June 12 and an open house on June 28."),
     ("2008", False, "Environmental review starts.", "Notice filed Sept 12. A public scoping meeting is held at the Folsom library on Sept 25."),
     ("2010", False, "The draft report comes out.", "Public comment runs June 28 to Sept 10."),
     ("2011", True, "The council adopts the plan.", "June 14: final environmental report certified and the general plan amended. June 28: specific plan adopted and about 3,510 acres prezoned. July 12: first development agreement. July 26: the council takes up the request to apply to LAFCO."),
     ("2012", True, "LAFCO approves the annexation.", "Jan 18, 2012. The vote was unanimous, with seven commissioners present. The land is now inside the City of Folsom.")]) +
 f'<p class="s50src">Sources: {a(S["lafco_min"], "Sacramento LAFCO minutes, Jan 18, 2012")}. {a(S["lafco_find"], "LAFCO findings, Jan 2012")}. {a(S["mse"], "Master Services Element, Aug 2011")}. {a(S["res8879"], "City staff report, July 2011")}. {a(S["vision05"], "City presentation to LAFCO, Oct 2005")}. {a(S["soi98"], "State CEQA record, 1998")}. {a(S["annex"], "City annexation history, April 2024")}.</p>') + blk(
 '<h2 id="conditions">What LAFCO asked for in 2001</h2>'
 '<p>The sphere vote came with homework. LAFCO\'s own findings list five plans the city had to finish before it could annex.</p>' +
 table("Plans LAFCO required", [], [("Transit master plan", "How buses and transit would serve the area"), ("Air quality mitigation plan", "How to cut emissions once people live there"),
  ("Bikeway master plan", "Where the bike routes go"), ("Public facilities finance plan", "Who pays for roads, water, sewer and public buildings"), ("Master services element", "How the city would serve it")], cls="s50stk") +
 '<p>The city told LAFCO in 2005 that the 2001 approval also came with an agreement covering a water supply, 30 percent open space, habitat, services, public participation, planning the area as one piece, and good-faith talks with the county over future tax revenue.</p>'
 '<p>Three of those ideas later showed up in Measure W: new water, open space and growth paying its own way. LAFCO found in 2012 that the city had met the 2001 conditions.</p>'
 f'<p class="s50src">Sources: {a(S["lafco_find"], "LAFCO findings, Jan 2012")}. {a(S["vision05"], "City presentation to LAFCO, Oct 2005")}.</p>') + blk(
 '<h2 id="what-changed">What changed the day it was annexed</h2>'
 '<p>Annexation moved more than a line on a map. LAFCO\'s findings describe a swap of who serves the land.</p>' +
 table("Before and after", ["Service", "Before", "After"], [
  ("Local government", "Sacramento County", "City of Folsom"),
  ("Fire", "Sacramento Metropolitan Fire District", "City of Folsom"),
  ("Parks", "A county park service area for Wilton and Cosumnes", "City of Folsom"),
  ("Sewer", "Outside the regional sanitation district", "Inside it, for most of the area"),
  ("Zoning", "County agriculture", "The Folsom Plan Area Specific Plan")], cls="s50stk") +
 '<p>One corner is different. The findings put roughly 170 to 190 acres at the east edge in the El Dorado Irrigation District service area for water and sewer. That is Folsom Heights. <a href="/south-of-50/measure-w/#folsom-heights-water">See how its water works</a>.</p>'
 f'<p class="note">The findings describe these changes as proposed. LAFCO approved the annexation on Jan 18, 2012. I have not read the recorded certificate, so I cannot give the exact day the change took legal effect. Source: {a(S["lafco_find"], "LAFCO findings, Jan 2012")}.</p>') + blk(
 '<h2 id="acres">Why the acre count keeps changing</h2>'
 '<p>You will see five different sizes for the same land. None is wrong. Each record measured something a little different.</p>' +
 table("Acres, by record", ["Acres", "Where it comes from"], [
  ("3,584", "The 1998 sphere of influence study"),
  ("About 3,600", "The city\'s 2005 presentation to LAFCO"),
  ("3,510.4", "The land prezoned in 2011, and the specific plan"),
  ("3,676 and 3,678", "Two versions of the 2011 legal description"),
  ("3,520", "The City of Folsom\'s page today")], cls="s50stk", numcols=()) +
 f'<p class="note">The plan counts the land being planned. A legal description runs to the edges of the freeway and road rights of way, so it comes out larger. Sources: {a(S["soi98"], "State CEQA record")}. {a(S["vision05"], "City presentation, 2005")}. {a(S["res8879"], "City staff report, 2011")}. {a(S["fpa"], "City of Folsom")}.</p>') + blk(
 '<h2 id="the-money">What it was expected to cost</h2>' +
 tiles([("$1.34B", "Capital cost estimate in the June 2010 finance plan"), ("$1.24B", "Revised estimate, May 2011"), ("$250M", "Spent on main roads, water and sewer by 2015, by the city\'s count"), ("19 to 30", "Years to build out, depending on the record")]) +
 '<p>Measure W said people already living in Folsom would not pay for it. That is why the area has its own Mello-Roos districts and fees. <a href="/south-of-50/#what-it-costs">See what that costs a homeowner</a>.</p>'
 '<p>About 1,530 acres were under farmland contracts that lower property taxes in exchange for keeping land in agriculture. Notices to end them were filed in 2004 and 2006, with the contracts running out in 2014 and 2016.</p>'
 f'<p class="s50src">Sources: {a(S["mse"], "Master Services Element, Aug 2011")}. {a(S["annex"], "City annexation history, April 2024")}. {a(S["lafco_find"], "LAFCO findings, Jan 2012")}.</p>') + blk(
 '<h2 id="since">Annexed since: the corporation yard</h2>'
 '<p>The city limit moved once more. On Aug 1, 2018, LAFCO acted on a second, much smaller annexation: 58 acres near Prairie City Road and White Rock Road, for a future city corporation yard. The state filing says no other use would be allowed there.</p>'
 '<p>That is why the city limit dips south of White Rock Road on the map. <a href="/south-of-50/whats-coming/#also-coming">See where the yard stands now</a>.</p>'
 f'<p class="s50src">Source: {a(S["corpyard18"], "State CEQA record, Aug 2018")}.</p>') + blk(
 '<h2 id="folsom-before">How Folsom grew before this</h2>' +
 tl([("To 1970", False, "East and north.", "After the city incorporated, the limits grew east and north of the Historic District on both sides of the American River, and southwest to Highway 50."),
     ("1970 to 1988", False, "Toward El Dorado County.", "East to the county line and southeast to Highway 50. This is when Empire Ranch and Broadstone came in."),
     ("1999 to 2012", True, "South of 50.", "The annexation on this page."),
     ("2018", False, "The corporation yard site.", "South of White Rock Road.")]) +
 f'<p class="s50src">Source: {a(S["annex"], "City of Folsom annexation history, April 2024")}.</p>'
 '<p><a href="/south-of-50/history/">Read the full history, from the Gold Rush to the first homes &rarr;</a></p>')
ann_faqs = pairs([
 ("When was the land south of Highway 50 annexed to Folsom?", "The Sacramento Local Agency Formation Commission approved the annexation on Jan 18, 2012, by a unanimous vote. The land had been in Folsom\'s sphere of influence since June 6, 2001."),
 ("Who approved the Folsom annexation south of 50?", "Sacramento LAFCO, the county commission that decides city boundaries. Folsom voters set conditions first with Measure W in 2004, and the Folsom City Council adopted the plan in June 2011."),
 ("How many acres did Folsom annex south of Highway 50?", "About 3,510 acres were prezoned for the plan in 2011. Other records give 3,584, about 3,600, and 3,520, because each one measured slightly different edges."),
 ("What is a sphere of influence?", "It is the area a county boundary commission says a city is expected to grow into. Land in a sphere is still run by the county until it is annexed. Folsom\'s sphere was extended south of Highway 50 on June 6, 2001."),
 ("Was the land south of 50 in Folsom before 2012?", "No. It was unincorporated Sacramento County land, zoned for agriculture. It joined the City of Folsom after LAFCO approved the annexation on Jan 18, 2012."),
 ("How long did the Folsom annexation take?", "About 14 years from the first study on record in 1998 to the LAFCO vote in 2012, and almost 11 years from the sphere of influence vote to the annexation vote.")])
page("/south-of-50/annexation/",
 "How Folsom Annexed the Land South of Highway 50: 1998 to 2012",
 "The record of how the land south of Highway 50 became part of Folsom: the 2001 sphere of influence, Measure W, the 2011 plan and the Jan 18, 2012 LAFCO vote.",
 "Annexation", "South of 50 · Annexation", "How did the land south of 50 become part of Folsom?",
 "<strong>A county commission voted it in on Jan 18, 2012.</strong> The vote was unanimous. It capped a process that started with a study in 1998, a first approval in 2001 and a public vote in 2004. Before that day the land was unincorporated Sacramento County. Folsom broker Scott Kirk put this record together from LAFCO, city and state filings.",
 ["<strong>First step:</strong> June 6, 2001, when the land joined Folsom\'s sphere of influence.",
  "<strong>Voters:</strong> Nov 2, 2004, Measure W set the conditions.",
  "<strong>Final step:</strong> Jan 18, 2012, annexation approved."],
 '<h2 id="at-a-glance">The annexation at a glance</h2>' + stamp(f'LAFCO and city records, read <time datetime="{TODAY}">{TODAY_TXT}</time>') +
 table("Four votes", [], [("June 6, 2001", "LAFCO, sphere of influence"), ("Nov 2, 2004", "Folsom voters, Measure W"), ("June 28, 2011", "City Council, the plan"), ("Jan 18, 2012", "LAFCO, annexation")]) +
 f'<p class="note">Source: {a(S["lafco_min"], "Sacramento LAFCO minutes")} and {a(S["mse"], "the Master Services Element")}.</p>',
 ann_sections, ann_faqs, CTA_H2, CTA_P, btn2=("#timeline", "See the record"))

# ================================================================ PARKS AND TRAILS
dots = '<div class="s50dots" role="img" aria-label="One of nine planned parks is open">' + '<i class="on"></i>' + '<i></i>' * 8 + '<span>1 of 9 planned parks open</span></div>'
parks_sections = blk(
 '<h2 id="the-plan">The plan, in four numbers</h2>' + stamp(f'City of Folsom, open space, trails and parks page, read <time datetime="{TODAY}">{TODAY_TXT}</time>') +
 tiles([("1,000+", "Acres of permanently protected open space"), ("30+", "Miles of bike paths and trails planned"), ("130+", "Acres of public parks planned"), ("9", "Parks planned. One is open")]) +
 '<p>The open space is not leftover land. Measure W required that 30 percent of the area stay natural, and yards, golf courses and active parks do not count toward it. The city says the protected land includes woodlands, Alder Creek, streams, wetlands, ponds and hillsides.</p>'
 '<p>The plan calls for two large community parks and a set of smaller neighborhood parks, placed near schools and within a half mile of homes.</p>'
 f'<p class="s50src">Sources: {a(S["open"], "City of Folsom, open space, trails and parks")}. {a(S["mw"], "City of Folsom, Measure W summary")}.</p>', first=True) + blk(
 '<h2 id="parks">Parks, one by one</h2>' + dots +
 table("Parks south of 50", ["Park", "Status", "Source"], [
  ("Prospector Park. 11.8 acres at 4578 Sparrow Dr, next to Mangini Ranch Elementary", "Open. The first park south of 50", a(S["park"], "ABC10")),
  ("Jackrabbit Hill Park. Empire Ranch Road at Mangini Parkway", "In design. The name went to the City Council Mar 10, 2026 and the master plan May 26, 2026", a(S["projinfo"], "City of Folsom")),
  ("Community Park West", "Site being settled. Alternative sites went to the City Council in April 2026", a(S["ft_swap"], "Folsom Times, Apr 16, 2026")),
  ("Six more parks", "Planned. The city says Prospector Park is the first of nine", a(S["parks"], "City of Folsom"))], cls="s50stk")) + blk(
 '<h2 id="trails-old">Trails</h2>' + stamp('City of Folsom update for Oct 2024 to Mar 2025') +
 table("Trail work the city has reported", ["Trail", "Length", "Status in the city update"], [
  ("Regency at Folsom Ranch trail, Phase 1", "0.49 miles", "Completed in 2025"),
  ("Regency at Folsom Ranch trail, Phases 2, 4 and 5", "1.48 miles", "Out to bid in April 2025"),
  ("Mangini Ranch Phase 1 trails", "2.3 miles", "City project. Construction set for summer 2025, with completion estimated for summer 2026")], cls="s50stk") +
 f'<p class="note">This is the newest trail report the city has posted. The Mangini Ranch completion date is the city\'s estimate from March 2025. Source: {a(S["semi"], "City of Folsom, Folsom Plan Area update")}.</p>'
 '<p>The Capital SouthEast Connector along White Rock Road also includes a parallel bike and walking trail. <a href="/south-of-50/roads/">See the roads page</a>.</p>')
parks_faqs = pairs([
 ("What parks are south of 50 in Folsom?", "Prospector Park is open at 4578 Sparrow Drive, next to Mangini Ranch Elementary. It is 11.8 acres and is the first of nine parks planned for the area. Jackrabbit Hill Park is in design."),
 ("How much open space is in Folsom Ranch?", "The city says more than 30 percent of the Folsom Plan Area, over 1,000 acres, is permanently protected open space. Measure W, passed in 2004, required it."),
 ("Are there trails south of 50 in Folsom?", "Yes, and more are planned. The city's plan calls for more than 30 miles of bike paths and trails. About three miles opened in Mangini Ranch on Oct 28, 2026, with public access at Prospector Park. By the end of 2023 the city had counted eight miles of paved trail south of 50."),
 ("How many parks are planned for Folsom Ranch?", "Nine, by the City of Folsom, with more than 130 acres of public parks in all. Two are large community parks and the rest are neighborhood parks."),
])
page("/south-of-50/parks-and-trails/",
 "Parks and Trails South of 50 in Folsom: What's Open and Planned",
 "Prospector Park is open south of Highway 50 in Folsom and eight more parks are planned, with over 1,000 acres of protected open space and 30 miles of trails.",
 "Parks and trails", "South of 50 · Parks and trails", "What parks and trails are south of 50 in Folsom?",
 "<strong>One park is open and eight more are planned.</strong> Prospector Park opened first, next to Mangini Ranch Elementary. More than 30 percent of the area, over 1,000 acres, is permanently protected open space, with more than 30 miles of paths and trails in the plan. Folsom broker Scott Kirk pulled this from City of Folsom records.",
 ["<strong>Open now:</strong> Prospector Park, 11.8 acres, at 4578 Sparrow Dr.",
  "<strong>Next:</strong> Jackrabbit Hill Park, in design.",
  "<strong>Open space:</strong> required by Measure W, and separate from the parks."],
 '<h2 id="at-a-glance">Parks at a glance</h2>' + stamp(f'City of Folsom records, read <time datetime="{TODAY}">{TODAY_TXT}</time>') +
 table("Open and planned", [], [("Parks open", "1"), ("Parks planned", "9"), ("Public park land planned", "130+ acres"),
  ("Protected open space", "1,000+ acres"), ("Paths and trails planned", "30+ miles")], numcols=(1,)) +
 f'<p class="note">Source: {a(S["open"], "City of Folsom")}.</p>',
 parks_sections, parks_faqs, CTA_H2, CTA_P, btn2=("#parks", "See the parks"))

# ================================================================ ROADS
roads_sections = blk(
 '<h2 id="highway-50-access">Getting on and off Highway 50</h2>' + stamp(f'City of Folsom, transportation and infrastructure page, read <time datetime="{TODAY}">{TODAY_TXT}</time>') +
 tiles([("2", "Highway 50 interchanges serve the area today"), ("2", "More are proposed"), ("34", "Miles in the full Capital SouthEast Connector"), ("11", "Connector miles delivered so far")]) +
 table("Highway 50 interchanges for South of 50", ["Interchange", "Status"], [
  ("East Bidwell Street", "Existing"), ("Prairie City Road", "Existing"),
  ("Empire Ranch Road", "In final design. Bids targeted for August 2028"), ("Oak Avenue Parkway", "Proposed")]) +
 f'<p class="note">Neither proposed interchange has an opening date. Source: {a(S["transport"], "City of Folsom")}.</p>', first=True) + blk(
 '<h2 id="empire-ranch-interchange">The Empire Ranch Road interchange</h2>'
 '<p>This is the one that is moving. It would be a new way over Highway 50 on the east side, with freeway ramps, running parallel to East Bidwell Street. The city says the point is to take pressure off East Bidwell.</p>'
 '<p>On Dec 8, 2026 the City Council took up a $10,721,052 contract with Dewberry Engineers for final design, right of way and utility work. The Folsom Times reported it was approved.</p>'
 '<p>The city puts construction at about $120 million. Its timeline shows the job going out to bid in August 2028 and construction in 2029 to 2030, pending funding.</p>'
 '<p>If only part of the money comes in, the city would build it in phases. Phase 1 is the bridge over Highway 50 and the roads that tie into it, with no ramps. The eastbound ramps and the westbound ramps would follow.</p>' +
 f'<p class="s50src">Sources: {a(S["erri"], "City of Folsom, staff report for Dec 8, 2026")} and {a(S["erri_pp"], "council presentation")}. {a(S["ft_erri"], "Folsom Times, Dec 9, 2026")}.</p>') + blk(
 '<h2 id="white-rock-road">White Rock Road and the Capital SouthEast Connector</h2>'
 '<p>White Rock Road is the south edge of the area. It is being rebuilt, piece by piece, as part of the Capital SouthEast Connector, a 34-mile expressway planned from Interstate 5 in Elk Grove to Highway 50 in El Dorado Hills.</p>' +
 tl([("2015", False, "Highway 50 interchange at Silva Valley Parkway.", "The east end of the Connector, in El Dorado Hills."),
     ("2022", True, "White Rock Road, Prairie City Road to East Bidwell Street.", "Rebuilt as a four-lane expressway. The ribbon cutting was Oct 26, 2022. The Connector agency lists the phase as completed in 2023."),
     ("2023", False, "Scott Road realignment.", "Ties Scott Road into the new expressway."),
     ("2030", False, "White Rock Road, East Bidwell Street to Latrobe Road.", "The next phase. 2.5 miles, budgeted at $40 million. The agency says it still needs construction funding and anticipates it by 2030.")]) +
 f'<p class="s50src">Sources: {a(S["jpa"], "Capital SouthEast Connector JPA, project overview")}. {a(S["conn"], "Rancho Cordova Independent, Nov 3, 2022")}.</p>') + blk(
 '<h2 id="inside-the-area">Getting around inside the area</h2>'
 '<p><strong>Alder Creek Parkway</strong> runs most of the length of the area, alongside Highway 50. The city planned it as a dedicated transit corridor, so local trips have a way across that is not the freeway. The city says the corridor is meant to link to regional light rail, with local bus routes inside the area.</p>'
 '<p>The plan calls the streets here complete streets, built for people walking and riding as well as driving. East Bidwell Street is the main way north across the freeway.</p>'
 f'<p class="s50src">Sources: {a(S["transport"], "City of Folsom, transportation and infrastructure")}.</p>') + blk(
 '<h2 id="who-pays">Who pays for the roads</h2>'
 '<p>The landowners and the new neighborhoods do. Measure W says residents north of Highway 50 may not be charged fees for the new transportation work that serves the area. The city says Plan Area landowners are funding the improvements.</p>'
 '<p>For a homeowner, that is part of what Mello-Roos covers. <a href="/mello-roos/">See Mello-Roos by neighborhood</a>, or <a href="/south-of-50/measure-w/">read what Measure W required</a>.</p>')
roads_faqs = pairs([
 ("Which Highway 50 exits serve Folsom Ranch?", "Two interchanges serve the area today, East Bidwell Street and Prairie City Road. The city has proposed two more, at Empire Ranch Road and Oak Avenue Parkway. Empire Ranch is in final design. Neither has an opening date."),
 ("Is White Rock Road in Folsom finished?", "The stretch from Prairie City Road to East Bidwell Street was rebuilt as a four-lane expressway, with a ribbon cutting on Oct 26, 2022. The next phase, East Bidwell Street to Latrobe Road, is 2.5 miles, budgeted at $40 million, and still needs construction funding."),
 ("What is the Capital SouthEast Connector?", "A 34-mile expressway planned from Interstate 5 in Elk Grove to Highway 50 in El Dorado Hills. In Folsom it runs along White Rock Road, the south edge of the area. The Connector agency says 11 miles have been delivered."),
 ("Will there be a new Highway 50 interchange at Empire Ranch Road?", "Yes, it's planned, and it's in final design. On Dec 8, 2026 the City Council took up a $10.7 million design contract. The city's timeline shows bids in August 2028 and construction in 2029 to 2030, pending funding. Construction is estimated at about $120 million."),
 ("Is there public transit south of 50 in Folsom?", "The plan includes a dedicated transit corridor on Alder Creek Parkway, meant to link to regional light rail, plus local bus routes. Check with the city or SacRT for what runs today."),
])
page("/south-of-50/roads/",
 "Roads South of 50 in Folsom: Highway 50 Exits and White Rock Road",
 "How you get in and out of Folsom south of Highway 50: the two interchanges open now, the two proposed, and the White Rock Road expressway, from city and Connector records.",
 "Roads", "South of 50 · Roads", "How do you get in and out of South of 50 in Folsom?",
 "<strong>Two Highway 50 interchanges serve it today: East Bidwell Street and Prairie City Road.</strong> Two more are proposed, at Empire Ranch Road and Oak Avenue Parkway. Along the south edge, White Rock Road is now a four-lane expressway from Prairie City Road to East Bidwell Street. Folsom broker Scott Kirk pulled this from city and Connector agency records.",
 ["<strong>Open now:</strong> the East Bidwell Street and Prairie City Road interchanges.",
  "<strong>Planned:</strong> interchanges at Empire Ranch Road and Oak Avenue Parkway. Empire Ranch is in final design, with bids targeted for August 2028.",
  "<strong>Next road project:</strong> White Rock Road from East Bidwell Street to Latrobe Road."],
 '<h2 id="at-a-glance">Roads at a glance</h2>' + stamp(f'City and Connector agency records, read <time datetime="{TODAY}">{TODAY_TXT}</time>') +
 table("In and out of South of 50", [], [("East Bidwell St at Hwy 50", "Open"), ("Prairie City Rd at Hwy 50", "Open"),
  ("Empire Ranch Rd at Hwy 50", "In final design"), ("Oak Avenue Pkwy at Hwy 50", "Proposed"),
  ("White Rock Rd expressway, Phase 1", "Open"), ("White Rock Rd expressway, Phase 2", "By 2030, needs funding")], numcols=(1,)) +
 f'<p class="note">Sources: {a(S["transport"], "City of Folsom")} and the {a(S["jpa"], "Connector JPA")}.</p>',
 roads_sections, roads_faqs, CTA_H2, CTA_P, btn2=("#white-rock-road", "See the White Rock Road timeline"))

# ================================================================ WATER
water_sections = blk(
 '<h2 id="how-it-works">How the supply works</h2>' + stamp(f'City of Folsom, Folsom Plan Area water page, read <time datetime="{TODAY}">{TODAY_TXT}</time>') +
 steps([("1", "The city holds the rights", "Folsom has rights to water stored in Folsom Reservoir. The city says those rights go largely unused in a typical year."),
        ("2", "The city uses less than it did", "Conservation and repairs to the water system cut the city's water use. A state mandate called for a 20 percent cut in urban use by 2020."),
        ("3", "The saved water serves South of 50", "Water the city saved, which would otherwise flow down the American River for others to use, is the supply for the new area.")]) +
 f'<p class="s50src">Source: {a(S["water"], "City of Folsom, Folsom Plan Area water")}.</p>', first=True) + blk(
 '<h2 id="who-paid">Who paid for it</h2>' +
 tiles([("$8 million", "About what Plan Area landowners put into the city's water system program"), ("$0", "Cost to existing water customers for that program, by the city"), ("20%", "State-mandated cut in urban water use by 2020"), ("2004", "The year Measure W required a new supply")]) +
 '<p>The city says Plan Area landowners funded about $8 million for its Water System Optimization Review Program. That program paid for conservation work, leak and loss detection and repairs to the water system, at no cost to existing water customers.</p>'
 '<p>That follows Measure W. Its first condition says the city must secure a water supply for the area without reducing the supply for existing users north of Highway 50, and without charging them for it. <a href="/south-of-50/measure-w/">Read what Measure W required</a>.</p>') + blk(
 '<h2 id="was-it-challenged">Was the plan tested in court?</h2>'
 '<p>Yes. The city says it went to Sacramento Superior Court to validate the water supply plan and agreement. The court found the agreement lawful, valid and enforceable, and consistent with Measure W.</p>'
 f'<p class="note">The city\'s page does not give water volumes, and it does not say whether rates for existing customers change. For those, see the city\'s Urban Water Management Plan or ask the Utilities Department. Source: {a(S["water"], "City of Folsom")}.</p>') + blk(
 '<h2 id="on-your-bill">What shows up on a homeowner\'s bill</h2>'
 '<p>Homes south of 50 pay the area-wide district called CFD 18, which covers all of Folsom Ranch. On sample 2026-27 bills it ran from $854.58 to $1,152.06 a year. <a href="/mello-roos/">See every district, line by line</a>.</p>')
water_faqs = pairs([
 ("Where does Folsom Ranch get its water?", "From the City of Folsom's rights to water stored in Folsom Reservoir. The city says conservation and system repairs cut its water use, and the saved water is the supply for the area south of Highway 50."),
 ("Does Folsom have enough water for the homes south of 50?", "The city's position is yes. Its water supply plan for the area was validated in Sacramento Superior Court, which found the agreement lawful, valid and enforceable and consistent with Measure W."),
 ("Did existing Folsom residents pay for the water south of 50?", "The city says no. Plan Area landowners funded about $8 million for the city's Water System Optimization Review Program, at no cost to existing water customers. Measure W bars charging north-side residents for the new supply."),
 ("What did Measure W say about water?", "Its first condition requires the city to secure a water supply for the area south of Highway 50 without reducing supplies for existing users north of 50 and without charging them for it."),
])
page("/south-of-50/water/",
 "Water South of 50 in Folsom: Where It Comes From and Who Paid",
 "The water for Folsom south of Highway 50 comes from the city's rights in Folsom Reservoir, freed up by conservation. Landowners paid about $8 million, the city says.",
 "Water", "South of 50 · Water", "Where does the water for South of 50 in Folsom come from?",
 "<strong>From the city's own rights to water stored in Folsom Reservoir.</strong> The city says conservation and system repairs cut its water use, and the water saved is the supply for the new area. Measure W required a supply that would not reduce water for homes north of 50. Folsom broker Scott Kirk summarized this from the city's water page.",
 ["<strong>Who paid:</strong> Plan Area landowners, about $8 million, by the city.",
  "<strong>Court check:</strong> the supply agreement was validated in Sacramento Superior Court.",
  "<strong>On your bill:</strong> CFD 18, the area-wide district."],
 '<h2 id="at-a-glance">Water at a glance</h2>' + stamp(f'City of Folsom, read <time datetime="{TODAY}">{TODAY_TXT}</time>') +
 table("The short answers", [], [("Source", "Folsom Reservoir rights"), ("How it was freed up", "Conservation and repairs"),
  ("Landowner funding", "About $8 million"), ("Cost to existing customers", "None, by the city"), ("Court ruling", "Valid and enforceable")], numcols=(1,)) +
 f'<p class="note">Source: {a(S["water"], "City of Folsom, Folsom Plan Area water")}.</p>',
 water_sections, water_faqs, CTA_H2, CTA_P, btn2=("#how-it-works", "See how it works"))

# ================================================================ HEALTH CARE
health_sections = blk(
 '<h2 id="uc-davis-health">UC Davis Health Folsom Medical Care Clinic</h2>' + stamp(f'UC Davis Health, read <time datetime="{TODAY}">{TODAY_TXT}</time>') +
 tiles([("114,000", "Square feet, on three stories"), ("$182M", "Cost of the building"), ("16", "Infusion bays for cancer treatment"), ("Sept 2, 2025", "First day for patients")]) +
 tl([("Aug 15, 2025", False, "Ribbon cutting.", ""), ("Sept 2, 2025", True, "First patients.", "Three older UC Davis Health offices in Folsom moved in."), ("Later", False, "More buildings on the campus.", "UC Davis Health says more are planned. No dates.")]) +
 '<p>The clinic is at 14264 Innovation Drive, near Highway 50 and East Bidwell Street. It is the first building on the UC Davis Health Folsom Center for Health campus, and it brought three older UC Davis Health offices in Folsom under one roof.</p>'
 '<p>UC Davis Health lists primary care, pediatrics and family medicine, cardiology, neurology, hematology and oncology, sports medicine, cancer infusion, lab work and imaging, including MRI, CT and bone density scans.</p>'
 f'<p>Gastroenterology, dermatology and pulmonology stayed at the older office at 271 Turn Pike Drive, north of 50. {a(S["ucdclinic"], "See the clinic page for hours and appointments")}.</p>'
 f'<p class="s50src">Source: {a(S["ucd"], "UC Davis Health, Aug 2025")}.</p>', first=True) + blk(
 '<h2 id="what-is-planned">What is planned</h2>' +
 table("Health care on the way", ["What", "Stage", "Source"], [
  ("More buildings on the UC Davis Health campus. The campus is 34.5 acres at East Bidwell Street and Highway 50", "Planned, no dates. In 2021 UC Davis Health named a micro-hospital, an outpatient surgery center and a hotel as later phases", a(S["ucd2021"], "UC Davis Health, Oct 2021")),
  ("Dignity Health Advanced Ambulatory Care Center. Three stories, 90,000 square feet, at Alder Creek Parkway and McCarthy Way", "Under construction. Ground was broken in October 2025 and the steel frame was finished in July 2026. The builder expects first patients in September 2027. Planned: an outpatient surgery center and specialty care", a(S["dignity"], "Dignity Health, Oct 2025") + ". " + a(S["dignityxl"], "XL Construction, July 2026")),
  ("Transit link between the medical campuses and light rail", "Study. Caltrans awarded a planning grant for service to the Iron Point light rail station", a(S["semi"], "City update, Mar 2025"))], cls="s50stk")) + blk(
 '<h2 id="north-of-50">Just north of 50</h2>'
 '<p>The city\'s hospital, Dignity Health Mercy Hospital of Folsom, is at 1650 Creekside Drive, north of Highway 50. So are the Kaiser Permanente Folsom Medical Offices at 2155 Iron Point Road, which list urgent care and a pharmacy.</p>'
 f'<p class="s50src">Sources: {a("https://www.dignityhealth.org/sacramento/locations/mercy-hospital-of-folsom", "Dignity Health, Mercy Hospital of Folsom")}. {a(S["kaiser"], "Kaiser Permanente, Folsom Medical Offices")}.</p>') + blk(
 '<h2 id="pets">For pets</h2>'
 f'<p>{a("https://folsomranchvet.com/", "Folsom Ranch Veterinary Hospital and Urgent Care")} is at 3260 East Bidwell Street, at The Shops at Folsom Ranch.</p>')
health_faqs = pairs([
 ("Is there a hospital south of 50 in Folsom?", "Not a full hospital yet. The UC Davis Health Folsom Medical Care Clinic is open at 14264 Innovation Drive, and Dignity Health is building an outpatient care center due in fall 2027. Folsom's hospital, Mercy Hospital of Folsom, is north of Highway 50."),
 ("When did the UC Davis clinic in Folsom Ranch open?", "It opened to patients on Sept 2, 2025, after a ribbon cutting on Aug 15, 2025. The three-story, 114,000 square foot building cost $182 million."),
 ("What services does the UC Davis Folsom clinic offer?", "UC Davis Health lists primary care, pediatrics and family medicine, cardiology, neurology, hematology and oncology, sports medicine, cancer infusion with 16 bays, lab work and imaging including MRI and CT."),
 ("Is Dignity Health building in Folsom Ranch?", "Yes. Dignity Health broke ground in October 2025 on an Advanced Ambulatory Care Center at Alder Creek Parkway and McCarthy Way. It is three stories and 90,000 square feet. The builder expects first patients in September 2027. Dignity Health calls it the first phase of a possible full medical campus."),
])
page("/south-of-50/health-care/",
 "Health Care South of 50 in Folsom: UC Davis Clinic and What's Planned",
 "The UC Davis Health Folsom Medical Care Clinic opened south of Highway 50 on Sept 2, 2025. What it offers, what Dignity Health plans, and the hospital north of 50.",
 "Health care", "South of 50 · Health care", "What health care is south of 50 in Folsom?",
 "<strong>The UC Davis Health Folsom Medical Care Clinic, open since Sept 2, 2025.</strong> It is a three-story, 114,000 square foot building at 14264 Innovation Drive with primary care, specialists, imaging and cancer infusion. Dignity Health has a medical center planned nearby. Folsom broker Scott Kirk pulled this from UC Davis Health and city records.",
 ["<strong>Open:</strong> UC Davis Health clinic, 14264 Innovation Dr.",
  "<strong>Next:</strong> a Dignity Health outpatient care center, with first patients expected September 2027.",
  "<strong>Hospital:</strong> Mercy Hospital of Folsom, north of 50."],
 '<h2 id="at-a-glance">Health care at a glance</h2>' + stamp(f'Checked <time datetime="{TODAY}">{TODAY_TXT}</time>') +
 table("Open and planned", [], [("UC Davis Health clinic", "Open"), ("More UC Davis buildings", "Planned"),
  ("Dignity Health care center", "Fall 2027"), ("Full hospital south of 50", "None yet"), ("Veterinary hospital", "Open")], numcols=(1,)) +
 f'<p class="note">Sources: {a(S["ucd"], "UC Davis Health")} and the {a(S["semi"], "City of Folsom")}.</p>',
 health_sections, health_faqs, CTA_H2, CTA_P, btn2=("#uc-davis-health", "See the clinic details"))

# ================================================================ SHOPPING AND DINING
shop_sections = blk(
 '<h2 id="the-shops">Open now: The Shops at Folsom Ranch</h2>' + stamp(f'Checked <time datetime="{TODAY}">{TODAY_TXT}</time>') +
 '<p>The Shops at Folsom Ranch is on East Bidwell Street at Alder Creek Parkway, just off Highway 50.</p>' +
 table("At The Shops at Folsom Ranch", ["Place", "What and where", "Opened"], [
  (a("https://capriottis.com/locations/ca/folsom/bidwell-folsom-26234909", "Capriotti's Sandwich Shop"), "Sandwiches. 3230 E Bidwell St", "Dec 7, 2023. The first business to open at The Shops"),
  (a("https://slicehouse.com/folsom", "Slice House by Tony Gemignani"), "Pizza. 3210 E Bidwell St #100", "Feb 3, 2024"),
  (a("https://www.bentoboxrestaurants.com/", "Bento Box"), "Sushi and Japanese. 3210 E Bidwell St #120", "Open"),
  (a(S["g1"], "Golden 1 Credit Union"), "Credit union branch. 3230 E Bidwell St #140", "Dec 20, 2024"),
  ("Starbucks", "Coffee. 3250 E Bidwell St", "Open"),
  ("Habit Burger and Grill", "Burgers, with a drive-thru. 3290 E Bidwell St", "Open since July 16, 2025"),
  ("Chevron with ExtraMile", "Gas and convenience store. 3240 E Bidwell St", "Open"),
  (a("https://folsomranchvet.com/", "Folsom Ranch Veterinary Hospital and Urgent Care"), "Vet. 3260 E Bidwell St", "Open")], cls="s50stk") +
 tl([("Dec 7, 2023", True, "Capriotti\'s opens.", "The first business at The Shops."), ("Feb 3, 2024", False, "Slice House opens.", ""), ("Dec 20, 2024", False, "Golden 1 opens its branch.", ""), ("July 16, 2025", False, "Habit Burger opens.", "With a drive-thru, at 3290 East Bidwell Street."), ("Fall 2027", False, "Safeway, planned.", "The first supermarket, across the street.")]) +
 f'<p class="s50src">Sources: {a(S["cap"], "ABC10")}. {a(S["slice"], "Pizza Marketplace")}. {a(S["bento"], "ABC10 on Bento Box")}. {a(S["g1"], "Golden 1")}.</p>', first=True) + blk(
 '<h2 id="alder-creek-marketplace">Coming in 2027: Alder Creek Marketplace and Safeway</h2>' +
 tiles([("Fall 2027", "Planned opening"), ("15", "Acres. 12.1 are buildable"), ("55,000", "Square feet in the grocery store, per the 2024 approval"), ("90%", "Leased as of May 2026")]) +
 '<p>This is the first supermarket south of 50. The center is at the southwest corner of East Bidwell Street and Alder Creek Parkway, across from The Shops, by the same developer.</p>'
 '<p>Tenants the developer has announced: Safeway and a Safeway fuel station, Chipotle, MOD Pizza, Jersey Mike\'s, Paris Baguette, Nail Chateau II, Jet Set Pilates, Next Health, SAFE Credit Union, BMO and Pacific Dental Services. None are open yet.</p>'
 f'<p class="s50src">Sources: {a(S["safeway"], "Connect CRE, May 26, 2026")}. {a(S["acm_abc"], "ABC10 on the center approval")}.</p>') + blk(
 '<h2 id="southpointe">Also planned: Southpointe at Folsom Ranch</h2>'
 f'<p>Southpointe is an office, medical and retail project on a 10-acre site near East Bidwell Street and White Rock Road, at the south end of the area. The developer announced Circle K as one of its first tenants. No shops there were confirmed open when this page was checked. Source: {a(S["southpointe"], "Roseville Today")}.</p>') + blk(
 '<h2 id="until-then">Until the supermarket opens</h2>'
 '<p>Groceries and most everyday shopping are a short drive north across Highway 50, along East Bidwell Street and Iron Point Road.</p>'
 '<p><a class="fs" href="/south-of-50/directory/">See every link in the directory &rarr;</a></p>')
shop_faqs = pairs([
 ("What restaurants are south of 50 in Folsom?", "Capriotti's Sandwich Shop, Slice House by Tony Gemignani and Bento Box are open at The Shops at Folsom Ranch, on East Bidwell Street at Alder Creek Parkway. Chipotle, MOD Pizza, Jersey Mike's and Paris Baguette are announced for Alder Creek Marketplace in 2027."),
 ("Is there a grocery store in Folsom Ranch?", "Not yet. Safeway is signed to anchor Alder Creek Marketplace, with a fuel station. The developer plans to open in fall 2027."),
 ("What was the first business to open at The Shops at Folsom Ranch?", "Capriotti's Sandwich Shop, which opened Dec 7, 2023."),
 ("Where is Alder Creek Marketplace?", "At the southwest corner of East Bidwell Street and Alder Creek Parkway in Folsom Ranch, just south of Highway 50. It sits on a 15 acre site and was 90 percent leased as of May 2026."),
 ("Is there a bank south of 50 in Folsom?", "Golden 1 Credit Union opened its Folsom Ranch branch on Dec 20, 2024 at 3230 East Bidwell Street #140. SAFE Credit Union and BMO are announced for Alder Creek Marketplace."),
])
page("/south-of-50/shopping-and-dining/",
 "Shopping and Dining South of 50 in Folsom: What's Open, What's Coming",
 "Capriotti's, Slice House, Bento Box and Golden 1 are open at The Shops at Folsom Ranch. Safeway anchors Alder Creek Marketplace, planned for fall 2027.",
 "Shopping and dining", "South of 50 · Shopping and dining", "Where can you eat and shop south of 50 in Folsom?",
 "<strong>At The Shops at Folsom Ranch, on East Bidwell Street at Alder Creek Parkway.</strong> Capriotti's, Slice House, Bento Box, Habit Burger and Starbucks are open there, with a gas station, a Golden 1 branch and a vet. The first supermarket, Safeway, is planned across the street for fall 2027. Folsom broker Scott Kirk keeps this list and checks each place.",
 ["<strong>Open now:</strong> five places to eat or get coffee, a gas station, a credit union and a vet.",
  "<strong>Coming:</strong> Safeway and ten more tenants at Alder Creek Marketplace, fall 2027.",
  "<strong>Not listed:</strong> anything not confirmed open."],
 '<h2 id="at-a-glance">Shopping at a glance</h2>' + stamp(f'Checked <time datetime="{TODAY}">{TODAY_TXT}</time>') +
 table("Open and coming", [], [("The Shops at Folsom Ranch", "Open"), ("Alder Creek Marketplace", "Fall 2027"),
  ("Safeway", "Fall 2027"), ("Southpointe at Folsom Ranch", "Planned")], numcols=(1,)) +
 f'<p class="note">Sources: {a(S["cap"], "ABC10")} and {a(S["safeway"], "Connect CRE")}.</p>',
 shop_sections, shop_faqs, "Know a place that should be here?",
 "Send me the name and I'll check it and add it. And if you are looking at a home south of 50, send the address. I'll pull the tax bill, the Mello-Roos and the HOA dues. No charge.",
 btn1=("#contact", "Suggest a place"), btn2=("#alder-creek-marketplace", "See what's coming"))



# ================================================================ MAP (drawn from OpenStreetMap data by map.py)
map_sections = blk('<h2 id="the-map">The map</h2>' + mapfig(), first=True) + blk(
 '<h2 id="the-edges">The four edges</h2>' + stamp(f'City of Folsom, Folsom Plan Area page, read <time datetime="{TODAY}">{TODAY_TXT}</time>') +
 tiles([("North", "Highway 50"), ("South", "White Rock Road"), ("West", "Prairie City Road"), ("East", "The El Dorado County line")]) +
 '<p>The city puts the Folsom Plan Area at 3,520 acres. East Bidwell Street is the main road through it, running from Highway 50 south to White Rock Road.</p>'
 '<p>The shaded shape on the map is the city limit south of the freeway. It takes in the freeway edge and a small piece south of White Rock Road near Prairie City Road, so it is a little larger than the plan area the city describes.</p>'
 f'<p class="s50src">Source: {a(S["fpa"], "City of Folsom, Folsom Plan Area")}.</p>') + blk(
 '<h2 id="what-is-where">What is where</h2>'
 '<p><strong>East of East Bidwell Street</strong> is where most of the homes are today: Mangini Ranch, Russell Ranch, White Rock Springs Ranch, Enclave and Broadstone Estates, plus both elementary schools, the park and the fire station.</p>'
 '<p><strong>At East Bidwell Street and Alder Creek Parkway</strong> are The Shops at Folsom Ranch and the corner planned for Safeway.</p>'
 '<p><strong>West of East Bidwell Street</strong> is mostly open on the map. The UC Davis Health clinic is here, near the freeway. Most of the land between here and Prairie City Road has no streets yet.</p>'
 '<p class="note">The street lines come from OpenStreetMap, which volunteers update. A street built in the last few months may not be drawn yet. For home counts, use the <a href="/south-of-50/villages/">city building report</a>.</p>')
map_faqs = pairs([
 ("Where is Folsom Ranch?", "Folsom Ranch is the part of Folsom south of Highway 50. It runs from Highway 50 south to White Rock Road, and from Prairie City Road east to the El Dorado County line. East Bidwell Street runs through the middle."),
 ("What are the boundaries of the Folsom Plan Area?", "Highway 50 on the north, White Rock Road on the south, Prairie City Road on the west and the El Dorado County line on the east. The City of Folsom puts it at 3,520 acres."),
 ("Which exit do you take for Folsom Ranch?", "East Bidwell Street is the main one. It runs from Highway 50 south through the area to White Rock Road. Prairie City Road is the exit at the west edge."),
 ("Where is the Safeway going in Folsom Ranch?", "At the southwest corner of East Bidwell Street and Alder Creek Parkway, across from The Shops at Folsom Ranch. The developer plans to open in fall 2027."),
])
page("/south-of-50/map/",
 "Map of South of 50 in Folsom: Boundaries, Roads and What's Open",
 "A map of Folsom south of Highway 50, drawn from OpenStreetMap data: the boundaries, main roads, built streets, schools, the park, the clinic and the Safeway site.",
 "Map", "South of 50 · Map", "Where is South of 50 in Folsom?",
 "<strong>Between Highway 50 and White Rock Road, from Prairie City Road east to the El Dorado County line.</strong> East Bidwell Street runs through the middle, and most of the homes built so far are east of it. Folsom broker Scott Kirk had this map drawn from OpenStreetMap data and checked the places on it against city records.",
 ["<strong>Main road in:</strong> East Bidwell Street, off Highway 50.",
  "<strong>Built so far:</strong> mostly the east half.",
  "<strong>Size:</strong> 3,520 acres, by the city."],
 '<h2 id="at-a-glance">On the map</h2>' +
 table("Seven numbered places", [], [(f"{k}. {n}", st.replace("Planned for fall 2027", "Fall 2027")) for k, n, st, u in MARKS], numcols=(1,)) +
 f'<p class="note">Map data from {a(S["osm"], "OpenStreetMap")}.</p>',
 map_sections, map_faqs, CTA_H2, CTA_P, btn2=("#the-map", "See the map"))

# ================================================================ VILLAGES AND BUILDERS (city building report)
# area, village, builder, lots (list), done (True = every lot finished), kind
VILL = [
 ("Mangini Ranch", "Phase 1", "Azure (Village 1)", "Taylor Morrison", 108, True, "h"), ("Mangini Ranch", "Phase 1", "Dakota (Village 2)", "Taylor Morrison", 98, True, "h"),
 ("Mangini Ranch", "Phase 1", "Village 6", "Taylor Morrison", 116, True, "h"), ("Mangini Ranch", "Phase 1", "Village 7", "Taylor Morrison", 108, True, "h"),
 ("Mangini Ranch", "Phase 1", "Brookstone (Village 3)", "Tri Pointe Homes", 49, True, "h"), ("Mangini Ranch", "Phase 1", "Brookstone (Village 5)", "Tri Pointe Homes", 87, True, "h"),
 ("Mangini Ranch", "Phase 1", "Waterstone (Village 4)", "Tri Pointe Homes", 86, True, "h"), ("Mangini Ranch", "Phase 1", "Creekstone (Village 10)", "Tri Pointe Homes", 71, True, "h"),
 ("Mangini Ranch", "Phase 1", "Oakleaf (Village 8)", "Lennar", 78, True, "h"), ("Mangini Ranch", "Phase 1", "Copperwood (Village 9)", "Lennar", 103, True, "h"),
 ("Mangini Ranch", "Phase 1", "Mangini Place Apartments", "St. Anton Communities", 152, True, "a"),
 ("Mangini Ranch", "Phase 1C", "Village 1", "Tri Pointe Homes", 100, True, "h"), ("Mangini Ranch", "Phase 1C", "Village 2", "Tri Pointe Homes", 41, True, "h"),
 ("Mangini Ranch", "Phase 1C", "Village 3", "Tri Pointe Homes", 35, True, "h"), ("Mangini Ranch", "Phase 1C", "Village 4", "Lennar", 115, False, "h"),
 ("Mangini Ranch", "Phase 1E", "Apartments", "Van Daele Homes", 278, True, "a"), ("Mangini Ranch", "Phase 1E", "Sendero", "Tri Pointe Homes", 136, False, "h"),
 ("Mangini Ranch", "Phase 2", "Village 1", "Tri Pointe Homes", 88, True, "h"), ("Mangini Ranch", "Phase 2", "Village 2", "Tri Pointe Homes", 74, True, "h"),
 ("Mangini Ranch", "Phase 2", "Village 3", "Beazer Homes", 53, True, "h"), ("Mangini Ranch", "Phase 2", "Village 4", "KB Home", 73, True, "h"),
 ("Mangini Ranch", "Phase 2", "Villages 5 and 6", "KB Home", 153, False, "h"), ("Mangini Ranch", "Phase 2", "Village 7", "Signature Homes", 68, True, "h"),
 ("Mangini Ranch", "Phase 2", "Village 8", "KB Home", 36, True, "h"), ("Mangini Ranch", "Phase 2", "Rockcress (Village 10)", "Lennar", 118, True, "h"),
 ("Mangini Ranch", "Phase 2", "Alder Creek Apartments", "Spanos", 265, None, "a"),
 ("Mangini Ranch", "Phase 3", "Village 1", "Taylor Morrison", 102, "p3", "h"), ("Mangini Ranch", "Phase 3", "Village 2", "Taylor Morrison", 80, "p3", "h"),
 ("Mangini Ranch", "Phase 3", "Village 3", "Taylor Morrison", 36, "p3", "h"), ("Mangini Ranch", "Phase 3", "Village 4", "Taylor Morrison", 42, "p3", "h"),
 ("Russell Ranch", "Phase 1", "Golden Hills (Village 1)", "The New Home Company", 52, True, "h"), ("Russell Ranch", "Phase 1", "Golden Hills (Village 2)", "The New Home Company", 25, True, "h"),
 ("Russell Ranch", "Phase 1", "Silver Crest (Village 3)", "The New Home Company", 26, True, "h"), ("Russell Ranch", "Phase 1", "Silver Crest (Village 5)", "The New Home Company", 41, True, "h"),
 ("Russell Ranch", "Phase 1", "Silver Crest (Village 7)", "The New Home Company", 41, True, "h"), ("Russell Ranch", "Phase 1", "Steel Canyon (Village 4)", "Meritage Homes", 114, True, "h"),
 ("Russell Ranch", "Phase 1", "Iron Ridge (Village 6)", "Anthem United Homes", 43, True, "h"), ("Russell Ranch", "Phase 1", "Iron Ridge (Village 8)", "Anthem United Homes", 52, True, "h"),
 ("Russell Ranch", "Phase 2", "Village 1", "Lennar", 33, True, "h"), ("Russell Ranch", "Phase 2", "Village 2", "Lennar", 79, True, "h"),
 ("Russell Ranch", "Phase 2", "Village 3", "Lennar", 63, True, "h"), ("Russell Ranch", "Phase 2", "Village 4", "Lennar", 96, True, "h"),
 ("Russell Ranch", "Phase 2", "Village 5", "Lennar", 118, False, "h"),
 ("Russell Ranch", "Phase 3", "Phase 3A", "Lennar", 132, True, "h"), ("Russell Ranch", "Phase 3", "Phase 3B", "Lennar", 110, True, "h"),
 ("White Rock Springs Ranch", "", "Village 1", "Richmond American Homes", 93, True, "h"), ("White Rock Springs Ranch", "", "Village 2", "Richmond American Homes", 29, True, "h"),
 ("White Rock Springs Ranch", "", "Village 3", "Richmond American Homes", 52, True, "h"), ("White Rock Springs Ranch", "", "Village 4", "Lennar", 50, True, "h"),
 ("White Rock Springs Ranch", "", "Village 5", "Lennar", 21, True, "h"), ("White Rock Springs Ranch", "", "Village 6", "Lennar", 24, True, "h"),
 ("White Rock Springs Ranch", "", "Village 7", "Lennar", 40, True, "h"), ("White Rock Springs Ranch", "", "Village 8", "Richmond American Homes", 42, True, "h"),
 ("White Rock Springs Ranch", "", "Village 9", "John Mourier Construction", 44, True, "h"),
 ("Toll Brothers phases", "", "Phases 1A to 3B, twelve phases", "Toll Brothers", 1130, False, "h"),
 ("Enclave at Folsom Ranch", "", "One village", "KB Home", 111, True, "h"),
 ("Broadstone Estates", "", "One village", "Shawood", 81, False, "h"),
 ("Carr Trust", "", "One village", "Richmond American Homes", 28, True, "h")]
for n, m, f, u in COMM:
    assert sum(v[4] for v in VILL if v[0] == n) == m, n
def vstat(d):
    return {True: "Finished", False: "Still building", None: "No permits yet", "p3": "All but one home finished across Phase 3"}[d]
NV = len(VILL); NVDONE = sum(1 for v in VILL if v[5] is True)
AREA_LINK = {"Mangini Ranch": "/mangini-ranch/", "Russell Ranch": "/russell-ranch/", "White Rock Springs Ranch": "/white-rock-springs-ranch/", "Toll Brothers phases": "/regency-folsom-ranch/"}
AREA_ID = lambda n: n.lower().replace(" ", "-")
vill_sections = blk(
 '<h2 id="by-community">Seven communities, side by side</h2>' + BLDG_STAMP +
 tiles([(str(NV), "Villages and apartment sites the city lists. Toll Brothers counts once"), (str(NVDONE), "Of them fully finished"), ("5,719", "Lots and units mapped"), ("4,962", "Finished")]) + bars() +
 f'<p class="s50src">Source: {a(S["bldg"], "City of Folsom, 10-2026 Building Activity report")}. Finished means the city has issued a certificate of occupancy.</p>', first=True)
def _cnt(n, m, f, u):
    if f == m: return f"All <strong>{m:,}</strong> lots here are finished."
    lead = {"Mangini Ranch": "This is the big one. ", "Toll Brothers phases": "The second largest. "}.get(n, "")
    return f"{lead}The city has <strong>{m:,}</strong> lots and units mapped here, and <strong>{f:,}</strong> of them are finished. Another <strong>{u:,}</strong> are under construction."
for n, m, f, u in COMM:
    rows = [(f"{v[1]}. {v[2]}" if v[1] else v[2], v[3], f"{v[4]:,} " + ("units" if v[6] == "a" else "lots"), vstat(v[5])) for v in VILL if v[0] == n]
    more = f' <a class="fs" href="{AREA_LINK[n]}">See the cost to own here &rarr;</a>' if n in AREA_LINK else ""
    extra = ""
    if n == "Toll Brothers phases": extra = '<p>Toll Brothers sells these phases as Regency at Folsom Ranch, for buyers 55 and over, and Preserve at Folsom Ranch. The city report lists them by phase number, not by those names.</p>'
    if n == "Broadstone Estates": extra = '<p>The city report lists Shawood as the builder for all 81 lots. Woodside Homes also sells homes here, as The Trails at Broadstone Estates.</p>'
    vill_sections += blk(f'<h2 id="{AREA_ID(n)}">{n}</h2><p>{_cnt(n, m, f, u)}{more}</p>' + extra +
        (lambda t: f'<details class="s50more"><summary>Show all {len(rows)} villages in {n}</summary>{t}</details>' if len(rows) > 9 else t)(
        table(f"{n}: villages in the city building report", ["Village", "Builder", "Lots or units", "Status"], rows, cls="s50stk", numcols=(2,))))
vill_sections += blk(
 '<h2 id="names">Why the names do not always match</h2>'
 '<p>The city tracks land by phase and village number. Builders sell under their own names, and a name can change when a new builder takes over or a new phase opens. So a sales office name may not appear in the city report.</p>'
 '<p>If you have an address, that settles it. Send it over and I will tell you the village, the builder and the tax bill.</p>')
vill_faqs = pairs([
 ("How many villages are in Folsom Ranch?", f"The City of Folsom building report for Nov 1, 2026 lists {NV} villages and apartment sites south of Highway 50, in seven communities. That counts the twelve Toll Brothers phases as one. {NVDONE} of the {NV} are fully finished."),
 ("What are the neighborhoods south of 50 in Folsom?", "The city building report groups them into seven communities: Mangini Ranch, the Toll Brothers phases, Russell Ranch, White Rock Springs Ranch, Enclave at Folsom Ranch, Broadstone Estates and Carr Trust."),
 ("Which is the biggest community south of 50 in Folsom?", "Mangini Ranch. The city had 2,949 lots and units mapped there as of Nov 1, 2026, with 2,554 finished. The Toll Brothers phases are next at 1,130."),
 ("Which villages in Folsom Ranch are still being built?", "As of Nov 1, 2026, homes were under construction in the Toll Brothers phases, Mangini Ranch (Sendero and KB Home Villages 5 and 6), Russell Ranch Phase 2 Village 5 and Broadstone Estates. White Rock Springs Ranch, Enclave and Carr Trust are finished."),
])
page("/south-of-50/villages/",
 "Every Village South of 50 in Folsom, by Community and Builder",
 "Every village, phase and apartment site south of Highway 50 in Folsom, with its builder, lot count and status, from the City of Folsom building report of Nov 1, 2026.",
 "Villages", "South of 50 · Villages", "What are the villages south of 50 in Folsom?",
 f"<strong>The city lists {NV} villages and apartment sites, in seven communities.</strong> That counts the twelve Toll Brothers phases as one. Mangini Ranch is the largest, then the Toll Brothers phases, then Russell Ranch. {NVDONE} are fully finished. Folsom broker Scott Kirk built this list from the City of Folsom building report as of Nov 1, 2026.",
 ["<strong>Largest:</strong> Mangini Ranch, with 2,949 lots and units mapped.",
  "<strong>Finished:</strong> White Rock Springs Ranch, Enclave at Folsom Ranch and Carr Trust.",
  "<strong>Still building:</strong> Toll Brothers, Mangini Ranch, Russell Ranch and Broadstone Estates."],
 '<h2 id="at-a-glance">Jump to a community</h2>' + BLDG_STAMP +
 table("Lots and units mapped", [], [(f'<a href="#{AREA_ID(n)}">{n}</a>', f"{m:,}") for n, m, f, u in COMM], numcols=(1,)) +
 f'<p class="note">Source: {a(S["bldg"], "City of Folsom building report")}.</p>',
 vill_sections, vill_faqs, CTA_H2, CTA_P, btn2=("#by-community", "See all seven communities"))

# ---------------------------------------------------------------- BUILDERS
BLINK = {"Toll Brothers": ("https://www.tollbrothers.com/luxury-homes-for-sale/California/Preserve-at-Folsom-Ranch", "Preserve at Folsom Ranch"),
         "KB Home": ("https://www.kbhome.com/new-homes-sacramento/esquire-at-folsom-ranch", "Esquire at Folsom Ranch"),
         "Tri Pointe Homes": ("https://www.tripointehomes.com/ca/sacramento/sendero-at-folsom-ranch", "Sendero at Folsom Ranch"),
         "Shawood": ("https://shawood.com/community/folsom/", "Folsom by Shawood"),
         "Lennar": ("https://www.lennar.com/new-homes/california/sacramento/folsom/copper-vue-at-russell-ranch", "Copper Vue at Russell Ranch")}
BT = {}
for v in VILL:
    if v[6] == "h": BT[v[3]] = BT.get(v[3], 0) + v[4]
assert len(BT) == 13 and set(BT) == {b for b, _ in BUILDERS}, sorted(BT)
BSORT = sorted(BT.items(), key=lambda x: -x[1]); BTOT = sum(BT.values())
assert BTOT == 5719 - 152 - 278 - 265
def bbars():
    mx = BSORT[0][1]
    out = '<figure class="s50bars" role="img" aria-label="For-sale lots mapped to each homebuilder south of 50 in Folsom, as of Nov 1, 2026">'
    for n, c in BSORT:
        out += (f'<div class="s50bar"><span class="lab">{n}</span><span class="trk" style="width:{max(c/mx*100,2):.1f}%"><i class="f" style="width:100%"></i></span>'
                f'<span class="val"><b>{c:,}</b> lots</span></div>')
    return out + '<figcaption class="s50key"><span>For-sale lots the city report maps to each builder. Finished and unfinished lots are both counted. Apartments are left out.</span></figcaption></figure>'
WHERE = dict(BUILDERS)
bld_sections = blk(
 '<h2 id="by-size">Builders by lots</h2>' + BLDG_STAMP +
 tiles([("13", "Homebuilders with for-sale villages"), (f"{BTOT:,}", "For-sale lots mapped to them"), (BSORT[0][0], f"The most lots, at {BSORT[0][1]:,}"), ("3", "Apartment developers, listed separately")]) + bbars() +
 f'<p class="s50src">Source: {a(S["bldg"], "City of Folsom, 10-2026 Building Activity report")}. Lot counts are added up from the village rows in that report.</p>', first=True) + blk(
 '<h2 id="who-built-where">Who built where</h2>' +
 table("Homebuilders south of 50", ["Builder", "Where", "Lots"],
   [(n, WHERE[n], f"{c:,} lots") for n, c in BSORT], cls="s50stk", numcols=(2,)) +
 '<h3>Builder pages open now</h3>' +
 table("Builders with a community page that was open on " + TODAY_TXT, ["Builder", "Community page"], [(n, a(*BLINK[n])) for n, c in BSORT if n in BLINK], cls="s50stk") +
 '<p class="note">Builders change what is for sale week to week. A builder not in the second table may still have homes for sale. <a href="/south-of-50/directory/#homes-selling-now">See the directory</a> for every community page.</p>') + blk(
 '<h2 id="apartments">Apartment developers</h2>' +
 table("Apartments in the city building report", ["Developer", "Project", "Units", "Status"], [
  ("Van Daele Homes", "Mangini Ranch Phase 1E apartments", "278", "Finished"),
  ("St. Anton Communities", "Mangini Place Apartments", "152", "Finished"),
  ("Spanos", "Alder Creek Apartments", "265", "No permits yet")], cls="s50stk", numcols=(2,)) +
 '<p>Woodside Homes also sells in Broadstone Estates, as The Trails. The city report lists all 81 lots there under Shawood, so Woodside is not counted above.</p>'
 '<p><a class="fs" href="/south-of-50/villages/">See every village, one by one &rarr;</a></p>')
bld_faqs = pairs([
 ("Who are the builders in Folsom Ranch?", "Thirteen homebuilders have for-sale villages in the city building report: Toll Brothers, Lennar, Tri Pointe Homes, Taylor Morrison, KB Home, Richmond American Homes, The New Home Company, Meritage Homes, Anthem United Homes, Shawood, Signature Homes, Beazer Homes and John Mourier Construction."),
 ("Which builder has built the most homes south of 50 in Folsom?", f"By lots in the city building report for Nov 1, 2026, {BSORT[0][0]} has the most at {BSORT[0][1]:,}, then {BSORT[1][0]} at {BSORT[1][1]:,} and {BSORT[2][0]} at {BSORT[2][1]:,}. That counts finished and unfinished lots."),
 ("Does Toll Brothers build in Folsom?", "Yes. Toll Brothers has twelve phases south of Highway 50 with 1,130 lots mapped. As of Nov 1, 2026, 918 homes were finished and 123 were under construction. It sells them as Regency at Folsom Ranch and Preserve at Folsom Ranch."),
 ("Who built Russell Ranch in Folsom?", "The New Home Company built Golden Hills and Silver Crest, Meritage Homes built Steel Canyon and Anthem United Homes built Iron Ridge. Lennar built Phases 2 and 3."),
])
page("/south-of-50/builders/",
 "Home Builders South of 50 in Folsom: All 13, and Where They Built",
 "The 13 homebuilders south of Highway 50 in Folsom, with the villages each one built and its lot count, from the City of Folsom building report of Nov 1, 2026.",
 "Builders", "South of 50 · Builders", "Who builds homes south of 50 in Folsom?",
 f"<strong>Thirteen homebuilders, led by {BSORT[0][0]}, {BSORT[1][0]} and {BSORT[2][0]}.</strong> Together the city maps {BTOT:,} for-sale lots to them. Three more developers built or plan the apartments. Folsom broker Scott Kirk added this up from the City of Folsom building report as of Nov 1, 2026.",
 [f"<strong>Most lots:</strong> {BSORT[0][0]}, {BSORT[0][1]:,}.",
  "<strong>Still building:</strong> Toll Brothers, Tri Pointe Homes, KB Home, Lennar and Shawood.",
  "<strong>Not ranked here:</strong> quality or price. This page counts lots."],
 '<h2 id="at-a-glance">Top five by lots</h2>' + BLDG_STAMP +
 table("For-sale lots in the city report", [], [(n, f"{c:,}") for n, c in BSORT[:5]], numcols=(1,)) +
 f'<p class="note">Source: {a(S["bldg"], "City of Folsom building report")}.</p>',
 bld_sections, bld_faqs, CTA_H2, CTA_P, btn2=("#who-built-where", "See who built where"))

# ================================================================ SOURCES
SRC = [("City of Folsom", [
  ("Monthly building report, 10-2026, as of Nov 1, 2026", "Homes mapped, finished and under construction, by village and builder", S["bldg"]),
  ("Folsom Plan Area home page", "Size, boundaries and neighborhoods", S["fpa"]),
  ("Folsom Plan Area history", "The planning timeline and Measure W", S["hist"]),
  ("Measure W 2004 summary", "The seven conditions and the vote", S["mw"]),
  ("Annexation history presentation, April 2024", "Dates from 1999 to 2018 and the $250 million infrastructure figure", S["annex"]),
  ("2011 presentation to LAFCO", "The second vote figure for Measure W", S["lafco"]),
  ("Open space, trails and parks", "Acres of open space and parks, miles of trails", S["open"]),
  ("Water", "Where the supply comes from and who paid", S["water"]),
  ("Transportation and infrastructure", "Interchanges, the transit corridor and the Connector", S["transport"]),
  ("Folsom Plan Area update, Oct 2024 to Mar 2025", "Trails, Dignity Health, large-lot maps", S["semi"]),
  ("City Council presentations", "Dated council items on parks, maps and the school site", S["council"]),
  ("Fire Station 34 news", "Opening and the police records counter", S["fs34"]),
  ("Prospector Park and Fire Station 34 groundbreaking news", "Nine parks and two fire stations planned", S["parks"]),
  ("Housing study page", "The Aug 27, 2024 density changes", S["density"]),
  ("Aerojet Area 40 page", "The 75 acre cleanup site at the southwest corner", S["area40"]),
  ("Corporation yard news item, June 2026", "The 36 acre yard site south of the Connector", S["corpyard"]),
  ("Parks and trails current project information", "Jackrabbit Hill Park, trail projects, Area 40 park plans", S["projinfo"]),
  ("Park planning page", "How Prospector Park was named and built. Read Dec 3, 2026. The city has since taken that page down, so this link goes to its Prospector Park page", "https://www.folsom.ca.us/Home/Components/FacilityDirectory/FacilityDirectory/128/375")]),
 ("Schools", [
  ("Folsom Cordova Unified School District, Folsom Ranch page", "Schools serving the area and tentative opening dates", S["fcusd"])]),
 ("Other agencies", [
  ("Capital SouthEast Connector JPA, project overview", "White Rock Road phases, budget and status", S["jpa"]),
  ("State CEQA record, Toll Brothers Alder Creek", "The June 24, 2026 notice of exemption", S["tollnoe"]),
  ("UC Davis Health", "The Folsom Medical Care Clinic", S["ucd"]),
  ("Kaiser Permanente", "Folsom Medical Offices, north of 50", S["kaiser"]),
  ("Dignity Health, Oct 2, 2025", "Groundbreaking for the Advanced Ambulatory Care Center", S["dignity"]),
  ("El Dorado Irrigation District", "Folsom Heights water and sewer service", S["eid"]),
  ("SacRT, Folsom transit service", "Bus routes and light rail", S["sacrt"]),
  ("State CEQA record, Aug 2024", "Room for up to 1,882 more homes in the plan area", S["densitynod"]),
  ("Folsom Plan Area Specific Plan, LAFCO copy", "Early history, plan totals, the Town Center", S["pasp"]),
  ("Central Valley Water Board, July 2026", "Aerojet Area 40 cleanup status", S["area40wb"]),
  ("Sacramento LAFCO minutes, Jan 18, 2012", "The unanimous vote to approve the annexation", S["lafco_min"]),
  ("Sacramento LAFCO findings, Jan 2012", "Sphere conditions, environmental review dates, districts joined and left", S["lafco_find"]),
  ("Master Services Element for the Folsom Plan Area, Aug 2011", "The 2000 agreement with the county, the June 6, 2001 sphere vote, workshops and cost estimates", S["mse"]),
  ("City of Folsom staff report, July 2011", "Council actions of June and July 2011 and the request to apply for annexation", S["res8879"]),
  ("City of Folsom presentation to LAFCO, Oct 5, 2005", "Conditions tied to the sphere and the June 2005 council direction", S["vision05"]),
  ("State CEQA record, May 1998", "The sphere of influence study, 3,584 acres", S["soi98"]),
  ("State CEQA record, Aug 2018", "Corporation yard annexation, 58 acres", S["corpyard18"]),
  ("State CEQA record, Feb 2026", "Prairie City Road Business Park", S["pcrbp"]),
  ("State CEQA record, Mar 2026", "Javanifard and Zarghami residential project", S["javan"])]),
 ("News and company announcements", [
  ("ABC10", "Capriotti's opening, Prospector Park, Alder Creek Elementary, Bento Box, Alder Creek Marketplace approval", S["cap"]),
  ("Connect CRE, May 26, 2026", "Alder Creek Marketplace tenants and opening", S["safeway"]),
  ("Pizza Marketplace", "Slice House opening date", S["slice"]),
  ("Golden 1 Credit Union", "Folsom Ranch branch opening", S["g1"]),
  ("Taylor Morrison news release, Sept 5, 2018", "First model homes", S["tm"]),
  ("Rancho Cordova Independent, Nov 3, 2022", "White Rock Road ribbon cutting", S["conn"]),
  ("KFBK", "Mangini Ranch Elementary groundbreaking", S["kfbk"]),
  ("Roseville Today", "Southpointe at Folsom Ranch", S["southpointe"]),
  ("ABC10, late 2023", "Approved homes, population and jobs at buildout", S["size2023"]),
  ("CBS Sacramento, Dec 16, 2025", "Highway 50 trail undercrossing", S["undercross"]),
  ("XL Construction, July 2026", "Dignity Health building size and schedule", S["dignityxl"]),
  ("The Sacramento Bee, Dec 27, 2023", "The AKT and UC Davis proposal south of White Rock Road", S["akt"]),
  ("ABC10, spring 2024", "Homes occupied, residents, Alder Creek Elementary enrollment", S["update2024"]),
  ("Toll Brothers, July 2023", "Regency clubhouse", S["regency"]),
  ("UC Davis Health, Oct 2021", "Campus size and later phases", S["ucd2021"]),
  ("Folsom Times, Nov 2, 2026", "Mangini Ranch trails opening", S["ft_trails"]),
  ("Folsom Times, Nov 4, 2026", "Alder Creek Marketplace size, tenants and construction status", S["ft_walls"]),
  ("Folsom Times, Oct 31, 2025", "Safeway as the first major grocery store in Folsom Ranch", S["ft_safeway"]),
  ("Folsom Times, June 24, 2026", "Council approval of Toll Brothers at Alder Creek", S["ft_alder"]),
  ("Folsom Times, Apr 29, 2026", "Folsom Heights Villages 4 to 8", S["ft_heights"]),
  ("Folsom Times, Apr 16, 2026", "Community Park West and its backup sites", S["ft_swap"]),
  ("Folsom Times, Mar 12, 2026", "Jackrabbit Hill Park name. Toll Brothers Phase 1A final map", S["ft_jack"]),
  ("Folsom Times, Oct 29, 2025", "Design contract and cost estimate for Jackrabbit Hill Park", S["ft_np1"]),
  ("Folsom Times, May 5, 2025", "Folsom Ranch Sports Complex application", S["ft_sports"]),
  ("Goodfellow Bros.", "Phase one grading and utilities, completed 2018", S["gfb"]),
  ("Verdict Food Service, July 10, 2025", "Habit Burger opening date and address", S["habit"]),
  ("What Now Sacramento, Oct 26, 2023", "Starbucks plans at The Shops", S["sbux"]),
  ("Builder, on The New Home Company", "Russell Ranch master developer and first three neighborhoods", S["nwhm"]),
  ("Taylor Morrison blog, 2018", "Azure and Dakota sizes and opening prices", S["tmblog"]),
  ("KB Home, Mar 22, 2024", "Esquire at Folsom Ranch opening", S["kbesq"]),
  ("Toll Brothers, Sept 2023 and Apr 2024", "Preserve at Folsom Ranch opening and model homes", S["tollpres"])]),
 ("Sacramento County and MetroList", [
  ("2026-27 Sacramento County tax bills", "Mello-Roos and district charges on sample bills. See the bill register", "/method/#bill-register"),
  ("MetroList sold single-family homes, ZIP 95630, Nov 1, 2025 to Oct 31, 2026", "Resale counts, median prices, single-story share and HOA dues by neighborhood. See the method page", "/method/")])]
src_sections = ""
SRC_TILES = tiles([(str(sum(len(r) for _, r in SRC)), "Records behind this guide"), (str(len(SRC[0][1])), "From the City of Folsom"), ("Nov 1, 2026", "Date of the building report used"), (str(len(SRC)), "Kinds of source, from city records to news stories")])
for n, (grp, rows) in enumerate(SRC):
    src_sections += blk(f'<h2 id="src-{n}">{grp}</h2>' + (SRC_TILES if n == 0 else "") + table(f"{grp}: records used in this guide", ["Record", "Used for", "Link"],
        [(r, u, a(l, "Open")) for r, u, l in rows], cls="s50dir s50stk"), first=(n == 0))
src_sections += blk(
 '<h2 id="how-this-guide-is-kept">How this guide is kept</h2>'
 '<ol class="steps"><li><strong>Every fact has a record behind it.</strong> A city page, a school district page, a county tax bill or a named news story. The source is shown next to the fact.</li>'
 '<li><strong>Every date is shown.</strong> Each table carries the date the record was read.</li>'
 '<li><strong>When the records disagree, the page says so.</strong> The Measure W vote is one example. The city gives 69 percent in one place and 68 percent in another.</li>'
 '<li><strong>Plans are labeled as plans.</strong> A date from a developer or the school district is a target. The page says who set it.</li>'
 '<li><strong>Home-based businesses are not listed.</strong> A place is listed when it has a public storefront or an official page.</li></ol>'
 '<p>See something wrong or out of date? <a href="#contact">Tell Scott</a> and it gets checked.</p>')
src_faqs = pairs([
 ("Where does the South of 50 guide get its numbers?", "Home counts come from the City of Folsom's monthly building report. Tax figures come from real Sacramento County tax bills. School dates come from the Folsom Cordova Unified School District. Each page shows its source and the date it was read."),
 ("How often is the South of 50 guide updated?", "The city posts a new building report each month, and the guide is checked against it. Planned projects are rechecked against city council and school district records."),
 ("Who writes the South of 50 guide?", "Scott Kirk, Broker/Owner of Weichert, Realtors - Sierra Pacific Group in Folsom, CA DRE 01879787."),
])
page("/south-of-50/sources/",
 "Sources for the South of 50 Folsom Guide",
 "Every record behind the South of 50 guide: City of Folsom building reports, Measure W, school district pages, county tax bills and named news stories, with dates.",
 "Sources", "South of 50 · Sources", "Where does this guide get its facts?",
 f"<strong>From public records, each one named and dated.</strong> City of Folsom reports, the school district, the Connector agency, Sacramento County tax bills and a short list of news stories. Folsom broker Scott Kirk keeps the guide. The records below were read on {TODAY_TXT}.",
 ["<strong>Home counts:</strong> the city's monthly building report.",
  "<strong>Costs:</strong> real 2026-27 county tax bills.",
  "<strong>Plans:</strong> city council and school district records, labeled as plans."],
 '<h2 id="at-a-glance">Sources at a glance</h2>' +
 table("Records by type", [], [(g, str(len(r))) for g, r in SRC], numcols=(1,)) +
 '<p class="note">The cost pages have their own <a href="/method/">sources and method</a> page.</p>',
 src_sections, src_faqs, "See something that needs fixing?",
 "Tell me what you saw and where. I'll check it against the record and fix the page. And if you are looking at a home south of 50, send the address.",
 btn1=("#contact", "Report a fix"), btn2=("/south-of-50/", "Back to the overview"))

# ================================================================ QUESTIONS (built last, from every page)
SKIPQ = {"Is there a grocery store in Folsom Ranch?", "Which builders build in Folsom Ranch?", "How many homes are south of 50 now?", "Is there a hospital or clinic south of 50 in Folsom?", "Will there be a new freeway interchange for Folsom Ranch?", "How is this directory checked?", "What schools serve Folsom Ranch?"}
seen = set(); q_sections = ""; allq = []; first = True
for path, crumb, faqs in REG:
    if path in ("/south-of-50/sources/",): continue
    fresh = [(q, h, p) for q, h, p in faqs if q not in seen and q not in SKIPQ]
    for q, _, _ in fresh: seen.add(q)
    if not fresh: continue
    allq += fresh
    label = "The basics" if path == "/south-of-50/" else crumb
    q_sections += blk(f'<h2 id="q-{path.strip("/").split("/")[-1]}">{label}</h2><div class="faq">' + "".join(
        f'<details><summary>{q}</summary><div class="a">{h}</div></details>' for q, h, _ in fresh) +
        f'</div><p><a class="fs" href="{path}">More on {label.lower() if label != "The basics" else "South of 50"} &rarr;</a></p>', first=first)
    first = False
NQ = len(allq)
q_sections = blk('<h2 id="q-numbers">The questions, counted</h2>' + tiles([(str(NQ), "Questions answered"), (str(q_sections.count('<h2 id="q-')), "Topics covered"), ("Nov 1, 2026", "Date of the home counts"), (TODAY_TXT, "Last checked")]), first=True) + q_sections.replace(' style=border-top:0', '', 1)
# the questions page shows its questions in the sections above, so page() gets a short closing set
page("/south-of-50/questions/",
 "South of 50 Folsom: Common Questions, Answered",
 "Short answers to the common questions about Folsom south of Highway 50: Mello-Roos, schools, Safeway, parks, roads, water and how many homes are built.",
 "Questions", "South of 50 · Common questions", "What do people ask about South of 50 in Folsom?",
 f"<strong>{NQ} questions, each answered in a line or two.</strong> They cover the cost to own, schools, the supermarket, parks, roads, water and how much is built. Folsom broker Scott Kirk answers them from city, school district and county records, and each answer links to the page with the source.",
 ["<strong>Cost:</strong> do homes south of 50 pay Mello-Roos? Yes. Sample bills ran $1,565 to $4,344 a year.",
  "<strong>Groceries:</strong> is there a grocery store? Not yet. Safeway is planned for fall 2027.",
  "<strong>Schools:</strong> which schools? Two elementary schools are open. More are planned."],
 '<h2 id="jump">Jump to a topic</h2><ul class="srcs">' + "".join(
   f'<li><a href="#q-{p.strip("/").split("/")[-1]}">{"The basics" if p == "/south-of-50/" else c}</a></li>' for p, c, f in REG if p != "/south-of-50/sources/") + '</ul>',
 q_sections, pairs([("Have a question that is not here?", "Send it to Scott Kirk at 916-847-5822 or use the form on this page. He answers personally, and good questions get added to the guide.")]),
 "Have a question that is not here?", "Send it to me. I answer personally, and good questions get added to this page. If it is about one house, send the address and I'll pull the tax bill too.",
 btn1=("#contact", "Ask Scott a question"), btn2=("/south-of-50/", "Back to the overview"))


# ================================================================ MERGE THIN PAGES, THEN RENDER
def _join(x): return x.replace(' style=border-top:0', '')
_w = _join(water_sections).replace('<h2 id="how-it-works">How the supply works</h2>', '<h2 id="water">Water: how the supply works</h2>')
_w = re.sub(r' <a href="/south-of-50/measure-w/">Read what Measure W required</a>\.', '', _w)
QUEUE["/south-of-50/measure-w/"]["sections"] += _w
QUEUE["/south-of-50/measure-w/"]["faqs"] += [f for f in water_faqs if f[0] != "What did Measure W say about water?"]
QUEUE["/south-of-50/measure-w/"]["title"] = "Measure W in Folsom: The Seven Conditions and the Water Supply"
_b = _join(bld_sections).replace('<h2 id="by-size">Builders by lots</h2>', '<h2 id="builders">The 13 builders, by lots</h2>')
_b = _b.replace('<p><a class="fs" href="/south-of-50/villages/">See every village, one by one &rarr;</a></p>', '')
_v = QUEUE["/south-of-50/villages/"]
_names = '<section class="blk"><div class="wrap narrow">\n<h2 id="names">'
assert _names in _v["sections"]
_v["sections"] = _v["sections"].replace(_names, _b + _names)
_v["faqs"] += bld_faqs
_v["title"] = "Villages and Builders South of 50 in Folsom, From the City Report"
_v["crumb"] = "Villages and builders"; _v["eyebrow"] = "South of 50 · Villages and builders"
_v["h1"] = "What are the villages south of 50 in Folsom, and who built them?"
QUEUE["/south-of-50/"]["faqs"] += [f for f in map_faqs if f[0] in ("What are the boundaries of the Folsom Plan Area?", "Which exit do you take for Folsom Ranch?")]

# ================================================================ RESEARCH ADDED DEC 3 (evening)
_o = QUEUE["/south-of-50/"]
_big = blk('<h2 id="how-big">How big it will get</h2>' + stamp('City of Folsom figures, as reported by ABC10 in late 2023') +
 tiles([("11,461", "Homes the plan is approved for"), ("27,510", "People expected to live here when it is built out"), ("7,800", "Jobs expected at buildout"), ("43%", "Of the approved homes finished by Nov 1, 2026")]) +
 '<p>The city said in late 2023 that the area is approved for 11,461 homes and about 27,510 people. With 4,962 homes and apartments finished, it is a little under halfway there.</p>' +
 tl([("At first", False, "The plan as filed: 10,210 homes.", "The copy of the specific plan filed with the county boundary commission during the environmental review allotted 10,210 homes and a population of 24,335."),
     ("2023", True, "Approved for 11,461 homes.", "The city figure in late 2023, with about 27,510 residents and 7,800 jobs at buildout."),
     ("2024", False, "Room for up to 1,882 more.", "On Aug 27, 2024 the City Council raised allowed densities in targeted spots. The state filing says that allows the potential for 1,882 more homes in the Folsom Plan Area over 12 to 20 years, with 251,266 fewer square feet of non-residential space.")]) +
 f'<p class="note">These are three different records, not one running total. The 1,882 is a ceiling on what could be added, not homes that are planned or approved one by one. Sources: {a(S["pasp"], "Folsom Plan Area Specific Plan, LAFCO copy")}. {a(S["size2023"], "ABC10, quoting a city spokeswoman")}. {a(S["densitynod"], "State CEQA record, Aug 2024")}.</p>')
_k = '<section class="blk"><div class="wrap narrow">\n<h2 id="what-it-costs">'
assert _k in _o["sections"]; _o["sections"] = _o["sections"].replace(_k, _big + _k)
_o["faqs"] += pairs([("How many homes will Folsom Ranch have when it is finished?", "The City of Folsom said in late 2023 that the area south of Highway 50 is approved for 11,461 homes and about 27,510 residents. As of Nov 1, 2026, 4,962 homes and apartments were finished. A 2024 council action allows the potential for up to 1,882 more over 12 to 20 years.")])

_c = QUEUE["/south-of-50/whats-coming/"]
_c["sections"] += blk('<h2 id="also-coming">Also on the way</h2>' + stamp(f'Checked <time datetime="{TODAY}">{TODAY_TXT}</time>') +
 table("Smaller projects with a record behind them", ["What", "Stage", "Source"], [
  ("Highway 50 trail undercrossing at Placerville Road. Links the trails north and south of the freeway", "In design. Construction expected summer 2027, at about $2.2 million", a(S["undercross"], "CBS Sacramento, Dec 2025")),
  ("City corporation yard. A 36 acre site south of the Capital SouthEast Connector", "The City Council approved site planning on May 26, 2026. The city calls it a first step", a(S["corpyard"], "City of Folsom, June 2026")),
  ("Folsom Heights. 190 acres at the east edge, by the county line", "Under development. Planned for 530 homes and commercial units", a(S["eid"], "El Dorado Irrigation District"))], cls="s50stk")) + blk(
 '<h2 id="area-40">The land that has to wait: Aerojet Area 40</h2>'
 '<p>Not all of South of 50 is ready to build on. Area 40 is 75 acres northeast of White Rock Road and Prairie City Road, at the southwest corner of the area. Aerojet used it in the late 1960s and early 1970s, and the soil and groundwater there are contaminated with rocket fuel materials.</p>'
 '<p>The city says the land is closed to the public and that the public is not currently at risk. Cleanup is overseen by the U.S. EPA, the state Department of Toxic Substances Control and the regional water board. Soil was dug out in 2019 and 2020 and a groundwater barrier went in during 2020. As of July 2026 there was no final cleanup decision yet.</p>'
 f'<p class="note">This is at the far southwest corner. The homes built so far are on the east side of the area. Sources: {a(S["area40"], "City of Folsom, Aerojet Area 40")}. {a(S["area40wb"], "Central Valley Water Board, July 2026 update")}.</p>')
_c["faqs"] += pairs([("Is there contaminated land in the Folsom Plan Area?", "Yes, one area. Aerojet Area 40 is 75 acres at the southwest corner, northeast of White Rock Road and Prairie City Road. The soil and groundwater are contaminated with rocket fuel materials from Aerojet's use decades ago. The city says the public is not currently at risk. Cleanup is overseen by the EPA and state agencies, and no final cleanup decision was in place as of July 2026."),
 ("Is Dignity Health opening in Folsom Ranch?", "Yes. An Advanced Ambulatory Care Center is under construction at Alder Creek Parkway and McCarthy Way. The builder expects first patients in September 2027.")])

_p = QUEUE["/south-of-50/parks-and-trails/"]
_p["sections"] += blk('<h2 id="crossing-50">Crossing Highway 50 on a bike</h2>'
 '<p>Today the trails north and south of the freeway do not connect. The city plans an undercrossing beneath Highway 50 along Placerville Road to link them. A city project manager said it would let a rider go from the American River Bike Trail all the way to White Rock Road.</p>'
 '<p>The project is in design. Construction is expected to start in summer 2027, at an estimated $2.2 million, most of it from a state grant.</p>'
 f'<p class="note">By the end of 2023 the city counted eight miles of paved, separated trails built south of 50. Sources: {a(S["undercross"], "CBS Sacramento, Dec 16, 2025")}. {a(S["size2023"], "ABC10, late 2023")}.</p>')
_p["faqs"] += pairs([("Can you bike from Folsom Ranch to the American River trail?", "Not on a connected trail yet. The city plans an undercrossing beneath Highway 50 along Placerville Road to link the trails north and south of the freeway. Construction is expected to start in summer 2027.")])

_m = QUEUE["/south-of-50/measure-w/"]
_m["sections"] += blk('<h2 id="folsom-heights-water">One exception: Folsom Heights</h2>'
 '<p>A small part of the area gets its water from somewhere else. Folsom Heights is 190 acres at the east edge, by the county line. It has been in the El Dorado Irrigation District service area since the 1970s. The district says it will provide water and sewer there for 530 homes and commercial units, and those owners will get district bills, not City of Folsom water bills.</p>'
 f'<p class="s50src">Source: {a(S["eid"], "El Dorado Irrigation District, Folsom Heights")}.</p>')
_m["faqs"] += pairs([("Who provides water in Folsom Heights?", "The El Dorado Irrigation District, not the City of Folsom. Folsom Heights is 190 acres at the east edge of the area south of Highway 50, and the district says it will serve 530 homes and commercial units there.")])

_s = QUEUE["/south-of-50/shopping-and-dining/"]
_s["sections"] = _s["sections"].replace('<p class="s50src">Sources: ' + a(S["cap"], "ABC10"), '<p class="note">Habit Burger opened July 16, 2025, per the trade press. Starbucks was announced in 2023 as a 2,200 square foot store with a drive-thru. Starbucks and Chevron show as open on their current business listings, checked ' + TODAY_TXT + '. I found no opening date on file for either.</p><p class="s50src">Sources: ' + a(S["habit"], "Verdict Food Service, July 10, 2025") + '. ' + a(S["sbux"], "What Now Sacramento, Oct 2023") + '. ' + a(S["cap"], "ABC10"), 1)
assert "Habit Burger opened July 16, 2025" in _s["sections"]

# ---- research pass 2: town center, transit, plan totals
_c["sections"] += blk('<h2 id="town-center">The Town Center</h2>'
 '<p>The plan sets aside a Town Center that is not built yet. The specific plan describes it as a mixed-use core with homes, live and work studios, shops, restaurants, an urban park and a municipal center. It sits south of the main parkway and west of East Bidwell Street, which the plan still calls Scott Road.</p>'
 '<p>This is where the 2024 density change matters most. The city named the Town Center as a main target for the added housing.</p>'
 f'<p class="note">The plan gives the mixed-use land a target of 681 homes and 205,952 square feet of commercial space. Those are the figures in the plan on file, before the 2024 change. Sources: {a(S["pasp"], "Folsom Plan Area Specific Plan, LAFCO copy")}. {a(S["density"], "City of Folsom housing study page")}.</p>')
_c["faqs"] += pairs([("Is there a town center planned for Folsom Ranch?", "Yes. The Folsom Plan Area Specific Plan sets aside a mixed-use Town Center west of East Bidwell Street, with homes, shops, restaurants, an urban park and a municipal center. It is not built yet. In 2024 the City Council raised the allowed housing density there.")])
_r = QUEUE["/south-of-50/roads/"]
_r["sections"] += blk('<h2 id="transit-today">Transit today</h2>' + stamp(f'SacRT Folsom service page, read <time datetime="{TODAY}">{TODAY_TXT}</time>') +
 '<p>SacRT runs Folsom transit. Its Folsom page lists two bus routes. Route 10 runs between Historic Folsom and the Iron Point light rail station. Route 20 runs from Empire Ranch to Broadstone on school days. Neither is described as running south of Highway 50.</p>'
 '<p>The nearest light rail is the Gold Line at Iron Point station, north of the freeway. SacRT also lists an on-demand shuttle called SacRT Flex, but the page does not show its service area. Check with SacRT before counting on it.</p>'
 f'<p class="s50src">Source: {a(S["sacrt"], "SacRT, Folsom transit service")}.</p>')
_r["faqs"] = [f for f in _r["faqs"] if f[0] != "Is there public transit south of 50 in Folsom?"] + pairs([("Is there public transit south of 50 in Folsom?", "Not a fixed bus route that SacRT lists. Its Folsom page shows Route 10 and Route 20, and neither is described as running south of Highway 50. The nearest light rail is the Gold Line at Iron Point station. The plan for the area includes a transit corridor on Alder Creek Parkway for the future.")])
_p["sections"] += blk('<h2 id="the-plan-on-paper">The open space, to the acre</h2>'
 '<p>The specific plan on file puts natural open space at 1,053.1 acres, exactly 30.0 percent of the 3,510.4 acre plan. It lists about 121.7 acres of parks: two community parks of 44.5 and 26.1 acres, 47.6 acres of neighborhood parks and 3.5 acres of local parks.</p>'
 f'<p class="note">The city\'s current page says more than 130 acres of parks, so the park plan has grown since. Source: {a(S["pasp"], "Folsom Plan Area Specific Plan, LAFCO copy")}.</p>')

# ---- research pass 3: growth, next door, Regency, Fire Station 34, names
_big2 = blk('<h2 id="how-fast">How fast it has grown</h2>' +
 table("Homes over time, from three city counts", ["When", "Count", "Source"], [
  ("End of 2023", "About 2,650 homes occupied", a(S["size2023"], "ABC10")),
  ("Spring 2024", "About 3,048 homes occupied, or about 8,230 residents", a(S["update2024"], "ABC10, from a council update")),
  ("Nov 1, 2026", "4,962 homes and apartments finished", a(S["bldg"], "City building report"))], cls="s50stk") +
 '<p class="note">The first two rows count occupied homes. The last counts homes with a certificate of occupancy. They are close, but not the same measure.</p>')
assert _k in _o["sections"]; _o["sections"] = _o["sections"].replace(_k, _big2 + _k)
_c["sections"] += blk('<h2 id="next-door">Next door: the proposal south of White Rock Road</h2>'
 '<p>This one is not part of South of 50, but anyone buying near White Rock Road should know about it. In December 2023 the developer AKT and UC Davis Health filed plans for about 2,800 acres just south of White Rock Road, across Sacramento and El Dorado counties.</p>'
 '<p>The Sacramento Bee reported up to 4,000 homes in each county and a 200 acre medical campus led by UC Davis, aimed at older adults and people with disabilities. Company officials said it would take years.</p>'
 f'<p class="note">That is the filing as reported in December 2023. I found no newer public record of where it stands. Source: {a(S["akt"], "The Sacramento Bee, Dec 27, 2023")}.</p>')
_c["faqs"] += pairs([("What is planned south of White Rock Road in Folsom?", "In December 2023 the developer AKT and UC Davis Health filed plans for about 2,800 acres south of White Rock Road, with up to 8,000 homes across Sacramento and El Dorado counties and a 200 acre medical campus. It is separate from the Folsom Plan Area, and officials said it would take years.")])
_v["sections"] = _v["sections"].replace('The city report lists them by phase number, not by those names.</p>',
 'The city report lists them by phase number, not by those names.</p><p>Regency is gated and limited to residents 55 and older. Its 18,000 square foot clubhouse opened in July 2023 with indoor and outdoor pools, a fitness center, and bocce and pickleball courts. Source: ' + a(S["regency"], "Toll Brothers, July 2023") + '.</p>', 1)
assert "18,000 square foot clubhouse" in _v["sections"]
_wb = QUEUE["/south-of-50/whats-built/"]
_wb["sections"] += blk('<h2 id="fire-station-34">Fire Station 34</h2>'
 '<p>Fire Station 34 is at 3255 Westwood Drive. It is the city\'s sixth fire station and the first one south of the freeway. The city broke ground on June 29, 2023 and built it in about 15 months. It opened on Sept 26, 2024.</p>'
 f'<p class="s50src">Sources: {a(S["fs34abc"], "ABC10")}. {a(S["fs34"], "City of Folsom")}.</p>')
_h = QUEUE["/south-of-50/history/"]
_h["sections"] = _h["sections"].replace('<p class="s50src">Sources: ' + a(S["pasp"], "Folsom Plan Area Specific Plan, on file with Sacramento LAFCO"),
 '<p>One ranching name is still on the map. The city says the Russell name comes from a family that arrived in the Folsom area in the 1860s and built a large cattle operation. Source: ' + a(S["names"], "City of Folsom, Names About Town") + '.</p><p class="s50src">Sources: ' + a(S["pasp"], "Folsom Plan Area Specific Plan, on file with Sacramento LAFCO"), 1)
assert "One ranching name is still on the map" in _h["sections"]
_sc = QUEUE["/south-of-50/schools/"]
_sc["sections"] = _sc["sections"].replace("Two stories, about 71,000 square feet, planned for 764 students.", "Two stories, about 71,000 square feet, planned for 764 students. It opened for the 2024-25 school year with 530 enrolled.", 1)
assert "530 enrolled" in _sc["sections"]

# ---- research pass 4 (Dec 3, late)
_p = QUEUE["/south-of-50/parks-and-trails/"]
def _rep(d, old, new):
    assert old in d["sections"], old[:60]
    d["sections"] = d["sections"].replace(old, new, 1)
_rep(_p, 'Open. The first park south of 50', 'Open since December 2024. The first park south of 50')
_rep(_p, 'In design. The name went to the City Council Mar 10, 2026 and the master plan May 26, 2026', 'In design. The city lists construction from May 2027 and an opening in July 2028')
_rep(_p, 'Site being settled. Alternative sites went to the City Council in April 2026', 'Planned at 48 acres on the west edge. The site is tied to the Aerojet Area 40 cleanup, so the council approved two backup sites in April 2026')
_rep(_p, 'The project is in design. Construction is expected to start in summer 2027, at an estimated $2.2 million, most of it from a state grant.', 'The project is in design, with Wood Rodgers as the city\'s consultant. CBS Sacramento reported in December 2025 that construction was expected in summer 2027 at about $2.2 million. The city\'s own project page gives no construction date and says it depends on grant money.')
_n0 = repr(_p["faqs"]); assert "Construction is expected to start in summer 2027." in _n0
_p["faqs"] = eval(_n0.replace("Construction is expected to start in summer 2027.", "It is in design. The city says construction depends on grant money."))
_p["sections"] += blk('<h2 id="jackrabbit-hill-park">Next park: Jackrabbit Hill Park</h2>' + stamp(f'City project page, read <time datetime="{TODAY}">{TODAY_TXT}</time>') +
 '<p>The second park south of 50 is planned at Empire Ranch Road and Mangini Parkway, next to a future elementary school site. The city called it Neighborhood Park 1 until the council approved the name in March 2026.</p>'
 '<p>The name came from residents. The city got 131 suggestions, and ten of them had a rabbit in the name. Staff said black-tailed jackrabbits live on the site. The other finalists were Golden Vista Park, Hawk Ridge Park and Sanjivini Park.</p>' +
 table("Jackrabbit Hill Park on record", [], [
  ("Size", "10.75 acres on the city project page. Folsom Times reported nearly 12"),
  ("Design", "$450,130 contract with Wilson Design Studio, approved Oct 28, 2025"),
  ("Planned at design approval", "Lighted soccer field, lighted youth baseball field, playground, basketball court, group picnic area, restrooms and parking"),
  ("Construction estimate", "About $9.5 million, not yet funded as of Oct 2025"),
  ("City schedule", "Bids in early 2027. Construction May 2027 to April 2028. Opening July 2028")], cls="s50stk") +
 f'<p class="s50src">Sources: {a(S["projinfo"], "City of Folsom, current project information")}. {a(S["ft_np1"], "Folsom Times, Oct 29, 2025")}. {a(S["ft_jack"], "Folsom Times, Mar 12, 2026")}.</p>') + blk(
 '<h2 id="prospector-park">How Prospector Park got here</h2>'
 '<p>Prospector Park was Neighborhood Park 3 on the plan. The City Council approved the name in January 2022, after two public calls for names in fall 2021. The city says it honors the prospectors who came here in the Gold Rush.</p>'
 '<p>The council approved the park plan in October 2021. Bids came in March 2023, KYA Services built it, and the city says it opened in December 2024. It has a play area, a multi-use field, dog parks, and tennis, volleyball and basketball courts.</p>'
 f'<p class="s50src">Sources: City of Folsom park planning page, read Dec 3, 2026 and since taken down. {a("https://www.folsom.ca.us/Home/Components/FacilityDirectory/FacilityDirectory/128/375", "City of Folsom, Prospector Park")}. {a(S["projinfo"], "City of Folsom, current project information")}.</p>') + blk(
 '<h2 id="trails">Trails, one by one</h2>' + stamp(f'City project page and Folsom Times, read <time datetime="{TODAY}">{TODAY_TXT}</time>') +
 table("Trail projects south of 50 and the links to it", ["Trail", "What it is", "Status"], [
  ("Mangini Ranch trails", "About three miles of paved, separated trail. Public access at Prospector Park", "Open. Ribbon cutting was Oct 28, 2026"),
  ("Regency trails", "About three miles inside the Toll Brothers Regency area", "The city page called them paved and close to done, with a March 2026 opening listed. I found no record of the opening"),
  ("White Rock Road trail", "Two new segments along White Rock Road. One runs from Empire Ranch Road to Stonebriar Drive in El Dorado County", "City lists an opening in September 2027"),
  ("Folsom-Placerville Rail Trail on East Bidwell Street", "About 1.25 miles on the north side, from Iron Point Road to the Humbug-Willow Creek Trail", "City lists an opening in October 2027"),
  ("Highway 50 undercrossing", "The link under the freeway along Placerville Road", "In design. No construction date")], cls="s50stk") +
 f'<p class="note">The city page does not show when each entry was last updated, so dates here are the city\'s listed targets, not promises. Sources: {a(S["projinfo"], "City of Folsom, current project information")}. {a(S["ft_trails"], "Folsom Times, Nov 2, 2026")}.</p>'
 '<p>The Capital SouthEast Connector along White Rock Road also includes a parallel bike and walking trail. <a href="/south-of-50/roads/">See the roads page</a>.</p>')
_p["faqs"] += pairs([("When will Jackrabbit Hill Park open in Folsom?", "The City of Folsom lists an opening in July 2028, with construction from May 2027 to April 2028. The park is planned at Empire Ranch Road and Mangini Parkway, south of Highway 50."),
 ("Are the Mangini Ranch trails open?", "Yes. The city opened about three miles of paved trail in Mangini Ranch with a ribbon cutting on Oct 28, 2026. Public access is at Prospector Park, 4578 Sparrow Drive."),
 ("When did Prospector Park open?", "The City of Folsom says Prospector Park opened in December 2024. It is 11.8 acres on Mangini Parkway, next to Mangini Ranch Elementary.")])

_c = QUEUE["/south-of-50/whats-coming/"]
_rep(_c, 'The City Council heard it June 23, 2026. The city filed its notice of exemption the next day', 'The City Council approved it 4 to 1 on June 23, 2026. The map sets aside a 10 acre park, a 10 acre elementary school site and a 2.1 acre fire station site')
_rep(_c, 'Construction expected summer 2027, at about $2.2 million', 'CBS reported construction for summer 2027 at about $2.2 million. The city page gives no date')
_c["faqs"] += pairs([("Did Folsom approve the Toll Brothers Alder Creek project?", "Yes. The Folsom City Council approved it 4 to 1 on June 23, 2026. It has 1,424 home lots in 18 villages on about 464 acres, with sites for a park, an elementary school and a fire station."),
 ("Is an ice rink planned in Folsom Ranch?", "One has been proposed. In May 2025 The Mettle Shop applied for the Folsom Ranch Sports Complex, with a 3,000 seat arena and three ice sheets on nearly 21 acres. I found no approval on record as of December 2026.")])

_s = QUEUE["/south-of-50/shopping-and-dining/"]
_rep(_s, '<p>This is the first supermarket south of 50. The center is at', '<p>Folsom Times called the Safeway the first major grocery store in Folsom Ranch. The center is at')
_rep(_s, 'SAFE Credit Union, BMO and Pacific Dental Services. None are open yet.</p>', 'SAFE Credit Union, BMO and Pacific Dental Services. None are open yet.</p>'
 '<p>The center is 95,000 square feet, with 389 parking spaces, four drive-thru pads and fast chargers for electric cars. Folsom Times reported on Nov 4, 2026 that the walls are going up. It said the first tenants are expected in the first half of 2027, with SAFE Credit Union in spring 2027. Connect CRE reported a fall 2027 opening for the center in May. I found no date from Safeway itself.</p>'
 f'<p class="s50src">Sources: {a(S["ft_walls"], "Folsom Times, Nov 4, 2026")}. {a(S["ft_safeway"], "Folsom Times, Oct 31, 2025")}.</p>')

_h = QUEUE["/south-of-50/history/"]
_h["sections"] += blk('<h2 id="moving-the-dirt">Before the first house: moving the dirt</h2>'
 '<p>Homes could not start until the ground, roads and pipes were in. The contractor Goodfellow Bros. says its first phase here was an $84 million job for Mangini Improvement Company, finished in 2018.</p>' +
 tiles([("2.6M", "Cubic yards of earth moved"), ("832", "House pads graded"), ("3+", "Miles of 24 inch sewer line"), ("2", "Bridges built")]) +
 '<p>The company says the sewer main was bored under Highway 50.</p>'
 f'<p class="s50src">Source: {a(S["gfb"], "Goodfellow Bros., Folsom Ranch project page")}. These are the contractor\'s own figures.</p>') + blk(
 '<h2 id="openings">Openings, and what builders asked at the time</h2>' +
 table("Builder openings on record", ["When", "What opened", "Starting price the builder gave then"], [
  ("Sept 2018", "Azure and Dakota by Taylor Morrison. 1,784 to 3,063 square feet", "From the high $400,000s"),
  ("Early 2020, planned", "Russell Ranch, first three neighborhoods. Silver Crest, 108 homes. Iron Ridge, 95. Steel Canyon, 114", "Price not given"),
  ("July 2023", "Regency clubhouse, 18,000 square feet", "Not a home opening"),
  ("Sept 9, 2023", "Preserve at Folsom Ranch by Toll Brothers opens for sale", "Price not given"),
  ("Mar 2024", "Esquire at Folsom Ranch by KB Home, at Blacktail Way and Fallon Drive", "From the mid $600,000s"),
  ("Apr 6, 2024", "Preserve model homes. Oak Trails and Heritage Trails", "From the $900,000s and from $1 million")], cls="s50stk") +
 '<p>The New Home Company was the master developer of Russell Ranch. It planned about 1,025 homes there, with nearly 10 miles of trails and a private clubhouse.</p>'
 f'<p class="note">These are builder announcements from the dates shown. They are not today\'s prices and they are not sale prices. Sources: {a(S["tmblog"], "Taylor Morrison")}. {a(S["nwhm"], "Builder")}. {a(S["regency"], "Toll Brothers, July 2023")}. {a(S["tollpres"], "Toll Brothers, Sept 2023")}. {a(S["kbesq"], "KB Home, Mar 2024")}. {a(S["tollmodels"], "Toll Brothers, Apr 2024")}.</p>')
_h["faqs"] += pairs([("Who was the master developer of Russell Ranch in Folsom?", "The New Home Company. It planned about 1,025 homes at Russell Ranch. The first three neighborhoods were Silver Crest, Iron Ridge by Anthem United and Steel Canyon by Meritage Homes.")])

_sc = QUEUE["/south-of-50/schools/"]
_sc["sections"] += blk('<h2 id="granite-springs">One more school site: Granite Springs Elementary</h2>'
 f'<p>The Toll Brothers Alder Creek map, approved in June 2026, sets aside a 10 acre elementary school site on the west side. Folsom Times reported that the school district calls it Granite Springs Elementary. I found no opening date. Source: {a(S["ft_alder"], "Folsom Times, June 24, 2026")}.</p>')
# ---- pass 5: what changed lately, on the overview
_o = QUEUE["/south-of-50/"]
_latest = blk('<h2 id="latest">What changed in 2026</h2>' + stamp(f'Checked <time datetime="{TODAY}">{TODAY_TXT}</time>') +
 tl([('<span style="font-size:15px">Nov&nbsp;4</span>', True, "Walls are up at Alder Creek Marketplace.", 'Safeway anchors it. First tenants are expected in 2027. <a href="/south-of-50/shopping-and-dining/#alder-creek-marketplace">Shopping</a>'),
     ('<span style="font-size:15px">Nov&nbsp;1</span>', False, "4,962 homes and apartments finished.", 'Another 227 are under construction. <a href="/south-of-50/whats-built/">What\'s built</a>'),
     ('<span style="font-size:15px">Oct&nbsp;28</span>', False, "Mangini Ranch trails open.", 'About three miles of paved trail. <a href="/south-of-50/parks-and-trails/#trails">Parks and trails</a>'),
     ('<span style="font-size:15px">Jun&nbsp;23</span>', False, "Toll Brothers at Alder Creek approved.", 'The City Council voted 4 to 1 for 1,424 home lots. <a href="/south-of-50/whats-coming/">What\'s coming</a>'),
     ('<span style="font-size:15px">May&nbsp;26</span>', False, "City corporation yard site moves ahead.", 'A 36 acre site south of the Connector. <a href="/south-of-50/whats-coming/#also-coming">What\'s coming</a>'),
     ('<span style="font-size:15px">Mar&nbsp;10</span>', False, "Jackrabbit Hill Park gets its name.", 'The second park. The city targets July 2028. <a href="/south-of-50/parks-and-trails/#jackrabbit-hill-park">Parks and trails</a>')]) +
 f'<p class="s50src">Sources: {a(S["ft_walls"], "Folsom Times")}. {a(S["bldg"], "City building report")}. {a(S["ft_trails"], "Folsom Times")}. {a(S["ft_alder"], "Folsom Times")}. {a(S["corpyard"], "City of Folsom")}. {a(S["ft_jack"], "Folsom Times")}.</p>')
_kk = '<section class="blk"><div class="wrap narrow">\n<h2 id="how-fast">'
assert _kk in _o["sections"]; _o["sections"] = _o["sections"].replace(_kk, _latest + _kk)
# ---- villages: what is approved but not yet in the building report
_v = QUEUE["/south-of-50/villages/"]
_v["sections"] += blk('<h2 id="villages-on-the-way">Villages on the way</h2>' + stamp(f'Checked <time datetime="{TODAY}">{TODAY_TXT}</time>') +
 '<p>These are approved or filed, but not yet in the city building report. They are not in the counts above.</p>' +
 table("Approved or filed, not yet building", ["Where", "Who", "Homes", "Last step on record"], [
  ("Toll Brothers at Alder Creek. 18 villages on about 464 acres, on both sides of Oak Avenue Parkway", "Toll Brothers", "1,424 lots", "City Council approved it 4 to 1 on June 23, 2026"),
  ("Folsom Heights, Villages 4 to 8. East of Empire Ranch Road", "Elliott Homes, applicant", "273 homes", "Planning Commission approved the design, reported Apr 29, 2026"),
  ("Toll Brothers at Folsom Ranch, Phase 1A. South of Mangini Parkway, west of East Bidwell Street", "Toll Brothers", "49 lots", "Final map approved in March 2026"),
  ("Alder Creek Apartments", "Spanos", "265 apartments", "Mapped. No permits as of Nov 1, 2026")], cls="s50stk") +
 '<p>Alder Creek alone is bigger than every community but Mangini Ranch. If Elliott Homes builds at Folsom Heights, it would be a new builder name south of 50.</p>'
 f'<p class="s50src">Sources: {a(S["ft_alder"], "Folsom Times, June 24, 2026")}. {a(S["ft_heights"], "Folsom Times, Apr 29, 2026")}. {a(S["ft_49"], "Folsom Times, Mar 12, 2026")}. {a(S["bldg"], "City building report")}. <a href="/south-of-50/whats-coming/#homes">See everything that is coming</a>.</p>')
_rv = 'The city report lists them by phase number, not by those names.</p>'
assert _rv in _v["sections"]
_v["faqs"] += pairs([("How many more homes are approved in Folsom Ranch?", "The largest approval is Toll Brothers at Alder Creek, with 1,424 home lots in 18 villages, approved by the Folsom City Council on June 23, 2026. Folsom Heights Villages 4 to 8 adds 273 homes. Neither is in the city building report yet.")])
# ---- resale figures already published on the four neighborhood pages (MetroList, 12 months to Oct 31, 2026)
SOLD = [("Regency at Folsom Ranch", "/regency-folsom-ranch/", "46", "$736,950", "46 of 46", "$286 a month", "$13,782"),
        ("Russell Ranch", "/russell-ranch/", "32", "$987,500", "13 of 32", "$195 a month", "$17,054"),
        ("Mangini Ranch", "/mangini-ranch/", "16", "$767,500", "4 of 16", "Few sales had one", "$12,479"),
        ("White Rock Springs Ranch", "/white-rock-springs-ranch/", "11", "$922,000", "3 of 11", "$120 a month", "$16,775")]
def sold_block(hid, h2):
    return blk(f'<h2 id="{hid}">{h2}</h2>' + stamp('MetroList sales, Nov 1, 2025 to Oct 31, 2026') +
     tiles([("105", "Resales on MetroList in four neighborhoods, in 12 months"), ("$736,950", "Lowest neighborhood median, Regency"), ("$987,500", "Highest neighborhood median, Russell Ranch"), ("63%", "Of those sales were single-story, 66 of 105")]) +
     table("Single-family resales by neighborhood", ["Neighborhood", "Sales", "Median price", "Single-story", "HOA dues, median", "Tax, districts and dues at the median price"],
      [(f'<a href="{u}">{n}</a>', s + " sales", "Median " + m, ss + " single-story", ("HOA dues " + hoa) if hoa[0] == "$" else "HOA dues: few sales had one", yr + (" a year in tax, districts and dues" if hoa[0] == "$" else " a year in tax and districts")) for n, u, s, m, ss, hoa, yr in SOLD], cls="s50stk") +
     '<p>Regency is the 55 and over community, and every sale there was a single-story home. Russell Ranch had the highest median. Mangini Ranch had the lowest yearly cost, because few of its sales carried HOA dues.</p>'
     '<p class="note">These are sales on MetroList only. A new home bought straight from a builder often never goes on MetroList, so new-home sales are mostly not counted. Neighborhoods are matched from the MetroList subdivision field and assessor map pages, so treat each line as close, not exact. The yearly figure uses one real 2026-27 county tax bill per neighborhood. <a href="/method/">See the method</a>. Source: MetroList, compiled by Scott Kirk. Deemed reliable but not guaranteed.</p>')
assert 16+32+46+11 == 105 and round((46+13+4+3)/105*100) == 63
QUEUE["/south-of-50/"]["sections"] += sold_block("what-sold", "What sold south of 50")
QUEUE["/south-of-50/villages/"]["sections"] += sold_block("what-sold", "What sold, by neighborhood")
_sq = [("What is the median home price in Folsom Ranch?", "It depends on the neighborhood. On MetroList resales from Nov 1, 2025 to Oct 31, 2026, the median was $736,950 in Regency at Folsom Ranch, $767,500 in Mangini Ranch, $922,000 in White Rock Springs Ranch and $987,500 in Russell Ranch. New homes sold directly by builders are mostly not in those figures."),
       ("How many homes sold south of 50 in Folsom last year?", "MetroList shows 105 single-family resales in four neighborhoods from Nov 1, 2025 to Oct 31, 2026: 46 in Regency at Folsom Ranch, 32 in Russell Ranch, 16 in Mangini Ranch and 11 in White Rock Springs Ranch. Builder-direct sales of new homes are mostly not on MetroList.")]
QUEUE["/south-of-50/"]["faqs"] += pairs(_sq)
QUEUE["/south-of-50/villages/"]["faqs"] += pairs(_sq[:1])
# ---- aerial photo (USDA NAIP via USGS The National Map, acquired June 21, 2022, public domain)
S["naip"] = "https://www.usgs.gov/centers/eros/science/usgs-eros-archive-aerial-photography-national-agriculture-imagery-program-naip"
def aerial(cap):
    return ('<figure class="s50mapfig"><img src="/south-of-50/south-of-50-aerial-2024.jpg" width="1600" height="1280" loading="lazy" '
            'alt="Aerial photo of Folsom south of Highway 50, taken June 14, 2024. Highway 50 runs across the upper part of the picture. '
            'East Bidwell Street runs north to south through the middle. Streets and homes fill most of the land east of it and spread west of it. '
            'Open grass and oak woodland remain on the west side.">'
            f'<figcaption>{cap} Photo: USDA National Agriculture Imagery Program, June 14, 2024, from the '
            f'{a(S["naip"], "U.S. Geological Survey")}. Public domain.</figcaption></figure>')
def add_aerial(path, hid, cap):
    d = QUEUE[path]; s = d["sections"]
    a0 = s.index(f'<h2 id="{hid}">'); j = s.index('</section>', a0); k = s.rindex('</div>', a0, j)
    d["sections"] = s[:k] + aerial(cap) + s[k:]
add_aerial("/south-of-50/", "how-fast", 'South of 50 from the air in June 2024.')
add_aerial("/south-of-50/history/", "the-firsts-since-then", 'Six years after the first family moved in. Highway 50 runs across the top and East Bidwell Street down the middle.')
def city_photo(path, hid, fn, w, h, alt, cap, src):
    d = QUEUE[path]; s = d["sections"]
    a0 = s.index(f'<h2 id="{hid}">'); j = s.index('</section>', a0); k = s.rindex('</div>', a0, j)
    fig = (f'<figure class="s50mapfig"><img src="/south-of-50/{fn}" width="{w}" height="{h}" loading="lazy" alt="{alt}">'
           f'<figcaption>{cap} Photo: {a(src, "City of Folsom")}.</figcaption></figure>')
    d["sections"] = s[:k] + fig + s[k:]
city_photo("/south-of-50/whats-built/", "fire-station-34", "fire-station-34-city-of-folsom.jpg", 1200, 800,
           "Fire Station 34 in Folsom. A one-story red building with stone at the base, three glass engine bay doors and the number 34 on the wall. A sign out front reads 3255 Westwood Drive.",
           "Fire Station 34 at 3255 Westwood Drive.", "https://www.folsom.ca.us/Home/Components/FacilityDirectory/FacilityDirectory/126/312")
city_photo("/south-of-50/parks-and-trails/", "prospector-park", "prospector-park-city-of-folsom.jpg", 1100, 612,
           "Prospector Park in Folsom seen from above. A playground with climbing nets and an orange shade sail sits in front. Behind it are a picnic pavilion, a lawn and a basketball court.",
           "Prospector Park from above. The playground is in front, with the picnic pavilion, lawn and basketball court behind it.", "https://www.folsom.ca.us/Home/Components/FacilityDirectory/FacilityDirectory/128/375")
def cc_photo(path, hid, fn, w, h, alt, cap, page_url, edit="Resized"):
    d = QUEUE[path]; s = d["sections"]
    a0 = s.index(f'<h2 id="{hid}">'); j = s.index('</section>', a0); k = s.rindex('</div>', a0, j)
    fig = (f'<figure class="s50mapfig"><img src="/south-of-50/{fn}" width="{w}" height="{h}" loading="lazy" alt="{alt}">'
           f'<figcaption>{cap} Photo: {a(page_url, "UncleVinny, Wikimedia Commons")}, '
           f'{a("https://creativecommons.org/licenses/by/3.0/", "CC BY 3.0")}. {edit}.</figcaption></figure>')
    d["sections"] = s[:k] + fig + s[k:]
cc_photo("/south-of-50/history/", "before-the-plan", "prairie-city-landmark-plaque.jpg", 1100, 828,
         "Bronze state landmark plaque titled Prairie City. It says the mining town reached the height of its prosperity in July 1853, with fifteen stores and ten boarding houses and hotels.",
         "The Prairie City state landmark plaque, photographed May 18, 2010.", "https://commons.wikimedia.org/wiki/File:Prairie_City_Marker,_Folsom,_CA_-_panoramio_(1).jpg")
cc_photo("/south-of-50/roads/", "white-rock-road", "white-rock-road-2012.jpg", 1200, 630,
         "White Rock Road in 2012. A two-lane country road with a wire fence, open grassland on both sides and power lines along the right.",
         "White Rock Road near Prairie City Road on May 17, 2012. It was two lanes through open grass.", "https://commons.wikimedia.org/wiki/File:White_Rock_Road_south_of_Folsom,_CA_-_panoramio_(1).jpg", edit="Cropped and resized")
# ================================================================ SELLING, MELLO-ROOS END DATES, 55 AND OVER, GLOSSARY (added Dec 8, 2026)
SUBNAV.append(("/south-of-50/selling/", "Selling"))
_G_EXPIRED = "https://scott-kirk.wrspg.com/blog/My+Folsom+listing+expired.+What+now%3F"
_G_RELIST = "https://scott-kirk.wrspg.com/blog/My+Folsom+house+didn%27t+sell.+Who+should+I+hire+to+relist+it%3F"
_G_P19 = "https://scott-kirk.wrspg.com/blog/Selling+your+El+Dorado+Hills+home+at+55+or+older%3F+How+Prop+19+lets+you+keep+your+property+tax+base"
_BOE19 = "https://www.boe.ca.gov/prop19/"
_MR_STAMP = stamp('City of Folsom bond documents and 2026-27 county tax bills, read <time datetime="2026-11-04">Nov 4, 2026</time>')
_BILLS = [("Regency at Folsom Ranch", "CFD 18, CFD 17 and CFD 23 Improvement Area 3", "$1,565.08"), ("Russell Ranch", "CFD 20, CFD 18 and CFD 17", "$2,941.60"),
          ("Mangini Ranch", "CFD 23 Improvement Area 2, CFD 18 and CFD 17", "$3,330.36"), ("White Rock Springs Ranch", "CFD 21, CFD 18 and CFD 17", "$4,344.10")]
def _bills_table():
    return table("Mello-Roos and district charges on one real 2026-27 bill per neighborhood", ["Neighborhood", "Districts on the bill", "Total for the year"],
                 [(n, "Pays " + d, t + " a year") for n, d, t in _BILLS], cls="s50stk")

# ---- selling
sell_sections = (
 sold_block("what-sold", "What resold in the last 12 months") +
 blk('<h2 id="new-next-door">You are selling next to new homes</h2>' + stamp('City of Folsom building report as of <time datetime="2026-11-01">Nov 1, 2026</time>') +
  tiles([("13", "Homebuilders with for-sale homes south of 50"), ("227", "Homes and apartments under construction"), ("4,962", "Already finished"), ("11,461", "Homes the plan is approved for")]) +
  '<p>North of Highway 50, a resale mostly competes with other resales. South of 50, a buyer can also walk into a sales office and order a new home. That will be true for years. The area is a little under halfway built.</p>'
  '<p>A builder can change a price or its terms any week. Before you set your price, look at what the builder nearest you is asking today for a home your size. Then look at what resold in your own neighborhood. Both numbers matter.</p>'
  '<p>A resale has things a new home does not. The yard is in. The window coverings are up. The buyer can move in when escrow closes and does not wait on construction. Put those in the listing.</p>'
  f'<p><a class="fs" href="/south-of-50/villages/">See every village and builder &rarr;</a> <a class="fs" href="/south-of-50/whats-coming/">See what is coming &rarr;</a></p>'
  f'<p class="s50src">Source: {a(S["bldg"], "City of Folsom, 10-2026 Building Activity report")}. The 11,461 figure is the city\'s, as reported by ABC10 in late 2023.</p>') +
 blk('<h2 id="mello-roos">Have the Mello-Roos answer ready</h2>' + _MR_STAMP +
  '<p>Every home south of 50 pays Mello-Roos. Buyers ask about it early, and many compare the monthly cost, not just the price. A seller who can show the real bill takes the guessing out of it.</p>' +
  _bills_table() +
  '<p>These are sample bills, one home in each neighborhood. Mello-Roos is set by home size and type, so your own bill can be higher or lower. Pull your 2026-27 county tax bill and have the district lines ready to hand to a buyer.</p>'
  '<p><a class="fs" href="/south-of-50/#cost-calculator">Run the cost calculator &rarr;</a> <a class="fs" href="/south-of-50/mello-roos-end/">See when each district ends &rarr;</a></p>'
  '<p class="note">Consult your CPA for your own situation. <a href="/mello-roos/">Every district and its documents are on the Mello-Roos page</a>.</p>') +
 blk('<h2 id="before-you-list">Five things to do before you list</h2>' +
  steps([(1, "Pull your tax bill", "Know your Mello-Roos, your base tax and your HOA dues as one yearly number."),
         (2, "Get the resales on your street", "Not the city. Your neighborhood, last 12 months, homes your size."),
         (3, "Check the builder nearest you", "See what a new home your size is listed for today, and when it would be ready."),
         (4, "List what is already done", "Yard, window coverings, solar, flooring. A new-home buyer pays extra for each."),
         (5, "Know what is opening", "The first supermarket is planned for 2027. A buyer will ask what is close by.")]) +
  '<p class="note">These are steps, not promises about price or timing. Every sale is different.</p>') +
 blk('<h2 id="didnt-sell">If it was listed and did not sell</h2>'
  '<p>It happens here too. Two guides on my blog walk through it, with Folsom numbers from MetroList.</p>'
  f'<ul class="qlinks"><li>{a(_G_EXPIRED, "My Folsom listing expired. What now?")}</li><li>{a(_G_RELIST, "My Folsom house did not sell. Who should I hire to relist it?")}</li></ul>'
  f'<p>If you are 55 or older and thinking about a smaller home, Prop 19 may let you take your property tax base with you. {a(_G_P19, "Here is how that works")}.</p>'))
sell_faqs = pairs([
 ("How many homes resold south of 50 in Folsom in the last year?", "MetroList shows 105 single-family resales in four neighborhoods from Nov 1, 2025 to Oct 31, 2026: 46 in Regency at Folsom Ranch, 32 in Russell Ranch, 16 in Mangini Ranch and 11 in White Rock Springs Ranch. New homes sold directly by builders are mostly not on MetroList."),
 ("Am I competing with builders if I sell my Folsom Ranch home?", "Yes. The city listed 13 homebuilders with for-sale homes south of Highway 50 and 227 homes and apartments under construction as of Nov 1, 2026. A buyer looking at your home can also order a new one nearby."),
 ("How much is Mello-Roos on a home south of 50?", "On four sample 2026-27 county tax bills, Mello-Roos and district charges ran from $1,565.08 a year in Regency at Folsom Ranch to $4,344.10 a year in White Rock Springs Ranch. The amount is set by home size and type, so each home differs.")])
page("/south-of-50/selling/",
 "Selling a Home South of 50 in Folsom: What Is Different Here",
 "What a seller south of Highway 50 in Folsom faces: 13 builders selling new homes nearby, Mello-Roos on every bill, and 105 resales in 12 months, by neighborhood.",
 "Selling", "South of 50 · Selling", "What is different about selling a home south of 50?",
 "<strong>Three things. A builder is selling new homes near you, every buyer asks about Mello-Roos, and there are still few resales to compare to.</strong> 105 homes resold south of 50 in the 12 months through Oct 31, 2026. On Nov 1, 2026 the city listed 13 builders with new homes for sale.",
 ["<strong>Resales:</strong> 105 in four neighborhoods, medians from $736,950 to $987,500.",
  "<strong>New homes:</strong> 13 builders, 227 homes and apartments under construction on Nov 1, 2026.",
  "<strong>Mello-Roos:</strong> $1,565 to $4,344 a year on four sample bills."],
 '<h2 id="at-a-glance">Selling south of 50 at a glance</h2>' + stamp('MetroList sales, Nov 1, 2025 to Oct 31, 2026') +
 table("Resales by neighborhood", [], [("Regency at Folsom Ranch", "46 sales, median $736,950"), ("Russell Ranch", "32 sales, median $987,500"), ("Mangini Ranch", "16 sales, median $767,500"), ("White Rock Springs Ranch", "11 sales, median $922,000")]) +
 '<p class="note">MetroList resales only. Builder-direct sales are mostly not counted.</p>',
 sell_sections, sell_faqs, "Thinking about selling south of 50?",
 "Send me your address. I'll pull your tax bill, the resales in your neighborhood and what the builders near you are asking, and send it back on one page. No charge.",
 btn1=("#contact", "Ask Scott about your home"), btn2=("#what-sold", "See what resold"))

# ---- when Mello-Roos ends
_MR_ROWS = [
 ("CFD 18, Folsom Plan Area Area-Wide", "All of Folsom Ranch", "Bonds end by Sept 1, 2059"),
 ("CFD 17, Willow Hill Pipeline", "Nearly all of Folsom Ranch", "No end date in the documents found"),
 ("CFD 19, Mangini Ranch", "Mangini Ranch Phase 1", "No end date in the documents found"),
 ("CFD 20, Russell Ranch", "Lennar's Russell Ranch villages", "No end date in the documents found"),
 ("CFD 20-1, Russell Ranch 2", "118 attached homes", "Tax runs through 2064-65"),
 ("CFD 21, White Rock Springs Ranch", "White Rock Springs Ranch", "Bonds end by Sept 1, 2050"),
 ("CFD 22, Folsom Heights", "Folsom Heights", "Not levied yet as of June 30, 2025. No end date found"),
 ("CFD 23, Improvement Area 1", "Part of Mangini Ranch Phase 2", "Bonds end by Sept 1, 2052"),
 ("CFD 23, Improvement Area 2", "Part of Mangini Ranch", "No end date in the documents found"),
 ("CFD 23, Improvement Area 3", "Regency at Folsom Ranch area", "No end date in the documents found"),
 ("CFD 23, Improvement Area 4", "Taylor Morrison homes", "Bonds end by Sept 1, 2055"),
 ("CFD 23, Improvement Area 7", "Toll Brothers Oak Trails and Heritage Trails", "Bonds end by Sept 1, 2056"),
 ("CFD 24, Alder Creek West, proposed", "Between Highway 50, Prairie City Road and White Rock Road", "Facilities tax proposed through 2085-86")]
mre_sections = (
 blk('<h2 id="by-district">The end dates on file, district by district</h2>' + _MR_STAMP +
  '<p>Mello-Roos is not one tax. It is a set of districts, and most homes south of 50 pay two or three of them. Each district has its own bonds and its own end date.</p>' +
  table("What the city's documents say about each district", ["District", "Covers", "What the documents say"], [(d, "Covers " + w[0].lower() + w[1:] if not w[0].isdigit() else "Covers " + w, e) for d, w, e in _MR_ROWS], cls="s50stk") +
  '<p class="note">"No end date in the documents found" means I read the documents listed on the <a href="/mello-roos/">Mello-Roos page</a> and did not find one. It does not mean the tax never ends. The page links each document and the page number.</p>') +
 blk('<h2 id="not-the-whole-answer">Why the bond date is not the whole answer</h2>'
  '<p>Three things to know before you count on a bond date.</p>' +
  steps([(1, "Some districts have a services tax", "CFD 18 and the CFD 23 improvement areas charge for upkeep and services apart from the bonds. The documents found give no end date for that piece."),
         (2, "The tax rises each year", "The facilities tax goes up 2% a year in CFD 18, CFD 20, CFD 21 and CFD 23. Services taxes rise with inflation."),
         (3, "The dates can change", "They come from the documents on file on Nov 4, 2026. Read the newest bond document for your district before you count on a date.")]) +
  '<p class="note">Consult your CPA for your own situation.</p>') +
 blk('<h2 id="your-districts">How to find your own districts</h2>' + _bills_table() +
  '<p>Your county tax bill lists each district on its own line, under direct levies. Match the names on your bill to the table above. If your neighborhood is not one of the four here, send me the address and I will read the bill for you.</p>'
  '<p><a class="fs" href="/mello-roos/">See every Folsom district and its documents &rarr;</a></p>'))
mre_faqs = pairs([
 ("When does Mello-Roos end in Folsom Ranch?", "It depends on the district. On the bond documents read Nov 4, 2026, the area-wide district, CFD 18, has bonds that end by Sept 1, 2059. CFD 21 in White Rock Springs Ranch ends by Sept 1, 2050. CFD 23 improvement areas 1, 4 and 7 end by 2052, 2055 and 2056. Several districts have no end date in the documents found. Consult your CPA for your own situation."),
 ("Does Mello-Roos go up every year south of 50?", "Yes, in most districts. The facilities tax rises 2% a year in CFD 18, CFD 20, CFD 21 and CFD 23, and services taxes rise with inflation, according to the city's bond documents."),
 ("How many Mello-Roos districts does one Folsom Ranch home pay?", "Usually two or three. On four sample 2026-27 bills, each home paid CFD 18 and CFD 17, plus one more district for its own neighborhood.")])
page("/south-of-50/mello-roos-end/",
 "When Does Mello-Roos End South of 50 in Folsom? District by District",
 "The bond end dates on file for each Mello-Roos district south of Highway 50 in Folsom, from 2050 to 2059, and why the bill does not simply stop on that date.",
 "When Mello-Roos ends", "South of 50 · Mello-Roos", "When does Mello-Roos end south of 50?",
 "<strong>Not soon. The bond end dates on file run from 2050 to 2059, and part of the tax is not tied to the bonds.</strong> The answer depends on which districts your home is in. Most homes south of 50 pay two or three.",
 ["<strong>Area-wide district, CFD 18:</strong> bonds end by Sept 1, 2059.",
  "<strong>Earliest date on file:</strong> Sept 1, 2050, for CFD 21 in White Rock Springs Ranch.",
  "<strong>Yearly increase:</strong> 2% on the facilities tax in most districts."],
 '<h2 id="at-a-glance">Bond end dates at a glance</h2>' + _MR_STAMP +
 table("Districts with a date on file", [], [("CFD 21", "By Sept 1, 2050"), ("CFD 23, Area 1", "By Sept 1, 2052"), ("CFD 23, Area 4", "By Sept 1, 2055"), ("CFD 23, Area 7", "By Sept 1, 2056"), ("CFD 18, area-wide", "By Sept 1, 2059")]) +
 '<p class="note">From City of Folsom bond documents. <a href="/mello-roos/">Each document is linked on the Mello-Roos page</a>.</p>',
 mre_sections, mre_faqs, CTA_H2, CTA_P, btn2=("#by-district", "See every district"))

# ---- 55 and over
r55_sections = (
 blk('<h2 id="the-numbers">Regency at Folsom Ranch by the numbers</h2>' + stamp('MetroList sales, Nov 1, 2025 to Oct 31, 2026. County tax bill read Nov 4, 2026') +
  tiles([("46", "Resales in 12 months"), ("$736,950", "Median resale price"), ("46 of 46", "Were single-story"), ("$286", "Median HOA dues a month")]) +
  '<p>Regency is by Toll Brothers. It is marketed as a 55 and over active-adult community with single-story designs. Of the four South of 50 neighborhoods with resales, it had the most sales and the lowest median price.</p>'
  f'<p>The sales office is at 3561 Olive Orchard Drive. {a("https://www.tollbrothers.com/luxury-homes-for-sale/California/Regency-at-Folsom-Ranch", "See the community on Toll Brothers\' site")}.</p>'
  '<p class="note">MetroList reports the dues, not what they cover. Ask the homeowners association for its current budget and rules, including the age rules, before you buy.</p>') +
 blk('<h2 id="the-bill">What it costs to own</h2>' + stamp('2026-27 county tax bill, read <time datetime="2026-11-04">Nov 4, 2026</time>') +
  table("District charges on one real 2026-27 bill, a home on Meadow Crest Drive", ["Line on the bill", "Amount"],
   [("CFD 18, Folsom Plan Area Area-Wide", "$854.58"), ("CFD 23, Improvement Area 3", "$657.36"), ("CFD 17, Willow Hill Pipeline", "$51.64"), ("SAFCA flood", "$1.50"), ("Total", "$1,565.08")], numcols=(1,)) +
  '<p>That $1,565 was the lowest of the four sample bills south of 50. Add the base tax of 1.1921% of the price and HOA dues of $286 a month, and the yearly total at the median price comes to about $13,782, or $1,148 a month.</p>'
  '<p><a class="fs" href="/regency-folsom-ranch/">See the Regency bill, line by line &rarr;</a> <a class="fs" href="/south-of-50/#cost-calculator">Run the cost calculator &rarr;</a></p>'
  '<p class="note">One sample bill. Mello-Roos is set by home size and type. Consult your CPA for your own situation.</p>') +
 blk('<h2 id="prop-19">Bringing your tax base with you</h2>'
  f'<p>If you are 55 or older and sell your primary home, Prop 19 lets you move its property tax base to a new primary home anywhere in California. The {a(_BOE19, "Board of Equalization")} sets out the rules: you buy within two years of the sale, and you can do it up to three times.</p>'
  '<p>If the new home costs more than the one you sold, the difference is added to your tax base. Mello-Roos and HOA dues are separate and are not reduced by Prop 19.</p>'
  f'<p>{a(_G_P19, "My guide walks through an example, with the price limits and the form to file")}.</p>'
  '<p class="note">Consult your CPA for your own situation.</p>'))
r55_faqs = pairs([
 ("Is there a 55+ community in Folsom Ranch?", "Yes. Regency at Folsom Ranch, by Toll Brothers, is marketed as a 55 and over active-adult community with single-story designs. It is south of Highway 50 in Folsom."),
 ("What do homes cost in Regency at Folsom Ranch?", "On MetroList, 46 homes resold from Nov 1, 2025 to Oct 31, 2026, at a median price of $736,950. All 46 were single-story. Median HOA dues were $286 a month."),
 ("How much is Mello-Roos in Regency at Folsom Ranch?", "On one real 2026-27 county tax bill for a home on Meadow Crest Drive, Mello-Roos and district charges were $1,565.08 for the year. The amount is set by home size and type.")])
page("/south-of-50/55-plus/",
 "55 and Over South of 50 in Folsom: Regency at Folsom Ranch, by the Numbers",
 "Regency at Folsom Ranch is the 55 and over community south of Highway 50 in Folsom. 46 resales in 12 months, median $736,950, all single-story, HOA $286 a month.",
 "55 and over", "South of 50 · 55 and over", "Is there a 55 and over community south of 50?",
 "<strong>Yes. Regency at Folsom Ranch, by Toll Brothers.</strong> It is marketed as a 55 and over active-adult community with single-story designs. 46 homes resold there in the 12 months through Oct 31, 2026, at a median of $736,950.",
 ["<strong>Homes:</strong> every one of the 46 resales was single-story.",
  "<strong>Dues:</strong> $286 a month, the median, and every sale had them.",
  "<strong>Mello-Roos:</strong> $1,565 on a sample 2026-27 bill, the lowest of four south of 50."],
 '<h2 id="at-a-glance">Regency at a glance</h2>' + stamp('MetroList and a 2026-27 county tax bill') +
 table("Regency at Folsom Ranch", [], [("Builder", "Toll Brothers"), ("Resales in 12 months", "46"), ("Median resale price", "$736,950"), ("Single-story", "46 of 46"), ("HOA dues, median", "$286 a month"), ("Tax, districts and dues", "About $13,782 a year")]) +
 '<p class="note">Sales from MetroList, Nov 1, 2025 to Oct 31, 2026.</p>',
 r55_sections, r55_faqs, CTA_H2, CTA_P, btn2=("#the-bill", "See what it costs"))

# ---- glossary
_GL = [("Annexation", "When land becomes part of a city. The land south of Highway 50 was annexed to Folsom after a county commission approved it on Jan 18, 2012.", "/south-of-50/annexation/", "The annexation record"),
 ("Base tax", "The property tax that is a percent of your home's assessed value. South of 50 the 2026-27 rate on sample bills was 1.1921%.", "/method/", "Sources and method"),
 ("Certificate of occupancy", "The city's sign-off that a home is finished and can be lived in. The home counts on this site use it.", "/south-of-50/whats-built/", "What's built"),
 ("CFD", "Community Facilities District. The legal name for a Mello-Roos district. A home south of 50 usually sits in two or three.", "/south-of-50/mello-roos-end/", "When each district ends"),
 ("Direct levy", "A fixed charge on your county tax bill, listed on its own line. Mello-Roos shows up here.", "/mello-roos/", "The Mello-Roos page"),
 ("Folsom Plan Area", "The city's name for the land south of Highway 50, about 3,500 acres. Builders and residents call it Folsom Ranch.", "/south-of-50/", "The overview"),
 ("HOA dues", "Monthly dues paid to a homeowners association. They are separate from taxes and from Mello-Roos.", "/hoa-dues/", "HOA dues in Folsom"),
 ("LAFCO", "The Local Agency Formation Commission. The county commission that decides where city limits go. Sacramento LAFCO approved Folsom's annexation.", "/south-of-50/annexation/", "The annexation record"),
 ("Measure W", "The 2004 vote in which Folsom voters set the conditions for growing south of Highway 50.", "/south-of-50/measure-w/", "Measure W and water"),
 ("Mello-Roos", "A special tax on homes inside a district, used to pay for roads, pipes, parks and services in a new area. Every home south of 50 pays it.", "/mello-roos/", "The Mello-Roos page"),
 ("Resale", "A home sold by an owner, not by a builder. The sales figures on this site are MetroList resales.", "/south-of-50/selling/", "Selling south of 50"),
 ("Specific plan", "The city's rulebook for one area. It sets how many homes, where the parks and schools go, and what the roads look like.", "/south-of-50/history/", "The history"),
 ("Sphere of influence", "The area a county commission says a city is expected to grow into. Folsom's was extended south of Highway 50 on June 6, 2001.", "/south-of-50/annexation/", "The annexation record")]
gl_sections = blk('<h2 id="terms">The terms, in plain words</h2><p>Thirteen terms that come up when you read about Folsom south of Highway 50. Each one links to the page where the records are.</p>'
 '<dl class="s50gl">' + ''.join(f'<dt id="{t.lower().replace(" ", "-")}">{t}</dt><dd>{d} <a href="{u}">{l}</a>.</dd>' for t, d, u, l in _GL) + '</dl>'
 '<style>.s50gl dt{font-weight:700;font-size:20px;margin:22px 0 4px}.s50gl dd{margin:0;font-size:17px}</style>', first=True)
page("/south-of-50/glossary/",
 "South of 50 Glossary: Mello-Roos, CFD, LAFCO and 10 More Terms in Plain Words",
 "Plain-word meanings for 13 terms used about Folsom south of Highway 50, from Mello-Roos and CFD to sphere of influence, each linked to the records.",
 "Glossary", "South of 50 · Glossary", "What do the South of 50 terms mean?",
 "<strong>Here are 13 of them in plain words.</strong> Mello-Roos, CFD, LAFCO, specific plan and the rest. Each one links to the page on this guide where the records are.",
 ["<strong>Mello-Roos and CFD</strong> are the same thing. One is the nickname, one is the legal name.",
  "<strong>Folsom Ranch and the Folsom Plan Area</strong> are the same place.",
  "<strong>LAFCO</strong> is the county commission that moved the city limit."],
 '<h2 id="at-a-glance">Jump to a term</h2><ul class="qlinks">' + ''.join(f'<li><a href="#{t.lower().replace(" ", "-")}">{t}</a></li>' for t, *_ in _GL) + '</ul>',
 gl_sections, pairs([("Is Mello-Roos the same as a CFD?", "Yes. CFD stands for Community Facilities District, which is the legal name for a Mello-Roos district."),
  ("Is Folsom Ranch the same as the Folsom Plan Area?", "Yes. The City of Folsom calls the land south of Highway 50 the Folsom Plan Area. Builders and residents call it Folsom Ranch.")]),
 CTA_H2, CTA_P)

_cards = ('<a class="seg-card" href="/south-of-50/selling/"><strong>Selling here</strong><span>What a seller faces south of 50: new homes nearby, Mello-Roos, and what resold.</span></a>'
 '<a class="seg-card" href="/south-of-50/55-plus/"><strong>55 and over</strong><span>Regency at Folsom Ranch: prices, dues, the tax bill and Prop 19.</span></a>'
 '<a class="seg-card" href="/south-of-50/mello-roos-end/"><strong>When Mello-Roos ends</strong><span>The bond end dates on file, district by district.</span></a>'
 '<a class="seg-card" href="/south-of-50/glossary/"><strong>Glossary</strong><span>Mello-Roos, CFD, LAFCO and ten more terms in plain words.</span></a>'
 '<a class="seg-card" href="/south-of-50/photos/"><strong>Photos</strong><span>Eighteen photos of the shops, the park, the schools and the neighborhood entries.</span></a>')
_k = '<a class="seg-card" href="/mello-roos/"><strong>Cost to own</strong>'
assert QUEUE["/south-of-50/"]["sections"].count(_k) == 1
QUEUE["/south-of-50/"]["sections"] = QUEUE["/south-of-50/"]["sections"].replace(_k, _cards + _k)

# ---- "What brings you here?" on the Overview, and "Which village fits?" on Villages (added Dec 8, 2026)
_PATHS = {"buying": ["villages", "whats-built", "schools", "55-plus", "mello-roos", "mello-roos-end", "whats-coming"],
          "selling": ["selling", "mello-roos-end", "villages", "whats-coming", "55-plus"],
          "living": ["schools", "parks-and-trails", "shopping-and-dining", "health-care", "roads", "directory", "whats-coming", "photos"],
          "curious": ["history", "measure-w", "annexation", "whats-built", "glossary", "sources", "photos"]}
_PLAB = [("buying", "Buying a home"), ("selling", "Selling a home"), ("living", "Living here"), ("curious", "Just curious"), ("", "Show everything")]
_chooser = ('<style>.s50why{display:none;margin:0 0 18px}.js .s50why{display:block}.s50why p{margin:0 0 10px;font-weight:700;font-size:19px}'
 '.s50why div{display:flex;flex-wrap:wrap;gap:8px}.s50why button{font:inherit;font-size:16px;font-weight:600;min-height:48px;padding:0 18px;border:1.5px solid var(--ink);border-radius:8px;background:#fff;cursor:pointer;color:var(--ink)}'
 '.s50why button.on{background:var(--yel)}.s50cards a.off{display:none}.s50whyn{font-size:15px;color:var(--mute);margin:10px 0 0;min-height:1.4em}</style>'
 f'<div class="s50why" data-paths=\'{json.dumps(_PATHS)}\'><p>What brings you here?</p><div role="group" aria-label="Pick what you are here for">'
 + ''.join(f'<button type="button" data-p="{k}">{l}</button>' for k, l in _PLAB) + '</div><p class="s50whyn" aria-live="polite"></p></div>')
_ov = QUEUE["/south-of-50/"]; _k2 = '<h2 id="start-here">Start here</h2>'
assert _ov["sections"].count(_k2) == 1
_ov["sections"] = _ov["sections"].replace(_k2, _k2 + _chooser)
# name, median, single-story count, sales, hoa per month, still building?, note
_FIT = [("Regency at Folsom Ranch", 736950, 46, 46, 286, False, "A 55 and over community by Toll Brothers.", "/south-of-50/55-plus/"),
        ("Mangini Ranch", 767500, 4, 16, 0, True, "The largest community, with both elementary schools and the first park.", "/mangini-ranch/"),
        ("White Rock Springs Ranch", 922000, 3, 11, 120, False, "Every home the city lists here is finished, so it is resales only.", "/white-rock-springs-ranch/"),
        ("Russell Ranch", 987500, 13, 32, 195, True, "On the east side, off Empire Ranch Road. The city plans a Highway 50 crossing there.", "/russell-ranch/")]
def _fq(n, legend, opts):
    return f'<fieldset><legend>{legend}</legend>' + ''.join(f'<label><input type="radio" name="fit{n}" value="{v}"{" checked" if i == len(opts) - 1 else ""}> {t}</label>' for i, (v, t) in enumerate(opts)) + '</fieldset>'
_fit = blk('<style>.s50fit{display:none}.js .s50fit{display:block}.s50fitq{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px;max-width:900px !important}'
 '.s50fitq fieldset{border:1px solid var(--line);border-radius:10px;padding:12px 14px;margin:0;background:#fff}.s50fitq legend{font-weight:700;font-size:16px;padding:0 6px}'
 '.s50fitq label{display:flex;align-items:center;gap:10px;min-height:40px;font-size:16px;cursor:pointer}.s50fitq input{width:20px;height:20px;margin:0}'
 '.s50fitr{display:grid;gap:12px;margin-top:18px;max-width:900px !important}.s50fitr article{border:1px solid var(--line);border-left:4px solid var(--yel);border-radius:0 10px 10px 0;padding:14px 18px;background:#fff}'
 '.s50fitr h3{margin:0 0 4px !important;font-size:20px !important}.s50fitr p{margin:0 0 4px;font-size:16px}.s50fitr .sc{font-weight:700}.s50fitr ul{margin:6px 0 0;padding-left:20px;font-size:15px}'
 '@media (max-width:760px){.s50fitq{grid-template-columns:1fr}}</style>'
 '<div class="s50fit"><h2 id="which-fits">Which village fits the home you want?</h2>' + stamp('MetroList resales, Nov 1, 2025 to Oct 31, 2026. City of Folsom building report as of Nov 1, 2026') +
 '<p>Four questions about the home. The answers rank the four neighborhoods that had resales, using the numbers on this page.</p>'
 '<div class="s50fitq">' +
 _fq(1, "Price", [("low", "Under $800,000"), ("mid", "$800,000 to $950,000"), ("high", "Over $950,000"), ("any", "No preference")]) +
 _fq(2, "Stories", [("one", "One story"), ("two", "Two stories"), ("any", "No preference")]) +
 _fq(3, "HOA dues", [("none", "I would rather not have them"), ("ok", "Fine with me"), ("any", "No preference")]) +
 _fq(4, "New or resale", [("new", "New from a builder"), ("resale", "A resale"), ("any", "No preference")]) +
 f'</div><div class="s50fitr" aria-live="polite" data-fit=\'{json.dumps([list(x) for x in _FIT])}\'></div>'
 '<p class="note">This ranks neighborhoods by the homes that resold there. It is a starting point, not advice. Median prices are for resales, and a new home from a builder can cost more or less. Regency at Folsom Ranch is a 55 and over community with its own age rules. The city report does not break out new building for Regency alone, so it is not counted as new here.</p></div>')
QUEUE["/south-of-50/villages/"]["sections"] += _fit
_JS3 = ('<script data-s50>document.documentElement.classList.add("js");document.addEventListener("DOMContentLoaded",function(){var d=document;'
 'var w=d.querySelector(".s50why");if(w){var P=JSON.parse(w.getAttribute("data-paths")),cards=d.querySelectorAll(".s50cards a.seg-card"),note=w.querySelector(".s50whyn");'
 'function slug(h){var p=h.replace(/[#?].*$/,"").replace(/index\\.html$/,"").replace(/\\/+$/,"").split("/");return p[p.length-1]}'
 'function pick(k){var n=0;cards.forEach(function(c){var on=!k||P[k].indexOf(slug(c.getAttribute("href")))>-1;c.classList.toggle("off",!on);if(on)n++});'
 'w.querySelectorAll("button").forEach(function(b){b.classList.toggle("on",!!k&&b.getAttribute("data-p")===k)});note.textContent=k?("Showing "+n+" pages for you. Tap Show everything to see all of them."):"";try{localStorage.setItem("s50why",k)}catch(e){}}'
 'w.querySelectorAll("button").forEach(function(b){b.addEventListener("click",function(){pick(b.getAttribute("data-p"))})});var sv="";try{sv=localStorage.getItem("s50why")||""}catch(e){}if(sv&&P[sv])pick(sv)}'
 'var fr=d.querySelector(".s50fitr");if(fr){var F=JSON.parse(fr.getAttribute("data-fit"));function m(v){return"$"+Math.round(v).toLocaleString("en-US")}'
 'function val(n){var e=d.querySelector("input[name=fit"+n+"]:checked");return e?e.value:"any"}'
 'function fit(){var a=[val(1),val(2),val(3),val(4)],asked=a.filter(function(x){return x!=="any"}).length,out=F.map(function(v){var s=0,why=[],med=v[1],ss=v[2],n=v[3],hoa=v[4],bld=v[5];'
 'if(a[0]!=="any"){var ok=a[0]==="low"?med<800000:a[0]==="mid"?(med>=800000&&med<=950000):med>950000;if(ok){s++;why.push("The median resale price is in your range")}}'
 'if(a[1]==="one"&&ss/n>=0.4){s++;why.push(ss+" of "+n+" resales were single-story")}if(a[1]==="two"&&ss/n<0.6){s++;why.push((n-ss)+" of "+n+" resales had more than one story")}'
 'if(a[2]==="none"&&!hoa){s++;why.push("Few resales carried HOA dues")}if(a[2]==="ok"&&hoa){s++;why.push("Median HOA dues $"+hoa+" a month")}'
 'if(a[3]==="new"&&bld){s++;why.push("Homes are still being built here")}if(a[3]==="resale"){s++;why.push(n+" resales in 12 months")}'
 'return{v:v,s:s,why:why}});out.sort(function(x,y){return y.s-x.s||y.v[3]-x.v[3]});'
 'fr.innerHTML=out.map(function(o){var v=o.v;return"<article><h3>"+v[0]+"</h3>"+(asked?"<p class=\\"sc\\">Fits "+o.s+" of your "+asked+" answer"+(asked>1?"s":"")+"</p>":"")+"<p>"+v[6]+" Median resale price "+m(v[1])+"."+"</p>"+(o.why.length?"<ul><li>"+o.why.join("</li><li>")+"</li></ul>":"")+"<p><a class=\\"fs\\" href=\\""+v[7]+"\\">See the numbers &rarr;</a></p></article>"}).join("")}'
 'd.querySelectorAll(".s50fitq input").forEach(function(i){i.addEventListener("change",fit)});fit()}'
 '});</script>')
QUEUE["/south-of-50/villages/"]["sections"] += _JS3
QUEUE["/south-of-50/"]["sections"] += _JS3

# ---- charts for the pages that had no picture. Every number is already on the site in a table. (added Dec 8, 2026)
_INK, _YEL, _GRY = "#1b1b1c", "#ffe100", "#9a988f"
def _chart(aria, rows, key, cap, title):
    """rows: (label, track width pct, [(seg pct of track, color)], value text)"""
    out = f'<figure class="s50bars s50info" role="img" aria-label="{aria}"><p style="margin:0 0 10px;font-weight:700;font-size:18px">{title}</p>'
    for lab, w, segs, val in rows:
        out += (f'<div class="s50bar"><span class="lab">{lab}</span><span class="trk" style="width:{max(w,3):.1f}%">' +
                "".join(f'<i style="width:{p:.1f}%;background:{c}"></i>' for p, c in segs) + f'</span><span class="val">{val}</span></div>')
    k = "".join(f'<span><i style="background:{c}"></i>{t}</span>' for t, c in key)
    return out + f'<figcaption class="s50key">{k}<span>{cap}</span></figcaption></figure>'
def _line(aria, items, cap):
    out = f'<figure class="s50bars s50info" role="img" aria-label="{aria}" style="padding-bottom:16px"><ol class="s50tl">'
    for yr, txt, keyed in items:
        out += f'<li{" class=key" if keyed else ""}><span class="yr">{yr}</span><span class="dot"></span><p>{txt}</p></li>'
    return out + f'</ol><figcaption class="s50key"><span>{cap}</span></figcaption></figure>'
def add_fig(path, hid, fig):
    d = QUEUE[path]; s = d["sections"]
    if f'<h2 id="{hid}">' not in s: print('NO SECTION', path, hid); return
    a0 = s.index(f'<h2 id="{hid}">'); j = s.index('</section>', a0); k = s.rindex('</div>', a0, j)
    d["sections"] = s[:k] + fig + s[k:]
_RATE = 1.19206901
_NB = [("Regency at Folsom Ranch", 46, 736950, 1565.08, 286, 46), ("Russell Ranch", 32, 987500, 2941.60, 195, 13),
       ("Mangini Ranch", 16, 767500, 3330.36, 0, 4), ("White Rock Springs Ranch", 11, 922000, 4344.10, 120, 3)]
_SRC_SALES = "MetroList resales, Nov 1, 2025 to Oct 31, 2026."
_SRC_BILL = "Sample 2026-27 county tax bills, read Nov 4, 2026."
def _f_median():
    mx = max(n[2] for n in _NB)
    return _chart("Median resale price in four South of 50 neighborhoods", [(n[0], n[2] / mx * 100, [(100, _INK)], f"<b>${n[2]:,}</b>, {n[1]} sales") for n in _NB],
                  [], _SRC_SALES, "Median resale price")
def _f_story():
    return _chart("Share of resales that were single-story in four South of 50 neighborhoods", [(n[0], 100, [(n[5] / n[1] * 100, _INK), (100 - n[5] / n[1] * 100, _YEL)], f"<b>{n[5]} of {n[1]}</b>") for n in _NB],
                  [("Single-story", _INK), ("Two-story", _YEL)], _SRC_SALES, "How many resales were single-story")
def _f_charges():
    mx = max(n[3] for n in _NB)
    rows = sorted(_NB, key=lambda n: n[3])
    return _chart("Mello-Roos and district charges for a year on one sample bill in each of four South of 50 neighborhoods", [(n[0], n[3] / mx * 100, [(100, _INK)], f"<b>${n[3]:,.0f}</b> a year") for n in rows],
                  [], _SRC_BILL, "Mello-Roos and district charges on one sample bill")
def _f_stack(only=None):
    rows = []; tot = {}
    for n in _NB:
        tax = round(n[2] * _RATE / 100); dist = round(n[3]); hoa = n[4] * 12; tot[n[0]] = (tax, dist, hoa, tax + dist + hoa)
    mx = max(t[3] for t in tot.values())
    for n in _NB:
        if only and n[0] != only: continue
        tax, dist, hoa, t = tot[n[0]]
        rows.append((n[0], t / mx * 100 if not only else 100, [(tax / t * 100, _INK), (dist / t * 100, _YEL), (hoa / t * 100, _GRY)], f"<b>${t:,}</b> a year"))
    return rows, tot
def _f_year():
    rows, _ = _f_stack()
    return _chart("Yearly property tax, district charges and HOA dues at the median resale price in four South of 50 neighborhoods", rows,
                  [("Property tax at 1.1921%", _INK), ("Mello-Roos and district charges", _YEL), ("HOA dues", _GRY)],
                  "At each neighborhood's median resale price. Few Mangini Ranch sales had HOA dues, so none are counted there. " + _SRC_SALES + " " + _SRC_BILL, "What a year costs at the median price")
def _f_anatomy():
    rows, tot = _f_stack("Regency at Folsom Ranch"); tax, dist, hoa, t = tot["Regency at Folsom Ranch"]
    rows = [("Property tax", tax / t * 100, [(100, _INK)], f"<b>${tax:,}</b>"), ("Mello-Roos and district charges", dist / t * 100, [(100, _YEL)], f"<b>${dist:,}</b>"),
            ("HOA dues", hoa / t * 100, [(100, _GRY)], f"<b>${hoa:,}</b>"), ("Total for the year", 100, [(tax / t * 100, _INK), (dist / t * 100, _YEL), (hoa / t * 100, _GRY)], f"<b>${t:,}</b>")]
    return _chart("The three parts of a year of ownership costs on a Regency at Folsom Ranch home at the median resale price of $736,950", rows,
                  [("Property tax. On the county bill, 1.1921% of assessed value", _INK), ("Mello-Roos and district charges. On the county bill", _YEL), ("HOA dues. Billed by the association, $286 a month", _GRY)],
                  "Example: Regency at Folsom Ranch at the median resale price of $736,950. " + _SRC_SALES + " " + _SRC_BILL, "Three terms, one year of costs")
def _f_ends():
    E = [("CFD 21, White Rock Springs Ranch", 2050), ("CFD 23, Area 1", 2052), ("CFD 23, Area 4", 2055), ("CFD 23, Area 7", 2056), ("CFD 18, area-wide", 2059)]
    return _chart("The latest year the bonds end in the five South of 50 districts with an end date on file", [(n, (y - 2026) / (2059 - 2026) * 100, [(100, _INK)], f"By <b>{y}</b>") for n, y in E],
                  [], "Each bar runs from 2026 to the Sept 1 date in the city's bond documents. The other districts have no end date in the documents found.", "When the bonds end, for the districts with a date on file")
def _f_buildout():
    fin, uc, appr = 4962, 227, 11461; rest = appr - fin - uc
    return _chart("Homes finished, under construction and still to come out of the 11,461 the plan is approved for", [("South of 50", 100, [(fin / appr * 100, _INK), (uc / appr * 100, _YEL), (rest / appr * 100, "#d9d7cf")], f"<b>{fin:,}</b> of {appr:,}")],
                  [(f"Finished, {fin:,}", _INK), (f"Under construction, {uc:,}", _YEL), (f"Still to come, {rest:,}", "#d9d7cf")], "City of Folsom building report as of Nov 1, 2026.", "How much of the plan is built")
def _f_srcs():
    K = [("City of Folsom", 18), ("Schools", 1), ("Other agencies", 19), ("News and company announcements", 31), ("Sacramento County and MetroList", 2)]
    mx = max(k[1] for k in K)
    return _chart("The 71 records behind this guide, counted by kind of source", [(n, c / mx * 100, [(100, _INK)], f"<b>{c}</b>") for n, c in K], [], "71 records in all.", "Records by kind of source")
for _pth, _hid, _fig in [
    ("/south-of-50/selling/", "what-sold", _f_median() + _f_story()),
    ("/south-of-50/selling/", "mello-roos", _f_year()),
    ("/south-of-50/mello-roos-end/", "by-district", _f_ends()),
    ("/south-of-50/mello-roos-end/", "your-districts", _f_charges()),
    ("/south-of-50/glossary/", "terms", _f_anatomy() + _f_year()),
    ("/south-of-50/whats-coming/", "dated-openings", _line("Planned opening dates south of 50, from 2027 to 2033",
        [("2027", "Safeway and Alder Creek Marketplace. Planned.", True), ("2028", "Rocky Ridge Elementary. Scheduled.", False),
         ("2031", "Buffalo Creek High School. Tentative.", False), ("2033", "Prairie City Middle School. Tentative.", False)],
        "Each date is a target set by the developer or the school district. The table has the source for each one.")),
    ("/south-of-50/whats-coming/", "homes", _f_buildout()),
    ("/south-of-50/measure-w/", "how-the-vote-went", _line("From the Measure W vote in 2004 to the annexation in 2012",
        [("2004", "Folsom voters pass Measure W.", True), ("2011", "The City Council adopts the plan for the area.", False), ("2012", "LAFCO approves the annexation.", False)],
        "City of Folsom and LAFCO records.")),
    ("/south-of-50/measure-w/", "the-seven-conditions", _chart("Thirty percent of the Folsom Plan Area stays natural open space under Measure W",
        [("Folsom Plan Area", 100, [(30, _YEL), (70, _INK)], "<b>30%</b> stays open")], [("Natural open space, 30%", _YEL), ("Everything else, 70%", _INK)],
        "Condition C. Active parks, yards, golf courses and parking lots do not count toward the 30 percent.", "How much land stays natural open space")),
    ("/south-of-50/sources/", "how-this-guide-is-kept", _f_srcs() + _line("The four rules this guide is kept by",
        [("1", "Every fact has a record behind it, shown next to the fact.", True), ("2", "Every table carries the date the record was read.", False),
         ("3", "When the records disagree, the page says so.", False), ("4", "Plans are labeled as plans, with who set the date.", False)], "How a fact gets on the page.")),
]: add_fig(_pth, _hid, _fig)
# ---- Scott's own photos, taken Dec 8, 2026. Sky color was edited on the ones marked
def own_photo(path, hid, fn, w, h, alt, cap, sky):
    d = QUEUE[path]; s = d["sections"]
    if f'<h2 id="{hid}">' not in s: print('NO SECTION', path, hid); return
    a0 = s.index(f'<h2 id="{hid}">'); j = s.index('</section>', a0); k = s.rindex('</div>', a0, j)
    fig = (f'<figure class="s50mapfig"><img src="/south-of-50/{fn}" width="{w}" height="{h}" loading="lazy" alt="{alt}">'
           f'<figcaption>{cap}</figcaption></figure>')
    d["sections"] = s[:k] + fig + s[k:]
own_photo('/south-of-50/55-plus/', 'the-numbers', 'regency-at-folsom-ranch-entry.jpg', 1200, 554,
          'Stone entry wall with the words Regency at Folsom Ranch in metal letters. Olive trees stand behind it and low green shrubs fill a planter in front.',
          'The Regency at Folsom Ranch entry.', 1)
own_photo('/south-of-50/villages/', 'toll-brothers-phases', 'regency-at-folsom-ranch-entry-walk.jpg', 1200, 675,
          'A curved sidewalk leads past a stone wall that reads Regency at Folsom Ranch. Olive trees and green ground cover line the walk.',
          'The entry to Regency at Folsom Ranch.', 1)
own_photo('/south-of-50/villages/', 'white-rock-springs-ranch', 'white-rock-entry-monument.jpg', 1200, 675,
          'A tall stone entry monument with a dark plaque that reads WR White Rock. A two-lane road curves past it on both sides, with homes on the hill to the left.',
          'The White Rock entry monument.', 1)
own_photo('/south-of-50/villages/', 'apartments', 'atwell-at-folsom-ranch.jpg', 1200, 675,
          'A brown sign on a stone base reads Atwell at Folsom Ranch. Three-story apartment buildings in white, gray and blue stand behind it.',
          'Atwell at Folsom Ranch apartments.', 1)
own_photo('/south-of-50/villages/', 'apartments', 'mangini-place-apartments.jpg', 1200, 675,
          'A cream monument sign on a stone base reads Mangini Place Apartments, St. Anton Communities. Three-story cream and green apartment buildings stand behind a metal fence.',
          'Mangini Place Apartments.', 0)
own_photo('/south-of-50/parks-and-trails/', 'prospector-park', 'prospector-park-sign.jpg', 1200, 608,
          'A brown sign with yellow letters reads Prospector Park, with the City of Folsom logo. It sits on a wire cage filled with river rock. A metal cutout of a gold miner kneels in front and the playground is behind.',
          'The Prospector Park sign.', 1)
own_photo('/south-of-50/parks-and-trails/', 'prospector-park', 'prospector-park-playground.jpg', 1200, 675,
          'The playground at Prospector Park. A gray tube slide comes down from a rope climbing tower. More climbing nets, a spinner and orange shade sails are behind it, with homes past the park.',
          'The playground at Prospector Park.', 1)
own_photo('/south-of-50/parks-and-trails/', 'prospector-park', 'prospector-park-basketball-court.jpg', 1200, 675,
          'A blue and green basketball court at Prospector Park with a hoop on a black post. Fenced blue courts, benches and light poles are behind it.',
          'The basketball court at Prospector Park, with fenced courts behind it.', 1)
own_photo('/south-of-50/parks-and-trails/', 'prospector-park', 'prospector-park-dredge-sculpture.jpg', 1200, 675,
          'A rusted steel sculpture shaped like a gold dredge sits in a bed of river rock at Prospector Park. A wood rail fence runs around it and the playground slide is in the background.',
          'The gold dredge sculpture at Prospector Park.', 1)
own_photo('/south-of-50/schools/', 'open-now', 'mangini-ranch-elementary.jpg', 1200, 621,
          'The front of Mangini Ranch Elementary School. A tan and brown one-story building with the school name on the wall, a flagpole and a covered entry.',
          'Mangini Ranch Elementary School.', 1)
own_photo('/south-of-50/schools/', 'open-now', 'alder-creek-elementary.jpg', 1200, 567,
          'The front of Alder Creek Elementary School. A gray one-story building with the school name in black letters, a flagpole and a parking lot in front.',
          'Alder Creek Elementary School.', 0)
own_photo('/south-of-50/whats-built/', 'fire-station-34', 'fire-station-34-street-view.jpg', 1200, 503,
          'Folsom Fire Station 34 seen from across the street. A red building with three glass engine bay doors and a tower with the number 34. A two-story gray and stone wing is on the right.',
          'Fire Station 34 from the street.', 0)
own_photo('/south-of-50/history/', 'before-the-plan', 'the-white-rocks.jpg', 800, 1081,
          'A cluster of white quartz rocks on a grassy slope with homes on the ridge above. An interpretive sign titled The White Rocks stands in front.',
          'The White Rocks, with the interpretive sign in front.', 1)
own_photo('/south-of-50/shopping-and-dining/', 'the-shops', 'the-shops-at-folsom-ranch-sign.jpg', 1200, 675,
          'A brown monument sign reads The Shops at Folsom Ranch. Behind it are a covered patio and a building with a yellow Bento Box sign.',
          'The Shops at Folsom Ranch sign, with Bento Box behind it.', 0)
own_photo('/south-of-50/shopping-and-dining/', 'the-shops', 'starbucks-the-shops-at-folsom-ranch.jpg', 1200, 500,
          'A one-story tan and stone building with a Starbucks sign and glass storefront. An empty parking lot is in front.',
          'Starbucks at The Shops.', 0)
own_photo('/south-of-50/shopping-and-dining/', 'the-shops', 'capriottis-the-shops-at-folsom-ranch.jpg', 1200, 675,
          "A stone-faced corner storefront with a Capriotti's Sandwich Shop sign, tall windows and patio tables on the left.",
          "Capriotti's Sandwich Shop at The Shops.", 0)
own_photo('/south-of-50/shopping-and-dining/', 'the-shops', 'golden-1-the-shops-at-folsom-ranch.jpg', 1200, 675,
          'A tan building with a Golden 1 Credit Union sign, a glass storefront and an ATM on the left. A patio and a second building are to the right.',
          'Golden 1 Credit Union at The Shops.', 0)
own_photo('/south-of-50/health-care/', 'uc-davis-health', 'uc-davis-health-folsom-sign.jpg', 1200, 554,
          'A long gray stone wall with white letters that read UC Davis Health Folsom Center for Health. A white shade structure stands behind it, with grass hills and homes in the distance.',
          'The UC Davis Health sign at the Folsom Center for Health.', 0)
own_photo('/south-of-50/55-plus/', 'the-bill', 'regency-at-folsom-ranch-entry-walk.jpg', 1200, 675,
          'A curved sidewalk leads past a stone wall that reads Regency at Folsom Ranch. Olive trees and green ground cover line the walk.',
          'The walk at the Regency at Folsom Ranch entry.', 1)
# ---- photos used with the owner's written yes (see the permissions log in the project)
def perm_photo(path, hid, fn, w, h, alt, cap):
    d = QUEUE[path]; s = d["sections"]
    a0 = s.index(f'<h2 id="{hid}">'); j = s.index('</section>', a0); k = s.rindex('</div>', a0, j)
    fig = f'<figure class="s50mapfig"><img src="/south-of-50/{fn}" width="{w}" height="{h}" loading="lazy" alt="{alt}"><figcaption>{cap}</figcaption></figure>'
    d["sections"] = s[:k] + fig + s[k:]
perm_photo("/south-of-50/health-care/", "uc-davis-health", "uc-davis-health-folsom-clinic.jpg", 1200, 800,
           "The UC Davis Health Folsom Medical Care Clinic. A three-story white and glass building that curves away from the camera, with the number 14264 and the UC Davis Health name near the roof.",
           "The UC Davis Health Folsom Medical Care Clinic at 14264 Innovation Drive. &copy; Regents of the University of California, Davis. All rights reserved.")
_bb_alt = "The Bento Box restaurant at The Shops at Folsom Ranch. A one-story building with the Bento Box sign over the entrance and outdoor seating in front."
_bb_cap = "Bento Box at The Shops at Folsom Ranch, 3210 East Bidwell Street. Photo courtesy of " + a("https://www.bentoboxrestaurants.com/", "Bento Box") + "."
perm_photo("/south-of-50/shopping-and-dining/", "the-shops", "bento-box-folsom-ranch.jpg", 750, 559, _bb_alt, _bb_cap)
perm_photo("/south-of-50/directory/", "eat-shop-and-bank", "bento-box-folsom-ranch.jpg", 750, 559, _bb_alt, _bb_cap)
perm_photo("/south-of-50/annexation/", "what-changed", "folsom-city-limit-2010-and-today.svg", 1200, 1277,
           "Map of Folsom's city limit. The city as of the 2010 Census is gray and sits north of Highway 50. The land added since is yellow and sits south of Highway 50.",
           "Folsom's city limit at the 2010 Census, in gray, and today. The land added since 2010 is yellow. The Census Bureau counts 22.0 square miles of land inside the city in 2010 and 27.9 today. Source: " + a("https://tigerweb.geo.census.gov/tigerwebmain/TIGERweb_main.html", "U.S. Census Bureau TIGERweb") + ", 2010 Census and current boundaries. Highway 50 from " + a(S["osm"], "OpenStreetMap") + ".")
# ---- pass 6: put every section where a reader expects it
import re as _re
def place(path, move, after, drop=()):
    d = QUEUE[path]
    bs = [x for x in _re.split(r'(?=<section class="blk)', d["sections"]) if x.strip()]
    bid = lambda b: (_re.search(r'<h2 id="([^"]+)"', b) or [None, ""])[1]
    ids = [bid(b) for b in bs]
    for i in list(move) + [after] + list(drop): assert ids.count(i) == 1, (path, i, ids)
    moved = [bs[ids.index(i)] for i in move]
    out = []
    for b, i in zip(bs, ids):
        if i in move or i in drop: continue
        out.append(b)
        if i == after: out += moved
    assert len(out) == len(bs) - len(drop)
    d["sections"] = ''.join(out)
# ---- interactive layer: every fact stays in the page text, the script only shows and hides
import math as _m
_MW, _ME, _MS, _MN = -121.166, -121.074, 38.6055, 38.6605
_KX = 1200 / (_ME - _MW); _KY = _KX / _m.cos(_m.radians((_MS + _MN) / 2)); _PH = round((_MN - _MS) * _KY)
def _pct(lon, lat): return round((lon - _MW) * _KX / 12, 1), round((_MN - lat) * _KY / _PH * 100, 1)
_RATE = 1.19206901
# name, key, lon, lat, finished, total, building, note, resale (label, sales, median, single, hoa/mo, districts/yr, page) or None
_VIL = [
 ("Mangini Ranch", "mangini", -121.1060, 38.6270, 2554, 2949, "The largest community. Both elementary schools, Prospector Park and most of the apartments are here.", ("Mangini Ranch", 16, 767500, "4 of 16", 0, 3330.36, "/mangini-ranch/")),
 ("Toll Brothers at Folsom Ranch", "toll", -121.1260, 38.6225, 918, 1130, "West of East Bidwell Street. It includes Regency, the 55 and over community.", ("Regency at Folsom Ranch", 46, 736950, "46 of 46", 286, 1565.08, "/regency-folsom-ranch/")),
 ("Russell Ranch", "russell", -121.0960, 38.6360, 907, 1025, "On the east side, off Empire Ranch Road. The city plans a Highway 50 crossing there.", ("Russell Ranch", 32, 987500, "13 of 32", 195, 2941.60, "/russell-ranch/")),
 ("White Rock Springs Ranch", "wrsr", -121.0906, 38.6306, 395, 395, "At the east end of Mangini Parkway. Every home the city lists here is finished.", ("White Rock Springs Ranch", 11, 922000, "3 of 11", 120, 4344.10, "/white-rock-springs-ranch/")),
 ("Broadstone Estates", "broadstone", -121.1057, 38.6417, 49, 81, "On the north side, near the freeway.", None),
 ("Enclave at Folsom Ranch", "enclave", None, None, 111, 111, "Every home the city lists here is finished.", None),
 ("Carr Trust", "carr", None, None, 28, 28, "Every home the city lists here is finished.", None)]
def _money(v): return "$" + format(round(v), ",")
_VPH = {"Mangini Ranch": '<img class="s50vph" src="/south-of-50/prospector-park-playground.jpg" width="1200" height="675" loading="lazy" alt="The playground at Prospector Park in Mangini Ranch, with a gray tube slide and orange shade sails.">',
        "Toll Brothers at Folsom Ranch": '<img class="s50vph" src="/south-of-50/regency-at-folsom-ranch-entry.jpg" width="1200" height="553" loading="lazy" alt="The stone entry wall at Regency at Folsom Ranch.">'}
def _vcard(n, k, lon, lat, fin, tot, note, rs):
    h = f'<article class="s50vc" id="v-{k}" data-v="{k}"><h3>{n}</h3>{_VPH.get(n, "")}<p>{note}</p><dl><dt>Homes and apartments finished</dt><dd>{fin:,} of {tot:,}</dd>'
    if rs:
        lab, sales, med, ss, hoa, dist, pg = rs
        yr = round(med * _RATE / 100) + round(dist) + hoa * 12
        h += (f'<dt>Resales in 12 months, {lab}</dt><dd>{sales}</dd><dt>Median resale price</dt><dd>{_money(med)}</dd><dt>Single-story</dt><dd>{ss}</dd>'
              f'<dt>HOA dues, median</dt><dd>{"$%d a month" % hoa if hoa else "Few sales had one"}</dd><dt>Mello-Roos and district charges</dt><dd>${dist:,.2f} a year</dd>'
              f'<dt>Tax, districts and dues at the median</dt><dd>{_money(yr)} a year</dd>')
    h += '</dl><p class="s50vl">'
    if rs: h += f'<a class="fs" href="{rs[6]}">{rs[0]} costs &rarr;</a> '
    h += '<a class="fs" href="/south-of-50/villages/">Builders and lots &rarr;</a></p></article>'
    return h
_dots = ''.join('<button type="button" class="s50dot" data-v="%s" style="left:%s%%;top:%s%%" aria-controls="v-%s"><span>%s</span></button>' % ((k,) + _pct(lon, lat) + (k, n))
                for n, k, lon, lat, *_ in _VIL if lon)
_pick = ''.join(f'<button type="button" data-v="{k}">{n}</button>' for n, k, *_ in _VIL)
_INTER_CSS = ('<style>.s50ex{display:grid;grid-template-columns:minmax(0,1.5fr) minmax(0,1fr);gap:28px;align-items:start;max-width:none !important;margin-top:8px}'
 '.s50exmap{position:relative;border:1px solid var(--line);border-radius:14px;overflow:hidden;background:#f6f5f1}.s50exmap img{display:block;width:100%;height:auto}'
 '.s50dot{position:absolute;transform:translate(-50%,-50%);width:44px;height:44px;border-radius:50%;border:0;background:transparent;cursor:pointer;padding:0}'
 '.s50dot::before{content:"";position:absolute;inset:11px;border-radius:50%;background:var(--ink);border:3px solid #fff;box-shadow:0 1px 4px rgba(0,0,0,.35)}'
 '.s50dot.on::before{background:var(--yel);border-color:var(--ink);inset:8px}.s50dot span{position:absolute;left:50%;top:38px;transform:translateX(-50%);white-space:nowrap;font:700 12px/1.2 "Helvetica Neue",Helvetica,Arial,sans-serif;background:rgba(255,255,255,.92);padding:2px 6px;border-radius:4px;color:var(--ink);pointer-events:none}'
 '.s50dot:focus-visible{outline:3px solid var(--yel);outline-offset:2px}'
 '.s50pick{display:flex;flex-wrap:wrap;gap:8px;margin:14px 0 0}.s50pick button{font:inherit;font-size:15px;font-weight:600;min-height:44px;padding:0 14px;border:1.5px solid var(--line);border-radius:8px;background:#fff;cursor:pointer;color:var(--ink)}.s50pick button.on{background:var(--ink);color:#fff;border-color:var(--ink)}'
 '.s50vc{border:1px solid var(--line);border-radius:12px;padding:20px;background:#fff;margin:0 0 12px}.s50vc h3{margin:0 0 6px !important;font-size:22px !important}.s50vc p{margin:0 0 10px;font-size:16px}'
 '.s50vc dl{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:6px 14px;margin:0 0 6px;font-size:15px}.s50vc dt{color:var(--mute)}.s50vc dd{margin:0;text-align:right;font-weight:700;font-variant-numeric:tabular-nums}'
 '.s50vl{display:flex;flex-wrap:wrap;gap:0 18px;margin:0 !important}.js .s50vc{display:none}.js .s50vc.on{display:block}'
 '.s50calc{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:28px;max-width:900px !important;border:1px solid var(--line);border-radius:12px;padding:24px;background:#fff;margin-top:10px}'
 '.s50calc label{display:block;font-size:14px;font-weight:600;margin:0 0 6px}.s50calc select,.s50calc input{width:100%;font:inherit;font-size:17px;padding:11px 12px;border:1.5px solid #bbb;border-radius:8px;background:#fff;margin:0 0 16px;min-height:48px}'
 '.s50calc .ln{display:flex;justify-content:space-between;gap:12px;font-size:15px;padding:5px 0;border-bottom:1px solid var(--line)}.s50calc .ln b{font-variant-numeric:tabular-nums}'
 '.s50calc .tot{display:flex;justify-content:space-between;align-items:baseline;gap:12px;font-weight:700;font-size:28px;padding-top:12px;font-variant-numeric:tabular-nums}.s50calc .tot small{font-size:14px;color:var(--mute);font-weight:600;white-space:nowrap}.s50calc .tot span{white-space:nowrap}'
 '.s50ba{position:relative;border:1px solid var(--line);border-radius:14px;overflow:hidden;max-width:none !important;margin:18px 0 0;background:#ddd;touch-action:pan-y}.s50ba img{display:block;width:100%;height:auto}'
 '.s50ba .old{position:absolute;inset:0;clip-path:inset(0 calc(100% - var(--p,50%)) 0 0)}.s50ba .old img{height:100%;object-fit:cover}'
 '.s50ba .bar{position:absolute;top:0;bottom:0;left:var(--p,50%);width:3px;margin-left:-1.5px;background:#fff;box-shadow:0 0 0 1px rgba(0,0,0,.35);pointer-events:none}'
 '.s50ba .bar::after{content:"\\2194";position:absolute;top:50%;left:50%;transform:translate(-50%,-50%);width:44px;height:44px;border-radius:50%;background:var(--yel);border:3px solid var(--ink);display:grid;place-items:center;font-size:20px;font-weight:700;color:var(--ink)}'
 '.s50ba .tag{position:absolute;top:12px;font:700 14px/1 "Helvetica Neue",Helvetica,Arial,sans-serif;background:var(--ink);color:#fff;padding:7px 10px;border-radius:4px;pointer-events:none}.s50ba .tag.l{left:12px}.s50ba .tag.r{right:12px}'
 '.s50ba input{position:absolute;inset:0;width:100%;height:100%;margin:0;opacity:0;cursor:ew-resize}'
 '@media (max-width:900px){.s50ex,.s50calc{grid-template-columns:1fr;gap:16px}.s50dot span{display:none}.s50calc{padding:16px}.s50calc .tot{flex-direction:column;gap:2px;font-size:26px}.s50dot::before{inset:13px}.s50dot.on::before{inset:10px}}</style>')
_explore = blk(_INTER_CSS + '<h2 id="explore">Tap a community</h2>' + stamp('City of Folsom building report as of Nov 1, 2026. MetroList sales, Nov 1, 2025 to Oct 31, 2026') +
 '<p>Tap a dot on the map, or a name below it. Each card shows how much is built and, where there were resales, what homes sold for and what they cost to own.</p>'
 '<div class="s50ex"><div><div class="s50exmap"><img src="/south-of-50/south-of-50-map.svg" width="1200" height="918" alt="Map of Folsom south of Highway 50 with a dot on five communities: Mangini Ranch, Toll Brothers at Folsom Ranch, Russell Ranch, White Rock Springs Ranch and Broadstone Estates.">' + _dots + '</div>'
 '<div class="s50pick" role="group" aria-label="Communities">' + _pick + '</div></div>'
 '<div>' + ''.join(_vcard(n, k, lon, lat, fin, tot, note, rs) for n, k, lon, lat, fin, tot, note, rs in _VIL) + '</div></div>'
 f'<p class="note">Community dots are placed by street from {a(S["osm"], "OpenStreetMap")} data, so they are close, not exact. Enclave and Carr Trust are not placed on the map. Home counts come from the {a(S["bldg"], "city building report")}. The yearly cost uses one real 2026-27 county tax bill per neighborhood. <a href="/method/">See the method</a>.</p>')
_opts = ''.join(f'<option value="{rs[1+1]}|{rs[5]}|{rs[4]}">{rs[0]}</option>' for *_, rs in _VIL if rs)
_calc = blk('<h2 id="cost-calculator">What would it cost me to own here?</h2>' + stamp('2026-27 Sacramento County tax bills and MetroList sales') +
 '<p>Pick a neighborhood and type a price. The tool adds up the three yearly costs that come on top of the mortgage: property tax, Mello-Roos and district charges, and HOA dues.</p>'
 '<div class="s50calc"><div><label for="s50n">Neighborhood</label><select id="s50n">' + _opts + '</select>'
 '<label for="s50p">Home price</label><input id="s50p" type="text" inputmode="numeric" autocomplete="off" value="$767,500">'
 '<p class="note" style="margin:0">The price starts at the median resale price for the neighborhood. Change it to the home you are looking at.</p></div>'
 '<div aria-live="polite"><div class="ln"><span>Property tax, 1.1921% of the price</span><b id="s50o1">$9,149</b></div>'
 '<div class="ln"><span>Mello-Roos and district charges</span><b id="s50o2">$3,330</b></div>'
 '<div class="ln"><span>HOA dues</span><b id="s50o3">$0</b></div>'
 '<div class="tot"><span id="s50oy">$12,479 <small>a year</small></span><span id="s50om">$1,040 <small>a month</small></span></div></div></div>'
 '<p class="note">This is an estimate. The tax rate is the 2026-27 rate on bills south of 50. Mello-Roos and district charges come from one real bill per neighborhood and change with home size, type and phase. HOA dues are the median of the sales that had them. A new purchase can also bring a one-time supplemental tax bill. Consult your CPA for your own situation. <a href="/method/">See the method</a> and the <a href="/mello-roos/">Mello-Roos page</a>.</p>')
_slider = ('<figure class="s50ba" id="s50ba" style="--p:50%"><img src="/south-of-50/south-of-50-aerial-2024.jpg" width="1600" height="1280" loading="lazy" alt="Aerial photo of Folsom south of Highway 50 on June 14, 2024. Streets and homes fill most of the land east of East Bidwell Street and spread west of it.">'
 '<div class="old"><img src="/south-of-50/south-of-50-aerial-2012.jpg" width="1600" height="1280" loading="lazy" alt="Aerial photo of the same land on June 28, 2012. South of Highway 50 it is open grass and oak woodland with no streets."></div>'
 '<span class="bar" aria-hidden="true"></span><span class="tag l">2012</span><span class="tag r">2024</span>'
 '<input type="range" min="0" max="100" value="50" aria-label="Slide to compare 2012 with 2024"></figure>'
 f'<p class="s50src">Drag across the photo. Left is June 28, 2012. Right is June 14, 2024. Highway 50 runs across the top and East Bidwell Street down the middle. Photos: USDA National Agriculture Imagery Program, public domain, from the {a(S["naip"], "U.S. Geological Survey")} and the {a("https://planetarycomputer.microsoft.com/dataset/naip", "Microsoft Planetary Computer")}.</p>')
_JS = ('<script data-s50>(function(){var d=document;d.documentElement.classList.add("js");'
 'function sel(k){d.querySelectorAll("[data-v]").forEach(function(e){e.classList.toggle("on",e.getAttribute("data-v")===k)})}'
 'd.querySelectorAll(".s50dot,.s50pick button").forEach(function(b){b.addEventListener("click",function(){sel(b.getAttribute("data-v"))})});sel("mangini");'
 'var n=d.getElementById("s50n"),p=d.getElementById("s50p");if(n&&p){var R=' + str(_RATE) + ';'
 'function f(v){return"$"+Math.round(v).toLocaleString("en-US")}'
 'function run(){var a=n.value.split("|"),pr=parseFloat(p.value.replace(/[^0-9.]/g,""))||0,t=Math.round(pr*R/100),b=Math.round(parseFloat(a[1])),h=parseFloat(a[2])*12,y=t+b+h;'
 'd.getElementById("s50o1").textContent=f(t);d.getElementById("s50o2").textContent=f(b);d.getElementById("s50o3").textContent=h?f(h):"Few sales had one";'
 'd.getElementById("s50oy").firstChild.nodeValue=f(y)+" ";d.getElementById("s50om").firstChild.nodeValue=f(y/12)+" "}'
 'n.addEventListener("change",function(){p.value=f(parseFloat(n.value.split("|")[0]));run()});p.addEventListener("input",run);'
 'p.addEventListener("blur",function(){var v=parseFloat(p.value.replace(/[^0-9.]/g,""));if(v)p.value=f(v)});run()}'
 'var ba=d.getElementById("s50ba");if(ba){var r=ba.querySelector("input");r.addEventListener("input",function(){ba.style.setProperty("--p",r.value+"%")})}'
 '})();</script>')
_ov = QUEUE["/south-of-50/"]
_ov["sections"] += _explore + _calc
_s = _ov["sections"]; _a0 = _s.index('<h2 id="how-fast">'); _f0 = _s.index('<figure class="s50mapfig"><img src="/south-of-50/south-of-50-aerial-2024.jpg"', _a0); _f1 = _s.index('</figure>', _f0) + 9
_YRS = [("2012", "June 28, 2012", "Five months after the annexation vote. Grass and oak woodland, and no streets."),
        ("2014", "June 21, 2014", "Two years on. The land is still open."),
        ("2016", "June 20, 2016", "Still no streets in the photo. The city issued the first home building permit the next year, in 2017."),
        ("2018", "July 14, 2018", "The first streets and graded lots show up east of East Bidwell Street. The first home was occupied this year."),
        ("2020", "June 17, 2020", "Whole neighborhoods now stand east of East Bidwell Street."),
        ("2022", "June 21, 2022", "Building reaches north toward the freeway and west across East Bidwell Street. White Rock Road reopened as a four-lane expressway that October."),
        ("2024", "June 14, 2024", "Homes fill most of the land east of East Bidwell Street, and neighborhoods spread west of it along White Rock Road."),
        ("2026", "Nov 11, 2026", "The newest picture, from a satellite, so it shows less detail. Fresh grading shows on open land to the west, and the open corner by the freeway on the east side is being built on.")]
_grow = ('<style>.s50gr{max-width:none !important;margin:18px 0 0}.s50gr figure{margin:0;border:1px solid var(--line);border-radius:14px;overflow:hidden;background:#ddd}.s50gr img{display:block;width:100%;height:auto}'
 '.s50grb{display:none;flex-wrap:wrap;gap:8px;margin:12px 0 0;align-items:center}.js .s50grb{display:flex}.s50grb button{font:inherit;font-size:16px;font-weight:700;min-height:46px;min-width:64px;padding:0 12px;border:1.5px solid var(--ink);border-radius:8px;background:#fff;cursor:pointer;color:var(--ink);font-variant-numeric:tabular-nums}'
 '.s50grb button.on{background:var(--ink);color:#fff}.s50grb .play{background:var(--yel);border-color:var(--ink)}.s50grc{margin:12px 0 0;font-size:17px;min-height:3.2em}.s50grc b{display:block}'
 '.js .s50grl{display:none}.s50grl{margin:12px 0 0;padding-left:20px;font-size:16px}</style>'
 '<div class="s50gr" id="s50gr" data-y=\'' + json.dumps([list(y) for y in _YRS]).replace("'", "&#39;") + '\'>'
 '<figure><img id="s50gri" src="/south-of-50/south-of-50-aerial-2026-s.jpg" width="1200" height="960" loading="lazy" alt="Satellite photo of Folsom south of Highway 50 on Nov 11, 2026."></figure>'
 '<div class="s50grb" role="group" aria-label="Pick a year"><button type="button" class="play" aria-label="Play all eight pictures">&#9654; Play</button>' + ''.join(f'<button type="button" data-i="{i}">{y[0]}</button>' for i, y in enumerate(_YRS)) + '</div>'
 '<p class="s50grc" aria-live="polite"><b>' + _YRS[-1][1] + '</b>' + _YRS[-1][2] + '</p>'
 '<ol class="s50grl">' + ''.join(f'<li><strong>{y[1]}.</strong> {y[2]}</li>' for y in _YRS) + '</ol></div>'
 f'<p class="s50src">The same land, 2012 to 2026. Highway 50 runs across the top and East Bidwell Street down the middle. 2012 to 2024: USDA National Agriculture Imagery Program aerial photos, public domain, from the {a("https://planetarycomputer.microsoft.com/dataset/naip", "Microsoft Planetary Computer")} and the {a(S["naip"], "U.S. Geological Survey")}. 2026: contains modified {a("https://planetarycomputer.microsoft.com/dataset/sentinel-2-l2a", "Copernicus Sentinel data")}, 2026. The newest public aerial photo is from 2024.</p>')
_ov["sections"] = _s[:_f0] + _grow + _s[_f1:]
_JSG = ('<script data-s50>document.documentElement.classList.add("js");document.addEventListener("DOMContentLoaded",function(){var d=document,g=d.getElementById("s50gr");if(!g)return;'
 'var Y=JSON.parse(g.getAttribute("data-y")),im=d.getElementById("s50gri"),cap=g.querySelector(".s50grc"),bs=g.querySelectorAll("button[data-i]"),pl=g.querySelector(".play"),t=null,base=im.getAttribute("src").replace(/\\d{4}-s\\.jpg$/,"");'
 'function show(i){var y=Y[i];im.src=base+y[0]+"-s.jpg";im.alt="Aerial photo of Folsom south of Highway 50 on "+y[1]+". "+y[2];cap.innerHTML="<b>"+y[1]+"</b>"+y[2];bs.forEach(function(b){b.classList.toggle("on",+b.getAttribute("data-i")===i)})}'
 'function stop(){if(t){clearInterval(t);t=null;pl.innerHTML="&#9654; Play"}}'
 'bs.forEach(function(b){b.addEventListener("click",function(){stop();show(+b.getAttribute("data-i"))})});'
 'pl.addEventListener("click",function(){if(t){stop();return}Y.forEach(function(y){var p=new Image();p.src=base+y[0]+"-s.jpg"});var i=0;show(0);pl.innerHTML="&#10073;&#10073; Pause";t=setInterval(function(){i++;if(i>=Y.length){stop();return}show(i)},1600)});show(Y.length-1)});</script>')
_ov["sections"] += _JSG
# the two-photo drag slider moves to the History page
_h = QUEUE["/south-of-50/history/"]; _hs = _h["sections"]
_hf0 = _hs.index('<figure class="s50mapfig"><img src="/south-of-50/south-of-50-aerial-2024.jpg"'); _hf1 = _hs.index('</figure>', _hf0) + 9
_h["sections"] = _hs[:_hf0] + _INTER_CSS + _slider + _hs[_hf1:] + ('<script data-s50>document.addEventListener("DOMContentLoaded",function(){var ba=document.getElementById("s50ba");if(ba){var r=ba.querySelector("input");r.addEventListener("input",function(){ba.style.setProperty("--p",r.value+"%")})}});</script>')
# ---- page search, section chips and the two-community compare
_FILT_CSS = ('<style>main [hidden]{display:none !important}.s50filt{display:none}.js .s50filt{display:block}.s50filt h2{margin-bottom:8px}.s50filt label{display:block;font-size:14px;font-weight:600;margin:0 0 6px}'
 '.s50filt input{width:100%;max-width:520px;font:inherit;font-size:17px;padding:11px 14px;border:1.5px solid #bbb;border-radius:8px;min-height:48px;background:#fff}'
 '.s50chips{display:flex;flex-wrap:wrap;gap:8px;margin:14px 0 0}.s50chips button{font:inherit;font-size:15px;font-weight:600;min-height:44px;padding:0 14px;border:1.5px solid var(--line);border-radius:22px;background:#fff;cursor:pointer;color:var(--ink)}'
 '.s50chips button.on{background:var(--ink);color:#fff;border-color:var(--ink)}.s50count{font-size:15px;color:var(--mute);margin:12px 0 0;min-height:1.5em}'
 '.s50cmpt th select{font:inherit;font-size:15px;font-weight:700;width:100%;min-height:44px;padding:6px 8px;border-radius:6px;border:1.5px solid #bbb;background:#fff;color:var(--ink)}'
 '.s50cmpt thead th{background:var(--stone) !important;color:var(--ink) !important;vertical-align:bottom}.s50cmpt td{font-variant-numeric:tabular-nums;font-weight:600}.s50cmpt tbody th{font-weight:500;color:var(--mute)}'
 '@media (max-width:760px){.s50chips{flex-wrap:nowrap;overflow-x:auto;scrollbar-width:none;padding-bottom:4px}.s50chips button{white-space:nowrap;flex:0 0 auto}.s50cmpt th,.s50cmpt td{padding:9px 8px;font-size:14px}}</style>')
def _find(path, hint):
    b = blk(_FILT_CSS + f'<div class="s50filt"><h2 id="find">Find it fast</h2><label for="s50q">Search the tables on this page</label>'
            f'<input id="s50q" type="search" autocomplete="off" placeholder="{hint}"><div class="s50chips" role="group" aria-label="Show one section"></div><p class="s50count" aria-live="polite"></p></div>')
    d = QUEUE[path]; i = d["sections"].index('</section>') + 10
    d["sections"] = d["sections"][:i] + b + d["sections"][i:]
_find("/south-of-50/whats-coming/", "Try 2027, school or Safeway")
_find("/south-of-50/directory/", "Try pizza, school or Lennar")
_find("/south-of-50/villages/", "Try Lennar, apartments or Village 7")
def _crow(v):
    n, k, lon, lat, fin, tot, note, rs = v
    if rs:
        lab, sales, med, ss, hoa, dist, pg = rs
        return [f"{fin:,} of {tot:,}", f"{sales}, in {lab}" if lab != n else str(sales), _money(med), ss, ("$%d a month" % hoa) if hoa else "Few sales had one", f"${dist:,.2f} a year", _money(round(med * _RATE / 100) + round(dist) + hoa * 12) + " a year"]
    return [f"{fin:,} of {tot:,}"] + ["None on file"] * 6
_CLAB = ["Homes and apartments finished", "Resales in 12 months", "Median resale price", "Single-story resales", "HOA dues, median", "Mello-Roos and district charges", "Tax, districts and dues at the median"]
_CD = {v[1]: _crow(v) for v in _VIL}
def _csel(i, cur): return f'<select id="s50c{i}" aria-label="Community {i}">' + ''.join(f'<option value="{v[1]}"{" selected" if v[1] == cur else ""}>{v[0]}</option>' for v in _VIL) + '</select>'
_compare = blk('<h2 id="compare">Compare two communities</h2>' + stamp('City of Folsom building report as of Nov 1, 2026. MetroList sales, Nov 1, 2025 to Oct 31, 2026') +
 '<p>Pick any two. The numbers are the same ones in the tables on this page, set side by side.</p>'
 f'<div class="tblwrap"><table class="s50cmpt" data-c=\'{json.dumps(_CD)}\'><thead><tr><th scope="col"><span class="note">Compare</span></th><th scope="col">{_csel(1, "mangini")}</th><th scope="col">{_csel(2, "russell")}</th></tr></thead><tbody>'
 + ''.join(f'<tr><th scope="row">{l}</th><td>{_CD["mangini"][i]}</td><td>{_CD["russell"][i]}</td></tr>' for i, l in enumerate(_CLAB)) + '</tbody></table></div>'
 '<p class="note">Resale and cost figures exist for four neighborhoods. The Toll Brothers column shows Regency at Folsom Ranch, the part with resales. The yearly cost uses one real 2026-27 county tax bill per neighborhood. Consult your CPA for your own situation. <a href="/method/">See the method</a>.</p>')
QUEUE["/south-of-50/villages/"]["sections"] += _compare
_JS2 = ('<script data-s50>document.documentElement.classList.add("js");document.addEventListener("DOMContentLoaded",function(){var d=document;'
 'var ct=d.querySelector(".s50cmpt");if(ct){var D=JSON.parse(ct.getAttribute("data-c")),a=d.getElementById("s50c1"),b=d.getElementById("s50c2"),rows=ct.querySelectorAll("tbody tr");'
 'function cmp(){for(var i=0;i<rows.length;i++){var t=rows[i].querySelectorAll("td");t[0].textContent=D[a.value][i];t[1].textContent=D[b.value][i]}}a.addEventListener("change",cmp);b.addEventListener("change",cmp)}'
 'var fl=d.querySelector(".s50filt");if(fl){var q=d.getElementById("s50q"),chips=fl.querySelector(".s50chips"),cnt=fl.querySelector(".s50count"),cur="",secs=[];'
 'd.querySelectorAll("main section.blk").forEach(function(s){if(s.querySelector("tbody tr")&&!s.querySelector(".s50cmpt")&&!s.contains(fl)){var h=s.querySelector("h2");if(h)secs.push({s:s,id:h.id,n:h.textContent,r:s.querySelectorAll("tbody tr")})}});'
 'function chip(id,n){var c=d.createElement("button");c.type="button";c.textContent=n;c.setAttribute("data-id",id);c.addEventListener("click",function(){cur=id;run()});chips.appendChild(c)}'
 'chip("","All");secs.forEach(function(x){chip(x.id,x.n)});'
 'function run(){var w=q.value.toLowerCase().split(/\\s+/).filter(Boolean),tot=0,vis=0;'
 'chips.querySelectorAll("button").forEach(function(c){c.classList.toggle("on",c.getAttribute("data-id")===cur)});'
 'secs.forEach(function(x){var on=!cur||cur===x.id,v=0;x.r.forEach(function(r){var t=r.textContent.toLowerCase(),m=on&&w.every(function(k){return t.indexOf(k)>-1});r.hidden=!m;tot++;if(m)v++});vis+=v;x.s.hidden=(cur||w.length)?!v:false});'
 'cnt.textContent=(w.length||cur)?(vis?("Showing "+vis+" of "+tot+" rows."):"Nothing matches. Try a shorter word."):""}'
 'q.addEventListener("input",run);run()}'
 '});</script>')
for _p in ["/south-of-50/whats-coming/", "/south-of-50/directory/", "/south-of-50/villages/"]: QUEUE[_p]["sections"] += _JS2
# ---- monthly update sign-up (a separate opt-in from the contact form)
_SIGN = blk('<style>.s50sub{background:var(--stone);border:1px solid var(--line);border-left:4px solid var(--yel);border-radius:0 12px 12px 0;padding:24px;max-width:780px}'
 '.s50sub h2{font-size:26px !important;margin:0 0 6px !important}.s50sub p{margin:0 0 14px}.s50sub form{display:flex;flex-wrap:wrap;gap:10px;align-items:flex-end}'
 '.s50sub label{display:block;font-size:14px;font-weight:600;margin:0 0 6px}.s50sub .f{flex:1 1 240px}.s50sub input[type=email]{width:100%;font:inherit;font-size:17px;padding:11px 12px;border:1.5px solid #bbb;border-radius:8px;min-height:50px;background:#fff}'
 '.s50sub .fine{font-size:14px;color:var(--mute);margin:12px 0 0}</style>'
 '<div class="s50sub"><h2 id="monthly-update">Get the South of 50 update once a month</h2>'
 '<p>One short email a month. What opened, what was approved and how many homes were finished, each with its source.</p>'
 "<form action='https://api.web3forms.com/submit' name='south-of-50-update' method='POST'>"
 '<input type="hidden" name="access_key" value="15d8a1cf-91e6-41c7-a007-feb5318450eb"><input type="hidden" name="subject" value="South of 50 monthly update sign-up"><input type="hidden" name="from_name" value="folsomcosttoown.com">'
 '<input type="hidden" name="redirect" value="https://folsomcosttoown.com/thanks/"><input type="checkbox" name="botcheck" style="display:none" tabindex="-1" autocomplete="off">'
 '<div class="f"><label for="s50-e">Your email</label><input id="s50-e" name="email" type="email" required autocomplete="email"></div>'
 '<button class="btn btn-primary" type="submit">Sign me up</button></form>'
 '<p class="fine">Sent by Scott Kirk, Weichert, Realtors&reg; - Sierra Pacific Group, 705 Gold Lake Dr., Suite 250, Folsom, CA 95630. Reply "stop" to any issue and you are off the list. Your email is used for this update only. <a href="/privacy/">Privacy policy</a></p></div>')
for _p in ["/south-of-50/", "/south-of-50/whats-coming/"]: QUEUE[_p]["sections"] += _SIGN
place("/south-of-50/parks-and-trails/", ["jackrabbit-hill-park", "prospector-park", "trails", "crossing-50"], "parks", drop=["trails-old"])
place("/south-of-50/history/", ["moving-the-dirt"], "from-plan-to-first-house")
place("/south-of-50/whats-built/", ["fire-station-34"], "schools-parks-and-safety")
place("/south-of-50/schools/", ["granite-springs"], "what-opens-when")
place("/south-of-50/villages/", ["villages-on-the-way", "what-sold"], "carr-trust")
place("/south-of-50/villages/", ["compare"], "what-sold")
place("/south-of-50/villages/", ["which-fits"], "compare")
place("/south-of-50/", ["what-sold"], "what-it-costs")
place("/south-of-50/", ["explore"], "by-the-numbers")
place("/south-of-50/", ["monthly-update"], "latest")
place("/south-of-50/", ["cost-calculator"], "what-it-costs")
QUEUE["/south-of-50/"]["sections"] += _JS
# ---- motion layer on every page. Content is never hidden unless the script runs, and it switches off for readers who ask for less motion.
_MO = ('<style>.s50prog{position:fixed;left:0;top:0;height:4px;width:0;background:var(--yel,#f6c400);z-index:60;transition:width .12s linear}'
 '.mo-pre{opacity:0;transform:translateY(22px)}.mo-in{opacity:1;transform:none;transition:opacity .6s ease,transform .6s cubic-bezier(.2,.7,.2,1)}'
 '.mo-ph{display:block;overflow:hidden;cursor:zoom-in;line-height:0}.mo-ph img{transition:transform 1.8s cubic-bezier(.2,.7,.2,1);transform:scale(1.07)}.mo-ph.mo-on img{transform:scale(1)}'
 '@media(hover:hover){.mo-ph.mo-on:hover img{transform:scale(1.04);transition-duration:.5s}.seg-card{transition:transform .2s ease,box-shadow .2s ease}.seg-card:hover{transform:translateY(-4px);box-shadow:0 10px 24px rgba(0,0,0,.12)}'
 '.s50tile{transition:transform .2s ease}.s50tile:hover{transform:translateY(-3px)}}'
 '.s50lb{position:fixed;inset:0;background:rgba(0,0,0,.88);z-index:80;display:flex;flex-direction:column;align-items:center;justify-content:center;padding:16px;opacity:0;transition:opacity .25s ease;cursor:zoom-out}'
 '.s50lb.on{opacity:1}.s50lb img{max-width:100%;max-height:82vh;border-radius:10px;transform:scale(.96);transition:transform .25s ease}.s50lb.on img{transform:none}'
 '.s50lb p{color:#fff;font-size:16px;margin:14px 0 0;text-align:center;max-width:70ch}.s50lb button{position:absolute;top:12px;right:12px;font:inherit;font-size:16px;font-weight:700;padding:10px 16px;border-radius:999px;border:0;background:#fff;color:#111;cursor:pointer}'
 '.s50top{position:fixed;right:16px;bottom:16px;z-index:55;font:inherit;font-weight:700;font-size:15px;padding:11px 16px;border-radius:999px;border:0;background:#111;color:#fff;cursor:pointer;opacity:0;pointer-events:none;transform:translateY(10px);transition:opacity .25s ease,transform .25s ease}'
 '.s50top.on{opacity:1;pointer-events:auto;transform:none}'
 '.mo-bars .trk i{transform:scaleX(0);transform-origin:left center}.mo-bars.mo-go .trk i{transform:none;transition:transform 1.1s cubic-bezier(.2,.7,.2,1)}@media(prefers-reduced-motion:reduce){.mo-pre{opacity:1;transform:none}.mo-in,.mo-ph img,.s50lb,.s50lb img,.seg-card,.s50tile,.s50top{transition:none}.mo-ph img{transform:none}}</style>'
 '<script data-s50>document.addEventListener("DOMContentLoaded",function(){var d=document,w=window,m=d.querySelector("main")||d.body;'
 'var calm=w.matchMedia&&w.matchMedia("(prefers-reduced-motion: reduce)").matches,io="IntersectionObserver" in w;'
 # progress bar and back to top
 'var bar=d.createElement("div");bar.className="s50prog";bar.setAttribute("aria-hidden","true");d.body.appendChild(bar);'
 'var top=d.createElement("button");top.type="button";top.className="s50top";top.textContent="Back to top";d.body.appendChild(top);'
 'top.addEventListener("click",function(){w.scrollTo({top:0,behavior:calm?"auto":"smooth"})});'
 'var tick=0;function onS(){if(tick)return;tick=1;requestAnimationFrame(function(){tick=0;var h=d.documentElement.scrollHeight-w.innerHeight,y=w.scrollY||0;bar.style.width=(h>0?Math.min(100,y/h*100):0)+"%";top.classList.toggle("on",y>900)})}'
 'w.addEventListener("scroll",onS,{passive:true});onS();'
 # photos: wrap, settle in, tap to enlarge
 'var lb;var from;function shut(){if(!lb)return;var x=lb;lb=null;if(from&&from.focus)from.focus();x.classList.remove("on");setTimeout(function(){x.remove()},260);d.removeEventListener("keydown",key)}function key(e){if(e.key==="Escape")shut()}'
 'function open(img,cap){shut();lb=d.createElement("div");lb.className="s50lb";lb.setAttribute("role","dialog");lb.setAttribute("aria-modal","true");lb.setAttribute("aria-label","Larger photo");'
 'var b=d.createElement("button");b.type="button";b.textContent="Close";var i=d.createElement("img");i.src=img.currentSrc||img.src;i.alt=img.alt;lb.appendChild(b);lb.appendChild(i);'
 'if(cap){var p=d.createElement("p");p.textContent=cap;lb.appendChild(p)}lb.addEventListener("click",shut);lb.addEventListener("keydown",function(e){if(e.key==="Tab"){e.preventDefault();b.focus()}});d.body.appendChild(lb);d.addEventListener("keydown",key);requestAnimationFrame(function(){if(lb)lb.classList.add("on")});b.focus()}'
 'var phs=[];[].forEach.call(m.querySelectorAll("figure.s50mapfig > img"),function(img){if(!/\\.jpe?g($|\\?)/i.test(img.getAttribute("src")||""))return;'
 'var s=d.createElement("span");s.className="mo-ph";s.tabIndex=0;s.setAttribute("role","button");s.setAttribute("aria-label","Enlarge photo: "+(img.alt||"").split(".")[0]);img.parentNode.insertBefore(s,img);s.appendChild(img);'
 'var fc=s.parentNode.querySelector("figcaption"),cap=fc?fc.textContent:"";s.addEventListener("click",function(){from=s;open(img,cap)});s.addEventListener("keydown",function(e){if(e.key==="Enter"||e.key===" "){e.preventDefault();from=s;open(img,cap)}});phs.push(s)});'
 'if(calm||!io){phs.forEach(function(s){s.classList.add("mo-on")});return}'
 # reveal on scroll
 'var vh=w.innerHeight,els=[].slice.call(m.querySelectorAll("section.blk h2, section.blk figure, .s50tile, .seg-card, section.blk details, .s50sub"));'
 'var ob=new IntersectionObserver(function(es){es.forEach(function(e){if(!e.isIntersecting)return;var t=e.target;ob.unobserve(t);t.classList.add("mo-in");t.classList.remove("mo-pre");'
 'setTimeout(function(){t.classList.remove("mo-in");t.style.transitionDelay=""},1100)})},{rootMargin:"0px 0px -8% 0px"});function sweep(){[].forEach.call(m.querySelectorAll(".mo-pre"),function(t){var r=t.getBoundingClientRect();if(r.width&&r.top<w.innerHeight*.9){t.classList.add("mo-in");t.classList.remove("mo-pre")}})}w.addEventListener("click",function(){setTimeout(sweep,60)});var sw=0;w.addEventListener("scroll",function(){clearTimeout(sw);sw=setTimeout(sweep,250)},{passive:true});'
 'els.forEach(function(el){if(el.closest("[hidden]"))return;var r=el.getBoundingClientRect();if(r.top<vh*.95||!r.width)return;'
 'if(el.classList.contains("s50tile")||el.classList.contains("seg-card")){var k=[].indexOf.call(el.parentNode.children,el)%4;el.style.transitionDelay=(k*70)+"ms"}el.classList.add("mo-pre");ob.observe(el)});'
 'var po=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){po.unobserve(e.target);e.target.classList.add("mo-on")}})},{threshold:.25});phs.forEach(function(s){po.observe(s)});'
 '[].forEach.call(m.querySelectorAll(".s50bars"),function(x){var r=x.getBoundingClientRect();if(r.top<vh*.9||!r.width)return;x.classList.add("mo-bars");var bo=new IntersectionObserver(function(es){if(es[0].isIntersecting){bo.disconnect();x.classList.add("mo-go")}},{threshold:.3});bo.observe(x)});'
 # numbers count up
 'var co=new IntersectionObserver(function(es){es.forEach(function(e){if(!e.isIntersecting)return;var b=e.target;co.unobserve(b);var full=b.textContent,mm=full.match(/^(\\D*?)(\\d[\\d,]*)(\\.\\d+)?(.*)$/);if(!mm)return;'
 'var end=parseFloat(mm[2].replace(/,/g,"")+(mm[3]||"")),dec=mm[3]?mm[3].length-1:0,com=mm[2].indexOf(",")>-1;if(!(end>0)||(!com&&!dec&&end>=1900&&end<=2100))return;var t0=performance.now();'
 'b.style.fontVariantNumeric="tabular-nums";(function st(now){var p=Math.min(1,(now-t0)/1100),v=end*(1-Math.pow(1-p,3)),sv=dec?v.toFixed(dec):String(Math.round(v));if(com)sv=sv.replace(/\\B(?=(\\d{3})+(?!\\d))/g,",");'
 'if(p<1){b.textContent=mm[1]+sv+mm[4];requestAnimationFrame(st)}else b.textContent=full})(t0)})},{threshold:.6});[].forEach.call(m.querySelectorAll(".s50tile b"),function(b){if(!b.children.length)co.observe(b)});'
 # the aerial photos start playing once when they scroll into view
 'var g=d.getElementById("s50gr"),pl=g&&g.querySelector(".play");if(pl){var go=new IntersectionObserver(function(es){if(es[0].isIntersecting){go.disconnect();if(!g.dataset.touched)pl.click()}},{threshold:.6});go.observe(g);'
 'g.addEventListener("pointerdown",function(){g.dataset.touched="1"},true)}'
 '});</script>')
# ---- photo page, rings, pull lines and a left-to-right timeline (Dec 8, 2026)
_GAL = [  # file, alt, caption, link
 ("the-shops-at-folsom-ranch-sign.jpg", "The Shops at Folsom Ranch monument sign, with a covered patio and shops behind it.", "The Shops at Folsom Ranch", "/south-of-50/shopping-and-dining/"),
 ("capriottis-the-shops-at-folsom-ranch.jpg", "The Capriotti's Sandwich Shop storefront at The Shops.", "Capriotti's Sandwich Shop", "/south-of-50/shopping-and-dining/"),
 ("starbucks-the-shops-at-folsom-ranch.jpg", "A one-story tan and stone Starbucks building at The Shops.", "Starbucks", "/south-of-50/shopping-and-dining/"),
 ("golden-1-the-shops-at-folsom-ranch.jpg", "The Golden 1 Credit Union branch at The Shops.", "Golden 1 Credit Union", "/south-of-50/shopping-and-dining/"),
 ("uc-davis-health-folsom-sign.jpg", "The UC Davis Health Folsom Center for Health sign on a long stone wall.", "UC Davis Health", "/south-of-50/health-care/"),
 ("fire-station-34-street-view.jpg", "Folsom Fire Station 34, a red building with glass engine bay doors.", "Fire Station 34", "/south-of-50/whats-built/#fire-station-34"),
 ("mangini-ranch-elementary.jpg", "The front of Mangini Ranch Elementary School.", "Mangini Ranch Elementary", "/south-of-50/schools/"),
 ("alder-creek-elementary.jpg", "The front of Alder Creek Elementary School.", "Alder Creek Elementary", "/south-of-50/schools/"),
 ("prospector-park-sign.jpg", "The Prospector Park sign on a base of river rock.", "Prospector Park", "/south-of-50/parks-and-trails/"),
 ("prospector-park-playground.jpg", "The playground at Prospector Park, with a tube slide and shade sails.", "The playground at Prospector Park", "/south-of-50/parks-and-trails/"),
 ("prospector-park-basketball-court.jpg", "A blue and green basketball court at Prospector Park.", "The courts at Prospector Park", "/south-of-50/parks-and-trails/"),
 ("prospector-park-dredge-sculpture.jpg", "A rusted steel sculpture shaped like a gold dredge at Prospector Park.", "The dredge sculpture at Prospector Park", "/south-of-50/parks-and-trails/"),
 ("regency-at-folsom-ranch-entry.jpg", "The stone entry wall at Regency at Folsom Ranch.", "Regency at Folsom Ranch", "/south-of-50/55-plus/"),
 ("regency-at-folsom-ranch-entry-walk.jpg", "A curved sidewalk past the Regency at Folsom Ranch entry wall.", "The walk at the Regency entry", "/south-of-50/55-plus/"),
 ("white-rock-entry-monument.jpg", "A stone White Rock entry monument where a two-lane road splits.", "The White Rock entry monument", "/south-of-50/villages/"),
 ("atwell-at-folsom-ranch.jpg", "The Atwell at Folsom Ranch sign in front of apartment buildings.", "Atwell at Folsom Ranch", "/south-of-50/villages/#apartments"),
 ("mangini-place-apartments.jpg", "The Mangini Place Apartments sign on a stone base.", "Mangini Place Apartments", "/south-of-50/villages/#apartments"),
 ("the-white-rocks.jpg", "White quartz rocks on a grass hillside, with an interpretive sign in front.", "The White Rocks", "/south-of-50/history/"),
]
_gal_html = ('<style>.s50gal{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;max-width:none !important;margin:8px 0 0}.s50gal figure{margin:0}'
 '.s50gal img{aspect-ratio:3/2;object-fit:cover;height:auto}.s50gal figcaption{font-weight:600;color:var(--ink);font-size:15px}'
 '@media(max-width:800px){.s50gal{grid-template-columns:repeat(2,minmax(0,1fr))}}@media(max-width:460px){.s50gal{grid-template-columns:1fr}}</style>'
 '<h2 id="photos">South of 50 in photos</h2><p>I took these on Dec 8, 2026. Tap any photo to open it big, or tap the name to go to that page.</p><div class="s50gal">' +
 "".join(f'<figure class="s50mapfig"><img src="/south-of-50/{fn}" loading="lazy" alt="{alt}"><figcaption><a href="{href}">{cap}</a></figcaption></figure>' for fn, alt, cap, href in _GAL) + '</div>')
SUBNAV.append(("/south-of-50/photos/", "Photos"))
page("/south-of-50/photos/",
 "South of 50 in Photos: Folsom Ranch, December 2026",
 "Eighteen photos of Folsom south of Highway 50, taken in December 2026: The Shops at Folsom Ranch, Prospector Park, the schools, Fire Station 34, Regency and more.",
 "Photos", "South of 50 · Photos", "What does South of 50 look like?",
 "<strong>Here are 18 photos I took on Dec 8, 2026.</strong> The shops, the park, both schools, the fire station, the clinic and the neighborhood entries. I'm Scott Kirk, a Folsom broker, and each photo links to the page about that place.",
 ["<strong>Shops:</strong> The Shops at Folsom Ranch, on East Bidwell Street.", "<strong>Park:</strong> Prospector Park, next to Mangini Ranch Elementary.", "<strong>Schools:</strong> Mangini Ranch Elementary and Alder Creek Elementary."],
 '<h2 id="at-a-glance">Jump to</h2><ul class="qlinks"><li><a href="/south-of-50/shopping-and-dining/">Shopping and dining</a></li><li><a href="/south-of-50/parks-and-trails/">Parks and trails</a></li><li><a href="/south-of-50/schools/">Schools</a></li><li><a href="/south-of-50/villages/">Villages</a></li></ul>',
 blk(_gal_html, first=True),
 pairs([("Where is The Shops at Folsom Ranch?", "On East Bidwell Street at Alder Creek Parkway, just south of Highway 50 in Folsom."),
        ("Where is Prospector Park?", "At 4578 Sparrow Drive in Folsom, next to Mangini Ranch Elementary School.")]),
 CTA_H2, CTA_P, btn2=("#photos", "See the photos"))
_X_CSS = ('<style>.s50rings{display:flex;flex-wrap:wrap;gap:22px 34px;align-items:center;margin:22px 0 4px;max-width:none !important}.s50ring{display:flex;align-items:center;gap:16px}'
 '.s50ring svg{width:120px;height:120px;flex:none}.s50ring .trk{fill:none;stroke:var(--line);stroke-width:13}.s50ring .arc{fill:none;stroke:var(--yel);stroke-width:13;stroke-linecap:butt;transform:rotate(-90deg);transform-origin:60px 60px}'
 '.s50ring text{font-size:27px;font-weight:800;fill:currentColor;text-anchor:middle;dominant-baseline:central;letter-spacing:-.02em}.s50ring p{margin:0;font-size:16px;line-height:1.4;max-width:24ch}.s50ring p b{display:block;font-size:18px}'
 '.s50pullw{padding:34px 0;border-top:1px solid var(--line)}.s50pull{font-size:clamp(26px,4.2vw,44px);line-height:1.12;font-weight:800;letter-spacing:-.025em;margin:0;padding-left:20px;border-left:6px solid var(--yel);max-width:22ch}'
 '.s50hz{display:flex;gap:14px;overflow-x:auto;scroll-snap-type:x proximity;padding:4px 2px 14px;margin:18px 0 4px;max-width:none !important;-webkit-overflow-scrolling:touch}'
 '.s50hz article{flex:0 0 230px;scroll-snap-align:start;border:1px solid var(--line);border-top:4px solid var(--ink);border-radius:8px;background:#fff;overflow:hidden}.s50hz article.key{border-top-color:var(--yel)}'
 '.s50hz img{display:block;width:100%;height:120px;object-fit:cover}.s50hz .ph{height:120px;background:var(--stone);display:flex;align-items:center;justify-content:center;font-size:46px;font-weight:800;letter-spacing:-.03em;color:#c9c6bb}'
 '.s50hz div.t{padding:12px 14px 16px}.s50hz b{display:block;font-size:24px;letter-spacing:-.02em}.s50hz p{margin:4px 0 0;font-size:15px;line-height:1.4}.s50hzn{font-size:14px;color:var(--mute);margin:0}</style>')
def _ring(pct, big, sub):
    c = 2 * 3.14159265 * 47
    return (f'<div class="s50ring"><svg viewBox="0 0 120 120" aria-hidden="true"><circle class="trk" cx="60" cy="60" r="47"/><circle class="arc" cx="60" cy="60" r="47" stroke-dasharray="{c * pct / 100:.1f} {c:.1f}"/>'
            f'<text x="60" y="61">{round(pct)}%</text></svg><p><b>{big}</b>{sub}</p></div>')
def _rings(aria, items): return f'<div class="s50rings" role="img" aria-label="{aria}">' + "".join(_ring(*i) for i in items) + '</div>'
def _pull(path, hid, line):
    d = QUEUE[path]; s = d["sections"]; k = s.find(f'<h2 id="{hid}">')
    if k < 0: print("NO SECTION", path, hid); return
    j = s.rfind('<section class="blk"', 0, k)
    d["sections"] = s[:j] + f'<div class="s50pullw"><div class="wrap narrow"><p class="s50pull">{line}</p></div></div>' + s[j:]
QUEUE["/south-of-50/"]["sections"] = _X_CSS + QUEUE["/south-of-50/"]["sections"]
for _k in ("history", "selling", "parks-and-trails", "whats-built", "measure-w"): QUEUE[f"/south-of-50/{_k}/"]["sections"] = _X_CSS + QUEUE[f"/south-of-50/{_k}/"]["sections"]
add_fig("/south-of-50/", "how-big", _rings("43 percent of the approved homes are finished, and 87 percent of the lots mapped so far",
    [(4962 / 11461 * 100, "of the approved homes", "4,962 finished of 11,461 approved."), (4962 / 5719 * 100, "of the lots mapped so far", "4,962 finished of 5,719 mapped.")]))
add_fig("/south-of-50/whats-built/", "homes-by-community", _rings("87 percent of the lots mapped so far are finished", [(4962 / 5719 * 100, "of mapped lots are finished", "4,962 of 5,719, by the city's Nov 1, 2026 report.")]))
add_fig("/south-of-50/parks-and-trails/", "the-plan", _rings("30 percent of the area stays natural open space", [(30, "stays natural open space", "Over 1,000 acres, required by Measure W.")]))
add_fig("/south-of-50/selling/", "what-sold", _rings("63 percent of resales were single-story", [(66 / 105 * 100, "of resales were single-story", "66 of 105 sales in 12 months.")]))
_pull("/south-of-50/", "what-it-costs", "Every home south of 50 pays Mello-Roos.")
_pull("/south-of-50/history/", "what-measure-w-required", "Voters said yes in 2004. The first family moved in 14 years later.")
_pull("/south-of-50/selling/", "mello-roos", "A buyer who likes your house can also order a brand new one down the road.")
_pull("/south-of-50/parks-and-trails/", "parks", "More than 1,000 acres stay open for good.")
_pull("/south-of-50/whats-built/", "still-building", "4,962 homes and apartments finished. 227 more going up.")
_pull("/south-of-50/measure-w/", "what-it-means-for-a-homeowner", "Measure W didn't approve a single house.")
_HZ = [("2001", "The county commission says this is where Folsom will grow.", None, False), ("2004", "Folsom voters pass Measure W.", None, True),
       ("2011", "The City Council adopts the plan.", None, False), ("2012", "The land is annexed. It's still open grassland.", "south-of-50-aerial-2012-s.jpg", True),
       ("2017", "The first building permit for a home.", None, False), ("2018", "The first home is occupied.", "south-of-50-aerial-2018-s.jpg", True),
       ("2024", "Six years of building, seen from above.", "south-of-50-aerial-2024-s.jpg", False),
       ("2026", "From a satellite in November. Still building.", "south-of-50-aerial-2026-s.jpg", True)]
add_fig("/south-of-50/history/", "the-short-version", '<h3>Twenty years, left to right</h3><div class="s50hz" tabindex="0" role="group" aria-label="Timeline from 2001 to 2026. Scroll sideways.">' + "".join(
    f'<article{" class=key" if key else ""}>' + (f'<img src="/south-of-50/{im}" loading="lazy" alt="{"Satellite" if yr == "2026" else "Aerial"} photo of the land south of Highway 50 in {yr}.">' if im else f'<div class="ph" aria-hidden="true">{yr[2:]}</div>') +
    f'<div class="t"><b>{yr}</b><p>{tx}</p></div></article>' for yr, tx, im, key in _HZ) + '</div><p class="s50hzn">Swipe sideways. Aerial photos: USDA National Agriculture Imagery Program, public domain. 2026: contains modified Copernicus Sentinel data.</p>')
# ---- voice pass. Same facts, written the way Scott talks. Old line on the left, new line on the right. (started Dec 8, 2026)
_RES_OLD = "Regency is the 55 and over community, and every sale there was a single-story home. Russell Ranch had the highest median. Mangini Ranch had the lowest yearly cost, because few of its sales carried HOA dues."
_RES_NEW = "A few things stand out. Regency is the 55 and over community, and every one of its 46 sales was a single-story. Russell Ranch had the highest median price. Mangini Ranch came out cheapest to own by the year, mostly because few of the homes that sold there had HOA dues."
_NOTE_OLD = "These are sales on MetroList only. A new home bought straight from a builder often never goes on MetroList, so new-home sales are mostly not counted. Neighborhoods are matched from the MetroList subdivision field and assessor map pages, so treat each line as close, not exact. The yearly figure uses one real 2026-27 county tax bill per neighborhood. <a href=\"/method/\">See the method</a>."
_NOTE_NEW = "These are MetroList resales. Most homes bought straight from a builder aren't in here. <a href=\"/method/\">Here's the method</a>."
_VOICE = {
 "/south-of-50/": [
  ("<strong>It is Folsom's newest part of town, about 3,500 acres south of Highway 50.</strong> Builders and residents call it Folsom Ranch. The city calls it the Folsom Plan Area. 4,962 homes and apartments were finished as of Nov 1, 2026. Folsom broker Scott Kirk keeps this guide from city, school district and county records.",
   "<strong>South of 50 is the newest part of Folsom, about 3,500 acres on the far side of the freeway.</strong> Most people just call it Folsom Ranch. The city's name for it is the Folsom Plan Area, so you'll see both. The city had 4,962 homes and apartments finished on Nov 1, 2026, which puts it a little under halfway built. I'm Scott Kirk, a Folsom broker, and I keep this guide current from city, school district and county records."),
  (">South of 50 at a glance</h2>", ">The quick version</h2>"),
  ("The largest community. Both elementary schools, Prospector Park and most of the apartments are here.", "This is the big one. Both elementary schools, Prospector Park and most of the apartments are here."),
  ("West of East Bidwell Street. It includes Regency, the 55 and over community.", "West of East Bidwell Street. Regency, the 55 and over community, is part of it."),
  ("The city said in late 2023 that the area is approved for 11,461 homes and about 27,510 people. With 4,962 homes and apartments finished, it is a little under halfway there.",
   "It's approved for 11,461 homes and about 27,510 people. That's the city's figure from late 2023. With 4,962 homes and apartments finished, we're a little under halfway there."),
  ("These are three different records, not one running total. The 1,882 is a ceiling on what could be added, not homes that are planned or approved one by one.",
   "Keep in mind these are three different records, not one running total. The 1,882 is a ceiling on what could be added someday. It isn't a list of homes anyone has planned or approved."),
  ("One short email a month. What opened, what was approved and how many homes were finished, each with its source.", "I send one short email a month. What opened, what got approved and how many homes were finished, each with its source."),
  ("The first two rows count occupied homes. The last counts homes with a certificate of occupancy. They are close, but not the same measure.",
   "One thing to know. The first two rows count occupied homes and the last counts homes with a certificate of occupancy. They're close, but they aren't the same measure."),
  ("Every home south of 50 pays Mello-Roos. That is how the new roads, water lines and schools get paid for without billing the rest of Folsom. On sample 2026-27 bills, the district charges ran from $1,565 to $4,344 a year.",
   "Every home south of 50 pays Mello-Roos. That's how the new roads, water lines and schools get paid for without sending the bill to the rest of Folsom. On the sample 2026-27 bills, the district charges ran from $1,565 to $4,344 a year."),
  ("One real Sacramento County bill per neighborhood. Mello-Roos is set by home size and type, so a bigger or smaller home can pay more or less. The base tax rate south of 50 is 1.1921%, against 1.0831% north of 50.",
   "Those are sample bills, so a bigger or smaller home will pay more or less. The base tax rate is a little higher down here too, 1.1921% against 1.0831% north of 50."),
  ("Pick a neighborhood and type a price. The tool adds up the three yearly costs that come on top of the mortgage: property tax, Mello-Roos and district charges, and HOA dues.",
   "Pick a neighborhood and type in a price. It adds up the three yearly costs that sit on top of your mortgage: property tax, Mello-Roos and district charges, and HOA dues."),
  ("The price starts at the median resale price for the neighborhood. Change it to the home you are looking at.", "The price starts at the median resale price for that neighborhood. Change it to the home you're looking at."),
  (_RES_OLD, _RES_NEW), (_NOTE_OLD, _NOTE_NEW),
  ("They are the same place.", "They're the same place."),
  ("Send me the address or the neighborhood. I'll pull the tax bill, the Mello-Roos and the HOA dues and send you the yearly cost on one page. No charge.",
   "Send me the address, or just the neighborhood. I'll pull the tax bill, the Mello-Roos and the HOA dues and send you the yearly cost on one page. It's free."),
 ],
 "/south-of-50/selling/": [
  ("<strong>Three things. A builder is selling new homes near you, every buyer asks about Mello-Roos, and there are still few resales to compare to.</strong> 105 homes resold south of 50 in the 12 months through Oct 31, 2026. On Nov 1, 2026 the city listed 13 builders with new homes for sale.",
   "<strong>Three things make it different. You're selling next to a builder, every buyer is going to ask about Mello-Roos, and there aren't many resales yet to compare your home to.</strong> Only 105 homes resold south of 50 in the 12 months through Oct 31, 2026, and the city showed 13 builders with new homes for sale on Nov 1. I'm Scott Kirk, a Folsom broker. Here's how I'd think about it."),
  (">Selling south of 50 at a glance</h2>", ">The numbers a seller should know</h2>"),
  ("MetroList resales only. Builder-direct sales are mostly not counted.", "These are MetroList resales. Most homes bought straight from a builder never show up here."),
  (">What resold in the last 12 months</h2>", ">What actually resold in the last 12 months</h2>"),
  (_RES_OLD, _RES_NEW), (_NOTE_OLD, _NOTE_NEW),
  (">You are selling next to new homes</h2>", ">You're selling next to a sales office</h2>"),
  ("North of Highway 50, a resale mostly competes with other resales. South of 50, a buyer can also walk into a sales office and order a new home. That will be true for years. The area is a little under halfway built.",
   "North of the freeway, your competition is mostly the other resales on the market. South of 50 it's different. A buyer who likes your house can also walk into a sales office down the road and order a brand new one. That isn't going away soon, because the area is still a little under halfway built."),
  ("A builder can change a price or its terms any week. Before you set your price, look at what the builder nearest you is asking today for a home your size. Then look at what resold in your own neighborhood. Both numbers matter.",
   "A builder can change a price or its terms any week. So before you pick a number, look at what the builder closest to you is asking right now for a home your size. Then look at what has actually resold in your own neighborhood. You need both."),
  ("A resale has things a new home does not. The yard is in. The window coverings are up. The buyer can move in when escrow closes and does not wait on construction. Put those in the listing.",
   "The good news is a resale has things a new home doesn't. The yard is in. The window coverings are up. And the buyer gets the keys when escrow closes instead of waiting on construction. Say all of that in the listing."),
  ("Every home south of 50 pays Mello-Roos. Buyers ask about it early, and many compare the monthly cost, not just the price. A seller who can show the real bill takes the guessing out of it.",
   "Every home south of 50 pays Mello-Roos, and buyers know it. It's one of the first things they ask about. A lot of them aren't just comparing your price. They're comparing the monthly cost. So pull your tax bill before you list and have it ready. That takes the guessing out of it."),
  ("These are sample bills, one home in each neighborhood. Mello-Roos is set by home size and type, so your own bill can be higher or lower. Pull your 2026-27 county tax bill and have the district lines ready to hand to a buyer.",
   "These are sample bills, so yours could be higher or lower. Your own tax bill has the district lines on it. That's the page to hand a buyer."),
  (">Five things to do before you list</h2>", ">Five things I'd do before listing</h2>"),
  ("Know your Mello-Roos, your base tax and your HOA dues as one yearly number.", "Add up your Mello-Roos, your base property tax and your HOA dues. Know them as one yearly number."),
  ("Not the city. Your neighborhood, last 12 months, homes your size.", "Not Folsom as a whole. Your neighborhood, the last 12 months, homes about your size."),
  ("See what a new home your size is listed for today, and when it would be ready.", "Find out what a new home your size is listed for today, and how long a buyer would wait for it."),
  ("The first supermarket is planned for 2027. A buyer will ask what is close by.", "The first supermarket is planned for 2027. Buyers will ask what's close by, so know the answer."),
  ("These are steps, not promises about price or timing. Every sale is different.", "None of this is a promise about price or timing. Every sale is different."),
  (">If it was listed and did not sell</h2>", ">If it was listed and didn't sell</h2>"),
  ("It happens here too. Two guides on my blog walk through it, with Folsom numbers from MetroList.", "It happens down here too. I have two guides on my blog that walk through what to do next, with Folsom numbers from MetroList."),
  ("If you are 55 or older and thinking about a smaller home, Prop 19 may let you take your property tax base with you.", "If you're 55 or older and thinking about a smaller place, Prop 19 may let you take your property tax base with you."),
  (">Here is how that works</a>", ">Here's how that works</a>"),
  ("Send me your address. I'll pull your tax bill, the resales in your neighborhood and what the builders near you are asking, and send it back on one page. No charge.",
   "Send me your address. I'll pull your tax bill, the resales in your neighborhood and what the builders near you are asking today, and send it all back on one page. It's free."),
 ],
}
for _pth, _prs in _VOICE.items():
    _d = QUEUE[_pth]
    for _o, _n in _prs:
        _hit = 0
        for _f in ("answer", "panel", "sections", "cta_p", "cta_h2"):
            if _o in _d[_f]: _hit += _d[_f].count(_o); _d[_f] = _d[_f].replace(_o, _n)
        if not _hit: print("VOICE MISS", _pth, _o[:70])
# ---- said once, said short. Scott: "one real bill. never." and "the reader doesn't need everything explained." (Dec 8, 2026)
_PLAIN = [
 ("This is an estimate. The tax rate is the 2026-27 rate on bills south of 50. Mello-Roos and district charges come from one real bill per neighborhood and change with home size, type and phase. HOA dues are the median of the sales that had them. A new purchase can also bring a one-time supplemental tax bill. Consult your CPA for your own situation.",
  "This is an estimate, and your own bill will be different. Consult your CPA for your own situation."),
 (_NOTE_OLD, _NOTE_NEW),
 (" The yearly cost uses one real 2026-27 county tax bill per neighborhood.", ""), (" The yearly figure uses one real 2026-27 county tax bill per neighborhood.", ""),
 ("One real Sacramento County bill per neighborhood. Mello-Roos is set by home size and type, so a bigger or smaller home can pay more or less.", "These are sample bills, so a bigger or smaller home will pay more or less."),
 ("One real Sacramento County bill per neighborhood.", "Sample bills, one per neighborhood."),
 ("On one real 2026-27 county tax bill", "On a sample 2026-27 county tax bill"), ("on one real 2026-27 bill", "on a sample 2026-27 bill"),
 ("one real 2026-27 county tax bill", "a sample 2026-27 county tax bill"), ("one real bill", "a sample bill"),
 ("from real county tax bills", "from county tax bills"), ("come from real Sacramento County tax bills", "come from Sacramento County tax bills"), ("real 2026-27 county tax bills", "2026-27 county tax bills"),
]
def _plain(x):
    if isinstance(x, str):
        for _o, _n in _PLAIN: x = x.replace(_o, _n)
        return x
    if isinstance(x, (list, tuple)): return type(x)(_plain(v) for v in x)
    return x
for _d in QUEUE.values():
    for _f in ("title", "desc", "answer", "facts", "panel", "sections", "faqs", "cta_p"): _d[_f] = _plain(_d[_f])
# ---- voice, every page: first person, contractions, no pasted sign-off. Questions and answers at the bottom are left tight on purpose.
import re as _re
_VB = {"added": "added", "answers": "answer", "built": "built", "had": "had", "keeps": "keep", "pulled": "pulled", "put": "put", "read": "read", "summarized": "summarized", "tracks": "track"}
_CT = [(r"\bIt is\b", "It's"), (r"\bThat is\b", "That's"), (r"\bThey are\b", "They're"), (r"\bthey are\b", "they're"),
       (r"\bYou are\b", "You're"), (r"\byou are\b", "you're"), (r"\bHere is\b", "Here's"), (r"\bThere is\b", "There's"),
       (r"\bdoes not\b", "doesn't"), (r"\bdo not\b", "don't"), (r"\bDo not\b", "Don't"), (r"\bdid not\b", "didn't"), (r"\bis not\b", "isn't"), (r"\bare not\b", "aren't"),
       (r"\bwas not\b", "wasn't"), (r"\bwere not\b", "weren't"), (r"\bcannot\b", "can't"), (r"\bwill not\b", "won't"), (r"\bhas not\b", "hasn't"), (r"\bhave not\b", "haven't"),
       (r"\bI will\b", "I'll"), (r"\bWhat is\b(?! [A-Z])", "What's")]
def _human_text(t):
    for a, b in _CT: t = _re.sub(a, b, t)
    return t
def _human(x, first):
    if isinstance(x, (list, tuple)): return type(x)(_human(v, first) for v in x)
    if not isinstance(x, str): return x
    def vb(m):
        v = _VB[m.group(1)]
        if first[0]: first[0] = False; return "I'm Scott Kirk, a Folsom broker, and I " + v
        return "I " + v
    x = _re.sub(r"Folsom broker Scott Kirk (" + "|".join(_VB) + r")\b", vb, x)
    x = x.replace(" No charge.", " It's free.")
    x = x.replace("I keep this list and checks each place", "I keep this list and check each place")
    x = _re.sub(r'(<h2 id="at-a-glance">)(.+?) at a glance(</h2>)', r"\1\2, the quick version\3", x)
    out = []; skip = 0
    for part in _re.split(r"(<[^>]+>)", x):
        if part.startswith("<"):
            if _re.match(r"<(script|style|h1|h2|summary)\b", part): skip += 1
            elif _re.match(r"</(script|style|h1|h2|summary)>", part): skip = max(0, skip - 1)
            out.append(part)
        else: out.append(part if skip else _human_text(part))
    return "".join(out)
for _pth, _d in QUEUE.items():
    _first = ["I'm Scott Kirk, a Folsom broker" not in _d["answer"]]
    for _f in ("answer", "facts", "panel", "sections", "cta_p"): _d[_f] = _human(_d[_f], _first)
# ---- hand pass, page by page. Runs after the rules above, so the left side is the text as it stands then.
_V2 = {
 "/south-of-50/history/": [
  ("<strong>Folsom voters chose it in 2004.</strong> About two-thirds of them passed Measure W, which cleared the way for the city to annex the land south of Highway 50 and set the rules for building there. The first family moved in 14 years later, in 2018. I'm Scott Kirk, a Folsom broker, and I put this timeline together from city records.",
   "<strong>Folsom voters chose it, back in 2004.</strong> About two-thirds of them passed Measure W. That cleared the way for the city to annex the land south of Highway 50, and it set the rules for building there. It still took 14 years before the first family moved in, in 2018. I'm Scott Kirk, a Folsom broker, and I put this timeline together from city records."),
  ("For most of Folsom's history, Highway 50 was the south edge of town. The land past it sat outside the city limits. In 1999 the city started asking whether Folsom should grow there, and who should control it if it did.",
   "For most of Folsom's history, Highway 50 was the south edge of town. Everything past it was county land, outside the city limits. In 1999 the city started asking whether Folsom should grow there, and who should be in charge of it if it did."),
  ("One ranching name is still on the map. The city says the Russell name comes from a family that arrived in the Folsom area in the 1860s and built a large cattle operation.",
   "One ranching name is still on the map. The Russells came to the Folsom area in the 1860s and went into the cattle business, according to the city."),
  ("Measure W went to Folsom voters in November 2004. It did more than say yes to annexation. It wrote seven conditions into the city charter, covering water, transportation, open space, schools, the development plan, public notice and how the measure is carried out. The city history page highlights three.",
   "Measure W went to Folsom voters in November 2004, and it did a lot more than say yes to annexation. It wrote seven conditions into the city charter. Three of them matter most to a homeowner."),
  ("Those rules still shape what you see south of 50. The second one is why the area has its own Mello-Roos districts. New homes pay for the new roads, water and schools.",
   "You can still see those rules when you drive through. The second one is the reason the area has its own Mello-Roos districts. The new homes pay for the new roads, water and schools, so the rest of Folsom doesn't."),
  ("Homes could not start until the ground, roads and pipes were in.", "Nobody could build a house until the grading, roads and pipes were in."),
  ("These are builder announcements from the dates shown. They're not today's prices and they're not sale prices.", "These prices come from builder announcements on the dates shown. They aren't today's prices."),
 ],
 "/south-of-50/villages/": [
  ("<strong>The city lists 58 villages and apartment sites, in seven communities.</strong> That counts the twelve Toll Brothers phases as one. Mangini Ranch is the largest, then the Toll Brothers phases, then Russell Ranch. 47 are fully finished. I'm Scott Kirk, a Folsom broker, and I built this list from the City of Folsom building report as of Nov 1, 2026.",
   "<strong>There are 58 villages and apartment sites south of 50, grouped into seven communities.</strong> I'm counting the twelve Toll Brothers phases as one. Mangini Ranch is the biggest by far, then Toll Brothers, then Russell Ranch, and 47 of the 58 are completely finished. I'm Scott Kirk, a Folsom broker, and I built this list from the city's building report for Nov 1, 2026."),
  ("Toll Brothers sells these phases as Regency at Folsom Ranch, for buyers 55 and over, and Preserve at Folsom Ranch. The city report lists them by phase number, not by those names.",
   "You won't see these phase numbers on a sign. Toll Brothers sells them as Regency at Folsom Ranch, which is for buyers 55 and over, and Preserve at Folsom Ranch."),
  ("Regency is gated and limited to residents 55 and older. Its 18,000 square foot clubhouse opened in July 2023 with indoor and outdoor pools, a fitness center, and bocce and pickleball courts.",
   "Regency is gated and limited to residents 55 and older. The clubhouse is 18,000 square feet and opened in July 2023, with indoor and outdoor pools, a fitness center, and bocce and pickleball courts."),
  ("The city report lists Shawood as the builder for all 81 lots. Woodside Homes also sells homes here, as The Trails at Broadstone Estates.",
   "The city lists Shawood as the builder on all 81 lots. Woodside Homes sells here too, as The Trails at Broadstone Estates."),
  ("These are approved or filed, but not yet in the city building report. They're not in the counts above.", "These are approved or filed, but the city isn't counting them yet. They aren't in the numbers above."),
  ("Alder Creek alone is bigger than every community but Mangini Ranch. If Elliott Homes builds at Folsom Heights, it would be a new builder name south of 50.",
   "Alder Creek by itself is bigger than every community here except Mangini Ranch. And if Elliott Homes builds at Folsom Heights, that's a new builder name south of 50."),
  ("Pick any two. The numbers are the same ones in the tables on this page, set side by side.", "Pick any two and see them side by side."),
  ("Resale and cost figures exist for four neighborhoods. The Toll Brothers column shows Regency at Folsom Ranch, the part with resales. Consult your CPA for your own situation.",
   "Only four neighborhoods have resales to compare. For Toll Brothers, that's Regency. Consult your CPA for your own situation."),
  ("Four questions about the home. The answers rank the four neighborhoods that had resales, using the numbers on this page.", "Answer four questions about the home you want. It ranks the four neighborhoods that had resales."),
  ("This ranks neighborhoods by the homes that resold there. It's a starting point, not advice. Median prices are for resales, and a new home from a builder can cost more or less. Regency at Folsom Ranch is a 55 and over community with its own age rules. The city report doesn't break out new building for Regency alone, so it isn't counted as new here.",
   "It's a starting point, not advice. Prices are for resales, so a new home from a builder can cost more or less. Regency is 55 and over, with its own age rules."),
  ("Builders change what is for sale week to week. A builder not in the second table may still have homes for sale.", "What's for sale changes week to week, so a builder who isn't in the second table may still have homes."),
  ("Woodside Homes also sells in Broadstone Estates, as The Trails. The city report lists all 81 lots there under Shawood, so Woodside isn't counted above.", "Woodside Homes sells in Broadstone Estates too, as The Trails. The city puts all 81 lots there under Shawood, so Woodside isn't in the count above."),
  ("The city tracks land by phase and village number. Builders sell under their own names, and a name can change when a new builder takes over or a new phase opens. So a sales office name may not appear in the city report.",
   "The city tracks land by phase and village number. Builders sell under their own names, and those names change when a new builder takes over or a new phase opens. So the name on the sales office often isn't in the city's report at all."),
  ("If you have an address, that settles it. Send it over and I'll tell you the village, the builder and the tax bill.", "An address settles it. Send me one and I'll tell you the village, the builder and the tax bill."),
 ],
 "/south-of-50/whats-built/": [
  ("<strong>4,962 homes and apartments are finished.</strong> That's the city's count as of Nov 1, 2026, with 227 more under construction. Thirteen homebuilders have built here since the first permit in 2017. I'm Scott Kirk, a Folsom broker, and I read these numbers from the City of Folsom's monthly building report.",
   "<strong>4,962 homes and apartments are finished.</strong> That's the city's count for Nov 1, 2026, and another 227 were under construction. Thirteen homebuilders have built here since the first permit in 2017. I'm Scott Kirk, a Folsom broker, and I take these numbers from the city's monthly building report."),
  ("Thirteen homebuilders have built for-sale homes south of 50. Lennar, Toll Brothers and Tri Pointe Homes have the most lots.", "Thirteen builders have put up for-sale homes south of 50. Lennar, Toll Brothers and Tri Pointe Homes have the most lots."),
  ("Most villages are done. As of Nov 1, 2026 the city showed homes under construction in five places.", "Most of the villages are done. On Nov 1, 2026 the city showed homes going up in just five places."),
  ("Middle school students go to Folsom Middle and high school students go to Folsom High, both north of 50, until new campuses open. The school district plans a third elementary school, Rocky Ridge, for 2028. Its dates depend on home sales and funding.",
   "For now, middle schoolers go to Folsom Middle and high schoolers go to Folsom High. Both are north of 50. The district plans a third elementary school, Rocky Ridge, for 2028, and says that date depends on home sales and funding."),
  ("Fire Station 34 is at 3255 Westwood Drive. It's the city's sixth fire station and the first one south of the freeway. The city broke ground on June 29, 2023 and built it in about 15 months. It opened on Sept 26, 2024.",
   "Fire Station 34 is at 3255 Westwood Drive. It's the city's sixth fire station and the first one south of the freeway. The city broke ground on June 29, 2023 and it opened about 15 months later, on Sept 26, 2024."),
  ("The first supermarket is still to come. Safeway is signed as the anchor of Alder Creek Marketplace, across the street, with opening planned for fall 2027.", "There's still no supermarket. Safeway has signed on as the anchor of Alder Creek Marketplace, across the street, and the plan is to open in fall 2027."),
  ("Inside the area, the city counts a $250 million investment in the main roads, water and sewer, dated 2015.", "Inside the area, the city puts the main roads, water and sewer at a $250 million investment, dated 2015."),
 ],
 "/south-of-50/55-plus/": [
  ("<strong>Yes. Regency at Folsom Ranch, by Toll Brothers.</strong> It's marketed as a 55 and over active-adult community with single-story designs. 46 homes resold there in the 12 months through Oct 31, 2026, at a median of $736,950.",
   "<strong>Yes. It's Regency at Folsom Ranch, by Toll Brothers.</strong> It's a 55 and over community with single-story designs. 46 homes resold there in the 12 months through Oct 31, 2026, at a median price of $736,950. I'm Scott Kirk, a Folsom broker."),
  ("Regency is by Toll Brothers. It's marketed as a 55 and over active-adult community with single-story designs. Of the four South of 50 neighborhoods with resales, it had the most sales and the lowest median price.",
   "Of the four neighborhoods south of 50 with resales, Regency had the most sales and the lowest median price."),
  ("MetroList reports the dues, not what they cover. Ask the homeowners association for its current budget and rules, including the age rules, before you buy.",
   "MetroList shows the dues but not what they cover. Before you buy, ask the homeowners association for its current budget and its rules, including the age rules."),
  ("That $1,565 was the lowest of the four sample bills south of 50. Add the base tax of 1.1921% of the price and HOA dues of $286 a month, and the yearly total at the median price comes to about $13,782, or $1,148 a month.",
   "That $1,565 was the lowest of the four sample bills south of 50. Add property tax at 1.1921% of the price and HOA dues of $286 a month, and a home at the median price runs about $13,782 a year. That's $1,148 a month on top of the mortgage."),
  ("One sample bill. Mello-Roos is set by home size and type. Consult your CPA for your own situation.", "Your own bill will be different. Consult your CPA for your own situation."),
  ("If the new home costs more than the one you sold, the difference is added to your tax base. Mello-Roos and HOA dues are separate and aren't reduced by Prop 19.",
   "If the new home costs more than the one you sold, the difference gets added to your tax base. Prop 19 doesn't touch Mello-Roos or HOA dues. You pay those either way."),
 ],
}
def _apply_v2():
    for _pth, _prs in _V2.items():
        _d = QUEUE[_pth]
        for _o, _n in _prs:
            _hit = 0
            for _f in ("answer", "panel", "sections", "cta_p"):
                if _o in _d[_f]: _hit += 1; _d[_f] = _d[_f].replace(_o, _n)
            if not _hit: print("V2 MISS", _pth, _o[:70])
_V2.update({
 "/south-of-50/schools/": [
  ("<strong>Two elementary schools are open: Mangini Ranch and Alder Creek.</strong> Middle school students go to Folsom Middle and high school students go to Folsom High, both north of 50, until new campuses open. I'm Scott Kirk, a Folsom broker, and I pulled this from the Folsom Cordova Unified School District.",
   "<strong>Two elementary schools are open, Mangini Ranch and Alder Creek.</strong> For now, middle schoolers go to Folsom Middle and high schoolers go to Folsom High, both north of 50. That changes when the new campuses open. I'm Scott Kirk, a Folsom broker, and I pulled this from the Folsom Cordova Unified School District."),
  ("If an elementary school fills up, the district says overflow students are bused to another district elementary school with room.", "If one of them fills up, the district buses the overflow to another elementary school that has room."),
  ("The district says every planned date depends on home sales, buildout and funding. Treat them as targets, not promises.", "Every one of these dates depends on home sales and funding, according to the district. Think of them as targets."),
  ("Folsom Times reported that the school district calls it Granite Springs Elementary. I found no opening date.", "The district is calling it Granite Springs Elementary, Folsom Times reported. There's no opening date yet."),
  ("Measure W, the 2004 charter measure, required a plan to fund and build the schools the new area needs. It says residents north of Highway 50 aren't to pay for them, and existing schools aren't to be overcrowded.",
   "Measure W required a plan to pay for and build the schools this area needs. It also says people north of Highway 50 don't pay for them, and existing schools don't get overcrowded to make room."),
  ("For a buyer, that shows up on the tax bill.", "For a buyer, that's part of what shows up on the tax bill."),
  ("School assignments can change as new schools open and others fill. Don't rely on a listing or a builder flyer. Check the address with the district before you write an offer.",
   "School assignments change as new schools open and others fill up. Don't go by a listing or a builder's flyer. Check the address with the district before you write an offer."),
 ],
 "/south-of-50/parks-and-trails/": [
  ("<strong>One park is open and eight more are planned.</strong> Prospector Park opened first, next to Mangini Ranch Elementary. More than 30 percent of the area, over 1,000 acres, is permanently protected open space, with more than 30 miles of paths and trails in the plan. I'm Scott Kirk, a Folsom broker, and I pulled this from City of Folsom records.",
   "<strong>One park is open and eight more are planned.</strong> Prospector Park was first, right next to Mangini Ranch Elementary. More than 30 percent of the area is permanently protected open space. That's over 1,000 acres, and the plan has more than 30 miles of paths and trails running through it. I'm Scott Kirk, a Folsom broker, and I pulled this from City of Folsom records."),
  ("The open space isn't leftover land. Measure W required that 30 percent of the area stay natural, and yards, golf courses and active parks don't count toward it. The city says the protected land includes woodlands, Alder Creek, streams, wetlands, ponds and hillsides.",
   "The open space isn't leftover land. Measure W required 30 percent of the area to stay natural, and yards, golf courses and ball fields don't count toward it. What's protected is the good stuff: oak woodlands, Alder Creek, wetlands, ponds and hillsides."),
  ("The name came from residents. The city got 131 suggestions, and ten of them had a rabbit in the name. Staff said black-tailed jackrabbits live on the site.", "Residents picked the name. The city got 131 suggestions and ten of them had a rabbit in them. Staff said black-tailed jackrabbits live on the site."),
  ("Today the trails north and south of the freeway don't connect. The city plans an undercrossing beneath Highway 50 along Placerville Road to link them. A city project manager said it would let a rider go from the American River Bike Trail all the way to White Rock Road.",
   "Right now the trails north and south of the freeway don't connect. The city plans to fix that with an undercrossing beneath Highway 50 along Placerville Road. Once it's in, you could ride from the American River Bike Trail all the way to White Rock Road, a city project manager said."),
  ("The city page doesn't show when each entry was last updated, so dates here are the city's listed targets, not promises.", "The dates here are the city's targets."),
  ("The city's current page says more than 130 acres of parks, so the park plan has grown since.", "The city now says more than 130 acres of parks, so the plan has grown since."),
 ],
 "/south-of-50/shopping-and-dining/": [
  ("<strong>At The Shops at Folsom Ranch, on East Bidwell Street at Alder Creek Parkway.</strong> Capriotti's, Slice House, Bento Box, Habit Burger and Starbucks are open there, with a gas station, a Golden 1 branch and a vet. The first supermarket, Safeway, is planned across the street for fall 2027. I'm Scott Kirk, a Folsom broker, and I keep this list and check each place.",
   "<strong>Right now it's The Shops at Folsom Ranch, on East Bidwell Street at Alder Creek Parkway.</strong> Capriotti's, Slice House, Bento Box, Habit Burger and Starbucks are open there, along with a gas station, a Golden 1 branch and a vet. There's no supermarket yet. Safeway is planned across the street for fall 2027. I'm Scott Kirk, a Folsom broker, and I keep this list and check each place."),
  ("Habit Burger opened July 16, 2025, per the trade press. Starbucks was announced in 2023 as a 2,200 square foot store with a drive-thru. Starbucks and Chevron show as open on their current business listings, checked Dec 3, 2026. I found no opening date on file for either.",
   "Habit Burger opened July 16, 2025. Starbucks was announced in 2023 as a 2,200 square foot store with a drive-thru. Starbucks and Chevron are both open. I couldn't find an opening date for either one."),
  ("Tenants the developer has announced: Safeway and a Safeway fuel station, Chipotle, MOD Pizza, Jersey Mike's, Paris Baguette, Nail Chateau II, Jet Set Pilates, Next Health, SAFE Credit Union, BMO and Pacific Dental Services. None are open yet.",
   "Here's who the developer has announced so far: Safeway and a Safeway fuel station, Chipotle, MOD Pizza, Jersey Mike's, Paris Baguette, Nail Chateau II, Jet Set Pilates, Next Health, SAFE Credit Union, BMO and Pacific Dental Services. None of them are open yet."),
  ("No shops there were confirmed open when this page was checked.", "Nothing there is open yet that I could confirm."),
  ("Groceries and most everyday shopping are a short drive north across Highway 50, along East Bidwell Street and Iron Point Road.", "Until then, groceries and most everyday shopping are a short drive north across Highway 50, along East Bidwell Street and Iron Point Road."),
 ],
 "/south-of-50/health-care/": [
  ("<strong>The UC Davis Health Folsom Medical Care Clinic, open since Sept 2, 2025.</strong> It's a three-story, 114,000 square foot building at 14264 Innovation Drive with primary care, specialists, imaging and cancer infusion. Dignity Health has a medical center planned nearby. I'm Scott Kirk, a Folsom broker, and I pulled this from UC Davis Health and city records.",
   "<strong>Yes. The UC Davis Health Folsom Medical Care Clinic has been open since Sept 2, 2025.</strong> It's a three-story, 114,000 square foot building at 14264 Innovation Drive, with primary care, specialists, imaging and cancer infusion all in one place. Dignity Health is building nearby too. I'm Scott Kirk, a Folsom broker, and I pulled this from UC Davis Health and city records."),
  ("The city's hospital, Dignity Health Mercy Hospital of Folsom, is at 1650 Creekside Drive, north of Highway 50. So are the Kaiser Permanente Folsom Medical Offices at 2155 Iron Point Road, which list urgent care and a pharmacy.",
   "Folsom's hospital is Dignity Health Mercy Hospital of Folsom, at 1650 Creekside Drive, north of Highway 50. Kaiser Permanente's Folsom Medical Offices are north of 50 too, at 2155 Iron Point Road, with urgent care and a pharmacy."),
 ],
 "/south-of-50/roads/": [
  ("White Rock Road is the south edge of the area. It's being rebuilt, piece by piece, as part of the Capital SouthEast Connector, a 34-mile expressway planned from Interstate 5 in Elk Grove to Highway 50 in El Dorado Hills.",
   "White Rock Road is the south edge of the area, and it's being rebuilt a piece at a time. It's part of the Capital SouthEast Connector, a 34-mile expressway planned from Interstate 5 in Elk Grove to Highway 50 in El Dorado Hills."),
  ("The city planned it as a dedicated transit corridor, so local trips have a way across that isn't the freeway. The city says the corridor is meant to link to regional light rail, with local bus routes inside the area.",
   "The city planned it as a transit corridor, so you can get across the area without getting on the freeway. It's meant to tie into light rail someday, with local bus routes inside the area."),
  ("The landowners and the new neighborhoods do. Measure W says residents north of Highway 50 may not be charged fees for the new transportation work that serves the area. The city says Plan Area landowners are funding the improvements.",
   "The landowners and the new neighborhoods do. Under Measure W, people north of Highway 50 can't be charged for the road work that serves this area."),
  ("Neither is described as running south of Highway 50.", "Neither one is listed as running south of Highway 50."),
  ("SacRT also lists an on-demand shuttle called SacRT Flex, but the page doesn't show its service area. Check with SacRT before counting on it.", "SacRT also has an on-demand shuttle called SacRT Flex, but its page doesn't show where it runs. Check with SacRT before you count on it."),
 ],
})
_V2.update({
 "/south-of-50/measure-w/": [
  ("<strong>Seven things, written into the city charter in 2004.</strong> The big three for a homeowner: a new water supply, no bill to the rest of Folsom for the new roads and schools, and 30 percent of the land kept as natural open space. I'm Scott Kirk, a Folsom broker, and I summarized the conditions from the city's own Measure W document.",
   "<strong>Seven things, and voters wrote all of them into the city charter in 2004.</strong> Three matter most if you own a home here. The area had to find its own water. The rest of Folsom couldn't be billed for the new roads and schools. And 30 percent of the land had to stay natural open space. I'm Scott Kirk, a Folsom broker, and I summarized these from the city's own Measure W document."),
  ("Measure W didn't approve a single house. It said what the city had to do before the county boundary commission, LAFCO, could approve annexing the land. Here are the seven conditions.",
   "Measure W didn't approve a single house. It laid out what the city had to get done before the county boundary commission, LAFCO, could approve annexing the land. Here are all seven."),
  ("<strong>You pay for your own roads, water and schools.</strong> Conditions A, B and D say the rest of Folsom can't be billed for the new area. That's why homes south of 50 carry Mello-Roos districts.",
   "<strong>You pay for your own roads, water and schools.</strong> Conditions A, B and D say the rest of Folsom can't be billed for the new area. That's where the Mello-Roos on your tax bill comes from."),
  ("<strong>The open hills are meant to stay.</strong> Condition C sets aside 30 percent of the land as natural open space. Parks and yards don't count toward it, so the open space is on top of the parks.",
   "<strong>The open hills are meant to stay.</strong> Condition C sets aside 30 percent of the land as natural open space. Parks and yards don't count toward that, so the open space is on top of the parks, not instead of them."),
  ("The city's own records give two figures for the yes vote.", "The city's own records don't quite agree on the yes vote."),
  ("Folsom has rights to water stored in Folsom Reservoir. The city says those rights go largely unused in a typical year.", "Folsom has rights to water stored in Folsom Reservoir, and in a typical year much of it goes unused, according to the city."),
  ("The city says Plan Area landowners funded about $8 million for its Water System Optimization Review Program. That program paid for conservation work, leak and loss detection and repairs to the water system, at no cost to existing water customers.",
   "The landowners south of 50 did. They put about $8 million into the city's Water System Optimization Review Program, which paid for conservation work, leak detection and repairs. The city says it cost existing water customers nothing."),
  ("Yes. The city says it went to Sacramento Superior Court to validate the water supply plan and agreement. The court found the agreement lawful, valid and enforceable, and consistent with Measure W.",
   "Yes. The city took the water supply plan to Sacramento Superior Court to have it validated. The court found the agreement lawful, valid and enforceable, and consistent with Measure W."),
  ("The city's page doesn't give water volumes, and it doesn't say whether rates for existing customers change. For those, see the city's Urban Water Management Plan or ask the Utilities Department.",
   "The city's page doesn't give water volumes or say anything about rates. For those, look at the city's Urban Water Management Plan or ask the Utilities Department."),
 ],
 "/south-of-50/whats-coming/": [
  ("<strong>The first supermarket, three more schools and more than 1,400 new home lots.</strong> Safeway is planned for fall 2027. A third elementary school is scheduled for 2028, with a high school and a middle school to follow. I'm Scott Kirk, a Folsom broker, and I track each project by its city or district record.",
   "<strong>A supermarket, three more schools and more than 1,400 new home lots.</strong> Safeway comes first, planned for fall 2027. A third elementary school is scheduled for 2028, and a high school and a middle school follow after that. I'm Scott Kirk, a Folsom broker, and I track each project by its city or school district record."),
  ("Dates come from the developer or the school district and can move.", "These dates come from the developer or the school district, and they can move."),
  ("Developers and the school district set these dates, and they can move. Each row on this page shows its stage and where it came from.", "Every row below shows what stage the project is in and where I got it."),
  ("The city also raised how much housing the plan allows. On Aug 27, 2024 the City Council approved changes that allow more homes in the Town Center and other targeted spots.", "The city has also made room for more housing. On Aug 27, 2024 the City Council approved changes that allow more homes in the Town Center and a few other spots."),
  ("Road projects depend on funding. The city and the Connector agency post updates as money is secured.", "Road projects move when the money shows up. The city and the Connector agency post updates as funding comes in."),
  ("The city says the land is closed to the public and that the public isn't currently at risk.", "The land is closed to the public, and the city says the public isn't currently at risk."),
  ("This is at the far southwest corner. The homes built so far are on the east side of the area.", "Keep in mind where this is. It's the far southwest corner, and the homes built so far are on the east side."),
  ("That's the filing as reported in December 2023. I found no newer public record of where it stands.", "That's as of December 2023. I haven't found anything newer on where it stands."),
 ],
 "/south-of-50/annexation/": [
  ("<strong>A county commission voted it in on Jan 18, 2012.</strong> The vote was unanimous. It capped a process that started with a study in 1998, a first approval in 2001 and a public vote in 2004. Before that day the land was unincorporated Sacramento County. I'm Scott Kirk, a Folsom broker, and I put this record together from LAFCO, city and state filings.",
   "<strong>A county commission voted it in on Jan 18, 2012, and the vote was unanimous.</strong> It took a long time to get there. The study started in 1998, the first approval came in 2001 and Folsom voters weighed in in 2004. Until that day in 2012 the land was unincorporated Sacramento County. I'm Scott Kirk, a Folsom broker, and I put this record together from LAFCO, city and state filings."),
  ("A city can't just take in land. In California a county commission called LAFCO decides. It takes two votes, years apart.", "A city can't just take in land. In California a county commission called LAFCO decides, and it takes two votes that can be years apart."),
  ("South of 50 took almost 11 years to get from the first vote to the second. Folsom voters added a step of their own in between. That was Measure W.", "South of 50 took almost 11 years to get from the first vote to the second. In between, Folsom voters added a step of their own. That was Measure W."),
  ("The sphere vote came with homework. LAFCO's own findings list five plans the city had to finish before it could annex.", "The 2001 vote came with homework. LAFCO listed five plans the city had to finish before it could annex."),
  ("Annexation moved more than a line on a map. LAFCO's findings describe a swap of who serves the land.", "Annexation moved more than a line on a map. It changed who serves the land."),
  ("The findings describe these changes as proposed. LAFCO approved the annexation on Jan 18, 2012. I haven't read the recorded certificate, so I can't give the exact day the change took legal effect.",
   "I haven't read the recorded certificate, so I can't give you the exact day the change took legal effect."),
  ("You will see five different sizes for the same land. None is wrong. Each record measured something a little different.", "You'll see five different sizes for the same land, and none of them is wrong. Each record measured something a little different."),
  ("Measure W said people already living in Folsom would not pay for it. That's why the area has its own Mello-Roos districts and fees.", "Measure W said people already living in Folsom wouldn't pay for it. That's why the area has its own Mello-Roos districts and fees."),
 ],
 "/south-of-50/mello-roos-end/": [
  ("<strong>Not soon. The bond end dates on file run from 2050 to 2059, and part of the tax isn't tied to the bonds.</strong> The answer depends on which districts your home is in. Most homes south of 50 pay two or three.",
   "<strong>Not soon. The bond end dates on file run from 2050 to 2059, and part of the tax isn't tied to the bonds at all.</strong> It depends on which districts your home is in, and most homes south of 50 are in two or three. I'm Scott Kirk, a Folsom broker."),
  ("Mello-Roos isn't one tax. It's a set of districts, and most homes south of 50 pay two or three of them. Each district has its own bonds and its own end date.", "Mello-Roos isn't one tax. It's a stack of districts, and each one has its own bonds and its own end date."),
  ("\"No end date in the documents found\" means I read the documents listed on the <a href=\"/mello-roos/\">Mello-Roos page</a> and didn't find one. It doesn't mean the tax never ends. The page links each document and the page number.",
   "\"No end date in the documents found\" means I read the documents on the <a href=\"/mello-roos/\">Mello-Roos page</a> and didn't find one. It doesn't mean the tax never ends."),
  ("They come from the documents on file on Nov 4, 2026. Read the newest bond document for your district before you count on a date.", "These dates come from the documents on file on Nov 4, 2026. Read the newest bond document for your district before you count on one."),
  ("Your county tax bill lists each district on its own line, under direct levies. Match the names on your bill to the table above. If your neighborhood isn't one of the four here, send me the address and I'll read the bill for you.",
   "Your county tax bill lists each district on its own line, under direct levies. Match those names to the table above. If your neighborhood isn't one of the four here, send me the address and I'll read the bill for you."),
 ],
})
_V2.update({
 "/south-of-50/directory/": [
  ("Builders change what is for sale week to week. Check the builder page for today's homes and prices.", "What's for sale changes week to week, so check the builder's page for today's homes and prices."),
  ("The school district says the planned dates depend on home sales, buildout and funding.", "The planned dates depend on home sales and funding, according to the district."),
  ("These are the records this guide is built from. They're the best place to check anything for yourself.", "These are the records I built this guide from. If you want to check something yourself, start here."),
 ],
 "/south-of-50/sources/": [
  ("<strong>From public records, each one named and dated.</strong> City of Folsom reports, the school district, the Connector agency, Sacramento County tax bills and a short list of news stories. I'm Scott Kirk, a Folsom broker, and I keep the guide. The records below were read on Dec 3, 2026.",
   "<strong>From public records, and every one is named and dated.</strong> That's City of Folsom reports, the school district, the Connector agency, Sacramento County tax bills and a short list of news stories. I'm Scott Kirk, a Folsom broker, and I keep the guide."),
  (">Tell Scott</a> and it gets checked.", ">Tell me</a> and I'll check it."),
 ],
 "/south-of-50/glossary/": [
  ("Thirteen terms that come up when you read about Folsom south of Highway 50. Each one links to the page where the records are.", "These are the thirteen terms that trip people up south of 50."),
 ],
})
_apply_v2()
# ---- look: a photo across the top of every page, dark bands, icons on the cards, photos by the map (Dec 8, 2026)
_BN = {  # page: (file, alt, vertical focus, credit)
 "": ("the-shops-at-folsom-ranch-sign.jpg", "The Shops at Folsom Ranch monument sign, with a covered patio and shops behind it under a blue sky.", "42%", ""),
 "history": ("south-of-50-aerial-2024-s.jpg", "Aerial photo of Folsom south of Highway 50 in June 2024, with new neighborhoods across former ranch land.", "40%", "USDA NAIP, June 14, 2024"),
 "measure-w": ("the-white-rocks.jpg", "White quartz rocks on an open grass hillside south of Highway 50, with homes on the ridge above.", "40%", ""),
 "annexation": ("south-of-50-aerial-2012-s.jpg", "Aerial photo of the land south of Highway 50 in June 2012, open grassland before any homes were built.", "40%", "USDA NAIP, June 28, 2012"),
 "whats-built": ("fire-station-34-street-view.jpg", "Folsom Fire Station 34, a red building with glass engine bay doors and the number 34 on its tower.", "45%", ""),
 "whats-coming": ("south-of-50-aerial-2020-s.jpg", "Aerial photo of Folsom south of Highway 50 in June 2020, with built neighborhoods next to open land still to be developed.", "70%", "USDA NAIP, June 17, 2020"),
 "schools": ("alder-creek-elementary.jpg", "The front of Alder Creek Elementary School, a gray building with a flagpole.", "45%", ""),
 "parks-and-trails": ("prospector-park-playground.jpg", "The playground at Prospector Park, with a gray tube slide, rope climbing towers and orange shade sails.", "55%", ""),
 "roads": ("white-rock-entry-monument.jpg", "A two-lane road curving around a stone entry monument south of Highway 50, with homes on the hill.", "60%", ""),
 "shopping-and-dining": ("capriottis-the-shops-at-folsom-ranch.jpg", "The Capriotti's Sandwich Shop storefront at The Shops at Folsom Ranch.", "40%", ""),
 "health-care": ("uc-davis-health-folsom-sign.jpg", "The UC Davis Health Folsom Center for Health sign on a long stone wall, with grass hills behind it.", "55%", ""),
 "villages": ("atwell-at-folsom-ranch.jpg", "The Atwell at Folsom Ranch sign in front of three-story apartment buildings in white, gray and blue.", "60%", ""),
 "directory": ("golden-1-the-shops-at-folsom-ranch.jpg", "Storefronts at The Shops at Folsom Ranch, with a Golden 1 Credit Union branch in front.", "45%", ""),
 "selling": ("mangini-place-apartments.jpg", "The Mangini Place Apartments sign on a stone base, with cream and green buildings behind a fence.", "55%", ""),
 "mello-roos-end": ("prospector-park-sign.jpg", "The Prospector Park sign on a base of river rock, with homes and the playground behind it.", "55%", ""),
 "55-plus": ("regency-at-folsom-ranch-entry.jpg", "The stone entry wall at Regency at Folsom Ranch, with olive trees behind it.", "60%", ""),
 "glossary": ("prospector-park-dredge-sculpture.jpg", "A rusted steel sculpture shaped like a gold dredge at Prospector Park.", "55%", ""),
 "photos": ("starbucks-the-shops-at-folsom-ranch.jpg", "A one-story tan and stone Starbucks building at The Shops at Folsom Ranch under a blue sky.", "40%", ""),
 "sources": ("south-of-50-aerial-2018-s.jpg", "Aerial photo of Folsom south of Highway 50 in July 2018, with the first streets and graded lots.", "45%", "USDA NAIP, July 14, 2018"),
}
def _band(path):
    k = path.strip("/").split("/")[-1] if path != "/south-of-50/" else ""
    if k not in _BN: return ""
    fn, alt, pos, cr = _BN[k]
    c = f'<figcaption>Photo: {cr}</figcaption>' if cr else ''
    return (f'<figure class="s50band{" s50hero" if k == "" else ""}"><img src="/south-of-50/{fn}" alt="{alt}" width="1200" height="675" fetchpriority="high" decoding="async" style="object-position:50% {pos}">{c}</figure>\n')
_LOOK_CSS = ('<style>.s50band{margin:0;position:relative;height:clamp(170px,26vw,340px);overflow:hidden;background:#1b1b1c}.s50band.s50hero{height:clamp(220px,36vw,470px)}'
 '.s50band img{width:100%;height:100%;object-fit:cover;display:block}.s50band::after{content:"";position:absolute;left:0;right:0;bottom:0;height:5px;background:var(--yel)}'
 '.s50band figcaption{position:absolute;right:10px;bottom:12px;font-size:12px;color:#fff;background:rgba(0,0,0,.55);padding:3px 8px;border-radius:4px}'
 '@keyframes s50drift{from{transform:scale(1.02)}to{transform:scale(1.12) translateY(-1.5%)}}.s50hero img{animation:s50drift 26s ease-in-out infinite alternate;transform-origin:50% 60%}'
 '@media(prefers-reduced-motion:reduce){.s50hero img{animation:none}}'
 '.blk.dark{background:#161616;color:#f1f0ea;border-top:0;--ink:#fff;--mute:#c4c2b9;--line:#3b3a37;--stone:#232322}.blk.dark h2,.blk.dark h3,.blk.dark strong,.blk.dark b{color:#fff}.blk.dark p,.blk.dark li{color:#e6e4dc}'
 '.blk.dark a{color:var(--yel)}.blk.dark .s50tile{background:#232322;border-color:#3b3a37}.blk.dark .stamp{background:transparent;border-color:#3b3a37;color:#c4c2b9}.blk.dark .s50tile span,.blk.dark .s50stamp,.blk.dark .s50src,.blk.dark .note{color:#c4c2b9}'
 '.blk.dark .s50tl .dot{background:#161616;border-color:#fff}.blk.dark .s50tl li.key .dot{background:var(--yel);border-color:var(--yel)}.blk.dark .s50tl::before{background:#3b3a37}'
 '.s50ic{display:block;width:30px;height:30px;margin:0 0 12px;stroke:var(--ink);fill:none;stroke-width:1.7;stroke-linecap:round;stroke-linejoin:round}.seg-card .s50ic{background:var(--yel);border-radius:8px;padding:6px;width:42px;height:42px;stroke:#1b1b1c}'
 '.s50vph{display:block;width:100%;height:150px;object-fit:cover;border-radius:10px;margin:0 0 12px}'
 '.s50tour{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px;max-width:none !important;margin:18px 0 6px}.s50tour figure{margin:0}.s50tour img{aspect-ratio:3/2;object-fit:cover;height:auto}.s50tour figcaption{font-weight:600;color:var(--ink);font-size:15px}'
 '@media(max-width:700px){.s50tour{grid-template-columns:repeat(2,minmax(0,1fr))}}</style>')
_IC = {"photos": "M4 7h3l2-3h6l2 3h3v12H4z M12 16.5a3.5 3.5 0 1 0 0-7 3.5 3.5 0 0 0 0 7z", "history": "M12 21a9 9 0 1 0 0-18 9 9 0 0 0 0 18z M12 7v5l3 2", "measure-w": "M12 3s6 6.5 6 11a6 6 0 0 1-12 0c0-4.5 6-11 6-11z",
 "annexation": "M3 6l6-2 6 2 6-2v14l-6 2-6-2-6 2z M9 4v14 M15 6v14", "whats-built": "M3 11l9-7 9 7 M5 10v10h14V10 M10 20v-6h4v6",
 "whats-coming": "M4 6h16v14H4z M4 10h16 M8 3v4 M16 3v4", "schools": "M2 9l10-5 10 5-10 5z M6 11v5c0 1.5 3 3 6 3s6-1.5 6-3v-5",
 "parks-and-trails": "M12 3l6 8h-3l4 6H5l4-6H6z M12 17v4", "roads": "M8 3L4 21 M16 3l4 18 M12 5v3 M12 11v3 M12 17v3",
 "shopping-and-dining": "M5 8h14l-1 13H6z M9 8V6a3 3 0 0 1 6 0v2", "health-care": "M4 4h16v16H4z M12 8v8 M8 12h8",
 "villages": "M3 12l4.5-4 4.5 4v8H3z M12 12l4.5-4 4.5 4v8h-9", "directory": "M8 6h12 M8 12h12 M8 18h12 M4 6h.01 M4 12h.01 M4 18h.01",
 "sources": "M6 3h8l4 4v14H6z M14 3v4h4 M9 12h6 M9 16h6", "selling": "M3 12V4h8l10 10-8 8z M7.5 8.5h.01",
 "mello-roos-end": "M7 3h10 M7 21h10 M8 3v3l4 6 4-6V3 M8 21v-3l4-6 4 6v3", "55-plus": "M12 12a4 4 0 1 0 0-8 4 4 0 0 0 0 8z M4 21c0-4 4-6 8-6s8 2 8 6",
 "glossary": "M4 5h7v14H4z M13 5h7v14h-7 M6.5 9h2 M6.5 12h2 M15.5 9h2", "": "M5 12h14 M13 6l6 6-6 6"}
def _icon(m):
    k = m.group(1).strip("/").split("/")[-1].split("#")[0]
    d = _IC.get(k, _IC[""])
    return m.group(0) + f'<svg class="s50ic" viewBox="0 0 24 24" aria-hidden="true"><path d="{d}"/></svg>'
def _darken(x, limit=1):
    parts = x.split('<section class="blk"'); n = 0
    for i in range(2, len(parts)):   # never the first section on a page
        p = parts[i]
        if n < limit and 's50tiles' in p and '<table' not in p and 's50bars' not in p and '<figure' not in p and '<form' not in p and 's50fit' not in p and 's50ex' not in p:
            parts[i] = ' data-dark' + p; n += 1
    return '<section class="blk"'.join(parts).replace('<section class="blk" data-dark', '<section class="blk dark"')
_ov = QUEUE["/south-of-50/"]
_ov["sections"] = _re.sub(r'<a class="seg-card" href="([^"]+)">', _icon, _ov["sections"])
_tour = '<div class="s50tour">' + "".join(
    f'<figure class="s50mapfig"><img src="/south-of-50/{fn}" width="1200" height="800" loading="lazy" alt="{alt}"><figcaption><a href="{href}">{cap}</a></figcaption></figure>' for fn, alt, cap, href in [
    ("the-shops-at-folsom-ranch-sign.jpg", "The Shops at Folsom Ranch monument sign.", "The Shops at Folsom Ranch", "/south-of-50/shopping-and-dining/"),
    ("uc-davis-health-folsom-sign.jpg", "The UC Davis Health Folsom Center for Health sign.", "UC Davis Health", "/south-of-50/health-care/"),
    ("prospector-park-playground.jpg", "The playground at Prospector Park.", "Prospector Park", "/south-of-50/parks-and-trails/"),
    ("mangini-ranch-elementary.jpg", "Mangini Ranch Elementary School.", "Mangini Ranch Elementary", "/south-of-50/schools/"),
    ("alder-creek-elementary.jpg", "Alder Creek Elementary School.", "Alder Creek Elementary", "/south-of-50/schools/"),
    ("fire-station-34-street-view.jpg", "Folsom Fire Station 34.", "Fire Station 34", "/south-of-50/whats-built/#fire-station-34")]) + '</div>'
add_fig("/south-of-50/", "where-it-is", '<h3>See it</h3><p>Tap a photo to open it big. <a href="/south-of-50/photos/">See all 18 photos</a>.</p>' + _tour)
for _pth, _d in QUEUE.items():
    _d["sections"] = _LOOK_CSS + _darken(_d["sections"])
# ---- titles and descriptions trimmed to fit a search result
for _pth, _t, _dsc in [
 ("/south-of-50/55-plus/", "55 and Over South of 50 in Folsom: Regency at Folsom Ranch", None),
 ("/south-of-50/glossary/", "South of 50 Glossary: Mello-Roos, CFD, LAFCO in Plain Words", None),
 ("/south-of-50/", None, "A plain guide to Folsom south of Highway 50, also called Folsom Ranch: how it started, what's built, who built it and what it costs to own."),
 ("/south-of-50/roads/", None, "How you get in and out of Folsom south of Highway 50: the two interchanges open now, the two proposed, and the White Rock Road expressway."),
 ("/south-of-50/schools/", None, "Mangini Ranch and Alder Creek elementary schools are open south of Highway 50 in Folsom. Three more schools are planned for 2028 to 2033."),
 ("/south-of-50/villages/", None, "Every village, phase and apartment site south of Highway 50 in Folsom, with its builder, lot count and status, from the city's Nov 1, 2026 report."),
 ("/south-of-50/whats-coming/", None, "What's planned south of Highway 50 in Folsom: the first supermarket in 2027, three more schools, 1,424 Toll Brothers lots, parks and road work."),
]:
    if _t: assert len(_t) <= 62, _t; QUEUE[_pth]["title"] = _t
    if _dsc: assert len(_dsc) <= 160, (len(_dsc), _dsc); QUEUE[_pth]["desc"] = _dsc
QUEUE["/south-of-50/glossary/"]["answer"] = QUEUE["/south-of-50/glossary/"]["answer"].replace("Each one links to the page on this guide where the records are.", "I'm Scott Kirk, a Folsom broker, and each one links to the page where the records are.")
for _p in QUEUE.values(): _p["sections"] += _MO
for _p in QUEUE.values():
    render(**_p)
import shutil
for _d in DROP:
    shutil.rmtree(os.path.join(REPO, _d.strip("/")), ignore_errors=True)
