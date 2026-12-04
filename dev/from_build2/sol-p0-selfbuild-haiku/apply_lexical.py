import re, sys

# Applies only the lexical rule (signs, exponents, `->`) and removes the signed-number flag from the selfbuild copies.
# Every replacement states how many matches it must find; any other count stops the run.
BASE = sys.argv[1]  # private copy root, e.g. build2/sol-p0-selfbuild-haiku/private/src/l2src

def edit(path, rules):
    text = open(path, encoding="utf-8", newline="").read()
    for label, pattern, repl, want, regex in rules:
        if regex:
            new, n = re.subn(pattern, repl, text, flags=re.M)
        else:
            n = text.count(pattern)
            new = text.replace(pattern, repl) if n else text
        if n != want:
            sys.exit("FAIL %s: %s matches=%d want=%d" % (path, label, n, want))
        text = new
        print("ok  %-44s %d" % (label, n))
    open(path, "w", encoding="utf-8", newline="").write(text)

scan_rules = [
  ("registry: -> one token (as W4)",
   "    if: text[start] = 45 && text[start + 1U] = 45\n",
   "    if: text[start] = 45 && (text[start + 1U] = 45 || text[start + 1U] = 62)\n", 1, False),
  ("number: leading sign block removed",
   "    if: i < end_index && (text[i] = '+' || text[i] = '-')\n"
   "        if: i + 1U < end_index && c.lm_p0_is_decimal_digit(text[i + 1U])\n"
   "            i := i + 1U\n"
   "        else:\n"
   "            out_end[0] := start\n"
   "            return: 0\n"
   "        ---\n",
   "", 1, False),
  ("compact signature: allow flag removed",
   "fn: lm_p0_scan_compact_atom_piece (const: (char@: text); size_t: end_index; size_t: start; int: allow_signed_number) size_t\n",
   "fn: lm_p0_scan_compact_atom_piece (const: (char@: text); size_t: end_index; size_t: start) size_t\n", 1, False),
  ("compact guard: sign is an operator",
   "    if: c.lm_p0_is_decimal_digit(text[start]) || (allow_signed_number && start + 1U < end_index && (text[start] = '+' || text[start] = '-') && c.lm_p0_is_decimal_digit(text[start + 1U]))\n",
   "    # A leading sign is an operator. Only an exponent consumes its own sign.\n    if: c.lm_p0_is_decimal_digit(text[start])\n", 1, False),
]

parser_rules = [
  ("compact_piece signature: flag removed",
   "size_t: start; int: allow_signed_number; size_t: line;",
   "size_t: start; size_t: line;", 1, False),
  ("compact_piece body call: 3 args",
   "c.lm_p0_scan_compact_atom_piece(text, end_index, start, allow_signed_number)",
   "c.lm_p0_scan_compact_atom_piece(text, end_index, start)", 1, False),
  ("declaration lines int: allow_signed_number[ 1]",
   r"^[ \t]*int: allow_signed_number( 1)?\n", "", 2, True),
  ("assignments allow_signed_number := 1",
   r"^[ \t]*allow_signed_number := 1\n", "", 1, True),
  ("assignments allow_signed_number := 0",
   r"^[ \t]*allow_signed_number := 0\n", "", 6, True),
  ("compact_piece call (append) arg removed",
   "lm_p0_compact_piece(document, text, end_index, i, allow_signed_number, line, column, @ piece_end)",
   "lm_p0_compact_piece(document, text, end_index, i, line, column, @ piece_end)", 1, False),
  ("compact_piece call (head) arg removed",
   "lm_p0_compact_piece(document, text, head_end, scan_start, allow_signed_number, line, column, @ piece_end)",
   "lm_p0_compact_piece(document, text, head_end, scan_start, line, column, @ piece_end)", 1, False),
  ("dot_ends_piece: int: allow_signed removed",
   r"^[ \t]*int: allow_signed\n", "", 1, True),
  ("dot_ends_piece: allow_signed := 1 removed",
   r"^[ \t]*allow_signed := 1\n", "", 1, True),
  ("dot_ends_piece: allow_signed := 0 removed",
   r"^[ \t]*allow_signed := 0\n", "", 1, True),
  ("dot_ends_piece call: 3 args",
   "c.lm_p0_scan_compact_atom_piece(text, index + 1U, pos, allow_signed)",
   "c.lm_p0_scan_compact_atom_piece(text, index + 1U, pos)", 1, False),
  ("dot_operator_at call: 3 args",
   "c.lm_p0_scan_compact_atom_piece(text, byte_count, index, 0)",
   "c.lm_p0_scan_compact_atom_piece(text, byte_count, index)", 3, False),
  ("i+1 call: 3 args",
   "c.lm_p0_scan_compact_atom_piece(text, byte_count, i + 1U, 0)",
   "c.lm_p0_scan_compact_atom_piece(text, byte_count, i + 1U)", 1, False),
]

edit(BASE + "/p0_scan.lm2", scan_rules)
edit(BASE + "/p0_parser.lm2", parser_rules)
print("done")
