# Formal proof status and replay

Two clean project builds produced an identical dependency-closed export for **68 named theorem roots**. Six checker executables accepted that export. Their shared inputs and implementation overlap limit independence. The result concerns the [mathematics](ANALYTIC_PROOFS.md). Neither a successful replay nor a mathematically impossible combination of assumptions establishes what analysis the investigators ran.

## Scope

| Topic | Lean roots | Source and main boundary |
|---|---:|---|
| Omnibus statistics and display intervals | 9 | [Squares](lean/Squares.lean) requires a compatible univariate definition for the F-to-eta implication. |
| Covariance and effect definitions | 9 | [Paired](lean/Paired.lean) uses the same paired scale and sample for the standardized-change identity. |
| Single-step adjustment | 6 | [Sidak](lean/Sidak.lean) gives algebra and cutoff rules. Dependence assumptions remain external. |
| Angular transform | 11 | [Angular](lean/Angular.lean) and [Scores](lean/Scores.lean) treat exact constants, a specified transform, length bounds and equal weighting as hypotheses. |
| Distributions | 28 | [Kernel](lean/Kernel.lean), [Fisher](lean/Fisher.lean), [FisherLaw](lean/FisherLaw.lean) and [Student](lean/Student.lean) cover real-degree F for a ≥ 1 and b ≥ 2, and two-sided t with nine degrees. Numerical probability brackets and model choice remain outside Lean. |
| Identification | 5 | [Witnesses](lean/Witnesses.lean) gives synthetic examples with specified matching summaries. |

The [inventory](proof_status.json) contains each elaborated proposition, its parameters and hypotheses, source line, direct constants used by the declaration, transitive axioms, linked paper context and premises outside the proof. [Inventory.lean](lean/Inventory.lean) obtains the terms and dependencies from the imported environment. [scope.json](lean/scope.json) supplies the human-readable paper mapping. The actual Lean source defines the symbols. The only permitted axioms are `propext`, `Classical.choice` and `Quot.sound`. The runner checks each root and inspects the exported axiom declarations separately. No user-defined axioms, proof placeholders, native decision procedures or numerical oracle results are part of the proofs.

## Evidence

- [Run log](logs/lean-replay.json) records UTC times, executable hashes, commands, exits, diagnostics, object and source hashes, export metadata, target lists and negative controls. Builds A and B each produced 285,632,624 bytes with SHA-256 `3f11c4b7f9f86e0639822fc01bced3e28138a6c3c0ba508aaf1e83bd82a99e55`. The export contains 33,026 theorem records including transitive dependencies. Each requested name occurs as a theorem record.
- [Dependency lock](lean/dependencies.json) pins [Lean 4.37.1](https://github.com/leanprover/lean4/tree/6be762c4573d467cf3159beda61a8e74cc269a36), [Mathlib v4.37.1](https://github.com/leanprover-community/mathlib4/tree/58f6e1abecd1dd1ec62c854c5c1d0aa266502bcf), its manifest hash and package revisions. [Environment check](logs/lean-environment.json) compares the 9,409 local Mathlib Lean source files to an existing Git archive bearing the commit resolved for that tag. The other package source trees and shared libraries were fingerprinted. This is a source comparison, without a reproducible rebuild of the compiler, library objects or checker binaries.
- The audit sources and replay code were written for this project. Both clean builds used the same Linux x86-64 host, CPython 3.14.4, Lean distribution, dependency cache, export tool and operating-system caches. Each had an empty output tree and its own project objects. Six checks ran on A after exact export and inventory agreement with B. Replaying B separately would send the same bytes.
- The public repository contains the proof sources, regeneration commands and digests. The large exports include upstream dependencies and are kept outside the public tree. Both are created on replay.

| Executable | Valid export | Deliberately invalid export |
|---|---|---|
| leanchecker | Exit 0, default kernel acceptance | Exit 1, target type mismatch |
| leanchecker-paranoid | Exit 0, default kernel acceptance | Exit 1, target type mismatch |
| lean4lean | Exit 0, 42,980 declarations reported | Exit 1, target type mismatch and diagnostic panic during error reporting |
| nanoda_bin | Exit 0, 44,905 declarations reported, explicit axiom allowlist | Exit 101, definitional-equality assertion failure, without a named mismatch diagnostic |
| con-ron | Exit 0, 42,983 declarations in verified mode | Exit 1, target type mismatch |
| con-leche | Exit 0, 42,983 declarations in verified mode | Exit 1, target type mismatch |

The row counts are the respective programs' own counters. They should not be interpreted as distinct original theorem counts. Both Lean checker binaries identify the default kernel. The two con programs receive the same verified-mode request. All tools share one exporter. The evidence does not imply six unrelated trusted bases.

The export challenge replaces the proof value of `Audit.adjIncreases` with its proposition while preserving the declaration type and other records. No checker accepted that export. The two abnormal diagnostics are recorded explicitly. Separately, four modified source copies changed the CNC effect-size bound, the two-test adjustment direction, an arithmetic mean lower bound and an extrapolated synthetic score. Each original compiled and all four changed copies elicited Lean proof errors before any checksum comparison. During development the harness initially missed Lean's wording for a false decidable proposition. The diagnostic matcher was corrected and the full procedure rerun. The diagnostics in the released log omit stack addresses.

## Replay from a checkout

Use a prepared Linux toolchain root with the following layout. Symlinks to an existing Mathlib package store are sufficient. Dependencies must have their compatible Lean objects available.

```text
TOOLCHAIN/
  lean-4.37.1-linux/bin/      lean, lake, leanexport and all six checkers
  lean-4.37.1-linux/lib/      corresponding Lean runtime
  mathlib4-4.37.1/            source, lake-manifest.json, .lake/build/lib/lean/
  packages/<name>/           each locked dependency, with .lake/build/lib/lean/ as applicable
```

For a standard prepared Mathlib checkout the `packages` directory may point to its `.lake/packages` directory. Run from the audit root, with `TOOLCHAIN` set to the absolute root above and `NEW_DIR` set to a **nonexistent** directory outside the checkout. The runner uses the Python standard library. It executes concurrent builds and checks, and writes three large exports, so plan for at least 1 GB of free disk space plus the external cache and toolchain.

```sh
python3 scripts/replay.py "$NEW_DIR" --toolchain "$TOOLCHAIN"
```

The [runner](scripts/replay.py) constructs a search path from the project directory and the locked dependency locations. It runs Lean directly with two threads per module, exports the selected names via `leanexport Recheck --` followed by the complete sorted root list, inspects the records and reruns the checks and controls. The complete export arguments are under `builds.A.commands` in the log. Outputs include `A/audit.ndjson`, `B/audit.ndjson`, `bad-proof/audit.ndjson`, `replay.json` and `proof_status.json`. The program compares the reproduced proof inventory with the shipped one. Timings, worker IDs and diagnostics can vary. The separate provenance check takes a local Mathlib Git archive whose tar header includes the commit.

```sh
python3 scripts/lean_environment.py "$TOOLCHAIN" "$MATHLIB_ARCHIVE"
```

Compare the result with [lean-environment.json](logs/lean-environment.json). A rebuilt library can yield different binary fingerprints. A package integrity check alone does not rerun the proof kernel or any external checker.
