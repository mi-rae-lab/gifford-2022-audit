# Plateau, equivalence and the minimum

**Conditionally Verified.** The mean increases become smaller at the last tested fixed step. The last adjacent CIS comparison is marked nonsignificant on both tasks. This supports a descriptive flattening. It gives no bound on a loss that would matter to a child.

CNC rose 13.8 points from 8 to 12 and 4.2 from 12 to 16. BabyBio rose 12.4 and 1.1 points. Its last two printed RAU means are both 87.1. Neither equality of displayed transformed means nor a small raw gap establishes equivalence. The [conditional scale issue](EFFECT_SIZE_AUDIT.md) further limits inference.

## What precision would suffice?

No validated task-specific equivalence margin for this comparison was identified. Individual retest limits vary with starting score and list length. They cannot supply a population margin without further justification. Treat ±2, ±5 and ±10 percentage points as illustrative decision rules only. For ten paired Gaussian changes, standard error s/√10, the two one-sided tests (TOST) at .05 pass if the entire 90% interval lies strictly inside the chosen margin. The [scenario grid](results/equivalence.csv) includes 95% intervals, p values, the significance threshold for an observed change and 80% power targets from a noncentral t distribution.

| Task | Assumed change SD | 90% interval in points | Within ±5? |
|---|---:|---:|---|
| CNC | 5 | 1.30 to 7.10 | No |
| CNC | 10 | −1.60 to 10.00 | No |
| BabyBio | 5 | −1.80 to 4.00 | Yes |
| BabyBio | 10 | −4.70 to 6.90 | No |

The two-sided 80% power target is approximately 0.996 times the true paired SD at α = .05. This planning calculation is not observed power. At s = 10 a 4.2-point estimate has a 90% upper endpoint 9.9968, just inside 10 before any rounding uncertainty. Display rounding alone can move the classification. Scenario SDs are hypothetical. Some violate the marginal bounds implied by Figure 2. For instance the CNC SD estimates 12.21 and 6.59 with tolerances ±1.1 give a lower paired SD of about 3.42. Equivalence within ±5 around +4.2 would require s < 1.38. Even reducing the gap to 4.1 only allows s below 1.56. This conditional percent-scale calculation cannot recover RAU mixed-model tests.

## Why a smallest count is unknown

[Constructive witnesses](lean/Witnesses.lean) preserve the four CNC means in tenths of a point. One response curve first reaches 70.6% at nine contacts, another at twelve. Nothing at 9–11 was tested. Using the observed 12-channel score as an illustrative target does not make it a clinical criterion. Two extensions identical through 16 give 74.8% or 80.8% at a hypothetical 22 fixed channels. The reported all-on result belongs to neither fixed extension. At a later visit one can assign zero change to all maps or add five points only to a newly learned C8 map with identical acute values. The data contain no such visit. The minimum, a true asymptote and persistence are **Unresolved**.
