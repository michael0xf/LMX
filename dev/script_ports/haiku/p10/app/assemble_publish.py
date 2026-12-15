"""Splits the port into the three published sources of item 10 (same relative paths as in the repository):

  publish/docs/tools/normalize_lmx_closers_core.lm2                         the shared core: include, byte_at, vpush_char,
                                                                            the p4_* helpers, parts 10-14; no os, no main
  publish/docs/tools/normalize_lmx_closers.lm2                              the command line: parts 20-22 and the platform block
  publish/docs/tools/tests/normalize_lmx_closers/test_normalize_lmx_closers.lm2
                                                                            the test program: parts 30-31 and the platform block

The core is the prefix of the assembled CLI source (assemble_p10.py) up to '# ---- 20_cli.lm2 ----'; the platform
block is the static check's os block. Both mains take the same block with their own entry call.
"""
import re
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
P10 = HERE.parent
ASSEMBLED = Path("C:/Nyasha_Planet/LMX/build2/haiku-ports-20261129/p10/app/normalize_lmx_closers.lm2")
TEST_PARTS = P10 / "test_parts"
PUB = P10 / "publish" / "docs" / "tools"
CORE = PUB / "normalize_lmx_closers_core.lm2"
CLI = PUB / "normalize_lmx_closers.lm2"
TEST = PUB / "tests" / "normalize_lmx_closers" / "test_normalize_lmx_closers.lm2"

assembled = ASSEMBLED.read_text(encoding="utf-8")
marker = "\n# ---- 20_cli.lm2 ----\n"
assert assembled.count(marker) == 1
core = assembled[: assembled.index(marker)]
assert core.count("\nos:\n") == 0 and not re.search(r"^fn: main ", core, re.M), "core must not hold the platform block"
assert core.count("include:") == 1

os_index = assembled.index("\nos:\n")
assert assembled.count("\nos:\n") == 1
cli_body = assembled[assembled.index(marker) + len(marker): os_index]
platform = assembled[os_index + 1:]
assert platform.count("p10_cli(argc, argv)") == 2

driver = (TEST_PARTS / "30_test_driver.lm2").read_text(encoding="utf-8")
cases = (TEST_PARTS / "31_test_cases.lm2").read_text(encoding="utf-8")

for path in (CORE, CLI, TEST):
    path.parent.mkdir(parents=True, exist_ok=True)

# the C include line belongs to the two programs (their main sources), not to the library-style core
include_lines = [line for line in core.split("\n") if line.startswith("include:")]
assert len(include_lines) == 1
include_line = include_lines[0]
core_text = core.replace(include_line + "\n", "", 1)
assert "include:" not in core_text
CORE.write_text(core_text, encoding="utf-8", newline="\n")
CLI.write_text(
    "# normalize_lmx_closers.lm2: the command line of the port. The shared core is normalize_lmx_closers_core.lm2.\n"
    + include_line + "\n\n"
    + cli_body.rstrip("\n") + "\n\n" + platform,
    encoding="utf-8", newline="\n")
TEST.write_text(
    "# test_normalize_lmx_closers.lm2: the test program. The shared core is normalize_lmx_closers_core.lm2.\n"
    + include_line + "\n\n"
    + driver.rstrip("\n") + "\n\n" + cases.rstrip("\n") + "\n\n"
    + platform.replace("p10_cli(argc, argv)", "tc_main(argc, argv)"),
    encoding="utf-8", newline="\n")

for path in (CORE, CLI, TEST):
    names = re.findall(r"^fn: (\w+) ", path.read_text(encoding="utf-8"), re.M)
    print(path.name, "lines", path.read_text(encoding="utf-8").count("\n"), "functions", len(names),
          "duplicates", [n for n, c in Counter(names).items() if c > 1])
