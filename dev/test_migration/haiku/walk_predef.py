"""Walk the predef dependency edges from the active entries (Codex decision SONNET-CODEX-TESTMIG-QUESTIONS-20261129-02).

Entries: every source named by the current registry lists in tests/l2 (suite.tsv, smoke.tsv, smoke-kernel225.tsv,
census.tsv, tools/l2/inputs/tests.list), plus the sandbox row tests/l2/suite.tsv:16 (dev/l2src_sandbox/tests/...).
Edges: lines `predef: "PATH"` in the reached file; PATH is relative to the repository root.
Reads commit 53025520a with `git grep` and `git show` only. Writes inside dev/test_migration/haiku/.
Usage: python -I -B walk_predef.py
"""
import collections
import re
import subprocess
from pathlib import Path

REPO = Path("C:/Nyasha_Planet/LMX")
REV = "53025520a"
OUT = REPO / "dev/test_migration/haiku"
PREDEF = re.compile(r'predef:\s*"([^"]+)"')


def git(*args):
    return subprocess.run(["git", "-C", str(REPO), *args], capture_output=True, check=True).stdout.decode("utf-8", "replace")


def show(path):
    return git("show", f"{REV}:{path}")


def registry_entries():
    entries = set()
    for name in ("suite.tsv", "smoke.tsv", "smoke-kernel225.tsv", "census.tsv"):
        try:
            text = show(f"tests/l2/{name}")
        except subprocess.CalledProcessError:
            continue
        for line in text.splitlines():
            if not line or line.startswith("#"):
                continue
            parts = line.split("\t")
            if len(parts) < 2:
                continue
            source = parts[1]
            if source.startswith("../../"):
                entries.add(source[len("../../"):])
            else:
                entries.add(f"tests/l2/{source}")
    for line in show("tools/l2/inputs/tests.list").splitlines():
        if line.endswith(".lm2"):
            entries.add(f"tests/l2/{line}")
    return entries


def main():
    entries = registry_entries()
    # predef edges of the whole base tree, read once
    grep = git("grep", "-n", "-I", "-E", r'predef:[[:space:]]*"', REV, "--", "*.lm1", "*.lm2", "*.h.lm1", "*.lmx")
    edges = collections.defaultdict(list)
    for line in grep.splitlines():
        rest = line[len(REV) + 1:]
        path, _, rest2 = rest.partition(":")
        _, _, content = rest2.partition(":")
        for target in PREDEF.findall(content):
            edges[path].append(target)
    reached = {}
    frontier = collections.deque()
    for entry in sorted(entries):
        reached.setdefault(entry, "entry")
        frontier.append(entry)
    while frontier:
        current = frontier.popleft()
        for target in edges.get(current, []):
            if target not in reached:
                reached[target] = current
                frontier.append(target)
    def group(path):
        if path.startswith("dev/l2src_sandbox/tests/"):
            return "dev/l2src_sandbox/tests"
        if path.startswith("l2src/tests/"):
            return "l2src/tests"
        if path.startswith("dev/l2src_sandbox/"):
            return "dev/l2src_sandbox (не tests)"
        if path.startswith("l2src/"):
            return "l2src (не tests)"
        if path.startswith("tests/l2/"):
            return "tests/l2"
        return "прочее"
    counts = collections.Counter(group(p) for p in reached)
    missing = [p for p in reached if not p.startswith("dev/") and "/" in p and not p.startswith(("tests/", "l2src/", "l1src/", "l3src/"))]
    lines = ["path\tgroup\tfirst edge from"]
    for path in sorted(reached):
        lines.append(f"{path}\t{group(path)}\t{reached[path]}")
    (OUT / "reach-predef.tsv").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    summary = [f"entries {len(entries)}, reached {len(reached)}, predef edges in base {sum(len(v) for v in edges.values())}"]
    summary += [f"{k}: {v}" for k, v in sorted(counts.items())]
    summary.append(f"reached but without a repository file: {len(missing)}")
    (OUT / "reach-predef-summary.txt").write_text("\n".join(summary) + "\n", encoding="utf-8", newline="\n")
    print("\n".join(summary))


if __name__ == "__main__":
    main()
