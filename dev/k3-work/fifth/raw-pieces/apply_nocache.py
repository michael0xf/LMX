# apply_nocache.py TREE: A TRIAL ONLY (opus, 29 December): the package look without its cache of the last searches (arena\packages_found, four raw cells a row in the
# building arena), to see whether the cache earns its place: the kernel's start and one translation, with and without.
import io, os, sys

name = os.path.join(sys.argv[1], "lmx-dev", "kernel-3", "kernel", "builder.lm2")
raw = io.open(name, encoding="utf-8", newline="").read()
nl = "\r\n" if "\r\n" in raw else "\n"
text = raw.replace("\r\n", "\n")
old = "                if: arena\\packages_found = 0\n                    made_table :@@"
assert text.count(old) == 1, text.count(old)
text = text.replace(old, "                if: 0\n                    made_table :@@")
io.open(name, "w", encoding="utf-8", newline="").write(text.replace("\n", nl))
print("applied nocache (trial): the package look makes no cache")
