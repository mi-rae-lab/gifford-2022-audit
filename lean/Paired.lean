import Mathlib.Analysis.Real.Sqrt
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

/- Use residual vectors for paired observations. The common positive
   divisor can be n - 1. The Cauchy bound is independent of centering. -/
noncomputable section
namespace Audit

variable {n : ℕ}
def cross (x y : Fin n → ℝ) (k : ℝ) := (∑ i, x i * y i)/k

theorem pairedVariance (x y : Fin n → ℝ) (k : ℝ) :
    cross (y - x) (y - x) k = cross y y k + cross x x k - 2*cross x y k := by
  have h : (∑ i, (y - x) i * (y - x) i) =
      ∑ i, (y i*y i + x i*x i - 2*(x i*y i)) := by
    apply Finset.sum_congr rfl
    intro i _
    simp only [Pi.sub_apply]
    ring
  unfold cross
  rw [h, Finset.sum_sub_distrib, Finset.sum_add_distrib, ← Finset.mul_sum]
  ring

theorem covariancePSD (x y : Fin n → ℝ) (k : ℝ) :
    cross x y k ^ 2 ≤ cross x x k * cross y y k := by
  have h := Finset.sum_mul_sq_le_sq_mul_sq Finset.univ x y
  simp only [pow_two] at h
  unfold cross
  rw [pow_two, div_mul_div_comm,div_mul_div_comm]
  exact div_le_div_of_nonneg_right h (mul_self_nonneg k)

theorem correlationBound {s t c : ℝ} (hs : 0 < s) (ht : 0 < t)
    (hc : c^2 ≤ s^2*t^2) : -1 ≤ c/(s*t) ∧ c/(s*t) ≤ 1 := by
  rw [le_div_iff₀ (mul_pos hs ht), div_le_iff₀ (mul_pos hs ht)]
  rw [← mul_pow] at hc
  constructor <;> nlinarith [mul_pos hs ht]

theorem differenceBounds {s t c v : ℝ} (hs : 0 ≤ s) (ht : 0 ≤ t)
    (hc : c^2 ≤ s^2*t^2) (hv : v = s^2+t^2-2*c) :
    (s-t)^2 ≤ v ∧ v ≤ (s+t)^2 := by
  rw [← mul_pow] at hc
  constructor <;> nlinarith [mul_nonneg hs ht]

theorem pairedT {delta sd size : ℝ} (h : 0 < size) :
    (delta / (sd / √size)) / √size = delta / sd := by
  have hq := Real.sqrt_pos.mpr h
  field_simp

theorem cncDzExclusion {t : ℝ} (h : 2.35 ≤ t) : 0.685 < t / √10 := by
  rw [lt_div_iff₀ (by positivity : 0 < √(10 : ℝ))]
  nlinarith [Real.sq_sqrt (by norm_num : 0 ≤ (10 : ℝ)), sq_nonneg (√(10 : ℝ)-3)]

theorem babyDzExclusion {t : ℝ} (h : 1.615 ≤ t) : 0.255 < t / √10 := by
  rw [lt_div_iff₀ (by positivity : 0 < √(10 : ℝ))]
  nlinarith [Real.sq_sqrt (by norm_num : 0 ≤ (10 : ℝ)), sq_nonneg (√(10 : ℝ)-3)]

def marginalFit (t d : ℝ) : Prop :=
  ∃ r s : ℝ, -1 ≤ r ∧ r ≤ 1 ∧ 0 < s ∧
    s^2 = 1^2 + 1^2 - 2*r*1*1 ∧ t = d / (s / √10) ∧ d = d / ((1+1)/2)

theorem equalMarginalFit {t d : ℝ} (ht : 0 < t) (hd : 0 < d) (h : 5*d^2 ≤ 2*t^2) :
    marginalFit t d := by
  refine ⟨1 - 5*d^2/t^2,d*√10/t, ?_, ?_, by positivity, ?_, ?_, by ring⟩
  · have r : 5*d^2/t^2 ≤ 2 := (div_le_iff₀ (by positivity)).mpr h
    linarith
  · exact sub_le_self _ (by positivity)
  · rw [div_pow,mul_pow,Real.sq_sqrt (by norm_num : 0 ≤ (10 : ℝ))]
    ring
  · field_simp

theorem marginalExamples : marginalFit 2.4 0.68 ∧ marginalFit 1.62 0.25 := by
  constructor <;> apply equalMarginalFit <;> norm_num

end Audit
