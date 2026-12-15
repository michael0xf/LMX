"""Run the DATA book's ordinary calls from R0 and prepare the value cases for graph-check.

    python -I -B probe_book_data.py GRAPH NEW_DIRECTORY

observations.tsv records interpreter phases separately from book expectations. selected.tsv
contains the 13 positive DATA calls and a control for observing a returned group. The two
ordinary refusals have no fixed diagnostic in the book. Source 009 has no execution entry,
and graph run on the genuine R0 (010) reports status without exposing its returned value.
"""
import argparse
import csv
import hashlib
import json
import re
import runpy
import textwrap
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
BOOK = HERE.parents[3] / "docs/spec/examples/data_frames"
GRAPH_TOOLS = HERE.parent / "p2912"


def digest(data):
    return hashlib.sha256(data).hexdigest()


def close_fragment(source):
    # Outside parentheses a blank line or EOF can close the last open levels.
    # Inside the anonymous group the same levels need their explicit closing words.
    lines = []
    for block in re.split(r"\n\s*\n", source.strip()):
        original = block.splitlines()
        lines.extend(original)
        depth = (len(original[-1]) - len(original[-1].lstrip())) // 4
        for level in reversed(range(depth)):
            indent = "    " * level
            header = re.compile(re.escape(indent) + r"(\w+):\s*$")
            match = next((m for line in reversed(original) if (m := header.fullmatch(line))), None)
            if match is None:
                raise ValueError(f"Cannot close level {level} in DATA ending in {original[-1]!r}")
            lines.append(indent + "end: " + match[1])
    return "\n".join(lines) + "\n"


def observed_call(source, call, expected):
    fields = "    CoreObserved:\n" + "".join(f"        int: out{i} 0\n" for i in range(3)) + "    end: CoreObserved\n"
    if isinstance(expected, list):
        body = [f"@: values shared\\{call}"]
        body += [f"shared\\CoreObserved\\out{i} := \\values[{i}]" for i in range(len(expected))]
    else:
        body = [f"shared\\CoreObserved\\out0 := shared\\{call}"]
    return ("(\n" + textwrap.indent(close_fragment(source), "    ") + fields + ")\n"
            "sub: main ()\n    @: shared node[0]\n" + textwrap.indent("\n".join(body), "    ") +
            "\nmain()\n").encode("utf-8")


def prepare(graph, out):
    out.mkdir(parents=True, exist_ok=False)
    work = out / "graph"
    work.mkdir()
    single_run = runpy.run_path(str(GRAPH_TOOLS / "probes.py"))["run_graph"]

    def run(*args):
        for attempt in range(90):
            try:
                return single_run(*args)
            except RuntimeError as error:
                if "pipeline busy" not in str(error).lower() or attempt == 89:
                    raise
                time.sleep(1)

    rows = runpy.run_path(str(GRAPH_TOOLS / "prepare_graph_rows.py"))
    before = rows["unexecuted_graph"]
    entries = []
    observations = []

    def record(name, role, phase, expected, values, verdict, source, program, snapshot):
        observations.append((name, role, phase, json.dumps(expected), json.dumps(values), verdict,
                             digest(source), digest(program), digest(snapshot.encode("utf-8"))))

    def ordinary(name, raw, original, call, expected):
        program = observed_call(raw.decode("utf-8"), call, expected)
        initial = before(run, graph, work, name, program)
        fragment, boundary, _ = initial.removeprefix("---\n").partition("    CoreObserved:\n")
        if not boundary or textwrap.dedent(fragment) != original:
            raise ValueError(f"{name}: the embedded DATA graph differs from the original")
        path = work / (name + ".lm3")
        log, phase, after = run(graph, work, "run", path, "")
        (work / (name + "-run.log")).write_bytes(log.encode("utf-8"))
        if after is None:
            raise ValueError(f"{name}: missing executed graph")
        values = [int(n) for n in re.findall(r"^        int: out[012] (-?\d+)$", after[1], re.M)]
        wanted = initial
        if expected is None:
            passed = phase.startswith("run-") and after[1] == wanted
        else:
            for i, value in enumerate(expected if isinstance(expected, list) else [expected]):
                wanted = rows["set_observation"](wanted, f"out{i}", value, indent=8)
            passed = phase == "ok" and after[1] == wanted
            entries.append((name, "", "0 1 0", program, wanted))
        record(name, "ordinary_call", phase, expected if expected is not None else "ordinary_refusal",
               values, "PASS" if passed else "DIFF", raw, program, after[1])

    control = b"Values: 2 3 7\nSource:\n    return: @\n    give:\n        return: @Values\n"
    ordinary("book_vector_control", control, before(run, graph, work, "vector_data", control),
             r"Source\give()", [2, 3, 7])
    for case in json.loads((BOOK / "cases.json").read_text(encoding="utf-8"))["cases"]:
        raw = (BOOK / case["source"]).read_bytes()
        number = case["id"].split("_", 1)[0]
        stem = "data_" + number
        original = before(run, graph, work, stem, raw)
        role = case["source_role"]
        if role == "PURE_GRAPH":
            printed = before(run, graph, work, stem + "_printed", original.encode("utf-8"))
            shape = ("PrimitiveData:\n    int: empty\n    int: zero 0\n    int: seven 7\n"
                     "    const:\n        int: fixed 11\n    end: const\nend: PrimitiveData\n")
            record(stem, role, "check", "print_roundtrip", None, "PASS" if shape == printed == original else "DIFF",
                   raw, raw, printed)
        elif role == "R0_CODE":
            log, phase, after = run(graph, work, "run", work / (stem + ".lm3"), "")
            (work / (stem + "-run.log")).write_bytes(log.encode("utf-8"))
            record(stem, role, phase, case["observations"][0]["expected"], None,
                   "VALUE_UNOBSERVED" if phase == "ok" else "DIFF", raw, raw, after[1] if after else "")
        else:
            if role != "DATA_FRAGMENT":
                raise ValueError(role)
            for test in case["observations"]:
                ordinary("book_" + number + "_" + test["id"].replace("-", "_"),
                         raw, original, test["ordinary_call"], test["expected"])
    rows["write_fixtures"](out, entries)
    with (out / "observations.tsv").open("x", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream, delimiter="\t", lineterminator="\n")
        writer.writerow(("program", "role", "phase", "expected", "fields", "verdict", "source_sha256",
                         "input_sha256", "after_sha256"))
        writer.writerows(observations)
    print(f"{len(observations)} observations in {out / 'observations.tsv'}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("graph", type=Path)
    parser.add_argument("directory", type=Path)
    args = parser.parse_args()
    prepare(args.graph.resolve(), args.directory.resolve())
