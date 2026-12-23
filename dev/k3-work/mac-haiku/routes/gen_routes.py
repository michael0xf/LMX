#!/usr/bin/env python3
"""Writes the transfer-matrix LMX programs of this folder and routes.tsv.

Run as: python3 -B gen_routes.py   (writes text files only)

route_*.lm2:   5 source TYPEs x 4 receiving TYPEs x 4 places = 80 programs.
control_*.lm2: int->double, [2]int->[2]int, @int->@int at the 4 places = 12.
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))

# Source TYPEs; "text" is [8]char initialised with "abc".
SRC = {
    "int": {"type": "int", "label": "int", "camel": "Int",
            "setup": ["x :int 300"]},
    "double": {"type": "double", "label": "double", "camel": "Double",
               "setup": ["x :double 2.5"]},
    "ptr": {"type": "@int", "label": "@int", "camel": "Ptr",
            "setup": ["v :int 5", "x :@int @v"]},
    "arr": {"type": "[2]int", "label": "[2]int", "camel": "Arr",
            "setup": ["x :[2]int [1 2]"]},
    "text": {"type": "[8]char", "label": "text", "camel": "Text",
             "setup": ['x :[8]char "abc"']},
}

# Receiving TYPEs.
RECV = {
    "int": {"type": "int", "label": "int", "camel": "Int"},
    "double": {"type": "double", "label": "double", "camel": "Double"},
    "ptr": {"type": "@int", "label": "@int", "camel": "Ptr"},
    "arr": {"type": "[2]int", "label": "[2]int", "camel": "Arr"},
}

PLACES = ["decl", "assign", "call", "return"]
PLACE_CAMEL = {"decl": "Decl", "assign": "Assign", "call": "Call", "return": "Return"}
PLACE_TEXT = {
    "decl": "declaration with an initial value, y :{R} x",
    "assign": "assignment after a declaration, y :{R} then y := x",
    "call": "actual of a call to method take, whose input has type {R}",
    "return": "return from method give, declared return: {R}, body return: x",
}

# Pairs with a defined value: (source, receiver) -> [(element, expected, code)].
# {v} is the receiving value at the place; the first failed check gives its code.
CHECKS = {
    ("int", "int"): [("{v}", "300", 1)],
    ("int", "double"): [("{v}", "300.0", 1)],
    ("int", "arr"): [("{v}[0]", "300", 1), ("{v}[1]", "300", 2)],
    ("double", "int"): [("{v}", "2", 1)],
    ("double", "double"): [("{v}", "2.5", 1)],
    ("double", "arr"): [("{v}[0]", "2", 1), ("{v}[1]", "2", 2)],
    ("arr", "arr"): [("{v}[0]", "1", 1), ("{v}[1]", "2", 2)],
    ("ptr", "ptr"): [("{v}@", "5", 1)],
}
EXPECT = {
    ("int", "int"): "300",
    ("int", "double"): "300.0",
    ("int", "arr"): "each element 300",
    ("double", "int"): "2 (truncation)",
    ("double", "double"): "2.5",
    ("double", "arr"): "each element 2",
    ("arr", "arr"): "element 0 is 1, element 1 is 2",
    ("ptr", "ptr"): "the pointee, read with p@, is 5",
}

CONTROLS = [("int", "double"), ("arr", "arr"), ("ptr", "ptr")]


def check_lines(var, checks, indent):
    pad = " " * indent
    lines = []
    for element, expected, code in checks:
        lines.append(f"{pad}if: {element.format(v=var)} != {expected}")
        lines.append(f"{pad}    return: {code}")
    return lines


def program(prefix, src, recv, place):
    s, r = SRC[src], RECV[recv]
    rtype, stype = r["type"], s["type"]
    checks = CHECKS.get((src, recv))
    base = prefix + s["camel"] + r["camel"]
    top = base + PLACE_CAMEL[place]
    setup = ["        " + line for line in s["setup"]]
    helper = []
    if place == "decl":
        body = [f"        y :{rtype} x"]
        if checks:
            body += check_lines("y", checks, 8)
    elif place == "assign":
        body = [f"        y :{rtype}", "        y := x"]
        if checks:
            body += check_lines("y", checks, 8)
    elif place == "call":
        take = base + "Take"
        helper = [f"{take}:", f"    arg :{rtype}", "    return: int", "    take:"]
        if checks:
            helper += check_lines("arg", checks, 8)
        helper.append("        return: 0")
        body = [f"        code :int {take}\\take(x)"]
    else:
        give = base + "Give"
        helper = [f"{give}:", f"    x :{stype}", f"    return: {rtype}",
                  "    give:", "        return: x"]
        body = [f"        got :{rtype} {give}\\give(x)"]
        if checks:
            body += check_lines("got", checks, 8)
    if place == "call" and checks:
        tail = ["        return: code"]
    else:
        tail = ["        return: 0"]
    if checks:
        verdict = f"Expected {EXPECT[(src, recv)]}."
    else:
        verdict = "No value is defined for this pair: transfer, then return 0."
    comment = (f"# Pair {s['label']} -> {r['label']}. "
               f"Place: {PLACE_TEXT[place].format(R=rtype)}. {verdict}")
    header = [f"{top}:", "    import: @layout", "    return: int", "    run:"]
    lines = (['include: "<stddef.h>"', "", comment]
             + helper + header + setup + body + tail)
    return "\n".join(lines) + "\n"


def write(name, text):
    with open(os.path.join(HERE, name), "w", encoding="utf-8") as handle:
        handle.write(text)


def main():
    os.makedirs(HERE, exist_ok=True)
    rows = ["program\tpair\tplace\tobserved"]
    made = {"route": 0, "control": 0}
    checked = {"route": 0, "control": 0}
    plans = [
        ("route", "Route", [(s, r) for s in SRC for r in RECV]),
        ("control", "RouteControl", CONTROLS),
    ]
    for kind, prefix, pairs in plans:
        for src, recv in pairs:
            for place in PLACES:
                name = f"{kind}_{src}_{recv}_{place}.lm2"
                write(name, program(prefix, src, recv, place))
                pair = f"{SRC[src]['label']}->{RECV[recv]['label']}"
                rows.append(f"{name}\t{pair}\t{place}\t")
                made[kind] += 1
                if (src, recv) in CHECKS:
                    checked[kind] += 1
    write("routes.tsv", "\n".join(rows) + "\n")
    total = made["route"] + made["control"]
    print(f"programs: {made['route']} route + {made['control']} control = {total}")
    print(f"value checked: {checked['route']} route + {checked['control']} control; "
          f"build-only: {made['route'] - checked['route']} route")
    print(f"routes.tsv: {len(rows) - 1} rows")


if __name__ == "__main__":
    main()
