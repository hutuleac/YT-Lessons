NOTE = {
    'id': 'simplest-thing-wins',

    'concept': 'The simple thing wins',

    'one_liner': 'With a capable model, the plain mechanism usually beats the elegant one you designed around it.',

    'prerequisites': [],

    'related': [
        'model-harness',
        'agent-memory',
        'docs-drift',
        'expiring-rules',
    ],

    'skeleton': [
        'The plain solution usually beats the elegant one.',
        'A vector database for code search lost to grep.',
        'Memory ended up as plain text files.',
        'Strong engineers tend to over-build at first.',
    ],

    'mechanism': [
        "The evidence is Claude Code's own history, as Cherny tells it. Code search once ran on retrieval over a vector database; then the team found that text files and grep were enough. Memory went the same way: after several attempts it is files the model writes and searches like any other file, helped by model training and a little tool design (the harder story is in [[agent-memory]]).",
        'Cherny’s explanation is that the model likes simple things and works well with them. An abstraction carried over from older software works only okay on top of a model, while the dumb version almost always works better. Cherny offers this as maybe a corollary of the bitter lesson, the idea that general methods beat hand-built cleverness over time.',
        'The people most at risk are good ones. Senior engineers who have built complex systems tend to over-engineer when they join, and learn quickly that the design that is beautiful from an engineering point of view is not the one that works.',
    ],

    'numbers': [],

    'analogy': None,

    'practice': [
        'Build the dumb version first and measure it before adding machinery.',
        'Try files and grep before standing up a search index.',
        'Treat an elegant abstraction as a cost until it beats the plain one.',
    ],

    'diagrams': [],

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
