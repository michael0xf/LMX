"""Per-place closers for the kernel draft (H13): closers.tsv and the proof that the table works.

    python -I -B old_p0_closers.py table --build2 DIR --rev REV --out DIR
    python -I -B old_p0_closers.py prove --build2 DIR --rev REV --table DIR/closers.tsv --out DIR

table: a place is a dedent of two or more levels where the old P0 refuses with code 13 (unclosed level). Candidates,
tried in this order: a blank line; for a two-level dedent a `---` at the depth that keeps the outer level (cur + 1);
for a dedent of more levels the `---` at each intermediate depth (prev - 1 down to cur + 1), as check_dedent.py
--former-p0 requires. A candidate is kept when the old P0 then accepts the file, or refuses with code 13 at a line
after the place (the next place). A candidate that gives any other refusal, or code 13 at the place itself, is
rejected. Columns of closers.tsv: file, line (the closer goes before this original line), levels (levels closed),
closer (`blank` or `--- at depth N[, M...]`, one line per depth listed in order).

prove: the table applied at once gives a copy that the old P0 accepts whole in every file (tail canary), and the
Python bootstrap's C and manifest for that copy are byte-identical to those of the original. Both are produced in one
scratch tree, so paths cannot differ: first with the original kernel files, then with the copies.
"""
from __future__ import annotations

import argparse
import datetime
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from old_p0_check import (UNCLOSED, bootstrap_accepts, choose_closure, depth, first_refusal, git,  # noqa: E402
                          run_producer, sha256, tail_probe)

REPO = Path(git(HERE, "rev-parse", "--show-toplevel"))
MAX_ROUNDS = 400
ENTRIES = {"checks": "DraftChecks" + chr(92) + "run", "acceptance": "DraftAcceptance" + chr(92) + "run"}
TARGETS = {"linux": ("lp64", "linux"), "win": ("llp64", "win")}


def load_producer(build2: Path, closure_name: str) -> dict:
    config = json.loads((build2 / "lmx_dev" / "config.json").read_text(encoding="utf-8"))
    name = choose_closure(config, build2.parent, closure_name)
    closure = config["closures"][name]
    graph = Path(closure["variables"]["graph"])
    stage_src = Path(closure["stage"]) / "src"
    digest = sha256(graph)
    pinned = {}
    for line in Path(closure["pinsManifest"]).read_text(encoding="utf-8", errors="replace").splitlines():
        parts = line.split(None, 1)
        if len(parts) == 2:
            pinned[os.path.normcase(os.path.abspath(parts[1].strip().lstrip("*")))] = parts[0].lower()
    if pinned.get(os.path.normcase(os.path.abspath(str(graph)))) != digest:
        raise SystemExit(f"closure {name}: producer {graph} does not match its pinned hash")
    return {"name": name, "accepted": closure.get("acceptedRevision"), "graph": graph, "stage_src": stage_src,
            "env": dict(os.environ, **config.get("environment", {})), "sha256": digest}


def build(original: list[str], decisions: dict) -> tuple[list[str], list[int | None]]:
    """Original lines with the closers of each decided index inserted before it; origin is 1-based or None."""
    out: list[str] = []
    origin: list[int | None] = []
    for index, raw in enumerate(original):
        if index in decisions:
            kind, depths = decisions[index]
            if kind == "blank":
                out.append("\n")
                origin.append(None)
            else:
                for level in depths:
                    out.append("    " * level + "---\n")
                    origin.append(None)
        out.append(raw)
        origin.append(index + 1)
    return out, origin


def previous_depth(original: list[str], index: int) -> int:
    for back in range(index - 1, -1, -1):
        current = depth(original[back].rstrip("\r\n"))
        if current is not None:
            return current
    return 0


def candidates(prev: int, cur: int) -> list[tuple[str, list[int]]]:
    """Blank first; then the closers that keep each step at most one level (a single dash only for two levels)."""
    options: list[tuple[str, list[int]]] = [("blank", [])]
    if prev - cur == 2:
        options.append(("dash", [cur + 1]))
    elif prev - cur > 2:
        options.append(("dash", list(range(prev - 1, cur, -1))))
    return options


def closer_text(kind: str, depths: list[int]) -> str:
    if kind == "blank":
        return "blank"
    return "--- at depth " + ", ".join(str(level) for level in depths)


