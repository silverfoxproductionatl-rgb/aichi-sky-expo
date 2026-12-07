# -*- coding: utf-8 -*-
"""Renders every imported official page (content/site/*.json) in the new design,
builds the news and event archives, and points links to the new local pages."""
import html, json, pathlib, re, urllib.parse as up
from content import T, ICONS

e = html.escape
ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "content" / "site"
SITE = "https://www.aichiskyexpo.com"
DESIGNED = {"/": "index.html", "/en/": "en/index.html", "/organizer-top/": "organizer-top/index.html", "/en/organizer-top-en/": "en/organizer-top-en/index.html", "/access/": "access/index.html", "/ase-event/": "ase-event/index.html"}
SKIP = re.compile(r"^/(category|author|wcs-type|ase-event|allnews|elementskit|\?)|テスト|-complete/$|/asesearch/$")
L = {"ja": {"home": "トップ", "news": "お知らせ", "events": "イベント情報", "all": "すべて", "up": "開催予定・開催中", "past": "過去のイベント", "orig": "このページの公式版", "toc": "このページの内容", "more": "詳しく見る", "map": "Google Mapで開く", "pdf": "PDF"},
     "en": {"home": "Home", "news": "News", "events": "Events", "all": "All", "up": "Upcoming and ongoing", "past": "Past events", "orig": "Official version of this page", "toc": "On this page", "more": "Learn more", "map": "Open in Google Maps", "pdf": "PDF"}}


def load():
    idx = json.loads((DATA / "_index.json").read_text(encoding="utf-8"))
    pages = []
    for it in idx:
        p = json.loads((DATA / it["file"]).read_text(encoding="utf-8"))
        path = up.unquote(p["path"])
        if SKIP.match(path) or path.startswith("/en/ase_info"):
            continue
        p["path"] = path
        pages.append(p)
    return pages


def out_rel(path):
    if path in DESIGNED:
        return DESIGNED[path]
    return path.strip("/") + "/index.html"


def depth(rel):
    return rel.count("/")


def counterpart(path, lang, have):
    """Same page in the other language when the official site has one."""
    if lang == "en":
        m = re.match(r"^/en/organizer-top-en/(.*)$", path)
        cands = ["/organizer-top/" + m.group(1), "/organizer-top/" + m.group(1).replace("-", "_", 1)] if m else []
        cands += [path[3:]]
        return next((c for c in cands if c in have), "/")
    m = re.match(r"^/organizer-top/(.*)$", path)
    cands = ["/en/organizer-top-en/" + m.group(1), "/en/organizer-top-en/" + m.group(1).replace("_", "-")] if m else []
    cands += ["/en" + path]
    return next((c for c in cands if c in have), "/en/")


def link_fix(htm, have, pre):
    """Official links -> local pages (same tab); everything else external -> new tab."""
    def sub(m):
        href = m.group(1)
        u = up.urlparse(up.unquote(href))
        if u.netloc in ("www.aichiskyexpo.com", "aichiskyexpo.com") and not re.search(r"\.(pdf|xlsx?|docx?|zip)$", u.path, re.I):
            path = u.path if u.path.endswith("/") else u.path + "/"
            if path in have:
                rel = out_rel(path).replace("index.html", "")
                return f'href="{pre}{rel}{"#" + u.fragment if u.fragment else ""}"'
        if href.startswith("http"):
            return f'href="{href}" target="_blank" rel="noopener"'
        return m.group(0)
    htm = re.sub(r'href="([^"]+)"(?: target="_blank")?(?: rel="noopener")?', sub, htm)
    return htm


NOISE = re.compile(r"elementskit|^\s*\.?[\w-]+ END\s*$|^\s*$")


def unit_at(blocks, i):
    """h(l>=3) + img + body blocks  ->  (unit, next_index) or None"""
    n = len(blocks)
    if i + 1 < n and blocks[i]["t"] == "h" and blocks[i]["l"] >= 3 and blocks[i + 1]["t"] == "img" and blocks[i + 1].get("local"):
        j, body = i + 2, []
        while j < n and blocks[j]["t"] not in ("h", "img"):
            body.append(blocks[j]); j += 1
        return (blocks[i], blocks[i + 1], body), j
    return None


def render_simple(b):
    t = b["t"]
    if t == "p":
        return f"<p>{b['h']}</p>"
    if t == "list":
        tag = "ol" if b["o"] else "ul"
        return f"<{tag}>" + "".join(f"<li>{x}</li>" for x in b["items"]) + f"</{tag}>"
    if t == "btn":
        return f'<p><a class="dbtn" href="{b["href"]}">{e(b["x"])}</a></p>'
    if t == "table":
        return table(b["rows"])
    return ""


