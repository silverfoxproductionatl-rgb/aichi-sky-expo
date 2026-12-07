# -*- coding: utf-8 -*-
"""Organizer page (主催者の方へ) — mirrors https://www.aichiskyexpo.com/organizer-top/ and its EN version."""
import html
from content import T, ICONS

e = html.escape
A = "https://www.aichiskyexpo.com"
JA, EN = A + "/organizer-top/", A + "/en/organizer-top-en/"

# photo gallery (official gallery photos): file, JA caption, EN caption
GALLERY = [
    ("hall-a-live.jpg", "展示ホールA（コンサート）", "Exhibition Hall A (concert)"),
    ("gal-hall-a3.jpg", "展示ホールA（ステージ）", "Exhibition Hall A (stage)"),
    ("hall-a-stage.jpg", "展示ホールA（イベント）", "Exhibition Hall A (event)"),
    ("gal-hall-d2.jpg", "展示ホールD", "Exhibition Hall D"),
    ("gal-hall-d4.jpg", "展示ホールD（展示会）", "Exhibition Hall D (trade show)"),
    ("hall-exhibit.jpg", "展示ホールD（来場者）", "Exhibition Hall D (visitors)"),
    ("gal-hall-e.jpg", "展示ホールE", "Exhibition Hall E"),
    ("gal-hall-f.jpg", "展示ホールF", "Exhibition Hall F"),
    ("conference.jpg", "会議室L4〜L5", "Meeting Rooms L4 to L5"),
    ("entrance.jpg", "メインエントランス", "Main entrance"),
    ("gal-loading.jpg", "ローディングエリア", "Loading area"),
    ("gal-common2.jpg", "共用部", "Common area"),
    ("gal-common.jpg", "共用部（モール）", "Common area (mall)"),
    ("building.jpg", "建物前景", "Building exterior"),
    ("outdoor.jpg", "多目的利用地", "Multipurpose outdoor area"),
    ("parking.jpg", "駐車場", "Parking"),
]

