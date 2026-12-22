import Fisher
noncomputable section
open Filter Topology Set Real
namespace Audit

def fisherDensity (a b x : ℝ) :=
  a ^ (a/2) * b ^ (b/2) * x ^ (a/2-1) /
    ((a*x+b) ^ ((a+b)/2) * (2*mass a b))

theorem sqrtExponent {z : ℝ} (hz : 0 < z) (a : ℝ) :
    (√z) ^ (a-1) / √z = z ^ (a/2-1) := by
  rw [sqrt_eq_rpow,← rpow_mul hz.le, ← rpow_sub hz]
  congr 1
  ring

theorem betaJacobian {a b x : ℝ} (ha : 0 < a) (hb : 0 < b) (hx : 0 < x) :
    (a*x/(a*x+b)) ^ (a/2-1) * (b/(a*x+b)) ^ (b/2-1) * (a*b/(a*x+b)^2) =
      a ^ (a/2) * b ^ (b/2) * x ^ (a/2-1) / (a*x+b) ^ ((a+b)/2) := by
  have hd : 0 < a*x+b := by positivity
  rw [div_rpow (mul_pos ha hx).le hd.le, div_rpow hb.le hd.le, mul_rpow ha.le hx.le,
      show (a+b)/2 = a/2+b/2 by ring, rpow_add hd, rpow_sub ha, rpow_sub hb,
      rpow_sub hd, rpow_sub hd, rpow_one, rpow_one, rpow_one]
  field_simp

variable {a b : ℝ} (ha : 1 ≤ a) (hb : 2 ≤ b)
include ha hb

theorem fisherLaw {x : ℝ} (hx : 0 < x) :
    HasDerivAt (fUpper a b) (-fisherDensity a b x) x := by
  have ha0 : 0 < a := by linarith
  have hb0 : 0 < b := by linarith
  have hd : 0 < a*x+b := by positivity
  have hz : 0 < a*x/(a*x+b) := by positivity
  have hz2 : 1 - coord a b x ^ 2 = b/(a*x+b) := by
    rw [coord,sq_sqrt hz.le]; field_simp; ring
  convert fDerivative ha hb hx using 1
  rw [weight,hz2,fisherDensity, ← div_div, ← betaJacobian ha0 hb0 hx,
    ← sqrtExponent hz, coord]
  ring


theorem fSlice {s t : ℝ} (hs : 0 < s) (hst : s ≤ t) :
    (∫ x in s..t, fisherDensity a b x) = fUpper a b s - fUpper a b t := by
  have ha0 : 0 < a := by linarith
  have hb0 : 0 < b := by linarith
  have hm := massPositive ha hb
  have h : ∀ x ∈ uIcc s t, 0 < x := by
    rw [uIcc_of_le hst]
    exact fun x hx => hs.trans_le hx.1
  have c : ContinuousOn (fisherDensity a b) (uIcc s t) := by
    have c1 : ContinuousOn (fun x : ℝ => x ^ (a/2-1)) (uIcc s t) :=
      continuous_id'.continuousOn.rpow_const (fun x hx => Or.inl (h x hx).ne')
    have c2 : Continuous (fun x : ℝ => (a*x+b) ^ ((a+b)/2)) :=
      (continuous_const.mul continuous_id' |>.add continuous_const).rpow_const
        (fun _ => Or.inr (by positivity))
    exact (continuousOn_const.mul c1).div (c2.continuousOn.mul continuousOn_const)
      (fun x hx => by have := h x hx; dsimp; positivity)
  have d : ∀ x ∈ uIcc s t, HasDerivAt (fun z => -fUpper a b z) (fisherDensity a b x) x := by
    intro x hx
    have r := (fisherLaw ha hb (h x hx)).neg
    rw [neg_neg] at r
    exact r
  rw [intervalIntegral.integral_eq_sub_of_hasDerivAt d c.intervalIntegrable]
  ring

theorem fUnitMass :
    Tendsto (fun t : ℝ => ∫ x in t⁻¹..t, fisherDensity a b x) atTop (𝓝 1) := by
  have hb0 : 0 < b := by linarith
  have c : ContinuousAt (coord a b) 0 := by
    have h : ContinuousAt (fun x => a*x) (0 : ℝ) := continuousAt_const.mul continuousAt_id
    exact (h.div (h.add continuousAt_const) (by simpa using hb0.ne')).sqrt
  have g : ContinuousAt (fUpper a b) 0 :=
    (upperDerivative ha hb (coord a b 0)).continuousAt.comp c
  have h := (g.tendsto.comp (tendsto_id.inv_tendsto_atTop)).sub (fEndpoints ha hb).2
  rw [(fEndpoints ha hb).1,sub_zero] at h
  apply h.congr'
  filter_upwards [eventually_ge_atTop (1 : ℝ)] with t ht
  exact (fSlice ha hb (inv_pos.mpr (zero_lt_one.trans_le ht))
    ((inv_le_one_of_one_le₀ ht).trans ht)).symm
end Audit
