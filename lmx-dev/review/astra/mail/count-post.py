"""Count executed instructions in one generated unit, without libc. Linux x86-64 GCC.
Adapted from ../merge-copier/meter/count.py. No changes to the generated C.
"""
from pathlib import Path
import re

targets = {
    "l_Post_arena_box_target_donor_accept_": ("accept", "sent"),
    "l_Post_arena_box_to_ref_lmx_take_receive_": ("take", "taken"),
    "l_Stress_rounds_measure_": ("probe", None),
}
counters = ("accept", "take", "sent", "taken")
out = [f"\t.local post_count_{name}\n\t.comm post_count_{name},8,8\n"
       for name in ("total", *counters)]
block = []
active = None
seen = set()
reports = 0


def subtotal(op):
    name, runs = active
    out.extend(["\tpushfq\n\tpushq %rax\n\tmovq post_count_total(%rip), %rax\n",
                f"\t{op}q %rax, post_count_{name}(%rip)\n"])
    if op == "add":
        out.append(f"\tincq post_count_{runs}(%rip)\n")
    out.append("\tpopq %rax\n\tpopfq\n")


def emit():
    global reports
    if not block:
        return
    out.extend(["\tpushfq\n", "\taddq $%d, post_count_total(%%rip)\n" % len(block),
                "\tpopfq\n"])
    if active:
        if active[0] == "probe":
            if re.match(r"\tcall\s+printf(@PLT)?\s*$", block[-1]):
                out.extend(block[:-1])
                for reg, name in zip(("rsi", "rdx", "rcx", "r8"), counters):
                    out.append(f"\tmovq post_count_{name}(%rip), %{reg}\n")
                out.append(block[-1])
                reports += 1
                block.clear()
                return
        elif block[-1].startswith("\tret"):
            subtotal("add")
    out.extend(block)
    block.clear()


for line in Path("count.s").read_text().splitlines(keepends=True):
    if re.match(r"^\t[a-z][a-z0-9]+", line):
        block.append(line)
        if re.match(r"^\t(j|ret|call|loop|syscall|ud2)", line):
            emit()
        continue
    emit()
    out.append(line)
    if line.strip().startswith(".size"):
        active = None
    if not line.rstrip().endswith(":"):
        continue
    for prefix, labels in targets.items():
        if line.startswith(prefix):
            assert prefix not in seen, prefix
            seen.add(prefix)
            active = labels
            if active[0] == "probe":
                for name in counters:
                    out.append(f"\tmovq $0, post_count_{name}(%rip)\n")
            else:
                subtotal("sub")
emit()
assert seen == set(targets) and reports == 1, (seen, reports)
Path("counted.s").write_text("".join(out))
