#!/usr/bin/env python3
"""Render lessons from notes.

    python3 build.py lessons/context-engineering.py   # one lesson + refresh index
    python3 build.py --all                            # every lesson + index

A note (notes/<id>.py) is the durable unit: one short video, one concept, its own diagrams.
A lesson (lessons/<id>.py) is a manifest naming notes in teaching order. A note can appear in
any number of lessons, so a single-note lesson published today can be absorbed into a larger
one later without touching the note.

DESIGN
Illustrated editorial. Each lesson is an issue: its own colourway and a flat geometric cover
(art.py), and every chapter slide zooms into a different part of that cover. Saturated blocks
carry the covers, chapter openers, numbers and quotes; diagrams and reading text sit on a calm
paper tinted from the same hue. Bricolage Grotesque for display, Literata for reading, both in
assets/fonts. Diagrams keep one fixed pair of meanings everywhere: --signal and --interference.
Everything else (CSS, SVG, JS) is inline. Decks are built to be presented live.
"""
import html
import importlib.util
import pathlib
import re
import sys

# Notes and lessons are data files loaded by path, and a stale .pyc silently serves the previous
# version whenever an edit keeps the same byte size within the same second — you edit a note,
# rebuild, and the page doesn't change. Never write bytecode for them.
sys.dont_write_bytecode = True

import art  # noqa: E402  (after the bytecode switch, so edits to it are never served stale)

ROOT = pathlib.Path(__file__).parent
NOTES = ROOT / "notes"
LESSONS = ROOT / "lessons"


def load(path, attr):
    spec = importlib.util.spec_from_file_location(path.stem.replace("-", "_"), path)
    mod = importlib.util.module_from_spec(spec)
    sys.path.insert(0, str(path.parent))
    try:
        spec.loader.exec_module(mod)
    finally:
        sys.path.pop(0)
    return getattr(mod, attr)


def e(s):
    return html.escape(str(s), quote=False)


def prose(s, href=lambda nid: None):
    """Escape note text, then render its inline marks: `code`, *emphasis*, and [[note-id]] as the
    referenced concept's name — linked wherever `href` says that note is taught."""
    out = re.sub(r"`([^`]+)`", r"<code>\1</code>", e(s))
    out = re.sub(r"(?<![\w*])\*([^*\s][^*]*?)\*(?![\w*])", r"<em>\1</em>", out)
    def ref(m):
        name = e(load(NOTES / f"{m.group(1)}.py", "NOTE")["concept"])
        url = href(m.group(1))
        return f'<a class="ref" href="{e(url)}">{name}</a>' if url else f"<em>{name}</em>"
    return re.sub(r"\[\[([\w-]+)\]\]", ref, out)


def src_links(n):
    """The note's source, plus any later video that sharpened it (`also`), so a claim added
    from a second video stays attributed to it instead of borrowing the first one's citation."""
    return '<div class="src">' + "".join(
        f'<a href="{e(s["url"])}" target="_blank" rel="noopener">'
        f'{e(s["channel"])} &middot; {e(s["title"])} &middot; {e(s["duration"])} &#8599;</a>'
        for s in [n["source"], *(n.get("also") or [])]
    ) + "</div>"


def diagram_body(d):
    """A diagram is inline SVG (the default — themes itself) or, for citing a source
    chart verbatim, a data-URI raster image under an "img" key with "alt" text."""
    if d.get("img"):
        return f'<img src="{d["img"]}" alt="{e(d.get("alt", d["title"]))}" loading="lazy">'
    return d["svg"]


ICON = {
    "read": '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M2 8h11M8.5 3.5 13 8l-4.5 4.5" fill="none" stroke="currentColor" stroke-width="2.2"/></svg>',
    "deck": '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M3.5 2 14 8 3.5 14z" fill="currentColor"/></svg>',
    "tick": '<svg class="tickbox" viewBox="0 0 24 24" aria-hidden="true"><rect x="1.5" y="1.5" width="21" height="21" rx="5" fill="none" stroke="currentColor" stroke-width="2"/><path d="M6.5 12.5l4 4 7.5-9" fill="none" stroke="currentColor" stroke-width="3"/></svg>',
}
QUOTE_MARK = ('<svg class="mark" viewBox="0 0 70 52" aria-hidden="true">'
              '<path d="M0 52V26A26 26 0 0 1 26 0V14A12 12 0 0 0 14 26H30V52zM40 52V26A26 26 0 0 1 66 0V14A12 12 0 0 0 54 26H70V52z"/></svg>')


def head(title, css, desc=""):
    """Everything above <body>, identical for pages, decks and the index."""
    meta = f'<meta name="description" content="{html.escape(desc)}">\n' if desc else ""
    return (
        '<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width,initial-scale=1">\n'
        '<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">\n'
        '<link rel="apple-touch-icon" href="assets/icon-180.png">\n'
        f"<title>{e(title)}</title>\n{meta}<style>{css}</style>\n</head>\n"
    )


def concepts(L):
    count = len(L["notes"])
    return f"{count} concept{'s' if count > 1 else ''}"


def fit(text, steps):
    """Type size for a line of unknown length: the first (max characters, size) that holds it."""
    return next(size for limit, size in steps if len(text) <= limit)


