LESSON = {'id': 'agent-evals',
 'title': 'Know your agent works before your users do',
 'subject': 'AI agent evals',
 'standfirst': 'A good demo proves little. Read what your agent actually did, then turn each real '
               'failure into a narrow check you have tested.',
 'audience': 'You are building an AI agent that real users will rely on.',
 'notes': ['product-evals', 'error-analysis', 'narrow-evals', 'calibrated-judge'],
 'bridges': {'error-analysis': 'Your own outcome is now the target, so the next step is to see '
                               'where the agent misses it.',
             'narrow-evals': 'You have a counted list of real failures; each one worth keeping '
                             'becomes its own check.',
             'calibrated-judge': 'Code checks can be read and trusted, but a model doing the '
                                 'grading has to earn it.'},
 'closing': {'title': 'Read before you measure',
             'body': 'Log your traces, read 50 to 100 of them before writing any eval, and build '
                     'narrow pass or fail checks verified against your own labels.'}}
