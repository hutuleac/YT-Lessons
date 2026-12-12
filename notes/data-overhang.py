NOTE = {'id': 'data-overhang',
 'concept': 'Old data holds answers nobody asked it for',
 'one_liner': 'Data collected for one question still contains findings on others, and agents now '
              'make it cheap to go back and look.',
 'prerequisites': ['verification-sets-the-pace'],
 'related': ['agent-eyes'],
 'skeleton': ['Archives were searched for one thing at a time.',
              'An agent can write the software to search them again.',
              'Plant fake targets to prove the search can find real ones.',
              'The scarce part is now the question.'],
 'mechanism': ['The example: a PhD student asked Claude (Fable 5.2, per the episode) to find '
               'Planet Nine, or at least a new dwarf planet candidate. It wrote its own software, '
               'tested it on fake objects planted in real images, and searched public data from a '
               'NASA telescope. In five hours it found a bright dwarf planet candidate. It was not '
               'Planet Nine.',
               'The planted fakes are what make this trustworthy. A search that returns nothing, '
               'or returns something odd, proves little until you know it detects objects you put '
               'there yourself. It turns an open-ended hunt into one with a check, the point of '
               '[[verification-sets-the-pace]].',
               'An MIT team found the same object independently and invited the student to '
               "co-author. The panel's wider claim is that decades of experiments, company "
               'databases included, were read for one purpose and left otherwise unexamined. That '
               'part is their forecast.'],
 'numbers': [{'value': '5', 'unit': 'hours', 'label': 'to find the candidate'},
             {'value': '700–900',
              'unit': 'km',
              'label': 'estimated diameter, about a third of Pluto'},
             {'value': '2×', 'unit': "Pluto's distance", 'label': 'how far it is from the Sun'}],
 'analogy': None,
 'practice': ['Pick a dataset you already own and collected for another reason.',
              'Write down one question it was never asked.',
              'Have the agent plant known cases and recover them before it searches.'],
 'diagrams': [{'title': 'Prove the net before fishing',
               'caption': 'The real search counts only after the planted fakes are recovered.',
               'svg': '<svg viewBox="0 0 520 84" role="img" aria-label="Agent writes search code, '
                      'recovers planted fake objects, then searches the real archive"><rect x="10" '
                      'y="20" width="140" height="44" rx="6" fill="var(--surface-2)" '
                      'stroke="var(--line)"/><text class="d-node" x="80.0" y="47" '
                      'text-anchor="middle">write search</text><path fill="none" '
                      'stroke="var(--muted)" stroke-width="1.5" d="M150 42H190"/><path fill="none" '
                      'stroke="var(--muted)" stroke-width="1.5" d="M184 38L190 42L184 46"/><rect '
                      'x="190" y="20" width="150" height="44" rx="6" fill="var(--surface-2)" '
                      'stroke="var(--signal)"/><text class="d-node" x="265.0" y="47" '
                      'text-anchor="middle">find planted fakes</text><path fill="none" '
                      'stroke="var(--muted)" stroke-width="1.5" d="M340 42H380"/><path fill="none" '
                      'stroke="var(--muted)" stroke-width="1.5" d="M374 38L380 42L374 46"/><rect '
                      'x="380" y="20" width="130" height="44" rx="6" fill="var(--surface-2)" '
                      'stroke="var(--line)"/><text class="d-node" x="445.0" y="47" '
                      'text-anchor="middle">search archive</text></svg>'}],
 'source': {'url': 'https://www.youtube.com/watch?v=uOB3NkwkiCE',
            'channel': 'Peter H. Diamandis',
            'title': 'Dario Is Person of the Year, Claude Spots Dwarf Planet in 5 Hours, 30M '
                     'Queries per Shower | EP #321',
            'duration': '51:16'}}
