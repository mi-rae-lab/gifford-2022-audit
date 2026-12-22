import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

/- Synthetic examples. They preserve specified summaries only.
   Values are not reconstructions of participants or clinical thresholds. -/
noncomputable section
namespace Audit

def schedule (onset channels : ℕ) : ℕ :=
  if channels < 8 then 166 else if channels < onset then 568
  else if channels < 16 then 706 else 748

def reaches (k : ℕ) : Prop :=
  schedule k k ≥ 706 ∧ ∀ j : ℕ, j < k → schedule k j < 706

theorem differentMinima :
    (∀ i ∈ [4,8,12,16], schedule 9 i = schedule 12 i) ∧
    reaches 9 ∧ reaches 12 := by
  constructor
  · simp [schedule]
  constructor <;> constructor
  · decide
  · intro j h
    unfold schedule
    split <;> omega
  · decide
  · intro j h
    unfold schedule
    split <;> omega

def curve (extra : ℕ) (k : ℕ) := schedule 12 k + extra*(k-16)

theorem futureDivergence :
    (∀ i ≤ 16, curve 0 i = curve 10 i) ∧ curve 0 22 = 748 ∧ curve 10 22 = 808 := by
  refine ⟨?_, by decide, by decide⟩
  intro i hi
  simp [curve,Nat.sub_eq_zero_of_le hi]

def centerInside (d w : ℝ) : Prop := d-w ≤ 0 ∧ 0 ≤ d+w
def equivalent (d w margin : ℝ) : Prop := -margin < d-w ∧ d+w < margin

theorem intervalAmbiguity :
    centerInside 1.1 2 ∧ centerInside 1.1 6 ∧
    equivalent 1.1 2 5 ∧ ¬equivalent 1.1 6 5 := by
  norm_num [centerInside,equivalent]

def panel (d : List ℕ) (moreThanTen : ℕ) : Prop :=
  d.length = 10 ∧ d.sum = 34 ∧ (d.map (fun i => i^2)).sum = 292 ∧
  (d.filter (fun i => decide (10 < i))).length = moreThanTen

theorem pairedWitness :
    panel [0,0,0,0,0,0,8,8,8,10] 0 ∧ panel [2,2,2,2,2,2,2,2,2,16] 1 ∧
    3*80+7*82 = 814 ∧ 814+34 = 848 ∧ 82+16 ≤ 100 := by
  unfold panel
  decide

def copyFirst (x : Fin 22 → ℝ) : Fin 22 → ℝ := fun _ => x 0

theorem latentAmbiguity :
    (∀ a : ℝ, copyFirst (fun _ => a) = id (fun _ : Fin 22 => a)) ∧
    (∃ x y : Fin 22 → ℝ, copyFirst x = copyFirst y ∧ id x ≠ id y) := by
  refine ⟨fun _ => rfl, fun _ => 0, fun i => if i = 0 then 0 else 1, ?_, ?_⟩
  · rfl
  · intro h
    have e := congrFun h 1
    norm_num at e

end Audit