CSS = """
@font-face{font-family:Bricolage; src:url(assets/fonts/bricolage.woff2) format("woff2");
  font-weight:400 800; font-stretch:75% 100%; font-display:swap}
@font-face{font-family:Literata; src:url(assets/fonts/literata.woff2) format("woff2");
  font-weight:400 700; font-display:swap}
@font-face{font-family:Literata; src:url(assets/fonts/literata-italic.woff2) format("woff2");
  font-weight:400 700; font-style:italic; font-display:swap}
*,*::before,*::after{box-sizing:border-box}
/* --g --on --a --b --c --onc are the lesson's colourway, set inline on <body> (or on a cover) by
   art.py. The tokens below are the calm half: paper, ink, and the two fixed diagram meanings.
   --tint is how the paper picks up the lesson's hue without any page repeating the mix. */
:root{
  --paper:#FFFFFF; --mix:1.5%; --ink:#15151C; --muted:#55555F;
  --signal:#1F45C4; --interference:#C2301A; --sand:#8A5200;
  --display:Bricolage,"Avenir Next Condensed","Helvetica Neue",Arial,sans-serif;
  --serif:Literata,"Iowan Old Style",Georgia,serif;
  --mono:ui-monospace,SFMono-Regular,"SF Mono",Menlo,Consolas,monospace;
  --measure:clamp(560px,44vw,820px);
  --wide:clamp(680px,72vw,1360px);
}
@media (prefers-color-scheme:dark){
  :root{--paper:#121217; --mix:9%; --ink:#F4F4F8; --muted:#B0B0BD;
        --signal:#8FB0FF; --interference:#FF9478; --sand:#FFCB57}
}
/* Explicit override for the deck's D-key toggle: wins over the media query either way
   because it's set after it and matches on attribute rather than system preference. */
:root[data-theme="dark"]{--paper:#121217; --mix:9%; --ink:#F4F4F8; --muted:#B0B0BD;
  --signal:#8FB0FF; --interference:#FF9478; --sand:#FFCB57}
:root[data-theme="light"]{--paper:#FFFFFF; --mix:1.5%; --ink:#15151C; --muted:#55555F;
  --signal:#1F45C4; --interference:#C2301A; --sand:#8A5200}
body{
  --void:color-mix(in oklab,var(--g) var(--mix),var(--paper));
  --surface:var(--void);
  --surface-2:color-mix(in oklab,var(--g) 9%,color-mix(in oklab,var(--ink) 5%,var(--paper)));
  --line:color-mix(in oklab,var(--ink) 34%,var(--void));
  margin:0; background:var(--void); color:var(--ink);
  font-family:var(--serif); font-size:clamp(18px,.55vw + 14px,22px); line-height:1.6;
  -webkit-font-smoothing:antialiased;
}
html{-webkit-text-size-adjust:100%}
::selection{background:var(--g); color:var(--on)}
.wrap{max-width:var(--measure); margin:0 auto; padding:0 22px}
h1,h2,h3{font-family:var(--display); font-weight:800; font-stretch:82%; letter-spacing:-.022em;
  line-height:1; margin:0; text-wrap:balance}
p{margin:0 0 1.35em}
a{color:inherit; text-underline-offset:.18em; text-decoration-thickness:.07em}
a:focus-visible,button:focus-visible,.plate:focus-visible{outline:3px solid currentColor; outline-offset:4px}
code{font-family:var(--mono); font-size:.84em; background:color-mix(in oklab,currentColor 11%,transparent);
  padding:.08em .32em; border-radius:4px; overflow-wrap:anywhere}
.art{display:block; width:100%; height:100%}

/* ---- masthead: the cover ---- */
.cover{background:var(--g); color:var(--on); display:grid; grid-template-columns:1.1fr .9fr; min-height:min(86vh,900px)}
.cover>div{padding:clamp(28px,5vw,84px); display:flex; flex-direction:column; justify-content:center; gap:26px}
.cover h1{font-size:clamp(40px,5.2vw,88px)}
.cover p{margin:0; max-width:38em}
.cover .standfirst{font-size:1.12em; line-height:1.5}
.cover .audience{font-size:.88em}
.home{display:inline-flex; align-items:center; gap:10px; font:700 17px/1 var(--display); text-decoration:none; margin-bottom:auto}
.home img{display:block; width:30px; height:30px; border-radius:7px}
.cover .meta{font:600 16px/1.3 var(--display); margin-top:auto}

/* ---- progress rail ---- */
.rail{position:fixed; left:0; top:0; bottom:0; width:6px; z-index:50}
.rail i{display:block; width:100%; height:0; background:var(--g)}
.rail.deep i{background:var(--interference)}
.rail b{position:absolute; left:16px; font:600 13px/1 var(--display); color:var(--muted);
  white-space:nowrap; transform:translateY(-50%); opacity:0; transition:opacity .2s}
.rail.on b{opacity:1}
@media (max-width:1100px){.rail{display:none}}

/* ---- concept sections ---- */
section{padding:clamp(64px,10vh,120px) 0 0}
.bridge{font-size:1.1em; line-height:1.5; color:var(--muted); font-style:italic;
  max-width:var(--measure); margin:clamp(64px,10vh,120px) auto 0; padding:0 22px}
.bridge + section{padding-top:30px}
.chead{margin-bottom:36px}
.chead h2{font-size:clamp(34px,4.2vw,64px); margin-bottom:20px}
.oneline{font-size:1.18em; line-height:1.45; margin:0 0 14px}
.chain{font:500 16px/1.4 var(--display); color:var(--muted); margin:0}
.chain a{color:var(--ink)}

/* ---- numbers ---- */
.figs{display:grid; grid-template-columns:repeat(auto-fit,minmax(min(100%,230px),1fr)); gap:10px;
  margin:44px auto; padding:0 22px; max-width:var(--wide)}
.fig{background:var(--surface-2); padding:22px 22px 24px; border-radius:12px}
.fig:first-child{background:var(--g); color:var(--on)}
.fig b{display:block; font:800 clamp(30px,2.9vw,46px)/1 var(--display); font-stretch:80%; letter-spacing:-.02em}
.fig i{display:block; font:700 16px/1.2 var(--display); margin-top:4px; font-style:normal}
.fig i:empty{display:none}
.fig span{display:block; font:500 16px/1.4 var(--display); margin-top:12px}

/* ---- diagrams ---- */
figure{margin:56px auto; max-width:var(--wide); padding:0 22px}
figcaption{margin-bottom:20px; max-width:46em}
figcaption b{display:block; font:800 clamp(22px,2vw,30px)/1.1 var(--display); font-stretch:84%; letter-spacing:-.015em; margin-bottom:8px}
figcaption span{display:block; font:500 17px/1.45 var(--display); color:var(--muted)}
.plate{border-top:3px solid var(--ink); border-bottom:1px solid var(--line); padding:34px 0 30px; overflow-x:auto}
/* Below ~470px the diagrams would shrink until their labels overflow their own boxes, so they
   scroll inside the plate instead. SVG text scales with the plate, so the cap is set high. */
.plate svg{display:block; width:100%; min-width:420px; max-width:940px; margin:0 auto; height:auto; overflow:visible}
/* A source chart is a citation, not a themed diagram: it keeps its own baked-in background. */
.plate.photo{padding:0; border:0}
.plate.photo img{display:block; width:100%; height:auto; border-radius:12px}
.d-label{font:500 11px var(--display); fill:color-mix(in oklab,var(--ink) 82%,var(--void)); letter-spacing:.01em}
.d-num{font:700 12px var(--display); fill:var(--sand)}
.d-node{font:600 12.5px var(--display); fill:var(--ink)}
.d-fix{font:700 12.5px var(--display); fill:var(--signal)}

/* ---- analogy ---- */
.analogy{background:var(--c); color:var(--onc); margin:64px 0; padding:clamp(44px,8vh,90px) 22px}
.analogy>*{max-width:var(--wide); margin:0 auto; display:block}
.analogy q{quotes:none; font:700 clamp(27px,3.3vw,52px)/1.12 var(--display); font-stretch:86%; letter-spacing:-.018em; text-wrap:balance}
.analogy p{margin-top:24px; font-size:1em}

/* ---- practice ---- */
.do{max-width:var(--wide); margin:56px auto 0; padding:0 22px}
.do>div{background:var(--g); color:var(--on); padding:clamp(26px,3.4vw,52px); border-radius:16px}
.do h3{font-size:clamp(28px,2.8vw,42px); margin-bottom:24px}
.do ul{margin:0; padding:0; list-style:none; display:grid; grid-template-columns:repeat(auto-fit,minmax(min(100%,400px),1fr)); gap:0 48px}
.do li{font:500 18px/1.42 var(--display); padding:16px 0 16px 38px; position:relative;
  border-top:1px solid color-mix(in oklab,var(--on) 40%,var(--g))}
.tickbox{position:absolute; left:0; top:17px; width:22px; height:22px}

/* ---- source ---- */
.src{max-width:var(--wide); margin:20px auto 0; padding:0 22px; display:flex; flex-wrap:wrap; gap:2px 0;
  font:500 12.5px/1.5 var(--display); color:var(--muted)}
.src::before{content:"Sources"; font-weight:700; margin-right:8px}
.src a{color:inherit; text-decoration:none}
.src a:not(:last-child)::after{content:"·"; margin:0 8px}
.src a:hover{color:var(--ink); text-decoration:underline}

/* ---- closing ---- */
.close{background:var(--g); color:var(--on); margin-top:clamp(80px,12vh,140px); display:grid; grid-template-columns:.8fr 1.2fr}
.close>div{padding:clamp(48px,8vw,120px) clamp(28px,5vw,84px)}
.close h2{font-size:clamp(36px,4.6vw,76px); margin-bottom:24px}
.close p{font-size:1.12em; max-width:36em; margin:0 0 30px}
.close .art{max-height:640px}
.go{display:inline-flex; align-items:center; gap:9px; font:700 17px/1 var(--display); text-decoration:none;
  padding:14px 20px; border-radius:999px; border:2px solid currentColor; transition:background .2s,color .2s}
.go svg{width:15px; height:15px}
.go-read{background:var(--on); color:var(--g); border-color:var(--on)}
.go-read:hover{background:transparent; color:var(--on)}
.go-deck:hover{background:var(--on); color:var(--g)}
.goes{display:flex; flex-wrap:wrap; gap:10px}
@media (max-width:820px){
  .cover,.close{grid-template-columns:1fr; min-height:0}
  .cover .art{height:74vw; order:-1}
  .close .art{display:none}
}
@media (prefers-reduced-motion:reduce){*{transition:none!important; scroll-behavior:auto!important}}
"""

