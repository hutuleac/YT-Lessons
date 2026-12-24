NOTE = {'id': 'bugs-become-tests',
 'concept': 'Every bug becomes a test',
 'one_liner': 'Fix each bug, add a test for it, run the tests automatically before every '
              'update, and stop after three failed tries.',
 'prerequisites': ['property-tests'],
 'related': ['goal-judge', 'deterministic-gauntlet'],
 'skeleton': ['Every fix comes with a test.',
              'A hook runs the tests before every update.',
              'Never edit or skip a test to pass it.',
              'Three failures: stop and ask a person.',
              'With good tests, hand over bigger tasks.'],
 'mechanism': ['A fix without a test holds until the next change. A test without a trigger '
               'holds until someone forgets to run it. A hook is code that runs before a '
               'chosen event, so putting the tests in front of every artifact update removes '
               'the remembering.',
               'Two limits keep the loop honest. A pass can be faked by changing the test, so '
               'Peter Yang suggests an instruction never to edit or skip a test just to make '
               "it pass, while thinking the latest models probably don't. A loop can also "
               'spin: after three failed rounds the test or the plan may itself be wrong, so '
               'Claude should stop and ask. Per Yang, the Claude Code team uses the same rule '
               'of three.',
               'The payoff is how much you can hand over. With a suite that catches breakage, '
               'Yang would ask for a whole feature, such as a weekly review for parents, '
               'without watching it. `/goal` can drive the longer runs, though Yang says '
               'models now mostly plan and build a feature end to end unprompted.'],
 'numbers': [{'value': '3',
              'unit': 'tries',
              'label': 'failed rounds before Claude stops and asks'}],
 'analogy': None,
 'practice': ['With each bug, ask for the fix and a test that would catch it again.',
              'Ask Claude to add a hook that runs the tests before every update.',
              'Write the rule down: never edit or skip a test to make it pass.',
              'Cap retries at three, then ask for a person.',
              'Widen the task once the suite covers the core flows.'],
 'diagrams': [{'title': 'The fix is not done until the test is wired in',
               'caption': 'Each bug leaves a permanent check behind.',
               'svg': '<svg viewBox="0 0 440 190" role="img" aria-label="A bug is fixed, a '
                      'test is added, a hook runs the tests, and only then the update '
                      'ships."><rect x="20" y="20" width="100" height="44" rx="10" '
                      'fill="var(--surface-2)" stroke="var(--interference)" '
                      'stroke-width="1.5"/><text class="d-node" x="70.0" y="47" '
                      'text-anchor="middle">Bug</text><path d="M120 42 H156" fill="none" '
                      'stroke="var(--muted)" stroke-width="2"/><rect x="160" y="20" '
                      'width="100" height="44" rx="10" fill="var(--surface-2)" '
                      'stroke="var(--line)" stroke-width="1.5"/><text class="d-node" x="210.0" '
                      'y="47" text-anchor="middle">Fix</text><path d="M260 42 H296" '
                      'fill="none" stroke="var(--muted)" stroke-width="2"/><rect x="300" '
                      'y="20" width="120" height="44" rx="10" fill="var(--surface-2)" '
                      'stroke="var(--line)" stroke-width="1.5"/><text class="d-node" x="360.0" '
                      'y="47" text-anchor="middle">Add test</text><path d="M360 64 V126" '
                      'fill="none" stroke="var(--muted)" stroke-width="2"/><path d="M354 122 '
                      'L360 130 L366 122 Z" fill="var(--muted)"/><rect x="260" y="132" '
                      'width="160" height="44" rx="10" fill="var(--surface-2)" '
                      'stroke="var(--signal)" stroke-width="1.5"/><text class="d-node" '
                      'x="340.0" y="159" text-anchor="middle">Hook: run tests</text><path '
                      'd="M260 154 H184" fill="none" stroke="var(--muted)" '
                      'stroke-width="2"/><rect x="20" y="132" width="160" height="44" rx="10" '
                      'fill="var(--surface-2)" stroke="var(--line)" stroke-width="1.5"/><text '
                      'class="d-node" x="100.0" y="159" text-anchor="middle">Update '
                      'ships</text><path d="M152 36 L160 42 L152 48 Z" fill="var(--muted)"/><path d="M292 36 L300 42 L292 48 Z" fill="var(--muted)"/><path d="M188 148 L180 154 L188 160 Z" fill="var(--muted)"/></svg>'}],
 'source': {'url': 'https://www.youtube.com/watch?v=qH1I5qr3PD4',
            'channel': 'Peter Yang',
            'title': 'Learn 95% of Claude Code in 30 Minutes (Updated for Opus 5.6)',
            'duration': '29:50'}}
