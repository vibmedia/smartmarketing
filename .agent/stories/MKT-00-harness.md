# MKT-00: the harness is in place

**User and goal:** any agent or person opening smartmarketing finds its rules, limits and gate and can run them.

**EARS:** When `bash tests/ci.sh` is run, the smartmarketing gate shall print one PASS or FAIL line per part and exit 0 only if every part passes.

| TC | Test | Pass when |
|---|---|---|
| MKT-00-TC01 | `python3 -I tests/check_harness.py` | exit 0 |
| MKT-00-TC02 | planted breaks (`--selftest`) | every one is seen failing |
