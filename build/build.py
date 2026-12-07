#!/usr/bin/env python3
"""Generates index.html (JA) and en/index.html (EN) from one template.
Edit content in content.py, then run:  python3 build/build.py"""
import html, json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from content import SITE, T, ICONS
from access import access_block, access_summary, access_page

ROOT = pathlib.Path(__file__).resolve().parent.parent
VER = SITE["version"]  # cache-busting query for CSS/JS
e = html.escape


def img(src, alt, pre, cls="", lazy=True):
    return f'<img src="{pre}{src}" alt="{e(alt)}" width="800" height="534"{" loading=lazy decoding=async" if lazy else ""}{f" class={cls}" if cls else ""}>'


def media(c, pre):
    if c.get("video"):
        return f'<video src="{pre}{c["video"]}" controls playsinline preload="metadata" poster="{pre}{c["img"]}"></video>'
    if c.get("img"):
        return img(c["img"], c["alt"], pre, lazy=False)
    return f'<div class="bigico">{ICONS[c["icon"]]}</div>'


def detail(c, pre):
    return (f'<div class="card-detail" data-title="{e(c["title"])}"><div data-media>{media(c, pre)}</div>'
            f'<div data-body><h3>{e(c["title"])}</h3>{"<p class=sub>"+e(c["sub"])+"</p>" if c.get("sub") else ""}'
            f'{c["body"].replace("{pre}", pre)}</div></div>')


def photo_card(c, g, pre, t):
    tag = f'<span class="tag">{e(c["tag"])}</span>' if c.get("tag") else ""
    return (f'<button class="card rv" type="button" data-g="{g}" aria-haspopup="dialog">'
            f'<div class="ph">{img(c["img"], c["alt"], pre)}</div>{tag}<span class="plus" aria-hidden="true">+</span>'
            f'<div class="glass"><h3>{e(c["title"])}</h3><p>{e(c["lead"])}</p></div>{detail(c, pre)}</button>')


def icon_card(c, g, pre):
    return (f'<button class="card ico rv" type="button" data-g="{g}" aria-haspopup="dialog">'
            f'<div class="ph">{img(c["img"], c["alt"], pre)}</div><span class="plus" aria-hidden="true">+</span>'
            f'<div class="glass">{ICONS[c["icon"]]}<div><h3>{e(c["title"])}</h3><p>{e(c["lead"])}</p></div></div>{detail(c, pre)}</button>')


def shell(t, lang, pre, home, ja_href, en_href, org, path, title, desc, hero, body):
    base = SITE["url"]
    url = base + ("" if lang == "ja" else "en/") + path
    ld = {"@context": "https://schema.org", "@type": "EventVenue", "name": "Aichi Sky Expo",
          "alternateName": "愛知県国際展示場", "url": "https://www.aichiskyexpo.com/",
          "telephone": "+81-569-38-2361", "address": {"@type": "PostalAddress", "streetAddress": "5-10-1 Centrair",
          "addressLocality": "Tokoname", "addressRegion": "Aichi", "postalCode": "479-0881", "addressCountry": "JP"}}
    nav = "".join(f'<li><a href="{home}#{a}">{e(l)}</a></li>' for a, l in t["nav"])
    return f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="robots" content="noindex,nofollow">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="ja" href="{base}{path}">
