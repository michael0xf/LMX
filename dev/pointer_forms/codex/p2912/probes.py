"""Run 29.12 source witnesses through the chosen Graph interpreter, using the lmx-dev application slot.

    python -I -B dev/pointer_forms/codex/p2912/probes.py GRAPH_EXE NEW_OUTPUT_DIRECTORY

    python -I -B dev/pointer_forms/codex/p2912/probes.py --copy-receiver GRAPH_EXE NEW_OUTPUT_DIRECTORY

    python -I -B dev/pointer_forms/codex/p2912/probes.py --roundtrip GRAPH_EXE NEW_OUTPUT_DIRECTORY

Use --copy-receiver for the 29.11.2 vocabulary. It renames the link-assignment
test method from copy to duplicate. The unflagged run replays the original source.
results.tsv includes source and tool hashes, actual phases, Graph answers and printed observations.
Exit 1 for a difference, 2 for a driver/slot failure. Each invocation of Graph starts a fresh graph.
"""
import argparse
import csv
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
DRIVER = ROOT / "build2/lmx_dev/native/lmx-dev.exe"
LINKS = ROOT / "tests/lmx_link_revision"


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def capture_result(source, entry):
    # Keep zero observable and leave the canonical program itself intact.
    suffix = f"\n\nObserved:\n    int: seen 99\n    capture:\n        Observed\\seen := {entry}\n"
    return (source.read_text(encoding="utf-8").removesuffix("\n") + suffix).encode("utf-8")


