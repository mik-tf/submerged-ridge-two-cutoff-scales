---
title: "Two ways an underwater ridge traps ocean waves"
description: "A plain-language introduction to the paper: as a smooth underwater ridge rises close to the sea surface, one wave mode becomes easy to trap at very low frequency while all higher trapped modes cluster above a sharp universal threshold."
author: "Michaël Perreault"
date: "2026-12-31"
format: "article"
mainfont: "Latin Modern Roman"
mainfontoptions: "SmallCapsFont=Latin Modern Roman Caps"
sansfont: "Latin Modern Sans"
monofont: "Latin Modern Mono"
greekfont: "cmunrm.otf"
greekfontoptions: "BoldFont=cmunbx.otf,ItalicFont=cmunti.otf,BoldItalicFont=cmunbi.otf"
toc: false
header_footer_policy: "all"
footer: "© 2026 Michaël Perreault · CC BY 4.0"
pageof: true
date_footer: "YYYY-MM-DD"
header-includes:
  - \usepackage{float}
  - \floatplacement{figure}{H}
header_title: "Two ways an underwater ridge traps ocean waves"
---

**Abstract.** When ocean waves travel along an underwater mountain ridge whose crest depth $H = 1 - \delta > 0$ shrinks nearly to zero, one might expect all trapped wave frequencies to collapse together toward zero. Instead, the cutoff spectrum splits into two separate scales: a single antisymmetric mode traps at arbitrarily low squared wavenumber $q_1 \sim (2/\pi)H^{1/2}$ (corresponding to onset wavenumber $k_{\mathrm{cut}} = \sqrt{q_1}$ and onset frequency $\omega_{\mathrm{cut}} = \sqrt{g q_1}$ scaling as $H^{1/4}$), while all higher modes remain blocked below a sharp universal threshold and then cluster in pairs above it. This short introduction explains the phenomenon with simple physics and pictures. It accompanies a research paper that contains the proofs, a Lean 4 formalization, and numerical checks.

**Keywords.** shallow-water waves; trapped modes; underwater ridge; spectral gap; cutoff scales.

