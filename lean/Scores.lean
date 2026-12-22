import Angular

noncomputable section
open Real
namespace Audit

def angle (v : ℝ) := arcsin (√v)
def score (k n : ℝ) := 46.47324337 * (angle (k/(n+1)) + angle ((k+1)/(n+1))) - 23

theorem angleBounds {v : ℝ} (h : 0 ≤ v) (u : v ≤ 1) :
    1.4*v - 0.023 ≤ angle v ∧ 1.455*v - 0.07 ≤ angle v ∧
    1.41267*v - 0.0306 ≤ angle v := by
  have l := sqrt_nonneg v
  have z := sqrt_le_sqrt u
  rw [sqrt_one] at z
  have a := angularSupports (arcsin_nonneg.mpr l)
  rw [sin_arcsin (by linarith) z,sq_sqrt h] at a
  exact a

theorem rauAffine {n k : ℝ} (hn : 25 ≤ n) (hk : 0 ≤ k) (hkn : k ≤ n) :
    1.3*(100*(k/n))-27 ≤ score k n := by
  have nh : 0 < n := by linarith
  have d : 0 < n+1 := by linarith
  have a := angleBounds (v := k/(n+1)) (by positivity) (by rw [div_le_one d]; linarith)
  have b := angleBounds (v := (k+1)/(n+1)) (by positivity) (by rw [div_le_one d]; linarith)
  have p : 0 ≤ k/n := by positivity
  unfold score
  by_cases h : 2*k ≤ n
  · have t : 2*(k/n) ≤ k/(n+1) + (k+1)/(n+1) := by
      rw [← add_div]
      field_simp
      linarith
    linarith only [t,a.1,b.1,p]
  · have t : (50*(k/n)+1)/26 ≤ k/(n+1) + (k+1)/(n+1) := by
      rw [← add_div]
      field_simp
      nlinarith [mul_nonneg (sub_nonneg.mpr hn) (sub_nonneg.mpr (not_le.mp h).le)]
    linarith only [t,a.2.1,b.2.1,p]

theorem rauMeans (x y : Fin 10 → ℝ) (ha : ∀ i, 1.3*x i-27 ≤ y i)
    (hm : 81.35 ≤ (∑ i, x i)/10) : 78.755 ≤ (∑ i, y i)/10 := by
  have h := Finset.sum_le_sum (s := Finset.univ) (fun i _ => ha i)
  rw [Finset.sum_sub_distrib, ← Finset.mul_sum, Finset.sum_const, Finset.card_univ,
    Fintype.card_fin, nsmul_eq_mul] at h
  norm_num at h
  linarith

theorem cncMaximaRau (k n : Fin 10 → ℝ) (hn : ∀ i, 25 ≤ n i)
    (hk : ∀ i, 0 ≤ k i) (hu : ∀ i, k i ≤ n i)
    (hp : 81.35 ≤ (∑ i, 100*(k i/n i))/10)
    (hr : (∑ i, score (k i) (n i))/10 ≤ 78.25) : False := by
  have h := rauMeans (fun i => 100*(k i/n i)) (fun i => score (k i) (n i))
    (fun i => rauAffine (hn i) (hk i) (hu i)) hp
  linarith

theorem rauLong {n k : ℝ} (hn : 100 ≤ n) (hk : 0 ≤ k) (hkn : k ≤ n) :
    1.3*(100*(k/n))-25.2 ≤ score k n := by
  have nh : 0 < n := by linarith
  have d : 0 < n+1 := by linarith
  have a := angleBounds (v := k/(n+1)) (by positivity) (by rw [div_le_one d]; linarith)
  have b := angleBounds (v := (k+1)/(n+1)) (by positivity) (by rw [div_le_one d]; linarith)
  have p : 0 ≤ k/n := by positivity
  unfold score
  by_cases h : 2*k ≤ n
  · have t : 2*(k/n) ≤ k/(n+1) + (k+1)/(n+1) := by
      rw [← add_div]
      field_simp
      linarith
    linarith only [t,a.1,b.1,p]
  · have t : (200*(k/n)+1)/101 ≤ k/(n+1) + (k+1)/(n+1) := by
      rw [← add_div]
      field_simp
      nlinarith [mul_nonneg (sub_nonneg.mpr hn) (sub_nonneg.mpr (not_le.mp h).le)]
    linarith only [t,a.2.2,b.2.2,p]

theorem rauLongMeans (x y : Fin 10 → ℝ) (ha : ∀ i, 1.3*x i-25.2 ≤ y i)
    (hm : 86.45 ≤ (∑ i, x i)/10) : 87.185 ≤ (∑ i, y i)/10 := by
  have h := Finset.sum_le_sum (s := Finset.univ) (fun i _ => ha i)
  rw [Finset.sum_sub_distrib, ← Finset.mul_sum, Finset.sum_const, Finset.card_univ,
    Fintype.card_fin, nsmul_eq_mul] at h
  norm_num at h
  linarith

theorem babyCisRau (k n : Fin 10 → ℝ) (hn : ∀ i, 100 ≤ n i)
    (hk : ∀ i, 0 ≤ k i) (hu : ∀ i, k i ≤ n i)
    (hp : 86.45 ≤ (∑ i, 100*(k i/n i))/10)
    (hr : (∑ i, score (k i) (n i))/10 ≤ 87.15) : False := by
  have h := rauLongMeans (fun i => 100*(k i/n i)) (fun i => score (k i) (n i))
    (fun i => rauLong (hn i) (hk i) (hu i)) hp
  linarith

end Audit
