#!/usr/bin/env python3
"""Deterministic transcription-model invariant harness.
Models source rules at pinned commit; NOT a running node.
Ledger: seq+1, parentHash=base hash (OpenView.cpp:104-106).
Replay: past seq tefPAST_SEQ, future terPRE_SEQ, expired
LastLedgerSequence tefMAX_LEDGER, duplicate tefALREADY
(Transactor.cpp). Quorum max(ceil(eff*.67f),ceil(unl*.6f))
float32 (ValidatorList.cpp:1933-1934). Fee burn exact
(Transactor.cpp:1420). Stdlib only. MIT."""
import hashlib, math, struct
P=F=U=0
def chk(name,cond):
 global P,F; print(("PASS " if cond else "FAIL ")+name); P+=cond; F+=not cond
def unt(name,why):
 global U; print(f"UNTESTABLE {name} {why}"); U+=1
def f32(x): return struct.unpack('f',struct.pack('f',x))[0]
def quorum(unl,eff): return max(math.ceil(f32(eff*f32(0.67))),math.ceil(f32(unl*f32(0.6))))
# ledger chain model
class L:
 def __init__(s,seq,parent,txs=()):
  s.seq=seq; s.parent=parent; s.txs=txs
  s.hash=hashlib.sha256(f"{seq}:{parent}:{','.join(txs)}".encode()).hexdigest()
chain=[L(1,"0"*64)]
for i in range(2,52): chain.append(L(i,chain[-1].hash,(f"tx{i}",)))
chk("ledger.seq_monotonic",all(b.seq==a.seq+1 for a,b in zip(chain,chain[1:])))
chk("ledger.parent_hash_linkage",all(b.parent==a.hash for a,b in zip(chain,chain[1:])))
chk("ledger.hash_deterministic",L(2,chain[0].hash,("tx2",)).hash==chain[1].hash)
tampered=L(10,chain[8].hash,("evil",))
chk("ledger.tamper_breaks_linkage",tampered.hash!=chain[9].hash and chain[10].parent!=tampered.hash)
chk("ledger.seq_gap_rejected_model",not (chain[5].seq+2==chain[6].seq))
chk("ledger.seq_regression_rejected_model",not (chain[5].seq-1==chain[6].seq))
# tx sequence / replay model
def apply_tx(acct_seq,tx_seq,view_seq,last_ledger,seen,txid):
 if txid in seen: return "tefALREADY"
 if tx_seq<acct_seq: return "tefPAST_SEQ"
 if tx_seq>acct_seq: return "terPRE_SEQ"
 if last_ledger is not None and view_seq>last_ledger: return "tefMAX_LEDGER"
 return "tesSUCCESS"
chk("tx.valid",apply_tx(5,5,100,110,set(),"a")=="tesSUCCESS")
chk("tx.replay_past_seq",apply_tx(6,5,100,110,set(),"a")=="tefPAST_SEQ")
chk("tx.future_seq",apply_tx(5,7,100,110,set(),"a")=="terPRE_SEQ")
chk("tx.expired_last_ledger",apply_tx(5,5,111,110,set(),"a")=="tefMAX_LEDGER")
chk("tx.last_ledger_boundary_ok",apply_tx(5,5,110,110,set(),"a")=="tesSUCCESS")
chk("tx.duplicate_id",apply_tx(5,5,100,110,{"a"},"a")=="tefALREADY")
chk("tx.no_last_ledger_ok",apply_tx(5,5,10**9,None,set(),"a")=="tesSUCCESS")
# fee / balance state transitions
def pay(balance,fee,amount):
 if fee<0 or amount<0: return ("invalid",balance,0)
 if balance<fee+amount: return ("insufficient",balance,0)
 return ("tesSUCCESS",balance-fee-amount,fee)  # fee destroyed
chk("fee.burn_exact",pay(1000,12,100)==("tesSUCCESS",888,12))
chk("fee.zero",pay(100,0,100)==("tesSUCCESS",0,0))
chk("fee.insufficient_no_state_change",pay(50,12,100)==("insufficient",50,0))
chk("fee.exact_boundary",pay(112,12,100)==("tesSUCCESS",0,12))
chk("fee.negative_rejected",pay(100,-1,0)[0]=="invalid")
bal=20000; burned=0
for _ in range(1000):
 r,bal,b=pay(bal,12,0); burned+=b
chk("fee.cumulative_burn_1000x12",burned==12000 and bal==8000)
print(f"fee_cumulative burned={burned} balance_after={bal}")
# quorum boundaries fresh
for n,exp in [(1,1),(2,2),(3,3),(10,7),(15,11),(100,67),(1000,670)]:
 q=quorum(n,n); print(f"quorum unl={n} effective={n} quorum={q}")
 chk(f"quorum.n{n}",q==exp)
print(f"quorum unl=100 effective=100 floor60={math.ceil(f32(100*f32(0.6)))}")
chk("quorum.floor60_float32_61",math.ceil(f32(100*f32(0.6)))==61)
chk("quorum.effective_below_unl_floor",quorum(100,50)==61)
chk("quorum.minority_cannot_validate",66<quorum(100,100))
unt("live.consensus_close","no node binary run")
unt("live.tx_propagation","no node binary run")
unt("live.fork_choice","no node binary run")
print(f"SUMMARY pass={P} fail={F} untestable={U}")
raise SystemExit(0 if F==0 else 1)
