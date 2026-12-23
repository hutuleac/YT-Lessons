LESSON = {
    'id': 'build-around-the-model',
    'title': 'Build less around the model, and build it well',
    'subject': 'Harness engineering',
    'standfirst': "Anthropic's Claude Code and platform leads on what surrounds a model: what to delete, what to add, and where to stay strict.",
    'audience': 'You build tools or systems around a model and keep wondering how much machinery it needs.',
    'notes': [
        'model-harness',
        'simplest-thing-wins',
        'cheap-migrations',
        'choke-point',
    ],
    'bridges': {
        'simplest-thing-wins': 'If the harness is only the way in, the next question is how elaborate to make it.',
        'cheap-migrations': 'Keeping it simple is easier to commit to when a choice can be undone. Even the language can be.',
        'choke-point': 'Code that is cheap to rewrite still has to be safe, and that is where to be strict.',
    },
    'closing': {
        'title': 'Simple paths, hard checks',
        'body': 'Delete what the model no longer needs, try the plain version first, and put the rules that must hold in one place nothing can bypass.',
    },
}
