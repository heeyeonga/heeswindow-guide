# -*- coding: utf-8 -*-
"""Hee's window 게스트 가이드북 정적 페이지 생성기.

사용법:  python3 build.py      (site/ 폴더에 index.html, en/, zh/, ja/ 를 생성)
"""
import html
import os
import shutil

from content import LANGS, GUIDE_IMG_FILES, WIFI

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.dirname(HERE)          # site/
BASE_URL = "https://heeyeonga.github.io/heeswindow-guide/"

e = html.escape

ICONS = {
    "home": '<path d="M3 10.5 12 3l9 7.5"/><path d="M5 9.5V21h14V9.5"/>',
    "trash": '<path d="M3 6h18"/><path d="M8 6V4h8v2"/><path d="M6 6l1 14h10l1-14"/><path d="M10 10v7"/><path d="M14 10v7"/>',
    "book": '<path d="M4 4.5A2.5 2.5 0 0 1 6.5 2H20v18H6.5A2.5 2.5 0 0 0 4 22.5z"/><path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20"/>',
    "pin": '<path d="M12 22s7-6.4 7-12a7 7 0 1 0-14 0c0 5.6 7 12 7 12z"/><circle cx="12" cy="10" r="2.6"/>',
    "car": '<path d="M3 16v-3.2l1.9-4.6A2 2 0 0 1 6.8 7h10.4a2 2 0 0 1 1.9 1.2L21 12.8V16"/><path d="M3 16h18"/><path d="M6 16v2"/><path d="M18 16v2"/><circle cx="7.6" cy="13.2" r="1"/><circle cx="16.4" cy="13.2" r="1"/>',
    "food": '<path d="M6 3v7a2 2 0 0 0 4 0V3"/><path d="M8 10v11"/><path d="M16 3c-1.6 1.6-2 3.2-2 6.5 0 1.4.6 2.5 2 2.5v9"/>',
    "camera": '<path d="M3 8.5A2 2 0 0 1 5 6.5h2l1.4-2h7.2L17 6.5h2a2 2 0 0 1 2 2V18a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/><circle cx="12" cy="13" r="3.4"/>',
    "image": '<rect x="3" y="4" width="18" height="16" rx="2"/><circle cx="8.5" cy="9.5" r="1.5"/><path d="m21 16-5-5-6 6-3-3-4 4"/>',
    "map": '<path d="m9 3 6 3 6-3v15l-6 3-6-3-6 3V6z"/><path d="M9 3v15"/><path d="M15 6v15"/>',
    "key": '<circle cx="8" cy="15" r="4"/><path d="m10.8 12.2 8-8"/><path d="m15.5 7.5 2.5 2.5"/>',
    "alert": '<path d="M12 3 2.5 20h19z"/><path d="M12 9v5"/><path d="M12 17h.01"/>',
    "wifi": '<path d="M2.5 8.5a15 15 0 0 1 19 0"/><path d="M5.5 12a10.5 10.5 0 0 1 13 0"/><path d="M8.5 15.4a6 6 0 0 1 7 0"/><circle cx="12" cy="19" r="1"/>',
    "copy": '<rect x="9" y="9" width="11" height="11" rx="2"/><path d="M5 15V6a2 2 0 0 1 2-2h9"/>',
    "close": '<path d="m6 6 12 12"/><path d="m18 6-12 12"/>',
    "arrow": '<path d="M7 17 17 7"/><path d="M9 7h8v8"/>',
}


def icon(name, cls="ic"):
    return (f'<svg class="{cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            f'stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[name]}</svg>')


