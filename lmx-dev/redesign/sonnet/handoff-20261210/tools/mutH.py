import pathlib

def swap(text, old, new):
    assert text.count(old) == 1, old[:100]
    return text.replace(old, new)

p = pathlib.Path("lmx-dev/kernel-draft/kernel/binding.lm2")
t = p.read_bytes().decode("utf-8")
# M-b1: every word under sys is told by the language
t = swap(t, '            if: distance = 2U\n                return: Binding\\arena_name_text_to_int\\listed(arena word "', '            if: distance = 2U\n                return: 1\n            if: distance = 7U\n                return: Binding\\arena_name_text_to_int\\listed(arena word "')
t = swap(t, '                return: Binding\\arena_name_text_to_int\\listed(arena word "zero callback layout tls include")', '                return: 1')
# M-b2: a TYPE written as a path is left unknown as before
t = swap(t, "                    return: Binding\\walk_slot_to_int\\path(walk slot)\n", "                    return: 0\n")
p.write_bytes(t.encode("utf-8"))
print("mutated: M-b1 M-b2")
