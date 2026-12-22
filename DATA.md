# Source trail and data dictionary

## Editions and chronology

The target is Gifford et al., *JASA Express Letters* 2, 094403, [DOI 10.1121/10.0013428](https://doi.org/10.1121/10.0013428), [PMID 36182337](https://pubmed.ncbi.nlm.nih.gov/36182337/), [PMC9488908](https://pmc.ncbi.nlm.nih.gov/articles/PMC9488908/). Received 4 May, accepted 26 July, online 16 September 2022. Crossmark showed a current document with no listed update on 22 December 2026. Crossref metadata contained 29 references and no linked update in the record examined. The separate update-filter request was rate limited. We found no correction or retraction notice in the examined record.

We compared publisher HTML, PMC HTML and the journal-formatted [eight-page PMC PDF](https://pmc.ncbi.nlm.nih.gov/articles/PMC9488908/pdf/JELAAE-000002-094403_1.pdf). The initial command-line publisher requests returned 403. Ordinary browser navigation provided the full publisher text. The publisher PDF route opened but a separate cached file could not be exported. No byte identity between two independent PDFs is claimed. [Versions and hashes](data/versions.csv) separate file bytes from rendered text. The two independently downloaded PMC web pages differ in bytes but match after extracting the article and collapsing whitespace. The article title, authors, target means, tests, conflicts and captions agree on inspection. Font encoding can damage signs and ligatures in PDF text extraction. Printed pages and plotted labels were checked visually. No corrigendum or supplementary dataset link was visible in the article. Europe PMC returned hasSuppl = N.

| Article page suffix | Contents |
|---|---|
| 1 | Title, abstract, publication history, footnotes including prior presentation, introduction |
| 2 | Introduction, sample and map construction, pulse duration, everyday rates |
| 3 | Table 1 and both notes, loudness and testing, Figure 1 and caption |
| 4 | Presentation level, model, §§3.1–3.3, Figure 2 and caption |
| 5 | Figure 3 and caption, paired results continued, discussion and start of §4.1 |
| 6 | §4.1 continued, correlations, §4.2 |
| 7 | §4.2 continued, limitations, summary and funding |
| 8 | References 1–29 |

The [2019 CIAP program, M50, printed p. 141](https://ciaphome.org/pdf/CIAP2019ProgramBook.pdf#page=142) identifies Holder, Sunderhaus and Gifford. It describes six children, 4/8/12/16 fixed maps and a nominal 22-electrode condition with 8 or 16 maxima. Peak means were 82% words and 86% sentences. Both maxima contrasts were reported nonsignificant. The journal footnote acknowledges partial prior presentation. The later ten-child paper reports a different CNC maxima decision. There is no basis to call this a replication, isolate individual overlap or attribute the change to a particular cause. Program PDF SHA-256 b3558fd2d34c5e294ba0933359c49edc768f200df0195403312a662dbf55b072, retrieved 2026-12-22 10:48 UTC.

## Data availability search

[Queries, HTTP outcomes and response digests](data/discovery.csv) record DOI and title searches on 22 December 2026. We sought trial and list scores, map and CT records, statistical scripts, post hoc output, protocols and registrations. Successful OSF registration and project title filters, DataCite, Dryad, Figshare and GitHub repository searches returned no target archive. Zenodo title and quoted DOI retry returned zero after an initial server error. Crossref is a relevance search. Its hit count is not an exact-match count. Top title hits yielded the paper and related literature. Europe PMC gave the target record. Vanderbilt's API route failed and the interface returned a shell. A web search on the institution domain for Gifford, number of channels and cochlear implants did not locate an archive. The [author's publication list](https://renegifford.com/peer-reviewed-publications/) identified the work with no data link in that entry (HTML SHA-256 7fe873da995b901cdfe7b1c7d2176612ef38e01b052a871c6e355e8a7f475fbd, 10:48 UTC). Neither this search nor the [forward search](FOLLOWUP.md) establishes nonexistence. No original research files were identified for download or validated. We did not seek access to protected individual records.

## Two readers and reconciliation

Fresh AI contexts A and B were given the same source-only request, independently acquired web material, and received the same unannotated PMC PDF (ec6610b795905047ff3c551eca81fbcce8441b83093c83da09443209112f77fb). Their directories were separate, with instructions against consulting other audits or each other. This was procedural separation in a shared environment. No draft results, prior audit conclusions or numerical checklist were supplied before their respective freezes. The coordinator had the checklist. The readers were told to use English and omit child combinations. Their later specialist work followed their locks.

| Original | UTC lock | Records | SHA-256 |
|---|---|---:|---|
| [A](data/alpha.csv) | 10:39:08 | 198 | b4446b725020e558da825f3c010f4bf8c54ba13af6fe381569132cf6b55c3640 |
| [B](data/extraction_B.tsv) | 10:39:41 | 191 | e7203b6cd13d6308ead4b7b1f8279df8303167a5eeab3a7136ee16b4079a6c56 |

A separates percentage and RAU rows. B pairs them. The [collation script](scripts/reconcile.py) checks the frozen bytes and joins all fourteen pairs, the five Table 1 mean cells, eight bracket symbols and eight individual counts. Both transcripts retain the conflicting statements. No difference in those printed values required choosing a reader. Approximate readings differ in precision. For example, A's BabyBio C8 bar ends are about 56–89 versus B's 56–90. The native-image check gives a center around 73 and SD around 16.5. For BabyBio C4 one reader calls the lower cap invisible and the other records the axis end. We treat the bar as clipped and use the upper arm only. The printed table retains the longer CT path where prose abbreviates it. We did not silently harmonize the two BabyBio M16 values or everyday stimulation rates.

## How to use the files

- [Ledger](data/ledger.csv) holds source fields and crosswalks to A and B, with absolute page suffixes, locators, relations and decimal display boxes. Group inequalities are strict bounds. Test direction is assumed for post hoc analysis. Exact counts and nominal settings are left unexpanded. A or B retains contextual details not duplicated in the long ledger.
- [Means](data/means.csv) keeps main and paired M16 separate even where numerals agree. C denotes CIS and M the all-on maximum. [Contrasts](results/contrasts.csv) gives descriptive subtraction using the indicated analysis. Percentage-point and RAU differences each have conservative display error ±0.10 with one-decimal endpoints. That is not sampling uncertainty.
- [Sample](results/sample.csv) contains only aggregates. The [figure guide](FIGURE_AUDIT.md) links diagram transcriptions and estimated geometry. No row of an identified child's clinical table or coordinate file is distributed.
- [Probability intervals](results/tails.csv), [model examples](results/candidate_check.csv) and [TOST sensitivity](results/equivalence.csv) are calculations. Only the first uses interval-certified fixed probabilities. No fitted output or simulated participant-level dataset is represented as observed data.
- [Citation claims](data/citations.csv) use their own record namespace. [Source access](data/citation_sources.csv) distinguishes full readings, metadata and cached public texts. The figures use the means, contrasts, aggregate panel counts, tails and citation records in that order.
