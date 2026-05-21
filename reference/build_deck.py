#!/usr/bin/env python3
"""Build the AI design prototype slides deck.
- Inline all images as base64
- Lightbox (click image → full-size view)
- Fullscreen presentation mode (F to enter, Esc to exit)
- Layout B: left text + right image for narrow images (avoids horizontal whitespace)
- Bug fixed: IntersectionObserver disabled in present mode (was jumping to last slide)
"""
import argparse
import base64
from pathlib import Path

parser = argparse.ArgumentParser(description='Build slides deck HTML')
parser.add_argument('--img-dir', default=Path(__file__).parent, type=Path,
                    help='Directory containing image files (default: script directory)')
parser.add_argument('--output', default=Path(__file__).parent.parent / 'output-slides.html', type=Path,
                    help='Output HTML file path (default: ../output-slides.html)')
args = parser.parse_args()

IMG_DIR = args.img_dir
OUT = args.output


def img_data_url(token: str) -> str:
    p = IMG_DIR / f'{token}.jpg'
    if not p.exists():
        return ''
    return 'data:image/jpeg;base64,' + base64.b64encode(p.read_bytes()).decode('ascii')


def img_slot(token: str, *, label: str = '', extra_style: str = '', contain: bool = True) -> str:
    """Image slot — clickable to lightbox."""
    fit = 'contain' if contain else 'cover'
    src = img_data_url(token)
    if not src:
        return f'''<div class="image-slot" style="{extra_style}">
            <div class="placeholder-content">⤴ 缺图 · {token}</div>
        </div>'''
    return f'''<div class="image-slot" data-lightbox="{token}" style="{extra_style}">
        <img src="{src}" alt="{label}" style="width:100%;height:100%;object-fit:{fit};display:block;">
    </div>'''


# ============================================================================
# CSS
# ============================================================================

