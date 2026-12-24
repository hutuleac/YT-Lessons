NOTE = {
    'id': 'cheap-migrations',

    'concept': 'Language is just a tool',

    'one_liner': 'When a model can port and then optimise a codebase, rewriting in another language stops being a years-long bet.',

    'prerequisites': [
        'checkable-oracle',
    ],

    'related': [
        'simplest-thing-wins',
        'codebase-as-environment',
    ],

    'skeleton': [
        'Big rewrites could take hundreds of engineers and years.',
        'Now a model can port code both directions.',
        'Set a measurable target: faster than the original.',
        'Pick the language per problem.',
    ],

    'mechanism': [
        "Lesse's team moved the API that serves Claude to Rust while it stayed live, because at that scale efficiency mattered. Nobody on the team had done Rust work. They could take that on because experienced programmers pick up a language and Claude can explain any code they don't follow. Lesse reports roughly 70% less CPU, 80% less memory and 20% lower latency.",
        'Cherny went the other way. Claude Code is written in TypeScript and called some Rust dependencies, and passing data across that boundary was costly. Cherny had Claude rewrite the Rust in TypeScript, then told it to keep optimising and profiling on real code until it beat the original. For the `@` file search Cherny thinks it ended up 80 to 90% faster than the Rust version. The win came from removing the boundary and looping against a measured target, not from TypeScript being the faster language.',
        'The contrast is with the old cost: Cherny recalls a migration at a previous big company that took hundreds of engineers and was still going years later. Cheap ports change how often you do them. Cherny expects Claude to profile a codebase and migrate parts by itself. Lesse says Rust was chosen partly because people still want to read the code; if models get good enough, the team may go down to assembly, an idea Lesse says is becoming less of a joke.',
        'A cheap port still has to be checked. Peter Yang names differential tests for this: run the old and new versions side by side and compare them to catch what broke.',
    ],

    'numbers': [
        {
            'value': '70',
            'unit': '%',
            'label': 'CPU reduction after the API moved to Rust',
        },
        {
            'value': '80',
            'unit': '%',
            'label': 'memory reduction',
        },
        {
            'value': '20',
            'unit': '%',
            'label': 'latency reduction',
        },
        {
            'value': '80-90',
            'unit': '%',
            'label': 'faster @ file search after the port to TypeScript, as Cherny recalls it',
        },
    ],

    'analogy': None,

    'practice': [
        'Give a port a measurable finish line, such as faster than the original.',
        'Have the model profile on real code, not synthetic cases.',
        'Look for costly boundaries between languages before blaming a language.',
        'Keep the code readable by people while people still need to read it.',
        "Compare old and new behaviour screen by screen (differential tests) to catch what a port broke.",
    ],

    'diagrams': [
        {
            'title': 'Removing the boundary',
            'caption': 'The Rust code was fast. Getting data to it was not.',
            'svg': '''<svg viewBox="0 0 480 176" role="img"
  aria-label="Before: TypeScript calls Rust across a costly boundary. After: the search is rewritten in TypeScript and there is no boundary to cross.">
  <text x="0" y="14" class="d-label">BEFORE</text>
  <rect x="0" y="24" width="150" height="40" rx="4" fill="var(--surface-2)" stroke="var(--line)"/>
  <text x="75" y="48" class="d-node" text-anchor="middle">TypeScript app</text>
  <rect x="330" y="24" width="150" height="40" rx="4" fill="var(--surface-2)" stroke="var(--line)"/>
  <text x="405" y="48" class="d-node" text-anchor="middle">Rust search</text>
  <path d="M150 44 H330" fill="none" stroke="var(--interference)" stroke-width="1.4"/>
  <text x="240" y="34" class="d-fix" style="fill:var(--interference)" text-anchor="middle">costly boundary</text>
  <text x="0" y="102" class="d-label">AFTER</text>
  <rect x="0" y="112" width="480" height="44" rx="4" fill="var(--surface-2)" stroke="var(--signal)"/>
  <text x="240" y="138" class="d-node" text-anchor="middle">TypeScript app + TypeScript search</text>
</svg>''',
        },
    ],

    'source': {
        'url': 'https://www.youtube.com/watch?v=r4QuwMhPzg4',
        'channel': 'Lex Clips',
        'title': 'How Claude Code works | Anthropic Engineering Team and Lex',
        'duration': '20:22',
    },

    'also': [
        {
            'url': 'https://lexfridman.com/boris-cherny-katelyn-lesse-transcript',
            'channel': 'Lex Fridman',
            'title': 'Boris Cherny and Katelyn Lesse — full transcript',
            'duration': 'article',
        },
        {'url': 'https://www.youtube.com/watch?v=qH1I5qr3PD4', 'channel': 'Peter Yang', 'title': 'Learn 95% of Claude Code in 30 Minutes (Updated for Opus 5.6)', 'duration': '29:50'},
    ],

}
