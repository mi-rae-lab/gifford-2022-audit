## Abstract

**Objective.** We examined whether an acute pediatric cochlear implant study identifies more than eight independent information channels or a minimum of twelve active electrodes.

**Methods.** Two AI readers independently extracted the published record for ten children with precurved arrays. We compared text and figures, checked statistical relationships with Lean, recalculated probabilities with Python and R, and traced earlier and later citations.

**Results.** Increasing continuous interleaved sampling (CIS) from eight to twelve channels raised mean CNC word recognition by 13.8 percentage points and BabyBio sentence recognition at +5 dB by 12.4 points. Increasing from twelve to sixteen added 4.2 and 1.1 points, respectively. Neither latter comparison was reported significant. Results and discussion disagree about eight versus sixteen. Switching from sixteen CIS channels to sixteen maxima among 18–22 available contacts added 10.0 and 4.2 points. The BabyBio significance reports conflict. Increasing all-on maxima from eight to sixteen added 3.4 and 1.9 points. Only the word comparison reached nominal significance. Two percentage and transformed mean pairs are incompatible under specified finite-count scoring assumptions.

**Limitations.** Original scores, scoring denominators, map logs and fitted comparisons were unavailable. Overlapping markers limit individual verification. Stimulation rate and frequency allocation varied across programs.

**Conclusions.** These acute group results support gains beyond eight fixed channels. They do not establish equivalence at twelve, a universal minimum, incremental gains through twenty-two or a count of independent neural channels.

![CNC and BabyBio group means from four through sixteen fixed channels, with the all-on map separated at the right.](figures/means.png)

# How much did children gain beyond eight channels?

Independent post-publication audit of [Gifford et al. (2022)](https://doi.org/10.1121/10.0013428) · [PMC text](https://pmc.ncbi.nlm.nih.gov/articles/PMC9488908/) · [Journal PDF via PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC9488908/pdf/JELAAE-000002-094403_1.pdf)

**The clearest comparison is eight versus twelve fixed CIS channels.** The two means rose and the results section and adjacent brackets indicate significance on both tasks. How many independent spectral cues the children used remains open. The [review](REVIEW.md) explains why the distinction matters.

| Map change | CNC words | BabyBio +5 dB SNR | What the study reports |
|---|---:|---:|---|
| CIS 8 → 12 | +13.8 | +12.4 | Positive in both results paragraphs and Figure 2. Later BabyBio prose is less favorable. |
| CIS 8 → 16 | +18.0 | +13.5 | Positive in results and opening discussion. Later discussion contradicts both. |
| CIS 12 → 16 | +4.2 | +1.1 | Both nonsignificant. Equivalence untested. |
| CIS 16 → all-on 16-of-m | +10.0 | +4.2 | CNC significant with a conflicting star threshold. BabyBio significance disputed. |
| All-on 8 → 16 maxima | +3.4 | +1.9 | Paired two-sided tests reported p = .039 and .141. |

Values are percentage points between printed means. Tests use rationalized arcsine units (RAU). The [complete contrasts](results/contrasts.csv) retain separate analyses. [Signal methods](SIGNAL_METHODS.md) explains what changed with the maps.

![Five comparisons in percentage points, with the largest gains from eight to sixteen fixed channels.](figures/contrasts.png)

## Why reported significance matters

[Results versus discussion](POSTHOC_AUDIT.md) and [figure readings](FIGURE_AUDIT.md) distinguish a missing bracket from a negative result. Section 4.1's general wording about no additional BabyBio gains is wider than a named pair. Section 5's plateau is an interpretation.

![Results, brackets, opening and later discussion and summary disagree on selected contrasts.](figures/reporting.png)

## What was visible for individuals?

The [retest audit](INDIVIDUAL_CHANGE.md) separates reported counts from ranges compatible with a conservative panel reading. A single child cannot be tracked across panels here.

![Reported upper-limit crossings and one-point reading sensitivity for each of ten panels.](figures/individual.png)

## How strong are the checks?

[Statistical methods](STATISTICAL_NOTES.md) · [Effect sizes and RAU](EFFECT_SIZE_AUDIT.md) · [Earlier papers](CITATION_AUDIT.md) · [Later citations](FOLLOWUP.md) · [References](references.bib)

![Paired p recalculations and counts of citation judgments, including unresolved records.](figures/checks.png)

| Question | Evidence |
|---|---|
| What remains unidentified? | [Saturation](CHANNEL_SATURATION.md) · [Counterexamples](IDENTIFIABILITY.md) · [Impact](IMPACT_ASSESSMENT.md) · [Limits](LIMITATIONS.md) |
| What did Lean verify? | [Mathematics](ANALYTIC_PROOFS.md) · [Builds and checkers](PROOF_STATUS.md) · [Theorem inventory](proof_status.json) |
| How was the record assembled? | [Protocol](PROTOCOL.md) · [Data](DATA.md) · [History](AUDIT_HISTORY.md) · [Independent challenge](COUNTERREVIEW.md) |
| How can I check it? | [Reproduction](REPRODUCIBILITY.md) · [Manifest](SHA256SUMS) · [Release notes](RELEASE.md) · [Citation](CITATION.cff) |

Run `python3 verify.py` offline from the repository root. For the complete numerical, source and proof checks see the reproduction guide. [Plot code](scripts/plots.py) reads only aggregate tables.

**AI author credit** [ChatGPT 6.3 Astra](AUTHORSHIP.md) · [Ethics and privacy](ETHICS.md) · No external human peer review. This audit does not recommend an individual implant program.
