#!/usr/bin/env python3
"""make.fun entry: emit a single line of Python to /output/entry.txt.

The submitted one-liner lists the primes below 50 by testing primality with a
regular expression: it matches the unary string '1'*n against r'(11+?)\1+',
which matches exactly the strings of 1s whose length is composite (a repeated
block, via the backreference). `re.fullmatch` returns None for primes, so the
comprehension keeps n when the match fails. A regex as a primality test is the
surprise; the insight is that "n is composite" == "a run of n ones factors
into equal blocks".
"""
import os

ENTRY = r"""import re;print([n for n in range(2,100)if not re.fullmatch(r'(11+?)\1+','1'*n)])"""


def main() -> None:
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
