"""Rebuild a private 29.11.2 candidate from the verified 29.12 writer package.

    python -I -B dev/pointer_forms/codex/p2911/replay_copy.py CHECKPOINT NEW_DIRECTORY
"""
import argparse
import hashlib
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
PRODUCER = ROOT / "dev/leaf_writer/opus/l1"
LINK_OVERLAY = HERE.parent / "p2912/integration-a4e/overlay"
LINK_MANIFEST = "705de609b946a9dc3bb0fbdcba7a2df99ea5425d6bc8ba81be064fc9c0da3ed0"
FILES = (
    "src/l2src/l2_graph_tool.lm2",
    "src/l2src/lmx_graph.lm2",
    "src/l2src/lmx_graph_run.lm2",
    "src/l2src/lmx_language_words.lm2",
    "tests/dyn/graph_call_word.lm2",
    "tools/build.lm2",
)
LAYOUT = ("shallow-receiver.patch", "composition-demand.patch", "group-place-print.patch")
SOURCES = (*LAYOUT, "composition-sources.patch")
DATA = (*SOURCES, "received-data.patch")
CALLS = (*DATA, "nested-source-and-call.patch")
MERGE_NAMES = (*CALLS, "merge-lexical-names.patch")
SCALARS = (*MERGE_NAMES, "retained-scalar-places.patch")
PRESENCE = (*SCALARS, "admitted-absence.patch")
CHECKPOINTS = {
    "pointer-index": ((*PRESENCE, "pointer-array-index.patch"),
                      "6cc4d12e0d88fb6b20d86561f6bf28308a5f22d72bdf8528b0857177819f3b85"),
    "presence": (PRESENCE,
                 "91d350fe1c12827c08f69b7c3c6452a46aea467ce3a6c4fe2f84e671dfb7aa10"),
    "retained-scalars": (SCALARS,
                         "3341d746502896974a8532b211a54405a0abc1f562f36b53e7d033fce75f4f85"),
    "merge-names": (MERGE_NAMES,
                    "73b8db45a6413862d1da72cd3e80f09b66fc75ebdaae7d995ca8a126a1e2a619"),
    "calls": (CALLS,
              "dff6c45769f4ef419c57df30f228551ee2ab0b80b5e7dcdb192299de8a1dc6b4"),
    "sources": (SOURCES, "36890b05f6c1222c0a0cc00199665434ced7103e2099dfa3750ac4013a8de89c"),
    "data": (DATA,
             "1d2db416bc126821804075e65e911382a24dbdae7b8a4fee82537b5e4b585be0"),
    "layout": (LAYOUT,
               "37b79094f46e58e0d485b802992b24a4b2d7a3ac6bfc07c8b4e376dc8da89f9c"),
    "demand": (("shallow-receiver.patch", "composition-demand.patch"),
               "53b0cecc743cb099b0bcc4f08c9b3aea40224d0e1da65f0d7e00e340359a8f8b"),
    "receiver": (("shallow-receiver.patch",),
                 "9c429d8b64858d5f98433e34e0bad808353fcdc07e190317305cd86f94839a3b"),
}


def verify(tree, expected):
    actual = hashlib.sha256((tree / "inputs.sha256").read_bytes()).hexdigest()
    if actual != expected:
        raise ValueError(f"{tree}: expected manifest {expected}, got {actual}")


def overlay(base, destination, changes):
    subprocess.run([sys.executable, "-I", "-B", PRODUCER / "overlay_tree.py",
                    ROOT, base, destination, changes], check=True)


def replay(checkpoint, destination):
    if destination.exists():
        raise FileExistsError(destination)
    destination.parent.mkdir(parents=True, exist_ok=True)
    patches, digest = CHECKPOINTS[checkpoint]
    with tempfile.TemporaryDirectory(dir=destination.parent) as work:
        scratch = Path(work)
        base = scratch / "base"
        overlay(PRODUCER / "tree-a4e", base, LINK_OVERLAY)
        verify(base, LINK_MANIFEST)
        changes = scratch / "changes"
        for name in FILES:
            target = changes / name
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(base / name, target)
        for patch in patches:
            subprocess.run(["git", "apply", "--no-index", "--whitespace=error", HERE / patch],
                           cwd=changes, check=True)
        tree = scratch / "tree"
        overlay(base, tree, changes)
        verify(tree, digest)
        tree.rename(destination)
    print(f"{destination}\ninputs.sha256 {digest}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("checkpoint", choices=CHECKPOINTS)
    parser.add_argument("destination", type=Path)
    args = parser.parse_args()
    replay(args.checkpoint, args.destination.resolve())
