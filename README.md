# makke-html-slides

Marco's personal Claude Code skill for turning articles / PRDs / Feishu docs into single-file 16:9 HTML decks.

## What you get

One self-contained `.html` file — no external assets — with:

- **Inlined base64 images** (no broken refs, no CDN dependency)
- **Click-to-zoom lightbox** on every image
- **Fullscreen presentation mode** — `F` enters, `Esc` exits, arrow keys snap-navigate, 220ms opacity fade
- **In-browser edit mode** — `designMode` toggle for inline text editing, drag-drop to replace images
- **Export HTML** — re-serialize the live DOM with edits baked in

Visual language: Marco minimal — solid flat colors (no gradient fills), aurora-blue + N-scale neutrals, PingFang SC + DIN Alternate + JetBrains Mono, mandatory `@Marco` signature top-left.

## Install

### Claude Code

```bash
git clone https://gitee.com/Marco_makke/makke-html-slides.git ~/.claude/skills/makke-html-slides
```

### Update later

```bash
cd ~/.claude/skills/makke-html-slides && git pull
```

## How to invoke

Hand Claude an article / PRD / Feishu doc and ask for "slides / deck / 演讲稿 / 演示用 HTML / 汇报 deck". The skill auto-triggers on those phrases.

## When NOT to use

- pptx file output — there's no replacement skill; use `anthropic-skills:pptx` directly
- Single-screen UI mockup → `ui-ux-pro-max`
- Wireframe flow canvas → `dewu-wireframe-flow`

## Layout

- `SKILL.md` — full spec (aesthetic rules, atom catalog, build recipe, faithfulness rules)
- `reference/build_deck.py` — Python builder template with embedded CSS + JS + 58 example slides

## License

Personal skill. Not licensed for redistribution.
