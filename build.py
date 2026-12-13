#!/usr/bin/env python3
"""Render lessons from notes.

    python3 build.py lessons/context-engineering.py   # one lesson + refresh index
    python3 build.py --all                            # every lesson + index

A note (notes/<id>.py) is the durable unit: one short video, one concept, its own diagrams.
A lesson (lessons/<id>.py) is a manifest naming notes in teaching order. A note can appear in
any number of lessons, so a single-note lesson published today can be absorbed into a larger
one later without touching the note.

DESIGN
Dark-first, light supported. Monospace display / serif body — the machine speaks in mono, the
teaching speaks in serif. Palette is a signal-degradation axis (teal signal, magenta
interference) rather than green-good/red-bad, because the subject is quality decaying across a
gradient. Signature element: a context rail down the left edge that fills with scroll progress
and crosses into the dumb zone near the end, so the page enacts the thing it explains.
System font stacks only, all CSS/SVG inline — the page is self-contained with no build step.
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


CSS = """
*,*::before,*::after{box-sizing:border-box}
:root{
  --void:#0B0E14; --surface:#121824; --surface-2:#1B2333; --line:#2A3446;
  --ink:#E7EAF0; --muted:#8A94A8;
  --signal:#5EEAD4; --interference:#E879A6; --sand:#F2D9A7;
  --mono:ui-monospace,SFMono-Regular,"SF Mono",Menlo,Consolas,monospace;
  --serif:"Iowan Old Style","Palatino Linotype",Palatino,Georgia,serif;
  --sans:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif;
  /* Prose stays near a comfortable line length; boxes/plates/lists are free to use much
     more of a wide screen, since they don't suffer the way a long paragraph does. */
  --measure:clamp(560px, 44vw, 900px);
  --wide:clamp(680px, 66vw, 1360px);
}
@media (prefers-color-scheme:light){
  :root{
    --void:#F5F7FA; --surface:#FFFFFF; --surface-2:#EDF1F6; --line:#D3DBE6;
    --ink:#131A26; --muted:#5C6779;
    --signal:#0B786B; --interference:#BA3A71; --sand:#856621;
  }
}
/* Explicit override for the deck's D-key toggle: wins over the media query either way
   because it's set after it and matches on attribute rather than system preference. */
:root[data-theme="dark"]{
  --void:#0B0E14; --surface:#121824; --surface-2:#1B2333; --line:#2A3446;
  --ink:#E7EAF0; --muted:#8A94A8;
  --signal:#5EEAD4; --interference:#E879A6; --sand:#F2D9A7;
}
:root[data-theme="light"]{
  --void:#F5F7FA; --surface:#FFFFFF; --surface-2:#EDF1F6; --line:#D3DBE6;
  --ink:#131A26; --muted:#5C6779;
  --signal:#0B786B; --interference:#BA3A71; --sand:#856621;
}
html{-webkit-text-size-adjust:100%}
body{
  margin:0; background:var(--void); color:var(--ink);
  font-family:var(--serif); font-size:clamp(19px,1.05vw + 14px,22px); line-height:1.62;
  -webkit-font-smoothing:antialiased;
}
.wrap{max-width:var(--measure); margin:0 auto; padding:0 22px}
.wide{max-width:var(--wide); margin:0 auto; padding:0 22px}

/* ---- signature: the context rail ---- */
.rail{position:fixed; left:0; top:0; bottom:0; width:3px; background:var(--line); z-index:50}
.rail i{display:block; width:100%; height:0; background:var(--signal); transition:height .12s linear}
.rail.deep i{background:var(--interference)}
.rail b{
  position:absolute; left:12px; top:0; font:500 10px/1 var(--mono);
  letter-spacing:.14em; text-transform:uppercase; color:var(--muted);
  white-space:nowrap; transform:translateY(-50%); opacity:0; transition:opacity .2s
}
.rail.on b{opacity:1}
@media (max-width:820px){ .rail{display:none} }

/* ---- masthead ---- */
header{padding:16vh 0 9vh; border-bottom:1px solid var(--line)}
.eyebrow{
  font:500 11px/1 var(--mono); letter-spacing:.2em; text-transform:uppercase;
  color:var(--signal); margin:0 0 26px
}
h1{
  font-family:var(--mono); font-size:clamp(30px,5.6vw,52px); line-height:1.06;
  letter-spacing:-.035em; font-weight:600; margin:0 0 26px; text-wrap:balance
}
.standfirst{font-size:21px; color:var(--ink); margin:0 0 22px}
.audience{
  font-family:var(--sans); font-size:13px; color:var(--muted);
  border-left:2px solid var(--interference); padding-left:12px; margin:0
}

