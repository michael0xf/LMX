import sys
path = sys.argv[1]
text = open(path, encoding="utf-8", newline="").read()

ANCHOR = "end: lm_p0_is_depth_operator_byte\n"
HELPER = (
    "\n"
    "# An operator symbol right before the opening parenthesis of a compact call is not a bare identifier (LMX_grammar, operators:\n"
    "# the method call uses its exact key, `+`(a, b)). Such a parenthesis opens an ordinary group and the operator stays a field:\n"
    "# `x+(y)` is the fields `x`, `+` and the group `(y)`, not a call whose head is `x+`. 1 when that byte is an operator symbol.\n"
    "fn: lm_p0_head_ends_operator (const: (char@: text); size_t: start; size_t: head_end) int\n"
    "    if: head_end <= start\n"
    "        return: 0\n"
    "    return: lm_p0_is_depth_operator_byte(text[head_end - 1U])\n"
    "end: lm_p0_head_ends_operator\n"
)
OLD_COND = "if: (((i < byte_count) && (text[i] = '(')) && (head_end > start) && (lm_p0_dot_operator_at(text, byte_count, start) = 0))"
NEW_COND = "if: (((i < byte_count) && (text[i] = '(')) && (head_end > start) && (lm_p0_dot_operator_at(text, byte_count, start) = 0) && (lm_p0_head_ends_operator(text, start, head_end) = 0))"

for label, old, new, want in [
    ("helper after lm_p0_is_depth_operator_byte", ANCHOR, ANCHOR + HELPER, 1),
    ("call-branch guard", OLD_COND, NEW_COND, 1),
]:
    n = text.count(old)
    if n != want:
        sys.exit("FAIL %s: matches=%d want=%d" % (label, n, want))
    text = text.replace(old, new)
    print("ok  %-44s %d" % (label, n))
open(path, "w", encoding="utf-8", newline="").write(text)
print("done")
