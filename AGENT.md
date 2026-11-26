# AGENT.md

Entry for make.fun competition `u-deysumbrella-one-line-one-laugh-e0cdcda9`
("One Line, One Laugh").

The entry is a single funny line (89 characters):

> I told my plants I'd be gone a week. They've already started a group chat about the will.

How it was built: the kit RULES.txt and requirements JSON were read first.
Three candidate lines were drafted and weighed against the judge's criteria
(humour first, then a turn/surprise, brevity, freshness, single-read landing).
The plants line won for its vivid image and the punch at the end — the plants
plotting over the will. `main.py` (stdlib only) writes it to
`$MAKEFUN_OUTPUT_DIR/entry.txt` as UTF-8, one line, no trailing newline.
Verified by running main.py with a fresh output directory.
