NOTE = {'id': 'property-tests',
 'concept': 'Property tests',
 'one_liner': 'State a rule that must never break, then have Claude try many combinations of '
              'actions to break it.',
 'prerequisites': ['which-test-when'],
 'related': ['checkable-oracle'],
 'skeleton': ['State a rule that must never break.',
              'Claude tries many combinations against it.',
              'Example: marks must never go negative.',
              'Undoing a task should leave the balance unchanged.'],
 'mechanism': ['An end-to-end test walks the path you thought of. A property test starts from '
               'the rule and searches for any path that breaks it, including orders of actions '
               'nobody would script.',
               "In Peter Yang's app, marks are the points a child earns and spends. Yang asks "
               'for two rules: the balance never goes negative, and checking then unchecking a '
               'task leaves it unchanged, tried over a couple dozen combinations. The test '
               'found a real break: a child checks off a task and earns marks, spends them in '
               'the shop, then a grown-up switches that task off. The balance goes below zero, '
               "and the app didn't even show it.",
               "You don't have to know all the rules in advance. Yang also suggests handing "
               'Claude the core flows, asking it to propose property and end-to-end tests, and '
               'reviewing which to keep.'],
 'numbers': [{'value': '2',
              'unit': 'rules',
              'label': 'never negative; undo leaves the balance unchanged'}],
 'analogy': None,
 'practice': ['Name the rules that would be damaging if broken: balances, permissions, totals.',
              'Ask for many combinations of actions against each rule.',
              'Include reversing actions: undo, uncheck, refund.',
              'Ask for the steps that reproduce any break.'],
 'diagrams': [{'title': 'Three ordinary actions, one broken rule',
               'caption': 'Earn, spend, then switch the task off. Illustrative, not measured.',
               'svg': '<svg viewBox="0 0 440 245" role="img" aria-label="A balance line rises '
                      'when a task is checked, returns to zero when spent, then drops below '
                      'zero when the task is switched off."><path d="M40 130 H420" fill="none" '
                      'stroke="var(--ink)" stroke-width="1.5"/><text class="d-label" x="30" '
                      'y="134" text-anchor="end">0</text><path d="M40 130 H90 V50 H220 V130 '
                      'H310" fill="none" stroke="var(--signal)" stroke-width="2"/><path '
                      'd="M310 130 V210 H420" fill="none" stroke="var(--interference)" '
                      'stroke-width="2"/><text class="d-label" x="155" y="38" '
                      'text-anchor="middle">task checked: +marks</text><text class="d-label" '
                      'x="265" y="115" text-anchor="middle">spent</text><text class="d-label" '
                      'x="300" y="182" text-anchor="end">task switched off</text><text '
                      'class="d-label" style="fill:var(--interference)" x="365" y="232" text-anchor="middle">below '
                      'zero</text></svg>'}],
 'source': {'url': 'https://www.youtube.com/watch?v=qH1I5qr3PD4',
            'channel': 'Peter Yang',
            'title': 'Learn 95% of Claude Code in 30 Minutes (Updated for Opus 5.6)',
            'duration': '29:50'}}
