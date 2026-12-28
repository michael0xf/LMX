#!/usr/bin/env python3
# 229, URGENT (opus, 28 December): every program with `test:` fell with exit 139. The checks' Thread of the tool's short way gives the turn back and then does one
# turn more; it stands under `above`, a parent made aside that nobody waits for, and since apply_thread_program_graph its arena holds the maker's program_graph, the
# tool's arena, which Stub\finish releases first. The tool now stops and settles what it made before it returns the verdict. usage: python3 -I apply_229_race.py TREE
import sys, pathlib

p = pathlib.Path(sys.argv[1]) / "lmx-dev/kernel-3/kernel/tool.lm2"
b = p.read_bytes()
nl = "\r\n" if b"\r\n" in b else "\n"
s = b.decode("utf-8").replace("\r\n", "\n")


def once(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old)
    s = s.replace(old, new)


once('''ToolBuild:
    build:
        stage :int 0
        verdict :int 0
''', '''ToolBuild:
    build:
        stage :int 0
        verdict :int 0
        # the parent Thread made aside for the checks, and its arena: the addresses, as numbers
        holder :size_t 0U
        above :size_t 0U
''')
once('''                if: ToolBuild\\build\\stage = 1
                    if: ToolBuild\\build\\verdict != 0
''', '''                if: ToolBuild\\build\\stage = 1
                    # THE CHECKS' THREAD IS STOPPED AND SETTLED BEFORE THE VERDICT IS RETURNED: it gives the turn back and then does one turn more, which reads the
                    # kernel's graph in the arena that the program's end releases, and no other Thread waits for it
                    if: ToolBuild\\build\\holder != 0U
                        holder :@KernelLmx (cast: (@KernelLmx) (cast: (uintptr_t) ToolBuild\\build\\holder))
                        made_in :@KernelArena (cast: (@KernelArena) (cast: (uintptr_t) ToolBuild\\build\\above))
                        ToolBuild\\build\\holder := 0U
                        if: Settle\\item_arena_deadline\\one_level(holder made_in Clock\\size_t\\now() + 10000U) != 0 || ThreadMail\\arena_item\\close(made_in holder) != 0
                            Platform\\text\\line("tool: the Thread of the checks of the build is still at work: its memory is not given back")
                        else:
                            Ownership\\arena\\release(made_in)
                    if: ToolBuild\\build\\verdict != 0
''')
once('''                                        ToolBuild\\build\\stage := 1
                                        sys.endturn()
''', '''                                        ToolBuild\\build\\holder := (cast: (size_t) (cast: (uintptr_t) parent_thread))
                                        ToolBuild\\build\\above := (cast: (size_t) (cast: (uintptr_t) above))
                                        ToolBuild\\build\\stage := 1
                                        sys.endturn()
''')
p.write_bytes(s.replace("\n", nl).encode("utf-8"))
print("applied 229 race")
