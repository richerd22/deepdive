"""Build deepdive.cold.fyi: every cold.fyi deep dive in one pool, shallow to deep.
    python3 src/refresh.py /path/to/clones   # word counts and thumbnails
    python3 src/passages.py /path/to/clones  # search inside every guide
    python3 src/build.py                     # pages, JSON, llms.txt, sitemap"""
import html, json, os, sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, R + "/src")
import meta_pixel
import about_note  # noqa: E402
E = lambda s: html.escape(str(s), quote=True)
U = "https://deepdive.cold.fyi"
G = sorted(json.load(open(R + "/data/guides.json", encoding="utf-8")), key=lambda g: (g["words"], g["slug"]))
W = sum(g["words"] for g in G); TOP = max(g["words"] for g in G)
ft = lambda g: max(1, round(g["words"] / 1000))
DOORS = json.load(open(R + "/noticed.json", encoding="utf-8"))
TOPICS = ["Music", "Shows", "Sound", "City", "Radio and TV", "Oddballs"]
assert all(set(g["topics"]) <= set(TOPICS) for g in G)
def write(p, s):
    os.makedirs(os.path.dirname(f"{R}/{p}") or R, exist_ok=True); open(f"{R}/{p}", "w", encoding="utf-8").write(s)
DESC = f"All {len(G)} cold.fyi deep dives in one place: cited longreads on how things work, from concert tickets and fire alarms to hold music and ice cream trucks. Searchable, sorted by length."
cards = ""
for i, g in enumerate(G):
    s = " ".join([g["name"], g["line"], g["slug"], g["keys"], *g["topics"]]).lower()
    cards += (f'<li data-t="{E("|".join(g["topics"]))}" data-d="{ft(g)}" data-s="{E(s)}"><a class="c" href="https://{g["slug"]}.cold.fyi/"><img src="/img/{g["slug"]}.webp" alt="" width="720" height="378"{"" if i < 3 else " loading=lazy"}>'
              f'<span class="ft"><b>{ft(g)}</b><b>FT</b></span><h2>{E(g["name"])}</h2><p>{E(g["line"])}</p></a></li>\n')
LD = {"@context": "https://schema.org", "@type": "CollectionPage", "name": "Deepdive", "url": U + "/", "description": DESC, "publisher": {"@type": "Organization", "name": "Third Polar Arch", "url": "https://thirdpolararch.com"},
      "mainEntity": {"@type": "ItemList", "numberOfItems": len(G), "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": f"https://{g['slug']}.cold.fyi/", "name": g["name"]} for i, g in enumerate(G)]}}
DIVER = '<g id="dv" class="dv"><path d="M0 0h20l-5 13H3z" fill="#0b2a44"/><path d="M3-24h14v26H3z" fill="#f0442e"/><path d="M-2-42q12-9 24 0l-3 22H1z" fill="#8a4f32"/><path d="M-3-38l-12-20M23-38l13-20" stroke="#8a4f32" stroke-width="6.5" stroke-linecap="round"/><circle cx="10" cy="-57" r="12.5" fill="#8a4f32"/><path d="M-2.500-58a12.500 12.500 0 0125 0z" fill="#ffd23f"/><path d="M-1-57h22v7a4 4 0 01-4 4h-4l-3-3-3 3h-4a4 4 0 01-4-4z" fill="#0b2a44"/><path d="M2-54h6v4H3zM12-54h6v4h-6z" fill="#8fe3ee"/><path d="M4 12h5v16H4zM12 12h5v16h-5z" fill="#8a4f32"/></g>'
SCENE = f'<svg class="board" viewBox="0 0 540 330" aria-hidden="true"><path d="M392 134h20v198h-20zM470 134h20v198h-20z" fill="#fff"/><path d="M392 170h98v8h-98zM392 215h98v8h-98zM392 260h98v8h-98zM392 305h98v8h-98z" fill="#fff"/><path d="M150 118h392v18H156z" fill="#0b2a44"/><path d="M150 118h392v6H150z" fill="#37c6d6"/><path d="M420 118V56h122M484 118V56" stroke="#fff" stroke-width="8" fill="none"/><g transform="translate(186 90)">{DIVER}</g></svg>'

