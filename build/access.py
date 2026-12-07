# -*- coding: utf-8 -*-
"""Access section (mirrors the official Access block: public transport / walking from the airport / car) + the 6 info banners."""
import html
from content import ICONS

e = html.escape
A = "https://www.aichiskyexpo.com"

AC = {
 "ja": {
  "tabsH": [("trans", "公共交通機関でのアクセス"), ("airport", "空港からの徒歩案内"), ("car", "車でのアクセス")],
  "trans": [
   ("plane", "飛行機", "飛行機でお越しの場合は中部国際空港セントレアの便をご利用ください。中部国際空港セントレアから徒歩5分です。", "access-plane.png", "名鉄名古屋駅から中部国際空港駅までの案内図", ("フライト検索へ", "https://www.centrair.jp/flight/search/")),
   ("train", "電車", "名古屋鉄道を利用して、ミュースカイ（特別車両）で名鉄名古屋駅から中部国際空港駅まで最速28分で到着します。（乗車券のほかに特別車両券が必要です）", "access-train.png", "名鉄名古屋駅から中部国際空港駅までの案内図", ("名鉄時刻検索", "https://top.meitetsu.co.jp/")),
   ("shinkansen", "新幹線", "", "access-shinkansen.png", "新幹線でお越しの方の案内図", ("新幹線時刻検索", "https://jr-central.co.jp/")),
   ("ship", "高速船", "三重・津（なぎさまち）と中部国際空港セントレア間は高速船が毎日運航しています。高速船ターミナル／船着場から徒歩で約5分です。", "access-boat.png", "高速船案内図", ("高速船時刻表へ", "https://www.centrair.jp/access/ship.html")),
   ("bus", "バス", "名古屋駅・栄・藤が丘・金城ふ頭・豊川・浜松・磐田・掛川など各方面からの空港直行バスは、セントレア空港バスのりば・おりばより運行しています。", None, None, ("空港バスを見る", "https://www.centrair.jp/access/bus.html")),
  ],
  "walkP": "名鉄中部国際空港駅からの行き方です。写真をタップすると拡大し、左右のスワイプで次のステップへ進めます。",
  "videoH": "動画案内", "photoH": "写真案内",
  "walk": [("名鉄中部国際空港駅改札口", "中部国際空港駅の改札を出ます。"), ("アクセスプラザ分岐", "改札を出たらすぐにT2方面に向かいます。"),
           ("アクセスプラザ出口", "こちらの自動ドアから空港を出てまっすぐ進みます。"), ("連絡通路", "そのまま、まっすぐ歩道を進みます。"),
           ("連絡通路突き当り右折", "Aichi Sky Expoの案内表示が見えたら右に曲がり、エレベーターまたは階段で下へ下ります。"),
           ("愛知県国際展示場前", "到着しました。"), ("展示場エントランス", "メインエントランスよりご入場ください。")],
  "carTabs": [("own", "自家用車でお越しの方"), ("taxi", "タクシーでお越しの方")],
  "carP": "車でお越しの場合は、大高料金所より知多半島道路へ乗り、半田中央JCTでセントレア方面に入ってください。知多横断道路・中部国際空港連絡道路（セントレアライン）セントレア東ICから約2分です。",
  "carMap": ("access-car.png", "自家用車でのアクセス案内図"),
  "car": [("セントレア東IC", "「セントレア東IC」で降ります。"), ("セントレア東交差点", "セントレア東交差点を直進してください。"), ("駐車場入り口", "誘導看板に従い、駐車場ゲートへお進みください。")],
  "parking": ("駐車場情報・ライブカメラ", A + "/parking/"),
  "taxiP": "タクシーをご利用の場合の所要時間と料金の目安です（有料道路の料金含まず）。交通事情等により変動しますので、ご了承ください。",
  "fares": [("名古屋駅より", "約50分", "約16,000円"), ("栄より", "約50分", "約15,500円"), ("豊田市より", "約60分", "約21,000円")],
  "taxi": [("名鉄タクシー", "名鉄知多タクシー株式会社", "0569-37-1112", "（24時間受付）", "http://www.chitataxi.co.jp/", "taxi.png"),
           ("サンレータクシー", "サンレー交通株式会社", "0569-37-1122", "", None, "taxi2.png"),
           ("知多つばめタクシー", "つばめグループ", "052-604-3322", "", "https://www.tsubame-taxi.or.jp/", "taxi3.jpg"),
           ("安全タクシー", "安全タクシー株式会社", "0569-21-0685", "", "https://www.handa-anzentx.co.jp/", "taxi4.png")],
  "op": "運営会社", "tel": "電話番号", "web": "Webサイト", "from": "出発地", "time": "所要時間", "fare": "料金の目安",
  "bannersH": "お知らせ・関連情報",
  "banners": [("tokonameshatoru-banner.jpg", "常滑市 シャトルバス・MICE関連のお知らせ", "https://www.tokoname-kankou.net/mice/news/detail/62/", "big"),
              ("omotenashi.jpg", "常滑市のおもてなし情報", "https://www.tokoname-kankou.net/mice/news/detail/55/", "big"),
              ("tokomice.gif", "とこなめMICE（常滑市観光協会）", "https://www.tokoname-kankou.net/mice/", "strip"),
              ("livecam.gif", "Aichi Sky Expo 駐車場ライブカメラ", A + "/parking/", "strip"),
              ("parking-info.gif", "駐車場料金のご案内", A + "/parking/#parking-fee", "strip")],
 },
 "en": {
  "tabsH": [("trans", "Public Transportation"), ("airport", "Walking from the Airport"), ("car", "By Car")],
  "trans": [
   ("plane", "By Air", "If you are arriving by plane, please use flights to Chubu Centrair International Airport. The venue is a 5 minute walk from the airport.", "access-plane-en.png", "Route guide from Meitetsu Nagoya to Chubu Centrair Airport", ("Go to Flight Search", "https://www.centrair.jp/flight/search/")),
   ("train", "By Train", "Take the Meitetsu μSKY Limited Express (reserved seats) from Meitetsu Nagoya Station to Central Japan International Airport Station. The fastest service takes about 28 minutes. A limited express ticket is required in addition to the regular fare.", "access-train-en.png", "Route map from Meitetsu Nagoya Station to Central Japan International Airport Station", ("Meitetsu Timetable Search", "https://top.meitetsu.co.jp/")),
   ("shinkansen", "By Shinkansen", "", "access-shinkansen-en.png", "Access map for Shinkansen travelers", ("Shinkansen Timetable Search", "https://global.jr-central.co.jp/en/")),
   ("ship", "By Ferry", "A fast ferry runs daily between Tsu (Nagisamachi) in Mie and Chubu Centrair International Airport. The venue is about a 5 minute walk from the ferry terminal.", "access-boat-en.png", "Ferry access map", ("Ferry Timetable", "https://www.centrair.jp/en/access/ship.html")),
   ("bus", "By Bus", "Airport limousine buses run directly to Chubu Centrair International Airport from Nagoya Station, Sakae, Fujigaoka, Kinjo Futo, Toyokawa, Hamamatsu, Iwata, Kakegawa and more. All buses use the Centrair bus terminal.", None, None, ("Airport Bus Routes", "https://www.centrair.jp/en/access/bus.html")),
  ],
  "walkP": "Directions from Meitetsu Central Japan International Airport Station. Tap a photo to enlarge it, then swipe to the next step.",
  "videoH": "Video Guide", "photoH": "Photo Guide",
  "walk": [("Meitetsu Airport Station Gate", "Exit the ticket gate at Central Japan International Airport Station."), ("Access Plaza Junction", "After the gate, head toward T2 (Terminal 2)."),
           ("Access Plaza Exit", "Leave the airport through these automatic doors and continue straight."), ("Connecting Walkway", "Continue straight along the pedestrian walkway."),
           ("Turn Right at the End of the Walkway", "When you see signs for Aichi Sky Expo, turn right and go down by elevator or stairs."),
           ("In Front of Aichi Sky Expo", "You have arrived."), ("Exhibition Center Entrance", "Please enter through the main entrance.")],
  "carTabs": [("own", "By Private Car"), ("taxi", "By Taxi")],
  "carP": "If you are driving, enter the Chita Peninsula Road from the Odaka toll gate, then follow signs for Centrair at Handa Chuo JCT. From Centrair East IC on the Chita Transversal Road / Centrair Line, the venue is about 2 minutes away.",
  "carMap": ("access-car-en.png", "Access map for private cars"),
  "car": [("Centrair East IC", "Exit at Centrair East IC."), ("Centrair East Intersection", "Go straight through the Centrair East intersection."), ("Parking Entrance", "Follow the signs and proceed to the parking gate.")],
  "parking": ("Parking and live camera (Japanese)", A + "/parking/"),
  "taxiP": "Estimated travel times and fares by taxi, not including toll roads. Times and fares vary with traffic.",
  "fares": [("From Nagoya Station", "about 50 min", "around ¥16,000"), ("From Sakae", "about 50 min", "around ¥15,500"), ("From Toyota City", "about 60 min", "around ¥21,000")],
  "taxi": [("Meitetsu Taxi", "Meitetsu Chita Taxi Co., Ltd.", "0569-37-1112", " (open 24 hours)", "http://www.chitataxi.co.jp/", "taxi.png"),
           ("Sanrei Taxi", "Sanrei Kotsu Co., Ltd.", "0569-37-1122", "", None, "taxi2.png"),
           ("Chita Tsubame Taxi", "Tsubame Group", "052-604-3322", "", "https://www.tsubame-taxi.or.jp/", "taxi3.jpg"),
           ("Anzen Taxi", "Anzen Taxi Co., Ltd.", "0569-21-0685", "", "https://www.handa-anzentx.co.jp/", "taxi4.png")],
  "op": "Operator", "tel": "Phone", "web": "Website", "from": "From", "time": "Time", "fare": "Fare (approx.)",
  "bannersH": "Notices and Related Links",
  "banners": [("tokonameshatoru-banner.jpg", "Tokoname shuttle and MICE notice", "https://www.tokoname-kankou.net/mice/news/detail/62/", "big"),
              ("omotenashi-en.jpg", "Hospitality information from Tokoname", "https://www.tokoname-kankou.net/mice/news/detail/55/", "big"),
              ("tokomice.gif", "Tokoname MICE (Tokoname Tourism Association)", "https://www.tokoname-kankou.net/mice/", "strip"),
              ("asia-orpara.gif", "Notice for the Asian Games period (PDF, Japanese)", A + "/wp-content/uploads/2026/07/%E3%82%A2%E3%82%B8%E3%82%A2%E5%A4%A7%E4%BC%9A%E6%9C%9F%E9%96%93%E3%81%AE%E3%81%8A%E7%9F%A5%E3%82%89%E3%81%9B260709.pdf", "strip"),
              ("livecam.gif", "Aichi Sky Expo parking live camera", A + "/parking/", "strip"),
              ("parking-info.gif", "Parking fees", A + "/parking/#parking-fee", "strip")],
 },
}