<link rel="alternate" hreflang="en" href="{base}en/{path}">
<link rel="alternate" hreflang="x-default" href="{base}en/{path}">
<meta property="og:type" content="website"><meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{url}">
<meta property="og:image" content="{base}{hero}"><meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#004097">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800&family=Noto+Sans+JP:wght@400;500;700&family=Noto+Serif+JP:wght@500;600&family=Source+Serif+4:opsz,wght@8..60,500;8..60,600&display=swap">
<link rel="preload" as="image" href="{pre}{hero}" fetchpriority="high">
<link rel="stylesheet" href="{pre}assets/css/style.css?v={VER}">
<link rel="icon" href="{pre}assets/img/favicon.svg" type="image/svg+xml">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body>
<a class="skip" href="#main">{e(t["skip"])}</a>
<header class="nav">
 <div class="wrap">
  <a class="brand" href="{home}" aria-label="Aichi Sky Expo {e(t["home"])}"><span class="plate"><img src="{pre}assets/img/logo.png" alt="Aichi Sky Expo" width="64" height="30"></span><span>{e(t["brand"])}</span></a>
  <button class="burger" type="button" aria-label="{e(t["menu"])}" aria-expanded="false" aria-controls="menu"><span></span></button>
  <ul class="menu" id="menu">{nav}
   <li><a href="{org}"{" aria-current=page" if "organizer-top" in path else ""}>{e(t["forOrg"])}</a></li>
   <li><a class="cta" href="#contact">{e(t["cta"])}</a></li>
   <li class="lang"><a href="{ja_href}" {"aria-current=page" if lang=="ja" else ""} lang="ja" hreflang="ja">JP</a><a href="{en_href}" {"aria-current=page" if lang=="en" else ""} lang="en" hreflang="en">EN</a></li>
  </ul>
 </div>
 <div class="flight" aria-hidden="true"><i></i>{ICONS["planeSolid"]}</div>
</header>

<main id="main">{body}</main>

<footer class="foot">
 <div class="wrap">
  <div class="foot-grid">
   <div><span class="plate"><img src="{pre}assets/img/logo.png" alt="Aichi Sky Expo" width="85" height="40" loading="lazy"></span>
    <p>Aichi Sky Expo {e(t["official"])}<br>{e(t["addr"])}<br>TEL <a href="tel:+81569382361">0569-38-2361</a></p>
    <p style="font-size:12px">{e(t["operator"])}</p>
    <div class="sns">{"".join(f'<a href="{h}" target="_blank" rel="noopener">{n}</a>' for n,h in SITE["sns"])}</div></div>
   <div><h4>{e(t["fVis"])}</h4><ul>{"".join(f'<li><a href="{h}" target="_blank" rel="noopener">{e(n)}</a></li>' for n,h in t["fVisL"])}</ul></div>
   <div><h4>{e(t["fOrg"])}</h4><ul>{"".join(f'<li><a href="{h}" target="_blank" rel="noopener">{e(n)}</a></li>' for n,h in t["fOrgL"])}</ul></div>
  </div>
  <div class="foot-bottom"><span>Aichi Sky Expo © All rights reserved</span>
   <span class="made">Website designed by <a href="{t["sfUrl"]}" target="_blank" rel="noopener"><strong>Silver Fox Production ATL, Inc.</strong></a></span></div>
 </div>
</footer>
<button class="totop" type="button" aria-label="{e(t["toTop"])}">{ICONS["planeSolid"]}</button>

<div class="mdl" id="mdl" hidden>
 <div class="mdl-bg"></div>
 <div class="mdl-stage">
  <button class="arr prev" type="button" aria-label="{e(t["prev"])}"><svg viewBox="0 0 24 24"><path d="M15 5l-7 7 7 7"/></svg></button>
  <button class="arr next" type="button" aria-label="{e(t["next"])}"><svg viewBox="0 0 24 24"><path d="M9 5l7 7-7 7"/></svg></button>
  <div class="dots" aria-hidden="true"></div>
 </div>
</div>
<script src="{pre}assets/js/app.js?v={VER}" defer></script>
</body>
</html>
'''


def contact_sec(t):
    return f'''<section class="sec" id="contact"><div class="wrap">
 <div class="pass">
  <div class="l"><h2>{e(t["ctaH"])}</h2><p>{e(t["ctaP"])}</p>
   <div class="btns"><a class="btn btn-n" href="{t["contact1"]}" target="_blank" rel="noopener">{e(t["contact1L"])}</a><a class="btn btn-w" style="border:1px solid var(--navy)" href="{t["contact2"]}" target="_blank" rel="noopener">{e(t["contact2L"])}</a><a class="btn btn-w" style="border:1px solid var(--line)" href="tel:+81569382361">TEL 0569-38-2361</a></div>
  </div>
  <div class="r" aria-hidden="true"><small>FROM</small><b>NGO</b><small>TO</small><b>ASE</b><small>{e(t["passNote"])}</small></div>
  <span class="stamp" aria-hidden="true">WELCOME<br>ABOARD</span>
 </div>
