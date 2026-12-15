# Working tool of coder: the package steps/handoff/coder-20261129/ is reduced to documents and sources (the author: «Я
# просил просто положить в git документы и исходники»). Under p0mix-a4/ stay: the hand-over, the dry copy, the patch
# with its base (not the stale patch), the prepared cases. Under the tools stay only the sources (.py, .sh, .c) and the
# texts of witnesses (.md). The README and the manifest go. Only the copies of the package are removed.
#   python -I handoff_trim.py REPO
import os
import shutil
import sys

repo = sys.argv[1]
P = repo + "/steps/handoff/coder-20261129/"
removed = 0
for rel in ("README.md", "files.sha256", "p0mix-a4/patch/a4-dry.stale-0159.patch"):
    if os.path.exists(P + rel):
        os.remove(P + rel)
        removed += 1
for name in sorted(os.listdir(P + "p0mix-a4")):
    if name not in ("HANDOVER-A4.md", "dry", "patch", "prepared"):
        full = P + "p0mix-a4/" + name
        if os.path.isdir(full):
            removed += sum(len(files) for _, _, files in os.walk(full))
            shutil.rmtree(full)
        else:
            os.remove(full)
            removed += 1
tools = P + "coder-tools-20261129/"
for name in sorted(os.listdir(tools)):
    if not name.lower().endswith((".py", ".sh", ".c", ".md")):
        os.remove(tools + name)
        removed += 1
sections = {}
for folder, _, files in os.walk(P):
    for name in files:
        rel = os.path.relpath(os.path.join(folder, name), P).replace(os.sep, "/")
        key = "/".join(rel.split("/")[:2]) if rel.startswith("p0mix-a4/") else rel.split("/")[0]
        sections[key] = sections.get(key, 0) + 1
print("HANDOFF-TRIM: removed %d copies; the package now holds %d files: %s" % (
    removed, sum(sections.values()), ", ".join("%s %d" % item for item in sorted(sections.items()))))