def _step_cards(steps, files, group, pre):
    out = []
    for i, ((title, txt), f) in enumerate(zip(steps, files)):
        out.append(f'<button class="card step rv" type="button" data-g="{group}" aria-haspopup="dialog"><div class="ph"><img src="{pre}assets/img/{f}" alt="{e(title)}" width="758" height="506" loading="lazy" decoding="async"></div>'
                   f'<span class="num">{i+1}</span><div class="glass"><h3>{e(title)}</h3><p>{e(txt)}</p></div>'
                   f'<div class="card-detail" data-title="{e(title)}"><div data-media><img src="{pre}assets/img/{f}" alt="{e(title)}"></div>'
                   f'<div data-body><p class="sub">STEP {i+1}</p><h3>{e(title)}</h3><p>{e(txt)}</p></div></div></button>')
    return "".join(out)


def _btn(lbl, href):
    return f'<a class="btn btn-n" href="{href}" target="_blank" rel="noopener">{e(lbl)}</a>'


def access_block(lang, pre):
    a = AC[lang]
    tabs = "".join(f'<button type="button" role="tab" id="t-{k}" aria-controls="p-{k}" aria-selected="{str(i==0).lower()}">{ICONS[ic]}<span>{e(n)}</span></button>'
                   for i, (ic, n, *_r) in enumerate(a["trans"]) for k in [ic])
    panels = ""
    for i, (ic, n, txt, img, alt, (bl, bh)) in enumerate(a["trans"]):
        mp = f'<img class="route" src="{pre}assets/img/{img}" alt="{e(alt)}" loading="lazy">' if img else ""
        panels += f'<div class="tp" role="tabpanel" id="p-{ic}" aria-labelledby="t-{ic}"{"" if i==0 else " hidden"}><h4>{e(n)}</h4>{"<p>"+e(txt)+"</p>" if txt else ""}{mp}{_btn(bl, bh)}</div>'
    walk = _step_cards(a["walk"], [f"walk{i}.jpg" for i in range(1, 8)], "walk", pre)
    car = _step_cards(a["car"], ["car1.jpg", "car2.jpg", "car3.jpg"], "car", pre)
    fares = "".join(f"<tr><td>{e(f)}</td><td>{e(t)}</td><td>{e(y)}</td></tr>" for f, t, y in a["fares"])
    taxis = "".join(
        f'<div class="taxi rv"><img src="{pre}assets/img/{img}" alt="{e(n)}" width="160" height="160" loading="lazy"><div><h5>{e(n)}</h5>'
        f'<dl><dt>{e(a["op"])}</dt><dd>{e(op)}</dd><dt>{e(a["tel"])}</dt><dd><a href="tel:+81{tel.replace("-","")[1:]}">{tel}</a>{e(note)}</dd>'
        f'{f"<dt>{e(a[chr(119)+chr(101)+chr(98)])}</dt><dd><a href={w} target=_blank rel=noopener>{e(w)}</a></dd>" if w else ""}</dl></div></div>'
        for n, op, tel, note, w, img in a["taxi"])
    ctabs = "".join(f'<button type="button" role="tab" id="t-{k}" aria-controls="p-{k}" aria-selected="{str(i==0).lower()}"><span>{e(n)}</span></button>' for i, (k, n) in enumerate(a["carTabs"]))
    banners_big = "".join(f'<a class="bn big rv" href="{h}" target="_blank" rel="noopener"><img src="{pre}assets/img/{f}" alt="{e(alt)}" loading="lazy"></a>' for f, alt, h, k in a["banners"] if k == "big")
    banners_strip = "".join(f'<a class="bn strip rv" href="{h}" target="_blank" rel="noopener"><img src="{pre}assets/img/{f}" alt="{e(alt)}" loading="lazy"></a>' for f, alt, h, k in a["banners"] if k == "strip")
    th = dict(a["tabsH"])
    return f'''
 <div class="subnav">{"".join(f'<a href="#{k}">{e(n)}</a>' for k, n in a["tabsH"])}</div>
 <h3 class="acc-h" id="trans">{e(th["trans"])}</h3>
 <div class="tabs rv"><div class="tl" role="tablist">{tabs}</div>{panels}</div>
 <h3 class="acc-h" id="airport">{e(th["airport"])}</h3>
 <p class="acc-p">{e(a["walkP"])}</p>
 <div class="walk-grid">
  <div class="vguide rv"><h4>{e(a["videoH"])}</h4><div class="player" data-yt="zo-Ef1f-azg" data-noauto><img src="{pre}assets/img/walk-video.jpg" alt="{e(a["videoH"])}" loading="lazy"><button class="play" type="button" aria-label="{e(a["videoH"])}"><span><svg viewBox="0 0 24 24"><path d="M6 4l14 8-14 8z"/></svg></span></button></div></div>
  <div><h4 class="ph-h">{e(a["photoH"])}</h4><div class="grid g4 steps">{walk}</div></div>
 </div>
 <h3 class="acc-h" id="car">{e(th["car"])}</h3>
 <div class="tabs rv"><div class="tl" role="tablist">{ctabs}</div>
  <div class="tp" role="tabpanel" id="p-own" aria-labelledby="t-own"><p>{e(a["carP"])}</p><img class="route" src="{pre}assets/img/{a["carMap"][0]}" alt="{e(a["carMap"][1])}" loading="lazy">
   <h4 class="ph-h">{e(a["photoH"])}</h4><div class="grid g3 steps">{car}</div><p style="margin-top:14px">{_btn(*a["parking"])}</p></div>
  <div class="tp" role="tabpanel" id="p-taxi" aria-labelledby="t-taxi" hidden><p>{e(a["taxiP"])}</p>
   <table class="fares"><thead><tr><th>{e(a["from"])}</th><th>{e(a["time"])}</th><th>{e(a["fare"])}</th></tr></thead><tbody>{fares}</tbody></table>
   <div class="taxis">{taxis}</div></div>
 </div>
 <h3 class="acc-h">{e(a["bannersH"])}</h3>
 <div class="banners big">{banners_big}</div>
 <div class="banners strip">{banners_strip}</div>
'''


