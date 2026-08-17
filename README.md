# Compile to Compress: ICML 2026 Reproduction Audit

This repository tracks a source-pinned, claim-by-claim audit of:

> **Compile to Compress: Boosting Formal Theorem Provers by Compiler Outputs**

The repository is intentionally evidence-first. It contains a deterministic compiler-message insertion toy and a source audit; it does **not** contain the paper's Lean prover models, training pipeline, or benchmark runs.

The repository has the standardized name `icml26-compile-to-compress`; its former name was `icml26-repro-NjbMkeaOKD-compile-to-compress`. The complete audit record is in `CLAIM_EVIDENCE.md`, `SOURCE_AUDIT.md`, `REPORT.md`, and `BRANCH_AUDIT.md`.

| Resource | Link |
| --- | --- |
| Paper | [arXiv:2604.18587](https://arxiv.org/abs/2604.18587) |
| OpenReview submission | [NjbMkeaOKD](https://openreview.net/forum?id=NjbMkeaOKD) |
| Pinned paper PDF | [`evidence/source/arxiv-2604.18587.pdf`](evidence/source/arxiv-2604.18587.pdf) |
| Pinned source archive | [`evidence/source/arxiv-2604.18587-source.tar.gz`](evidence/source/arxiv-2604.18587-source.tar.gz) |

## Current status

**Overall result: inconclusive, scoped to a source audit and bounded toy.** The completed work audits the paper's compiler-feedback framing and runs one bounded fixture for source-line-aware error insertion. It does not establish learned dimensional compression, theorem-prover quality, or any reported benchmark number.

The current compute policy allows local CPU and a local GTX 1050 only. It does not allow Hugging Face upgrades, remote compute, paid compute, or jobs. The machine-readable state records this as `publication_allowed: false`.

The dossier is published and verified. `publication_allowed` is false. A future full reproduction would require the missing Lean, model, dataset, training, and benchmark layers documented in `ENVIRONMENT.md`.

## What the paper does

The paper targets formal theorem proving with Lean. Its central observation is that many syntactically different failed proof programs produce recurring, structured compiler diagnostics. The proposed learning-to-refine framework uses those diagnostics as a compact state representation instead of accumulating the full history of previous proof attempts.

The paper's pipeline has four main parts:

1. **Compiler-conditioned refinement:** combine a failed Lean program with normalized compiler messages inserted at their source lines, then train the prover to analyze and repair the failure.
2. **Cold-start synthesis:** use a base prover to create failed/correct proof pairs and Claude-generated refinement thoughts, with corrected programs validated by Lean.
3. **Expert iteration:** repeatedly run the prover, refine failed attempts, and add successful trajectories to on-policy refinement data.
4. **Tree search:** compare direct generation/BFS, DFS-style refinement, random tree search, and a value-guided tree search that scores refinement states.

The paper evaluates Kimina-8B and Goedel-32B-style provers on MiniF2F, ProofNet, MathOlympiadBench, and PutnamBench. Its reported headline results include 25 PutnamBench problems for Kimina-Value at budget 256, 110 for Goedel-Value at budget 256, and 81.97 MiniF2F-test accuracy for Kimina-Value at budget 64.

## What this repository contains

| Path | Purpose |
| --- | --- |
| `AUTONOMOUS_STATE.json` | Machine-readable phase, compute policy, next action, and bounded outcome |
| `STATUS.md` | Short human-readable audit status |
| `contract/live_claims.json` | Five paper claims with explicit verification status |
| `evidence/source/arxiv-2604.18587.pdf` | Pinned arXiv paper PDF |
| `evidence/source/arxiv-2604.18587-source.tar.gz` | Pinned arXiv source archive |
| `evidence/source/SHA256SUMS` | Checksums for the pinned source artifacts |
| `outputs/claim1_source_audit/summary.json` | Source/CPU feasibility audit for Claim 1 |
| `outputs/claim1_compiler_message_toy/PROTOCOL.md` | Protocol for the bounded compiler-message fixture |
| `outputs/claim1_compiler_message_toy/raw.json` | Raw inserted-versus-appended prompt fixture |
| `outputs/claim1_compiler_message_toy/summary.json` | Bounded toy metrics and scope statement |
| `outputs/claim1_compiler_message_toy/SHA256SUMS` | Checksums for the toy artifacts |
| `src/claim1_compiler_message_toy.py` | Deterministic compiler-message insertion toy |
| `tests/` | Minimal contract and toy checks |
| `CLAIM_EVIDENCE.md` | Claim-to-evidence ledger and production paths |
| `SOURCE_AUDIT.md` | Pinned source hashes and source-location audit |
| `ENVIRONMENT.md` | Compute policy and paper-scale reproduction boundary |
| `REPORT.md` | Final scoped verdict and limitations |
| `CITATION.cff` | Machine-readable citation for the paper |
| `AUTHOR_THANK_YOU.md` | Thank-you note to the paper authors |
| `BRANCH_AUDIT.md` | Public/local branch and commit-attribution audit |
| `claims.json` | Machine-readable claim statuses |
| `EVIDENCE_MANIFEST.json` | Hash manifest for the published audit state |
| `verify_final.py` | Fail-closed local and fresh-clone verifier |

The toy compares two fixed compiler messages inserted after their source lines against the same messages appended as one block. It measures line association and token counts; it is not a learned compressor or a prover.

## Branch inventory

Only one branch is retained publicly and locally:

| Branch | Purpose | Current state |
| --- | --- | --- |
| `main` | Source-pinned Compile to Compress reproduction audit | Contains the pinned paper artifacts, five-claim contract, standardized dossier, and bounded compiler-message toy |

There are no feature, experiment, or results branches at the time of this audit. The branch name is already clean; no `orx`-style rename is needed.

## Claim ledger: what each claim means and how it is produced

The claims below come from `contract/live_claims.json`. They describe paper claims; they are not automatically established by this repository.

| ID | Paper claim | How the paper produces the claim | Evidence currently in this repo | Status |
| --- | --- | --- | --- | --- |
| C1 | Lean compiler outputs act as a lower-dimensional “dimension compressor” for the formal-proof search space. | Normalize compiler diagnostics across failed proof attempts, measure recurring error categories across provers and benchmarks, inject the messages at source lines, and train refinement on the resulting states. | `outputs/claim1_source_audit/summary.json` records a source/CPU audit; `outputs/claim1_compiler_message_toy/` checks only two fixed messages and line alignment. | **Toy/source audit only; full claim unverified** |
| C2 | Goedel-Value solves 110 PutnamBench problems at sampling budget 256, exceeding the cited Goedel-Prover-V2 and Ax-Prover baselines. | Train the refinement-augmented Goedel prover with cold-start synthesis and expert iteration, run value-guided tree search on PutnamBench with budget 256, and count Lean-verified solutions. | No Goedel model, Lean evaluation environment, PutnamBench run, or result table is present. | **Unverified** |
| C3 | Kimina-Value solves 25 PutnamBench problems at budget 256 and leads the reported approximately 8B models. | Train Kimina-Expert on balanced direct/refinement data, run value-guided search with 256 samples, and count verified proofs under the paper's benchmark protocol. | No Kimina model, training data, Lean server, or PutnamBench output is present. | **Unverified** |
| C4 | Value-guided tree search reaches 81.97% MiniF2F-test accuracy, versus 77.46% BFS and 81.15% random search for Kimina. | Generate and verify proofs on the MiniF2F-test split at budget 64, compare BFS/random/value tree policies, and aggregate the fraction of solved problems. | No MiniF2F dataset, prover run, proof artifacts, or accuracy calculation is present. | **Unverified** |
| C5 | Correction probability varies by compiler error type, including 4.04% for `failed to synthesize` and near-zero for `linarith failed`. | Group normalized errors from failed refinement attempts, measure which occurrences are repaired by later verified proofs, and aggregate fix probability by error type. | The pinned source reports the analysis; no independent error corpus or correction run is present. | **Unverified** |

## Reproduction boundary

It is important to distinguish three statements:

1. **Paper-reported:** a method, number, or conclusion appearing in the paper.
2. **Source-audited:** the paper source or a repository artifact has been pinned and inspected.
3. **Reproduced here:** this repository independently ran the relevant experiment and stored verifiable output.

This repository supports the second category and one deliberately bounded piece of the third. It does not support the paper-level theorem-prover or benchmark claims. `REPORT.md` records the final decision and `CLAIM_EVIDENCE.md` gives the claim-by-claim boundary.

```text
verdict: inconclusive
claim 1: deterministic compiler-message insertion toy only
Lean prover executed: no
model training executed: no
benchmark executed: no
```

## Verification commands

From the repository root:

```bash
python3 verify_final.py
python3 src/claim1_compiler_message_toy.py
python3 -m pytest -q tests/test_contract.py tests/test_claim1_compiler_message_toy.py  # if pytest is installed
shasum -a 256 evidence/source/arxiv-2604.18587.pdf
shasum -a 256 evidence/source/arxiv-2604.18587-source.tar.gz
```

The expected artifact hashes are recorded in `evidence/source/SHA256SUMS` and the expected toy hashes in `outputs/claim1_compiler_message_toy/SHA256SUMS`.

## Citation

If this audit or the paper is useful, please cite the paper:

```bibtex
@misc{li2026compile,
  title={Compile to Compress: Boosting Formal Theorem Provers by Compiler Outputs},
  author={Guchan Li and Rui Tian and Hongning Wang},
  year={2026},
  eprint={2604.18587},
  archivePrefix={arXiv},
  primaryClass={cs.LG},
  url={https://arxiv.org/abs/2604.18587}
}
```

## Thank you

Thank you to **Guchan Li, Rui Tian, and Hongning Wang** for making the Compile to Compress paper and its source materials available. The paper offers a useful perspective on compiler feedback as structured state for efficient, verifier-guided theorem proving and provides a clear target for careful reproduction work.
