#!/usr/bin/env python3
"""Build tools.html (App Store style index) + tools/<slug>.html demo pages.

All demo content is invented sample data — no client/brand data.
Run: python3 build_tools.py
"""
import html
import os

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "tools")

CATS = [("all", "全部"), ("ev", "車輛認證"), ("pet", "寵物"), ("content", "內容"), ("sys", "系統工具")]

APPS = [
    dict(slug="evdash", mark="EV", name="EV Dashboard", ver="v2", cat="ev",
         tag="EV 認證流程嘅單一入口：收相、分類、改名、資料補全、審閱、出 PDF，一部車一條 timeline。",
         features=["階段追蹤：copied → classified → renamed → enriched → review → pdf",
                   "逐部車相片批處理：分類、改名、縮圖",
                   "每個階段一目了然，唔使追 Telegram",
                   "iPhone 友好 PWA"],
         stack="Python stdlib server · 單頁 HTML · PWA",
         demo=("EV Dashboard · 今日", [("BYD SEAL · 18 張相", "已分類", "warn"),
                                         ("DENZA D9 · 26 張相", "已補全", ""),
                                         ("XPENG G6 · 9 張相", "審閱中", "ok"),
                                         ("SKYWORTH K · 31 張相", "已出 PDF", "ok")])),
    dict(slug="tareview", mark="TA", name="TA001 審閱台", ver="v1", cat="ev",
         tag="喺 PDF 上面直接圈位＋文字或語音留言；位置＋內容雙重確認先算一條有效意見。",
         features=["PDF 逐頁瀏覽，直接圈住有問題嘅位置",
                   "文字或語音留言，兩樣齊才算一條有效意見",
                   "撳掣通知，回覆集中喺同一處",
                   "只讀 allowlist 內 PDF，唔准 path traversal"],
         stack="Python stdlib server · pdf.js · 單頁 HTML",
         demo=("TA001 審閱台 · TA001_M1_v3.pdf", [("第 12 頁 · 圈住 Battery Capacity", "留言 2", ""),
                                                   ("第 14 頁 · 語音留言 0:23", "待回覆", "warn"),
                                                   ("第 18 頁 · 已解決", "✓", "ok")])),
    dict(slug="taboard", mark="TB", name="類型評定進度板", ver="v1", cat="ev",
         tag="所有類型評定申請一覽：狀態、下一步、預計日期；單一個案可匯出 PNG／PDF。",
         features=["每宗申請一行：車型、狀態、下一步、預計日期",
                   "自動推算預計日期",
                   "連結 EV Dashboard 摘要",
                   "單一個案匯出 PNG／PDF 分享"],
         stack="Python stdlib server · 單頁 HTML",
         demo=("類型評定進度板", [("M1 私家車 · 2024 批次", "待補文件", "warn"),
                                    ("N1 輕型貨車", "審閱中", ""),
                                    ("的士", "已遞交", "ok"),
                                    ("預計完成 2027-01-15", "示例", "")])),
    dict(slug="rm", mark="RM", name="RM 文件檢驗", ver="v1.0", cat="ev",
         tag="註冊製造商（RM）13 項 Checklist、文件版本追蹤、文字檢驗（術語／簽署人／一致性）。",
         features=["13 項 Checklist：未收／已收／已檢／有問題／已批",
                   "每份文件版本追蹤（v1、v2…）＋ hash 記錄",
                   "文字檢驗：術語用錯、簽署人、公司名／地址一致性、英式美式",
                   "品牌中立，可重複用喺每個新品牌"],
         stack="Python · 本機 Web UI",
         demo=("RM 文件檢驗 · 示例品牌", [("A 授權書 · v3", "已檢", "ok"),
                                            ("第 10 項 Dealer 用詞", "有問題", "warn"),
                                            ("第 7 項 簽署人", "✓", "ok"),
                                            ("附件 1 版本", "v2", "")])),
    dict(slug="ta001tool", mark="T1", name="TA001 雙欄核對工具", ver="v1", cat="ev",
         tag="左邊證據報告、右邊官方表格；撳表格一格，左邊即刻跳去來源並高亮。",
         features=["M1 私家車、N1 輕型貨車兩款官方表",
                   "左邊加入證據 PDF，右邊自動填好嘅值",
                   "撳一格 → 左邊跳去來源位置並高亮",
                   "單一 HTML 檔，離線都用得"],
         stack="單檔 HTML · pdf.js · 6.9 MB",
         demo=("TA001 雙欄核對工具 · M1 私家車", [("表格第 3 行", "已核對", "ok"),
                                                    ("表格第 12 行 Battery Capacity", "待核", "warn"),
                                                    ("表格第 33 行", "已核對", "ok")])),
    dict(slug="dn", mark="DN", name="汽車交付單生成器", ver="v1", cat="ev",
         tag="輸入車輛資料，自動出汽車交付單；資料齊就一鍵出 PDF。",
         features=["表單填寫車輛、車主、交車資料",
                   "自動計算、格式統一",
                   "一鍵輸出 PDF"],
         stack="Cloudflare Worker · 單頁 HTML",
         demo=("汽車交付單生成器", [("車型 · TEST MODEL 2025", "已填", "ok"),
                                      ("車主姓名", "已填", "ok"),
                                      ("交車日期", "2027-01-08", ""),
                                      ("輸出", "PDF 已備妥", "ok")])),
    dict(slug="petmed", mark="PM", name="寵物管家", ver="v1", cat="pet",
         tag="寵物用藥追蹤：藥物、劑量、時間表同紀錄，唔會漏咗餵藥。",
         features=["每隻寵物各自嘅用藥時間表",
                   "藥物標籤掃描／資料輸入",
                   "今日清單：未餵／已餵",
                   "用藥紀錄可回溯"],
         stack="Python · 單頁 HTML",
         demo=("寵物管家 · 今日", [("點心 · 心絲蟲藥", "今晚 20:00", "warn"),
                                     ("牛奶妹 · 抗生素", "已服用", "ok"),
                                     ("點心 · 止癢藥", "已服用", "ok")])),
    dict(slug="study", mark="ST", name="考試溫書", ver="v1", cat="pet",
         tag="寵物美容考試題庫：逐題溫習、背誦卡、模擬試卷。",
         features=["題庫按章節分類",
                   "答錯即時睇解釋",
                   "隨機抽題自測",
                   "斷網都用得"],
         stack="單頁 HTML",
         demo=("考試溫書 · 模擬測驗", [("第 3 章 · 皮膚病學", "12 題", ""),
                                        ("隨機測驗", "20 題", ""),
                                        ("上次得分", "84 分", "ok")])),
    dict(slug="cowpetstore", mark="CP", name="CowPetStore", ver="v1", cat="pet",
         tag="韓日寵物好物網店：商品頁、價錢、落單說明，專人代購直送香港。",
         features=["產品卡（相片、規格、價錢）",
                   "按分類搜尋",
                   "落單流程說明",
                   "手機優先"],
         stack="Cloudflare Pages · 靜態站",
         demo=("CowPetStore · 商品", [("No.116 震震烏龜玩具", "HK$79", ""),
                                       ("No.117 震震蟹玩具", "HK$79", ""),
                                       ("No.118 套裝", "HK$139", ""),
                                       ("新上架 3 件", "待上架", "warn")])),
    dict(slug="cowpetadmin", mark="CA", name="CowPetStore 後台", ver="v1", cat="pet",
         tag="上架、訂單、出貨管理：由收到貨相到發佈一條龍。",
         features=["產品上架／下架、草稿狀態",
                   "訂單同出貨清單",
                   "批次採購與上架",
                   "出貨通知"],
         stack="Cloudflare Pages · 單頁 HTML",
         demo=("CowPetStore 後台", [("新訂單", "3 件 · 待出貨", "warn"),
                                     ("草稿", "12 件", ""),
                                     ("今期上架", "8 件", "ok")])),
    dict(slug="cars", mark="CF", name="二手車搜尋 Car Finder", ver="Beta", cat="content",
         tag="輸入車型、年式、顏色、波箱，即時抓日本二手車放盤，附原車頁截圖同港元價。",
         features=["按車型／年式／顏色／波箱搜尋",
                   "每部車附原頁截圖",
                   "日圓＋港幣價、車行、連結",
                   "結果 15 分鐘快取"],
         stack="Cloudflare Worker · Flask · Playwright 截圖",
         demo=("Car Finder · 搜尋結果", [("Honda N-BOX · 2021", "¥1,230,000", ""),
                                          ("Suzuki Spacia · 2022", "¥1,480,000", ""),
                                          ("Daihatsu Tanto · 2020", "¥980,000", ""),
                                          ("換算 港元", "× 0.053", "ok")])),
    dict(slug="travel", mark="TR", name="旅行指南", ver="v1", cat="content",
         tag="首爾等地嘅景點、餐廳互動地圖指南，按地區分類，手機優先。",
         features=["地圖＋清單雙視圖",
                   "按地區／類型篩選",
                   "每個點有相、備註",
                   "手機優先"],
         stack="Cloudflare Worker · 靜態站",
         demo=("旅行指南 · 首爾", [("聖水洞", "12 個點", ""),
                                     ("延南洞", "8 個點", ""),
                                     ("廣藏市場", "5 個點", "")])),
    dict(slug="services", mark="SV", name="服務管理台", ver="v1", cat="sys",
         tag="一頁睇全部本機服務狀態，開關、重啟，唔使逐個查。",
         features=["列出 launchd 服務狀態",
                   "一鍵開／關",
                   "按需啟動（省資源）",
                   "健康檢查"],
         stack="Python stdlib · 單頁 HTML",
         demo=("服務管理台", [("evdash", "running", "ok"),
                                ("ta-board", "on-demand", "warn"),
                                ("service-manager", "running", "ok"),
                                ("media", "running", "ok")])),
    dict(slug="followuptriage", mark="FU", name="跟進清單整理", ver="v1", cat="sys",
         tag="長期跟進事項逐件標記：跟／唔使跟／已完成，清單唔會越積越多。",
         features=["逐件標記：跟進、唔使跟、已完成",
                   "一頁睇晒待跟清單",
                   "同跟進登記對照",
                   "鍵盤快捷鍵"],
         stack="Python stdlib · 單頁 HTML",
         demo=("跟進清單整理", [("等廠方回覆 · 報價", "跟進中", "warn"),
                                  ("等署方回覆 · 查詢", "跟進中", "warn"),
                                  ("已回覆 · 完", "✓", "ok")])),
    dict(slug="album", mark="AL", name="相集拍攝", ver="v1", cat="sys",
         tag="活動相集工具：影相 → 自動上傳 → 格表 → 揀相，手機一頁搞掂。",
         features=["手機直接影相上傳（R2）",
                   "格表預覽、逐張揀選",
                   "自動寫入相集索引",
                   "唔使返電腦先整理"],
         stack="Cloudflare Worker · R2 · 單頁 HTML",
         demo=("相集拍攝 · TA 相集", [("已上傳", "42 張", "ok"),
                                        ("待上傳", "6 張", "warn"),
                                        ("已揀選", "18 張", "")])),
]

