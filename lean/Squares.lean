import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

/- Explicit univariate sums-of-squares assumptions for eta arithmetic. -/
noncomputable section
namespace Audit

def ratio (s e a b : ℝ) := (s/a)/(e/b)
def partialEta (s e : ℝ) := s/(s+e)
def viaF (f a b : ℝ) := (f*a)/(f*a+b)

theorem etaFromMeans {s e a b : ℝ} (hs : 0 ≤ s) (he : 0 < e) (ha : 0 < a) (hb : 0 < b) :
    viaF (ratio s e a b) a b = partialEta s e := by
  unfold viaF ratio partialEta
  have hd : 0 < s/a/(e/b)*a+b := by positivity
  field_simp

theorem invertEta {s e a b : ℝ} (hs : 0 ≤ s) (he : 0 < e) (ha : 0 < a) (hb : 0 < b) :
    ratio s e a b = (partialEta s e * b) / ((1-partialEta s e)*a) := by
  have h : 0 < 1-partialEta s e := by
    unfold partialEta
    exact sub_pos.mpr (by rw [div_lt_one (by positivity)]; linarith)
  rw [eq_div_iff (mul_pos h ha).ne']
  unfold ratio partialEta
  field_simp
  ring

theorem correctedRatio {s e a b c : ℝ} (hc : 0 < c) :
    ratio s e (c*a) (c*b) = ratio s e a b := by
  unfold ratio
  simp only [div_mul_eq_div_div_swap]
  field_simp

theorem cancelCorrection {f a b c : ℝ} (hc : 0 < c) :
    viaF f (c*a) (c*b) = viaF f a b := by
  unfold viaF
  rw [show f*(c*a) = c*(f*a) by ring,← mul_add,mul_div_mul_left _ _ hc.ne']

theorem cncEtaExclusion {f a b : ℝ} (hf : 77.405 ≤ f)
    (ha : 2.05 ≤ a) (hb : 0 < b) (hu : b ≤ 18.45) :
    0.895 < viaF f a b := by
  have h : 77.405*2.05 ≤ f*a := mul_le_mul hf ha (by norm_num) (by linarith)
  rw [viaF,lt_div_iff₀ (by linarith : 0 < f*a+b)]
  linarith

theorem cncCorner {c : ℝ} (h : 2.05 ≤ c*4) (k : c*36 ≤ 18.45) :
    c = 0.5125 ∧ c*4 = 2.05 ∧ c*36 = 18.45 := by
  constructor
  · linarith
  constructor <;> linarith

theorem cncClosedBox (c : ℝ) :
    (2.05 ≤ c*4 ∧ c*4 ≤ 2.15 ∧ 18.35 ≤ c*36 ∧ c*36 ≤ 18.45) ↔ c = 0.5125 := by
  constructor
  · exact fun h => (cncCorner h.1 h.2.2.2).1
  · rintro rfl
    norm_num

theorem babyWitness : ∃ c : ℝ,
    1.65 < 4*c ∧ 4*c < 1.75 ∧ 15.35 < 36*c ∧ 36*c < 15.45 ∧
    0.925 < viaF 112.8 (4*c) (36*c) ∧ viaF 112.8 (4*c) (36*c) < 0.935 := by
  exact ⟨0.428, by norm_num [viaF]⟩

theorem babyRauSeparation {x y : ℝ} (hx : 96.55 ≤ x) (hy : y ≤ 96.25) :
    y + 0.30 ≤ x := by linarith

end Audit
