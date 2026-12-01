"""Add the run status of acceptance item 3-4 to the question column of the cards of batches 01, 02 and the p3 probes
(SONNET-HAIKU-TESTMIG-20261129-28). Reads audit_classify.tsv and audit_run.tsv; writes cards.tsv and part3/cards-part3.tsv
(LF, UTF-8). Only the question column changes; the rest of each row is kept.
Usage: python -I -B update_cards28.py
"""
import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent

NOT_RUN_REASON = {
    "os": "блок os:",
    "scalar": "скалярная ссылка",
    "define": "define:",
}

CAUSE = {
    "batches/01/tests/l2/bits/bit_values.lm2": "ответ 4: беззнаковые значения и битовые операторы не исполняются (BITWISE-OPERATORS-NOT-CLASSIFIED); код 4 не отделён от ошибки переделки",
    "batches/06/selfbuild/tests/bits/bit_values.lm2": "ответ 4: беззнаковые значения и битовые операторы не исполняются (BITWISE-OPERATORS-NOT-CLASSIFIED); код 4 не отделён от ошибки переделки",
    "batches/02/tests/l2/os_twins/root_path_read_unit.lm2": "ответ 5: голое имя Structure State как фактический аргумент (разбор -22, -23)",
    "batches/01/tests/l2/rr2/unit_rr2_qualified_merge_root.lm2": "ответ 3: не разобрано (класс B, S1); код 3 не отделён от ошибки переделки",
    "batches/02/tests/l2/rr2/unit_rr2_qualified_merge_immutable.lm2": "ответ 3: не разобрано (класс B, S1); код 3 не отделён от ошибки переделки",
    "batches/01/tests/l2/bits/bit_mixed_refused.lm2": "ответ 2 вместо отказа 5:9: интерпретатор не исполняет &; отказ CHECK здесь не воспроизводится (translate закрыт); контроль controls/bit_mixed_control.lm2 даёт 2 по той же причине",
    "batches/06/selfbuild/tests/bits/bit_mixed_refused.lm2": "ответ 2 вместо отказа 5:9: интерпретатор не исполняет &; отказ CHECK здесь не воспроизводится (translate закрыт); контроль controls/bit_mixed_control.lm2 даёт 2 по той же причине",
}


def load(path):
    with path.open(encoding="utf-8") as fh:
        return list(csv.DictReader(fh, delimiter="\t"))


def note_for(file_rel, classify, run):
    cl = classify.get(file_rel)
    if cl is None:
        return ""
    if cl["decision"] != "run":
        reasons = [NOT_RUN_REASON[k] for k in ("os", "scalar", "define") if cl[k] == "True"]
        return "; прогон 28: не прогоняется (" + ", ".join(reasons) + ")"
    r = run.get(file_rel)
    if r is None:
        return "; прогон 28: не выполнен"
    if r["status"] == "PASS":
        return f"; прогон 28: PASS, ответ {r['expected']} (ожидание {r['expected']})"
    cause = CAUSE.get(file_rel, "не разобрано")
    expected = "отказ, запуск с --exit 0" if r["expected"] in ("None", "") else r["expected"]
    return f"; прогон 28: FAIL, ответ {r['answer']} (ожидание {expected}); {cause}"


def update(path, prefix_for_path, classify, run):
    rows = load(path)
    cols = list(rows[0].keys()) if rows else []
    changed = 0
    for row in rows:
        file_rel = prefix_for_path(row)
        if not file_rel:
            continue
        note = note_for(file_rel, classify, run)
        if note and note not in row["question"]:
            row["question"] = row["question"] + note
            changed += 1
    with path.open("w", encoding="utf-8", newline="\n") as fh:
        w = csv.DictWriter(fh, fieldnames=cols, delimiter="\t", lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    return changed


def main():
    classify = {r["file"]: r for r in load(HERE / "audit_classify.tsv")}
    run = {}
    for r in load(HERE / "audit_run.tsv"):
        r["status"] = r["status"]
        run[r["file"]] = r
    cards = HERE / "cards.tsv"
    n1 = update(cards, lambda row: ("batches/" + row["batch"] + "/" + row["path"]) if row["batch"] in ("01", "02") else None,
                classify, run)
    p3 = HERE / "part3" / "cards-part3.tsv"
    n2 = update(p3, lambda row: "batches/p3/" + row["path"] if row["path"].startswith("tools/lmx_dev/tests/probes/static_refused") else None,
                classify, run)
    print("cards.tsv changed", n1, "cards-part3.tsv changed", n2)


if __name__ == "__main__":
    main()
