"""Batch decision for part 6 (SONNET-HAIKU-TESTMIG-20261129-38): base run, rewrite attempt, attempt run, value check.

For each card of the batch: base run (run_texts --exit 0 --graph), rewrite attempt (conv6.py into attempts/<batch>/),
attempt run (same options), old forms left in the attempt, value comparison with .expected for PASS texts.
Decision: A (PASS both, values same, no old forms left), C (refusal with the same phase and code, no old forms),
B (otherwise, with the route of the first old form left or of the observed difference, and the first offending line).
Usage: python -I -B decide6.py <batch>
"""
import csv
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
HAIKU = HERE.parent
REPO = Path("C:/Nyasha_Planet/LMX")
GRAPH = REPO / "selfbuild/tests/graph"
RUN = REPO / "dev/test_migration/sonnet/run_texts.py"
CONV = HERE / "conv6.py"
VALCMP = HERE / "valcmp.py"

OLD = [
    ("private", r"\bprivate:", "правило 13/20 (private: не переписан)"),
    ("data", r"\bdata\\", "правило 18 (путь data\\ не определён)"),
    ("shared", r"\bshared\\|\bnode\b", "правило 16/21 (node или shared-состояние)"),
    ("fn", r"(?<![\w.])fn:", "правила 1–3 (fn: не переписан)"),
    ("sub", r"(?<![\w.])sub:", "правила 1–3 (sub: не переписан)"),
    ("rootblock", r"^\($", "правила 9/22 (корневой блок `(` не переписан)"),
    ("typed", r"^\s*@: \w+ \w+", "правило 12 (@: имя Тип не переписан)"),
    ("call", r"^\s*call[:(]|:=:", "вызов call: или :=: (правило 18, форма не переписана)"),
    ("record", r"^[A-Z][A-Za-z_0-9]*:\s*$", "правила 9/22 (именованная запись Name: не переписана)"),
    ("typed_inline", r"@:\s+[a-z_][A-Za-z_0-9]*\s+[A-Z][A-Za-z_0-9]*\b", "правило 12 (@: имя Тип внутри записи не переписан)"),
    ("dynamic", r"\bdynamic\b","правило 17 (dynamic)"),
]


EXPECTED_EXIT = {"send_exit.lm3": "1", "send_in_fn.lm3": "1", "post_error.control.lm3": "1"}


def run(path, exit_code="0"):
    exit_code = EXPECTED_EXIT.get(Path(path).name, exit_code)
    out = subprocess.run(["python", "-I", "-B", str(RUN), "--exit", exit_code, "--graph", str(path)],
                         capture_output=True, text=True, encoding="utf-8", errors="replace").stdout
    lines = out.split("\n")
    first = next((l for l in lines if l.startswith("exit ")), "")
    status = "PASS" if " PASS " in first else ("FAIL" if first else "NONE")
    m = re.search(r"(build|run) answered (\d+)", out)
    answer = f"{m.group(1)} {m.group(2)}" if m else ("PASS" if status == "PASS" else "none")
    dump = ""
    if status == "PASS":
        s = next(i for i, l in enumerate(lines) if l.startswith("exit "))
        e = next((i for i, l in enumerate(lines) if l.startswith("passed ")), len(lines))
        dump = "\n".join(lines[s + 1:e]).strip()
    return status, answer, dump


def values_same(expected_path, dump):
    tmp = HERE / "_dump_tmp.txt"
    tmp.write_text(dump, encoding="utf-8", newline="\n")
    out = subprocess.run(["python", "-I", "-B", str(VALCMP), str(expected_path), str(tmp)],
                         capture_output=True, text=True, encoding="utf-8", errors="replace").stdout
    return "VALUES SAME" in out, out.strip().split("\n")[-1]


def old_forms(text):
    found = []
    for key, pat, route in OLD:
        for i, line in enumerate(text.split("\n"), 1):
            if line.lstrip().startswith("#"):
                continue
            if re.search(pat, line):
                found.append((key, route, i, line.strip()[:90]))
                break
    return found


def main():
    batch = sys.argv[1]
    cards = [r for r in csv.DictReader(open(HERE / "cards.tsv", encoding="utf-8"), delimiter="\t") if r["batch"] == batch]
    att_dir = HERE / "attempts" / batch
    att_dir.mkdir(parents=True, exist_ok=True)
    names = [Path(r["path"]).name for r in cards]
    subprocess.run(["python", "-I", "-B", str(CONV), str(att_dir)] + names, cwd=str(GRAPH), capture_output=True)
    sys.path.insert(0, str(HERE))
    import rule16
    COLL = {}
    for n in names:
        ap = att_dir / n
        if ap.exists():
            new_text, moved, coll = rule16.transform(ap.read_text(encoding="utf-8"))
            if coll:
                COLL[n] = coll
            if moved:
                ap.write_text(new_text, encoding="utf-8", newline=chr(10))
    rows = []
    for r in cards:
        name = Path(r["path"]).name
        base_status, base_ans, base_dump = run(GRAPH / name)
        att_path = att_dir / name
        att_text = att_path.read_text(encoding="utf-8")
        att_status, att_ans, att_dump = run(att_path)
        forms_left = old_forms(att_text)
        exp = GRAPH / (Path(name).stem + ".expected")
        vs = "нет .expected"
        if exp.exists() and att_status == "PASS":
            same, last = values_same(exp, att_dump)
            vs = "значения совпали" if same else "значения расходятся"
        if forms_left:
            dec = "B"
            route = forms_left[0][1]
            example = f"строка {forms_left[0][2]}: {forms_left[0][3]}"
        elif base_status == "PASS" and att_status == "PASS" and vs != "значения расходятся":
            control = list(att_dir.glob(Path(name).stem + ".control.*"))
            if vs == "нет .expected" and not control:
                dec = "B"
                route = "наблюдения нет: ни .expected, ни контроля (правило -40)"
                example = "не локализован: проба/контроль не написаны"
            else:
                dec = "A"
                route = "-"
                example = "-"
                if control and vs == "нет .expected":
                    vs = "контроль " + control[0].name
        elif base_status != "PASS" and att_status != "PASS" and base_ans == att_ans and base_ans != "none":
            dec = "C"
            route = "-"
            example = "-"
        else:
            dec = "B"
            route = f"код/фаза/значения: база {base_ans}, попытка {att_ans}; {vs}"
            example = "не локализован (старые формы не найдены)"
        if name in COLL and dec == "B":
            route = "правило 16: коллизия имени (поле уже в Observed): " + ", ".join(COLL[name])
            example = "поле " + COLL[name][0] + " объявлено в Observed и в корне"
        rows.append([r["path"], name, base_ans, att_ans, vs, dec, route, example])
        print(f"{name:44} base {base_ans:14} att {att_ans:14} {vs:20} {dec} {route[:60]}")
    with (att_dir / "decision.tsv").open("w", encoding="utf-8", newline="\n") as f:
        f.write("\t".join(["path", "name", "base", "attempt", "values", "class", "route", "minimal_example"]) + "\n")
        for r in rows:
            f.write("\t".join(r) + "\n")
    counts = {k: sum(1 for r in rows if r[5] == k) for k in "ABC"}
    print("counts", counts)


if __name__ == "__main__":
    main()
