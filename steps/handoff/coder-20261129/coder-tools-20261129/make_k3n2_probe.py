"""The speed probe of K3n part 2: k3n_probe2.lm2 (three bodies) gets a fourth body whose return is a tail of two items.

    python make_k3n2_probe.py

Output: <tmp>/k3n_probe3.lm2. On the accepted set of part 1 the fourth body answers 5 (a tail was no result there).
"""
import io

TMP = "C:/Users/mtkra/AppData/Local/Temp/lmx_coder_assemble/"
OLD_TAIL = r'''    end: B\n)\n", file) < 0 || c.fclose(file) != 0
'''
NEW_TAIL = (
    r'''    end: B\n    T:\n        int: seen 0\n        return:\n            int: x\n            int: y\n        end: return\n'''
    r'''        C:\n            node\\seen := node\\seen + 1\n            return: 7 9\n        end: C\n    end: T\n)\n", file) < 0 || c.fclose(file) != 0
''')
OLD_CALLS = r'''    if: status != 0
        failed := failed + 2
    ---
'''
NEW_CALLS = OLD_CALLS + r'''    data := (cast: (@: c.Lmx) gsp_named(g, program, "T"))
    code := (cast: (@: c.Lmx) gsp_named(g, data, "C"))
    status := gsp_calls(g, code, @ arena, "tail return: 2 items    ")
    if: status != 0
        failed := failed + 4
    ---
'''


def main():
    text = io.open(TMP + "k3n-accept01/k3n_probe2.lm2", encoding="utf-8", newline="").read()
    assert text.count(OLD_TAIL) == 1 and text.count(OLD_CALLS) == 1, (text.count(OLD_TAIL), text.count(OLD_CALLS))
    text = text.replace(OLD_TAIL, NEW_TAIL).replace(OLD_CALLS, NEW_CALLS)
    text = text.replace("# describes, 10000 calls in each of two halves; the arena's admission registry length.",
                        "# describes (the fourth: a tail of two items), 10000 calls in each of two halves; the arena's admission\n# registry length.")
    io.open(TMP + "k3n_probe3.lm2", "w", encoding="utf-8", newline="").write(text)
    print("k3n_probe3.lm2 written, %d lines" % text.count("\n"))


if __name__ == "__main__":
    main()
