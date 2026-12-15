"""sol-c-operators-audit-20261203: shifts `<< >>`, bitwise `& ^ |` and complement `~` on the common operator table.

Copies the committed s5 layer files into work/ (beside this script), edits the copies and writes ops.patch (paths relative to
the repository root). The working tree is only read. In the L2 texts below `¤` stands for the backslash of a field access.

    python -I -B apply_ops.py
"""
import difflib
import hashlib
from pathlib import Path

ROOT = Path("C:/Nyasha_Planet/LMX")
HERE = ROOT / "build2/sol-c-operators-sonnet"
FILES = {
    "graph": "dev/pointer_forms/sonnet/s5/src/l2src/lmx_graph.lm2",
    "build": "dev/pointer_forms/sonnet/s5/src/l2src/l2_graph_build.lm2",
    "tool": "dev/pointer_forms/sonnet/s5/src/l2src/l2_graph_tool.lm2",
    "run": "dev/pointer_forms/helper/s5/src/l2src/lmx_graph_run.lm2",
}
text = {k: (ROOT / v).read_bytes().decode("utf-8") for k, v in FILES.items()}
base = dict(text)


def edit(key, old, new, count=1):
    old, new = old.replace("¤", chr(92)), new.replace("¤", chr(92))
    eol = "\r\n" if "\r\n" in text[key] else "\n"
    old, new = old.replace("\n", eol), new.replace("\n", eol)
    found = text[key].count(old)
    if found != count:
        raise SystemExit("%s: expected %d of %r, found %d" % (key, count, old[:90], found))
    text[key] = text[key].replace(old, new)


# ---- 1. The table: C's relative levels in the free numbers of the scale (relations 80, additive 100, equality 70, && 30) --
edit("graph", """    if: word = state¤w_lt || word = state¤w_le || word = state¤w_gt || word = state¤w_ge
        priority[0] := 80
        infix[0] := 1
        return: 1
""", """    if: word = state¤w_lt || word = state¤w_le || word = state¤w_gt || word = state¤w_ge
        priority[0] := 80
        infix[0] := 1
        return: 1
    # C's shifts bind between the additive and the relational operators; its bitwise & ^ | between equality and &&.
    if: word = lmx_graph_intern("<<", 2U) || word = lmx_graph_intern(">>", 2U)
        priority[0] := 90
        infix[0] := 1
        return: 1
    if: word = lmx_graph_intern("&", 1U)
        priority[0] := 60
        infix[0] := 1
        return: 1
    if: word = lmx_graph_intern("^", 1U)
        priority[0] := 50
        infix[0] := 1
        return: 1
    if: word = lmx_graph_intern("|", 1U)
        priority[0] := 40
        infix[0] := 1
        return: 1
    # The complement is a prefix operator that takes a `**` with its operand, as the signs do (argument 130, power 131).
    if: word = lmx_graph_intern("~", 1U)
        priority[0] := 120
        unary[0] := 1
        argument[0] := 130
        return: 1
""")

# ---- 2. The int application used by the generated code: the same checked operator as the interpreter's --------------------
edit("graph", """        return: lmx_expr_int_of(@ result, out)
    ---
    if: word = state¤w_plus
        out[0] := left + right
""", """        return: lmx_expr_int_of(@ result, out)
    ---
    int: opcode 0
    if: word = lmx_graph_intern("<<", 2U)
        opcode := c.LMX_WALK_OP_SHL
    if: word = lmx_graph_intern(">>", 2U)
        opcode := c.LMX_WALK_OP_SHR
    if: word = lmx_graph_intern("&", 1U)
        opcode := c.LMX_WALK_OP_BAND
    if: word = lmx_graph_intern("|", 1U)
        opcode := c.LMX_WALK_OP_BOR
    if: word = lmx_graph_intern("^", 1U)
        opcode := c.LMX_WALK_OP_BXOR
    if: opcode != 0
        c.LmxWalkValue: first
        c.LmxWalkValue: second
        c.LmxWalkValue: applied
        int: answered lmx_expr_make_int(left, @ first)
        if: answered = 0
            answered := lmx_expr_make_int(right, @ second)
        if: answered != 0
            return: answered
        answered := c.lmx_walk_value_bin(opcode, @ first, @ second, @ applied)
        if: answered = c.LMX_WALK_THROWN + c.LMX_WALK_NAME_INTERPRETER
            return: 6
        if: answered != c.LMX_WALK_OK
            return: 4
        return: lmx_expr_int_of(@ applied, out)
    ---
    if: word = state¤w_plus
        out[0] := left + right
""")

# ---- 3. The typed unary application: the walker's complement ------------------------------------------------------------
edit("graph", """fn: lmx_expr_apply_unary (char@: word; c.LmxWalkValue@: value; c.LmxWalkValue@: out) int
    int: a 0
    int: r 0
    int: status lmx_expr_int_of(value, @ a)
""", """fn: lmx_expr_apply_unary (char@: word; c.LmxWalkValue@: value; c.LmxWalkValue@: out) int
    int: a 0
    int: r 0
    if: word = lmx_graph_intern("~", 1U)
        c.LmxWalkValue: complemented
        int: walked c.lmx_walk_value_unary(c.LMX_WALK_OP_BNOT, value, @ complemented)
        if: walked = c.LMX_WALK_THROWN + c.LMX_WALK_NAME_INTERPRETER
            return: 6
        if: walked != c.LMX_WALK_OK
            return: 4
        c.memcpy((cast: (@) out), (cast: (const: @) (@ complemented)), c.sizeof(c.LmxWalkValue))
        return: 0
    ---
    int: status lmx_expr_int_of(value, @ a)
""")