def _c(c, tag="td"):
    if isinstance(c, str):
        return f"<{tag}>{c}</{tag}>"
    tg = "th" if c.get("th") else tag
    at = (f' rowspan="{c["rs"]}"' if c.get("rs") else "") + (f' colspan="{c["cs"]}"' if c.get("cs") else "")
    return f"<{tg}{at}>{c['h']}</{tg}>"


def _txt(c):
    return c if isinstance(c, str) else c["h"]


def table(rows):
    if rows and not isinstance(rows[0][0], str):
        cap = ""
        if len(rows) > 1 and len(rows[0]) == 1 and len(rows[1]) > 1 and not rows[0][0].get("cs"):
            cap, rows = f"<caption>{rows[0][0]['h']}</caption>", rows[1:]
        trs = "".join("<tr>" + "".join(_c(c) for c in r) + "</tr>" for r in rows)
        return f'<div class="scroll"><table class="dtable">{cap}<tbody>{trs}</tbody></table></div>'
    cap = ""
    if len(rows) > 1 and len(rows[0]) == 1 and len(rows[1]) > 1:
        cap, rows = f"<caption>{rows[0][0]}</caption>", rows[1:]
    head = rows[0]
    body = rows[1:] if len(rows) > 1 else []
    thead = "<thead><tr>" + "".join(f"<th>{c}</th>" for c in head) + "</tr></thead>" if body else ""
    trs = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in (body if body else [head]))
    return f'<div class="scroll"><table class="dtable">{cap}{thead}<tbody>{trs}</tbody></table></div>'


