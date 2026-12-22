# What an individual crossing means

The [published graphic and counts](https://pmc.ncbi.nlm.nih.gov/articles/PMC9488908/#f3) compare the center of each plotted pair to two curves. A higher score can remain between them. This is an individual retest criterion. A confidence interval for a population mean and an externally meaningful clinical difference address different questions.

| Change | CNC reported above / read range | BabyBio reported above / read range |
|---|---|---|
| C8 → C12 | 3 / 2–5 | 4 / 1–9 |
| C8 → C16 | 4 / 4–6 | 5 / 4–8 |
| C8 → M8 | 7 / 5–8 | 7 / 3–10 |
| C8 → M16 | 8 / 7–8 | 8 / 4–8 |
| M8 → M16 | unspecified by task / 0–4 | unspecified by task / 0–6 |

All counts use a denominator of ten. [Figure audit](FIGURE_AUDIT.md) and [panel table](data/fig3.csv) give the central reads, between-line and below-line counts and sensitivity to stroke, one and two points per axis. Ranges are marginal reading bounds. They are deliberately conservative where marker centers merge with curves. All eight textual counts are possible within them. This is weaker than independently recovering every classification. Section 3.3 reports no decrements for the first four columns. In column five the representative centers suggest one upper crossing on CNC and none on BabyBio. Section 4.1 mentions one child without clearly assigning the statement to one endpoint. It is unsafe to convert this to one child on each task or a cross-task identity.

## What the reference limits used

[Thornton and Raffin (1978), pp. 509–515 and Table 4](https://jontalle.web.engr.illinois.edu/MISC/ReadingGroup.11/Papers/ThortonRaffin78.pdf#page=9) analyzed 4,120 administrations of adult CID W-22 material with 1,030 ears per list, including sublists. Their approximate two-score critical differences use a binomial model and angular stabilization. The table separates lengths 10, 25, 50 and 100. A starting score of 50% on a 50-word test has an inclusive 32–68 range, versus 37–63 for 100. The shape of the plotted CNC limits is consistent with the 50-word example around the middle. W-22 is not a direct pediatric implant CNC reliability sample.

[Spahr et al. (2014), variability analysis, Table 1 and Fig. 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC3971099/) describe 16 pediatric lists of 20 sentences, averaging 138 words (127–150). Context makes individual words dependent. The fitted binomial approximation uses 40 independent items per list. From 50% the one-list range is 35–65, the two-list range 39–61. From 90% they narrow to 80–98 and 83–96. In same-condition single-list validation 385 of 409 comparisons were within limits, including 361 comparisons from 78 adult and 48 from 36 pediatric CI users in the validation set. The authors caution about the extremes above 85% and below 15%. Transfer to these particular maps and +5 dB conditions is uncertain. List counts and denominators per map are absent in Gifford. The drawn curves are audited as printed.

## What would change the interpretation?

Starting scores constrain room for change. Nine children reportedly reached at least 82% on BabyBio M8. The M8 average leaves only 11.2 points to the upper endpoint. Floor compression matters at C4. The repeated panels potentially invite 100 individual decisions, with shared children, repeated baselines and correlated tasks. For illustration only, 100 independent, exactly calibrated two-sided 5% tests under a complete null would yield five expected crossings and probability 1−.95¹⁰⁰ ≈ .994 of at least one. The expected count under exact calibration needs no independence. The probability calculation does. Neither is the observed false-positive rate.

For reliable clinical interpretation obtain authorized, protected list-level correct counts and denominators, repeat sessions per map, equivalent-list and ear records, a prespecified meaningful difference, error control, longer adaptation and outcomes important to children. Keep linkage keys and images private.

For a check on scale, the [traced upper curves](data/fig3_limits.csv) give approximately 97 at a BabyBio baseline of 90 and 100 at a CNC baseline of 94. The one-list and 50-word source tables give 98 and 98. Such small differences illustrate why we do not identify a particular digitized line with the exact original table or resolve a crossing from the edge of a symbol.