/* ---- concept sections ---- */
section{padding:8vh 0 2vh; border-bottom:1px solid var(--line)}
section:last-of-type{border-bottom:0}
.bridge{
  font-size:19px; color:var(--muted); font-style:italic;
  max-width:var(--measure); margin:0 auto -3vh; padding:6vh 22px 0
}
.chead{margin-bottom:34px}
.cnum{
  font:500 11px/1 var(--mono); letter-spacing:.18em; text-transform:uppercase;
  color:var(--muted); display:block; margin-bottom:12px
}
.cnum s{text-decoration:none; color:var(--interference)}
/* A prerequisite taught by another lesson links there instead of being dragged in here. */
.cnum a.out{color:var(--signal); text-decoration:none; border-bottom:1px solid var(--line)}
.cnum a.out:hover{border-color:var(--signal)}
h2{
  font-family:var(--mono); font-size:clamp(23px,3.4vw,33px); line-height:1.14;
  letter-spacing:-.03em; font-weight:600; margin:0 0 16px
}
.oneline{font-size:20px; color:var(--ink); margin:0}
p{margin:0 0 30px}

/* ---- numbers ---- */
.figs{
  display:grid; grid-template-columns:repeat(auto-fit,minmax(150px,1fr));
  gap:1px; background:var(--line); border:1px solid var(--line);
  border-radius:6px; overflow:hidden; margin:34px auto; max-width:var(--wide)
}
.fig{background:var(--surface); padding:18px 16px}
.fig b{display:block; font:600 25px/1 var(--mono); letter-spacing:-.03em; color:var(--sand)}
.fig i{display:block; font:400 11px/1 var(--mono); color:var(--muted); margin:6px 0 9px; font-style:normal}
.fig span{font-family:var(--sans); font-size:12.5px; line-height:1.4; color:var(--muted)}

/* ---- diagrams ---- */
figure{margin:44px auto; max-width:var(--wide); padding:0 22px}
.plate{background:var(--surface); border:1px solid var(--line); border-radius:8px; padding:26px 24px 20px; overflow-x:auto}
/* Below ~470px the diagrams would shrink until their labels overflow their own boxes,
   so they scroll inside the plate instead of becoming illegible. SVG text scales with
   the plate (vector, not raster), so the cap is set high to fill the wide-page plate
   and keep labels legible rather than near-1:1 with their viewBox. */
.plate svg{display:block; width:100%; min-width:420px; max-width:820px; margin:0 auto; height:auto; overflow:visible}
/* A source chart is a citation, not a themed diagram — it keeps its own baked-in
   background, so it gets a thin frame instead of the SVG plate's padding. */
.plate.photo{padding:0}
.plate.photo img{display:block; width:100%; height:auto; border-radius:7px}
.d-label{font:400 10px var(--mono); fill:var(--muted); letter-spacing:.08em}
.d-num{font:600 11px var(--mono); fill:var(--sand); letter-spacing:.04em}
.d-node{font:500 12px var(--mono); fill:var(--ink)}
.d-fix{font:600 12px var(--mono); fill:var(--signal)}
figcaption{margin-top:16px}
figcaption b{display:block; font-family:var(--mono); font-size:14px; font-weight:600; margin-bottom:6px}
figcaption span{display:block; font-family:var(--sans); font-size:13.5px; line-height:1.5; color:var(--muted)}

/* ---- analogy ---- */
.analogy{max-width:var(--wide); margin:38px auto; padding:0 22px}
.analogy q{
  display:block; font-size:23px; line-height:1.4; quotes:none;
  border-left:2px solid var(--signal); padding-left:20px
}
.analogy p{font-family:var(--sans); font-size:14px; color:var(--muted); margin:14px 0 0 22px}

/* ---- practice ---- */
.do{max-width:var(--wide); margin:40px auto 0; padding:24px; background:var(--surface-2); border-radius:8px}
.do h3{font:500 11px/1 var(--mono); letter-spacing:.2em; text-transform:uppercase; color:var(--signal); margin:0 0 16px}
.do ul{margin:0; padding:0; list-style:none}
.do li{font-family:var(--sans); font-size:15px; line-height:1.5; padding:0 0 0 22px; margin-bottom:12px; position:relative}
.do li:last-child{margin-bottom:0}
.do li::before{content:"\\2192"; position:absolute; left:0; color:var(--interference); font-family:var(--mono)}

code{font-family:var(--mono); font-size:.86em; background:var(--surface-2); padding:.1em .35em; border-radius:4px}
a.ref{color:inherit; text-decoration:none; border-bottom:1px solid var(--signal)}
a.ref:hover{color:var(--signal)}

/* ---- source ---- */
.src{max-width:var(--wide); margin:26px auto 0; padding:0 22px}
.src a{
  font:400 12px var(--mono); color:var(--muted); text-decoration:none;
  border-bottom:1px solid var(--line)
}
.src a:hover{color:var(--signal); border-color:var(--signal)}
.src a + a{display:table; margin-top:8px}
.src a + a::before{content:"+ "}

/* ---- closing ---- */
.close{padding:10vh 0 14vh}
.close h2{color:var(--signal)}
footer{border-top:1px solid var(--line); padding:34px 0; font:400 12px var(--mono); color:var(--muted)}
footer a{color:var(--muted)}

