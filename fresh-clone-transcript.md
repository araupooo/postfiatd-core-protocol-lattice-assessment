# Fresh-clone reproduction transcript

Method: pack copied to clean directory, harness and inventory re-run there; CI performs fresh fetch of pinned postfiatd and liboqs build.

```sh
cp -r <pack> /tmp/fresh-pack
cd /tmp/fresh-pack
python3 scripts/harness.py > /tmp/fh.log; echo exit=$?  # exit=0
diff outputs/harness.log /tmp/fh.log  # byte-identical
python3 scripts/inventory.py <postfiatd-at-0085a1f> > /tmp/fi.log
diff outputs/inventory.log /tmp/fi.log  # byte-identical
python3 scripts/verify_digests.py  # exit=0
```

Output SHA-256 (full):
```
cddc86f3abee80cd42dfa0ed47803e6780c54031660f3747dca4e80fb39be04a  outputs/harness.log
9134d1b0017ea5d09fcaffcd244898cbe9120e82787ee08b0f748bf4bc936bb2  outputs/inventory.log
5eabf5e08b7dce8b4eed5575daf83508ea9b9c05a5bd3748ffdfa727dcff9c0b  outputs/benchmark.log
371734e4903a6f42c2cc09bafa3ae8d5d59266f0a1d68f8b41f14da1134d481d  outputs/benchmark-run2.log
```
Primary digest is SHA-256 of SHA256SUMS, deliberately not embedded here (this file is covered by SHA256SUMS).
