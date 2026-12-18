"""Reach measurement for one kernel-3 check (haiku, for opus, 17 Dec).

Question: why does the C of one check hold so many functions? The check's entry reaches methods in two ways
that batch.reached() follows: the call edges (what the code of a reached method marks) and the DATA-consumption
edges (the initializers of the DATA blocks a reached method consumes). This script counts the methods reached
through call edges alone, the methods reached only through the DATA-consumption edges, and, for the latter, the
DATA block through which each was first reached. It translates nothing and writes no file; it prints the counts.

Run from the repository root, one window (WSL or Windows short run as the coordinator allows):
  <python> -I -B dev/k3-message/haiku/reach_measure.py --tree lmx-dev/kernel-3 --case base
"""
import argparse
import os
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "lmx-dev" / "bootstrap"))

import batch  # noqa: E402
from check_kernel_draft import CASES, draft_modules  # noqa: E402
from numeric import NumericABI  # noqa: E402


def call_closure(record, entry):
    """Every scope reached from entry through the call edges only (no DATA consumption)."""
    seen = {entry}
    queue = [entry]
    while queue:
        scope = queue.pop()
        for target in record.edges.get(scope, ()):
            if target not in seen:
                seen.add(target)
                queue.append(target)
    return seen


def attribution(record, entry):
    """The same walk as batch.reached(), with each scope tagged by the DATA block that first brought it (None: by calls)."""
    origin = {entry: None}
    queue = [entry]
    consumed = set()
    while queue:
        scope = queue.pop()
        here = origin[scope]
        for target in record.edges.get(scope, ()):
            if target not in origin:
                origin[target] = here
                queue.append(target)
        for block in record.consumes.get(scope, ()):
            if block in consumed:
                continue
            consumed.add(block)
            if block.is_method:
                continue
            error = record.data_errors.get(block)
            if error is not None:
                raise error
            for target in record.edges.get(block, ()):
                if target not in origin:
                    origin[target] = block
                    queue.append(target)
    return origin, consumed


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--tree", default="lmx-dev/kernel-3", help="the kernel tree (lmx-dev/kernel-3 or lmx-dev/kernel-draft)")
    parser.add_argument("--case", default="base", help="a name of CASES in check_kernel_draft.py")
    parser.add_argument("--top", type=int, default=15, help="how many DATA blocks to name")
    args = parser.parse_args()

    entry_name = CASES[args.case]
    files = [ROOT / rel for rel in draft_modules(args.tree).split(";") if rel]
    common_parent = Path(os.path.commonpath([path.parent for path in files]))
    sources = [(path.relative_to(common_parent).as_posix(), path.read_text(encoding="utf-8-sig")) for path in files]
    abi = NumericABI.for_model("lp64")
    program = batch.analyse_once(sources, abi, "linux")
    batch.prepare(program)
    entry = batch.find_entry(program, entry_name)
    record = program.record

    reached = batch.reached(program, entry)
    methods = {scope for scope in program.all_methods if scope in reached}
    call_methods = {scope for scope in call_closure(record, entry) if scope.is_method}
    data_only = methods - call_methods
    origin, consumed = attribution(record, entry)
    if set(origin) != reached:
        print("warning: the attribution walk and batch.reached() differ by", len(set(origin) ^ reached), "scopes")

    entry_path = "\\".join(entry.path)
    print(f"case {args.case}: entry {entry_path}")
    print(f"C functions (reached methods): {len(methods)}")
    print(f"  through call edges alone: {len(call_methods)}")
    print(f"  only through DATA-consumption edges: {len(data_only)}")
    with_edges = sum(1 for block in consumed if record.edges.get(block))
    print(f"DATA blocks consumed: {len(consumed)}; of them with initializer edges: {with_edges}")
    by_block = Counter(origin[scope] for scope in data_only)
    print(f"DATA blocks that first bring data-only methods: {len(by_block)}; top {args.top}:")
    for block, count in by_block.most_common(args.top):
        name = "\\".join(block.path)
        print(f"  {count:6d}  {name}")
    # The emitter: translate() selects the reached set, then Backend builds the C of the entry. Its fill functions come
    # from self.groups (every scope that owns or encloses a reached method, up to the root) and from every defaulted field of
    # those scopes, whether or not a reached method consumes the field.
    batch.select(program, entry)
    from compiler import Backend
    backend = Backend(program, abi)
    fill_by_group = Counter()
    for group in backend.groups:
        fill_by_group["\\".join(group.path)] += sum(1 for item in group.fields.values() if backend.defaulted(item))
    print("emitter (Backend as translate() builds it, after select):")
    print(f"  methods compiled (one body, one prepare, one prepared each, at most): {len(program.methods)}")
    print(f"  groups that own or enclose a reached method (self.groups): {len(backend.groups)}")
    print(f"  fill functions, one per defaulted field of those groups: {sum(fill_by_group.values())}")
    for name, count in fill_by_group.most_common(args.top):
        print(f"    {count:6d}  {name or '(root)'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