CSS = r"""
/* ---------- tools / app store ---------- */
.t-hero{padding-block:var(--s6) var(--s4)}
.t-hero h1{margin:var(--s3) 0 0; font-size:clamp(34px,6vw,56px); font-weight:600; letter-spacing:-.01em; color:var(--tx-1)}
.t-hero .lede{margin:var(--s3) 0 0; max-width:58ch; color:var(--tx-2)}
.t-stat{margin-top:var(--s4); font-family:var(--mono); font-size:12.5px; letter-spacing:.08em; color:var(--tx-3)}
.chips{display:flex; flex-wrap:wrap; gap:var(--s2); margin:var(--s4) 0 var(--s5); padding:0; list-style:none}
.chip{font:inherit; font-size:13px; padding:6px 14px; border:1px solid var(--line-strong); border-radius:999px; background:transparent; color:var(--tx-2); cursor:pointer}
.chip:hover{color:var(--tx-1)}
.chip[aria-pressed="true"]{background:var(--violet-600); border-color:var(--violet-600); color:#fff}
.apps{display:grid; grid-template-columns:repeat(auto-fill,minmax(300px,1fr)); gap:var(--s3); margin-bottom:var(--s7)}
.app{display:flex; gap:var(--s3); padding:var(--s4) var(--s3); border:1px solid var(--line); border-radius:var(--r); background:var(--surf-1); color:inherit; text-decoration:none; transition:border-color var(--t) var(--ease), background var(--t) var(--ease)}
.app:hover{border-color:var(--line-strong); background:var(--surf-2)}
.app[hidden]{display:none}
.icon{width:52px; height:52px; flex:none; border-radius:12px; display:grid; place-items:center; font-family:var(--mono); font-size:15px; letter-spacing:.04em; color:var(--violet-200); background:linear-gradient(135deg,var(--surf-3),var(--surf-2)); border:1px solid var(--line-strong)}
.icon.big{width:76px; height:76px; font-size:20px; border-radius:16px}
.app h3{margin:0; font-size:16px; font-weight:600; color:var(--tx-1)}
.app p{margin:4px 0 0; font-size:13.5px; line-height:1.6; color:var(--tx-3)}
.app .ameta{margin-top:8px; font-family:var(--mono); font-size:10.5px; letter-spacing:.08em; color:var(--tx-3)}

/* detail */
.tdetail{padding-block:var(--s5) var(--s7)}
.back{font-family:var(--mono); font-size:12px; letter-spacing:.06em; color:var(--tx-3); text-decoration:none}
.back:hover{color:var(--tx-1)}
.thead{display:flex; gap:var(--s4); align-items:flex-start; margin-top:var(--s5)}
.thead h1{margin:0; font-size:clamp(28px,5vw,44px); font-weight:600; color:var(--tx-1); line-height:1.15}
.thead .tag{margin:var(--s2) 0 0; max-width:56ch; color:var(--tx-2)}
.tchips{list-style:none; display:flex; flex-wrap:wrap; gap:var(--s2); padding:0; margin:var(--s4) 0 0}
.tchips li{font-family:var(--mono); font-size:11px; letter-spacing:.05em; padding:4px 10px; border:1px solid var(--line-strong); border-radius:999px; color:var(--tx-2)}
.tsec{margin-top:var(--s6)}
.tsec h2{font-size:12px; font-family:var(--mono); letter-spacing:.14em; color:var(--tx-3); font-weight:400; margin:0 0 var(--s3); text-transform:uppercase}
.feats{margin:0; padding-left:18px; color:var(--tx-2); max-width:70ch}
.feats li{margin:6px 0}
.demo{border:1px solid var(--line-strong); border-radius:8px; background:var(--ink-850); overflow:hidden; max-width:640px}
.demo-bar{display:flex; align-items:center; gap:8px; padding:10px 14px; border-bottom:1px solid var(--line); font-family:var(--mono); font-size:11.5px; letter-spacing:.06em; color:var(--tx-3)}
.demo-bar i{width:9px; height:9px; border-radius:50%; background:var(--surf-3); display:inline-block}
.demo-body{padding:6px 0}
.drow{display:flex; justify-content:space-between; gap:var(--s3); padding:11px 16px; border-bottom:1px solid var(--line); font-size:14px; color:var(--tx-1)}
.drow:last-child{border-bottom:0}
.dpill{font-family:var(--mono); font-size:11px; letter-spacing:.04em; color:var(--tx-3); padding:2px 9px; border:1px solid var(--line); border-radius:999px; white-space:nowrap}
.dpill.ok{color:#86efac; border-color:rgba(134,239,172,.35)}
.dpill.warn{color:#fcd34d; border-color:rgba(252,211,77,.35)}
.dnote{margin:var(--s2) 0 0; font-size:12.5px; color:var(--tx-3)}
.tnode{display:flex; justify-content:space-between; margin-top:var(--s6); padding-top:var(--s4); border-top:1px solid var(--line); font-size:14px}
.tnode a{color:var(--tx-2)}
.tnode a:hover{color:var(--tx-1)}
@media (max-width:520px){
  .thead{flex-direction:column; gap:var(--s3)}
  .drow{font-size:13px}
}
"""