*Version 1.0.1, 2026-12-31. DOI: [10.5281/zenodo.25822543](https://doi.org/10.5281/zenodo.25822543). Preprint. CC BY 4.0.*

An underwater mountain ridge can act like a wave guide in the open ocean. Long water waves that try to cross the ridge see shallower water at the crest and deeper water on both sides, so certain waves cannot escape to deep water and instead travel along the ridge forever. How many distinct trapped wave shapes can ride along a ridge of a given width and height, and what happens when the ridge rises almost all the way to the sea surface? It accompanies the research paper *Two Cutoff Scales on a Nearly Exposed Submerged $\mathrm{sech}^2$ Ridge*, which contains the full mathematical proofs.

# Waves trapped over shallower water {#sec.waves}

In shallow water, the speed of a long wave increases with the water depth. Over a flat ocean of depth $1$, waves travel at a uniform speed, and a wave moving along a chosen direction $y$ with wavenumber $k \ge 0$ (meaning $2\pi/k$ is its wavelength along the ridge for $k > 0$, and $k = 0$ is a purely cross-ridge motion) can propagate freely across the ocean at squared frequencies $\lambda := \omega^2/g = k^2 + \xi^2 \ge k^2$ (with equality $\lambda = k^2$ at zero cross-ridge wavenumber $\xi = 0$).

Over a smooth ridge whose depth profile is $h(x) = 1 - \delta\,\mathrm{sech}^2 x$, where $0 < \delta < 1$, the crest at $x = 0$ is shallower than the surrounding deep ocean, having depth $H = 1 - \delta$. Because the wave slows down over the crest, it can vibrate at a squared frequency $\lambda$ below $k^2$. Whenever $\lambda < k^2$, the wave decays exponentially far away from the ridge and stays trapped along it.

Long ago, Shaw and Neu [SN81] introduced an analytical model of trapped waves on constant-slope triangular ridges between flat exteriors, and Wang, Liang, Shi, and Zheng [WLSZ21] surveyed submerged ridge models and solved a $\cosh^2$ ridge profile. The research paper examines the asymptotically flat profile $1 - \delta\,\mathrm{sech}^2 x$ just before the ridge breaks the surface, when the crest depth $H = 1 - \delta$ is tiny but strictly positive.

# One coordinate change reveals the cutoffs {#sec.cutoffs}

To count how many trapped modes exist at wavenumber $k$, it helps to change coordinates from the infinite line $x \in (-\infty, \infty)$ to the finite interval $t = \tanh x \in (-1, 1)$. The left and right oceans collapse to the endpoints $t = \pm 1$, and the ridge depth becomes proportional to $t^2 + b^2$, where $b = \sqrt{(1 - \delta)/\delta}$ measures how close the crest is to emerging ($b \to 0^+$ as $\delta \to 1^-$).

In this new coordinate, the trapped-mode count $N(k)$ strictly below $k^2$ equals the number of eigenvalues $q_n(b)$ strictly below $k^2$ of a single auxiliary problem on $(-1, 1)$:
$$-\big((1 - t^2)(t^2 + b^2) u'(t)\big)' = q\,u(t).$$
The list of cutoff thresholds $0 = q_0 < q_1 < q_2 < \dots$ alternates between symmetric shapes ($q_0, q_2, q_4, \dots$) and antisymmetric shapes ($q_1, q_3, q_5, \dots$). Because $q_0 = 0$, the very first symmetric mode is always trapped whenever $k > 0$, while the first antisymmetric mode is trapped strictly for $k^2 > q_1$ (at $k^2 = q_1$ it becomes a threshold resonance rather than a square-integrable trapped wave).

# Two completely different cutoff scales {#sec.two_scales}

When $b$ becomes very small (so the ridge crest is nearly exposed, and $L = \log(1/b)$ is large), one might expect all cutoff thresholds to sink toward zero as the crest narrows toward zero depth. Instead, the cutoff spectrum splits cleanly into two different scales separated by the fixed number $1/4$.

![Left (a): The first odd cutoff ratio $q_1(b)/b$ trapped between explicit bounds and converging to $2/\pi$. Right (b): As $L = \log(1/b)$ grows, $q_1(b)$ plunges toward zero while $q_2(b)$ and all higher paired cutoffs remain strictly above $1/4$.](../figures/fig1_two_scales.png){width=98%}

<!-- audio-description
Figure 1 shows two panels side by side. On the left, q_1(b)/b decreases from 0.900 at L = 2 inside a shaded analytical bracket toward the horizontal limit line 2/pi near 0.6366. On the right, q_1(b) drops rapidly toward zero below the horizontal line q = 1/4, while q_2(b), q_3(b), q_4(b), and q_5(b) all stay strictly above 1/4 and approach it in pairs as L increases.
-->

First, the antisymmetric squared-wavenumber cutoff $q_1(b)$ drops in proportion to $b$:
$$q_1(b) \sim \frac{2b}{\pi} \qquad (b \to 0^+),$$
and satisfies $q_1(b) > 2b/\pi$ for every $b > 0$. Since $b = \sqrt{H/(1 - H)} \sim H^{1/2}$ in terms of crest depth $H = 1 - \delta$, the cutoff in $k^2$ scales as $H^{1/2}$, while the onset wavenumber $k_{\mathrm{cut}} = \sqrt{q_1}$ and frequency $\omega_{\mathrm{cut}} = \sqrt{g q_1}$ scale as $H^{1/4}$. A thin water film over the crest allows one odd wave that changes sign cleanly across the crest to trap at arbitrarily small wavenumbers $k$ as soon as $k^2 > q_1$.

Second, every higher mode stays strictly above $1/4$ for every positive crest depth: $q_2(b) > 1/4$ for all $b > 0$. The number $1/4$ comes from the quadratic shape of $p(t) \approx t^2$ near $t = 0$ when $b = 0$: in logarithmic distance $s = -\log|t|$, an inverse-square barrier acts like a constant floor of height $1/4$, blocking any second odd or third even mode below $k = 1/2$.

Above $k^2 = 1/4$, the two sides $t < 0$ and $t > 0$ communicate across the tiny crest over an effective logarithmic length $L = \log(1/b)$, creating symmetric-antisymmetric pairs:
$$q_{2j}(b),\; q_{2j+1}(b) \approx \frac{1}{4} + \left(\frac{j\pi}{L}\right)^2 \qquad (j \ge 1).$$

# Counting trapped waves across regimes {#sec.regimes}

This two-scale structure settles the eventual trapped-mode count $N(k)$ in the three limiting wavenumber regimes shown in Figure \ref{fig:intro_regimes}.

![Left (a): Sampled trapped-mode counts $N(k)$ computed on truncated boxes $[-L_x, L_x]$ match the cutoff counts $N_q(k)$ at every sampled wavenumber. Right (b): Regions in the $(L, k^2)$ plane showing $N(k) = 1$ below $q_1(b)$, the $N(k) = 2$ plateau on $q_1(b) < k^2 \le 1/4$, and the paired logarithmic thresholds above $1/4$.\label{fig:intro_regimes}](../figures/fig3_mode_regimes.png){width=98%}

<!-- audio-description
Figure 2 has two panels. On the left, sampled trapped-mode counts at seven wavenumbers for b = 0.05 and b = 0.20 (connected by straight segments) match N_q(k) at every test point, including N = 2 at k = 1/2. On the right, the (L, k^2) plane shows N(k) = 1 (0 < k^2 <= q_1), the N(k) = 2 plateau (q_1 < k^2 <= 1/4), and paired logarithmic curves descending toward 1/4.
-->

Figure \ref{fig:intro_regimes} compares the numerical mode counts on truncated boxes against the cutoff eigenvalues and plots the three resulting regime regions across crest depth and squared wavenumber.

For any fixed wavenumber $0 < k \le 1/2$, only two trapped modes survive as $b \to 0^+$. For any fixed $k > 1/2$, the number of trapped modes grows without bound as $b \to 0^+$. Right above the threshold along $k^2 = 1/4 + C/L^2$ ($C > 0$ with $\sqrt{C}/\pi \notin \mathbb{Z}$), crossing each limiting cluster $(j\pi)^2$ from $C < (j\pi)^2$ to $C > (j\pi)^2$ increases the eventual count by $2$, giving $N(k) = 2 + 2\lfloor \sqrt{C}/\pi \rfloor$.

# Scope {#sec.scope}

The theorems apply to the one-dimensional linear shallow-water equation over the submerged profile $h(x) = 1 - \delta\,\mathrm{sech}^2 x$ ($0 < \delta < 1$) as the crest approaches emergence through positive depths. Nonlinear waves, higher-dimensional ridges, and dry-crest boundary conditions at $\delta = 1$ lie outside the scope of this work.

# Acknowledgements {#sec.ack .unnumbered}

We are grateful to Richard Paul Shaw and Wayne Neu, whose study of long-wave trapping by oceanic ridges in *Long-Wave Trapping by Oceanic Ridges*, is the starting point of the shallow-water ridge model on which the paper is built.

# Use of AI {#sec.ai .unnumbered}

Gemini (Google), ChatGPT (OpenAI), Grok (xAI) and Qwen (Alibaba) were used in December 2026, under the author's direction, for drafting, figures and checks.

# Read the research paper {#sec.paper .unnumbered}

For full proofs, the Lean 4 formalization, the zero-libm C99 interval certifier, and the binary64 finite-volume and 40-digit working-precision shooting checks, see the accompanying research paper, *Two Cutoff Scales on a Nearly Exposed Submerged $\mathrm{sech}^2$ Ridge*, archived in the same repository.

# References {#sec.refs .unnumbered}

- **[SN81]** R. P. Shaw, W. Neu, *Long-Wave Trapping by Oceanic Ridges*, J. Phys. Oceanogr. **11** (1981), no. 10, 1334-1344, doi:10.1175/1520-0485(1981)011<1334:LWTBOR>2.0.CO;2.
- **[WLSZ21]** G. Wang, Q. Liang, F. Shi, J. Zheng, *Analytical and numerical investigation of trapped ocean waves along a submerged ridge*, J. Fluid Mech. **915** (2021), A54, doi:10.1017/jfm.2020.1039.