ASSETS = """
assets/img/access-plane.png {U}/2025/08/access-plane.png
assets/img/access-train.png {U}/2025/08/access-train.png
assets/img/access-shinkansen.png {U}/2025/08/access-shinkansen.png
assets/img/access-boat.png {U}/2025/08/access-boat.png
assets/img/access-car.png {U}/2025/08/access-car.png
assets/img/access-plane-en.png {U}/2025/09/access-plane-en.png
assets/img/access-train-en.png {U}/2025/09/access-train-en.png
assets/img/access-shinkansen-en.png {U}/2025/09/access-shinkansen-en.png
assets/img/access-boat-en.png {U}/2025/09/access-boat-en.png
assets/img/access-car-en.png {U}/2025/09/access-car-en.png
assets/img/taxi2.png {U}/2025/08/taxi2.png
assets/img/taxi3.jpg {U}/2025/08/taxi3.jpg
assets/img/taxi4.png {U}/2025/08/taxi4.png
assets/img/tokonameshatoru-banner.jpg {U}/2025/08/tokonameshatoru-banner.jpg
assets/img/omotenashi.jpg {U}/2026/05/omotenashi20260601.jpg
assets/img/omotenashi-en.jpg {U}/2026/05/omotenashi20260601-1.jpg
assets/img/tokomice.gif {U}/2025/08/tokomice.gif
assets/img/asia-orpara.gif {U}/2025/09/asia-orpara-en.gif
assets/img/livecam.gif {U}/2025/08/AichiSkyExpo_livecam_1606×333.gif
assets/img/parking-info.gif {U}/2025/09/parking-info3-1.gif
assets/img/walk-video.jpg https://i.ytimg.com/vi/zo-Ef1f-azg/hqdefault.jpg
""".replace("{U}", "https://www.aichiskyexpo.com/wp-content/uploads")


