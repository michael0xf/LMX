import pathlib
p = pathlib.Path("lmx-dev/kernel-draft/kernel/l1_emit_stmt.lm2")
t = p.read_bytes().decode("utf-8")
old = "if: length(part_name) > 2U && head_text[0] = 'c' && head_text[1] = '.'"
assert t.count(old) == 1
p.write_bytes(t.replace(old, "if: length(part_name) > 2U && head_text[0] = 'x' && head_text[1] = '.'").encode("utf-8"))
print("mutated: M11")
