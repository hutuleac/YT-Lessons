"""A manifest over notes. Copy to lessons/<id>.py and fill in.

`notes` is the TEACHING order, not the order you watched them. The build refuses a lesson that
lists a note before one of its prerequisites — that error means reorder the lesson, not edit the
note. A note may appear in any number of lessons.
"""

LESSON = {
    "id": "",           # slug, becomes <id>.html at the repo root
    "title": "",        # the promise, in the reader's language — not the topic name
    "subject": "",      # topic shown with the concept count, e.g. "Context engineering"
    "standfirst": "",   # 1-2 sentences: what clicks once you've read this
    "audience": "",     # who this is for, concretely ("you use a coding agent daily and...")

    "notes": [
    ],

    # One sentence before a note, carrying the argument from the previous concept into this one.
    # Keyed by note id. Every note after the first should have one — bridges are what make this a
    # lesson rather than a list.
    "bridges": {
    },

    "closing": {
        "title": "",
        "body": "",     # the one move to remember; what stays true when the numbers change
    },
}