CSS = r'''
:root{
  --accent:#01C2C3;
  --accent-bright:#00FEFF;
  --accent-press:#029999;
  --accent-soft:#D9F4F4;
  --dewu-red:#FF4F66;
  --dewu-red-light:#FFA9A9;

  --n00:#FFFFFF;
  --n-bg:#F5F5F9;
  --n20:#F1F1F5;
  --n40:#E6E6EB;
  --n80:#AAAABB;
  --n100:#7F7F8E;
  --n140:#14151A;
  --paper:#f6f5f1;

  --font-ui:"PingFang SC","PingFang HK","-apple-system","Noto Sans SC",sans-serif;
  --font-num:"DIN Alternate","DIN Condensed","Helvetica Neue","Helvetica","Oswald","PingFang HK",sans-serif;
  --font-mono:"JetBrains Mono",ui-monospace,Menlo,monospace;

  --ease-snap: cubic-bezier(0.32, 0.72, 0, 1);
}

*{box-sizing:border-box;margin:0;padding:0}
html,body{font-family:var(--font-ui);color:var(--n140);font-weight:400;-webkit-font-smoothing:antialiased}
body{
  background:var(--paper);
  background-image:radial-gradient(circle at 1px 1px, rgba(20,21,26,.06) 1px, transparent 0);
  background-size:28px 28px;
  padding:64px 0 96px;
  min-height:100vh;
}

.deck{ width:1280px; margin:0 auto; display:flex; flex-direction:column; gap:32px; }
.slide{
  width:1280px; height:720px;
  background:#fff; border:1px solid var(--n40); border-radius:6px;
  box-shadow:0 12px 36px rgba(12,18,28,.06), 0 2px 6px rgba(12,18,28,.04);
  position:relative; overflow:hidden; padding:64px 80px;
  display:flex; flex-direction:column;
}
.slide.no-pad{padding:0}

.signature{
  position:absolute; top:18px; left:24px; z-index:50;
  font-family:var(--font-mono); font-size:11px; letter-spacing:.08em;
  color:rgba(20,21,26,.5); pointer-events:none; user-select:none;
}
.signature::first-letter{ color:var(--accent); margin-right:2px; }

.slide-foot{
  position:absolute; bottom:20px; left:80px; right:80px;
  display:flex; justify-content:flex-end; align-items:center;
  font-family:var(--font-mono); font-size:11px; color:var(--n100);
  letter-spacing:.06em; pointer-events:none;
}
.slide-foot .r{ font-variant-numeric: tabular-nums; color:var(--n100); }
.slide.no-pad .slide-foot{left:48px;right:48px}

.slide-head{ display:flex; justify-content:space-between; align-items:flex-start; margin-bottom:28px; }
.kicker{
  font-family:var(--font-mono); font-size:11px; letter-spacing:.16em;
  color:var(--n100); text-transform:uppercase;
  display:flex; gap:10px; align-items:center;
}
.kicker .pill{ background:var(--n140); color:#fff; padding:3px 8px; border-radius:2px; font-weight:500; letter-spacing:.12em; }
.kicker .pill.accent{background:var(--accent)}
.kicker .num{font-family:var(--font-num); font-weight:600; letter-spacing:-.02em}

h1{font-size:64px; font-weight:600; line-height:1.15; letter-spacing:-.01em}
h2{font-size:44px; font-weight:600; line-height:1.2; letter-spacing:-.005em}
h3{font-size:32px; font-weight:500; line-height:1.3}
h4{font-size:22px; font-weight:500; line-height:1.4}
p{font-size:18px; font-weight:400; line-height:1.65; color:var(--n140)}
.lead{font-size:24px; font-weight:400; line-height:1.55; color:var(--n140)}
.meta{font-family:var(--font-mono); font-size:12px; color:var(--n100); letter-spacing:.06em}
.num-hero{font-family:var(--font-num); font-weight:700; font-stretch:condensed; letter-spacing:-.02em; font-variant-numeric:tabular-nums}
.num{font-family:var(--font-num); font-weight:600; letter-spacing:-.02em; font-variant-numeric:tabular-nums}
.accent{color:var(--accent)} .accent-bg{background:var(--accent-soft)}
.red{color:var(--dewu-red)} .muted{color:var(--n100)} .strong{color:var(--n140); font-weight:500}
.rule{height:1px; background:var(--n40); width:100%; margin:24px 0}

/* ========== cover ========== */
.cover{ background:#0d0e13; color:#fff; padding:0; display:grid; grid-template-columns:1fr; align-items:stretch; }
.cover .signature{color:rgba(255,255,255,.55)}
.cover .grid-bg{
  position:absolute; inset:0;
  background-image:
    linear-gradient(rgba(255,255,255,.045) 1px, transparent 1px),
    linear-gradient(90deg, rgba(255,255,255,.045) 1px, transparent 1px);
  background-size:80px 80px;
}
.cover .corner-mark{ position:absolute; right:96px; top:88px; width:24px; height:24px; border-top:1px solid var(--accent); border-right:1px solid var(--accent); }
.cover .corner-mark-bl{ position:absolute; left:96px; bottom:88px; width:24px; height:24px; border-bottom:1px solid var(--accent); border-left:1px solid var(--accent); }
.cover-body{ position:relative; z-index:2; padding:88px 96px; display:flex; flex-direction:column; justify-content:space-between; height:100%; }
.cover-tag{ display:flex; gap:10px; align-items:center; font-family:var(--font-mono); font-size:12px; letter-spacing:.18em; color:rgba(255,255,255,.6); }
.cover-tag .badge{ border:1px solid var(--accent); color:var(--accent); padding:4px 10px; border-radius:2px; font-weight:500; }
.cover h1{ font-size:104px; font-weight:600; line-height:1.04; letter-spacing:-.02em; color:#fff; }
.cover h1 .stroke{ -webkit-text-stroke:1.5px var(--accent); color:transparent; }
.cover h1 .accent{color:var(--accent)}
.cover-sub{ font-size:24px; color:rgba(255,255,255,.7); margin-top:24px; font-weight:300; }
.cover-foot{ display:flex; justify-content:space-between; align-items:flex-end; color:rgba(255,255,255,.55); font-family:var(--font-mono); font-size:12px; letter-spacing:.08em; }
.cover-foot .num{color:#fff; font-size:48px; line-height:1}
.cover-foot .num .slash{color:var(--accent); margin:0 4px}

/* ========== section divider ========== */
.divider-slide{ background:#fcfcfc; padding:0; display:grid; grid-template-columns:140px 1fr; }
.divider-num{ background:var(--n140); color:#fff; display:flex; align-items:center; justify-content:center; position:relative; }
.divider-num .big{ font-family:var(--font-num); font-weight:700; font-size:120px; letter-spacing:-.04em; line-height:1; transform:rotate(-90deg); }
.divider-num::after{ content:""; position:absolute; bottom:32px; left:50%; transform:translateX(-50%); width:24px; height:1px; background:var(--accent); }
.divider-body{ padding:72px 80px; display:flex; flex-direction:column; justify-content:center; gap:24px; }
.divider-en{ font-family:var(--font-mono); font-size:13px; letter-spacing:.22em; color:var(--n100); text-transform:uppercase; }
.divider-zh{ font-size:80px; font-weight:600; line-height:1.1; letter-spacing:-.01em; color:var(--n140); }
.divider-zh .accent{color:var(--accent)}
.divider-tagline{ font-size:22px; color:var(--n100); font-weight:300; max-width:720px; line-height:1.55; }
.divider-meta{ margin-top:auto; display:flex; gap:24px; flex-wrap:wrap; font-family:var(--font-mono); font-size:11px; color:var(--n100); letter-spacing:.08em; }
.divider-meta b{color:var(--n140); font-weight:500}

/* ========== reusable ========== */
.row{display:flex; gap:24px} .col{flex:1; min-width:0}
.grid-2{display:grid; grid-template-columns:1fr 1fr; gap:32px}
.grid-3{display:grid; grid-template-columns:1fr 1fr 1fr; gap:24px}
.grid-4{display:grid; grid-template-columns:repeat(4,1fr); gap:18px}

/* layout-B: left text + right image (for narrow images) */
.layout-b{ display:grid; grid-template-columns:5fr 7fr; gap:36px; flex:1; align-items:stretch; min-height:0; }
.layout-b .text{ display:flex; flex-direction:column; justify-content:center; min-width:0; }
.layout-b .text h2{ font-size:32px; line-height:1.3; margin-bottom:14px; }
.layout-b .text h3{ font-size:24px; line-height:1.35; margin-bottom:14px; }
.layout-b .text p{ font-size:15px; line-height:1.7; }
.layout-b .text .meta{ margin-bottom:14px; }
.layout-b .image-wrap{ display:flex; align-items:center; justify-content:center; min-height:0; min-width:0; }
.layout-b .image-slot{ width:100%; height:100%; min-height:0; }

.card{ background:#fff; border:1px solid var(--n40); border-radius:8px; padding:24px; }
.card.tinted{background:var(--n-bg); border-color:var(--n20)}
.card h4{margin-bottom:10px}
.card .label{
  font-family:var(--font-mono); font-size:10px; letter-spacing:.16em;
  color:var(--n100); text-transform:uppercase; margin-bottom:12px;
  display:flex; gap:8px; align-items:center;
}
.card .label .dot{width:6px;height:6px;border-radius:999px;background:var(--accent)}

.tag{ display:inline-block; font-family:var(--font-mono); font-size:11px; padding:3px 8px; border:1px solid var(--n40); border-radius:2px; color:var(--n100); letter-spacing:.06em; }
.tag.solid{background:var(--n140); color:#fff; border-color:var(--n140)}
.tag.accent{background:var(--accent); color:#fff; border-color:var(--accent)}
.tag.red{background:var(--dewu-red); color:#fff; border-color:var(--dewu-red)}

.qa-block{ background:var(--n-bg); border-left:3px solid var(--accent); padding:24px 28px; border-radius:0 6px 6px 0; }
.qa-block.wrong{border-left-color:var(--dewu-red)}
.qa-block .qa-tag{ font-family:var(--font-mono); font-size:11px; letter-spacing:.18em; color:var(--accent-press); text-transform:uppercase; font-weight:600; margin-bottom:8px; }
.qa-block.wrong .qa-tag{color:var(--dewu-red)}

table.dewu-table{ width:100%; border-collapse:collapse; font-size:14px; }
table.dewu-table th{ text-align:left; font-weight:500; padding:12px 14px; background:var(--n-bg); border-top:1px solid var(--n40); border-bottom:1px solid var(--n40); font-size:13px; color:var(--n100); font-family:var(--font-mono); letter-spacing:.06em; text-transform:uppercase; }
table.dewu-table td{ padding:14px; border-bottom:1px solid var(--n20); vertical-align:top; line-height:1.55; color:var(--n140); }
table.dewu-table td:first-child{ font-weight:500; width:22%; color:var(--n140); }
table.dewu-table tr:last-child td{border-bottom:1px solid var(--n40)}
table.dewu-table .arrow{color:var(--n80); margin:0 4px}
table.dewu-table .accent-cell{color:var(--accent-press); font-weight:500}

pre.code{ background:#0e1018; color:#e6e6eb; border-radius:8px; padding:22px 24px; font-family:var(--font-mono); font-size:13px; line-height:1.7; overflow:hidden; position:relative; border:1px solid #1f2230; }
pre.code::before{ content:"PROMPT"; position:absolute; top:14px; right:18px; font-size:9px; letter-spacing:.2em; color:rgba(255,255,255,.4); }
pre.code .k{color:#01C2C3} pre.code .s{color:#FFD479} pre.code .c{color:#7F7F8E} pre.code .v{color:#FF8FA3}

.timeline{ position:relative; padding:32px 0 48px; }
.timeline::before{ content:""; position:absolute; left:0; right:0; top:64px; height:1px; background:var(--n40); }
.timeline-row{ display:grid; grid-template-columns:repeat(5,1fr); gap:24px; position:relative; }
.tl-item{display:flex; flex-direction:column; gap:8px; padding-top:42px; position:relative}
.tl-item::before{ content:""; position:absolute; top:18px; left:0; width:10px; height:10px; border-radius:999px; background:#fff; border:2px solid var(--n80); }
.tl-item.hi::before{background:var(--accent); border-color:var(--accent); width:14px; height:14px; top:16px}
.tl-item .date{ font-family:var(--font-num); font-weight:700; font-size:32px; color:var(--n140); letter-spacing:-.02em; line-height:1; }
.tl-item.hi .date{color:var(--accent-press)}
.tl-item .name{font-size:14px; font-weight:500; color:var(--n140)}
.tl-item .desc{font-size:12px; color:var(--n100); line-height:1.5}

ul.bullets{list-style:none; padding:0; display:grid; gap:14px}
ul.bullets li{ display:grid; grid-template-columns:36px 1fr; gap:14px; font-size:16px; line-height:1.6; }
ul.bullets li .n{ font-family:var(--font-num); font-weight:700; font-size:24px; color:var(--accent-press); letter-spacing:-.02em; line-height:1; }
ul.bullets li .b{font-weight:500}

/* ========== image slot + lightbox ========== */
.image-slot{
  border:1px dashed var(--n40);
  background:repeating-linear-gradient(135deg, #efefef 0 6px, #f7f7f7 6px 12px);
  border-radius:6px; overflow:hidden; position:relative;
  min-height:200px;
  display:flex; align-items:center; justify-content:center;
  color:var(--n100); font-family:var(--font-mono); font-size:11px;
  letter-spacing:.1em; cursor:pointer;
  transition:all 180ms ease;
}
.image-slot.drag-over{ border:2px solid var(--accent); background:var(--accent-soft); color:var(--accent-press); }
.image-slot > img{ width:100%; height:100%; object-fit:cover; display:block; }
.image-slot:has(> img) .placeholder-content,
.image-slot:has(> img)::after{display:none}
body.editing .image-slot::after{
  content:"⤴ 点击 / 拖入图片"; position:absolute; bottom:8px; right:10px;
  background:var(--n140); color:#fff; padding:3px 8px; border-radius:2px;
  font-size:9px; letter-spacing:.1em; pointer-events:none;
}
body.editing .image-slot:has(> img):hover .img-del,
body.editing .image-slot:has(> img):hover .img-replace{display:flex}
.image-slot .img-del,
.image-slot .img-replace{
  display:none; position:absolute; top:8px; width:26px; height:26px;
  border-radius:999px; cursor:pointer; z-index:10;
  align-items:center; justify-content:center;
  font-size:13px; border:2px solid #fff; box-shadow:0 2px 6px rgba(0,0,0,.25);
}
.image-slot .img-del{right:8px; background:var(--dewu-red); color:#fff}
.image-slot .img-replace{right:42px; background:var(--n140); color:#fff; font-size:11px}

.slide.drag-over::before{
  content:"⤴ 松开 — 在此页末尾添加图片";
  position:absolute; inset:16px; border:2px dashed var(--accent); border-radius:8px;
  display:flex; align-items:center; justify-content:center;
  background:rgba(1,194,195,.06); color:var(--accent-press);
  font-family:var(--font-mono); font-size:14px; letter-spacing:.1em;
  pointer-events:none; z-index:60;
}

/* ========== lightbox ========== */
.lightbox{
  position:fixed; inset:0; z-index:9000;
  background:rgba(8,9,12,.92);
  display:flex; align-items:center; justify-content:center;
  cursor:zoom-out;
  opacity:0; pointer-events:none;
  transition:opacity 200ms var(--ease-snap);
}
.lightbox.show{ opacity:1; pointer-events:auto; }
.lightbox img{
  max-width:96vw; max-height:96vh;
  object-fit:contain;
  box-shadow:0 24px 80px rgba(0,0,0,.6);
  border-radius:4px;
  transform:scale(.96); transition:transform 220ms var(--ease-snap);
}
.lightbox.show img{ transform:scale(1); }
.lightbox-close{
  position:absolute; top:24px; right:32px;
  width:40px; height:40px; border-radius:999px;
  background:rgba(255,255,255,.1); color:#fff;
  font-size:18px; cursor:pointer; border:0;
  display:flex; align-items:center; justify-content:center;
  backdrop-filter:blur(20px);
  transition:background 180ms ease;
}
.lightbox-close:hover{ background:rgba(255,255,255,.2); }
.lightbox-hint{
  position:absolute; bottom:24px; left:50%; transform:translateX(-50%);
  font-family:var(--font-mono); font-size:11px; letter-spacing:.08em;
  color:rgba(255,255,255,.55); pointer-events:none;
}
.lightbox-hint kbd{ background:rgba(255,255,255,.12); padding:2px 6px; border-radius:3px; margin:0 4px; }

/* ========== fullscreen / present mode ========== */
body.present{
  background:#000; padding:0; overflow:hidden;
  width:100vw; height:100vh;
  background-image:none;
}
body.present .deck{
  width:100vw; height:100vh; display:block; gap:0;
  position:relative; transform:none;
}
body.present .slide{
  position:absolute; top:50%; left:50%;
  transform-origin:center center;
  margin:0; border-radius:0; border:0;
  box-shadow:none;
  opacity:0; pointer-events:none;
  transition:opacity 220ms var(--ease-snap);
}
body.present .slide.active{
  opacity:1; pointer-events:auto;
}
body.present .toolbar,
body.present .toolbar-tip,
body.present .hint,
body.present .size-warning{ display:none !important; }
body.present .signature{ display:none; }

.present-hud{
  display:none;
  position:fixed; bottom:24px; left:50%; transform:translateX(-50%);
  z-index:5000; pointer-events:none;
  font-family:var(--font-mono); font-size:11px; letter-spacing:.08em;
  color:rgba(255,255,255,.45);
}
body.present .present-hud{ display:block; }
.present-hud .num{ font-family:var(--font-num); font-weight:600; color:rgba(255,255,255,.85); margin:0 6px; font-size:14px;}

@media (max-width:1340px){
  body{padding:32px 0}
  body:not(.present) .deck{transform:scale(.7); transform-origin:top center; width:1280px}
  body:not(.present) .hint{display:none}
}

/* keyboard hint */
.hint{
  position:fixed; bottom:24px; right:32px;
  background:rgba(20,21,26,.85);
  color:#fff; padding:10px 16px; border-radius:999px;
  font-family:var(--font-mono); font-size:11px; letter-spacing:.06em;
  backdrop-filter:blur(20px); z-index:100;
  pointer-events:none; opacity:.85;
}
.hint kbd{ background:rgba(255,255,255,.1); padding:2px 6px; border-radius:3px; margin:0 4px; }

/* ========== edit toolbar ========== */
.toolbar{
  position:fixed; top:24px; right:32px;
  display:flex; gap:8px; z-index:200;
  font-family:var(--font-mono); font-size:11px; letter-spacing:.04em;
}
.toolbar button{
  background:#fff; color:var(--n140);
  border:1px solid var(--n40); border-radius:2px;
  padding:8px 14px; cursor:pointer;
  font-family:inherit; font-size:11px; letter-spacing:.04em;
  transition:all 180ms ease;
}
.toolbar button:hover{border-color:var(--n140)}
.toolbar button.active{background:var(--accent); color:#fff; border-color:var(--accent)}
.toolbar button.dark{background:var(--n140); color:#fff; border-color:var(--n140)}

body.editing .slide :focus{
  outline:2px solid var(--accent); outline-offset:2px; background:rgba(1,194,195,.06);
}
body.editing .toolbar-tip{
  position:fixed; top:64px; right:32px; z-index:200;
  background:var(--n140); color:#fff; padding:10px 14px;
  border-radius:4px; max-width:300px;
  font-size:11px; line-height:1.6; letter-spacing:.04em;
  box-shadow:0 6px 24px rgba(0,0,0,.18);
}
body:not(.editing) .toolbar-tip{display:none}
body.editing .hint{display:none}

.size-warning{
  position:fixed; bottom:24px; left:32px; z-index:300;
  background:var(--dewu-red); color:#fff;
  padding:10px 14px; border-radius:4px;
  font-family:var(--font-mono); font-size:11px;
  box-shadow:0 6px 24px rgba(0,0,0,.18);
  animation:fade-in .24s ease;
}
@keyframes fade-in{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:translateY(0)}}

/* CTA button */
.btn-link{
  display:inline-flex; align-items:center; gap:8px;
  background:var(--accent); color:#fff;
  padding:14px 26px; border-radius:2px;
  font-size:14px; font-weight:500; letter-spacing:.04em;
  border:0; cursor:pointer; text-decoration:none;
  transition:background 180ms ease;
}
.btn-link:hover{ background:var(--accent-press); }
.btn-link.dark{ background:var(--n140); }
.btn-link.dark:hover{ background:#000; }
.btn-link.sm{ padding:10px 18px; font-size:13px; }
'''


