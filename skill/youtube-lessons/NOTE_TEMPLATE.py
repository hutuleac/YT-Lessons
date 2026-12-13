"""One short, one concept. Copy to notes/<concept-id>.py and fill in.

See SKILL.md sections 3 and 4 for what belongs in each field. The short version:
- id must match the filename, and is named after the CONCEPT, never the channel or video.
- skeleton and mechanism are the same content at two levels of detail, not two drafts.
- mechanism explains WHY; a restatement of the headline is not a mechanism.
- prerequisites must resolve to real notes — run `ls notes/` before guessing.
"""

# Uncomment if a diagram needs generating rather than hand-writing:
# from _svg import complete_graph, edge_count

NOTE = {
    "id": "",           # concept slug, must equal the filename
    "concept": "",      # the named thing, in the speaker's words where they name it
    "one_liner": "",    # the definition, one sentence

    "prerequisites": [],  # note ids this cannot be understood without
    "related": [],        # note ids worth linking, no ordering claim

    # Deck-ready: 3-5 short lines, one claim each, no sub-clauses.
    "skeleton": [
    ],

    # Page prose: 2-4 paragraphs. The causal WHY, including the speaker's own hedging.
    "mechanism": [
    ],

    # Every figure stated in the short.
    "numbers": [
        # {"value": "~150k", "unit": "tokens", "label": "what it measures"},
    ],

    # The speaker's analogy verbatim, plus what it buys you. None if there isn't one.
    "analogy": None,
    # "analogy": {"text": "...", "note": "why it helps / what it explains"},

    # Imperative. What the viewer should actually do.
    "practice": [
    ],

    # [] is a valid answer. A diagram that restates the headline in a box is decoration.
    # Inline SVG, CSS vars for colour, .d-label/.d-num/.d-node/.d-fix for text,
    # viewBox width <= 560, role="img" + a real aria-label.
    "diagrams": [
        # {"title": "", "caption": "", "svg": '''<svg viewBox="0 0 520 200" role="img"
        #   aria-label="describe what the diagram shows">...</svg>'''},
    ],

    "source": {
        "url": "",
        "channel": "",
        "title": "",
        "duration": "",   # m:ss, or "article" for a written source
    },
}
