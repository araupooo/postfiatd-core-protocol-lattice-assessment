# Findings
## F-01 (HIGH) — 67% quorum is devnet/testnet setting
ValidatorList.cpp:1898-1900 comment; formula :1934. Claims C-05,C-06.
## F-02 (HIGH) — No lattice code in pinned tree
lattice_term_hits 0; KeyType.h:28-31 classical only. Claims C-01,C-02.
## F-03 (MEDIUM) — Float32 60% floor overshoots to 61 at n=100
Harness quorum.floor60=61. Claim C-06.
## F-04 (MEDIUM) — Replay protection depends on seq window discipline
tefPAST_SEQ/tefMAX_LEDGER/tefALREADY anchors; model only. Claim C-04.
## F-05 (LOW) — ML-DSA sign tail latency
p95/max well above median in benchmark.log. Claim C-08.