# ---- 4. The builder: the prefix complement, plain and compact ----------------------------------------------------------
edit("build", """    if: word != 0 && (word = state¤w_plus || word = state¤w_minus || word = state¤w_deref || word = state¤w_at || word = state¤w_not)
""", """    if: word != 0 && (word = state¤w_plus || word = state¤w_minus || word = state¤w_deref || word = state¤w_at || word = state¤w_not || word = c.lmx_graph_intern("~", 1U))
""")
edit("build", """        if: (frame¤flags & c.LM_P0_FRAME_COLON) = 0U && (head = state¤w_plus || head = state¤w_minus || head = state¤w_deref || head = state¤w_at || head = state¤w_not)
""", """        if: (frame¤flags & c.LM_P0_FRAME_COLON) = 0U && (head = state¤w_plus || head = state¤w_minus || head = state¤w_deref || head = state¤w_at || head = state¤w_not || head = c.lmx_graph_intern("~", 1U))
""")

# ---- 5. The two readers that keep their own operator lists --------------------------------------------------------------
edit("run", """fn: lmx_graph_group_expression (c.LmxGraph@: g; c.Lmx@: scope; @: raw) int
""", """# The words of the shifts and of the bitwise operators (infix) and of the complement (prefix): 1 or 0.
fn: lmx_graph_bit_infix (char@: word) int
    if: word = 0
        return: 0
    if: (word[0] = '<' || word[0] = '>') && word[1] = word[0] && word[2] = 0
        return: 1
    return: (cast: (int) ((word[0] = '&' || word[0] = '^' || word[0] = '|') && word[1] = 0))
end: lmx_graph_bit_infix

fn: lmx_graph_bit_prefix (char@: word) int
    return: (cast: (int) (word != 0 && word[0] = '~' && word[1] = 0))
end: lmx_graph_bit_prefix

fn: lmx_graph_group_expression (c.LmxGraph@: g; c.Lmx@: scope; @: raw) int
""")
edit("run", """    if: count = 2U
        return: (cast: (int) (word = state¤w_plus || word = state¤w_minus || word = state¤w_not || word = state¤w_deref || word = state¤w_at))
""", """    if: count = 2U
        return: (cast: (int) (word = state¤w_plus || word = state¤w_minus || word = state¤w_not || word = state¤w_deref || word = state¤w_at || lmx_graph_bit_prefix(word) != 0))
""")
edit("run", """        word := c.lmx_graph_word_text(g, c.lmx_graph_get_in(g, value, 1U))
        return: (cast: (int) (word = state¤w_apply || word = state¤w_deref ||""", """        word := c.lmx_graph_word_text(g, c.lmx_graph_get_in(g, value, 1U))
        if: lmx_graph_bit_infix(word) != 0
            return: 1
        return: (cast: (int) (word = state¤w_apply || word = state¤w_deref ||""")
edit("run", """        return: (cast: (int) (word = state¤w_plus || word = state¤w_minus || word = state¤w_not))
    if: c.lmx_graph_count(value) != 3U
        return: 0
    word := c.lmx_graph_word_text(g, c.lmx_graph_get_in(g, value, 1U))
""", """        return: (cast: (int) (word = state¤w_plus || word = state¤w_minus || word = state¤w_not || lmx_graph_bit_prefix(word) != 0))
    if: c.lmx_graph_count(value) != 3U
        return: 0
    word := c.lmx_graph_word_text(g, c.lmx_graph_get_in(g, value, 1U))
    if: lmx_graph_bit_infix(word) != 0
        return: 1
""")

# ---- 6. The generated code: checked application as the interpreter's; the complement as (-1) - x ----------------------------
edit("tool", """        if: word = state¤w_not
            c.fprintf(f, "        l2_t%d: (l2_t%d = 0)¤n", left, left)
        temp[0] := left
        return: 0
""", """        if: word = state¤w_not
            c.fprintf(f, "        l2_t%d: (l2_t%d = 0)¤n", left, left)
        # ~x of a two's complement int, exact for every value.
        if: word = c.lmx_graph_intern("~", 1U)
            c.fprintf(f, "        l2_t%d: (0 - 1) - l2_t%d¤n", left, left)
        temp[0] := left
        return: 0
""")
edit("tool", """        if: word = c.lmx_graph_intern("**", 2U)
            c.fprintf(f, "        if: lmx_expr_apply_int(lmx_graph_intern(¤"**¤", 2U), l2_t%d, l2_t%d, @ l2_t%d) != 0¤n            %s¤n", left, right, left, leave_failure)
        else:
""", """        # `**`, the shifts and & ^ | go through the one checked application, so a refused count or an unfit result leaves
        # here exactly where the interpreter refuses.
        if: word = c.lmx_graph_intern("**", 2U) || word = c.lmx_graph_intern("<<", 2U) || word = c.lmx_graph_intern(">>", 2U) || word = c.lmx_graph_intern("&", 1U) || word = c.lmx_graph_intern("^", 1U) || word = c.lmx_graph_intern("|", 1U)
            c.fprintf(f, "        if: lmx_expr_apply_int(lmx_graph_intern(¤"%s¤", %uU), l2_t%d, l2_t%d, @ l2_t%d) != 0¤n            %s¤n", word, (cast: (unsigned) c.strlen(word)), left, right, left, leave_failure)
        else:
""")

patch = []
work = HERE / "work"
for key, name in FILES.items():
    target = work / name
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(text[key].encode("utf-8"))
    patch.extend(difflib.unified_diff(base[key].splitlines(True), text[key].splitlines(True), "a/" + name, "b/" + name))
    print(name, hashlib.sha256(base[key].encode("utf-8")).hexdigest()[:16], "->", hashlib.sha256(text[key].encode("utf-8")).hexdigest()[:16])
(HERE / "ops.patch").write_bytes("".join(patch).encode("utf-8"))
print("patch lines", len(patch))
