"""Acceptance checks of the s1 drafts (SONNET-HAIKU-TESTMIG-20261129-30), read-only.

For each draft (batches/s1/<base path>) against its base source (git show 2b3f59f0a:<base path>):
  F  formals first: in every area of a converted function the first declared names equal the base formal names, in order;
  D  declaration before use: a local declared in a body is not used in the body lines above its declaration;
  C  calls: the number of calls of each former fn in the draft (`area\\name(`) equals the base number of `name(` calls;
     no unqualified call of a converted name remains (outside comments);
  O  old forms left: `fn:`, `sub:`, `sendMessage`, `receiveMessage`, old `@: name Type` declarations outside areas.
Usage: python -I -B accept_s1.py
"""
import re
import subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = Path("C:/Nyasha_Planet/LMX")
DRAFTS = HERE.parent / "batches" / "s2"
BASE = "2b3f59f0a"
HEADER = re.compile(r"^(\s*)(?:fn|sub):\s*([A-Za-z_]\w*)\s*\((.*?)\)\s*(.*?)\s*$")
AREA = re.compile(r"^(\s*)@: ([A-Za-z_]\w*)_case \($")
DECL = re.compile(r"^\s*(?:@[\w.]*|[A-Za-z_][\w.]*)(?:@{1,2})?:\s*([A-Za-z_]\w*)\b")
OLD_DECL = re.compile(r"^\s*@: ([A-Za-z_]\w*) ([A-Za-z_][\w.]*)")


def base_text(rel):
    return subprocess.run(["git", "-C", str(REPO), "show", f"{BASE}:{rel}"], capture_output=True, check=True).stdout.decode("utf-8")


def formal_names(base):
    names = {}
    for line in base.split("\n"):
        m = HEADER.match(line)
        if not m:
            continue
        args = m.group(3)
        out = []
        for part in re.split(r";(?![^()]*\))", args):
            part = part.strip()
            if not part:
                continue
            old = re.match(r"^@:\s*([A-Za-z_]\w*)\s", part)
            if old:
                out.append(old.group(1))
            else:
                mm = re.search(r"([A-Za-z_]\w*)\s*\)*\s*$", part)
                out.append(mm.group(1) if mm else part)
        names.setdefault(m.group(2), []).append(out)
    return names


def code_lines(text):
    return [l for l in text.split("\n") if not l.lstrip().startswith("#")]


def check(rel):
    draft = (DRAFTS / rel).read_text(encoding="utf-8")
    base = base_text(rel)
    problems = []
    lines = draft.split("\n")
    fnames = formal_names(base)
    # F: formals first, per area, in base order of the headers with that name
    seen = {}
    for i, line in enumerate(lines):
        m = AREA.match(line)
        if not m:
            continue
        indent, area = m.group(1), m.group(2)
        body_name = None
        declared = []
        for j in range(i + 1, len(lines)):
            l2 = lines[j]
            ind = len(l2) - len(l2.lstrip(" "))
            if l2.strip() and ind <= len(indent):
                break
            if l2.strip() and ind == len(indent) + 4:
                if l2.strip().startswith("return:"):
                    continue
                if l2.strip().endswith(":") and not DECL.match(l2):
                    body_name = l2.strip()[:-1]
                    break
                d = DECL.match(l2)
                if d:
                    declared.append(d.group(1))
        if body_name is None:
            continue
        k = seen.get(body_name, 0)
        seen[body_name] = k + 1
        heads = fnames.get(body_name, [])
        if k < len(heads):
            want = heads[k]
            if declared[: len(want)] != want:
                problems.append(f"F: area {area}: first declared {declared[:len(want)]} != formals {want}")
        elif heads:
            problems.append(f"F: area {area}: no base header #{k + 1} for {body_name}")
    # D: inside the child body of an area, a local declared at line k is not used on the lines above k
    keywords = {"if", "while", "return", "throw", "end", "send", "include", "define", "predef", "else", "os", "win", "default"}
    for i, line in enumerate(lines):
        m = AREA.match(line)
        if not m:
            continue
        indent = len(m.group(1))
        # the child body starts at the line `NAME:` at indent + 4 and ends at `end: NAME` at indent + 4
        start = None
        for j in range(i + 1, len(lines)):
            l2 = lines[j]
            ind = len(l2) - len(l2.lstrip(" "))
            if l2.strip() and ind <= indent:
                break
            if start is None and l2.strip() and ind == indent + 4 and l2.strip().endswith(":") and not l2.strip().startswith("return:"):
                start = j
                body_name = l2.strip()[:-1]
                continue
            if start is not None and l2.strip() == "end: " + body_name:
                end = j
                break
        else:
            continue
        if start is None:
            continue
        for k in range(start + 1, end):
            lk = lines[k]
            if lk.strip() == "" or lk.lstrip().startswith("#"):
                continue
            d = DECL.match(lk)
            if not d or d.group(1) in keywords:
                continue
            head = re.match(r"^\s*([A-Za-z_@][\w.@]*?)(?:@{1,2})?:", lk)
            if not head or head.group(1) in keywords:
                continue
            name = d.group(1)
            for j in range(start + 1, k):
                if lines[j].lstrip().startswith("#"):
                    continue
                if re.search(r"(?<![\w.])" + re.escape(name) + r"(?![\w])", lines[j]):
                    problems.append(f"D: local {name} used at line {j + 1} before its declaration at line {k + 1}")
                    break
    # C: calls per former fn
    for name in fnames:
        base_calls = sum(len(re.findall(r"(?<![\w.\\])" + re.escape(name) + r"\(", l)) for l in code_lines(base)
                         if not HEADER.match(l))
        draft_calls = sum(len(re.findall(r"\b" + re.escape(name) + r"_case\\" + re.escape(name) + r"\(", l)) for l in code_lines(draft))
        short_calls = sum(len(re.findall(r"(?<![\w.\\])" + re.escape(name) + r"\(", l)) for l in code_lines(draft)
                          if not AREA.match(l) and not HEADER.match(l))
        if base_calls != draft_calls:
            problems.append(f"C: {name}: base calls {base_calls} != area calls {draft_calls}")
        if short_calls:
            problems.append(f"C: {name}: {short_calls} unqualified call(s) left")
    # O: old forms
    for i, line in enumerate(lines, 1):
        if line.lstrip().startswith("#"):
            continue
        if re.search(r"^\s*(fn|sub):", line) or "sendMessage" in line or "receiveMessage" in line:
            problems.append(f"O: old head at line {i}: {line.strip()[:60]}")
        if OLD_DECL.match(line) and not AREA.match(line):
            problems.append(f"O: old declaration at line {i}: {line.strip()[:60]}")
    return problems


def main():
    rels = sorted(str(p.relative_to(DRAFTS)).replace("\\", "/") for p in DRAFTS.rglob("*.lm2"))
    bad = 0
    for rel in rels:
        p = check(rel)
        bad += len(p)
        print(f"{'OK ' if not p else 'BAD'} {rel}")
        for x in p:
            print("      " + x)
    print("drafts", len(rels), "problems", bad)


if __name__ == "__main__":
    main()
