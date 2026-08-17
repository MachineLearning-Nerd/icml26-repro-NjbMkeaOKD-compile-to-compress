# Claim-to-Evidence Ledger

This ledger separates what the paper reports, what its pinned source supports, and what this repository independently ran.

Paper: Compile to Compress: Boosting Formal Theorem Provers by Compiler Outputs
Authors: Guchan Li, Rui Tian, and Hongning Wang
OpenReview: NjbMkeaOKD
arXiv: 2604.18587v1
Pinned source archive: evidence/source/arxiv-2604.18587-source.tar.gz

Status vocabulary:

- PAPER_REPORTED: stated in the paper or its tables.
- SOURCE_AUDITED: located in the pinned primary source, but not independently rerun here.
- TOY_SOURCE_AUDIT: checked by a bounded deterministic fixture that does not reproduce the paper-scale experiment.
- UNVERIFIED: the repository lacks the model, data, runtime, or result artifacts needed to test the claim.

| ID | Paper claim | How the paper produces the claim | Evidence in this repository | Status |
| --- | --- | --- | --- | --- |
| C1 | Lean compiler output acts as a lower-dimensional dimension compressor for formal-proof search. | Generate failed Lean proofs on MiniF2F-test and PutnamBench, normalize variable names/tactic states, aggregate recurring error categories, and interpret the many-to-one mapping from programs to diagnostic classes. The learning-to-refine model then conditions on those diagnostics. | The source audit pins sections/setting.tex:1-65 and appendix/compiler.tex:1-82. The deterministic fixture in outputs/claim1_compiler_message_toy/ inserts two fixed messages at their source lines and compares that with appending them. | TOY_SOURCE_AUDIT; the learned compression and benchmark distribution claim is not reproduced. |
| C2 | Goedel-Value solves 110 PutnamBench problems at sampling budget 256. | Build cold-start refinement data from failed/correct Lean pairs, add Claude-generated refinement thoughts, run expert iteration, train a value function from trajectory preferences, and run value-guided tree search with Lean verification on PutnamBench. | The reported table is source-audited at sections/method.tex:6-56 and sections/experiment.tex:52-108. No Goedel model, training data, Lean server, PutnamBench dataset, proof traces, or result aggregation is present. | UNVERIFIED |
| C3 | Kimina-Value solves 25 PutnamBench problems at budget 256 and leads comparable approximately 8B models. | Apply the same cold-start, expert-iteration, and value-guided search pipeline to Kimina-Prover-Distill-8B, then count Lean-verified solutions at the stated budget. | The reported value is source-audited at sections/experiment.tex:34-44 and 61-108. No Kimina checkpoint, training data, Lean evaluation, benchmark split, or proof artifacts are present. | UNVERIFIED |
| C4 | Value-guided tree search reaches 81.97% MiniF2F-test accuracy, above BFS at 77.46% and random search at 81.15%. | Evaluate direct/BFS, iterative refinement/DFS, random tree search, and value-guided tree search on MiniF2F-test with sampling budget 64, then count solved Lean problems and divide by the test split. | The table and protocol are source-audited at sections/experiment.tex:24-50 and 112-158. No MiniF2F data, prover run, search trace, Lean verification log, or independent accuracy calculation is present. | UNVERIFIED |
| C5 | Correction probability depends on compiler error type, including 4.04% for failed-to-synthesize errors and near-zero for linarith failures. | Collect error occurrences from Goedel-Expert on MiniF2F-test-hard, treat each error occurrence independently, count later verified repairs, and aggregate correction probability by normalized error type. | The source protocol and table are source-audited at sections/experiment.tex:215-224 and appendix/experiment.tex:32-65. No held-out error corpus or correction run is present. | UNVERIFIED |

## What the local fixture actually establishes

The local toy has three deliberately narrow observations:

1. Two fixed diagnostics retain a source-line association when inserted after their corresponding program lines.
2. The same diagnostics have zero retained line associations when appended as one block.
3. The generated raw fixture, summary, protocol, and checksums are deterministic and stored under outputs/claim1_compiler_message_toy/.

These observations test the representation boundary described in appendix/method.tex:4-45. They do not show that a neural model learns compression, repairs Lean proofs, or reaches any paper-reported score.

## Overall decision

The repository is published as an evidence-first, scoped audit with:

~~~text
overall_verdict: INCONCLUSIVE_SCOPED_TO_SOURCE_AND_BOUNDED_TOY
publication_allowed: false
C1: toy/source audit only
C2-C5: unverified
~~~

No benchmark score, full-paper reproduction, or author endorsement is claimed.
