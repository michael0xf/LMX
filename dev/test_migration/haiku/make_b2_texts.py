"""Batch 02 texts (tests/l2): the translated pairs of the remaining part 6, rules 9, 11, 14, 21, 22, 25, 26, 28, 29.

Writes batches/02/tests/l2/<path> (translated texts) and batches/06/selfbuild/tests/<path> (copies whose code is the
same as the tests/l2 text). The copies are written only where the selfbuild original has the same code (rule 11 `:=`
and `send` are the only differences, see pairs06.py). Reads the base commit 2b3f59f0a with `git show` only.
Usage: python -I -B make_b2_texts.py
"""
import subprocess
from pathlib import Path

REPO = Path("C:/Nyasha_Planet/LMX")
BASE = "2b3f59f0a"
OUT = REPO / "dev/test_migration/haiku"
L2_OUT = OUT / "batches/02/tests/l2"
SELF_OUT = OUT / "batches/06/selfbuild/tests"


def base_lines(path):
    data = subprocess.run(["git", "-C", str(REPO), "show", f"{BASE}:tests/l2/{path}"],
                          capture_output=True, check=True).stdout.decode("utf-8")
    return data.split("\n")


def write(path, lines):
    target = L2_OUT / path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(("\n".join(lines) + "\n").encode("utf-8"))


def implements():
    head = base_lines("os/os_implements.lm2")[:4]
    body = [
        "const:",
        "    A:",
        "        int: a 3",
        "        int: b 4",
        "const:",
        "    B:",
        "        int: a 0",
        "os:",
        "    win:",
        "        const:",
        "            take_case:",
        "                B: p",
        "                return: int",
        "                os_take:",
        "                    return: p\\a + 4",
        "    default:",
        "        const:",
        "            take_case:",
        "                A: p",
        "                return: int",
        "                os_take:",
        "                    return: p\\b + 3",
        "end: os",
        'send: exit(exit_code: take_case\\os_take(A); stdout: ""; stderr: "")',
        "return",
    ]
    write("os/os_implements.lm2", head + body)


def signatures_differ():
    head = base_lines("os/os_signatures_differ.lm2")[:5]
    body = [
        "os:",
        "    win:",
        "        const:",
        "            size_case:",
        "                int: n",
        "                return: int",
        "                os_size:",
        "                    return: n",
        "        const:",
        "            pair_case:",
        "                int: n",
        "                size_t: k",
        "                return: int",
        "                os_pair:",
        "                    return: n + (cast: (int) k)",
        "        const:",
        "            check_case:",
        "                int: n",
        "                return: int",
        "                os_check:",
        "                    throws: Bad",
        "                    if: n < 0",
        "                        throw: Bad(n)",
        "                    return: n",
        "    default:",
        "        const:",
        "            size_case:",
        "                int: n",
        "                return: unsigned",
        "                os_size:",
        "                    return: (cast: (unsigned) n)",
        "        const:",
        "            pair_case:",
        "                size_t: k",
        "                int: m",
        "                return: int",
        "                os_pair:",
        "                    return: m",
        "        const:",
        "            check_case:",
        "                char: c",
        "                return: int",
        "                os_check:",
        "                    return: 0",
        "end: os",
        "int: a size_case\\os_size(3)",
        "int: b pair_case\\os_pair(2 1)",
        "int: code (a + b + 1)",
        'send: exit(exit_code: code; stdout: ""; stderr: "")',
        "return",
    ]
    write("os/os_signatures_differ.lm2", head + body)


def throws():
    head = base_lines("os/os_throws.lm2")[:2]
    body = [
        "os:",
        "    win:",
        "        const:",
        "            check_case:",
        "                int: n",
        "                return: int",
        "                os_check:",
        "                    throws: Bad",
        "                    int: k 0 - n",
        "                    if: n < 0",
        "                        throw: Bad(k)",
        "                    return: n",
        "    default:",
        "        const:",
        "            check_case:",
        "                int: n",
        "                return: int",
        "                os_check:",
        "                    throws: Bad",
        "                    int: k 0 - n",
        "                    if: n < 0",
        "                        throw: Bad(k)",
        "                    return: n + 0",
        "end: os",
        "",
        "const:",
        "    run_case:",
        "        return: int",
        "        run:",
        "            int: got 0",
        "            ---",
        "                got := check_case\\os_check(0 - 5)",
        "                catch: Bad (int: v)",
        "                    got := v + 2",
        "            ---",
        "            return: got",
        'send: exit(exit_code: run_case\\run(); stdout: ""; stderr: "")',
        "return",
    ]
    write("os/os_throws.lm2", head + body)


