"""Check construction, selected calls and emission for stored fn and reference declarations.

    python -I -B check_selected_admission.py GRAPH NEW_DIRECTORY

Every source is checked once, then used unchanged with different entry points.
The positive controls change only the disputed descriptor field or model type.
"""
import argparse
import csv
import hashlib
import sys
from pathlib import Path

KIT = Path(__file__).resolve().parent
sys.path.insert(0, str(KIT))
from check_scope import observe


def variant(source, folder, old, new, suffix="valid"):
    text = source.read_text(encoding="utf-8")
    if text.count(old) != 1:
        raise ValueError(f"{source.name}: expected one occurrence of {old!r}")
    result = folder / f"{source.stem}_{suffix}.lm3"
    result.write_text(text.replace(old, new), encoding="utf-8", newline="\n")
    return result


def cases(folder):
    method = KIT / "selected_fn_admission.lm3"
    typed = KIT / "selected_reference_admission.lm3"
    yield method, ("(extra ())", "(fn good ", "int: seen 0"), {
        "keep": (0, ("int: seen 42",)), "good": (0, ("int: seen 7",)), "bad": (5, ()),
    }
    yield variant(method, folder, "; extra: ()", ""), ("(fn bad ", "(fn good ", "int: seen 0"), {
        "keep": (0, ("int: seen 42",)), "good": (0, ("int: seen 7",)), "bad": (0, ("int: seen 4",)),
    }
    yield typed, ("char: missing", "(@ held Model Value)", "int: seen 0"), {
        "keep": (0, ("int: seen 42",)), "select": (4, ("int: seen 0",)),
    }
    yield variant(typed, folder, "char: missing", "int: x"), ("int: x", "(@ held Model Value)", "int: seen 0"), {
        "keep": (0, ("int: seen 42",)), "select": (0, ("int: seen 7",)),
    }
    repaired = KIT / "repaired_reference_admission.lm3"
    repaired_entries = {
        "keep": (0, ("int: seen 42", "char: missing")),
        "select": (4, ("int: seen 0", "char: missing")),
        "repair": (0, ("int: seen 7", "Model:\nint: x 0\nend: Model")),
    }
    yield repaired, ("char: missing", "(@ held Model Value)", "int: seen 0"), repaired_entries
    model = variant(repaired, folder, "@: held Model Value", "@Model: held @Value", "model_head")
    yield model, ("char: missing", "int: seen 0"), repaired_entries
    alias = variant(model, folder, "data\\seen := 7",
                    "held\\x := held\\x + 1\n        data\\seen := held\\x", "alias")
    yield alias, ("char: missing", "int: seen 0"), {
        **repaired_entries,
        "repair": (0, ("int: seen 12", "Model:\nint: x 0\nend: Model", "Value:\nint: x 12\nend: Value")),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("graph", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    graph = args.graph.resolve()
    folder = args.output.resolve()
    folder.mkdir(parents=True, exist_ok=False)
    failures = total = 0
    with (folder / "results.tsv").open("w", encoding="utf-8", newline="") as file:
        rows = csv.writer(file, delimiter="\t", lineterminator="\n")
        rows.writerow(["source", "sha256", "entry", "operation", "expected_phase", "actual_phase",
                       "expected_fields", "fields_observed", "has_L1", "verdict"])
        for source, stored, entries in cases(folder):
            digest = hashlib.sha256(source.read_bytes()).hexdigest()
            checks = [("", "check", "ok", stored)]
            for name, (error, run_fields) in entries.items():
                for op in ("run", "native", "forced"):
                    phase = "ok"
                    if error:
                        phase = f"run-{error}" if op == "run" else f"emit-{error}"
                    fields = run_fields if op == "run" else ()
                    checks.append(("Case\\" + name, op, phase, fields))
            for entry, op, expected, fields in checks:
                phase, _, lines, emitted = observe(graph, folder, source, entry, op)
                graph_text = "\n".join(lines)
                present = all(field in graph_text if "\n" in field or field.startswith("(") else field in lines
                              for field in fields)
                produces_l1 = op in ("native", "forced") and expected == "ok"
                passed = phase == expected and present and emitted == produces_l1
                rows.writerow([source.stem, digest, entry, op, expected, phase,
                               " | ".join(fields).replace("\n", "\\n"), int(present), int(emitted),
                               "PASS" if passed else "FAIL"])
                failures += int(not passed)
                total += 1
    print(f"{total - failures}/{total} passed, {folder / 'results.tsv'}")
    return int(failures != 0)


if __name__ == "__main__":
    raise SystemExit(main())
