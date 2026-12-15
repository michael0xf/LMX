# List the dotted member emissions of the L2->L1 generator: for every line of the given sources that holds, inside a
# string literal, `NAME.member` where NAME is a record expression (not a c.* name, not a file name, not a comment),
# print the line and each occurrence with 70 bytes of context. Working tool of coder (2026-11-27).
#   python -I dotted_sites.py OUT_FILE SOURCE...
import io
import re
import sys

# a record expression: an identifier with optional %d/%s digits, an index in brackets, then .member
TOKEN = re.compile(r"(?<![A-Za-z0-9_.])((?:[A-Za-z_][A-Za-z_0-9]*(?:%d|%s)?)(?:\[[^\]\[]*\])?(?:%d|%s)?)\.([a-z_][a-z_0-9]*)")
STRING = re.compile(r'"((?:[^"\\]|\\.)*)"')


def main():
    out = io.open(sys.argv[1], "w", encoding="utf-8", newline="\n")
    total = 0
    for path in sys.argv[2:]:
        lines = io.open(path, encoding="utf-8", newline="").read().split("\n")
        for number, line in enumerate(lines, 1):
            if line.lstrip().startswith("#"):
                continue
            for m in STRING.finditer(line):
                text = m.group(1)
                for t in TOKEN.finditer(text):
                    name, member = t.group(1), t.group(2)
                    if name in ("c", "c.%s") or member in ("lm1", "lm2", "h", "c", "o", "lm3", "lmx", "txt", "log", "ps1", "py", "sha256", "json", "md", "exe"):
                        continue
                    if re.search(r"\.(lm1|lm2|h|c|o|lm3|lmx|txt|log|ps1|py|json|md|exe)$", name + "." + member):
                        continue
                    head = re.match(r"^[a-z_][a-z_0-9]*: ", line.strip())
                    total += 1
                    a = max(0, t.start() - 70)
                    b = min(len(text), t.end() + 50)
                    kind = "WRITE" if text[t.end():t.end() + 2] == ": " else "read"
                    out.write("%s:%d\t%s\t%s.%s\tfn=%s\t...%s...\n" % (path.replace("\\", "/").split("/")[-1], number, kind, name, member, "?", text[a:b]))
    out.close()
    print("occurrences:", total)


if __name__ == "__main__":
    main()