def render_blocks(blocks, pre, page_id, title, lang):
    blocks = [b for b in blocks if not (b["t"] == "p" and NOISE.search(re.sub("<[^>]+>", "", b["h"])))]
    strip = lambda h: re.sub("<[^>]+>", "", h).strip()
    head, k = [], 0
    while k < len(blocks) and k < 10 and not (blocks[k]["t"] == "h" and blocks[k]["l"] <= 2 and blocks[k]["x"].strip() != title.strip()):
        bb = blocks[k]
        if bb["t"] == "h" and bb["x"].strip() == title.strip():
            pass
        elif bb["t"] == "list" and bb["items"] and strip(bb["items"][0]).upper() in ("TOP", "トップ", "HOME"):
            pass  # breadcrumb (we render our own)
        elif bb["t"] == "p" and re.match(r"^[－ー—\-]\s*", strip(bb["h"])) and len(strip(bb["h"])) < 40:
            pass  # section label
        elif bb["t"] == "list" and all(len(strip(x)) < 30 for x in bb["items"]):
            head.append('<nav class="dchips">' + "".join(f'<span>{x}</span>' for x in bb["items"]) + "</nav>")
        elif bb["t"] == "p" and k + 1 < len(blocks) and blocks[k + 1]["t"] == "list" and len(strip(bb["h"])) < 30:
            pass  # submenu heading
        else:
            head.append(None); break
        k += 1
    if head and head[-1] is None:
        head.pop()
    blocks = blocks[k:]
    out, i, gal, sec_open, toc = [], 0, 0, False, []
    n = len(blocks)
    while i < n:
        b = blocks[i]
        t = b["t"]
        u = unit_at(blocks, i)
        if u:
            units, j = [], i
            while (uu := unit_at(blocks, j)):
                units.append(uu[0]); j = uu[1]
            if len(units) >= 2:
                gal += 1
                g = f"{page_id}-c{gal}"
                cards = []
                for h, im, body in units:
                    lead = next((re.sub("<[^>]+>", "", x["h"]) for x in body if x["t"] == "p"), "")
                    cards.append(f'<button class="card rv" type="button" data-g="{g}" aria-haspopup="dialog"><div class="ph"><img src="{pre}{im["local"]}" alt="{e(im.get("alt") or h["x"])}" loading="lazy"></div>'
                                 f'<span class="plus" aria-hidden="true">+</span><div class="glass"><h3>{e(h["x"])}</h3><p>{e(lead[:80])}</p></div>'
                                 f'<div class="card-detail" data-title="{e(h["x"])}"><div data-media><img src="{pre}{im["local"]}" alt="{e(im.get("alt") or h["x"])}"></div>'
                                 f'<div data-body><h3>{e(h["x"])}</h3>{"".join(render_simple(x) for x in body)}</div></div></button>')
                out.append(f'<div class="grid g3 dcards">{"".join(cards)}</div>')
                i = j
                continue
        if t == "h":
            if b["l"] == 1 or b["x"].strip() == title.strip():
                i += 1; continue
            if b["l"] <= 2:
                if sec_open:
                    out.append("</section>")
                sid = f"s{len(toc)+1}"
                toc.append((sid, b["x"]))
                out.append(f'<section class="dsec rv" id="{sid}"><h2>{e(b["x"])}</h2>')
                sec_open = True
            else:
                out.append(f'<h{min(b["l"],5)} class="dh">{e(b["x"])}</h{min(b["l"],5)}>')
            i += 1; continue
        if t == "img":
            run = []
            while i < n and blocks[i]["t"] == "img":
                if blocks[i].get("local"):
                    run.append(blocks[i])
                i += 1
            if not run:
                continue
            if len(run) == 1 and not run[0].get("href"):
                r0 = run[0]
                out.append(f'<figure class="dfig"><img src="{pre}{r0["local"]}" alt="{e(r0.get("alt",""))}" loading="lazy"></figure>')
            elif all(r.get("href") for r in run):  # banners / linked images
                out.append('<div class="dbanners">' + "".join(f'<a class="bn rv" href="{r["href"]}"><img src="{pre}{r["local"]}" alt="{e(r.get("alt",""))}" loading="lazy"></a>' for r in run) + "</div>")
            else:
                gal += 1
                g = f"{page_id}-g{gal}"
                cards = []
                for r in run:
                    alt = r.get("alt") or title
                    cards.append(f'<button class="card gal rv" type="button" data-g="{g}" aria-haspopup="dialog"><div class="ph"><img src="{pre}{r["local"]}" alt="{e(alt)}" loading="lazy"></div>'
                                 f'{"<span class=cap>"+e(r["alt"])+"</span>" if r.get("alt") else ""}<div class="card-detail" data-title="{e(alt)}"><div data-media><img src="{pre}{r["local"]}" alt="{e(alt)}"></div>'
                                 f'<div data-body><h3>{e(alt)}</h3><p class="sub">{e(title)}</p></div></div></button>')
                out.append(f'<div class="grid g4 small dgal">{"".join(cards)}</div>')
            continue
        if t == "btn":
            run = []
            while i < n and blocks[i]["t"] == "btn":
                run.append(blocks[i]); i += 1
            out.append('<div class="dbtns">' + "".join(
                f'<a class="dbtn" href="{b2["href"]}">{e(b2["x"])}{" <small>"+L[lang]["pdf"]+"</small>" if b2["href"].lower().endswith(".pdf") else ""}</a>' for b2 in run) + "</div>")
            continue
        if t == "p":
            out.append(f'<p>{b["h"]}</p>')
        elif t == "list":
            tag = "ol" if b["o"] else "ul"
            out.append(f"<{tag}>" + "".join(f"<li>{x}</li>" for x in b["items"]) + f"</{tag}>")
        elif t == "table":
            out.append(table(b["rows"]))
        elif t == "dl":
            out.append('<dl class="ddl">' + "".join(f"<dt>{e(a)}</dt><dd>{v}</dd>" for a, v in b["pairs"]) + "</dl>")
        elif t == "yt":
            out.append(f'<div class="player dplayer" data-yt="{b["id"]}" data-noauto><img src="https://i.ytimg.com/vi/{b["id"]}/hqdefault.jpg" alt="YouTube" loading="lazy"><button class="play" type="button" aria-label="YouTube"><span><svg viewBox="0 0 24 24"><path d="M6 4l14 8-14 8z"/></svg></span></button></div>')
        elif t == "map":
            out.append(f'<div class="dmap"><iframe src="{e(b["src"])}" loading="lazy" title="Google Map" referrerpolicy="no-referrer-when-downgrade"></iframe></div>')
        elif t == "video":
            out.append(f'<video class="dvideo" src="{e(b["src"])}" controls playsinline preload="metadata"></video>')
        i += 1
    if sec_open:
        out.append("</section>")
    return "\n".join(h for h in head if h) + "\n".join(out), toc


