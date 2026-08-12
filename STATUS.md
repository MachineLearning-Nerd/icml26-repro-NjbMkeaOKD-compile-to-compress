# Status

- OpenReview ID: `NjbMkeaOKD`
- Claim contract: 5 claims / 10 points
- Current phase: Claim 1 source/CPU feasibility audit complete — **inconclusive**.
- Source: arXiv:2604.18587, archive/PDF pinned in `evidence/source/`.
- Compute policy: local CPU/local GTX 1050 only; no HF cpu-upgrade, Jobs, paid, or remote compute.
- Claim 1: compiler-output/dimension-compressor framing audited only; no trained prover or benchmark run.
- Next: independently review the compiler-message toy against the literal dimension-compressor claim.
- Claim 1 Attempt 2: **toy**. A deterministic bounded fixture implements the source Appendix's `<error>`/`</error>` compiler-message insertion and identifier masking, comparing source-line alignment against appending. It retains raw transformed prompts, protocol, hashes, and controls. It does not test learned dimensional compression, a prover, or any benchmark. Evidence: `outputs/claim1_compiler_message_toy/`.