# The deck is the lesson at presenting detail. It reads the slide-shaped fields — `skeleton`,
# `numbers`, `analogy`, `practice`, `diagrams` — and never `mechanism`, whose paragraphs would
# turn a slide back into the page.
#
# Every size is a multiple of --u, one hundredth of the slide's own width (container units, not
# vw). That is what lets overview show real miniature slides: shrink the box and the type shrinks
# with it. Nothing in here may use a bare px or vw size, or thumbnails break.
DECK_CSS = """
html{scroll-snap-type:y mandatory; scroll-behavior:smooth; scrollbar-width:none}
html::-webkit-scrollbar{display:none}
.slide{height:100dvh; scroll-snap-align:start; scroll-snap-stop:always; position:relative;
  overflow:hidden; container-type:size; padding:0; background:var(--void); color:var(--ink)}
.slide>*{--u:min(1cqw,1.7778cqh)}
.in{position:absolute; inset:0 0 calc(var(--u)*4.6)}
.slide p{margin:0}

/* ---- folio: lesson, steps left on this slide, slide number ---- */
.folio{position:absolute; left:calc(var(--u)*4.5); right:calc(var(--u)*4.5); bottom:0; height:calc(var(--u)*4.6);
  display:flex; align-items:center; gap:calc(var(--u)*2); font:600 calc(var(--u)*1.15)/1 var(--display); z-index:3}
.folio span{flex:1; white-space:nowrap; overflow:hidden; text-overflow:ellipsis; line-height:1.4}
.folio s{text-decoration:none; font-variant-numeric:tabular-nums; flex:1; text-align:right}
.dots{display:flex; gap:calc(var(--u)*.55)}
.dots i{width:calc(var(--u)*.75); height:calc(var(--u)*.75); border-radius:50%; border:calc(var(--u)*.14) solid currentColor}
.dots i.on{background:currentColor}

/* ---- grounds ---- */
.k-title,.k-section,.k-close,.k-quote{background:var(--g); color:var(--on)}
.k-do{background:var(--c); color:var(--onc)}

/* ---- cover, chapter and closing: art on one side, words on the other ---- */
.k-title .in,.k-close .in,.k-section .in{display:grid; grid-template-columns:54% 46%; bottom:0}
.k-title .words,.k-close .words,.k-section .words{padding:calc(var(--u)*4.5) calc(var(--u)*3.5) calc(var(--u)*6) calc(var(--u)*4.5);
  display:flex; flex-direction:column; justify-content:center; gap:calc(var(--u)*2.2); min-width:0}
.k-title .folio,.k-close .folio,.k-section .folio{right:calc(46cqw + var(--u)*3.5)}
.frame{overflow:hidden; min-width:0; min-height:0; position:relative}
.frame .art{position:absolute; inset:0}
.k-title h1{font-size:calc(var(--u)*var(--fs,6.4)); line-height:.96}
.lead{font-size:calc(var(--u)*1.75); line-height:1.42; text-wrap:pretty}
.k-title .audience{font-size:calc(var(--u)*1.35); line-height:1.45}
.k-close h2{font-size:calc(var(--u)*5.4)}
.k-close .lead{font-size:calc(var(--u)*2)}
.k-section .in{grid-template-columns:38% 62%}
.k-section .words{padding-left:calc(var(--u)*5)}
.k-section .folio{left:calc(38cqw + var(--u)*5); right:calc(var(--u)*4.5)}
.k-section h2{font-size:calc(var(--u)*6.2); line-height:.98}
.k-section .lead{font-size:calc(var(--u)*2.15)}
.k-section .idx{position:absolute; z-index:2; left:calc(var(--u)*2.6); bottom:calc(var(--u)*2.6); margin:0;
  min-width:calc(var(--u)*9); height:calc(var(--u)*9); display:grid; place-items:center; border-radius:50%;
  background:var(--on); color:var(--g); font:800 calc(var(--u)*5.2)/1 var(--display); font-stretch:80%}
/* Credit, not content: a faint footnote pinned under the chapter's words. */
.slide .src::before,.slide .src a::after{content:none}
.slide .src{display:grid; color:inherit; position:absolute; left:calc(38cqw + var(--u)*5); right:calc(var(--u)*4.5); bottom:calc(var(--u)*4.8);
  max-width:none; margin:0; padding:0; gap:calc(var(--u)*.2)}
.slide .src a{font-size:calc(var(--u)*.85); color:inherit; text-decoration:none; display:block; max-width:100%;
  white-space:nowrap; overflow:hidden; text-overflow:ellipsis}

/* ---- the points: concept held on a block at the left, lines arriving at the right ---- */
.k-bullets .in{display:grid; grid-template-columns:30% 70%; bottom:0}
.k-bullets .folio{left:calc(30cqw + var(--u)*4)}
.k-bullets .side{background:var(--g); color:var(--on); position:relative; overflow:hidden; padding:calc(var(--u)*3.6) calc(var(--u)*2.6)}
.k-bullets .side h2{font-size:calc(var(--u)*3.3); line-height:1.02; position:relative; z-index:1}
.k-bullets .side .art{position:absolute; left:0; right:0; bottom:0; height:calc(var(--u)*26)}
.bul{list-style:none; margin:0; padding:calc(var(--u)*3) calc(var(--u)*4.5) calc(var(--u)*5.4) calc(var(--u)*4);
  display:flex; flex-direction:column; justify-content:center; gap:calc(var(--u)*var(--fs)*.7)}
.bul li{font:700 calc(var(--u)*var(--fs))/1.16 var(--display); font-stretch:88%; letter-spacing:-.015em; text-wrap:balance}
.bul li span{padding:.04em .2em .08em; margin-left:-.2em; border-radius:.14em;
  -webkit-box-decoration-break:clone; box-decoration-break:clone;
  background:linear-gradient(var(--g),var(--g)) no-repeat 0 0/0 100%}

/* ---- diagrams: no card, the slide is the plate ---- */
.k-figs figure{margin:0; max-width:none; height:100%; display:flex; flex-direction:column;
  padding:calc(var(--u)*3.4) calc(var(--u)*4.5) 0}
.k-figs figcaption{margin:0; max-width:none; display:grid; grid-template-columns:1fr 1fr; gap:calc(var(--u)*4); align-items:end;
  padding-bottom:calc(var(--u)*1.6); border-bottom:calc(var(--u)*.28) solid var(--g)}
.k-figs figcaption b{font-size:calc(var(--u)*3.1); line-height:1.3; margin:0; text-wrap:balance}
.k-figs figcaption span{font-size:calc(var(--u)*1.4); line-height:1.4; color:var(--ink)}
.k-figs .plate{flex:1; min-height:0; border:0; padding:calc(var(--u)*2) 0 calc(var(--u)*.6); overflow:visible}
.k-figs .plate svg{width:100%; height:100%; max-width:none; min-width:0}
.k-figs .plate.photo{display:grid; place-items:center}
.k-figs .plate.photo img{width:auto; max-width:100%; height:100%; min-height:0; object-fit:contain; border-radius:calc(var(--u)*.8)}
.map .d-node{font-size:16px; font-weight:700}
.map .d-num{font-size:15px}

/* ---- numbers: the figures are the slide, edge to edge ---- */
.k-nums .in{bottom:calc(var(--u)*4.6)}
.nums{height:100%; display:grid; grid-template-columns:repeat(var(--cols),1fr); grid-auto-rows:1fr}
.nums div{padding:calc(var(--u)*3.2); display:flex; flex-direction:column; justify-content:flex-end; min-width:0}
.nums div:nth-child(4n+1){background:var(--g); color:var(--on)}
.nums div:nth-child(4n+2){background:var(--c); color:var(--onc)}
.nums div:nth-child(4n+3){background:var(--surface-2)}
.nums div:nth-child(4n){background:var(--on); color:var(--g)}
.nums .wide{grid-column:span 2}
.nums b{font:800 calc(var(--u)*var(--fs))/.92 var(--display); font-stretch:78%; letter-spacing:-.035em; white-space:nowrap}
.nums i{font:700 calc(var(--u)*2)/1.1 var(--display); font-style:normal; margin-top:calc(var(--u)*.6)}
.nums i:empty{display:none}
.nums span{font:500 calc(var(--u)*1.7)/1.3 var(--display); margin-top:calc(var(--u)*1.3); max-width:30em; text-wrap:pretty}
.nums.dense div{padding:calc(var(--u)*2)}
.nums.dense i{font-size:calc(var(--u)*1.5)}
.nums.dense span{font-size:calc(var(--u)*1.3); margin-top:calc(var(--u)*.8)}

/* ---- quote ---- */
.k-quote .in{display:flex; flex-direction:column; justify-content:center; gap:calc(var(--u)*2.6); padding:calc(var(--u)*3) calc(var(--u)*8)}
.k-quote .mark{width:calc(var(--u)*7); height:calc(var(--u)*5.2); fill:var(--a)}
.k-quote q{quotes:none; font:800 calc(var(--u)*var(--fs))/1.06 var(--display); font-stretch:84%; letter-spacing:-.022em; text-wrap:balance}
.k-quote p{font-size:calc(var(--u)*1.75); line-height:1.42; max-width:48em}

/* ---- what to do ---- */
.k-do .in{display:grid; grid-template-columns:24% 1fr; gap:calc(var(--u)*4); padding:calc(var(--u)*4.5) calc(var(--u)*4.5) 0}
.k-do h2{font-size:calc(var(--u)*5.4); line-height:.94}
.acts{list-style:none; margin:0; padding:0; display:flex; flex-direction:column; justify-content:center}
.acts li{font:600 calc(var(--u)*var(--fs))/1.26 var(--display); position:relative; padding:.66em 0 .66em 2.15em;
  border-top:calc(var(--u)*.12) solid color-mix(in oklab,var(--onc) 38%,var(--c)); text-wrap:pretty}
.acts li:first-child{border-top:0}
.acts .tickbox{width:1.22em; height:1.22em; top:.68em}

/* ---- progressive reveal: the arrow keys walk a list item at a time, then move on ----
   Gated on html.reveal, which the deck script adds at load: if the script never runs, every
   step stays visible instead of the deck rendering as a set of empty slides. A step holds its
   box from the start and only its ink arrives, so the list never reflows under the audience.
   The newest step is marked (a highlighter stroke, a filled tick); the rest step back. */
html.reveal .step{opacity:0}
html.reveal .step.on{opacity:1; transition:opacity .25s}
html.reveal .bul .step.on{color:var(--muted)}
html.reveal .bul .step.now{color:var(--on)}
html.reveal .bul .step.now span{background-size:100% 100%; transition:background-size .5s var(--ease)}
html.reveal .acts .step.on{opacity:.72}
html.reveal .acts .step.now{opacity:1}
.tickbox path{stroke-dasharray:30; stroke-dashoffset:0}
html.reveal .acts .step .tickbox path{stroke-dashoffset:30}
html.reveal .acts .step.on .tickbox path{stroke-dashoffset:0; transition:stroke-dashoffset .45s var(--ease) .12s}
html.reveal .nums .step{opacity:1; clip-path:inset(100% 0 0 0)}
html.reveal .nums .step.on{clip-path:inset(0); transition:clip-path .55s var(--ease)}

/* ---- arrival ----
   One gesture: the cover assembles. Its shapes land one after another when a cover, chapter or
   closing slide arrives, and connectors draw themselves on diagrams. Keyed to .seen, which the
   script adds on arrival, so nothing moves in overview, in print, or with motion turned off. */
:root{--ease:cubic-bezier(.16,1,.3,1)}
@keyframes land{from{opacity:0; transform:translateY(16%) scale(.86)} to{opacity:1; transform:none}}
@keyframes draw{from{stroke-dashoffset:900} to{stroke-dashoffset:0}}
@keyframes show{from{opacity:0} to{opacity:1}}
.sh{transform-box:fill-box; transform-origin:50% 100%}
html.reveal .slide.seen .sh{animation:land .75s var(--ease) calc(var(--i)*45ms) both}
/* Only path/line/polyline draw: the same dash trick on rect or circle dismantles every box into
   corner stubs, which reads as a broken render. A line that is already dashed fades in instead,
   because animating its dash array would turn it solid for good. */
html.reveal .k-figs.seen .plate svg :is(path,line,polyline):not([stroke-dasharray]){stroke-dasharray:900; animation:draw 1.1s var(--ease) .1s both}
html.reveal .k-figs.seen .plate svg [stroke-dasharray]{animation:show .6s ease .5s both}

/* ---- portrait phones: same slides, stacked, each as tall as its content ---- */
@media (max-aspect-ratio:1/1){
  html{scroll-snap-type:none}
  html:not(.overview) .slide{container-type:inline-size; height:auto; display:flex; flex-direction:column}
  html:not(.overview) .slide>*{--u:2.15cqw}
  html:not(.overview) .in{position:static; flex:1; padding-bottom:0}
  html:not(.overview) .folio{position:static; margin:0 calc(var(--u)*3); height:calc(var(--u)*6)}
  html:not(.overview) :is(.k-title,.k-close,.k-section,.k-bullets) .in{grid-template-columns:1fr; grid-template-rows:auto 1fr}
  html:not(.overview) .frame{height:72cqw; order:-1}
  html:not(.overview) .words{justify-content:flex-start!important; padding:calc(var(--u)*3)!important}
  html:not(.overview) .k-bullets .side{padding:calc(var(--u)*3)}
  html:not(.overview) .k-bullets .side .art{display:none}
  html:not(.overview) .bul{padding:calc(var(--u)*3)}
  html:not(.overview) .nums{grid-template-columns:1fr; height:100%}
  html:not(.overview) .nums .wide{grid-column:auto}
  html:not(.overview) .nums b{font-size:calc(var(--u)*min(var(--fs),8)); white-space:normal}
  html:not(.overview) .k-quote .in{padding:calc(var(--u)*3)}
  html:not(.overview) .k-quote q{font-size:calc(var(--u)*3.6)}
  html:not(.overview) .k-do .in{grid-template-columns:1fr; gap:calc(var(--u)*2); padding:calc(var(--u)*3); align-content:start}
  html:not(.overview) .k-figs figure{padding:calc(var(--u)*3)}
  html:not(.overview) .k-figs figcaption{grid-template-columns:1fr; gap:calc(var(--u)*1)}
  html:not(.overview) .k-figs .plate{overflow-x:auto; flex:none}
  html:not(.overview) .k-figs .plate svg{min-width:560px; height:auto}
}

/* ---- touch screens have no O or D key, so they get two buttons ---- */
.touch{position:fixed; top:10px; right:10px; z-index:10; display:none; gap:8px; transition:transform .2s var(--ease)}
/* Out of the way while reading down, back on the first swipe up, so they never sit on a title. */
.touch.away:not(:focus-within){transform:translateY(-70px)}
.touch button{width:44px; height:44px; display:grid; place-items:center; padding:0; border-radius:12px;
  border:1px solid var(--line); background:var(--paper); color:var(--ink); cursor:pointer}
.touch svg{width:20px; height:20px}
@media (any-pointer:coarse){.touch{display:flex} html.overview.reveal body{padding-top:64px}}

/* ---- overview: O turns the deck into a contact sheet, click jumps and exits ---- */
html.overview{scroll-snap-type:none}
html.overview body{display:grid; grid-template-columns:repeat(auto-fill,minmax(min(100%,270px),1fr)); gap:16px; padding:16px;
  align-content:start; min-height:100dvh; background:var(--paper)}
html.overview .slide{height:auto; aspect-ratio:16/9; cursor:pointer; border-radius:8px; scroll-snap-align:none}
html.overview .slide:hover,html.overview .slide.here{outline:3px solid var(--ink); outline-offset:3px}
html.overview .step,html.overview .nums .step{opacity:1!important; clip-path:none!important}
html.overview .bul .step{color:inherit!important}
html.overview .bul .step span{background:none!important}
html.overview .tickbox path{stroke-dashoffset:0!important}
html.overview *{animation:none!important; transition:none!important}
html.overview .slide *{pointer-events:none}

@media (prefers-reduced-motion:reduce){html.reveal *{animation:none!important; transition:none!important}}
@media print{
  @page{size:1280px 720px; margin:0}
  html{scroll-snap-type:none}
  *{print-color-adjust:exact; -webkit-print-color-adjust:exact}
  .step,.nums .step{opacity:1!important; clip-path:none!important}
  .bul .step{color:inherit!important}
  .bul .step span{background:none!important}
  .slide *{animation:none!important; transition:none!important}
  .tickbox path{stroke-dashoffset:0!important}
  .dots,.touch{display:none}
  .slide{height:720px; break-after:page}
}
"""