a:focus-visible,button:focus-visible{outline:2px solid var(--signal); outline-offset:3px}
@media (prefers-reduced-motion:reduce){*{transition:none!important; scroll-behavior:auto!important}}
"""

# The deck is the lesson at presenting detail. It reads the slide-shaped fields — `skeleton`,
# `numbers`, `analogy`, `practice`, `diagrams` — and never `mechanism`, whose paragraphs would
# turn a slide back into the page. It shares the palette and type tokens above and drops the
# page's reading measure: a slide uses the whole viewport.
DECK_CSS = """
html{scroll-snap-type:y mandatory; scroll-behavior:smooth}
body{font-family:var(--sans)}
.slide{
  min-height:100dvh; scroll-snap-align:start; scroll-snap-stop:always;
  display:flex; flex-direction:column; justify-content:center;
  padding:clamp(58px,7vh,96px) clamp(30px,5vw,86px); position:relative; overflow:hidden
}
.slide>*{max-width:none}

/* ---- slide chrome: the same bar on every slide, the way a deck master works ---- */
.tick{
  position:absolute; top:clamp(22px,3.4vh,40px); left:clamp(30px,5vw,86px);
  right:clamp(30px,5vw,86px); display:flex; justify-content:space-between; gap:20px;
  font:500 clamp(12px,.85vw,18px)/1 var(--mono); letter-spacing:.18em; text-transform:uppercase; color:var(--muted)
}
.tick s{text-decoration:none; color:var(--signal)}
.foot{
  position:absolute; bottom:clamp(22px,3.4vh,40px); left:clamp(30px,5vw,86px);
  right:clamp(30px,5vw,86px); display:flex; justify-content:space-between; gap:20px;
  align-items:center; font:400 clamp(12px,.85vw,18px)/1 var(--mono); color:var(--muted)
}
.foot em{font-style:normal; letter-spacing:.06em}
.bar{position:absolute; left:0; right:0; bottom:0; height:3px; background:var(--line)}
.bar i{display:block; height:100%; background:var(--signal)}

/* ---- kinds ---- */
.k-title, .k-section, .k-close{background:var(--surface)}
/* The divider is the one slide with room to spare, so it splits: number left, concept right. */
@media (min-width:1000px){
  .k-section{display:grid; grid-template-columns:minmax(200px,22%) 1fr;
             gap:clamp(30px,4vw,70px); align-items:center; align-content:center}
  .k-section .idx{grid-row:1 / span 3; align-self:start; margin:0}
  .k-section h2, .k-section .lead, .k-section .src{grid-column:2}
}
.k-section .idx{
  font:600 clamp(64px,13vw,180px)/0.82 var(--mono); letter-spacing:-.05em;
  color:var(--line); margin:0 0 clamp(14px,2vh,26px)
}
.slide h1{font-size:clamp(34px,6.4vw,84px); margin:0 0 clamp(18px,3vh,32px)}
.slide h2{font-size:clamp(28px,5vw,64px); margin:0 0 clamp(16px,2.6vh,28px)}
.k-bullets h2, .k-do h2, .k-figs h2{font-size:clamp(22px,3.2vw,40px); color:var(--muted)}
.slide .lead{
  font-family:var(--serif); font-size:clamp(19px,2.3vw,30px); line-height:1.42;
  color:var(--muted); margin:0; max-width:36ch
}
.k-close .lead{color:var(--ink); max-width:44ch}
.k-title .audience{margin-top:clamp(20px,3vh,36px); font-size:clamp(12px,1.2vw,15px)}

/* ---- bullets ---- */
.bul{list-style:none; margin:0; padding:0; display:grid; gap:clamp(14px,2.6vh,30px); counter-reset:b}
.bul li{
  font-size:clamp(21px,2.9vw,42px); line-height:1.22; padding-left:1.5em; position:relative;
  text-wrap:balance; counter-increment:b
}
.bul li::before{
  content:counter(b); position:absolute; left:0; top:.3em;
  font:500 .42em var(--mono); color:var(--signal); letter-spacing:.1em
}

/* ---- big numbers ---- */
.nums{display:grid; grid-template-columns:repeat(auto-fit,minmax(240px,1fr)); gap:clamp(20px,3vw,44px)}
.nums div{border-top:2px solid var(--line); padding-top:clamp(12px,2vh,20px)}
.nums b{display:block; font:600 clamp(34px,5.4vw,68px)/1 var(--mono); letter-spacing:-.04em; color:var(--sand)}
.nums i{display:block; font:400 clamp(12px,1.2vw,15px) var(--mono); font-style:normal; color:var(--muted); margin:10px 0 8px}
.nums span{font-size:clamp(13px,1.3vw,17px); line-height:1.4; color:var(--muted)}

/* ---- quote ---- */
.k-quote q{
  display:block; quotes:none; font-family:var(--serif); font-size:clamp(28px,4.6vw,62px);
  line-height:1.22; border-left:3px solid var(--signal); padding-left:clamp(20px,2.6vw,40px);
  text-wrap:balance
}
.k-quote p{
  margin:clamp(18px,3vh,32px) 0 0 clamp(23px,2.9vw,43px); color:var(--muted);
  font-size:clamp(14px,1.5vw,20px); max-width:52ch
}

