NOTE = {
    "id": "expiring-rules",
    "concept": "Rules expire when the model improves",
    "one_liner": "A rule written to cover a model's weakness keeps running after the weakness is"
                 " gone — and from then on it only adds cost, or blocks a better approach.",

    "prerequisites": [],
    "related": ["claude-md-as-index", "checkable-oracle", "harness-bloat", "prompt-audit"],

    "skeleton": [
        "Old models had weak spots, so people wrote rules to cover them.",
        "The models improved. The rules stayed.",
        "A rule for a fixed weakness is pure cost.",
        "A rule about how to work can block a better way.",
        "Weaker models may still need the bumpers.",
    ],

    "mechanism": [
        "A corrective rule is a patch: it has value only while the failure it patches still"
        " happens. Nothing in the file records which failure, or on which model, so when a new"
        " model stops making the mistake the rule carries on unchanged. Claude follows it anyway."
        " That is the mechanism behind Anthropic's December 2026 post on \"unhobbling\" agent"
        " harnesses: the instructions didn't get worse, the model underneath them moved.",

        "\"Double-check your work\" is the clean example. Older models did call jobs done without"
        " checking, so the line earned its place. Current ones check unprompted, so the rule"
        " sends Claude back to repeat a check it has just made. In Anthropic's support-desk"
        " benchmark, ordering Opus 5.5 to look an order up again after every refund or escalation"
        " raised cost per ticket by about 23%, with no performance gain.",

        "Rules about *how* to work fail differently: they cap the model at the method their"
        " author thought of. Anthropic removed over 80% of Claude Code's system prompt for models"
        " like Opus 5 and Fable 5, with no measurable loss on its coding evaluations. And when"
        " 1,000 agents worked on formalizing Fermat's Last Theorem, replacing a purpose-built"
        " platform with git and a plain SQL database let the lead agent design its own"
        " coordination tables. That run used a third of the output tokens of the earlier one —"
        " though it also used a newer model, so the tools can't take all the credit.",

        "The argument has a limit, and it is in the analogy: the bumpers you need depend on the"
        " bowler. A rule that is dead weight on the largest model can still be doing real work on"
        " a smaller one, so \"expired\" is always a claim about a rule *and* a model.",

        "Cristian Ionesi's Romanian walkthrough of the same post adds a caution the post itself"
        " doesn't state: newer models do best with fewer rules, but not with none, and you"
        " should give them what a very capable employee would need, the goal and some loose"
        " guidelines. That reading is his. The post's own chart plots performance against"
        " harness structure and only shows a newer model peaking higher at less structure. His"
        " summary also garbles two details: Claude Code removed over 80% of its *system prompt*,"
        " not \"80 instructions\", and the Fermat platform it replaced was Prove2Me.",
    ],

    "numbers": [
        {"value": "~23%", "unit": "", "label": "extra cost per ticket from a forced re-check,"
                                               " with no performance gain"},
        {"value": "80%+", "unit": "", "label": "of Claude Code's system prompt removed, with no"
                                               " measurable loss on coding evaluations"},
        {"value": "1/3", "unit": "", "label": "of the output tokens on the Fermat run using git"
                                              " and SQL (and a newer model)"},
    ],

    "analogy": {
        "text": "It's kind of like bowling bumpers. They keep a beginner's ball out of the gutter,"
                " but put a pro on that same lane, and now they can't do the cool, curvy trick shot"
                " anymore.",
        "note": "It explains why the same rule can help one model and hold back another. The"
                " bumper never changed; the bowler did.",
    },

    "practice": [
        "Replace \"double-check your work\" with a test command that has to pass.",
        "Swap a reviewer on every step for one check of the finished work against a clear goal.",
        "State the goal and the reason. Leave the steps to the model.",
        "When you add a corrective rule, record the failure and the model beside it.",
        "Don't strip rules for a smaller model because a larger one no longer needs them.",
        "Cut to what a capable employee would need, not to zero.",
    ],

    "diagrams": [
        {
            "title": "The rule stays flat while the model climbs past it",
            "caption": "Left of the crossing, the rule lifts the model over a real gap. Right of"
                       " it, the same rule is only cost. Illustrative shape, not measured data.",
            "svg": '''<svg viewBox="0 0 480 250" role="img"
  aria-label="A chart of model ability over successive releases. A flat dashed line marks the level a rule guarantees. The model's rising curve starts below the line, where the rule covers a gap, then crosses above it, where the rule only adds cost.">
  <path d="M40 130 L40 190 C120 184 180 164 240 130 Z" fill="var(--signal)" opacity="0.18"/>
  <path d="M240 130 C300 96 350 62 440 44 L440 130 Z" fill="var(--interference)" opacity="0.18"/>
  <path d="M40 20 V210 H450" fill="none" stroke="var(--line)" stroke-width="1.4"/>
  <path d="M40 130 H440" fill="none" stroke="var(--sand)" stroke-width="1.6" stroke-dasharray="6 4"/>
  <path d="M40 190 C120 184 180 164 240 130 C300 96 350 62 440 44" fill="none" stroke="var(--signal)" stroke-width="2.4"/>
  <circle cx="240" cy="130" r="5" fill="var(--ink)"/>
  <text x="50" y="120" class="d-label">what the rule guarantees</text>
  <text x="248" y="152" class="d-node">rule expires</text>
  <text x="52" y="156" class="d-fix">covers a gap</text>
  <text x="432" y="112" class="d-num" text-anchor="end">only adds cost</text>
  <text x="330" y="46" class="d-label" text-anchor="end">what the model does unaided</text>
  <text x="245" y="234" class="d-label" text-anchor="middle">model releases over time</text>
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