O = {
 "ja": {
  "title": "主催者の方へ｜Aichi Sky Expo（愛知県国際展示場）",
  "desc": "Aichi Sky Expoで展示会・国際会議・コンサートを開催される主催者の方へ。施設案内、ご利用の流れ・料金、Welcome Support、資料ダウンロード。",
  "h1": "主催者の方へ",
  "lead": "日本初の国際空港直結型、日本唯一の常設保税展示場。ものづくりで世界をリードする愛知で、あなたのイベントを。",
  "jump": [("why", "選ばれる理由"), ("facilities", "施設案内"), ("gallery", "フォトギャラリー"), ("guide", "ご利用ガイド"), ("support", "Welcome Support"), ("download", "資料ダウンロード"), ("about", "About Us")],
  "whyH": "Aichi Sky Expoが選ばれる理由", "whyMore": (JA + "why_aichi-sky-expo/", "選ばれる理由一覧"),
  "facH": "施設案内", "facP": "天井高20mの無柱空間の展示ホールA、各10,000㎡の展示ホールB〜F（連結で総展示面積50,000㎡）、最大800㎡に拡張できる大会議室を含む18室の会議室、約36,000㎡の多目的利用地。",
  "facMore": (JA + "down-layout/", "各種施設レイアウト資料"),
  "galH": "フォトギャラリー", "galP": "写真をタップすると拡大し、左右のスワイプで次の写真へ進めます。", "galMore": (JA + "gallery/", "フォトギャラリー（公式）"),
  "guideH": "ご利用ガイド", "guideP": "Aichi Sky Expoの国際的な専門チームが多くのソリューションを提案し、イベントの成功をお手伝いします。",
  "guide": [("ご利用の流れ", "お問い合わせからご利用までの流れ", JA + "useflow/"), ("ご利用料金", "展示施設・会議室の料金", JA + "forusecharge/"),
            ("展示施設・会議室利用照会", "空き状況・ご利用のご相談", JA + "contact-foruse/"), ("活用事例", "会議種別・参加人数規模に合った事例", JA + "usage-scenario/")],
  "supH": "サポートメニュー「Welcome Support」",
  "supP": "催事主催者様・出展者様へ提供する特別支援メニューです。愛知県、AICEC（Aichi Sky Expo運営会社）により構成された「Aichi Sky Expo活性化推進機構」を始め、地域の行政・団体・企業が一丸となって主催者様を支援いたします。",
  "sup": [("Aichi Sky Expo利用促進補助金", "催事開催を支援することを目的とした補助金制度です。", JA + "ws-hojokin/"),
          ("ホテル特典", "Aichi Sky Expo近隣エリアで、催事主催者向けに特典のあるホテルを紹介します。", JA + "ws-hotel/"),
          ("レストラン情報", "主催者向けのレストラン情報", JA + "ws-restaurant/"), ("主催者向けの交通情報", "交通に関する情報", JA + "ws-traffic/"),
          ("広告掲載の情報", "広告掲載について", JA + "ws-media/"), ("観光情報", "周辺の観光情報", JA + "ws-tourist/"),
          ("Welcome Supportのお問い合わせ", "支援メニューのご相談", JA + "welcomesupport-contact/"), ("よくある質問", "ご利用前の疑問に", A + "/faq/")],
  "dlH": "資料ダウンロード", "dlP": "施設概要、レイアウト、申請書類など、イベント計画に必要な各種資料をダウンロードいただけます。",
  "dl": [("Aichi Sky Expoへの提出資料", "申請書類など", JA + "download-forase/"), ("他の機関への提出資料", "関係機関への届出書類", JA + "download-forother/"),
         ("各種施設レイアウト資料", "展示ホール・会議室のレイアウト", JA + "down-layout/"), ("各種料金表", "ご利用料金の資料", JA + "download-charge/"),
         ("パンフレット資料など", "施設パンフレット", JA + "download-pamphlet/")],
  "aboutH": "About Us",
  "about": [("会社概要／社長あいさつ", JA + "company-intro/"), ("事業内容／事業報告", JA + "business-info/"), ("ブランドコンセプト", JA + "brandconcept/"),
            ("SDGsへの取り組み", JA + "sdgs/"), ("出資会社", JA + "investmentcompany/"), ("財務情報／オープンブック", JA + "financial-info/"), ("求人情報", JA + "recruit/")],
  "open": "公式サイトで開く",
 },
 "en": {
  "title": "For Organizers | Aichi Sky Expo",
  "desc": "For organizers planning trade shows, conferences and concerts at Aichi Sky Expo: facilities, how to book, usage fees, Welcome Support and downloads.",
  "h1": "For Organizers",
  "lead": "Japan's first venue linked directly to an international airport, and its only permanent bonded exhibition hall, in a region that leads the world in manufacturing.",
  "jump": [("why", "Why Us"), ("facilities", "Facilities"), ("gallery", "Gallery"), ("guide", "Usage Guide"), ("support", "Welcome Support"), ("download", "Downloads"), ("about", "About Us")],
  "whyH": "Why Aichi Sky Expo", "whyMore": (EN + "why-aichi-sky-expo/", "Why Aichi Sky Expo"),
  "facH": "Facilities", "facP": "Exhibition Hall A with a 20 m ceiling and no pillars, Halls B to F at 10,000 m² each (50,000 m² combined), 18 meeting rooms including a large room that expands to 800 m², and about 36,000 m² of outdoor space.",
  "facMore": (EN + "down-layout/", "Facility layout documents"),
  "galH": "Photo Gallery", "galP": "Tap a photo to enlarge it, then swipe left or right to browse.", "galMore": (EN + "gallery/", "Official photo gallery"),
  "guideH": "Usage Guide", "guideP": "Our international team of specialists offers a wide range of solutions to help your event succeed.",
  "guide": [("Flow of Use", "From inquiry to your event day", EN + "useflow/"), ("Usage Fees", "Exhibition halls and meeting rooms", EN + "forusecharge/"),
            ("Exhibition Hall Inquiry", "Availability and planning", EN + "contact-foruse/"), ("Meeting Room Inquiry", "Availability and planning", EN + "contact-forconferuse/")],
  "supH": "Support Menu: Welcome Support",
  "supP": "A special assistance program for organizers and exhibitors, backed by the Aichi Sky Expo Promotion Organization (formed by Aichi Prefecture and AICEC, the venue's operator) together with local governments, organizations and businesses.",
  "sup": [("Usage Promotion Subsidy", "A subsidy program that supports hosting events.", EN + "ws-hojokin/"),
          ("Hotel Benefits", "Hotels near Aichi Sky Expo with special benefits for organizers.", EN + "ws-hotel/"),
          ("Restaurant Information", "Dining for organizers and attendees", EN + "ws-restaurant/"), ("Transportation for Organizers", "Getting people and cargo here", EN + "ws-traffic/"),
          ("Advertising Opportunities", "Promote your event", EN + "ws-media/"), ("Tourist Information", "Things to see nearby", EN + "ws-tourist/"),
          ("Contact Welcome Support", "Ask about the support menu", EN + "welcomesupport-contact/"), ("Case Studies", "Examples by event type and size", EN + "usage-scenario/")],
  "dlH": "Downloads", "dlP": "Facility overviews, layouts, application forms and more for planning your event.",
  "dl": [("Documents to submit to Aichi Sky Expo", "Application forms", EN + "download-forase/"), ("Documents to submit to other organizations", "Notifications to authorities", EN + "download-forother/"),
         ("Facility layout documents", "Halls and meeting rooms", EN + "down-layout/"), ("Price lists", "Usage fee documents", EN + "download-charge/"),
         ("Pamphlets and other documents", "Venue brochures", EN + "download-pamphlet/")],
  "aboutH": "About Us",
  "about": [("Company Overview / CEO Message", EN + "company-intro/"), ("Business Overview / Report", EN + "business-info/"), ("Brand Concept", EN + "brandconcept/"),
            ("SDGs Initiatives", EN + "sdgs/"), ("Investors", EN + "investmentcompany/"), ("Financial Information", EN + "financial-info/"), ("Careers", EN + "recruit/")],
  "open": "Open on the official site",
 },
}

