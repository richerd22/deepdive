"""Read each guide's word and source counts from its local clone and make its thumbnail. Run before build.py when a guide ships or changes.
    python3 src/refresh.py /path/to/clones"""
import json, os, re, sys
from PIL import Image
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); C = sys.argv[1]
P = R + "/data/guides.json"; G = json.load(open(P, encoding="utf-8"))
def prose(p):
    t = open(p, encoding="utf-8").read(); m = re.search(r"<main.*?</main>", t, re.S); t = m.group(0) if m else t
    for x in (r"<(script|style|nav|table)\b.*?</\1>", r"<sup.*?</sup>", r'<li id="(?:fn|src)-.*?</li>', r'<section class="refs".*?</section>'): t = re.sub(x, " ", t, flags=re.S)
    return sum(len(re.sub(r"<[^>]+>", " ", q[1]).split()) for q in re.findall(r"<(p|li|h[1-4]|blockquote|dd|dt)\b[^>]*>(.*?)</\1>", t, re.S))
for g in G:
    d = f"{C}/{g['slug']}"; h = open(d + "/index.html", encoding="utf-8").read()
    w = re.search(r"<b>([\d,]+)</b>\s*words", h); s = re.search(r"<b>([\d,]+)</b>\s*sources", h)
    a = d + "/all/index.html"
    g["words"] = int(w.group(1).replace(",", "")) if w else prose(a if os.path.exists(a) else d + "/index.html")
    if s: g["sources"] = int(s.group(1).replace(",", ""))
    Image.open(d + "/og.png").convert("RGB").resize((720, 378), Image.LANCZOS).save(f"{R}/img/{g['slug']}.webp", quality=80, method=6)
json.dump(G, open(P, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(G), "guides,", f"{sum(g['words'] for g in G):,} words"); print(sorted((g["words"], g["slug"]) for g in G))
