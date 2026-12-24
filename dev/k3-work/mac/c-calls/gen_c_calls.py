#!/usr/bin/env python3
# dev/k3-work/mac/c-calls/gen_c_calls.py (mac-haiku, for mac, 24 December 2026): one test per form of the c.* calls in the interpreter, each a module of
# its own. Two kinds. (1) strcmp stays a foreign text: the group text_expected of lmx-dev/kernel-3/tests/interpreter_bare.lm2, copied as it stands, gives
# the harness one text, and the test passes where the interpreter refuses it with the words of the refusal. (2) The other nine have the call in the
# method run of a group of the program itself (CCall<Form>Form). The harness own_expected (the thread's own graph, as exchange.lm2 does it) finds that
# group by its name, its method by its name, runs the method through Interpreter\arena_group_method_arguments_result_rule_to_int\run and compares the
# value with the expected one. Until the interpreter gives the value of a c.* call, the run is refused: the harness prints the words of the refusal
# ("a call of what is not one method of the program is not interpreted yet") and the test is red with them. The two comparisons are the first slice
# of the generator with the operator calls: `c.strcmp(a b) != 0` and `c.strstr(a "zz") = 0`, both expected 1.
# The harness reads three things after the run: the arena's turn_ended flag (a turn that ended is `ended`, never a value, whatever the interpreter
# answers for it); the sign of the value (StaticValue keeps it in negative, so a -1 is not a 1); and, for a run that gives no value of the expected
# one, its flow, state and magnitude, printed, so that a red test says what it got.
#   python3 -B dev/k3-work/mac/c-calls/gen_c_calls.py
# The tests run as tests of the tool (their files go into the tool's sources/tests, where a name such as Walk is declared for them).
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[3]
harness = (ROOT / "lmx-dev/kernel-3/tests/interpreter_bare.lm2").read_text(encoding="utf-8").split("\n")
start = harness.index("    text_expected:")
stop = harness.index("    return: int")
group = harness[start:stop]
WORDS = "a call of what is not one method of the program is not interpreted yet"


