"""Collect the K4 package: fixtures from the stage, the repository input manifest, the row lists.

    python prepare_k4_pkg.py

Writes only inside the package folder: base/ and out/ copies of selfbuild/inputs.list and selfbuild/inputs.sha256
(from HEAD d6341b65f), the seven fixture pairs under out/selfbuild/tests/graph/, rows.tsv and regression.tsv.
The fixtures are taken from the private stage, where their expected files are the AFTER blocks of the accepted
interpreter (Graph dfa3bc9a) on the same sources.
"""
import hashlib
import io
import subprocess
from pathlib import Path

REPO = Path("C:/Nyasha_Planet/LMX")
CF = REPO / "build2/codex_fix250generationchain01"
STAGE = CF / "coder-k4-build-01"
PKG = CF / "runs/fable-m10-call-forms-20261116-01/fable/tz-20261121/w21-7-k4-graph-caller-coder"
BASE_COMMIT = "d6341b65fb048902ab24b637002c3fb493e0bbba"
ROWS = [
    ("bridge_calls_structure", "r 8, seen 1: `return: D\\C() + 1` in an emitted fn body; the structural call is read by the common "
     "evaluator from the written application (lm_graph_emit_application, want_result 1)"),
    ("bridge_explicit_wide", "r 3000000000: `return: call(code := D\\C)` under `return: size_t` in an emitted body; the record keeps the "
     "whole Value (lm_graph_emit_record 3, lmx_graph_eval_record reads the receiver call)"),
    ("bridge_reference_store", "`@: selected Box`, `int: v 9`: `W\\selected := D\\C()` in an emitted body; `return: @` keeps its identity "
     "(want_result 2, lmx_graph_result_cell), Main's write reaches D\\Box\\v"),
    ("bridge_head_once", "r 8, heads 1, seen 1: `return: D[I\\Next()]() + 1`; the expression head is evaluated exactly once, the body once"),
    ("bridge_fn_dispatch", "r 10, seen 1: `return: base() + D\\C()`; the ordinary fn `base`, proven at translation, keeps its compiled "
     "dispatch (application_head, fn_result, bind_call, invoke_values), `D\\C()` goes to the evaluator, in one body"),
    ("bridge_local_head", "r 8, seen 1: `@: c 0` in the data of the fn, `c := D\\C`, `return: c() + 1`; the head is a reference place of "
     "the native frame's working storage, not proven at translation, read when the code runs over lmx_call_code"),
    ("bridge_explicit_store", "r 7, seen 1, `E\\Box\\v 9`: `t := call(code := D\\C)` (a number, lm_graph_emit_number), "
     "`W\\selected := call(code := E\\R)` (a cell, lm_graph_emit_operand) and `return: t` in one emitted body"),
]


def sha(data):
    return hashlib.sha256(data).hexdigest()


def git(path):
    return subprocess.run(["git", "-C", str(REPO), "show", BASE_COMMIT + ":" + path], capture_output=True, check=True).stdout


def write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)
    return sha(data)


def main():
    sources = ["selfbuild/src/l2src/lmx_graph_run.lm2", "selfbuild/src/l2src/l2_graph_tool.lm2"]
    # keyed as the manifest names them: relative to selfbuild
    new_hashes = {rel.replace("selfbuild/", "", 1): sha((PKG / "out" / rel).read_bytes()) for rel in sources}
    fixtures = [name for name, _ in ROWS]
    pairs = []
    for name in fixtures:
        for suffix in (".lm3", ".expected"):
            data = (STAGE / "tests/graph" / (name + suffix)).read_bytes()
            assert b"\r" not in data and data.endswith(b"\n"), name + suffix
            rel = "selfbuild/tests/graph/" + name + suffix
            write(PKG / "out" / rel, data)
            pairs.append(rel.replace("selfbuild/", "", 1))
    # The repository input manifest: the two changed hashes in place, the fourteen new paths at the end.
    for rel in ("selfbuild/inputs.list", "selfbuild/inputs.sha256"):
        base = git(rel)
        (PKG / "base" / rel).write_bytes(base)
    listing = git("selfbuild/inputs.list").decode("utf-8")
    manifest = git("selfbuild/inputs.sha256").decode("utf-8")
    lines = []
    for line in manifest.split("\n"):
        if not line:
            continue
        digest, path = line.split("  ", 1)
        if path in new_hashes:
            digest = new_hashes[path]
        lines.append("%s  %s" % (digest, path))
    assert listing.endswith("\n") and manifest.endswith("\n")
    for path in pairs:
        assert path not in listing.split("\n")
        listing += path + "\n"
        lines.append("%s  %s" % (sha((PKG / "out" / ("selfbuild/" + path)).read_bytes()), path))
    write(PKG / "out/selfbuild/inputs.list", listing.encode("utf-8"))
    write(PKG / "out/selfbuild/inputs.sha256", ("\n".join(lines) + "\n").encode("utf-8"))
    rows = ["row\tpin\texit\truns\tanswer\tentry\twhat is observed\troutes that really run the new code"]
    for name, text in ROWS:
        rows.append("%s\t0 1 0 Main\t0\t1\t0\tMain\t%s\tinterp, native (the emitted body), forced" % (name, text))
    (PKG / "rows.tsv").write_bytes(("\n".join(rows) + "\n").encode("utf-8"))
    # The regression list with the verdicts of the exploratory run on the private stage.
    out_root = PKG.parent / "w21-7-k4-graph-caller-accept-20261124/expl01/accept01/reg"
    table = ["name\tclass\tsource\tpin\tentry\taccepted baseline\tcandidate\timages"]
    for line in io.open(PKG / "regression.tsv", encoding="utf-8").read().splitlines()[1:]:
        name, kind, source, pin, entry = line.split("\t")
        base = io.open(out_root / "baseline" / (name + ".verdict"), encoding="utf-8").read().strip()
        cand = io.open(out_root / "candidate" / (name + ".verdict"), encoding="utf-8").read().strip()
        table.append("\t".join([name, kind, source, pin, entry, base, cand, ""]))
    (PKG / "regression-run.tsv").write_bytes(("\n".join(table) + "\n").encode("utf-8"))
    print("fixtures %d pairs, inputs.list %d lines, inputs.sha256 %d lines" % (
        len(fixtures), listing.count("\n"), len(lines)))
    for rel in sources + ["selfbuild/inputs.list", "selfbuild/inputs.sha256"] + ["selfbuild/" + p for p in pairs]:
        print("%s  %s" % (sha((PKG / "out" / rel).read_bytes())[:16], rel))


if __name__ == "__main__":
    main()