# F fullscreen, D theme, O overview grid, Left/Right (or a clicker's PageUp/PageDown) step or move. Native scroll-snap already
# does the scrolling; this just points it at the right slide and toggles two classes.
#
# Right steps through the `.step` items on the current slide before advancing, so a list arrives
# a line at a time. Two rules keep that from ever showing a blank slide: arriving forward starts
# a slide at zero steps, arriving backward starts it fully revealed, and any slide reached by
# scrolling or by clicking an overview card reveals everything (only the arrows present).
DECK_JS = """
(function(){
  var slides=Array.prototype.slice.call(document.querySelectorAll('.slide'));
  function current(){
    var y=scrollY+innerHeight/2;
    for(var i=slides.length-1;i>=0;i--) if(slides[i].offsetTop<=y) return i;
    return 0;
  }
  function steps(s){ return Array.prototype.slice.call(s.querySelectorAll('.step')) }
  function mark(list,n){
    Array.prototype.forEach.call(list,function(el,i){
      el.classList.toggle('on', i<n); el.classList.toggle('now', i===n-1);
    });
  }
  function reveal(s,n){ mark(steps(s),n); mark(s.querySelectorAll('.dots i'),n) }
  function shown(s){ var c=0; steps(s).forEach(function(el){ if(el.classList.contains('on')) c++ }); return c }
  var target=-1;  // slide an arrow key is scrolling toward, so the scroll handler leaves it alone
  function go(i,full){
    i=Math.max(0,Math.min(slides.length-1,i));
    target=i;
    reveal(slides[i], full?steps(slides[i]).length:0);
    slides[i].scrollIntoView({behavior:'smooth'});
  }
  function next(){
    var s=slides[current()], k=shown(s);
    if(k<steps(s).length) reveal(s,k+1); else go(current()+1,false);
  }
  function prev(){
    var s=slides[current()], k=shown(s);
    if(k>0) reveal(s,k-1); else go(current()-1,true);
  }
  document.documentElement.classList.add('reveal');
  // Step dots live in the bottom bar next to the counter, built from whatever steps the slide has,
  // so a slide with none shows none and the renderer never has to know they exist.
  slides.forEach(function(s){
    var n=steps(s).length; if(!n) return;
    var d=document.createElement('div'); d.className='dots';
    for(var i=0;i<n;i++) d.appendChild(document.createElement('i'));
    var tick=s.querySelector('.folio');
    if(tick) tick.insertBefore(d, tick.lastElementChild);
  });
  // Arrival animations run once per slide, the first time it is actually on screen.
  if(window.IntersectionObserver){
    var io=new IntersectionObserver(function(es){
      es.forEach(function(en){ if(en.isIntersecting) en.target.classList.add('seen') });
    },{threshold:0.55});
    slides.forEach(function(s){ io.observe(s) });
  } else slides.forEach(function(s){ s.classList.add('seen') });
  var theme='dark';
  function setTheme(t){
    theme=t;
    document.documentElement.setAttribute('data-theme',t);
    try{ localStorage.setItem('deck-theme',t) }catch(e){}
  }
  try{
    var saved=localStorage.getItem('deck-theme');
    if(saved) setTheme(saved);
    else if(matchMedia('(prefers-color-scheme:light)').matches) theme='light';
  }catch(e){}
  function inOverview(){ return document.documentElement.classList.contains('overview') }
  // In overview every slide is a button: focusable, named, and its own links out of the tab order.
  function overview(on){
    var i=current();
    document.documentElement.classList.toggle('overview',on);
    slides.forEach(function(s,n){
      s.classList.toggle('here',on&&n===i);
      Array.prototype.forEach.call(s.children,function(c){ c.inert=on });
      if(on){
        var h=s.querySelector('h1,h2,h3,figcaption b,q');
        s.setAttribute('tabindex','0'); s.setAttribute('role','button');
        s.setAttribute('aria-label','Slide '+(n+1)+(h?': '+h.textContent.trim():''));
      } else ['tabindex','role','aria-label'].forEach(function(a){ s.removeAttribute(a) });
    });
    if(on) slides[i].focus(); else slides[i].scrollIntoView();
  }
  function open(s){
    overview(false);
    reveal(s, steps(s).length);
    s.scrollIntoView();
  }
  slides.forEach(function(s){ s.addEventListener('click',function(){ if(inOverview()) open(s) }) });
  var touch=document.createElement('div'); touch.className='touch';
  [['overview','All slides',function(){ overview(!inOverview()) },
    '<path fill="currentColor" d="M3 3h8v8H3zm10 0h8v8h-8zM3 13h8v8H3zm10 0h8v8h-8z"/>'],
   ['theme','Light or dark',function(){ setTheme(theme==='dark'?'light':'dark') },
    '<circle cx="12" cy="12" r="8" fill="none" stroke="currentColor" stroke-width="2"/><path fill="currentColor" d="M12 4a8 8 0 0 1 0 16z"/>']
  ].forEach(function(b){
    var el=document.createElement('button');
    el.type='button'; el.setAttribute('data-act',b[0]); el.setAttribute('aria-label',b[1]);
    el.innerHTML='<svg viewBox="0 0 24 24" aria-hidden="true">'+b[3]+'</svg>';
    el.addEventListener('click',b[2]);
    touch.appendChild(el);
  });
  document.body.appendChild(touch);
  var lastY=scrollY;
  addEventListener('scroll',function(){
    if(Math.abs(scrollY-lastY)<8) return;
    touch.classList.toggle('away', scrollY>lastY && scrollY>40);
    lastY=scrollY;
  },{passive:true});
  var settled=current(), tid;
  addEventListener('scroll',function(){
    clearTimeout(tid);
    tid=setTimeout(function(){
      var i=current();
      if(i!==settled){ if(i!==target) reveal(slides[i], steps(slides[i]).length); settled=i }
    },140);
  },{passive:true});
  addEventListener('keydown',function(e){
    if(e.metaKey||e.ctrlKey||e.altKey) return;
    var k=e.key.toLowerCase();
    if((k==='enter'||k===' ')&&e.target.closest){
      if(e.target.closest('a,button')) return;  // let the control do its own job
      if(inOverview()&&e.target.classList.contains('slide')){ e.preventDefault(); open(e.target); return }
    }
    if(k==='arrowright'||k==='pagedown'||k===' '){ e.preventDefault(); next() }
    else if(k==='arrowleft'||k==='pageup'){ e.preventDefault(); prev() }
    else if(k==='f'){
      if(document.fullscreenElement) document.exitFullscreen();
      else document.documentElement.requestFullscreen()
    }
    else if(k==='d'){ setTheme(theme==='dark'?'light':'dark') }
    else if(k==='o'){ overview(!inOverview()) }
  });
})();
"""

