#!/usr/bin/env python3
# coder (21 December 2026): the C of the probe out of the C of a product. main of the copy calls lmx_probe_freeze after Stub\start and
# lmx_probe_report before Stub\finish; the harness (probe_harness.c) is appended with the names the walk gave the methods it asks.
# The copy stands under /tmp/k3-coder-gate/tool/ or in a run folder; the product's own C is not touched.
# usage: python3 mk_probe.py <the C of the product> <the C of the probe to write> <probe_harness.c>
import re
import sys


def main():
    if len(sys.argv) != 4:
        raise SystemExit("usage: mk_probe.py <the C of the product> <the C of the probe> <probe_harness.c>")
    source, target, harness_path = sys.argv[1:4]
    if not re.match(r"^/tmp/(k3-coder-gate/tool/|k3-work-coder-)", target):
        raise SystemExit("mk_probe: the C of the probe stands under /tmp/k3-coder-gate/tool/ or in a run folder of mine: " + target)
    with open(source, encoding="utf-8", newline="") as handle:
        text = handle.read()
    if "\r" in text:
        raise SystemExit("mk_probe: the C of the product holds a carriage return")
    if "lmx_probe" in text:
        raise SystemExit("mk_probe: the C of the product is a copy with the probe already")
    with open(harness_path, encoding="utf-8", newline="") as handle:
        harness = handle.read()

    names = {}
    patterns = {
        "START": r"l_Stub_start_run_[0-9a-f]+",
        "FINISH": r"l_Stub_finish_run_[0-9a-f]+",
        "R0": r"l_R0_R0_R0_[0-9a-f]+",
        "THREAD_ARENA": r"l_Thread_item_to_ref_KernelArena_arena_[0-9a-f]+",
        "CANONICAL": r"l_Types_arena_to_ref_KernelArena_canonical_[0-9a-f]+",
        "THREAD_GRAPH": r"l_Thread_item_to_ref_lmx_program_[0-9a-f]+",
        "WALK_OPEN": r"l_GraphWalk_arena_structure_open_[0-9a-f]+",
        "WALK_STEP": r"l_GraphWalk_walk_to_int_step_[0-9a-f]+",
        "WALK_CLOSE": r"l_GraphWalk_walk_close_[0-9a-f]+",
        "TYPE_BYTES": r"l_Types_item_bytes_[0-9a-f]+",
    }
    for key, pattern in patterns.items():
        found = sorted(set(re.findall(pattern, text)))
        if len(found) != 1:
            raise SystemExit("mk_probe: %s: %d names found, one is needed: %s" % (key, len(found), found[:4]))
        names[key] = found[0]

    # main: the freeze after start, the report before finish; the two prototypes before the first line of main
    head = "int main(int argc, char ** argv)\n{\n    KernelLmx * thread = %s(argc, argv);\n    if (thread == 0) {\n    return 70;\n    }\n" % names["START"]
    tail = "    return %s(thread, result);\n}\n" % names["FINISH"]
    prototype = "int main(int argc, char ** argv);\n"
    for what, piece in (("the head of main", head), ("the end of main", tail), ("the prototype of main", prototype)):
        if text.count(piece) != 1:
            raise SystemExit("mk_probe: %s: %d found, one is needed" % (what, text.count(piece)))
    text = text.replace(prototype, "void lmx_probe_freeze(KernelLmx * thread);\nvoid lmx_probe_report(KernelLmx * thread);\n"
                        "size_t lmx_probe_capacity(size_t bytes);\nvoid * lmx_probe_allocate(size_t bytes);\n" + prototype)
    text = text.replace(head, head + "    lmx_probe_freeze(thread);\n")
    text = text.replace(tail, "    lmx_probe_report(thread);\n" + tail)

    # the block of a chunk: the kernel asks the heap for it as it is; the copy takes it from the probe (a page's start, whole pages)
    blocks = re.findall(r"^    unsigned char \* bytes = (l_Memory_bytes_allocate_[0-9a-f]+)\(capacity\);$", text, re.M)
    if len(blocks) != 1:
        raise SystemExit("mk_probe: the block of a chunk: %d lines found, one is needed" % len(blocks))
    block = "    unsigned char * bytes = %s(capacity);\n" % blocks[0]
    text = text.replace(block, "    capacity = lmx_probe_capacity(capacity);\n    unsigned char * bytes = (unsigned char *) lmx_probe_allocate(capacity);\n")

    known = ""
    for key in ("START", "R0", "FINISH", "THREAD_ARENA", "CANONICAL", "THREAD_GRAPH", "WALK_OPEN", "WALK_STEP", "WALK_CLOSE", "TYPE_BYTES"):
        known += '    fprintf(probe_out, "F %%lx %%s\\n", (unsigned long) (uintptr_t) %s, "%s");\n' % (names[key], names[key])
    harness = harness.replace("    PROBE.KNOWN\n", known)
    for key, name in names.items():
        harness = harness.replace("PROBE." + key.replace("_", "."), name)
    left = [harness[max(0, found.start() - 40):found.end() + 20].replace("\n", "|") for found in re.finditer(r"PROBE\.[A-Z.]+", harness)]
    if left:
        raise SystemExit("mk_probe: words of the harness are not replaced: %s" % left)

    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
        handle.write(harness)
    print("mk_probe: the C of the probe is %s: %d lines, %d bytes" % (target, (text + harness).count("\n"), len(text + harness)))
    for key in sorted(names):
        print("    %s %s" % (key, names[key]))


main()
