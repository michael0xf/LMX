#!/usr/bin/env python3
# dev/k3-work/mac-haiku/c-calls-cases/gen_cases.py (mac-haiku, 24 December 2026, for mac and mac-opus): the cases of step 2 of the calls of C in
# the interpreter, as mac set them. Three kinds, each file beside this script:
#   - c_call_<name>.lm2 (nine): the call stands in the method run of a group of the program. The harness own_expected, copied from mac's sample
#     c_call_printf_int.lm2, runs that method through the interpreter and compares the returned value with the expected one. The test returns 0
#     where the value is right, and its own case number (1 to 9) where it is not.
#   - v_call_<name>.lm2 (nine): the same method as an entry of its own, for the compiled program; the exit code is the value the method returns.
#   - c_foreign_unknown.lm2 and c_foreign_type.lm2 (two): foreign texts, read at run time with the text_expected method copied from
#     interpreter_number.lm2. Mac's answer: both give the same words of the refusal, WORDS below, so each test requires exactly those words and
#     returns its number (10 or 11) where they differ. The words of a refusal by the TYPE of an argument exist only in the method of the program
#     itself, and that method is one, so a text cannot check that case.
#   python3 -B dev/k3-work/mac-haiku/c-calls-cases/gen_cases.py
# Writes the files beside this script and ACCEPTANCE-ROWS.tsv (by this script, not by echo).
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[3]
SAMPLE = ROOT / "dev/k3-work/mac/c-calls/c_call_printf_int.lm2"
TEXTS = ROOT / "dev/k3-work/texts/number/kernel-3/tests/interpreter_number.lm2"
WORDS = "a call of what is not one method of the program is not interpreted yet"

sample = SAMPLE.read_text(encoding="utf-8").split("\n")
own = sample.index("    own_expected:")
run_line = sample.index("    run:", own)
ret_line = max(i for i in range(own, run_line) if sample[i] == "    return: int")
HARNESS = sample[own:ret_line]                       # the harness group as mac's sample has it, from own_expected to its return
assert HARNESS[0] == "    own_expected:" and HARNESS[-1].strip() == "return: right", HARNESS[-1]

texts = TEXTS.read_text(encoding="utf-8").split("\n")
tstart = texts.index("    text_expected:")
tstop = texts.index("            return: right", tstart)
TEXT_EXPECTED = texts[tstart:tstop + 1]              # the reading of a text at run time, as interpreter_number.lm2 has it
assert TEXT_EXPECTED[0] == "    text_expected:" and TEXT_EXPECTED[-1].strip() == "return: right", TEXT_EXPECTED[-1]

# name -> (what it checks, method body lines, expected value)
CASES = [
    ("call_printf_int_count", "printf with an int: the count of characters it returns (value 42 and a newline: 9)",
     ['x :int 42', 'n :int c.printf("value %d\\n" x)', 'return: n'], 9),
    ("call_printf_double", "printf with a double: the count it returns (2.5 and a newline: 4)",
     ['d :double 2.5', 'n :int c.printf("%g\\n" d)', 'return: n'], 4),
    ("call_printf_string", "printf with a string: the count it returns (abc and a newline: 4)",
     ['s :@char (cast: (@char) "abc")', 'n :int c.printf("%s\\n" s)', 'return: n'], 4),
    ("call_printf_plain", "printf without arguments beyond the format: the count it returns (plain and a newline: 6)",
     ['n :int c.printf("plain\\n")', 'return: n'], 6),
    ("call_snprintf_buffer", "snprintf into a buffer: the buffer holds the text (checked by strcmp with it, = 0)",
     ['buf :[16]char', 'c.snprintf(@buf[0] 16U "n=%d" 7)', 'return: c.strcmp(@buf[0] "n=7") = 0'], 1),
    ("call_strcmp_ne", "strcmp of two different texts: the comparison != 0 holds",
     ['a :@char (cast: (@char) "abc")', 'b :@char (cast: (@char) "abd")', 'return: c.strcmp(a b) != 0'], 1),
    ("call_strcmp_eq", "strcmp of two equal texts: the comparison = 0 holds",
     ['a :@char (cast: (@char) "abc")', 'b :@char (cast: (@char) "abc")', 'return: c.strcmp(a b) = 0'], 1),
    ("call_puts", "puts: its result is non-negative by the standard, so the comparison n >= 0 holds",
     ['n :int c.puts("hello")', 'return: n >= 0'], 1),
    ("call_strlen_unused", "a call whose result is not taken (strlen): the program reaches the next line",
     ['a :@char (cast: (@char) "hello")', 'c.strlen(a)', 'return: 1'], 1),
]