CSS = r"""
*,*::before,*::after{box-sizing:border-box}
:root{
  --bg:#fbf8f3; --bg-soft:#f5f0e7; --card:#ffffff; --ink:#332c23; --ink-soft:#5b5145;
  --muted:#8a7f70; --line:#e9e2d5; --line-soft:#f1ece2;
  --accent:#b4653a; --accent-deep:#96502c; --accent-soft:#fbeee3;
  --warn:#c0392b; --warn-soft:#fdeeea; --warn-line:#f3cfc6;
  --radius:22px; --radius-sm:14px;
  --shadow:0 1px 2px rgba(60,45,30,.04), 0 10px 30px rgba(60,45,30,.05);
  --maxw:680px;
}
html{-webkit-text-size-adjust:100%;scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--ink);
  font-family:-apple-system,BlinkMacSystemFont,"Apple SD Gothic Neo","Malgun Gothic","Hiragino Sans","Hiragino Kaku Gothic ProN","Noto Sans JP","PingFang SC","Noto Sans SC","Noto Sans KR","Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif;
  font-size:16px;line-height:1.7;letter-spacing:-.012em;-webkit-font-smoothing:antialiased}
img{max-width:100%;height:auto;display:block}
a{color:var(--accent);text-decoration:none}
h1,h2,h3,h4,p,ul,ol,figure{margin:0}
.ic{width:16px;height:16px;flex:none}

/* ---------- header ---------- */
.top{position:sticky;top:0;z-index:40;background:color-mix(in srgb,var(--bg) 88%,transparent);
  backdrop-filter:saturate(160%) blur(14px);-webkit-backdrop-filter:saturate(160%) blur(14px);
  border-bottom:1px solid var(--line)}
.top-in{max-width:var(--maxw);margin:0 auto;padding:10px 16px 0}
.top-row{display:flex;align-items:center;justify-content:space-between;gap:10px}
.brand{display:flex;align-items:baseline;gap:7px;min-width:0;color:var(--ink)}
.brand b{font-size:16px;font-weight:650;letter-spacing:-.02em;white-space:nowrap}
.brand span{font-size:12px;color:var(--muted);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.langs{display:flex;align-items:center;gap:2px;padding:3px;border:1px solid var(--line);border-radius:999px;background:#fff}
.langs a{font-size:12px;line-height:1;padding:6px 9px;border-radius:999px;color:var(--ink-soft);white-space:nowrap}
.langs a[aria-current="true"]{background:var(--accent-soft);color:var(--accent-deep);font-weight:600}
.nav{display:flex;gap:2px;overflow-x:auto;scrollbar-width:none;margin:8px -4px 0;padding-bottom:6px}
.nav::-webkit-scrollbar{display:none}
.nav a{display:flex;align-items:center;gap:5px;padding:6px 9px;border-radius:9px;font-size:12.5px;color:var(--ink-soft);white-space:nowrap}
.nav a:hover{background:var(--bg-soft)}
.nav a .ic{width:14px;height:14px;opacity:.75}

/* ---------- layout ---------- */
.wrap{max-width:var(--maxw);margin:0 auto;padding:18px 16px 64px}
section{scroll-margin-top:104px}
.sec{margin-top:52px}
.eyebrow{font-size:11px;letter-spacing:.16em;text-transform:uppercase;color:var(--accent);font-weight:650}
.eyebrow.plain{color:var(--muted)}
h2{font-size:23px;font-weight:680;letter-spacing:-.02em;margin-top:6px;line-height:1.35}
.lead{color:var(--ink-soft);font-size:15px;margin-top:8px}

/* ---------- hero ---------- */
.hero{position:relative;border-radius:var(--radius);overflow:hidden;box-shadow:var(--shadow);background:#ddd}
.hero img{width:100%;aspect-ratio:4/3;object-fit:cover}
.hero .ov{position:absolute;inset:0;background:linear-gradient(to top,rgba(24,16,8,.78) 0%,rgba(24,16,8,.28) 42%,rgba(24,16,8,0) 72%)}
.hero .in{position:absolute;left:0;right:0;bottom:0;padding:22px 22px 20px;color:#fff}
.hero .eb{font-size:11px;letter-spacing:.15em;text-transform:uppercase;opacity:.9}
.hero h1{font-size:clamp(28px,7vw,36px);font-weight:650;letter-spacing:-.025em;line-height:1.15;margin-top:6px}
.hero .loc{font-size:13px;opacity:.9;margin-top:6px}

.intro{margin-top:14px;background:var(--card);border:1px solid var(--line);border-radius:var(--radius);
  padding:22px 22px 20px;box-shadow:var(--shadow)}
.intro p{font-size:15px;line-height:1.85;color:var(--ink-soft)}
.intro p+p{margin-top:10px}
.intro p:first-child{color:var(--ink);font-weight:600}

/* ---------- gallery ---------- */
.gal{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:16px}
.gal figure{position:relative;border-radius:var(--radius-sm);overflow:hidden;background:#e8e2d6}
.gal img{width:100%;aspect-ratio:4/3;object-fit:cover;transition:transform .5s ease}
.gal figure:hover img{transform:scale(1.03)}
.gal figcaption{position:absolute;left:10px;bottom:9px;font-size:11.5px;color:#fff;
  background:rgba(30,22,14,.45);backdrop-filter:blur(6px);padding:3px 9px;border-radius:999px}

/* ---------- cards ---------- */
.card{background:var(--card);border:1px solid var(--line);border-radius:18px;padding:17px 18px;box-shadow:var(--shadow)}
.card+.card{margin-top:10px}
.card h4{font-size:15.5px;font-weight:650;letter-spacing:-.015em}
.card p{font-size:14px;color:var(--ink-soft);margin-top:6px;line-height:1.75}
.grid2{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:14px}
.grid2 .card+.card{margin-top:0}
.num{display:inline-flex;align-items:center;justify-content:center;width:24px;height:24px;border-radius:999px;
  background:var(--accent-soft);color:var(--accent-deep);font-size:12px;font-weight:700;margin-bottom:8px}
.imgbtn{display:inline-flex;align-items:center;gap:6px;margin-top:11px;padding:6px 12px 6px 10px;
  border:1px solid var(--line);border-radius:999px;background:#fff;color:var(--accent-deep);
  font-size:12.5px;font-family:inherit;cursor:pointer;transition:background .15s}
.imgbtn:hover{background:var(--accent-soft);border-color:#f0dcc9}
.imgbtn .ic{width:14px;height:14px}

.note{display:flex;gap:9px;align-items:flex-start;margin-top:12px;padding:12px 14px;border-radius:14px;
  background:var(--accent-soft);color:var(--accent-deep);font-size:13.5px;line-height:1.65}
.opt{display:inline-block;margin-top:7px;padding:3px 10px;border-radius:999px;background:var(--accent-soft);
  color:var(--accent-deep);font-size:11.5px;font-weight:650;letter-spacing:-.005em;line-height:1.5}
.card.optional{border-color:#f0dcc9;background:linear-gradient(180deg,#fff,#fdfaf5)}

/* ---------- guide ---------- */
.pair{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:14px}
.pair .card{background:linear-gradient(180deg,#fff,#fdfaf5)}
.pair .lbl{font-size:11px;letter-spacing:.14em;text-transform:uppercase;color:var(--muted);font-weight:650}
.pair .val{font-size:19px;font-weight:680;letter-spacing:-.02em;margin-top:6px}
.pair .sub{font-size:12.5px;color:var(--muted);margin-top:4px}
.badge{display:inline-block;margin-top:10px;padding:4px 10px;border-radius:999px;background:var(--bg-soft);
  color:var(--ink-soft);font-size:12px;border:1px solid var(--line)}

.wifi{display:flex;gap:16px;align-items:center;margin-top:14px}
.wifi img{width:124px;border-radius:12px;border:1px solid var(--line);flex:none}
.wifi .net{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;font-size:13px;
  background:var(--bg-soft);border:1px solid var(--line);border-radius:10px;padding:7px 10px;margin-top:8px;
  display:flex;align-items:center;gap:8px;justify-content:space-between;word-break:break-all}
.copy{border:0;background:var(--accent-soft);color:var(--accent-deep);font-family:inherit;font-size:12px;
  padding:5px 9px;border-radius:8px;cursor:pointer;flex:none}
.copy.on{background:#e6f4ea;color:#2f6b4f}

.chips{display:flex;flex-wrap:wrap;gap:7px;margin-top:12px}
.chips span{font-size:13px;color:var(--ink-soft);background:var(--bg-soft);border:1px solid var(--line-soft);
  padding:5px 11px;border-radius:999px}

.rules .card h4{display:flex;gap:8px;align-items:flex-start}
.rule-alert{background:var(--warn-soft);border-color:var(--warn-line)}
.rule-alert h4{color:#a33122}
.rule-alert ul{margin:8px 0 0;padding-left:18px;font-size:13.5px;color:#7d4137;line-height:1.75}
.rule-alert li+li{margin-top:4px}

/* ---------- directions ---------- */
.steps{margin:14px 0 0;padding:0;list-style:none;counter-reset:s}
.steps li{counter-increment:s;position:relative;padding-left:34px;font-size:14.5px;color:var(--ink-soft)}
.steps li+li{margin-top:12px}
.steps li::before{content:counter(s);position:absolute;left:0;top:1px;width:22px;height:22px;border-radius:999px;
  background:var(--accent-soft);color:var(--accent-deep);font-size:12px;font-weight:700;
  display:flex;align-items:center;justify-content:center}
.park{border:1px solid var(--warn-line);background:var(--warn-soft);border-radius:18px;padding:16px 18px;margin-top:14px}
.park p{font-size:14px;color:#7d4137;line-height:1.75}
.park p+p{margin-top:10px}
.park p.strong{color:#a33122;font-weight:650}
.park-imgs{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin-top:14px}
.park-imgs button,.thumb{border:0;padding:0;background:none;cursor:zoom-in;border-radius:12px;overflow:hidden;
  display:block;width:100%;font-family:inherit}
.park-imgs img{width:100%;aspect-ratio:3/4;object-fit:contain;background:#fff;border-radius:12px;border:1px solid var(--warn-line)}
.park-imgs .cap{font-size:11.5px;color:#7d4137;margin-top:6px;line-height:1.4;text-align:left}
.hint{font-size:12px;color:#9a6a5f;margin-top:8px}

.vis .card{padding:0;overflow:hidden}
.vis .card h4,.vis .card p{padding:0 16px}
.vis .card h4{padding-top:15px}
.vis .card p{padding-bottom:15px}
.thumb img{width:100%;aspect-ratio:4/3;object-fit:cover;border-bottom:1px solid var(--line-soft)}

.maplink{display:inline-flex;align-items:center;gap:7px;margin-top:12px;padding:9px 15px;border-radius:999px;
  background:var(--accent);color:#fff;font-size:13.5px;font-weight:600;box-shadow:0 6px 16px rgba(180,101,58,.22)}
.maplink .ic{width:15px;height:15px}

/* ---------- food & attractions ---------- */
.place h4{display:flex;align-items:baseline;gap:8px;flex-wrap:wrap}
.place .kind{font-size:12.5px;color:var(--accent);font-weight:600}
.place .go{display:inline-flex;align-items:center;gap:4px;font-size:12.5px;margin-top:9px;color:var(--accent-deep)}
.place .go .ic{width:12px;height:12px}
.dist{display:inline-block;font-size:11.5px;color:var(--muted);border:1px solid var(--line);border-radius:999px;
  padding:2px 9px;margin-top:8px}

.subhead{display:flex;align-items:center;gap:8px;margin-top:26px;font-size:13px;font-weight:680;
  color:var(--ink-soft);letter-spacing:.01em}
.subhead::after{content:"";flex:1;height:1px;background:var(--line)}

footer{margin-top:56px;padding-top:22px;border-top:1px solid var(--line);text-align:center}
footer .c{font-size:12.5px;color:var(--muted);letter-spacing:.02em}
footer .t{font-size:13px;color:var(--ink-soft);margin-top:6px}

/* ---------- lightbox ---------- */
.lb{position:fixed;inset:0;z-index:90;display:none;align-items:center;justify-content:center;
  background:rgba(22,16,10,.9);padding:20px}
.lb.on{display:flex}
.lb img{max-width:94vw;max-height:82vh;border-radius:12px;box-shadow:0 20px 60px rgba(0,0,0,.5)}
.lb .cap{position:absolute;left:0;right:0;bottom:22px;text-align:center;color:#f4ece2;font-size:13px;padding:0 24px}
.lb .x{position:absolute;top:14px;right:14px;width:38px;height:38px;border-radius:999px;border:1px solid rgba(255,255,255,.3);
  background:rgba(255,255,255,.1);color:#fff;display:flex;align-items:center;justify-content:center;cursor:pointer}
.lb .x .ic{width:18px;height:18px}

@media (max-width:560px){
  .grid2,.pair{grid-template-columns:1fr}
  .intro{padding:18px}
  .hero .in{padding:18px}
  body{font-size:15.5px}
}
@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}}
"""

