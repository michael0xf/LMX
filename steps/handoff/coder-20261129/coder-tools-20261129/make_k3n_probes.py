"""Probe sources of the K3n investigation (replacement of the `return` edge of a data at run time).

    python make_k3n_probes.py OUT_DIR [NAME ...]
"""
import io
import os
import sys

FILES = {
    # Can a body replace the field `return` of its data by a named Structure?
    "replace_named.lm3": r'''int: seen 0
D:
    Alt:
        int: other
    end: Alt
    return: int
    C:
        D\return := D\Alt
        return: 5
    end: C
end: D
---
Main:
    int: r 0
    node\r := D\C()
''',
    # The same by an anonymous Structure written in parentheses.
    "replace_anonymous.lm3": r'''int: seen 0
D:
    return: int
    C:
        D\return := (int: other)
        return: 5
    end: C
end: D
---
Main:
    int: r 0
    node\r := D\C()
''',
    # An ordinary field of the data is replaced (control: the mechanism of a field write exists).
    "replace_control.lm3": r'''int: seen 0
D:
    Alt:
        int: other
    end: Alt
    slot: int
    return: int
    C:
        D\slot := D\Alt
        return: 5
    end: C
end: D
---
Main:
    int: r 0
    node\r := D\C()
''',
}


def main():
    out = sys.argv[1]
    names = sys.argv[2:] or sorted(FILES)
    for name in names:
        text = FILES[name]
        assert "\r" not in text and text.endswith("\n")
        with io.open(os.path.join(out, name), "w", encoding="utf-8", newline="\n") as handle:
            handle.write(text)


if __name__ == "__main__":
    main()
