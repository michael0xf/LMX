"""Apply the K3n part 2 change to the kernel self-test (selfbuild/tests/dyn/graph_structure_result.lm2): a fourth case
where the tail `return: 7 Swap4()` builds the result under the selected block, and the second item runs the native Swap
(replacement of the `return` edge and a sweep) while the first place and the Structure under construction exist.

    python patch_k3n2_test.py

The base is the file of HEAD (the version published with part 1); every anchor must be found exactly once.
"""
import hashlib
import shutil
from pathlib import Path

PKG = Path("C:/Nyasha_Planet/LMX/build2/codex_fix250generationchain01/runs/fable-m10-call-forms-20261116-01/fable/tz-20261121/"
           "w21-7-k3-structure-coder-2")
TEST = "selfbuild/tests/dyn/graph_structure_result.lm2"

EDITS = [
    (r'''# Three: D3 describes x, y and Swap puts x: Other (x) is refused (4). Every block is made by its own build of a file
''',
     r'''# Three: D3 describes x, y and Swap puts x: Other (x) is refused (4). Four: the tail `return: 7 Swap4()` builds the
# result under the selected block, and the second item runs the Swap: the first place and the Structure under
# construction are held through its sweep. Every block is made by its own build of a file
'''),
    (r'''    end: D3\n)\nfn: Swap1 () int\n    return: 1\nfn: Swap2 () int\n    return: 1\nfn: Swap3 () int\n    return: 1\n", file)''',
     r'''    end: D3\n    D4:\n        return:\n            int: x\n            int: y\n        end: return\n        C:\n            return: 7 Swap4()\n        end: C\n    end: D4\n)\nfn: Swap1 () int\n    return: 1\nfn: Swap2 () int\n    return: 1\nfn: Swap3 () int\n    return: 1\nfn: Swap4 () int\n    return: 1\n", file)'''),
    (r'''    # The three callables get the native Swap for body.
    i := 0U
    while: i < 3U
''',
     r'''    # The four callables get the native Swap for body.
    i := 0U
    while: i < 4U
'''),
    (r'''            else:
                swap := (cast: (@: c.Lmx) c.lmx_graph_resolve(g, root, c.lmx_graph_intern("Swap3", 5U)))
            ---
        ---
''',
     r'''            else:
                if: i = 2U
                    swap := (cast: (@: c.Lmx) c.lmx_graph_resolve(g, root, c.lmx_graph_intern("Swap3", 5U)))
                else:
                    swap := (cast: (@: c.Lmx) c.lmx_graph_resolve(g, root, c.lmx_graph_intern("Swap4", 5U)))
                ---
            ---
        ---
'''),
    (r'''    if: status = 0
        status := gsr_case(g, root, program, "D3", "Swap3", 0, 2, width, 4)
''',
     r'''    if: status = 0
        status := gsr_case(g, root, program, "D3", "Swap3", 0, 2, width, 4)
    if: status = 0
        status := gsr_case(g, root, program, "D4", "Swap4", 0, 1, width, 0)
'''),
    (r'''# Swap, the native body of the three callables.''',
     r'''# Swap, the native body of the four callables.'''),
]


def main():
    base = PKG / "base" / TEST
    out = PKG / "out" / TEST
    base.parent.mkdir(parents=True, exist_ok=True)
    if not base.exists():
        shutil.copyfile(Path("C:/Nyasha_Planet/LMX") / TEST, base)
    out.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(base, out)
    text = out.read_bytes().decode("utf-8")
    for number, (old, new) in enumerate(EDITS, 1):
        if text.count(old) != 1:
            raise SystemExit("edit %d: anchor found %d times" % (number, text.count(old)))
        text = text.replace(old, new)
    out.write_bytes(text.encode("utf-8"))
    print("base %s… out %s… lines %d -> %d" % (
        hashlib.sha256(base.read_bytes()).hexdigest()[:16], hashlib.sha256(out.read_bytes()).hexdigest()[:16],
        base.read_bytes().count(b"\n"), text.count("\n")))


if __name__ == "__main__":
    main()
