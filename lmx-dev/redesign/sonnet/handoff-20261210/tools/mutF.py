import pathlib

def swap(text, old, new):
    assert text.count(old) == 1, old
    return text.replace(old, new)

p = pathlib.Path("lmx-dev/kernel-draft/kernel/l1_emit_expr.lm2")
t = p.read_bytes().decode("utf-8")
# M9: no number is written plain
t = swap(t, "            if: Types\\item\\bytes(target) < sizeof(int)\n                plain := 1\n", "            if: Types\\item\\bytes(target) < 0U\n                plain := 1\n")
# M10: the address of an element keeps its @
t = swap(t, "                        if: n > 2U && chars[0] = '@' && chars[1] != '@'\n                            word\\add(\"&\")\n", "                        if: n > 2U && chars[0] = '#' && chars[1] != '@'\n                            word\\add(\"&\")\n")
p.write_bytes(t.encode("utf-8"))

p = pathlib.Path("lmx-dev/kernel-draft/kernel/l1_emit_stmt.lm2")
t = p.read_bytes().decode("utf-8")
# M11: the door of the head stays
t = swap(t, "if: length(part_name) > 2U && head_text[0] = 'c' && head_text[1] = '.'", "if: length(part_name) > 2U && head_text[0] = 'x' && head_text[1] = '.'")
p.write_bytes(t.encode("utf-8"))

p = pathlib.Path("lmx-dev/kernel-draft/kernel/lower.lm2")
t = p.read_bytes().decode("utf-8")
# M12: a text value of a local is not cast, and a text actual is not told from a number
t = swap(t, "if: lit_value + 1U < length(spelled) && lit_bytes[lit_value] = '\\\"'", "if: lit_value + 1U < length(spelled) && lit_bytes[lit_value] = 'x'")
t = swap(t, "return: (cast: (int) ((cast: (@char) spelled\\storage)[0] = '\\\"'))", "return: (cast: (int) ((cast: (@char) spelled\\storage)[0] = 'x'))")
p.write_bytes(t.encode("utf-8"))
print("mutated: M9 M10 M11 M12")
