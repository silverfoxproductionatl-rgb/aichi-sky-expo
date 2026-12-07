#!/usr/bin/env python3
"""Imports every page of the official site (aichiskyexpo.com) into content/site/*.json
and downloads the images they use into assets/site/. Runs on GitHub Actions.

Each JSON: {url, path, lang, kind, title, desc, image, date, blocks:[...]}
Block types: h (l, x) | p (h=inline html) | list (o, items[html]) | table (rows[[cell html]])
             img (src, alt) | btn (x, href) | yt (id) | map (src) | video (src) | dl (pairs)
"""
import concurrent.futures as cf, hashlib, json, os, re, sys, time, urllib.parse as up
import requests
from bs4 import BeautifulSoup, Comment, NavigableString, Tag

SITE = "https://www.aichiskyexpo.com"
OUT, IMG = "content/site", "assets/site"
UA = {"User-Agent": "Mozilla/5.0 (proposal import; Silver Fox Production ATL)"}
S = requests.Session(); S.headers.update(UA)
os.makedirs(OUT, exist_ok=True); os.makedirs(IMG, exist_ok=True)

SKIP_CLS = re.compile(r"elementor-tab-mobile-title|screen-reader|sr-only|elementor-menu-toggle|ekit-sidebar|slick-cloned|swiper-slide-duplicate|elementor-share", re.I)
TITLE_CLS = re.compile(r"elementor-tab-title|elementor-accordion-title|e-n-tab-title|ekit-accordion--toggler|elementor-toggle-title|elementskit-tab-title|ekit-tab-title", re.I)
BLOCKS = ["p", "ul", "ol", "table", "h1", "h2", "h3", "h4", "h5", "h6", "img", "iframe", "video", "dl", "div", "section"]
INLINE_OK = {"a", "br", "strong", "b", "em", "i", "span", "small", "sup", "sub", "u", "mark"}


FAILS = []


def get(url, tries=6):
    for k in range(tries):
        try:
            r = S.get(url, timeout=60)
            if r.status_code == 200:
                time.sleep(0.6)
                return r
            if r.status_code in (404, 410):
                return None
            print("status", r.status_code, url, file=sys.stderr)
        except Exception as ex:
            print("err", type(ex).__name__, url, file=sys.stderr)
        time.sleep(4 + k * 6)
    FAILS.append(url)
    return None


def locs(xml):
    return [up.unquote(m) for m in re.findall(r"<loc>([^<]+)</loc>", xml)]


def absu(u, base):
    return up.urljoin(base, u.strip()) if u else ""


def img_src(t, base):
    for a in ("data-lazy-src", "data-src", "data-orig-file"):
        if t.get(a) and not t[a].startswith("data:"):
            return absu(t[a], base)
    ss = t.get("data-srcset") or t.get("srcset")
    if ss:
        best = max((p.strip().split(" ") for p in ss.split(",") if p.strip()), key=lambda x: int(re.sub(r"\D", "", x[1]) or 0) if len(x) > 1 else 0)
        return absu(best[0], base)
    s = t.get("src", "")
    return "" if s.startswith("data:") else absu(s, base)


def inline(t, base):
    """Inner HTML reduced to safe inline tags (a/br/strong/em)."""
    out = []
    for c in t.children:
        if isinstance(c, Comment):
            continue
        if isinstance(c, NavigableString):
            out.append(str(c).replace("<", "&lt;").replace(">", "&gt;"))
        elif isinstance(c, Tag):
            if c.name in ("script", "style", "svg", "img"):
                continue
            inner = inline(c, base)
            if c.name == "a" and c.get("href"):
                h = absu(c["href"], base).replace('"', "%22")
                out.append(f'<a href="{h}">{inner}</a>')
            elif c.name == "br":
                out.append("<br>")
            elif c.name in ("strong", "b"):
                out.append(f"<strong>{inner}</strong>")
            elif c.name in ("em", "i") and inner.strip():
                out.append(f"<em>{inner}</em>")
            else:
                out.append(inner + (" " if c.name in ("div", "p", "li") else ""))
    return re.sub(r"\s+", " ", "".join(out)).strip()


def text(t):
    return re.sub(r"\s+", " ", t.get_text(" ", strip=True)).strip()


