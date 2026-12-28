# one line at each ask of carried, at each answer from the table, at each answer not kept for a cut cycle. count.py KERNEL_FOLDER
import sys
d = sys.argv[1] + "/"
def edit(name, a, b):
    p = d + name; s = open(p, encoding="utf-8", newline="").read(); nl = "\r\n" if "\r\n" in s else "\n"; s = s.replace("\r\n", "\n")
    assert s.count(a) == 1, (name, a[:80], s.count(a))
    open(p, "w", encoding="utf-8", newline="").write(s.replace(a, b).replace("\n", nl))
edit("walk.lm2", "                rows :@@ state\\carried_rows\n", "                rows :@@ state\\carried_rows\n                Platform\\text\\line(\"carried-asked\")\n")
edit("walk.lm2", "                        return: (cast: (@KernelLmx) rows[4U * at + 3U])\n", "                        Platform\\text\\line(\"carried-held\")\n                        return: (cast: (@KernelLmx) rows[4U * at + 3U])\n")
edit("walk.lm2", "                if: rows != 0 && state\\carried_cuts = cuts && state\\carried_count < 1536U\n",
     "                if: state\\carried_cuts != cuts\n                    Platform\\text\\line(\"carried-cut\")\n                if: state\\carried_cuts = cuts && state\\carried_count >= 1536U\n                    Platform\\text\\line(\"carried-full\")\n                if: rows != 0 && state\\carried_cuts = cuts && state\\carried_count < 1536U\n")
print("ok")
