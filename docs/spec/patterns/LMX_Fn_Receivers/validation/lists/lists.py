"""Generate and execute list examples. The input check never calls a library method."""
import argparse
import json
from pathlib import Path
import sys
import subprocess as sp
from tempfile import TemporaryDirectory

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "basic"))
import basic

lib = basic.lib
API = {name: row["api"] for name, row in lib.VARIANTS}
GROUPS = {"cut": ("take", "drop", "splitAt"), "window": ("windows", "chunks"),
          "lisp": ("pairlis", "getProperty", "mismatch", "searchSequence", "substitute")}


def read(name):
    return json.loads((lib.LIB / "tests" / f"{name}.json").read_text())["cases"]


def cases():
    for row in read("standard_functional_acceptance"):
        if row["function"] in GROUPS["cut"] + GROUPS["window"]:
            yield row
    # Exact prose fields guard the concrete examples against changes to the corpus.
    lisp = {row["id"]: row for row in read("core_standard_lisp_cases")}
    for key, op, scenario, answer, args, expected, failure in (
        ("AL06", "pairlis", "keys=[1], values=[]", "FxShape; no silently truncated result",
         {"keys": [1], "values": []}, None, "FxShape"),
        ("PL01", "getProperty", "properties=[1,0,1,99], key=1", "some(0); first occurrence",
         {"properties": [1, 0, 1, 99], "key": 1}, {"some": 0}, None),
        ("SQ01", "mismatch", "first=[1,2], second=[1,2]", "none",
         {"first": [1, 2], "second": [1, 2]}, {"none": True}, None),
        ("SQ04", "searchSequence", "items=[1,2,1,2,3], pattern=[1,2], start=1", "some(2)",
         {"items": [1, 2, 1, 2, 3], "pattern": [1, 2], "start": 1}, {"some": 2}, None),
        ("SQ07", "searchSequence", "start=-1 or start greater than length(items)", "ReceiverIndex",
         {"items": [1], "pattern": [1], "start": -1}, None, "ReceiverIndex"),
        ("SQ08", "substitute", "dense []int [1,2,1], replace1 with0", "fresh dense []int [0,2,0]; input unchanged",
         {"items": [1, 2, 1], "oldValue": 1, "newValue": 0}, [0, 2, 0], None),
    ):
        row = lisp[key]
        if (row["operation"], row["scenario"], row["expected"]) != (op, scenario, answer):
            raise ValueError(key + " changed")
        yield dict(id=key, function=op, inputs=args, expected=expected, expected_failure=failure)


def literal(values):
    return "[" + " ".join(map(str, values)) + "]"


def compare(name, values):
    yield f"if: length({name}) != {len(values)}"
    yield "    return: 1"
    for i, value in enumerate(values):
        yield f"if: {name}[{i}] != {value}"
        yield "    return: 2"


def sample(name, values):
    if type(values) is int:
        yield f"{name} :int {values}"
        yield f"if: {name} != {values}"
        yield "    return: 3"
    elif isinstance(values, dict):
        for i, row in enumerate(values.values()):
            if type(row) is not bool:
                yield from sample(f"{name}r{i}", row)
    elif isinstance(values, list):
        if values and isinstance(values[0], list):
            for i, row in enumerate(values):
                yield from sample(f"{name}r{i}", row)
        else:
            yield f"{name} :[]int {literal(values)}"
            yield from compare(name, values)


def inputs(rows):
    body = []
    for i, row in enumerate(rows):
        body.append("# " + row["id"])
        for key, value in row["inputs"].items():
            body.extend(sample(f"{key}{i}", value))
        body.extend(sample(f"expected{i}", row["expected"]))
    return lib.probe(body + ["return: 42"])


def standalone(name, source, runner):
    with TemporaryDirectory() as tmp:
        case = Path(tmp) / "probe.lm3"
        case.write_text(source)
        result = sp.run([runner], input=str(case) + "\n", stdout=sp.PIPE,
                        stderr=sp.STDOUT, timeout=65, text=True)
        value = result.stdout.strip()
        print(name, "LM3", result.returncode, value, sep="\t", flush=True)
        return result.returncode == 0 and value == "42"


def execute(name, source):
    ok = True
    for path, root in basic.ROOTS:
        result = basic.book.run_one(source, root, False)
        print(name, path, result, sep="\t", flush=True)
        ok &= result == "42"
    return ok


def dense(source, expected, name="observed"):
    # The caller knows the profile of the fixture. Test it before viewing its elements.
    yield f"if: type({source}@) != type(items)"
    yield "    return: 4"
    yield f"{name} :@[]int (cast: (@[]int) {source})"
    yield from compare(name, expected)