# name, group, the text read at run time, what it is
FOREIGN = [
    ("foreign_unknown", "CCallForeignUnknown",
     "main:\n    import: @layout\n    return: int\n    run:\n        return: c.toupper(97)\n",
     "the text calls c.toupper, a function the program has no line for"),
    ("foreign_type", "CCallForeignType",
     "main:\n    import: @layout\n    return: int\n    run:\n        x :ulonglong 42\n        return: c.printf(\"value %llu\\n\" x)\n",
     "the text calls c.printf with a ulonglong argument"),
]


def cls_of(name):
    words = name[len("call_"):] if name.startswith("call_") else name
    return "CCall" + "".join(part.capitalize() for part in words.split("_"))


def lit(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"').replace("\n", "\\n") + '"'


def test_file(name, body, expected, what, number):
    cls = cls_of(name)
    case = cls + "Form"
    lines = [
        'include: "<stddef.h>"',
        "",
        f"# c_{name}.lm2 (mac-haiku, for mac, 24 December 2026): {what}. The method run of the group {case} of this program (gen_cases.py);",
        "# the harness own_expected of the sample runs it through the interpreter and compares the value with the expected one. A failure returns",
        f"# {number}, the number of this case.",
        f"{case}:",
        "    import: @layout",
        "    return: int",
        "    run:",
    ] + ["        " + line for line in body] + [
        f"{cls}:",
        "    import: @layout",
    ] + HARNESS + [
        "    return: int",
        "    run:",
        # the translator writes a method, and with it the rows of its calls of C, only where compiled code reaches it: a call never made at run time
        "        never :int 0",
        "        if: never != 0",
        f"            {case}\\run()",
        f"        if: {cls}\\own_expected\\gives(\"{case}\" \"run\" {expected}ULL) = 0",
        f"            return: {number}",
        "        return: 0",
        f"end: {cls}",
        "",
    ]
    return "\n".join(lines)


def value_file(name, body, what):
    case = cls_of(name) + "Form"
    lines = [
        'include: "<stddef.h>"',
        "",
        f"# v_{name}.lm2 (mac-haiku, for mac, 24 December 2026): {what}. The entry is the method run of the group {case}; the exit code of the",
        "# compiled program is the value it returns (gen_cases.py). Compiled, not interpreted.",
        f"{case}:",
        "    import: @layout",
        "    return: int",
        "    run:",
    ] + ["        " + line for line in body] + [""]
    return "\n".join(lines)


def foreign_file(name, cls, text, what, number):
    lines = [
        'include: "<stddef.h>"',
        "",
        f"# c_{name}.lm2 (mac-haiku, for mac and mac-opus, 24 December 2026): {what}. The text is read at run time; the interpreter must refuse it with",
        f"# the words of the refusal, exactly, and give no value (gen_cases.py). A failure returns {number}, the number of this case.",
        f"{cls}:",
        "    import: @layout",
    ] + TEXT_EXPECTED + [
        "    return: int",
        "    run:",
        f"        if: {cls}\\text_expected\\gives({lit(text)} 0ULL {lit(WORDS)}) = 0",
        f"            return: {number}",
        "        return: 0",
        f"end: {cls}",
        "",
    ]
    return "\n".join(lines)


rows = ["# name\tfile\tentry\texpected\tnote"]
for number, (name, what, body, expected) in enumerate(CASES, start=1):
    cls = cls_of(name)
    (HERE / f"c_{name}.lm2").write_text(test_file(name, body, expected, what, number), encoding="utf-8")
    (HERE / f"v_{name}.lm2").write_text(value_file(name, body, what), encoding="utf-8")
    rows.append(f"v_{name}\tv_{name}.lm2\t{cls}Form\\run\t{expected}\tmac-haiku: compiled; the exit code is the value of the method: {what}")
    rows.append(f"c_{name}\tc_{name}.lm2\t{cls}\\run\t0\tmac-haiku: the interpreter runs the method ({what}); a failure returns {number}")
for number, (name, cls, text, what) in enumerate(FOREIGN, start=10):
    (HERE / f"c_{name}.lm2").write_text(foreign_file(name, cls, text, what, number), encoding="utf-8")
    rows.append(f"c_{name}\tc_{name}.lm2\t{cls}\\run\t0\tmac-haiku: a foreign text read at run time ({what}); refused with the words of mac, exactly; a failure returns {number}")
(HERE / "c_unseen_call.lm2").unlink(missing_ok=True)      # the unknown-name case left step 2 (mac): the C compiler refuses it
(HERE / "ACCEPTANCE-ROWS.tsv").write_text("\n".join(rows) + "\n", encoding="utf-8")
print(f"wrote {len(CASES)} harness tests and {len(CASES)} compiled value programs, {len(FOREIGN)} foreign-text tests, "
      f"ACCEPTANCE-ROWS.tsv ({len(rows) - 1} rows)")
