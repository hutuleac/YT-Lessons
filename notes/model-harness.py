NOTE = {
    'id': 'model-harness',

    'concept': 'The harness is the saddle',

    'one_liner': 'The harness is everything you need around a model to use it, and it is pulled two ways: old scaffolding gets deleted while new abilities need new ways in.',

    'prerequisites': [],

    'related': [
        'harness-bloat',
        'expiring-rules',
        'simplest-thing-wins',
        'tool-loop',
    ],

    'skeleton': [
        'The model is the horse. The harness is the saddle.',
        'Better models let you delete prompts and special tools.',
        'New model abilities need new tools to expose them.',
        'Good harness parts let the model do what it wants, your way.',
        'Most of the magic is the model.',
    ],

    'mechanism': [
        'Boris Cherny, who leads Claude Code, expects some harness to exist for a long time for a plain reason: a model sits behind an API, and something has to stand between that API and a person. Cherny hopes it gets simpler, and says mods are one way to move more of it out of the product and into the hands of users. In Claude Code that something is the interface, the permission system (tiered admin configuration, static analysis, prompt-injection probes) and the tools.',
        'Two forces act on it at once. As the model improves, prompting and special-purpose tools get deleted, because general tools and general prompts are enough. But the model also gains abilities, and each needs a way in. Sub-agents became the agent tool, then controls for their model, effort level and life cycle. Then Claude was seen writing text files for its agents to coordinate through, and that behaviour became the send-message tool.',
        'Cherny’s test for a harness feature: good ones let the model do what it wants to do in the way the human wants it, and bad ones get in the way. The hope is that those two wants are the same thing, and Cherny calls making sure of it the general alignment problem.',
        'Katelyn Lesse, who leads Claude platform engineering, adds the part that stays. Compaction and memory are harness work, and so is computer use: the API returns instructions such as click and scroll, and something has to carry them out. That is why products for medicine or law build their own harness for their own problem. Both still give the model the larger share; Cherny puts it at 80% at least, as a judgment, not a measurement.',
    ],

    'numbers': [
        {
            'value': '80',
            'unit': '%',
            'label': 'at least: the share Cherny credits to the model, by Cherny’s own estimate',
        },
    ],

    'analogy': {
        'text': 'If the model is like a horse, then the harness is like the saddle on the horse.',
        'note': 'The thing you care about is the model. The harness is how you get hold of it.',
    },

    'practice': [
        'At each model upgrade, list the prompts and special tools you can now delete.',
        'When the model keeps improvising a workaround, consider giving it a tool for that.',
        'Ask of each harness feature: does it let the model do what it wants, the way you want?',
        'Spend effort on the harness, but expect the model to matter more.',
    ],

    'diagrams': [
        {
            'title': 'Two forces on one harness',
            'caption': 'The harness shrinks and grows at the same time.',
            'svg': '''<svg viewBox="0 0 480 150" role="img"
  aria-label="A harness box in the middle. A better model removes old prompts and special tools from it, and new model abilities add new tools to it.">
  <rect x="170" y="50" width="140" height="44" rx="4" fill="var(--surface-2)" stroke="var(--line)"/>
  <text x="240" y="76" class="d-node" text-anchor="middle">harness</text>
  <text x="65" y="36" class="d-fix" style="fill:var(--interference)" text-anchor="middle">deleted</text>
  <rect x="0" y="50" width="130" height="44" rx="4" fill="var(--surface-2)" stroke="var(--line)"/>
  <text x="65" y="76" class="d-node" text-anchor="middle">old prompts</text>
  <path d="M170 72 H136 M142 67 L136 72 L142 77" fill="none" stroke="var(--interference)" stroke-width="1.4"/>
  <text x="415" y="36" class="d-fix" text-anchor="middle">added</text>
  <rect x="350" y="50" width="130" height="44" rx="4" fill="var(--surface-2)" stroke="var(--line)"/>
  <text x="415" y="76" class="d-node" text-anchor="middle">agent tools</text>
  <path d="M350 72 H316 M322 67 L316 72 L322 77" fill="none" stroke="var(--signal)" stroke-width="1.4"/>
  <text x="240" y="130" class="d-label" text-anchor="middle">driven by the same thing: a better model</text>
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