HEAD = """<!doctype html>
<html lang="zh-Hant">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{canonical}">
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="https://sunnychanszelong.com/assets/og.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="stylesheet" href="{css}">
<style>{extra_css}</style>
</head>
<body>
<header class="topbar">
  <div class="wrap bar">
    <span class="brand">
      <span class="mono">陳</span>
      <span>
        <span class="brand-t1">陳思朗</span><br>
        <span class="brand-t2">Sunny Chan</span>
      </span>
    </span>
    <nav class="navlinks">
      <a href="{home}#about">關於</a>
      <a href="{home}#work">工作</a>
      <a href="{home}#projects">項目</a>
      <a href="/tools">工具</a>
      <a href="{home}#dogs">點心 · 牛奶妹</a>
    </nav>
    <a class="btn" href="{home}#contact">聯絡</a>
  </div>
</header>
"""

FOOT = """
<footer class="wrap foot">
  <span>© 2026 陳思朗 Sunny Chan</span>
  <span>Hong Kong</span>
</footer>
</body>
</html>
"""


def esc(s):
    return html.escape(s, quote=True)


def build_index():
    cards = []
    for a in APPS:
        cards.append(
            f'<a class="app" href="/tools/{a["slug"]}" data-cat="{a["cat"]}">'
            f'<span class="icon">{esc(a["mark"])}</span>'
            f'<span><h3>{esc(a["name"])}</h3><p>{esc(a["tag"])}</p>'
            f'<span class="ameta">{esc(a["ver"])} · {dict(CATS)[a["cat"]]}</span></span></a>'
        )
    chips = "".join(
        f'<li><button class="chip" type="button" data-filter="{c}" aria-pressed="{"true" if c == "all" else "false"}">{esc(n)}</button></li>'
        for c, n in CATS
    )
    body = f"""
<main>
<section class="wrap t-hero">
  <p class="kicker">TOOLS · 工具</p>
  <h1>我起嘅工具</h1>
  <p class="lede">我自己寫、日常真係用緊嘅工具。每一樣都有示範版本 —— 示範入面全部係假資料，唔含任何客戶、品牌或個人資料。</p>
  <p class="t-stat">{len(APPS)} 個工具 · {len(CATS) - 1} 個類別</p>
  <ul class="chips" id="chips">{chips}</ul>
  <div class="apps" id="apps">
    {"".join(cards)}
  </div>
</section>
</main>
<script>
(function(){{
  var btns = document.querySelectorAll('.chip');
  var apps = document.querySelectorAll('.app');
  btns.forEach(function(b){{
    b.addEventListener('click', function(){{
      btns.forEach(function(x){{ x.setAttribute('aria-pressed','false'); }});
      b.setAttribute('aria-pressed','true');
      var f = b.dataset.filter;
      apps.forEach(function(a){{
        a.hidden = !(f === 'all' || a.dataset.cat === f);
      }});
    }});
  }});
}})();
</script>
"""
    title = "工具 · 陳思朗 Sunny Chan"
    desc = "陳思朗自建嘅工具：EV 認證、寵物、內容、系統工具，逐個有示範。"
    head = HEAD.format(title=esc(title), desc=esc(desc), canonical="https://sunnychanszelong.com/tools",
                       css="/assets/site.css", home="/", extra_css=CSS)
    with open(os.path.join(ROOT, "tools.html"), "w", encoding="utf-8") as f:
        f.write(head + body + FOOT)