def probes(out, *, copy_receiver=False):
    # A positive graph answer in the run phase suffices for unknown name consumption.
    # Both the grammar and the unrelated call to the same source must succeed independently.
    cases = [
        ("holder_word", "check", "", "ok", 0),
        ("holder_word", "run", r"Probe\keep", "ok", 42),
        ("holder_word", "run", r"Probe\read", "ok", 1),
        ("holder_word", "run", r"Holder\Model", "run-refusal", 0),
        ("holder_word_consumed", "check", "", "ok", 0),
        ("holder_word_consumed", "run", r"Probe\keep", "ok", 42),
        ("holder_word_consumed", "run", r"Holder\Model", "run-refusal", 0),
        ("retained_pointer", "run", r"Case\start", "ok", 799),
        ("retained_pointer", "run", r"Case\omit", "ok", 7),
        ("retained_pointer", "run", r"Case\bad", "run-4", 0),
        ("retained_pointer_identity", "run", r"Case\address", "ok", 799),
        ("retained_pointer_identity", "run", r"Case\write", "ok", 9),
        ("retained_pointer_identity", "run", r"Case\fresh", "run-5", 9),
        ("retained_pointer_forms", "run", r"Case\deeper", "ok", 799),
        ("retained_pointer_forms", "run", r"Case\separate", "ok", 797),
        ("retained_pointer_forms", "run", r"Case\computed", "ok", 799),
        ("retained_pointer_forms", "run", r"Case\replace_new", "ok", 99),
        ("retained_pointer_forms", "run", r"Case\from_null", "ok", 99),
        ("retained_pointer_forms", "run", r"Case\pair", "ok", 9797),
        ("retained_pointer_forms", "run", r"Case\rejected", "run-4", 7),
        ("retained_pointer_untyped", "run", r"Case\loose", "ok", 799),
        ("retained_pointer_untyped", "run", r"Case\deferred", "ok", 799),
        ("retained_pointer_untyped", "run", r"Case\cross", "ok", 799),
        ("link_arguments", "run", r"Case\direct", "ok", 1274),
        ("link_arguments", "run", r"Case\middle", "ok", 1274),
        ("link_result", "run", r"Case\discard", "ok", 1),
        ("link_result", "run", r"Case\bad", "run-4", 0),
        ("link_result", "run", r"Case\scalar_address", "run-4", 0),
        ("link_result", "run", r"Case\once", "ok", 91),
        ("link_result", "run", r"Case\skip", "ok", 0),
        ("link_result_types", "run", r"Case\relay", "ok", 1),
        ("link_result_types", "run", r"Case\zero", "run-4", 0),
        ("link_result_types", "run", r"Case\array_address", "run-4", 0),
        ("link_result_types", "run", r"Case\pointer_address", "run-4", 0),
        ("link_result_types", "run", r"Case\plain_array", "ok", 1),
        ("link_result_types", "run", r"Case\plain_pointer", "ok", 1),
        ("link_address_result", "run", r"Case\direct", "ok", 9),
        ("link_address_result", "run", r"Case\immediate", "ok", 9),
        ("link_address_result", "run", r"Case\relay", "ok", 9),
        ("link_address_result", "run", r"Case\twice", "ok", 9),
        ("link_address_result", "run", r"Case\pointer_cell", "ok", 7),
        ("link_address_result", "run", r"Case\skip", "ok", 0),
        ("link_address_result", "run", r"Case\local", "ok", 7),
        ("link_address_result", "run", r"Case\returned", "ok", 7),
        ("link_local", "run", r"Case\alias", "ok", 9),
        ("link_local", "run", r"Case\copy", "ok", 7),
        ("link_local", "run", r"Case\rebind", "ok", 73),
        ("link_local", "run", r"Case\parent", "ok", 3),
        ("link_local", "run", r"Case\skipped", "ok", 1),
        ("link_local", "run", r"Case\scalar_address", "run-4", 0),
        ("link_local", "run", r"Case\array_address", "run-4", 0),
        ("link_local", "run", r"Case\raw_addresses", "run-4", 0),
        ("link_local", "run", r"Case\pointer_address", "run-4", 0),
        ("link_local", "run", r"Case\zero", "run-4", 0),
        ("for_header", "run", r"Case\assign", "ok", 33),
        ("for_header", "run", r"Case\declared", "ok", 123),
        ("for_header", "run", r"Case\flow", "ok", 135),
        ("for_header", "run", r"Case\group", "ok", 2),
        ("code_word", "run", r"Case\missing", "run-3", 1),
        ("code_word", "run", r"Case\known", "ok", 7),
        ("code_word", "run", r"Case\skipped", "ok", 3),
        ("code_word", "run", r"Case\inspect_data", "ok", 1),
        ("code_word", "run", r"Case\invoke_inner", "run-3", 4),
        ("code_word", "run", r"Case\literal", "ok", 6),
        ("bare_flow", "run", r"Case\leave", "ok", 1),
        ("bare_flow", "run", r"Case\loops", "ok", 135),
        ("bare_flow", "run", r"Case\skip", "ok", 7),
        ("formal_model", "run", r"Case\typed_match", "ok", 7),
        ("formal_model", "run", r"Case\typed_wrong", "run-4", 0),
        ("formal_model", "run", r"Case\typed_shadow", "ok", 7),
        ("formal_model", "run", r"Case\universal_match", "ok", 7),
        ("formal_model", "run", r"Case\universal_missing", "run-3", 0),
        ("link_address", "run", r"Case\whole", "ok", 9),
        ("link_address", "run", r"Case\typed", "ok", 9),
        ("link_address", "run", r"Case\group", "ok", 9),
        ("link_address", "run", r"Case\pointer_cell", "ok", 7),
    ]
    renamed = out / "link_local.lm3"
    if copy_receiver:
        source = (HERE / "controls/link_local.lm3").read_bytes()
        updated, count = re.subn(rb"(?m)^    copy:(\r?)$", rb"    duplicate:\1", source)
        if count != 1:
            raise ValueError("Expected one link_local method named copy")
        renamed.write_bytes(updated)
    for stem, verb, entry, phase, seen in cases:
        path = HERE / "controls" / (stem + ".lm3")
        if copy_receiver and stem == "link_local":
            path = renamed
            if entry == r"Case\copy":
                entry = r"Case\duplicate"
        yield path, path, verb, entry, phase, seen
    for case in json.loads((LINKS / "expectations.pending.json").read_text(encoding="utf-8"))["cases"]:
        if case["id"][:3] not in {"001", "002", "003", "004", "009", "010"}:
            continue
        source = LINKS / case["source"]
        yield source, source, "check", "", "ok", None
        prepared = out / source.name
        prepared.write_bytes(capture_result(source, case["expected"]["entry"]))
        yield source, prepared, "run", r"Observed\capture", "ok", case["expected"]["result"]


def run_graph(graph, work, verb, prepared, entry):
    args = [DRIVER, "--root", ROOT, "sandbox-build", "--cwd", work, "--",
            graph, "0", "entry", "0", "--", verb, prepared]
    if verb == "run":
        args.append("1")
        if entry:
            args.append(entry)
    proc = subprocess.run([p.as_posix() if isinstance(p, Path) else p for p in args],
                          capture_output=True, encoding="utf-8", errors="replace", timeout=90)
    output = proc.stdout + proc.stderr
    match = re.search(r"^sandbox-build log:\s*(.+)", output, re.M)
    if not match:
        raise RuntimeError(output.strip())
    log = Path(match[1].strip()).read_text(encoding="utf-8-sig", errors="replace")
    diagnosis = re.search(r"^graph: (build|run|emit) answered (\d+)\s*$", log, re.M)
    if diagnosis and int(diagnosis[2]) > 0 and proc.returncode != 0:
        phase = "-".join(diagnosis.groups())
    elif proc.returncode == 0 and "42 checks, 0 roots" in log and diagnosis is None:
        phase = "ok"
    else:
        raise RuntimeError(f"{prepared.name} {entry}: missing Graph result (exit {proc.returncode})")
    after = re.search(r"^GRAPH-AFTER-BEGIN\n(.*?)^GRAPH-AFTER-END$", log, re.M | re.S)
    return log, phase, after


