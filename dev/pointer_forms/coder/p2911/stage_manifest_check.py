"""Compare the files a build stage holds on disk with the entries of its manifest (inputs.sha256).

    python -I -B stage_manifest_check.py STAGE [--show N]

coder, 4 December 2026. A lead's reading tool, found on 4 December: `quick_s5.py` plans a short build by comparing
the manifests of the reference and the new stage, so a file the manifest does not name is invisible to the plan. The
stage copier lists every file under `src/` and `tools/` (the producers) and only those `tests/` that the base stage
already held; a test added by the overlay lies on disk and is run by the suite, but its edits do not appear in
`quick-plan.log` (the stand `tests/dyn/graph_place_spec.lm2` between linux-s5-05 and linux-s5-09). Prints, per
top-level directory: files on disk, entries in the manifest, on disk but not named (with the first N), named but
absent. `inputs.sha256` names the files of the overlay tree only; the files of the base stage (`src/l1src/*.lm1` and
the other `.lm1` of the L1 seed, listed in `inputs.list`) lie on disk unnamed and are the same for every stage of that
base. Exit status 1 when an LMX source (`.lm2`) under `src/` or `tools/` is on disk and not named -- a change to it
would leave the producers of a quick build stale. Tests added by the overlay are reported, not failed: the suite runs
them from disk, only the report of the plan does not see their edits.
"""
import sys
from collections import defaultdict
from pathlib import Path


def main():
    rest = sys.argv[1:]
    show = 12
    if "--show" in rest:
        at = rest.index("--show")
        show = int(rest[at + 1])
        del rest[at:at + 2]
    if len(rest) != 1:
        raise SystemExit(__doc__)
    stage = Path(rest[0])
    named = set()
    for line in (stage / "inputs.sha256").read_text(encoding="utf-8").splitlines():
        digest, name = line.split("  ", 1)
        named.add(name.replace("\\", "/"))
    on_disk = set()
    for path in stage.rglob("*"):
        if path.is_file():
            rel = path.relative_to(stage).as_posix()
            if rel.startswith(("opus-", "headers/")) or rel in ("inputs.sha256", "inputs.list", "NEW-FILES.txt"):
                continue
            on_disk.add(rel)
    groups = defaultdict(lambda: [set(), set()])
    for rel in on_disk | named:
        key = rel.split("/", 1)[0] if "/" in rel else "(root)"
        if rel in on_disk:
            groups[key][0].add(rel)
        if rel in named:
            groups[key][1].add(rel)
    status = 0
    for key in sorted(groups):
        disk, man = groups[key]
        unnamed, absent = sorted(disk - man), sorted(man - disk)
        print(f"{key:12} on disk {len(disk):5}  named {len(man):5}  on disk not named {len(unnamed):4}  named absent {len(absent):3}")
        for rel in unnamed[:show]:
            print(f"    not named  {rel}")
        for rel in absent[:show]:
            print(f"    absent     {rel}")
        if key in ("src", "tools") and any(rel.endswith(".lm2") for rel in unnamed):
            status = 1
    return status


if __name__ == "__main__":
    raise SystemExit(main())
