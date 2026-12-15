"""The probe mutant of d3 (stage copy only, never the repository): lmx_graph_launch_value passes a callable's code part
as the body instead of the callable itself.

    python d3_mut_body.py STAGE

Two edits with unique anchors in STAGE/src/l2src/lmx_graph_run.lm2; the stale L1 of the module is removed so that the
next build writes it anew. Prints the changed lines.
"""
import os
import sys


def main():
    path = sys.argv[1] + "/src/l2src/lmx_graph_run.lm2"
    text = open(path, encoding="utf-8", newline="").read()
    a1 = "    int: status 0\n    int: reason 0\n    if: data = 0\n        data := code\n"
    b1 = "    int: status 0\n    int: reason 0\n    c.Lmx@: launch_body 0\n    if: data = 0\n        data := code\n"
    a2 = "        status := lmx_graph_invoke_data_value(g, code, data, code, result, 0, 0, values, count, bindings, out)\n    c.lmx_execution_roots_restore(g\\arena, roots_mark)\n    c.free((cast: (@) values))\n"
    b2 = ("        launch_body := code\n        if: c.lmx_graph_method(g, code) != 0\n            launch_body := c.lmx_graph_method_code(g, code)\n        ---\n"
          "        status := lmx_graph_invoke_data_value(g, code, data, launch_body, result, 0, 0, values, count, bindings, out)\n"
          "    c.lmx_execution_roots_restore(g\\arena, roots_mark)\n    c.free((cast: (@) values))\n")
    for a in (a1, a2):
        if text.count(a) != 1:
            raise SystemExit("anchor found %d times: %r" % (text.count(a), a[:60]))
    text = text.replace(a1, b1).replace(a2, b2)
    open(path, "w", encoding="utf-8", newline="").write(text)
    stale = sys.argv[1] + "/src/l2src/lmx_graph_run.lm1"
    if os.path.exists(stale):
        os.remove(stale)
    for line in text.splitlines():
        if "launch_body" in line:
            print("  " + line)


if __name__ == "__main__":
    main()
