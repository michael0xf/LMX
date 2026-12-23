#!/usr/bin/env python3
# kernel_record_edit.py (haiku, 23 December 2026, for fifth, slice 3 probe 2): edits ONE copy of kernel/tool.lm2 (the scratch copy of main that
# kernel_record_probe.sh makes; main itself is not touched). Variant A: the Structure build: (one place, stage) is declared inside module Tool,
# under its immutable: block. Variant B: the Structure is a block of its own, ToolBuild, outside immutable:, and the method writes ToolBuild.
# In both, the first lines of the tool's launch method (arena_launch, run) write the place to 1, read it back and print the result.
import io
import sys

path, variant = sys.argv[1], sys.argv[2]
if variant not in ("A", "B"):
    sys.exit("variant must be A or B")
src = io.open(path, encoding="utf-8", newline="\n").read().split("\n")
al = src.index("        arena_launch:")
run = None
for i in range(al, al + 12):
    if src[i] == "            run:":
        run = i
        break
if run is None:
    sys.exit("no run: under arena_launch")
owner = "ToolBuild" if variant == "B" else "Tool"
probe = [
    r"                # probe 2 of slice 3 (haiku, 23 December 2026, for fifth): the place written, read back and printed",
    r"                " + owner + r"\build\stage := 1",
    r"                if: " + owner + r"\build\stage = 1",
    r'                    Platform\text\line("tool record probe: the stage read back is 1")',
    r"                if: " + owner + r"\build\stage != 1",
    r'                    Platform\text\line("tool record probe: the stage read back is not 1")',
]
src[run + 1:run + 1] = probe
if variant == "A":
    p = src.index("        path:")
    src[p:p] = [r"        build:", r"            stage :int 0"]
else:
    imm = src.index("immutable:")
    src[imm:imm] = [r"ToolBuild:", r"    build:", r"        stage :int 0"]
io.open(path, "w", encoding="utf-8", newline="\n").write("\n".join(src))
print("edited variant " + variant + ": probe lines " + str(len(probe)))
