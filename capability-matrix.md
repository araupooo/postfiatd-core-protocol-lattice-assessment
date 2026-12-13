# Capability matrix
| Capability | Status | Evidence |
|---|---|---|
| Ledger seq/parent-hash invariants (model) | SUPPORTED | harness PASS ledger.* |
| Replay/expiry/duplicate rejection (model) | SUPPORTED | harness PASS tx.* |
| Fee burn arithmetic (model) | SUPPORTED | harness PASS fee.* |
| Quorum boundary (model) | SUPPORTED | harness PASS quorum.* |
| ML-DSA candidate sign/verify | SUPPORTED | benchmark.log round_trip OK |
| ML-KEM candidate encaps/decaps | SUPPORTED | benchmark.log round_trip OK |
| In-tree lattice protocol support | UNSUPPORTED | lattice_term_hits 0 |
| Live consensus close/fork choice | UNTESTABLE | no node run |
| Cross-machine timing | UNTESTED | single machine |
