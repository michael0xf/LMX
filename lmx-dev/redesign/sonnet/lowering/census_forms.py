r"""The forms of the draft that the lowering to L1 has to translate (stage 3, phase P5, design note design/stage-3-translator/P5-LOWERING.md,
section 2.4). A development script: it reads the analysis that the seed's translator makes of the whole draft (the entry that reaches every
case, DraftAcceptance\run) and counts what the calls, the DATA places and the statements are, so that the lowering is designed for what the
draft writes and not for what a norm could allow.

usage: python -I -B census_forms.py [ENTRY]
"""
import collections
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / "lmx-dev" / "bootstrap"))

from compiler import Backend  # noqa: E402
from flow import validate_entry  # noqa: E402
from model import Scope, analyze, resolve  # noqa: E402
from numeric import NumericABI  # noqa: E402


def sources():
    files = sorted((ROOT / "lmx-dev/kernel-draft").glob("kernel/*.lm2")) + sorted((ROOT / "lmx-dev/kernel-draft").glob("tests/*.lm2"))
    base = ROOT / "lmx-dev/kernel-draft"
    return [(path.relative_to(base).as_posix(), path.read_text(encoding="utf-8-sig")) for path in sorted(files, key=lambda p: p.as_posix())]


def main():
    entry_name = sys.argv[1] if len(sys.argv) > 1 else "DraftAcceptance\\run"
    abi = NumericABI.for_model("llp64")
    program = analyze(sources(), abi=abi, entry=entry_name, target_os="win")
    entry = next(found for root in program.roots for found in [resolve(root, entry_name, program)] if isinstance(found, Scope) and found.is_method)
    validate_entry(program, entry)
    backend = Backend(program, abi)
    backend.compile(entry, [])
    methods = program.methods
    owners = {method.parent for method in methods if method.parent is not None}
    print(f"methods {len(methods)}, owners (groups with DATA) {len(owners)}")
    places = collections.Counter(len(owner.fields) for owner in owners)
    print("places per owner: " + ", ".join(f"{k}:{v}" for k, v in sorted(places.items())))
    kinds = collections.Counter()
    names = collections.Counter()
    shapes = collections.Counter()
    for node, result in program.results.values():
        callee = result.callee
        if callee is None:
            continue
        kinds[callee.kind] += 1
        if callee.kind in ("door", "operator"):
            names[(callee.kind, callee.name if not callee.name.startswith("c.") else "c.*")] += 1
        if callee.kind in ("method", "reference") and result.actuals is not None:
            places_of = callee.places()
            supplied = [index for index, _, _ in result.actuals if index is not None]
            writes = sum(1 for index, _, _ in result.actuals if index is None)
            same = False
            shape = []
            if len(supplied) == len(places_of):
                shape.append("all supplied")
            elif not supplied:
                shape.append("none supplied")
            else:
                shape.append("some omitted")
            if callee.kind == "reference":
                shape.append("typed reference")
            if writes:
                shape.append("assignment actual")
            shapes[" + ".join(shape)] += 1
    print("calls by kind:", dict(kinds))
    print("doors and operators:", names.most_common(30))
    print("calls of methods by how the actuals fill the places:", shapes.most_common())
    # statements: what a CODE statement is, by its head
    heads = collections.Counter()
    for method in methods:
        for statement in getattr(method, "statements", []) or []:
            heads[statement.tokens[0].text if statement.tokens else ""] += 1
    print("distinct statement heads in methods:", len(heads))


if __name__ == "__main__":
    main()
