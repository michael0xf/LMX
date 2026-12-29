# apply_conversion_tests.py TREE (over refs/opus/233B): the two kernel checks of the former form of the table of conversions (it held no arithmetic pairs and was a RowTable):
# conversion_rule (6) and conversions (139) were red on it. The kernel is not touched
import io, os, sys

tree = sys.argv[1]
root = os.path.join(tree, "lmx-dev", "kernel-3")
files = {}


def read(name):
    if name not in files:
        files[name] = io.open(os.path.join(root, name), "r", encoding="utf-8", newline="").read().replace("\r\n", "\n")
    return files[name]


def swap(name, old, new):
    s = read(name)
    assert s.count(old) == 1, (name, s.count(old), old[:140])
    files[name] = s.replace(old, new)


# ---- the two checks of the former form of the table ----------------------------------------------------------------------------------------------------------------
R = "tests/conversion_rule.lm2"
swap(R, """            if: ConversionTable\\row\\find(arena from_type to_type) >= 0L
                return: 6
""", """            # the standard table holds a row for every pair of two TYPEs the rule admits (fable_pc, 29 December)
            listed :int 0
            if: ConversionTable\\row\\find(arena from_type to_type) >= 0L
                listed := 1
            wanted :int admitted
            if: from_type = to_type
                wanted := 0
            if: listed != wanted
                return: 6
""")
s_rule = read(R)
for line in s_rule.split("\n"):
    if line.startswith("# table holds no row for them"):
        swap(R, line, line.replace("table holds no row for them, and admission answers from the rule (a row of the table wins where it exists)", "standard table holds them as rows, written by the rule; admission answers from the rule for an arena on the standard table"))

T = "tests/conversion_table.lm2"
swap(T, """        rows :@KernelLmx (cast: (@KernelLmx) (roots\\conversions)@)
        at :size_t RowTable\\table_to_size_t\\counted(rows)
        newest :long -1L
        while: at > 0U && newest < 0L
            at := at - 1U
            left :@@ RowTable\\table_width_row_column_to_ref_ref\\cell(rows 3U at 0U)
            if: left@ = (cast: (@) int_type)
                newest := (cast: (long) at)
        if: newest < 0L
            return: 20
        right :@@ RowTable\\table_width_row_column_to_ref_ref\\cell(rows 3U (cast: (size_t) newest) 1U)
        if: right@ != (cast: (@) void_type)
            return: 21
""", """        # `[][3]@`: three cells a row, the newest last; the standard rows stand after the arithmetic pairs
        rows :@KernelLmx (cast: (@KernelLmx) (roots\\conversions)@)
        slots :@@ (cast: (@@) rows\\storage)
        at :size_t length(rows) / 3U
        newest :long -1L
        while: at > 0U && newest < 0L
            at := at - 1U
            if: slots[at * 3U] = (cast: (@) int_type)
                newest := (cast: (long) at)
        if: newest < 0L
            return: 20
        if: slots[(cast: (size_t) newest) * 3U + 1U] != (cast: (@) void_type)
            return: 21
""")
swap(T, """        at := RowTable\\table_to_size_t\\counted(rows)
        while: at > 0U
            at := at - 1U
            from_cell :@@ RowTable\\table_width_row_column_to_ref_ref\\cell(rows 3U at 0U)
            if: from_cell@ = (cast: (@) long_type)
                return: 23
        if: ConversionTable\\row\\find(arena int_type long_type) >= 0L
            return: 6
""", """        if: ConversionTable\\row\\find(arena long_type int_type) < 0L
            return: 23
        if: ConversionTable\\row\\find(arena int_type long_type) < 0L
            return: 6
""")
swap(T, """        if: ConversionTable\\row\\find(arena int_type uchar_type) >= 0L
            return: 24
""", """        if: ConversionTable\\row\\find(arena int_type uchar_type) < 0L
            return: 24
""")
swap(T, """        if: ConversionTable\\row\\find(arena int_type long_type) >= 0L || ConversionTable\\row\\find(arena long_type int_type) >= 0L
            return: 29
""", """        if: ConversionTable\\row\\find(arena int_type long_type) < 0L || ConversionTable\\row\\find(arena long_type int_type) < 0L
            return: 29
""")

for name, body in sorted(files.items()):
    io.open(os.path.join(root, name), "w", encoding="utf-8", newline="").write(body)
print("ok the checks of the tables of conversions read the new form: " + " ".join(sorted(files)))