</div></section>
'''


def page(lang):
    t = T[lang]
    pre = "" if lang == "ja" else "../"
    other = "en/" if lang == "ja" else "../"
    base = SITE["url"]
    url = base + ("" if lang == "ja" else "en/")
    stats = "".join(f'<li><span class="nw"><span class="flapnum" data-v="{v}" aria-label="{v}{u}">{v}</span><span class="u">{e(u)}</span></span><small>{e(l)}</small></li>'
                    for v, u, l in t["stats"])
    events = "".join(f'<li data-s="{s}" data-e="{en}"><span class="d">{e(d)}</span><span class="t">{e(n)}</span><span class="st sch">—</span></li>'
                     for s, en, d, n in SITE["events"])
    news = "".join(f'<li><a href="{h}" target="_blank" rel="noopener"><time>{d}</time><em>{e(c)}</em><span>{e(ti)}</span></a></li>'
                   for d, c, ti, h in t["news"])
    body = f'''
<section class="hero" aria-label="{e(t["heroLabel"])}">
 <div class="ph">{img("assets/img/hero.jpg", t["heroAlt"], pre, lazy=False)}</div>
 <div class="sky" aria-hidden="true"><span class="jet">{ICONS["planeSolid"]}</span></div>
 <div class="hero-glass">
  <h1>{t["h1"]}</h1>
  <p>{e(t["heroLead"])}</p>
  <div class="btns"><a class="btn btn-w" href="{'organizer-top/' if lang == 'ja' else 'organizer-top-en/'}">{e(t["forOrg"])}</a><a class="btn btn-g" href="access/">{e(t["forVis"])}</a></div>
 </div>
 <span class="scroll-cue" aria-hidden="true">SCROLL</span>
</section>

<section class="stats" aria-label="{e(t["statsLabel"])}"><div class="wrap"><ul>{stats}</ul></div></section>

<section class="sec" id="why"><div class="wrap">
 <div class="sec-h"><div><h2>{e(t["whyH"])}</h2><p>{e(t["whyP"])}</p></div></div>
 <div class="grid g4">{"".join(photo_card(c, "why", pre, t) for c in t["why"])}</div>
</div></section>

<section class="sec" id="facilities" style="padding-top:0"><div class="wrap">
 <div class="sec-h"><div><h2>{e(t["facH"])}</h2><p>{e(t["facP"])}</p></div><a class="more" href="{t["facMore"]}" target="_blank" rel="noopener">{e(t["facMoreL"])}</a></div>
 <div class="grid g3">{"".join(photo_card(c, "fac", pre, t) for c in t["fac"])}</div>
</div></section>

<section class="sec" id="events" style="background:var(--sky)"><div class="wrap">
 <div class="sec-h"><div><h2>{e(t["evH"])}</h2><p>{e(t["evP"])}</p></div><a class="more" href="https://www.aichiskyexpo.com/ase-event/" target="_blank" rel="noopener">{e(t["evMore"])}</a></div>
 <div class="board" aria-label="{e(t["evH"])}"><div class="board-top"><span>✈ {e(t["boardTitle"])}</span><time></time></div><ol>{events}</ol></div>
 <p class="credit-line" style="margin-top:10px">{e(t["evNote"])}</p>
</div></section>

