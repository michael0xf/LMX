"""Prepare the explicit-call GC unit and its copy-received DATA variant in a fresh stage.

    python -I -B dev/pointer_forms/codex/p2911/prepare_copy_gc.py BUILT_STAGE NEW_STAGE

Both rows use the same native sweep callback, runtime and expected return value.
The resulting tests/copy-roots.tsv is an ordinary lmxtool suite list.
"""
import argparse
import shutil
from pathlib import Path


DIRECT = r"Host:\n    int: a 1\n    return: int\n    add:\n        probe()\n        return: a\n"
COMPOSED = (
    r"Fields:\n    int: a 1\n    return: int\n    Box:\n        int: stamp 2\n    end: Box\nend: Fields\n\n"
    r"Host:\n    copy(@Fields)\n    add:\n        probe()\n        return: a + (Box\\stamp - 2)\n"
)


def prepare(stage, destination):
    original = stage / "tests/dyn/graph_call_explicit_roots.lm2"
    source = original.read_bytes()
    pattern = DIRECT.encode()
    if source.count(pattern) != 1:
        raise ValueError(f"{original} does not contain the expected Host and sweep callback")
    if stage == destination or stage in destination.parents:
        raise ValueError("Choose a new stage outside the built stage")
    destination.mkdir(parents=True, exist_ok=False)
    for directory in ("src", "headers"):
        shutil.copytree(stage / directory, destination / directory)
    units = destination / "tests/dyn"
    units.mkdir(parents=True)
    shutil.copyfile(original, units / original.name)
    composed = units / "graph_copy_received_roots.lm2"
    composed.write_bytes(source.replace(pattern, COMPOSED.encode()))
    cases = destination / "tests/copy-roots.tsv"
    cases.write_bytes("".join(
        f"machine\tdyn/{filename}\t7\tnf\tcer_roots_check\n"
        for filename in (original.name, composed.name)
    ).encode())
    return cases


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stage", type=Path)
    parser.add_argument("destination", type=Path)
    args = parser.parse_args()
    print(prepare(args.stage.resolve(), args.destination.resolve()))
