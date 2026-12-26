"""Collect every guide's finds.json into passages.json (search) and noticed.json (one-line doors).
    python3 src/passages.py /path/to/clones     # run after refresh.py, before build.py"""
import collections, html, json, math, os, re, sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); C = sys.argv[1]
G = sorted(json.load(open(R + "/data/guides.json", encoding="utf-8")), key=lambda g: g["slug"])
tx = lambda y: re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"<sup.*?</sup>|<script.*?</script>|<svg.*?</svg>|</?(?:em|strong|a|b|i)\b[^>]*>", "", y, flags=re.S)))).strip()
rows, doors = [], []
for gi, g in enumerate(G):
    p = f"{C}/{g['slug']}"; f = p + "/finds.json"
    if os.path.exists(f):
        for x in json.load(open(f, encoding="utf-8")): rows.append([gi, x["url"], x["heading"], x["also"], x["text"]])
    else:  # the one-page guides
        d = open(p + "/index.html", encoding="utf-8").read()
        for i, t, b in re.findall(r'<h2[^>]*id="(s\d+)"[^>]*>(.*?)</h2>(.*?)(?=<h2|<footer)', d, re.S): rows.append([gi, "/#" + i, re.sub(r"^\d+\s*", "", tx(t)), "", tx(b)])
    for sj in (p + "/src/find.json", p + "/src/content/seo.json"):
        if os.path.exists(sj):
            for t, u in json.load(open(sj, encoding="utf-8")).get("noticed", []): doors.append([t, f"https://{g['slug']}.cold.fyi{u}"])
W = lambda s: re.findall(r"[a-z0-9][a-z0-9'-]{2,}", s.lower())
df = collections.Counter(w for r in rows for w in set(W(r[4])))
out = []
for gi, u, h, a, t in rows:
    s = t[:120].rsplit(" ", 1)[0] + "..." if len(t) > 120 else t; seen = set(W(h + " " + a + " " + s)); c = collections.Counter(W(t))
    k = sorted((w for w in c if w not in seen and df[w] > 1), key=lambda w: -c[w] * math.log(len(rows) / df[w]))[:12]
    out.append([gi, u, h, a, s, " ".join(k)])
json.dump({"guides": [[g["slug"], g["name"]] for g in G], "fields": ["guide", "path", "heading", "also", "start", "words"], "rows": out}, open(R + "/passages.json", "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
json.dump(doors, open(R + "/noticed.json", "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
print(len(out), "passages", os.path.getsize(R + "/passages.json") // 1000, "KB;", len(doors), "doors")
