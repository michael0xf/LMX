"""Part 6 (dev/test_migration/sonnet/pairs.tsv at 7e7d8559f): status of the paired copies and the selfbuild texts.

Rule: for a pair whose code converges, one final text; the header comment of each copy is kept (rule 15) and the
difference is recorded. A copy whose code does not converge is not written; its pair stays class B or waits with
its question. Batch 02 (rules 28, 29 ce4d92b17, 30): the copies that equal the batch 02 text are written from
batches/02; the others are listed with their state.
Writes inside dev/test_migration/haiku/: batches/06/selfbuild/... and pairs-06.md.
Reads the base commit 2b3f59f0a with `git show` and the pairs list at 7e7d8559f only.
Usage: python -I -B pairs06.py
"""
import csv
import io
import subprocess
from pathlib import Path

REPO = Path("C:/Nyasha_Planet/LMX")
BASE = "2b3f59f0a"
PAIRS_REV = "7e7d8559f"
OUT = REPO / "dev/test_migration/haiku"
BATCH01 = OUT / "batches/01/tests/l2"
BATCH02 = OUT / "batches/02/tests/l2"
SELF_OUT = OUT / "batches/06/selfbuild/tests"


def git_bytes(*args):
    return subprocess.run(["git", "-C", str(REPO), *args], capture_output=True, check=True).stdout


def show(rev, path):
    return git_bytes("show", f"{rev}:{path}")


# batch 01 (converged or class C)
CONVERGE_SAME = {  # one final text for both copies
    "cdoor/c_call_one_actual.lm2",
    "os/os_select_only.lm2",
    "os_twins/sub_call_unit.lm2",
}
CONVERGE_COMMENT = {  # one final body; each copy keeps its own header comment (difference recorded)
    "bits/bit_values.lm2",
}
CLASS_C_SAME = {  # refusals: one text for both copies, expectations until the run (batch 01)
    "bits/bit_mixed_refused.lm2", "bits/bit_reference_refused.lm2",
    "os/os_branch_head_refused.lm2", "os/os_unknown_name_refused.lm2",
    "os/os_branch_twice_refused.lm2", "os/os_implements_refused.lm2",
    "os/os_second_block_refused.lm2", "os/os_unselected_invalid.lm2",
}
SELF_PREPARED = {  # tests/l2 text by rule 27 (batch 01); the copy: text by rule 26, expectation until the run
    "os/os_walk_values.lm2",
}
# batch 02 (make_b2_texts.py)
ROUND02_SAME = {  # copy with the same code as the batch 02 text (rule 11 `:=` and `send` only)
    "os/os_implements.lm2", "os/os_signatures_differ.lm2", "os/os_throws.lm2", "os_twins/sub_call_os.lm2",
    "os_twins/hidden_input_os.lm2", "os_twins/hidden_input_unit.lm2", "os_twins/recursion_os.lm2",
    "os_twins/recursion_unit.lm2", "suite/entry_large.lm2", "suite/entry_negative.lm2",
}
ROUND02_NOCOPY_A = {  # class A text in batch 02; the copy has different code: not written
    "os_twins/root_path_read_os.lm2", "os_twins/root_path_read_unit.lm2",
}
ROUND02_DUPLICATE = {  # rule 29 (ce4d92b17): pending S1 (Codex -01): the choice of the last declaration is not fixed
    "os/os_duplicate_refused.lm2",
}
ROUND02_S1 = {  # declarations in CODE (Codex LMX-SONNET-DATA-CODE-CLARIFICATION-20261129-01): pending, no copy
    "rr2/unit_rr2_qualified_merge_immutable.lm2",
}
CLASS_B = {  # libraries (C ABI), native entries (rule 30), and the round 02 class B pairs
    "lib/lib_a.lm2", "lib/lib_b.lm2", "lib/lib_c.lm2", "lib/lib_m.lm2", "lib/lib_owner.lm2",
    "native_closure_values.lm2",
    "os/os_item_refused.lm2",  # rule 28: historical expectation, class B
    "os/os_bodies.lm2", "os/os_callable_result.lm2", "os/os_requirements.lm2",
    "os_twins/callable_value_os.lm2", "os_twins/callable_value_unit.lm2",
    "os_twins/calls_unit_below_os.lm2", "os_twins/calls_unit_below_unit.lm2",
    "os_twins/forward_header_os.lm2", "os_twins/forward_header_unit.lm2",
    "os_twins/method_above_os.lm2", "os_twins/method_above_unit.lm2",
    "os_twins/named_call_below_os.lm2", "os_twins/named_call_below_unit.lm2",
    "os_twins/root_colon_above_os.lm2", "os_twins/root_colon_above_unit.lm2",
    "os_twins/root_vertical_above_os.lm2", "os_twins/root_vertical_above_unit.lm2",
    "rr2/unit_rr2_qualified_merge_callable.lm2",
    "cdoor/define_struct_tm.lm2", "sha/sha256_vectors.lm2",
}
STALE = {  # superseded by rule 28 / 29 / S1: their texts and copies are removed
    "rr2/unit_rr2_qualified_merge_immutable.lm2": "rr2/unit_rr2_qualified_merge_immutable.lm2",
    "os/os_duplicate_refused.lm2": "os/os_duplicate_refused.lm2",
    "os/os_item_refused.lm2": "os/os_item_refused.lm2",
}


