# YT-Lessons — Project Notes

Teaching material built from short-form video (YouTube Shorts and similar). Static HTML, no build
step, no deps. `README.md` explains the architecture; this file is the agent-facing conventions.

Sibling repo: **YT-Knowledge** (`~/Projects/OpenCode/Youtube`) does research briefs from long-form
video. Different job — a brief is for recall, a lesson is for comprehension. Don't cross the
vocabularies: no conviction/badge/ticker language in a note, and never force a 300-word short
through the brief's theme structure.

## Repo
- **Remote:** https://github.com/hutuleac/YT-Lessons.git (`main`, no other branches)
- **Pages:** live at https://hutuleac.github.io/YT-Lessons/, serving off `main`.
- Repo root should only ever gain built `<lesson-id>.html`, `<lesson-id>-deck.html` and the
  refreshed `index.html`. `art.py` and `assets/` sit beside `build.py`.
  Transcripts live in `source-data/<lesson-id>/`.

## Creating notes and lessons
Use the **youtube-lessons** skill (source in `skill/youtube-lessons/`, linked from
`~/.claude/skills/`, so edit it here and commit it with the repo) for every new
short. Read it fresh each time. It handles batch ingestion (`ingest.py`), the note schema, when a
diagram earns its place, and the verification checklist.

Things that are easy to get wrong and are not obvious from the code:

- **Note ids are named after the concept, never the channel or video** — `dumb-zone`, not
  `pocock-3`. The library is cross-channel on purpose: a Charlie Automates short and a Pocock
  short on the same idea must be able to sit in one lesson. A later video that sharpens a concept
  **updates the existing note** rather than adding a second one.
- **`skeleton` and `mechanism` are the same content at two levels of detail**, not two drafts.
  A future deck renderer will use `skeleton` alone, so prose written into it breaks the deck.
- **`mechanism` explains why.** Restating the headline is not a mechanism. If the short doesn't
  give one, say so rather than inventing it.
- **Sponsor content never enters a note**, in any field. Same standing rule as the brief repo.
- **One short is one concept.** Don't manufacture a second to fill the schema; don't split one
  idea across two notes. If a short adds nothing to an existing note, write no note.

## Build
```bash
python3 build.py lessons/<id>.py   # one lesson + refresh index
python3 build.py --all             # everything
```
Every build writes two files per lesson: the scrollable page (`<id>.html`) and the deck
(`<id>-deck.html`, full-viewport scroll-snapped slides).

The deck reads the slide-shaped fields — `skeleton`, `numbers`, `analogy`, `practice`,
`diagrams` — and **never `mechanism`**, whose paragraphs are exactly what makes a page a page.
One note becomes a divider, a bullets slide, a slide per diagram, and a slide per non-empty
field. A note with an empty `skeleton` fails the build, because it would render a blank slide.

`build.py` is the renderer for every lesson and is **never edited per lesson** — per-video
changes go in notes. Same rule as `generate.py` in the brief repo.

The build enforces the concept graph rather than decorating it: it fails if a lesson lists a note
before one of its prerequisites, if a `prerequisites`/`related` id doesn't resolve to a real note,
or if a note's `id` doesn't match its filename. A failure on ordering means reorder the lesson,
not edit the note.

A prerequisite **taught by a different lesson** is fine — the `builds on` line links out to that
lesson instead. Only a prerequisite no lesson covers fails the build. Don't pull a chain of
prerequisites into a lesson to satisfy the heading: that is how two lessons end up making the
same argument out of the same notes.

## Gotchas
- **`sys.dont_write_bytecode = True` in build.py is load-bearing.** Notes and lessons are data
  files loaded by path; a stale `.pyc` silently serves the previous version when an edit keeps the
  same byte size within the same second. Symptom: you edit a note, rebuild, nothing changes. If
  output ever looks stale: `find . -name __pycache__ -exec rm -rf {} +`.
- **SVG text scales with the plate.** Text is sized in user units, so a 340-wide viewBox stretched
  to 800px renders 10px text at 24px. `.plate svg` is capped at 940px (page); on the deck it fills the slide. If diagram text looks wrong, check the viewBox, not the CSS.
- **Every size in `DECK_CSS` is a multiple of `--u`, never bare px or vw.** `--u` is one hundredth
  of the slide's own width (container units). That is why overview can show real miniature slides:
  the type shrinks with the box. A px or vw size looks right full-screen and breaks in overview.
- **Long lists and figures size themselves.** `list_size()` and `number_blocks()` in `build.py`
  estimate the largest type that fits. After adding a note with 7+ actions or 7+ numbers, look at it.
- **Diagrams scroll, they don't shrink.** Below ~470px they'd compress until labels overflow their
  boxes, so `.plate` scrolls horizontally with `svg{min-width:420px}`. Page-level horizontal
  overflow must stay false.