/* ---- what to do ---- */
.acts{list-style:none; margin:0; padding:0; display:grid; gap:clamp(14px,2.4vh,26px);
      grid-template-columns:repeat(auto-fit,minmax(min(100%,340px),1fr))}
.acts li{
  font-size:clamp(16px,1.8vw,24px); line-height:1.35; padding-left:1.5em; position:relative;
  background:var(--surface-2); border-radius:8px; padding:clamp(16px,2vh,24px) clamp(18px,2vw,26px)
              clamp(16px,2vh,24px) clamp(38px,3.4vw,52px)
}
.acts li::before{
  content:"\\2192"; position:absolute; left:clamp(16px,1.6vw,24px); top:clamp(16px,2vh,24px);
  color:var(--interference); font-family:var(--mono)
}

/* ---- diagrams ---- */
/* SVG text is sized in user units, so an unclamped slide plate renders 10px labels at 40px+.
   Twice the page's cap is the ceiling that stays proportionate on a projector. These are
   clamp()-based like everything else on the slide, so a window wider than a laptop keeps
   growing the diagram instead of freezing at a fixed px the moment it's hit. */
.slide figure{margin:0 auto; padding:0; max-width:clamp(1180px,74vw,1560px); width:100%}
.slide .plate{padding:clamp(20px,3vw,42px); width:100%}
.slide .plate svg{max-width:clamp(1040px,65vw,1400px)}
.slide .plate.photo{padding:0; max-width:clamp(820px,51vw,1100px); margin:0 auto}
.slide .plate.photo img{width:100%; height:auto; border-radius:9px}
.slide figcaption{margin:clamp(16px,2.4vh,26px) auto 0; text-align:center}
.slide figcaption b{font-size:clamp(15px,1.5vw,21px)}
.slide figcaption span{font-size:clamp(13px,1.2vw,17px)}

.slide .src{max-width:none; margin:clamp(22px,4vh,44px) 0 0; padding:0}

/* ---- progressive reveal: the arrow keys walk a list item at a time, then move on ----
   Gated on html.reveal, which the deck script adds at load: if the script never runs, every
   step stays visible instead of the deck rendering as a set of empty slides. A step holds its
   box from the start and only its ink arrives, so the list never reflows under the reader.

   Three states, not two: unrevealed, revealed, and the one that just landed. The newest step
   keeps full ink and a signal rule; everything already said recedes to muted. That is what
   makes a bullet list presentable — the audience reads the line you are on, not the line
   after it. */
html.reveal .step{opacity:0; transform:translateY(26px) scale(.985); filter:blur(5px)}
html.reveal .step.on{
  animation:kf-rise var(--fx) var(--fx-ease) both;
  color:var(--muted); transition:color .3s ease
}
html.reveal .step.now{color:var(--ink)}
.bul li::after, .acts li::after{
  content:""; position:absolute; left:-.42em; top:.12em; bottom:.12em; width:2px;
  background:var(--signal); border-radius:2px; opacity:0; transition:opacity .3s ease
}
.acts li::after{left:clamp(6px,.6vw,10px)}
html.reveal .bul li.now::after, html.reveal .acts li.now::after{opacity:1}
html.reveal .nums div.now b{color:var(--signal)}
html.reveal.overview .step{opacity:1; transform:none; filter:none; animation:none; color:inherit}

/* ---- step dots: how much is left on this slide, next to the slide counter ----
   Built by the script from the steps it finds, so a slide with no steps shows nothing and
   the renderer never has to know about them. */
.dots{display:flex; gap:6px; align-items:center}
.dots i{width:7px; height:7px; border-radius:50%; background:var(--line); transition:background .25s ease, transform .25s ease}
.dots i.on{background:var(--signal)}
.dots i.now{transform:scale(1.5)}

/* ---- motion vocabulary ----
   Rise, draw, and pop are adapted from lewislulu/html-ppt-skill's animations.css (fade-up /
   path-draw / zoom-pop); the sweep and the resolve are this repo's own, built on the palette's
   signal-versus-interference axis. Everything is keyed to a class the script adds on arrival,
   so nothing animates in overview, in print, or for a reader who asked for less motion. */
:root{--fx:.62s; --fx-ease:cubic-bezier(.4,0,.2,1)}
@keyframes kf-rise{from{opacity:0; transform:translateY(26px) scale(.985); filter:blur(5px)}
                   to{opacity:1; transform:none; filter:none}}
@keyframes kf-pop{0%{opacity:0; transform:scale(.72)} 62%{transform:scale(1.04)}
                  100%{opacity:1; transform:scale(1)}}
@keyframes kf-draw{to{stroke-dashoffset:0}}
@keyframes kf-fade{from{opacity:0} to{opacity:1}}
@keyframes kf-sweep{to{background-position:-220% 0}}
@keyframes kf-resolve{from{opacity:0; filter:blur(9px); text-shadow:6px 0 var(--interference), -6px 0 var(--signal)}
                      to{opacity:1; filter:none; text-shadow:none}}