<section class="sec film" id="film"><div class="wrap">
 <div class="sec-h"><div><h2>{e(t["filmH"])}</h2><p>{e(t["filmP"])}</p></div></div>
 <div class="film-grid">
  <div class="rv">
   <div class="player" data-yt="{SITE["yt"]}">
    {img("assets/img/film-poster.jpg", t["filmAlt"], pre)}
    <button class="play" type="button" aria-label="{e(t["filmPlay"])}"><span><svg viewBox="0 0 24 24"><path d="M6 4l14 8-14 8z"/></svg></span></button>
    
   </div>
  </div>
  <div class="rv">
   <div class="totem" aria-label="{e(t["signLabel"])}">
    <div class="frame"><div class="screen"><video src="{pre}assets/video/signage-vertical.mp4" muted loop playsinline autoplay preload="metadata" poster="{pre}assets/img/building.jpg" aria-label="{e(t["signLabel"])}"></video><span class="glare"></span></div><span class="logo-bar">AICHI SKY EXPO</span></div>
    <div class="pole"></div><div class="base"></div>
   </div>
  </div>
 </div>
</div></section>

<section class="sec" id="access"><div class="wrap">
 <div class="sec-h"><div><h2>{e(t["accH"])}</h2><p>{e(t["accP"])}</p></div><a class="more" href="access/">{e(t["accMoreL"])}</a></div>
 <div class="access-top">
  <div class="quick rv"><span>{e(t["q1a"])}</span><span class="big">5<small style="font-size:.4em"> min</small></span><strong>{e(t["q1b"])}</strong></div>
  <div class="quick rv" style="background:var(--blue)"><span>{e(t["q2a"])}</span><span class="big">28<small style="font-size:.4em"> min</small></span><strong>{e(t["q2b"])}</strong></div>
 </div>
{access_summary(lang, pre)}
 <div class="mapbox rv"><address><strong>Aichi Sky Expo {e(t["official"])}</strong><br>{e(t["addr"])}<br>TEL <a href="tel:+81569382361">0569-38-2361</a> / FAX 0569-38-2371</address>
  <a class="btn btn-n" href="https://www.google.com/maps/search/?api=1&query=Aichi+Sky+Expo" target="_blank" rel="noopener">Google Map</a></div>
</div></section>

<section class="sec" id="support" style="padding-top:0"><div class="wrap">
 <div class="sec-h"><div><h2>{e(t["supH"])}</h2><p>{e(t["supP"])}</p></div></div>
 <div class="grid g4">{"".join(photo_card(c, "sup", pre, t) for c in t["sup"])}</div>
</div></section>

<section class="sec" style="background:var(--sky)" id="news"><div class="wrap">
 <div class="sec-h"><div><h2>{e(t["newsH"])}</h2></div><a class="more" href="{t["newsMore"]}" target="_blank" rel="noopener">{e(t["newsMoreL"])}</a></div>
 <ul class="news">{news}</ul>
</div></section>

{contact_sec(t)}
'''
    return shell(t, lang, pre, './', './' if lang == 'ja' else '../', 'en/' if lang == 'ja' else './', 'organizer-top/' if lang == 'ja' else 'organizer-top-en/', '', t['title'], t['desc'], 'assets/img/hero.jpg', body)


from organizer import org_page
from access import access_block, access_summary, access_page, ASSETS as ACCESS_ASSETS



if __name__ == "__main__":
    from gen_site import generate, link_fix
    from events import events_page
    gen, have = generate(shell, contact_sec) if (ROOT / "content/site/_index.json").exists() else ({}, set())
    pages = {"index.html": page("ja"), "en/index.html": page("en"),
             "organizer-top/index.html": org_page("ja", shell, photo_card, contact_sec),
             "en/organizer-top-en/index.html": org_page("en", shell, photo_card, contact_sec),
             "access/index.html": access_page("ja", shell, T), "en/access/index.html": access_page("en", shell, T),
             "ase-event/index.html": events_page(shell, contact_sec)}
    if have:
        for rel in list(pages):
            pages[rel] = link_fix(pages[rel], have, "../" * rel.count("/"))
    pages.update(gen)
    for rel, htm in pages.items():
        f = ROOT / rel; f.parent.mkdir(parents=True, exist_ok=True); f.write_text(htm, encoding="utf-8")
    print("built", len(pages), "pages  v" + VER)
