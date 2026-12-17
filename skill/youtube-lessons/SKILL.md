---
name: youtube-lessons
version: 1.0.0
metadata:
  author: Peter <peter@example.com>
description: |
  Turn short-form videos (YouTube Shorts, Reels, TikToks, clips) into teaching material - one concept note per short, compiled into scrollable HTML lessons with inline SVG diagrams. Notes accumulate across channels and recompile into bigger lessons over time. Use when the user gives short video URLs and wants to learn from them, teach them, or build a lesson. Triggers on: youtube shorts link, "make a lesson", "teach me this", "extract the concepts", "turn these shorts into", "build a presentation from these videos".
---

# YouTube Lessons

Extract the durable idea out of a short video and file it as a **note**. Compile notes into
**lessons**. Both live in the YT-Lessons repo (`~/Projects/YT-Lessons`, remote
`hutuleac/YT-Lessons`), which renders static HTML with no build step and no dependencies.

**This is not the brief pipeline.** `yt-stocks-brain` handles long-form video and produces
a research brief for recall — conviction, tickers, source risk. This handles short-form and
produces a lesson for comprehension — mechanism, diagrams, prerequisites. Don't mix them: never
put conviction/badge/ticker vocabulary in a note, and never force a 300-word short through the
brief's theme structure.

## The two units

- **A note** (`notes/<concept-id>.py`) is one short, one concept, and the durable asset. It owns
  its own diagrams, numbers and source. It does not change when a lesson changes.
- **A lesson** (`lessons/<id>.py`) is a manifest naming notes in teaching order plus the
  connective tissue between them.

A note may appear in any number of lessons. That is the point: publish a one-note lesson today,
and absorb it into a five-note lesson later without touching the note.

**Note ids are named after the concept, never the channel or video** — `dumb-zone`, not
`pocock-3` or `sOd7svdu`. The library is cross-channel by design: a Charlie Automates short and a
Matt Pocock short covering the same idea must be able to sit in one lesson, and a later video that
sharpens a concept updates the existing note rather than creating a second one.

## Workflow

### 1. Ingest the batch

```bash
python3 <skill-folder>/ingest.py --list https://www.youtube.com/@channel/shorts --limit 40
python3 <skill-folder>/ingest.py <url|id> [<url|id> ...]
python3 <skill-folder>/ingest.py --channel https://www.youtube.com/@channel/shorts --limit 20
```

Writes cleaned `<id>.en.txt` into `./_ingest/` and prints one line per video with its word count.
`--list` shows what a channel has without downloading, so you can pick before fetching. Ingest the
whole batch in one call — never loop yt-dlp by hand.

Many videos now carry English auto-captions only as `en-orig` while the `en` track 429s;
`ingest.py` tries each track in its own call, so a "no English captions" skip is now real. Before
reaching for `local-whisper`, re-run once — a 429 is transient.

### 2. Read the transcript and find the ONE concept

A short is 200-400 words. It carries one idea, sometimes with one supporting mechanism. Do not
manufacture a second concept to fill the schema, and do not split one idea across two notes.

If a short genuinely contains two separable concepts, that is two notes — but check first that it
isn't one concept plus its consequence, which is one note.

If a short adds nothing to a note you already have, say so and write no note. A thin note costs
more than it returns.

**Long-form videos** (anything past ~5 minutes) carry several ideas, and the job is to capture
all of them, not to pick the headline. Read the *whole* transcript before writing anything. A
first pass that stops at the title idea misses most of the value: one 13-minute video yielded
one note on the first pass and three notes plus two note updates once read end to end.

Mine in this order:
1. **Inventory.** List every distinct claim, rule of thumb, figure, tool choice, warning, prompt
   wording and "when to use X vs Y" in the transcript, with where it appears.
2. **Map** each item against `ls notes/`: a new concept (own note), a sharpening of an existing
   note (paragraph + `practice` line + `also` entry there), or a detail of a concept you're
   writing now (goes into its `mechanism`/`practice`/`numbers`).
3. **Keep the nuance.** The non-obvious parts are usually the qualifiers and exceptions: when the
   speaker says a step is optional at one level and essential at another, the trick they use
   (build in A, then port to B), the prompt they actually type, what they admit it doesn't fix,
   which option they prefer and why the other isn't wrong. Those belong in the note; they are
   what a reader can't guess.
