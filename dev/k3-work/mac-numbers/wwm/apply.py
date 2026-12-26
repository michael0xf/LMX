#!/usr/bin/env python3
# wwm by the author's rule, «каждый файл как корень по своему имени, wwm это просто endpoint на сервере»: needs the include of kernel 220.
#   python3 -B apply.py LIBRARY_WWM      rewrites LIBRARY_WWM/*.lm2 in place (only code: strings and comments stay); it stops if a form it expects is not there
# - a root Structure N of another file O: `N.x`, `N\x` -> `O.N\x`; `import: @N` -> `import: @O.N`; the file takes `include: "O.lm2"` (not for wwm, the package);
# - a root Structure of the file itself written with the dot, `N.x` -> `N\x` (the dot means a package);
# - wwm.lm2 loses its wrapper `wwm:`: what stood in it is at the root of the file.
import pathlib, re, sys

OWNER = {"MixBranch": "branch", "MixCursor": "cursor", "MixDirectory": "directory", "MixExchange": "exchange", "MixWire": "fields",
         "MixPeer": "peer", "MixJournal": "persistence", "MixReceipts": "receipts", "MixRoute": "route", "MixData": "store",
         "MixStore": "store", "MapDocumentMessage": "wwm"}
STRING = re.compile(r'"(?:[^"\\\n]|\\.)*"')
NAME = re.compile(r'(?<![A-Za-z0-9_.\\])(@?)(' + "|".join(OWNER) + r')(?![A-Za-z0-9_])(\.|\\)?')


def code_of(line):
    """the parts of a line that are code, as (start, end): not inside a string, not after a # that starts a comment"""
    spans, at = [], 0
    for found in STRING.finditer(line):
        spans.append((at, found.start()))
        at = found.end()
    spans.append((at, len(line)))
    out = []
    for start, end in spans:
        hash_at = line.find("#", start, end)
        if hash_at >= 0:
            out.append((start, hash_at))
            break
        out.append((start, end))
    return out


def rewrite(stem, text):
    used = set()

    def swap(found):
        at, name, step = found.group(1), found.group(2), found.group(3) or ""
        owner = OWNER[name]
        if owner == stem:
            return at + name + ("\\" if step == "." else step)
        if not step and not at:
            raise SystemExit("%s: %s stands bare outside its own file and is no import operand" % (stem, name))
        if owner != "wwm":
            used.add(owner)
        return at + owner + "." + name + ("\\" if step else "")

    lines = text.split("\n")
    for number, line in enumerate(lines):
        if line.lstrip().startswith("#"):
            continue
        for start, end in reversed(code_of(line)):
            line = line[:start] + NAME.sub(swap, line[start:end]) + line[end:]
        lines[number] = line
    return lines, used


def unwrap(lines):
    at = [i for i, line in enumerate(lines) if line == "wwm:"]
    assert len(at) == 1, ("wwm.lm2: the wrapper", len(at))
    head = at[0]
    body = []
    for line in lines[head + 1:]:
        if line.startswith("    "):
            body.append(line[4:])
        elif line == "" or line.startswith("#"):
            body.append(line)
        else:
            assert line in ("---", "end: wwm"), ("wwm.lm2: a line at the margin inside the wrapper", line)
            if line == "---":
                body.append(line)
    return lines[:head] + body


def main(folder):
    folder = pathlib.Path(folder)
    for path in sorted(folder.glob("*.lm2")):
        stem = path.stem
        with open(path, encoding="utf-8", newline="") as f:
            text = f.read()
        ends = "\r\n" if "\r\n" in text else "\n"
        lines, used = rewrite(stem, text.replace("\r\n", "\n"))
        if stem == "wwm":
            lines = unwrap(lines)
        if used:
            includes = [i for i, line in enumerate(lines) if line.startswith("include: ")]
            assert includes, (path.name, "no include line to stand after")
            last = includes[-1]
            lines[last + 1:last + 1] = ['include: "%s.lm2"' % other for other in sorted(used)]
        with open(path, "w", encoding="utf-8", newline="") as f:
            f.write(ends.join(lines))
        print("%-18s includes %s" % (path.name, " ".join(sorted(used)) or "-"))


if __name__ == "__main__":
    main(sys.argv[1])
