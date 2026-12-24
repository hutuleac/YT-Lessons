"""Cover art: one flat geometric composition per lesson, plus the colourway it is printed in.

Shapes only, never pictures. Every shape is drawn on an 800x800 field from four custom
properties (--g ground, --a, --b, --c), so one drawing works in any colourway and a chapter
slide can reuse the cover by zooming into a different part of it.

A lesson with no entry in COVERS still gets a cover: the colourway and a tile pattern are picked
from its id, so a new lesson never has to touch this file. Add an entry to give it its own drawing.
"""
import zlib

# ground, text on ground, a, b, c (the deep tone), text on c
COLOURWAYS = {
    "tomato":   ("#F4573B", "#1D0D08", "#FFD045", "#FFF4EC", "#37100A", "#FFEDE4"),
    "cobalt":   ("#2743D2", "#FFFFFF", "#FF6A48", "#FFC93D", "#0D1650", "#EAEEFF"),
    "marigold": ("#FFB722", "#231500", "#E5432A", "#FFFFFF", "#173A8F", "#FFF3D6"),
    "leaf":     ("#0C7350", "#FFFFFF", "#FFB3D1", "#FFCB3F", "#04301F", "#DDF7EA"),
    "pink":     ("#FF9CC2", "#2A0716", "#D4213D", "#FFF6FA", "#4A0B2A", "#FFE3EE"),
    "plum":     ("#5A2A8C", "#FFFFFF", "#FF7B4F", "#B4F0CF", "#220B3D", "#F1E6FF"),
    "sky":      ("#86C8FF", "#06182E", "#FF5B38", "#FFFFFF", "#0C2F66", "#E2F1FF"),
}


def circ(x, y, r, f):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="var(--{f})"/>'


def rect(x, y, w, h, f, rx=0):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="var(--{f})"/>'


def path(d, f):
    return f'<path d="{d}" fill="var(--{f})"/>'


def line(d, f, w, cap="round"):
    return (f'<path d="{d}" fill="none" stroke="var(--{f})" stroke-width="{w}" '
            f'stroke-linecap="{cap}" stroke-linejoin="round"/>')


def bumpers():
    """A bowling lane between two rails, and a ball curving into the pins."""
    pins = [circ(400 + dx, y, 33, "b") for y, row in
            ((70, (-135, -45, 45, 135)), (148, (-90, 0, 90)), (226, (-45, 45)), (304, (0,))) for dx in row]
    return [rect(170, -20, 460, 840, "c"), rect(90, -20, 80, 840, "a"), rect(630, -20, 80, 840, "a"),
            *pins, line("M420 880 C640 760 600 600 330 530", "b", 20), circ(316, 520, 116, "g"),
            circ(330, 462, 15, "c"), circ(376, 480, 15, "c"), circ(340, 506, 15, "c")]


def window():
    """One frame, and more blocks than it can hold."""
    return [rect(130, 130, 540, 540, "c"), circ(290, 290, 130, "a"), rect(430, 160, 210, 210, "b"),
            rect(160, 440, 250, 200, "g"), path("M430 640 L540 400 L650 640 Z", "a"),
            circ(690, 420, 120, "b"), rect(470, 590, 200, 200, "a"), circ(130, 690, 104, "b"),
            rect(20, 40, 170, 170, "a"), path("M600 20 H780 V200 A180 180 0 0 1 600 20 Z", "g"),
            line("M130 130 H670 V670 H130 Z", "b", 16, "butt")]


def clock():
    """A dial sliced by time, with the coins it costs."""
    coins = [c for i in range(6) for c in (rect(560, 700 - i * 52, 220, 42, "b" if i % 2 else "a", 21),)]
    return [circ(360, 370, 320, "c"), path("M360 370 V50 A320 320 0 0 1 680 370 Z", "a"),
            path("M360 370 H680 A320 320 0 0 1 586 596 Z", "b"), line("M360 370 V130", "g", 34),
            line("M360 370 L530 490", "g", 34), circ(360, 370, 40, "g"), *coins]


