"""Extract SEO structure from saved HTML pages. Usage: python3 -I parse.py <dir> <out.json>"""
import json, re, sys, os
from html.parser import HTMLParser

SKIP = {"script", "style", "noscript", "svg", "template"}
CHROME = {"nav", "header", "footer", "aside"}


class P(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.title = ""; self.in_title = False
        self.meta = {}; self.canonical = None
        self.headings = []; self.cur_h = None; self.h_text = ""
        self.ld = []; self.in_ld = False; self.ld_buf = ""
        self.skip = 0; self.chrome = 0
        self.text = []
        self.tables = []; self.in_table = 0; self.cur_table = None; self.cell = None
        self.imgs = 0; self.links = []; self.cur_a = None
        self.times = []
        self.stack = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "title": self.in_title = True
        if tag == "meta":
            k = a.get("name") or a.get("property")
            if k and a.get("content") is not None: self.meta[k.lower()] = a["content"]
        if tag == "link" and "canonical" in (a.get("rel") or ""): self.canonical = a.get("href")
        if tag == "script" and (a.get("type") or "").lower() == "application/ld+json":
            self.in_ld = True; self.ld_buf = ""; return
        if tag in SKIP: self.skip += 1
        if tag in CHROME: self.chrome += 1
        if re.fullmatch(r"h[1-4]", tag): self.cur_h = tag; self.h_text = ""
        if tag == "table":
            self.in_table += 1; self.cur_table = {"rows": []}; self.tables.append(self.cur_table)
        if tag == "tr" and self.cur_table is not None: self.cur_table["rows"].append([])
        if tag in ("td", "th") and self.cur_table is not None: self.cell = ""
        if tag == "img": self.imgs += 1
        if tag == "a": self.cur_a = {"href": a.get("href") or "", "rel": a.get("rel") or "", "text": ""}
        if tag == "time" and a.get("datetime"): self.times.append(a["datetime"])

    def handle_endtag(self, tag):
        if tag == "title": self.in_title = False
        if tag == "script" and self.in_ld:
            self.in_ld = False; self.ld.append(self.ld_buf); return
        if tag in SKIP and self.skip: self.skip -= 1
        if tag in CHROME and self.chrome: self.chrome -= 1
        if self.cur_h == tag:
            t = re.sub(r"\s+", " ", self.h_text).strip()
            if t: self.headings.append((tag, t, self.chrome > 0))
            self.cur_h = None
        if tag in ("td", "th") and self.cell is not None and self.cur_table and self.cur_table["rows"]:
            self.cur_table["rows"][-1].append(re.sub(r"\s+", " ", self.cell).strip()); self.cell = None
        if tag == "table" and self.in_table: self.in_table -= 1
        if tag == "a" and self.cur_a is not None:
            self.cur_a["text"] = re.sub(r"\s+", " ", self.cur_a["text"]).strip()[:60]
            self.links.append(self.cur_a); self.cur_a = None

    def handle_data(self, d):
        if self.in_title: self.title += d
        if self.in_ld: self.ld_buf += d; return
        if self.skip: return
        if self.cur_h: self.h_text += d
        if self.cell is not None: self.cell += d
        if self.cur_a is not None: self.cur_a["text"] += d
        if not self.chrome: self.text.append(d)


def ld_types(raw):
    out = []
    def walk(o):
        if isinstance(o, dict):
            t = o.get("@type")
            if t: out.extend(t if isinstance(t, list) else [t])
            for v in o.values(): walk(v)
        elif isinstance(o, list):
            for v in o: walk(v)
    for r in raw:
        try: walk(json.loads(r))
        except Exception: out.append("<unparsable>")
    return sorted(set(out))


def faq_questions(raw):
    qs = []
    def walk(o):
        if isinstance(o, dict):
            if o.get("@type") == "Question" and o.get("name"): qs.append(o["name"])
            for v in o.values(): walk(v)
        elif isinstance(o, list):
            for v in o: walk(v)
    for r in raw:
        try: walk(json.loads(r))
        except Exception: pass
    return qs


res = {}
d = sys.argv[1]
for f in sorted(os.listdir(d)):
    if not f.endswith(".html"): continue
    p = P()
    with open(os.path.join(d, f), encoding="utf-8", errors="replace") as fh:
        p.feed(fh.read())
    words = len(re.findall(r"\b[\w'%.-]+\b", " ".join(p.text)))
    aff = [l for l in p.links if re.search(r"/(go|visit|out|redirect|play|claim|link)/|sponsored|nofollow", l["href"] + " " + l["rel"], re.I)]
    res[f[:-5]] = {
        "title": p.title.strip(), "title_len": len(p.title.strip()),
        "description": p.meta.get("description", ""), "desc_len": len(p.meta.get("description", "")),
        "og_title": p.meta.get("og:title", ""), "robots": p.meta.get("robots", ""),
        "canonical": p.canonical,
        "modified": p.meta.get("article:modified_time") or "", "times": p.times[:3],
        "headings": [h for h in p.headings if not h[2]],
        "words_body": words,
        "jsonld_types": ld_types(p.ld), "faq_schema_qs": faq_questions(p.ld),
        "tables": [t["rows"][:14] for t in p.tables if t["rows"]][:4],
        "imgs": p.imgs, "links_total": len(p.links), "affiliate_like_links": len(aff),
        "affiliate_samples": [(l["href"][:90], l["text"]) for l in aff[:5]],
    }
with open(sys.argv[2], "w") as out:
    json.dump(res, out, ensure_ascii=False, indent=1)
print("parsed", len(res))
