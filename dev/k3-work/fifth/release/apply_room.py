# apply_room.py KERNELFOLDER (over refs/opus/graph4): the least Array of a new table is 4 rows, not 16 (coder, 28 December: a TYPE table of one description cost about
# 216 bytes); `room` of 8 rows and more gives what it gave before
import io, os, sys

kernel = sys.argv[1]
path = os.path.join(kernel, "row_table.lm2")
raw = io.open(path, encoding="utf-8", newline="").read()
nl = "\r\n" if "\r\n" in raw else "\n"
text = raw.replace("\r\n", "\n")
old = """                capacity :size_t 16U
                while: capacity < 2U * room
"""
assert text.count(old) == 1, text.count(old)
text = text.replace(old, """                capacity :size_t 4U
                while: capacity < 2U * room
""")
io.open(path, "w", encoding="utf-8", newline="").write(text.replace("\n", nl))
print("ok a new table takes 4 rows at least")
