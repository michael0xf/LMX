"""Reproduce the changed receiver forms, leaving the 218 inventory untouched."""
import argparse
import os
from pathlib import Path
import shlex
import sys
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from bridge.check import measure, run
from receivers import LIB, TEXT, probe

sys.path.insert(0, str(LIB / "tools"))
from assemble import PARTS


def programs():
    types = TEXT["FxTypeOf"] + "\n" + TEXT["FxValueType"] + "\n"
    for name, value in (("scalar", "x :int 6"), ("array", "x :[]int [1 2]")):
        yield name, types + probe([value, r"return: FxValueType\type(x) = type(x)"])
    yield "shape", (HERE.parent / "bridge/probes/shape.lmx").read_text().replace("    import: @layout\n", "")
    yield "literal", probe(["return: type(6) = type(6)"])
    yield "literal-call", types + probe([r"return: FxValueType\type(6) = type(6)"])
    patch = TEXT["RxSlotPatch"] + "\n"
    yield "fields", patch + probe(["return: length(@RxSlotPatch)"])
    yield "field", patch + probe([r"return: RxSlotPatch\oldSize + 1"])
    yield "group", patch + probe([r"return: length(@(independent\RxSlotPatch))"])
    yield "path", patch + probe([r"p :lmx @independent\RxSlotPatch", "return: length(p)"])
    record = TEXT["FxRecordOperands"] + "\n"
    yield "address", record + probe(["n :int 3", r"x :int FxRecordOperands\record(@n)", "return: x != 0"])
    yield "missing", record + probe([r"return: FxRecordOperands\record() != 0"])
    for group, method, failure in (("FxSeqInteger", "read", "SequenceElement"),
                                   ("FxSeqPredicate", "truth", "FxPredicate")):
        yield method, TEXT[group] + "\n" + probe([
            "n :int 7", f"return: {group}\\{method}(@n)", "catch:", f"    {failure}:", "        return: 17"])
    yield "plain", TEXT["FxKernelSignatureAPI"] + "\n" + probe(["return: 42"])


def packages():
    contract = TEXT["FxKernelSignatureAPI"]
    if contract != "FxKernelSignatureAPI :: (subject :@; return: @)":
        raise ValueError("The library contract changed. Revisit the array control.")
    control = probe(["return: 7"]) + "Probe\\run()\n"
    yield "receivers", "\n\n".join((LIB / p).read_text() for p in PARTS if p.startswith("src/")), control
    yield "signature", contract + "\n", control
    # Change only the result of a temporary copy. Never patch the provider.
    array = contract.replace("return: @", "return: []int")
    yield "signature-array", array + "\n", control
    yield "signature-call", array + r"""
Example:
    subject :@
    return: []int
    source:
        return: [41 42]
Probe:
    return: int
    run:
        item :int 3
        op :@FxKernelSignatureAPI @(Receivers\Example\source)
        out :[]int op(@item)
        return: out[1]
""", "Receivers.Probe\\run()\n"


def package(source, entry, tool, cc):
    with TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root / "Receivers").mkdir()
        (root / "Receivers/Receivers.lm2").write_text(source)
        (root / "program.lm2").write_text(entry)
        (root / "recipe.lm2").write_text('recipe:\n    packages: Receivers\n    product: "lmx.c"\n    checks:\n')
        out = root / "bin"
        out.mkdir()
        rc, log = run([tool, root / "recipe.lm2", root, root / "program.lm2", out], root)
        if rc:
            return f"tool {rc} " + " ".join(log.splitlines()[:2])
        rc, log = run([*cc, "-o", out / "lmx", out / "lmx.c", os.getenv("ATOMIC", "-latomic"), "-lm"], root)
        if rc:
            return f"cc {rc} {log}"
        rc, log = run([out / "lmx"], root)
        return f"run {rc} {log}".rstrip()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--show", help="print the exact source and, for a package, its entry")
    parser.add_argument("cases", nargs="*")
    args = parser.parse_args()
    ordinary = dict(programs())
    packaged = {key: (s, entry) for key, s, entry in packages()}
    if args.show:
        if args.show in ordinary:
            print(ordinary[args.show], end="")
        elif args.show in packaged:
            source, entry = packaged[args.show]
            print("# Receivers/Receivers.lm2\n" + source + "\n# program.lm2\n" + entry, end="")
        else:
            parser.error("unknown case")
        return
    tool, runner = (Path(os.environ[k]).resolve(strict=True) for k in ("TOOL", "RUNNER"))
    flags = Path(str(tool) + ".build").read_text().splitlines()
    cc = shlex.split(os.getenv("CC", "tcc")) + shlex.split(
        next(line.split("=", 1)[1] for line in flags if line.startswith("default.switches=")))
    for key in args.cases or [*ordinary, *packaged]:
        if key in ordinary:
            print(key, *measure(ordinary[key], tool, runner, cc), sep="\t", flush=True)
        elif key in packaged:
            print(key, package(*packaged[key], tool, cc), sep="\t", flush=True)
        else:
            parser.error(f"unknown case {key}")


if __name__ == "__main__":
    main()