/* The heading of every slide gets one teal pass, left to right, as the slide lands: the deck's
   own signal-lock gesture rather than a generic fade. */
html.reveal .slide.seen h1, html.reveal .slide.seen h2{
  background:linear-gradient(100deg,var(--ink) 40%,var(--signal) 50%,var(--ink) 60%);
  background-size:220% 100%; background-position:100% 0;
  -webkit-background-clip:text; background-clip:text; color:transparent;
  animation:kf-sweep 1.15s var(--fx-ease) both
}
html.reveal .k-bullets.seen h2, html.reveal .k-do.seen h2, html.reveal .k-figs.seen h2{
  background-image:linear-gradient(100deg,var(--muted) 40%,var(--signal) 50%,var(--muted) 60%)
}
/* A diagram draws its connectors, the way you would draw it on a whiteboard: the boxes are
   already there, the lines between them arrive. Deliberately only path/line/polyline — running
   the same dash trick over rect and circle dismantles every box into corner stubs for a second,
   which reads as a broken render, not an animation. */
html.reveal .slide.seen .plate svg :is(path,line,polyline){
  stroke-dasharray:900; stroke-dashoffset:900;
  animation:kf-draw 1.1s var(--fx-ease) .12s both
}
html.reveal .slide.seen .plate svg :is(rect,circle,text){animation:kf-fade .5s var(--fx-ease) both}
/* A figure only reads as one number, so the number is what moves. */
html.reveal .nums div.on b{animation:kf-pop .5s cubic-bezier(.22,1.3,.36,1) both}
/* The quote is someone speaking: it resolves out of interference instead of sliding in. */
html.reveal .k-quote.seen q{animation:kf-resolve .9s var(--fx-ease) both}
html.reveal .k-quote.seen p{animation:kf-rise var(--fx) var(--fx-ease) .35s both}
/* The divider's big number is the only thing on the slide that should arrive with weight. */
html.reveal .k-section.seen .idx{animation:kf-pop .7s cubic-bezier(.22,1.3,.36,1) both}
html.reveal .k-title.seen .lead, html.reveal .k-close.seen .lead{animation:kf-rise .8s var(--fx-ease) .2s both}

/* Thumbnails are a still: no animation, and no half-finished sweep gradient frozen over a
   heading — reset the fill so an already-seen slide's title reads as plain ink. */
html.overview *{animation:none !important}
html.overview .slide h1, html.overview .slide h2{
  background:none !important; color:var(--ink) !important;
  -webkit-text-fill-color:var(--ink) !important
}
/* A quote slide has no heading, so without this its card is blank. Show the quote itself,
   clamped, as the card's title. */
html.overview .k-quote q{
  display:-webkit-box; -webkit-line-clamp:4; -webkit-box-orient:vertical; overflow:hidden;
  font-size:12px; line-height:1.35; border-left-width:2px; padding-left:8px
}
@media (prefers-reduced-motion:reduce){
  html.reveal .step, html.reveal *{animation:none !important; filter:none !important}
  html.reveal .step{opacity:0; transform:none}
  html.reveal .step.on{opacity:1}
  html.reveal .slide.seen h1, html.reveal .slide.seen h2{
    background:none; -webkit-text-fill-color:currentColor; color:var(--ink)
  }
  html.reveal .slide.seen .plate svg :is(path,line,polyline){
    stroke-dasharray:none; stroke-dashoffset:0
  }
}

@media print{
  html{scroll-snap-type:none}
  .step{opacity:1 !important; transform:none !important; filter:none !important; animation:none !important}
  h1, h2{background:none !important; -webkit-text-fill-color:currentColor !important; color:var(--ink) !important}
  .plate svg :is(path,line,polyline){stroke-dasharray:none !important; stroke-dashoffset:0 !important}
  .dots{display:none}
  .slide{min-height:auto; height:auto; page-break-after:always; break-after:page}
  .bar{display:none}
}

/* ---- overview: O shrinks every slide into a clickable grid, click jumps and exits ----
   clamp() sizes vw off the real viewport, so shrinking the box (grid track, transform,
   zoom — any of them) never shrinks the text inside it: the same 84px headline that fits
   a full slide just overflows a thumbnail. Fighting that with overflow:hidden clips text
   mid-glyph, which reads as broken, not small. Cheaper fix: don't scale the slide down,
   thin it down — hide the bulky body content (lists, diagrams, quotes) and give the
   heading its own small fixed size, so every card is a title card. */
