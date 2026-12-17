NOTE = {
    "id": "forced-delegation",
    "concept": "Forced delegation",
    "one_liner": "Ordering an agent to always use sub-agents makes it do the work twice: the"
                 " specialist looks things up, then the main agent looks them up again.",

    "prerequisites": ["expiring-rules"],
    "related": ["single-job-agents", "parallel-worktree-agents"],

    "skeleton": [
        "Claude already delegates when it judges it worthwhile.",
        "\"Delegate everything\" removes that judgement.",
        "The specialist looks it up. Then Claude looks it up again.",
        "Making it mandatory raised cost per ticket about 55%.",
        "Say when delegation pays, not that it must happen.",
    ],

    "mechanism": [
        "A sub-agent works in its own context. It runs its own lookups and returns a report, not"
        " the evidence it read. The main agent still has to act on the answer, so it often goes"
        " and reads the same source itself. On a small job those lookups *were* the job, so"
        " delegating has bought a second copy of it.",

        "Anthropic isolated this with one harness in two versions: a specialist agent that was"
        " available, and the same specialist made mandatory for fact-finding. Requiring it took"
        " the cost from 1.63¢ to 2.52¢ per ticket, about 55% more. The specialist was identical"
        " in both. What the rule removed was Claude's option not to call it.",

        "Delegation pays when the split saves more than the handoff costs: large jobs that break"
        " into independent pieces, where no piece needs re-reading by the parent. Work the agent"
        " could finish with a handful of tool calls is below that line. This doesn't contradict"
        " [[single-job-agents]]: there the stages are distinct jobs. Here one job is done twice.",

        "Cristian Ionesi offers a middle path between mandatory and silent: tell Claude to use"
        " sub-agents *as needed*, which nudges it towards delegating without forcing it. He also"
        " asks for sub-agents on a slightly smaller model than the parent, because by default it"
        " may launch them at the same level and spend more than the job needs. Both are his own"
        " practice, not findings from Anthropic's post, whose advice is to tell Claude when"
        " delegation is worthwhile and to avoid making it mandatory.",
    ],

    "numbers": [
        {"value": "~55%", "unit": "", "label": "higher cost per ticket when the specialist was"
                                               " required rather than available"},
        {"value": "1.63¢ → 2.52¢", "unit": "", "label": "per ticket, optional versus mandatory,"
                                                        " in Anthropic's benchmark"},
    ],

    "analogy": None,

    "practice": [
        "Delete \"delegate everything possible to sub-agents\".",
        "Write the condition instead: big jobs that split into independent pieces.",
        "Name the exception: anything a handful of tool calls can finish stays put.",
        "Check a transcript for the same lookup in both the sub-agent and the parent.",
        "Say \"use sub-agents as needed\" rather than \"always\" or nothing (speaker's practice).",
        "Ask for sub-agents on a smaller model than the parent (speaker's practice).",
    ],

    "diagrams": [
        {
            "title": "Same question, two sets of lookups",
            "caption": "When delegation is mandatory, the report comes back and Claude often"
                       " reads the source again anyway. The upper path is the specialist's; the"
                       " lower one is the repeat.",
            "svg": '''<svg viewBox="0 0 480 220" role="img"
  aria-label="A ticket goes to Claude. Claude must send fact-finding to a specialist, which looks up the order and sends back a report. Claude then looks up the same order directly, so the lookup is paid for twice. Cost rises from 1.63 to 2.52 cents per ticket.">
  <rect x="0" y="82" width="110" height="46" rx="5" fill="var(--surface-2)" stroke="var(--signal)"/>
  <text x="55" y="110" class="d-node" text-anchor="middle">Claude</text>
  <rect x="180" y="14" width="120" height="46" rx="5" fill="var(--surface-2)" stroke="var(--interference)"/>
  <text x="240" y="42" class="d-node" text-anchor="middle">specialist</text>
  <rect x="370" y="82" width="110" height="46" rx="5" fill="var(--surface-2)" stroke="var(--line)"/>
  <text x="425" y="110" class="d-node" text-anchor="middle">order data</text>
  <path d="M40 82 V30 H180" fill="none" stroke="var(--interference)" stroke-width="1.5"/>
  <text x="50" y="22" class="d-label">must delegate</text>
  <path d="M180 48 H80 V82" fill="none" stroke="var(--muted)" stroke-width="1.5" stroke-dasharray="4 3"/>
  <text x="92" y="66" class="d-label">report</text>
  <path d="M300 37 H425 V82" fill="none" stroke="var(--interference)" stroke-width="1.5"/>
  <text x="312" y="29" class="d-num">lookup 1</text>
  <path d="M110 105 H370" fill="none" stroke="var(--interference)" stroke-width="1.5"/>
  <text x="240" y="97" class="d-num" text-anchor="middle">lookup 2, same order</text>
  <text x="0" y="164" class="d-label">optional</text>
  <rect x="80" y="152" width="194" height="16" rx="3" fill="var(--signal)" opacity="0.6"/>
  <text x="284" y="165" class="d-fix">1.63¢</text>
  <text x="0" y="198" class="d-label">required</text>
  <rect x="80" y="186" width="300" height="16" rx="3" fill="var(--interference)" opacity="0.6"/>
  <text x="390" y="199" class="d-num">2.52¢</text>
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