# ============================================================================
# Slide builders
# ============================================================================

TOTAL = 58  # set after we count


def page_foot(n):
    return f'<div class="slide-foot"><div class="r">{n:02d} / {TOTAL:02d}</div></div>'


def slide_html(idx, content, *, divider=False, cover=False):
    cls = 'slide cover no-pad' if cover else ('slide divider-slide no-pad' if divider else 'slide')
    return f'''  <section class="{cls}" id="s{idx:02d}">
    <div class="signature">✦ @StewieY</div>
{content}
  </section>'''


def slide_layout_b(idx, *, kicker, kicker_label, h2, body_html, image_token, image_alt='', button_html=''):
    """Left text + right image. For narrow images (ratio < 1.6)."""
    head = f'''    <div class="slide-head">
      <div class="kicker"><span class="pill">{kicker}</span><span>{kicker_label}</span></div>
    </div>
'''
    layout = f'''    <div class="layout-b">
      <div class="text">
        <h2>{h2}</h2>
        {body_html}
        {('<div style="margin-top:24px">' + button_html + '</div>') if button_html else ''}
      </div>
      <div class="image-wrap">
        {img_slot(image_token, label=image_alt, extra_style='border-radius:8px;')}
      </div>
    </div>
'''
    return slide_html(idx, head + layout + page_foot(idx))


def slide_image_hero(idx, *, kicker, kicker_label, h2, sub_html='', image_token, button_html='', dense_head=False):
    """Full-bleed image with title above. For wide images (ratio >= 1.6)."""
    head_extra_style = ' style="margin-bottom:14px"' if dense_head else ''
    button_section = ''
    if button_html:
        button_section = f'<div style="margin-left:auto">{button_html}</div>'
    head = f'''    <div class="slide-head"{head_extra_style}>
      <div class="kicker"><span class="pill">{kicker}</span><span>{kicker_label}</span></div>
      {button_section}
    </div>
'''
    title_block = f'<h2 style="font-size:28px;margin-bottom:6px">{h2}</h2>'
    if sub_html:
        title_block += f'<p class="muted" style="font-size:14px;margin-bottom:14px">{sub_html}</p>'
    else:
        title_block = title_block.replace('margin-bottom:6px', 'margin-bottom:14px')
    body = title_block + img_slot(image_token, extra_style='flex:1;min-height:0;border-radius:8px')
    return slide_html(idx, head + body + page_foot(idx))


# ============================================================================
# Build slides
# ============================================================================

slides = []

# ---------- S01 Cover ----------
slides.append(slide_html(1, '''    <div class="grid-bg"></div>
    <div class="corner-mark"></div>
    <div class="corner-mark-bl"></div>
    <div class="cover-body">
      <div class="cover-tag">
        <span class="badge">KEYNOTE · 2026</span>
        <span>设计原型新工作流 · 内部分享</span>
      </div>
      <div>
        <h1>别画了，<br>让 <span class="accent">AI</span> 来。</h1>
        <div class="cover-sub">Claude Design &nbsp;<span style="color:rgba(255,255,255,.3)">×</span>&nbsp; GPT image 2 &nbsp;·&nbsp; 设计原型实战</div>
      </div>
      <div class="cover-foot">
        <div>
          <div style="font-size:18px;color:#fff;font-weight:500;margin-bottom:6px">斯图伊 · @StewieY</div>
          <div class="meta" style="color:rgba(255,255,255,.55)">体验设计专家 · 设计部 AIGC 研究负责人</div>
        </div>
        <div>
          <div class="num"><span style="color:#fff">01</span><span class="slash">/</span><span style="color:rgba(255,255,255,.4)">''' + f'{TOTAL:02d}' + '''</span></div>
        </div>
      </div>
    </div>''', cover=True))

# ---------- S02 Divider 三道判断题 ----------
slides.append(slide_html(2, '''    <div class="divider-num"><div class="big">00</div></div>
    <div class="divider-body">
      <div class="divider-en">Section 00 · Three Open Polls</div>
      <div class="divider-zh">开场互动：<br><span class="accent">三道判断题</span></div>
      <div class="divider-tagline">我认同 vs 我不认同。先看看你的直觉怎么走。</div>
    </div>
''' + page_foot(2), divider=True))

# ---------- S03–S05 Q1/Q2/Q3 ----------
questions = [
    ('Q1', 'AI 最大的价值，是当一个<span class="accent">高效的工具</span>——<br>帮你把文档写得更顺、把图画得更好、把资料查得更全。'),
    ('Q2', '那些用 AI 做设计比我做得好的人，<br>主要是 <span class="accent">Prompt 写得好</span>。'),
    ('Q3', '想做出一个像样的 AI 设计原型，<br>最关键的事情是<span class="accent">选对工具</span>，<span class="muted" style="font-size:32px;font-weight:400">工具选错了，事情就难做。</span>'),
]
for i, (qtag, qtext) in enumerate(questions, start=3):
    slides.append(slide_html(i, f'''    <div class="slide-head">
      <div class="kicker"><span class="pill accent">{qtag}</span><span>POLL · #{i-2} OF 3</span></div>
    </div>

    <div style="flex:1; display:flex; flex-direction:column; justify-content:center; max-width:1100px">
      <h2 style="font-size:42px; line-height:1.3; margin-bottom:32px">{qtext}</h2>
      <div class="lead muted">我认同 &nbsp;<span style="color:var(--n80)">vs</span>&nbsp; 我不认同？</div>
    </div>

''' + page_foot(i)))

# ---------- S06 过渡 ----------
slides.append(slide_html(6, '''    <div style="flex:1; display:flex; flex-direction:column; justify-content:center; max-width:1000px">
      <h1 style="font-size:54px; line-height:1.25; font-weight:500; letter-spacing:-.005em">
        今天要聊的，<br>
        不仅仅是<span class="muted">两个新工具</span>，<br>
        也是这两个工具背后<br>
        正在<span class="accent">发生的变化</span>。
      </h1>
    </div>

''' + page_foot(6)))

# ---------- S07 Divider 设计原型是什么 ----------
slides.append(slide_html(7, '''    <div class="divider-num"><div class="big">01</div></div>
    <div class="divider-body">
      <div class="divider-en">Section 01 · What is a Design Prototype</div>
      <div class="divider-zh">设计原型<br><span class="accent">是什么？</span></div>
    </div>
''' + page_foot(7), divider=True))

# ---------- S08 设计原型 = 需求文档可视化 + Lo-fi/Mid-fi/Hi-fi + 图 ----------
slides.append(slide_html(8, f'''    <div class="slide-head">
      <div class="kicker"><span class="pill">1.1</span></div>
    </div>

    <h2 style="font-size:32px; margin-bottom:18px;max-width:1050px">
      设计原型本质是<span class="accent">需求文档的可视化呈现</span>。
    </h2>
    <p style="font-size:15px; line-height:1.7; margin-bottom:24px;max-width:920px;color:var(--n140)">
      一般会分成三类：低保真 (Lo-fi)、中保真 (Mid-fi)、高保真 (Hi-fi)。前两者是<span class="strong">交互设计阶段</span>，高保真是 UI 视觉阶段。
    </p>

    <div style="display:grid; grid-template-columns:1.4fr 1fr; gap:28px; flex:1; align-content:start; min-height:0">
      <div style="display:flex; flex-direction:column; gap:10px;min-height:0">
        <div class="card" style="padding:14px 18px;border-color:var(--n40)">
          <div class="label" style="margin-bottom:4px">LO-FI · 低保真</div>
          <p style="font-size:13px;line-height:1.55;color:var(--n140)">纯黑白线框 + 占位 — 重结构、轻视觉</p>
        </div>
        <div class="card" style="padding:14px 18px;border:1px solid var(--accent)">
          <div class="label" style="margin-bottom:4px;color:var(--accent-press)">MID-FI · 中保真<span style="margin-left:6px;font-size:9px;background:var(--accent);color:#fff;padding:2px 6px;border-radius:2px">今天主讲</span></div>
          <p style="font-size:13px;line-height:1.55;color:var(--n140)">灰阶 + CTA 高亮色 — 能讨论、能跑流程</p>
        </div>
        <div class="card" style="padding:14px 18px;border-color:var(--n40)">
          <div class="label" style="margin-bottom:4px">HI-FI · 高保真</div>
          <p style="font-size:13px;line-height:1.55;color:var(--n140)">上线交付标准 — UI 视觉阶段</p>
        </div>
        <div class="card" style="padding:14px 18px;background:var(--n-bg);border-color:var(--n20);margin-top:4px">
          <p style="font-size:13px;line-height:1.65;color:var(--n140)">今天讲的是<span class="strong">前两者</span>——产品 demo 到交互稿阶段。这是大部分产设运前期最花时间的环节，也正是现在 AI 能解决得更好的部分。</p>
        </div>
      </div>

      {img_slot('Q1WYb78buosbV0x9atDcrkFLnob', label='设计原型类别', extra_style='border-radius:8px;min-height:0')}
    </div>

''' + page_foot(8)))

# ---------- S09 引言 过去能做到什么 ----------
slides.append(slide_html(9, '''    <div class="slide-head">
      <div class="kicker"><span class="pill">1.2</span></div>
    </div>

    <div style="flex:1; display:flex; flex-direction:column; justify-content:center; max-width:1000px">
      <div class="meta" style="margin-bottom:20px">SETUP · 同一个需求 — Airbnb 核心预订流程</div>
      <h1 style="font-size:60px; line-height:1.2; font-weight:500; letter-spacing:-.005em; margin-bottom:28px">
        过去，<br>
        AI 出设计原型<br>
        能做到<span class="accent">什么程度</span>呢？
      </h1>
      <div style="height:1px; background:var(--n40); width:120px; margin-bottom:20px"></div>
      <div style="display:flex;gap:8px;flex-wrap:wrap">
        <span class="tag">Seedream 5</span>
        <span class="tag">GPT image 1.5</span>
        <span class="tag">Nano Banana Pro</span>
        <span class="tag">Google Stitch</span>
      </div>
    </div>

''' + page_foot(9)))

