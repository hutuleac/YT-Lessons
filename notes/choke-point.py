NOTE = {
    'id': 'choke-point',

    'concept': 'Secure by default: one choke point',

    'one_liner': 'Route every dangerous operation through one place that checks the rules, instead of scanning for every place that forgot to.',

    'prerequisites': [],

    'related': [
        'one-door',
        'deterministic-gauntlet',
        'checkable-oracle',
    ],

    'skeleton': [
        'Scanning and patching is whack-a-mole.',
        'Route every database write through one place.',
        'Check the critical rules there.',
        'Fewer paths mean less to attack.',
    ],

    'mechanism': [
        "Lesse's team does scan continuously for vulnerabilities and patch them, and Lesse says everyone should. The larger move is to change the framework so whole classes of mistake cannot happen: minimise the surface that can be attacked.",
        'The example given is database writes. If they are spread across the codebase, every one of those places has to remember to check something, such as that encryption was applied correctly, and any single miss is a hole. With one place that knows how to write, the invariant is checked once and nothing can skip it.',
        'Lesse calls this beautiful code: the simplest code that solves the problem correctly, handles the edge cases and is secure. The aim is for Claude to find the choke point beautiful too. This is a cousin of [[one-door]], which uses a single entry point to cut what an agent has to read; here the point is enforcement.',
    ],

    'numbers': [],

    'analogy': None,

    'practice': [
        'List the operations that must never go wrong, starting with writes.',
        'Give each one a single function or service, and block the other routes.',
        'Put the checks inside that path, not in every caller.',
        'Keep scanning and patching as well.',
    ],

    'diagrams': [
        {
            'title': 'Many writers or one',
            'caption': 'The invariant is checked in one place, so no caller can forget it.',
            'svg': '''<svg viewBox="0 0 480 200" role="img"
  aria-label="Left: three parts of the code each write to the database directly, so each must check the rules itself. Right: the same three go through one write path that checks the rules before the database.">
  <text x="0" y="14" class="d-label">SPREAD OUT</text>
  <rect x="0" y="26" width="60" height="30" rx="4" fill="var(--surface-2)" stroke="var(--line)"/>
  <text x="30" y="45" class="d-node" text-anchor="middle">a</text>
  <rect x="70" y="26" width="60" height="30" rx="4" fill="var(--surface-2)" stroke="var(--line)"/>
  <text x="100" y="45" class="d-node" text-anchor="middle">b</text>
  <rect x="140" y="26" width="60" height="30" rx="4" fill="var(--surface-2)" stroke="var(--line)"/>
  <text x="170" y="45" class="d-node" text-anchor="middle">c</text>
  <path d="M30 56 L100 150 M100 56 V150 M170 56 L100 150" fill="none" stroke="var(--interference)" stroke-width="1.4"/>
  <rect x="50" y="150" width="100" height="40" rx="4" fill="var(--surface-2)" stroke="var(--line)"/>
  <text x="100" y="174" class="d-node" text-anchor="middle">database</text>
  <text x="280" y="14" class="d-label">CHOKE POINT</text>
  <rect x="280" y="26" width="60" height="30" rx="4" fill="var(--surface-2)" stroke="var(--line)"/>
  <text x="310" y="45" class="d-node" text-anchor="middle">a</text>
  <rect x="350" y="26" width="60" height="30" rx="4" fill="var(--surface-2)" stroke="var(--line)"/>
  <text x="380" y="45" class="d-node" text-anchor="middle">b</text>
  <rect x="420" y="26" width="60" height="30" rx="4" fill="var(--surface-2)" stroke="var(--line)"/>
  <text x="450" y="45" class="d-node" text-anchor="middle">c</text>
  <path d="M310 56 V72 H450 V56 M380 56 V88 M380 122 V150" fill="none" stroke="var(--signal)" stroke-width="1.4"/>
  <rect x="325" y="88" width="110" height="34" rx="4" fill="var(--surface-2)" stroke="var(--signal)"/>
  <text x="380" y="109" class="d-node" text-anchor="middle">check + write</text>
  <rect x="330" y="150" width="100" height="40" rx="4" fill="var(--surface-2)" stroke="var(--line)"/>
  <text x="380" y="174" class="d-node" text-anchor="middle">database</text>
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
    ],

}