def messages():
    """A conversation is a stack of blocks, all the way down."""
    out = []
    for i, (w, f) in enumerate(((470, "b"), (560, "a"), (360, "b"), (620, "c"), (430, "b"))):
        y, h, left = 40 + i * 152, 122, i % 2 == 0
        x = 50 if left else 750 - w
        tail = (f"M{x} {y + 50} V{y + h + 24} L{x + 66} {y + h - 4} Z" if left else
                f"M{x + w} {y + 50} V{y + h + 24} L{x + w - 66} {y + h - 4} Z")
        out += [rect(x, y, w, h, f, 34) + path(tail, f)]
    return out


def gauntlet():
    """One ball, a run of gates that only get tighter."""
    out = []
    for r, f in ((390, "c"), (310, "a"), (232, "b"), (156, "c"), (84, "g")):
        out.append(path(f"M{400 - r} 800 V{430} A{r} {r} 0 0 1 {400 + r} {430} V800 Z", f))
    return [*out, rect(0, 742, 800, 60, "c"), circ(400, 690, 54, "b")]


def ladder():
    """Four steps, each standing on the one before."""
    return [rect(0, 620, 800, 180, "c"), rect(200, 460, 600, 170, "a"), rect(400, 300, 400, 170, "b"),
            rect(600, 140, 200, 170, "c"), circ(94, 526, 94, "b"), circ(300, 385, 75, "c"),
            circ(500, 240, 60, "a"), circ(700, 92, 48, "b")]


def check():
    """A target with the answer drawn straight through it."""
    return [circ(400, 400, 370, "c"), circ(400, 400, 280, "b"), circ(400, 400, 190, "a"),
            circ(400, 400, 96, "c"), line("M170 420 L350 600 L760 120", "g", 104, "butt")]


def badge():
    """A first-day badge on its lanyard."""
    return [line("M230 -40 L400 230 L570 -40", "a", 64, "butt"), rect(150, 210, 500, 560, "c", 46),
            rect(330, 244, 140, 34, "g", 17), path("M190 720 A210 210 0 0 1 610 720 Z", "a"),
            circ(400, 432, 104, "b"), circ(610, 690, 92, "b"), line("M568 692 L600 724 L656 660", "c", 24)]


def primitives():
    """Four parts, four different jobs."""
    return [rect(0, 0, 400, 400, "c"), circ(200, 200, 150, "a"), rect(400, 0, 400, 400, "a"),
            path("M600 60 L760 340 H440 Z", "b"), rect(0, 400, 400, 400, "b"),
            path("M50 450 H350 V750 A300 300 0 0 1 50 450 Z", "c"), rect(460, 460, 280, 280, "c"),
            rect(530, 530, 140, 140, "g")]


def lead():
    """One above, many below, every line running through the one."""
    xs = (90, 245, 400, 555, 710)
    return [path("M60 330 A340 340 0 0 1 740 330 Z", "c"), circ(400, 330, 120, "a"),
            *[line(f"M400 330 L{x} 660", "b", 16) for x in xs],
            *[circ(x, 680, 66, "a" if i % 2 else "c") for i, x in enumerate(xs)], circ(400, 330, 62, "b")]


def modules():
    """Six tiles that only make a path when they are laid in order."""
    q = []
    for i, (x, y) in enumerate(((0, 0), (267, 0), (534, 0), (534, 400), (267, 400), (0, 400))):
        q.append(rect(x, y, 268, 400, ("c", "a", "b", "c", "a", "b")[i]))
    return [*q, line("M-20 200 H560 A200 200 0 0 1 560 600 H-20", "g", 92, "butt"),
            circ(134, 200, 30, "b"), circ(400, 200, 30, "b"), circ(400, 600, 30, "b"), circ(134, 600, 30, "a")]


def overlap():
    """Two judgments, and the part only both can see."""
    return [circ(275, 400, 255, "a"), circ(525, 400, 255, "c"),
            path("M400 177.7 A255 255 0 0 1 400 622.3 A255 255 0 0 1 400 177.7 Z", "b"),
            circ(400, 400, 74, "c"), circ(422, 378, 22, "b")]


def payoff():
    """Uneven ground: some plots grow first."""
    return [circ(230, 240, 170, "a"), circ(230, 240, 84, "b"),
            path("M400 800 V400 A400 400 0 0 1 800 800 Z", "c"), path("M190 800 V540 A260 260 0 0 1 450 800 Z", "a"),
            path("M0 800 V640 A160 160 0 0 1 160 800 Z", "b"), path("M560 800 V620 A180 180 0 0 1 740 800 Z", "b"),
            rect(0, 760, 800, 40, "c")]


