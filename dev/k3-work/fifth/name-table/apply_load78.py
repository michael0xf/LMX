# apply_load78.py KERNELFOLDER, after apply_table.py and apply_names.py (and apply_cache.py where wanted): the variant of the second measure (opus, 28 December): a
# hashed table grows only past seven places of eight, and the table of names reserved at the start is sized for that load
import io, os, sys

kernel = sys.argv[1]
if not os.path.exists(os.path.join(kernel, "row_table.lm2")):
    sys.exit("apply_load78.py: apply_table.py and apply_names.py lie first: " + kernel)


def mend(name, pairs):
    path = os.path.join(kernel, name)
    raw = io.open(path, encoding="utf-8", newline="").read()
    nl = "\r\n" if "\r\n" in raw else "\n"
    text = raw.replace("\r\n", "\n")
    for old, new in pairs:
        assert text.count(old) == 1, (name, text.count(old), old)
        text = text.replace(old, new)
    io.open(path, "w", encoding="utf-8", newline="").write(text.replace("\n", nl))


mend("row_table.lm2", [("""                if: (counted@ + 1U) * 4U > RowTable\\table_width_to_size_t\\capacity(table width) * 3U && RowTable\\arena_table_width_to_int\\grow(arena table width) != 0
""", """                if: (counted@ + 1U) * 8U > RowTable\\table_width_to_size_t\\capacity(table width) * 7U && RowTable\\arena_table_width_to_int\\grow(arena table width) != 0
""")])
mend("names.lm2", [
    ("""                table :@KernelLmx Names\\arena_name_table\\made(arena rows)
""", """                table :@KernelLmx Names\\arena_name_table\\made(arena rows * 4U / 7U)
"""),
    ("""                while: RowTable\\table_width_to_size_t\\capacity(table 2U) < 2U * rows
""", """                while: RowTable\\table_width_to_size_t\\capacity(table 2U) * 7U < rows * 8U
"""),
])
print("ok the load of seven eighths")
