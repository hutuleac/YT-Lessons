NOTE = {'id': 'product-evals',
 'concept': 'Product evals',
 'one_liner': 'A benchmark compares models on general tasks; a product eval tests your agent on '
              'the outcome your users care about.',
 'prerequisites': [],
 'related': ['model-cost-curve', 'good-enough-models'],
 'skeleton': ['Benchmarks compare models. Product evals test your system.',
              'Use benchmarks to build a shortlist.',
              'Your own task can redraw the cost and performance curve.',
              'Grade the outcome: did the flight actually move?'],
 'mechanism': ['The video splits evals in two. *Model benchmarks* such as MMLU or Terminal-Bench '
               'are what model makers use to compare models. They are not fully independent: a '
               'model may have seen similar questions in training, usually by accident. They tell '
               'you where a model is likely to be strong, and nothing about your application.',
               'A *product eval* runs your whole system. The running example is a flight change '
               'agent for a made-up airline: a customer asks to move a Denver flight to Friday, '
               'the app pulls context, calls tools and replies. There is now an outcome to check. '
               'Did the flight move? Was what the agent said true?',
               'Accuracy is one measure; latency and cost are others, and longer thinking costs '
               'more tokens. Vendor charts of performance against cost per task are a good start, '
               "but the speaker's point is that your task can redraw that frontier completely. So "
               'try several models on your own evals.'],
 'numbers': [],
 'analogy': None,
 'practice': ['Use public benchmarks only to pick which models to try.',
              'Write down the outcome that counts as success in your product.',
              'Run several models on your own cases and compare accuracy, cost and latency.'],
 'diagrams': [],
 'source': {'url': 'https://youtu.be/WlCz8NFnyM4',
            'channel': 'Prompt Engineering',
            'title': 'How to Test AI Agents: A Practical Guide to AI Evals',
            'duration': '20:38'}}
