"""Batch 01 texts of class B0 under rule 9 (dev/test_migration/sonnet/RULES.md at 4aa4dc814): the area of the
root code is declared under `const:`, the entry and its column are not changed, `end:` lines are removed (rule 14),
external calls go to `area\\name(...)` (rule 6), `sendMessage` becomes `send` (rule 10), `p: value` into a declared
place becomes `p := value` (rule 11). Comment lines of the header are kept (rule 15).

Reads the base commit with `git show`; writes inside dev/test_migration/haiku/batches/01/tests/l2/.
Usage: python -I -B make_b0_texts.py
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


def cdoor_c_call_one_actual():
    # comment header, lines 1-5; quotes of the removed forms are replaced by the current ones (rule 15)
    head = base_lines("cdoor/c_call_one_actual.lm2")[:5]
    head = [line.replace("`p: c.strdup(s)`", "`p := c.strdup(s)`")
              .replace("`s: c.malloc(4U)`", "`s := c.malloc(4U)`")
              .replace("`e: c.readdir(d)`", "`e := c.readdir(d)`") for line in head]
    assert "`p := c.strdup(s)`" in head[0] and "`s := c.malloc(4U)`" in head[3] and "`e := c.readdir(d)`" in head[4]
    body = [
        'include: "<stdlib.h>"',
        'include: "<string.h>"',
        "const:",
        "    c_strdup_case:",
        "        return: int",
        "        run:",
        '            @char: s "abc"',
        "            @char: p 0",
        "            @char: q 0",
        "            p := c.strdup(s)",
        "            if: p = 0",
        "                return: 80",
        '            if: c.strcmp(p, "abc") != 0',
        "                return: 81",
        "            q := c.malloc(4U)",
        "            if: q = 0",
        "                return: 82",
        "            q[0] := p[2]",
        "            q[1] := (cast: (char) 0)",
        '            if: c.strcmp(q, "c") != 0',
        "                return: 83",
        "            c.free(q)",
        "            c.free(p)",
        "            return: 7",
        'send: exit(exit_code: c_strdup_case\\run(); stdout: ""; stderr: "")',
        "return",
    ]
    write("cdoor/c_call_one_actual.lm2", head + body)


def bits_bit_values():
    head = base_lines("bits/bit_values.lm2")[:4]  # comment header, lines 1-4
    body = [
        "const:",
        "    bits_unsigned_case:",
        "        unsigned: a",
        "        unsigned: b",
        "        int: n",
        "        return: int",
        "        bits:",
        "            unsigned: x a & b",
        "            if: x != 0x00F000F0U",
        "                return: 81",
        "            if: (a | b) != 0xFFF0FFF0U",
        "                return: 82",
        "            if: (a ^ b) != 0xFF00FF00U",
        "                return: 83",
        "            if: (1U << n) != 32U",
        "                return: 84",
        "            if: (a >> 28) != 15U",
        "                return: 85",
        "            if: (1U | 2U ^ 3U & 6U) != 1U",
        "                return: 86",
        "            if: (1U << 2U + 1U) != 8U",
        "                return: 87",
        "            if: 8U >> 1U != 4U",
        "                return: 88",
        "            return: 0",
        "const:",
        "    bits_int_case:",
        "        int: m",
        "        return: int",
        "        ints:",
        "            if: (m & 3) != 2",
        "                return: 89",
        "            if: (m | 1) != 0 - 5",
        "                return: 90",
        "            if: (m ^ m) != 0",
        "                return: 91",
        "            return: 0",
        "const:",
        "    bit_run_case:",
        "        return: int",
        "        run:",
        "            int: r bits_unsigned_case\\bits(0xF0F0F0F0U, 0x0FF00FF0U, 5)",
        "            if: r != 0",
        "                return: r",
        "            r := bits_int_case\\ints(0 - 6)",
        "            if: r != 0",
        "                return: r",
        "            return: 7",
        'send: exit(exit_code: bit_run_case\\run(); stdout: ""; stderr: "")',
        "return",
    ]
    write("bits/bit_values.lm2", head + body)


def os_twins_sub_call_unit():
    head = base_lines("os_twins/sub_call_unit.lm2")[:1]  # comment line 1
    body = [
        "const:",
        "    sub_call_state:",
        "        int: hits 0",
        "const:",
        "    tick_case:",
        "        os_tick:",
        "            sub_call_state\\hits := sub_call_state\\hits + 1",
        "const:",
        "    count_case:",
        "        return: int",
        "        count:",
        "            return: sub_call_state\\hits",
        "tick_case\\os_tick()",
        "tick_case\\os_tick()",
        'send: exit(exit_code: count_case\\count() + 5; stdout: ""; stderr: "")',
        "return",
    ]
    write("os_twins/sub_call_unit.lm2", head + body)


def os_os_select_only():
    head = base_lines("os/os_select_only.lm2")[:8]  # comment lines 1-8
    body = [
        "os:",
        "    win:",
        "        const:",
        "            os_win_case:",
        "                return: int",
        "                os_win_only:",
        "                    return: 4",
        "        const:",
        "            os_common_case:",
        "                return: int",
        "                os_common:",
        "                    return: 3",
        "    default:",
        '        include: "<l2_os_sentinel_missing_header_171.h>"',
        "        const:",
        "            os_common_case:",
        "                return: int",
        "                os_common:",
        "                    return: 9",
        "end: os",
        "int: code (os_win_case\\os_win_only() + os_common_case\\os_common())",
        'send: exit(exit_code: code; stdout: ""; stderr: "")',
        "return",
    ]
    write("os/os_select_only.lm2", head + body)


def os_os_walk_values():
    head = base_lines("os/os_walk_values.lm2")[:6]  # comment lines 1-6
    body = [
        "const:",
        "    State:",
        "        int: last 0",
        "",
        "os:",
        "    win:",
        "        const:",
        "            twice_case:",
        "                int: x",
        "                return: int",
        "                os_twice:",
        "                    int: d x + x",
        "                    return: d",
        "        const:",
        "            mix_case:",
        "                int: a",
        "                int: b",
        "                State: state",
        "                return: int",
        "                os_mix:",
        "                    int: last 0",
        "                    int: t twice_case\\os_twice(a)",
        "                    last := t + b * 10",
        "                    last := last + 1",
        "                    state\\last := last",
        "                    return: last",
        "    default:",
        "        const:",
        "            twice_case:",
        "                int: x",
        "                return: int",
        "                os_twice:",
        "                    int: d 2 * x",
        "                    return: d",
        "        const:",
        "            mix_case:",
        "                int: a",
        "                int: b",
        "                State: state",
        "                return: int",
        "                os_mix:",
        "                    int: last 0",
        "                    int: t twice_case\\os_twice(a)",
        "                    last := t + 10 * b",
        "                    last := last + 2",
        "                    state\\last := last",
        "                    return: last",
        "end: os",
        "",
        "const:",
        "    run_case:",
        "        return: int",
        "        run:",
        "            int: r1 mix_case\\os_mix(3, 4, State)",
        "            int: seen 0",
        "            int: r2 0",
        "            seen := State\\last",
        "            r2 := mix_case\\os_mix(5, 1, State)",
        "            if: seen != r1",
        "                return: 81",
        "            if: r2 != r1 - 26",
        "                return: 82",
        "            return: r1 - 40",
        'send: exit(exit_code: run_case\\run(); stdout: ""; stderr: "")',
        "return",
    ]
    write("os/os_walk_values.lm2", head + body)



def rr2_unit_qualified_merge_root():
    head = base_lines("rr2/unit_rr2_qualified_merge_root.lm2")[:7]  # comment header, lines 1-7
    body = [
        "const:",
        "    Integer:",
        "        int: value 7",
        "const:",
        "    Extra:",
        "        int: more 2",
        "@: a (independent: const: immutable: merge(Integer))",
        "@: b (immutable: merge(Integer; Extra))",
        "@: c (const: merge(Extra))",
        "@: d merge(a; Extra)",
        "@: e merge(b; Extra)",
        "int: code 7",
        "if: a\\value != 7",
        "    code := 81",
        "if: b\\value * 10 + b\\more != 72 || c\\more != 2",
        "    code := 82",
        "if: d\\value * 10 + d\\more != 72",
        "    code := 83",
        "if: e\\value * 10 + e\\more != 72",
        "    code := 84",
        'send: exit(exit_code: code; stdout: ""; stderr: "")',
        "return",
    ]
    write("rr2/unit_rr2_qualified_merge_root.lm2", head + body)

if __name__ == "__main__":
    cdoor_c_call_one_actual()
    bits_bit_values()
    os_twins_sub_call_unit()
    os_os_select_only()
    os_os_walk_values()
    rr2_unit_qualified_merge_root()
    print("written")
