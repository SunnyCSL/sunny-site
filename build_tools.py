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
.chip[aria-pressed="true"]{background:var(--pop); border-color:var(--pop); color:#052019; font-weight:600}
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

.fsec{padding:var(--s4) 0; border-top:1px solid var(--line)}
.fsec:first-of-type{border-top:0; padding-top:0}
.fsec h3{margin:0; font-size:17px; font-weight:600; color:var(--tx-1)}
.fnum{font-family:var(--mono); font-size:11px; color:var(--pop); margin-right:8px; letter-spacing:.08em}
.fdesc{margin:6px 0 0; color:var(--tx-2); max-width:62ch; font-size:14px}
.ffulfil{margin:6px 0 0; color:var(--tx-3); font-size:13.5px; max-width:62ch}
.ffulfil span{display:inline-block; font-family:var(--mono); font-size:10.5px; letter-spacing:.08em; color:var(--violet-300); border:1px solid var(--line-strong); border-radius:999px; padding:1px 8px; margin-right:8px}
.demo.mini{max-width:560px; margin-top:var(--s3)}
.demo.mini .drow{font-size:13.5px; padding:9px 14px}
@media (max-width:520px){
  .thead{flex-direction:column; gap:var(--s3)}
  .drow{font-size:13px}
}
"""

CSSLINK = '<link rel="stylesheet" href="/assets/tools.css">'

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
{extra_css}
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
      <a href="/ai">AI</a>
      <a href="{home}#dogs">點心 · 牛奶妹</a>
    </nav>
    <a class="btn solid" href="{home}#contact">聯絡</a>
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


# Hybrid tools ledger（2026-12-29 新 dossier 目錄表設計；同 hybrid/tools.html 一致）
LEDGER = [
    ("evdash", "EV Dashboard", "電動車資料板", "認證", "電動車批次資料板：每部車嘅文件狀態一屏睇晒。"),
    ("tareview", "TA001 審閱台", "TA001 Review Desk", "認證", "類型評定申請表逐項審閱同覆核。"),
    ("taboard", "類型評定進度板", "Type Approval Board", "認證", "每個申請個案去到邊一步，邊個等緊邊個。"),
    ("rm", "RM 文件檢驗", "RM Document Check", "認證", "製造商註冊申請嘅文件齊唔齊、對唔對。"),
    ("ta001tool", "TA001 雙欄核對工具", "TA001 Two-column Check", "認證", "原文同譯文並排，逐格核對申請表內容。"),
    ("dn", "汽車交付單生成器", "Delivery Note Generator", "交付", "入車輛資料即出交付文件，唔使人手抄。"),
    ("album", "相集拍攝", "Album Capture Site", "交付", "逐車拍相、改名、格表同示範相嘅拍攝站。"),
    ("petmed", "寵物管家", "Pet Manager", "寵物", "點心同牛奶妹嘅日常：用藥、體重同紀錄。"),
    ("cowpetstore", "CowPetStore", "CowPetStore shopfront", "寵物", "寵物用品選物店店面。"),
    ("cowpetadmin", "CowPetStore 後台", "CowPetStore admin", "寵物", "出卡、上架同訂單嘅採購後台。"),
    ("study", "考試溫書", "Exam Study", "個人", "溫書進度同 Flashcard。"),
    ("cars", "Car Finder", "Car Finder", "個人", "二手車盤搜尋同排價。"),
    ("travel", "旅行指南", "Travel Guide", "個人", "各城市景點餐廳，由出口行起嘅路線。"),
    ("services", "服務管理台", "Service Console", "系統", "自建服務嘅狀態同重啟入口。"),
    ("followuptriage", "跟進清單整理", "Follow-up Triage", "系統", "等緊廠方、署方定自己回覆嘅事項，逐項分級。"),
]



ICONS = {
    'evdash': '<svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4.5 16.5a8 8 0 1 1 15 0"/><path d="M12 16.5l4-5.5"/><path d="M8.5 16.5h7"/></svg>',
    'tareview': '<svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="5" y="3.5" width="14" height="17" rx="2"/><path d="M8.6 9.2l2 2 4.3-4.3"/><path d="M8.6 14h6.8"/><path d="M8.6 17h4.4"/></svg>',
    'taboard': '<svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3.5" y="4.5" width="17" height="15" rx="2"/><path d="M9.2 4.5v15"/><path d="M14.8 4.5v15"/><path d="M6 8h1.2"/><path d="M11.7 8h1.2"/><path d="M17.3 8h1.2"/></svg>',
    'rm': '<svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M13.5 20H7a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2h10a2 2 0 0 1 2 2v5"/><path d="M8 8.5h7"/><path d="M8 12h4"/><circle cx="16.3" cy="15.3" r="3"/><path d="M18.5 17.5 21 20"/></svg>',
    'ta001tool': '<svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3.5" y="4.5" width="7" height="15" rx="1.5"/><rect x="13.5" y="4.5" width="7" height="15" rx="1.5"/><path d="M10.5 9.5h3"/><path d="M12.3 8.1 13.7 9.5 12.3 10.9"/><path d="M13.5 14.5h-3"/><path d="M11.7 13.1 10.3 14.5 11.7 15.9"/></svg>',
    'dn': '<svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 7h11v9.5H3z"/><path d="M14 10.5h3.6L21 14v2.5h-7z"/><circle cx="7" cy="17.8" r="1.7"/><circle cx="16.8" cy="17.8" r="1.7"/></svg>',
    'album': '<svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 8.5h3.2L8.8 6h6.4l1.6 2.5H20v10.5H4z"/><circle cx="12" cy="13.3" r="3.2"/></svg>',
    'petmed': '<svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="7" cy="9.3" r="1.7"/><circle cx="10.6" cy="6.7" r="1.7"/><circle cx="14.3" cy="6.7" r="1.7"/><circle cx="17.4" cy="9.3" r="1.7"/><path d="M12 12.4c2.9 0 5.2 2 5.2 4.2 0 1.5-1.2 2.6-2.8 2.6-1 0-1.7-.5-2.4-.5s-1.4.5-2.4.5c-1.6 0-2.8-1.1-2.8-2.6 0-2.2 2.3-4.2 5.2-4.2z"/></svg>',
    'cowpetstore': '<svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 8h14l-1.2 11H6.2z"/><path d="M9 8a3 3 0 0 1 6 0"/></svg>',
    'cowpetadmin': '<svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 8h16"/><circle cx="9" cy="8" r="2.1"/><path d="M4 16h16"/><circle cx="15" cy="16" r="2.1"/></svg>',
    'study': '<svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4.5 5.6c2.4-1 5.3-1 7.5.5 2.2-1.5 5.1-1.5 7.5-.5v13c-2.4-1-5.3-1-7.5.5-2.2-1.5-5.1-1.5-7.5-.5z"/><path d="M12 6.1v13"/></svg>',
    'cars': '<svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="8"/><circle cx="12" cy="12" r="2.4"/><path d="M4.3 11h5.4"/><path d="M14.3 11h5.4"/><path d="M12 14.4V20"/></svg>',
    'travel': '<svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 21s6.4-5.6 6.4-11a6.4 6.4 0 1 0-12.8 0C5.6 15.4 12 21 12 21z"/><circle cx="12" cy="10" r="2.3"/></svg>',
    'services': '<svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="4" y="4.5" width="16" height="6.2" rx="1.6"/><rect x="4" y="13.3" width="16" height="6.2" rx="1.6"/><circle cx="7.6" cy="7.6" r=".9" fill="currentColor" stroke="none"/><circle cx="7.6" cy="16.4" r=".9" fill="currentColor" stroke="none"/></svg>',
    'followuptriage': '<svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 6.6l1.9 1.9 3.3-3.4"/><path d="M11.5 6.8h8.5"/><path d="M4 14l1.9 1.9 3.3-3.4"/><path d="M11.5 14.2h8.5"/><path d="M11.5 19.5h5.5"/></svg>',
}

TOOLS_HEAD = """<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>工具目錄 Tools Index：陳思朗 Sunny Chan</title>
<meta name="description" content="15 個自建工具嘅公開 demo 目錄：認證、寵物、旅行同系統管理。">
<meta name="theme-color" content="#F7F5FC">
<meta name="robots" content="index,follow">
<meta property="og:type" content="website">
<meta property="og:title" content="工具目錄 Tools Index：陳思朗 Sunny Chan">
<meta property="og:description" content="15 個自建工具嘅公開 demo 目錄：認證、寵物、旅行同系統管理。">
<meta property="og:url" content="https://sunnychanszelong.com/tools">
<meta property="og:image" content="https://sunnychanszelong.com/assets/og.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="canonical" href="https://sunnychanszelong.com/tools">
<link rel="stylesheet" href="/assets/hybrid.css">
</head>"""


def build_index():
    rows = "".join(
        f'<a class="row" href="/tools/{slug}"><span class="n">{i:02d}</span>'
        f'<span class="ti" aria-hidden="true">{ICONS.get(slug, "")}</span>'
        
        f'<b>{esc(big)}<small>{esc(small)}</small></b>'
        f'<span class="cat">{esc(cat)}</span><p>{esc(purpose)}</p></a>\n    '
        for i, (slug, big, small, cat, purpose) in enumerate(LEDGER, 1)
    )
    body = f"""<body class="tools-page">
<header class="topbar">
  <div class="wrap">
    <a class="brand" href="/#w5">← 返目錄 Back to dossier</a>
    <span class="right">SHEET 05 / 05　Tools index</span>
  </div>
</header>
<main class="wrap">
  <section class="tools-hero" aria-labelledby="h-tools">
    <p class="sheet-no"><b>SHEET 05 / 05</b>　霓虹都市 Neon City　工具目錄</p>
    <h1 id="h-tools">工具目錄<span>Tools Index</span><small>Fifteen self-built demos, open to the public.</small></h1>
    <p class="lede">呢啲唔係 side project 清單，係每日真係用緊嘅工具：認證文件、寵物日常、旅行路線同系統管理，全部自己寫、自己維護。<br><span class="en-line">Not a showcase list; these run daily. Certification paperwork, pet routines, travel routes and service management, all built and maintained in-house.</span></p>
    <div class="count"><span><b>{len(LEDGER)}</b> 個工具 tools</span><span><b>5</b> 個類別 categories</span><span>全部公開 demo · all public demos</span></div>
  </section>
  <section class="ledger" aria-label="工具清單 Tool list">
    <div class="head"><span>No.</span><span></span><span>工具 Tool</span><span>類別 Category</span><span>用途 Purpose</span></div>
    {rows}</section>
</main>
</body>
</html>
"""
    with open(os.path.join(ROOT, "tools.html"), "w", encoding="utf-8") as f:
        f.write('<!DOCTYPE html>\n<html lang="zh-Hant-HK">\n' + TOOLS_HEAD + "\n" + body)


def build_detail(a, cats):
    rows = "".join(
        f'<div class="drow"><span>{esc(l)}</span><span class="dpill {c}">{esc(r)}</span></div>'
        for l, r, c in a["demo"][1]
    )
    feats = "".join(f"<li>{esc(f)}</li>" for f in a["features"])
    secs = SECTIONS.get(a["slug"])
    if secs:
        parts = []
        for i, sec in enumerate(secs, 1):
            srows = "".join(
                f'<div class="drow"><span>{esc(l)}</span><span class="dpill {c}">{esc(r)}</span></div>'
                for l, r, c in sec["demo"][1]
            ) if sec.get("demo") else ""
            sdemo = (f'<div class="demo mini"><div class="demo-bar"><i></i><i></i><i></i>'
                     f'<span>{esc(sec["demo"][0])}</span></div>'
                     f'<div class="demo-body">{srows}</div></div>') if sec.get("demo") else ""
            parts.append(
                f'<section class="fsec">'
                f'<h3><span class="fnum">{i:02d}</span> {esc(sec["t"])}</h3>'
                f'<p class="fdesc">{esc(sec["d"])}</p>'
                f'<p class="ffulfil"><span>滿足</span>{esc(sec["f"])}</p>'
                f'{sdemo}</section>'
            )
        sections_html = (
            '<section class="tsec"><h2>功能全覽</h2>'
            + "".join(parts)
            + '<p class="dnote">示範畫面用假資料重繪；實際工具只喺內部網絡運行，唔會公開。</p>'
            + '</section>'
        )
    else:
        sections_html = f"""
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
"""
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

{sections_html}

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
                       css="/assets/site.css", home="/", extra_css=CSSLINK)
    with open(os.path.join(OUT, f'{a["slug"]}.html'), "w", encoding="utf-8") as f:
        f.write(head + body + FOOT)


def main():
    os.makedirs(OUT, exist_ok=True)
    assets = os.path.join(ROOT, "assets")
    os.makedirs(assets, exist_ok=True)
    with open(os.path.join(assets, "tools.css"), "w", encoding="utf-8") as f:
        f.write(CSS)
    with open(os.path.join(assets, "tools.js"), "w", encoding="utf-8") as f:
        f.write("""(function(){
  var btns = document.querySelectorAll('.chip');
  var apps = document.querySelectorAll('.app');
  btns.forEach(function(b){
    b.addEventListener('click', function(){
      btns.forEach(function(x){ x.setAttribute('aria-pressed','false'); });
      b.setAttribute('aria-pressed','true');
      var f = b.dataset.filter;
      apps.forEach(function(a){
        a.hidden = !(f === 'all' || a.dataset.cat === f);
      });
    });
  });
})();
""")
    build_index()
    for a in APPS:
        build_detail(a, CATS)
    # sitemap
    urls = ["https://sunnychanszelong.com/", "https://sunnychanszelong.com/tools", "https://sunnychanszelong.com/ai"]
    urls += [f'https://sunnychanszelong.com/tools/{a["slug"]}' for a in APPS]
    sm = ('<?xml version="1.0" encoding="UTF-8"?>\n'
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
          + "".join(f'  <url>\n    <loc>{u}</loc>\n    <lastmod>2026-12-28</lastmod>\n  </url>\n' for u in urls)
          + '</urlset>\n')
    with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write(sm)
    print(f"wrote tools.html, {len(APPS)} detail pages, sitemap ({len(urls)} urls)")


# ── 旗艦工具：逐個功能區段（功能 + 滿足乜 + sample）──────────────────
SECTIONS = {
    "evdash": [
        dict(t="階段追蹤 — 一部車一條 timeline",
             d="每部車由收殼到出 PDF 分 7 個階段：Empty → Shell → Photos → Classified → Enriched → Review → PDF Done。自動判斷，可手動覆寫。",
             f="一眼睇到每部車停喺邊一步、仲差乜；唔使逐個問、唔使靠記憶。",
             demo=("EV Dashboard · 階段", [("SKY-001", "📸 Photos", "warn"),
                                             ("SKY-002", "🏷️ Classified", ""),
                                             ("SKY-003", "🔬 Enriched", ""),
                                             ("SKY-004", "📋 Review", "warn"),
                                             ("SKY-005", "✅ PDF Done", "ok")])),
        dict(t="收相 — 手機直接上載",
             d="車到咗即刻用 iPhone 影相／揀相上載；有上載清單、改名、刪除、覆寫舊檔（舊檔搬去 .deleted）。",
             f="影相嗰刻就入系統，唔使等返電腦、唔使經 WhatsApp 傳相。",
             demo=("EV Dashboard · 收相", [("已上載", "18 張", "ok"),
                                              ("待上載", "6 張", "warn"),
                                              ("已改名", "24 張", "")])),
        dict(t="分類＋改名 — 一次過處理成批相",
             d="按拍攝角度／部位分類，再一整批改名；每格有標籤，錯了可以改。",
             f="唔使逐張開嚟改名；名稱統一，對文件唔會撈亂。",
             demo=("EV Dashboard · 分類", [("左前 45°", "3 張", "ok"),
                                            ("電池艙", "5 張", "ok"),
                                            ("銘牌", "2 張", "warn"),
                                            ("未分類", "1 張", "warn")])),
        dict(t="資料補全 — 每格有出處嘅數字",
             d="由相／PDF OCR 抽取資料：missing fields 檢查、needs-review、批量一致性核對；缺格即時標出，可標 N/A。",
             f="唔會漏填、唔會前後不一；同一份表重用都一致。",
             demo=("EV Dashboard · 資料", [("Model", "已填", "ok"),
                                            ("Battery Capacity", "待補", "warn"),
                                            ("VIN", "已核", "ok"),
                                            ("Consistency", "一致", "ok")])),
        dict(t="審閱 — 逐格核對、未對上嘅相有得歸位",
             d="needs-review 清單、unmatched 相片重新歸位、標籤（labels）、狀態覆寫。",
             f="冇一張相或一個數字無人理；改一次，全套文件跟住一致。",
             demo=("EV Dashboard · 審閱", [("needs-review", "3 項", "warn"),
                                             ("unmatched 相片", "2 張", "warn"),
                                             ("已歸位", "24 張", "ok")])),
        dict(t="出 PDF ＋ E-mail 草稿",
             d="按批次出 PDF；email 草稿、附件、發送狀態一鍵處理。",
             f="出報告同寄文件唔使分家；邊份寄過、邊份未寄一清二楚。",
             demo=("EV Dashboard · 出 PDF", [("PDF 已出", "3 / 5 部", "ok"),
                                               ("Email 草稿", "2 封", "warn"),
                                               ("已寄出", "2 封", "ok")])),
        dict(t="批次操作＋復原",
             d="批量建立、批量 submit、套用共同資料到其餘車（batch apply golden）、跨車分組排除、重跑一致性；每一步可還原（undo）＋層歷程（state layer / restore）。",
             f="一次改幾十部車唔使逐部撳；做錯有得 rollback，資料唔會一去冇回頭。",
             demo=("EV Dashboard · 批次", [("選中車輛", "4 部", ""),
                                             ("套用共同資料", "已套用", "ok"),
                                             ("可還原", "3 步", ""),
                                             ("一致性重跑", "完成", "ok")])),
    ],
    "tareview": [
        dict(t="文件揀選 — 專案／版本一頁睇",
             d="頂欄揀專案同文件，顯示標題、版本、日期、意見數。",
             f="你唔使記住邊份最新；打開就知。",
             demo=("TA001 審閱台 · 文件", [("TA001_M1_v3", "3 條意見", "warn"),
                                            ("TA001_M1_v2", "0 條", "ok"),
                                            ("TA001_N1_v1", "1 條", "")])),
        dict(t="PDF 連續捲動 — 逐頁 canvas",
             d="PDF 逐頁 render（高 DPI、原比例），可上下連續捲動、縮放。",
             f="唔使下載再開 Acrobat；睇嘅就係最終版。",
             demo=("TA001 審閱台 · PDF", [("第 12 頁", "已標 1 條", ""),
                                           ("第 13 頁", "—", ""),
                                           ("第 14 頁", "已標 1 條", "")])),
        dict(t="四種標註工具 — 圈位／螢光筆／pin／選取",
             d="矩形圈選、半透明螢光筆、單點 pin、選取（手機 touch 都用得）。",
             f="唔使打字形容位置：圈住就指到邊一格。",
             demo=("TA001 審閱台 · 工具", [("圈選 rect", "已用 2 次", "ok"),
                                            ("螢光筆", "已用 1 次", ""),
                                            ("pin", "已用 1 次", ""),
                                            ("選取", "—", "")])),
        dict(t="文字＋語音留言 — 雙重確認",
             d="畫完即刻彈留言氣泡：打字或者錄音；錄音自動轉文字（可改），原音保留。有框無字／有字無框 → 標紅阻止送出。",
             f="你講一句等於寫好意見；雙重確認確保唔會睇錯位置。",
             demo=("TA001 審閱台 · 留言", [("第 12 頁 · 圈位", "文字 ✓", "ok"),
                                            ("第 14 頁 · 語音 0:23", "STT ✓", "ok"),
                                            ("第 18 頁 · 只有框", "未完成", "warn")])),
        dict(t="意見清單 — 跳頁、閃框、刪除",
             d="左側逐條列出：頁數＋文字摘要；撳即跳去該頁並閃一閃個框；可刪除。",
             f="一堆意見唔會亂；逐條處理完可以清走。",
             demo=("TA001 審閱台 · 清單", [("p12 · Battery Capacity 錯", "跳到", ""),
                                            ("p14 · 語音留言", "跳到", ""),
                                            ("p18 · 已解決", "✓", "ok")])),
        dict(t="送出即通知",
             d="送出好評寫入 review JSON，經 webhook 通知（Telegram）；唔通時入 pending 排隊。",
             f="送完一定有人跟；唔會漏。",
             demo=("TA001 審閱台 · 送出", [("已送出", "review xxxx", "ok"),
                                            ("通知", "已通知", "ok"),
                                            ("pending", "0", "")])),
        dict(t="手機都用得",
             d="390×844 都用到：工具列唔遮 PDF、橫向無溢出。",
             f="搭緊車都審到。",
             demo=("TA001 審閱台 · 手機", [("390 × 844", "無橫向溢出", "ok"),
                                            ("工具列", "唔遮 PDF", "ok")])),
    ],
    "taboard": [
        dict(t="申請一覽（Register）",
             d="每宗類型評定申請一行：車型、狀態、下一步、卡位、預計日期。",
             f="所有申請同一個表；問進度唔使自己拼。",
             demo=("類型評定進度板 · Register", [("M1 私家車", "審閱中", ""),
                                                  ("N1 輕型貨車", "待補文件", "warn"),
                                                  ("的士", "已遞交", "ok")])),
        dict(t="預計日期自動推算",
             d="加工作天（跳過六、日）自動計預計完成日。",
             f="唔使每次問「幾時得」；有數可以講。",
             demo=("類型評定進度板 · 預計", [("已收文件", "計 3 工作天", ""),
                                              ("審閱", "計 5 工作天", ""),
                                              ("預計完成", "2027-01-15", "ok")])),
        dict(t="EV Dashboard 摘要整合",
             d="拉 EV Dashboard 嘅 jobs 摘要；攞唔到都會 degrade，唔會成頁白。",
             f="一個板睇晒認證進度＋文件進度。",
             demo=("類型評定進度板 · 摘要", [("EV Dashboard", "5 部車", "ok"),
                                              ("未完成", "2 部", "warn"),
                                              ("連線", "正常", "ok")])),
        dict(t="更新狀態 — append-only log",
             d="改 stage／status／blocked_at，每次寫入 append-only log。",
             f="改過乜有記錄，唔會無聲無息變。",
             demo=("類型評定進度板 · 變更", [("stage", "Review", ""),
                                              ("blocked_at", "等廠方文件", "warn"),
                                              ("log", "已寫入", "ok")])),
        dict(t="「等你輸入」隊列",
             d="add／edit／done／remove 待你輸入事項。",
             f="要你決定嘅嘢集中一列，唔會散落對話。",
             demo=("類型評定進度板 · 隊列", [("等廠方證書", "待回", "warn"),
                                              ("等買家簽名", "待回", "warn"),
                                              ("已補資料", "✓", "ok")])),
        dict(t="單一個案匯出 PNG／PDF",
             d="一宗申請一頁摘要，可以直接 share。",
             f="同事／廠方問，一撳就送。",
             demo=("類型評定進度板 · 匯出", [("PNG 摘要", "已產生", "ok"),
                                              ("PDF", "已產生", "ok")])),
        dict(t="健康檢查",
             d="GET /api/health 睇服務；任何一邊攞唔到資料都 gracefully degrade。",
             f="唔會因為一個來源死咗就成個板睇唔到。",
             demo=("類型評定進度板 · 健康", [("server", "ok", "ok"),
                                              ("EV Dashboard", "ok", "ok")])),
    ],
}



SECTIONS.update({
    "rm": [
        dict(t="13 項 Checklist — 每份文件喺邊個狀態",
             d="逐項標記：未收／已收／已檢／有問題／已批。",
             f="一眼知邊份未齊、邊份有問題；唔使逐個問。",
             demo=("RM 文件檢驗 · Checklist", [("A 授權書", "已批", "ok"),
                                                ("第 10 項 Dealer 用詞", "有問題", "warn"),
                                                ("第 7 項 簽署人", "已檢", "ok")])),
        dict(t="版本追蹤 — 邊版、幾時、改過乜",
             d="每份文件可有 v1、v2、v3…；每版記低檔名、hash、日期、來源、備註，可回溯、可比較。",
             f="唔會攞錯舊版；改過乜有數。",
             demo=("RM 文件檢驗 · 版本", [("v3", "最新", "ok"),
                                           ("v2", "已存檔", ""),
                                           ("v1", "已存檔", "")])),
        dict(t="文字檢驗 — 捉字眼、捉一致",
             d="自動檢查：術語（TD 只接受 Dealer／dealership，唔接受 distributor）、簽署人對名冊、公司名／地址／Make 一致、串錯字、英式美式、繁簡混用。",
             f="避免因為一個字眼或前後唔一致被退件。",
             demo=("RM 文件檢驗 · 文字", [("Dealer 用詞", "✓", "ok"),
                                           ("簽署人", "✓", "ok"),
                                           ("地址一致", "✗ 有出入", "warn")])),
        dict(t="品牌中立 — 每個新品牌重用",
             d="工具同品牌無關；每個新品牌開一份新案，用同一套 checklist 同檢驗規則。",
             f="唔使每次重新諗、重新做 template。",
             demo=("RM 文件檢驗 · 個案", [("品牌 A", "完成", "ok"),
                                           ("品牌 B", "進行中", "warn")])),
    ],
    "ta001tool": [
        dict(t="左證據、右官方表",
             d="左邊放你收到嘅證據報告 PDF，右邊係 TD 官方表原樣＋自動填好嘅值。",
             f="逐格對照唔使左揭右揭，唔使抄。",
             demo=("TA001 雙欄核對工具", [("左 · 證據報告 p12", "已載入", "ok"),
                                           ("右 · 官方表 M1", "已填", "ok")])),
        dict(t="撳一格即跳來源並高亮",
             d="撳右邊任何一格，左邊即刻跳去來源位置並高亮。",
             f="即刻核到個數字係邊嚟、啱唔啱。",
             demo=("TA001 雙欄核對工具 · 對照", [("表格第 12 行 Battery Capacity", "→ p14", "ok"),
                                                 ("表格第 3 行", "→ p2", "ok")])),
        dict(t="M1 私家車／N1 輕型貨車兩款表",
             d="兩款官方表格已內嵌，揀完即用。",
             f="唔使另外搵表、唔使對版本。",
             demo=("TA001 雙欄核對工具 · 表", [("M1 私家車", "已選", "ok"),
                                                ("N1 輕型貨車", "—", "")])),
        dict(t="單檔離線用",
             d="單一 HTML（~6.9 MB），內嵌 pdf.js 同兩份官方表；雙擊即開，唔使安裝、唔使上網。",
             f="同事直接收檔就用，唔使 IT。",
             demo=("TA001 雙欄核對工具 · 檔案", [("單檔", "6.9 MB", ""),
                                                 ("連網", "唔需要", "ok")])),
    ],
    "dn": [
        dict(t="填表 → 一鍵出 PDF",
             d="輸入車輛、車主、交車資料，即時預覽，一撳下載 PDF。",
             f="唔使每次開 Word 改舊檔。",
             demo=("汽車交付單生成器", [("車型", "TEST MODEL", "ok"),
                                         ("車主", "已填", "ok"),
                                         ("PDF", "已備妥", "ok")])),
        dict(t="套用到所有車",
             d="共同欄位（賣方、地址、條款）可以一鍵套用到全部車，只套你有填嘅欄。",
             f="一次過改好多部車唔使逐部輸入。",
             demo=("汽車交付單生成器 · 套用", [("選中 3 部", "套用共同欄", "ok"),
                                               ("未填欄", "保留原值", "")])),
        dict(t="簽署日期欄",
             d="交付人簽署日期欄留空待簽，格式跟官方要求。",
             f="唔會漏簽、唔會錯日期格式。",
             demo=("汽車交付單生成器 · 簽署", [("Sign Date", "留空", "warn")])),
        dict(t="重置／全選",
             d="可以重置表格、全部揀／全部唔揀。",
             f="試完唔啱可以即刻重嚟。",
             demo=("汽車交付單生成器 · 操作", [("全部揀", "✓", "ok"),
                                                ("重置", "可", "")])),
    ],
    "petmed": [
        dict(t="用藥時間表",
             d="每隻寵物嘅藥、劑量、時間，逐日排好。",
             f="唔使靠記性；今日要餵乜一眼睇到。",
             demo=("寵物管家 · 今日", [("點心 · 心絲蟲藥", "今晚 20:00", "warn"),
                                         ("牛奶妹 · 抗生素", "已服用", "ok")])),
        dict(t="今日清單",
             d="今日未餵／已餵一頁睇；撳一下標記已餵。",
             f="唔會漏餵、唔會重餵。",
             demo=("寵物管家 · 清單", [("未餵", "1 項", "warn"),
                                         ("已餵", "2 項", "ok")])),
        dict(t="歷史紀錄",
             d="可以揀歷史日子、改日期、睇返之前紀錄。",
             f="要覆診／問獸醫時有數可講。",
             demo=("寵物管家 · 紀錄", [("昨日", "2 次", ""),
                                         ("上週", "14 次", "")])),
        dict(t="多隻寵物",
             d="每隻寵物各自一份用藥表。",
             f="點心同牛奶妹唔會撈亂。",
             demo=("寵物管家 · 寵物", [("點心", "2 項", "ok"),
                                         ("牛奶妹", "1 項", "ok")])),
    ],
    "study": [
        dict(t="題庫 — 按章節",
             d="題庫按章節分類，逐題睇題目同解釋。",
             f="有系統咁溫，唔使周圍搵 notes。",
             demo=("考試溫書 · 題庫", [("第 3 章 · 皮膚病學", "12 題", ""),
                                         ("第 4 章", "18 題", "")])),
        dict(t="測驗 — 衝刺／錯題重做",
             d="50 題測驗、限時衝刺、錯題重做、洗牌。",
             f="知道自己邊度弱，集中補。",
             demo=("考試溫書 · 測驗", [("50 題測驗", "開始", ""),
                                         ("衝刺", "20 分鐘", ""),
                                         ("錯題", "3 題", "warn")])),
        dict(t="進度儲存／匯出",
             d="進度自動存；可匯出／匯入 JSON。",
             f="換機都唔會唔見進度。",
             demo=("考試溫書 · 進度", [("進度", "已存", "ok"),
                                         ("匯出 JSON", "可", "")])),
        dict(t="Anki CSV 匯出",
             d="題庫可匯出 Anki CSV。",
             f="想用 Anki 背都得。",
             demo=("考試溫書 · 匯出", [("Anki CSV", "已備妥", "ok")])),
    ],
    "cowpetstore": [
        dict(t="今期好物",
             d="首頁精選今期商品，逐張卡有相、名、價。",
             f="客人一入嚟就見到最新貨。",
             demo=("CowPetStore · 今期", [("No.116 震震烏龜玩具", "HK$79", ""),
                                            ("No.117 震震蟹玩具", "HK$79", "")])),
        dict(t="分類／睇埋更多",
             d="按分類睇，每組有「睇埋另外 N 款」。",
             f="唔使碌到底。",
             demo=("CowPetStore · 分類", [("玩具", "12 款", ""),
                                            ("零食", "8 款", "")])),
        dict(t="落單流程",
             d="「點樣落單？」一步步說明。",
             f="客人唔使問；你唔使重覆答。",
             demo=("CowPetStore · 落單", [("1 揀貨", "✓", "ok"),
                                            ("2 WhatsApp 落單", "✓", "ok")])),
        dict(t="許願池",
             d="客人可以許願想要嘅貨。",
             f="知道客人想搵乜，入貨有數。",
             demo=("CowPetStore · 許願池", [("新願望", "3 個", "")])),
    ],
    "cowpetadmin": [
        dict(t="上架／草稿",
             d="產品可以上架、下架、留住草稿狀態。",
             f="未確認嘅貨唔會意外出街。",
             demo=("CowPetStore 後台 · 上架", [("草稿", "12 件", "warn"),
                                                ("已上架", "8 件", "ok")])),
        dict(t="訂單",
             d="新訂單、待出貨一頁睇。",
             f="唔會漏單。",
             demo=("CowPetStore 後台 · 訂單", [("新訂單", "3 件", "warn"),
                                                ("已出貨", "12 件", "ok")])),
        dict(t="批次採購／上架",
             d="一批貨一次過處理（相片、名稱、價錢）。",
             f="入一批貨唔使逐件慢慢入。",
             demo=("CowPetStore 後台 · 批次", [("今期批次", "8 件", "")])),
        dict(t="出貨通知",
             d="出貨後通知客人。",
             f="客人知幾時到。",
             demo=("CowPetStore 後台 · 通知", [("已通知", "3", "ok")])),
    ],
    "cars": [
        dict(t="搜尋條件",
             d="品牌、年份、顏色、波箱、右／左軚、預算，一頁揀晒。",
             f="唔使逐個日本網站慢慢搵。",
             demo=("Car Finder · 條件", [("品牌", "Honda", ""),
                                           ("年份", "2021+", ""),
                                           ("波箱", "AT", "")])),
        dict(t="原車頁截圖",
             d="每部車附原車頁截圖，睇得到真實放盤樣。",
             f="唔使撳入去先知係咪流料。",
             demo=("Car Finder · 截圖", [("Honda N-BOX", "截圖 ✓", "ok")])),
        dict(t="日圓＋港幣價",
             d="每部車顯示日圓價同換算港幣價、車行、連結。",
             f="即刻知預算啱唔啱。",
             demo=("Car Finder · 價錢", [("Honda N-BOX", "¥1,230,000", ""),
                                           ("換算", "HK$65,000", "ok")])),
        dict(t="15 分鐘快取",
             d="搜尋結果快取 15 分鐘，重複查唔會打死網站。",
             f="快又唔會俾人 ban。",
             demo=("Car Finder · 快取", [("快取", "15 分鐘", "")])),
    ],
    "travel": [
        dict(t="地圖＋清單",
             d="地圖同清單兩個視圖，逐個點有相、備註。",
             f="行程排得順，唔使靠 Google Maps 儲存清單。",
             demo=("旅行指南 · 首爾", [("聖水洞", "12 個點", ""),
                                         ("延南洞", "8 個點", "")])),
        dict(t="地區篩選",
             d="按地區／類型篩選。",
             f="一日只去一區都排到。",
             demo=("旅行指南 · 篩選", [("地區", "聖水洞", ""),
                                         ("類型", "餐廳", "")])),
        dict(t="多城市",
             d="首爾等地指南，每城一套。",
             f="下次去第二個城都用得。",
             demo=("旅行指南 · 城市", [("首爾", "已收錄", "ok")])),
        dict(t="手機優先",
             d="手機打開就用得。",
             f="去到當地都睇到。",
             demo=("旅行指南 · 手機", [("手機版", "已優化", "ok")])),
    ],
    "services": [
        dict(t="服務狀態一覽",
             d="列出全部 launchd 服務同運行狀態。",
             f="唔使逐個 terminal 查。",
             demo=("服務管理台", [("evdash", "running", "ok"),
                                   ("ta-board", "on-demand", "warn")])),
        dict(t="一鍵開／關",
             d="一頁開關服務。",
             f="少用嘅服務熄咗，要開先開。",
             demo=("服務管理台 · 開關", [("evdash", "開", "ok"),
                                           ("ta-board", "開", "ok")])),
        dict(t="按需啟動",
             d="按需服務（on-demand）用到先起。",
             f="唔使成日燒資源。",
             demo=("服務管理台 · 按需", [("on-demand", "3 個", "")])),
        dict(t="健康檢查",
             d="每個服務有健康狀態。",
             f="壞咗即刻知。",
             demo=("服務管理台 · 健康", [("全部正常", "✓", "ok")])),
    ],
    "followuptriage": [
        dict(t="逐件標記",
             d="跟進清單逐件標記：仲要跟／唔使再跟。",
             f="清單唔會越積越多。",
             demo=("跟進清單整理", [("等廠方報價", "仲要跟", "warn"),
                                      ("已回覆", "唔使跟", "ok")])),
        dict(t="分組篩選",
             d="分組：今日已標記／仲要跟／唔使再跟／等我方／等外部。",
             f="知道自己而家要處理邊堆。",
             demo=("跟進清單整理 · 篩選", [("等我方", "5", ""),
                                             ("等外部", "3", "")])),
        dict(t="撤銷上一手",
             d="標錯可以撤銷。",
             f="唔怕撳錯。",
             demo=("跟進清單整理 · 撤銷", [("上一手", "可撤銷", "")])),
        dict(t="整組唔使跟",
             d="整組一次過標記唔使跟，收起。",
             f="一次清一大批。",
             demo=("跟進清單整理 · 整組", [("整組", "3 項", "")])),
    ],
    "album": [
        dict(t="今次影邊種相集",
             d="開場揀相集類型，跟住逐格指示影。",
             f="唔會影漏、唔會影錯。",
             demo=("相集拍攝 · 開始", [("TA 相集", "42 格", ""),
                                         ("寵物相集", "20 格", "")])),
        dict(t="影相／上傳",
             d="手機直接影相上傳（R2）。",
             f="影完即上，唔使返電腦。",
             demo=("相集拍攝 · 上傳", [("已上傳", "42 張", "ok"),
                                         ("待上傳", "6 張", "warn")])),
        dict(t="格表／篩選",
             d="格表預覽，問題優先、未交得／可以交車一目了然。",
             f="即刻知邊格要重影。",
             demo=("相集拍攝 · 格表", [("問題", "2 格", "warn"),
                                         ("可以交", "40 格", "ok")])),
        dict(t="下載／重影",
             d="可下載、重影一格、再交。",
             f="錯咗即刻補，唔使成個相集重嚟。",
             demo=("相集拍攝 · 下載", [("下載", "可用", "ok")])),
    ],
})


if __name__ == "__main__":
    main()
