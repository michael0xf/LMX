"""Scan the four places for DATA bare-@ fields with a written value (mac-finder, 27 Dec 2026)."""
import os, re, sys
ROOT = "/Users/mtk0xf/nyahska_planet/git/LMX"
OUT = os.path.join(ROOT, "dev/k3-work/mac-finder/bare-field-steps")
EXCL_NAMES = {"LMX_Receivers.lmx"}
PLACES = [
  ("1-acceptance", ["lmx-dev/kernel-3/tests", "lmx-dev/kernel-3/programs"], "lm"),
  ("2-libraries", ["docs/spec/patterns"], "lm"),
  ("3-kernel", ["lmx-dev/kernel-3/kernel", "tools/astra_mcp/native", "docs/com.mtk.map/lmx_commander/native"], "lm"),
  ("4-book-examples", ["html"], "md"),
]
LM_EXT = (".lm1", ".lm2", ".lm3", ".lmx")

def files_for(place_dirs, kind):
    out = []
    for d in place_dirs:
        base = os.path.join(ROOT, d)
        if kind == "md":
            for n in sorted(os.listdir(base)):
                if n.endswith(".en.md"):
                    out.append(os.path.join(base, n))
            continue
        for dp, dn, fn in os.walk(base):
            for n in fn:
                if n.endswith(LM_EXT) and n not in EXCL_NAMES:
                    out.append(os.path.join(dp, n))
    return sorted(out)

def load(path, kind):
    lines = open(path, encoding="utf-8", errors="replace").read().split("\n")
    if kind != "md":
        return lines, [True] * len(lines)
    inside, flags = False, []
    for ln in lines:
        if ln.lstrip().startswith("```"):
            inside = not inside
            flags.append(False)
        else:
            flags.append(inside)
    return lines, flags

def indent(s):
    return len(s) - len(s.lstrip(" "))

def is_method(lines, flags, a):
    """A group is a method when one of its direct children is a return: line."""
    k = a + 1
    while k < len(lines) and (not lines[k].strip() or not flags[k] or lines[k].lstrip().startswith("#")):
        k += 1
    if k >= len(lines) or not flags[k]:
        return False
    ci = indent(lines[k])
    if ci <= indent(lines[a]):
        return False
    j = k
    while j < len(lines):
        s = lines[j]
        if s.strip() and not s.lstrip().startswith("#"):
            d = indent(s)
            if d < ci:
                break
            if d == ci and s.lstrip().startswith("return:"):
                return True
        j += 1
    return False

def in_code(lines, flags, i):
    cur = indent(lines[i])
    j = i - 1
    while j >= 0 and cur > 0:
        s = lines[j]
        if flags[j] and s.strip() and not s.lstrip().startswith("#"):
            d = indent(s)
            if d < cur:
                if s.strip().startswith("code:") or is_method(lines, flags, j):
                    return True
                cur = d
        j -= 1
    return False

DECL = re.compile(r"^(\s*)([A-Za-z_]\w*)\s*:@(?=\s)\s*(.*\S)\s*$")

def value_cat(v):
    if re.match(r"^\(?\s*copy\s*\(\s*@", v):
        return "copy(@X)"
    if re.match(r"^\(?\s*merge\s*\(\s*@", v):
        return "merge(@...)"
    if re.match(r"^@\s*\(", v):
        return "@(path)"
    if re.match(r"^@[A-Za-z_]", v):
        return "@Name" + ("[...]" if "[" in v else "")
    return None

def main():
    decls = []
    for place, dirs, kind in PLACES:
        for path in files_for(dirs, kind):
            lines, flags = load(path, kind)
            for i, ln in enumerate(lines):
                if not flags[i]:
                    continue
                m = DECL.match(ln)
                if not m:
                    continue
                cat = value_cat(m.group(3))
                if cat is None:
                    continue
                if in_code(lines, flags, i):
                    continue
                decls.append(dict(place=place, path=path, line=i + 1, name=m.group(2), cat=cat, text=ln.strip()))
    return decls

