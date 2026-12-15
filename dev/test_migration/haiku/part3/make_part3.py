"""Part 3 (tools/lmx_dev/tests): the probes of the lmx-dev tool, cards and the texts of the two refusals (class C).

Writes:
  batches/p3/tools/lmx_dev/tests/probes/static_refused_name.lm2   (class C text; same body as the migrated
                                                                  os_unknown_name_refused, batch 01)
  batches/p3/tools/lmx_dev/tests/probes/static_refused_type.lm2   (class C text; same body as the migrated
                                                                  bit_reference_refused, batch 01)
  part3/cards-part3.tsv                                           (six probes, LF)
Reads the base commit 2b3f59f0a with `git show` and the batch 01 texts of this folder. The positions of the refusal are
computed from the written text (the expectation stays until the run). cards.tsv is not changed here.
Usage: python -I -B make_part3.py
"""
import csv
import hashlib
import re
import subprocess
from pathlib import Path

REPO = Path("C:/Nyasha_Planet/LMX")
BASE = "2b3f59f0a"
HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "batches/p3/tools/lmx_dev/tests/probes"
B01 = HERE.parent / "batches/01/tests/l2"


def gbytes(path):
    return subprocess.run(["git", "-C", str(REPO), "show", f"{BASE}:{path}"], capture_output=True, check=True).stdout


def sha(data):
    return hashlib.sha256(data).hexdigest()


def find_position(lines, needle):
    """1-based line and column of the first line that contains `needle` (column of its first character)."""
    for i, line in enumerate(lines, 1):
        k = line.find(needle)
        if k >= 0:
            return i, k + 1
    raise ValueError(needle)


def write_text(name, data):
    target = OUT / name
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(data.encode("utf-8"))
    return target


def probe_refused_name():
    base = gbytes("tools/lmx_dev/tests/probes/static_refused_name.lm2").decode("utf-8").split("\n")
    head = [
        base[0],
        base[1].replace("at 6:21.", "at 8:25 (ожидание до прогона; прежнее 6:21)."),
    ]
    batch = (B01 / "os/os_unknown_name_refused.lm2").read_text(encoding="utf-8").split("\n")
    body = batch[2:]  # the two comment lines of the batch text are the same as the probe's
    text = "\n".join(head + body)
    line, col = find_position(head + body, "return: os_helper()")
    line, col = line, col + len("return: ")
    write_text("static_refused_name.lm2", text)
    return (line, col), text


def probe_refused_type():
    base = gbytes("tools/lmx_dev/tests/probes/static_refused_type.lm2").decode("utf-8").split("\n")
    head = [
        base[0],
        base[1].replace("at 3:5.", "at 7:9 (ожидание до прогона; прежнее 3:5)."),
    ]
    batch = (B01 / "bits/bit_reference_refused.lm2").read_text(encoding="utf-8").split("\n")
    body = batch[1:]  # the batch text has one comment line; the probe keeps its two
    text = "\n".join(head + body)
    line, col = find_position(head + body, "if: (p & 1U)")
    write_text("static_refused_type.lm2", text)
    return (line, col), text


def cards(positions):
    rows = []
    files = {
        "tools/lmx_dev/tests/probes/static_machine.lm2": (
            "B", "README.md:225 (описание); командная строка FE с --library и --machine",
            "правило B: экспорт машинного модуля (--library, --machine), внешний C ABI",
            "решает Codex; текст не готовится"),
        "tools/lmx_dev/tests/probes/static_marker.lm2": (
            "B", "README.md:224 (программа, пишет файл-метку при запуске); тесты не ссылаются",
            "Q20: типовая голова @: marker c.FILE с точечным типом (правило 12); запуск не в проверке",
            "текст не готовится до решения Q20"),
        "tools/lmx_dev/tests/probes/static_refused_name.lm2": (
            "C", "README.md:223 (отказан CHECK); suite: tests/l2/os/os_unknown_name_refused.lm2 (refuses 6:21)",
            "причина: unknown method os_helper, сохраняется; позиция 6:21 → 8:25 (ожидание до прогона)",
            "текст готов: static_refused_name.lm2 (тело как у os_unknown_name_refused, партия 01); переделка по правилу 9 (509351e06): const: в R0 отменён, перенести в @: D (...)"),
        "tools/lmx_dev/tests/probes/static_refused_type.lm2": (
            "C", "README.md:223 (отказан CHECK); suite: tests/l2/bits/bit_reference_refused.lm2 (refuses 3:5)",
            "причина: a reference where a number is asked, phase static; test_static.py:224-240 (check_reject)",
            "текст готов: static_refused_type.lm2 (тело как у bit_reference_refused, партия 01); позиция 3:5 → 7:9; переделка по правилу 9 (509351e06): const: в R0 отменён, перенести в @: D (...)"),
        "tools/lmx_dev/tests/probes/syntax_error.lm2": (
            "C", "README.md (проба синтаксиса); test_static.py:224-240 (check_parse, phase syntax)",
            "причина: unescaped newline in string literal, phase syntax, файл не называется",
            "текст не меняется: старой формы нет"),
        "tools/lmx_dev/tests/probes/valid.lm2": (
            "A", "tools/lmx_dev/native/verify_runs.py:18 (SOURCE); README.md:222 (проходит)",
            "проходит CHECK; старой формы нет", "текст не меняется: старой формы нет"),
    }
    for path, (cls, reg, cause, note) in files.items():
        data = gbytes(path)
        rows.append({
            "path": path,
            "base_sha256": sha(data),
            "registration": reg,
            "expected": cause,
            "forms": "fn/sub нет" if not re.search(rb"^\s*(fn|sub):", data, re.M) else "fn (см. текст)",
            "class": cls,
            "area_names": "—",
            "question": note,
            "batch": "p3",
        })
    cols = ["path", "base_sha256", "registration", "expected", "forms", "class", "area_names", "question", "batch"]
    with (HERE / "cards-part3.tsv").open("w", encoding="utf-8", newline="\n") as fh:
        w = csv.DictWriter(fh, fieldnames=cols, delimiter="\t", lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    return rows


def main():
    name_pos, _ = probe_refused_name()
    type_pos, _ = probe_refused_type()
    rows = cards({})
    print("name refusal at", name_pos, "type refusal at", type_pos, "cards", len(rows))


if __name__ == "__main__":
    main()
