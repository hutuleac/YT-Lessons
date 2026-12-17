NOTE = {
    "id": "visible-limits",
    "concept": "Claude plans around the limits it can see",
    "one_liner": "A budget or a warning in the context is a fact the model acts on — so a false"
                 " limit changes the work even when nothing enforces it.",

    "prerequisites": ["expiring-rules"],
    "related": ["effort-levels", "context-window"],

    "skeleton": [
        "The model can't tell a real limit from a made-up one.",
        "A tiny budget made Claude stop early and write handoff notes.",
        "Nobody was there to read them.",
        "\"Be extra careful\" bought an extra check, not better work.",
        "Show true limits. Set effort in the setting.",
    ],

    "mechanism": [
        "An agent knows its situation only through its context. A remaining-token count returned"
        " with a tool result looks like any other fact there, and nothing marks it as arbitrary."
        " So the model does the sensible thing with it: it plans to land inside the number.",

        "Anthropic tested this with a 12-ticket support shift and a 6,000-token budget shown as a"
        " countdown. Nothing enforced it. As the number ran low, Claude stopped working and wrote"
        " handoff notes for a next shift that didn't exist. It resolved 41% of the late-shift"
        " tickets, the last five of each shift. With the countdown starting at 40,000, it"
        " resolved all of them. (The video gives 41% as the share of all tickets; Anthropic's"
        " post limits it to those last five.)",

        "Emotional pressure is the same kind of signal. Told to \"be extra careful on every"
        " ticket\", Claude had to turn the phrase into an action, so it added a refund-history"
        " check. Cost rose about 11% with no added benefit. The words carried no information about"
        " what was at risk, only that something was. If you want more thinking, that is a setting:"
        " see [[effort-levels]].",

        "The speaker adds that a limit can mislead upward too, with Fable 5.2 overspending when"
        " told its budget is large. We couldn't find that in Anthropic's post, so treat it as the"
        " speaker's claim.",

        "Anthropic's post frames the fix as showing Claude \"the real time and token limits it"
        " should plan around\" and saying \"whether to finish quickly or use the resources"
        " available\". A time budget lets Claude pace itself and keep more sub-agents working in"
        " parallel. Cristian Ionesi's examples show the two directions: \"edit these videos in 20"
        " minutes\" should push it to split the work across helpers, while \"I have two hours, I"
        " want it complete\" lets it go deeper one piece at a time. He warns about both failure"
        " modes: a budget set too small makes it stop halfway, and a limit you hide can make it"
        " cut the work short on its own guess. The post's version of the second is that Claude"
        " \"can't plan around a limit it can't see.\"",
    ],

    "numbers": [
        {"value": "41%", "unit": "", "label": "of late-shift tickets resolved with a"
                                              " 6,000-token countdown"},
        {"value": "100%", "unit": "", "label": "of the same tickets resolved with a 40,000-token"
                                               " countdown"},
        {"value": "~11%", "unit": "", "label": "extra cost from \"be extra careful on every"
                                               " ticket\""},
    ],

    "analogy": None,

    "practice": [
        "Show the real budget and the real time left, or show nothing.",
        "Size a visible budget to the whole task. Keep a hard limit behind it as a backstop.",
        "Cut \"be extra careful\" and \"this is critical\". Name the specific risk instead.",
        "Raise the effort setting when you want more thinking.",
        "If an agent quits early, look for a countdown in its tool results first.",
        "Tell Claude the deadline, and whether you want speed or completeness.",
        "Don't set a budget smaller than the job; it will stop halfway.",
    ],

    "diagrams": [
        {
            "title": "Twelve tickets, two countdowns",
            "caption": "The work was identical and neither budget was enforced. Only the number"
                       " Claude could see was different. Percentages are for the last five tickets.",
            "svg": '''<svg viewBox="0 0 480 224" role="img"
  aria-label="Two shifts of twelve tickets. With a visible 6,000-token countdown, 41 percent of the last five tickets are resolved as Claude stops to write handoff notes. With a visible 40,000-token countdown, 100 percent of the last five are resolved.">
  <text x="0" y="16" class="d-num">6,000 tokens shown</text>
  <g fill="var(--surface-2)" stroke="var(--line)">
    <rect x="0" y="28" width="32" height="32" rx="4"/><rect x="38" y="28" width="32" height="32" rx="4"/><rect x="76" y="28" width="32" height="32" rx="4"/><rect x="114" y="28" width="32" height="32" rx="4"/><rect x="152" y="28" width="32" height="32" rx="4"/><rect x="190" y="28" width="32" height="32" rx="4"/><rect x="228" y="28" width="32" height="32" rx="4"/>
  </g>
  <rect x="276" y="28" width="204" height="32" rx="4" fill="none" stroke="var(--interference)" stroke-dasharray="4 3"/>
  <rect x="276" y="28" width="84" height="32" rx="4" fill="var(--interference)" opacity="0.5"/>
  <text x="318" y="49" class="d-node" text-anchor="middle">41%</text>
  <text x="420" y="49" class="d-label" text-anchor="middle">handoff notes</text>
  <text x="0" y="82" class="d-label">first seven tickets</text>
  <text x="276" y="82" class="d-label">last five tickets</text>
  <text x="0" y="128" class="d-fix">40,000 tokens shown</text>
  <g fill="var(--surface-2)" stroke="var(--line)">
    <rect x="0" y="140" width="32" height="32" rx="4"/><rect x="38" y="140" width="32" height="32" rx="4"/><rect x="76" y="140" width="32" height="32" rx="4"/><rect x="114" y="140" width="32" height="32" rx="4"/><rect x="152" y="140" width="32" height="32" rx="4"/><rect x="190" y="140" width="32" height="32" rx="4"/><rect x="228" y="140" width="32" height="32" rx="4"/>
  </g>
  <rect x="276" y="140" width="204" height="32" rx="4" fill="var(--signal)" opacity="0.5"/>
  <text x="378" y="161" class="d-node" text-anchor="middle">100% resolved</text>
  <text x="0" y="212" class="d-label">neither limit was enforced</text>
</svg>''',
        },
    ],

    "source": {
        "url": "https://www.youtube.com/watch?v=YafF4wKPeJ0",
        "channel": "Better Stack",
        "title": "Anthropic: \"Your CLAUDE.md Is Making Claude Worse\"",
        "duration": "11:27",
    },

    "also": [
        {
            "url": "https://claude.dev/blog/unhobbling-agent-harnesses/",
            "channel": "Anthropic",
            "title": "Unhobbling Agent Harnesses",
            "duration": "article",
        },
        {
            "url": "https://www.youtube.com/watch?v=pSnHszOAD3s",
            "channel": "Cristian Ionesi | Agenți AI",
            "title": "Anthropic Ne-au Dat Noile Reguli Claude în 2027",
            "duration": "14:44",
        },
    ],
}
