"""First refusing prefix of a class A text (SONNET-HAIKU-TESTMIG-20261129-23). Scratch: not for publication.

A cut point is the end of a top-level statement (a column-0 line after which the text is complete: parentheses
balanced and no open block). Each prefix is the text up to the cut point, then `send: exit(7)` and `return`.
The prefixes are run with run_texts.py --exit 7. Binary search assumes that once a prefix fails, every longer prefix
fails as well; the result is checked by running the prefix just before the found cut point (it must pass).

Usage: python -I -B bisect.py <batch-relative path> [<name>]
"""
import subprocess
import sys
from pathlib import Path

REPO = Path("C:/Nyasha_Planet/LMX")
RUNNER = REPO / "dev/test_migration/sonnet/run_texts.py"
HERE = Path(__file__).resolve().parent
BATCHES = HERE.parent.parent / "batches"
SCRATCH = HERE / "bis"
SEND = ['send: exit(exit_code: 7; stdout: ""; stderr: "")', "return", ""]


def indent(line):
    return len(line) - len(line.lstrip(" "))


def content(line):
    s = line.strip()
    return bool(s) and not s.startswith("#")


def complete(prefix):
    cont = [l for l in prefix if content(l)]
    if not cont:
        return False
    last = cont[-1]
    if indent(last) != 0 or last.rstrip().endswith(":"):
        return False
    return sum(l.count("(") - l.count(")") for l in cont) == 0


def cut_points(src, send_idx):
    return [e for e in range(send_idx) if content(src[e]) and complete(src[: e + 1])]


def run(lines, tag):
    SCRATCH.mkdir(parents=True, exist_ok=True)
    path = SCRATCH / (tag + ".lm2")
    path.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    p = subprocess.run([sys.executable, "-I", "-B", str(RUNNER), "--exit", "7", str(path)],
                       capture_output=True, timeout=900)
    out = p.stdout.decode("utf-8", "replace")
    line = next((l for l in out.splitlines() if path.name in l and (" PASS " in l or " FAIL " in l)), "")
    ok = " PASS " in line
    msg = "" if ok else line.split(" FAIL ", 1)[-1][len(path.name) + 1:].strip()[:160]
    return ok, msg


def main():
    rel = sys.argv[1]
    name = sys.argv[2] if len(sys.argv) > 2 else Path(rel).stem
    src = (BATCHES / rel).read_text(encoding="utf-8").split("\n")
    send_idx = next(i for i, l in enumerate(src) if l.startswith("send:"))
    E = cut_points(src, send_idx)
    results = {}

    def check(k):
        if k not in results:
            e = E[k]
            results[k] = run(src[: e + 1] + SEND, f"{name}_k{k}")
        return results[k]

    if not E:
        print(f"{name}: no cut points before send")
        return
    if check(len(E) - 1)[0]:
        print(f"{name}: all prefixes up to line {E[-1] + 1} pass; the failure is in the send line")
        return
    lo, hi = 0, len(E) - 1
    while lo < hi:
        mid = (lo + hi) // 2
        if check(mid)[0]:
            lo = mid + 1
        else:
            hi = mid
    k = lo
    prev_end = E[k - 1] if k > 0 else -1
    head = next(i for i in range(prev_end + 1, E[k] + 1) if content(src[i]) and indent(src[i]) == 0)
    prev_ok = check(k - 1)[0] if k > 0 else None
    print(f"{name}: first failing cut at line {E[k] + 1} (statement from line {head + 1}: "
          f"{src[head].strip()[:70]!r}); previous cut passes: {prev_ok}; answer: {check(k)[1]}")


if __name__ == "__main__":
    main()