ARROW = '<svg class="go" viewBox="0 0 24 24" aria-hidden="true"><path d="M7 17L17 7M9 7h8v8"/></svg>'


def link_cards(items, o, cls="g4"):
    return f'<div class="grid {cls}">' + "".join(
        f'<a class="lk rv" href="{h}" target="_blank" rel="noopener"><span class="no">{i+1:02d}</span><h3>{e(ti)}</h3>'
        f'{"<p>"+e(sub)+"</p>" if sub else ""}{ARROW}<span class="sr">{e(o["open"])}</span></a>'
        for i, (ti, sub, h) in enumerate(items)) + "</div>"


def gallery(lang, pre):
    out = []
    for f, ja, en in GALLERY:
        cap = ja if lang == "ja" else en
        out.append(f'<button class="card gal rv" type="button" data-g="gal" aria-haspopup="dialog"><div class="ph"><img src="{pre}assets/img/{f}" alt="{e(cap)}" width="800" height="534" loading="lazy" decoding="async"></div>'
                   f'<span class="cap">{e(cap)}</span><div class="card-detail" data-title="{e(cap)}"><div data-media><img src="{pre}assets/img/{f}" alt="{e(cap)}"></div>'
                   f'<div data-body><h3>{e(cap)}</h3><p class="sub">Aichi Sky Expo</p></div></div></button>')
    return '<div class="grid g4 small">' + "".join(out) + "</div>"


def org_page(lang, shell, photo_card, contact_sec):
    t, o = T[lang], O[lang]
    pre = "../" if lang == "ja" else "../../"
    sec = lambda id_, h, p, more, inner, style="": (
        f'<section class="sec" id="{id_}"{style}><div class="wrap"><div class="sec-h"><div><h2>{e(h)}</h2>{"<p>"+e(p)+"</p>" if p else ""}</div>'
        f'{f"<a class=more href={more[0]} target=_blank rel=noopener>{e(more[1])}</a>" if more else ""}</div>{inner}</div></section>')
    body = f'''
<section class="phero" aria-label="{e(o["h1"])}">
 <div class="ph"><img src="{pre}assets/img/hall-exhibit.jpg" alt="{e(t["fac"][1]["alt"])}" width="800" height="534"></div>
 <div class="hero-glass"><h1>{e(o["h1"])}</h1><p>{e(o["lead"])}</p></div>
</section>
<nav class="jump" aria-label="{e(o["h1"])}"><div class="wrap scroll">{"".join(f'<a href="#{a}">{e(l)}</a>' for a, l in o["jump"])}</div></nav>
{sec("why", o["whyH"], t["whyP"], o["whyMore"], '<div class="grid g3">' + "".join(photo_card(c, "owhy", pre, t) for c in t["why"][:3]) + "</div>")}
{sec("facilities", o["facH"], o["facP"], o["facMore"], '<div class="grid g3">' + "".join(photo_card(c, "ofac", pre, t) for c in t["fac"]) + "</div>", ' style="padding-top:0"')}
{sec("gallery", o["galH"], o["galP"], o["galMore"], gallery(lang, pre), ' style="background:var(--sky)"')}
{sec("guide", o["guideH"], o["guideP"], None, link_cards(o["guide"], o))}
{sec("support", o["supH"], o["supP"], None, link_cards(o["sup"], o), ' style="background:var(--sky)"')}
{sec("download", o["dlH"], o["dlP"], None, link_cards(o["dl"], o, "g5"))}
{sec("about", o["aboutH"], None, None, '<ul class="about">' + "".join(f'<li><a href="{h}" target="_blank" rel="noopener">{e(n)}</a></li>' for n, h in o["about"]) + "</ul>", ' style="padding-top:0"')}
{contact_sec(t)}
'''
    ja_href = "./" if lang == "ja" else "../../organizer-top/"
    en_href = "../en/organizer-top-en/" if lang == "ja" else "./"
    return shell(t, lang, pre, "../", ja_href, en_href, "./", "organizer-top/" if lang == "ja" else "organizer-top-en/", o["title"], o["desc"], "assets/img/hall-exhibit.jpg", body)