PLATE_JS = """
(function(){
  function u(){
    Array.prototype.forEach.call(document.querySelectorAll('.plate'),function(p){
      if(p.scrollWidth>p.clientWidth+1){
        p.setAttribute('tabindex','0'); p.setAttribute('role','group');
        p.setAttribute('aria-label','Diagram, scrolls sideways');
      } else ['tabindex','role','aria-label'].forEach(function(a){ p.removeAttribute(a) });
    });
  }
  addEventListener('resize',u); addEventListener('load',u); u();
})();
"""

RAIL_JS = """
(function(){
  var r=document.getElementById('rail'),f=r.firstElementChild,t=r.lastElementChild;
  function u(){
    var h=document.documentElement,
        m=(h.scrollHeight-h.clientHeight)||1,
        p=Math.min(1,Math.max(0,(h.scrollTop||document.body.scrollTop)/m));
    f.style.height=(p*100)+'%';
    if(t!==f){
      t.style.top=(4+p*92)+'%';
      t.textContent=p<0.72?'smart zone':'dumb zone';
      r.classList.toggle('deep',p>=0.72);
    }
    r.classList.toggle('on',p>0.02);
  }
  addEventListener('scroll',u,{passive:true}); addEventListener('resize',u); u();
})();
"""


def lesson_index():
    """note id -> id of a lesson that teaches it, so an out-of-lesson prerequisite can link out.

    A lesson carries its own argument; pulling in a whole prerequisite chain just to satisfy the
    'builds on' line is what turns two lessons into the same lesson.
    """
    where = {}
    for p in sorted(LESSONS.glob("*.py")):
        L = load(p, "LESSON")
        for nid in L["notes"]:
            where.setdefault(nid, L["id"])
    return where