JS = r"""
(function(){
  // lightbox
  var lb=document.getElementById('lb'), lbImg=document.getElementById('lb-img'), lbCap=document.getElementById('lb-cap');
  function open(src,cap){
    lbImg.src=src; lbImg.alt=cap||''; lbCap.textContent=cap||''; lb.classList.add('on');
    document.body.style.overflow='hidden';
  }
  function close(){lb.classList.remove('on'); lbImg.src=''; document.body.style.overflow='';}
  document.addEventListener('click',function(ev){
    var t=ev.target.closest('[data-img]');
    if(t){ev.preventDefault(); open(t.getAttribute('data-img'), t.getAttribute('data-cap'));}
  });
  document.getElementById('lb-x').addEventListener('click',close);
  lb.addEventListener('click',function(ev){if(ev.target===lb||ev.target===lbImg) close();});
  document.addEventListener('keydown',function(ev){if(ev.key==='Escape') close();});

  // wifi copy
  var cp=document.getElementById('copy');
  if(cp){cp.addEventListener('click',function(){
    var text=cp.getAttribute('data-copy');
    function done(){var o=cp.textContent;cp.textContent=cp.getAttribute('data-copied');cp.classList.add('on');
      setTimeout(function(){cp.textContent=o;cp.classList.remove('on');},1600);}
    if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(text).then(done,done);}
    else{var ta=document.createElement('textarea');ta.value=text;document.body.appendChild(ta);ta.select();
      try{document.execCommand('copy');}catch(e){}document.body.removeChild(ta);done();}
  });}
})();
"""