def lit(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"').replace("\n", "\\n") + '"'


def method(body):
    return "main:\n    return: int\n    run:\n" + body


# (1) the foreign text: strcmp, as before
FOREIGN = {
    "strcmp": method('        a :@char (cast: (@char) "abc")\n        b :@char (cast: (@char) "abd")\n        return: c.strcmp(a b)\n'),
}

# (2) the call in the program's own method: name -> (lines of the method run, expected value)
OWN = {
    "strstr": ([r'a :@char (cast: (@char) "hello")', r'p :@char c.strstr(a "ll")', r'return: p != 0'], 1),
    "printf_int": ([r'x :int 42', r'c.printf("value %d\n" x)', r'return: 0'], 0),
    "printf_char": ([r'ch :char 65', r'c.printf("char %c\n" ch)', r'return: 0'], 0),
    "snprintf": ([r'buf :[16]char', r'c.snprintf(@buf[0] 16U "n=%d" 7)', r'return: 0'], 0),
    "fflush": ([r'c.fflush(c.stdout)', r'return: 0'], 0),
    "atomic_store_4": ([r'u :uint 0', r'c.__atomic_store_4(@u 7U 5)', r'return: 0'], 0),
    "atomic_load_4": ([r'u :uint 9', r'v :uint c.__atomic_load_4(@u 5)', r'return: v = 9U'], 1),
    "compare_strcmp": ([r'a :@char (cast: (@char) "abc")', r'b :@char (cast: (@char) "abd")', r'return: c.strcmp(a b) != 0'], 1),
    "compare_strstr": ([r'a :@char (cast: (@char) "hello")', r'return: c.strstr(a "zz") = 0'], 1),
    "taken_assigned": ([r'a :@char (cast: (@char) "hello")', r'n :size_t 0U', r'n := c.strlen(a)', r'return: n = 5U'], 1),
    "taken_returned": ([r'a :@char (cast: (@char) "hello")', r'return: c.strlen(a)'], 5),
    "printf_double": ([r'd :double 2.5', r'f :float 1.5', r'c.printf("%g\n" d)', r'c.printf("%g %g\n" f 1.5)', r'n :int c.printf("%g\n" 0.25)', r'return: n'], 5),
    "taken_input": ([r'a :@char (cast: (@char) "hello")', r'return: CCallTakenInputForm\Doubled\run(c.strlen(a))'], 10,
        [r'Doubled:', r'    n :size_t', r'    return: size_t', r'    run:', r'        return: n + n', r'---']),
    "taken_pointee": ([r'a :@char (cast: (@char) "hello")', r'p :@char c.strstr(a "ll")', r'ch :char p[0]', r'return: ch = 108'], 1),
}

HARNESS = [
    "    own_expected:",
    "        group_name :@char",
    "        method_name :@char",
    "        expected :ulonglong",
    "        return: int",
    "        # 1 where the interpreter gives the expected known value of the method of the program's own graph",
    "        gives:",
    "            arena :@KernelArena Thread\\item_to_ref_KernelArena\\arena(Thread\\ref_lmx\\current())",
    "            graph :@KernelLmx Thread\\item_to_ref_lmx\\graph(Thread\\ref_lmx\\current())",
    "            group :@@ Walk\\arena_named_to_ref_ref\\found(arena graph Names\\arena_bytes_count\\find(arena group_name Memory\\text\\measure(group_name)))",
    "            if: group = 0",
    "                Platform\\text\\line(\"the group of the method is not in the program\")",
    "                return: 0",
    "            method :@@ Walk\\arena_named_to_ref_ref\\found(arena (cast: (@KernelLmx) group@) Names\\arena_bytes_count\\find(arena method_name Memory\\text\\measure(method_name)))",
    "            if: method = 0",
    "                Platform\\text\\line(\"the method is not in its group\")",
    "                return: 0",
    "            value :@StaticValue (cast: (@StaticValue) Memory\\count_size\\allocate(1U sizeof(StaticValue)))",
    "            if: value = 0",
    "                return: 0",
    "            rule :@char 0",
    "            flow :int Interpreter\\arena_group_method_arguments_result_rule_to_int\\run(arena (cast: (@KernelLmx) group@) (cast: (@KernelLmx) method@) 0 value @rule 0 0)",
    "            # a turn of the run that ended (sys.endturn, or a stop of the Thread) is `ended`, never a value: until the interpreter answers ended for it,",
    "            # it answers returned with a known 0, and the arena's flag tells the turn apart",
    "            if: arena\\turn_ended != 0",
    "                flow := Interpreter\\flows\\ended",
    "            right :int (cast: (int) (flow = Interpreter\\flows\\returned && value\\state = Static\\states\\known && value\\magnitude = expected))",
    "            # a value with a sign is not the expected one, whatever its magnitude: StaticValue keeps the sign apart, in negative",
    "            if: right != 0 && value\\negative != 0",
    "                right := 0",
    "                Platform\\text\\line(\"the value is negative\")",
    "            if: right = 0",
    "                if: flow = Interpreter\\flows\\ended",
    "                    Platform\\text\\line(\"ended\")",
    "                if: rule != 0",
    "                    Platform\\text\\line(rule)",
    "                if: rule = 0 && flow != Interpreter\\flows\\ended && value\\negative = 0",
    "                    c.printf(\"no value of the expected one: flow %d, state %d, magnitude %llu, expected %llu\\n\" flow value\\state value\\magnitude expected)",
    "            Memory\\address\\free(value)",
    "            return: right",
]


def cls_of(name):
    return "CCall" + "".join(part.capitalize() for part in name.split("_"))


rows = ["# name\tfile\tentry\texpected\tnote"]

for name, text in FOREIGN.items():
    cls = cls_of(name)
    lines = [
        'include: "<stddef.h>"',
        "",
        f"# c_call_{name}.lm2 (mac-haiku, for mac, 24 December 2026): the form `{name}` of the c.* calls, as a text the harness gives (gen_c_calls.py).",
        f"{cls}:",
        "    import: @layout",
    ] + group + [
        "    return: int",
        "    run:",
        f"        if: {cls}\\text_expected\\gives({lit(text)} 0ULL \"{WORDS}\") = 0",
        "            return: 1",
        "        return: 0",
        f"end: {cls}",
        "",
    ]
    (HERE / f"c_call_{name}.lm2").write_text("\n".join(lines), encoding="utf-8")
    rows.append(f"c_call_{name}\tc_call_{name}.lm2\t{cls}\\run\t0\tmac-haiku: the form {name} of the c.* calls, a foreign text: the words of its refusal given (it stays)")

for name, (body, expected, *beside) in OWN.items():
    cls = cls_of(name)
    case = cls + "Form"
    lines = [
        'include: "<stddef.h>"',
        "",
        f"# c_call_{name}.lm2 (mac-haiku, for mac, 24 December 2026): the form `{name}` of the c.* calls, in the method run of the group {case} of this",
        "# program (gen_c_calls.py). The harness own_expected runs that method through the interpreter and compares the value with the expected one; until the",
        "# interpreter gives the value of a c.* call the run is refused: the harness prints the words of the refusal, and the test is red with them.",
        f"{case}:",
        "    import: @layout",
    ] + (["    " + line for line in beside[0]] if beside else []) + [
        "    return: int",
        "    run:",
    ] + ["        " + line for line in body] + [
        f"{cls}:",
        "    import: @layout",
    ] + HARNESS + [
        "    return: int",
        "    run:",
        # the translator writes a method, and with it the rows of its calls of C, only where compiled code reaches it: a call that is never made at run time
        "        never :int 0",
        "        if: never != 0",
        f"            {case}\\run()",
        f"        if: {cls}\\own_expected\\gives(\"{case}\" \"run\" {expected}ULL) = 0",
        "            return: 1",
        "        return: 0",
        f"end: {cls}",
        "",
    ]
    (HERE / f"c_call_{name}.lm2").write_text("\n".join(lines), encoding="utf-8")
    rows.append(f"c_call_{name}\tc_call_{name}.lm2\t{cls}\\run\t0\tmac-haiku: the form {name} of the c.* calls in the method of the program, run through the interpreter (own_expected); red: the words of the refusal, until the interpreter gives its value")

(HERE / "ROWS.tsv").write_text("\n".join(rows) + "\n", encoding="utf-8")
print(f"wrote {len(FOREIGN) + len(OWN)} tests ({len(FOREIGN)} foreign, {len(OWN)} own) and ROWS.tsv beside this file")
