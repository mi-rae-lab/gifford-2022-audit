# Reproduce this audit

Work from the repository root. The default check needs an ordinary, unoptimized CPython 3.14.4 installation and the standard library only. No network, original PDF or installed Lean is needed for this first layer.

```bash
python3 verify.py
```

It checks the file inventory, independent table locks, derived contrasts, display bounds, figure tallies, citations, abstract, core proof metadata, public-path policy and document links. The proof and numerical evidence is inspected without rebuilding it. Run the mutation suite in a new temporary copy with `python3 scripts/challenge.py`. A change caught only by the outer manifest is recorded separately from content tests. An internal manifest is an integrity aid, not a digital signature.

## Additional layers

Use a clean checkout or extraction. [Packages](requirements.txt) pin the analysis environment. The script below assumes the correct environment is active. The CFF check needs the official [version 1.2.0 JSON schema](https://raw.githubusercontent.com/citation-file-format/citation-file-format/1.2.0/schema.json). The source check requires Poppler and the [PMC file](https://pmc.ncbi.nlm.nih.gov/articles/PMC9488908/pdf/JELAAE-000002-094403_1.pdf) with the SHA-256 in [the version inventory](data/versions.csv). Supply these files independently. They are not included in the release.

```bash
python3 scripts/validate_cff.py "$SCHEMA"
python3 scripts/reconcile.py
python3 scripts/source.py "$PDF"
python3 scripts/fig_read.py --pdf "$PDF"
python3 scripts/numerics.py
python3 scripts/moments.py
Rscript --vanilla scripts/reference.R
python3 scripts/plots.py
python3 verify.py
```

For original PNG bytes use the pinned plotting library with its bundled DejaVu Sans. The tables and graphics regenerate in place. Different text renderers, BLAS, optimizer builds or numerical libraries can change low-order digits or bytes, triggering the immutable manifest. Preserve a pristine comparison copy. [Python/R environment](logs/environment.json) and [R reference values](logs/R.txt) describe the tested host. R was invoked as its base R executable in vanilla slave mode with the script as input. The separate [proof guide](PROOF_STATUS.md) lists the exact Lean layout and dependencies.

```bash
python3 scripts/replay.py "$NEW_DIRECTORY" --toolchain "$TOOLCHAIN"
```

The destination must not yet exist. Both builds share the pinned toolchain and dependency cache, and recompile the local sources independently. See the [proof log](logs/lean-replay.json) for positive checks and deliberately malformed inputs. [Proof inventory](proof_status.json) is the authoritative list of propositions and assumptions.

## Distribution boundary

The ZIP contains the files in the tagged Git tree, excluding Git metadata. Its external checksum is intentionally outside the ZIP. Public verification reports are separate so the commit never depends on its own hash. The checks do not fetch patient records, regenerate individual marker choices, infer missing tests or reproduce a proprietary analysis. General web pages and APIs can change. The tables preserve access status and source positions.

## Mutation evidence

[The disposable-copy log](logs/challenge.json) records clean and restored controls plus 15 single-file changes. Content checks include recomputation, unit and consistency constraints, text anchors, a PNG structure check and an independent proof-source digest. A valid image swapped for a different valid image and a damaged checksum are manifest-only detections. The source digest alone does not validate theorem meaning. Separate Lean controls alter source propositions or proof terms and invoke the actual compiler and proof checkers. See the [scope and exceptions](PROOF_STATUS.md).
