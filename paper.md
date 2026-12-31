---
title: "Two Cutoff Scales on a Nearly Exposed Submerged sech^2^ Ridge"
description: "Trapped shallow-water ridge modes on a submerged sech^2 profile exhibit two distinct cutoff scales in the nearly exposed limit: an odd cutoff q_1 asymptotic to 2b/pi separated by a universal spectral gap q_2 greater than 1/4 from paired logarithmic cutoffs clustering above 1/4."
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
  - |
    ```{=latex}
    \usepackage{float}\floatplacement{figure}{H}
    \usepackage{needspace}
    \numberwithin{theorem}{section}\numberwithin{lemma}{section}
    \makeatletter\AtBeginDocument{\let\c@corollary\c@theorem\let\thecorollary\thetheorem}\makeatother
    ```
header_title: "Two cutoff scales on a submerged ridge"
---

Michaël Perreault, ORCID 0009-0003-0017-7658, Independent researcher.

**Abstract.** We determine the trapped-mode cutoff spectrum of linear shallow-water waves over a smooth submerged ridge of normalized depth $h(x) = 1 - \delta\,\mathrm{sech}^2 x$ ($0 < \delta < 1$), governed by $-(h(x)\eta')' + k^2 h(x)\eta = \lambda \eta$ on $\mathbb{R}$ for along-ridge wavenumber $k \ge 0$. Setting $b := \sqrt{(1-\delta)/\delta} > 0$ and $L := \log(1/b)$, we show that the $L^2(\mathbb{R})$ trapped-mode count $N(k) := \#\{\lambda < k^2\}$ strictly below the continuous spectrum threshold $k^2$ equals $\#\{n \ge 0 : q_n < k^2\}$, where $0 = q_0 < q_1 < q_2 < \dots$ are the simple alternating-parity eigenvalues of the compact-resolvent cutoff operator $-(p(t)u')' = q u$ on $(-1,1)$ with $p(t) = (1-t^2)(t^2+b^2)$, and that threshold equalities $k^2 = q_n$ belong to the continuous spectrum rather than the point spectrum. In the nearly exposed ridge limit $b \to 0^+$ (taken through positive depths without any dry-crest boundary condition), two distinct cutoff scales emerge: the first odd cutoff obeys $q_1(b) > 2b/\pi$ for all $b > 0$ and $q_1(b) \sim 2b/\pi$, whereas a universal spectral gap $q_2(b) > 1/4$ holds for every $b > 0$. Above $1/4$, explicit finite-$b$ lower and upper bounds for $L > 5$ and $j \ge 1$ (with lower bound (7) holding whenever $j\pi/(L + 6) \le 1/2$) sandwich the even-odd pairs $(q_{2j}, q_{2j+1})$ around $\frac{1}{4} + (j\pi/L)^2 + O_j(L^{-3})$, yielding the three mode-count regimes of Theorem 1.5: $N(k) = 2$ for fixed $0 < k \le 1/2$, $N(k) \to \infty$ for fixed $k > 1/2$, and $N(k) = 2 + 2\lfloor \sqrt{C}/\pi \rfloor$ along $k^2 = \frac{1}{4} + C/L^2$ ($C > 0$, $\sqrt{C}/\pi \notin \mathbb{Z}$). Core algebraic, Hardy-absorption, coordinate-stretching, index-transfer, and asymptotic error inequalities are proved in Lean 4 (`lean/SubmergedRidge/Basic.lean`) on Mathlib v4.36.0 with zero `sorry` and standard axioms only (alongside the 49-line statement-only audit mirror `lean/Challenge.lean`), supplemented by a zero-libm C99 interval certifier and 40-digit working-precision shooting and finite-volume checks.

**Keywords.** shallow-water equations, trapped waves, submerged ridge, Sturm-Liouville theory, spectral gap, cutoff wavenumbers, asymptotic expansion.

**MSC 2020.** 34L15 (primary); 34B24, 76B15, 35P15 (secondary).

*Version 1.0.1, 2026-12-31. DOI: [10.5281/zenodo.25822543](https://doi.org/10.5281/zenodo.25822543). Preprint. CC BY 4.0.*

```{=latex}
\newtheorem{proposition}[theorem]{Proposition}
\theoremstyle{remark}
\newtheorem{remark}[theorem]{Remark}
```

# Introduction {#sec.intro}

## Shallow-water ridge trapping and the nearly exposed limit {#sec.question}

Linearized long-wave propagation along a one-dimensional oceanic ridge of normalized depth $h(x) = 1 - \delta\,\mathrm{sech}^2 x$ ($0 < \delta < 1$, width and exterior depth scaled to unity) leads, after separating harmonic dependence $\exp(i(ky - \omega t))$ along the ridge crest, to the self-adjoint Sturm-Liouville eigenvalue problem
$$-(h(x)\eta')' + k^2 h(x)\eta = \lambda \eta, \qquad \eta \in L^2(\mathbb{R}), \tag{1}$$
where $k \ge 0$ is the along-ridge wavenumber and $\lambda = \omega^2/g$ is the scaled squared frequency. Trapped waves correspond to eigenvalues $\lambda < k^2$ strictly below the continuous spectrum $[k^2, \infty)$, because solutions with $\lambda > k^2$ propagate transversely into the flat exterior oceans $x \to \pm\infty$ where $h(x) \to 1$, while $\lambda = k^2$ corresponds to zero transverse wavenumber in the exterior.

Following earlier analytical step-profile work by Longuet-Higgins (1968) as reviewed in [WLSZ21], Shaw and Neu [SN81] analyzed wave trapping over constant-slope submerged triangular ridges between flat exteriors (assessed here from the published abstract and the Kummer-function summary in [WLSZ21], as the full 1981 article behind the publisher paywall was not retrieved). Wang, Liang, Shi, and Zheng [WLSZ21] surveyed triangular, parabolic, and Buchwald profiles and derived analytical dispersion relations for $h(x) = h_0 \cosh^2(\lambda x)$ (where depth grows unboundedly away from the crest rather than approaching a flat exterior ocean); related free-surface continental-shelf trapping with a single coastal shore and a slow alongshore $\mathrm{sech}^2$ depth modulation was analyzed by Kaoullas and Johnson [KJ20]. Within the literature covered by the search and priority audit below, what happens in the singular transition $h(0) = 1 - \delta \to 0^+$ for the asymptotically flat profile $h(x) = 1 - \delta\,\mathrm{sech}^2 x$ while keeping $h(x) > 0$ on $\mathbb{R}$ has remained uncharacterized.

A literature search conducted on 30 December 2026 across arXiv, OpenAlex, Crossref, GitHub, Hexagon, and the static Lean Zulip archive through 25 October 2026 (with Zenodo API queries returning incomplete/timed-out responses and MathSciNet, zbMATH, and Google Scholar not queried) and full-text inspection of [WLSZ21], [KJ20], and [BST22] (plus the abstract of [SN81]) found no prior proof of the two-scale cutoff separation, universal gap $q_2 > 1/4$, or explicit finite-depth paired logarithmic bounds for the nearly exposed $\mathrm{sech}^2$ ridge.

## Main results {#sec.results}

Introduce the crest-depth parameter and its logarithmic scale
$$b := \sqrt{\frac{1-\delta}{\delta}} > 0 \qquad \Big(\text{so } \delta = \frac{1}{1+b^2}\Big), \qquad L := \log\frac{1}{b}. \tag{2}$$
Note that $L > 0$ when $b < 1$ ($\delta > 1/2$), while $L \le 0$ when $b \ge 1$ ($\delta \le 1/2$). Let $H_k$ denote the self-adjoint Friedrichs extension of (1) associated with the nonnegative closed quadratic form
$$\mathcal{E}_k[\eta] := \int_{\mathbb{R}} h(x)\big(|\eta'(x)|^2 + k^2|\eta(x)|^2\big)\,dx, \qquad \eta \in H^1(\mathbb{R}), \tag{3}$$
and let $N(k) := \#\{\text{eigenvalues }\lambda < k^2\text{ of } H_k\}$ (counted with multiplicity) be the trapped-mode count strictly below the essential threshold $k^2$. Under the change of variable $t = \tanh x \in (-1, 1)$, define the weighted Sturm-Liouville cutoff problem
$$-(p(t)u')' = q\, u(t) \quad \text{on } (-1, 1), \qquad p(t) := (1 - t^2)(t^2 + b^2), \tag{4}$$
with boundedness at $t = \pm 1$, whose variational domain is $\mathcal{D}_b := \{u \in H^1_{\mathrm{loc}}(-1, 1) : \int_{-1}^1 (p(t)|u'(t)|^2 + |u(t)|^2)\,dt < \infty\}$.

```{=latex}
\begin{theorem}[Exact index equivalence]\label{thm:index}
For every $b > 0$ and $k \ge 0$, the essential spectrum of $H_k$ is $[k^2, \infty)$, and the cutoff operator (4) on $\mathcal{D}_b$ has compact resolvent in $L^2(-1, 1)$ with a sequence of simple eigenvalues
\[0 = q_0(b) < q_1(b) < q_2(b) < \dots \to \infty\]
of alternating parity ($q_{2j}$ even, $q_{2j+1}$ odd, $j \ge 0$). Moreover,
\[N(k) = \#\{n \ge 0 : q_n(b) < k^2\},\]
and whenever $k^2 = q_n(b)$, $k^2$ is a threshold resonance rather than an $L^2(\mathbb{R})$ eigenvalue of $H_k$.
\end{theorem}
```

<!-- statement
id: thm.index
label: PROVED
-->

In particular, $N(0) = 0$ (since $q_0 = 0$ is not strictly less than $0$), and $N(k) \ge 1$ for every $k > 0$. The remaining four theorems govern the cutoff spectrum $\{q_n(b)\}_{n \ge 1}$ as $b$ varies and in the nearly exposed limit $b \to 0^+$.

```{=latex}
\begin{theorem}[First cutoff scale]\label{thm:first_cutoff}
For every $b > 0$, the first odd cutoff eigenvalue $q_1(b)$ satisfies
\[\frac{1}{\int_0^1 \frac{dy}{(1+y)(y^2+b^2)}} \le q_1(b) \le \frac{b^2 \int_0^1 \frac{1-y^2}{y^2+b^2}\,dy}{\int_0^1 \arctan^2(y/b)\,dy}. \tag{5}\]
Consequently, $q_1(b) > 2b/\pi$ for every $b > 0$, and
\[\lim_{b \to 0^+} \frac{q_1(b)}{b} = \frac{2}{\pi}.\]
\end{theorem}
```

<!-- statement
id: thm.first_cutoff
label: PROVED
-->

Thus the first odd mode $q_1(b)$ collapses linearly in $b$ (exponentially in $L = \log(1/b)$). In stark contrast, all higher cutoffs $q_n(b)$ ($n \ge 2$) remain uniformly bounded away from zero for every positive depth parameter $b > 0$.

```{=latex}
\begin{theorem}[Universal spectral gap]\label{thm:gap}
For every $b > 0$, the second cutoff eigenvalue satisfies $q_2(b) > 1/4$.
\end{theorem}
```

<!-- statement
id: thm.gap
label: PROVED
-->

The threshold $1/4$ is sharp as $b \to 0^+$: it arises from the inverse-square critical constant of the limiting crest singularity $p(t) \to t^2(1-t^2)$ near $t = 0$. Above $1/4$, the cutoffs cluster in even-odd pairs at a logarithmic scale $O((\log(1/b))^{-2})$.

```{=latex}
\begin{theorem}[Paired logarithmic cutoff scale]\label{thm:paired}
Assume $L = \log(1/b) > 5$. Then for every integer $j \ge 1$,
\[q_{2j}(b) < q_{2j+1}(b) \le \frac{1}{4} + \left(\frac{j\pi}{L-5}\right)^2 + \frac{13 \pi^2 \sum_{n=1}^j n^2}{8 (L-5)^3}, \tag{6}\]
and whenever $\frac{j\pi}{L+6} \le \frac{1}{2}$,
\[\frac{1}{4} + \left(\frac{j\pi}{L+6}\right)^2 \le q_{2j}(b). \tag{7}\]
Consequently, for each fixed $j \ge 1$, as $b \to 0^+$ ($L \to \infty$),
\[q_{2j}(b),\, q_{2j+1}(b) = \frac{1}{4} + \left(\frac{j\pi}{L}\right)^2 + O_j(L^{-3}),\]
with explicit finite-$L$ error bound $|L^2(q - 1/4) - (j\pi)^2| \le (40(j\pi)^2 + 8 S_j)/L$ for $L \ge \max(10, 2j\pi - 6)$ and $q \in \{q_{2j}(b), q_{2j+1}(b)\}$, where $S_j := \frac{13\pi^2}{8}\sum_{n=1}^j n^2$.
\end{theorem}
```

<!-- statement
id: thm.paired
label: PROVED
-->

Combining Theorems \ref{thm:index} through \ref{thm:paired} determines the asymptotic trapped-mode count $N(k)$ in the three regimes of Theorem \ref{thm:regimes} as the ridge crest approaches emergence (leaving the resonant integer boundary $C = (j\pi)^2$ and general varying paths $k(b)$ outside the theorem).

```{=latex}
\begin{theorem}[Eventual mode-count regimes]\label{thm:regimes}
As $b \to 0^+$ ($L = \log(1/b) \to \infty$):
\begin{enumerate}[label=(\arabic*)]
\item For any fixed $0 < k \le 1/2$, $N(k) = 2$ for all sufficiently small $b > 0$.
\item For any fixed $k > 1/2$, $N(k) \to \infty$.
\item Along the critical scaling window $k^2 = \frac{1}{4} + \frac{C}{L^2}$ with fixed $C > 0$ such that $\sqrt{C}/\pi \notin \mathbb{Z}$, $N(k) = 2 + 2\lfloor \sqrt{C}/\pi \rfloor$ for all sufficiently small $b > 0$.
\end{enumerate}
\end{theorem}
```

<!-- statement
id: thm.regimes
label: PROVED
-->

Figure \ref{fig:two_scales} displays the two cutoff scales $q_1(b) \sim 2b/\pi$ and $q_2(b) > 1/4$ together with the collapse of higher even-odd pairs toward $1/4$ as $L = \log(1/b)$ increases.

![Left (a): Cauchy-Schwarz lower bound, 40-digit working-precision shooting values $q_1(b)/b$, and $\arctan(t/b)$ upper bound converging to $2/\pi$ as $L = \log(1/b)$ grows. Right (b): Two-scale spectral split across $q = 1/4$, showing $q_1(b)$ plunging as $2 e^{-L}/\pi$ while $q_2(b) > 1/4$ and the pairs $(q_2, q_3), (q_4, q_5)$ remain strictly above $1/4$.\label{fig:two_scales}](figures/fig1_two_scales.png){width=98%}

<!-- audio-description
Figure 1 has two side-by-side panels. Panel (a) plots q_1(b)/b against L = log(1/b) from 2 to 16: the red curve with circular markers lies inside a shaded blue band bounded below by the dashed Cauchy-Schwarz bound and above by the dotted arctan(t/b) bound, decreasing from 0.900 at L = 2 to 0.6366 at L = 16 and kissing the horizontal dash-dotted limit line 2/pi = 0.63662. Panel (b) plots cutoff eigenvalues q_n(b) against L from 1 to 16: the red curve q_1(b) drops below the horizontal dash-dotted threshold q = 1/4 before L = 2 and approaches zero, whereas q_2(b) (blue), q_3(b) (green), q_4(b) (purple), and q_5(b) (brown) all stay strictly above 1/4 and descend in adjacent even-odd pairs toward 1/4.
-->

The rest of the paper is organized as follows. Section \ref{sec.equivalence} proves Theorem \ref{thm:index} (essential spectrum, form-core equivalence, compact resolvent, alternating parity, and threshold exclusion). Section \ref{sec.first} proves Theorem \ref{thm:first_cutoff}. Section \ref{sec.dual} introduces the dual operator $F = pu'$ and proves Theorem \ref{thm:gap} and the finite-$b$ lower bound (7) of Theorem \ref{thm:paired}. Section \ref{sec.upper} proves the odd upper bound (6) and Theorem \ref{thm:regimes}. Section \ref{sec.checks} documents the Lean 4 formalization, zero-libm C99 interval certifier, and high-precision numerical verification, and Section \ref{sec.scope} states scope and consequences.

# Exact index equivalence and threshold behavior {#sec.equivalence}

## Essential spectrum of the physical operator {#sec.essential}

We first verify that the continuous spectrum threshold of $H_k$ is $k^2$ for all $b > 0$ and $k \ge 0$.

```{=latex}
\begin{lemma}[Essential spectrum]\label{lem:ess}
For every $\delta \in (0, 1)$ and $k \ge 0$, $\sigma_{\mathrm{ess}}(H_k) = [k^2, \infty)$.
\end{lemma}
```

<!-- statement
id: lem.ess
label: PROVED
-->

*Proof.* Since $1 - \delta \le h(x) \le 1$, the form $\mathcal{E}_k[\eta]$ in (3) is equivalent to the standard $H^1(\mathbb{R})$ norm for $k > 0$ (and defines a closed nonnegative form for $k = 0$), so $H_k$ is self-adjoint with domain $D(H_k) \subset H^1(\mathbb{R})$.

To prove $\sigma_{\mathrm{ess}}(H_k) \subset [k^2, \infty)$, fix $R > 0$ and split $\mathbb{R}$ at $\pm R$ with Neumann boundary conditions at $\pm R$. By Dirichlet-Neumann bracketing (extending the form domain to $H^1(-\infty, -R) \oplus H^1(-R, R) \oplus H^1(R, \infty)$), the decoupled operator $H_{k,R}^N$ satisfies $H_{k,R}^N \le H_k$ in the form sense. On $(-R, R)$, the embedding $H^1(-R, R) \hookrightarrow L^2(-R, R)$ is compact, so the interior block has purely discrete spectrum. On $(-\infty, -R) \cup (R, \infty)$, $h(x) \ge 1 - \delta\,\mathrm{sech}^2 R$, so the exterior blocks satisfy the form bound $\mathcal{E}_{k,\mathrm{ext}}[\eta] \ge (1 - \delta\,\mathrm{sech}^2 R) k^2 \|\eta\|_{L^2}^2$. By the min-max principle, $\inf \sigma_{\mathrm{ess}}(H_k) \ge \inf \sigma_{\mathrm{ess}}(H_{k,R}^N) \ge (1 - \delta\,\mathrm{sech}^2 R) k^2$. Letting $R \to \infty$ gives $\sigma_{\mathrm{ess}}(H_k) \subset [k^2, \infty)$.

For the reverse inclusion, fix any $\xi \in \mathbb{R}$ and choose $\chi \in C_c^\infty(\mathbb{R})$ with $\|\chi\|_{L^2} = 1$. For $n \ge 1$, set $\eta_n(x) := n^{-1/2} \chi((x - n^2)/n) e^{i\xi x}$. Then $\|\eta_n\|_{L^2} = 1$, $\eta_n \rightharpoonup 0$ in $L^2(\mathbb{R})$, and $\mathrm{supp}(\eta_n) \subset [n^2 - c n, n^2 + c n]$ for a fixed $c > 0$. Since $1 - h(x) = O(e^{-2|x|})$ and $h'(x) = O(e^{-2|x|})$ on $\mathrm{supp}(\eta_n)$, direct differentiation gives $\|(H_k - (k^2 + \xi^2))\eta_n\|_{L^2} = O(n^{-1}) \to 0$. Thus $k^2 + \xi^2 \in \sigma_{\mathrm{ess}}(H_k)$ for all $\xi \in \mathbb{R}$ (see also [BST22, Theorem 3.2(ii)] for relative essential-spectrum preservation under asymptotically vanishing coefficient perturbations), completing the proof. $\square$

## Hyperbolic-tangent change of variables and form cores {#sec.cores}

Subtracting $k^2\|\eta\|_{L^2(\mathbb{R})}^2$ from (3) and substituting $t = \tanh x \in (-1, 1)$, we have $dt = (1 - t^2)\,dx$, $h(x) = 1 - \delta(1 - t^2) = \delta(t^2 + b^2)$ by (2), and $h(x) - 1 = -\delta(1 - t^2)$. Setting $u(t) := \eta(\mathrm{arctanh}\, t)$, $\eta'(x) = (1 - t^2)u'(t)$, so for every $\eta \in C_c^\infty(\mathbb{R})$ (equivalently $u \in C_c^\infty((-1, 1))$):
$$\frac{1}{\delta}\Big(\mathcal{E}_k[\eta] - k^2\|\eta\|_{L^2(\mathbb{R})}^2\Big) = \int_{-1}^1 \big(p(t)|u'(t)|^2 - k^2 |u(t)|^2\big)\,dt =: \mathcal{Q}_b[u] - k^2\|u\|_{L^2(-1,1)}^2, \tag{8}$$
where $p(t) = (1 - t^2)(t^2 + b^2)$. Notice that the physical $L^2(\mathbb{R})$ norm becomes $\int_{-1}^1 |u(t)|^2 (1 - t^2)^{-1}\,dt$, which differs from $\|u\|_{L^2(-1,1)}^2$; only the sign (and hence the maximal dimension of negative subspaces) is preserved by (8).

```{=latex}
\begin{lemma}[Form core and compact resolvent]\label{lem:core}
For every $b > 0$:
\begin{enumerate}[label=(\arabic*)]
\item $C_c^\infty((-1, 1))$ is dense in $\mathcal{D}_b$ under the norm $\|u\|_{\mathcal{D}_b}^2 := \int_{-1}^1 (p(t)|u'(t)|^2 + |u(t)|^2)\,dt$.
\item The embedding $\mathcal{D}_b \hookrightarrow L^2(-1, 1)$ is compact.
\end{enumerate}
\end{lemma}
```

<!-- statement
id: lem.core
label: PROVED
-->

*Proof.* (1) Since $b^2 \le t^2 + b^2 \le 1 + b^2$ on $[-1, 1]$, the norm $\|u\|_{\mathcal{D}_b}$ is equivalent to the Legendre norm $\|u\|_{\mathrm{Leg}}^2 := \int_{-1}^1 ((1-t^2)|u'|^2 + |u|^2)\,dt$. Fix $u \in \mathcal{D}_b$ and any $\varepsilon_0 > 0$. Choose $r_0 \in (0, 1/2)$ so small that
$$\int_{1 - r_0}^1 (1 - t)|u'(t)|^2\,dt + \int_{-1}^{-1 + r_0} (1 + t)|u'(t)|^2\,dt < \varepsilon_0^2.$$
For $0 < \varepsilon < r_0$, define the continuous piecewise smooth cutoff $\chi_\varepsilon(t) := \psi_\varepsilon(1 - t)\psi_\varepsilon(1 + t)$, where $\psi_\varepsilon(r) = 0$ for $r \le \varepsilon^2$, $\psi_\varepsilon(r) = \frac{\log(r/\varepsilon^2)}{\log(1/\varepsilon)}$ for $\varepsilon^2 \le r \le \varepsilon$, and $\psi_\varepsilon(r) = 1$ for $r \ge \varepsilon$. Near $t = 1$, writing $r = 1 - t \in [\varepsilon^2, \varepsilon]$, Cauchy-Schwarz gives
$$|u(1 - r)| \le |u(1 - r_0)| + \int_r^{r_0} |u'(1 - s)|\,ds \le |u(1 - r_0)| + \varepsilon_0 \left(\log\frac{r_0}{r}\right)^{1/2},$$
so $|u(1 - r)|^2 \le 2|u(1 - r_0)|^2 + 2\varepsilon_0^2 \log(r_0/r)$. Since $|\psi_\varepsilon'(r)| = (r\log(1/\varepsilon))^{-1}$ on $[\varepsilon^2, \varepsilon]$,
$$\int_{1-\varepsilon}^{1-\varepsilon^2} (1 - t)|\psi_\varepsilon'(1 - t)|^2 |u(t)|^2\,dt \le \frac{2|u(1 - r_0)|^2}{\log(1/\varepsilon)} + \frac{2\varepsilon_0^2}{(\log(1/\varepsilon))^2}\int_{\varepsilon^2}^{\varepsilon} \frac{\log(r_0/r)}{r}\,dr.$$
Evaluating $\int_{\varepsilon^2}^\varepsilon \frac{\log(r_0/r)}{r}\,dr \le \frac{3}{2}(\log(1/\varepsilon))^2$ (as $r_0 < 1$) yields $\limsup_{\varepsilon \to 0^+} \int_{-1}^1 (1-t^2)|\chi_\varepsilon'|^2 |u|^2\,dt \le 6\varepsilon_0^2$. By dominated convergence on $(1 - \chi_\varepsilon)u'$ and $(1 - \chi_\varepsilon)u$, it follows that $\limsup_{\varepsilon \to 0^+} \|\chi_\varepsilon u - u\|_{\mathrm{Leg}}^2 \le 12\varepsilon_0^2$. Since $\varepsilon_0 > 0$ is arbitrary and each compactly supported $H^1_0(-1+\varepsilon^2, 1-\varepsilon^2)$ element is approximated by $C_c^\infty((-1, 1))$ in $H^1$ (hence in $\mathcal{D}_b$), $C_c^\infty((-1, 1))$ is dense in $\mathcal{D}_b$.

(2) Let $\{u_m\}$ be bounded in $\mathcal{D}_b$: $\sup_m \|u_m\|_{\mathcal{D}_b} \le C_0$. Passing to a subsequence, $u_m \rightharpoonup u$ weakly in $\mathcal{D}_b$ and in $H^1(-1 + r, 1 - r)$ for every $r \in (0, 1/2)$. By Rellich-Kondrachov on $(-1 + r, 1 - r)$ and Sobolev trace continuity at $\pm(1 - r)$, $u_m \to u$ in $L^2(-1 + r, 1 - r)$ and $u_m(\pm(1 - r)) \to u(\pm(1 - r))$. For $t \in (1 - r, 1)$, Cauchy-Schwarz gives
$$|u_m(t) - u_m(1 - r)|^2 \le \left(\log\frac{r}{1 - t}\right) \int_{1-r}^1 (1 - s)|u_m'(s)|^2\,ds.$$
Integrating $t$ over $(1 - r, 1)$ and using $\int_{1-r}^1 \log\frac{r}{1-t}\,dt = r$ yields
$$\int_{1-r}^1 |u_m(t) - u(t)|^2\,dt \le 2r |u_m(1 - r) - u(1 - r)|^2 + \frac{8 C_0^2 r}{b^2},$$
with the analogous bound on $(-1, -1 + r)$. Letting $m \to \infty$ and then $r \to 0^+$ gives $\|u_m - u\|_{L^2(-1, 1)} \to 0$. $\square$

## Proof of Theorem \ref{thm:index} {#sec.proof_index}

*Proof of Theorem \ref{thm:index}.* By Lemma \ref{lem:ess}, $\sigma_{\mathrm{ess}}(H_k) = [k^2, \infty)$, so by Glazman's variational characterization, $N(k)$ equals the supremum of dimensions of subspaces $V \subset H^1(\mathbb{R})$ on which $\mathcal{E}_k[\eta] - k^2\|\eta\|_{L^2(\mathbb{R})}^2 < 0$ for all $\eta \in V \setminus \{0\}$. Since $C_c^\infty(\mathbb{R})$ is a core for $H^1(\mathbb{R})$ (and hence for $\mathcal{E}_k$), we may restrict $V$ to $C_c^\infty(\mathbb{R})$. Under $t = \tanh x$, $C_c^\infty(\mathbb{R})$ maps bijectively onto $C_c^\infty((-1, 1))$. By (8) and Lemma \ref{lem:core}(1), the maximal dimension of negative subspaces of $\mathcal{Q}_b - k^2\|\cdot\|_{L^2(-1, 1)}^2$ on $C_c^\infty((-1, 1))$ equals that on $\mathcal{D}_b$. By Lemma \ref{lem:core}(2), the nonnegative self-adjoint operator $Q_b$ associated with $\mathcal{Q}_b$ on $\mathcal{D}_b$ has compact resolvent in $L^2(-1, 1)$, so its eigenvalues satisfy $0 = q_0(b) \le q_1(b) \le q_2(b) \le \dots \to \infty$ (with $q_0 = 0$ attained by the constant $u_0 \equiv 1$), and $N(k) = \#\{n \ge 0 : q_n(b) < k^2\}$.

Because $p(-t) = p(t)$ is even, $\mathcal{D}_b = \mathcal{D}_b^{\mathrm{even}} \oplus \mathcal{D}_b^{\mathrm{odd}}$ decomposes orthogonally in both $\mathcal{Q}_b$ and $L^2(-1, 1)$. Restricting to $(0, 1)$, even modes correspond to $\mathcal{D}_b(0, 1)$ (natural Neumann boundary condition $u'(0) = 0$) and odd modes to $\mathcal{D}_{b,0}(0, 1) := \{u \in \mathcal{D}_b(0, 1) : u(0) = 0\}$ (Dirichlet condition $u(0) = 0$). Near $t = 1$, $p(t) = 2(1 + b^2)(1 - t) + O((1 - t)^2)$, so the ODE $-(p u')' = q u$ has a regular singular point at $t = 1$ with Frobenius indicial equation $r^2 = 0$. The two linearly independent solutions near $t = 1$ are an analytic solution $u_1(t) = 1 - \frac{q}{2(1+b^2)}(1 - t) + O((1 - t)^2)$ and a logarithmically singular solution $u_2(t) = u_1(t)\log(1 - t) + O(1 - t)$. Since $u_2$ has $\int_{1-\varepsilon}^1 (1 - t)|u_2'(t)|^2\,dt = \infty$, every eigenfunction in $\mathcal{D}_b(0, 1)$ must be a scalar multiple of $u_1$ near $t = 1$, and because $p(t) > 0$ on $[0, 1)$, $u_1$ extends uniquely to $[0, 1]$. Thus every eigenvalue on $\mathcal{D}_b(0, 1)$ and on $\mathcal{D}_{b,0}(0, 1)$ is simple.

By Courant-Fischer min-max on the codimension-1 subspace $\mathcal{D}_{b,0}(0, 1) \subset \mathcal{D}_b(0, 1)$, the ordered even eigenvalues $\{q_j^{\mathrm{even}}\}_{j \ge 0}$ and odd eigenvalues $\{q_j^{\mathrm{odd}}\}_{j \ge 0}$ interlace weakly: $0 = q_0^{\mathrm{even}} \le q_0^{\mathrm{odd}} \le q_1^{\mathrm{even}} \le q_1^{\mathrm{odd}} \le \dots$. If equality held at any step, the common eigenvalue $q$ would share the unique bounded Frobenius branch $u_1$, forcing $u_1(0) = 0$ and $u_1'(0) = 0$; since $p(0) = b^2 > 0$, standard ODE uniqueness at $t = 0$ would force $u_1 \equiv 0$, a contradiction. Hence all inequalities are strict, giving $q_{2j} = q_j^{\mathrm{even}}$ and $q_{2j+1} = q_j^{\mathrm{odd}}$ for all $j \ge 0$.

Finally, if $k^2 = q_n(b)$ were an $L^2(\mathbb{R})$ eigenvalue of $H_k$ with eigenfunction $\eta \in H^1(\mathbb{R}) \setminus \{0\}$, then $u(t) = \eta(\mathrm{arctanh}\, t)$ would satisfy $\int_{-1}^1 |u(t)|^2 (1 - t^2)^{-1}\,dt < \infty$ and $-(p u')' = q_n u$ on $(-1, 1)$. By the Frobenius structure at $t = \pm 1$, any nonzero solution $u \in \mathcal{D}_b$ satisfies $u(\pm 1) \ne 0$ (as $u_1(1) = 1$ and symmetrically at $-1$), contradicting $\int_{-1}^1 |u(t)|^2(1 - t^2)^{-1}\,dt < \infty$. Conversely, composing any nonzero eigenfunction $u$ of (4) at $q = q_n(b)$ with $t = \tanh x$ yields a bounded solution $\eta(x) = u(\tanh x)$ of $-(h\eta')' + k^2 h\eta = k^2\eta$ tending to $u(\pm 1) \ne 0$ as $x \to \pm\infty$, so $\int_{-R}^R |\eta(x)|^2\,dx$ grows linearly as $R \to \infty$ (equivalently, $\int_{-1+\varepsilon}^{1-\varepsilon} |u(t)|^2(1 - t^2)^{-1}\,dt$ diverges logarithmically as $\varepsilon \to 0^+$), including the constant $\eta \equiv 1$ when $k = q_0 = 0$. Thus $k^2 = q_n(b)$ is a threshold resonance rather than an $L^2(\mathbb{R})$ eigenvalue of $H_k$. $\square$

# First cutoff scale $q_1(b) \sim 2b/\pi$ {#sec.first}

We prove Theorem \ref{thm:first_cutoff} directly on $(0, 1)$ in the odd space $\mathcal{D}_{b,0}(0, 1)$.

*Proof of Theorem \ref{thm:first_cutoff}.* Take any $u \in \mathcal{D}_{b,0}(0, 1) \setminus \{0\}$, so $u(0) = 0$ and $E[u] := \int_0^1 p(y)|u'(y)|^2\,dy > 0$. For every $t \in (0, 1)$, writing $u(t) = \int_0^t u'(y)\,dy$ and applying Cauchy-Schwarz yields
$$|u(t)|^2 \le \left(\int_0^t \frac{dy}{p(y)}\right)\left(\int_0^t p(y)|u'(y)|^2\,dy\right) \le E[u]\int_0^t \frac{dy}{p(y)}.$$
Integrating over $t \in (0, 1)$ and exchanging the order of integration by Tonelli's theorem gives
$$\int_0^1 |u(t)|^2\,dt \le E[u]\int_0^1 \frac{1 - y}{p(y)}\,dy = E[u]\int_0^1 \frac{dy}{(1 + y)(y^2 + b^2)} =: E[u]\,I_{\mathrm{CS}}(b),$$
since $\frac{1-y}{p(y)} = \frac{1-y}{(1-y)(1+y)(y^2+b^2)} = \frac{1}{(1+y)(y^2+b^2)}$. Minimizing the Rayleigh quotient over $u \in \mathcal{D}_{b,0}(0, 1) \setminus \{0\}$ gives the left inequality in (5): $q_1(b) \ge I_{\mathrm{CS}}(b)^{-1}$. Moreover, since $(1 + y)^{-1} < 1$ on $(0, 1]$,
$$I_{\mathrm{CS}}(b) < \int_0^1 \frac{dy}{y^2 + b^2} = \frac{1}{b}\arctan\left(\frac{1}{b}\right) < \frac{\pi}{2b},$$
which proves $q_1(b) > 2b/\pi$ for every $b > 0$.

For the right inequality in (5), test the variational quotient with $u(t) = \arctan(t/b) \in C^\infty([0, 1]) \cap \mathcal{D}_{b,0}(0, 1)$, for which $u'(t) = b/(t^2 + b^2)$ and $p(t)u'(t)^2 = b^2(1 - t^2)/(t^2 + b^2)$. Thus
$$q_1(b) \le \frac{b^2 \int_0^1 \frac{1 - y^2}{y^2 + b^2}\,dy}{\int_0^1 \arctan^2(y/b)\,dy}.$$
As $b \to 0^+$, the numerator is bounded above by $b^2 \int_0^1 (y^2 + b^2)^{-1}\,dy = b\arctan(1/b) < \pi b/2$, while $\frac{\pi}{2} - \arctan(y/b) = \arctan(b/y) \le \min(\pi/2, b/y)$ implies
$$\int_0^1 \arctan^2(y/b)\,dy \ge \frac{\pi^2}{4} - \pi \int_0^1 \left(\frac{\pi}{2} - \arctan\frac{y}{b}\right) dy \ge \frac{\pi^2}{4} - \pi b\left(\frac{\pi}{2} + \log\frac{1}{b}\right) \to \frac{\pi^2}{4}.$$
Combining both bounds yields $\frac{2b}{\pi} < q_1(b) \le \frac{2b}{\pi}(1 + O(b\log(1/b)))$, so $\lim_{b \to 0^+} q_1(b)/b = 2/\pi$. $\square$

# Dual operator, universal spectral gap, and paired lower bound {#sec.dual}

## Dual formulation and logarithmic coordinates {#sec.dual_form}

To study the positive even eigenvalues $q_{2j}(b)$ ($j \ge 1$), we transform the problem on $(0, 1)$ by introducing the flux variable $F := p u'$.

```{=latex}
\begin{lemma}[Dual operator isomorphism]\label{lem:dual}
For every $b > 0$, the quadratic form $\int_0^1 |F'(t)|^2\,dt$ on $H^1_0(0, 1)$ defines a compactly embedded weighted eigenvalue problem
\[-F''(t) = \frac{q}{p(t)} F(t), \qquad F \in H^1_0(0, 1), \tag{9}\]
whose simple eigenvalues $0 < \tilde{q}_1(b) < \tilde{q}_2(b) < \dots$ coincide identically with the positive even cutoff levels: $\tilde{q}_j(b) = q_{2j}(b)$ for all $j \ge 1$.
\end{lemma}
```

<!-- statement
id: lem.dual
label: PROVED
-->

*Proof of Lemma \ref{lem:dual}.* For $F \in H^1_0(0, 1)$ and $t \in (1/2, 1)$, $|F(t)|^2 \le (1 - t)\int_t^1 |F'(s)|^2\,ds$, so $(1 - t)^{-1}|F(t)|^2$ is integrable and $H^1_0(0, 1)$ embeds compactly into $L^2((0, 1); dt/p(t))$ by the same Rellich-tail argument as in Lemma \ref{lem:core}(2). If $u \in \mathcal{D}_b(0, 1)$ is an even eigenfunction with eigenvalue $q = q_{2j}(b) > 0$, then $u$ is smooth on $[0, 1]$ with $u'(0) = 0$ and $p(1) = 0$, so $F := p u' \in H^1_0(0, 1) \setminus \{0\}$ with $F' = -q u$, hence $-F'' = q u' = q F/p$. Conversely, if $F \in H^1_0(0, 1) \setminus \{0\}$ solves (9) with eigenvalue $q > 0$, set $u := -F'/q \in L^2(0, 1)$. Then $u' = -F''/q = F/p$ in $L^2_{\mathrm{loc}}[0, 1)$, so $p u' = F$, $u'(0) = F(0)/b^2 = 0$, and $\int_0^1 p |u'|^2\,dt = \int_0^1 |F|^2/p\,dt < \infty$, whence $u \in \mathcal{D}_b(0, 1)$ satisfies $-(p u')' = q u$ and $\int_0^1 u\,dt = -(F(1) - F(0))/q = 0$ (orthogonal to $u_0 \equiv 1$). Thus $F \leftrightarrow u$ is a bijection between eigenspaces of (9) and positive even eigenspaces of (4), proving $\tilde{q}_j(b) = q_{2j}(b)$ for all $j \ge 1$. $\square$

Next, working with real-valued functions in (10) and below, set $t = e^{-s}$ for $s \in (0, \infty)$ and $F(t) = e^{-s/2} v(s)$ for $F \in C_c^\infty((0, 1))$ (a dense core of $H^1_0(0, 1)$). Using $dt = -e^{-s}\,ds$ with reversed limits ($|dt| = e^{-s}\,ds$), $F'(t) = e^{s/2}(\frac{1}{2}v(s) - v'(s))$, and $p(e^{-s}) = e^{-2s}(1 - e^{-2s})(1 + e^{2(s-L)})$ (where $b^2 = e^{-2L}$ holds for every $b > 0$, regardless of the sign of $L = \log(1/b)$), integrating the cross term $\int_0^\infty v v'\,ds = 0$ expresses $A[v] := \int_0^1 F'(t)^2\,dt$ and $B[v] := \int_0^1 F(t)^2 p(t)^{-1}\,dt$ as
$$A[v] = \int_0^\infty \left(v'(s)^2 + \frac{1}{4}v(s)^2\right) ds, \qquad B[v] = \int_0^\infty w(s) v(s)^2\,ds, \tag{10}$$
where
$$w(s) := \frac{1}{(1 - e^{-2s})(1 + e^{2(s-L)})} = W(s) + \frac{W(s)}{e^{2s} - 1}, \qquad W(s) := \frac{1}{1 + e^{2(s-L)}}. \tag{11}$$
Let $\mathcal{H}_A := \{v \in H^1_{\mathrm{loc}}(0, \infty) : v(0) = 0,\, A[v] < \infty\}$ denote the closure of $C_c^\infty((0, \infty))$ under $A^{1/2}$ (isometric to $H^1_0(0, 1)$).

## Hardy absorption and proof of Theorem \ref{thm:gap} {#sec.gap_proof}

The singular factor $(e^{2s} - 1)^{-1} \sim (2s)^{-1}$ at $s = 0$ in $w(s)$ is completely absorbed by the kinetic energy $v'^2$ for every $q \le 1/2$ and every $b > 0$.

```{=latex}
\begin{lemma}[Logarithmic-coordinate lower bound]\label{lem:absorption}
For every $b > 0$, every $q \in (0, 1/2]$, and every $v \in \mathcal{H}_A$,
\[P_q[v] := A[v] - q B[v] \ge \int_0^\infty \left(a(s)v'(s)^2 + \left(\frac{1}{4} - q W(s)\right) v(s)^2\right) ds, \tag{12}\]
where $a(s) := 1 - \frac{1}{4}e^{-s} \in [3/4, 1)$.
\end{lemma}
```

<!-- statement
id: lem.absorption
label: PROVED
-->

*Proof.* By density of $C_c^\infty((0, \infty))$ in $\mathcal{H}_A$ (and continuity of $A, B$ in $H^1_0(0, 1)$), it suffices to prove (12) for $v \in C_c^\infty((0, \infty))$ supported in $(0, T]$ for some $T > 0$. Define $G(s) := \int_0^s v'(r)^2\,dr$, so $G(0) = 0$, $G'(s) = v'(s)^2 \ge 0$, and $G(s) \ge 0$ on $[0, T]$. By Cauchy-Schwarz, $v(s)^2 = (\int_0^s v'(r)\,dr)^2 \le s G(s)$. Since $2s \le e^s - e^{-s} = 2\sinh s$ for all $s \ge 0$, we have $s/(e^{2s} - 1) \le \frac{1}{2}e^{-s}$, while $W(s) < 1$ for all $s \ge 0$ and $L \in \mathbb{R}$. Because $q \le 1/2$,
$$q \int_0^T \frac{W(s)}{e^{2s} - 1} v(s)^2\,ds \le \frac{1}{2}\int_0^T \frac{s}{e^{2s} - 1} G(s)\,ds \le \int_0^T \frac{1}{4} e^{-s} G(s)\,ds.$$
Integrating by parts on $[0, T]$ (formalized in Lean 4 as `ridge_absorption`),
$$\int_0^T \frac{1}{4} e^{-s} G(s)\,ds = -\frac{1}{4} e^{-T} G(T) + \int_0^T \frac{1}{4} e^{-s} v'(s)^2\,ds \le \int_0^\infty \frac{1}{4} e^{-s} v'(s)^2\,ds.$$
Combining this estimate with (10) and (11) proves (12). $\square$

*Proof of Theorem \ref{thm:gap}.* Fix any $b > 0$ and let $v_2 \in \mathcal{H}_A \setminus \{0\}$ correspond to the first dual eigenfunction of (9), so $A[v_2] - q_2(b) B[v_2] = 0$. Suppose for contradiction that $q_2(b) \le 1/4$. Then $q_2(b) \in (0, 1/2]$, so Lemma \ref{lem:absorption} applies at $q = q_2(b)$:
$$0 = A[v_2] - q_2(b) B[v_2] \ge \int_0^\infty \left(\frac{3}{4} v_2'(s)^2 + \frac{1}{4}(1 - W(s)) v_2(s)^2\right) ds > 0,$$
since $W(s) < 1$ everywhere on $(0, \infty)$ and $v_2 \not\equiv 0$. This contradiction proves $q_2(b) > 1/4$ for every $b > 0$. $\square$

## Finite-$b$ lower bound for $q_{2j}(b)$ {#sec.even_lower}

We now prove inequality (7) of Theorem \ref{thm:paired} by combining Lemma \ref{lem:absorption} with tail square completion, coordinate stretching, linear extension, and abstract negative-index transfer.

*Proof of (7) in Theorem \ref{thm:paired}.* Assume $L = \log(1/b) > 0$ and $j \ge 1$ satisfies $\frac{j\pi}{L+6} \le \frac{1}{2}$. Put $q_0^* := \frac{1}{4} + (\frac{j\pi}{L+6})^2 \le \frac{1}{2}$, fix any $q \in (1/4, q_0^*)$, and set $d := q - 1/4 \in (0, (j\pi/(L+6))^2) \subset (0, 1/4]$. Split $[0, \infty)$ at $T := L + 1 > 0$.

1. *Tail estimate on $[T, \infty)$.* For $s \ge T = L + 1$, we have $e^{2(s-L)} \ge e^2 > 7$, so $W(s) = (1 + e^{2(s-L)})^{-1} < 1/4$. Since $q \le 1/2$ and $a(s) \ge 3/4 > 1/2$, Lemma \ref{lem:absorption} gives on $[T, \infty)$, for any $v \in C_c^\infty((0, \infty))$,
   $$\int_T^\infty \left(a(s)v'(s)^2 + \left(\frac{1}{4} - q W(s)\right)v(s)^2\right) ds \ge \int_T^\infty \left(\frac{1}{2} v'(s)^2 + \frac{1}{8} v(s)^2\right) ds.$$
   By the pointwise square-completion inequality $-\frac{v' v}{2} \le \frac{v'^2}{2} + \frac{v^2}{8}$ (formalized in Lean 4 as `ridge_tail_square`),
   $$\int_T^\infty \left(\frac{1}{2} v'(s)^2 + \frac{1}{8} v(s)^2\right) ds \ge -\frac{1}{2}\int_T^\infty v(s)v'(s)\,ds = \frac{1}{4} v(T)^2.$$
2. *Coordinate stretch on $[0, T]$.* Define $z(s) := \int_0^s \frac{dr}{a(r)}$ for $s \in [0, T]$ and $Z_T := z(T)$. Because $e^{-r} \in (0, 1]$ for $r \ge 0$, the bound $(1 - z/4)^{-1} - 1 \le z/3$ (formalized in Lean 4 as `ridge_stretch`) gives
   $$Z_T = T + \int_0^T \left(\frac{1}{a(r)} - 1\right) dr \le L + 1 + \frac{1}{3}\int_0^\infty e^{-r}\,dr = L + \frac{4}{3}.$$
   Writing $\tilde{v}(z(s)) := v(s)$ on $[0, Z_T]$, since $W(s) < 1$ implies $\frac{1}{4} - q W(s) > -d$ and $a(s) \le 1$, we obtain
   $$\int_0^T \left(a(s)v'(s)^2 + \left(\frac{1}{4} - q W(s)\right)v(s)^2\right) ds \ge \int_0^{Z_T} \big(\tilde{v}'(z)^2 - d\,\tilde{v}(z)^2\big)\,dz.$$
3. *Linear descent and index transfer.* Extend $\tilde{v}$ to $[0, L + 6]$ by linear descent $\tilde{v}(z) := v(T)(1 - (z - Z_T)/4)$ on $[Z_T, Z_T + 4]$ and $\tilde{v}(z) := 0$ on $[Z_T + 4, L + 6]$ (valid since $Z_T + 4 \le L + \frac{16}{3} < L + 6$). On $[Z_T, Z_T + 4]$, $\int_{Z_T}^{Z_T+4} \tilde{v}'(z)^2\,dz = \frac{1}{4}v(T)^2$ and $-d \int_{Z_T}^{Z_T+4} \tilde{v}(z)^2\,dz \le 0$. Combining steps 1 through 3 yields a bounded linear map $T_{\mathrm{lin}} : \mathcal{H}_A \to H^1_0(0, L + 6)$, $v \mapsto \tilde{v}$, satisfying
   $$Q_{\mathrm{Dir}}[T_{\mathrm{lin}} v] := \int_0^{L+6} \big(\tilde{v}'(z)^2 - d\,\tilde{v}(z)^2\big)\,dz \le P_q[v]$$
   for all $v \in C_c^\infty((0, \infty))$ and hence by continuity for all $v \in \mathcal{H}_A$.

Suppose $q_{2j}(b) = \tilde{q}_j(b) < q$. Then there exists a $j$-dimensional subspace $U \subset \mathcal{H}_A$ on which $P_q[v] < 0$ for every $v \in U \setminus \{0\}$. Applying `ridge_index_transfer` (Lean 4) with $P = P_q$, $Q = Q_{\mathrm{Dir}}$, and $T = T_{\mathrm{lin}}$, the image $T_{\mathrm{lin}}(U) \subset H^1_0(0, L + 6)$ is $j$-dimensional and satisfies $Q_{\mathrm{Dir}}[w] < 0$ on $T_{\mathrm{lin}}(U) \setminus \{0\}$. However, the Dirichlet eigenvalues of $-\frac{d^2}{dz^2}$ on $H^1_0(0, L + 6)$ are $(n\pi/(L+6))^2$ ($n \ge 1$), and $d < (j\pi/(L+6))^2$, so at most $j - 1$ Dirichlet eigenvalues lie below $d$, contradicting $\dim T_{\mathrm{lin}}(U) = j$. Hence $q_{2j}(b) \ge q$ for every $q < q_0^*$, proving $q_{2j}(b) \ge q_0^* = \frac{1}{4} + (\frac{j\pi}{L+6})^2$. $\square$

# Odd upper bound, paired asymptotics, and mode-count regimes {#sec.upper}

## Proof of (6) and Theorem \ref{thm:paired} {#sec.odd_upper}

We now bound $q_{2j+1}(b) = q_j^{\mathrm{odd}}(b)$ from above in the original half-interval odd domain $\mathcal{D}_{b,0}(0, 1)$.

*Proof of Theorem \ref{thm:paired}.* Assume $L = \log(1/b) > 5$, set $D := L - 5 > 0$, and fix $j \ge 1$. Define $r := e^{-5}$; since $L > 5$, we have $b = e^{-L} < r < 2r < 1$. We construct $j + 1$ mutually $L^2(0, 1)$-orthogonal nonzero functions $\phi_0, \phi_1, \dots, \phi_j \in \mathcal{D}_{b,0}(0, 1)$ supported in $(0, 1)$ such that $\phi_0$ has open support $(r, 1]$ disjoint from $\mathrm{supp}(\phi_n) \subset [b, r]$ ($n = 1, \dots, j$).

1. *Reserved low-mode trial $\phi_0$ on $[r, 1]$.* Set $\phi_0(t) := 0$ on $[0, r]$, $\phi_0(t) := (t - r)/r$ on $[r, 2r]$, and $\phi_0(t) := 1$ on $[2r, 1]$. On $[r, 2r]$, $\phi_0'(t) = 1/r$ and $p(t) \le t^2 + b^2 \le 4r^2 + r^2 = 5r^2$, so $\int_0^1 p(t)\phi_0'(t)^2\,dt \le r \cdot 5r^2 / r^2 = 5r$. Meanwhile $\int_0^1 \phi_0(t)^2\,dt \ge 1 - 2r$, so
   $$\frac{\int_0^1 p(t)\phi_0'(t)^2\,dt}{\int_0^1 \phi_0(t)^2\,dt} \le \frac{5 e^{-5}}{1 - 2e^{-5}} < 0.035 < \frac{1}{4}.$$
2. *Dirichlet sine modes $\phi_1, \dots, \phi_j$ on $[b, r]$.* In the coordinate $s = -\log t \in [5, L]$ (corresponding to $t = e^{-s} \in [e^{-L}, e^{-5}] = [b, r]$), write $u(t) = e^{s/2} f(s)$ with $f \in H^1_0(5, L)$ extended by zero outside $[5, L]$. Since $dt = -e^{-s}\,ds$ with reversed limits $\int_b^r g(t)\,dt = \int_5^L g(e^{-s}) e^{-s}\,ds$, $u'(t) = -e^{3s/2}(f'(s) + \frac{1}{2}f(s))$, and $p(e^{-s}) = e^{-2s}(1 - e^{-2s})(1 + e^{-2(L-s)})$, we obtain $\int_0^1 u(t)^2\,dt = \int_5^L f(s)^2\,ds$ and
   $$\int_0^1 p(t)u'(t)^2\,dt = \int_5^L (1 - e^{-2s})\big(1 + e^{-2(L-s)}\big)\left(f'(s) + \frac{1}{2}f(s)\right)^2 ds \le \int_5^L \big(1 + e^{-2(L-s)}\big)\left(f'(s) + \frac{1}{2}f(s)\right)^2 ds.$$
   For $n = 1, \dots, j$, take $\psi_n(s) := \sqrt{\frac{2}{D}}\sin\left(\frac{n\pi(s - 5)}{D}\right)$ on $[5, L]$ and let $\phi_n(t) := e^{s/2}\psi_n(s)$ for $t = e^{-s} \in [b, r]$ (and $0$ otherwise). Because $\int_0^1 \phi_m(t)\phi_n(t)\,dt = \int_5^L \psi_m(s)\psi_n(s)\,ds = \delta_{mn}$, the functions $\phi_1, \dots, \phi_j$ are orthonormal in $L^2(0, 1)$, and since $\phi_0 = 0$ on $[0, r]$, $\phi_0$ is orthogonal to $\mathrm{span}(\phi_1, \dots, \phi_j)$ in both $L^2(0, 1)$ and the quadratic form inner product $\int_0^1 p(t) u'(t) v'(t)\,dt$. Let $f = \sum_{n=1}^j c_n \psi_n$ with $\sum_{n=1}^j c_n^2 = 1$, so $\int_5^L f^2\,ds = 1$ and $\int_5^L f f'\,ds = 0$. The unweighted integral satisfies
   $$\int_5^L \left(f'(s) + \frac{1}{2}f(s)\right)^2 ds = \frac{1}{4} + \sum_{n=1}^j c_n^2 \left(\frac{n\pi}{D}\right)^2 \le \frac{1}{4} + \left(\frac{j\pi}{D}\right)^2.$$
   Put $M^2 := \frac{2\pi^2}{D^3}\sum_{n=1}^j n^2$. By `ridge_sine_bound` (Cauchy-Schwarz on $c_1, \dots, c_j$), for every $s \in [5, L]$,
   $$|f'(s)|^2 = \left(\sum_{n=1}^j c_n \sqrt{\frac{2}{D}}\frac{n\pi}{D}\cos\left(\frac{n\pi(s - 5)}{D}\right)\right)^2 \le \sum_{n=1}^j \frac{2 n^2 \pi^2}{D^3} = M^2,$$
   and hence $|f(s)| = |\int_s^L f'(r)\,dr| \le M(L - s)$. Setting $y = L - s \in [0, D]$, the weighted excess term is bounded by
   $$\int_5^L e^{-2(L-s)}\left(f'(s) + \frac{1}{2}f(s)\right)^2 ds \le M^2 \int_0^\infty e^{-2y}\left(1 + \frac{y}{2}\right)^2 dy = \frac{13}{16} M^2 = \frac{13 \pi^2 \sum_{n=1}^j n^2}{8 (L - 5)^3}.$$

Since $\phi_0$ and $\mathrm{span}(\phi_1, \dots, \phi_j)$ have disjoint open supports in $(0, 1)$, every nonzero combination $\eta = \alpha_0\phi_0 + \sum_{n=1}^j \alpha_n \phi_n$ has Rayleigh quotient bounded by the maximum of the two Rayleigh quotients on its orthogonal components, which by Step 1 and Step 2 is at most the right-hand side of (6). Because $\dim \mathrm{span}(\phi_0, \dots, \phi_j) = j + 1$, Courant-Fischer min-max yields (6), and strict parity interlacing (Theorem \ref{thm:index}) gives $q_{2j}(b) < q_{2j+1}(b)$.

Finally, for $L \ge \max(10, 2j\pi - 6)$, both (6) and (7) hold simultaneously. Applying `ridge_pair_error` (Lean 4) with $J = (j\pi)^2$ and $S = S_j = \frac{13\pi^2}{8}\sum_{n=1}^j n^2$ gives $|L^2(q - 1/4) - (j\pi)^2| \le (40(j\pi)^2 + 8 S_j)/L = O_j(L^{-1})$ for $q \in \{q_{2j}(b), q_{2j+1}(b)\}$, proving $q_{2j}(b), q_{2j+1}(b) = \frac{1}{4} + (j\pi/L)^2 + O_j(L^{-3})$. $\square$

Figure \ref{fig:paired_collapse} illustrates the paired convergence of the first two pairs $(q_2, q_3)$ and $(q_4, q_5)$ inside the explicit finite-$b$ band of Theorem \ref{thm:paired} from $L = 8$ through $L = 128$.

![Rescaled excess $L^2(q_n - 1/4)/\pi^2$ for the first pair $j = 1$ (left, scaled $(q_2, q_3)$ approaching $1$) and second pair $j = 2$ (right, scaled $(q_4, q_5)$ approaching $4$), with the underlying eigenvalues $q_{2j}, q_{2j+1} \to 1/4$, across $L \in [8, 128]$, compared with the explicit finite-$b$ lower and upper bounds of Theorem \ref{thm:paired}.\label{fig:paired_collapse}](figures/fig2_paired_collapse.png){width=98%}

<!-- audio-description
Figure 2 has two side-by-side logarithmic-horizontal-axis plots for L from 8 to 128. Panel (a) shows j = 1: the blue solid curve for scaled q_2 rises from 0.700 at L = 8 to 0.974 at L = 128, and the green dashed curve for scaled q_3 falls from 1.294 at L = 8 to 1.023 at L = 128 (both underlying eigenvalues tending to 1/4), remaining strictly inside the shaded gray band between the dotted lower bound (L/(L+6))^2 and dashed upper bound while converging onto the dash-dotted line at height 1. Panel (b) shows j = 2: purple scaled q_4 rises from 2.941 to 3.895 and red scaled q_5 rises from 4.487 at L = 8 to 4.593 at L = 12 before falling to 4.090 at L = 128 inside the theorem band (with the lower bound drawn on its valid range L >= 4 pi - 6), converging onto the dash-dotted line at height 4.
-->

These finite-$b$ two-sided enclosures directly govern how many eigenvalues fall below a given threshold $k^2$ as $b \to 0^+$.

## Proof of Theorem \ref{thm:regimes} {#sec.regimes_proof}

*Proof of Theorem \ref{thm:regimes}.* (1) Fix $0 < k \le 1/2$. Since $q_0(b) = 0 < k^2$ and $q_1(b) \sim 2b/\pi \to 0^+$ by Theorem \ref{thm:first_cutoff}, we have $q_1(b) < k^2$ for all sufficiently small $b > 0$. By Theorem \ref{thm:gap}, $q_2(b) > 1/4 \ge k^2$ for every $b > 0$. Since $q_n(b) \ge q_2(b)$ for all $n \ge 2$, Theorem \ref{thm:index} yields $N(k) = \#\{0, 1\} = 2$ for all sufficiently small $b > 0$.

(2) Fix $k > 1/2$ and any integer $m \ge 1$. By Theorem \ref{thm:paired}, $\lim_{b \to 0^+} q_{2m+1}(b) = 1/4 < k^2$, so $q_{2m+1}(b) < k^2$ for all sufficiently small $b > 0$, giving $N(k) \ge 2m + 2$. Since $m$ is arbitrary, $N(k) \to \infty$ as $b \to 0^+$.

(3) Put $k^2 = \frac{1}{4} + \frac{C}{L^2}$ with $C > 0$ and $m := \lfloor \sqrt{C}/\pi \rfloor$, so $m\pi < \sqrt{C} < (m + 1)\pi$. By Theorem \ref{thm:paired}, for fixed $m \ge 0$, as $L \to \infty$: if $m \ge 1$, then $L^2(q_{2m+1}(b) - 1/4) \to (m\pi)^2 < C$, so $q_{2m+1}(b) < k^2$ for large $L$ (while for $m = 0$, $q_1(b) \sim 2b/\pi < 1/4 < k^2$). Simultaneously, $L^2(q_{2m+2}(b) - 1/4) \to ((m+1)\pi)^2 > C$, so $q_{2m+2}(b) > k^2$ for large $L$. By Theorem \ref{thm:index}, $N(k) = 2m + 2 = 2 + 2\lfloor \sqrt{C}/\pi \rfloor$ for all sufficiently small $b > 0$. $\square$

Figure \ref{fig:regimes} verifies the index equivalence $N(k) = \#\{n \ge 0 : q_n < k^2\}$ against direct finite-volume discretization of the physical $x$-ODE (1) and maps the resulting trapped-mode count regimes in the $(L, k^2)$ plane.

![Left (a): Truncated-domain physical $x$-ODE trapped-mode count $N_{\mathrm{phys}}(k)$ on $[-L_x, L_x]$ ($L_x = 250$ with $2000$ nodes at $k = 0.1$, and $L_x = 45$ with $1600$ nodes at $k \in \{0.3, 0.5, 0.8, 1.15, 1.3, 2.0\}$, for both $b = 0.05$ and $b = 0.20$) matched across all 14 sampled test points against the cutoff count $N_q(k) = \#\{n \ge 0 : q_n < k^2\}$. Right (b): Trapped-mode regime boundaries in the $(L, k^2)$ plane showing $q_1(b) \approx \frac{2}{\pi}e^{-L}$, the universal gap ceiling $k^2 = 1/4$, and the first three paired logarithmic bands $j = 1, 2, 3$ (lower bounds drawn where $L \ge 2j\pi - 6$).\label{fig:regimes}](figures/fig3_mode_regimes.png){width=98%}

<!-- audio-description
Figure 3 has two side-by-side panels. Panel (a) plots sampled trapped-mode counts N(k) connected by straight line segments across the seven test wavenumbers k in {0.1, 0.3, 0.5, 0.8, 1.15, 1.3, 2.0}: for b = 0.05 (red circles, counts 1, 2, 2, 2, 3, 4, 6) and b = 0.20 (blue dashed squares, counts 1, 1, 2, 2, 2, 3, 4), every truncated-domain physical x-ODE count N_phys(k) coincides with the cutoff count N_q(k) marked by black crosses and plus signs, including single-mode jumps between samples and N = 2 at k = 0.5. Panel (b) plots squared wavenumber k^2 against L from 6 to 40: the red curve q_1 hugs the horizontal axis, the horizontal dash-dotted line at k^2 = 1/4 encloses the N(k) = 2 plateau on q_1 < k^2 <= 1/4 above N(k) = 1 (0 < k^2 <= q_1), and shaded blue, green, and purple bands for pairs j = 1, 2, 3 descend along 1/4 + (j*pi/L)^2 toward 1/4.
-->

In all 14 tested $(b, k)$ cases, the truncated-domain physical line-problem count and the compact cutoff count agree without exception.

# Formal verification and numerical checks {#sec.checks}

## Lean 4 formalization {#sec.lean}

The directory `lean/` contains a standalone Lean 4 project (`leanprover/lean4:v4.36.0`, Mathlib `v4.36.0`) whose proof module `SubmergedRidge.Basic` compiles cleanly (`lake build`, `lake env lean AxiomsCheck.lean`, and `lake env leanchecker SubmergedRidge.Basic`) with zero `sorry`, zero `native_decide`, and standard axioms `propext`, `Classical.choice`, and `Quot.sound` only, together with the separate 49-line statement-audit file `lean/Challenge.lean` (whose intentional `sorry` proof bodies mirror only the theorem types for `lean-challenge-check`). Table \ref{tab:lean} summarizes the six formalized theorems in `SubmergedRidge.Basic`.

| Theorem | Mathematical role in paper | Axioms |
|:--|:--|:--|
| `ridge_tail_square` | Tail square completion on $[T, \infty)$ in Theorem \ref{thm:paired} (7) | Standard only |
| `ridge_stretch` | Coordinate-stretch excess $(1-z/4)^{-1}-1 \le z/3$ in (7) | Standard only |
| `ridge_sine_bound` | Normalized Dirichlet sine coefficient bound in (6) | Standard only |
| `ridge_index_transfer` | Negative-index subspace injection for $T_{\mathrm{lin}}$ in (7) | Standard only |
| `ridge_pair_error` | Explicit $O(L^{-1})$ scaled pair error for $L \ge 10$ | Standard only |
| `ridge_absorption` | Exponentially weighted Hardy integration by parts in Lemma \ref{lem:absorption} | Standard only |

: Formalized theorems in `lean/SubmergedRidge/Basic.lean` (0 `sorry`) with types mirrored in `lean/Challenge.lean`. All six pass `leanchecker SubmergedRidge.Basic` and `lean-challenge-check` with standard axioms (`propext`, `Classical.choice`, `Quot.sound`) only.\label{tab:lean}

The Sturm-Liouville form-core equivalence, compact embedding, Frobenius uniqueness, dual operator bijection, and Courant-Fischer min-max justifications are proved analytically in Sections \ref{sec.equivalence} through \ref{sec.upper}.

## Zero-libm C99 interval certifier and high-precision checks {#sec.numerics}

To cross-check the analytic estimates independently of floating-point rounding in Python, `code/ridge_cert.c` implements a self-contained binary64 interval certifier using pure IEEE-754 arithmetic widened outward by 1 ULP via `uint64_t` bit manipulation, with zero `<math.h>` or `libm.so.6` links (`libm_linked=0`), zero FMA instructions (`FMA=0`), and byte-identical output across `-O0`, `-O2`, and `-O2 -fsanitize=undefined,address` on both GCC 15.2.0 and GCC 13.3.0 (`code/verify_c99.sh`). Its `--selftest` suite verifies that the unsabotaged certificate passes while four adversarial mutants (tightening `ridge_stretch` to `3.01`, `ridge_pair_error` to `25.0`, the Cauchy-Schwarz scale to `2.5`, and the reserved trial cap to `0.03`) all fail. Independently, `code/check_ridge.py` computes the eigenvalues and brackets in Table \ref{tab:numerics} via 40-digit working-precision `mpmath` shooting and binary64 cancellation-free finite-volume discretization.

| $L = \log(1/b)$ | $q_1^{\mathrm{lb}}/b$ | $q_1(b)/b$ (shooting) | $q_1^{\mathrm{ub}}/b$ | $L^2(q_2 - 1/4)/\pi^2$ | $L^2(q_3 - 1/4)/\pi^2$ |
|:---:|---:|---:|---:|---:|---:|
| $2$ | $0.80935166$ | $0.89989352$ | $0.90469533$ | $0.3894^*$ | $0.8955^*$ |
| $4$ | $0.67050543$ | $0.68982667$ | $0.69153606$ | $0.5533^*$ | $1.2348^*$ |
| $8$ | $0.63775123$ | $0.63856350$ | $0.63861380$ | $0.7002$ | $1.2940$ |
| $12$ | $0.63665042$ | $0.63667513$ | $0.63667609$ | $0.7746$ | $1.2319$ |
| $16$ | $0.63662052$ | $0.63662115$ | $0.63662117$ | $0.8199$ | $1.1819$ |
| $32$ | n/a | n/a | n/a | $0.9010$ | $1.0922$ |
| $64$ | n/a | n/a | n/a | $0.9484$ | $1.0455$ |
| $128$ | n/a | n/a | n/a | $0.9741$ | $1.0230$ |

: Working-precision 40-digit `mpmath` shooting for $q_1(b)/b$ (converging to $2/\pi \approx 0.63661977$) and cancellation-free finite-volume eigenvalues on a grid of $M = \max(2400, 120 L)$ cells for the scaled first pair $L^2(q_2 - 1/4)/\pi^2$ and $L^2(q_3 - 1/4)/\pi^2$ (converging to $1$, while the eigenvalues $q_2, q_3$ converge to $1/4$). Asterisks mark $L \le 5$, outside the hypothesis $L > 5$ of Theorem \ref{thm:paired}; at $L = 16$ ($M = 2400$), finite-volume vs. 40-digit working-precision shooting differs by $\approx 2.50 \times 10^{-7}$ for $q_2$ and $\approx 2.47 \times 10^{-7}$ for $q_3$, and at $L = 128$, mesh doubling from $M = 15360$ to $M = 30720$ shifts the scaled ratio by $\approx 4.55 \times 10^{-4}$ ($< 4.56 \times 10^{-4}$).\label{tab:numerics}

In addition, `code/check_ridge.py` verifies all seven symbolic algebraic and integral identities in SymPy with zero residual, checks $q_2(b) > 1/4$ across $b \in \{0.1, 0.3, 0.7, 1.0, 2.0, 5.0\}$, and confirms exact index agreement $N_{\mathrm{phys}}(k) = \#\{n \ge 0 : q_n < k^2\}$ across all 14 $(b, k)$ test points in Figure \ref{fig:regimes}(a). These numerical checks corroborate the theorems on finite parameter sets and do not replace the analytic proofs.

# Scope and consequences {#sec.scope}

The results established here apply to the one-dimensional linear shallow-water ridge operator (1) with smooth submerged profile $h(x) = 1 - \delta\,\mathrm{sech}^2 x$ ($0 < \delta < 1$), taking the nearly exposed limit $b = \sqrt{(1-\delta)/\delta} \to 0^+$ strictly through positive depths without imposing a dry-crest boundary condition at $x = 0$. Theorem \ref{thm:gap} establishes $q_2(b) > 1/4$ across all $b > 0$; Theorem \ref{thm:paired} provides the explicit upper bound (6) for every $L > 5$ and $j \ge 1$, together with the matching lower bound (7) whenever $j\pi/(L + 6) \le 1/2$. The two-scale separation ($q_1 \sim 2b/\pi$ below $q_2 > 1/4$, and logarithmic pairing above $1/4$) implies that a nearly exposed ridge always supports at least two trapped modes for fixed $k \in (0, 1/2]$ and undergoes a transition to unboundedly many trapped modes as soon as $k > 1/2$.

Nonlinear shallow-water dynamics, full three-dimensional water-wave dispersion (finite-depth dispersion beyond the long-wave shallow-water equation (1)), non-symmetric or multi-crest bathymetries, and dry-crest ($b = 0$) boundary formulations lie outside the scope of this paper.

# Concluding remarks {#sec.concluding}

The singular collapse of a smooth submerged $\mathrm{sech}^2$ ridge toward exposure produces two distinct wavenumber cutoff mechanisms governed by the dual $F = p u'$ representation and its limiting inverse-square crest behavior at $q = 1/4$. The first odd mode decouples at scale $O(b)$ while all higher modes remain bounded strictly above $1/4$ and condense in even-odd pairs at scale $O((\log(1/b))^{-2})$, providing explicit finite-depth bounds and exact mode-count asymptotics across the three limiting wavenumber regimes of Theorem \ref{thm:regimes} (fixed $0 < k \le 1/2$, fixed $k > 1/2$, and critical windows $k^2 = 1/4 + C/L^2$ with $\sqrt{C}/\pi \notin \mathbb{Z}$).

# Code and data {#sec.code}

This archive contains the Lean 4 project in `lean/`, the zero-libm C99 interval certifier, Python verification scripts, and figure generator in `code/`, archived verification logs in `results/`, the figures in `figures/`, and an introduction for non-specialists in `intro/`. The code and data are archived at https://github.com/mik-tf/submerged-ridge-two-cutoff-scales (DOI: 10.5281/zenodo.25822543).

# Acknowledgements {#sec.ack .unnumbered}

We are grateful to Richard Paul Shaw and Wayne Neu, whose study of long-wave trapping by oceanic ridges in *Long-Wave Trapping by Oceanic Ridges* [SN81], is the starting point of the shallow-water ridge model studied here.

# Use of AI {#sec.ai .unnumbered}

Gemini (Google), ChatGPT (OpenAI), Grok (xAI) and Qwen (Alibaba) were used in December 2026, under the author's direction, for exploratory computation, derivations, code, checks, literature search and drafting.

# References {#sec.refs .unnumbered}

- **[BST22]** J. Behrndt, P. Schmitz, G. Teschl, C. Trunk, *Relative oscillation theory and essential spectra of Sturm-Liouville operators*, arXiv:2203.08938 (2022).
- **[KJ20]** G. Kaoullas, E. R. Johnson, *Trapped continental shelf waves with a free surface*, J. Fluid Mech. **903** (2020), A36, doi:10.1017/jfm.2020.656.
- **[SN81]** R. P. Shaw, W. Neu, *Long-Wave Trapping by Oceanic Ridges*, J. Phys. Oceanogr. **11** (1981), no. 10, 1334-1344, doi:10.1175/1520-0485(1981)011<1334:LWTBOR>2.0.CO;2.
- **[WLSZ21]** G. Wang, Q. Liang, F. Shi, J. Zheng, *Analytical and numerical investigation of trapped ocean waves along a submerged ridge*, J. Fluid Mech. **915** (2021), A54, doi:10.1017/jfm.2020.1039.