def build_detail(a, cats):
    rows = "".join(
        f'<div class="drow"><span>{esc(l)}</span><span class="dpill {c}">{esc(r)}</span></div>'
        for l, r, c in a["demo"][1]
    )
    feats = "".join(f"<li>{esc(f)}</li>" for f in a["features"])
    body = f"""
<main class="wrap tdetail">
  <a class="back" href="/tools">← 全部工具</a>
  <div class="thead">
    <span class="icon big">{esc(a["mark"])}</span>
    <div>
      <h1>{esc(a["name"])}</h1>
      <p class="tag">{esc(a["tag"])}</p>
    </div>
  </div>
  <ul class="tchips">
    <li>版本 {esc(a["ver"])}</li>
    <li>{esc(dict(CATS)[a["cat"]])}</li>
    <li>{esc(a["stack"])}</li>
  </ul>

  <section class="tsec">
    <h2>Demo</h2>
    <div class="demo" role="img" aria-label="{esc(a["name"])} 示範畫面">
      <div class="demo-bar"><i></i><i></i><i></i><span>{esc(a["demo"][0])}</span></div>
      <div class="demo-body">{rows}</div>
    </div>
    <p class="dnote">示範畫面用假資料重繪；實際工具只喺內部網絡運行，唔會公開。</p>
  </section>

  <section class="tsec">
    <h2>功能</h2>
    <ul class="feats">{feats}</ul>
  </section>

  <section class="tsec">
    <h2>技術</h2>
    <p>{esc(a["stack"])}</p>
  </section>

  <nav class="tnode" aria-label="工具導覽"></nav>
</main>
"""
    # prev/next links
    idx = [x["slug"] for x in APPS].index(a["slug"])
    prev_a = APPS[idx - 1] if idx > 0 else APPS[-1]
    next_a = APPS[(idx + 1) % len(APPS)]
    nav = (f'<a href="/tools/{prev_a["slug"]}">← {esc(prev_a["name"])}</a>'
           f'<a href="/tools/{next_a["slug"]}">{esc(next_a["name"])} →</a>')
    body = body.replace('<nav class="tnode" aria-label="工具導覽"></nav>',
                        f'<nav class="tnode" aria-label="工具導覽">{nav}</nav>')
    title = f'{a["name"]} · 工具 · 陳思朗 Sunny Chan'
    desc = a["tag"]
    head = HEAD.format(title=esc(title), desc=esc(desc),
                       canonical=f'https://sunnychanszelong.com/tools/{a["slug"]}',
                       css="/assets/site.css", home="/", extra_css=CSS)
    with open(os.path.join(OUT, f'{a["slug"]}.html'), "w", encoding="utf-8") as f:
        f.write(head + body + FOOT)


def main():
    os.makedirs(OUT, exist_ok=True)
    build_index()
    for a in APPS:
        build_detail(a, CATS)
    # sitemap
    urls = ["https://sunnychanszelong.com/", "https://sunnychanszelong.com/tools"]
    urls += [f'https://sunnychanszelong.com/tools/{a["slug"]}' for a in APPS]
    sm = ('<?xml version="1.0" encoding="UTF-8"?>\n'
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
          + "".join(f'  <url>\n    <loc>{u}</loc>\n    <lastmod>2026-12-28</lastmod>\n  </url>\n' for u in urls)
          + '</urlset>\n')
    with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write(sm)
    print(f"wrote tools.html, {len(APPS)} detail pages, sitemap ({len(urls)} urls)")


if __name__ == "__main__":
    main()