def render_note(n, idx, total, bridge, here, where):
    def href(nid):
        if nid in here:
            return f"#{nid}"
        return f"{where[nid]}.html#{nid}" if nid in where else None

    o = []
    if bridge:
        o.append(f'<p class="bridge">{prose(bridge, href)}</p>')
    o.append(f'<section id="{e(n["id"])}">')

    # Structural device: the prerequisite chain, which is real data from the note.
    parts = []
    for p in n.get("prerequisites") or []:
        name = e(load(NOTES / f"{p}.py", "NOTE")["concept"])
        # Taught elsewhere: link out rather than dragging the note into this lesson.
        parts.append(f'<a href="{href(p)}">{name}</a>' if href(p) else name)
    chain = f'Builds on {", ".join(parts)}' if parts else "Stands on its own"
    o.append('<div class="wrap"><div class="chead">')
    o.append(f'<h2>{e(n["concept"])}</h2>')
    o.append(f'<p class="oneline">{prose(n["one_liner"], href)}</p>')
    o.append(f'<p class="chain">Concept {idx} of {total}. {chain}.</p>')
    o.append("</div></div>")

    o.append('<div class="wrap">')
    for p in n.get("mechanism", []):
        o.append(f"<p>{prose(p, href)}</p>")
    o.append("</div>")

    figs = n.get("numbers") or []
    if figs:
        o.append('<div class="figs">')
        for f in figs:
            value, unit = figure(f)
            o.append(
                f'<div class="fig"><b>{e(value)}</b>'
                f'<i>{e(unit)}</i><span>{e(f["label"])}</span></div>'
            )
        o.append("</div>")

    for d in n.get("diagrams") or []:
        plate_cls = "plate photo" if d.get("img") else "plate"
        o.append(
            f'<figure><figcaption><b>{e(d["title"])}</b><span>{prose(d["caption"])}</span></figcaption>'
            f'<div class="{plate_cls}">{diagram_body(d)}</div></figure>'
        )

    a = n.get("analogy")
    if a:
        o.append(f'<div class="analogy"><q>{e(a["text"])}</q><p>{prose(a["note"], href)}</p></div>')

    if n.get("practice"):
        o.append('<div class="do"><div><h3>What to do</h3><ul>')
        for p in n["practice"]:
            o.append(f"<li>{ICON['tick']}{prose(p, href)}</li>")
        o.append("</ul></div></div>")

    o.append(src_links(n))
    o.append("</section>")
    return "\n".join(o)


def concept_map(L, notes, per_row=3):
    """The lesson's own prerequisite graph, drawn from the data the build already validates.

    Serpentine layout so consecutive concepts are adjacent, which keeps the common case — a
    straight chain of prerequisites — reading as a straight line.
    """
    w, h, gx, gy = 230, 94, 40, 48
    pos = {}
    for i, nid in enumerate(L["notes"]):
        row, col = divmod(i, per_row)
        if row % 2:  # serpentine: odd rows run right to left
            col = per_row - 1 - col
        pos[nid] = (col * (w + gx), row * (h + gy))

    rows = (len(L["notes"]) + per_row - 1) // per_row
    vb_w = per_row * w + (per_row - 1) * gx
    vb_h = rows * h + (rows - 1) * gy

    def on_border(cx, cy, tx, ty):
        """Where the line from this box's centre towards (tx,ty) leaves the box."""
        dx, dy = tx - cx, ty - cy
        if dx == 0 and dy == 0:
            return cx, cy
        s = min(
            (w / 2) / abs(dx) if dx else float("inf"),
            (h / 2) / abs(dy) if dy else float("inf"),
        )
        return cx + dx * s, cy + dy * s

    edges = []
    for nid in L["notes"]:
        for p in notes[nid].get("prerequisites") or []:
            if p not in pos:  # taught by another lesson — the section heading links out to it
                continue
            cx1, cy1 = pos[p][0] + w / 2, pos[p][1] + h / 2
            cx2, cy2 = pos[nid][0] + w / 2, pos[nid][1] + h / 2
            sx, sy = on_border(cx1, cy1, cx2, cy2)
            tx, ty = on_border(cx2, cy2, cx1, cy1)
            edges.append(
                f'<line x1="{sx:.0f}" y1="{sy:.0f}" x2="{tx:.0f}" y2="{ty:.0f}" '
                f'stroke="var(--interference)" stroke-width="1.6" opacity="0.7" '
                f'marker-end="url(#cm-a)"/>'
            )

    boxes = []
    for i, nid in enumerate(L["notes"], 1):
        x, y = pos[nid]
        # The box holds three lines, which fits the longest concept name in the library.
        words, lines, cur = notes[nid]["concept"].split(), [], ""
        for word in words:
            if len(cur) + len(word) + 1 > 26 and cur:
                lines.append(cur)
                cur = word
            else:
                cur = f"{cur} {word}".strip()
        lines.append(cur)
        label = "".join(
            f'<tspan x="{x + 16}" dy="{0 if k == 0 else 17}">{e(t)}</tspan>'
            for k, t in enumerate(lines)
        )
        boxes.append(
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="var(--surface-2)" '
            f'stroke="var(--line)"/>'
            f'<text x="{x + 16}" y="{y + 25}" class="d-num">{i}</text>'
            f'<text x="{x + 16}" y="{y + 47}" class="d-node">{label}</text>'
        )

    return (
        f'<svg class="map" viewBox="-2 -2 {vb_w + 4} {vb_h + 4}" role="img" '
        f'aria-label="Concept map of the lesson: {e(", ".join(notes[n]["concept"] for n in L["notes"]))},'
        f' joined by arrows showing which concept each one builds on.">'
        '<defs><marker id="cm-a" markerWidth="8" markerHeight="8" refX="7" refY="3" orient="auto">'
        '<path d="M0 0 L6 3 L0 6 z" fill="var(--interference)"/></marker></defs>'
        + "".join(edges)
        + "".join(boxes)
        + "</svg>"
    )


