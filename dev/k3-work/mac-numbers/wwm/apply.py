#!/usr/bin/env python3
# wwm by the author's rule, «каждый файл как корень по своему имени, wwm это просто endpoint на сервере»: needs the include of kernel 220.
#   python3 -B apply.py LIBRARY_WWM              rewrites LIBRARY_WWM/*.lm2 in place (only code: strings and comments stay); it stops if a form it expects is not there
#   python3 -B apply.py --users LIBRARY_WWM FILE...  the same for programs outside the folder that name its roots (a root the file declares itself is its own)
# - a root Structure N of another file O: `N.x`, `N\x` -> `O.N\x`; `import: @N` -> `import: @O.N`; the file takes `include: "O.lm2"` (not for wwm, the package);
# - a root Structure of the file itself written with the dot, `N.x` -> `N\x` (the dot means a package);
# - wwm.lm2 loses its wrapper `wwm:`: what stood in it is at the root of the file.
import pathlib, re, sys

# the roots of the folder, read from its files: every capitalised Structure at the root of a file, and the file that bears it (the wrapper `wwm:` is none)
OWNER = {}
NAME = None


def owners(folder):
    global NAME
    for path in sorted(pathlib.Path(folder).glob("*.lm2")):
        for name in re.findall(r"(?m)^([A-Z][A-Za-z0-9_]*):\s*$", path.read_text(encoding="utf-8")):
            assert OWNER.setdefault(name, path.stem) == path.stem, ("two files with the root", name)
    NAME = re.compile(r'(?<![A-Za-z0-9_.\\])(@?)(' + "|".join(OWNER) + r')(?![A-Za-z0-9_])(\.|\\)?')


STRING = re.compile(r'"(?:[^"\\\n]|\\.)*"')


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


def rewrite(stem, text, declared=()):
    used = set()

    def swap(found):
        at, name, step = found.group(1), found.group(2), found.group(3) or ""
        owner = OWNER[name]
        if name in declared:
            return found.group(0)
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


def rooted(lines):
    """the post paths of wwm.lm2 begin at the root: what stood under the wrapper is under the package `wwm` there"""
    text = "\n".join(lines)
    for old, new in (("me\\MapDocumentMessage\\turn\\apply(", "me\\wwm\\MapDocumentMessage\\turn\\apply("),
                     # the path of the `answer:` of a post ends its line; the direct call `...accepted(n)` is a name and stays
                     (" MapDocumentMessage\\answer\\accepted\n", " wwm\\MapDocumentMessage\\answer\\accepted\n")):
        assert text.count(old) == 1, ("wwm.lm2: a post path", old, text.count(old))
        text = text.replace(old, new)
    return text.split("\n")


def with_includes(lines, used, name):
    if not used:
        return lines
    includes = [i for i, line in enumerate(lines) if line.startswith("include: ")]
    if includes:
        last = includes[-1] + 1
    else:
        # before the first line that is no comment and not empty
        last = next(i for i, line in enumerate(lines) if line and not line.startswith("#"))
    lines[last:last] = ['include: "%s.lm2"' % other for other in sorted(used)]
    return lines


def users(files):
    for path in map(pathlib.Path, files):
        with open(path, encoding="utf-8", newline="") as f:
            text = f.read()
        ends = "\r\n" if "\r\n" in text else "\n"
        plain = text.replace("\r\n", "\n")
        declared = {n for n in OWNER if re.search(r"(?m)^\s*" + n + r":\s*$", plain)}
        lines, used = rewrite("", plain, declared)
        lines = with_includes(lines, used, path.name)
        with open(path, "w", encoding="utf-8", newline="") as f:
            f.write(ends.join(lines))
        print("%-60s includes %s" % (path, " ".join(sorted(used)) or "-"))


def main(folder):
    folder = pathlib.Path(folder)
    for path in sorted(folder.glob("*.lm2")):
        stem = path.stem
        with open(path, encoding="utf-8", newline="") as f:
            text = f.read()
        ends = "\r\n" if "\r\n" in text else "\n"
        lines, used = rewrite(stem, text.replace("\r\n", "\n"))
        if stem == "wwm":
            lines = rooted(unwrap(lines))
        lines = with_includes(lines, used, path.name)
        with open(path, "w", encoding="utf-8", newline="") as f:
            f.write(ends.join(lines))
        print("%-18s includes %s" % (path.name, " ".join(sorted(used)) or "-"))


if __name__ == "__main__":
    if sys.argv[1] == "--users":
        owners(sys.argv[2])
        users(sys.argv[3:])
    else:
        owners(sys.argv[1])
        main(sys.argv[1])
