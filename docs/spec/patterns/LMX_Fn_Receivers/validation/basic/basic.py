"""Run library examples on the two roots used by the books. Run from the repository root."""
import argparse
import json
from pathlib import Path
import shlex
from statistics import median
import subprocess as sp
import sys
from tempfile import TemporaryDirectory
from time import perf_counter_ns

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import receivers as lib

sys.path.insert(0, str(lib.ROOT / "dev/k3-work/astra-web/books"))
import check as book

ROOTS = (("direct", book.DIRECT), ("letter", book.LETTER))


def program(groups, body):
    """No rewritten inputs, defaults, throws, or bodies."""
    order = dict.fromkeys(dep for group in groups.split() for dep in lib.closure(group))
    source = "".join(lib.TEXT[name] + "\n\n" for name in order)
    return source + lib.probe(body.strip().splitlines())


def cases(family):
    data = json.loads((lib.LIB / "tests" / f"standard_{family}_cases.json").read_text())
    return {row["id"]: row for row in data["cases"]}


def exact():
    rows = cases("text_numeric")
    body = []
    for i, key in enumerate(("TN_GCD_SIGN", "TN_GCD_ZERO", "TN_LCM_ZERO", "TN_LCM_SIGN"), 1):
        case = rows[key]
        args = case["inputs"]
        op = case["operation"]
        body.append(f"""# {key}
a{i} :bigint {args['first']}
b{i} :bigint {args['second']}
v{i} :bigint Fx{op.capitalize()}\\{op}(a{i} b{i})
if: v{i} != {case['expected']}
    return: {i}
if: a{i} != {args['first']} || b{i} != {args['second']}
    return: {i+10}
""")
    # A cubic product outside signed 64 bits. The source stays bigint throughout.
    body.append(r"""p :bigint 2147483647
q :bigint (p * p * p)
g :bigint FxGcd\gcd(q p)
m :bigint FxLcm\lcm(q p)
if: g != p || m != q
    return: 20
return: 42""")
    return program("FxLcm", "".join(body))


def option():
    rows = cases("objects")
    # These JSON scenarios are prose. Fail on a changed contract.
    for key, given, expected in (
        ("SO08", "some(empty []char), fallback int 9", "the empty []char record; no falsey coercion"),
        ("SO09", "none, ready fallback int 9", "the exact fallback record"),
    ):
        row = rows[key]
        if (row["operation"], row["case"], row["expected"]) != ("orElse", given, expected):
            raise ValueError(key + " changed")
    # Supply an actual FxMaybe in its two states. No call to some/none is claimed.
    return program("FxOrElse", r"""
empty :[]char ""
fallback :int 9
if: FxOrElse\orElse(@FxMaybe @fallback) != @fallback
    return: 9
FxMaybe\present := 1
FxMaybe\value := @empty
if: FxOrElse\orElse(@FxMaybe @fallback) != @empty
    return: 8
return: 42""")


def ordinary():
    return program("FxIdentity FxRecordOperands", r"""
a :int 37
b :int FxIdentity\identity(a)
if: b != 37
    return: 1
p :@ FxIdentity\identity(@a)
if: p != @a
    return: 2
if: FxRecordOperands\record(@a) != @a
    return: 3
if: FxRecordOperands\record(@p) != @p
    return: 4
return: 42""")


def helpers():
    return program("FxByteOrder FxSeqSize", r"""
a :char -1
b :char 127
if: FxByteOrder\compare(a b) != 1
    return: 1
if: FxByteOrder\compare(b a) != -1
    return: 2
if: FxByteOrder\compare(a a) != 0
    return: 3
if: FxSeqSize\sum(6 5 11) != 11
    return: 4
return: FxSeqSize\sum(6 6 11)
catch:
    SequenceSize:
        return: 42""")


def measure():
    print("root\tmethod\tinput_B\tlmx.c_B\tlmx_B\tlmx.lmx_B\tmedian_ms")
    for name, root in ROOTS:
        for group, arg in (("", "@x"), ("FxRecordOperands", r"FxRecordOperands\record(@x)")):
            source = program(group, f"""x :int 37
p :@ {arg}
if: p = @x
    return: 42
return: 1""")
            with TemporaryDirectory() as tmp:
                folder = Path(tmp)
                out = folder / "bin"
                out.mkdir()
                (folder / "examples").mkdir()
                (folder / "examples/probe.lm2").write_text(source)
                recipe = folder / "recipe.lm2"
                recipe.write_text(book.RECIPE)
                main = folder / "program.lm2"
                main.write_text(root)
                sp.run([book.TOOL, recipe, folder, main, out], cwd=folder, check=True,
                       stdout=sp.DEVNULL, timeout=90)
                sp.run([book.CC, *shlex.split(book.flags), "-o", "bin/lmx", "bin/lmx.c",
                        *shlex.split(book.libs)], cwd=folder, check=True, timeout=90)
                elapsed = []
                for _ in range(12):
                    start = perf_counter_ns()
                    result = sp.run(["./bin/lmx"], cwd=folder, stdin=sp.DEVNULL, stdout=sp.PIPE, stderr=sp.STDOUT, timeout=30)
                    elapsed.append((perf_counter_ns() - start) / 1e6)
                    if result.returncode != 42:
                        raise RuntimeError(f"{name} {group} returned {result.returncode}")
                sizes = [(out / key).stat().st_size for key in ("lmx.c", "lmx", "lmx.lmx")]
                print(name, group or "base", len(source.encode()), *sizes,
                      f"{median(elapsed[1:]):.3f}", sep="\t", flush=True)


