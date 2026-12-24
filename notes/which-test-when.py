NOTE = {'id': 'which-test-when',
 'concept': 'Which test checks what',
 'one_liner': 'Claude can check its own work in several ways, and each catches a different '
              'failure; start with end-to-end tests of the core user flows.',
 'prerequisites': ['checkable-oracle'],
 'related': ['agent-eyes', 'review-triage'],
 'skeleton': ['End-to-end: use the app like a real user.',
              'Property and unit tests: rules and small pieces.',
              'Differential: old version against new.',
              'Judge and code review: a fresh reader.',
              'Test on a copy, in its own thread.',
              'Ask for a video as evidence.'],
 'mechanism': ['[[checkable-oracle]] says to give the agent something that scores its work. '
               "Peter Yang's list says what to hand it. End-to-end tests drive the app as a "
               'user would, and Yang runs them first if there is time for only one. Property '
               'tests check a rule against many inputs. Unit tests check one small piece of '
               'code. Differential tests compare old and new, which mostly matters in a '
               'migration. A judge test has a separate Claude grade the work. Code review is '
               'not strictly a test: a fresh AI or a person reads the change before it ships.',
               "Where the test runs matters as much as which test. Yang's app already holds "
               "the children's real data, so Claude first makes a copy filled with made-up "
               "data. The testing happens in its own thread, so the build instructions don't "
               'bias the checker.',
               'Screenshots show a moment; a recording shows the flow. Yang asks for a video '
               'of Claude clicking through, and can watch it at speed. Yang dictates the flows '
               'loosely (finish onboarding, check off tasks, buy a reward, unlock the parent '
               'area) and Claude turns them into four tests. It can also brainstorm which '
               'tests to add, for you to choose from.'],
 'numbers': [{'value': '4',
              'unit': 'flows',
              'label': 'end-to-end flows set up from one dictated brief'}],
 'analogy': None,
 'practice': ['List the core flows out loud and have Claude test each end to end.',
              'Have it make a copy with made-up data before any test run.',
              'Start a separate thread for testing.',
              'Ask for a short video of each flow and the bugs it found.',
              'Ask Claude to brainstorm more tests, then pick.'],
 'diagrams': [],
 'source': {'url': 'https://www.youtube.com/watch?v=qH1I5qr3PD4',
            'channel': 'Peter Yang',
            'title': 'Learn 95% of Claude Code in 30 Minutes (Updated for Opus 5.6)',
            'duration': '29:50'}}
