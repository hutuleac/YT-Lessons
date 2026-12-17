NOTE = {
    "id": "prompt-audit",
    "concept": "The prompt audit",
    "one_liner": "Ask of every rule which failure, on which model, it was written for — and treat"
                 " each removal as a hypothesis to test, not a verdict.",

    "prerequisites": ["expiring-rules"],
    "related": ["claude-md-as-index", "docs-drift", "deterministic-gauntlet", "deletion-test"],

    "skeleton": [
        "Which failure, on which model, was this line for?",
        "Does that failure still happen?",
        "Keep the walls: permissions, secrets, destructive commands.",
        "On a real setup, most finds were stale facts.",
        "Re-run it when the model changes.",
    ],

    "mechanism": [
        "You can't judge a rule by reading it, because an expired rule and a vital one look the"
        " same on the page. What separates them is history. So Claude Code's `/doctor"
        " prompt-audit`, as the speaker describes it, lists every instruction file that loads,"
        " including the global ones in your home folder, runs git blame on the rules, and asks"
        " what each was added for and whether that still happens. It proposes a diff and edits"
        " nothing unless asked. For agents built on the API, `/claude-api prompt-audit` covers"
        " the prompts and `/claude-api harness-audit` the code around them.",

        "Some lines stay even when they match a removal pattern: project context, exact steps for"
        " destructive commands, and any rule still preventing a real failure. The speaker built a"
        " junk file from 19 real lines found in public repos. The audit flagged 10 problems in a"
        " minute and a half and left both guardrails word for word: no irreversible actions"
        " without permission, never expose secrets.",

        "What it finds may not be what you expect. Across 45 recently updated public CLAUDE.md"
        " files and 45 from popular repos, the speaker found old-model advice was mostly absent."
        " The habit that survived was capitals, in about one file in five. On their own setup,"
        " nearly all of about 20 proposed edits were stale facts and contradictions, such as"
        " rules pointing at skills and commands that no longer exist. Files decay because adding"
        " a line is easy and nothing prompts you to remove one.",

        "The payoff is real but modest, and not settled. Anthropic's audits cut cost per ticket by"
        " about 23% on average, on problems it had planted itself, and it calls the figure"
        " illustrative. The speaker ran one small bug-fixing job five times with a 25-word file"
        " and five times with the junk file. Every run passed. The junk file cost about 13% more"
        " at the median, but the ranges overlapped, so five runs each can't confirm a difference.",

        "The commands, per Anthropic's post: `/doctor prompt-audit` in Claude Code,"
        " `/claude-api prompt-audit` for a custom harness's prompts, and `/claude-api"
        " harness-audit` for the harness code itself. (Cristian Ionesi's video calls the last"
        " one a \"doctor harness audit\".) His routine adds practical steps the post doesn't list:"
        " update Claude Code first so the audit knows the latest rules, run it on a stronger"
        " model, then read the proposed plan, comment on it, and keep any rule you deliberately"
        " want before letting it apply the changes. The post's own advice is to run evals before"
        " and after, comparing score and cost. Both agree it is a repeat job: new models arrive"
        " roughly monthly, so the audit belongs to every model switch.",
    ],

    "numbers": [
        {"value": "~23%", "unit": "", "label": "lower cost per ticket after auditing problems"
                                               " Anthropic planted itself"},
        {"value": "~1 in 5", "unit": "files", "label": "of the CLAUDE.md files the speaker"
                                                       " sampled still use all-caps rules"},
        {"value": "10", "unit": "problems", "label": "flagged in a 19-line junk file, with both"
                                                     " guardrails kept"},
        {"value": "~20", "unit": "edits", "label": "proposed on the speaker's own setup, nearly"
                                                   " all stale facts or contradictions"},
        {"value": "~13%", "unit": "", "label": "higher median cost with the junk file; ranges"
                                               " overlapped over five runs each"},
    ],

    "analogy": None,

    "practice": [
        "Run `/doctor prompt-audit` in Claude Code, and read the diff before accepting it.",
        "Include your global file. Stale pointers collect there unseen.",
        "Keep anything that stops damage: permissions, secrets, destructive steps, tests.",
        "Remove a rule, run a real task, and restore it if the failure returns.",
        "Audit again when you switch models.",
        "Update Claude Code before auditing, and run the audit on a stronger model.",
        "Comment on the proposed plan and protect rules you want to keep before applying it.",
        "Use `/claude-api harness-audit` for harness code, not only prompts.",
    ],

    "diagrams": [
        {
            "title": "Two questions decide each line",
            "caption": "Whether a line prevents damage comes first, so a guardrail never reaches"
                       " the removal branch. Cutting is a test, and a returning failure puts the"
                       " rule back.",
            "svg": '''<svg viewBox="0 0 480 250" role="img"
  aria-label="Decision flow for one rule. First: does it stop real damage? If yes, keep it. If no: does the failure it was written for still happen on this model? If yes, keep it. If no, cut it and test; if the failure returns, restore the rule.">
  <rect x="0" y="10" width="270" height="48" rx="5" fill="var(--surface-2)" stroke="var(--line)"/>
  <text x="135" y="39" class="d-node" text-anchor="middle">Does it stop real damage?</text>
  <rect x="0" y="100" width="270" height="48" rx="5" fill="var(--surface-2)" stroke="var(--line)"/>
  <text x="135" y="129" class="d-node" text-anchor="middle">Does the failure still happen?</text>
  <rect x="0" y="190" width="270" height="48" rx="5" fill="none" stroke="var(--interference)" stroke-dasharray="4 3"/>
  <text x="135" y="219" class="d-num" text-anchor="middle">cut it, then test</text>
  <rect x="360" y="55" width="110" height="48" rx="5" fill="var(--surface-2)" stroke="var(--signal)"/>
  <text x="415" y="84" class="d-fix" text-anchor="middle">keep</text>
  <path d="M135 58 V100" stroke="var(--line)" stroke-width="1.5"/>
  <text x="145" y="84" class="d-label">no</text>
  <path d="M135 148 V190" stroke="var(--line)" stroke-width="1.5"/>
  <text x="145" y="174" class="d-label">no</text>
  <path d="M270 34 H415 V55" fill="none" stroke="var(--signal)" stroke-width="1.5"/>
  <text x="282" y="26" class="d-label">yes</text>
  <path d="M270 124 H395 V103" fill="none" stroke="var(--signal)" stroke-width="1.5"/>
  <text x="282" y="116" class="d-label">yes</text>
  <path d="M270 214 H435 V103" fill="none" stroke="var(--interference)" stroke-width="1.5" stroke-dasharray="4 3"/>
  <text x="282" y="206" class="d-label">failure returns</text>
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
