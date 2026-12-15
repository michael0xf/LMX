"""pf04 stage 5 trial (pf11 candidate): the prefix branch of lm_p0_lower_types_frame is removed for every Frame, so a colon Frame
whose head is a written prefix TYPE (`@char: s`, `@@char: p`, `@(2)int: p`, `@Model: p`, `@Lib\\T: p`) stays as written and the one
consumer reads its head (stage 4). The postfix spelling `T@..:` (the seed transition) keeps its lowering.
    python -I -B b5.py ROOT      ROOT holds dev/pointer_forms/sonnet/src/l2src/p0_parser.lm2"""
import sys
from pathlib import Path

p = Path(sys.argv[1]) / "dev/pointer_forms/sonnet/src/l2src/p0_parser.lm2"
t = p.read_bytes().decode("utf-8")

a = t.index("# A static pointer declaration `@..T: name tail` and its historical spelling `T@..:` use the same internal Frame `@..: name T tail`.")
b = t.index("fn: lm_p0_lower_types_frame (")
assert t.count("# A static pointer declaration `@..T: name tail`") == 1 and a < b
old_comment = t[a:b]
new_comment = """# A written prefix TYPE head (`@..T: name tail`) is left as written (pf04 stage 5): the TYPE consumer reads the head and the fields stay
# `name tail`. Its historical spelling `T@..:` is lowered to the internal Frame `@..: name T tail`. The base is an atom for a word or
# exact name, or the fields P0 reads for a path or group. This pass consumes only the historical declaration heads.
"""
t = t[:a] + new_comment + t[b:]

x = t.index("fn: lm_p0_lower_types_frame (")
y = t.index("# The fields of a structure: the nested nodes first", x)
body = t[x:y]

start = body.index("    if: head_size > 1U && head_text[0] = '@'\n")
mid = body.index("    else:\n        class := lm_p0_lower_types_head(head_text, head_size, @ base_end, @ base_kind)\n")
end_marker = "        run_start := base_end\n        run_size := head_size - run_start\n    ---\n"
end = body.index(end_marker) + len(end_marker)
prefix_part = body[start:mid]
assert "lm_p0_skip_bounded" in prefix_part and "split_base" in prefix_part
else_part = body[mid + len("    else:\n"):end - len("    ---\n")]
# the else part is indented by one level more than the code that follows; dedent it
lines = else_part.split("\n")
ded = []
for l in lines:
    if l.startswith("    "):
        ded.append(l[4:])
    else:
        assert l == "", repr(l)
        ded.append(l)
else_part = "\n".join(ded)
new_body = (body[:start]
            + "    # A written prefix TYPE stays as written: the one consumer reads its head (pf04 stage 5).\n"
            + "    if: head_size > 1U && head_text[0] = '@'\n"
            + "        return: 1\n"
            + "    ---\n"
            + else_part
            + body[end:])
t = t[:x] + new_body + t[y:]
p.write_bytes(t.encode("utf-8"))
print("ok", len(prefix_part.split("\n")), "prefix lines removed")
