# speed, 26 December: the memo of a cell's kind holds 8192 entries, not 1024 (one level of a script is over 800 cells, and half of the asks
# missed). It is a cache checked whole at each use, so no answer changes. apply.py [KERNEL_FOLDER]
import sys

K = sys.argv[1] if len(sys.argv) > 1 else "lmx-dev/kernel-3/kernel"
for name, pairs in (("printer.lm2", [("count_size\\allocate(1024U sizeof(KernelCellMemo))", "count_size\\allocate(8192U sizeof(KernelCellMemo))", 1),
                                     ("fill(reader\\memo 0 1024U * sizeof(KernelCellMemo))", "fill(reader\\memo 0 8192U * sizeof(KernelCellMemo))", 1),
                                     (">> 3U) & 1023U)", ">> 3U) & 8191U)", 1)]),
                    ("names.lm2", [("fill(arena\\memo 0 1024U * sizeof(KernelCellMemo))", "fill(arena\\memo 0 8192U * sizeof(KernelCellMemo))", 1)])):
    p = K + "/" + name
    s = open(p, encoding="utf-8", newline="").read()
    for old, new, n in pairs:
        assert s.count(old) == n, (name, old, s.count(old))
        s = s.replace(old, new)
    open(p, "w", encoding="utf-8", newline="").write(s)
print("ok")
