# Prepare a small private tree for k2_l2_check_any.py with ONE variant of a frontend module: the tree's tools/build.lm2
# is copied once, the module file is copied from the working tree and optionally transformed by a named rule.
#   python -I bisect_tree.py TEMP_TREE REPO MODULE RULE
# Rules: plain (copy only), casts (cast the char array arguments of lm_compiler_member_pointer), noname N (replace
# the helper calls of functions from the N-th on by a constant), keep N (keep only the first N calls of the helper,
# the others become constant 0).
import io
import os
import re
import shutil
import sys

temp, repo, module, rule = sys.argv[1:5]
os.makedirs(os.path.join(temp, "tools"), exist_ok=True)
os.makedirs(os.path.join(temp, "src", "l2src"), exist_ok=True)
shutil.copyfile(os.path.join(repo, "selfbuild", "tools", "build.lm2"), os.path.join(temp, "tools", "build.lm2"))
text = io.open(os.path.join(repo, "selfbuild", "src", "l2src", module + ".lm2"), encoding="utf-8", newline="").read()
CALL = re.compile(r"lm_compiler_member_pointer\(")
if rule == "casts":
    text = text.replace('lm_compiler_member_pointer("LmxWalkPlace", child_model_name, -1, ind)',
                        'lm_compiler_member_pointer("LmxWalkPlace", (cast: (const: char@) child_model_name), -1, ind)')
    text = text.replace('lm_compiler_member_pointer("LmxWalkPlace", name, -1, ind)',
                        'lm_compiler_member_pointer("LmxWalkPlace", (cast: (const: char@) name), -1, ind)')
elif rule.startswith("keep "):
    keep = int(rule.split()[1])
    count = [0]

    def repl(m):
        count[0] += 1
        return m.group(0) if count[0] <= keep else "0 /*"
    # every call after the kept ones is replaced by a constant: the call text up to its closing parenthesis is removed
    out = []
    pos = 0
    index = 0
    for m in CALL.finditer(text):
        if m.start() < pos:
            continue
        index += 1
        depth = 0
        i = m.end() - 1
        while True:
            ch = text[i]
            if ch == "(":
                depth += 1
            elif ch == ")":
                depth -= 1
                if depth == 0:
                    break
            i += 1
        if index > keep:
            out.append(text[pos:m.start()])
            out.append("0")
        else:
            out.append(text[pos:i + 1])
        pos = i + 1
    out.append(text[pos:])
    text = "".join(out)
    print("helper calls found:", index, "| kept:", min(keep, index))
io.open(os.path.join(temp, "src", "l2src", module + ".lm2"), "w", encoding="utf-8", newline="").write(text)
print("variant", rule, "written")
