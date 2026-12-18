NOTE = {
    "id": "ambitious-prompting",
    "concept": "Ambitious prompting",
    "one_liner": "Ask for an outsized result — 100x faster, not just faster — and the model stops polishing"
                 " the edges and starts rethinking the whole approach.",
    "prerequisites": [],
    "related": ["average-answer-pull", "checkable-oracle", "goal-judge"],
    "skeleton": [
        "\"Make it faster\" gets wins on the margins.",
        "\"Make it 100x faster\" rules the margins out.",
        "Say the gain already exists, and the model keeps searching.",
        "It often finds 2–6x while chasing the 10x.",
        "A measurable target helps, but vague ones still move.",
        "Your ambition, not the model, is often the ceiling.",
    ],
    "mechanism": [
        "The speaker's explanation: asked to make a 13-minute job faster, a model can honestly succeed by"
        " shaving it to 12:59 — small fixes at the edges satisfy the request. Asked for 100x, no"
        " small fix can count, so the only route left is to question the design itself. The target"
        " changes what the model searches for, not just how hard it searches. That is his account of"
        " why it works; the video offers no controlled test.",

        "The sharper variant is the one he credits to Shopify's CEO: *a friend already found a 10x"
        " runtime speed-up here — find it.* Claiming the answer exists removes the easy exit of"
        " \"nothing more to gain\" and pushes the model through every corner of the code. The 10x"
        " need not be real. In his runs and the CEO's, the model usually reported it couldn't reach"
        " 10x — and handed back 2x, 3x or 6x on code everyone thought was already tuned.",

        "Speed is the easy case because it can be measured, which pairs naturally with a"
        " [[checkable-oracle]] or a [[goal-judge]]. For targets with no clear score, he leans on"
        " Felix Rieseberg's essay on ambition, which names three more directions beyond speed:"
        " *altitude* (aim at the outcome, not the task in front of you), *depth* (ask what a"
        " field-leading expert would ask — the questions a non-expert never thinks to type) and"
        " *range* (borrow tools and methods from other fields). Per summaries of the essay,"
        " Rieseberg treats speed as the familiar baseline and spends his attention on the other"
        " three. Depth is the same cure as for the [[average-answer-pull]]: expert questions pull"
        " the model off the typical answer.",

        "The caveats are his own. Ambitious tasks run long, so they need a mode that keeps the"
        " agent working and checking itself for hours, and that burns usage. Even with a vague"
        " goal — \"make the sound design 1000x better, I don't even know what to ask for\" — he got"
        " a result he preferred, but only after rounds of reviewing its choices one by one. All the"
        " figures are from a single tool of his own, measured by him.",
    ],
    "numbers": [
        {"value": "315", "unit": "x", "label": "faster repeated clip preparation, after the \"friend found 10x\" prompt"},
        {"value": "240 → 3", "unit": "s", "label": "to preview an edit, after \"100x better, 100x faster\""},
        {"value": "23 → 67", "unit": "of 68", "label": "layout errors caught, same prompt"},
        {"value": "30 → 9–13", "unit": "min", "label": "HD render time"},
        {"value": "89 → 49", "unit": "min", "label": "one long video, end to end, over several runs"},
        {"value": "6", "unit": "x", "label": "speed-up Shopify's CEO reports on code thought to be fully optimised"},
    ],
    "analogy": {
        "text": "George Dantzig arrived late to a statistics class, took two problems on the board for"
                " homework, and solved them — they were famous unsolved problems.",
        "note": "Believing a result is possible changes how hard and how widely you look. Telling the"
                " model \"someone already did it\" puts it in Dantzig's seat.",
    },
    "practice": [
        "Replace \"improve this\" with a number far past what you expect: 10x, 100x.",
        "When you suspect slack, say someone already found a 10x gain and ask the model to find it.",
        "Give it a measure when one exists — runtime, test pass rate, error count.",
        "For vague goals, ask for altitude, depth or range: the outcome, an expert's questions, other fields' tools.",
        "Run it more than once; each pass finds different wins.",
        "Budget for long runs, and review the result — big asks make big changes.",
    ],
    "diagrams": [],

    "source": {
        "url": "https://www.youtube.com/watch?v=bs5dZr_g2NU",
        "channel": "Chase AI",
        "title": "This NEW Prompting Technique Will Make You Better Than 99%",
        "duration": "11:24",
    },
}