def main(graph, out, *, copy_receiver=False):
    out.mkdir(parents=True, exist_ok=False)
    work = out / "work"
    work.mkdir()
    graph_hash = digest(graph)
    passed = total = 0
    with (out / "results.tsv").open("w", encoding="utf-8", newline="") as stream:
        table = csv.writer(stream, delimiter="\t", lineterminator="\n")
        table.writerow(("source", "verb", "entry", "expected_phase", "expected_seen", "phase", "seen",
                        "verdict", "source_sha256", "input_sha256", "graph_sha256"))
        for source, prepared, verb, entry, expected, seen in probes(out, copy_receiver=copy_receiver):
            log, phase, after = run_graph(graph, work, verb, prepared, entry)
            (out / f"{source.stem}-{verb}-{entry.split(chr(92))[-1]}.log").write_text(log, encoding="utf-8")
            values = re.findall(r"^\s*int: seen (-?\d+)\s*$", after[1], re.M) if after else []
            phase_ok = phase == expected or (expected == "run-refusal" and phase.startswith("run-"))
            ok = phase_ok and after is not None and (seen is None or values == [str(seen)])
            table.writerow((source.stem, verb, entry, expected, seen, phase, ",".join(values), "PASS" if ok else "DIFF",
                            digest(source), digest(prepared), graph_hash))
            passed += ok
            total += 1
    print(f"{passed}/{total} observations matched; {out / 'results.tsv'}")
    return int(passed != total)


def roundtrip(graph, out):
    out.mkdir(parents=True, exist_ok=False)
    source = HERE / "controls/link_data.lm3"
    data = source.read_bytes()
    inspector = r"""
Observed:
    int: seen 0
Inspector:
    run:
        @: a @(Links\first)
        @: b @(Links\second)
        a\x := {value}
        Observed\seen := b\x
"""
    with (out / "roundtrip.tsv").open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream, delimiter="\t", lineterminator="\n")
        writer.writerow(("pass", "value", "seen", "data_sha256", "graph_sha256"))
        graph_hash = digest(graph)
        for index, value in enumerate((12, 15, 15), start=1):
            program = out / f"run-{index}.lm3"
            program.write_bytes(data + inspector.format(value=value).encode())
            log, phase, after = run_graph(graph, out, "run", program, r"Inspector\run")
            (out / f"run-{index}.log").write_text(log, encoding="utf-8")
            if phase != "ok" or after is None:
                raise RuntimeError(f"round trip {index}: {phase}")
            graph_data, boundary, observed = after[1].partition("Observed:\n")
            seen = re.findall(r"^    int: seen (-?\d+)$", observed, re.M)
            model = re.findall(r"^    int: x (-?\d+)$", graph_data, re.M)
            links = re.findall(r"^    lmx: (.+)$", graph_data, re.M)
            if not boundary or seen != [str(value)] or model != seen or links != ["first @Model", "second @Model"]:
                raise RuntimeError(f"round trip {index}: model={model}, seen={seen}, links={links}")
            printed = graph_data.encode()
            if index == 3 and printed != data:
                raise RuntimeError("the same materialized DATA printed differently after rereading")
            data = printed
            snapshot = out / f"data-{index}.lm3"
            snapshot.write_bytes(data)
            writer.writerow((index, value, seen[0], digest(snapshot), graph_hash))
        print(f"3 DATA round trips passed; {out / 'roundtrip.tsv'}")
    return 0


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--roundtrip", action="store_true")
    mode.add_argument("--copy-receiver", action="store_true")
    parser.add_argument("graph", type=Path)
    parser.add_argument("out", type=Path)
    args = parser.parse_args()
    try:
        graph, out = args.graph.resolve(), args.out.resolve()
        if args.roundtrip:
            sys.exit(roundtrip(graph, out))
        sys.exit(main(graph, out, copy_receiver=args.copy_receiver))
    except (OSError, RuntimeError, ValueError, subprocess.TimeoutExpired) as error:
        print(error, file=sys.stderr)
        sys.exit(2)
