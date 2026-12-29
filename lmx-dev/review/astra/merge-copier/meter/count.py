"""Linux GCC x86-64. Count executed instructions in the generated unit, excluding libc."""
from pathlib import Path
import re
import sys


def prepare():
    source = Path("lmx.c").read_text()
    source = """#include <stdio.h>
volatile unsigned long long meter_total, meter_names, meter_steps, meter_modifiers;
static unsigned long long baseline;
static size_t initial_binds, initial_mask;
""" + source
    for mark, body in (
        ("START", """initial_binds = arena->binds; initial_mask = arena->names_mask;
        meter_names = meter_steps = meter_modifiers = 0; baseline = meter_total;"""),
        ("STOP", r'''printf("total=%llu names=%llu steps=%llu modifiers=%llu binds=%zu mask=%zu:%zu ",
            meter_total - baseline, meter_names, meter_steps, meter_modifiers,
            arena->binds - initial_binds, initial_mask, arena->names_mask);'''),
    ):
        source, n = re.subn(r'printf\("METER_' + mark + r'(?:\\012|\\n)"\);', lambda _: body, source)
        assert n == 2, mark
    # The batch publishes all names in one method. Count that method
    # from entry through return. Keep the old boundaries for the baseline.
    if "/*@ definition l_Arrays_instance_run_publish_" not in source:
        # Include the whole binding loop (two new addresses per instance)
        # and the single rebuild of the lookup cache in the name subtotal.
        for routine, begin, end in [
            ("instance_run_fill", "    i = 0U;\n    while (i < (plan->named))", "    if (((plan->calls)"),
            ("instance_batch_repeat", "    l_Names_arena_names_to_int_cached_", "\n    }"),
        ]:
            fn = source.index("/*@ definition l_Arrays_" + routine)
            a = source.index(begin, fn)
            b = source.index(end, a)
            source = (source[:a] + '\n    __asm__ volatile ("# begin_names");\n' +
                      source[a:b] + '\n    __asm__ volatile ("# end_names");\n' + source[b:])
    Path("count.c").write_text(source)


def instrument():
    # Count complete basic blocks. The inserted instructions preserve flags
    # and registers, and are themselves excluded. Compile with -mno-red-zone.
    out, block = [], []
    category = None
    seen = set()

    def emit():
        if block:
            out.extend(["\tpushfq\n", f"\taddq ${len(block)}, meter_total(%rip)\n",
                        "\tpopfq\n"])
            if category and block[-1].startswith("\tret"):
                subtotal(category, "add")
            out.extend(block)
            block.clear()

    def subtotal(kind, op):
        seen.add(kind)
        out.extend(["\tpushfq\n\tpushq %rax\n\tmovq meter_total(%rip), %rax\n",
                    f"\t{op}q %rax, meter_{kind}(%rip)\n", "\tpopq %rax\n\tpopfq\n"])

    for line in Path("count.s").read_text().splitlines(keepends=True):
        if re.match(r"^\t[a-z][a-z0-9]+", line):
            block.append(line)
            if re.match(r"^\t(j|ret|call|loop|syscall|ud2)", line):
                emit()
            continue
        emit()
        if line.startswith("l_GraphTransfer_recorded_step_place_") and line.rstrip().endswith(":"):
            category = "steps"
        elif line.startswith("l_Arrays_instance_run_publish_") and line.rstrip().endswith(":"):
            category = "names"
        elif line.startswith("l_GraphTransfer_arena_node_to_int_retained_") and line.rstrip().endswith(":"):
            category = "modifiers"
        else:
            if line.strip().startswith(".size") and category:
                category = None
            if "# begin_names" in line:
                subtotal("names", "sub")
            if "# end_names" in line:
                subtotal("names", "add")
            out.append(line)
            continue
        out.append(line)
        subtotal(category, "sub")
    emit()
    assert seen == {"steps", "names", "modifiers"}, seen
    Path("counted.s").write_text("".join(out))


if sys.argv[1] == "prepare":
    prepare()
elif sys.argv[1] == "instrument":
    instrument()
else:
    raise SystemExit("expected prepare or instrument")
