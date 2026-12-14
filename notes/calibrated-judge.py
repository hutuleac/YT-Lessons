NOTE = {'id': 'calibrated-judge',
 'concept': 'Calibrating the judge',
 'one_liner': 'An LLM judge is just another model, so test it against traces you labelled yourself '
              'before you trust it.',
 'prerequisites': ['narrow-evals'],
 'related': ['goal-judge', 'error-analysis'],
 'skeleton': ['Label a batch yourself. That is the ground truth.',
              'Plain accuracy can hide a judge that passes everything.',
              'Track failures caught and good traces passed.',
              'Tune on one set. Test once on another.'],
 'mechanism': ['Run the judge on traces you have already marked pass or fail and count two kinds '
               'of error. A *missed failure* is one you failed and the judge passed. A *false '
               'alarm* is one you passed and the judge failed.',
               'Accuracy blends the two and follows whichever class is larger. If most traces are '
               'good, a judge that passes everything still looks accurate. So report the *true '
               'positive rate* (share of real failures caught) and the *true negative rate* (share '
               'of good traces passed) separately. The speaker also mentions F1 and leaves it for '
               'another video.',
               'Split the labelled traces three ways. The train set goes into the judge prompt as '
               'examples. The dev set is where you test and sharpen the failure definition; '
               'sometimes the judge is right and your label was wrong. Because every edit is '
               'steered by the dev set, you can reach 100% on it by overfitting, so keep a test '
               'set locked away and use it once at the end. That result is the honest one.',
               "The video gives no sizes. Husain and Shankar's FAQ suggests 100 to 200 labelled "
               'examples per failure, split about 10-20% train, 40-45% dev and 40-45% test.'],
 'numbers': [{'value': '100-200',
              'unit': 'labels',
              'label': 'per failure, per the Husain and Shankar FAQ'},
             {'value': '10-20', 'unit': '%', 'label': 'train: examples in the prompt (FAQ)'},
             {'value': '40-45',
              'unit': '%',
              'label': 'dev, and again for the locked test set (FAQ)'}],
 'analogy': None,
 'practice': ['Label a batch of traces pass or fail yourself.',
              'Report failures caught and good traces passed, not accuracy alone.',
              'Refine the judge on the dev set only.',
              'Run the locked test set once, when you are done tuning.'],
 'diagrams': [{'title': 'The judge that passes everything',
               'caption': 'A worked example with made-up numbers, not a measurement.',
               'svg': '<svg viewBox="0 0 480 220" role="img" aria-label="Illustrative example: 100 '
                      'traces, of which 90 are good and 10 are failures. A judge that passes '
                      'everything scores 90 percent accuracy, catches 0 of 10 failures, and passes '
                      '90 of 90 good traces."><text x="20" y="22" class="d-label">100 traces: 90 '
                      'good, 10 bad. The judge passes all.</text><text x="20" y="65" '
                      'class="d-node">Accuracy</text><rect x="180" y="48" width="220" height="24" '
                      'rx="4" fill="var(--surface-2)"/><rect x="180" y="48" width="198.0" '
                      'height="24" rx="4" fill="var(--muted)"/><text x="412" y="65" '
                      'class="d-num">90%</text><text x="20" y="117" class="d-node">Failures '
                      'caught</text><rect x="180" y="100" width="220" height="24" rx="4" '
                      'fill="var(--surface-2)"/><text x="412" y="117" class="d-num">0%</text><text '
                      'x="20" y="169" class="d-node">Good passed</text><rect x="180" y="152" '
                      'width="220" height="24" rx="4" fill="var(--surface-2)"/><rect x="180" '
                      'y="152" width="220.0" height="24" rx="4" fill="var(--signal)"/><text '
                      'x="412" y="169" class="d-num">100%</text><text x="180" y="204" '
                      'class="d-label">illustrative numbers</text></svg>'},
              {'title': 'Three sets of labels',
               'caption': 'Split sizes are from the Husain and Shankar FAQ.',
               'svg': '<svg viewBox="0 0 480 120" role="img" aria-label="Hand-labelled traces '
                      'split three ways: about 10 to 20 percent as examples in the judge prompt, '
                      '40 to 45 percent to refine the judge, and 40 to 45 percent locked away for '
                      'one final test."><rect x="10" y="30" width="69" height="44" rx="6" '
                      'fill="var(--sand)" opacity=".5"/><rect x="83" y="30" width="190" '
                      'height="44" rx="6" fill="var(--surface-2)" stroke="var(--line)"/><rect '
                      'x="277" y="30" width="193" height="44" rx="6" fill="var(--surface-2)" '
                      'stroke="var(--signal)" stroke-width="2"/><text x="44" y="57" '
                      'text-anchor="middle" class="d-node">Train</text><text x="178" y="57" '
                      'text-anchor="middle" class="d-node">Dev</text><text x="373" y="57" '
                      'text-anchor="middle" class="d-node">Test</text><text x="10" y="96" '
                      'class="d-label">10-20%</text><text x="178" y="96" text-anchor="middle" '
                      'class="d-label">40-45%, tune here</text><text x="373" y="96" '
                      'text-anchor="middle" class="d-label">40-45%, open once</text></svg>'}],
 'source': {'url': 'https://youtu.be/WlCz8NFnyM4',
            'channel': 'Prompt Engineering',
            'title': 'How to Test AI Agents: A Practical Guide to AI Evals',
            'duration': '20:38'},
 'also': [{'url': 'https://hamel.dev/blog/posts/evals-faq/',
           'channel': 'Hamel Husain and Shreya Shankar',
           'title': 'AI Evals: Everything You Need to Know',
           'duration': 'article'}]}
