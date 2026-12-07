# -*- coding: utf-8 -*-
"""Designed sample of the official event list (https://www.aichiskyexpo.com/ase-event/), JA."""
import html, re, urllib.parse as up
from content import T

e = html.escape
U = "https://www.aichiskyexpo.com/wp-content/uploads/"
# (date text, title, category, halls, image path under uploads, event official site)  -- from the official list, Dec 2026
EVENTS = [
 ("2026.12.04 (Fri) - 2026.12.07 (Mon)", "第64回　技能五輪全国大会", "スポーツ", "ホールA、B、C、D、多目的利用地", "2026/07/名称未設定のデザイン-4.png", "https://www.javada.or.jp/jigyou/gino/zenkoku/index.html"),
 ("2026.12.04 (Fri) - 2026.12.06 (Sun)", "第46回 全国障害者技能競技大会 全国アビリンピック", "", "ホールE、F", "2026/10/アビリンピック.png", "https://www.jeed.go.jp/disability/activity/abilympics/national/46th_kaisai_gaiyou.html"),
 ("2026.12.12 (Sat) - 2026.12.13 (Sun)", "第5回高校生ロボットシステムインテグレーション競技会/あいちロボフェス", "その他", "ホールC", "2026/05/高校生ロボットSIリーグ.png", "https://sileague.aichi.jp/index.html"),
 ("2026.12.12 (Sat) - 2026.12.13 (Sun)", "M!LK ARENA TOUR 2026-2027「シャカリキ レボリューション」", "コンサート・ショー", "ホールA", "2026/06/名称未設定のデザイン-1.png", "https://sd-milk.com/contents/1046046"),
 ("2026.12.12 (Sat) - 2026.12.12 (Sat)", "第14回全国少年少女チャレンジ創造コンテスト", "その他", "ホールD", "2026/06/名称未設定のデザイン-2.png", "https://kids.jiii.or.jp/main/challecon"),
 ("2027.01.08 (Fri) - 2027.01.10 (Sun)", "JMoF 2027", "その他", "ホールA", "2026/05/JMoF_1.png", "https://www.jmof.jp/"),
 ("2027.01.10 (Sun) - 2027.01.10 (Sun)", "Wan! wonder FES", "その他", "ホールF", "2026/10/Wan-Wonder-Fes.png", "https://kimimo.jp/wanwonderfes/"),
 ("2027.01.15 (Fri) - 2027.01.17 (Sun)", "ミュージカル『刀剣乱舞』 ～真剣乱舞祭2026～", "コンサート・ショー", "ホールA", "2026/08/名称未設定のデザイン-3.png", "https://musical-toukenranbu.jp/pages/shinkenranbusai2026"),
 ("2027.01.16 (Sat) - 2027.01.16 (Sat)", "ユニアリフェスティバル 26-27", "ゲーム", "ホールD", "2026/03/800×600-HPビジュアル-2.png", "https://www.unionarena-tcg.com/jp/events/uniare-fes/2026/"),
 ("2027.01.30 (Sat) - 2027.01.31 (Sun)", "STARGLOW 1st Arena Tour 2027 Aurora – The Dawn –", "コンサート・ショー", "ホールA", "2026/10/STARGLOW-1.png", "https://starglow.tokyo"),
 ("2027.02.06 (Sat) - 2027.02.07 (Sun)", "GLAY ARENA TOUR 2026-2027 “EXOFIRE”", "コンサート・ショー", "ホールA", "2026/08/1.png", "https://www.glay.co.jp/feature/arenatour2026_27"),
 ("2027.02.06 (Sat) - 2027.02.07 (Sun)", "プレイヤーズコンベンション　愛知2027", "ゲーム", "ホールD", "2026/11/名称未設定のデザイン.png", "https://mtg-jp.com/events/detail/0000053/"),
 ("2027.02.13 (Sat) - 2027.02.14 (Sun)", "ジャパンレプタイルズショー in 愛知", "展示会", "ホールF", "2026/11/レプタイルズ.png", "https://www.rep-japan.co.jp/jrs/"),
 ("2027.02.20 (Sat) - 2027.02.21 (Sun)", "Travis Japan Concert Tour 2027 Jewelry Basket", "コンサート・ショー", "ホールA", "2026/11/Travis-Japan.png", "https://www.universal-music.co.jp/travisjapan/news/2026-10-28-2/"),
 ("2027.02.28 (Sun) - 2027.02.28 (Sun)", "デュエル・マスターズ　25周年ツアー", "ゲーム", "ホールD、E", "2026/07/名称未設定のデザイン.png", "https://dm25th-tour.jp/"),
 ("2027.03.13 (Sat) - 2027.03.14 (Sun)", "RUMBLE×JAG 2027", "コンサート・ショー", "ホールA", "2026/09/Rumble-JAG.png", "https://satanic.jp/contents/1073250"),
 ("2027.03.20 (Sat) - 2027.03.21 (Sun)", "Creepy Nuts ONEMAN TOUR 2027", "コンサート・ショー", "ホールA", "2026/08/名称未設定のデザイン.png", "https://creepynuts.com/onemantour2027/"),
 ("2027.04.09 (Fri) - 2027.04.11 (Sun)", "第6回名古屋モーターサイクルショー", "展示会", "ホールE、F", "2026/11/名古屋MCS.png", "https://motorcycle-show.jp/"),
 ("2027.05.07 (Fri) - 2027.05.09 (Sun)", "ポケモンカードゲーム チャンピオンズリーグ2027 愛知", "ゲーム", "ホールE、F", "2026/11/ポケモンチャンピオンズリーグ.png", "https://www.pokemon-card.com/"),
 ("2027.05.19 (Wed) - 2027.05.21 (Fri)", "国際畜産総合展2027 from IPPS", "展示会", "ホールD、E、F", "2026/09/コクサイ畜産総合展2027from-IPPS.png", "https://ipps.gr.jp/"),
 ("2027.06.02 (Wed) - 2027.06.04 (Fri)", "AXIA EXPO 2027", "展示会", "ホールA", "2026/09/AXIA-EXPO-2027.png", "https://axia-expo.nikkan.co.jp/"),
 ("2027.06.23 (Wed) - 2027.06.25 (Fri)", "AGTS農業展 in 愛知", "展示会", "ホールF", "2026/09/名称未設定のデザイン-2.png", "https://agts-expo.jp/"),
 ("2027.08.06 (Fri) - 2027.08.08 (Sun)", "プライベートイベント", "その他", "ホールA", "2025/10/HP用画像-800-x-600-px-800-x-600-px.png", ""),
 ("2027.08.23 (Mon) - 2027.08.28 (Sat)", "第25回学生フォーミュラ日本大会2027", "その他", "ホールE、F、多目的利用地", "2026/10/名称未設定のデザイン.png", ""),
]
CATS = ["コンサート・ショー", "展示会", "ゲーム", "スポーツ", "セミナー・シンポジウム", "その他"]
WD = {"Mon": "月", "Tue": "火", "Wed": "水", "Thu": "木", "Fri": "金", "Sat": "土", "Sun": "日"}


