#!/usr/bin/env python3
"""Plans the batches of the examples rerun (examples batch, 23 December 2026), from the checkout root:
    python3 -B dev/k3-work/mac-haiku/examples-batch/plan_batches.py
A program is done when a single-run chunk log (build/examples/rerun/logs/chunk1.txt to chunk5.txt) has a line for it; the
other programs are batched. Two programs that declare the same top group name (a column-0 line `name:` with nothing after the
colon; `include:` is a directive, not a group) never share a batch. The split is balanced (15, 15, 15, 15, 15, 14) and each
batch keeps its programs in name order. Writes batches.tsv: batch number, size, names."""
import pathlib
import random
import re
import sys

ROOT = pathlib.Path.cwd()
PROGRAMS = ROOT / "dev/k3-work/examples/programs"
LOGS = ROOT / "build/examples/rerun/logs"
HERE = ROOT / "dev/k3-work/mac-haiku/examples-batch"
GROUP = re.compile(r"^([A-Za-z_][A-Za-z0-9_]*):[ \t]*$")
SIZES = [15, 15, 15, 15, 15, 14]


def groups(name):
    found = set()
    for line in (PROGRAMS / f"{name}.lm2").read_text(encoding="utf-8", errors="replace").split("\n"):
        one = GROUP.match(line)
        if one and one.group(1) != "include":
            found.add(one.group(1))
    return found


def done_names():
    names = set()
    for log in sorted(LOGS.glob("chunk*.txt")):
        for line in log.read_text(encoding="utf-8").splitlines():
            if line.strip():
                names.add(line.split()[0])
    return names


def balanced(names, neighbours, sizes, seed):
    """A split into batches of the given sizes with no two neighbours together: min-conflicts local search by swaps."""
    rng = random.Random(seed)
    slots = [index for index, size in enumerate(sizes) for _ in range(size)]
    rng.shuffle(slots)
    where = {name: slots[i] for i, name in enumerate(names)}

    def clash(name, batch):
        return sum(1 for other in neighbours[name] if where[other] == batch)

    for _ in range(400000):
        bad = [n for n in names if clash(n, where[n]) > 0]
        if not bad:
            return where
        one, other = rng.choice(bad), rng.choice(names)
        if where[one] == where[other]:
            continue
        before = clash(one, where[one]) + clash(other, where[other])
        where[one], where[other] = where[other], where[one]
        after = clash(one, where[one]) + clash(other, where[other])
        if after > before and rng.random() > 0.02:
            where[one], where[other] = where[other], where[one]
    return None


def main():
    every = sorted(path.stem for path in PROGRAMS.glob("*.lm2"))
    done = done_names()
    batched = [name for name in every if name not in done]
    owners = {}
    for name in batched:
        for group in groups(name):
            owners.setdefault(group, []).append(name)
    neighbours = {name: set() for name in batched}
    for names in owners.values():
        for one in names:
            neighbours[one].update(other for other in names if other != one)
    shared = {group: names for group, names in owners.items() if len(names) > 1}
    print(f"programs {len(every)}, done in chunk logs {len(every) - len(batched)}, to batch {len(batched)}")
    print(f"groups shared by batched programs: {len(shared)}; the most programs sharing one group: "
          f"{max((len(v) for v in shared.values()), default=0)} (so at least that many batches)")
    where = None
    for seed in range(1, 60):
        where = balanced(batched, neighbours, SIZES, seed)
        if where:
            break
    if not where:
        sys.exit("no split found")
    lines = []
    for number, members in enumerate(sorted((sorted(n for n in batched if where[n] == i) for i in range(len(SIZES))),
                                            key=lambda m: m[0]), start=1):
        clashes = sum(1 for n in members for o in neighbours[n] if o in members)
        lines.append(f"{number}\t{len(members)}\t{' '.join(members)}")
        print(f"batch {number} ({len(members)}, shared groups inside {clashes}): {' '.join(members)}")
    (HERE / "batches.tsv").write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
