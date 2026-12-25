"""Fastest run-length decoder: a3b2c1 -> aaabbc.

Reads the only file in the input directory (/input, or
$MAKEFUN_INPUT_DIR) and writes the decoded line plus one LF to the
matching .out file in the output directory (/output, or
$MAKEFUN_OUTPUT_DIR). Standard library only, no regex: importing re
costs more CPU than the whole decode on small inputs.

Method: two C-speed bytes.translate passes split the line apart.
Turning every letter (and the trailing LF) into a space and splitting
gives the count tokens; deleting the digits and LF while shifting
a-z down to 0-25 gives the letter indexes. A small cache maps the
common count tokens (1..49) straight to ints, and precomputed runs
give each letter repeated k times for k < 50, so the hot loop is a
single list comprehension of table lookups. Larger counts fall back
to int() and bytes multiplication.
"""

import os


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()

    # Bound 50 was picked by benchmarking on the kit's practice and
    # full-size examples (build cost included, since each graded run
    # is a fresh process): it beat 14/20/30 and 100/200 there, and
    # covers the counts the brief's distributions use most.
    cache = {str(i).encode(): i for i in range(1, 50)}
    to_space = bytes.maketrans(b"abcdefghijklmnopqrstuvwxyz\n", b" " * 27)
    down = bytes.maketrans(b"abcdefghijklmnopqrstuvwxyz", bytes(range(26)))
    runs = tuple(
        tuple(bytes([97 + i]) * n for n in range(50)) for i in range(26)
    )

    counts = data.translate(to_space).split()
    letters = data.translate(down, b"0123456789\n")
    get = cache.get
    decoded = b"".join(
        [
            runs[c][k] if (k := get(n)) else runs[c][1] * int(n)
            for c, n in zip(letters, counts)
        ]
    )

    out_name = name.rsplit(".", 1)[0] + ".out"
    with open(os.path.join(out_dir, out_name), "wb") as f:
        f.write(decoded)
        f.write(b"\n")


main()