def figure(f):
    """Value and unit of a number. A percent sign belongs to its figure, not on a line below it."""
    value, unit = str(f["value"]), str(f.get("unit", ""))
    return (value + "%", unit[1:].strip()) if unit.startswith("%") else (value, unit)


def list_size(items, sizes, width, height, gap):
    """The largest type size at which these lines fit a slide, estimated from their length.
    All measures are in --u (hundredths of slide width); gap is the space per line item in ems."""
    for size in sizes:
        per_line = width / (size * 0.5)
        lines = sum(-(-len(x) // per_line) for x in items)
        if lines * size * 1.26 + len(items) * gap * size <= height:
            return size
    return sizes[-1]


def number_blocks(numbers):
    """Figures as colour blocks that fill the slide. An odd count gives the first one two cells, so
    the grid always closes; each figure is set as large as its own length allows."""
    count = len(numbers)
    cols = count if count <= 3 else 2 if count == 4 else 3 if count <= 6 else 4 if count <= 8 else 5
    wide = count in (5, 7, 9)
    out = []
    for k, f in enumerate(numbers):
        span = 2 if wide and k == 0 else 1
        room = 100 / cols * span - 6.4
        value, unit = figure(f)
        size = min(15 if count <= 3 else 7, room / (len(value) * 0.5))
        out.append(
            f'<div class="step{" wide" if span == 2 else ""}"><b style="--fs:{size:.1f}">{e(value)}</b>'
            f'<i>{e(unit)}</i><span>{e(f["label"])}</span></div>'
        )
    return f'<div class="nums{" dense" if count > 6 else ""}" style="--cols:{cols}">{"".join(out)}</div>'


def build_deck(L, notes):
    """The lesson as slides: one kind of slide per slide-shaped field of the note.

    `mechanism` is deliberately absent — its paragraphs are what make a page a page.
    """
    slides = []  # (kind, inner html)
    size = fit(L["title"], ((32, 7.6), (50, 6.2), (66, 5.2), (999, 4.5)))
    slides.append((
        "title",
        f'<div class="words"><h1 style="--fs:{size}">{e(L["title"])}</h1>'
        f'<p class="lead">{e(L["standfirst"])}</p></div><div class="frame">{art.svg(L["id"])}</div>',
    ))
    if len(L["notes"]) > 1:  # a map of one concept shows nothing
        slides.append((
            "figs",
            f'<figure><figcaption><b>Where this goes</b><span>{len(L["notes"])} concepts. An arrow means'
            f' the second one needs the first.</span></figcaption>'
            f'<div class="plate">{concept_map(L, notes)}</div></figure>',
        ))

    for i, nid in enumerate(L["notes"], 1):
        n = notes[nid]
        if not n.get("skeleton"):
            raise SystemExit(f"notes/{nid}.py: empty 'skeleton' — the deck has nothing to show")
        crop = art.svg(L["id"], i - 1)

        # Divider: the number carries the position so the concept slide doesn't have to.
        slides.append((
            "section",
            f'<div class="frame">{crop}<p class="idx">{i}</p></div><div class="words"><h2>{e(n["concept"])}</h2>'
            f'<p class="lead">{prose(n["one_liner"])}</p>{src_links(n)}</div>',
        ))
        slides.append((
            "bullets",
            f'<div class="side"><h2>{e(n["concept"])}</h2>{crop}</div><ol class="bul" style="--fs:{list_size(n["skeleton"], (3, 2.7, 2.4, 2.1, 1.8), 56, 46, .7)}">'
            + "".join(f'<li class="step"><span>{prose(x)}</span></li>' for x in n["skeleton"])
            + "</ol>",
        ))
        for d in n.get("diagrams") or []:
            plate_cls = "plate photo" if d.get("img") else "plate"
            slides.append((
                "figs",
                f'<figure><figcaption><b>{e(d["title"])}</b><span>{prose(d["caption"])}</span></figcaption>'
                f'<div class="{plate_cls}">{diagram_body(d)}</div></figure>',
            ))
        if n.get("numbers"):
            slides.append(("nums", number_blocks(n["numbers"])))
        a = n.get("analogy")
        if a:
            size = fit(a["text"], ((90, 5.4), (170, 4.4), (270, 3.5), (9999, 2.8)))
            slides.append(("quote", f'{QUOTE_MARK}<q style="--fs:{size}">{e(a["text"])}</q><p>{prose(a["note"])}</p>'))
        if n.get("practice"):
            size = list_size(n["practice"], (2.05, 1.85, 1.65, 1.45, 1.3), 60, 43, 1.32)
            slides.append((
                "do",
                f'<h2>What to do</h2><ul class="acts" style="--fs:{size}">'
                + "".join(f'<li class="step">{ICON["tick"]}{prose(x)}</li>' for x in n["practice"])
                + "</ul>",
            ))

    c = L.get("closing")
    if c:
        slides.append((
            "close",
            f'<div class="words"><h2>{e(c["title"])}</h2><p class="lead">{e(c["body"])}</p></div>'
            f'<div class="frame">{art.svg(L["id"])}</div>',
        ))

    total = len(slides)
    body = [
        f'<section class="slide k-{kind}"><div class="in">{inner}</div>'
        f'<div class="folio"><span>{e(L["title"])}</span><s>{i} / {total}</s></div></section>'
        for i, (kind, inner) in enumerate(slides, 1)
    ]
    doc = (
        head(f"{L['title']} — deck", CSS + DECK_CSS, L["standfirst"])
        + f'<body style="{art.colours(L["id"])}">\n'
        + "\n".join(body)
        + f"\n<script>{DECK_JS}</script>\n<script>{PLATE_JS}</script>\n</body>\n</html>\n"
    )
    out = ROOT / f"{L['id']}-deck.html"
    out.write_text(doc, encoding="utf-8")
    print(f"wrote {out.name}  ({total} slides)")


def check_note(nid, n):
    """Catch the errors that would otherwise render silently to the reader."""
    if n["id"] != nid:
        raise SystemExit(f"notes/{nid}.py: declares id '{n['id']}' — must match its filename")
    for field in ("prerequisites", "related"):
        for ref in n.get(field) or []:
            if not (NOTES / f"{ref}.py").exists():
                raise SystemExit(
                    f"notes/{nid}.py: {field} names '{ref}', which is not a note. "
                    f"Typo, or write that note first."
                )
    text = " ".join(map(str, [n.get("one_liner"), *n.get("skeleton", []), *n.get("mechanism", []),
                              *n.get("practice", []), (n.get("analogy") or {}).get("note")]))
    for ref in re.findall(r"\[\[([^\]]+)\]\]", text):
        if not (NOTES / f"{ref}.py").exists():
            raise SystemExit(f"notes/{nid}.py: text links [[{ref}]], which is not a note")


def build_lesson(path):
    L = load(path, "LESSON")
    where = lesson_index()
    notes = {}
    for i in L["notes"]:
        f = NOTES / f"{i}.py"
        if not f.exists():
            raise SystemExit(f"{path.name}: lists note '{i}', which does not exist")
        notes[i] = load(f, "NOTE")
        check_note(i, notes[i])

    # The concept graph is enforced, not decorative: a note may not appear before its prerequisite.
    seen = []
    for nid in L["notes"]:
        for p in notes[nid].get("prerequisites") or []:
            if p not in L["notes"]:
                # Taught by another lesson: the heading links out to it. Only a prerequisite
                # that no lesson covers is an error, because it can't be linked either.
                if p not in where:
                    raise SystemExit(
                        f"{path.name}: '{nid}' builds on '{p}', which no lesson covers — "
                        f"add '{p}' to this lesson, or to one that runs before it"
                    )
                continue
            if p not in seen:
                raise SystemExit(
                    f"{path.name}: '{nid}' needs '{p}' first — reorder 'notes' in the lesson"
                )
        seen.append(nid)

    body = [
        # The rail's smart zone / dumb zone label only means something where that idea is taught.
        f'<div class="rail" id="rail"><i></i>{"<b></b>" if "dumb-zone" in L["notes"] else ""}</div>',
        '<header class="cover"><div><a class="home" href="index.html"><img src="assets/favicon.svg" alt="">Lessons</a>',
        f'<h1>{e(L["title"])}</h1><p class="standfirst">{e(L["standfirst"])}</p>',
        f'<p class="audience"><strong>For you if:</strong> {e(L["audience"])}</p>',
        f'<p class="meta">{e(L["subject"])}, {concepts(L)}</p>',
        f'</div>{art.svg(L["id"])}</header>',
    ]
    total = len(L["notes"])
    body.append("<main>")
    for i, nid in enumerate(L["notes"], 1):
        body.append(
            render_note(notes[nid], i, total, L.get("bridges", {}).get(nid), L["notes"], where)
        )

    c = L.get("closing")
    if c:
        body.append(
            f'<div class="close">{art.svg(L["id"], 1)}<div><h2>{e(c["title"])}</h2><p>{e(c["body"])}</p>'
            f'<div class="goes"><a class="go go-read" href="{e(L["id"])}-deck.html">Present it {ICON["deck"]}</a>'
            f'<a class="go go-deck" href="index.html">All lessons {ICON["read"]}</a></div></div></div>'
        )

    body.append("</main>")

    doc = (
        head(L["title"], CSS, L["standfirst"])
        + f'<body style="{art.colours(L["id"])}">\n'
        + "\n".join(body)
        + f"\n<script>{RAIL_JS}</script>\n<script>{PLATE_JS}</script>\n</body>\n</html>\n"
    )
    out = ROOT / f"{L['id']}.html"
    out.write_text(doc, encoding="utf-8")
    print(f"wrote {out.name}  ({total} notes)")
    build_deck(L, notes)
    return L


INDEX_CSS = """
body{--mix:0%}
.top{padding:clamp(28px,4vw,64px) clamp(16px,2.6vw,44px) clamp(26px,3vw,44px); display:grid; grid-template-columns:1.5fr 1fr; gap:24px 60px; align-items:end}
.top h1{font-size:clamp(40px,6.2vw,96px)}
.top img{display:block; width:clamp(48px,5vw,76px); height:auto; margin-bottom:24px}
.top p{margin:0; font-size:1.08em; line-height:1.5; max-width:34em}
.wall{list-style:none; margin:0; padding:0 clamp(16px,2.6vw,44px) 80px; display:grid; gap:14px;
  grid-template-columns:repeat(auto-fill,minmax(min(100%,340px),1fr))}
.wall li{background:var(--g); color:var(--on); border-radius:14px; overflow:hidden; display:flex; flex-direction:column}
.wall .art{height:auto; aspect-ratio:4/3; transition:transform .6s cubic-bezier(.16,1,.3,1)}
.wall li:hover .art{transform:scale(1.04)}
.wall li>div{padding:24px 24px 26px; display:flex; flex-direction:column; gap:16px; flex:1; background:var(--g); position:relative}
.wall h2{font-size:clamp(27px,2.1vw,34px); line-height:1.03}
.wall h2 a{text-decoration:none}
.wall h2 a:hover{text-decoration:underline}
.wall p{margin:0; font:500 16px/1.42 var(--display)}
.wall small{font:600 15px/1.3 var(--display)}
.wall .goes{margin-top:auto}
/* The newest lesson leads, as a spread: art one side, words the other. */
@media (min-width:900px){
  .wall li:first-child{grid-column:1/-1; flex-direction:row; min-height:480px}
  .wall li:first-child .art{width:50%; aspect-ratio:auto; height:auto}
  .wall li:first-child>div{width:50%; padding:clamp(30px,3.4vw,60px); justify-content:center; gap:22px}
  .wall li:first-child h2{font-size:clamp(44px,4.6vw,76px)}
  .wall li:first-child p{font-size:20px; max-width:32em}
  .wall li:first-child .goes{margin:0}
}
@media (max-width:820px){.top{grid-template-columns:1fr}}
"""


def build_index(all_lessons):
    cards = []
    for L in sorted(all_lessons, key=lambda x: (LESSONS / f"{x['id']}.py").stat().st_mtime, reverse=True):
        cards.append(
            f'<li style="{art.colours(L["id"])}">{art.svg(L["id"])}<div>'
            f'<h2><a href="{e(L["id"])}.html">{e(L["title"])}</a></h2><p>{e(L["standfirst"])}</p>'
            f'<div class="goes"><a class="go go-read" href="{e(L["id"])}.html">Read {ICON["read"]}</a>'
            f'<a class="go go-deck" href="{e(L["id"])}-deck.html">Present {ICON["deck"]}</a></div>'
            f'<small>{e(L["subject"])}, {concepts(L)}</small></div></li>'
        )
    doc = (
        head("Lessons", CSS + INDEX_CSS, "Short-form video, taken apart and put back together as lessons.")
        + '<body style="--g:#F4573B;--on:#1D0D08">\n<header class="top">'
        '<h1><img src="assets/favicon.svg" alt="">Ideas worth more than 60 seconds</h1>'
        "<p>Short-form video, taken apart and put back together as something you can actually learn"
        " from. Read a lesson end to end, or open it as a deck and present it.</p></header>\n"
        f'<main><ul class="wall">{"".join(cards)}</ul></main>\n</body>\n</html>\n'
    )
    (ROOT / "index.html").write_text(doc, encoding="utf-8")
    print(f"wrote index.html  ({len(cards)} lessons)")


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if "--all" in sys.argv or not args:
        paths = sorted(LESSONS.glob("*.py"))
    else:
        paths = [pathlib.Path(a) for a in args]
    if not paths:
        raise SystemExit("no lessons found in lessons/")
    built = [build_lesson(p) for p in paths]
    # The index always reflects every lesson on disk, not just the one just built.
    build_index([load(p, "LESSON") for p in sorted(LESSONS.glob("*.py"))] if args else built)


if __name__ == "__main__":
    main()
