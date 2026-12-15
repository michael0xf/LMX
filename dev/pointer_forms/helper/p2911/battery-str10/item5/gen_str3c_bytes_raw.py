# battery-str10 item 5(b) -- generate str3c_bytes_raw.lmx byte-exactly
# (helper, 5 Dec 2026; request CODER-HELPER-CORPUS-MIGRATION-20261204-13).
#
# LF file; the Observed/main shape of strings2-cases/str3_len_raw.lm3; one raw
# series delimited by three double quotes whose body holds bytes 1 (SOH) and
# 27 (ESC) among text: the body is x<SOH>y<ESC>z = 5 bytes, so the one-series
# length observable is 5.  The control bytes are written RAW (no escaping).
#
#     python3 -I gen_str3c_bytes_raw.py OUT_PATH
import sys

SOH = b"\x01"
ESC = b"\x1b"
Q3 = b'"' * 3

LINES = [
    b"# Z3c probe (helper, 5 Dec 2026): do raw control bytes pass through a raw series?",
    b"# Expect (the one-series rule, K16): the triple fence 3, the body is the value:",
    b"# body x<SOH>y<ESC>z = 5 bytes, length 5.",
    b"(",
    b"    Observed:",
    b"        int: len_raw 0",
    b")",
    b"sub: main ()",
    b"    @: shared node[0]",
    b"    shared\\Observed\\len_raw := length(" + Q3 + b"x" + SOH + b"y" + ESC + b"z" + Q3 + b")",
    b"main()",
]

out = sys.argv[1]
data = b"\n".join(LINES) + b"\n"
with open(out, "wb") as f:
    f.write(data)
print("wrote", out, len(data), "bytes")
sys.stdout.write(repr(data) + "\n")
