"""Compact the memory index: move closed-step pointers into a new archive index and shorten the lines that stay.

    python compact_memory.py
"""
import io
from pathlib import Path

MEMORY = Path("C:/Users/mtkra/.claude/projects/C--Nyasha-Planet-LMX/memory")
INDEX = MEMORY / "MEMORY.md"
ARCHIVE = MEMORY / "memory-archive-index-20261125.md"

MOVED = [
    "Small fixes д1+д2 (2026-11-25)", "Docs edition 2026-11-24 merged", "K4 Graph native caller (2026-11-24)",
    "K3n Structure result by a block (2026-11-24/25)", "Docs edition 2026-11-25 merge", "lmx-dev static phase package (2026-11-24)",
    "Coder task 297 typed terminal (2026-11-24)", "lmx-dev pinned closures package (2026-11-24)",
    "Coder task 21.7 structural result (2026-11-24)", "Coder role start (2026-11-24)", "DOCS24 merge state (2026-11-24)",
    "Haiku resume procedure (2026-11-24)", "Native numeric packages 91/94/95/97 (2026-11-23)", "Path slice accepted as component (2026-11-23)",
    "Edition 2026-11-21", "Slices state", "Semantics book transfer", "New docs 21: notes", "Doc examples directory",
    "Docs layout since 2026-11-23", "apply-tz into primary docs", "Next edition patches", "Autofill uninit-source defect",
    "Edition 2026-11-22 (2)", "Declaration argument is a Structure", "Free name in native code",
    "Typed head: place or value by first argument", "helper: DOCS25 закрыт; REDROWS и CALLCOST (2026-11-25)",
]
SHORT = {
    "Never stop; questions to codex": "- [Never stop; questions to codex](no-stop-questions-to-codex-20261124.md) — author 2026-11-24: every question goes To: codex with my recommendation; work continues; next v3 step myself after each slice; idle-session cron a104ae25 (recreate after a restart)\n",
    "I am the lead since 2026-11-24": "- [I am the lead since 2026-11-24](lead-role-coder-20261124.md) — user's direct order: I lead LMX per next_core_tasks_v3.md to the end (pipeline, permits, commits, publication mine); lead mechanics (permit, builds, rows, docs check, commits)\n",
    "Wide check G1/G2 RESULT (2026-11-25)": "- [Wide check G1/G2 RESULT (2026-11-25)](wide-check-g1g2-result-20261125.md) — PUBLISHED 57b2318bd: G1/G2 one fixed point; full list 234 rows/56 failures (48 prior, graph_call_frames baseline, immutable_formal* = W4 REGRESSION → д7 NEXT); graph set 665 rows/109 red/0 new regressions; gate EOL narrowed (bbecada68); CURRENT SET `coder-gate-*` (tool 694a130e, FE 7dedade3, rt fe093e74, graph 88668fd2, manifest 963bf8e7)\n",
    "C99 bundle bytes restored (2026-11-25)": "- [C99 bundle bytes restored (2026-11-25)](c99-bundle-restore-20261125.md) — PUBLISHED 02e0aced0: `-text` for the bundle + CRLF bytes + 42 from archives by SHA; verify recipe (index, clean checkout); `c99_restore.py`; helper script defects\n",
    "Wide check G1/G2 procedure (2026-11-25)": "- [Wide check G1/G2 procedure (2026-11-25)](wide-check-g1g2-procedure-20261125.md) — `bootstrap quick` on a fresh stage, fixedpoint by `same`/`exe-same`, full list + graph set on G2; selfHost profile never run; scripts `g12_*`\n",
    "Read the whole function before «correcting» a peer": "- [Read the whole function before «correcting» a peer](read-whole-function-before-correcting-20261125.md) — I wrongly «corrected» Sol's kind 8 → 5: `lmx_graph_uninit_reference` returns the wrapper (kind 8/9), its argument is the INNER kind; read callee + mappings first\n",
    "Call cost: pool list walk → K5a (2026-11-25)": "- [Call cost: pool list walk → K5a (2026-11-25)](call-cost-pool-list-walk-20261125.md) — PUBLISHED 4d662c008: ordered subsequence of hot kinds in the arena (tail call 55–85 µs flat); K5b and copy_metadata deferred\n",
    "Regression list pins and refusal logs (2026-11-25)": "- [Regression list pins and refusal logs (2026-11-25)](regression-list-pins-and-refusal-logs-20261125.md) — pins vs latest `witness-rows.tsv`; the answer is `graph: run answered N`; `42 checks, 0 roots` ≠ success; `row_on_set.py` hard-codes `Main`; build lists from fixture content; mutants need own graph producer\n",
    "Private stage isolation": "- [Private stage isolation](private-stage-isolation-20261123.md) — git archive HEAD, own stage; a FRESH stage cannot build-self: copy `headers/` + generated `src/` files from the accepted stage, delete the stale `.lm1` of changed modules\n",
    "Builds: two at once": "- [Builds: two at once](one-build-at-a-time-commit-limit.md) — builds FIT (frontend ~0.5–1.3 GB, 7–9 min, DETACHED)\n",
    "Archive index of older notes": "- [Archive index of older notes](memory-archive-index-20261123.md) — 65 older pointers (steps 21.x/23.x windows, slices, packets)\n",
    "Archive index b (2026-11-24)": "- [Archive index b (2026-11-24)](memory-archive-index-20261124b.md) — 35 pointers moved on 2026-11-24; grep it and archive 20261123 before saying a fact is not recorded\n",
}


def title(line):
    start = line.index("](") if "](" in line else -1
    return line[line.index("[") + 1:start] if start > 0 else line[:40]


def main():
    lines = [l for l in io.open(INDEX, encoding="utf-8").read().splitlines() if l.strip()]
    keep, moved = [], []
    for line in lines:
        t = title(line)
        hit = [m for m in MOVED if t.startswith(m[:30])]
        if hit:
            moved.append(line)
        else:
            keep.append(SHORT.get(next((k for k in SHORT if t.startswith(k[:30])), ""), line))
    if ARCHIVE.exists():
        raise SystemExit("the archive index exists: " + str(ARCHIVE))
    with io.open(ARCHIVE, "w", encoding="utf-8", newline="\n") as h:
        h.write("# Archive index c (2026-11-25)\n\nClosed steps and published slices moved from MEMORY.md on 2026-11-25; "
                "the notes themselves stay in their files. Grep here, then in archive b (20261124) and archive 20261123, "
                "before saying a fact is not recorded.\n\n" + "\n".join(moved) + "\n")
    # the pointer to the new archive goes right after archive b
    out = []
    for line in keep:
        out.append(line)
        if line.startswith("- [Archive index b (2026-11-24)]"):
            out.append("- [Archive index c (2026-11-25)](memory-archive-index-20261125.md) — %d pointers moved on 2026-11-25 "
                       "(published slices д1/д2, K3n, K4, K5a details, docs editions, lmx-dev packages, closed states); "
                       "grep it before saying a fact is not recorded" % len(moved))
    with io.open(INDEX, "w", encoding="utf-8", newline="\n") as h:
        h.write("\n".join(out) + "\n")
    print("kept %d lines (%d bytes), moved %d lines (%d bytes)" % (
        len(out), len(("\n".join(out) + "\n").encode("utf-8")), len(moved), len(("\n".join(moved) + "\n").encode("utf-8"))))


if __name__ == "__main__":
    main()
