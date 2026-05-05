---
name: makke-html-slides
version: 1.1.0
description: "Generate a 16:9 presentation deck as a single self-contained HTML file from an article, PRD, or outline. Inlines images as base64 (no external assets), ships with lightbox (click image → original size), fullscreen presentation mode (F to enter, Esc to exit, instant slide-snap transitions), in-browser edit mode (designMode + drag-drop image replace), and export-HTML button. Style: Marco minimal — solid flat colors, no gradient fills, aurora-blue + N-scale neutrals, PingFang SC + DIN numbers + JetBrains Mono meta, mandatory @Marco signature top-left. Use when user asks to make slides / deck / 演讲稿 / 演示用 HTML / 汇报 deck from an existing article (especially Feishu wiki / docx), wants HTML output (not pptx), wants lightbox / fullscreen / live editing built in. Do NOT use for: single-screen UI mockup (use ui-ux-pro-max), wireframe flow canvas (use dewu-wireframe-flow)."
---

# makke HTML Slides

Single self-contained HTML deck. 16:9 fixed slides. Inlined base64 images. Built-in lightbox, fullscreen, edit-and-export. Marco-minimal aesthetic.

## When to invoke

- User hands over an article / PRD / spec / Feishu doc and asks for "slides / deck / 演讲稿 / 演示文档 / 汇报 HTML"
- User wants a 16:9 presentation that opens in any browser with no dependencies
- User wants to be able to edit text in-browser and re-export
- User wants images that click-to-zoom to original

## Output

- Single file: `<working-dir>/<topic>-slides.html`
- Self-contained: all images base64-inlined, fonts loaded from Google CDN
- File size 5-15 MB typical (mostly the inlined images)
- Opens directly in browser

## Aesthetic rules (non-negotiable)

- **No gradient fills**. Solid colors only. `linear-gradient` for grid lines or `repeating-linear-gradient` for hatched placeholders is OK (those are structural patterns, not decoration). Never radial glow orbs, never `linear-gradient(135deg, #fff, var(--accent-soft))` "shine" panels.
- **Slide size**: fixed `1280px × 720px` (16:9). Padding `64px 80px` on content slides; `0` on cover/divider slides.
- **Background**: paper `#f6f5f1` + 28px dot grid for the page bg outside slides; `#fff` for content slides; `#0d0e13` for cover/closing.
- **Fonts** (load from Google CDN):
  - UI: `PingFang SC` → `PingFang HK` → `-apple-system` → `Noto Sans SC`
  - Numbers / data: DIN family — `"DIN Alternate","DIN Condensed","Helvetica Neue","Helvetica","Oswald","PingFang HK"` with `letter-spacing: -0.02em`
  - Mono: `JetBrains Mono` for kicker, meta, page footer
  - **No script / handwritten / cursive fonts** ever.
