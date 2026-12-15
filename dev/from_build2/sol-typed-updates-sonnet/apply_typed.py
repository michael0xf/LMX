"""SOL-SONNET-GRAPH-NUMERIC-UPDATE-20261203-03: two small corrections of lmx_graph_run.lm2 of tree-next-forms-graph-retry.
Writes work/ and typed.patch (paths relative to that tree); the tree is only read. `~` stands for the backslash."""
import difflib
import hashlib
from pathlib import Path

ROOT = Path("C:/Nyasha_Planet/LMX")
HERE = ROOT / "build2/sol-typed-updates-sonnet"
TREE = ROOT / "build2/sol-scope-audit-6mQIUJ7R/tree-next-forms-graph-retry"
NAME = "src/l2src/lmx_graph_run.lm2"
base = (TREE / NAME).read_bytes().decode("utf-8")
text = base


def edit(old, new, count):
    global text
    eol = "\r\n" if "\r\n" in text else "\n"
    old, new = old.replace("~", chr(92)).replace("\n", eol), new.replace("~", chr(92)).replace("\n", eol)
    found = text.count(old)
    if found != count:
        raise SystemExit("expected %d of %r, found %d" % (count, old[:80], found))
    text = text.replace(old, new)


# 1. The step of `++`/`--` is a literal without a type: the walker gives it the promoted type of the old value
edit("""    if: rhs = 0
        status := c.lmx_expr_make_int(1, @ supplied)
    else:
""", """    # The step of `++`/`--` is a literal one of no type of its own: it takes the promoted type of the old value
    # (int, unsigned, unsigned long, size_t), where a typed int one is a conversion refusal for all but int.
    if: rhs = 0
        if: c.lmx_walk_value_lit(@ supplied, 1, 0, 0) != c.LMX_WALK_OK
            status := 4
        ---
    else:
""", 1)

# 2. A named operand read as int: only an int has one. The number field of another type is not its value.
edit("""            ~out := leaf_value~number
            return: 0
""", """            return: lmx_graph_result_int(g, @ leaf_value, out)
""", 1)
edit("""        ~out := leaf_value~number
        return: 0
""", """        return: lmx_graph_result_int(g, @ leaf_value, out)
""", 1)

target = HERE / "work" / NAME
target.parent.mkdir(parents=True, exist_ok=True)
target.write_bytes(text.encode("utf-8"))
patch = "".join(difflib.unified_diff(base.splitlines(True), text.splitlines(True), "a/" + NAME, "b/" + NAME))
(HERE / "typed.patch").write_bytes(patch.encode("utf-8"))
print(NAME, hashlib.sha256(base.encode("utf-8")).hexdigest()[:16], "->", hashlib.sha256(text.encode("utf-8")).hexdigest()[:16])
