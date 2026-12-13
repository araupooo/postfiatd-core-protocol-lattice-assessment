#!/usr/bin/env python3
"""Deterministic inventory: core-protocol anchors + lattice absence.
Usage: inventory.py <checkout-dir>. Stdlib only. MIT."""
import subprocess, sys
ANCHORS = [
 ("ledger_seq_increment","src/libxrpl/ledger/OpenView.cpp","info_.seq = base_->info().seq + 1"),
 ("ledger_parent_hash","src/libxrpl/ledger/OpenView.cpp","info_.parentHash = base_->info().hash"),
 ("quorum_formula","src/xrpld/app/misc/detail/ValidatorList.cpp","std::ceil(effectiveUnlSize * 0.67f)"),
 ("quorum_comment","src/xrpld/app/misc/detail/ValidatorList.cpp","devnet/testnet. For mainnet"),
 ("past_seq","src/xrpld/app/tx/detail/Transactor.cpp","return tefPAST_SEQ"),
 ("max_ledger","src/xrpld/app/tx/detail/Transactor.cpp","return tefMAX_LEDGER"),
 ("already_applied","src/xrpld/app/tx/detail/Transactor.cpp","return tefALREADY"),
 ("fee_burn","src/xrpld/app/tx/detail/Transactor.cpp","ctx_.destroyXRP(fee)"),
 ("keytype","include/xrpl/protocol/KeyType.h","enum class KeyType"),
]
def git(repo,*a):
 r=subprocess.run(["git","-C",repo,*a],capture_output=True,text=True); return r.returncode,r.stdout.strip()
def main():
 repo=sys.argv[1]; rc,head=git(repo,"rev-parse","HEAD")
 if rc: print("FATAL: not a git checkout"); return 1
 print("postfiatd_head:",head)
 pat=r"ml-?dsa|dilithium|ml-?kem|kyber|liboqs|slh-dsa|post.?quantum"
 rc,out=git(repo,"grep","-niE",pat); hits=[l for l in out.splitlines() if l]
 print("lattice_term_hits:",len(hits))
 for h in sorted(hits): print("  hit:",h)
 print("lattice_code_present:","YES" if hits else "NO")
 ok=0
 for label,path,needle in ANCHORS:
  rc,out=git(repo,"grep","-n","-F",needle,"--",path)
  lines=[l for l in out.splitlines() if l]
  print(f"anchor {label}: {lines[0] if lines else 'MISSING'}")
  ok+=bool(lines)
 print(f"anchors_ok: {ok}/{len(ANCHORS)}")
 print("INVENTORY: OK" if ok==len(ANCHORS) else "INVENTORY: FAIL")
 return 0 if ok==len(ANCHORS) else 1
if __name__=="__main__": sys.exit(main())