def run_lines(producer: dict, lines: list[str], scratch: Path) -> tuple[int, str]:
    probe = scratch / "place.lm2"
    probe.write_text("".join(lines), encoding="utf-8", newline="")
    return run_producer(producer["graph"], producer["stage_src"], producer["env"], probe)


BOOT: dict = {}  # {"dir": the bootstrap folder of the extracted tree}; set by the commands before any search
MAX_RUNS = 3000  # old P0 runs per file before a file is reported as unresolved


def probe(producer: dict, original: list[str], decisions: dict, scratch: Path):
    lines, origin = build(original, decisions)
    code, output = run_lines(producer, lines, scratch)
    return code, first_refusal(output), origin, lines


def fence(statement) -> bool:
    """A closer line: a dash fence (`---`) is not a statement of the bootstrap tree."""
    return bool(statement.tokens) and all(token.text.startswith("-") and set(token.text) <= {"-"}
                                          for token in statement.tokens)


def tree_dump(text: str, path: str) -> list | None:
    """The Python bootstrap parse of a text as a list of (depth, tokens), closers left out; None if it refuses."""
    sys.path.insert(0, BOOT["dir"])
    try:
        from syntax import BootstrapError, parse_source  # noqa: PLC0415 (from the extracted tree)
    finally:
        sys.path.remove(BOOT["dir"])
    try:
        statements = parse_source(text, path)
    except BootstrapError:
        return None
    out: list = []

    def walk(items, level):
        for statement in items:
            if fence(statement) or not statement.tokens:
                continue
            out.append((level, tuple(token.text for token in statement.tokens)))
            walk(statement.children, level + 1)

    walk(statements, 0)
    return out


def table_for(producer: dict, text: str, scratch: Path, path: str) -> tuple[str, list[dict], dict | None]:
    """Choose one closer for each place by depth-first search with backtracking.

    A place is a dedent of two or more levels at the line the old P0 refuses (code 13, or a later refusal such as
    code 17 that a closer at that dedent can repair). Candidates are tried in order (see candidates). A decision is
    kept only while the old P0 goes on AND the Python bootstrap parse of the copy equals the parse of the original:
    a blank line before a dedent can change the bootstrap tree, a dash fence does not. A failure undoes the most recent
    decision that has another candidate. The file is accepted when the old P0 accepts the copy with all decisions.
    """
    original = text.splitlines(keepends=True)
    original_tree = tree_dump(text, path)
    if original_tree is None:
        return "unparsed", [], {"message": "the bootstrap refuses the original text"}
    decisions: dict[int, tuple[str, list[int]]] = {}
    points: list[dict] = []
    runs = 0
    first_failure: dict | None = None
    while True:
        code, found, origin, lines = probe(producer, original, decisions, scratch)
        runs += 1
        if runs > MAX_RUNS:
            return "unresolved", [], {"reason": "more than %d runs" % MAX_RUNS}
        tree_ok = tree_dump("".join(lines), path) == original_tree
        if tree_ok and code == 0:
            break
        if tree_ok:
            if found is None:
                return "unparsed", [], {"message": "no refusal line"}
            line = origin[found[1] - 1] if 0 < found[1] <= len(origin) else None
            if line is not None and (line - 1) not in decisions:
                index = line - 1
                prev = previous_depth(original, index)
                cur = depth(original[index].rstrip("\r\n"))
                if prev - cur >= 2:
                    options = candidates(prev, cur)
                    points.append({"index": index, "options": options, "pos": 0})
                    decisions[index] = options[0]
                    continue
            failure = {"code": found[0], "line": line, "message": found[3]}
        else:
            failure = {"code": "tree", "line": None,
                       "message": "the bootstrap parse of the copy differs from the original"}
        if first_failure is None:
            first_failure = failure
        resumed = False
        while points:
            point = points.pop()
            decisions.pop(point["index"], None)
            if point["pos"] + 1 < len(point["options"]):
                point["pos"] += 1
                decisions[point["index"]] = point["options"][point["pos"]]
                points.append(point)
                resumed = True
                break
        if not resumed:
            if first_failure["code"] == UNCLOSED:
                return "unresolved", [], dict(first_failure, reason="no closer order works")
            return "refused", [], first_failure
    rows = []
    for index in sorted(decisions):
        prev = previous_depth(original, index)
        cur = depth(original[index].rstrip("\r\n"))
        kind, depths = decisions[index]
        rows.append({"line": index + 1, "levels": prev - cur, "closer": closer_text(kind, depths)})
    return "accepted", rows, {"runs": runs}


