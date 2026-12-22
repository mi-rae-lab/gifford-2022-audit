import Mathlib.MeasureTheory.Integral.IntervalIntegral.FundThmCalculus
import Mathlib.Analysis.SpecialFunctions.Pow.Deriv
import Mathlib.Analysis.SpecialFunctions.Sqrt
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Square root of a beta variate. Both reported F tests and the squared
   paired t tests fall in this parameter range, including their rounding boxes. -/
noncomputable section
open Set MeasureTheory
namespace Audit
def weight (a b u : ℝ) := u ^ (a - 1) * (1 - u ^ 2) ^ (b / 2 - 1)
def mass (a b : ℝ) := ∫ u in (0 : ℝ)..1, weight a b u
def upper (a b z : ℝ) := (∫ u in z..1, weight a b u) / mass a b

variable {a b : ℝ} (ha : 1 ≤ a) (hb : 2 ≤ b)
include ha hb

theorem weightContinuous : Continuous (weight a b) := by
  exact (continuous_id'.rpow_const (fun _ => Or.inr (sub_nonneg.mpr ha))).mul
    ((continuous_const.sub (continuous_id'.pow 2)).rpow_const (fun _ => Or.inr (by linarith)))

theorem slicePositive {u v : ℝ} (hu : 0 ≤ u) (huv : u < v) (hv : v ≤ 1) :
    0 < ∫ z in u..v, weight a b z := by
  apply intervalIntegral.integral_pos huv (weightContinuous ha hb).continuousOn
  · intro z hz
    have hz0 : 0 ≤ z := hu.trans hz.1.le
    have hz1 : z ≤ 1 := hz.2.trans hv
    exact mul_nonneg (Real.rpow_nonneg hz0 _) (Real.rpow_nonneg (by nlinarith) _)
  · refine ⟨(u+v)/2, ⟨by linarith, by linarith⟩, ?_⟩
    have lo : 0 < (u+v)/2 := by linarith
    have hi : (u+v)/2 < 1 := by linarith
    exact mul_pos (Real.rpow_pos_of_pos lo _) (Real.rpow_pos_of_pos (by nlinarith) _)

theorem massPositive : 0 < mass a b :=
  slicePositive ha hb le_rfl zero_lt_one le_rfl

theorem unitIntegral : (∫ u in (0 : ℝ)..1, weight a b u / mass a b) = 1 := by
  rw [intervalIntegral.integral_div]
  exact div_self (massPositive ha hb).ne'

theorem upperEndpoints : upper a b 0 = 1 ∧ upper a b 1 = 0 :=
  ⟨div_self (massPositive ha hb).ne', by simp [upper]⟩

theorem upperDerivative (u : ℝ) :
    HasDerivAt (upper a b) (-weight a b u / mass a b) u := by
  have c := weightContinuous ha hb
  exact (intervalIntegral.integral_hasDerivAt_left (c.intervalIntegrable u 1)
    (c.stronglyMeasurableAtFilter _ _) c.continuousAt).div_const _

theorem upperDecreases : StrictAntiOn (upper a b) (Icc 0 1) := by
  intro u hu v hv h
  have c := weightContinuous ha hb
  apply div_lt_div_of_pos_right _ (massPositive ha hb)
  have e := intervalIntegral.integral_add_adjacent_intervals
    (c.intervalIntegrable (μ := volume) u v) (c.intervalIntegrable v 1)
  rw [← e]
  exact lt_add_of_pos_left _ (slicePositive ha hb hu.1 h hv.2)

theorem uniqueCut {p : ℝ} (hp : p ∈ Icc (0 : ℝ) 1) :
    ∃! u, u ∈ Icc (0 : ℝ) 1 ∧ upper a b u = p := by
  have c : Continuous (upper a b) :=
    continuous_iff_continuousAt.mpr fun u => (upperDerivative ha hb u).continuousAt
  have e := upperEndpoints ha hb
  have hs : p ∈ Icc (upper a b 1) (upper a b 0) := by rwa [e.1, e.2]
  obtain ⟨u, hu, eu⟩ := intermediate_value_Icc' zero_le_one c.continuousOn hs
  refine ⟨u, ⟨hu, eu⟩, ?_⟩
  intro v h
  exact (upperDecreases ha hb).injOn h.1 hu (h.2.trans eu.symm)

end Audit
