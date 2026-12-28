#!/usr/bin/env python3
"""Generate ai.html — 個人 AI 系統：架構圖＋六個 loop（SVG 動畫）＋記憶階梯。"""
import math

W = 420  # viewBox size
C = W / 2
R = 150

LOOPS = [
    dict(id="work", title="工作 loop", center="一個 turn",
         steps=[("輸入", "你一句／事件"), ("對背景", "SOUL·記憶·技能"), ("計劃", "拆步驟"),
                ("執行", "工具·subagent"), ("驗證", "出處·測試"), ("寫回", "記憶·技能")],
         note="做完唔係完 —— 寫回嘅嘢就係下一次嘅輸入。"),
    dict(id="decision", title="自主決策 loop", center="默認決策",
         steps=[("自我檢查", "查齊來源"), ("自我討論", "正反兩面"), ("評分", "真實數據"),
                ("決定・執行", "即刻去做"), ("儲數據", "回填 outcome")],
         note="重大／低信心 → 加一層 SC 獨立覆核。"),
    dict(id="delegation", title="主腦 ↔ 執行者", center="派工",
         steps=[("拆計劃", "主腦"), ("派 brief", "範圍·驗收"), ("執行", "subagent"),
                ("交證據", "成果"), ("驗收", "主腦對數")],
         note="唔對 → 再派；主腦唔接手做。"),
    dict(id="evolution", title="進化 loop", center="evo",
         steps=[("事件", "糾正／錯／outcome"), ("觀察", "Observer"), ("提案", "Meta"),
                ("獨立評分", "Verifier ≥7"), ("執行＋快照", "可 rollback"), ("記 outcome", "回填")],
         note="30 日試點、每月 token 上限。"),
    dict(id="verify", title="交付閘 loop", center="出街前",
         steps=[("準備交付", "對清單"), ("探針", "機械證據"), ("獨立覆核", "第二把眼"),
                ("過閘？", "fail → 回修"), ("出街", "App／Telegram")],
         note="過唔到＝未完成；唔准事後補寫驗證。"),
    dict(id="watch", title="監察 loop", center="heartbeat",
         steps=[("心跳", "每 5 分鐘"), ("量狀態", "job·service"), ("正常", "保持靜"),
                ("異常", "即時通知"), ("修＋記", "改規則")],
         note="正常唔出聲；只喺出事時響。"),
]


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def loop_svg(lp):
    n = len(lp["steps"])
    parts = []
    parts.append(f'<svg class="loopsvg" viewBox="0 0 {W} {W}" role="img" '
                 f'aria-label="{esc(lp["title"])} 流程圖">')
    parts.append('<defs>')
    parts.append(f'<path id="ring-{lp["id"]}" d="M {C} {C-R} '
                 f'A {R} {R} 0 1 1 {C} {C+R} A {R} {R} 0 1 1 {C} {C-R}"/>')
    parts.append('</defs>')
    # ring (dashed, animated via CSS)
    parts.append(f'<use href="#ring-{lp["id"]}" class="ring"/>')
    # moving dot
    parts.append(f'<circle class="dot" r="4.5"><animateMotion dur="9s" repeatCount="indefinite">'
                 f'<mpath href="#ring-{lp["id"]}"/></animateMotion></circle>')
    # center text
    parts.append(f'<text class="ctr" x="{C}" y="{C-2}" text-anchor="middle">{esc(lp["center"])}</text>')
    parts.append(f'<text class="ctrs" x="{C}" y="{C+16}" text-anchor="middle">{esc(lp["title"])}</text>')
    # nodes
    for i, (lab, sub) in enumerate(lp["steps"]):
        ang = math.radians(-90 + i * 360 / n)
        x = C + R * math.cos(ang)
        y = C + R * math.sin(ang)
        w, h = 124, 46
        parts.append(f'<g class="lnode"><rect x="{x-w/2:.1f}" y="{y-h/2:.1f}" width="{w}" height="{h}" rx="16"/>')
        parts.append(f'<text class="nl" x="{x:.1f}" y="{y-1:.1f}" text-anchor="middle">{esc(lab)}</text>')
        if sub:
            parts.append(f'<text class="ns" x="{x:.1f}" y="{y+13:.1f}" text-anchor="middle">{esc(sub)}</text>')
        parts.append('</g>')
    parts.append('</svg>')
    return "".join(parts)


def loops_html():
    cards = []
    for lp in LOOPS:
        note = esc(lp["note"])
        cards.append(f'<figure class="loop">\n  {loop_svg(lp)}\n  <figcaption>{note}</figcaption>\n</figure>')
    return "\n".join(cards)


