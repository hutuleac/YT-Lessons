# YT-Lessons

**Live: [hutuleac.github.io/YT-Lessons](https://hutuleac.github.io/YT-Lessons/)**

Teaching material built from short-form video. Static HTML, no build step, no dependencies.

Companion to [YT-Knowledge](https://github.com/hutuleac/YT-Knowledge), which does research briefs
from long-form video. Different job: a brief is for recall, a lesson is for comprehension.

## The two units

**A note** (`notes/<id>.py`) is one short video, one concept. It is the durable thing — it owns its
own diagrams, numbers and sources, and it never changes when a lesson changes.

**A lesson** (`lessons/<id>.py`) is a manifest naming notes in teaching order, plus the connective
tissue between them.

A note can appear in any number of lessons. That is the whole point of the split: publish a
one-note lesson today, and when four more shorts on the same topic accumulate, recompile into a
bigger lesson without touching the original note.

## Build

```bash
python3 build.py lessons/context-engineering.py   # one lesson, plus refresh the index
python3 build.py --all                            # every lesson, plus the index
```

Writes `<lesson-id>.html`, `<lesson-id>-deck.html` and `index.html` to the repo root.

## Two outputs, one source

The page is the lesson at reading detail: `mechanism` prose, capped at a 63ch measure.

The deck is the same lesson at presenting detail: full-viewport slides paged by CSS scroll-snap,
no JavaScript. Arrow keys and `Page Down` work, and printing page-breaks between slides.

Each note becomes a run of slides — a numbered divider, its `skeleton` as bullets, a slide per
diagram, then `numbers`, `analogy` and `practice` where the note has them. `mechanism` never
appears: its paragraphs are what make the page a page, and putting them on a slide would just
rebuild the page in a worse font size. That is also why prose in `skeleton` breaks the deck.

## The concept graph is enforced

Notes declare `prerequisites`. A lesson that lists a note before one of its prerequisites fails
the build:

```
context-engineering.py: 'tool-overload' needs 'dumb-zone' first — reorder 'notes' in the lesson
```

The `builds on …` line under each section heading is rendered from that same field, so the
dependency shown to the reader is the one the build checked. A prerequisite that another lesson
teaches becomes a link to that lesson, so a lesson only has to carry its own argument.

## Notes on the notes

- `skeleton` is deck-ready: short lines, no sub-clauses. `mechanism` is the page prose. Same
  content at two levels of detail, so a future deck renderer doesn't need the schema to change.
- Diagrams are inline SVG stored on the note, using CSS custom properties for colour so they
  theme themselves in light and dark. `notes/_svg.py` generates the ones not worth hand-writing.
- Sponsor segments never make it into a note.

## Design

Illustrated editorial. Every lesson has its own colour scheme and a geometric cover (`art.py`), and
its chapter slides zoom into parts of that cover. Diagrams and reading text stay on calm paper in
light and dark. Fonts and the favicon are in `assets/`, which must be served beside the HTML.

## Gotcha

`build.py` sets `sys.dont_write_bytecode = True`. Notes and lessons are data files loaded by path,
and a stale `.pyc` will silently serve the previous version whenever an edit keeps the same byte
size within the same second — you edit a note, rebuild, and the page doesn't change. Don't remove
that line.

## The skill

`skill/youtube-lessons/` is the Claude Code skill that turns a video link into notes and a lesson:
ingesting transcripts, writing notes, drawing diagrams and covers, and checking the result. To install
it, link it into your skills folder from the repo root, so a pull also updates the skill:

```bash
ln -s "$PWD/skill/youtube-lessons" ~/.claude/skills/youtube-lessons
```
