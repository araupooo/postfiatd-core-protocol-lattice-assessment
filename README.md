# Core-protocol security and lattice-engine assessment

Pinned upstream postfiatd: `0085a1ff885d6a446369cf73a4430f75af22be55`. Candidate library liboqs 0.16.0
(commit `5a1a854b0dc9f2141bdc771c555ee60c37950183`, asserted in CI).
Scope: consensus/ledger-close invariants, transaction-validation
paths, ML-DSA/ML-KEM candidate benchmarks. The pinned tree contains
no lattice code (`lattice_term_hits: 0`); benchmarks measure the
candidate library, not in-tree protocol support. Invariant harness is
a deterministic transcription model, not a running node; live
behaviour is UNTESTABLE.

## Published links
- Repository: https://github.com/araupooo/postfiatd-core-protocol-lattice-assessment
- Assessment: https://raw.githubusercontent.com/araupooo/postfiatd-core-protocol-lattice-assessment/main/assessment.md
- Capability matrix: https://raw.githubusercontent.com/araupooo/postfiatd-core-protocol-lattice-assessment/main/capability-matrix.md
- Claim-evidence index: https://raw.githubusercontent.com/araupooo/postfiatd-core-protocol-lattice-assessment/main/claim-evidence-index.md
- Inventory: https://raw.githubusercontent.com/araupooo/postfiatd-core-protocol-lattice-assessment/main/interface-inventory.md
- Fresh-clone transcript: https://raw.githubusercontent.com/araupooo/postfiatd-core-protocol-lattice-assessment/main/fresh-clone-transcript.md
- SHA-256 manifest: https://raw.githubusercontent.com/araupooo/postfiatd-core-protocol-lattice-assessment/main/SHA256SUMS
- Harness output: https://raw.githubusercontent.com/araupooo/postfiatd-core-protocol-lattice-assessment/main/outputs/harness.log
- Benchmark output: https://raw.githubusercontent.com/araupooo/postfiatd-core-protocol-lattice-assessment/main/outputs/benchmark.log
- CI: https://github.com/araupooo/postfiatd-core-protocol-lattice-assessment/actions

## Reproduce
`python3 scripts/verify_digests.py`
`python3 scripts/inventory.py <pinned-checkout>` (diff outputs/inventory.log)
`python3 scripts/harness.py` (diff outputs/harness.log)
`LIBOQS_BUILD=<liboqs-build> python3 scripts/run_benchmarks.py 1`
Primary digest = SHA-256 of the `SHA256SUMS` file itself, recorded
in `manifest.json`. Timing is single-machine; CI compares verdicts
and sizes, never timings.