html.overview{scroll-snap-type:none; overflow:hidden; counter-reset:ov}
html.overview body{
  height:100dvh; overflow-y:auto; display:grid;
  grid-template-columns:repeat(auto-fill,minmax(200px,1fr)); grid-auto-rows:110px;
  gap:12px; padding:14px; align-content:start
}
html.overview .slide{
  min-height:0; cursor:pointer; scroll-snap-align:none; overflow:hidden;
  border:1px solid var(--line); border-radius:6px; padding:10px 12px;
  display:flex; flex-direction:column; justify-content:center; counter-increment:ov
}
html.overview .slide::after{
  content:counter(ov); position:absolute; top:6px; right:8px;
  font:400 10px var(--mono); color:var(--muted)
}
html.overview .slide:hover{border-color:var(--signal)}
html.overview .tick, html.overview .foot, html.overview .bar,
html.overview .lead, html.overview .audience, html.overview .src,
html.overview .bul, html.overview .nums, html.overview .acts, html.overview .plate,
html.overview q, html.overview .k-quote p, html.overview figcaption span{display:none}
html.overview .slide h1, html.overview .slide h2{
  font-size:13px; line-height:1.3; margin:0; max-width:none;
  max-height:3.9em; overflow:hidden
}
html.overview .slide .idx{font-size:22px; margin:0 0 4px; line-height:1}
/* .k-section carries leftover grid-column/grid-row from its >=1000px two-column layout.
   Those should be inert once display switches to flex above, but a Chromium quirk lets
   them corrupt a sibling's box (collapses h2 to 0 height) unless block layout is forced
   instead of flex for this one kind. */
