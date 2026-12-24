NOTE = {
    "id": "motion-as-frames",
    "concept": "Code turns into motion one still at a time",
    "one_liner": "An agent makes motion graphics without any image or video model by writing code"
                 " that draws each frame, changing it slightly per frame, and stitching the stills"
                 " into a video.",

    "prerequisites": [],
    "related": ["agent-eyes"],

    "skeleton": [
        "No image model, no video model. Just code.",
        "The code sets the colour of every pixel in one still.",
        "Small changes across many stills make the motion.",
        "FFmpeg stitches the stills into a video.",
        "Playwright lets the agent look at any single still.",
    ],

    "mechanism": [
        "The video's first level of motion design uses no generative image or video model at"
        " all. The agent writes JavaScript that decides what colour each pixel on screen is, which"
        " gives one still image. It then makes small edits to that still across many frames, and"
        " the frames played in sequence are the animation.",

        "Two free, open-source tools carry the rest. `FFmpeg` cuts and stitches the frames into"
        " a video file. `Playwright` opens the frames in a real browser so the agent can see what"
        " each one actually looks like, rather than trusting that the code it wrote draws what it"
        " meant to.",

        "Because the work is a sequence of separate stills, every frame can be pulled out and"
        " looked at on its own. That one property is what the rest of the workflow uses: you can"
        " ask for a handful of key stills before the full build ([[storyboard-before-build]]),"
        " and the agent can check any frame on the timeline during the build"
        " ([[agent-eyes]]). The speaker presents the same workflow at all three levels, including"
        " `Three.js` and Blender ([[motion-design-levels]]).",
        "The same holds for illustration. Peter Yang has Claude draw app pets in code from a child's sketches, then publish a draft artifact showing every move (idle, hop, wave, sleep, dance) to review before they go into the app.",
    ],

    "numbers": [],

    "analogy": None,

    "practice": [
        "Start motion work in plain code before reaching for a video generator.",
        "Install FFmpeg for stitching and Playwright so the agent can see frames.",
        "Ask the agent to check individual frames in the browser, not just the final file.",
        "Ask for a draft artifact that shows every animation side by side before wiring it in.",
    ],

    "diagrams": [
        {
            "title": "From code to video",
            "caption": "Each still can be inspected on its own, which is what makes storyboards"
                       " and frame checks possible.",
            "svg": '''<svg viewBox="0 0 520 150" role="img"
  aria-label="Code produces still frames one, two, three and so on, each slightly changed. FFmpeg stitches them into a video. Playwright opens any single frame so the agent can check it.">
  <rect x="0" y="40" width="80" height="40" rx="4" fill="var(--surface-2)" stroke="var(--line)"/>
  <text x="40" y="65" text-anchor="middle" class="d-node">Code</text>
  <line x1="80" y1="60" x2="110" y2="60" stroke="var(--muted)"/>
  <rect x="110" y="40" width="50" height="40" rx="3" fill="var(--surface-2)" stroke="var(--line)"/>
  <text x="135" y="65" text-anchor="middle" class="d-num">1</text>
  <rect x="170" y="40" width="50" height="40" rx="3" fill="var(--surface-2)" stroke="var(--signal)"/>
  <text x="195" y="65" text-anchor="middle" class="d-num">2</text>
  <rect x="230" y="40" width="50" height="40" rx="3" fill="var(--surface-2)" stroke="var(--line)"/>
  <text x="255" y="65" text-anchor="middle" class="d-num">3</text>
  <text x="300" y="65" text-anchor="middle" class="d-label">…</text>
  <line x1="320" y1="60" x2="350" y2="60" stroke="var(--muted)"/>
  <rect x="350" y="40" width="80" height="40" rx="4" fill="var(--surface-2)" stroke="var(--line)"/>
  <text x="390" y="65" text-anchor="middle" class="d-node">FFmpeg</text>
  <line x1="430" y1="60" x2="450" y2="60" stroke="var(--muted)"/>
  <rect x="450" y="40" width="70" height="40" rx="4" fill="var(--surface-2)" stroke="var(--line)"/>
  <text x="485" y="65" text-anchor="middle" class="d-node">Video</text>
  <path d="M195 80 V110" fill="none" stroke="var(--signal)" stroke-width="2"/>
  <text x="195" y="130" text-anchor="middle" class="d-fix">Playwright: check this frame</text>
  <text x="195" y="24" text-anchor="middle" class="d-label">stills, slightly changed each time</text>
</svg>''',
        },
    ],

    "source": {
        "url": "https://www.youtube.com/watch?v=uoRNXp77Vwc",
        "channel": "Chase AI",
        "title": "Give Me 13 Minutes, I'll Make You Disgustingly Good at Motion Design",
        "duration": "12:57",
    },
    "also": [{'url': 'https://www.youtube.com/watch?v=qH1I5qr3PD4', 'channel': 'Peter Yang', 'title': 'Learn 95% of Claude Code in 30 Minutes (Updated for Opus 5.6)', 'duration': '29:50'}],
}
