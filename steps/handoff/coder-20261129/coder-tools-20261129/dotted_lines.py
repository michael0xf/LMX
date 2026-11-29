# Dotted member tokens of generated L1 outside strings, comments and the protected C surface (names after `c.`).
# For every line: tokens `name.member` where name is an identifier (with optional digits after a `%d`-like suffix)
# not introduced by `c.`; a token that starts a Frame head (`name.member:` or `name.member: value`) is a WRITE, a
# token after `return:` on the same line is a RETURN, otherwise it is a read. Working tool of coder (2026-11-27).
#   python -I dotted_lines.py [--contexts N] OUT_FILE FILE...
# OUT_FILE gets one row per occurrence: file, line, column, kind, token, context; the console gets the totals.
import io
import re
import sys

DOTTED = re.compile(r"(?<![A-Za-z0-9_.@])[A-Za-z_][A-Za-z_0-9]*(?:\[[^\]\[]*\])?\.[a-z_][a-z_0-9]*")


def strip(line):
    # remove string and char literals and the comment tail
    out = []
    i = 0
    quote = None
    while i < len(line):
        ch = line[i]
        if quote:
            if ch == "\\":
                i += 2
                continue
            if ch == quote:
                quote = None
            i += 1
            continue
        if ch in "\"'":
            quote = ch
            i += 1
            continue
        if ch == "#":
            break
        out.append(ch)
        i += 1
    return "".join(out)


def main():
    args = sys.argv[1:]
    contexts = 0
    if args and args[0] == "--contexts":
        contexts = int(args[1])
        args = args[2:]
    out = io.open(args[0], "w", encoding="utf-8", newline="\n")
    total = 0
    kinds = {}
    per_file = {}
    for path in args[1:]:
        name = path.replace("\\", "/").split("/")[-1]
        for number, raw in enumerate(io.open(path, encoding="utf-8", errors="replace").read().split("\n"), 1):
            text = strip(raw)
            for m in DOTTED.finditer(text):
                if m.group(0).startswith("c."):
                    continue
                before = text[:m.start()].rstrip()
                after = text[m.end():]
                if after.startswith(":"):
                    kind = "WRITE"
                elif before.endswith("return:"):
                    kind = "RETURN"
                elif after.startswith(".lm") or after in (".h", ".c", ".o"):
                    kind = "filename?"
                else:
                    kind = "read"
                total += 1
                kinds[kind] = kinds.get(kind, 0) + 1
                per_file[name] = per_file.get(name, 0) + 1
                out.write("%s\t%d\t%d\t%s\t%s\t%s\n" % (name, number, m.start() + 1, kind, m.group(0), raw.strip()[:160]))
                if contexts and total <= contexts:
                    print("%s:%d:%d %s %s | %s" % (name, number, m.start() + 1, kind, m.group(0), raw.strip()[:150]))
    out.close()
    print("dotted tokens:", total, "| by kind:", ", ".join("%s %d" % kv for kv in sorted(kinds.items())), "| files:", len(per_file))


if __name__ == "__main__":
    main()