def walk(node, base, blocks):
    for c in node.children:
        if isinstance(c, Comment):
            continue
        if isinstance(c, NavigableString):
            s = str(c).strip()
            if s and node.name == "div" and len(s) > 1:
                blocks.append({"t": "p", "h": s.replace("<", "&lt;")})
            continue
        if not isinstance(c, Tag):
            continue
        cls = " ".join(c.get("class", []))
        if c.name in ("script", "style", "noscript", "template", "form", "button", "select", "input", "svg") or SKIP_CLS.search(cls):
            continue
        if c.get("aria-hidden") == "true" and c.name != "div":
            continue
        if TITLE_CLS.search(cls):
            x = text(c)
            if x:
                blocks.append({"t": "h", "l": 4, "x": x})
            continue
        n = c.name
        if re.fullmatch(r"h[1-6]", n):
            x = text(c)
            if x:
                blocks.append({"t": "h", "l": int(n[1]), "x": x})
        elif n == "p":
            imgs = c.find_all("img")
            for im in imgs:
                s = img_src(im, base)
                if s:
                    blocks.append({"t": "img", "src": s, "alt": im.get("alt", "")})
            h = inline(c, base)
            if h:
                blocks.append({"t": "p", "h": h})
        elif n in ("ul", "ol"):
            items = [inline(li, base) for li in c.find_all("li", recursive=False)]
            items = [i for i in items if i]
            if items:
                blocks.append({"t": "list", "o": n == "ol", "items": items})
            for im in c.find_all("img"):
                s = img_src(im, base)
                if s:
                    blocks.append({"t": "img", "src": s, "alt": im.get("alt", ""), "href": absu(im.find_parent("a")["href"], base) if im.find_parent("a") and im.find_parent("a").get("href") else ""})
        elif n == "table":
            rows = []
            for tr in c.find_all("tr"):
                cells = []
                for td in tr.find_all(["th", "td"]):
                    cell = {"h": inline(td, base)}
                    for a, k in (("rowspan", "rs"), ("colspan", "cs")):
                        if td.get(a) and str(td[a]).isdigit() and int(td[a]) > 1:
                            cell[k] = int(td[a])
                    if td.name == "th":
                        cell["th"] = 1
                    cells.append(cell)
                if any(cc["h"] for cc in cells):
                    rows.append(cells)
            if rows:
                blocks.append({"t": "table", "rows": rows})
        elif n == "dl":
            pairs = [[text(dt), inline(dt.find_next_sibling("dd"), base) if dt.find_next_sibling("dd") else ""] for dt in c.find_all("dt")]
            if pairs:
                blocks.append({"t": "dl", "pairs": pairs})
        elif n == "img":
            s = img_src(c, base)
            if s and not re.search(r"\.svg($|\?)", s, re.I):
                a = c.find_parent("a")
                blocks.append({"t": "img", "src": s, "alt": c.get("alt", ""), "href": absu(a["href"], base) if a and a.get("href") else ""})
        elif n == "iframe":
            s = c.get("data-src") or c.get("src") or ""
            m = re.search(r"youtube(?:-nocookie)?\.com/embed/([\w-]{6,})", s)
            if m:
                blocks.append({"t": "yt", "id": m.group(1)})
            elif "google" in s and "map" in s:
                blocks.append({"t": "map", "src": absu(s, base)})
        elif n == "video":
            s = c.get("src") or (c.find("source") or {}).get("src", "")
            if s:
                blocks.append({"t": "video", "src": absu(s, base)})
        elif n == "a" and c.get("href") and not c.find(["p", "ul", "table", "h1", "h2", "h3", "h4"]):
            imgs = c.find_all("img")
            if imgs:
                for im in imgs:
                    s = img_src(im, base)
                    if s and not re.search(r"\.svg($|\?)", s, re.I):
                        blocks.append({"t": "img", "src": s, "alt": im.get("alt", ""), "href": absu(c["href"], base)})
                x = text(c)
                if x and len(x) < 80:
                    blocks.append({"t": "btn", "x": x, "href": absu(c["href"], base)})
            else:
                x = text(c)
                if x and not c["href"].startswith(("javascript", "#elementor")):
                    blocks.append({"t": "btn", "x": x, "href": absu(c["href"], base)})
        elif n in ("div", "span", "section") and not c.find(BLOCKS) and not c.find("a", class_=re.compile("button", re.I)) and text(c):
            blocks.append({"t": "p", "h": inline(c, base)})
        else:
            walk(c, base, blocks)


def clean(blocks):
    out, seen_last = [], None
    for b in blocks:
        key = json.dumps(b, ensure_ascii=False)
        if key == seen_last:
            continue
        seen_last = key
        if b["t"] == "p" and re.fullmatch(r"[\s　\-–—・|｜/／>＞]*", re.sub("<[^>]+>", "", b["h"])):
            continue
        out.append(b)
    return out


