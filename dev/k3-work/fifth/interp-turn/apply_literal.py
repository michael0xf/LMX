# apply_literal.py KERNELFOLDER (over 230): a number written in the code is known by its TYPE, the written spelling, which is no system TYPE: the name of its TYPE is not
# searched among the 36 system TYPEs at every read of it (opus's table, the fourth mend of one turn of the interpreted loop)
import io, sys
p = sys.argv[1] + "/interpreter.lm2"
raw = io.open(p, encoding="utf-8", newline="").read()
nl = "\r\n" if "\r\n" in raw else "\n"
s = raw.replace("\r\n", "\n")
old = "|| Types\\arena_type_to_ref_lmx\\system_name(arena of_held) != 0 ||"
new = "|| (of_held != Types\\arena_to_ref_lmx\\literal_spelling(arena) && Types\\arena_type_to_ref_lmx\\system_name(arena of_held) != 0) ||"
assert s.count(old) == 1, s.count(old)
s = s.replace(old, new)
io.open(p, "w", encoding="utf-8", newline="").write(s.replace("\n", nl))
print("ok a written number is not searched among the system TYPEs")
