NOTE = {
    "id": "scoped-rules",
    "concept": "Say when a rule applies, and why",
    "one_liner": "A rule you keep should name where it applies and the reason behind it, because a"
                 " global rule fires where it's wrong and a bare rule can't be extended to the"
                 " cases it didn't name.",

    "prerequisites": ["expiring-rules"],
    "related": ["prompt-audit", "claude-md-as-index"],

    "skeleton": [
        "A global rule fires on every task, including the wrong ones.",
        "Name where the rule applies.",
        "Name why it applies.",
        "The reason lets Claude carry the rule to cases you never named.",
        "\"For Instagram, write short: people are scrolling.\"",
    ],

    "mechanism": [
        "Cutting expired rules ([[expiring-rules]]) leaves the ones that still earn their place."
        " Anthropic's advice for those is short: \"For the rules you keep, say when they apply"
        " and why.\" Its own example is a fixed rule about how densely to comment code, which"
        " made sense somewhere but \"could be wrong for a codebase with detailed docstrings.\" A"
        " rule written for everything gets applied everywhere, including the places its author"
        " never pictured.",

        "Cristian Ionesi's example makes the two halves concrete. \"Always write short\" is a"
        " rule for the whole domain. \"For Instagram, write short, because people are"
        " scrolling\" limits it to one place, and the reason is extra information Claude can use"
        " elsewhere. Knowing that the audience scrolls fast, it can work out on its own that a"
        " Short has to hook in its first three seconds, though nobody wrote a rule about"
        " Shorts. A bare rule only covers the cases it names; a reason covers the cases that"
        " share its cause.",

        "This is the same shift as giving the goal instead of the steps. A capable model does"
        " better when it understands what you are after than when it is told what to do, and a"
        " rule's reason is a small piece of what you are after. The Instagram example and the"
        " three-second inference are the speaker's illustration, not a tested result.",
    ],

    "numbers": [],

    "analogy": None,

    "practice": [
        "Replace global style rules with scoped ones: \"for X, do Y\".",
        "Add the reason to every rule you keep: \"because Z\".",
        "Delete a rule when you can't say where or why it applies.",
        "When a rule misfires on a task, scope it rather than adding an exception.",
    ],

    "diagrams": [
        {
            "title": "Bare rule vs scoped rule with a reason",
            "caption": "The reason reaches cases the rule never named. Illustrative example from"
                       " the video.",
            "svg": '''<svg viewBox="0 0 520 200" role="img"
  aria-label="Left: the bare rule always write short applies to Instagram posts, which is right, and also to a long technical guide, which is wrong. Right: the rule for Instagram write short because people scroll applies to Instagram posts, leaves the long guide alone, and its reason carries over to a Short, which needs a hook in the first three seconds.">
  <text x="0" y="16" class="d-node">"Always write short"</text>
  <rect x="0" y="34" width="220" height="34" rx="4" fill="var(--surface-2)" stroke="var(--signal)"/>
  <text x="12" y="56" class="d-label">Instagram post: right</text>
  <rect x="0" y="80" width="220" height="34" rx="4" fill="var(--interference)" opacity="0.35"/>
  <text x="12" y="102" class="d-label">long technical guide: wrong</text>
  <text x="0" y="140" class="d-label">fires everywhere</text>

  <text x="280" y="16" class="d-node">"For Instagram, short:</text>
  <text x="280" y="30" class="d-node">people scroll"</text>
  <rect x="280" y="40" width="240" height="34" rx="4" fill="var(--surface-2)" stroke="var(--signal)"/>
  <text x="292" y="62" class="d-label">Instagram post: right</text>
  <rect x="280" y="86" width="240" height="34" rx="4" fill="var(--surface-2)" stroke="var(--line)"/>
  <text x="292" y="108" class="d-label">long guide: left alone</text>
  <rect x="280" y="132" width="240" height="34" rx="4" fill="var(--surface-2)" stroke="var(--signal)"/>
  <text x="292" y="154" class="d-label">Short: hook in first 3 seconds</text>
  <text x="280" y="190" class="d-fix">the reason reaches a new case</text>
</svg>''',
        },
    ],

    "source": {
        "url": "https://www.youtube.com/watch?v=pSnHszOAD3s",
        "channel": "Cristian Ionesi | Agenți AI",
        "title": "Anthropic Ne-au Dat Noile Reguli Claude în 2027",
        "duration": "14:44",
    },
    "also": [
        {
            "url": "https://claude.dev/blog/unhobbling-agent-harnesses/",
            "channel": "Anthropic",
            "title": "Unhobbling Agent Harnesses",
            "duration": "article",
        },
    ],
}
