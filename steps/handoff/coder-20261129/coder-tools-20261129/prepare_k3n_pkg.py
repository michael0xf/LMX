"""Collect the K3n slice 1 package: the repository bases (HEAD), the input manifest, the row lists.

    python prepare_k3n_pkg.py

Writes only inside the package folder and the input manifest of the repository and of the stage:
- base/: HEAD copies of the six modified files of selfbuild (three sources, full-suite.tsv, inputs.list, inputs.sha256);
- out/selfbuild/inputs.list and inputs.sha256: the changed hashes in place (every digest is recomputed from the
  working tree), the 25 new paths at the end; the same two files are written to the repository and to the stage;
- rows.tsv (the twelve rows), regression.tsv (the K4 list and the twelve rows).
"""
import hashlib
import io
import subprocess
from pathlib import Path

REPO = Path("C:/Nyasha_Planet/LMX")
CF = REPO / "build2/codex_fix250generationchain01"
STAGE = CF / "coder-k3n-build-01"
PKG = CF / "runs/fable-m10-call-forms-20261116-01/fable/tz-20261121/w21-7-k3-structure-coder"
BASE_COMMIT = "d9a13302a9a49bb7848ca7cb033cac8e397cce6e"
MODIFIED = [
    "src/l2src/lmx_graph_run.lm2", "src/l2src/lmx_gc_graph.lm2", "tools/build.lm2", "tests/full-suite.tsv",
]
NEW = ["tests/dyn/graph_structure_result.lm2"] + [
    "tests/graph/sc_nested_%s.%s" % (name, suffix)
    for name in ("identity", "emitted_body", "extra_field", "explicit_call", "one_field", "statement", "missing_field",
                 "number", "statement_mismatch", "one_field_number", "bare_return", "end_of_body")
    for suffix in ("lm3", "expected")]
ROWS = [
    ("sc_nested_identity", "0 1 0 Main",
     "`@: result Box`, `int: observed 7`, `D\\Box\\second 11`: `node\\result := D\\C()`, a write through the result and a read; "
     "the answered Structure is D\\Box itself", "interp, native, forced: lmx_graph_data_structure, the frame field, "
     "lmx_graph_result_receive_structure"),
    ("sc_nested_emitted_body", "0 1 0 Main",
     "`@: result Box`, `int: r 7`, `D\\Box\\second 11`: the same call in an emitted fn body (K4 route)",
     "native: lm_graph_emit_evaluated over the written application; interp and forced: the interpreter"),
    ("sc_nested_extra_field", "0 1 0 Main",
     "`@: result Box`, `int: observed 5`, `D\\Box\\second 11`: the returned Structure has a field more than the "
     "description names (the book #fn-satisfies)", "interp, native, forced: lmx_graph_source_interface answers YES"),
    ("sc_nested_explicit_call", "0 1 0 Main",
     "`@: result Box`, `int: observed 7`, `D\\Box\\second 11`: `call(code := D\\C)`, one contract for `call` and the "
     "by-name call", "interp, native, forced"),
    ("sc_nested_one_field", "0 1 0 Main",
     "`@: result Solo`, `int: observed 7`, `D\\Solo\\first 11`: a block of one place is a Structure description, not "
     "the scalar word", "interp, native, forced: lmx_graph_data_structure by the form of the record"),
    ("sc_nested_statement", "0 1 0 Main",
     "`@: result 0`, `D\\seen 1`, `D\\Box` 7, 9: the call as a statement discards the result and completes",
     "interp, native, forced"),
    ("sc_nested_missing_field", "1 1 4 Main",
     "`@: result 0`, `D\\seen 1`: the returned Structure has no `second`; the call answers 4 and the effect stands",
     "interp, native, forced: lmx_graph_result_receive_structure"),
    ("sc_nested_number", "1 1 4 Main",
     "`@: result 0`, `D\\seen 1`: a number is returned under a block of two places; 4", "interp, native, forced"),
    ("sc_nested_statement_mismatch", "1 1 4 Main",
     "`D\\seen 1`: the contract of a call is the one its data describes, consumed or not; the statement call answers 4",
     "interp, native, forced"),
    ("sc_nested_one_field_number", "1 1 4 Main",
     "`@: result 0`, `D\\Solo\\first 7`: a number under a block of one place; 4", "interp, native, forced"),
    ("sc_nested_bare_return", "1 1 5 Main",
     "`@: result 0`, `D\\seen 1`: a bare `return` leaves no result; the consumed value answers 5",
     "interp, native, forced"),
    ("sc_nested_end_of_body", "1 1 5 Main",
     "`@: result 0`, `D\\seen 1`: the end of the body creates no `return`; the consumed value answers 5",
     "interp, native, forced"),
]


