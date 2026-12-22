# What the printed statistics determine

## Read the outcomes before the tests

[Results, pp. 4–5](https://pmc.ncbi.nlm.nih.gov/articles/PMC9488908/#s3) reports percentages and rationalized arcsine units (RAU). The caption puts Figure 2 points and SDs on the percent scale. The tests refer to transformed scores. No numerical SEM or group confidence intervals for those means are printed. A paired contrast needs covariance as well as marginal dispersions. A percent difference is neither an individual change threshold nor a transformed model coefficient.

The five-condition analysis is described as a mixed-effects model with channel count as predictor and recognition as response, with all-pairwise Šidák corrections. It includes a composite strategy condition, so a numeric slope in electrode count would not represent the scientific contrasts. The article does not specify random slopes or intercepts, covariance structure, software, estimation method, denominator-df calculation, sphericity assessment, epsilon, missing cells, estimated marginal means or the full test table. Randomized Latin-square order does not itself adjust for period, carryover, learning or list difficulty. No model refit can be authenticated here.

A complete subject-blocked additive design would have 50 observations, rank 10 + 5 − 1 = 14 and 36 residual df. Four independent map contrasts generate all ten pairwise differences. For example, on the displayed means C8→C12 plus C12→C16 must equal C8→C16. This holds separately on both scales. With ten children, a five-dimensional sample covariance can have full rank (at most nine before the dimension bound). An unrestricted repeated covariance has 15 parameters. A random-intercept model with homogeneous residuals forces a common difference variance. A heterogeneous or unstructured fit need not. Satterthwaite or Kenward–Roger approximations, univariate corrections and pair-specific t procedures have different implications. The paper does not select among them in sufficient detail.

## Omnibus tests and rounding

| Task | Printed F and df | Upper tail at printed input | Conservative range allowing display rounding | Partial η² reported | SS formula at printed input |
|---|---|---:|---:|---:|---:|
| CNC | 77.41 (2.1, 18.4) | 8.4240 × 10⁻¹⁰ | 5.9789 × 10⁻¹⁰ to 1.1890 × 10⁻⁹ | .89 | .898321 |
| BabyBio | 112.8 (1.7, 15.4) | 1.3489 × 10⁻⁹ | 9.2957 × 10⁻¹⁰ to 1.9624 × 10⁻⁹ | .93 | .925661 |

Both p < .0001 statements survive. This only checks the reported test inputs. An omnibus effect can reflect the poor four-channel condition alone and does not identify the last helpful step.

Let S and E be positive effect and error sums of squares, u and v their df. If F = (S/u)/(E/v), then η²p = S/(S+E) = Fu/(Fu+v), and F = vη²p/[u(1−η²p)]. Equal positive df multipliers cancel. [Rounding calculation](results/eta.csv) uses extrema in the full independent closed boxes. The CNC minimum .895839 exceeds .895, the largest value admitted by .89. With common correction of (4,36) the implied range is .895839–.895852 and the reported effect size allows F only up to 76.7143. **Contradicted Under Stated Assumptions.** A differently defined mixed-model effect, use of distinct denominator quantities or truncation could break this implication. The discrepancy alone does not reverse omnibus significance. The BabyBio interval .923320–.927880 overlaps the .93 bin. Its common-correction values lie within that bin.

Under a balanced (4,36) correction, CNC requires ε in [2.05/4,2.15/4] ∩ [18.35/36,18.45/36]. The sole contact is .5125, giving (2.05,18.45). The first tie must round up, the second down. Uniform half-up, half-down and ties-to-even applied to exact decimals do not do this. Printed truncation, numerical representation near ties and model-specific df deserve separate consideration. BabyBio permits approximately .426389–.429167. These are conditional constraints, not estimates of a documented correction.

## Independent calculations

[Python](scripts/numerics.py) uses FLINT/Arb balls at 82 decimal digits. For F with real positive u,v and statistic x, the right tail is the regularized incomplete beta at v/(v+ux) with shapes v/2,u/2. A two-sided t tail uses F(1,ν) at t². Under the usual zero-correlation test with Gaussian independent pairs, r uses the beta CDF at 1−r² with shapes (n−2)/2,1/2. The F display envelope widens the argument and shapes independently. The beta CDF increases with the argument and second shape and decreases with the first shape, by the single crossing of the normalized density ratio. The envelope is conservative.

Each [fixed-input probability](results/tails.csv) lies in a grid cell of width 10⁻³⁰ if the scaled Arb floor is unique. [Critical brackets](results/critical.csv) use 65 bisections and strict endpoint comparisons. Only these enclosures and the explicitly directed display tail bounds rely on interval arithmetic. Decimal summaries, nonlinear fitting, conditional illustrations and the independent quadrature are numerical. mpmath integrates the F density directly from x to infinity, using t² or the standard r transformation where appropriate. SciPy and [base R](scripts/reference.R) provide separate checks. The [R log](logs/R.txt) records the results. Numerical precision cannot recover hidden input digits. Lean addresses specified identities and inequalities. It does not certify the numerical libraries, paper transcription or actual experimental analysis.

For the imaged subset, r = −.30 and −.58 at n = 9 give p = .43285 and .10160. The reported .43 and .10 are compatible. These exploratory results neither demonstrate a mechanism nor exclude an association. They depend on which change scale, observations and influence diagnostics were used.

See [paired effects and transformation](EFFECT_SIZE_AUDIT.md), [post hoc constraints](POSTHOC_AUDIT.md) and [equivalence](CHANNEL_SATURATION.md).