ARCH = [
    ("入口", ["Hermes App（主介面）", "Telegram", "語音", "排程 cron"]),
    ("控制", ["Gateway · 會話·路由", "主腦 agent", "SOUL 身份", "記憶 · vault", "技能 · skills"]),
    ("行動", ["工具 · terminal／browser／file", "執行者 subagent", "排程 job", "對外服務"]),
    ("世界", ["檔案／vault", "網頁", "本機服務", "雲端 API · 硬件"]),
    ("閘", ["來源", "價格", "圖片", "推導數字", "完成宣稱", "簽名", "注入防禦"]),
    ("回寫", ["vault 原文", "skills", "決策台帳", "state", "記憶"]),
]


def arch_html():
    out = []
    for i, (name, items) in enumerate(ARCH):
        chips = "".join(f"<span>{esc(c)}</span>" for c in items)
        out.append(f'<div class="plane"><span class="pl">{esc(name)}</span><div class="chips">{chips}</div></div>')
        if i < len(ARCH) - 1:
            out.append('<div class="parrow" aria-hidden="true">↓</div>')
    return "\n".join(out)


MEM = [
    ("L1", "原文", "對話紀錄、vault 原文、數字出處", "唯一真相；有衝突返呢層核。"),
    ("L2", "規則 · 直覺", "一次糾正 → 一條帶信心分嘅規則（evo 30 日試點）", "未夠信心就只建議，唔強制。"),
    ("L3", "技能", "做過嘅流程寫成 skill：步驟、陷阱、驗收", "下次照做，唔使重新摸索。"),
    ("L4", "原則", "SOUL：我係邊個、點決定、紅線", "只有 Sunny 可以改。"),
]


CHANNELS = [
    ("個人品牌", "personal", "Instagram · 寵物健康", "@cowpetcare",
     "寵物健康線。廣東話旁白、15–30 秒、一條片講一點。選題、寫稿、配音、剪片、封面、caption、發帖、回留言同 DM 都係 agent 做；每條要過語言閘同 QA 先出街。",
     "廣東話 · 每週 1–2 條"),
    ("個人品牌", "personal", "YouTube · 寵物健康", "CowPetCare",
     "同一個 IP 嘅英文長線：40–60 秒、英文旁白同 SEO，用嚟食搜尋流量。",
     "English · 每週 3 條"),
    ("個人品牌", "personal", "Instagram · 第二品牌", "@oddorbithq（Odd Orbit）",
     "第二個品牌嘅實驗線，試多代理流水線：題材 → 出片 → QA → 發佈。",
     "實驗中"),
    ("公司品牌", "company", "Facebook Page · 添龍香港有限公司", "Team Dragon 添龍汽車",
     "公司品牌（添龍香港有限公司）嘅 Facebook Page，唔係我個人身份。agent 負責出帖、圖同回覆，口徑跟返公司官網。",
     "公司 Page · 唔屬個人"),
]


def chans_html():
    out = []
    for tag, cls, cp, name, desc, meta in CHANNELS:
        out.append(f'<div class="chan {cls}"><div class="chead">'
                   f'<span class="ctag {cls}">{esc(tag)}</span>'
                   f'<span class="cp">{esc(cp)}</span></div>'
                   f'<h3>{esc(name)}</h3><p>{esc(desc)}</p>'
                   f'<div class="cmeta">{esc(meta)}</div></div>')
    return "\n".join(out)


def mem_html():
    rows = []
    for code, name, desc, rule in MEM:
        rows.append(f'<div class="mrow"><span class="mcode">{code}</span>'
                    f'<span class="mname">{esc(name)}</span>'
                    f'<span class="mdesc">{esc(desc)}</span>'
                    f'<span class="mrule">{esc(rule)}</span></div>')
    return "\n".join(rows)