4. **Drop only** sponsor/plug segments and tips with no claim behind them (a bare shortcut).

Slides are not a constraint: a richer note makes more slides, and that is fine. Each idea still
gets one note, and each `skeleton` line still holds one claim. Depth goes into more lines and more
notes, never into longer lines. Expect a long video to produce several new notes *and* several
updates; a long video that produced one note was probably skimmed.

### 3. Write the note

Copy `<skill-folder>/NOTE_TEMPLATE.py` to `notes/<concept-id>.py`. Fields:

| Field | What goes in it |
|---|---|
| `id` | concept slug; must match the filename |
| `concept` | the named thing, in the speaker's own words where they name it |
| `one_liner` | the definition, in one sentence |
| `skeleton` | 3-5 **deck-ready** lines: short, no sub-clauses, one claim each |
| `mechanism` | 2-4 paragraphs of page prose — the causal WHY, not a restatement |
| `numbers` | every figure stated, with `value` / `unit` / `label` |
| `analogy` | the speaker's analogy verbatim, plus what it buys — or `None` |
| `practice` | what to actually do, imperative |
| `prerequisites` | note ids this cannot be understood without |
| `related` | note ids worth linking, no ordering claim |
| `diagrams` | see below; `[]` is a valid answer |
| `source` | url, channel, title, duration |
| `also` | optional list of further sources (same shape) — add one whenever a later video sharpens the note, so its claims stay attributed |

Prose fields render three inline marks: `` `code` ``, `*emphasis*`, and `[[note-id]]`, which
becomes the referenced concept's name, linked to wherever that note is taught. The build fails on
a `[[...]]` that isn't a real note.

**`skeleton` and `mechanism` are the same content at two levels of detail**, not two drafts. The
deck uses `skeleton` alone; the page uses both. Writing prose into `skeleton` breaks the deck —
and it now breaks it twice over, because the deck reveals a skeleton line at a time under the
arrow keys. A line with sub-clauses lands as a wall mid-presentation. One claim, one line.

**`mechanism` must explain, not summarise.** "Long contexts degrade performance" is a restatement.
"The model tracks every token's relationship to every other token, so tokens grow linearly while
relationships grow quadratically" is a mechanism. If the short doesn't give you a mechanism, say
so in the note rather than inventing one.

**Never fabricate `source.url` or `source.duration`.** `ingest.py` prints the real id, duration,
channel and title for everything it fetches — that's where these fields come from. If you're
writing a note from a transcript that arrived without that metadata (pasted in directly, or from
somewhere other than `ingest.py`), leave `url`/`duration` as empty strings and say so, rather than
inventing a plausible-looking channel link or a round duration. An invented URL reads as a real
citation and is worse than an admitted gap.

**Capture the speaker's hedging.** Shorts state rules of thumb confidently but often qualify them
("hotly debated", "different per model", "it will keep creeping up"). The qualifier belongs in the
note — a threshold presented as settled fact is the most likely thing to age badly.

**Prerequisites are the highest-value field and the easiest to get wrong.** Before writing one,
list the existing notes (`ls notes/`) and check whether this short references a concept already
filed. The dumb zone was defined in one Pocock short and used as the cure in another — that edge
is what makes the library compound instead of being a pile. The build validates that every id
resolves to a real note, so a typo fails loudly rather than rendering "builds on dmub-zone".

**Sponsor content never enters a note** — no sponsor segment, plug, or discount code, in any field.
That includes the creator's own course or community ("check out our academy") — it's a plug too.

**When a new video contradicts an existing note, reconcile — don't overwrite.** Add a paragraph
naming who said what and when ("Boris said in January…; by autumn he said…"), rewrite any
`skeleton`/`practice` line that's now wrong, and add the new video to the note's `also` list. Then
`grep -rn` the old claim across `lessons/` — a lesson's `closing` or `bridges` can still repeat it
(an `ai-employee-setup` closing kept saying "plan mode" after its own note dropped it).

