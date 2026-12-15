# Classification of dotted member bases in OLD generated L1 (the accepted frontend): for every dotted token
# `BASE.member` outside strings and comments, find how BASE's name is declared in the same file (a record
# `TYPE: name` held by value, or a pointer `@: TYPE name` / `@@: TYPE name`) and count the kinds per token pattern.
#   python -I base_kinds.py OUT_FILE STRIDE LIST_FILE   (every STRIDE-th path of the list; STRIDE 1 = all)
#   python -I base_kinds.py OUT_FILE FILE...
import io
import re
import sys

DOTTED = re.compile(r"(?<![A-Za-z0-9_.@\\])[A-Za-z_][A-Za-z_0-9]*(?:\[[^\]\[]*\])?\.[a-z_][a-z_0-9]*")
RECORD = re.compile(r"^\s*[A-Za-z_][A-Za-z_0-9.]*: ([A-Za-z_][A-Za-z_0-9]*)\s*(\(|$)")
POINTER = re.compile(r"^\s*(?:const: )?@{1,3}: [A-Za-z_][A-Za-z_0-9.() ]*? ([A-Za-z_][A-Za-z_0-9]*)\s*(\(|$|[0-9])")


def strip(line):
    out = []
    quote = None
    i = 0
    while i < len(line):
        ch = line[i]
        if quote:
            if ch == "\\":
                i += 2
                continue
            if ch == quote:
                quote = None
        elif ch in "\"'":
            quote = ch
        elif ch == "#":
            break
        else:
            out.append(ch)
        i += 1
    return "".join(out)


def main():
    out = io.open(sys.argv[1], "w", encoding="utf-8", newline="\n")
    totals = {}
    files = 0
    used = 0
    if len(sys.argv) == 4:
        stride = int(sys.argv[2])
        paths = io.open(sys.argv[3], encoding="utf-8").read().split("\n")[::stride]
        paths = [p.strip() for p in paths if p.strip()]
    else:
        paths = sys.argv[2:]
    for path in paths:
        files += 1
        lines = io.open(path, encoding="utf-8", errors="replace").read().split("\n")
        kinds = {}
        for number, raw in enumerate(lines, 1):
            for m in RECORD.finditer(raw):
                kinds[m.group(1)] = "record " + raw.split(":")[0].strip()
            for m in POINTER.finditer(raw):
                if m.group(1) not in kinds:
                    kinds[m.group(1)] = "pointer"
        hits = 0
        for number, raw in enumerate(lines, 1):
            text = strip(raw)
            for m in DOTTED.finditer(text):
                if m.group(0).startswith("c."):
                    continue
                base = m.group(0).split(".")[0]
                name = base.split("[")[0]
                kind = kinds.get(name, "UNKNOWN")
                if kind == "UNKNOWN":
                    kind = "record?" if base not in ("l2_input_values", "l2_received") else "param-pointer"
                token = re.sub(r"\[.*?\]", "[i]", m.group(0))
                token = re.sub(r"%?\d+", "N", token)
                key = (token, kind)
                totals[key] = totals.get(key, 0) + 1
                hits += 1
                if hits <= 400:
                    out.write("%s:%d\t%s\t%s\t%s\n" % (path.replace("\\", "/").split("/")[-2][:60], number, token, kind, raw.strip()[:150]))
        used += 1 if hits else 0
    out.close()
    print("files", files, "| files with dotted tokens", used, "| of", len(paths))
    for key in sorted(totals):
        print("%6d  %-34s %s" % (totals[key], key[0], key[1]))


if __name__ == "__main__":
    main()