# ---------- S10–S13 4 张猜猜 ----------
guess_tokens = [
    ('UIzubGKvuoLBqkxZ8YVcC18gnNc', '01'),
    ('VbMTbdlWxoQdX5xKkOyc3eLGn6b', '02'),
    ('CgeEbpwLsoHkCaxI6Y7c0jfjnNe', '03'),
    ('LM15bH7FQo5pZexV7Ydc8AcTnRh', '04'),
]
for i, (tk, n) in enumerate(guess_tokens, start=10):
    slides.append(slide_html(i, f'''    <div class="slide-head">
      <div class="kicker"><span class="pill">1.2</span><span>GUESS WHICH MODEL · {n}</span></div>
    </div>

    <h2 style="font-size:24px; margin-bottom:6px">猜猜是 <span class="accent">Seedream 5 / GPT image 1.5 / Nano Banana Pro / Google Stitch</span> 中的哪个生成的？</h2>
    <p class="muted" style="margin-bottom:14px;font-size:13px">同一个需求 · Airbnb 核心预订流程 · 上一代图像模型</p>

    {img_slot(tk, label=f'对比图 {n}', extra_style='flex:1;min-height:0;border-radius:8px')}

''' + page_foot(i)))

# ---------- S14 那么，现在呢？ ----------
slides.append(slide_html(14, '''    <div style="flex:1; display:flex; flex-direction:column; justify-content:center; max-width:1000px">
      <div class="meta" style="margin-bottom:20px">— 那么 —</div>
      <h1 style="font-size:120px; line-height:1.05; font-weight:600; letter-spacing:-.02em">
        现在<span class="accent">呢？</span>
      </h1>
    </div>

''' + page_foot(14)))

# ---------- S15 现在 hero ----------
slides.append(slide_image_hero(
    15,
    kicker='1.3', kicker_label='NOW · GPT IMAGE 2',
    h2='现在 · GPT image 2',
    image_token='UcztbHrPzoDZb3xKskjcF788n2L',
))

# ---------- S16 生成核心链路 + btn ----------
slides.append(slide_image_hero(
    16,
    kicker='1.3', kicker_label='WIREFRAME FLOW · DEMO',
    h2='生成核心链路原型',
    image_token='LwwIbP05YoYsKSx7iltc6Totnlc',
    button_html='<a href="file:///path/to/your-demo.html" target="_blank" class="btn-link sm">看 Demo →</a>',
    dense_head=True,
))

# ---------- S17 可交互原型 + btn ----------
slides.append(slide_image_hero(
    17,
    kicker='1.3', kicker_label='INTERACTIVE PROTOTYPE · DEMO',
    h2='生成可交互原型',
    image_token='KO2DbZiWRoiRrUxaiYdcQGgKn8b',
    button_html='<a href="file:///path/to/your-demo.html" target="_blank" class="btn-link sm">看 Demo →</a>',
    dense_head=True,
))

# ---------- S18 多方案动效 + btn ----------
slides.append(slide_image_hero(
    18,
    kicker='1.3', kicker_label='MOTION VARIANTS · DEMO',
    h2='多方案动效对比',
    image_token='Hu51byWd1oqjw2xHvzicn9O9nBe',
    button_html='<a href="file:///path/to/your-demo.html" target="_blank" class="btn-link sm">看 Demo →</a>',
    dense_head=True,
))

# ---------- S19 大人时代变了 ----------
slides.append(slide_html(19, '''    <div style="flex:1; display:flex; flex-direction:column; justify-content:center; align-items:center; text-align:center">
      <h1 style="font-size:140px; line-height:1.05; font-weight:600; letter-spacing:-.02em">
        大人，<br><span class="accent">时代变了。</span>
      </h1>
    </div>

''' + page_foot(19)))

# ---------- S20 本节课目标 ----------
slides.append(slide_html(20, '''    <div class="slide-head">
      <div class="kicker"><span class="pill">1.4</span><span>SESSION GOALS</span></div>
    </div>
    <h2 style="margin-bottom:36px">本节课目标</h2>

    <div class="grid-3" style="flex:1; align-content:start">
      <div class="card">
        <div class="num-hero" style="font-size:64px; color:var(--n140); line-height:1; margin-bottom:18px">01</div>
        <div style="height:1px;background:var(--n40);margin-bottom:14px"></div>
        <h4 style="margin-bottom:10px">了解两个 AI 工具</h4>
        <p class="muted" style="font-size:14px;line-height:1.65">了解 Claude Design / GPT image 2 的特点；如何从 PRD 走到 Wireframe Flow。</p>
      </div>
      <div class="card">
        <div class="num-hero" style="font-size:64px; color:var(--n140); line-height:1; margin-bottom:18px">02</div>
        <div style="height:1px;background:var(--n40);margin-bottom:14px"></div>
        <h4 style="margin-bottom:10px">省时间 · 出方案</h4>
        <p class="muted" style="font-size:14px;line-height:1.65">通过 AI 工具的使用，节省内部沟通汇报的时间，产出更好的方案。</p>
      </div>
      <div class="card">
        <div class="num-hero" style="font-size:64px; color:var(--n140); line-height:1; margin-bottom:18px">03</div>
        <div style="height:1px;background:var(--accent);margin-bottom:14px;width:32px"></div>
        <h4 style="margin-bottom:10px">人 ↔ Agent 协作</h4>
        <p class="muted" style="font-size:14px;line-height:1.65">对人与 AI Agent 协作有更深入的认知迭代。</p>
      </div>
    </div>

''' + page_foot(20)))

# ---------- S21 说在开头 ----------
slides.append(slide_html(21, f'''    <div class="slide-head">
      <div class="kicker"><span class="pill">1.5</span><span>DISCLAIMER</span></div>
    </div>
    <h2 style="margin-bottom:32px">说在开头</h2>

    <div class="grid-2" style="flex:1; gap:32px; align-content:start">
      <div>
        <div class="card" style="background:var(--n140); color:#fff; border-color:var(--n140); padding:28px 26px;margin-bottom:14px">
          <div class="label" style="margin-bottom:14px;color:rgba(255,255,255,.55)">这节课的所有结论都不重要</div>
          <ul style="list-style:none;padding:0;font-size:14px;line-height:1.8;color:rgba(255,255,255,.85)">
            <li style="padding:6px 0;border-bottom:1px solid rgba(255,255,255,.12)">所有的<span class="strong" style="color:#fff">图</span>不重要</li>
            <li style="padding:6px 0">所有的<span class="strong" style="color:#fff">工具</span>不重要</li>
          </ul>
          <p style="font-size:13px;color:rgba(255,255,255,.55);margin-top:12px;line-height:1.6">AI 迭代很快，所有变量都在不断变化。</p>
        </div>

        <div class="card accent-bg" style="background:var(--accent-soft); border-color:var(--accent-soft); padding:24px 26px">
          <div class="label" style="margin-bottom:12px;color:var(--accent-press)">长期重要的</div>
          <ul style="list-style:none;padding:0;font-size:14px;line-height:1.85">
            <li style="padding:5px 0;border-bottom:1px solid rgba(1,194,195,.2)">打好<span class="strong">专业基本功</span>和总结经验</li>
            <li style="padding:5px 0">学习<span class="strong">与 AI 的协作方式</span></li>
          </ul>
        </div>
      </div>

      {img_slot('B7PabLurooFMWOxNPM7ctnF7nkb', label='说在开头配图', extra_style='border-radius:8px;min-height:380px')}
    </div>

''' + page_foot(21)))

# ---------- S22 Divider 一、两位新王 ----------
slides.append(slide_html(22, '''    <div class="divider-num"><div class="big">02</div></div>
    <div class="divider-body">
      <div class="divider-en">Section 02 · Two New Kings</div>
      <div class="divider-zh">两位<span class="accent">新王</span>来了</div>
      <div class="divider-tagline">2024 → 2026 — 图像模型一路狂奔，UX/UI 一直不温不火。直到上个月：<span class="strong">Claude Design</span> 与 <span class="strong">GPT image 2</span> 前后脚发布。</div>
    </div>
''' + page_foot(22), divider=True))

# ---------- S23 时间线 ----------
slides.append(slide_html(23, '''    <div class="slide-head">
      <div class="kicker"><span class="pill">2.1</span><span>TIMELINE · WHY NOW</span></div>
    </div>
    <h2 style="margin-bottom:8px">两年时间线</h2>
    <p class="muted" style="margin-bottom:32px">图像模型快、视频模型快，UX/UI 一直在等一个能用的工具——直到今年。</p>

    <div class="timeline">
      <div class="timeline-row">
        <div class="tl-item"><div class="date">2024<span style="font-size:18px;color:var(--n100)">.04</span></div><div class="name">GPT-4o</div><div class="desc">图像模型进入新阶段</div></div>
        <div class="tl-item"><div class="date">2025<span style="font-size:18px;color:var(--n100)">.06</span></div><div class="name">Nano Banana</div><div class="desc">图像能力进化</div></div>
        <div class="tl-item"><div class="date">2025<span style="font-size:18px;color:var(--n100)">.10</span></div><div class="name">Seedance 2.0</div><div class="desc">视频侧推进</div></div>
        <div class="tl-item"><div class="date">2026<span style="font-size:18px;color:var(--n100)">.02</span></div><div class="name">Figma Make · Stitch</div><div class="desc">能用，但费劲</div></div>
        <div class="tl-item hi"><div class="date">2026<span style="font-size:18px;color:var(--accent)">.04</span></div><div class="name accent" style="color:var(--accent-press)">Claude Design + GPT image 2</div><div class="desc accent" style="color:var(--accent-press); font-weight:500">前后脚发布 · 拐点出现</div></div>
      </div>
    </div>

''' + page_foot(23)))