**Check a relayed figure against its primary source before writing it down.** When a creator
summarises a published post, paper or benchmark, find the original (WebSearch, then the `web-fetch`
agent with specific questions) and write the note from it. Creators drop the qualifier that matters:
one video said Claude resolved "41% of the tickets"; the post said 41% of the *last five tickets in
each shift*. Two different results can also share a number (two unrelated 23% figures in that same
post). So:
- Record the original in `also` with `"duration": "article"` (an empty string leaves a stray dot).
- Where the two differ, use the source's version and say so in one sentence of `mechanism`.
- A claim the source doesn't contain is labelled as the speaker's, or left out if nothing backs it.
- Keep the source's own limits: toy benchmark, planted problems, overlapping ranges, newer model.

**Secondhand claims get attributed.** "Anthropic says X," relayed by a creator, goes in the note
as "per the video" / "as the speaker cites it", not as a fact you checked. Auto-captions also
garble names (`Churnney` → Cherny, `HiQ` → Haiku, `/ash goal` → `/goal`) — correct the ones you
can confirm, hedge the ones you can't.

### 4. Diagrams

A diagram earns its place when it shows a **mechanism** the prose can only assert: a growth curve,
a decision split, a before/after of a bounded resource. A diagram that re-states the headline in a
box is decoration — cut it.

**Match the diagram's shape to the mechanism's shape.** If the speaker is reading numbers off an
axis-and-curve chart, draw axes and points/curves — don't flatten it into a bar comparison just
because bars are simpler to lay out. A bar pair can show "A costs more than B," but it can't show
that three models trace three different curves across effort levels, which is the actual point of
a chart like that. Look at what kind of thing is being compared (two points, a curve across steps,
a before/after) before picking the shape, not after.

- Inline SVG only, stored on the note, using `var(--signal)`, `var(--interference)`, `var(--ink)`,
  `var(--muted)`, `var(--sand)`, `var(--line)`, `var(--surface-2)` so it themes in light and dark.
- Text uses the shared classes `.d-label` `.d-num` `.d-node` `.d-fix` — never hardcode font-size.
- Keep viewBox width reasonable for the content (~350-560 is comfortable). The plate never
  shrinks a diagram below its native size — on mobile it scrolls horizontally instead
  (`min-width:420px`), so a too-wide viewBox doesn't get "cramped," it just forces more
  sideways scrolling to read the whole thing. Keep it as narrow as the content allows.
- The slide shows the diagram with no card around it, scaled to fill the screen, so small layout
  faults become large ones. Keep labels off curves and lines, and keep every label inside the viewBox.
- Colour by meaning, never by lesson: `--signal` for what works, `--interference` for what costs.
  Never use the cover colours (`--g --on --a --b --c`) in a diagram.
- If a shape is illustrative rather than measured, say so in the caption.
- Always set `role="img"` and a real `aria-label` describing what the diagram shows.
- `notes/_svg.py` generates the ones not worth hand-writing (a 45-edge complete graph). Add a
  helper there rather than pasting generated markup.
- Any connector `<path>` with a bend (`M... H... V... H...`, e.g. a fan-out from one box to
  three) needs `fill="none"` — SVG fills an open path by implicitly closing it, so a bent path
  without `fill="none"` renders as a solid wedge instead of a line. A straight one-segment path
  (`M... H...` or `M... V...`) has zero area and looks fine either way, which is why this only
  bites on the more interesting diagrams. Reading the SVG source won't catch it — screenshot the
  `<figure>` (see the verify step) and actually look.

**Citing a source chart verbatim** (as opposed to a mechanism diagram you draw) is a second,
narrower case: a diagram entry can carry `"img"` (a `data:image/webp;base64,...` URI) instead of
`"svg"`. It renders in an unpadded `.plate.photo` frame instead of the themed SVG plate, since a
screenshot has its own baked-in background and shouldn't be squeezed into the SVG card style.
Compress before embedding — a raw PNG screenshot easily runs 150-200KB, and the plate never
displays wider than ~1040px, so there is no reason to ship it at full resolution:
```bash
cwebp -q 82 -resize 1000 0 source.png -o source.webp   # ~85% smaller, same visible quality
base64 -i source.webp   # paste into the note's "img" field
```
Always give it `"alt"` text describing the chart's actual data (axis labels, values, source line)
— screen readers get nothing from a themed `aria-label` on a raster image the way they do from
inline SVG.

### 5. Compile the lesson

Copy `<skill-folder>/LESSON_TEMPLATE.py` to `lessons/<id>.py`. Order `notes` in **teaching**
order, not the order you watched them. Write a `bridges` entry for each note after the first —
one sentence carrying the argument from the previous concept into this one. Bridges are what make
a lesson different from a list.