html.overview .k-section{display:block}
html.overview .k-section .idx, html.overview .k-section h2{display:block}
html.overview .slide figcaption{margin:0}
html.overview .slide figcaption b{font-size:11px; line-height:1.3}
"""

# F fullscreen, D theme, O overview grid, Left/Right step or move. Native scroll-snap already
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
  // Step dots live in the top bar next to the counter, built from whatever steps the slide has,
  // so a slide with none shows none and the renderer never has to know they exist.
  slides.forEach(function(s){
    var n=steps(s).length; if(!n) return;
    var d=document.createElement('div'); d.className='dots';
    for(var i=0;i<n;i++) d.appendChild(document.createElement('i'));
    var tick=s.querySelector('.tick');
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
  slides.forEach(function(s){ s.addEventListener('click',function(){
    if(document.documentElement.classList.contains('overview')){
      document.documentElement.classList.remove('overview');
      reveal(s, steps(s).length);
      s.scrollIntoView();
    }
  }) });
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
    if(k==='arrowright'||k===' '){ e.preventDefault(); next() }
    else if(k==='arrowleft'){ e.preventDefault(); prev() }
    else if(k==='f'){
      if(document.fullscreenElement) document.exitFullscreen();
      else document.documentElement.requestFullscreen()
    }
    else if(k==='d'){ setTheme(theme==='dark'?'light':'dark') }
    else if(k==='o'){
      var i=current();
      document.documentElement.classList.toggle('overview');
      if(!document.documentElement.classList.contains('overview')) slides[i].scrollIntoView();
    }
  });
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
    t.style.top=(4+p*92)+'%';
    t.textContent=p<0.72?'smart zone':'dumb zone';
    r.classList.toggle('deep',p>=0.72);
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
    pre = n.get("prerequisites") or []
    parts = []
    for p in pre:
        if p in here:
            parts.append(f"<s>{e(p)}</s>")
        elif p in where:
            # Taught elsewhere: link out rather than dragging the note into this lesson.
            parts.append(f'<a class="out" href="{e(where[p])}.html#{e(p)}">{e(p)}</a>')
        else:
            parts.append(f"<s>{e(p)}</s>")
    chain = f' &middot; builds on {", ".join(parts)}' if parts else " &middot; start here"
    o.append('<div class="wrap"><div class="chead">')
    o.append(f'<span class="cnum">{idx} / {total}{chain}</span>')
    o.append(f'<h2>{e(n["concept"])}</h2>')
    o.append(f'<p class="oneline">{prose(n["one_liner"], href)}</p>')
    o.append("</div></div>")

    o.append('<div class="wrap">')
    for p in n.get("mechanism", []):
        o.append(f"<p>{prose(p, href)}</p>")
    o.append("</div>")

    figs = n.get("numbers") or []
    if figs:
        o.append('<div class="figs">')
        for f in figs:
            o.append(
                f'<div class="fig"><b>{e(f["value"])}</b>'
                f'<i>{e(f.get("unit",""))}</i><span>{e(f["label"])}</span></div>'
            )
        o.append("</div>")

    for d in n.get("diagrams") or []:
        plate_cls = "plate photo" if d.get("img") else "plate"
        o.append(
            f'<figure><div class="{plate_cls}">{diagram_body(d)}</div>'
            f'<figcaption><b>{e(d["title"])}</b><span>{prose(d["caption"])}</span></figcaption></figure>'
        )

    a = n.get("analogy")
    if a:
        o.append(f'<div class="analogy"><q>{e(a["text"])}</q><p>{prose(a["note"], href)}</p></div>')

    if n.get("practice"):
        o.append('<div class="do"><h3>What to do</h3><ul>')
        for p in n["practice"]:
            o.append(f"<li>{prose(p, href)}</li>")
        o.append("</ul></div>")

    o.append(src_links(n))
    o.append("</section>")
    return "\n".join(o)


def concept_map(L, notes, per_row=3):
    """The lesson's own prerequisite graph, drawn from the data the build already validates.

    Serpentine layout so consecutive concepts are adjacent, which keeps the common case — a
    straight chain of prerequisites — reading as a straight line.
    """
    w, h, gx, gy = 230, 72, 40, 54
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
        # Two lines at most — the concept names are short, but "Docs as a second source of
        # truth" is not, and an overflowing label is worse than a wrapped one.
        words, lines, cur = notes[nid]["concept"].split(), [], ""
        for word in words:
            if len(cur) + len(word) + 1 > 24 and cur:
                lines.append(cur)
                cur = word
            else:
                cur = f"{cur} {word}".strip()
        lines.append(cur)
        label = "".join(
            f'<tspan x="{x + 16}" dy="{0 if k == 0 else 17}">{e(t)}</tspan>'
            for k, t in enumerate(lines[:2])
        )
        boxes.append(
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="var(--surface-2)" '
            f'stroke="var(--signal)"/>'
            f'<text x="{x + 16}" y="{y + 25}" class="d-num">{i:02d}</text>'
            f'<text x="{x + 16}" y="{y + 47}" class="d-node">{label}</text>'
        )

    return (
        f'<svg viewBox="-2 -2 {vb_w + 4} {vb_h + 4}" role="img" '
        f'aria-label="Concept map of the lesson: {e(", ".join(notes[n]["concept"] for n in L["notes"]))},'
        f' joined by arrows showing which concept each one builds on.">'
        '<defs><marker id="cm-a" markerWidth="8" markerHeight="8" refX="7" refY="3" orient="auto">'
        '<path d="M0 0 L6 3 L0 6 z" fill="var(--interference)"/></marker></defs>'
        + "".join(edges)
        + "".join(boxes)
        + "</svg>"
    )


def build_deck(L, notes):
    """The lesson as slides: one kind of slide per slide-shaped field of the note.

    `mechanism` is deliberately absent — its paragraphs are what make a page a page.
    """
    slides = []  # (label, kind, inner html)
    slides.append((
        L["subject"], "title",
        f'<h1>{e(L["title"])}</h1><p class="lead">{e(L["standfirst"])}</p>'
        f'<p class="audience">{e(L["audience"])}</p>',
    ))

    slides.append((
        "Where this goes", "figs",
        f'<figure><div class="plate">{concept_map(L, notes)}</div>'
        f'<figcaption><b>The concepts, and what each one needs first</b>'
        f'<span>Drawn from the prerequisites the build checks, so the map cannot drift from'
        f' the lesson.</span></figcaption></figure>',
    ))

    for i, nid in enumerate(L["notes"], 1):
        n = notes[nid]
        if not n.get("skeleton"):
            raise SystemExit(f"notes/{nid}.py: empty 'skeleton' — the deck has nothing to show")
        label = n["concept"]

        # Divider: the number carries the position so the concept slide doesn't have to.
        slides.append((
            label, "section",
            f'<p class="idx">{i:02d}</p><h2>{e(n["concept"])}</h2>'
            f'<p class="lead">{prose(n["one_liner"])}</p>'
            + src_links(n),
        ))
        slides.append((
            label, "bullets",
            f'<h2>{e(n["concept"])}</h2><ol class="bul">'
            + "".join(f'<li class="step">{prose(x)}</li>' for x in n["skeleton"])
            + "</ol>",
        ))
        for d in n.get("diagrams") or []:
            plate_cls = "plate photo" if d.get("img") else "plate"
            slides.append((
                label, "figs",
                f'<figure><div class="{plate_cls}">{diagram_body(d)}</div>'
                f'<figcaption><b>{e(d["title"])}</b><span>{prose(d["caption"])}</span>'
                f"</figcaption></figure>",
            ))
        if n.get("numbers"):
            slides.append((
                label, "nums",
                '<h2>By the numbers</h2><div class="nums">'
                + "".join(
                    f'<div class="step"><b>{e(f["value"])}</b><i>{e(f.get("unit",""))}</i>'
                    f'<span>{e(f["label"])}</span></div>'
                    for f in n["numbers"]
                )
                + "</div>",
            ))
        a = n.get("analogy")
        if a:
            slides.append((label, "quote", f'<q>{e(a["text"])}</q><p>{prose(a["note"])}</p>'))
        if n.get("practice"):
            slides.append((
                label, "do",
                '<h2>What to do</h2><ul class="acts">'
                + "".join(f'<li class="step">{prose(x)}</li>' for x in n["practice"])
                + "</ul>",
            ))

    c = L.get("closing")
    if c:
        slides.append((
            "In one move", "close",
            f'<h2>{e(c["title"])}</h2><p class="lead">{e(c["body"])}</p>',
        ))

    total = len(slides)
    body = []
    for i, (label, kind, inner) in enumerate(slides, 1):
        body.append(
            f'<section class="slide k-{kind}">'
            f'<div class="tick"><span>{e(label)}</span><s>{i} / {total}</s></div>'
            f"{inner}"
            f'<div class="foot"><em>{e(L["subject"])}</em><em>{e(L["title"])}</em></div>'
            f'<div class="bar"><i style="width:{i / total * 100:.1f}%"></i></div></section>'
        )

    doc = (
        '<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n<link rel="icon" href="data:,">\n'
        '<meta name="viewport" content="width=device-width,initial-scale=1">\n'
        f"<title>{e(L['title'])} &mdash; deck</title>\n"
        f"<style>{CSS}{DECK_CSS}</style>\n</head>\n<body>\n"
        + "\n".join(body)
        + f"\n<script>{DECK_JS}</script>\n</body>\n</html>\n"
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
        '<div class="rail" id="rail"><i></i><b></b></div>',
        "<header><div class='wrap'>",
        f'<p class="eyebrow">{e(L["subject"])}</p>',
        f'<h1>{e(L["title"])}</h1>',
        f'<p class="standfirst">{e(L["standfirst"])}</p>',
        f'<p class="audience">{e(L["audience"])}</p>',
        "</div></header>",
    ]
    total = len(L["notes"])
    for i, nid in enumerate(L["notes"], 1):
        body.append(
            render_note(notes[nid], i, total, L.get("bridges", {}).get(nid), L["notes"], where)
        )

    c = L.get("closing")
    if c:
        body.append(
            f'<div class="close"><div class="wrap"><h2>{e(c["title"])}</h2>'
            f'<p>{e(c["body"])}</p></div></div>'
        )
    body.append(
        '<footer><div class="wrap">Built from short-form video. '
        '<a href="index.html">All lessons</a></div></footer>'
    )

    doc = (
        "<!doctype html>\n<html lang=\"en\">\n<head>\n<meta charset=\"utf-8\">\n<link rel=\"icon\" href=\"data:,\">\n"
        '<meta name="viewport" content="width=device-width,initial-scale=1">\n'
        f"<title>{e(L['title'])}</title>\n"
        f'<meta name="description" content="{e(L["standfirst"])}">\n'
        f"<style>{CSS}</style>\n</head>\n<body>\n"
        + "\n".join(body)
        + f"\n<script>{RAIL_JS}</script>\n</body>\n</html>\n"
    )
    out = ROOT / f"{L['id']}.html"
    out.write_text(doc, encoding="utf-8")
    print(f"wrote {out.name}  ({total} notes)")
    build_deck(L, notes)
    return L


def build_index(all_lessons):
    cards = []
    for L in sorted(all_lessons, key=lambda x: (LESSONS / f"{x['id']}.py").stat().st_mtime, reverse=True):
        cards.append(
            f'<li><span class="k">{e(L["subject"])}</span>'
            f'<b>{e(L["title"])}</b><i>{e(L["standfirst"])}</i>'
            f'<div class="ix-foot"><u>{len(L["notes"])} concepts</u>'
            f'<div class="ix-go">'
            f'<a class="go go-read" href="{e(L["id"])}.html">Read &#8594;</a>'
            f'<a class="go go-deck" href="{e(L["id"])}-deck.html">Deck &#8599;</a>'
            f"</div></div></li>"
        )
    doc = (
        '<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n<link rel="icon" href="data:,">\n'
        '<meta name="viewport" content="width=device-width,initial-scale=1">\n'
        "<title>Lessons</title>\n<style>"
        + CSS
        + """
        .ix{max-width:var(--wide);margin:0 auto;padding:14vh 22px 12vh}
        .ix ul{list-style:none;margin:44px 0 0;padding:0}
        .ix li{border-top:1px solid var(--line);padding:30px 0}
        .k{font:500 11px/1 var(--mono);letter-spacing:.2em;text-transform:uppercase;color:var(--interference)}
        .ix b{display:block;font-family:var(--mono);font-size:26px;font-weight:600;
              letter-spacing:-.03em;margin:12px 0 10px}
        .ix i{display:block;font-style:normal;color:var(--muted);font-size:17px;max-width:60ch}
        .ix u{display:block;text-decoration:none;font:400 11px var(--mono);color:var(--muted)}
        .ix-foot{display:flex;align-items:center;justify-content:space-between;flex-wrap:wrap;
                 gap:16px;margin-top:22px}
        .ix-go{display:flex;gap:10px}
        /* Two equal-weight actions, not one primary link with a footnote — reading and presenting
           are both first-class outputs of the same source, so neither gets buried. */
        .go{font:500 12px/1 var(--mono);letter-spacing:.08em;text-transform:uppercase;
            text-decoration:none;padding:11px 18px;border-radius:999px;border:1px solid var(--line)}
        .go-read{color:var(--void);background:var(--signal);border-color:var(--signal)}
        .go-read:hover{opacity:.85}
        .go-deck{color:var(--ink);background:transparent}
        .go-deck:hover{border-color:var(--interference);color:var(--interference)}
        </style>\n</head>\n<body>\n<div class="ix">
        <p class="eyebrow">Lessons</p>
        <h1>Ideas worth more than 60 seconds</h1>
        <p class="standfirst">Short-form video, taken apart and put back together as something you
        can actually learn from. Every lesson comes in two shapes: read it end to end, or open it
        as a deck for presenting.</p>
        <ul>"""
        + "".join(cards)
        + "</ul></div>\n</body>\n</html>\n"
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
