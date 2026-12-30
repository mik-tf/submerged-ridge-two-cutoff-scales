import Mathlib

open scoped BigOperators

namespace SubmergedRidge

/-- Completing the square on the semi-infinite tail:
$-xy/2 \le x^2/2 + y^2/8$ since $(x/\sqrt{2} + y/\sqrt{8})^2 \ge 0$. -/
theorem ridge_tail_square (x y : ℝ) :
    -(x * y) / 2 ≤ x ^ 2 / 2 + y ^ 2 / 8 := by
  have h : 0 ≤ (x + y / 2) ^ 2 := sq_nonneg (x + y / 2)
  linarith

/-- Coordinate-stretching excess bound:
$(1 - z/4)^{-1} - 1 \le z/3$ for $z \in [0, 1]$. -/
theorem ridge_stretch (z : ℝ) (hz : z ∈ Set.Icc (0 : ℝ) 1) :
    1 / (1 - z / 4) - 1 ≤ z / 3 := by
  rcases hz with ⟨hz0, hz1⟩
  have hpos : 0 < 1 - z / 4 := by linarith
  have hden : 3 / 4 ≤ 1 - z / 4 := by linarith
  rw [div_sub_one hpos.ne']
  rw [div_le_div_iff₀ hpos (by norm_num : (0 : ℝ) < 3)]
  nlinarith

/-- Cauchy-Schwarz bound for normalized Dirichlet sine trial coefficients. -/
theorem ridge_sine_bound (j : ℕ) (c d : Fin j → ℝ)
    (hc : ∑ i, (c i) ^ 2 = 1) :
    (∑ i, c i * d i) ^ 2 ≤ ∑ i, (d i) ^ 2 := by
  have h := Finset.sum_mul_sq_le_sq_mul_sq (Finset.univ : Finset (Fin j)) c d
  rw [hc, one_mul] at h
  exact h

/-- Abstract negative-index transfer across a linear comparison map. -/
theorem ridge_index_transfer {E F : Type*}
    [AddCommGroup E] [Module ℝ E] [AddCommGroup F] [Module ℝ F]
    (P : E → ℝ) (Q : F → ℝ) (T : E →ₗ[ℝ] F)
    (h0 : Q 0 = 0) (h : ∀ x, Q (T x) ≤ P x)
    (U : Submodule ℝ E) (hU : ∀ x ∈ U, x ≠ 0 → P x < 0) :
    (∀ x ∈ U, T x = 0 → x = 0) ∧
    (∀ y ∈ U.map T, y ≠ 0 → Q y < 0) := by
  constructor
  · intro x hx hTx
    by_contra hne
    have hPx : P x < 0 := hU x hx hne
    have hQx : Q (T x) ≤ P x := h x
    rw [hTx, h0] at hQx
    linarith
  · intro y hy hy0
    rcases Submodule.mem_map.mp hy with ⟨x, hx, rfl⟩
    have hne : x ≠ 0 := by
      intro hx0
      subst hx0
      simp at hy0
    have hPx : P x < 0 := hU x hx hne
    have hQx : Q (T x) ≤ P x := h x
    linarith

/-- Explicit finite-`L` paired cutoff error bound for `L ≥ 10`. -/
theorem ridge_pair_error (L J S q : ℝ) (hL : 10 ≤ L)
    (hJ : 0 ≤ J) (hS : 0 ≤ S)
    (lo : 1 / 4 + J / (L + 6) ^ 2 ≤ q)
    (hi : q ≤ 1 / 4 + J / (L - 5) ^ 2 + S / (L - 5) ^ 3) :
    |L ^ 2 * (q - 1 / 4) - J| ≤ (40 * J + 8 * S) / L := by
  have hLpos : 0 < L := by linarith
  have hLp6 : 0 < L + 6 := by linarith
  have hLm5 : 0 < L - 5 := by linarith
  have hLp6sq : 0 < (L + 6) ^ 2 := sq_pos_of_pos hLp6
  have hLm5sq : 0 < (L - 5) ^ 2 := sq_pos_of_pos hLm5
  have hLm5cb : 0 < (L - 5) ^ 3 := pow_pos hLm5 3
  apply abs_le.mpr
  constructor
  · have hlo1 : J / (L + 6) ^ 2 ≤ q - 1 / 4 := by linarith
    have hlo2 : L ^ 2 * (J / (L + 6) ^ 2) ≤ L ^ 2 * (q - 1 / 4) :=
      mul_le_mul_of_nonneg_left hlo1 (sq_nonneg L)
    have hlow : -((40 * J + 8 * S) / L) ≤ L ^ 2 * (J / (L + 6) ^ 2) - J := by
      rw [neg_le_sub_iff_le_add]
      have hmul : J * (L + 6) ^ 2 ≤ L ^ 2 * J + (40 * J + 8 * S) / L * (L + 6) ^ 2 := by
        have h1 : J * (12 * L + 36) ≤ (40 * J + 8 * S) / L * (L + 6) ^ 2 := by
          rw [div_mul_eq_mul_div, le_div_iff₀ hLpos]
          have hL2 : L ≤ 2 * (L - 5) := by linarith
          nlinarith [sq_nonneg L]
        nlinarith
      calc J = (J * (L + 6) ^ 2) / (L + 6) ^ 2 := by field_simp [hLp6.ne']
        _ ≤ (L ^ 2 * J + (40 * J + 8 * S) / L * (L + 6) ^ 2) / (L + 6) ^ 2 :=
            div_le_div_of_nonneg_right hmul hLp6sq.le
        _ = L ^ 2 * (J / (L + 6) ^ 2) + (40 * J + 8 * S) / L := by
            field_simp [hLp6.ne']
    linarith
  · have hhi1 : q - 1 / 4 ≤ J / (L - 5) ^ 2 + S / (L - 5) ^ 3 := by linarith
    have hhi2 : L ^ 2 * (q - 1 / 4) ≤ L ^ 2 * (J / (L - 5) ^ 2 + S / (L - 5) ^ 3) :=
      mul_le_mul_of_nonneg_left hhi1 (sq_nonneg L)
    have hup : L ^ 2 * (J / (L - 5) ^ 2 + S / (L - 5) ^ 3) - J ≤ (40 * J + 8 * S) / L := by
      have hL2 : L ≤ 2 * (L - 5) := by linarith
      have hsq : L ^ 2 ≤ 4 * (L - 5) ^ 2 := by nlinarith
      have hcb : L ^ 3 ≤ 8 * (L - 5) ^ 3 := by nlinarith
      have hJterm : L ^ 2 * (J / (L - 5) ^ 2) - J ≤ 40 * J / L := by
        have hnum : (L ^ 2 - (L - 5) ^ 2) * J * L ≤ 40 * J * (L - 5) ^ 2 := by
          have h10 : (L ^ 2 - (L - 5) ^ 2) * L ≤ 10 * L ^ 2 := by nlinarith
          have h40 : 10 * L ^ 2 ≤ 40 * (L - 5) ^ 2 := by nlinarith
          have htot : (L ^ 2 - (L - 5) ^ 2) * L ≤ 40 * (L - 5) ^ 2 := le_trans h10 h40
          nlinarith
        have hdiv : ((L ^ 2 - (L - 5) ^ 2) * J * L) / (L * (L - 5) ^ 2) ≤
            (40 * J * (L - 5) ^ 2) / (L * (L - 5) ^ 2) :=
          div_le_div_of_nonneg_right hnum (mul_pos hLpos hLm5sq).le
        have hlhs : L ^ 2 * (J / (L - 5) ^ 2) - J =
            ((L ^ 2 - (L - 5) ^ 2) * J * L) / (L * (L - 5) ^ 2) := by
          field_simp [hLpos.ne', hLm5.ne']
        have hrhs : 40 * J / L = (40 * J * (L - 5) ^ 2) / (L * (L - 5) ^ 2) := by
          field_simp [hLpos.ne', hLm5.ne']
        linarith
      have hSterm : L ^ 2 * (S / (L - 5) ^ 3) ≤ 8 * S / L := by
        have hnum : L ^ 3 * S ≤ 8 * S * (L - 5) ^ 3 := by nlinarith
        have hdiv : (L ^ 3 * S) / (L * (L - 5) ^ 3) ≤ (8 * S * (L - 5) ^ 3) / (L * (L - 5) ^ 3) :=
          div_le_div_of_nonneg_right hnum (mul_pos hLpos hLm5cb).le
        have hlhs : L ^ 2 * (S / (L - 5) ^ 3) = (L ^ 3 * S) / (L * (L - 5) ^ 3) := by
          field_simp [hLpos.ne', hLm5.ne']
        have hrhs : 8 * S / L = (8 * S * (L - 5) ^ 3) / (L * (L - 5) ^ 3) := by
          field_simp [hLpos.ne', hLm5.ne']
        linarith
      have hadd : L ^ 2 * (J / (L - 5) ^ 2 + S / (L - 5) ^ 3) - J =
          (L ^ 2 * (J / (L - 5) ^ 2) - J) + L ^ 2 * (S / (L - 5) ^ 3) := by ring
      have hsplit : (40 * J + 8 * S) / L = 40 * J / L + 8 * S / L := by ring
      linarith
    linarith

/-- Weighted exponential Hardy-absorption lemma on `[0, T]`. -/
theorem ridge_absorption (T : ℝ) (hT : 0 ≤ T)
    (G g : ℝ → ℝ) (hg : Continuous g)
    (hd : ∀ s, HasDerivAt G (g s) s) (h0 : G 0 = 0)
    (hn : ∀ s ∈ Set.Icc 0 T, 0 ≤ G s) :
    (∫ s in (0 : ℝ)..T, Real.exp (-s) * G s / 4) ≤
    (∫ s in (0 : ℝ)..T, Real.exp (-s) * g s / 4) := by
  have hG : Continuous G := continuous_iff_continuousAt.mpr fun s => (hd s).continuousAt
  have hexp : Continuous fun s : ℝ => Real.exp (-s) := Real.continuous_exp.comp continuous_neg
  have h_int1 : IntervalIntegrable (fun s => Real.exp (-s) * G s / 4) MeasureTheory.volume 0 T :=
    ((hexp.mul hG).div_const 4).intervalIntegrable 0 T
  have h_int2 : IntervalIntegrable (fun s => Real.exp (-s) * g s / 4) MeasureTheory.volume 0 T :=
    ((hexp.mul hg).div_const 4).intervalIntegrable 0 T
  have h_deriv : ∀ s ∈ Set.uIcc 0 T,
      HasDerivAt (fun t => -(Real.exp (-t) * G t / 4))
        (Real.exp (-s) * G s / 4 - Real.exp (-s) * g s / 4) s := by
    intro s _
    have hd_exp : HasDerivAt (fun t => Real.exp (-t)) (-Real.exp (-s)) s := by
      convert (hasDerivAt_neg s).exp using 1
      ring
    have hd_prod : HasDerivAt (fun t => Real.exp (-t) * G t)
        ((-Real.exp (-s)) * G s + Real.exp (-s) * g s) s := hd_exp.mul (hd s)
    have hd_div : HasDerivAt (fun t => -(Real.exp (-t) * G t / 4))
        (Real.exp (-s) * G s / 4 - Real.exp (-s) * g s / 4) s := by
      convert (hd_prod.div_const 4).neg using 1
      ring
    exact hd_div
  have h_ftc := intervalIntegral.integral_eq_sub_of_hasDerivAt h_deriv (h_int1.sub h_int2)
  have h_sub : (∫ s in (0 : ℝ)..T, Real.exp (-s) * G s / 4 - Real.exp (-s) * g s / 4) =
      (∫ s in (0 : ℝ)..T, Real.exp (-s) * G s / 4) -
      (∫ s in (0 : ℝ)..T, Real.exp (-s) * g s / 4) :=
    intervalIntegral.integral_sub h_int1 h_int2
  have h_nonpos : -(Real.exp (-T) * G T / 4) - -(Real.exp (-0) * G 0 / 4) ≤ 0 := by
    rw [h0]
    have hGT : 0 ≤ G T := hn T ⟨hT, le_rfl⟩
    have hexpT : 0 ≤ Real.exp (-T) := (Real.exp_pos (-T)).le
    nlinarith
  linarith

end SubmergedRidge
