"""The first native run of generation 1 of the build tool, in a generated copy of the tree, with a stand-in for each part that
is not on main yet (dev/k3-actors/fable/GENERATIONS-20261219.md, section 1).

Usage: python first_native.py [--wsl]

1. Copies lmx-dev/kernel-3 (the kernel, ToolEntry, the program file, the recipe) to build/first-native/tree, a generated
   folder of this checkout that the script makes anew each time.
2. Puts the stand-ins into the copy: the walk of the unit (stand-ins/unit.lm2) and the reading of an L1 text through the
   parser service (stand-ins/l1_graph_read.txt, inserted into l1_graph.lm2). ToolEntry then opens a Thread with a parser
   service in the copy, as tests/flat_driver.lm2 does; the real ToolEntry opens the bare Thread, for the Reader of Haiku.
3. Translates ToolEntry\\run by the Python bootstrap: the C is build/first-native/lmx.c. A refusal is printed as the
   bootstrap prints it, and the exit is 1.
4. With --wsl: first_native_wsl.sh compiles the C on WSL by the pinned TinyCC and runs the program with the four launch
   values of generation 1; the product is build/first-native/product/lmx.c.

The translation is a bootstrap run of the kernel closure: about four minutes and 700 MiB on Windows; a window of the
coordinator (haiku) is asked for it, and another for the native build on WSL.
"""
from __future__ import annotations

import argparse
from pathlib import Path
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[4]  # dev/k3-actors/coder/first-native/first_native.py
HERE = Path(__file__).resolve().parent
TREE = ROOT / "lmx-dev/kernel-3"
# The tree of the run is this checkout's lmx-dev/kernel-3, or another checkout's (--kernel3: a tree on another chain, with the
# seam of the kernel in it); the generated folder is build/first-native of the checkout that holds that tree
OUT = ROOT / "build/first-native"

# ToolEntry of the copy opens the Thread the driver of tests opens, with a parser service and a turn limit that a text
# cannot use up; the real ToolEntry opens the bare Thread (Message\\arena_graph\\thread).
BARE = ("        thread :@KernelLmx Message\\arena_graph\\thread(arena Graph\\arena_parent_count\\create(arena 0 0U))\n"
        "        if: thread = 0\n"
        "            return: 4\n")
SERVED = ("        thread :@KernelLmx Thread\\arena_graph_limit\\create(arena Graph\\arena_parent_count\\create(arena 0 0U) 3600000U)\n"
          "        if: thread = 0\n"
          "            return: 4\n"
          "        if: ParserService\\arena_thread\\start(arena thread) != 0\n"
          "            return: 5\n")
GRAPH_HEAD = "L1Graph:\n    import: @layout\n"
SOURCES_STEP = "            # 2. THE SOURCES: every file of every component"
# With --shape, the lines of stand-ins/recipe_shape.txt go before that step of the copy's tool: a print of the shape of the
# graph of the recipe as the Reader built it (a print of the copy alone, for whoever writes a reader of that shape).
KERNEL3 = TREE
REAL_UNIT = False
NO_STAND_INS = False
BOUND = 600


def replace_once(path: Path, old: str, new: str, what: str) -> None:
    text = path.read_text(encoding="utf-8")
    if text.count(old) != 1:
        raise SystemExit(f"{what}: the text to replace is there {text.count(old)} times in {path}, not once")
    path.write_text(text.replace(old, new), encoding="utf-8", newline="\n")


