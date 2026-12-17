NOTE = {
    "id": "storyboard-before-build",
    "concept": "Storyboard before you build",
    "one_liner": "Before an agent renders a whole animation, have it show you one still per major"
                 " beat, because changing nine frames is cheap and changing nine hundred is not.",

    "prerequisites": [],
    "related": ["agent-eyes", "review-checkpoints"],

    "skeleton": [
        "Bring references before the first prompt.",
        "Ask for a storyboard: one still per major beat.",
        "Steer on the stills, not on the finished render.",
        "Build only after the storyboard is approved.",
        "Have the agent check its own frames as it builds.",
    ],

    "mechanism": [
        "Code-driven motion graphics are a stack of still images stitched together. Each frame is"
        " code that sets the colour of every pixel, and `FFmpeg` joins the frames into a video."
        " So the whole piece is already split into stills, and a few of them are enough to show"
        " the plan.",

        "The usual mistake is to hand the agent a reference video and say \"copy this, but"
        " change X, Y and Z.\" Then you wait 30 to 45 minutes for the build, find ten things you"
        " don't like, and send it round again, each round paying for the full render. A"
        " storyboard of six to twelve stills, one per major beat, catches most of those ten"
        " things while they are a few frames instead of a thousand. In the speaker's words, it is"
        " \"a lot easier to change nine frames than 900.\" He is clear that it won't remove every"
        " error, only a lot of them.",

        "The step matters more as each build costs more. In plain JavaScript a bad render costs"
        " minutes. In `Three.js` it costs more, and in Blender a render can take hours, so there"
        " he adds a second preview: a gray-boxed version of the scene with no final materials,"
        " shown to you before the real render. During the build itself, the agent uses"
        " [[agent-eyes]], opening individual stills in `Playwright` to check they line up, and on"
        " heavier work he suggests a second model reviewing the output too.",
    ],

    "numbers": [
        {"value": "9", "unit": " vs 900", "label": "frames to change at storyboard vs after the build"},
        {"value": "6–12", "unit": "", "label": "storyboard stills, one per major beat"},
        {"value": "30–45", "unit": " min", "label": "waiting on each full build you then redo"},
    ],

    "analogy": None,

    "practice": [
        "Collect reference videos or images for the look you want before prompting.",
        "Ask for a storyboard first: one image per major beat, and nothing else yet.",
        "Make your edits on the storyboard, then approve the build.",
        "For 3D or long renders, ask for a gray-box preview before the final render.",
        "Tell the agent to check individual frames in a browser while it builds.",
    ],

    "diagrams": [
        {
            "title": "Where a change is cheap",
            "caption": "The same edit costs a few stills before approval and a full re-render"
                       " after it. Illustrative, not measured.",
            "svg": '''<svg viewBox="0 0 520 170" role="img"
  aria-label="Workflow of four steps: references, storyboard, build with frame checks, deliverable. Edits made at the storyboard loop back over a few stills, which is cheap. Edits made after the deliverable loop back over the whole build, which is expensive.">
  <rect x="0" y="60" width="110" height="40" rx="4" fill="var(--surface-2)" stroke="var(--line)"/>
  <text x="55" y="85" text-anchor="middle" class="d-node">References</text>
  <rect x="136" y="60" width="110" height="40" rx="4" fill="var(--surface-2)" stroke="var(--signal)"/>
  <text x="191" y="85" text-anchor="middle" class="d-node">Storyboard</text>
  <rect x="272" y="60" width="110" height="40" rx="4" fill="var(--surface-2)" stroke="var(--line)"/>
  <text x="327" y="85" text-anchor="middle" class="d-node">Build + checks</text>
  <rect x="408" y="60" width="110" height="40" rx="4" fill="var(--surface-2)" stroke="var(--line)"/>
  <text x="463" y="85" text-anchor="middle" class="d-node">Deliverable</text>
  <line x1="110" y1="80" x2="136" y2="80" stroke="var(--muted)"/>
  <line x1="246" y1="80" x2="272" y2="80" stroke="var(--muted)"/>
  <line x1="382" y1="80" x2="408" y2="80" stroke="var(--muted)"/>
  <path d="M171 60 V30 H211 V60" fill="none" stroke="var(--signal)" stroke-width="2"/>
  <text x="191" y="20" text-anchor="middle" class="d-fix">edit 9 stills</text>
  <path d="M463 100 V140 H191 V100" fill="none" stroke="var(--interference)" stroke-width="2" stroke-dasharray="5 4"/>
  <text x="327" y="160" text-anchor="middle" class="d-label">edit after the render: redo 900 frames</text>
</svg>''',
        },
    ],

    "source": {
        "url": "https://www.youtube.com/watch?v=uoRNXp77Vwc",
        "channel": "Chase AI",
        "title": "Give Me 13 Minutes, I'll Make You Disgustingly Good at Motion Design",
        "duration": "12:57",
    },
}
