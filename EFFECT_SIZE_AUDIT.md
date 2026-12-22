# Maxima, standardization and score transformation

## Printed pairs

[§3.3, pp. 4–5](https://pmc.ncbi.nlm.nih.gov/articles/PMC9488908/#s3C) compares 8 versus 16 selected maxima on all-on maps. Both analyses describe paired two-sided t tests on RAU. The reported nine df imply ten pairs for an ordinary paired test.

| Measure | CNC | BabyBio +5 dB |
|---|---:|---:|
| Mean %, M8 → M16 | 81.4 → 84.8 | 88.8 → 90.7 |
| Mean RAU in §3.3 | 78.2 → 85.8 | 92.6 → 96.2 |
| Printed t, p, Cohen d | 2.4, .039, .68 | 1.62, .141, .25 |
| Two-sided p at printed t | .039898 | .139684 |
| Approximate p range allowing t rounding | .03676–.04331 | .13861–.14077 |
| Implied d_z | .759 | .512 |
| Implied change SD, RAU | 10.01 | 7.03 |
| Implied 95% CI for mean change, RAU | [0.44, 14.76] | [−1.43, 8.63] |

These intervals are conditional inversions of the displayed quantities, not recovered fitted intervals. Neither recalculated p rounds to the reported p at the displayed t. For example, latent t values 2.41 and 1.616 can yield the two reported pairs. Both **can** arise from underlying unrounded t statistics. In particular .141 admits values starting at .1405. If two maxima tests constituted a single Šidák family, adjusted values at the printed t statistics would be .0782 and .2599. The original unadjusted decisions are distinguishable from this sensitivity analysis.

For paired differences D = Y−X, s²D = s²X+s²Y−2rsXsY. Thus |sX−sY| ≤ sD ≤ sX+sY. When sD is positive, d_z = mean(D)/sD = t/√10. Over the t display boxes d_z lies in [.7431,.7748] or [.5107,.5139]. Neither intersects its printed d box. **Contradicted Under Stated Assumptions** if d denotes d_z. Other definitions remain possible. With d_av defined using the arithmetic mean of marginal SDs, take equal marginal SDs 11.1765 and 14.4 in the respective examples. The implied within-pair correlations .5986 and .8809 lie inside [−1,1]. These positive definite two-by-two examples also work with the root mean square denominator. They establish algebraic feasibility only. Raw-percent SDs from Figure 2 cannot be inserted as RAU SDs. The authors' standardization is **Unresolved**. [Calculations](results/paired.csv)

## A stronger check than transforming a published mean

The [Studebaker record](https://pubmed.ncbi.nlm.nih.gov/4046587/) describes a linear rescaling of an arcsine transform. [Thornton and Raffin, p. 513, Eq. 3](https://jontalle.web.engr.illinois.edu/MISC/ReadingGroup.11/Papers/ThortonRaffin78.pdf#page=7) give the finite-count angular form. For the specific numerical convention see [General Methods, printed p. 40, Eqs. 6–7](https://access.archive-ouverte.unige.ch/access/metadata/6c0b2831-8478-4bf8-9fb7-60802fb72454/download#page=75). The original Studebaker article's full equations could not be independently inspected here. We test this explicit convention, not an attribution of its implementation to Gifford.

For k correct of N, set x = 100k/N and

    y = 46.47324337 [asin √(k/(N+1)) + asin √((k+1)/(N+1))] − 23.

Angles are in radians. The two terms handle both endpoints, e.g. approximately −16.47 and 116.47 at N = 50. A transform applied to the group percent generally differs from a mean of individual transforms. [The grid](results/transform.csv) illustrates the former using a continuous extension. It supplies no reconstructed observations.

An affine lower bound survives averaging. [Lean](lean/Scores.lean) proves two statements for real inputs 0 ≤ k ≤ N, including endpoints. Each child can have a different denominator. Assume the same ten scores, equal weighting on both scales, no additional intermediate rounding and the displayed rounding bins.

| Location | Premise | Pointwise bound | Required mean RAU | Largest compatible with print |
|---|---|---|---:|---:|
| CNC M8, §3.3 | all N ≥ 25, mean x ≥ 81.35 | y ≥ 1.3x − 27 | ≥78.755 | 78.25 |
| BabyBio CIS16, §3.2 | all N ≥ 100, mean x ≥ 86.45 | y ≥ 1.3x − 25.2 | ≥87.185 | 87.15 |

**Formally Verified** implications. The two pairs are **Contradicted Under Stated Assumptions**. The second exclusion is narrow. A difference in scale definition, weights, list pooling, score denominators, intermediate rounding or statistical estimand can invalidate the premises. The article gives no list totals, transformation code or unrounded scores to decide among these possibilities. The effective number of independent items in a retest model need not equal N. An independent Arb screen covers all integer counts at N = 25 through 200 for the first bound and 100 through 200 for the second.

BabyBio M16 is 90.7% in both analyses. [§3.2](https://pmc.ncbi.nlm.nih.gov/articles/PMC9488908/#s3B) gives 96.6 RAU while §3.3 gives 96.2. [96.55,96.65] and [96.15,96.25] are disjoint. If the same observations, transform and summary were reused, rounding cannot suffice. The rounded 96 in §4.1 is compatible with 96.2 under nearest-integer rounding. A 96.6 bin would round to 97, though truncation could yield 96 from either. The 92.6 RAU next to a threshold of 82% in §4.1 also occurs as the M8 group summary. An individual conversion at 82% is not established. We keep the condition-specific figures in their original analyses.

The paired comparison therefore survives a narrow check on t and p while its exact effect and processing pipeline require the original data. No inference of an erroneous underlying test follows.

### Sensitivity to a shorter denominator

[Enumeration](results/short_denominator.csv) under a hypothetical N = 20 illustrates why the denominator matters. Of the unordered ten-score multisets giving BabyBio CIS16 mean 86.5%, 265 have sample SD within 1.1 points of the graphical 11.56. Three also yield mean RAU rounding to 87.1. This scenario makes no assertion that the children were scored by sentence. In particular, the source test's 20 sentences, approximately 138 scored words and 40 effective independent items answer different questions. A relaxed moment program can accept an impossible discrete grid. For example, ten equal 25-item lists give mean steps of 0.4 points, which miss the 86.5 bin.

As a check, at fixed p = k/N above one half and below one, differentiating the sum of the two angles with respect to N gives a positive derivative. Comparing the two squared derivative terms reduces the sign to that of p/[1+(1−p)N] − (1−p)/[1+pN]. The limit is twice asin √p, so at 82% the score cannot exceed about 82.28 under this convention, or 82.89 allowing a percentage as high as 82.5. The threshold is not an assertion that a child scored exactly 82%. The adjacent 92.6 is consistent with repeating the M8 group summary.