def parse(d):
    m = re.findall(r"(\d{4})\.(\d{2})\.(\d{2}) \((\w{3})\)", d)
    (y1, m1, d1, w1), (y2, m2, d2, w2) = m[0], m[-1]
    return (f"{y1}-{m1}-{d1}", f"{y2}-{m2}-{d2}", (y1, m1, d1, w1), (y2, m2, d2, w2))


def assets():
    return "".join(f"assets/img/ev/ev{i+1:02d}.png {U}{ev[4]}\n" for i, ev in enumerate(EVENTS))


def hallmap(halls):
    """Tiny schematic of halls A to F (+ outdoor area), lit where the event is held."""
    on = set(re.findall(r"[A-F]", halls)) | ({"O"} if "多目的" in halls else set())
    cell = lambda k, x, y, w, h: f'<g class="{"on" if k in on else ""}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/><text x="{x+w/2}" y="{y+h/2+4}">{k if k != "O" else "屋外"}</text></g>'
    return ('<svg class="hallmap" viewBox="0 0 260 120" role="img" aria-label="会場：' + e(halls) + '">'
            + "".join(cell(k, 10 + i * 40, 8, 38, 46) for i, k in enumerate("BCDEF")) + cell("A", 10, 66, 78, 46) + cell("O", 210, 66, 40, 46) + "</svg>")


def gcal(title, s, en, url):
    d2 = __import__("datetime").date.fromisoformat(en) + __import__("datetime").timedelta(days=1)
    q = {"action": "TEMPLATE", "text": title, "dates": s.replace("-", "") + "/" + d2.isoformat().replace("-", ""),
         "location": "Aichi Sky Expo（愛知県国際展示場）愛知県常滑市セントレア5-10-1", "details": url or "https://www.aichiskyexpo.com/ase-event/"}
    return "https://calendar.google.com/calendar/render?" + up.urlencode(q)


