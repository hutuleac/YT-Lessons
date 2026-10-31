NOTE = {
    "id": "average-answer-pull",
    "concept": "The average-answer pull",
    "one_liner": "Left to choose its own approach, a model drifts to the average one — so taste and domain"
                 " knowledge are what keep your result from being everyone's result.",
    "prerequisites": [],
    "related": ["work-modes", "checkable-oracle"],
    "skeleton": [
        "A model is a statistical predictor: it regresses to the mean.",
        "Let it pick the approach and you get the average approach.",
        "The average answer is rarely right for your specific case.",
        "\"Make it like Steve Jobs\" does not substitute for taste.",
        "Learn the principles first, then choose the direction yourself.",
    ],
    "mechanism": [
        "The argument, as Lakhani gives it: these are next-word statistical models, so when you hand"
        " over the choice of approach — which regression, which design, which prompt — the"
        " likeliest pick is the most typical one. Models that can now write their own prompts don't"
        " change this; they go to the average prompt. That is a position he states as an educator,"
        " not a measured result.",

        "His examples: given a dataset the model offers five regression models, but with 20 years of"
        " research experience he finds the one it picks often isn't the right one. In design, the"
        " model gives a competent default, and naming a famous designer isn't enough to leave the"
        " average. As AI lets one person cover design, QA and research, the burden of judging taste"
        " falls back on that person.",
    ],
    "numbers": [],
    "analogy": None,
    "practice": [
        "Ask for three different approaches before accepting one.",
        "Learn the basics of the field yourself so you can tell the default from the right call.",
        "Never accept the first answer; push back or have the system prompt demand alternatives.",
    ],
    "diagrams": [],

    "source": {
        "url": "https://www.youtube.com/watch?v=vFOnDsy58NU",
        "channel": "Silicon Valley Girl",
        "title": "Harvard AI Professor: The People Most at Risk From AI Aren’t Who You Think",
        "duration": "51:35",
    },
}