def read_table(path: Path) -> dict[str, list[tuple[int, list[str] | None]]]:
    """file -> [(line, depths or None for blank)] with depths in the order written."""
    table: dict[str, list[tuple[int, list[str] | None]]] = {}
    lines = path.read_text(encoding="utf-8").splitlines()
    for row in lines[1:]:
        if not row.strip():
            continue
        file, line, _levels, closer = row.split("\t")
        if closer == "blank":
            table.setdefault(file, []).append((int(line), None))
        else:
            depths = [int(part.strip()) for part in closer.split("at depth", 1)[1].split(",")]
            table.setdefault(file, []).append((int(line), depths))
    return table


def apply_table(text: str, rows: list[tuple[int, list[int] | None]]) -> list[str]:
    decisions = {}
    for line, depths in rows:
        decisions[line - 1] = ("blank", []) if depths is None else ("dash", depths)
    original = text.splitlines(keepends=True)
    lines, _origin = build(original, decisions)
    return lines


def sources_of(root: Path) -> list[Path]:
    kernel = root / "lmx-dev" / "kernel-draft"
    return sorted((kernel / "kernel").glob("*.lm2")) + sorted((kernel / "tests").glob("*.lm2"))


def translate(root: Path, entry: str, target_key: str, out: Path) -> dict:
    sys.path.insert(0, str(root))
    from tools.lmx_dev.new_sources import source_set  # noqa: PLC0415 (imported from the extracted tree)
    data_model, target_os = TARGETS[target_key]
    req = source_set(root, root / "lmx-dev/kernel-draft/tests/acceptance.lm2", ENTRIES[entry],
                     {"data_model": data_model, "target_os": target_os})
    manifest = out.with_suffix(".json")
    argv = [sys.executable, "-B", str(root / "lmx-dev" / "bootstrap" / "bootstrap.py"), *req["sources"],
            "--entry=" + ENTRIES[entry], "--data-model", data_model, "--target-os", target_os,
            "-o", str(out), "--manifest", str(manifest)]
    started = datetime.datetime.now()
    result = subprocess.run(argv, capture_output=True, text=True, timeout=7200, cwd=str(root))
    seconds = round((datetime.datetime.now() - started).total_seconds(), 1)
    if result.returncode:
        return {"ok": False, "error": result.stderr[-400:], "seconds": seconds}
    return {"ok": True, "c": out, "manifest": manifest, "seconds": seconds}


def cmd_table(args: argparse.Namespace) -> int:
    build2 = Path(args.build2).resolve()
    producer = load_producer(build2, args.closure)
    revision = git(HERE, "rev-parse", args.rev)
    work = Path(tempfile.mkdtemp(prefix="old-p0-closers-"))
    try:
        archive = subprocess.run(["git", "-C", str(REPO), "archive", revision, "lmx-dev/kernel-draft",
                                  "lmx-dev/bootstrap"], capture_output=True, check=True).stdout
        subprocess.run(["tar", "-x", "-C", str(work)], input=archive, check=True)
        BOOT["dir"] = str(work / "lmx-dev" / "bootstrap")
        scratch = work / "scratch"
        scratch.mkdir()
        out_rows: list[str] = []
        summary: list[dict] = []
        for path in sources_of(work):
            relative = path.relative_to(work).as_posix()
            text = path.read_text(encoding="utf-8")
            status, rows, detail = table_for(producer, text, scratch, relative)
            for row in rows:
                out_rows.append(f"{relative}\t{row['line']}\t{row['levels']}\t{row['closer']}")
            summary.append({"file": relative, "status": status, "places": len(rows),
                            "blank": sum(r["closer"] == "blank" for r in rows),
                            "dash": sum(r["closer"] != "blank" for r in rows), "detail": detail})
            print(f"{status} {relative} places={len(rows)}", flush=True)
    finally:
        shutil.rmtree(work, ignore_errors=True)
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    (out / "closers.tsv").write_text("file\tline\tlevels\tcloser\n" + "\n".join(out_rows) + "\n",
                                     encoding="utf-8", newline="\n")
    (out / "closers-summary.json").write_text(json.dumps({"revision": revision, "producer": producer["sha256"],
                                                          "files": summary}, indent=2, ensure_ascii=False) + "\n",
                                              encoding="utf-8", newline="\n")
    print(json.dumps({"revision": revision, "files": len(summary), "places": len(out_rows),
                      "unresolved": sum(s["status"] != "accepted" for s in summary)}))
    return 0


