"""Assemble the single source of the test program of normalize_lmx_closers (the same core as the CLI).

The CLI source (normalize_lmx_closers.lm2, from assemble_p10.py) is the shared core up to the command line part
('# ---- 20_cli.lm2 ----'); the test program takes that core unchanged, adds the driver and the case table, and the
platform block of the CLI with its main calling tc_main instead of p10_cli.
"""
import re
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = Path("C:/Nyasha_Planet/LMX/build2/haiku-ports-20261129/p10/app/normalize_lmx_closers.lm2")
TEST_PARTS = HERE.parent / "test_parts"
DST = Path("C:/Nyasha_Planet/LMX/build2/haiku-ports-20261129/p10/app/normalize_lmx_closers_test.lm2")

cli = SRC.read_text(encoding="utf-8")
marker = "\n# ---- 20_cli.lm2 ----\n"
assert cli.count(marker) == 1
core = cli[: cli.index(marker)]
os_index = cli.index("\nos:\n")
assert cli.count("\nos:\n") == 1
os_block = cli[os_index + 1:]
assert os_block.count("p10_cli(argc, argv)") == 2
os_block = os_block.replace("p10_cli(argc, argv)", "tc_main(argc, argv)")

driver = (TEST_PARTS / "30_test_driver.lm2").read_text(encoding="utf-8")
cases = (TEST_PARTS / "31_test_cases.lm2").read_text(encoding="utf-8")

text = core + "\n# ---- test program ----\n" + driver.rstrip("\n") + "\n\n" + cases.rstrip("\n") + "\n\n" + os_block
DST.write_text(text, encoding="utf-8", newline="\n")
names = re.findall(r"^fn: (\w+) ", text, re.M)
print("written", DST, "lines", text.count("\n"), "functions", len(names),
      "duplicates", [n for n, c in Counter(names).items() if c > 1])