def page_body(p, pre, have, lang):
    l = L[lang]
    hero = p.get("imageLocal") or "assets/img/building.jpg"
    pid = re.sub(r"\W+", "", p["path"])[-24:] or "p"
    content, toc = render_blocks(p["blocks"], pre, pid, p["title"], lang)
    tochtml = f'<nav class="jump" aria-label="{l["toc"]}"><div class="wrap">{"".join(f"<a href=#{a}>{e(x[:28])}</a>" for a, x in toc)}</div></nav>' if len(toc) >= 3 else ""
    date = f'<p class="ddate">{p["date"].replace("-", ".")}</p>' if p["kind"] in ("post", "event") and p.get("date") else ""
    home = pre + ("" if lang == "ja" else "en/")
    return f'''
<section class="phero small" aria-label="{e(p["title"])}">
 <div class="ph"><img src="{pre}{hero}" alt="" width="1200" height="630"></div>
 <div class="hero-glass"><nav class="crumbs"><a href="{home}">{l["home"]}</a> › <span>{e(p["title"])}</span></nav><h1>{e(p["title"])}</h1>{date}</div>
</section>
{tochtml}
<div class="wrap doc">{content}
 <p class="orig"><a href="{p["url"]}" target="_blank" rel="noopener">{l["orig"]} ↗</a></p>
</div>
'''


def event_list(events, pre, lang, have):
    l = L[lang]
    from datetime import date
    today = date.today().isoformat()
    ev = sorted(events, key=lambda x: x.get("date") or "", reverse=True)
    up_ = sorted([x for x in ev if (x.get("date") or "") >= today[:7]], key=lambda x: x["date"])
    past = [x for x in ev if x not in up_]

    def card(x):
        rel = out_rel(x["path"]).replace("index.html", "")
        img = f'<img src="{pre}{x["imageLocal"]}" alt="" loading="lazy">' if x.get("imageLocal") else ""
        return (f'<a class="evc rv" href="{pre}{rel}"><div class="ph">{img}</div><div class="evb"><time>{(x.get("date") or "").replace("-", ".")}</time>'
                f'<h3>{e(x["title"])}</h3></div></a>')
    return f'''
<section class="phero small"><div class="ph"><img src="{pre}assets/img/hall-a-live.jpg" alt=""></div><div class="hero-glass"><h1>{l["events"]}</h1></div></section>
<div class="wrap doc wide">
 <section class="dsec"><h2>{l["up"]}</h2><div class="grid g4 evg">{"".join(card(x) for x in up_)}</div></section>
 <section class="dsec"><h2>{l["past"]}</h2><div class="grid g4 evg">{"".join(card(x) for x in past)}</div></section>
</div>'''


def news_list(posts, pre, lang):
    l = L[lang]
    ps = sorted(posts, key=lambda x: x.get("date") or "", reverse=True)
    rows = "".join(f'<li><a href="{pre}{out_rel(x["path"]).replace("index.html", "")}"><time>{(x.get("date") or "").replace("-", ".")}</time><em>{l["news"]}</em><span>{e(x["title"])}</span></a></li>' for x in ps)
    return f'''
<section class="phero small"><div class="ph"><img src="{pre}assets/img/building.jpg" alt=""></div><div class="hero-glass"><h1>{l["news"]}</h1></div></section>
<div class="wrap doc"><ul class="news">{rows}</ul></div>'''


def generate(shell, contact_sec):
    """Returns {relative_output_path: html} for every imported page + archives."""
    pages = load()
    have = {p["path"] for p in pages} | set(DESIGNED)
    files = {}
    events = [p for p in pages if p["kind"] == "event" and p["path"] != "/ase-event/"]
    posts = [p for p in pages if p["kind"] == "post"]
    for p in pages:
        if p["path"] in DESIGNED:
            continue
        lang = p["lang"]
        rel = out_rel(p["path"])
        pre = "../" * depth(rel)
        if p["path"] == "/ase-event/":
            body = event_list(events, pre, lang, have)
        elif p["path"] == "/allnews/":
            body = news_list(posts, pre, lang)
        else:
            body = page_body(p, pre, have, lang)
        cp = counterpart(p["path"], lang, have)
        ja_href = pre + (out_rel(p["path"] if lang == "ja" else cp).replace("index.html", ""))
        en_href = pre + (out_rel(cp if lang == "ja" else p["path"]).replace("index.html", ""))
        home = pre + ("" if lang == "ja" else "en/")
        org = pre + ("organizer-top/" if lang == "ja" else "en/organizer-top-en/")
        desc = p.get("desc") or p["title"]
        htm = shell(T[lang], lang, pre, home, ja_href, en_href, org, p["path"].lstrip("/").removeprefix("en/"), p["title"] + " | Aichi Sky Expo", desc, p.get("imageLocal") or "assets/img/building.jpg", body)
        files[rel] = link_fix(htm, have, pre)
    return files, have
