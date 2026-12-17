NOTE = {
    "id": "storyboard-before-build",
    "concept": "Storyboard before you build",
    "one_liner": "Before an agent renders a whole animation, have it show you one still per major"
                 " beat, because changing nine frames is cheap and changing nine hundred is not.",

    "prerequisites": ["motion-as-frames"],
    "related": ["agent-eyes", "review-checkpoints", "adversarial-assistant"],

    "skeleton": [
        "References come before the first prompt.",
        "\"Copy this, but change X\" leads to slow rebuild loops.",
        "Ask for a storyboard: one still per major beat.",
        "Steer on the stills, not on the finished render.",
        "In 3D, add a gray-box preview before the final render.",
        "During the build, the agent checks its own frames.",
        "On costly builds, add a second model as reviewer.",
    ],

    "mechanism": [
        "*References first.* Before giving the agent a single instruction, collect what you want"
        " it to aim at: motion pieces you like, or just images and visual styles, from anywhere"
        " (Instagram, X, YouTube, TikTok). The speaker treats this exactly like web design, where"
        " he also starts from reference sites. References give the agent a target you can point"
        " at instead of describing a look in words.",

        "*Then the storyboard, because this is where it usually goes wrong.* The common move is"
        " \"I found this video, copy it, but change X, Y and Z,\" and let it build. You wait 30 to"
        " 45 minutes, find ten things you don't like, and send it round again, each round paying"
        " for the full build. Because code-made motion is already a stack of stills"
        " ([[motion-as-frames]]), you can instead ask for only the stills at the major beats: six,"
        " nine or twelve images that show what is coming. In his words, it is \"a lot easier to"
        " change nine frames than 900,\" which saves both time and money. The prompt is plain"
        " language: here are the references, make me a storyboard of the major beats first so I"
        " can see what we're building. He is clear that it won't remove every error, only a lot"
        " of them, and that its main gain is steering the creative direction early.",

        "*The preview grows with the cost of the build.* In Blender, where a render can take"
        " hours ([[motion-design-levels]]), he adds a second preview after the storyboard: a"
        " gray box, a simplified version of the scene with no final textures or lighting. The"
        " prompt is just to ask for gray boxing and to see it before the final render. The rule"
        " he states covers both: the more you can steer at the start rather than after"
        " everything is rendered, the better.",

        "*Checks during the build.* With the storyboard approved, the agent builds, and it should"
        " use `Playwright` to look at individual stills along the timeline to make sure they line"
        " up ([[agent-eyes]]). Per the speaker, Fable 5.2 does this unprompted, but you can ask"
        " for it explicitly. He also suggests bringing in a separate model, another Fable"
        " instance or a different vendor's model, to review the work before it is handed over."
        " For a simple JavaScript piece he calls that optional; at `Three.js` and especially"
        " Blender he says the extra checks are worth it, because a mistake found after hours of"
        " rendering is a much bigger loss.",
    ],

    "numbers": [
        {"value": "9", "unit": " vs 900", "label": "frames to change at storyboard vs after the build"},
        {"value": "6–12", "unit": "", "label": "storyboard stills, one per major beat"},
        {"value": "30–45", "unit": " min", "label": "waiting on each full build you then redo"},
    ],

    "analogy": None,

    "practice": [
        "Collect reference videos, images or styles before writing the first prompt.",
        "Don't open with \"copy this but change X\"; ask for a storyboard first.",
        "Ask for one still per major beat, and make your edits on those stills.",
        "Approve the storyboard before letting the full build start.",
        "For Blender or long renders, ask for a gray-box preview before the final render.",
        "Tell the agent to check individual frames in the browser as it builds.",
        "On 3D work, have a second model review the output before you see it.",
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
        {
            "title": "Previews scale with the build",
            "caption": "Each level adds a check before the expensive step. Per the speaker;"
                       " not a measured comparison.",
            "svg": '''<svg viewBox="0 0 520 170" role="img"
  aria-label="Three rows. JavaScript: storyboard, then build with frame checks. Three.js: storyboard, build with frame checks, second model review worth adding. Blender: storyboard, gray box preview, second model review, then hours of rendering.">
  <text x="0" y="30" class="d-node">JavaScript</text>
  <rect x="110" y="14" width="90" height="26" rx="4" fill="var(--surface-2)" stroke="var(--signal)"/>
  <text x="155" y="32" text-anchor="middle" class="d-label">storyboard</text>
  <rect x="210" y="14" width="100" height="26" rx="4" fill="var(--surface-2)" stroke="var(--line)"/>
  <text x="260" y="32" text-anchor="middle" class="d-label">frame checks</text>
  <text x="0" y="85" class="d-node">Three.js</text>
  <rect x="110" y="69" width="90" height="26" rx="4" fill="var(--surface-2)" stroke="var(--signal)"/>
  <text x="155" y="87" text-anchor="middle" class="d-label">storyboard</text>
  <rect x="210" y="69" width="100" height="26" rx="4" fill="var(--surface-2)" stroke="var(--line)"/>
  <text x="260" y="87" text-anchor="middle" class="d-label">frame checks</text>
  <rect x="320" y="69" width="90" height="26" rx="4" fill="var(--surface-2)" stroke="var(--line)"/>
  <text x="365" y="87" text-anchor="middle" class="d-label">2nd model</text>
  <text x="0" y="140" class="d-node">Blender</text>
  <rect x="110" y="124" width="90" height="26" rx="4" fill="var(--surface-2)" stroke="var(--signal)"/>
  <text x="155" y="142" text-anchor="middle" class="d-label">storyboard</text>
  <rect x="210" y="124" width="100" height="26" rx="4" fill="var(--surface-2)" stroke="var(--signal)"/>
  <text x="260" y="142" text-anchor="middle" class="d-label">gray box</text>
  <rect x="320" y="124" width="90" height="26" rx="4" fill="var(--surface-2)" stroke="var(--line)"/>
  <text x="365" y="142" text-anchor="middle" class="d-label">2nd model</text>
  <rect x="420" y="124" width="100" height="26" rx="4" fill="var(--interference)" opacity="0.35"/>
  <text x="470" y="142" text-anchor="middle" class="d-label">hours of render</text>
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
