"""Compare full node projections from two production Graph parsers."""

import argparse
import difflib
import json
import subprocess
from pathlib import Path


def parse(graph, source, output):
    command = [graph, "0", "entry", "0", "--", "p0", source, "nodes"]
    run = subprocess.run(command, cwd=output, capture_output=True, text=True,
                         encoding="utf-8", errors="replace", timeout=15)
    return run.returncode, run.stdout + run.stderr


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("repo", type=Path)
    cli.add_argument("before", type=Path)
    cli.add_argument("after", type=Path)
    cli.add_argument("output", type=Path)
    args = cli.parse_args()
    args.output.mkdir()
    manifest = args.repo / "tests/parser/current/expectations.json"
    paths = sorted({row["path"] for row in json.loads(manifest.read_text(encoding="utf-8"))})
    changes = []
    exit_changes = 0
    for i, name in enumerate(paths, 1):
        source = args.repo / name
        if not source.is_file():
            changes.append({"source": name, "status": "missing"})
            continue
        before_exit, before = parse(args.before, source, args.output)
        after_exit, after = parse(args.after, source, args.output)
        if (before_exit, before) == (after_exit, after):
            continue
        diff_name = f"{i:03d}.diff"
        diff = difflib.unified_diff(before.splitlines(keepends=True), after.splitlines(keepends=True),
                                    fromfile="before", tofile="after")
        (args.output / diff_name).write_text("".join(diff), encoding="utf-8")
        changes.append({"source": name, "before": before_exit, "after": after_exit, "diff": diff_name})
        exit_changes += before_exit != after_exit
    result = {"sources": len(paths), "exit_changes": exit_changes, "changes": changes}
    (args.output / "report.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(f"{len(paths)} distinct parser inputs, {len(changes)} changes, {exit_changes} changed exits")


if __name__ == "__main__":
    main()
