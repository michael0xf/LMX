"""The programs of the rule "a Structure declares no variables of its own TYPE" (mac-opus, 2 January 2027): each case on the compiled road
(NAME_run) and by a letter (NAME_letter). `refuse` cases are to be refused by both roads with the same words; `works` cases are to give 0.

    python3 -B make.py OUTDIR      writes OUTDIR/tests/*.lm2 and OUTDIR/ACCEPTANCE-ROWS.tsv
"""

import pathlib
import sys

MODEL = """        Model:
            n :int 7
            ---
            return: int
            bump:
                n := n + 1
                return: n
"""

DRIVER = """BookDriver:
    turns :int 0
    result :int 126
    receive:
        value :int
        put:
            BookDriver\\result := value
    ---
    return: int
    start:
        BookDriver\\turns += 1
        if: BookDriver\\turns = 1
            me :@ Thread.ref_lmx\\current()
            post:
                ask:
                    me\\Probe\\run()
                answer:
                    BookDriver\\receive\\put
        if: BookDriver\\turns < 20 && BookDriver\\result = 126
            sys.endturn()
        return: BookDriver\\result
BookDriver\\start()
"""


def program(head, independent, outer, run):
    """head: the comment; independent: extra text inside independent:; outer: Structures of Probe; run: the body of run."""
    text = "# " + head + "\nProbeData:\n    x :int 1\nProbe:\n    import: @layout\n    independent:\n" + MODEL + independent + outer
    return text + "    return: int\n    run:\n" + "".join("        " + line + "\n" for line in run)


def holder(field, body):
    return "    Holder:\n" + "".join("        " + line + "\n" for line in field) + "        ---\n        return: int\n        call:\n" + \
        "".join("            " + line + "\n" for line in body)


REFUSE = {
    # a field in DATA (haiku's base1b)
    "idf_field": ("", holder(["own :Model"], ["own\\n := 5", "return: own\\bump()"]),
                  ["r :int Probe\\Holder\\call()", "return: 0"]),
    # a field in DATA that nothing reads
    "idf_field_unread": ("", holder(["own :Model", "k :int 1"], ["return: k"]), ["r :int Probe\\Holder\\call()", "return: 0"]),
    # a local in CODE with no value
    "idf_local": ("", "", ["m :Model", "return: 0"]),
    # a local in CODE with a value
    "idf_local_value": ("", "", ["m :Model (merge(@Model ()))", "return: 0"]),
    # the input of a method
    "idf_input": ("", "    Go:\n        h :Model\n        ---\n        return: int\n        call:\n            return: 0\n",
                  ["p :@Model @Model", "return: Probe\\Go\\call(p@)"]),
    # a field inside independent:
    "idf_independent": ("        Keeps:\n            own :Model\n            ---\n            return: int\n            call:\n                return: 0\n", "",
                        ["return: Keeps\\call()"]),
    # the group form in DATA
    "idf_group_data": ("", holder(["Model: a b"], ["return: 0"]), ["return: Probe\\Holder\\call()"]),
    # the group form in CODE
    "idf_group_code": ("", "", ["Model: a b", "return: 0"]),
}

WORKS = {
    "idf_ok_array": ("", "", ["xs :[2]Model", "xs[0]\\n := 5", "if: xs[0]\\n != 5", "    return: 2", "if: xs[1]\\n != 7", "    return: 3", "return: 0"]),
    "idf_ok_array_call": ("", "", ["xs :[2]Model", "xs[0]\\n := 5", "if: xs[0]\\bump() != 6", "    return: 2", "return: 0"]),
    "idf_ok_array_field": ("", holder(["xs :[2]Model"], ["xs[1]\\n := 5", "return: xs[1]\\n"]),
                           ["if: Probe\\Holder\\call() != 5", "    return: 2", "return: 0"]),
    "idf_ok_element_pointer": ("", "", ["xs :[2]Model", "p :@Model @xs[1]", "p\\n := 5", "if: xs[1]\\n != 5", "    return: 2", "return: 0"]),
    "idf_ok_input_lmx": ("", "    Take:\n        v :lmx\n        ---\n        return: int\n        call:\n            return: 0\n", ["xs :[2]Model", "return: Probe\\Take\\call(@xs[0])"]),
    "idf_ok_input_auto": ("", "    Take:\n        T :lmx\n        value :T\n        return: int\n        call:\n            return: 0\n", ["return: Probe\\Take\\call(3)"]),
    "idf_ok_array_open": ("", "", ["xs :[]Model", "if: length(xs) != 0", "    return: 2", "return: 0"]),
    "idf_ok_pointer": ("", "", ["p :@Model (merge(@Model ()))", "p\\n := 5", "if: p\\bump() != 6", "    return: 2", "return: 0"]),
    "idf_ok_pointer_empty": ("", "", ["p :@Model", "p := @Model", "if: p\\n != 7", "    return: 2", "return: 0"]),
    "idf_ok_lmx": ("", "", ["p :lmx", "p := @Model", "return: 0"]),
    "idf_ok_type_variable": ("", "", ["T :lmx type(ProbeData\\x)", "a :T 5", "if: a != 5", "    return: 2", "return: 0"]),
}

# `a :T` where the TYPE that T holds is a Structure
PROBE = {
    "idf_t_structure": ("", "", ["T :lmx type(Model)", "a :T", "return: 0"]),
    "idf_t_element": ("", "", ["xs :[2]Model", "T :lmx type(xs[0])", "a :T", "return: 0"]),
    "idf_t_input": ("", "    Take:\n        T :lmx\n        value :T\n        return: int\n        call:\n            kept :T\n            return: 0\n",
                    ["xs :[2]Model", "return: Probe\\Take\\call(xs[0])"]),
    "idf_of_type": ("", "", ["xs :[2]Model", "a :type(xs[0])", "return: 0"]),
    "idf_thread": ("", "", ["t :Thread", "return: 0"]),
}


def main(out):
    tests = out / "tests"
    tests.mkdir(parents=True, exist_ok=True)
    rows = []
    for group, cases in (("refuse", REFUSE), ("works", WORKS), ("probe", PROBE)):
        for name, (independent, outer, run) in cases.items():
            text = program(name + " (" + group + ")", independent, outer, run)
            (tests / (name + "_run.lm2")).write_text(text)
            (tests / (name + "_letter.lm2")).write_text(text + DRIVER)
            rows.append("\t".join([name + "_run", name + "_run.lm2", "Probe\\run", "0", group]))
            rows.append("\t".join([name + "_letter", name + "_letter.lm2", "BookDriver\\start", "0", group]))
    (out / "ACCEPTANCE-ROWS.tsv").write_text("\n".join(rows) + "\n")
    print(len(rows), "rows")


main(pathlib.Path(sys.argv[1]))
