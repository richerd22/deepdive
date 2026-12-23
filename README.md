# Deepdive

Every cold.fyi deep dive in one pool, sorted by length. One foot down for every 1,000 words. Live at https://deepdive.cold.fyi/

## Add a guide
1. Add an entry to `data/guides.json` (slug, name, no, added, line, topics, keys).
2. `python3 src/refresh.py /path/to/clones` reads its word and source counts and makes the thumbnail from its `og.png`.
3. `python3 src/build.py`, then commit.

`guides.json` at the root is the same list as clean data, and `llms.txt` is the readable version. `python3 src/og.py` redraws the share image.