def extract(url, kind):
    r = get(url)
    if not r:
        return None
    r.encoding = "utf-8"
    soup = BeautifulSoup(r.text, "lxml")
    title = (soup.title.get_text() if soup.title else "").strip()
    title = re.sub(r"\s*[-|｜]\s*AichiSkyExpo.*$", "", title)
    md = soup.find("meta", attrs={"name": "description"})
    og = soup.find("meta", attrs={"property": "og:image"})
    for sel in ['[data-elementor-type="header"]', '[data-elementor-type="footer"]', '[data-elementor-type="popup"]', "header", "footer", "#wpadminbar", ".elementor-location-header", ".elementor-location-footer", ".ekit-template-content-header", ".ekit-template-content-footer"]:
        for t in soup.select(sel):
            t.decompose()
    root = (soup.select_one('[data-elementor-type="wp-page"]') or soup.select_one('[data-elementor-type="single-post"]') or soup.select_one('[data-elementor-type="single"]')
            or soup.select_one('[data-elementor-type="single-page"]') or soup.find("main") or soup.find("article") or soup.body)
    blocks = []
    walk(root, url, blocks)
    blocks = clean(blocks)
    path = up.urlparse(url).path
    date = ""
    m = re.search(r"(20\d\d)[./年-]\s?(\d{1,2})[./月-]\s?(\d{1,2})", " ".join(b.get("x") or b.get("h", "") for b in blocks[:30] if b["t"] in ("h", "p")))
    if m:
        date = f"{m.group(1)}-{int(m.group(2)):02d}-{int(m.group(3)):02d}"
    tm = soup.find("meta", attrs={"property": "article:published_time"})
    if kind == "post" and tm:
        date = tm["content"][:10]
    return {"url": url, "path": path, "lang": "en" if path.startswith("/en/") else "ja", "kind": kind, "title": title,
            "desc": md["content"] if md and md.get("content") else "", "image": og["content"] if og and og.get("content") else "",
            "date": date, "blocks": blocks}


def slug(path):
    s = path.strip("/") or "_home"
    return re.sub(r"[^\w\-]+", "_", s)[:150] + "-" + hashlib.md5(path.encode()).hexdigest()[:6]


def main():
    idx = get(SITE + "/wp-sitemap.xml") or get(SITE + "/sitemap_index.xml")
    maps = locs(idx.text) if idx else []
    want = {}
    for m in maps:
        name = m.rsplit("/", 1)[-1]
        kind = "page" if name.startswith("page-") else "post" if name.startswith("post-") else "event" if name.startswith("ase-event-sitemap") else "info" if name.startswith("ase_info") else None
        if not kind:
            continue
        x = get(m)
        for u in locs(x.text if x else ""):
            if "__trashed" in u or "elementskit" in u:
                continue
            want[u] = kind
    print("urls", len(want), file=sys.stderr)
    pages, done = [], set()
    ip = os.path.join(OUT, "_index.json")
    if os.path.exists(ip):
        for it in json.load(open(ip, encoding="utf-8")):
            pg = json.load(open(os.path.join(OUT, it["file"]), encoding="utf-8"))
            pages.append(pg); done.add(pg["url"])
    old = {pg["url"]: pg for pg in pages}
    refresh = os.environ.get("REFRESH") == "1"
    todo = [kv for kv in want.items() if refresh or kv[0] not in done]
    print("todo", len(todo), "refresh", refresh, file=sys.stderr)
    fresh = {}
    with cf.ThreadPoolExecutor(2) as ex:
        for res in ex.map(lambda kv: extract(*kv), todo):
            if res:
                fresh[res["url"]] = res
    old.update(fresh)
    pages = list(old.values())
    # images
    srcs = sorted({b["src"] for p in pages for b in p["blocks"] if b["t"] == "img"} | {p["image"] for p in pages if p["image"]})
    mapping = {}

    def dl(u):
        if not u.startswith("http"):
            return u, None
        ext = os.path.splitext(up.urlparse(u).path)[1].lower()[:5] or ".jpg"
        name = hashlib.md5(u.encode()).hexdigest()[:16] + ext
        dest = os.path.join(IMG, name)
        if not os.path.exists(dest):
            r = get(up.quote(u, safe=":/?&=%#+"))
            if not r or len(r.content) > 6_000_000:
                return u, None
            open(dest, "wb").write(r.content)
        return u, "assets/site/" + name

    with cf.ThreadPoolExecutor(3) as ex:
        for u, local in ex.map(dl, srcs):
            if local:
                mapping[u] = local
    index = []
    for p in pages:
        for b in p["blocks"]:
            if b["t"] == "img":
                b["local"] = mapping.get(b["src"], "")
        p["imageLocal"] = mapping.get(p["image"], "")
        fn = slug(p["path"]) + ".json"
        json.dump(p, open(os.path.join(OUT, fn), "w", encoding="utf-8"), ensure_ascii=False, indent=0)
        index.append({"path": p["path"], "lang": p["lang"], "kind": p["kind"], "title": p["title"], "date": p["date"], "file": fn, "image": p["imageLocal"]})
    index.sort(key=lambda x: (x["kind"], x["path"]))
    json.dump(index, open(os.path.join(OUT, "_index.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("pages", len(pages), "images", len(mapping), "failed", len(FAILS), file=sys.stderr)
    json.dump(FAILS, open(os.path.join(OUT, "_failed.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