# ---------- S24 两个点很重要 ----------
slides.append(slide_html(24, '''    <div class="slide-head">
      <div class="kicker"><span class="pill">2.2</span><span>WHY THIS WAVE MATTERS</span></div>
    </div>
    <h2 style="margin-bottom:8px">两个点很重要</h2>
    <p class="muted" style="margin-bottom:36px; font-size:16px">不只是出图变好看，是模型能力跨过了两条线。</p>

    <div class="grid-2" style="gap:32px; flex:1; align-content:start">
      <div class="card" style="padding:32px; border-top:3px solid var(--accent)">
        <div class="num-hero" style="font-size:64px; color:var(--accent-press); line-height:1; margin-bottom:14px">01</div>
        <h3 style="font-size:24px; line-height:1.35; margin-bottom:14px">模型足够<span class="accent">聪明</span>了</h3>
        <p style="font-size:15px; line-height:1.65;color:var(--n140)">在理解需求的基础上，可以做<span class="strong">更专业的推理和分析</span>了。</p>
        <div style="margin-top:18px; display:flex; gap:8px">
          <span class="tag accent">Opus 4.7</span>
          <span class="tag accent">GPT-5.5</span>
        </div>
      </div>
      <div class="card" style="padding:32px; border-top:3px solid var(--accent)">
        <div class="num-hero" style="font-size:64px; color:var(--accent-press); line-height:1; margin-bottom:14px">02</div>
        <h3 style="font-size:24px; line-height:1.35; margin-bottom:14px"><span class="accent">中文字符</span>和<span class="accent">排版</span>大幅优化</h3>
        <p style="font-size:15px; line-height:1.65;color:var(--n140)">模型可以更好地做<span class="strong">界面设计</span>了。</p>
      </div>
    </div>

''' + page_foot(24)))

# ---------- S25 流程要变 + 图 ----------
slides.append(slide_image_hero(
    25,
    kicker='2.3', kicker_label='WORKFLOW SHIFT',
    h2='设计师的<span class="accent">上下游沟通流程</span>要变了',
    sub_html='以体验设计师为例，AI 介入之后，从需求评审、设计产出到研发验收，<span class="strong">这三个环节都会发生变化</span>。',
    image_token='YK1fbmCuqoF5ZvxNRXec50vznhc',
))

# ---------- S26 工具边界扩展 ----------
slides.append(slide_layout_b(
    26,
    kicker='2.4', kicker_label='TOOLING BOUNDARY EXPANDS',
    h2='设计的<span class="accent">工具边界</span>在扩展',
    body_html=(
        '<p>原本面向 GUI 的设计工作，会逐步转向 <span class="strong">GUI + CLI</span> 的组合。</p>'
        '<p style="margin-top:14px">Figma 和 Photoshop 的使用时间会越来越少，<span class="strong">Claude Code、CodeX 等</span>会越来越多。</p>'
        '<p style="margin-top:14px">项目前期的大部分工作，会逐步演变成用<span class="strong">自然语言配合 Agent</span>在终端工具里完成。</p>'
    ),
    image_token='B4xxbMN6PopaS5xjpfCcP65enYg',
))

# ---------- S27 Divider 二、对比 ----------
slides.append(slide_html(27, '''    <div class="divider-num"><div class="big">03</div></div>
    <div class="divider-body">
      <div class="divider-en">Section 03 · Two Routes</div>
      <div class="divider-zh">Claude Design × <span class="accent">GPT image 2</span><br>的两种路线</div>
      <div class="divider-tagline">业务侧用 GPT 快速出原型 · 设计侧和有条件的同学用 Claude Code + Skill · 偶尔用 Claude Design 换换思路。</div>
    </div>
''' + page_foot(27), divider=True))

# ---------- S28 先说结论 ----------
slides.append(slide_html(28, '''    <div class="slide-head">
      <div class="kicker"><span class="pill">3.1</span><span>VERDICT FIRST</span></div>
    </div>
    <h2 style="margin-bottom:36px">先说结论</h2>

    <div class="grid-2" style="gap:32px; flex:1; align-content:start">
      <div class="card" style="padding:32px; border-top:3px solid var(--dewu-red)">
        <div class="label" style="margin-bottom:14px"><span class="dot" style="background:var(--dewu-red)"></span>业务侧</div>
        <h3 style="font-size:28px; line-height:1.3; margin-bottom:14px">用 <span class="red">GPT image 2</span><br>快速出原型</h3>
      </div>
      <div class="card" style="padding:32px; border-top:3px solid var(--accent)">
        <div class="label" style="margin-bottom:14px"><span class="dot"></span>设计侧 · 有条件的同学</div>
        <h3 style="font-size:28px; line-height:1.3; margin-bottom:14px"><span class="accent">Claude Code + Skill</span><br>偶尔 Claude Design</h3>
      </div>
    </div>

''' + page_foot(28)))

# ---------- S29 两条路线 ----------
slides.append(slide_html(29, '''    <div class="slide-head">
      <div class="kicker"><span class="pill">3.2</span><span>TWO ROUTES</span></div>
    </div>
    <h2 style="margin-bottom:32px">两条路线</h2>

    <div class="grid-2" style="gap:24px; flex:1; align-content:start">
      <div class="card" style="padding:28px; border-top:3px solid var(--dewu-red)">
        <div class="meta" style="margin-bottom:8px;color:var(--dewu-red)">ROUTE 01 · 两段式</div>
        <h4 style="font-size:22px; margin-bottom:14px">GPT Image 2 + CodeX</h4>
        <p style="font-size:14px;line-height:1.7">门槛非常低、出图快，可通过 API 在各种工具灵活使用。适合前期脑暴，产出 PNG 静态图。后期可通过 CodeX 转译成 HTML，<span class="muted">但会有一定折损</span>。</p>
      </div>
      <div class="card" style="padding:28px; border-top:3px solid var(--accent)">
        <div class="meta" style="margin-bottom:8px;color:var(--accent-press)">ROUTE 02 · 一段式</div>
        <h4 style="font-size:22px; margin-bottom:14px">Claude Design (或 Skill) + Claude Code</h4>
        <p style="font-size:14px;line-height:1.7">可加 Skill 和 Design System，产出可交互 HTML。适合<span class="strong">多页面原型和中期迭代</span>。还能和 Figma MCP 双向传数据。</p>
      </div>
    </div>

''' + page_foot(29)))

# ---------- S30 决策表 ----------
slides.append(slide_html(30, '''    <div class="slide-head">
      <div class="kicker"><span class="pill">3.3</span><span>DECISION TABLE</span></div>
    </div>
    <h2 style="margin-bottom:32px">怎么挑</h2>

    <table class="dewu-table">
      <thead><tr><th>你的目标</th><th>走哪条</th></tr></thead>
      <tbody>
        <tr><td>前期脑暴、方向发散、临时要一张汇报封面图</td><td><span class="tag red">GPT 路线，快</span></td></tr>
        <tr><td>零基础非设计同事，只想先出个图看看</td><td><span class="tag red">GPT 路线，说清楚要什么就行</span></td></tr>
        <tr><td>多页交互流程，想要能点击跑通的 Demo</td><td><span class="tag accent">Claude 路线，一段式</span></td></tr>
        <tr><td>团队已经有 Skill 和规范沉淀</td><td><span class="tag accent">Claude 路线，直接复用</span></td></tr>
      </tbody>
    </table>

''' + page_foot(30)))

# ---------- S31 现实问题 ----------
slides.append(slide_html(31, '''    <div class="slide-head">
      <div class="kicker"><span class="pill">3.4</span><span>REALITY CHECK</span></div>
    </div>
    <h2 style="margin-bottom:32px">现实问题</h2>

    <div class="grid-2" style="gap:24px; margin-bottom:24px">
      <div class="card" style="border-top:3px solid var(--dewu-red); padding:22px 24px">
        <div class="label"><span class="dot" style="background:var(--dewu-red)"></span>GPT</div>
        <h4>更便宜 · 更稳定 · API 开放</h4>
        <p class="muted" style="font-size:14px; margin-top:6px">大规模用没压力——<span class="strong">但精细度不行</span>。</p>
      </div>
      <div class="card" style="border-top:3px solid var(--accent); padding:22px 24px">
        <div class="label"><span class="dot"></span>CLAUDE DESIGN</div>
        <h4>又贵 · 又容易被封号</h4>
        <p class="muted" style="font-size:14px; margin-top:6px">额度消耗很快，顶配账号跑五六个复杂任务也就用完了。</p>
      </div>
    </div>

    <div class="card accent-bg" style="background:var(--accent-soft); border-color:var(--accent-soft); padding:22px 24px; margin-bottom:24px">
      <p style="font-size:15px; line-height:1.65">
        Claude Design 的本质，还是 <span class="strong">Claude Code + Opus 4.7</span> 的模型能力。
        使用 <span class="accent strong">Claude Code + Skill 完全能达到一样的能力</span>。别神化它。
      </p>
    </div>

    <div class="card" style="background:var(--n140); color:#fff; border-color:var(--n140); padding:22px 26px">
      <h3 style="font-size:18px; line-height:1.5; color:#fff">
        真正重要的只有两件事——
        <span style="color:var(--accent-bright)">模型</span><span style="color:rgba(255,255,255,.5);margin:0 8px">·</span><span style="color:var(--accent-bright)">Skill</span>
      </h3>
      <p style="font-size:13px;color:rgba(255,255,255,.7);margin-top:6px;line-height:1.65">模型决定 AI 的上限；Skill / 你的经验，决定你和 AI 如何更好的协同。</p>
    </div>

''' + page_foot(31)))

# ---------- S32 案例 PRD ----------
slides.append(slide_image_hero(
    32,
    kicker='3.5', kicker_label='CASE · WISH NOTES PRD',
    h2='案例：《<span class="accent">心愿便利贴</span>》',
    sub_html='让 AI 搓的 PRD：把收藏夹里种草已久的商品做成心愿单，用便利贴形式分享。产品目标：<span class="strong">收藏夹回流率</span>。',
    image_token='UGrhb8bRCoqzroxGnhkclDlEnyb',
))

# ---------- S33 需求合理性 + Emmmmm ----------
slides.append(slide_html(33, f'''    <div class="slide-head">
      <div class="kicker"><span class="pill">3.6</span><span>AI · NEEDS REVIEW</span></div>
    </div>
    <h2 style="margin-bottom:18px">让 AI 老师<span class="accent">分析需求合理性</span></h2>

    <div class="grid-2" style="gap:28px; flex:1; align-content:start">
      {img_slot('O6yabMl3KoEutvx7lRwcWokXnVh', label='AI 分析需求', extra_style='min-height:0;border-radius:8px')}

      <div>
        <div class="card" style="padding:32px 28px; background:var(--n140); color:#fff; border-color:var(--n140); margin-bottom:14px">
          <h2 style="font-size:64px; font-weight:600; line-height:1; color:var(--accent-bright); letter-spacing:-.02em">Emmmmm<span style="color:rgba(255,255,255,.5)">...</span></h2>
        </div>
        <div class="card" style="padding:18px 22px; background:var(--n-bg); border-color:var(--n20)">
          <p style="font-size:14px;line-height:1.7;color:var(--n140)">我们先<span class="strong">假装这个需求是合理的</span>，开始搓设计原型——<span class="strong">全程不用 Figma</span>。</p>
        </div>
      </div>
    </div>

''' + page_foot(33)))

