# Assessment
Pinned `0085a1ff885d6a446369cf73a4430f75af22be55`. Harness verbatim: `SUMMARY pass=29 fail=0 untestable=3`.
Ledger model: seq increments by 1 (`OpenView.cpp:104`), parentHash
links base hash (`OpenView.cpp:106`); tamper breaks linkage.
Replay model: past seq `tefPAST_SEQ` (Transactor.cpp:521), expired
`tefMAX_LEDGER` (:573), duplicate `tefALREADY` (:576), future seq
queued model. Fee burn exact (`ctx_.destroyXRP(fee);` :1420),
cumulative 1000x12=12000 destroyed. Quorum n=100 -> 67, float32
60% floor 61 (ValidatorList.cpp:1934); source comment says 67% is
devnet/testnet, revert 80% mainnet (:1898-1900).
Benchmarks (liboqs 0.16.0, fresh, two runs, `ALL_CHECKS: OK`):
ML-DSA-44 sig 2420B sign median 75.989us verify 29.385us;
ML-DSA-65 sig 3309B sign 119.169us verify 47.191us;
ML-DSA-87 sig 4627B sign 146.690us verify 69.094us;
ML-KEM-512 ct 768B encaps 10.836us decaps 11.958us;
ML-KEM-768 ct 1088B encaps 15.904us decaps 18.568us;
ML-KEM-1024 ct 1568B encaps 20.942us decaps 25.078us.
Candidate performance does not imply in-tree support: lattice hits 0,
KeyType secp256k1/ed25519 only (KeyType.h:28-31).
