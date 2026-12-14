NOTE = {'id': 'narrow-evals',
 'concept': 'Narrow pass/fail evals',
 'one_liner': 'Check one observed failure at a time with a yes-or-no verdict, using the cheapest '
              'grader that can do it.',
 'prerequisites': ['error-analysis'],
 'related': ['goal-judge', 'checkable-oracle', 'deterministic-gauntlet'],
 'skeleton': ['One check for one failure. Pass or fail.',
              'Code first, then a classifier, then an LLM judge.',
              'A generic helpfulness score hides the real fault.',
              'Not every problem needs an eval.'],
 'mechanism': ['There are three ways to grade a trace. *Plain code* is fast and cheap and fits any '
               'failure with a clear rule, such as the agent offering new flights on a fare that '
               'cannot change. A *classifier* is a small model that labels a trace; the video '
               'points to a new class of cheap, fast decision models. An *LLM judge* is a second '
               'model that reads the trace against your written definition of the failure.',
               'The speaker asks for binary verdicts. A score from 1 to 5 moves around between '
               'runs of the same model. A good judge prompt covers one failure, defines it with '
               'its edge cases, gives a few pass and fail examples, and asks for the reasoning '
               'before the verdict so you can inspect it.',
               'Generic metrics (usefulness, tone, faithfulness on a 1 to 5 scale) are often '
               'switched on because a framework ships them. The invented fee reply was polite and '
               'well formatted, so a helpfulness score would rank it near the top.',
               'Every eval costs time and money to build and keep. The video gives four tests '
               'before writing one: you have seen or reproduced the failure in traces; you expect '
               'to change the fix and test again; it concerns a concrete claim or outcome; and it '
               'has a clear pass or fail. A one-line prompt change that settles a small issue '
               'probably needs none. Evals also age, so keep updating them as new failures appear.',
               'A trusted check can run in three places: in CI on every code change, on live '
               'traffic to watch failures over time, and as an inline guardrail that blocks a bad '
               'reply. A guardrail sits in the request path, so only the simplest and fastest '
               'checks belong there.'],
 'numbers': [{'value': '3', 'unit': 'graders', 'label': 'code, classifier, LLM judge'},
             {'value': '4', 'unit': 'tests', 'label': 'before an eval is worth writing'},
             {'value': '3', 'unit': 'places', 'label': 'to run it: CI, live traffic, guardrail'}],
 'analogy': {'text': 'Think about this as unit tests that you can write.',
             'note': 'Said of the code checks: a fixed rule, a repeatable answer, run on every '
                     'change.'},
 'practice': ['Confirm the failure in real traces before building its check.',
              'Write it as pass or fail, one failure per check.',
              'Use code if the rule is clear; reach for a model only if it is not.',
              'Put only fast, reliable checks in the request path.'],
 'diagrams': [{'title': 'Use the cheapest grader that works',
               'caption': 'Move down only when the step above cannot decide.',
               'svg': '<svg viewBox="0 0 480 210" role="img" aria-label="Three graders, cheapest '
                      'first: plain code for clear rules, a small classifier for a good or bad '
                      'label, a language model judge for a written definition of failure. Use the '
                      'first one that can do the job."><rect x="20" y="14" width="300" height="48" '
                      'rx="8" fill="var(--surface-2)" stroke="var(--signal)" '
                      'stroke-width="1.5"/><text x="170.0" y="35.0" text-anchor="middle" '
                      'class="d-node">Plain code</text><text x="170.0" y="53.0" '
                      'text-anchor="middle" class="d-label">a clear rule, like a unit '
                      'test</text><rect x="80" y="78" width="300" height="48" rx="8" '
                      'fill="var(--surface-2)" stroke="var(--line)" stroke-width="1.5"/><text '
                      'x="230.0" y="99.0" text-anchor="middle" '
                      'class="d-node">Classifier</text><text x="230.0" y="117.0" '
                      'text-anchor="middle" class="d-label">a small model labels it</text><rect '
                      'x="140" y="142" width="300" height="48" rx="8" fill="var(--surface-2)" '
                      'stroke="var(--line)" stroke-width="1.5"/><text x="290.0" y="163.0" '
                      'text-anchor="middle" class="d-node">LLM judge</text><text x="290.0" '
                      'y="181.0" text-anchor="middle" class="d-label">reads against a '
                      'definition</text><text x="460" y="42" text-anchor="end" '
                      'class="d-label">cheap, fast</text><text x="20" y="171" '
                      'class="d-label">costs more</text></svg>'}],
 'source': {'url': 'https://youtu.be/WlCz8NFnyM4',
            'channel': 'Prompt Engineering',
            'title': 'How to Test AI Agents: A Practical Guide to AI Evals',
            'duration': '20:38'},
 'also': [{'url': 'https://hamel.dev/blog/posts/evals-faq/',
           'channel': 'Hamel Husain and Shreya Shankar',
           'title': 'AI Evals: Everything You Need to Know',
           'duration': 'article'}]}