def verify(row):
    op = row["function"]
    expected = row["expected"]
    if row.get("expected_failure"):
        yield "return: 5"
        return
    yield "if: result = 0"
    yield "    return: 6"
    if op in ("getProperty", "mismatch", "searchSequence"):
        yield "maybe :@FxMaybe (cast: (@FxMaybe) result)"
        if "some" in expected:
            yield r"if: maybe\present = 0"
            yield "    return: 7"
            yield r"payload :@int (cast: (@int) maybe\value)"
            yield f"if: payload@ != {expected['some']}"
        else:
            yield r"if: maybe\present != 0"
        yield "    return: 8"
    elif op == "splitAt":
        yield "pair :@FxPair (cast: (@FxPair) result)"
        for key in ("first", "second"):
            yield f"{key}Ref :@ pair\\{key}"
            yield from dense(key + "Ref", expected[key], key + "View")
    elif op in ("windows", "chunks"):
        yield "parts :@[]@ (cast: (@[]@) result)"
        yield f"if: length(parts) != {len(expected)}"
        yield "    return: 9"
        for i, values in enumerate(expected):
            yield f"part{i} :@ parts[{i}]"
            yield from dense(f"part{i}", values, f"view{i}")
    else:
        yield "if: result = @items"
        yield "    return: 10"
        yield from dense("result", expected)
    if "items" in row["inputs"]:
        yield from compare("items", row["inputs"]["items"])
    yield "return: 42"


def receiver(row):
    op = row["function"]
    api = API[op]
    args, body = [], []
    for key, value in row["inputs"].items():
        if isinstance(value, list):
            body.append(f"{key} :[]int {literal(value)}")
            arg = "@" + key
        elif key in ("key", "oldValue", "newValue"):
            body.append(f"{key} :int {value}")
            arg = "@" + key
        else:
            arg = str(value)
        args.append(f"{key} := {arg}")
    body.append(f"result :@ {api}({', '.join(args)})")
    body.extend(verify(row))
    # Expand only in the test catcher. The actual library throws declarations stay intact.
    owner, method = api.split("\\")
    declaration = lib.TEXT[owner].split(f"\n    {method}:\n", 1)[1].splitlines()[0]
    prefix, extra = declaration.strip().split("))", 1)
    family = prefix.split("\\")[-1]
    fields = lib.TEXT["FxThrows"].split(f"\n    {family}:\n", 1)[1].splitlines()
    names = extra.split()
    for field in fields:
        if not field.startswith("        "):
            break
        names.append(field.strip())
    if row.get("expected_failure") and row["expected_failure"] not in names:
        raise ValueError(row["id"] + ": expected failure not in throws")
    body.append("catch:")
    for failure in names:
        code = 42 if failure == row.get("expected_failure") else 11
        body.extend([f"    {failure}:", f"        return: {code}"])
    return lib.probe(body).replace("Probe:", "Test" + row["id"] + ":", 1)


def program(rows):
    groups = " ".join(API[row["function"]].split("\\")[0] for row in rows)
    checks = "".join(receiver(row) for row in rows)
    calls = [f"if: Test{row['id']}\\run() != 42\n    return: {i}" for i, row in enumerate(rows, 1)]
    source = basic.program(groups, "\n".join(calls + ["return: 42"]))
    return source.replace("\nProbe:\n", "\n" + checks + "Probe:\n", 1)


def main():
    rows = list(cases())
    targets = {"inputs": rows}
    for name, ops in GROUPS.items():
        targets[name] = [row for row in rows if row["function"] in ops]
    targets.update({row["id"]: [row] for row in rows})
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("names", nargs="*", help="inputs, cut, window, lisp or JSON case IDs")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--show", choices=targets)
    mode.add_argument("--lm3", type=Path, help="Run only the standalone LM3 interpreter")
    mode.add_argument("--each", type=Path, help="Run every separate example in this LM3 interpreter")
    args = parser.parse_args()
    ok = True
    selected = args.names or ["inputs"]
    if args.show:
        selected = [args.show]
    if args.each:
        selected = [row["id"] for row in rows]
    for name in selected:
        if name not in targets:
            parser.error("unknown example " + name)
        source = (inputs if name == "inputs" else program)(targets[name])
        if args.show:
            print(source, end="")
        elif args.lm3 or args.each:
            ok &= standalone(name, source, args.lm3 or args.each)
        else:
            ok &= execute(name, source)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
