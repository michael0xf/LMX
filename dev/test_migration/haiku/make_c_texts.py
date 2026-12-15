"""Class C texts of batch 01 (refusals) under rules 9, 22 and 5, written with new line:col for the refusal expectation.

The expectation of a refusal contains line and column of the refusal (the suite row), so the new position is the
position of the same token in the new text. It is marked as expectation until the run (Sonnet, SONNET-04/06).
Writes inside dev/test_migration/haiku/batches/01/tests/l2/. Reads the base commit with `git show` only.
Usage: python -I -B make_c_texts.py
"""
import subprocess
from pathlib import Path

REPO = Path("C:/Nyasha_Planet/LMX")
BASE = "2b3f59f0a"
OUT = REPO / "dev/test_migration/haiku/batches/01/tests/l2"


def base_lines(path):
    data = subprocess.run(["git", "-C", str(REPO), "show", f"{BASE}:tests/l2/{path}"],
                          capture_output=True, check=True).stdout.decode("utf-8")
    return data.split("\n")


def write(path, lines):
    target = OUT / path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(("\n".join(lines) + "\n").encode("utf-8"))


def bits_mixed_refused():
    head = base_lines("bits/bit_mixed_refused.lm2")[:1]  # comment line 1
    body = [
        "const:",
        "    bit_mixed_case:",
        "        return: int",
        "        run:",
        "            unsigned: a 12U",
        "            int: b 10",
        "            if: (a & b) != 8U",
        "                return: 1",
        "            return: 7",
        'send: exit(exit_code: bit_mixed_case\\run(); stdout: ""; stderr: "")',
        "return",
    ]
    write("bits/bit_mixed_refused.lm2", head + body)
    # refusal at line 8, column 17 (base: line 5, column 9)


def bits_reference_refused():
    head = base_lines("bits/bit_reference_refused.lm2")[:1]  # comment line 1
    body = [
        "const:",
        "    bit_reference_case:",
        "        @char: p",
        "        return: int",
        "        run:",
        "            if: (p & 1U) != 0U",
        "                return: 1",
        "            return: 7",
        'send: exit(exit_code: bit_reference_case\\run("x"); stdout: ""; stderr: "")',
        "return",
    ]
    write("bits/bit_reference_refused.lm2", head + body)
    # refusal at line 7, column 13 (base: line 3, column 5)


def os_unknown_name_refused():
    head = base_lines("os/os_unknown_name_refused.lm2")[:2]  # comment lines 1-2
    body = [
        "os:",
        "    win:",
        "        const:",
        "            os_one_case:",
        "                return: int",
        "                os_one:",
        "                    return: os_helper()",
        "    default:",
        "        const:",
        "            os_one_case:",
        "                return: int",
        "                os_one:",
        "                    return: 1",
        "end: os",
        'send: exit(exit_code: os_one_case\\os_one(); stdout: ""; stderr: "")',
        "return",
    ]
    write("os/os_unknown_name_refused.lm2", head + body)
    # refusal at line 9, column 29 (base: line 6, column 21)


def os_branch_head_refused():
    head = base_lines("os/os_branch_head_refused.lm2")[:1]  # comment line 1
    body = [
        "os:",
        "    win:",
        "        const:",
        "            os_one_case:",
        "                return: int",
        "                os_one:",
        "                    return: 1",
        "    linux:",
        "        const:",
        "            os_one_case:",
        "                return: int",
        "                os_one:",
        "                    return: 1",
        "end: os",
        'send: exit(exit_code: os_one_case\\os_one(); stdout: ""; stderr: "")',
        "return",
    ]
    write("os/os_branch_head_refused.lm2", head + body)
    # refusal at line 9, column 5 (base: line 7, column 5)


if __name__ == "__main__":
    bits_mixed_refused()
    bits_reference_refused()
    os_unknown_name_refused()
    os_branch_head_refused()
    print("class C texts written")
