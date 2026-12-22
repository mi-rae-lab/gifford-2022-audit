# Reading the three published figures

The [PMC PDF](https://pmc.ncbi.nlm.nih.gov/articles/PMC9488908/pdf/JELAAE-000002-094403_1.pdf) is the source for geometry. Page numbers below count from the article title. The embedded image objects on pages 3, 4 and 5 are 1473 × 660 grayscale JPEG, 1473 × 463 RGB JPEG and 1475 × 442 grayscale raster, respectively, at about 300 ppi. The plot elements are rasterized. Zoom cannot recover original coordinates. The [web version](https://pmc.ncbi.nlm.nih.gov/articles/PMC9488908/) contains smaller images. The sources show the same panels and comparison symbols. No original artwork, individual coordinates or cross-panel links are included here.

## Figure 1, p. 3

[Signal methods](SIGNAL_METHODS.md) and [62 printed band assignments](data/fig1.csv) give every active contact and edge, with the caption's substitution rule. Five rows show programs. M8 has no dedicated diagram. The nominal M16 diagram uses 22 positions while tested programs had 18–22 available. These are transcribed labels, without a geometric estimate of frequency or physical distance.

## Figure 2, p. 4

**Computationally Checked** for the blue marker and error-bar geometry. Two independently frozen readings agree on the eight printed brackets. The paper refers to a top row in §3. The actual [Figure 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC9488908/#f2) has a single row with CNC on the left and BabyBio at +5 dB SNR on the right. Both scales show 0, 20, 40, 60, 80 and 100% correct, with different pixel positions. Thin black trajectories and ten legend symbols are partially occluded, including by the blue series. The thicker blue trace represents the mean. The caption defines error bars as **±1 SD**, with no SEM or group confidence interval specified. Tests refer to transformed RAU scores.

| Task | Map | Printed mean (%) | Marker estimate (%) | Bar estimate (SD, pp) | Bracket from preceding map |
|---|---|---:|---:|---:|---|
| CNC | CIS4 | 16.6 | 16.64 | 7.00 | — |
| CNC | CIS8 | 56.8 | 56.85 | 19.37 | `***` |
| CNC | CIS12 | 70.6 | 70.68 | 12.21 | `**` |
| CNC | CIS16 | 74.8 | 74.75 | 6.59 | `ns` |
| CNC | M16 | 84.8 | 84.84 | 7.81 | `**` |
| BabyBio | CIS4 | 14.3 | 14.27 | 17.30 from upper arm | — |
| BabyBio | CIS8 | 73.0 | 72.99 | 16.47 | `****` |
| BabyBio | CIS12 | 85.4 | 85.80 | 13.81 | `*` |
| BabyBio | CIS16 | 86.5 | 86.63 | 11.56 | `ns` |
| BabyBio | M16 | 90.7 | 90.79 | 9.23 | `*` |

M16 is all on 16-of-m. Its left bracket in each panel connects it to CIS16. M8 is absent. [Reading inputs and calculated estimates](data/fig2.csv) retain two decimals to expose the calculation. Precision of measurement is much lower. Printed means and markers agree within 0.4 percentage points after rounding the estimates to two decimals.

**Coordinate check.** Use zero-based pixel centers from the native image, with y increasing downwards. Tick midlines at 0 and 100 are approximately (364.60, 57.45) on the left and (372.91, 72.30) on the right. An ordinate y gives 100 × (y₀ − y)/(y₀ − y₁₀₀). The largest departure of the four interior ticks from endpoint interpolation is under 0.5 pixel on each axis. The scale is shared within each panel. Marker centers were read from the blue cross strokes and checked against cap midpoints where visible. Black subject points were not averaged to reconstruct the means.

The independent pixel check counts blue-dominant pixels with B − max(R,G) > 110, within 16 pixels horizontally of each blue center. It groups consecutive rows with at least 24 blue pixels and checks weighted midlines of the first and last runs to 0.65 pixel. Two visible caps give SD = 50 × (y_lower − y_upper)/(y₀ − y₁₀₀). BabyBio CIS4 has no visible lower cap. Its upper-arm estimate is 100 × (y_marker − y_upper)/(y₀ − y₁₀₀). Truncating that SD to the distance from the mean to zero would change its meaning.

The 4–5 pixel strokes, overlying series and axis placement motivate working tolerances of ±1.6 pp on a marker, ±1.1 pp on a two-cap SD and ±2.0 pp on the single-arm SD. These allow about three pixels of marker uncertainty, 2.5 per cap and about one pixel for an endpoint, with shared scale error. They are sensitivity choices, not probabilistic limits. Absolute data, item denominators, transformed SDs and within-child covariance cannot be recovered from these summaries.

### Brackets and prose

The [caption](https://pmc.ncbi.nlm.nih.gov/articles/PMC9488908/#f2) specifies `*` p < .05, `**` p < .01, `***` p < .001, `****` p < .0001 and `ns` p > .05. An exact .05 is unclassified by that wording. Only adjacent brackets are visible, four per task. Six other pairs per task lack a bracket. An unmarked pair conveys no independent result.

- **CNC.** The final `**` requires p < .01. [§3.1](https://pmc.ncbi.nlm.nih.gov/articles/PMC9488908/#s3A) gives p = .018 for CIS16 vs M16. Rounding to three decimals still excludes p < .01. Both sources indicate significance at .05. The printed .004 is for CIS12 vs M16. The first `***` and the prose p < .0001 are compatible as nested inequalities, although using the strongest eligible symbol would yield four stars. The 8 vs 12 `**` can coexist with the prose bound p < .011.
- **BabyBio.** The last `*` indicates p < .05 for CIS16 vs M16. [§3.2](https://pmc.ncbi.nlm.nih.gov/articles/PMC9488908/#s3B) excludes this pair from its significant results. That is a decision conflict for the same post hoc family. The first `****` can satisfy both reported group bounds. The next `*` can satisfy p < .004 as an inequality but would be a weaker mark than expected under a strongest-symbol rule.
- **Both.** CIS12 vs CIS16 is labeled `ns`. No equivalence margin or equivalence test is indicated. The analysis output and annotation rules are needed to resolve the inconsistencies. Neither the visual bar overlap nor the untransformed distances determine a paired RAU p value.

## Figure 3, p. 5

**Conditionally Verified** for the range calculations. **Requires Original Data** for the exact classifications. The ten [scatter panels](https://pmc.ncbi.nlm.nih.gov/articles/PMC9488908/#f3) pair the horizontal reference with the vertical comparison within one task. Columns 1–4 each use CIS8 as reference. Column 5 uses M8. Both axes use percent correct. The two lines are the authors' individual test–retest limits. Counts below concern those plotted lines only. See [individual change](INDIVIDUAL_CHANGE.md) for their interpretation.

In the following table A means strictly above the upper line, B means within or on either line, D means strictly below the lower line. B indicates no change beyond the displayed limits. It does not assert equal scores. “Read” counts one representative per discernible center, with no uncertainty padding. Fused marks with no separately supportable center are left unresolved. The next three columns give marginal outer bounds after allowing for reading error and possible overlap, conditional on ten plotted observations per panel. They need not sum to ten at their respective extremes.

| Row, column | x → y | Text above, §3.3 | Read A/B/D | Unresolved | Above | Between | Below | Above, stroke only | Above, ±2 pp |
|---|---|---:|---|---:|---|---|---|---|---|
| CNC 1 | CIS8 → CIS12 | 3 | 3/7/0 | 0 | 2–5 | 5–8 | 0 | 3–4 | 1–6 |
| CNC 2 | CIS8 → CIS16 | 4 | 5/5/0 | 0 | 4–6 | 4–6 | 0 | 4–5 | 4–7 |
| CNC 3 | CIS8 → M8 | 7 | 8/2/0 | 0 | 5–8 | 2–5 | 0 | 7–8 | 5–8 |
| CNC 4 | CIS8 → M16 | 8 | 8/2/0 | 0 | 7–8 | 2–3 | 0 | 8 | 7–9 |
| CNC 5 | M8 → M16 | — | 1/8/0 | 1 | 0–4 | 6–10 | 0 | 1–3 | 0–4 |
| BabyBio 1 | CIS8 → CIS12 | 4 | 4/4/0 | 2 | 1–9 | 1–9 | 0 | 2–9 | 1–9 |
| BabyBio 2 | CIS8 → CIS16 | 5 | 5/3/0 | 2 | 4–8 | 2–6 | 0 | 5–7 | 3–9 |
| BabyBio 3 | CIS8 → M8 | 7 | 6/1/0 | 3 | 3–10 | 0–7 | 0 | 3–10 | 2–10 |
| BabyBio 4 | CIS8 → M16 | 8 | 6/2/0 | 2 | 4–8 | 2–6 | 0 | 5–8 | 3–10 |
| BabyBio 5 | M8 → M16 | — | 0/7/0 | 3 | 0–6 | 3–10 | 0–4 | 0–5 | 0–6 |

**Specific checks.** The raw center readings for CNC columns 2 and 3 each exceed the reported number by one. In each, a near-upper-line center can change classification under the stroke allowance. In BabyBio column 4, two broad areas of overlapping symbols, one square-like and one diamond-like, lie near the upper boundary. Placing both unresolved observations with their above-line representatives would yield 8/2/0. That illustration is consistent with the text. It does not verify their exact separation. In BabyBio column 5 the upper-right corner is heavily overprinted, the two lines converge and a center touches the lower boundary to visual precision. A symbol tip penetrating a line is insufficient to classify its center.

All eight [§3.3 counts, p. 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC9488908/#s3C) are within the primary reading ranges. No reliable downward crossing is visually established for the first four columns. The statement about no decrements is made for those columns. [§4.1, p. 6](https://pmc.ncbi.nlm.nih.gov/articles/PMC9488908/#s4A) mentions one individually improved child for the maxima comparison without specifying the task in that sentence. The two rightmost panels cannot establish the exact count or a unique child across tasks. No scores or identities were linked across panels.

### How the ranges were constructed

1. Inspect the native grayscale raster at nearest-neighbor magnification. Use the six tick centers per axis at 0, 20, …, 100 rather than the rectangular plot frame, which has margins. In [axis measurements](data/fig3_axes.csv) the spans are 183.94–184.75 pixels horizontally and 123.16–123.58 vertically. Interior tick departures are at most 0.23 and 0.53 pixel, respectively. Each mark and the two curves in its panel share a single axis calibration. A translation shared by the mark and line cancels.
2. Trace the line midpoints through unobscured sections. Use the repeated reference curves **within the same task row** to check occluded segments, without pairing dots across panels. [Line knots](data/fig3_limits.csv) are approximate piecewise-linear readings of the printed reference envelopes. Interpolate between consecutive knots with constant endpoint extension for the sensitivity calculation. They are neither a reconstruction of the original test model nor individual data.
3. Mark visual centers using the geometry of open and filled circles, squares, triangles and diamonds in the legend. Separate overlapping centers only where outlines support distinct locations. Never infer a pairing from rank, drawing order or symbol similarity in another panel. The number of distinct centers is a reading decision. The sensitivity calculation conditions on that decision and does not cover every possible segmentation.
4. For nominal counts compare each center (x,y) directly with the traced upper U and lower L. The stroke case allows a vertical clearance of 2 pp (about 2.46 pixels), covering about half a stroke, centering, residual scale and line tracing. The primary case adds w = 1 pp in **both coordinates** for score rounding and digitization. The wider case uses w = 2 pp. These choices are graphical stress tests. The paper does not specify score quantization closely enough to identify a unique tolerance.
5. Put h = 2 + w for each padded case. A is possible if y + h > U(x − w). D is possible if y − h < L(x + w). B is possible if y − h ≤ U(x + w) and y + h ≥ L(x − w). Equality stays inside for the nominal case, which uses h = w = 0. The intervals are conservative because simultaneous local extremes need not be attainable under a common calibration.
6. [Aggregate tallies](data/fig3_tallies.csv) record A, B, D or a set of possible labels per representative, grouped into counts. For each category, the lower bound counts forced representatives. The upper bound includes all representatives compatible with that category and all unresolved marks eligible for it. Overlap can add A or B in the upper-boundary clusters. In BabyBio column 5 the narrow high-score region can also admit D. These bounds do not require an assumed allocation of the missing centers. [All ranges](data/fig3.csv) also give unrestricted primary upper bounds allowing any category for every unresolved mark. If some observations were never plotted, their classifications cannot be recovered.

### Verification boundary

Run `python3 scripts/fig_read.py` to check map structure, arithmetic, ordering, boundary rules, range nesting and the two generated CSVs. Add `--pdf PATH` to check blue cap positions directly against the specified PMC PDF with Poppler. The optional `--private-picks FILE` compares fresh local, unlinked marker centers with the aggregate tallies. The local CSV must have exactly `task,column,x_px,y_px` in native zero-based image coordinates. Only panel-wide agreement is printed. During this audit the local readings reproduced all ten panel tallies. The private center file is intentionally excluded. A fresh reader may segment overlapping symbols differently. Offline checks cannot independently validate a visual choice, infer missing children or verify the test authors' underlying limits.