CSS = """
.ai-hero{padding-block:var(--s6) var(--s4)}
.ai-hero h1{margin:var(--s3) 0 0; font-size:clamp(34px,6vw,58px); font-weight:600; letter-spacing:-.01em; color:var(--tx-1); line-height:1.15}
.ai-hero .lede{margin:var(--s4) 0 0; max-width:62ch; font-size:17.5px; line-height:1.85; color:var(--tx-2)}
.ai-sec{margin-top:var(--s7)}
.ai-sec h2{display:flex; align-items:baseline; gap:var(--s3); margin:0 0 var(--s4); font-size:22px; font-weight:600; color:var(--tx-1)}
.ai-sec h2 .n{font-family:var(--mono); font-size:12px; letter-spacing:.1em; color:var(--pop)}
.ai-sec .intro{max-width:62ch; color:var(--tx-2); margin:0 0 var(--s4)}

/* 架構 */
.arch{max-width:760px}
.plane{display:flex; gap:var(--s4); align-items:baseline; padding:var(--s3) var(--s4); border:1px solid var(--line); background:var(--surf-1); border-radius:var(--r)}
.plane .pl{font-family:var(--mono); font-size:11px; letter-spacing:.1em; color:var(--violet-300); min-width:44px; flex:none}
.plane .chips{display:flex; flex-wrap:wrap; gap:6px}
.plane .chips span{font-size:12.5px; color:var(--tx-2); border:1px solid var(--line); border-radius:999px; padding:3px 10px; white-space:nowrap}
.parrow{text-align:center; color:var(--tx-4,var(--tx-3)); font-size:14px; line-height:1.4; margin:2px 0}
.loopback{margin:var(--s3) 0 0; max-width:760px; padding:var(--s3) var(--s4); border:1px dashed var(--line-strong); border-radius:var(--r); color:var(--tx-2); font-size:14px}
.loopback b{color:var(--tx-1); font-weight:600}

/* loops */
.loops{display:grid; grid-template-columns:repeat(auto-fit,minmax(320px,1fr)); gap:var(--s5) var(--s4)}
.loop{margin:0}
.loopsvg{width:100%; max-width:440px; height:auto; display:block}
.loop figcaption{margin:6px 0 0; font-size:13px; color:var(--tx-3); max-width:40ch}
.loopsvg .ring{fill:none; stroke:var(--line-strong); stroke-width:1.4; stroke-dasharray:5 7; animation:dash 1.6s linear infinite}
@keyframes dash{to{stroke-dashoffset:-24}}
.loopsvg .dot{fill:var(--pop)}
.loopsvg .ctr{fill:var(--tx-1); font-size:17px; font-weight:600}
.loopsvg .ctrs{fill:var(--tx-3); font-family:var(--mono); font-size:10.5px; letter-spacing:.08em}
.loopsvg .lnode rect{fill:var(--surf-1); stroke:var(--line-strong); stroke-width:1}
.loopsvg .nl{fill:var(--tx-1); font-size:14px; font-weight:600}
.loopsvg .ns{fill:var(--tx-3); font-size:10.5px}
@media (prefers-reduced-motion:reduce){
  .loopsvg .ring{animation:none}
  .loopsvg .dot{display:none}
}

/* channels */
.chans{display:grid; grid-template-columns:repeat(auto-fit,minmax(min(280px,100%),1fr)); gap:var(--s3); max-width:900px}
.chan{border:1px solid var(--line); background:var(--surf-1); border-radius:var(--r); padding:var(--s4)}
.chead{display:flex; align-items:center; gap:8px; flex-wrap:wrap}
.ctag{font-family:var(--mono); font-size:10px; letter-spacing:.08em; padding:2px 8px; border-radius:999px; border:1px solid var(--line-strong); color:var(--tx-2)}
.ctag.company{background:var(--pop); border-color:var(--pop); color:#052019; font-weight:600}
.chan.company{border-color:var(--pop-line)}
.chan .cp{font-family:var(--mono); font-size:10.5px; letter-spacing:.1em; color:var(--tx-3); text-transform:uppercase}
.chan h3{margin:6px 0 0; font-size:17px; color:var(--tx-1)}
.chan p{margin:8px 0 0; font-size:13.5px; color:var(--tx-3); line-height:1.7}
.chan .cmeta{margin-top:var(--s3); padding-top:var(--s3); border-top:1px solid var(--line); font-family:var(--mono); font-size:10.5px; letter-spacing:.08em; color:var(--tx-3)}

/* 記憶階梯 */
.mem{max-width:760px; display:grid; gap:6px}
.mrow{display:grid; grid-template-columns:36px 92px 1fr 1fr; gap:var(--s3); padding:10px var(--s3); border:1px solid var(--line); border-radius:var(--r); background:var(--surf-1); align-items:baseline}
.mcode{font-family:var(--mono); font-size:11px; color:var(--pop); letter-spacing:.08em}
.mname{font-size:14px; color:var(--tx-1); font-weight:600}
.mdesc{font-size:13px; color:var(--tx-2)}
.mrule{font-size:12.5px; color:var(--tx-3)}

/* 一日 */
.day{list-style:none; margin:0; padding:0; max-width:760px}
.day li{display:grid; grid-template-columns:86px 1fr; gap:var(--s3); padding:var(--s3) 0; border-bottom:1px solid var(--line)}
.day li:last-child{border-bottom:0}
.day .t{font-family:var(--mono); font-size:12px; letter-spacing:.06em; color:var(--pop-2)}
.day p{margin:0; color:var(--tx-2)}

/* 對照 */
.cmp{width:100%; border-collapse:collapse; max-width:760px}
.cmp th,.cmp td{padding:10px 14px; border-bottom:1px solid var(--line); text-align:left; font-size:14.5px; vertical-align:top}
.cmp th{font-family:var(--mono); font-size:11px; letter-spacing:.08em; color:var(--tx-3); font-weight:400}
.cmp td{color:var(--tx-2)}
.cmp td:first-child{color:var(--tx-1)}
.flow{font-family:var(--mono); font-size:11.5px; letter-spacing:.04em; color:var(--tx-3); margin:var(--s3) 0 0; line-height:1.9}

/* 心得 */
.lessons{list-style:none; margin:0; padding:0; display:grid; gap:var(--s3); max-width:760px}
.lessons li{padding-left:16px; border-left:1px solid var(--line-strong); color:var(--tx-2)}
.lessons b{color:var(--tx-1); font-weight:600}

.ai-cta{margin-top:var(--s7); padding-top:var(--s5); border-top:1px solid var(--line-strong); display:flex; gap:var(--s3); flex-wrap:wrap; align-items:center}
.ai-cta a{font-family:var(--mono); font-size:12px; letter-spacing:.06em; color:var(--tx-2); text-decoration:none; border-bottom:1px solid var(--line-strong); padding-bottom:2px}
.ai-cta a:hover{color:var(--tx-1)}

@media (max-width:640px){
  .plane{flex-direction:column; gap:8px}
  .row,.mrow{grid-template-columns:1fr}
  .mrow{grid-template-columns:36px 1fr}
  .mdesc,.mrule{grid-column:1/-1}
  .day li{grid-template-columns:64px 1fr}
  .cmp th,.cmp td{padding:8px 8px}
  .cmp td{font-size:13.5px}
  .loops{grid-template-columns:1fr}
}
"""

