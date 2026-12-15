"""Copy selfbuild/tests/os/os_walk_values.lm2 under rules 9, 26, 27 (SONNET-HAIKU-TESTMIG-20261129-08).

The header comment (lines 1-5) is the selfbuild copy's own (Q13). The body keeps the selfbuild code: os_mix has the
formals a and b (no State). The check that the local `last` is not published is an explicit structural path from the
area of the selected branch to the body and its field, without the former `code` link (rule 26). The expectations of
the check (results of the calls, the difference, the exit 7 or 8) stay expectations until the run.
Writes batches/06/selfbuild/tests/os/os_walk_values.lm2. Reads the base commit with `git show` only.
Usage: python -I -B make_selfbuild_walk.py
"""
import subprocess
from pathlib import Path

REPO = Path("C:/Nyasha_Planet/LMX")
BASE = "2b3f59f0a"
TARGET = REPO / "dev/test_migration/haiku/batches/06/selfbuild/tests/os/os_walk_values.lm2"


def base_lines():
    data = subprocess.run(["git", "-C", str(REPO), "show", f"{BASE}:selfbuild/tests/os/os_walk_values.lm2"],
                          capture_output=True, check=True).stdout.decode("utf-8")
    return data.split("\n")


def main():
    head = base_lines()[:5]  # the selfbuild comment header, lines 1-5 (Q13)
    body = [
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
        "                return: int",
        "                os_mix:",
        "                    int: last 0",
        "                    int: t twice_case\\os_twice(a)",
        "                    last := t + b * 10",
        "                    last := last + 1",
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
        "                return: int",
        "                os_mix:",
        "                    int: last 0",
        "                    int: t twice_case\\os_twice(a)",
        "                    last := t + 10 * b",
        "                    last := last + 2",
        "                    return: last",
        "end: os",
        "",
        "const:",
        "    run_case:",
        "        return: int",
        "        run:",
        "            int: r1 mix_case\\os_mix(3, 4)",
        "            int: seen 0",
        "            int: r2 0",
        "            seen := mix_case\\os_mix\\last",
        "            r2 := mix_case\\os_mix(5, 1)",
        "            if: seen != 0 || mix_case\\os_mix\\last != 0",
        "                return: 81",
        "            if: r2 != r1 - 26",
        "                return: 82",
        "            return: r1 - 40",
        'send: exit(exit_code: run_case\\run(); stdout: ""; stderr: "")',
        "return",
    ]
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    TARGET.write_bytes(("\n".join(head + body) + "\n").encode("utf-8"))
    print("written", TARGET)


if __name__ == "__main__":
    main()
