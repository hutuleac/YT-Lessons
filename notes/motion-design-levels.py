NOTE = {
    "id": "motion-design-levels",
    "concept": "Three levels of agent motion design",
    "one_liner": "Plain JavaScript, Three.js and Blender run the same workflow, and each step up"
                 " buys more camera freedom, realism and reuse at the price of more complexity and"
                 " slower builds.",

    "prerequisites": ["motion-as-frames"],
    "related": ["storyboard-before-build", "skill-from-corrections"],

    "skeleton": [
        "JavaScript: flat 2D explainers, all code.",
        "Three.js: a small 3D engine in the browser.",
        "Pick Three.js for camera moves and many angles.",
        "Blender: real 3D assets you can reuse anywhere.",
        "Each level costs more time and more ways to fail.",
        "The workflow is the same at every level.",
    ],

    "mechanism": [
        "*Level one, JavaScript,* is pure code turned into frames ([[motion-as-frames]]). It"
        " suits flat, 2D explainer-style video. The speaker calls it the most important level,"
        " not because it looks best, but because it is where you learn the workflow you will"
        " reuse at the other two.",

        "*Level two, `Three.js`,* is a JavaScript library that builds a miniature game engine"
        " in the browser, so camera angle, lighting and movement become things you can control."
        " His rule of thumb: move up when there is a lot of camera movement, when you want to see"
        " the object from many angles, or when it should be an asset in its own right rather"
        " than a flat picture. It is also the natural choice for motion on websites and browser"
        " games. A useful trick is to build a piece in plain JavaScript first, then port it to"
        " `Three.js` and add the camera work.",

        "*Level three, Blender,* makes true 3D assets: more realistic, and reusable. The same"
        " asset can go into a game engine such as Unreal, be relit, or be placed in other scenes."
        " The cost is complexity and time, and per the speaker it is where the model starts to"
        " leave its comfort zone. The agent can drive Blender through the Blender MCP or by"
        " writing Python scripts that run Blender headlessly, with no window. He prefers scripts"
        " but says neither is wrong, and that with no preference you can let the model pick.",

        "Two things change as you climb. Builds get slower, so catching a mistake early is"
        " worth more, which is why he adds a gray-box preview at the Blender level"
        " ([[storyboard-before-build]]). And the model needs more outside help, which is why"
        " Blender is the one level where he loads a third-party skill pack"
        " ([[skill-from-corrections]]). Long Blender renders can also outgrow a single home"
        " GPU; in his example one clip would have taken over two hours on his own card.",

        "Around all three sits the editing harness. Doing every edit through the chat window"
        " gets clunky for video, so he suggests an AI-native video editor that lives inside"
        " Claude Code: an off-the-shelf one such as Remotion or HyperFrames, or, his own longer-term"
        " preference, one you build to fit your own style and feed with your reference videos.",
    ],

    "numbers": [
        {"value": "3", "unit": "", "label": "levels: JavaScript, Three.js, Blender"},
        {"value": "26", "unit": "", "label": "Blender skills in the pack he loads at level three"},
        {"value": "2+", "unit": " h", "label": "one Blender clip's render on his single GPU"},
    ],

    "analogy": None,

    "practice": [
        "Learn the workflow in plain JavaScript before moving to 3D.",
        "Move to Three.js when the piece needs camera moves or many angles.",
        "Build in JavaScript first, then port to Three.js to add camera work.",
        "Use Blender when you need realism or an asset you will reuse.",
        "Drive Blender with headless Python scripts or the Blender MCP; either works.",
        "Load Blender-specific skills, since the model is weaker there.",
        "Edit video through an editor that lives inside Claude Code, not the chat alone.",
        "Check how long a render will take on your hardware before committing to Blender.",
    ],

    "diagrams": [
        {
            "title": "What each level buys and costs",
            "caption": "Same workflow on every level. Positions are illustrative, not measured.",
            "svg": '''<svg viewBox="0 0 520 230" role="img"
  aria-label="Three levels as rising steps. JavaScript: 2D explainers, cheapest and fastest. Three.js: camera moves, many angles, web and browser games. Blender: realistic, reusable 3D assets, slowest and most complex. An arrow along the bottom shows build time and complexity rising; an arrow on the left shows realism and reuse rising.">
  <rect x="60" y="150" width="140" height="50" rx="4" fill="var(--surface-2)" stroke="var(--line)"/>
  <text x="70" y="170" class="d-node">JavaScript</text>
  <text x="70" y="188" class="d-label">2D explainers</text>
  <rect x="210" y="95" width="140" height="105" rx="4" fill="var(--surface-2)" stroke="var(--line)"/>
  <text x="220" y="115" class="d-node">Three.js</text>
  <text x="220" y="133" class="d-label">camera moves,</text>
  <text x="220" y="149" class="d-label">many angles, web</text>
  <rect x="360" y="40" width="150" height="160" rx="4" fill="var(--surface-2)" stroke="var(--signal)"/>
  <text x="370" y="60" class="d-node">Blender</text>
  <text x="370" y="78" class="d-label">realistic,</text>
  <text x="370" y="94" class="d-label">reusable assets</text>
  <path d="M30 200 V30" fill="none" stroke="var(--signal)" stroke-width="2"/>
  <text x="20" y="20" class="d-fix">realism, reuse</text>
  <path d="M60 215 H510" fill="none" stroke="var(--interference)" stroke-width="2"/>
  <text x="285" y="230" text-anchor="middle" class="d-label">build time and complexity</text>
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