```bash
python3 build.py lessons/<id>.py    # one lesson + refresh index
python3 build.py --all              # everything
```

The build refuses a lesson that lists a note before one of its prerequisites. That error means
reorder the lesson, not edit the note.

**Adding to an existing lesson:** add the note id in the right position and rebuild. Nothing else
changes. The index sorts lessons by their `.py` mtime (newest first), so an incidental edit to an
older lesson file jumps it to the top: `cp -p` it aside first and `touch -r <copy> <lesson>`
after, unless moving it up is the point. **Splitting a lesson:** create the new lesson file listing the notes it needs; notes can
appear in both.

**Give the lesson a cover.** Covers live in the repo's `art.py`, never in the lesson file. With no
entry, a lesson automatically gets a colour scheme and a tile pattern from its id, which is fine to
ship. For a drawn one, add a function and a `COVERS` line:
- Draw the lesson's *argument*, not its topic: a bowling lane between bumpers for "Trim the rules,
  keep the walls", a frame holding more than fits for the context window.
- Flat geometry on an 800x800 field, about 8-15 shapes, coloured only with `g a b c`. No pictures,
  gradients or textures.
- Chapter slides zoom into parts of it (`CROPS`), so put something in every region.
- Pick a scheme its neighbours on the index don't use. New schemes need 4.5:1 for `on` on `g` and
  for `onc` on `c`.
- Look at it small and ask what else it looks like. First drafts read as a letter "R", a creature
  with a tail, and a megaphone.

### 6. Verify before committing

```bash
python3 build.py --all
```
then load the page and check it. Use the `/browse` skill (never the Chrome MCP tools):

```bash
$B goto file://<abs-path-to>/lesson.html
$B console --errors
$B js "document.documentElement.scrollWidth > window.innerWidth"   # must be false
$B viewport 390x844 ; $B screenshot --viewport /tmp/m.png          # then Read the png
$B viewport 1920x1080 ; $B css ".wrap" "max-width"                 # should be well over 800px

# To screenshot one diagram among several on a lesson page: nth-of-type on <figure> breaks
# when figures sit in different parent <section>s (it resets per parent). Tag them first:
$B js "document.querySelectorAll('figure').forEach((f,i)=>f.id='fig-'+i)"
$B screenshot out.png --selector "#fig-N"
```

**No `/browse`?** Use the Playwright MCP tools (still never Chrome MCP). Playwright blocks
`file://`, so serve the repo first — `python3 -m http.server 8765 --bind 127.0.0.1` in the
background — and kill it when done. Screenshots must land inside the repo (`.playwright-mcp/`);
delete that folder before committing. Shoot diagrams at 1440px+, since at 390px the plate scrolls
and the screenshot shows only its left edge. On a deck, wait ~1.5s after scrolling to a slide —
half-landed cover shapes or unrevealed steps look like a bug and aren't.

**Run the fit check, then look.** With the repo served on port 8765, open `/index.html` and evaluate
`() => import('/tools/fit_check.js').then(m => m.default())`. It measures every slide of every deck at
four sizes plus every page at phone width; `problems` must be empty. It cannot see ugly, so also open
the new deck, press O, and read the contact sheet in light and in dark. Then look at one diagram and
one half-revealed list at full size.

Checklist:
- No console errors; page-level horizontal overflow is false at both 390px and 1920px.
- Every number stated in the transcript appears in a note (or was dropped on purpose as a plug).
  Read the transcript once more, end to end, against the finished notes rather than trusting
  recall, and tick off the inventory from step 2: every item is placed or deliberately dropped.
