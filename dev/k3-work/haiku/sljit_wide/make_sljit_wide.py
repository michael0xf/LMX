# make_sljit_wide.py (haiku, 23 December 2026): Sonnet's SLJIT slice 2b test with haiku's cases added.
# The Probe groups exist twice in the test: as lines of the `Probe:` block and inside the one-line literal `source :@char "..."` of
# SljitWide\run, where each line ends with the two characters \n and the root calls carry doubled backslashes. Both copies get the
# same new groups and calls, and the check at the end proves that the literal and the block read the same text.
# The base is Sonnet's file: git show 630ac5164:dev/k3-work/sonnet/kernel-3/tests/sljit_wide.lm2 > <base>
#   python -I -B make_sljit_wide.py <base> <out> check   -> the base as it is (must be byte-identical)
#   python -I -B make_sljit_wide.py <base> <out> add     -> the base with the new cases
import sys
import io

BASE, OUT, MODE = sys.argv[1], sys.argv[2], sys.argv[3]
NL = "\\n"  # two characters, backslash and n, as they stand in the literal

NEW_GROUPS = [
    "    ---",
    "    g_addressed:",
    "        @int: p",
    "        int: i",
    "        return: int",
    "        addressed:",
    "            q :@int @p[i]",
    "            return: q[0]",
    "    ---",
    "    g_diffed:",
    "        @int: p",
    "        @int: q",
    "        return: long",
    "        diffed:",
    "            return: p - q",
    "    ---",
    "    g_divided:",
    "        long: a",
    "        long: b",
    "        return: long",
    "        divided:",
    "            return: a / b",
    "    ---",
    "    g_five:",
    "        int: a",
    "        int: b",
    "        int: c",
    "        int: d",
    "        int: e",
    "        return: int",
    "        five:",
    "            return: a + b + c + d + e",
    "    ---",
    "    g_notp:",
    "        @int: p",
    "        return: int",
    "        notp:",
    "            return: !p",
    "    ---",
    "    g_bothp:",
    "        @int: p",
    "        @int: q",
    "        return: int",
    "        bothp:",
    "            flag :int 0",
    "            if: p && q",
    "                flag := 1",
    "            return: flag",
    "    ---",
    "    g_indexed:",
    "        @int: p",
    "        int: n",
    "        return: int",
    "        indexed:",
    "            total :int 0",
    "            k :int 0",
    "            while: k != n",
    "                total := total + p[k]",
    "                k := k + 1",
    "            return: total",
    "    ---",
    "    g_rows_long:",
    "        @@long: q",
    "        int: i",
    "        return: long",
    "        rows_long:",
    "            q[i][0] := q[0][0] * 2L + 1L",
    "            return: q[i][0] + q[1][0]",
    "    ---",
    "    g_wide_literal:",
    "        long: a",
    "        return: long",
    "        wide_literal:",
    "            return: a + 8589934593L",
    "    ---",
    "    g_negated:",
    "        long: a",
    "        return: long",
    "        negated:",
    "            return: -a",
    "    ---",
    "    g_negative:",
    "        int: a",
    "        return: long",
    "        negative:",
    "            n :int a - 10",
    "            wide :long n",
    "            return: wide * 1000L",
]

NEW_CALLS = [
    r"Probe\\g_addressed\\addressed(0, 0)",
    r"Probe\\g_diffed\\diffed(0, 0)",
    r"Probe\\g_divided\\divided(0L, 0L)",
    r"Probe\\g_five\\five(0, 0, 0, 0, 0)",
    r"Probe\\g_notp\\notp(0)",
    r"Probe\\g_bothp\\bothp(0, 0)",
    r"Probe\\g_indexed\\indexed(0, 0)",
    r"Probe\\g_rows_long\\rows_long(0, 0)",
    r"Probe\\g_wide_literal\\wide_literal(0L)",
    r"Probe\\g_negated\\negated(0L)",
    r"Probe\\g_negative\\negative(0)",
]

NEW_SHAPES = [
    "    # haiku, slice 2b: the four refusals have no shape (their compile gives 0 and the fault 15); the successes are compared with the program's C",
    "    Shape_notp:",
    "        @int: p",
    "        return: int",
    "    S_notp :: @Shape_notp",
    "    Shape_bothp:",
    "        @int: p",
    "        @int: q",
    "        return: int",
    "    S_bothp :: @Shape_bothp",
    "    Shape_indexed:",
    "        @int: p",
    "        int: n",
    "        return: int",
    "    S_indexed :: @Shape_indexed",
    "    Shape_rows_long:",
    "        @@long: q",
    "        int: i",
    "        return: long",
    "    S_rows_long :: @Shape_rows_long",
    "    Shape_wide_literal:",
    "        long: a",
    "        return: long",
    "    S_wide_literal :: @Shape_wide_literal",
    "    Shape_negated:",
    "        long: a",
    "        return: long",
    "    S_negated :: @Shape_negated",
    "    Shape_negative:",
    "        int: a",
    "        return: long",
    "    S_negative :: @Shape_negative",
]


