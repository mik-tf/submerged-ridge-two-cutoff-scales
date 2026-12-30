# Provenance

Author model family: Gemini (Google)
Referee model family: ChatGPT (OpenAI), Grok (xAI)
Priority auditor model family: ChatGPT (OpenAI), Grok (xAI)

## Commit log

| Date (UTC) | Commit | Milestone |
|---|---|---|
| 2026-12-30 | 42e0143f | Formulation, analytic proofs, Lean 4 formalization, zero-libm C99 certifier, Python checks, figures, paper and intro (v1.0 Milestone 1) |
| 2026-12-30 | de191f79 | Addressed Round-1 hostile referee findings from ChatGPT (OpenAI) and Grok (xAI); rebuilt PDFs and regenerated certificates |
| 2026-12-30 | a14150d0 | Addressed Round-2 referee findings (captions, Figure 3, C99 `[0, 2^-20]` strip + monotonicity, Table 2 guard, qualified priority audit, Lean commit pin) |
| 2026-12-30 | be97064a | Addressed Round-3 ChatGPT findings (Zulip query/verdict alignment, `.zenodo.json` Theorem 1.5 scope, working-precision labels, threshold linear mass growth) |
| 2026-12-30 | 7b96f8e3 | Resolved Part A gate findings (Use of AI parity, MT-365 layout, `n/a` Table 2 placeholders, MT-401/MT-424 C99 asserts & log, MT-433 Zulip note) |
| 2026-12-30 | 1cf154a1 | Replaced three LaTeX range hyphens with prose `through` (`pdftotext` zero U+2013/U+2014 dashes across main paper and intro PDFs) |
| 2026-12-30 | 7c802ba8 | Added Lemma 4.1 proof anchor, SciPy-free Sturm bisection fallback in `check_ridge.py`, `ulimit -v` ASan guard in `verify_c99.sh`, and pre-release manifest fields |

## Authorship

- Idea and mathematical direction: Michaël Perreault.
- AI assistance: disclosed in the paper's `Use of AI` section using canonical product-family names (`Gemini (Google)`, `ChatGPT (OpenAI)`, `Grok (xAI)`, `Qwen (Alibaba)`), checked by independent cross-family referees.

## Unformalized-Prose Lemma Inventory

| Lemma / Result | Status (new or cited) | Why not in Lean/C99 | Checked by independent referee family |
|---|---|---|---|
| Lemma 2.1 (`lem:ess`: essential spectrum `[k^2, \infty)`) | cited / standard (uses [BST22] Thm. 3.2(ii) / Weyl-DN bracketing) | Unbounded-domain Weyl sequence and DN bracketing not formalized here | ChatGPT (OpenAI), Grok (xAI) |
| Lemma 2.2 (`lem:core`: form core and compact embedding) | new | Weighted Legendre Sobolev density and Rellich tail not formalized here | ChatGPT (OpenAI), Grok (xAI) |
| Theorem 1.1 (`thm:index`: index equivalence and Frobenius threshold exclusion) | new | Sturm-Liouville variational domain, parity interlacing, and Frobenius indicial analysis not formalized here | ChatGPT (OpenAI), Grok (xAI) |
| Theorem 1.2 (`thm:first_cutoff`: `q_1(b) > 2b/\pi` and `q_1(b)/b -> 2/\pi`) | new | Variational Cauchy-Schwarz integral and `arctan(t/b)` asymptotic not formalized in Lean (C99 encloses `I_CS(b)` at `b in {1/4,1/10,1/50}`; 40-digit shooting samples `L in {2,4,8,12,16}`) | ChatGPT (OpenAI), Grok (xAI) |
| Lemma 4.1 (`lem:dual`: dual operator `F = p u'` isomorphism) | new | Weighted `H^1_0(0,1)` eigenspace bijection not formalized here | ChatGPT (OpenAI), Grok (xAI) |
| Lemma 4.2 and Theorem 1.3 (`lem:absorption`, `thm:gap`: `q_2(b) > 1/4`) | new | Exponential Hardy integration by parts (`ridge_absorption`) proved in Lean 4; form density completion in prose | ChatGPT (OpenAI), Grok (xAI) |
| Theorem 1.4 (`thm:paired`: finite-`b` bounds and paired logarithmic collapse) | new | Courant-Fischer min-max on `H^1_0` in prose; `ridge_tail_square`, `ridge_stretch`, `ridge_sine_bound`, `ridge_index_transfer`, and `ridge_pair_error` proved in Lean 4 (`ridge_stretch` and `ridge_pair_error` also interval-checked in C99) | ChatGPT (OpenAI), Grok (xAI) |
| Theorem 1.5 (`thm:regimes`: eventual mode-count regimes) | new | Asymptotic regime deduction from Theorems 1.1 to 1.4 | ChatGPT (OpenAI), Grok (xAI) |

## Cross-Family Adversarial Priority Audit

- Auditor model family: ChatGPT (OpenAI), Grok (xAI)
- Adjacent works audited:
  - [WLSZ21] (`doi:10.1017/jfm.2020.1039`): full text / PDF proof bodies and intermediate estimates (equations (2.1), (2.38), (2.42), (2.53), (2.57)) inspected.
  - [KJ20] (`doi:10.1017/jfm.2020.656`): full manuscript proof bodies and intermediate estimates (equations (4.29), (4.33)-(4.35)) inspected.
  - [BST22] (`arXiv:2203.08938` v2): full HTML proof bodies and intermediate estimates (Theorem 3.2(ii), Theorems 3.4-3.5, Corollaries 3.6-3.7) inspected.
  - [SN81] (`doi:10.1175/1520-0485(1981)011<1334:LWTBOR>2.0.CO;2`): publisher abstract and the section-1 account in [WLSZ21] inspected; full 1981 article behind publisher paywall was not retrieved.
- Scope note: Inspected full proof bodies and intermediate estimates of the three accessible adjacent works ([WLSZ21], [KJ20], [BST22]) plus the abstract and [WLSZ21] summary of [SN81], not merely title/abstract keyword searches. Note also that automated `lit-check` queries covered 2020-2026 with Zenodo API timeouts, and MathSciNet/zbMATH were not queried.
- Verdict: Qualified CLEAR against accessible proof bodies (no prior proof of the two-scale `sech^2` cutoff separation, `q_2 > 1/4` gap, or finite-`b` paired logarithmic bounds found in [WLSZ21], [KJ20], [BST22], or available summaries of [SN81]; full text of [SN81] not retrieved).
