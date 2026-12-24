NOTE = {'id': 'design-variations',
 'concept': 'Variations before the build',
 'one_liner': 'Before building, have Claude research the problem, draw two or three different '
              'designs of the main flow, and pick from what you can see.',
 'prerequisites': [],
 'related': ['storyboard-before-build', 'grooming-skill'],
 'skeleton': ['Research the user problem and existing products first.',
              'Name the key screens and user flows up front.',
              'Ask for two or three variations, not one.',
              'Mix the parts you like from each.',
              'Comment on the canvas, then build.'],
 'mechanism': ['A single design gives you only a yes or a no. Two or three give you a '
               'comparison, which is easier to answer: Peter Yang took the room-style view '
               'from one variation and the plainer task list from the other. This happens '
               'while changing direction is still cheap, one step earlier than '
               '[[storyboard-before-build]], which corrects a direction already chosen.',
               'Research comes first so the variations start from a position. Yang talks to '
               'real users where possible and otherwise asks Claude for secondary research. '
               "For a kids' chore app it sorted the market into money-first, chart-first and "
               'game-first products, and Yang chose a blend of money and game.',
               'The brief is what makes the variations usable: the screens, the flows, an '
               "image of what you have in mind (Yang used a child's drawings of the pets), and "
               'an invitation to ask questions and to push back or simplify. A design system '
               'for colours, fonts and styles keeps later features consistent; Yang calls it '
               'optional for a small app, because models now keep a consistent look fairly '
               'well without one.'],
 'numbers': [{'value': '2–3', 'unit': '', 'label': 'design variations of the main flow'},
             {'value': '3',
              'unit': 'screens',
              'label': 'in the example: kid view, shop, parent view'}],
 'analogy': None,
 'practice': ['Dictate a first brain dump by voice; it gets more context out.',
              'Research users and existing apps before designing.',
              'Run `/design` and ask for two or three variations; ask it to be ambitious.',
              'Attach a sketch or reference image.',
              'Ask Claude to interview you and to suggest what to cut.',
              'Leave comments on the canvas, saying which part of each to keep.',
              'Make a design system only when consistency needs it.'],
 'diagrams': [],
 'source': {'url': 'https://www.youtube.com/watch?v=qH1I5qr3PD4',
            'channel': 'Peter Yang',
            'title': 'Learn 95% of Claude Code in 30 Minutes (Updated for Opus 5.6)',
            'duration': '29:50'}}
