# variants of one program's C: nocall (the counter stays, the call of again becomes 10000), nocount (the counter's three lines out of every loop head),
# cold (again declared cold, the test unlikely). cut2.py IN_C OUT_C VARIANT
import re, sys
s = open(sys.argv[1]).read(); how = sys.argv[3]
start = s.index("/*@ definition l_lm_program__")
head, tail = s[:start], s[start:]
call = re.compile(r"lm_work = l_Thread_work_to_int_again_[0-9a-f]{16}\(\);")
if how == "nocall":
    tail, n = call.subn("lm_work = 10000;", tail)
elif how == "nocount":
    tail, n = re.subn(r"    lm_work = \(lm_work - \d+\);\n    if \(lm_work < 0\) \{\n    lm_work = l_Thread_work_to_int_again_[0-9a-f]{16}\(\);\n    \}\n", "", tail)
elif how == "ncsr":
    # again saves every register itself, so a loop that calls it keeps its variables where it likes
    m = re.search(r"static int (l_Thread_work_to_int_again_[0-9a-f]{16})\(void\);", head)
    attr = " __attribute__((no_caller_saved_registers, noinline, target(\"general-regs-only\")))"
    head = head.replace(m[0], "static int %s(void)%s;" % (m[1], attr)); n = 1
elif how == "flatten":
    # everything Main calls is inlined into it
    tail, n = re.subn(r"^static int (l_lm_program__Main_Main_run_[0-9a-f]+\(void\))\n\{", r"static __attribute__((flatten)) int \1\n{", tail, flags=re.M)
else:
    m = re.search(r"static int (l_Thread_work_to_int_again_[0-9a-f]{16})\(void\);", head)
    head = head.replace(m[0], "static int %s(void) __attribute__((cold, noinline));" % m[1])
    tail, n = re.subn(r"if \(lm_work < 0\) \{", "if (__builtin_expect(lm_work < 0, 0)) {", tail)
print(how, n, "places", file=sys.stderr)
open(sys.argv[2], "w").write(head + tail)
