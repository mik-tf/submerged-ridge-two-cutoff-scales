# Two Cutoff Scales on a Nearly Exposed Submerged $\mathrm{sech}^2$ Ridge

Michaël Perreault, ORCID [0009-0003-0017-7658](https://orcid.org/0009-0003-0017-7658), Independent researcher.

Version 1.0.1, 2026-12-31. (DOI: [10.5281/zenodo.25822543](https://doi.org/10.5281/zenodo.25822543))

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25822543.svg)](https://doi.org/10.5281/zenodo.25822543)

Shallow-water wave propagation over a submerged ridge $h(x) = 1 - \delta \mathrm{sech}^2 x$ ($0 < \delta < 1$) supports trapped modes strictly below the continuous spectrum threshold $k^2$. Setting $b := \sqrt{(1-\delta)/\delta} > 0$ and $L := \log(1/b)$, we establish the exact index equivalence $N(k) = \#\{n \ge 0 : q_n < k^2\}$ with the compact-resolvent cutoff problem $-(p(t)u')' = q u$ on $(-1, 1)$, $p(t) = (1-t^2)(t^2+b^2)$, and resolve the singular nearly exposed limit $b \to 0^+$ without imposing any dry-crest boundary condition.

## Main results

- **Exact index equivalence.** For every $k \ge 0$ and $b > 0$, the trapped-mode count $N(k)$ strictly below $k^2$ equals $\#\{n \ge 0 : q_n < k^2\}$, with threshold equality $k^2 = q_n$ excluded from the point spectrum.
- **First cutoff scale.** For all $b > 0$, $q_1(b) > 2b/\pi$, and explicit integral brackets yield $\lim_{b \to 0^+} q_1(b)/b = 2/\pi$.
- **Universal spectral gap.** For every $b > 0$, $q_2(b) > 1/4$.
- **Paired logarithmic cutoff scale.** For $L > 5$ and $j \ge 1$, explicit finite-$b$ lower and upper bounds show $q_{2j}(b), q_{2j+1}(b) = 1/4 + (j\pi/L)^2 + O_j(L^{-3})$ as $b \to 0^+$.
- **Eventual trapped-mode regimes.** For fixed $0 < k \le 1/2$, $N(k) = 2$ for sufficiently small $b$; for fixed $k > 1/2$, $N(k) \to \infty$; and along $k^2 = 1/4 + C/L^2$ ($C > 0$, $\sqrt{C}/\pi \notin \mathbb{Z}$), $N(k) = 2 + 2\lfloor \sqrt{C}/\pi \rfloor$ for sufficiently small $b$.

## Contents

| Path | What it is |
|:--|:--|
| `paper.md`, `submerged-ridge-two-cutoff-scales.pdf` | the research paper |
| `intro/intro.md`, `intro/intro.pdf` | an introduction for non-specialists |
| `lean/` | Lean 4 project on Mathlib v4.36.0 plus `Challenge.lean` |
| `code/` | zero-libm C99 interval certifier, Python checks, and figure script |
| `figures/` | the three figures, as PDF and PNG |
| `results/` | archived outputs of checks, Lean build, C99 parity, and checksums |
| `PROVENANCE.md` | how the paper was made and what has not been done |

## Verification

```
pip install -r code/requirements.txt
make check      # SymPy, 40-digit mpmath shooting, and FV checks
make c99        # zero-libm C99 interval certifier (-O0 == -O2 == UBSan)
make figures    # redraws the figures
make pdf        # needs pandoc and xelatex
make lean       # needs elan; builds SubmergedRidge and runs leanchecker
```

The Lean 4 project builds with zero `sorry` and standard axioms only, verifying the algebraic, integral-absorption, index-transfer, and asymptotic error inequalities used in the proof. The Sturm-Liouville form-core equivalence and min-max justifications are proved in the paper. The C99 and Python checks verify finite cases and do not replace the analytic proofs.

## Cite as

Michaël Perreault, *Two Cutoff Scales on a Nearly Exposed Submerged sech^2 Ridge*, research paper, version 1.0.1, 2026. See `CITATION.cff`.

## Licenses

The text and figures are licensed under CC BY 4.0 (`LICENSE-paper.md`). The code and the Lean project are licensed under the MIT License (`LICENSE`).