- Diagram labels are legible at mobile width (they scroll inside the plate, they don't shrink).
- No literal `[[`, backticks or `*word*` in the built HTML (`grep -c '\[\[' *.html`) — if one
  shows, a field is bypassing `prose()` in `build.py`.
- The page renders in both themes. Both are first-class; check both.
- At a wide viewport (1920px+), the content column and boxes should visibly use most of the
  screen, not sit as a narrow strip in a sea of margin — see the Gotchas entry on `--measure`
  and `--wide` below if a new note looks stranded on a wide monitor.

Then commit and push. Repo conventions: no `Co-Authored-By` trailer, transcripts archived under
`source-data/<lesson-id>/`, repo root gains only the built `.html` and `index.html`.

## Gotchas

**`sys.dont_write_bytecode = True` in build.py is load-bearing.** Notes and lessons are data files
loaded by path, and a stale `.pyc` silently serves the previous version whenever an edit keeps the
same byte size within the same second — you edit a note, rebuild, and the page doesn't change.
Don't remove it, and if output ever looks stale, `find . -name __pycache__ -exec rm -rf {} +`.

**Diagrams scale with the plate.** SVG text is sized in user units, so a narrow viewBox renders its
text larger. `.plate svg` is capped at 940px on the page and fills the slide on the deck. If a
diagram's text looks wrong, check the viewBox, not the CSS.

**Deck motion has two failure modes worth knowing before you touch it.** The draw effect must hit only
`path`/`line`/`polyline`: on `rect`/`circle` every box falls apart into corner stubs. And it must skip
anything that already has `stroke-dasharray`, or a dashed line turns solid for good. Verify any motion
change in the overview too, not just on a slide.

**In `DECK_CSS`, every size is a multiple of `--u`, never px or vw.** `--u` is one hundredth of the
slide's own width, which is what lets overview show real miniature slides. A px or vw size looks right
full-screen and breaks in overview. Lists and figures pick their own size from text length
(`list_size()`, `number_blocks()`), so never shorten a true claim just to make it fit.

**The deck presents, it doesn't just scroll.** `<id>-deck.html` steps: → (or space) reveals one
`skeleton` line, one `practice` item, or one number at a time, dimming what's already said and
highlighting the newest, and only moves to the next slide once the list is spent. Slides
animate in on arrival: cover shapes land one after another, connectors draw themselves. All of it lives
in `DECK_CSS`/`DECK_JS` and is driven off the note's existing fields, so **a note never opts in
and never configures it**. If a deck request arrives (themes, presenter mode, a fancier format),
the answer is a `build.py` edit, never a second renderer or a per-lesson HTML file — borrowing a
keyframe or an interaction idea from an external deck tool and reimplementing it there is fine and
has been done; adding its pipeline is not.

**Don't rewrite `build.py` per lesson.** It is the renderer for every lesson, the same way
`generate.py` is in the brief repo. Per-video changes go in notes. Sitewide design changes — page
width, base type size, paragraph rhythm — are a legitimate exception and belong in `build.py`'s
`CSS`/`DECK_CSS` blocks, never worked around per-note.

**The page width is `clamp()`-based on purpose, not hardcoded.** `--measure` (prose columns) and
`--wide` (boxes, plates, lists) both scale with `vw` up to a cap, so the page keeps using more of
a wide monitor instead of hard-stopping at a fixed pixel width — a fixed max-width looks fine on a
1440px laptop and leaves the content stranded in a narrow strip on anything wider. If you touch
these, verify at 1920px+ (see the verify step above) — a regression here doesn't show up at the
390px/1440px widths people check by habit.

## The look: illustrated editorial

Chosen by the owner in December 2026 for decks presented **live**, replacing the dark mono/serif look.
`CLAUDE.md` in the repo holds the rules; these are the judgments behind them.

- **Each lesson is an issue.** Its colour scheme and cover carry the cover, chapter openers, numbers,
  quotes and actions. Diagrams and reading text stay on calm paper.
- **Write for the back row.** Slide text is for someone glancing up while a person talks: one claim per
  `skeleton` line, figures short enough to be huge, the explanation left to the reading page.
- **Put the percent sign in `unit` as `"%"`** (or `"% vs 39%"`); the renderer joins it to its figure.
- **Refused on purpose:** small labels above headings, gradient text, cards around everything, emoji as
  icons, fading every element in. Don't reintroduce them.
- **Contrast is measured, not judged by eye:** 4.5:1 for text in both themes. The old light theme
  shipped teal at 3.0:1 for months because nobody measured it.
- **`assets/` (fonts, favicon) must ship beside the HTML.** A page sent on its own falls back to
  system fonts.
- **Design-hook findings:** fix real defects in `build.py`, once, for every page. Record a deliberate
  choice with `impeccable hooks ignore-value` scoped to files, and tell the owner. Never hide a warning
  you haven't measured.
- **A new visual direction is the owner's call.** Offer two or three concrete options with a
  recommendation before touching the renderer. Fixing a defect needs no such round.