def sign():
    zero = cases("text_numeric")["TN_SIGN_ZERO"]
    return program("FxSign", rf"""
x :int {zero['inputs']['value']}
if: FxSign\sign(@x) != {zero['expected']}
    return: 17
x := -13
if: FxSign\sign(@x) != -1
    return: 18
x := 24
if: FxSign\sign(@x) != 1
    return: 19
return: 42""")


def extrema():
    return program("FxMin FxMax", r"""
a :int 3
b :int 6
if: FxMin\min(@a @b) != @a
    return: 17
if: FxMax\max(@a @b) != @b
    return: 18
a := 6
if: FxMin\min(@a @b) != @a
    return: 19
if: FxMax\max(@a @b) != @a
    return: 20
return: 42""")


def minmax():
    row = cases("text_numeric")["TN_MINMAX_TIE"]
    if row["inputs"] != {"first_record": "A(value=5)", "second_record": "B(value=5)"} or row["expected"] != ["A", "B"]:
        raise ValueError("TN_MINMAX_TIE changed")
    return program("FxMinMax", r"""
a :int 5
b :int 5
c :@ FxMinMax\minMax(@a @b)
if: c[0] != @a
    return: 17
if: c[1] != @b
    return: 18
return: 42""")


def clamp():
    rows = cases("text_numeric")
    normal, bad = rows["TN_CLAMP"], rows["TN_CLAMP_BAD"]
    x, y = normal["inputs"], bad["inputs"]
    if x["upper"] != normal["expected"]:
        raise ValueError("TN_CLAMP should select its upper bound")
    return program("FxClamp", rf"""
x :int {x['value']}
l :int {x['lower']}
h :int {x['upper']}
r :@ FxClamp\clamp(@x @l @h)
if: r != @h
    return: 17
x := {y['value']}
l := {y['lower']}
h := {y['upper']}
r := FxClamp\clamp(@x @l @h)
return: 18
catch:
    {bad['expected']['failure']}:
        if: x = {y['value']}
            return: 42
        return: 19""")


def division(failure=False):
    rows = cases("text_numeric")
    body = []
    keys = ["TN_DIVMOD_ZERO"] if failure else [f"TN_DIVMOD_{i}" for i in range(59, 64)]
    for i, key in enumerate(keys, 1):
        row = rows[key]
        a = row["inputs"]
        body.append(rf"""# {key}
a{i} :bigint {a['dividend']}
b{i} :bigint {a['divisor']}
p{i} :@ FxDivMod\divMod(a{i} b{i})
""")
        if not failure:
            q, r = row["expected"]
            body.append(f"""q{i} :bigint p{i}[0]@
r{i} :bigint p{i}[1]@
if: q{i} != {q} || r{i} != {r}
    return: {i}
""")
    body.append(f"""return: {17 if failure else 42}
catch:
    {rows["TN_DIVMOD_ZERO"]["expected"]["failure"]}:
        return: {42 if failure else 18}""")
    return program("FxDivMod", "".join(body))


def flatten():
    row = cases("objects")["SO16"]
    if (row["case"], row["expected"]) != ("none", "same absent outer Maybe"):
        raise ValueError("SO16 changed")
    return program("FxFlattenOption", r"""
if: FxFlattenOption\flattenOption(@FxMaybe) != @FxMaybe
    return: 16
return: 42""")


def value_type():
    return program("FxValueType", r"""
a :int 3
c :double 3.0
first :lmx FxValueType\type(a)
third :lmx FxValueType\type(c)
if: FxValueType\type(6) != 0 && first = int && first != third && third = double
    return: 42
return: 17""")


def between():
    return """Bounds:
    low :int 3
    high :int 5

""" + program("FxBetween", r"""
x :int 4
bounds :lmx @Bounds
if: FxBetween\between(@x @bounds) != 1
    return: 17
return: 42
catch:
    RangeArity:
        return: 18""")


def main():
    ready = {"type": value_type, "ordinary": ordinary, "option": option, "helpers": helpers}
    pending = {"exact": exact, "sign": sign, "min-max": extrema, "clamp": clamp, "minMax": minmax,
               "divMod": division, "divZero": lambda: division(True),
               "flattenOption": flatten, "between": between}
    all_tests = {**ready, **pending}
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("names", nargs="*", help="Run selected tests only")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--pending", action="store_true", help="Run unpassed tests only")
    mode.add_argument("--measure", action="store_true", help="Measure base and record")
    mode.add_argument("--show", choices=all_tests, help="Print the complete program body")
    args = parser.parse_args()
    if args.names and (args.measure or args.show or args.pending):
        parser.error("Use test names or a mode")
    if args.measure:
        return measure()
    if args.show:
        print(all_tests[args.show](), end="")
        return
    names = args.names or (pending if args.pending else ready)
    if any(k not in all_tests for k in names):
        parser.error("Choose from " + ", ".join(all_tests))
    if sys.platform == "linux":
        import resource
        _, hard = resource.getrlimit(resource.RLIMIT_CORE)
        resource.setrlimit(resource.RLIMIT_CORE, (0, hard))
    passed = True
    for name in names:
        source = all_tests[name]()
        package = "number" if "bigint" in lib.code(source) else ""
        for root_name, root in ROOTS:
            value = book.run_one(source, root, False, package)
            print(name, root_name, value, sep="\t", flush=True)
            if value != "42":
                passed = False
    return 0 if passed else 1


if __name__ == "__main__":
    sys.exit(main())
