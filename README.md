[![make.fun · u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/thanhvu261090/makefun-u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/thanhvu261090/makefun-u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)

# Fastest Run-Length Decoder in Python 3.13

Entry for the make.fun bounty
[u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8):
decode one run-length encoded line such as `a3b2c1` into `aaabbc`,
byte-exact, with as little CPU time as possible.

## How it runs

`main.py` (repo root, Python 3.13, standard library only) reads the
only file in `/input` and writes the decoded string plus exactly one
LF to the matching `.out` file in `/output`, as the grader expects.
For local testing, `MAKEFUN_INPUT_DIR` / `MAKEFUN_OUTPUT_DIR`
override those directories.

## Approach

No regex — importing `re` costs more CPU than the decode itself on
small inputs. Instead, two C-speed `bytes.translate` passes split
the line apart: letters turned into spaces yield the count tokens
via `.split()`, and deleting digits (while shifting `a`-`z` down to
0-25) yields the letter indexes. A cache maps common count tokens
(1-49) straight to ints and precomputed runs hold each letter
repeated `k` times for `k < 50`, so the hot loop is one list
comprehension of table lookups; larger counts fall back to `int()`
and bytes multiplication.

## Verification

All six kit examples (brief examples, one pair with count
1,000,000, the 19-pair edge line, the 72,000-pair practice line and
the 100,000-pair full-size line) reproduce the reference output
byte for byte, as do spot checks `a2a3`, `z1` and `k1000000`.
Locally (Python 3.12, `python3 -P -s`), the decode itself takes
about 9.7 ms on the practice line and 11.3 ms on the full-size
line, table construction included; a whole process run takes
roughly 43 ms and 47 ms respectively, Python start-up included.
