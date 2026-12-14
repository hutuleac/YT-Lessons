NOTE = {'id': 'error-analysis',
 'concept': 'Error analysis',
 'one_liner': 'Read your traces, write down the first thing that went wrong in each, and let those '
              'notes define what to test.',
 'prerequisites': [],
 'related': ['product-evals', 'skill-from-corrections', 'hallucination-types'],
 'skeleton': ['A trace records every prompt, tool call, result and reply.',
              'Read traces before you write any eval.',
              'Note the first thing that went wrong in each.',
              'Let categories come from the data. Then count them.'],
 'mechanism': ['A *trace* is the complete record of one session: every prompt, tool call, tool '
               'result, reply and subagent step. Log tool results as well as calls, because many '
               'faults only show when you compare what the tool returned with what the agent told '
               "the customer. Nothing in the flight agent's tools mentioned fees, yet it told a "
               'customer there were none. The reply sounded helpful and was invented.',
               'Error analysis means reading traces and writing a short note on each failure. Do '
               'not start from preset categories: agents fail in ways you did not think of, so the '
               'categories should come from what you see (*open coding*). Note the first failure '
               'in each trace, because one early mistake often causes what follows.',
               'Then group the notes into themes (*axial coding*). A model can propose the groups, '
               'but check them: one broad group can hide separate problems, such as invented fee '
               'rules and invented claims about baggage. Count the traces in each group and fix '
               'the biggest first.',
               'For how many: the video, following Hamel Husain and Shreya Shankar, says start '
               'with about 100 and stop when new traces stop showing new kinds of problem. Their '
               'FAQ adds that you should annotate at least the first 30 yourself. Sample at random '
               "early, when you don't yet know what you are looking for; later, lean on signals "
               'such as clusters of similar traces or unusual numbers of turns and tool calls.',
               'Treat thumbs up and down with care: they say a session went badly, not which step '
               'failed. With no real users yet, you can generate synthetic *inputs* only, run them '
               'through the real agent and log the traces. Build them from scenarios (two '
               'bookings, a fare that cannot change) and check they sound like real people, since '
               'a model writes politer messages than customers do.'],
 'numbers': [{'value': '~100',
              'unit': 'traces',
              'label': 'a starting sample; stop when nothing new appears'},
             {'value': '30+',
              'unit': 'traces',
              'label': 'to annotate yourself first, per the Husain and Shankar FAQ'}],
 'analogy': None,
 'practice': ['Log every trace, including tool results, and read them in a trace viewer.',
              'Read a random sample and write one note on the first failure in each.',
              'Group the notes, check the groups yourself, and count them.',
              'Stop when new traces stop showing new kinds of failure.'],
 'diagrams': [{'title': 'Mark where it first went wrong',
               'caption': 'The flight agent example. Later errors often follow from the first one.',
               'svg': '<svg viewBox="0 0 480 150" role="img" aria-label="One agent trace in five '
                      'steps. The request, the booking lookup and the flight search are fine. The '
                      'reply invents a fee policy: that is the first failure. The step after it '
                      'inherits the error."><rect x="6" y="44" width="80" height="44" rx="8" '
                      'fill="var(--surface-2)" stroke="var(--line)" stroke-width="1.5"/><text '
                      'x="46.0" y="71.0" text-anchor="middle" class="d-node">Request</text><line '
                      'x1="86" y1="66" x2="98" y2="66" stroke="var(--muted)" '
                      'stroke-width="1.5"/><path d="M96 62L104 66L96 70Z" '
                      'fill="var(--muted)"/><rect x="104" y="44" width="80" height="44" rx="8" '
                      'fill="var(--surface-2)" stroke="var(--line)" stroke-width="1.5"/><text '
                      'x="144.0" y="71.0" text-anchor="middle" class="d-node">Lookup</text><line '
                      'x1="184" y1="66" x2="196" y2="66" stroke="var(--muted)" '
                      'stroke-width="1.5"/><path d="M194 62L202 66L194 70Z" '
                      'fill="var(--muted)"/><rect x="202" y="44" width="80" height="44" rx="8" '
                      'fill="var(--surface-2)" stroke="var(--line)" stroke-width="1.5"/><text '
                      'x="242.0" y="71.0" text-anchor="middle" class="d-node">Search</text><line '
                      'x1="282" y1="66" x2="294" y2="66" stroke="var(--muted)" '
                      'stroke-width="1.5"/><path d="M292 62L300 66L292 70Z" '
                      'fill="var(--muted)"/><rect x="300" y="44" width="80" height="44" rx="8" '
                      'fill="var(--surface-2)" stroke="var(--interference)" '
                      'stroke-width="1.5"/><text x="340.0" y="71.0" text-anchor="middle" '
                      'class="d-node">Reply</text><line x1="380" y1="66" x2="392" y2="66" '
                      'stroke="var(--muted)" stroke-width="1.5"/><path d="M390 62L398 66L390 70Z" '
                      'fill="var(--muted)"/><rect x="398" y="44" width="76" height="44" rx="8" '
                      'fill="var(--surface-2)" stroke="var(--line)" stroke-width="1.5"/><text '
                      'x="436.0" y="71.0" text-anchor="middle" class="d-node">Next '
                      'step</text><text x="340" y="30" text-anchor="middle" class="d-label" '
                      'fill="var(--interference)">note this one</text><text x="340" y="112" '
                      'text-anchor="middle" class="d-label">invented fee</text><text x="436" '
                      'y="132" text-anchor="middle" class="d-label">inherits it</text></svg>'}],
 'source': {'url': 'https://youtu.be/WlCz8NFnyM4',
            'channel': 'Prompt Engineering',
            'title': 'How to Test AI Agents: A Practical Guide to AI Evals',
            'duration': '20:38'},
 'also': [{'url': 'https://hamel.dev/blog/posts/evals-faq/',
           'channel': 'Hamel Husain and Shreya Shankar',
           'title': 'AI Evals: Everything You Need to Know',
           'duration': 'article'}]}
