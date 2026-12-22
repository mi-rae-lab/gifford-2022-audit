import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

/- Algebra of a single-step adjustment. Independence is not a conclusion. -/
noncomputable section
open Set
namespace Audit

def adj (m : ℕ) (p : ℝ) := 1 - (1-p)^m
def rawLimit (m : ℕ) (q : ℝ) := 1 - (1-q) ^ (1 / (m : ℝ))

theorem adjIncreases {m : ℕ} (hm : m ≠ 0) :
    StrictMonoOn (adj m) (Icc 0 1) := by
  intro p hp q hq h
  exact sub_lt_sub_left (pow_lt_pow_left₀ (sub_lt_sub_left h 1)
    (sub_nonneg.mpr hq.2) hm) 1

theorem moreTests {m n : ℕ} (h : m ≤ n) {p : ℝ} (hp : p ∈ Icc (0 : ℝ) 1) :
    adj m p ≤ adj n p := by
  exact sub_le_sub_left (pow_le_pow_of_le_one (sub_nonneg.mpr hp.2)
    (sub_le_self 1 hp.1) h) 1

theorem lowerRaw {m : ℕ} (hm : 0 < m) {p : ℝ} (hp : p ∈ Icc (0 : ℝ) 1) :
    p ≤ adj m p := by
  simpa [adj] using moreTests (show 1 ≤ m from hm) hp

theorem recoverAlpha {m : ℕ} (hm : m ≠ 0) {q : ℝ} (hq : q ≤ 1) :
    adj m (rawLimit m q) = q := by
  rw [adj,rawLimit,sub_sub_cancel,← Real.rpow_natCast,← Real.rpow_mul (sub_nonneg.mpr hq)]
  have hn : (m : ℝ) ≠ 0 := by exact_mod_cast hm
  rw [one_div, inv_mul_cancel₀ hn, Real.rpow_one,sub_sub_cancel]

theorem rejectIff {m : ℕ} (hm : m ≠ 0) {q p : ℝ} (hq : q ≤ 1) (hp : p ≤ 1) :
    adj m p < q ↔ p < rawLimit m q := by
  have h : 0 ≤ 1-rawLimit m q := by
    rw [rawLimit,sub_sub_cancel]
    exact Real.rpow_nonneg (sub_nonneg.mpr hq) _
  calc
    adj m p < q ↔ adj m p < adj m (rawLimit m q) := by rw [recoverAlpha hm hq]
    _ ↔ p < rawLimit m q := by
      unfold adj
      rw [sub_lt_sub_iff_left, pow_lt_pow_iff_left₀ h (sub_nonneg.mpr hp) hm,
        sub_lt_sub_iff_left]

theorem maximaSensitivity :
    adj 1 (39/1000) < 5/100 ∧ adj 2 (39/1000) > 5/100 ∧
    adj 10 (4/1000) < 5/100 ∧ adj 20 (4/1000) > 5/100 := by
  norm_num [adj]

end Audit
