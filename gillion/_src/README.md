# Gillion: how the question bank is built

The game page (`../index.html`, `../engine.js`, `../scene.js`) reads everything from `../data.js`.
`data.js` is generated; do not edit it by hand.

## Rebuild

    pip install geonamescache periodictable
    python3 build_data.py ../data.js      # run from a folder that holds all the files in this directory
    node test_engine2.js                  # every answer and alias of every question, plus 120 days of dealt rounds

`build_data.py` runs the `extra_topics*.py` files in order. `extra_topics5.py` is the assembly: it lays the
topics out in 8 lanes per mode. A round takes one topic from each lane.

## The rules the build enforces

- A list of answers (a "subject") belongs to exactly one slot in the whole game, across both modes.
- A cycle plays every slot once. `PER_DAY` rounds are dealt per day, so two days in a row never share a subject.
- Day 0 and day 1 are dealt exactly as written in the lanes (row 1 is round 1). Later cycles reshuffle each lane.
- A slot can list several questions about its subject (different target numbers). Each new cycle asks the next one.

## Adding topics

Add `simple(...)` lists (Rare) or `numlist(...)` + `closest(...)` (Closest) in a new `extra_topics` file, exec it from
`build_data.py` before `extra_topics5.py`, then add one row to every lane in `extra_topics5.py`. Every lane must stay
the same length, and that length must be a multiple of `PER_DAY`. List answers most famous first: the order sets the points.

## Browser tests

`test_all.py` (plays 3 days of rounds), `test_room.py` and `test_day.py` (live scoreboard, need `npm i aedes ws`) use
Playwright and expect the game files in `/home/claude/gillion/`. Change the paths at the top to run them elsewhere.
