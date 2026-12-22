import Fisher

/- The signed coordinate is differentiable even at zero.
   For a nonnegative magnitude it gives the two-sided t tail. -/
noncomputable section
open Set Filter Topology
namespace Audit

def tCoord (x : ℝ) := x / √(x^2+9)
def tTwo (x : ℝ) := upper 1 9 (tCoord x)
def tDensity (x : ℝ) := (9/(x^2+9))^5 / (6 * mass 1 9)

theorem tSquaredF (t : ℝ) : tTwo |t| = fUpper 1 9 (t^2) := by
  simp [tTwo, fUpper, tCoord, coord, Real.sqrt_div (sq_nonneg t), Real.sqrt_sq_eq_abs]

theorem tTwoDecreases : StrictAntiOn tTwo (Ici 0) := by
  intro x hx y hy h
  have e (t : ℝ) (ht : 0 ≤ t) : tTwo t = fUpper 1 9 (t^2) := by
    simpa [abs_of_nonneg ht] using tSquaredF t
  rw [e x hx,e y hy]
  exact fUpperDecreases le_rfl (by norm_num) (sq_nonneg x) (sq_nonneg y)
    (pow_lt_pow_left₀ h hx (by decide))

theorem tCritical {p : ℝ} (hp : p ∈ Ioo (0 : ℝ) 1) :
    ∃! x, 0 ≤ x ∧ tTwo x = p := by
  obtain ⟨z, ⟨hz,ez⟩, _⟩ := fCritical (a := 1) (b := 9) le_rfl (by norm_num) hp
  have e := tSquaredF (√z)
  rw [abs_of_nonneg (Real.sqrt_nonneg _), Real.sq_sqrt hz, ez] at e
  refine ⟨√z, ⟨Real.sqrt_nonneg _,e⟩, ?_⟩
  intro y hy
  exact tTwoDecreases.injOn hy.1 (Real.sqrt_nonneg _) (hy.2.trans e.symm)

theorem tEndpoints : tTwo 0 = 1 ∧ Tendsto tTwo atTop (𝓝 0) := by
  have h := fEndpoints (a := 1) (b := 9) le_rfl (by norm_num)
  constructor
  · simpa using (tSquaredF 0).trans (by simpa using h.1)
  apply (h.2.comp (tendsto_pow_atTop (n := 2) (by decide))).congr'
  filter_upwards [eventually_ge_atTop (0 : ℝ)] with x hx
  simpa [abs_of_nonneg hx] using (tSquaredF x).symm

theorem tCoordDerivative (x : ℝ) : HasDerivAt tCoord (9 / (√(x^2+9))^3) x := by
  have h : 0 < x^2+9 := by positivity
  have hs := Real.sqrt_pos.mpr h
  have hq := Real.sq_sqrt h.le
  have d := (((hasDerivAt_id' x).pow 2).add_const 9).sqrt h.ne'
  convert (hasDerivAt_id' x).div d hs.ne' using 1
  · rfl
  norm_num
  field_simp
  nlinarith

theorem tWeight (x : ℝ) : weight 1 9 (tCoord x) = (3 / √(x^2+9))^7 := by
  have h : 0 < x^2+9 := by positivity
  have hs := Real.sqrt_pos.mpr h
  have e : 1 - tCoord x ^ 2 = (3 / √(x^2+9))^2 := by
    rw [tCoord, div_pow, div_pow, Real.sq_sqrt h.le]
    field_simp
    ring
  rw [weight,sub_self, Real.rpow_zero,one_mul,e]
  have v : 0 ≤ 3 / √(x^2+9) := by positivity
  rw [← Real.rpow_natCast_mul v]
  norm_num

theorem tDerivative (x : ℝ) : HasDerivAt tTwo (-(2*tDensity x)) x := by
  have h : 0 < x^2+9 := by positivity
  have hs := Real.sqrt_pos.mpr h
  have hm := massPositive (a := 1) (b := 9) le_rfl (by norm_num)
  convert (upperDerivative (a := 1) (b := 9) le_rfl (by norm_num) (tCoord x)).comp x
    (tCoordDerivative x) using 1
  · rfl
  rw [tWeight,tDensity]
  nth_rw 1 [← Real.sq_sqrt h.le]
  field_simp
  ring

theorem tCentral (x : ℝ) :
    (∫ y in -x..x, tDensity y) = 1 - tTwo x := by
  have c : Continuous tDensity := by
    unfold tDensity
    apply Continuous.div_const
    apply Continuous.pow
    exact Continuous.div (f := fun _ : ℝ => (9 : ℝ)) (g := fun x => x^2 + 9) continuous_const ((continuous_id'.pow 2).add continuous_const) (fun x => by positivity)
  have e := intervalIntegral.integral_comp_neg (a := 0) (b := x) tDensity
  simp only [neg_zero,tDensity,neg_sq] at e
  have g : (∫ y in (0 : ℝ)..x, tDensity y) = ∫ y in -x..0, tDensity y := e
  have d : ∀ u : ℝ, HasDerivAt (fun v => -tTwo v / 2) (tDensity u) u := by
    intro u
    convert (tDerivative u).neg.div_const 2 using 1
    ring
  rw [← intervalIntegral.integral_add_adjacent_intervals
    (c.intervalIntegrable (-x) 0) (c.intervalIntegrable 0 x), ← g,
    intervalIntegral.integral_eq_sub_of_hasDerivAt (fun y _ => d y) (c.intervalIntegrable 0 x),
    tEndpoints.1]
  ring

theorem tUnitMass :
    Tendsto (fun x : ℝ => ∫ y in -x..x, tDensity y) atTop (𝓝 1) := by
  simp_rw [tCentral]
  simpa using tEndpoints.2.const_sub 1
end Audit
