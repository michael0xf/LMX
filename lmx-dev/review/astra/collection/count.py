"""Count original GCC x86-64 basic blocks, per thread. Compile with -mno-red-zone."""
from pathlib import Path
import re
from statistics import median
import sys

if len(sys.argv) == 2:
    data = []
    for run in (1, 2, 3):
        lines = Path(f"result.{run}").read_text().splitlines()
        assert len(lines) == 2 and all(row.startswith("lane ") for row in lines)
        total, gc = [sum(int(row.split()[i]) for row in lines) for i in (1, 2)]
        assert 0 < gc < total
        data.append((total, gc, total - gc))
        print(sys.argv[1], run, "total, collect, rest:", *data[-1])
    print(sys.argv[1], "per round trip, column medians:", *[median(column)/200 for column in zip(*data)])
    sys.exit()

assembly = []
block = []
part = ""
seen = set()


def subtotal(op):
    assembly.extend(["\tpushfq\n\tpushq %rax\n\tmovq %fs:meter_total@tpoff, %rax\n",
                     f"\t{op}q %rax, %fs:meter_collect@tpoff\n",
                     "\tpopq %rax\n\tpopfq\n"])


def emit():
    if not block:
        return
    assembly.append(f"\tpushfq\n\taddq ${len(block)}, %fs:meter_total@tpoff\n\tpopfq\n")
    if part and block[-1].startswith("\tret"):
        assembly.extend(block[:-1])
        if part == "collect":
            subtotal("add")
        else:
            assembly.append("\tpushq %rax\n\tcall meter_report\n\tpopq %rax\n")
        assembly.append(block[-1])
    else:
        assembly.extend(block)
    block.clear()


for line in Path("plain.s").read_text().splitlines(keepends=True):
    if re.match(r"^\t[a-z][a-z0-9]+", line):
        block.append(line)
        if re.match(r"^\t(j|ret|call|loop|syscall|ud2)", line):
            emit()
        continue
    emit()
    assembly.append(line)
    if line.strip().startswith(".size"):
        part = ""
    elif line.startswith("l_Collection_arena_thread_collect_") and line.strip().endswith(":"):
        part = "collect"
        subtotal("sub")
    elif line.startswith("l_Callback_thread_entry_posix_") and line.strip().endswith(":"):
        part = "worker"
    elif line.startswith("l_Probe_Probe_turn_") and line.strip().endswith(":"):
        # Skip initial loading of the graph, through the call of the first test turn.
        assembly.append("""	pushfq
	cmpq $0, %fs:meter_begun@tpoff
	jne 1f
	movq $1, %fs:meter_begun@tpoff
	movq $0, %fs:meter_total@tpoff
	movq $0, %fs:meter_collect@tpoff
1:	popfq
""")
        seen.add("turn")
    elif line.strip() == "main:":
        part = "main"
    if part:
        seen.add(part)
emit()
assert seen == {"main", "worker", "collect", "turn"}
Path("counted.s").write_text("".join(assembly))
Path("report.c").write_text(r'''
#include <stdio.h>
_Thread_local unsigned long long meter_total, meter_collect, meter_begun;
void meter_report(void) {
    fprintf(stderr, "lane %llu %llu\n", meter_total, meter_collect);
}
''')
