# Claim-evidence index
| ID | Claim | Label | Evidence |
|---|---|---|---|
| C-01 | No lattice code in pinned tree | SOURCE | lattice_term_hits 0 inventory.log |
| C-02 | KeyType classical only | SOURCE | KeyType.h:28-31 |
| C-03 | Ledger seq/parent-hash model holds | HARNESS | PASS ledger.* harness.log |
| C-04 | Replay/expiry/duplicate model | HARNESS | PASS tx.* harness.log |
| C-05 | 67% devnet/testnet comment | SOURCE | ValidatorList.cpp:1898-1900 |
| C-06 | Quorum n=100->67 floor61 | HARNESS | quorum lines harness.log |
| C-07 | Fee burn exact cumulative | HARNESS | fee_cumulative burned=12000 |
| C-08 | ML-DSA/ML-KEM candidate medians | HARNESS | benchmark.log |
| C-09 | Live consensus behaviour | UNTESTABLE | no node run |
| C-10 | Other commits | UNSUPPORTED | only pinned assessed |
| C-11 | Cross-machine timing | UNTESTED | single machine |