def refuse_case(name, method, code_a, code_b):
    return [
        "        fault := 0",
        f"        group_{name} :@KernelLmx SljitEmit\\node_word\\named(probe \"g_{name}\")",
        f"        if: group_{name} = 0",
        f"            return: {code_a}",
        f"        code_{name} :@ SljitEmit\\method\\compile(group_{name}, SljitEmit\\node_word\\named(group_{name} \"{method}\"), @fault)",
        f"        if: code_{name} != 0 || fault != 15",
        f"            return: {code_b}",
    ]


def success_case(name, method, code_a, code_b):
    return [
        "        fault := 0",
        f"        group_{name} :@KernelLmx SljitEmit\\node_word\\named(probe \"g_{name}\")",
        f"        if: group_{name} = 0",
        f"            return: {code_a}",
        f"        code_{name} :@ SljitEmit\\method\\compile(group_{name}, SljitEmit\\node_word\\named(group_{name} \"{method}\"), @fault)",
        f"        if: code_{name} = 0 || fault != 0",
        f"            return: {code_b}",
        f"        f_{name} :@S_{name} code_{name}",
    ]


NEW_CHECKS = []
NEW_CHECKS += refuse_case("addressed", "addressed", 200, 201)
NEW_CHECKS += refuse_case("diffed", "diffed", 202, 203)
NEW_CHECKS += refuse_case("divided", "divided", 204, 205)
NEW_CHECKS += refuse_case("five", "five", 206, 207)
NEW_CHECKS += success_case("notp", "notp", 210, 211)
NEW_CHECKS += [
    "        none :@int 0",
    "        c_notp_0 :int Probe\\g_notp\\notp(none)",
    "        if: f_notp(none) != c_notp_0 || c_notp_0 != 1",
    "            return: 212",
    "        c_notp_1 :int Probe\\g_notp\\notp(ours)",
    "        if: f_notp(ours) != c_notp_1 || c_notp_1 != 0",
    "            return: 212",
]
NEW_CHECKS += success_case("bothp", "bothp", 214, 215)
NEW_CHECKS += [
    "        c_bothp_0 :int Probe\\g_bothp\\bothp(ours, theirs)",
    "        if: f_bothp(ours, theirs) != c_bothp_0 || c_bothp_0 != 1",
    "            return: 216",
    "        c_bothp_1 :int Probe\\g_bothp\\bothp(none, theirs)",
    "        if: f_bothp(none, theirs) != c_bothp_1 || c_bothp_1 != 0",
    "            return: 216",
    "        c_bothp_2 :int Probe\\g_bothp\\bothp(ours, none)",
    "        if: f_bothp(ours, none) != c_bothp_2 || c_bothp_2 != 0",
    "            return: 216",
]
NEW_CHECKS += success_case("indexed", "indexed", 218, 219)
NEW_CHECKS += [
    "        c_indexed_0 :int Probe\\g_indexed\\indexed(theirs, 0)",
    "        if: f_indexed(ours, 0) != c_indexed_0 || c_indexed_0 != 0",
    "            return: 220",
    "        c_indexed_1 :int Probe\\g_indexed\\indexed(theirs, 8)",
    "        if: f_indexed(ours, 8) != c_indexed_1",
    "            return: 220",
]
NEW_CHECKS += success_case("rows_long", "rows_long", 222, 223)
NEW_CHECKS += [
    "        rl_mine :@@long (cast: (@@long) Memory\\count_size\\allocate(2U sizeof(@)))",
    "        rl_theirs :@@long (cast: (@@long) Memory\\count_size\\allocate(2U sizeof(@)))",
    "        rl_a_mine :@long (cast: (@long) Memory\\count_size\\allocate(1U sizeof(long)))",
    "        rl_b_mine :@long (cast: (@long) Memory\\count_size\\allocate(1U sizeof(long)))",
    "        rl_a_theirs :@long (cast: (@long) Memory\\count_size\\allocate(1U sizeof(long)))",
    "        rl_b_theirs :@long (cast: (@long) Memory\\count_size\\allocate(1U sizeof(long)))",
    "        if: rl_mine = 0 || rl_theirs = 0 || rl_a_mine = 0 || rl_b_mine = 0 || rl_a_theirs = 0 || rl_b_theirs = 0",
    "            return: 7",
    "        rl_a_mine[0] := 4L",
    "        rl_b_mine[0] := 5L",
    "        rl_a_theirs[0] := 4L",
    "        rl_b_theirs[0] := 5L",
    "        rl_mine[0] := rl_a_mine",
    "        rl_mine[1] := rl_b_mine",
    "        rl_theirs[0] := rl_a_theirs",
    "        rl_theirs[1] := rl_b_theirs",
    "        c_rows_0 :long Probe\\g_rows_long\\rows_long(rl_theirs, 1)",
    "        if: f_rows_long(rl_mine, 1) != c_rows_0 || c_rows_0 != 18L",
    "            return: 224",
    "        if: rl_a_mine[0] != rl_a_theirs[0] || rl_b_mine[0] != rl_b_theirs[0]",
    "            return: 225",
]
NEW_CHECKS += success_case("wide_literal", "wide_literal", 226, 227)
NEW_CHECKS += [
    "        c_wide_0 :long Probe\\g_wide_literal\\wide_literal(5L)",
    "        if: f_wide_literal(5L) != c_wide_0 || c_wide_0 != 8589934598L",
    "            return: 228",
    "        c_wide_1 :long Probe\\g_wide_literal\\wide_literal(0L - 3L)",
    "        if: f_wide_literal(0L - 3L) != c_wide_1 || c_wide_1 != 8589934590L",
    "            return: 228",
]
NEW_CHECKS += success_case("negated", "negated", 230, 231)
NEW_CHECKS += [
    "        c_neg_big :long Probe\\g_negated\\negated(big)",
    "        if: f_negated(big) != c_neg_big || c_neg_big != 0L - big",
    "            return: 232",
    "        c_neg_small :long Probe\\g_negated\\negated(0L - 7L)",
    "        if: f_negated(0L - 7L) != c_neg_small || c_neg_small != 7L",
    "            return: 232",
]
NEW_CHECKS += success_case("negative", "negative", 234, 235)
NEW_CHECKS += [
    "        c_negative_0 :long Probe\\g_negative\\negative(3)",
    "        if: f_negative(3) != c_negative_0 || c_negative_0 != 0L - 7000L",
    "            return: 236",
    "        c_negative_1 :long Probe\\g_negative\\negative(12)",
    "        if: f_negative(12) != c_negative_1 || c_negative_1 != 2000L",
    "            return: 236",
    "        c_negative_2 :long Probe\\g_negative\\negative(0)",
    "        if: f_negative(0) != c_negative_2 || c_negative_2 != 0L - 10000L",
    "            return: 236",
]