def cmd_prove(args: argparse.Namespace) -> int:
    build2 = Path(args.build2).resolve()
    producer = load_producer(build2, args.closure)
    revision = git(HERE, "rev-parse", args.rev)
    table = read_table(Path(args.table))
    work = Path(tempfile.mkdtemp(prefix="old-p0-prove-"))
    report: dict = {"revision": revision, "producer": producer["sha256"], "p0": [], "bootstrap": []}
    try:
        archive = subprocess.run(["git", "-C", str(REPO), "archive", revision, "lmx-dev/kernel-draft",
                                  "lmx-dev/bootstrap", "tools/lmx_dev"], capture_output=True, check=True).stdout
        subprocess.run(["tar", "-x", "-C", str(work)], input=archive, check=True)
        BOOT["dir"] = str(work / "lmx-dev" / "bootstrap")
        scratch = work / "scratch"
        scratch.mkdir()
        originals = {p.relative_to(work).as_posix(): p.read_text(encoding="utf-8") for p in sources_of(work)}
        closed = {}
        for relative, text in originals.items():
            rows = table.get(relative, [])
            lines = apply_table(text, rows)
            closed[relative] = "".join(lines)
            code, output = run_lines(producer, lines, scratch)
            tail = tail_probe(producer["graph"], producer["stage_src"], producer["env"], lines, scratch) \
                if code == 0 else None
            tree_same = tree_dump(text, relative) == tree_dump("".join(lines), relative)
            report["p0"].append({"file": relative, "closers": len(rows),
                                 "accepted": code == 0, "checkedWhole": bool(tail and tail["checkedWhole"]),
                                 "bootstrapTreeSame": tree_same,
                                 "refusal": None if code == 0 else first_refusal(output)})
            print(f"p0 {'accepted' if code == 0 else 'REFUSED'} {relative} closers={len(rows)}", flush=True)
        for entry in args.entries.split(","):
            for target in args.targets.split(","):
                orig = translate(work, entry, target, scratch / f"{entry}-{target}-original.c")
                if not orig["ok"]:
                    report["bootstrap"].append({"entry": entry, "target": target, "error": orig["error"]})
                    continue
                for relative, text in closed.items():
                    (work / relative).write_text(text, encoding="utf-8", newline="")
                closed_run = translate(work, entry, target, scratch / f"{entry}-{target}-closed.c")
                for relative, text in originals.items():
                    (work / relative).write_text(text, encoding="utf-8", newline="")
                if not closed_run["ok"]:
                    report["bootstrap"].append({"entry": entry, "target": target, "error": closed_run["error"]})
                    continue
                same_c = orig["c"].read_bytes() == closed_run["c"].read_bytes()
                same_m = orig["manifest"].read_bytes() == closed_run["manifest"].read_bytes()
                report["bootstrap"].append({"entry": entry, "target": target, "cIdentical": same_c,
                                            "manifestIdentical": same_m,
                                            "cBytes": orig["c"].stat().st_size,
                                            "seconds": [orig["seconds"], closed_run["seconds"]]})
                print(f"bootstrap {entry} {target} C={same_c} manifest={same_m}", flush=True)
    finally:
        shutil.rmtree(work, ignore_errors=True)
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    (out / f"proof-{args.tag}.json").write_text(json.dumps(report, indent=2, ensure_ascii=False, default=str) + "\n",
                                    encoding="utf-8", newline="\n")
    print(json.dumps({"p0Accepted": sum(p["accepted"] for p in report["p0"]),
                      "p0CheckedWhole": sum(p["checkedWhole"] for p in report["p0"]),
                      "bootstrap": [(b["entry"], b["target"], b.get("cIdentical"), b.get("manifestIdentical"))
                                    for b in report["bootstrap"]]}))
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = parser.add_subparsers(dest="command", required=True)
    for name in ("table", "prove"):
        item = sub.add_parser(name)
        item.add_argument("--build2", required=True)
        item.add_argument("--rev", default="HEAD")
        item.add_argument("--closure", default="latest")
        item.add_argument("--out", default=str(HERE))
        if name == "prove":
            item.add_argument("--table", required=True)
            item.add_argument("--entries", default="checks,acceptance")
            item.add_argument("--targets", default="linux,win")
            item.add_argument("--tag", default="all")
    args = parser.parse_args()
    return cmd_table(args) if args.command == "table" else cmd_prove(args)


if __name__ == "__main__":
    sys.exit(main())