FISH = '<svg class="fish" viewBox="0 0 260 180" aria-hidden="true"><defs><radialGradient id="lg"><stop offset="0" stop-color="#fff6b0"/><stop offset=".25" stop-color="#ffd23f" stop-opacity=".75"/><stop offset="1" stop-color="#ffd23f" stop-opacity="0"/></radialGradient></defs><path d="M120 58Q104 8 58 26" stroke="#2b5876" stroke-width="5" fill="none"/><circle cx="54" cy="30" r="44" fill="url(#lg)"/><circle cx="54" cy="30" r="8" fill="#fff6b0"/><path d="M70 112q6-58 78-58 48 0 66 34l36-22q-10 34 0 72l-36-22q-22 40-76 38-58-2-68-42z" fill="#123c58"/><path d="M70 112l66-10 6 28-62 8z" fill="#020d18"/><path d="M76 111l5 14 6-15 5 14 6-15 6 14 6-16 6 13 6-15M84 137l4-11 7 10 5-11 7 10 6-11 7 9 5-10" fill="#fff" stroke="#fff"/><circle cx="142" cy="80" r="9" fill="#fff"/><circle cx="139" cy="81" r="4" fill="#020d18"/><path d="M176 100q18 14 0 30" stroke="#2b5876" stroke-width="5" fill="none"/></svg>'
FAV = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="12" fill="#ffb38f"/><path d="M0 34q8-6 16 0t16 0 16 0 16 0v18a12 12 0 01-12 12H12A12 12 0 010 52z" fill="#0a7a9e"/><path d="M32 8v34M18 32l14 16 14-16" stroke="#f0442e" stroke-width="9" fill="none"/></svg>'
def page(title, desc, body, path="/", ld=None, js=True):
    css = open(R + "/src/style.css", encoding="utf-8").read(); app = open(R + "/src/app.js", encoding="utf-8").read()
    h = (f'<!doctype html>\n<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover"><title>{E(title)}</title><meta name="description" content="{E(desc)}"><link rel="canonical" href="{U}{path}"><meta name="theme-color" content="#ffb38f">'
         f'<meta property="og:type" content="website"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{U}{path}"><meta property="og:image" content="{U}/og.png"><meta name="twitter:card" content="summary_large_image">'
         f'<link rel="icon" href="/favicon.svg"><link rel="apple-touch-icon" href="/apple-touch-icon.png"><link rel="alternate" type="application/json" href="/guides.json"><link rel="preload" href="/fonts/dela-gothic-one-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin><style>{css}</style>'
         + (f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>' if ld else "") + f'</head><body>{body}' + (f"<script>{app}</script>" if js else "") + "</body></html>")
    return about_note.inject(meta_pixel.inject(h, "2368576097306858")[0], "deepdive")
FOOT = '<p><a href="https://map.cold.fyi/">Everything else</a> · <a href="/guides.json">JSON</a> · <a href="mailto:hello@thirdpolararch.com?subject=Deepdive">hello@thirdpolararch.com</a></p><p>made with &lt;3 in Boston, MA by <a href="https://thirdpolararch.com">Third Polar Arch</a></p>'
AIR = f'<div class="air"><div class="in top"><a href="https://cold.fyi/">cold.fyi</a></div><div class="sun"></div>{SCENE}</div>'
WAVE = '<svg class="surf" viewBox="0 0 1200 26" preserveAspectRatio="none" aria-hidden="true"><path d="M0 14' + "".join(f"q25-{12 if k % 2 else 8} 50 0t50 0" for k in range(12)) + 'V26H0z" fill="#37c6d6"/></svg><svg width="0" height="0" style="position:absolute" aria-hidden="true"><filter id="wob" x="-5%" y="-20%" width="110%" height="140%"><feTurbulence type="fractalNoise" baseFrequency=".006 .045" numOctaves="2" seed="4"/><feDisplacementMap in="SourceGraphic" scale="22" xChannelSelector="R" yChannelSelector="G"/></filter><filter id="wob2" x="-5%" y="-20%" width="110%" height="140%"><feTurbulence type="fractalNoise" baseFrequency=".012 .13" numOctaves="2" seed="4"/><feDisplacementMap in="SourceGraphic" scale="8" xChannelSelector="R" yChannelSelector="G"/></filter></svg>'
H1 = '<h1 aria-label="Deepdive"><span class="up" aria-hidden="true">DEEPDIVE</span><span class="dn" aria-hidden="true">DEEPDIVE</span></h1>'
chips = '<button type="button" data-t="" aria-pressed="true">All</button>' + "".join(f'<button type="button" data-t="{E(t)}" aria-pressed="false">{E(t)}</button>' for t in TOPICS)
body = (f'{AIR}<div class="water" id="water">{WAVE}<div class="lite"></div>{H1}<main><div class="in ctl"><p class="sum">{len(G)} guides. {W:,} words.<br>One foot down for every 1,000.</p>'
        f'<div id="ctl" hidden><div class="row"><input id="q" type="search" placeholder="Describe it badly" aria-label="Search the guides" autocomplete="off"><button type="button" class="go" id="go">Cannonball</button></div><div class="chips" role="group" aria-label="Topic">{chips}</div></div></div>'
        f'<p class="in bub" id="bub"><a href="{E(DOORS[0][1])}">{E(DOORS[0][0])}</a><button type="button" id="more" hidden>Another</button></p><ol class="in deep" id="deep" hidden></ol>'
        f'<ul class="in pool" id="pool">\n{cards}</ul><p class="none" id="none" role="status" hidden>Nothing down there. Try another word.</p></main>{FISH}'
        f'<footer class="drain"><div class="in"><p class="big">You touched the bottom.</p><button type="button" class="air-btn" id="up">Come up for air</button>{FOOT}</div></footer></div>'
        '<button type="button" class="gauge" id="gauge" tabindex="-1" aria-label="Back to the surface"><svg viewBox="0 0 32 32" aria-hidden="true"><circle cx="16" cy="16" r="16" fill="#0a7a9e"/><path d="M16 24V9M9 15l7-7 7 7" stroke="#fff" stroke-width="3.500" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg><span id="gt"></span></button>')
write("index.html", page("Deepdive: every cold.fyi deep dive in one pool", DESC, body, ld=LD))
write("404.html", page("Belly flop - Deepdive", "Page not found.", f'{AIR}<div class="water" style="min-height:60vh">{WAVE}<h1 aria-label="404"><span class="up" aria-hidden="true">404</span><span class="dn" aria-hidden="true">404</span></h1><main class="in ctl" style="text-align:center"><p class="sum">Belly flop. There is no page here.</p><p><a href="/">Back to the pool</a></p></main><footer class="drain" style="margin-top:6rem"><div class="in">{FOOT}</div></footer></div>', "/404.html", js=False))
write("guides.json", json.dumps({"name": "Deepdive", "url": U + "/", "count": len(G), "words": W, "guides": [{"name": g["name"], "url": f"https://{g['slug']}.cold.fyi/", "number": g["no"], "about": g["line"], "topics": g["topics"], "words": g["words"], **({"sources": g["sources"]} if "sources" in g else {}), "added": g["added"], "image": f"{U}/img/{g['slug']}.webp"} for g in G]}, ensure_ascii=False, indent=1) + "\n")
write("llms.txt", f"# Deepdive\n\n> {DESC}\n\nMachine-readable list: {U}/guides.json\nEvery passage in every guide, with links: {U}/passages.json (full text in each guide's /finds.json)\n\n## Guides\n\n" + "".join(f"- [{g['name']}](https://{g['slug']}.cold.fyi/): {g['line']} About {g['words']:,} words.\n" for g in G))
write("sitemap.xml", f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>{U}/</loc><lastmod>{max(g["added"] for g in G)}</lastmod></url><url><loc>{U}/about/</loc></url></urlset>\n')
write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {U}/sitemap.xml\n"); write("CNAME", "deepdive.cold.fyi\n"); write(".nojekyll", ""); write("favicon.svg", FAV)
print("built", len(G), "guides", f"{W:,} words")