- **Accent color**: aurora blue `#01C2C3` only on most-important CTA per slide, "今天主讲" pills, key data callouts. Never as panel background fill.
- **`@Marco` signature top-left of every slide** — `position: absolute; top:18px; left:24px;` 11px JetBrains Mono, `rgba(20,21,26,0.5)` (or `rgba(255,255,255,.55)` on dark cover). Accent ✦ glyph before name.
- **Page number bottom-right only** — `slide-foot` right-aligned, monospace 11px, `NN / TOTAL` format. No top-right page meta. No bottom-left section labels (don't duplicate the kicker).

## Color tokens

```css
:root{
  --accent:#01C2C3;          /* aurora blue 500 */
  --accent-bright:#00FEFF;   /* hover / glow */
  --accent-press:#029999;    /* darker, body text on accent */
  --accent-soft:#D9F4F4;     /* tint */
  --dewu-red:#FF4F66;        /* prices / promo / destructive only */
  --n00:#FFFFFF;
  --n-bg:#F5F5F9;            /* page bg / muted card */
  --n20:#F1F1F5;             /* hairline divider */
  --n40:#E6E6EB;             /* card border */
  --n80:#AAAABB;             /* labels, faint text */
  --n100:#7F7F8E;            /* secondary text */
  --n140:#14151A;            /* primary text, dark surface */
  --paper:#f6f5f1;           /* outer canvas */
}
```

For non-Dewu brands: swap `--accent` family to brand primary; keep N-scale and `--paper` unchanged.

## Typography scale

```css
h1{font-size:64px; font-weight:600; line-height:1.15; letter-spacing:-.01em}   /* hero, slide titles */
h2{font-size:44px; font-weight:600; line-height:1.2}                            /* slide title */
h3{font-size:32px; font-weight:500; line-height:1.3}                            /* card title */
h4{font-size:22px; font-weight:500; line-height:1.4}                            /* cell heading */
p { font-size:18px; line-height:1.65 }                                          /* body */
.lead{font-size:24px; line-height:1.55}                                          /* intro paragraph */
.meta{font-family:var(--font-mono); font-size:12px; letter-spacing:.06em}        /* labels */
```

Cover h1 / "大字 hero" pages can go up to 96–140px.

## Atom catalog

| Atom | Class | Purpose |
|---|---|---|
| Cover slide | `.slide.cover.no-pad` | Dark hero. Title H1 + Marco speaker block |
| Section divider | `.slide.divider-slide.no-pad` | Big rotated section number + Chinese title |
| Content slide | `.slide` | Default 1280×720 with 64×80 padding |
| Slide head | `.slide-head` | Top row: kicker (left) — empty/btn (right) |
| Kicker | `.kicker > .pill` | `1.1 / 2.4 / Q1` chapter marker |
| Slide foot | `.slide-foot > .r` | Page number bottom-right |
| Card | `.card` | White, 1px N40 border, 8px radius, 24px padding |
| Tinted card | `.card.tinted` | N-bg fill, N20 border |
| Tag | `.tag / .tag.solid / .tag.accent / .tag.red` | Inline labels |
| Q&A block | `.qa-block / .qa-block.wrong` | Left-border highlight panel |
| Table | `.dewu-table` | Dewu-style data table, mono uppercase header |
| Code block | `pre.code` | Dark editor look, language tokens via `.k/.s/.c/.v` |
| Timeline | `.timeline > .timeline-row > .tl-item` | 5-col horizontal timeline |
| Bullets | `ul.bullets > li` | Big numbered list |
| Image slot | `.image-slot[data-lightbox]` | Lightbox-clickable image container |
| Layout-B grid | `.layout-b` | 5fr/7fr left text + right image (narrow images) |
| CTA button | `.btn-link / .btn-link.sm / .btn-link.dark` | Inline anchor styled as button |

## Layout decision: full-bleed vs layout-B

When a single image is the page's main content, the **image aspect ratio** decides the layout:

| Image ratio | Layout | Why |
|---|---|---|
| ≥ 1.6:1 (close to 16:9 or wider) | **Full-bleed**: small heading + image fills rest | No horizontal whitespace |
| < 1.6:1 (4:3, square, narrower) | **Layout-B**: left text 5fr + right image 7fr | Avoids "image island floating in white" |

Layout-B template:
```html
<div class="layout-b">
  <div class="text">
    <h2>...</h2>
    <p>... description ...</p>
    <div style="margin-top:24px"><a class="btn-link sm">CTA →</a></div>
  </div>
  <div class="image-wrap">
    <div class="image-slot" data-lightbox="TOKEN">
      <img src="data:..." style="width:100%;height:100%;object-fit:contain">
    </div>
  </div>
</div>
```

Multi-image grids (2-up / 3-up / 4-up) use `.grid-2 / .grid-3 / .grid-4` regardless of individual image ratios.

## Built-in features (mandatory)

### Signature
Every slide carries `<div class="signature">✦ @Marco</div>` at top-left. Color flips to `rgba(255,255,255,.55)` on dark cover slides via `.cover .signature` rule.

### Lightbox
Every `.image-slot` gets `data-lightbox="<token>"`. A delegated click handler opens a fullscreen overlay showing the same `<img>` at full size. Close: click anywhere or `Esc`.

```js
document.addEventListener('click', e => {
  if (document.body.classList.contains('editing')) return;  // edit mode disables lightbox
  const slot = e.target.closest('.image-slot[data-lightbox]');
  if (slot){
    const img = slot.querySelector('img');
    if (img && img.src){ openLightbox(img.src, img.alt); }
  }
});
```

### Fullscreen presentation mode
Toolbar button `⛶ 全屏播放` or keyboard `F`. Uses native `requestFullscreen()` + body class `.present` to override layout:

- `body.present` makes deck `100vw × 100vh`, slides `position:absolute; top/left:50%; translate(-50%,-50%) scale(fit)`.
- All slides hidden (`opacity:0`) except `.active`. Only one visible at a time.
- Transitions: `opacity 220ms cubic-bezier(0.32, 0.72, 0, 1)` — fast snap with subtle fade. **Never scrollIntoView in present mode.**
- Toolbar / hint / signature / size warnings hidden. Bottom-center HUD shows `SLIDE NN / TOTAL · ←/→ · F/Esc`.
- `Esc` exits or `fullscreenchange` listener catches native exit.

### Edit mode (in-browser text + image replacement)
Toolbar button `✎ 编辑模式` toggles `body.editing` + `document.designMode = 'on'`. Click any text → inline edit. Click any `.image-slot` → file picker → replace with new image (auto-converted to base64). Drag image file from desktop onto a slot or onto a slide → same flow. `Esc` exits edit mode (and arrow-key nav stays disabled inside edit so cursor movement works).

### Export HTML
Toolbar button `↓ 导出 HTML`. Serializes `document.documentElement.outerHTML`, wraps with `<!doctype html>`, downloads as `<topic>.<timestamp>.html`. The exported file contains all current edits (text + new images).

## Critical bug fix · IntersectionObserver in present mode

The IO callback that tracks "currently visible slide" must short-circuit when `body.present` is set. In present mode, all slides stack at center via `position:absolute; top/left:50%`, so they all "intersect" simultaneously and the last one wins → `currentIdx = total - 1`. Result: pressing `→` from S01 jumps to last slide.

```js
const io = new IntersectionObserver(entries => {
  if (document.body.classList.contains('present')) return;  // ← MUST HAVE THIS
  entries.forEach(e => {
    if (e.isIntersecting && e.intersectionRatio > 0.5){
      currentIdx = slides.indexOf(e.target);
    }
  });
}, { threshold: [0.5] });
```

## Recipe

1. **Read the source doc**. If it's a Feishu wiki, use `lark-cli wiki spaces get_node` to get the obj_token, then `lark-cli docs +fetch --doc <token> --format pretty`. Save full text to `/tmp/article.md` as ground truth.

2. **Decompose into sections** mirroring article structure. Plan slides:
   - 1 cover slide
   - For each chapter: 1 divider + N content slides
   - 1 closing/cover slide if there's a final standalone tagline
   - 1 next-step / Q&A / CTA slide

3. **For each image referenced** in the article (`<image token="...">` or `【图】`):
   - Download via `lark-cli docs +media-download --token TOK --as user --output _imgs/TOK.png`
   - Convert PNG → JPG with `sips -s format jpeg -s formatOptions 70 ...` (typical 70% gives 200-700KB each)
   - Decide layout: ratio ≥ 1.6 → full-bleed hero page; ratio < 1.6 → layout-B page

4. **Build via Python script** (recommended pattern):
   - `_imgs/build_deck.py` script with `img_data_url(token)` helper that base64-encodes from `_imgs/TOK.jpg`
   - Slides defined as a Python list of HTML strings — use the helper functions `slide_html / slide_image_hero / slide_layout_b` from the reference template
   - Output one big HTML file with embedded CSS + JS + slides
   - **Why Python**: makes inlining 30+ images trivial; lets you iterate on slide content without manually re-encoding base64

5. **Page numbering**:
   - Set `TOTAL = N` constant at top of script
   - Cover and closing have their own `cover-foot` indicator (don't add `.slide-foot`)
   - Every other slide gets `<div class="slide-foot"><div class="r">NN / TOTAL</div></div>`

6. **Verify before delivery**:
   - All images are inlined as `data:image/jpeg;base64,...` (grep)
   - All `.image-slot` have `data-lightbox="..."` (clickable to zoom)
   - `@Marco` signature on every slide (count = total slides)
   - No `linear-gradient` color fills (only structural grid/hatch patterns OK)
   - Page numbers are bottom-right only (no top-right meta in `.slide-head`)
   - Press `F` then `→` works from S01 (the IO bug fix is in place)

## Faithfulness rules (no fabrication)

- **Don't invent content the article doesn't have.** If the article only says "答案：错" with no explanation, the slide shows just "答案：错" — don't add 4 lines of reasoning to fill space.
- **Don't add marketing copy** ("数量级的差距", "崩塌式下降", "革命性变化", etc.) unless the source uses similar language.
- **Don't paraphrase to "sound smarter"**. Quote the source's wording when in doubt.
- **Don't add fake numbers / stats** for visual padding ("70 / 30", "−50%", "5–10 分钟") unless the source explicitly cites them.
- When the article has `【图】` placeholder but no actual image — leave a `.image-slot` placeholder with the description text. Don't generate the image.
- When the article links to local files like `file:///Users/cici/Claude/foo.html`, render as a clickable button — **don't show the raw path** anywhere.

## Speaker / cover identity

Default speaker block on cover:
```
马可 · @Marco
体验设计专家 · 设计部 AIGC 研究负责人
```

If the article header has a different attribution block (e.g., `<quote-container>` with name + title), use that instead.

## Toolbar layout (top-right when not in present mode)

```
[⛶ 全屏播放]  [✎ 编辑模式]  [📷 插入图片]  [↓ 导出 HTML]
```

In present mode, all four are hidden via `body.present .toolbar { display:none !important }`.

## Reference

- `reference/build_deck.py` — Python builder template (CSS + JS + slide-helper functions baked in)
- `reference/SAMPLE.md` — what a produced deck looks like, by section type

When taking on a new article, copy `build_deck.py` to `<workdir>/_imgs/build_deck.py`, replace the `slides` list, run, ship.

## Checklist before delivering

- [ ] One self-contained HTML file at `<workdir>/<topic>-slides.html`
- [ ] All images inline base64 (no external URLs except Google Fonts CDN)
- [ ] Cover + closing slides use `.cover` style with their own `cover-foot`
- [ ] Every other slide has `.slide-foot > .r` page number bottom-right
- [ ] Every slide has `✦ @Marco` signature top-left
- [ ] No `linear-gradient(...)` color fills (grep returns only structural patterns)
- [ ] Toolbar present in top-right (4 buttons)
- [ ] Lightbox: click any image opens fullscreen overlay
- [ ] Fullscreen mode: `F` enters, S01 → `→` correctly navigates to S02 (not last slide)
- [ ] Layout-B used for narrow images (ratio < 1.6); full-bleed for wider
- [ ] No invented content — text matches the source article verbatim or close
- [ ] If article references `file:///` links, they're rendered as buttons (no raw path shown)
- [ ] `prefers-reduced-motion` respected if any animations used
