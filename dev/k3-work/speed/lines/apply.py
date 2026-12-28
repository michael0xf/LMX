# speed, 28 December: the place behind a line of the text is found by memchr, not byte by byte (an empty program: 1.6 M asks, 0.54 G instructions of 8.2).
# The same answer for every start. apply.py KERNEL_FOLDER
import sys
d = sys.argv[1] + "/"
def edit(name, a, b):
    p = d + name; s = open(p, encoding="utf-8", newline="").read(); nl = "\r\n" if "\r\n" in s else "\n"; s = s.replace("\r\n", "\n")
    assert s.count(a) == 1, (name, a[:80], s.count(a))
    open(p, "w", encoding="utf-8", newline="").write(s.replace(a, b).replace("\n", nl))
edit("splice.lm2", """            line:
                at :size_t start
                while: at < count && text[at] != '\\n'
                    at := at + 1U
                if: at < count
                    at := at + 1U
                return: at
""", """            line:
                if: start >= count
                    return: start
                met :@char c.memchr(text + start '\\n' count - start)
                if: met = 0
                    return: count
                return: (cast: (size_t) (met - text)) + 1U
""")
print("ok")