def esc_check(s):
    if '"' in s or "\\" in s:
        raise SystemExit("a new line has a quote or a backslash: " + s)
    return s


def main():
    text = io.open(BASE, encoding="utf-8", newline="").read()
    lines = text.split("\n")
    if MODE == "check":
        groups, checks, calls = [], [], []
    elif MODE == "add":
        groups, checks, calls = NEW_GROUPS, NEW_CHECKS, NEW_CALLS
    else:
        raise SystemExit("mode is check or add")
    for g in groups:
        esc_check(g)

    # 1. the literal in SljitWide\run
    lit = [i for i, l in enumerate(lines) if 'source :@char "' in l]
    if len(lit) != 1:
        raise SystemExit("expected one source literal line, found %d" % len(lit))
    li = lit[0]
    start = lines[li].index('source :@char "') + len('source :@char "')
    if not lines[li].endswith('"'):
        raise SystemExit("the literal line does not end with a quote")
    body = lines[li][start:-1]
    # the literal holds the groups (no `end: Probe` line), then the root calls, each `Probe\\g_...` at the start of its line
    first_call = body.index(NL + "Probe" + "\\\\" + "g_")
    head = body[:first_call + len(NL)]
    tail = body[first_call + len(NL):]
    new_head = head + "".join(g + NL for g in groups)
    new_tail = tail + "".join(c + NL for c in calls)
    lines[li] = lines[li][:start] + new_head + new_tail + '"'

    # 2. the Probe block, the same groups before its end line
    probe_end = [k for k, l in enumerate(lines) if l == "end: Probe"]
    if len(probe_end) != 1:
        raise SystemExit("expected one `end: Probe` line")
    pe = probe_end[0]
    lines[pe:pe] = groups

    # 3. the shapes after S_backed
    sb = [k for k, l in enumerate(lines) if l == "    S_backed :: @Shape_backed"]
    if len(sb) != 1:
        raise SystemExit("expected one S_backed line")
    if MODE == "add":
        lines[sb[0] + 1:sb[0] + 1] = NEW_SHAPES

    # 4. the checks before the last `return: 0` of SljitWide\run
    se = [k for k, l in enumerate(lines) if l == "end: SljitWide"]
    if len(se) != 1:
        raise SystemExit("expected one end: SljitWide")
    k = se[0] - 1
    while k >= 0 and lines[k] != "        return: 0":
        k -= 1
    if k < 0:
        raise SystemExit("no return: 0 before end: SljitWide")
    lines[k:k] = checks

    out = "\n".join(lines)

    # 5. the literal and the block must read the same text
    pstart = lines.index("Probe:")
    pend = lines.index("end: Probe")
    block = "\n".join(lines[pstart:pend]) + "\n"
    # the groups were inserted above the literal, so its line moved: find it again
    lit_line = [l for l in lines if 'source :@char "' in l]
    if len(lit_line) != 1:
        raise SystemExit("the source literal line is not unique")
    lit_now = lit_line[0][lit_line[0].index('source :@char "') + len('source :@char "'):-1]
    cut = lit_now.index(NL + "Probe" + "\\\\" + "g_") + len(NL)
    lit_probe = lit_now[:cut].replace(NL, "\n")
    if lit_probe != block:
        raise SystemExit("the literal and the Probe block differ")

    io.open(OUT, "w", encoding="utf-8", newline="").write(out)
    print("mode", MODE, "groups", len(groups) // 1, "checks", len(checks), "calls", len(calls), "lines", len(out.split("\n")))


main()
