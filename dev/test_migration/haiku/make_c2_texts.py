"""Class C texts of batch 01, second group: six os-block refusals and the unselected branch (rules 5, 9, 22; Q10).

The refusal expectation (suite row) contains line and column; the new position is the position of the same token in
the new text and is an expectation until the run. Writes inside dev/test_migration/haiku/batches/01/tests/l2/.
Reads the base commit with `git show` only.
Usage: python -I -B make_c2_texts.py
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


def branch_twice_refused():
    head = base_lines("os/os_branch_twice_refused.lm2")[:1]
    body = [
        "os:",
        "    win:",
        "        const:",
        "            os_one_case:",
        "                return: int",
        "                os_one:",
        "                    return: 1",
        "    win:",
        "        const:",
        "            os_one_case:",
        "                return: int",
        "                os_one:",
        "                    return: 2",
        "end: os",
        'send: exit(exit_code: os_one_case\\os_one(); stdout: ""; stderr: "")',
        "return",
    ]
    write("os/os_branch_twice_refused.lm2", head + body)
    # refusal at the second `win:` line, column 5 (base: line 7, column 5)


def duplicate_refused():
    head = base_lines("os/os_duplicate_refused.lm2")[:2]
    body = [
        "os:",
        "    win:",
        "        const:",
        "            os_one_case:",
        "                return: int",
        "                os_one:",
        "                    return: 1",
        "        const:",
        "            os_one_case:",
        "                return: int",
        "                os_one:",
        "                    return: 2",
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
    write("os/os_duplicate_refused.lm2", head + body)
    # refusal at the second os_one_case of the win branch, column 13 (base: line 8, column 9) -- question Q14


def implements_refused():
    head = base_lines("os/os_implements_refused.lm2")[:4]
    body = [
        "const:",
        "    A:",
        "        int: a 3",
        "const:",
        "    B:",
        "        int: b 0",
        "os:",
        "    win:",
        "        const:",
        "            os_take_case:",
        "                B: p",
        "                return: int",
        "                os_take:",
        "                    return: p\\b",
        "    default:",
        "        const:",
        "            os_take_case:",
        "                A: p",
        "                return: int",
        "                os_take:",
        "                    return: p\\a",
        "end: os",
        'send: exit(exit_code: os_take_case\\os_take(A); stdout: ""; stderr: "")',
        "return",
    ]
    write("os/os_implements_refused.lm2", head + body)
    # refusal at the call `os_take_case\\os_take(A)`, line 27, column 23 (base: line 21, column 30)


def item_refused():
    head = base_lines("os/os_item_refused.lm2")[:1]
    body = [
        "os:",
        "    win:",
        "        int: x 3",
        "        const:",
        "            os_one_case:",
        "                return: int",
        "                os_one:",
        "                    return: 1",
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
    write("os/os_item_refused.lm2", head + body)
    # refusal at line 4, column 9: unchanged (the item stays as it is in the win branch)


def second_block_refused():
    head = base_lines("os/os_second_block_refused.lm2")[:1]
    body = [
        "os:",
        "    win:",
        "        const:",
        "            os_one_case:",
        "                return: int",
        "                os_one:",
        "                    return: 1",
        "    default:",
        "        const:",
        "            os_one_case:",
        "                return: int",
        "                os_one:",
        "                    return: 1",
        "end: os",
        "os:",
        "    win:",
        "        const:",
        "            os_two_case:",
        "                return: int",
        "                os_two:",
        "                    return: 2",
        "    default:",
        "        const:",
        "            os_two_case:",
        "                return: int",
        "                os_two:",
        "                    return: 2",
        "end: os",
        'send: exit(exit_code: os_one_case\\os_one(); stdout: ""; stderr: "")',
        "return",
    ]
    write("os/os_second_block_refused.lm2", head + body)
    # refusal at the second `os:` line, column 1 (base: line 12, column 1)


def unselected_invalid():
    head = base_lines("os/os_unselected_invalid.lm2")[:5]
    body = [
        "os:",
        "    win:",
        "        const:",
        "            os_one_case:",
        "                return: int",
        "                os_one:",
        "                    return: 7",
        "    default:",
        '        include: "<l2_no_such_platform_header.h>"',
        '        predef: "l2src/l2_no_such_platform_file.h.lm1"',
        "        define: int l2_not_an_int",
        "        const:",
        "            os_one_case:",
        "                return: int",
        "                os_one:",
        "                    return: os_no_such_method()",
        "        const:",
        "            os_one_case:",
        "                return: int",
        "                os_one:",
        "                    int: v \"text\"",
        "                    NoSuchModel: m",
        "                    return: v",
        "end: os",
        'send: exit(exit_code: os_one_case\\os_one(); stdout: ""; stderr: "")',
        "return",
    ]
    write("os/os_unselected_invalid.lm2", head + body)
    # exit 7 from the win branch: unchanged expectation (runs row, no position)


if __name__ == "__main__":
    branch_twice_refused()
    implements_refused()
    second_block_refused()
    unselected_invalid()
    print("class C second group written")