def events_page(shell, contact_sec):
    t = T["ja"]
    pre = "../"
    months, cards = {}, []
    for i, (d, title, cat, halls, img, url) in enumerate(EVENTS):
        s, en, a, b = parse(d)
        ym = s[:7]
        months.setdefault(ym, 0); months[ym] += 1
        when = f"{int(a[1])}/{int(a[2])}（{WD[a[3]]}）" + ("" if s == en else f" 〜 {int(b[1])}/{int(b[2])}（{WD[b[3]]}）")
        catchip = f'<span class="evcat">{e(cat)}</span>' if cat else ""
        link = f'<a class="btn btn-n" href="{url}" target="_blank" rel="noopener">イベント公式HPへ</a>' if url else '<p class="muted">公式サイトの情報はありません。</p>'
        cards.append(f'''<button class="card evcard rv" type="button" data-g="ev" data-s="{s}" data-e="{en}" data-cat="{e(cat or "その他")}" data-ym="{ym}" aria-haspopup="dialog">
 <div class="ph"><img src="{pre}assets/img/ev/ev{i+1:02d}.png" alt="{e(title)}" width="800" height="600" loading="lazy"></div>
 <div class="stub"><b>{int(a[1])}<small>月</small></b><i>{int(a[2])}</i><span>{WD[a[3]]}</span></div>
 <span class="evst"></span>
 <div class="evinfo">{catchip}<h3>{e(title)}</h3><p>{e(when)} ・ {e(halls)}</p></div>
 <div class="card-detail" data-title="{e(title)}"><div data-media><img src="{pre}assets/img/ev/ev{i+1:02d}.png" alt="{e(title)}"></div>
  <div data-body>{catchip}<h3>{e(title)}</h3><p class="sub">{a[0]}年{e(when)}</p>
   <dl class="evdl"><dt>会場</dt><dd>{e(halls)}</dd></dl>{hallmap(halls)}
   <div class="btns">{link}<a class="btn btn-w" style="border:1px solid var(--navy)" href="{gcal(title, s, en, url)}" target="_blank" rel="noopener">Googleカレンダーに追加</a></div></div></div>
</button>''')
    mnav = "".join(f'<button type="button" class="mo" data-ym="{ym}"><small>{ym[:4]}</small><b>{int(ym[5:])}<span>月</span></b><i>{n}件</i></button>' for ym, n in months.items())
    chips = '<button type="button" class="chip on" data-cat="">すべて</button>' + "".join(f'<button type="button" class="chip" data-cat="{c}">{c}</button>' for c in CATS)
    body = f'''
<section class="phero small evhero" aria-label="イベント情報"><div class="ph"><img src="{pre}assets/img/hall-a-live.jpg" alt="展示ホールAでのコンサート" width="800" height="534"></div>
 <div class="hero-glass"><nav class="crumbs"><a href="../">トップ</a> › <a href="../visitors/">来場者向けTOP</a> › <span>イベント情報</span></nav><h1>イベント情報</h1><p>これからAichi Sky Expoで開催されるイベントです。</p></div></section>
<div class="wrap evwrap">
 <div class="evnow rv" id="evnow" hidden><div class="l"><span class="lbl">NOW ON</span><h2></h2><p></p></div><div class="r"><span class="lbl">NEXT</span><strong></strong><p class="cd"></p></div></div>
 <div class="evbar">
  <div class="months scroll" role="group" aria-label="月で絞り込み"><button type="button" class="mo on" data-ym=""><small>ALL</small><b>全</b><i>{len(EVENTS)}件</i></button>{mnav}</div>
  <div class="chips" role="group" aria-label="カテゴリで絞り込み">{chips}</div>
  <label class="past"><input type="checkbox" id="showpast"> 終了したイベントも表示</label>
 </div>
 <p class="evcount" aria-live="polite"></p>
 <div class="grid g4 evgrid">{"".join(cards)}</div>
 <p class="evempty" hidden>該当するイベントはありません。</p>
 <p class="credit-line">※ 公式サイトのイベント情報（2026年12月時点）をもとにしたサンプルです。日程・内容は各イベント公式サイトでご確認ください。</p>
</div>
{contact_sec(t)}
'''
    return shell(t, "ja", pre, "../", "./", "../en/", "../organizer-top/", "ase-event/", "イベント情報 | Aichi Sky Expo", "Aichi Sky Expo（愛知県国際展示場）で開催されるコンサート、展示会、ゲーム、スポーツなどのイベント情報。", "assets/img/hall-a-live.jpg", body)
