import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Inverse
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

/- A global lower bound for one explicitly parameterized finite-list
   transform. The study's exact transform and effective list lengths
   must be checked separately. -/
noncomputable section
namespace Audit

open Real
set_option maxHeartbeats 1500000

def quartic (q x : ℝ) := 1 - x^2/2 + q*x^4

theorem halfStep {x q r : ℝ} (hx : x^2 ≤ r) (hr : r ≤ 2) (hq : 0 ≤ q)
    (h : quartic q (x/2) ≤ cos (x/2)) :
    quartic (1/32+(1-r/8)*q/4) x ≤ cos x := by
  have hc : 0 ≤ quartic q (x/2) := by
    unfold quartic
    nlinarith [mul_nonneg hq (show 0 ≤ (x/2)^4 by positivity)]
  have hw : cos x = 2*cos (x/2)^2 - 1 := by
    have e := cos_two_mul (x/2)
    rw [show 2*(x/2) = x by ring] at e
    exact e
  rw [hw]
  have hs := pow_le_pow_left₀ hc h 2
  unfold quartic at hs ⊢
  linarith only [hs, mul_nonneg (sub_nonneg.mpr hx)
    (show 0 ≤ q*x^4 by positivity),sq_nonneg (q*x^4)]

theorem cosEnvelope {x : ℝ} (hx : x^2 ≤ 1.96) :
    quartic 0.0385 x ≤ cos x := by
  have h : quartic 0 (x/2/2/2) ≤ cos (x/2/2/2) := by
    simpa [quartic] using (one_sub_sq_div_two_le_cos (x := x/2/2/2))
  have h1 := halfStep (x := x/2/2) (r := 1/8) (by linarith) (by norm_num) le_rfl h
  have h2 := halfStep (x := x/2) (r := 1/2) (by linarith) (by norm_num) (by norm_num) h1
  have h3 := halfStep hx (by norm_num) (by norm_num) h2
  apply le_trans _ h3
  unfold quartic
  linarith only [show 0 ≤ x^4 by positivity]

def cap (z : ℝ) := 0.85684 + 0.7016*z - 0.24*z^2

theorem polynomialCertificate {z : ℝ} (lo : -0.5 ≤ z) (hi : z ≤ 0.5) :
    1 - (quartic 0.0385 (1.18+z))^2 ≤ cap z := by
  have q : z^2 ≤ 0.25 := by nlinarith
  have u : z^3 ≤ 0.125 := by nlinarith [mul_nonneg (sub_nonneg.mpr hi) (sq_nonneg z)]
  have t : 0 ≤ 0.0192887772*z^4 + 0.01399244*z^5 :=
    by linarith only [mul_nonneg (show 0 ≤ 0.0192887772+0.01399244*z by linarith) (show 0 ≤ z^4 by positivity)]
  have b : 0.1 ≤ 0.484284239612955072 + 0.4682029803609408*z - 0.2759482665668*z^2
      - 0.136198485808*z^3 + 0.0192887772*z^4 + 0.01399244*z^5 + 0.00148225*z^6 := by
    linarith only [t,u,q,lo,show 0 ≤ z^6 by positivity]
  unfold cap quartic
  linarith only [mul_le_mul_of_nonneg_right b (sq_nonneg z), sq_nonneg (z - 0.00001),
    sq_nonneg (z - 0.0002),sq_nonneg z]

theorem angularSupports {x : ℝ} (hx : 0 ≤ x) :
    1.4 * sin x ^ 2 - 0.023 ≤ x ∧ 1.455 * sin x ^ 2 - 0.07 ≤ x ∧ 1.41267 * sin x ^ 2 - 0.0306 ≤ x := by
  by_cases h : x ≤ 0.68
  · refine ⟨?_, ?_, ?_⟩ <;> nlinarith [sin_sq_le_sq (x := x)]
  by_cases k : 1.4 ≤ x
  · refine ⟨?_, ?_, ?_⟩ <;> nlinarith [sin_sq_add_cos_sq x, sq_nonneg (cos x)]
  have c := cosEnvelope (x := x) (by nlinarith)
  have r : 0 ≤ quartic 0.0385 x := by
    unfold quartic
    nlinarith [show 0 ≤ x^4 by positivity]
  have w := polynomialCertificate (z := x-1.18) (by linarith) (by linarith)
  rw [show 1.18+(x-1.18) = x by ring] at w
  have u : sin x ^ 2 ≤ cap (x-1.18) := by
    linarith only [w, pow_le_pow_left₀ r c 2,sin_sq_add_cos_sq x]
  unfold cap at u
  refine ⟨?_, ?_, ?_⟩
  · linarith only [u,sq_nonneg (x-1.15),sq_nonneg (x-1.16)]
  · linarith only [u,sq_nonneg (x-1.20),sq_nonneg (x-1.22)]

  · linarith only [u,sq_nonneg (x-1.166),sq_nonneg (x-1.168)]

end Audit
