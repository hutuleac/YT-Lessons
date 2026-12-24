NOTE = {'id': 'project-coordinator',
 'concept': 'The project coordinator',
 'one_liner': 'In a Claude Code project you talk to one coordinator, which starts separate '
              'threads to do the work and keeps track of them.',
 'prerequisites': [],
 'related': ['parallel-worktree-agents', 'advisor-mode', 'ticket-scoping'],
 'skeleton': ['One conversation coordinates; separate threads do the work.',
              'Write what done means once, in project instructions.',
              'Every new thread starts with those instructions.',
              'Cloud threads by default; local when the files are on your machine.',
              'A project uses your plan faster than one session.'],
 'mechanism': ['Running several chats moves the bottleneck to you: you hold the state of each '
               'and switch between them. A project moves that job to a coordinator. Peter Yang '
               'describes it as a team, one coordinator with worker threads on one app, or as '
               'an employee with a standing job, such as a podcast project that does '
               'post-production on every episode.',
               'Separate threads each have their own context, so the instructions that must '
               "reach all of them belong in the project settings. Yang's definition of done: "
               'core user flows tested end to end, and a last message with a link to try the '
               'app, a screenshot of what changed and the results. A thread that comes back '
               'without these gets sent back. Yang also asks long tasks to post progress '
               'screenshots, and waiting threads to repeat their question in the coordinator '
               'conversation.',
               'Per the Claude Code docs, the coordinator sees what threads report back, not '
               'every step they take. That is why the report format matters: it is all the '
               'coordinator has. Yang runs Opus everywhere, and suggests Sonnet for the '
               'coordinator and Opus for workers if tokens are tight, because most of the work '
               'happens in the workers. This looks like the reverse of [[advisor-mode]], but '
               'here the coordinator only routes.'],
 'numbers': [{'value': '16,000',
              'unit': 'characters',
              'label': 'limit on project instructions, per the docs'}],
 'analogy': None,
 'practice': ['Be concise in project instructions, and spell out what done means.',
              'Ask for a link, a screenshot and test results in every final message.',
              'Use a local thread for large local files, a cloud thread otherwise.',
              'Put the stronger model on the workers when you have to choose.',
              'Keep a simple app as an artifact, which includes a small database; connect a '
              'repo when it needs its own URL, then ship changes with `/ship`.',
              'Turn on remote control for new sessions to steer from your phone, by voice.'],
 'diagrams': [{'title': 'One conversation routes, threads work',
               'caption': 'Each thread reports back to the coordinator.',
               'svg': '<svg viewBox="0 0 440 230" role="img" aria-label="You talk to one '
                      'coordinator, which starts three threads; each reports back to '
                      'it."><rect x="160" y="8" width="120" height="44" rx="10" '
                      'fill="var(--surface-2)" stroke="var(--line)" stroke-width="1.5"/><text '
                      'class="d-node" x="220.0" y="35" text-anchor="middle">You</text><path '
                      'd="M220 52 V80" fill="none" stroke="var(--muted)" '
                      'stroke-width="2"/><path d="M214 76 L220 84 L226 76 Z" '
                      'fill="var(--muted)"/><rect x="120" y="86" width="200" height="44" '
                      'rx="10" fill="var(--surface-2)" stroke="var(--signal)" '
                      'stroke-width="1.5"/><text class="d-node" x="220.0" y="113" '
                      'text-anchor="middle">Coordinator</text><path d="M220 130 V150 H70 V166" '
                      'fill="none" stroke="var(--muted)" stroke-width="2"/><path d="M220 130 '
                      'V166" fill="none" stroke="var(--muted)" stroke-width="2"/><path d="M220 '
                      '130 V150 H370 V166" fill="none" stroke="var(--muted)" '
                      'stroke-width="2"/><path d="M64 164 L70 172 L76 164 Z" '
                      'fill="var(--muted)"/><path d="M214 164 L220 172 L226 164 Z" '
                      'fill="var(--muted)"/><path d="M364 164 L370 172 L376 164 Z" '
                      'fill="var(--muted)"/><rect x="10" y="176" width="120" height="44" '
                      'rx="10" fill="var(--surface-2)" stroke="var(--line)" '
                      'stroke-width="1.5"/><text class="d-node" x="70.0" y="203" '
                      'text-anchor="middle">Build</text><rect x="160" y="176" width="120" '
                      'height="44" rx="10" fill="var(--surface-2)" stroke="var(--line)" '
                      'stroke-width="1.5"/><text class="d-node" x="220.0" y="203" '
                      'text-anchor="middle">Draw</text><rect x="310" y="176" width="120" '
                      'height="44" rx="10" fill="var(--surface-2)" stroke="var(--line)" '
                      'stroke-width="1.5"/><text class="d-node" x="370.0" y="203" '
                      'text-anchor="middle">Test</text></svg>'}],
 'source': {'url': 'https://www.youtube.com/watch?v=qH1I5qr3PD4',
            'channel': 'Peter Yang',
            'title': 'Learn 95% of Claude Code in 30 Minutes (Updated for Opus 5.6)',
            'duration': '29:50'},
 'also': [{'url': 'https://code.claude.com/docs/en/claude-projects',
           'channel': 'Claude Code Docs',
           'title': 'Let Claude coordinate ongoing work with Projects',
           'duration': 'article'}]}