def sub_call_os():
    head = base_lines("os_twins/sub_call_os.lm2")[:3]
    body = [
        "const:",
        "    sub_call_state:",
        "        int: hits 0",
        "os:",
        "    win:",
        "        const:",
        "            tick_case:",
        "                os_tick:",
        "                    sub_call_state\\hits := sub_call_state\\hits + 1",
        "    default:",
        "        const:",
        "            tick_case:",
        "                os_tick:",
        "                    sub_call_state\\hits := sub_call_state\\hits + 2",
        "end: os",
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
    write("os_twins/sub_call_os.lm2", head + body)


def hidden_input_os():
    head = base_lines("os_twins/hidden_input_os.lm2")[:3]
    body = [
        "int: base 5",
        "os:",
        "    win:",
        "        const:",
        "            get_case:",
        "                int: d",
        "                return: int",
        "                os_get:",
        "                    return: base + d",
        "    default:",
        "        const:",
        "            get_case:",
        "                int: d",
        "                return: int",
        "                os_get:",
        "                    return: base + d + 1",
        "end: os",
        'send: exit(exit_code: get_case\\os_get(2); stdout: ""; stderr: "")',
        "return",
    ]
    write("os_twins/hidden_input_os.lm2", head + body)


def hidden_input_unit():
    head = base_lines("os_twins/hidden_input_unit.lm2")[:1]
    body = [
        "int: base 5",
        "const:",
        "    get_case:",
        "        int: d",
        "        return: int",
        "        os_get:",
        "            return: base + d",
        'send: exit(exit_code: get_case\\os_get(2); stdout: ""; stderr: "")',
        "return",
    ]
    write("os_twins/hidden_input_unit.lm2", head + body)


def recursion_os():
    head = base_lines("os_twins/recursion_os.lm2")[:3]
    body = [
        "os:",
        "    win:",
        "        const:",
        "            fact_case:",
        "                int: n",
        "                return: int",
        "                os_fact:",
        "                    if: n <= 1",
        "                        return: 1",
        "                    return: n * fact_case\\os_fact(n - 1)",
        "    default:",
        "        const:",
        "            fact_case:",
        "                int: n",
        "                return: int",
        "                os_fact:",
        "                    if: n <= 1",
        "                        return: 2",
        "                    return: n * fact_case\\os_fact(n - 1)",
        "end: os",
        'send: exit(exit_code: fact_case\\os_fact(3) + 1; stdout: ""; stderr: "")',
        "return",
    ]
    write("os_twins/recursion_os.lm2", head + body)


def recursion_unit():
    head = base_lines("os_twins/recursion_unit.lm2")[:1]
    body = [
        "const:",
        "    fact_case:",
        "        int: n",
        "        return: int",
        "        os_fact:",
        "            if: n <= 1",
        "                return: 1",
        "            return: n * fact_case\\os_fact(n - 1)",
        'send: exit(exit_code: fact_case\\os_fact(3) + 1; stdout: ""; stderr: "")',
        "return",
    ]
    write("os_twins/recursion_unit.lm2", head + body)


def root_path_read_os():
    head = base_lines("os_twins/root_path_read_os.lm2")[:6]
    body = [
        "const:",
        "    State:",
        "        int: last 0",
        "",
        "os:",
        "    win:",
        "        const:",
        "            mix_case:",
        "                int: a",
        "                @State: state",
        "                return: int",
        "                os_mix:",
        "                    int: last 0",
        "                    last := a * 2",
        "                    state\\last := last",
        "                    return: last",
        "    default:",
        "        const:",
        "            mix_case:",
        "                int: a",
        "                @State: state",
        "                return: int",
        "                os_mix:",
        "                    int: last 0",
        "                    last := a * 2 + 1",
        "                    state\\last := last",
        "                    return: last",
        "end: os",
        "int: r mix_case\\os_mix(3, State)",
        "int: s State\\last",
        'send: exit(exit_code: s + 1; stdout: ""; stderr: "")',
        "return",
    ]
    write("os_twins/root_path_read_os.lm2", head + body)


def root_path_read_unit():
    head = base_lines("os_twins/root_path_read_unit.lm2")[:6]
    body = [
        "const:",
        "    State:",
        "        int: last 0",
        "const:",
        "    mix_case:",
        "        int: a",
        "        @State: state",
        "        return: int",
        "        os_mix:",
        "            int: last 0",
        "            last := a * 2",
        "            state\\last := last",
        "            return: last",
        "int: r mix_case\\os_mix(3, State)",
        "int: s State\\last",
        'send: exit(exit_code: s + 1; stdout: ""; stderr: "")',
        "return",
    ]
    write("os_twins/root_path_read_unit.lm2", head + body)


def entry_large():
    head = base_lines("suite/entry_large.lm2")[:2]
    body = [
        "const:",
        "    run_case:",
        "        return: int",
        "        run:",
        "            int: a 1000",
        "            int: b 11",
        "            return: a + b",
        'send: exit(exit_code: run_case\\run(); stdout: ""; stderr: "")',
        "return",
    ]
    write("suite/entry_large.lm2", head + body)


def entry_negative():
    head = base_lines("suite/entry_negative.lm2")[:2]
    body = [
        "const:",
        "    run_case:",
        "        return: int",
        "        run:",
        "            int: a 3",
        "            int: b 15",
        "            return: a - b",
        'send: exit(exit_code: run_case\\run(); stdout: ""; stderr: "")',
        "return",
    ]
    write("suite/entry_negative.lm2", head + body)


def duplicate_refused():
    # rule 29 (ce4d92b17): the repeated declaration shadows the earlier one; the short name takes the second (2).
    # The physical occurrence by index is a separate control: its form is question Q14 (not written here).
    head = [
        "# The selected win branch declares os_one_case twice: the repeated declaration shadows the earlier one (rule 29,",
        "# ce4d92b17), so the short name takes the second, which returns 2. The default branch is unselected. Exit 2.",
    ]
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


def rr2_immutable():
    # Q22 (Соннет -15): a method body is CODE too; the declaration form of rule 27 (`@: name (...)`); the writes through
    # the merge result are rule 11 `:=`; the expectation stays until the run.
    head = base_lines("rr2/unit_rr2_qualified_merge_immutable.lm2")[:7]
    body = [
        "const:",
        "    Integer:",
        "        int: value 0",
        "const:",
        "    Extra:",
        "        int: more 2",
        "const:",
        "    m_case:",
        "        return: int",
        "        m:",
        "            @: b (immutable: merge(Integer  int: value 7))",
        "            if: b\\value != 7",
        "                return: 81",
        "            @: c merge(b; Extra)",
        "            c\\value := 8",
        "            if: c\\value * 10 + c\\more != 82 || b\\value != 7",
        "                return: 82",
        "            @: d (immutable: merge(Integer; (int: value 9)))",
        "            if: d\\value != 9",
        "                return: 83",
        "            @: e (const: immutable: merge(Integer  int: value 4))",
        "            if: e\\value != 4",
        "                return: 84",
        "            return: 7",
        'send: exit(exit_code: m_case\\m(); stdout: ""; stderr: "")',
        "return",
    ]
    write("rr2/unit_rr2_qualified_merge_immutable.lm2", head + body)


def copies():
    """Copies whose selfbuild original has the same code: same text (own header comment kept, rule 15)."""
    same = [
        "os/os_implements.lm2", "os/os_signatures_differ.lm2", "os/os_throws.lm2", "os_twins/sub_call_os.lm2",
        "os_twins/hidden_input_os.lm2", "os_twins/hidden_input_unit.lm2", "os_twins/recursion_os.lm2",
        "os_twins/recursion_unit.lm2", "suite/entry_large.lm2", "suite/entry_negative.lm2",
        ]
    for rel in same:
        data = (L2_OUT / rel).read_bytes()
        target = SELF_OUT / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)


if __name__ == "__main__":
    implements()
    signatures_differ()
    throws()
    sub_call_os()
    hidden_input_os()
    hidden_input_unit()
    recursion_os()
    recursion_unit()
    root_path_read_os()
    root_path_read_unit()
    entry_large()
    entry_negative()
    duplicate_refused()
    rr2_immutable()
    copies()
    print("batch 02 texts written")
