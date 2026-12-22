# What changed when a map changed?

**Conditionally Verified.** The diagram, map settings and displayed scores support comparisons between specific short-term programs. A channel count changes several things together. The study did not measure the number of independent spectral dimensions available to the nervous system. The authors themselves describe the limits of a behavioral measure in [§4.3, p. 7](https://pmc.ncbi.nlm.nih.gov/articles/PMC9488908/#s4C).

## Sample and denominator

[§2.1, p. 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC9488908/#s2A) reports ten children with prelingual deafness, including four girls, with precurved arrays, at least 12 months of CI experience and at least 18 enabled clinical contacts. The introduction uses the narrower description “congenitally deafened.” The paper supplies no additional explicit exclusion list or group of children using straight arrays. One row per child and ten plot symbols support repeated observations **within child**. The number of implanted ears, side tested, unilateral versus bilateral listening, contralateral device use and selection of any test ear are unreported. No independent ear-level sample size can be inferred.

The nominal speech sample is 10. Both maxima tests report 9 degrees of freedom, consistent with 10 complete pairs under the ordinary paired t test. Fractional model degrees of freedom do not establish the effective number of observations or missing-data pattern for each post hoc comparison. The distance analysis has nine imaged children. A family declined postoperative imaging and the missing location remains unknown.

[Table 1, p. 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC9488908/#t1) supports these aggregate arithmetic checks. Sums refer to displayed cells, which can already be rounded.

| Variable | Sum / denominator | Recalculated mean | Printed mean | Displayed range |
|---|---:|---:|---:|---:|
| Implantation age, years | 23.3 / 10 | 2.33 | 2.3 | 1.1–5.8 |
| Enrollment age, years | 116.6 / 10 | 11.66 | 11.7 | 8.5–15.3 |
| Electrode-to-modiolus distance, mm | 4.67 / 9 | 0.5189 | 0.52 | 0.38–0.73 |
| Everyday available contacts | 212 / 10 | 21.2 | 21.2 | 18–22 |
| Everyday maxima | 111 / 10 | 11.1 | 11.1 | 8–14 |

The mean difference of enrollment and implantation ages is 9.33 years. This calendar interval does not measure active use, time since activation or continuity of experience. The device types are CI512, CI532 and CI24RE(CA). Four arrays were entirely in scala tympani (ST), one entirely in scala vestibuli (SV) and four transcalar. The table lists three ST–SV and one SV–ST–SV. The prose counts the last as SV to ST. That matches the first transition only. It omits a return to SV if the labels denote the path along the array. Neither view establishes the raw CT trajectory. An array count and a crossing count are different quantities.

## Program inventory

The intracochlear arrays have 22 physical contacts according to the device specifications for [CI512, p. 62](https://assets.cochlear.com/api/public/content/6ff85faf5add4cd8bd881c0b997f0537#page=64), [CI532, p. 72](https://www.accessdata.fda.gov/cdrh_docs/pdf/P970051S172C.pdf#page=278) and [CI24RE(CA), p. 27](https://assets.cochlear.com/api/public/content/318b55f6a8f54dc1aef86481ca5454fc?v=4119ff6b#page=29). The count excludes extracochlear references. The table describes programmed opportunities under the article's 900 Hz setting. Here *m* counts enabled candidates in a test map and *n* counts selections per frame. The band count describes bands assigned to contacts in the schematic. Internal filter-bank implementation, per-contact event logs and neural dimensionality were not supplied.

| Program | Physical contacts | Available m | Assigned bands | Selected n | Nominal pulse slots/s | Nominal opportunities per contact/s | Measured firing or independent dimensions |
|---|---:|---:|---|---:|---:|---|---|
| CIS4 | 22 | 4 | 4 | 4 | 3,600 | 900 on each enabled contact | Unknown |
| CIS8 | 22 | 8 | 8 | 8 | 7,200 | 900 on each enabled contact | Unknown |
| CIS12 | 22 | 12 | 12 | 12 | 10,800 | 900 on each enabled contact | Unknown |
| CIS16 | 22 | 16 | 16 | 16 | 14,400 | 900 on each enabled contact | Unknown |
| M8, all on 8-of-m | 22 | 18–22 intended | m assumed, no dedicated diagram | 8 | 7,200 | Input-dependent, at most 900 | Unknown |
| M16, all on 16-of-m | 22 | 18–22 | m, 22 illustrated | 16 | 14,400 | Input-dependent, at most 900 | Unknown |

[§2.2, pp. 2–4](https://pmc.ncbi.nlm.nih.gov/articles/PMC9488908/#s2B) calls the four fixed CIS maps and M16 five spatial conditions. [§3.3, pp. 4–5](https://pmc.ncbi.nlm.nih.gov/articles/PMC9488908/#s3C) adds M8 as the other all-on program. Only M16 is explicitly tied to the everyday enabled set in the methods. Describing both as all on and comparing their loudness supports the intention of holding the pool constant. Exact equality of enabled IDs, band edges, levels and test administration for M8 and M16 **Requires Original Data**. Everyday programs used 8–14 maxima, so M8 cannot serve as the everyday program for the whole sample.

For a full schedule of 900 frames per second, the number of slots per second is 900 × n. Over T seconds that would be 900 × n × T. A contact selected in a fraction q of the frames has 900 × q nominal pulses per second if every selection delivers a pulse. Only the sum of selection fractions is prescribed by n. The session duration, individual fractions, gating, currents, pulse delivery and neural responses are unknown. The distinction between frame and selected-channel rates is described in [Transmission of Binaural Cues, section on pulse timing](https://pmc.ncbi.nlm.nih.gov/articles/PMC8785329/). The earlier [cumulative-rate example](https://pmc.ncbi.nlm.nih.gov/articles/PMC4405494/) also gives 8 × 900 = 7,200.

The nominal everyday endpoints are 7,200 and 12,600 slots/s. [§4, p. 5](https://pmc.ncbi.nlm.nih.gov/articles/PMC9488908/#s4) gives those endpoints and 14,400 Hz for M16. [§2.2, p. 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC9488908/#s2B) prints 7,800–12,600 Hz. The 7,800 endpoint is **Contradicted Under Stated Assumptions** of 900 frames/s and eight selections on each full frame. The mechanism behind the wording remains unresolved. A rate per second and the count within a single frame have different units.

## Exact diagram assignments

[Figure 1, p. 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC9488908/#f1) prints the following contact order and frequency edges from low to high. Hertz is implicit. Each successive pair of edges belongs to the corresponding contact. Repeated boundaries on opposite sides of a black gap are listed once. [Machine-readable bands](data/fig1.csv) give all 62 depicted intervals.

| Program | Contact IDs | Consecutive frequency edges |
|---|---|---|
| CIS4 | 20, 14, 8, 2 | 188, 1063, 2063, 4063, 7938 |
| CIS8 | 22, 19, 16, 13, 10, 7, 4, 1 | 188, 438, 688, 1063, 1563, 2313, 3438, 5188, 7938 |
| CIS12 | 22, 21, 19, 17, 15, 13, 11, 9, 7, 5, 4, 3 | 188, 313, 563, 813, 1063, 1313, 1688, 2188, 2813, 3688, 4813, 6188, 7938 |
| CIS16 | 21, 20, 19, 17, 16, 15, 13, 12, 11, 9, 8, 7, 5, 4, 3, 1 | 188, 313, 438, 563, 813, 1063, 1313, 1563, 1813, 2188, 2688, 3188, 3813, 4563, 5438, 6563, 7938 |
| M16 example | 22 down through 1 | 188, 313, 438, 563, 688, 813, 938, 1063, 1188, 1313, 1563, 1813, 2063, 2313, 2688, 3063, 3563, 4063, 4688, 5313, 6063, 6938, 7938 |

The overall 188–7,938 span is fixed while particular electrode allocations differ. For example, E19 covers 438–688 in CIS8, 563–813 in CIS12 and 438–563 in CIS16. The sets are not nested. CIS12 removes E16, E10 and E1 from the CIS8 list while adding other sites. The figure caption describes use of a nearby available electrode when a planned one was clinically disabled, with E2 replacing E1 as the example. The handling of duplicates and the complete maps for fewer than 22 contacts are unknown. The diagram cannot reconstruct delivered frequency assignments for a specific child.

## Interpretation by comparison

| Comparison | Shared feature | Co-varying features |
|---|---|---|
| CIS4 to other CIS, CIS8 to CIS12 or CIS16, CIS12 to CIS16 | Fixed selection rule, nominal channel setting, overall span | Number and positions of contacts, bands, maxima, nominal cumulative rate and possible loudness adjustment |
| CIS16 to M16 | 16 slots/frame and nominal cumulative rate | Candidate pool, dynamic selection, place cues, frequency map, familiarity and possibly levels |
| CIS8 or CIS12 to M16 | Overall input span and nominal frame setting | Strategy, pool, bands, number selected, cumulative rate and familiarity |
| M8 to M16 | Intended same eligible set and n-of-m rule | Twice the nominal selections and total rate, different selection occupancy, possible global upper-level adjustment |
| CIS8 to M8 | Eight slots per frame | Fixed vs dynamic selection, pool, bands and familiarity. Figure 3 column 3 provides individual comparisons only |

The five-map analysis has ten possible unordered pairs per task. The separate paired maxima test shares the M16 label, the displayed percentage means and the CNC RAU mean with the five-map analysis. The BabyBio RAU value differs, 96.6 in §3.2 and 96.2 in §3.3. Whether identical trials, scores and transforms entered both analyses cannot be confirmed. The same children and condition labels give no basis for treating the two analyses as independent replications. The individual panels add no new group p values.

## Stimulus, adaptation and electrical controls

- CNC monosyllables and pediatric AzBio (BabyBio) sentences were presented from one loudspeaker at 0° and 1 m in a single-walled booth. Calibrated speech was 60 dB SPL. The sentence task is identified repeatedly as +5 dB SNR with continuous 20-talker babble in the methods. The abstract groups words and sentences under noise wording. The methods put the noise phrase after the two-item list. The CNC result and axis have no separate SNR label. Neither quiet nor a specific CNC SNR can be verified from this report. Test language, exact list versions and lengths, number of lists and trials, denominator, scoring details and endpoint handling are unreported. A percent-correct axis alone does not resolve those choices.
- The study used a Latin square for task and condition order and brief practice before acute testing. Sequence balance by child, orders for the extra M8 comparison, washout, carryover and learning trajectories remain unknown. M16 shared habitual band assignments and the habitual n-of-m approach, although its 16 maxima exceeded habitual settings. [§4, p. 5](https://pmc.ncbi.nlm.nih.gov/articles/PMC9488908/#s4) explicitly considers familiarity.
- Nine children retained 25 μs pulse duration and one moved from 37 to 25 μs before testing. For a rectangular current phase with amplitude I and duration w, the magnitude of charge in that phase is I × w. This identity requires phase duration, amplitude and waveform conventions. It does not supply net charge per biphasic pulse or total delivered charge. See [Cochlear's pulse-width discussion](https://pronews.cochlear.com/clinical-programing-series-pulse-width/) for engineering context only. The article reports neither waveforms nor contact-specific current histories.
- Upper levels were based on electrically evoked stapedial reflex thresholds and globally matched for loudness. The two n-of-m maps began with levels held fixed, with a possible global upper adjustment on reports of unequal loudness. Lower levels stayed at everyday values. Aided detection was checked at 20–30 dB HL across 250–6000 Hz. Autosensitivity control and adaptive dynamic range optimization remained on. Other front-end features were disabled.
- [§1, p. 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC9488908/#s1) describes excitation spread and unknown neural survival. Neither perceptual loudness matching nor CT placement measures the overlap of neural populations. Peripheral coding, central use, task difficulty, and adaptation can each change speech performance. The observations do not isolate any single mechanism, a minimum contact count, an incremental dose response at 18 through 22, or a long-term clinical effect.
