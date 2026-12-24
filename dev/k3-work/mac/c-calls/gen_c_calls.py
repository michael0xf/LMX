#!/usr/bin/env python3
# dev/k3-work/mac/c-calls/gen_c_calls.py (mac-haiku, for mac, 24 December 2026): one test per form of the c.* calls in the interpreter. Each test is a
# module of its own: the group text_expected of lmx-dev/kernel-3/tests/interpreter_bare.lm2, copied as it stands, and one run method that gives the
# harness one text. The text is a method; the harness runs it through Interpreter\arena_group_method_arguments_result_rule_to_int\run and compares the
# value with the expected value, or, with the words given, the words of the refusal. The words given are the refusal of the published kernel for
# these forms now: "a call of what is not one method of the program is not interpreted yet". After the prototype, the text gives the value of the compiled program: then the
# expected value and the words change. A text the harness does not match prints its rule (the words it got) on the standard output.
#   python3 -B dev/k3-work/mac/c-calls/gen_c_calls.py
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


FORMS = {
    "strcmp": method('        a :@char (cast: (@char) "abc")\n        b :@char (cast: (@char) "abd")\n        return: c.strcmp(a b)\n'),
    "strstr": method('        a :@char (cast: (@char) "hello")\n        p :@char c.strstr(a "ll")\n        return: p != 0\n'),
    "printf_int": method('        x :int 42\n        c.printf("value %d\\n" x)\n        return: 0\n'),
    "printf_char": method('        ch :char 65\n        c.printf("char %c\\n" ch)\n        return: 0\n'),
    "snprintf": method('        buf :[16]char\n        c.snprintf(@buf[0] 16U "n=%d" 7)\n        return: 0\n'),
    "fflush": method('        c.fflush(c.stdout)\n        return: 0\n'),
    "atomic_store_4": method('        u :uint 0\n        c.__atomic_store_4(@u 7U 5)\n        return: 0\n'),
    "atomic_load_4": method('        u :uint 9\n        v :uint c.__atomic_load_4(@u 5)\n        return: v = 9U\n'),
}

rows = ["# name\tfile\tentry\texpected\tnote"]
for name, text in FORMS.items():
    cls = "CCall" + "".join(part.capitalize() for part in name.split("_"))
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
    rows.append(f"c_call_{name}\tc_call_{name}.lm2\t{cls}\\run\t0\tmac-haiku: the form {name} of the c.* calls; the words of the refusal given")
(HERE / "ROWS.tsv").write_text("\n".join(rows) + "\n", encoding="utf-8")
print(f"wrote {len(FORMS)} tests and ROWS.tsv beside this file")