# ---------- S34 Divider 三、GPT ----------
slides.append(slide_html(34, '''    <div class="divider-num"><div class="big">04</div></div>
    <div class="divider-body">
      <div class="divider-en">Section 04 · Prototype with GPT image 2</div>
      <div class="divider-zh">用 <span class="accent">GPT image 2</span><br>做原型</div>
      <div class="divider-tagline">业务前期脑暴、方案风格探索、临时要一张汇报封面图——业务侧和小白优先选择这条路线。</div>
    </div>
''' + page_foot(34), divider=True))

# ---------- S35 Prompt 参考 ----------
slides.append(slide_html(35, f'''    <div class="slide-head">
      <div class="kicker"><span class="pill">4.1</span><span>PROMPT REFERENCE</span></div>
    </div>
    <h2 style="margin-bottom:24px">Prompt 参考</h2>

<pre class="code" style="font-size:14px; padding:24px 28px; line-height:1.85; border-left:4px solid var(--accent); margin-bottom:20px">
<span class="c">// 一句话写清楚意图就够了</span>
根据需求文档内容，生成<span class="v">得物 app</span>的产品功能流程设计链路图，
从<span class="s">左到右</span>排列多个页面，<span class="s">中保真原型</span>，
<span class="v">iPhone 15 Pro 尺寸</span>，<span class="v">iOS 26 规范</span>，
符合<span class="v">得物 app 设计规范</span>。
设计稿<span class="s">排版规整</span>，带有<span class="s">简要交互标注</span>，<span class="s">不要手机边框</span>。
</pre>

    <div class="grid-3" style="gap:14px;align-content:start">
      <div class="card tinted" style="padding:14px 16px"><p style="font-size:13px;line-height:1.6"><span class="strong">提示词模板仅作参考。</span><br><span class="muted">模型已经足够聪明，PE 时代过去了。</span></p></div>
      <div class="card tinted" style="padding:14px 16px"><p style="font-size:13px;line-height:1.6"><span class="strong">实测 5–6 个页面较好。</span><br><span class="muted">超过会挤、像素密度不够。</span></p></div>
      <div class="card tinted" style="padding:14px 16px"><p style="font-size:13px;line-height:1.6"><span class="strong">本质是 PNG，像素密度有限。</span><br><span class="muted">要聚焦核心链路。</span></p></div>
    </div>

''' + page_foot(35)))

# ---------- S36 先得到 PNG，调试几轮 ----------
slides.append(slide_image_hero(
    36,
    kicker='4.2', kicker_label='STEP A · PNG OUTPUT',
    h2='先得到 PNG 图片，调试几轮',
    image_token='Kb26bTYzHoeSorxnmzhcTm8onNc',
))

# ---------- S37 NEW: 再放到 CodeX 里生成 HTML ----------
slides.append(slide_image_hero(
    37,
    kicker='4.2', kicker_label='STEP B · CODEX → HTML',
    h2='再放到 <span class="accent">CodeX</span> 里生成 HTML 格式的设计原型',
    image_token='GTx7bBCksonbufx7WgCcj30AnNg',
))

# ---------- S38 其他效果 1 (LAYOUT B) ----------
slides.append(slide_layout_b(
    38,
    kicker='4.3', kicker_label='OTHER EXAMPLES · 01',
    h2='其他效果展示 · 01',
    body_html='<p class="muted">同一套 prompt 模板，不同需求场景下能跑出什么。</p>',
    image_token='VpybbEW5PoZbU3x03jgcCSnVn2g',
))

# ---------- S39 其他效果 2 (LAYOUT B) ----------
slides.append(slide_layout_b(
    39,
    kicker='4.3', kicker_label='OTHER EXAMPLES · 02',
    h2='其他效果展示 · 02',
    body_html='<p class="muted">业务前期脑暴 / 方案风格探索 / 临时汇报封面图，都跑得动。</p>',
    image_token='DHAfbU4eGoJSEbxNGa3crHRVnoc',
))

# ---------- S40 API 灵活使用 (3-grid) ----------
slides.append(slide_html(40, f'''    <div class="slide-head">
      <div class="kicker"><span class="pill">4.4</span><span>API · USE EVERYWHERE</span></div>
    </div>
    <h2 style="margin-bottom:6px">GPT 路线的好处</h2>
    <p class="muted" style="font-size:15px;margin-bottom:24px">可以接入 Image 2 的 API，<span class="strong">在各种工具中灵活使用</span>。</p>

    <div class="grid-3" style="flex:1; gap:18px; align-content:start;min-height:0">
      {img_slot('OZWpbYuZfoSQ5IxiaKFccbqtnQg', extra_style='min-height:380px;border-radius:6px')}
      {img_slot('EcdvbBDoSoJ7n4xuxpgcu73Znuh', extra_style='min-height:380px;border-radius:6px')}
      {img_slot('JUiXbkx7koMdsSxhRRxcQVrRnYc', extra_style='min-height:380px;border-radius:6px')}
    </div>

''' + page_foot(40)))

# ---------- S41 龙虾 (LAYOUT B) ----------
slides.append(slide_layout_b(
    41,
    kicker='4.5', kicker_label="OFFTOPIC · DON'T WORSHIP LOBSTER",
    h2='顺便吐槽：<span class="accent">不要太迷信龙虾</span>',
    body_html='<p>稳定生产力工具，还是靠 <span class="strong">Claude Code</span>。</p>',
    image_token='MJ5Pb3Z12oDH2vxak5hcSxbAnDb',
))

# ---------- S42 Divider 四、Claude ----------
slides.append(slide_html(42, '''    <div class="divider-num"><div class="big">05</div></div>
    <div class="divider-body">
      <div class="divider-en">Section 05 · Prototype with Claude Design / Code</div>
      <div class="divider-zh">用 <span class="accent">Claude Design / Code</span><br>做原型</div>
      <div class="divider-tagline">多页交互流程、需要可点击的 Demo、要做几套方案对比——设计师优先选这条路线。Design 本质上是系统提示词 + 前端工具的集合，加上目前额度非常少，<span class="strong">Claude Code + Skill 是更稳定的主要生产力</span>。</div>
    </div>
''' + page_foot(42), divider=True))

# ---------- S43 选保真程度 (LAYOUT B) ----------
slides.append(slide_layout_b(
    43,
    kicker='5.1', kicker_label='STEP 01 · CHOOSE FIDELITY',
    h2='选择保真程度',
    body_html=(
        '<p>这里可以维护 App 的 <span class="strong">design system</span>。</p>'
        '<p style="margin-top:14px">在提示词里喂一个初版的 <span class="strong">design.md</span>。</p>'
    ),
    image_token='PsfSbKFu9owhzVxXix8c5e28nAe',
))

# ---------- S44 把 PRD 喂进去 (LAYOUT B) ----------
slides.append(slide_layout_b(
    44,
    kicker='5.2', kicker_label='STEP 02 · FEED PRD',
    h2='把 PRD 喂进去',
    body_html='<p>会问你<span class="strong">一系列问题</span>——把信息补齐，再开始生成。</p>',
    image_token='LBktbMlFFoR3Q0x2fTZcBqhfnIs',
))

# ---------- S45 Claude 工作中 (grid-2) ----------
slides.append(slide_html(45, f'''    <div class="slide-head">
      <div class="kicker"><span class="pill">5.3</span><span>STEP 03 · CLAUDE AT WORK</span></div>
    </div>
    <h2 style="margin-bottom:6px">Claude 开始工作</h2>
    <p class="muted" style="margin-bottom:18px;font-size:14px">大量 token 开始燃烧 🔥</p>

    <div class="grid-2" style="flex:1; gap:14px; align-content:start;min-height:0">
      {img_slot('UJBbbcZQVobh3LxmnSrcpJ9dn2f', extra_style='min-height:0;border-radius:8px')}
      {img_slot('OVKwb8dWEodIg1xFfRvcgtGtnIb', extra_style='min-height:0;border-radius:8px')}
    </div>

''' + page_foot(45)))

# ---------- S46 得物规范 (LAYOUT B) ----------
slides.append(slide_layout_b(
    46,
    kicker='5.4', kicker_label='STEP 04 · DEWU DS APPLIED',
    h2='原型中带有<span class="accent">一部分得物 App 的规范</span>',
    body_html='<p>挂了 design.md 之后，AI 出图自带克制的层级、间距、字号。</p>',
    image_token='Bfs5bnGYMotr0ZxUzDRczgyunuO',
))

# ---------- S47 右侧编辑文案、边距 (LAYOUT B) ----------
slides.append(slide_layout_b(
    47,
    kicker='5.5', kicker_label='STEP 05 · EDIT IN PLACE',
    h2='右侧可以<span class="accent">编辑文案、边距</span>等',
    body_html='<p>选中元素 → 直接改文案、调间距、换字号——不用切回 Figma。</p>',
    image_token='WYc9bcEf3omA8Rx2ilEcwPGenah',
))

# ---------- S48 最终调试效果 + btn + 新图 W7d2b ----------
slides.append(slide_image_hero(
    48,
    kicker='5.6', kicker_label='FINAL · INTERACTIVE PROTOTYPE',
    h2='最终调试后的效果 + <span class="accent">可交互原型</span>',
    image_token='W7d2bWyRuo6votxbsGucJSldnQb',
    button_html='<a href="file:///path/to/your-demo.html" target="_blank" class="btn-link sm">看 Demo →</a>',
    dense_head=True,
))

# ---------- S49 NEW: Claude design 不用 DS 效果 (full-bleed, 2.07:1) ----------
slides.append(slide_image_hero(
    49,
    kicker='5.7', kicker_label='WITHOUT DS · CLAUDE DESIGN',
    h2='不用设计规范的效果 — <span class="accent">Claude Design</span>',
    sub_html='还是<span class="strong">有一定审美的</span>。',
    image_token='B3wsb1txgornsMxfshOcMv8Znve',
))

# ---------- S50 NEW: Claude code AI 味 (full-bleed, 2.01:1) ----------
slides.append(slide_image_hero(
    50,
    kicker='5.7', kicker_label='WITHOUT DS · CLAUDE CODE',
    h2='不用设计规范的效果 — <span class="accent">Claude Code</span>',
    sub_html='有<span class="strong">扑面而来的 AI 味儿</span>。',
    image_token='IeG8bvV7PoTD2gxNubXctUDLnyg',
))

# ---------- S51 NEW: Claude code + skill + 审美 (full-bleed, 1.85:1) ----------
slides.append(slide_image_hero(
    51,
    kicker='5.7', kicker_label='WITH SKILL · CLAUDE CODE',
    h2='但 Claude Code + 合适的 <span class="accent">Skill</span>，搭配<span class="accent">审美</span>',
    sub_html='也是可以做很好的。<span class="muted">— Skill 是经验沉淀，审美是品味。两者配齐，才出活。</span>',
    image_token='FMVYbmYV0o3X7VxvOLUcRDObnBh',
))