def guide_img(base, img_lang, key):
    return f"{base}assets/guide/{img_lang}/{GUIDE_IMG_FILES[key]}"


def park_inner(base, d):
    """주차 안내 본문(경고문 + 사진 3장). 언어별로 같은 구조를 쓴다."""
    park = "".join(
        f'<p{" class=\"strong\"" if p.get("alert") else ""}>{e(p["text"])}</p>' for p in d["parking"]
    )
    park_imgs = ""
    if d.get("parking_images"):
        cells = []
        for pi in d["parking_images"]:
            src = f'{base}assets/parking/{pi["img"]}.webp'
            cells.append(
                f'<figure><button data-img="{src}" data-cap="{e(pi["title"])}">'
                f'<img src="{src}" alt="{e(pi["title"])}" loading="lazy" width="1200" height="1600"></button>'
                f'<figcaption class="cap">{e(pi["title"])}</figcaption></figure>'
            )
        hint = d.get("parking_img_hint") or ""
        park_imgs = (f'<div class="park-imgs">{"".join(cells)}</div>'
                     + (f'<p class="hint">{e(hint)}</p>' if hint else ""))
    return park + park_imgs


def render(lang, all_langs):
    base = "" if lang["dir_out"] == "." else "../"
    L = lang
    gil = L["guide_img_lang"]
    out = []

    # ---- header
    langs_html = "".join(
        f'<a href="{base}{"" if l["dir_out"] == "." else l["dir_out"] + "/"}"'
        f'{" aria-current=\"true\"" if l["code"] == L["code"] else ""}>{e(l["labels"])}</a>'
        for l in all_langs
    )
    nav_html = "".join(
        f'<a href="#{sid}">{icon(ic)}<span>{e(label)}</span></a>' for sid, label, ic in L["nav"]
    )
    out.append(f"""<header class="top">
  <div class="top-in">
    <div class="top-row">
      <a class="brand" href="#intro"><b>Hee's window</b><span>{e(L['brand_sub'])}</span></a>
      <nav class="langs" aria-label="{e(L['lang_label'])}">{langs_html}</nav>
    </div>
    <nav class="nav" aria-label="sections">{nav_html}</nav>
  </div>
</header>""")

    # ---- hero + intro + gallery
    gal = "".join(
        f'<figure><img src="{base}assets/{key}.webp" alt="{e(cap)}" loading="lazy" width="1200" height="900">'
        f'<figcaption>{e(cap)}</figcaption></figure>'
        for key, cap in L["gallery"]
    )
    h = L["hero"]
    out.append(f"""<section id="intro">
  <div class="hero">
    <img src="{base}assets/hero.webp" alt="Hee's window" width="1600" height="1200" fetchpriority="high">
    <div class="ov"></div>
    <div class="in">
      <div class="eb">{e(h['eyebrow'])}</div>
      <h1>{e(h['title'])}</h1>
      <div class="loc">{e(h['location'])}</div>
    </div>
  </div>
  <div class="intro">
    <p>{e(h['p1'])}</p>
    <p>{e(h['p2'])}</p>
    <p>{e(h['p3'])}</p>
  </div>
  <div class="gal">{gal}</div>
</section>""")

    # ---- parking (한국어: 소개 바로 다음 독립 섹션)
    if L.get("parking_standalone") and L["directions"].get("parking"):
        d0 = L["directions"]
        p_lead = d0.get("parking_lead") or ""
        p_lead_html = f'<p class="lead">{e(p_lead)}</p>' if p_lead else ""
        p_eyebrow = d0.get("parking_eyebrow") or d0.get("parking_title", "")
        out.append(f"""<section id="parking" class="sec">
  <div class="eyebrow">{e(p_eyebrow)}</div>
  <h2>{e(d0['parking_title'])}</h2>
  {p_lead_html}
  <div class="park">{park_inner(base, d0)}</div>
</section>""")

    # ---- trash
    t = L["trash"]
    items = []
    for it in t["items"]:
        btn = ""
        if it.get("img"):
            src = guide_img(base, gil, it["img"])
            btn = (f'<button class="imgbtn" data-img="{src}" data-cap="{e(it["title"])}">'
                   f'{icon("image")}<span>{e(L["guide"]["appliances"]["view"])}</span></button>')
        items.append(f'<div class="card{" optional" if it.get("tag") else ""}"><div class="num">{e(it["n"])}</div>'
                     f'<h4>{e(it["title"])}</h4>'
                     + (f'<div><span class="opt">{e(it["tag"])}</span></div>' if it.get("tag") else "")
                     + f'<p>{e(it["desc"])}</p>{btn}</div>')
    out.append(f"""<section id="trash" class="sec">
  <div class="eyebrow">{e(t['eyebrow'])}</div>
  <h2>{e(t['title'])}</h2>
  <p class="lead">{e(t['desc'])}</p>
  <div style="margin-top:14px">{''.join(items)}</div>
  <div class="note">{icon('key')}<span>{e(t['note'])}</span></div>
</section>""")

    # ---- guide
    g = L["guide"]
    appl = []
    for it in g["appliances"]["items"]:
        btn = ""
        if it.get("img"):
            src = guide_img(base, gil, it["img"])
            btn = (f'<button class="imgbtn" data-img="{src}" data-cap="{e(it["title"])}">'
                   f'{icon("image")}<span>{e(g["appliances"]["view"])}</span></button>')
        appl.append(f'<div class="card"><h4>{e(it["title"])}</h4><p>{e(it["desc"])}</p>{btn}</div>')

    img_note = g["appliances"].get("img_note") or ""
    img_note_html = f'<p class="hint" style="color:var(--muted)">{e(img_note)}</p>' if img_note else ""

    kitchen_chips = "".join(f"<span>{e(x)}</span>" for x in g["kitchen"]["list"])
    bath_chips = "".join(f"<span>{e(x)}</span>" for x in g["bathroom"]["list"])
    bath_src = guide_img(base, gil, g["bathroom"]["img"])

    rules = []
    for r in g["rules"]["items"]:
        if r.get("alert"):
            lis = "".join(f"<li>{e(x)}</li>" for x in r["list"])
            rules.append(f'<div class="card rule-alert"><h4>{icon("alert")}<span>{e(r["title"])}</span></h4>'
                         f'<ul>{lis}</ul></div>')
        else:
            rules.append(f'<div class="card"><h4>{e(r["title"])}</h4><p>{e(r["desc"])}</p></div>')

    out.append(f"""<section id="guide" class="sec">
  <div class="eyebrow plain">{e(g['eyebrow'])}</div>
  <h2>{e(g['title'])}</h2>
  <div class="pair">
    <div class="card"><div class="lbl">{e(g['checkin']['label'])}</div><div class="val">{e(g['checkin']['time'])}</div>
      <div class="sub">{e(g['checkin']['sub'])}</div></div>
    <div class="card"><div class="lbl">{e(g['checkout']['label'])}</div><div class="val">{e(g['checkout']['time'])}</div>
      <div class="sub">{e(g['checkout']['sub'])}</div></div>
  </div>
  <div class="card" style="margin-top:10px"><h4>{e(g['early']['title'])}</h4><p>{e(g['early']['text'])}</p>
    <span class="badge">{e(g['early']['badge'])}</span></div>
  <div class="card"><h4>{e(g['longstay']['title'])}</h4><p>{e(g['longstay']['text'])}</p>
    <span class="badge">{e(g['longstay']['badge'])}</span></div>

  <div class="card" style="margin-top:22px">
    <h4 style="display:flex;align-items:center;gap:7px">{icon('wifi')}<span>{e(g['wifi']['title'])}</span></h4>
    <div class="wifi">
      <button class="thumb" style="border:0;padding:0;background:none;cursor:zoom-in;width:124px"
        data-img="{base}assets/wifi-qr.png" data-cap="{e(g['wifi']['qr_alt'])}">
        <img src="{base}assets/wifi-qr.png" alt="{e(g['wifi']['qr_alt'])}" width="600" height="600" loading="lazy">
      </button>
      <div>
        <p style="margin-top:0">{e(g['wifi']['text'])}</p>
        <div class="net"><span>{e(WIFI)}</span>
          <button class="copy" id="copy" data-copy="{WIFI}" data-copied="{e(g['wifi']['copied'])}">{e(g['wifi']['copy'])}</button>
        </div>
      </div>
    </div>
  </div>

  <div class="subhead">{e(g['appliances']['title'])}</div>
  <p class="lead" style="margin-top:10px">{e(g['appliances']['desc'])}</p>
  {img_note_html}
  <div class="grid2">{''.join(appl)}</div>
  <div class="note">{icon('alert')}<span>{e(g['appliances']['note'])}</span></div>

  <div class="subhead">{e(g['kitchen']['title'])}</div>
  <div class="chips">{kitchen_chips}</div>
  <div class="note">{icon('alert')}<span>{e(g['kitchen']['note'])}</span></div>

  <div class="subhead">{e(g['bathroom']['title'])}</div>
  <div class="card" style="margin-top:12px">
    <h4>{e(g['bathroom']['amenities_title'])}</h4>
    <p>{e(g['bathroom']['amenities_desc'])}</p>
    <button class="imgbtn" data-img="{bath_src}" data-cap="{e(g['bathroom']['amenities_title'])}">
      {icon("image")}<span>{e(g['bathroom']['view'])}</span></button>
  </div>
  <div class="chips">{bath_chips}</div>
  <div class="note">{icon('alert')}<span>{e(g['bathroom']['note'])}</span></div>

  <div class="subhead">{e(g['rules']['title'])}</div>
  <div class="rules" style="margin-top:12px">{''.join(rules)}</div>
</section>""")

    # ---- directions
    d = L["directions"]
    steps = "".join(f"<li>{e(s)}</li>" for s in d["steps"])
    if L.get("parking_standalone"):
        # 주차는 독립 섹션으로 뺚으므로 오시는 길에서는 생략
        park_block = ""
    else:
        park_block = (f'<div class="subhead">{e(d["parking_title"])}</div>\n'
                      f'  <div class="park">{park_inner(base, d)}</div>')

    def vis_card(v):
        src = guide_img(base, gil, v["img"])
        return (f'<div class="card"><button class="thumb" data-img="{src}" data-cap="{e(v["title"])}">'
                f'<img src="{src}" alt="{e(v["title"])}" loading="lazy"></button>'
                f'<h4>{e(v["title"])}</h4><p>{e(v["desc"])}</p></div>')

    out.append(f"""<section id="directions" class="sec">
  <div class="eyebrow">{e(d['eyebrow'])}</div>
  <h2>{e(d['title'])}</h2>
  <div class="card" style="margin-top:14px">
    <div class="eyebrow plain" style="font-size:10.5px">{e(d['address_label'])}</div>
    <h4 style="margin-top:6px">{e(d['address'])}</h4>
    <p>{e(d['address_note'])}</p>
    <a class="maplink" href="{NAVER_ADDRESS_URL}" target="_blank" rel="noopener">{icon('map')}<span>{e(d['map_link'])}</span></a>
  </div>

  <div class="subhead">{e(d['from_station'])} <span class="badge" style="margin:0">{e(d['badge'])}</span></div>
  <ol class="steps">{steps}</ol>

  {park_block}

  <div class="subhead">{e(d['visual_title'])}</div>
  <div class="vis" style="margin-top:12px">{vis_card(d['airport'])}{vis_card(d['walking'])}{vis_card(d['map'])}</div>
</section>""")

    # ---- food
    f_ = L["food"]
    def place_card(p):
        go = (f'<a class="go" href="{p["url"]}" target="_blank" rel="noopener">{e(f_["map_link"])}{icon("arrow")}</a>'
              if p.get("url") else "")
        kind = f'<span class="kind">{e(p["kind"])}</span>' if p.get("kind") else ""
        return (f'<div class="card place"><h4><span>{e(p["name"])}</span>{kind}</h4>'
                f'<p>{e(p["desc"])}</p>{go}</div>')
    rests = "".join(place_card(p) for p in f_["restaurants"])
    shops = "".join(place_card(p) for p in f_["shops"])
    out.append(f"""<section id="food" class="sec">
  <div class="eyebrow">{e(f_['eyebrow'])}</div>
  <h2>{e(f_['title'])}</h2>
  <p class="lead">{e(f_['desc'])}</p>
  <div class="subhead">{e(f_['restaurants_title'])}</div>
  <div style="margin-top:12px">{rests}</div>
  <div class="subhead">{e(f_['shops_title'])}</div>
  <div style="margin-top:12px">{shops}</div>
</section>""")

    # ---- attractions
    a = L["attractions"]
    def attr_card(p):
        dist = f'<span class="dist">{e(p["dist"])}</span>' if p.get("dist") else ""
        return (f'<div class="card place"><h4><span>{e(p["name"])}</span></h4>'
                f'<p style="margin-top:2px;color:var(--accent);font-size:12.5px;font-weight:600">{e(p["kind"])}</p>'
                f'<p>{e(p["desc"])}</p>{dist}</div>')
    walk = "".join(attr_card(p) for p in a["walking"])
    car = "".join(attr_card(p) for p in a["car"])
    out.append(f"""<section id="attractions" class="sec">
  <div class="eyebrow">{e(a['eyebrow'])}</div>
  <h2>{e(a['title'])}</h2>
  <p class="lead">{e(a['desc'])}</p>
  <div class="subhead">{e(a['walking_title'])}</div>
  <div style="margin-top:12px">{walk}</div>
  <div class="subhead">{e(a['car_title'])}</div>
  <div style="margin-top:12px">{car}</div>
</section>""")

    foot = L["footer"]
    out.append(f"""<footer><div class="c">{e(foot['copy'])}</div><div class="t">{e(foot['tag'])}</div></footer>""")
    body = '<div class="wrap">' + "\n".join(out) + "</div>"

    canonical = BASE_URL + ("" if L["dir_out"] == "." else L["dir_out"] + "/")
    page = f"""<!doctype html>
<html lang="{L['html_lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="theme-color" content="#fbf8f3">
<title>{e(L['title'])}</title>
<meta name="description" content="{e(L['description'])}">
<link rel="canonical" href="{canonical}">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(L['title'])}">
<meta property="og:description" content="{e(L['description'])}">
<meta property="og:image" content="{BASE_URL}assets/hero.webp">
<meta property="og:url" content="{canonical}">
<meta name="twitter:card" content="summary_large_image">
<link rel="alternate" hreflang="ko" href="{BASE_URL}">
<link rel="alternate" hreflang="en" href="{BASE_URL}en/">
<link rel="alternate" hreflang="zh-Hans" href="{BASE_URL}zh/">
<link rel="alternate" hreflang="ja" href="{BASE_URL}ja/">
<link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><text y='.9em' font-size='90'>🪟</text></svg>">
<link rel="preload" as="image" href="{base}assets/hero.webp">
<style>{CSS}</style>
</head>
<body>
{body}
<div class="lb" id="lb" role="dialog" aria-modal="true">
  <button class="x" id="lb-x" aria-label="close">{icon('close')}</button>
  <img id="lb-img" alt="">
  <div class="cap" id="lb-cap"></div>
</div>
<script>{JS}</script>
</body>
</html>
"""
    return page


NAVER_ADDRESS_URL = "https://map.naver.com/p/search/%EA%B2%BD%EA%B8%B0%EB%8F%84%20%EC%88%98%EC%9B%90%EC%8B%9C%20%ED%8C%94%EB%8B%AC%EA%B5%AC%20%EC%88%98%EC%9B%90%EC%97%AD"


def main():
    for L in LANGS:
        page = render(L, LANGS)
        d = SITE if L["dir_out"] == "." else os.path.join(SITE, L["dir_out"])
        os.makedirs(d, exist_ok=True)
        p = os.path.join(d, "index.html")
        with open(p, "w", encoding="utf-8") as fp:
            fp.write(page)
        print("wrote", os.path.relpath(p, SITE), len(page), "bytes")


if __name__ == "__main__":
    main()