def tiles(seed):
    """The fallback: quarter-circle tiles laid out from the lesson id."""
    out = []
    for i in range(16):
        x, y, n = (i % 4) * 200, (i // 4) * 200, (seed >> (i * 2 % 30)) & 3
        f = "abc"[(seed >> (i % 13)) % 3]
        out.append(path((f"M{x} {y} H{x+200} A200 200 0 0 1 {x} {y+200} Z",
                         f"M{x+200} {y} V{y+200} A200 200 0 0 1 {x} {y} Z",
                         f"M{x+200} {y+200} H{x} A200 200 0 0 1 {x+200} {y} Z",
                         f"M{x} {y+200} V{y} A200 200 0 0 1 {x+200} {y+200} Z")[n], f))
    return out


def traces():
    """Rows of recorded steps; one is where it first went wrong, and a ring finds it."""
    f = "var(--{})".format
    out = []
    for row, y in enumerate((60, 210, 360, 510, 660)):
        widths = ((180, 130, 250), (100, 260, 200), (240, 160, 160), (150, 150, 260), (270, 110, 180))[row]
        x = 80
        for i, w in enumerate(widths):
            fill = "a" if (row, i) == (2, 1) else ("b" if (row, i) in ((0, 0), (1, 2), (3, 0), (4, 1)) else "c")
            out.append(f'<rect x="{x}" y="{y}" width="{w}" height="80" rx="40" fill="{f(fill)}"/>')
            x += w + 30
    out.append(f'<circle cx="430" cy="400" r="135" fill="none" stroke="{f("on")}" stroke-width="30"/>')
    return out


def relay():
    """One hub, three lanes of work, each ending in a passed check."""
    out = [rect(0, 560, 800, 260, "c"), circ(400, 170, 120, "a")]
    for x in (140, 400, 660):
        out += [line(f"M400 290 L{x} 470", "c", 22), rect(x - 100, 470, 200, 200, "b", 36),
                line(f"M{x-46} 572 L{x-12} 606 L{x+52} 536", "c", 26)]
    return out


COVERS = {
    "claude-code-projects": ("marigold", relay),
    "agent-evals": ("cobalt", traces),
    "expired-rules": ("tomato", bumpers),
    "where-ai-pays-off": ("sky", payoff),
    "working-with-ai-judgment": ("pink", overlap),
    "brief-and-verify": ("leaf", check),
    "ai-employee-setup": ("plum", badge),
    "claude-code-primitives": ("marigold", primitives),
    "claude-code-in-practice": ("cobalt", ladder),
    "agent-native-engineering": ("leaf", gauntlet),
    "lead-developer": ("tomato", lead),
    "context-engineering": ("cobalt", window),
    "token-economics": ("marigold", clock),
    "llm-fundamentals": ("plum", messages),
    "skill-design-principles": ("sky", modules),
}

# Where each chapter slide crops the cover: x, y, size on the 800 field.
CROPS = ((0, 0, 420), (380, 360, 420), (190, 180, 400), (400, 0, 400), (0, 400, 400),
         (250, 420, 360), (60, 200, 360), (420, 200, 360), (220, 20, 360))


def cover(lid):
    seed = zlib.crc32(lid.encode())
    name, draw = COVERS.get(lid, (list(COLOURWAYS)[seed % len(COLOURWAYS)], None))
    return COLOURWAYS[name], (draw() if draw else tiles(seed))


def colours(lid):
    """The colourway as inline custom properties."""
    return ";".join(f"--{k}:{v}" for k, v in zip(("g", "on", "a", "b", "c", "onc"), cover(lid)[0]))


def svg(lid, crop=None):
    """The cover, or the part of it a chapter zooms into. Decorative, so hidden from readers."""
    x, y, w = CROPS[crop % len(CROPS)] if crop is not None else (0, 0, 800)
    shapes = "".join(f'<g class="sh" style="--i:{i}">{s}</g>' for i, s in enumerate(cover(lid)[1]))
    return (f'<svg class="art" viewBox="{x} {y} {w} {w}" preserveAspectRatio="xMidYMid slice" '
            f'aria-hidden="true">{shapes}</svg>')