# ---------- S52 一些高阶技巧 · Figma MCP (grid-2) ----------
slides.append(slide_html(52, f'''    <div class="slide-head">
      <div class="kicker"><span class="pill">5.8</span><span>ADVANCED · FIGMA MCP</span></div>
    </div>
    <h2 style="margin-bottom:6px">一些高阶技巧</h2>
    <p class="muted" style="margin-bottom:18px;font-size:14px">通过 <span class="strong">Claude Code + Figma MCP</span>，添加对应页面的 page link，可以<span class="accent strong">修正 Claude 产出的设计原型</span>。</p>

    <div class="grid-2" style="flex:1; gap:14px; align-content:start;min-height:0">
      {img_slot('DGqAbYjIgoeyToxfb6Ac3f7gnvd', extra_style='min-height:0;border-radius:8px')}
      {img_slot('Hv06bheuGo7KCRxwk8wckWbTn3e', extra_style='min-height:0;border-radius:8px')}
    </div>

''' + page_foot(52)))

# ---------- S53 NEW: 高度定制化 + 大屏适配 btn + 图 ----------
slides.append(slide_image_hero(
    53,
    kicker='5.9', kicker_label='ADVANCED · FULLY CUSTOMIZABLE',
    h2='设计原型可以<span class="accent">高度定制化</span>',
    sub_html='增加标注 / 多方案 / 配色 / 动效等，都可以现写。',
    image_token='JVkQb7kJzoAhyaxXrTjc1DfOn5c',
    button_html='<a href="file:///path/to/your-demo.html" target="_blank" class="btn-link sm">看大屏适配案例 →</a>',
    dense_head=True,
))

# ---------- S54 NEW: 用得好，又何止是设计原型呢 (single quote) ----------
slides.append(slide_html(54, '''    <div style="flex:1; display:flex; flex-direction:column; justify-content:center; max-width:1100px">
      <div class="meta" style="margin-bottom:24px">— 一句话 —</div>
      <h1 style="font-size:72px; line-height:1.2; font-weight:600; letter-spacing:-.01em">
        用得好，<br>
        又何止是<span class="accent">设计原型</span>呢？
      </h1>
    </div>

''' + page_foot(54)))

# ---------- S55 Divider 五、AI 时代 DS ----------
slides.append(slide_html(55, '''    <div class="divider-num"><div class="big">06</div></div>
    <div class="divider-body">
      <div class="divider-en">Section 06 · DS in the AI Era</div>
      <div class="divider-zh">AI 时代的<br><span class="accent">Design System 和设计</span></div>
    </div>
''' + page_foot(55), divider=True))

# ---------- S56 6 个观点 (with revised obs 03) ----------
slides.append(slide_html(56, '''    <div class="slide-head">
      <div class="kicker"><span class="pill">6.1</span><span>SIX OBSERVATIONS</span></div>
    </div>
    <h2 style="margin-bottom:32px">六点观察</h2>

    <div style="flex:1;display:grid;grid-template-columns:1fr 1fr;gap:14px;align-content:start;min-height:0">
      <div class="card" style="padding:18px 22px"><div class="label" style="margin-bottom:6px"><span class="dot"></span>OBS 01</div><p style="font-size:14px;line-height:1.65;color:var(--n140)">AI 不只是<span class="muted">代笔工具</span>，更应该是 <span class="accent strong">共创伙伴</span>。</p></div>
      <div class="card" style="padding:18px 22px"><div class="label" style="margin-bottom:6px"><span class="dot"></span>OBS 02</div><p style="font-size:14px;line-height:1.65;color:var(--n140)">每个设计师都应该有自己顺手的 <span class="accent strong">Agent</span>，并具备调试 <span class="accent strong">Skill</span> 的能力。</p></div>
      <div class="card" style="padding:18px 22px"><div class="label" style="margin-bottom:6px"><span class="dot"></span>OBS 03</div><p style="font-size:14px;line-height:1.65;color:var(--n140)">很多东西，包括 <span class="strong">Design System</span>，应该<span class="strong">从面向人类，转为面向 Agent 的设计</span>。</p></div>
      <div class="card" style="padding:18px 22px;background:var(--n140);color:#fff;border-color:var(--n140)"><div class="label" style="margin-bottom:6px;color:rgba(255,255,255,.55)"><span class="dot" style="background:var(--accent)"></span>OBS 04</div><p style="font-size:14px;line-height:1.65;color:#fff"><span style="color:var(--accent-bright)">模型</span>是大脑，<span style="color:var(--accent-bright)">Skill</span> 是经验，<span style="color:var(--accent-bright)">Agent</span> 是身体，<span style="color:rgba(255,255,255,.7)">终端工具</span>是皮肤。</p></div>
      <div class="card" style="padding:18px 22px"><div class="label" style="margin-bottom:6px"><span class="dot"></span>OBS 05</div><p style="font-size:14px;line-height:1.65;color:var(--n140)">先想清楚<span class="strong">流程</span>，再开工。</p></div>
      <div class="card" style="padding:18px 22px;background:var(--accent-soft);border-color:var(--accent-soft)"><div class="label" style="margin-bottom:6px;color:var(--accent-press)"><span class="dot"></span>OBS 06</div><p style="font-size:14px;line-height:1.65;color:var(--n140)">AI 的加入应该让我们<span class="strong">回归本质和基本功</span>，而非反之。</p></div>
    </div>

''' + page_foot(56)))

# ---------- S57 别画了 让 AI 来 (cover style) ----------
slides.append(slide_html(57, '''    <div class="grid-bg"></div>
    <div class="corner-mark"></div>
    <div class="corner-mark-bl"></div>
    <div class="cover-body" style="justify-content:center; align-items:center; text-align:center">
      <div></div>
      <div>
        <h1 style="font-size:96px; line-height:1.1; margin-bottom:24px">别画了，<br>让 <span class="accent">AI</span> 来。</h1>
        <div style="height:1px;background:rgba(255,255,255,.2);max-width:480px;margin:0 auto 24px"></div>
        <h2 style="font-size:32px; line-height:1.45; color:rgba(255,255,255,.85); font-weight:300">
          但也<span class="stroke" style="font-weight:600">别停在</span>—— <br>
          <span style="font-weight:500;color:#fff">"让 AI 来"。</span>
        </h2>
      </div>
      <div></div>
    </div>
''', cover=True))

# ---------- S58 结语 Next Step + 课后作业 ----------
slides.append(slide_html(58, '''    <div class="slide-head">
      <div class="kicker"><span class="pill">结语</span><span>NEXT STEP</span></div>
    </div>
    <h2 style="margin-bottom:36px">Next Step</h2>

    <div class="grid-2" style="flex:1; gap:32px; align-content:start">
      <div class="card" style="padding:32px;border-top:3px solid var(--accent)">
        <div class="label" style="margin-bottom:14px"><span class="dot"></span>课后作业 · 非必选</div>
        <h3 style="font-size:24px; line-height:1.4; margin-bottom:14px">挑一个需求，<br>用 <span class="accent">GPT 或 Claude</span> 完成<br>中 / 低保真程度的设计原型。</h3>
        <p class="muted" style="font-size:14px; line-height:1.65">一张图即可，并提交。</p>
      </div>

      <div class="card" style="padding:32px;background:var(--n-bg);border-color:var(--n20)">
        <div class="label" style="margin-bottom:14px"><span class="dot" style="background:var(--n80)"></span>THANKS</div>
        <h3 style="font-size:24px; line-height:1.4; margin-bottom:14px">— Q&amp;A —</h3>
        <p class="muted" style="font-size:14px; line-height:1.65">问任何关于工作流、提示词、Skill、得物风格的问题。</p>
      </div>
    </div>

''' + page_foot(58)))


assert len(slides) == TOTAL, f'expected {TOTAL} slides, got {len(slides)}'


# ============================================================================
# JS — bug fix: IO disabled in present mode + lightbox + present + edit/export
# ============================================================================

