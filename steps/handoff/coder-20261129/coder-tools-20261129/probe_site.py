# Private debug copy of a generated C file: before the N-th emission of an invariant text, print the state the
# failing check read (the holder record loaded just above, the place status and the slot), so two builds of one
# program (a passing and a failing) can be compared at the same site. Working tool of coder (2026-11-27).
#   python -I probe_site.py IN_C OUT_C "TEXT" ORDINAL
import io
import re
import sys

source, target, text, ordinal = sys.argv[1], sys.argv[2], "lmx: invariant: " + sys.argv[3], int(sys.argv[4])
lines = io.open(source, encoding="utf-8", errors="replace").read().split("\n")
count = 0
for number, line in enumerate(lines):
    if text in line and "fprintf" in line:
        count += 1
        if count == ordinal:
            window = "\n".join(lines[max(0, number - 16):number])
            value = re.findall(r"&\s*(l2_cv\d+)\)", window)
            status = re.findall(r"(l2_graph_status\d+)", window)
            slot = re.findall(r"(l2_pslot\d+)", window)
            record = value[-1] if value else ""
            fmt = "PROBE node=%p self=%p pst=%p pxp=%p"
            args = "(void *)node, (void *)self, (void *)l2_pst, (void *)l2_pxp"
            if record:
                fmt += " ref=%p kind=%d present=%d model=%p"
                args += ", (void *)" + record + ".ref, (int)" + record + ".kind, (int)" + record + ".present, (void *)" + record + ".model"
            if status:
                fmt += " status=%d"
                args += ", (int)" + status[-1]
            if slot:
                fmt += " slot=%llu"
                args += ", (unsigned long long)" + slot[-1]
            lines.insert(number, '    fprintf(stderr, "' + fmt + '\\n", ' + args + ");")
            break
io.open(target, "w", encoding="utf-8", newline="").write("\n".join(lines))
print("probe inserted before site", count, "| record", record, "| status", status[-1:], "| slot", slot[-1:])
