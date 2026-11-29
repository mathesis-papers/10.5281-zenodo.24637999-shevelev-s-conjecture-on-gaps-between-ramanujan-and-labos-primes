# Shevelev's conjecture on gaps between Ramanujan and Labos primes

Build `note.pdf` with Tectonic 0.17.0:

```sh
tectonic note.tex
```

Alternatively run `pdflatex note.tex` twice. The bibliography is in `note.tex`.

Run `python3 verify.py` (Python 3, standard library only) to reproduce
`finite-check.txt`. The program sieves the integers through 200,000 and
cross-checks primality through each witness window by trial division. For each
witness it computes the first attainment `L_n` and a lower bound for `R_n`
from the later dip. These are finite examples; Theorem 1 is a written proof.
The pinned Lean declarations linked in the note give the formal theorem and
the existence of prime-free windows about twice a prime.

The note is licensed under Creative Commons Attribution 4.0 International.