JS = r'''
  const slides = [...document.querySelectorAll('.slide')];
  const total = slides.length;
  let currentIdx = 0;

  function scrollToSlide(idx){
    idx = Math.max(0, Math.min(slides.length - 1, idx));
    currentIdx = idx;
    if (document.body.classList.contains('present')){
      activatePresent(idx);
    } else {
      slides[idx].scrollIntoView({ behavior:'smooth', block:'center' });
    }
  }

  // BUG FIX: skip IO callback while in present mode (all slides stack at center,
  // last one was always winning the intersection check → currentIdx=last)
  const io = new IntersectionObserver(entries => {
    if (document.body.classList.contains('present')) return;
    entries.forEach(e => {
      if (e.isIntersecting && e.intersectionRatio > 0.5){
        currentIdx = slides.indexOf(e.target);
      }
    });
  }, { threshold: [0.5] });
  slides.forEach(s => io.observe(s));

  document.addEventListener('keydown', e => {
    if (lightboxEl && lightboxEl.classList.contains('show')){
      if (e.key === 'Escape'){ closeLightbox(); }
      return;
    }
    if (document.body.classList.contains('editing')) {
      if (e.key === 'Escape') { setEdit(false); }
      return;
    }
    if (e.key === 'f' || e.key === 'F'){
      if (!document.body.classList.contains('present')){
        enterPresent();
        e.preventDefault();
        return;
      }
    }
    if (e.key === 'Escape' && document.body.classList.contains('present')){
      exitPresent();
      e.preventDefault();
      return;
    }
    if (e.key === 'ArrowDown' || e.key === 'PageDown' || e.key === ' ' || e.key === 'ArrowRight'){
      e.preventDefault();
      scrollToSlide(currentIdx + 1);
    } else if (e.key === 'ArrowUp' || e.key === 'PageUp' || e.key === 'ArrowLeft'){
      e.preventDefault();
      scrollToSlide(currentIdx - 1);
    } else if (e.key === 'Home'){
      e.preventDefault(); scrollToSlide(0);
    } else if (e.key === 'End'){
      e.preventDefault(); scrollToSlide(slides.length - 1);
    }
  });

  // ========= present mode =========
  const SLIDE_W = 1280, SLIDE_H = 720;
  const presentHud = document.createElement('div');
  presentHud.className = 'present-hud';
  presentHud.innerHTML = `<span>SLIDE</span><span class="num" id="hud-cur">01</span><span style="opacity:.5">/</span><span class="num" id="hud-tot">${String(total).padStart(2,'0')}</span><span style="margin-left:14px;opacity:.5">←/→ · F/Esc</span>`;
  document.body.appendChild(presentHud);

  function fitPresentSlide(){
    if (!document.body.classList.contains('present')) return;
    const w = window.innerWidth, h = window.innerHeight;
    const scale = Math.min(w / SLIDE_W, h / SLIDE_H);
    slides.forEach(s => {
      s.style.transform = `translate(-50%, -50%) scale(${scale})`;
      s.style.width = SLIDE_W + 'px';
      s.style.height = SLIDE_H + 'px';
    });
  }
  window.addEventListener('resize', fitPresentSlide);

  function activatePresent(idx){
    slides.forEach((s, i) => s.classList.toggle('active', i === idx));
    updatePresentHud();
  }
  function updatePresentHud(){
    const cur = document.getElementById('hud-cur');
    if (cur) cur.textContent = String(currentIdx + 1).padStart(2, '0');
  }
  function enterPresent(){
    document.body.classList.add('present');
    fitPresentSlide();
    activatePresent(currentIdx);
    const el = document.documentElement;
    if (el.requestFullscreen) el.requestFullscreen().catch(()=>{});
  }
  function exitPresent(){
    document.body.classList.remove('present');
    slides.forEach(s => {
      s.classList.remove('active');
      s.style.transform = '';
      s.style.width = '';
      s.style.height = '';
    });
    if (document.fullscreenElement && document.exitFullscreen) document.exitFullscreen().catch(()=>{});
    setTimeout(() => slides[currentIdx]?.scrollIntoView({ block:'center' }), 50);
  }
  document.addEventListener('fullscreenchange', () => {
    if (!document.fullscreenElement && document.body.classList.contains('present')){
      exitPresent();
    }
  });

  // ========= lightbox =========
  let lightboxEl = null;
  function openLightbox(src, alt){
    if (!lightboxEl){
      lightboxEl = document.createElement('div');
      lightboxEl.className = 'lightbox';
      lightboxEl.innerHTML = `
        <button class="lightbox-close" type="button" aria-label="关闭">✕</button>
        <img alt="" />
        <div class="lightbox-hint">点击任意位置或 <kbd>Esc</kbd> 关闭</div>
      `;
      document.body.appendChild(lightboxEl);
      lightboxEl.addEventListener('click', closeLightbox);
      lightboxEl.querySelector('.lightbox-close').addEventListener('click', e => {
        e.stopPropagation();
        closeLightbox();
      });
    }
    const img = lightboxEl.querySelector('img');
    img.src = src;
    img.alt = alt || '';
    requestAnimationFrame(() => lightboxEl.classList.add('show'));
  }
  function closeLightbox(){
    if (lightboxEl) lightboxEl.classList.remove('show');
  }

  document.addEventListener('click', e => {
    if (document.body.classList.contains('editing')) return;
    const slot = e.target.closest('.image-slot[data-lightbox]');
    if (slot){
      const img = slot.querySelector('img');
      if (img && img.src){
        e.preventDefault();
        openLightbox(img.src, img.alt);
      }
    }
  });

  // ========= edit mode + export =========
  const btnEdit = document.getElementById('btn-edit');
  const btnExport = document.getElementById('btn-export');
  const btnImage = document.getElementById('btn-image');
  const btnPresent = document.getElementById('btn-present');
  const fileInput = document.getElementById('file-input');

  function setEdit(on){
    document.body.classList.toggle('editing', on);
    document.designMode = on ? 'on' : 'off';
    if (btnEdit){
      btnEdit.classList.toggle('active', on);
      btnEdit.textContent = on ? '✓ 完成编辑' : '✎ 编辑模式';
    }
  }
  if (btnEdit) btnEdit.addEventListener('click', () => setEdit(!document.body.classList.contains('editing')));
  if (btnPresent) btnPresent.addEventListener('click', enterPresent);

  if (btnExport) btnExport.addEventListener('click', () => {
    const wasEditing = document.body.classList.contains('editing');
    if (wasEditing) setEdit(false);
    const html = '<!doctype html>\n' + document.documentElement.outerHTML;
    const sizeMb = (html.length / 1024 / 1024).toFixed(1);
    const blob = new Blob([html], { type: 'text/html;charset=utf-8' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    const stamp = new Date().toISOString().slice(0, 16).replace(/[T:]/g, '-');
    a.download = `ai-design-prototype-slides.${stamp}.html`;
    document.body.appendChild(a); a.click(); document.body.removeChild(a);
    URL.revokeObjectURL(url);
    if (wasEditing) setEdit(true);
    flash(`已导出 · ${sizeMb} MB`, false);
  });

  function flash(msg, isWarning){
    const old = document.querySelector('.size-warning');
    if (old) old.remove();
    const w = document.createElement('div');
    w.className = 'size-warning';
    if (!isWarning) w.style.background = 'var(--n140)';
    w.textContent = msg;
    document.body.appendChild(w);
    setTimeout(() => w.remove(), 3200);
  }

  function readImageAsDataURL(file){
    return new Promise((res, rej) => { const r = new FileReader(); r.onload=()=>res(r.result); r.onerror=rej; r.readAsDataURL(file); });
  }
  async function setSlotImage(slot, file){
    if (!file || !file.type.startsWith('image/')) return;
    if (file.size > 4 * 1024 * 1024){
      flash(`⚠ 图片 ${(file.size/1024/1024).toFixed(1)} MB · 建议压缩后再放，导出 HTML 会变大`, true);
    }
    const dataUrl = await readImageAsDataURL(file);
    let img = slot.querySelector(':scope > img');
    if (!img){
      img = document.createElement('img');
      const ctrls = `<button class="img-replace" type="button" title="替换" contenteditable="false">↻</button><button class="img-del" type="button" title="删除" contenteditable="false">✕</button>`;
      slot.insertAdjacentHTML('beforeend', ctrls);
      slot.appendChild(img);
    }
    img.src = dataUrl; img.alt = file.name;
  }
  function makeImageSlot(){
    const div = document.createElement('div');
    div.className = 'image-slot';
    div.style.cssText = 'min-height:240px; margin-top:16px';
    div.innerHTML = '<div class="placeholder-content">⤴ 点击或拖入图片</div>';
    return div;
  }
  let pendingSlot = null;
  if (btnImage) btnImage.addEventListener('click', () => {
    if (!document.body.classList.contains('editing')) setEdit(true);
    pendingSlot = null; fileInput.click();
  });
  if (fileInput) fileInput.addEventListener('change', async () => {
    const files = Array.from(fileInput.files || []);
    if (!files.length) return;
    if (pendingSlot){ await setSlotImage(pendingSlot, files[0]); }
    else {
      const slide = slides[currentIdx];
      for (const f of files){ const slot = makeImageSlot(); slide.appendChild(slot); await setSlotImage(slot, f); }
      slides[currentIdx].scrollIntoView({ behavior:'smooth', block:'center' });
    }
    fileInput.value = ''; pendingSlot = null;
  });

  document.addEventListener('click', e => {
    if (!document.body.classList.contains('editing')) return;
    if (e.target.classList.contains('img-del')){
      e.preventDefault(); e.stopPropagation();
      const slot = e.target.closest('.image-slot');
      slot.querySelectorAll(':scope > img, :scope > .img-del, :scope > .img-replace').forEach(n => n.remove());
      if (!slot.querySelector('.placeholder-content')) slot.remove();
      return;
    }
    if (e.target.classList.contains('img-replace')){
      e.preventDefault(); e.stopPropagation();
      pendingSlot = e.target.closest('.image-slot'); fileInput.click(); return;
    }
    const slot = e.target.closest('.image-slot');
    if (slot && !slot.querySelector(':scope > img')){
      e.preventDefault(); pendingSlot = slot; fileInput.click();
    }
  });

  function isImageDrag(e){
    if (!e.dataTransfer) return false;
    return Array.from(e.dataTransfer.items || []).some(it => it.kind === 'file' && it.type.startsWith('image/'));
  }
  document.addEventListener('dragover', e => {
    if (!isImageDrag(e)) return;
    e.preventDefault();
    document.querySelectorAll('.drag-over').forEach(el => el.classList.remove('drag-over'));
    const slot = e.target.closest('.image-slot');
    const slide = e.target.closest('.slide');
    if (slot) slot.classList.add('drag-over');
    else if (slide) slide.classList.add('drag-over');
  });
  document.addEventListener('dragleave', e => {
    if (e.target === document || !e.relatedTarget){
      document.querySelectorAll('.drag-over').forEach(el => el.classList.remove('drag-over'));
    }
  });
  document.addEventListener('drop', async e => {
    if (!isImageDrag(e)) return;
    e.preventDefault();
    document.querySelectorAll('.drag-over').forEach(el => el.classList.remove('drag-over'));
    const files = Array.from(e.dataTransfer.files).filter(f => f.type.startsWith('image/'));
    if (!files.length) return;
    if (!document.body.classList.contains('editing')) setEdit(true);
    const slot = e.target.closest('.image-slot');
    if (slot){ await setSlotImage(slot, files[0]); return; }
    const slide = e.target.closest('.slide');
    if (slide){ for (const f of files){ const ns = makeImageSlot(); slide.appendChild(ns); await setSlotImage(ns, f); } }
  });
'''


# ============================================================================
# Build full HTML
# ============================================================================

HTML = f'''<!doctype html>
<html lang="zh-Hans">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=1320, initial-scale=1">
<title>别画了，让AI来 · Claude Design & GPT image 2</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Oswald:wght@500;600;700&family=JetBrains+Mono:wght@400;500;600&family=Noto+Sans+SC:wght@300;400;500;600;700&display=swap" rel="stylesheet">
<style>
{CSS}
</style>
</head>
<body>

<div class="hint"><kbd>↓</kbd> 下一页 <kbd>↑</kbd> 上一页 <kbd>F</kbd> 全屏 · 共 <span id="total" class="num">{TOTAL}</span> 页</div>

<div class="toolbar" id="toolbar">
  <button id="btn-present" type="button">⛶ 全屏播放</button>
  <button id="btn-edit" type="button">✎ 编辑模式</button>
  <button id="btn-image" type="button">📷 插入图片</button>
  <button id="btn-export" type="button" class="dark">↓ 导出 HTML</button>
</div>
<input type="file" id="file-input" accept="image/*" multiple style="display:none">
<div class="toolbar-tip">
  <b style="font-weight:600">编辑模式已开启</b><br>
  · 点击文字直接修改<br>
  · 点击灰色斜线占位框 → 选图替换<br>
  · 拖图到占位框 / 任意 slide<br>
  · 改完点 <b>↓ 导出 HTML</b><br>
  · 按 <kbd style="background:rgba(255,255,255,.1);padding:1px 4px;border-radius:2px">Esc</kbd> 退出
</div>

<div class="deck" id="deck">

{chr(10).join(slides)}

</div>

<script>
{JS}
</script>
</body>
</html>
'''

OUT.write_text(HTML, encoding='utf-8')
print(f'Wrote {OUT} · {len(HTML)/1024/1024:.1f} MB · {len(slides)} slides')
