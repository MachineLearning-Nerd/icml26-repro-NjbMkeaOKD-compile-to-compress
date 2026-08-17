# Environment and Reproduction Boundary

## Allowed compute

The audit policy for this repository is local CPU and the local GTX 1050 only. It excludes Hugging Face upgrades, Hugging Face Jobs, paid compute, and remote jobs.

## Available local evidence

| Requirement for a paper-scale reproduction | Present here |
| --- | --- |
| Python interpreter for deterministic fixture | Yes |
| Pinned paper PDF and source archive | Yes |
| Lean 4.15.0 and pinned Mathlib | No |
| Kimina-Prover-Distill-8B checkpoint | No |
| Goedel-Prover-V2-32B checkpoint | No |
| Claude-generated training traces | No |
| MiniF2F, ProofNet, MathOlympiadBench, or PutnamBench data | No |
| Training, expert-iteration, or value-function pipeline | No |
| Lean proof-verification logs | No |
| Paper benchmark result tables generated locally | No |

The absence of these dependencies is why C2-C5 remain UNVERIFIED and why C1 is limited to a representation toy.

## Lightweight commands

From the repository root:

~~~bash
python3 verify_final.py
python3 src/claim1_compiler_message_toy.py
python3 -m pytest -q tests/test_contract.py tests/test_claim1_compiler_message_toy.py
~~~

The pytest command is optional and depends on pytest being installed. The fail-closed repository verifier uses only the Python standard library and does not launch training, Lean, or a benchmark.

## Artifact policy

The source archive, PDF, claim contract, toy raw data, toy summary, protocol, and checksums are treated as immutable evidence. Any future full reproduction must add separately identified model, dataset, runtime, proof-log, and aggregation artifacts rather than relabeling this toy as a paper-level result.
