# Scoped Audit Report

## Verdict

INCONCLUSIVE_SCOPED_TO_SOURCE_AND_BOUNDED_TOY

This repository is a trustworthy record of what was pinned and checked, not a full reproduction of Compile to Compress. publication_allowed is false.

## Completed checks

- The paper PDF and arXiv source archive are pinned by SHA-256.
- The source archive was inspected as paper source; it contains no executable experiment implementation.
- The five paper claims are represented in contract/live_claims.json and claims.json.
- The source locations and production paths for all five claims are documented.
- A deterministic fixture reproduces the paper's compiler-message boundary format for two fixed messages.
- The fixture preserves line association for both inserted messages and preserves none for the appended control.
- The repository has one public branch, main, with a clean descriptive name.
- The final GitHub state is checked by verify_final.py and a fresh clone.

## Claim outcomes

| Claim | Outcome |
| --- | --- |
| C1 | TOY_SOURCE_AUDIT: two-message insertion fixture only |
| C2 | UNVERIFIED: no Goedel model, Lean run, or PutnamBench artifacts |
| C3 | UNVERIFIED: no Kimina model, Lean run, or PutnamBench artifacts |
| C4 | UNVERIFIED: no MiniF2F prover/search run or accuracy aggregation |
| C5 | UNVERIFIED: no held-out error corpus or correction run |

## Interpretation

The toy supports the narrow statement that line-aware error insertion can be represented deterministically. It does not support the stronger statements that compiler outputs are learned as a lower-dimensional representation, that refinement improves theorem-prover quality, or that any reported benchmark number is independently reproduced.

The repository therefore makes no score claim, no claim of complete implementation, and no claim that the paper authors reviewed or endorsed this audit.