def make_tree(args=None) -> Path:
    """The copy of the tree with its stand-ins (and, with --shape, the print of the recipe's graph)."""
    if KERNEL3.name != "kernel-3" or KERNEL3.parent.name != "lmx-dev" or OUT != KERNEL3.parents[1] / "build/first-native":
        raise SystemExit("the tree must be the lmx-dev/kernel-3 of a checkout, and the generated folder build/first-native of that checkout")
    if OUT.is_dir():
        shutil.rmtree(OUT)  # what an earlier run of this script generated, nothing else
    tree = OUT / "tree"
    tree.mkdir(parents=True)
    shutil.copytree(KERNEL3 / "kernel", tree / "kernel")
    (tree / "tests").mkdir()
    for name in ("tests/tool_entry.lm2", "tool-program.lm2", "recipe.lm2"):
        shutil.copy2(KERNEL3 / name, tree / name)
    if not REAL_UNIT:
        shutil.copy2(HERE / "stand-ins/unit.lm2", tree / "kernel/unit_stand_in.lm2")
    stand_ins = HERE / "stand-ins"
    if not NO_STAND_INS:
        replace_once(tree / "kernel/l1_graph.lm2", GRAPH_HEAD, GRAPH_HEAD + (stand_ins / "l1_graph_read.txt").read_text(encoding="utf-8"),
                     "the stand-in of the L1 read")
        replace_once(tree / "tests/tool_entry.lm2", BARE, SERVED, "the Thread with a parser service")
    if args is not None and args.shape:
        shutil.copy2(stand_ins / "shape.lm2", tree / "kernel/shape_stand_in.lm2")
        replace_once(tree / "kernel/tool.lm2", SOURCES_STEP, (stand_ins / "recipe_shape.txt").read_text(encoding="utf-8") + SOURCES_STEP,
                     "the print of the recipe's graph")
    return tree


def translate(tree: Path) -> int:
    # The bootstrap is the one of the checkout that holds the tree: the bootstrap of this checkout's chain may be older than
    # the kernel of the tree (02:47 on 20 December: an older table of the ABI refused the atomic doors of a newer main)
    checkout = KERNEL3.parents[1]
    argv = [sys.executable, "-B", str(checkout / "lmx-dev/bootstrap/bootstrap.py"), str(tree / "kernel"),
            str(tree / "tests/tool_entry.lm2"), "--entry", "ToolEntry\\run", "--data-model", "lp64", "--target-os", "linux",
            "-o", str(OUT / "lmx.c"), "--timings", str(OUT / "timings.json")]
    print("translate:", " ".join(argv[3:]), flush=True)
    done = subprocess.run(argv, cwd=str(checkout))
    return done.returncode


def native() -> int:
    def in_vm(path: Path) -> str:
        text = str(path.resolve())
        return f"/mnt/{text[0].lower()}/{text[3:].replace(chr(92), '/')}"
    argv = ["wsl.exe", "-d", "Ubuntu", "--exec", "sh", in_vm(HERE / "first_native_wsl.sh"), in_vm(OUT), in_vm(OUT / "tree"), str(BOUND)]
    done = subprocess.run(argv)
    return done.returncode


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--wsl", action="store_true", help="compile and run on WSL after the translation")
    parser.add_argument("--tree", action="store_true", help="make the copy and stop")
    parser.add_argument("--shape", action="store_true",
                        help="the copy's tool also prints the shape of the graph of the recipe (a print of the copy alone)")
    parser.add_argument("--kernel3", action="store", default="",
                        help="the lmx-dev/kernel-3 of another checkout, a tree that holds the seam of the kernel (default: this checkout)")
    parser.add_argument("--real-unit", action="store_true",
                        help="the walk of the kernel itself writes the unit: no stand-in of it is put into the copy")
    parser.add_argument("--no-stand-ins", action="store_true",
                        help="no stand-in at all: neither the stand-in of the L1 read nor the Thread with a parser service (with --real-unit)")
    parser.add_argument("--bound", type=int, default=600,
                        help="the bound of the run of the tool on WSL, in seconds (600): a run that does not end inside it is held")
    args = parser.parse_args()
    global KERNEL3, OUT, REAL_UNIT, NO_STAND_INS, BOUND
    KERNEL3 = Path(args.kernel3).resolve() if args.kernel3 else TREE
    OUT = KERNEL3.parents[1] / "build/first-native"
    REAL_UNIT = bool(args.real_unit)
    NO_STAND_INS = bool(args.no_stand_ins)
    BOUND = args.bound
    tree = make_tree(args)
    print("tree:", tree, "with", sum(1 for _ in (tree / "kernel").glob("*.lm2")), "kernel files", flush=True)
    if args.tree:
        return 0
    code = translate(tree)
    print("translate exit", code, flush=True)
    if code != 0 or not args.wsl:
        return code
    return native()


if __name__ == "__main__":
    sys.exit(main())
