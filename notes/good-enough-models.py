NOTE = {'id': 'good-enough-models',
 'concept': 'Cheap models take the tokens, frontier models take the money',
 'one_liner': 'A cheaper model does not have to be better, only good enough for most of the work, '
              'so volume and spend split apart.',
 'prerequisites': [],
 'related': ['model-cost-curve', 'effort-levels'],
 'skeleton': ['Most traffic goes to models that are cheap and good enough.',
              'Most money still goes to closed frontier models.',
              'Volume and spend are two different rankings.',
              'A cheaper technology only has to be good enough.'],
 'mechanism': ['The episode shows OpenRouter traffic: open-weight models rose from 28% in November '
               "2024 to 78%. Closed US models still take 75% of dollars. The speaker's example is "
               'Claude Opus 5.5, with 3% of tokens and first place on spend. The price gap '
               "explains both: DeepSeek's flash model is quoted as 30 times cheaper.",
               "The panel frames it as Clayton Christensen's innovator's dilemma. Buyers move each "
               'job to the cheapest model that clears the bar, and keep the expensive one for jobs '
               'where a miss costs more than the price difference.',
               'Treat the figures as quoted on air. OpenRouter is one marketplace, not the whole '
               'market. The same passage also says 78% of open-weight traffic is Chinese and '
               'DeepSeek alone is 65%, without a clear base for either.'],
 'numbers': [{'value': '28% → 78%',
              'unit': 'of traffic',
              'label': 'open-weight share on OpenRouter since November 2024'},
             {'value': '75%', 'unit': 'of spend', 'label': 'going to closed US models'},
             {'value': '3%',
              'unit': 'of tokens',
              'label': 'Claude Opus 5.5, ranked first on spend'},
             {'value': '30×', 'unit': 'cheaper', 'label': 'DeepSeek flash against Claude Opus 5.5'},
             {'value': '65%', 'unit': 'share', 'label': 'DeepSeek, as quoted; base unclear'}],
 'analogy': None,
 'practice': ['Sort your jobs by what a wrong answer costs.',
              'Send high-volume, low-risk jobs to a cheap model.',
              'Keep the frontier model where a miss is expensive.'],
 'diagrams': [{'title': 'Two rankings of the same market',
               'caption': 'Shares as quoted in the episode. The 22% and 25% are the remainders.',
               'svg': '<svg viewBox="0 0 520 160" role="img" aria-label="Tokens: open-weight 78 '
                      'percent, closed 22 percent. Dollars: closed US models 75 percent, '
                      'everything else 25 percent"><text class="d-label" x="10" '
                      'y="20">tokens</text><rect x="10" y="30" width="390" height="36" '
                      'fill="var(--signal)" opacity=".35"/><rect x="400" y="30" width="110" '
                      'height="36" fill="var(--interference)" opacity=".35"/><text class="d-node" '
                      'x="205" y="53" text-anchor="middle">open-weight 78%</text><text '
                      'class="d-node" x="455" y="53" text-anchor="middle">22%</text><text '
                      'class="d-label" x="10" y="100">dollars</text><rect x="10" y="110" '
                      'width="125" height="36" fill="var(--signal)" opacity=".35"/><rect x="135" '
                      'y="110" width="375" height="36" fill="var(--interference)" '
                      'opacity=".35"/><text class="d-node" x="72" y="133" '
                      'text-anchor="middle">25%</text><text class="d-node" x="322" y="133" '
                      'text-anchor="middle">closed US 75%</text></svg>'}],
 'source': {'url': 'https://www.youtube.com/watch?v=uOB3NkwkiCE',
            'channel': 'Peter H. Diamandis',
            'title': 'Dario Is Person of the Year, Claude Spots Dwarf Planet in 5 Hours, 30M '
                     'Queries per Shower | EP #321',
            'duration': '51:16'}}
