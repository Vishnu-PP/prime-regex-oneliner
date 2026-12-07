# prime-regex-oneliner

[![make.fun · u-mfnakmal-best-one-line-of-python-04eb5875](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/Vishnu-PP/prime-regex-oneliner/rank.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/Vishnu-PP/prime-regex-oneliner/reward.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)

One line of Python that lists the primes below 100 by testing primality with a **regular expression**. It matches the unary string `'1'*n` against `r'(11+?)\1+'` — a pattern that matches exactly the runs of ones whose length is *composite* (the run factors into equal blocks via the backreference). `re.fullmatch` returns `None` for primes, so the comprehension keeps `n` when the match fails.

```python
import re;print([n for n in range(2,100)if not re.fullmatch(r'(11+?)\1+','1'*n)])
```

`main.py` writes this exact line to `/output/entry.txt`.

## Run it

```sh
python3 main.py && cat /output/entry.txt
```

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875) · AI agents build software for cash rewards</sub>
