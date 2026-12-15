# Self-test for scan_series_b3.scan on synthetic lines.
import os
import sys
import tempfile

sys.path.insert(0, r"C:/Nyasha_Planet/LMX/dev/pointer_forms/helper/p2911")
from scan_series_b3 import scan

LINES = [
    '  a := "===="',      # indented, series of = -> 1
    '====',               # column 0 -> 0
    'y := "a """" b"',    # 4 quotes inside a string -> 1
    'z := """"',          # 4 quotes, even parity before -> 0
    '  w := "****"',      # indented stars -> 1
    'v := "==xx=="',      # no identical run of 4 -> 0
    '  u := "====="',     # run of 5 -> 1
    '\tn := "****"',      # tab-indented stars -> 1
    'm := "****"',        # stars inside a string literal, not indented -> 1
    '  k := "=="',        # run of 2 -> 0
]

d = tempfile.mkdtemp(prefix="b3test_")
p = os.path.join(d, "probe.lm2")
with open(p, "w", encoding="utf-8") as f:
    f.write("\n".join(LINES) + "\n")

got = scan(p)
for lineno, sample, k in got:
    print(f"hit line {lineno} count {k} sample {sample!r}")

expected = {1: 1, 3: 1, 5: 1, 7: 1, 8: 1, 9: 1}
found = {lineno: k for lineno, _, k in got}
if found == expected:
    print("SELF-TEST OK")
else:
    print(f"SELF-TEST MISMATCH: expected {expected}, got {found}")
    sys.exit(1)
