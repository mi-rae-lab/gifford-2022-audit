import Kernel

/- Pull the compact upper tail back to F statistics with real degrees.
   The x derivative is minus the normalized density in factorized form. -/
noncomputable section
open Set Filter Topology
namespace Audit

def coord (a b x : ℝ) := Real.sqrt (a*x/(a*x+b))
def fUpper (a b x : ℝ) := upper a b (coord a b x)
def uncoord (a b u : ℝ) := b*u^2 / (a*(1-u^2))

variable {a b : ℝ} (ha : 1 ≤ a) (hb : 2 ≤ b)
include ha hb

theorem coordRange {x : ℝ} (hx : 0 ≤ x) : coord a b x ∈ Ico (0 : ℝ) 1 := by
  have hb0 : 0 < b := by linarith
  have ha0 : 0 < a := by linarith
  refine ⟨Real.sqrt_nonneg _, (Real.sqrt_lt' zero_lt_one).mpr ?_⟩
  rw [div_lt_iff₀ (by positivity : 0 < a*x+b)]
  linarith

theorem coordInverse {u : ℝ} (hu : u ∈ Ico (0 : ℝ) 1) :
    0 ≤ uncoord a b u ∧ coord a b (uncoord a b u) = u := by
  have ha0 : 0 < a := by linarith
  have hb0 : 0 < b := by linarith
  have ht : 0 < 1-u^2 := by nlinarith [hu.1, hu.2]
  have hx : 0 ≤ uncoord a b u := by unfold uncoord; positivity
  refine ⟨hx, ?_⟩
  have r : a*uncoord a b u/(a*uncoord a b u+b) = u^2 := by
    rw [div_eq_iff (by positivity : a*uncoord a b u+b ≠ 0)]
    unfold uncoord
    field_simp
    ring
  rw [coord, r, Real.sqrt_sq hu.1]

theorem fUpperDecreases : StrictAntiOn (fUpper a b) (Ici 0) := by
  intro x hx y hy h
  have ha0 : 0 < a := by linarith
  have hb0 : 0 < b := by linarith
  have hx0 : 0 ≤ x := hx
  have hy0 : 0 ≤ y := hy
  apply upperDecreases ha hb (Ico_subset_Icc_self (coordRange ha hb hx0))
    (Ico_subset_Icc_self (coordRange ha hb hy0))
  apply Real.sqrt_lt_sqrt (by positivity)
  rw [div_lt_div_iff₀ (by positivity : 0 < a*x+b) (by positivity : 0 < a*y+b)]
  nlinarith [mul_pos (mul_pos ha0 hb0) (sub_pos.mpr h)]

theorem fCritical {p : ℝ} (hp : p ∈ Ioo (0 : ℝ) 1) :
    ∃! x, 0 ≤ x ∧ fUpper a b x = p := by
  obtain ⟨u, ⟨hu,e⟩, _⟩ := uniqueCut ha hb (Ioo_subset_Icc_self hp)
  have h : u < 1 := hu.2.lt_of_ne (fun he => by
    rw [he, (upperEndpoints ha hb).2] at e
    exact hp.1.ne e)
  obtain ⟨hx,r⟩ := coordInverse ha hb ⟨hu.1,h⟩
  have g : fUpper a b (uncoord a b u) = p := by rw [fUpper,r,e]
  refine ⟨_, ⟨hx,g⟩, ?_⟩
  intro v hv
  exact (fUpperDecreases ha hb).injOn hv.1 hx (hv.2.trans g.symm)

theorem fDerivative {x : ℝ} (hx : 0 < x) :
    HasDerivAt (fUpper a b)
      ((-weight a b (coord a b x) / mass a b) *
       ((a*b/(a*x+b)^2) / (2*coord a b x))) x := by
  have ha0 : 0 < a := by linarith
  have hb0 : 0 < b := by linarith
  have h := (hasDerivAt_id' x).const_mul a
  have d : HasDerivAt (fun y => a*y/(a*y+b)) (a*b/(a*x+b)^2) x := by
    convert h.div (h.add_const b) (by dsimp; positivity) using 1
    ring
  exact (upperDerivative ha hb (coord a b x)).comp x (d.sqrt (by dsimp; positivity))

theorem fEndpoints : fUpper a b 0 = 1 ∧ Tendsto (fUpper a b) atTop (𝓝 0) := by
  have ha0 : 0 < a := by linarith
  have hb0 : 0 < b := by linarith
  constructor
  · simpa [fUpper,coord] using (upperEndpoints ha hb).1
  have hd : Tendsto (fun x : ℝ => a*x+b) atTop atTop :=
    tendsto_atTop_mono (fun x => le_add_of_nonneg_right hb0.le)
      (tendsto_id.const_mul_atTop ha0)
  have hr : Tendsto (coord a b) atTop (𝓝 1) := by
    have hl : Tendsto (fun x : ℝ => 1 - b/(a*x+b)) atTop (𝓝 (1-0)) :=
      tendsto_const_nhds.sub (tendsto_const_nhds.div_atTop hd)
    rw [sub_zero] at hl
    have hs := hl.sqrt
    rw [Real.sqrt_one] at hs
    apply hs.congr'
    filter_upwards [eventually_ge_atTop (0 : ℝ)] with x hx
    unfold coord
    congr 1
    have h : 0 < a*x+b := by positivity
    field_simp
    ring
  change Tendsto (fun x => upper a b (coord a b x)) atTop (𝓝 0)
  simpa only [fUpper,Function.comp_def,(upperEndpoints ha hb).2] using
    ((upperDerivative ha hb 1).continuousAt.tendsto.comp hr)
end Audit