def access_summary(lang, pre):
    """Compact access block for the top page: three entry tiles into the access page."""
    a = AC[lang]
    base = "access/"
    icons = {"trans": "train", "airport": "walk", "car": "car"}
    photos = {"trans": "walk1.jpg", "airport": "walk6.jpg", "car": "car1.jpg"}
    leads = {"ja": {"trans": "飛行機・電車・新幹線・高速船・バス", "airport": "名鉄 中部国際空港駅から7ステップ", "car": "自家用車・タクシー・駐車場"},
             "en": {"trans": "Air, train, Shinkansen, ferry, bus", "airport": "7 steps from the Meitetsu station", "car": "Private car, taxi and parking"}}[lang]
    tiles = "".join(
        f'<a class="card atile rv" href="{base}#{k}"><div class="ph"><img src="{pre}assets/img/{photos[k]}" alt="" loading="lazy"></div>'
        f'<div class="glass">{ICONS[icons[k]]}<div><h3>{e(n)}</h3><p>{e(leads[k])}</p></div></div></a>'
        for k, n in a["tabsH"])
    return f'<div class="grid g3 atiles">{tiles}</div>'


def access_page(lang, shell, T):
    t = T[lang]
    pre = "../" if lang == "ja" else "../../"
    title = "アクセス" if lang == "ja" else "Access"
    desc = t["accP"]
    body = f'''
<section class="phero small" aria-label="{e(title)}"><div class="ph"><img src="{pre}assets/img/walk4.jpg" alt="" width="758" height="506"></div>
 <div class="hero-glass"><nav class="crumbs"><a href="../">{"トップ" if lang == "ja" else "Home"}</a> › <span>{e(title)}</span></nav><h1>{e(title)}</h1><p>{e(desc)}</p></div></section>
<div class="wrap sec" style="padding-top:28px">
 <div class="access-top">
  <div class="quick rv"><span>{e(t["q1a"])}</span><span class="big">5<small style="font-size:.4em"> min</small></span><strong>{e(t["q1b"])}</strong></div>
  <div class="quick rv" style="background:var(--blue)"><span>{e(t["q2a"])}</span><span class="big">28<small style="font-size:.4em"> min</small></span><strong>{e(t["q2b"])}</strong></div>
 </div>
 {access_block(lang, pre)}
 <div class="mapbox rv"><address><strong>Aichi Sky Expo {e(t["official"])}</strong><br>{e(t["addr"])}<br>TEL <a href="tel:+81569382361">0569-38-2361</a> / FAX 0569-38-2371</address>
  <a class="btn btn-n" href="https://www.google.com/maps/search/?api=1&query=Aichi+Sky+Expo" target="_blank" rel="noopener">Google Map</a></div>
</div>'''
    ja_href, en_href = ("./", "../en/access/") if lang == "ja" else ("../../access/", "./")
    org = pre + ("organizer-top/" if lang == "ja" else "en/organizer-top-en/")
    return shell(t, lang, pre, "../", ja_href, en_href, org, "access/", title + " | Aichi Sky Expo", desc, "assets/img/walk4.jpg", body)