HTML = f"""<!doctype html>
<html lang="zh-Hant">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>我點用 AI · 陳思朗 Sunny Chan</title>
<meta name="description" content="個人 AI 系統架構：六層＋一條大 loop；六個思想 loop 圖解（工作、決策、派工、進化、交付閘、監察）；記憶階梯 L1–L4；由生活到工業同一套結構。">
<link rel="canonical" href="https://sunnychanszelong.com/ai">
<meta property="og:type" content="article">
<meta property="og:title" content="我點用 AI · 陳思朗 Sunny Chan">
<meta property="og:description" content="系統架構圖＋六個思想 loop：工作、決策、派工、進化、交付閘、監察。">
<meta property="og:url" content="https://sunnychanszelong.com/ai">
<meta property="og:image" content="https://sunnychanszelong.com/assets/og.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="stylesheet" href="assets/site.css">
<link rel="stylesheet" href="/assets/ai.css">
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
      <a href="/#about">關於</a>
      <a href="/#work">工作</a>
      <a href="/#projects">項目</a>
      <a href="/tools">工具</a>
      <a href="/ai">AI</a>
      <a href="/#dogs">點心 · 牛奶妹</a>
    </nav>
    <a class="btn solid" href="/#contact">聯絡</a>
  </div>
</header>

<main>

<section class="wrap ai-hero">
  <p class="kicker">AI OPERATING NOTES</p>
  <h1>我點用 AI</h1>
  <p class="lede">
    AI agent 唔係一個答問題嘅 chatbot，而係一個有檔案、有規矩、有記憶、會交功課嘅工作系統。
    以下係佢嘅架構、六個思想 loop，同埋我由生活到工業都用同一套邏輯嘅原因。
  </p>
</section>

<div class="wrap"><div class="rule"></div></div>

<section class="wrap ai-sec">
  <h2><span class="n">01</span>系統架構：六層，一條大 loop</h2>
  <p class="intro">由上而下走一次；最底寫回嘅嘢，就係下一次最頂嘅輸入 —— 所以佢係一個 loop，唔係一條直線。</p>
  <div class="arch">
{arch_html()}
  </div>
  <p class="loopback"><b>↺ 大 loop：</b>每次做完嘅結果（原文、技能、決策、錯）都會寫返落回寫層；下一個 turn 嘅背景即刻唔同。系統係咁樣一次比一次準。</p>
</section>

<section class="wrap ai-sec">
  <h2><span class="n">02</span>六個思想 loop</h2>
  <p class="intro">每個 loop 都係閉環：行完一次，回流嘅結果會改變下一次點行。</p>
  <div class="loops">
{loops_html()}
  </div>
</section>

<section class="wrap ai-sec">
  <h2><span class="n">03</span>記憶階梯 L1 → L4</h2>
  <p class="intro">知識向上沉澱，查證向下返原文。原則唔可以違反原文。</p>
  <div class="mem">
{mem_html()}
  </div>
</section>

<section class="wrap ai-sec">
  <h2><span class="n">04</span>交咗俾 agent 管嘅 channel</h2>
  <p class="intro">以下幾個帳號，由選題到回留言都係 agent 做；我定方向、睇數、守紅線。<br><b>標籤分清</b>：<i>個人品牌</i> 屬我自己；<i>公司品牌</i> 屬公司，唔代表我個人。</p>
  <div class="chans">
{chans_html()}
  </div>
</section>

<section class="wrap ai-sec">
  <h2><span class="n">05</span>一日點用</h2>
  <ul class="day">
    <li><span class="t">07:00</span><p>未起身，夜間跑完嘅報告同待處理清單已經喺度。冇嘢就唔會嘈我。</p></li>
    <li><span class="t">08:30</span><p>揸車途中用語音講幾句，變成一堆任務；返到公司已經開咗工。</p></li>
    <li><span class="t">日間</span><p>文件、相片、核對嘅重複工序由系統做；我做嘅係睇、揀、簽。</p></li>
    <li><span class="t">收工前</span><p>一句「搞成點」，佢報返做咗乜、邊樣未得、邊樣等我一個確認。</p></li>
    <li><span class="t">夜裡</span><p>備份、監察、更新、下載 —— 喺唔打擾人嘅時間做。</p></li>
  </ul>
</section>

<section class="wrap ai-sec">
  <h2><span class="n">06</span>生活同工業，同一個結構</h2>
  <p class="intro">表面兩回事，底層都係同一條：輸入 → 資料化 → 檢查 → 狀態 → 閘 → 通知 → 留底。</p>
  <table class="cmp">
    <thead><tr><th>生活</th><th>工業</th></tr></thead>
    <tbody>
      <tr><td>寵物用藥追蹤</td><td>類型評定進度板</td></tr>
      <tr><td>家居鏡頭通知分級（只喺要出聲時出聲）</td><td>文件流程看板（每宗個案一條 timeline）</td></tr>
      <tr><td>旅行清單、訂位狀態</td><td>審閱台（逐頁圈位＋留言，雙重確認）</td></tr>
      <tr><td>每日提醒、週期檢查</td><td>版本追蹤、一致性檢驗、核對閘</td></tr>
    </tbody>
  </table>
  <p class="flow">INPUT → STRUCTURED → CHECK → STATE → GATE → NOTIFY → LOG</p>
</section>

<section class="wrap ai-sec">
  <h2><span class="n">07</span>用落去，我學到嘅</h2>
  <ul class="lessons">
    <li><b>好嘅提示詞，救唔到爛嘅流程。</b>問題多數唔係模型唔夠醒，而係工序本身冇定義清楚、冇標準、冇留底。</li>
    <li><b>模型係消耗品，檔案唔係。</b>模型會換、價錢會變；最值錢係你自己嗰套做過、對過、寫低咗嘅知識同流程。</li>
    <li><b>讓 AI 做重複嘢，唔係做決定。</b>判斷、取捨、對外承諾，永遠留返喺人手上。</li>
    <li><b>要系統答得出「你點知」。</b>每個結論都應該追得返去一個原始檔、一個數字、一次實測。</li>
    <li><b>唔好怕慢一次，只怕錯一世。</b>寧願停低問清楚，都唔好靜靜雞錯落去 —— 尤其是對外文件同報價。</li>
  </ul>
</section>

<div class="wrap">
  <div class="ai-cta">
    <a href="/tools">睇我起嘅工具 →</a>
    <a href="/#contact">傾下 →</a>
  </div>
</div>

</main>

<footer class="wrap foot">
  <span>© 2026 陳思朗 Sunny Chan</span>
  <span>Hong Kong</span>
</footer>
</body>
</html>
"""

if __name__ == "__main__":
    import os
    open("ai.html", "w").write(HTML)
    os.makedirs("assets", exist_ok=True)
    open("assets/ai.css", "w").write(CSS)
    print("wrote ai.html", len(HTML), "assets/ai.css", len(CSS))
