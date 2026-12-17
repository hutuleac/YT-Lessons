LESSON = {
    "id": "expired-rules",
    "title": "Trim the rules, keep the walls",
    "subject": "Claude Code setup",
    "standfirst": "Instructions written for last year's model don't fail loudly. They quietly"
                  " make Claude do work twice, stop early or check things nobody asked about."
                  " Anthropic measured several of them. Here is what each one costs, and how to"
                  " find yours.",
    "audience": "You have a CLAUDE.md or an agent prompt that has grown for months, and no record"
                " of why half the lines are there.",

    "notes": [
        "expiring-rules",
        "forced-delegation",
        "visible-limits",
        "prompt-audit",
        "scoped-rules",
    ],

    "bridges": {
        "forced-delegation": "A repeated check is the mild case. The cost climbs when the rule"
                             " tells Claude how to organise the work.",
        "visible-limits": "Orders aren't the only thing in the context that steers Claude. It"
                          " also reacts to what it's told about its own situation.",
        "prompt-audit": "Expired patches, forced methods, false limits: all three look like"
                        " sensible lines when you read them. Finding them takes a different"
                        " question.",
        "scoped-rules": "The audit leaves the rules that still earn their place. Each of those"
                        " needs a place it applies and a reason.",
    },

    "closing": {
        "title": "The bumpers depend on the bowler",
        "body": "Give Claude the goal and the reason, one real check on the finished work, and"
                " true limits. Keep the lines that stop damage, and tell Claude where and why each applies. Everything else has to name the"
                " failure it prevents on the model you run today, and answer again when that"
                " model changes.",
    },
}