def sha(data):
    return hashlib.sha256(data).hexdigest()


def git_show(path):
    return subprocess.run(["git", "-C", str(REPO), "show", BASE_COMMIT + ":" + path], capture_output=True, check=True).stdout


def write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)
    return sha(data)


def main():
    # the bases of the modified files
    for rel in MODIFIED + ["inputs.list", "inputs.sha256"]:
        base = git_show("selfbuild/" + rel)
        write(PKG / "base/selfbuild" / rel, base)
        work = (REPO / "selfbuild" / rel).read_bytes()
        print("%s  base %s  tree %s  %s" % ("NEW " if base != work else "SAME", sha(base)[:12], sha(work)[:12], rel))
    # the new files must be in the tree and in the stage, equal to the package copies
    for rel in NEW:
        if not (REPO / "selfbuild" / rel).exists():
            (REPO / "selfbuild" / rel).parent.mkdir(parents=True, exist_ok=True)
            (REPO / "selfbuild" / rel).write_bytes((PKG / "out/selfbuild" / rel).read_bytes())
        tree = (REPO / "selfbuild" / rel).read_bytes()
        assert tree == (STAGE / rel).read_bytes() == (PKG / "out/selfbuild" / rel).read_bytes(), rel
        assert b"\r" not in tree and (tree.endswith(b"\n") or rel.endswith(".tsv")), rel
    # the three sources: the tree, the stage and the package are one
    for rel in MODIFIED[:3]:
        assert (REPO / "selfbuild" / rel).read_bytes() == (STAGE / rel).read_bytes() == (PKG / "out/selfbuild" / rel).read_bytes(), rel
    # the input manifest: every digest from the working tree, the new paths at the end
    listing = git_show("selfbuild/inputs.list").decode("utf-8")
    assert listing.endswith("\n")
    names = listing.split("\n")[:-1]
    for rel in NEW:
        assert rel not in names, rel
        names.append(rel)
    lines = []
    for name in names:
        data = (REPO / "selfbuild" / name).read_bytes()
        lines.append("%s  %s" % (sha(data), name))
    new_listing = listing + "".join(rel + "\n" for rel in NEW)
    new_manifest = "\n".join(lines) + "\n"
    for root in (PKG / "out/selfbuild", REPO / "selfbuild", STAGE):
        write(root / "inputs.list", new_listing.encode("utf-8"))
        write(root / "inputs.sha256", new_manifest.encode("utf-8"))
    print("inputs: %d entries" % len(names))
    old = dict(reversed(line.split("  ", 1)) for line in git_show("selfbuild/inputs.sha256").decode("utf-8").split("\n") if line)
    changed = [name for name in names[:len(names) - len(NEW)] if old[name] != sha((REPO / "selfbuild" / name).read_bytes())]
    print("changed digests of the old entries: %s" % ", ".join(changed))
    rows = ["row\tpin\texit\truns\tanswer\tentry\twhat is observed\troutes"]
    for name, pin, text, routes in ROWS:
        code, runs, answer, entry = pin.split()
        rows.append("%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s" % (name, pin, code, runs, answer, entry, text, routes))
    write(PKG / "rows.tsv", ("\n".join(rows) + "\n").encode("utf-8"))
    print("rows %d" % len(ROWS))


if __name__ == "__main__":
    main()