- **Page width is `clamp()`-based, not a fixed max-width.** `--measure` (prose) and `--wide`
  (boxes/plates/lists) both scale with `vw` up to a cap (820px / 1360px), so the page keeps using
  more of a wide monitor instead of stranding content in a narrow column on anything past a
  laptop. A regression here only shows up at 1920px+ — checking 390px and 1440px won't catch it.
- **The deck (`<id>-deck.html`) has F/D/O/←→ controls, built once in `DECK_JS`/`DECK_CSS` in
  `build.py` — never per-lesson.** F toggles fullscreen, D toggles `data-theme` (persisted in
  `localStorage`), O toggles a keyboard-only overview grid (click a thumbnail to jump), ←/→ (and
  space) step through the slide's reveal before moving on. If a feature request wants any of this
  changed, it's a `build.py` edit, not a note edit — same rule as `sys.dont_write_bytecode`,
  rebuild `--all` and re-verify with `/browse` before trusting it.
- **→ steps, it doesn't page.** Every `.bul li`, `.acts li` and `.nums div` is a `.step`: the arrow
  (or a clicker's PageDown) reveals them one at a time, highlighting the newest, and only advances
  once they're spent. Arriving backward, by scrolling, or by an overview click reveals everything.
  All gated on `html.reveal`, added by `DECK_JS`, so a deck without script shows every step.
- **Arrival animations are keyed to `.seen`, added by an IntersectionObserver at 55% visibility.**
  The cover's shapes land one after another; diagram connectors draw themselves. Draw only
  `path`/`line`/`polyline`, never `rect`/`circle` (boxes fall apart into corner stubs), and never an
  element that already has `stroke-dasharray` (it turns solid for good). Check overview too.
- **A multi-segment `<path>` fills solid black unless you set `fill="none"`.** SVG fills an open
  path by implicitly closing it, so any hand-drawn connector with a bend (`M... H... V... H...`,
  e.g. a fan-out from one box to three) renders as a filled wedge, not a line — a straight
  one-segment path (`M... H...` or `M... V...`) has zero area and looks fine, which is why this
  only shows up on the more interesting diagrams. Caught by actually screenshotting each `<figure>`
  per the verify step below, not by reading the SVG source. Any path meant to be a line, not a
  shape, needs `fill="none"` explicitly.

## Design
Illustrated editorial (chosen Dec 2026, replacing the dark mono/serif look). Each lesson is an
issue: its own colourway and a flat geometric cover from `art.py`; chapter slides zoom into parts
of that cover. Saturated blocks carry covers, chapters, numbers and quotes. Diagrams and reading
text sit on calm paper tinted from the same hue, light and dark.

- **Covers live in `art.py`, not in lesson files.** A new lesson automatically gets a colourway and
  a tile pattern picked from its id. To give it its own drawing, add a function and a `COVERS` entry.
  Shapes only, no pictures, coloured only with `--g --a --b --c`. Keeping it out of `lessons/`
  also avoids touching the mtimes that order the index.
- **Colourway pairs are the contrast contract:** text on `--g` uses `--on`, text on `--c` uses
  `--onc`. Both must stay above 4.5:1 for every entry in `COLOURWAYS`.
- `--signal` / `--interference` mean the same thing in every diagram, whatever the colourway.
- Display is Bricolage Grotesque, reading is Literata, both in `assets/fonts` with the favicon
  beside them. `assets/` must ship with the HTML. Diagram text uses `.d-label` `.d-num` `.d-node`
  `.d-fix` and never hardcodes font-size.
- No small label above a heading, no gradient text. Both were removed on purpose.

**Fit check:** serve the repo, open `/index.html`, evaluate
`() => import('/tools/fit_check.js').then(m => m.default())`. It measures every slide at four sizes;
`problems` must be empty. Run it after any `build.py` or note change, then look at the overview.

**Access check:** same way with `/tools/a11y_check.js`: page `<main>`, keyboard reach for scrolling
diagrams and overview slides, and the overview/theme buttons that only touch screens show.

Verify rendering with the **/browse** skill (never the Chrome MCP tools) — console errors, page
overflow at 390px, wide-monitor space usage at 1920px+, and both themes.

To screenshot one diagram among several: `nth-of-type` on `<figure>` breaks when they sit in
different parent sections (it resets per parent). Tag them first —
`$B js "document.querySelectorAll('figure').forEach((f,i)=>f.id='fig-'+i)"` — then
`$B screenshot out.png --selector "#fig-N"`.

## Git conventions
- **Never add a `Co-Authored-By: Claude...` trailer** to commits in this repo.
- Commit and push after each lesson or batch of notes unless told otherwise.
- `__pycache__/`, `*.pyc`, `.DS_Store` are gitignored.
