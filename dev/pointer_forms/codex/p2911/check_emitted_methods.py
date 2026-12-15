"""Check which source methods the current Graph emitter defines and installs in L1."""
import argparse
import csv
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_scope import observe


SOURCE = Path(__file__).with_name("selected_emit_methods.lm3")
BODY = re.compile(r"^\s*fn: lm_graph_body(\d+) \(", re.MULTILINE)
INSTALL = re.compile(r'lmx_native_install\(arena, l2_method, \(cast: \(LmxPrimitiveEntry\) '
                     r'lm_graph_method(\d+)\), (0|l2_signature), 0, "lm_graph_method\1"')
SIGNATURE = re.compile(r"^\s*fn: lm_graph_signature(\d+) \(", re.MULTILINE)
SLOT = re.compile(r'l2_method: .*lmx_graph_get_in\(l2_g, lmx_call_code, (\d+)U\)\)')


def installed_methods(l1, names):
    """Associate each native body with the top-level source slot used for its installation."""
    symbols = BODY.findall(l1)
    signatures = SIGNATURE.findall(l1)
    slots = []
    installed = []
    installed_signatures = []
    lines = l1.splitlines()
    for index, line in enumerate(lines):
        match = INSTALL.search(line)
        if not match and "lmx_native_install(arena, l2_method," in line:
            raise ValueError(f"Unrecognized method installation: {line.strip()}")
        if match:
            source_line = index - 1
            if match[2] == "l2_signature":
                initializer = [f"l2_signature: lm_graph_signature{match[1]}(l2_g)",
                               "if: l2_signature = 0", "return: 1"]
                if [line.strip() for line in lines[index - 3:index]] != initializer:
                    raise ValueError(f"Unexpected signature installation for method {match[1]}")
                installed_signatures.append(match[1])
                source_line -= len(initializer)
            slot = SLOT.search(lines[source_line]) if source_line >= 0 else None
            if not slot or int(slot[1]) >= len(names):
                raise ValueError(f"Unknown source slot for method {match[1]}")
            slots.append(names[int(slot[1])])
            installed.append(match[1])
    if sorted(symbols) != sorted(installed) or len(symbols) != len(set(symbols)):
        raise ValueError(f"Defined bodies {symbols} differ from installations {installed}")
    if sorted(signatures) != sorted(installed_signatures):
        raise ValueError(f"Defined signatures {signatures} differ from installations {installed_signatures}")
    return sorted(slots)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("graph", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    graph = args.graph.resolve(strict=True)
    folder = args.output.resolve()
    folder.mkdir(parents=True, exist_ok=False)
    names = re.findall(r"^fn: (\w+) ", SOURCE.read_text(encoding="utf-8"), re.MULTILINE)
    assert names == ["used", "unused"]
    passed = 0
    with (folder / "results.tsv").open("x", encoding="utf-8", newline="") as stream:
        report = csv.writer(stream, delimiter="\t", lineterminator="\n")
        report.writerow(("entry", "operation", "phase", "seen", "expected_methods",
                         "installed_methods", "stored_both", "verdict"))
        for name, value, required in [("keep", 42, []), ("take", 7, ["used"])]:
            entry = "Case\\" + name
            for op in ("run", "native", "forced"):
                phase, _, lines, emitted = observe(graph, folder, SOURCE, entry, op)
                seen = next((line for line in lines if line.startswith("int: seen ")), "")
                actual = []
                expected = required if op == "native" else []
                stored = ""
                if op == "run":
                    ok = phase == "ok" and not emitted and seen == f"int: seen {value}"
                else:
                    if emitted:
                        path = folder / f"{SOURCE.stem}-Case-{name}-{op}.lm1"
                        l1 = path.read_text(encoding="utf-8")
                        actual = installed_methods(l1, names)
                        stored = all(f'lmx_graph_word(l2_g, "{field}",' in l1 for field in names)
                    ok = phase == "ok" and emitted and stored and actual == expected
                passed += int(ok)
                report.writerow((entry, op, phase, seen, ",".join(expected), ",".join(actual),
                                 stored, "PASS" if ok else "DIFF"))
    print(f"{passed}/6 passed, {folder / 'results.tsv'}")
    return int(passed != 6)


if __name__ == "__main__":
    raise SystemExit(main())