def status_of(l2_path):
    if l2_path in CONVERGE_SAME:
        return "готово: один текст для обеих копий (партия 01)"
    if l2_path in CONVERGE_COMMENT:
        return "готово: один код, комментарии копий разные (записано)"
    if l2_path in CLASS_C_SAME:
        return "класс C: один текст для обеих копий (различие только send); ожидание до прогона"
    if l2_path in SELF_PREPARED:
        return ("tests/l2 — класс A; копия selfbuild — текст по правилам 26 и 27: проверка last через "
                "mix_case\\os_mix\\last, ожидание до прогона")
    if l2_path in ROUND02_SAME:
        return "готово: один текст для обеих копий (партия 02)"
    if l2_path in ROUND02_NOCOPY_A:
        return "класс A (партия 02) для tests/l2; копия selfbuild — другой код, не сведена"
    if l2_path in ROUND02_DUPLICATE:
        return ("ожидание S1 (класс B): два os_one_case; выбор последнего объявления не закрепляется; копия с прежним "
                "отказом не сведена; физическое вхождение по индексу — вопрос Q14")
    if l2_path in ROUND02_S1:
        return ("ожидание S1 (класс B): @: объявления в CODE не закрепляются; копия selfbuild не записана")
    if l2_path in CLASS_B:
        return "класс B: остаётся (библиотека, C-вход fn: main, правило 28 или вопрос партии 02)"
    return "не переведено: следующая партия"


def write_selfbuild_copies():
    for rel in sorted(STALE):
        stale = SELF_OUT / rel
        if stale.exists():
            stale.unlink()  # superseded: the old refusal copy is removed
    for rel in sorted(CONVERGE_SAME | CLASS_C_SAME):
        data = (BATCH01 / rel).read_bytes()
        target = SELF_OUT / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
    # bit_values: the same body, the selfbuild header comment (lines 1-4) is kept
    head = show(BASE, "selfbuild/tests/bits/bit_values.lm2").decode("utf-8").split("\n")[:4]
    body = (BATCH01 / "bits/bit_values.lm2").read_text(encoding="utf-8").split("\n")[4:]
    target = SELF_OUT / "bits/bit_values.lm2"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(("\n".join(head + body)).encode("utf-8"))
    for rel in sorted(ROUND02_SAME):
        data = (BATCH02 / rel).read_bytes()
        target = SELF_OUT / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)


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
