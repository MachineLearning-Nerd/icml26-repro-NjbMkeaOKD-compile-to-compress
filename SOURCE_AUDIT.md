# Source Audit

## Pinned primary source

| Artifact | SHA-256 | Scope |
| --- | --- | --- |
| evidence/source/arxiv-2604.18587.pdf | 4a61527c2b583532987e7c1cff9e349df39dbbd35f9a5c548f515b2d8ae1fc8e | Pinned paper PDF |
| evidence/source/arxiv-2604.18587-source.tar.gz | abb7b8f94ad667071ea8a78a6a497e5eb3c57a494bfbbd21ea80df92f90cb6a2e | Pinned arXiv source archive |

The archive contains 24 regular source members and 3 directory entries. Its 00README.json records TeX Live 2025 and pdflatex as the paper build metadata. No archive member is executable, and the archive contains paper source, styles, bibliography, and figures rather than a theorem-prover implementation or experiment runner.

## Source locations used by the ledger

| Member | SHA-256 | Relevant content |
| --- | --- | --- |
| main.tex | 64f82edefad4626bbb04e1c50a30d4aaf96fba59b76a757c7f287d380b8a92e3 | Title, authors, abstract, and paper-level framing |
| sections/setting.tex | 766799c29ecbe19d62f09dfd2a83fed2703338fabe2d89746b357de01ebb9be5 | Compiler-to-error-category mapping and dimension-compressor argument |
| sections/method.tex | e1829a508a87c600601928f6f87110cf3d9d1bfd9c55dd3565e8e3f96ecc2ac7 | Cold-start synthesis, expert iteration, and search strategies |
| sections/experiment.tex | 5ef472274a9a81de5edb3f4fbb206bde6a5150121ed7796b85011345e8d0ae27 | Main benchmark tables, budgets, datasets, and error analysis |
| appendix/compiler.tex | 97984150dd0e08c9ca4a2a30a7f7afc2a92187915e145380b46ebbf65059ebd9 | Normalized compiler-error distributions |
| appendix/method.tex | 220593fbed9ebb54d7e2fcb2eacb8207f968015bd7056af6ec255c77b872f6d4 | Error insertion, training prompts, and supervision construction |
| appendix/experiment.tex | c69f0d9f58e2c05577d45e834045853fbfc15b7e72954e39ae5548fa6a101912 | Energy-distance test, Kimina error analysis, and Claude/SFT ablations |

Line numbers in CLAIM_EVIDENCE.md refer to the extracted members of this pinned archive. They are source-audit pointers, not proof that the reported experiments ran locally.

## Paper production path

The paper's reported results require all of the following layers:

1. Lean proof problems and a pinned Mathlib/Lean environment.
2. Kimina and Goedel base prover checkpoints.
3. Compiler execution to produce line-aware normalized diagnostics.
4. Cold-start data synthesis, including failed/correct proof pairs and Claude-generated refinement explanations.
5. Expert iteration and value-function training from refinement trajectories.
6. Test-time tree search and Lean verification on multiple benchmark splits.
7. Aggregation of verified proofs into the reported rates and solved counts.

This repository contains only the pinned paper source, the claim contract, a source audit, and a deterministic representation toy. Layers 1-7 are not independently reproduced here.

## Source versus local evidence

The paper source is primary evidence for what the authors describe and report. The local toy is independent evidence only for the narrow insertion-versus-append representation behavior. The two evidence classes must not be conflated.
