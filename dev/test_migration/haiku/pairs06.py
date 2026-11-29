"""Part 6 (dev/test_migration/sonnet/pairs.tsv at 7e7d8559f): status of the 54 paired copies and the selfbuild texts.

Rule: for a pair whose code converges, one final text; the header comment of each copy is kept (rule 15) and the
difference is recorded. A copy that does not converge is class B with its question (SONNET-HAIKU-TESTMIG-20261129-07).
Writes inside dev/test_migration/haiku/: batches/06/selfbuild/... and pairs-06.md.
Reads the base commit 2b3f59f0a with `git show` and the pairs list at 7e7d8559f only.
Usage: python -I -B pairs06.py
"""
import csv
import hashlib
import io
import subprocess
from pathlib import Path

REPO = Path("C:/Nyasha_Planet/LMX")
BASE = "2b3f59f0a"
PAIRS_REV = "7e7d8559f"
OUT = REPO / "dev/test_migration/haiku"
BATCH = OUT / "batches/01/tests/l2"
SELF_OUT = OUT / "batches/06/selfbuild/tests"


def git_bytes(*args):
    return subprocess.run(["git", "-C", str(REPO), *args], capture_output=True, check=True).stdout


def show(rev, path):
    return git_bytes("show", f"{rev}:{path}")


# statuses (see pairs-06.md for the reasons)
CONVERGE_SAME = {  # one final text for both copies: the translated body is equal, the header comment is equal
    "cdoor/c_call_one_actual.lm2",
    "os/os_select_only.lm2",
    "os_twins/sub_call_unit.lm2",
}
CONVERGE_COMMENT = {  # one final body; each copy keeps its own header comment (difference recorded)
    "bits/bit_values.lm2",
}
SELF_CLASS_B = {  # tests/l2 text translated; the selfbuild copy is not converged: class B with the question
    "os/os_walk_values.lm2",
}
CLASS_B = {  # libraries: machine export and C ABI stay class B
    "lib/lib_a.lm2", "lib/lib_b.lm2", "lib/lib_c.lm2", "lib/lib_m.lm2", "lib/lib_owner.lm2",
}
CLASS_C_TEXT = {  # refusals with a text in batch 01; the selfbuild copy is not converged yet
    "bits/bit_mixed_refused.lm2", "bits/bit_reference_refused.lm2",
    "os/os_branch_head_refused.lm2", "os/os_unknown_name_refused.lm2",
}
CLASS_C_NEXT = {  # refusals: the next batch with new line:col marked as expectation until the run
    "os/os_branch_twice_refused.lm2", "os/os_duplicate_refused.lm2",
    "os/os_implements_refused.lm2", "os/os_item_refused.lm2", "os/os_second_block_refused.lm2",
    "os/os_unselected_invalid.lm2",
}


def status_of(l2_path):
    if l2_path in CONVERGE_SAME:
        return "готово: один текст для обеих копий"
    if l2_path in CONVERGE_COMMENT:
        return "готово: один код, комментарии копий разные (записано)"
    if l2_path in SELF_CLASS_B:
        return ("tests/l2 — класс A без изменений; копия selfbuild — текст подготовлен по правилам 26 и 27: проверка "
                "last через mix_case\\os_mix\\last, ожидание до прогона (результаты вызовов, разница, выход 7/8)")
    if l2_path in CLASS_B:
        return "класс B: остаётся (библиотека, C ABI)"
    if l2_path in CLASS_C_TEXT:
        return "класс C: l2-текст готов в партии 01 (ожидание до прогона); копия selfbuild не сведена"
    if l2_path in CLASS_C_NEXT:
        return "класс C: следующая партия (line:col — ожидание до прогона)"
    return "не переведено в партии 01: следующая партия"


def write_selfbuild_copies():
    """Texts of the selfbuild copies whose code converges with the l2 text."""
    for rel in sorted(CONVERGE_SAME):
        data = (BATCH / rel).read_bytes()
        target = SELF_OUT / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
    # bit_values: the same body, the selfbuild header comment (lines 1-4) is kept
    head = show(BASE, "selfbuild/tests/bits/bit_values.lm2").decode("utf-8").split("\n")[:4]
    body = (BATCH / "bits/bit_values.lm2").read_text(encoding="utf-8").split("\n")[4:]
    target = SELF_OUT / "bits/bit_values.lm2"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(("\n".join(head + body)).encode("utf-8"))


def main():
    write_selfbuild_copies()
    pairs = list(csv.DictReader(io.StringIO(show(PAIRS_REV, "dev/test_migration/sonnet/pairs.tsv").decode("utf-8")),
                                delimiter="\t"))
    rows = ["selfbuild | tests/l2 | состояние", "--- | --- | ---"]
    counts = {}
    for r in pairs:
        l2 = r["l2_path"].replace("tests/l2/", "", 1)
        st = status_of(l2)
        counts[st] = counts.get(st, 0) + 1
        rows.append(f"{r['selfbuild_path']} | {r['l2_path']} | {st}")
    summary = [f"# Часть 6: пары selfbuild/tests и tests/l2 (pairs.tsv at {PAIRS_REV}), пары {len(pairs)}", ""]
    summary += [f"- {k}: {v}" for k, v in sorted(counts.items())]
    summary += ["", "Тексты копий selfbuild: batches/06/selfbuild/tests/ (сведённые пары).", ""]
    (OUT / "pairs-06.md").write_text("\n".join(summary + rows) + "\n", encoding="utf-8", newline="\n")
    print("pairs", len(pairs), counts)


if __name__ == "__main__":
    main()
