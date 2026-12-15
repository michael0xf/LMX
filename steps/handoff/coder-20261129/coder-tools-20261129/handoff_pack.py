# Working tool of coder: the hand-off package of the pause of 29 Nov 2026 for git, by the order of the author («положи все
# в git пожалуйста», typed in the session after the pause). It copies, byte for byte, into ONE new directory of the
# repository: the design documents of the grammar line, the preparation of the slice A4 (everything except object files
# and the scratch exports of files the repository already holds), and the copy of the working tools the hand-over names.
# The directory gets a `.gitattributes` that keeps the bytes (prints with CRLF, patches and sources whose SHA-256 is
# named in the hand-over). The README and the manifest are written apart (`handoff_manifest.py`).
#   python -I handoff_pack.py REPO               a new package (refused when the directory exists)
#   python -I handoff_pack.py REPO --restore     the copies the package lacks are put back (the author: «раз уж
#                                                 написал -- не убирай»; nothing is removed by this mode)
import os
import shutil
import sys

repo = sys.argv[1]
RESTORE = "--restore" in sys.argv[2:]
B = repo + "/build2/coder-grammar-20261127/"
A = B + "p0mix-a4/"
TOOLS = B + "coder-tools-20261129/"
OUT = repo + "/steps/handoff/coder-20261129/"
if os.path.exists(OUT) and not RESTORE:
    raise SystemExit("HANDOFF-PACK-REFUSED: the package exists: " + OUT)
# Scratch copies of files the repository holds (an export of the corpus, the two files of HEAD); not copied.
SKIP = ["probe/apply-rehearsal/tree", "probe/patch-check/make/tree", "probe/patch-check/tree", "probe/patch-check/make/base"]
SKIP_EXT = (".o", ".exe", ".obj", ".a", ".dll", ".pyc")

plan = []
designs = sorted(name for name in os.listdir(B) if name.startswith("DESIGN-") and name.endswith(".md"))
for name in designs:
    plan.append((B + name, "designs/" + name))
skipped_ext = []
for folder, dirs, files in os.walk(A):
    rel_folder = os.path.relpath(folder, A).replace(os.sep, "/")
    rel_folder = "" if rel_folder == "." else rel_folder + "/"
    dirs[:] = sorted(d for d in dirs if rel_folder + d not in SKIP)
    for name in sorted(files):
        rel = rel_folder + name
        if name.lower().endswith(SKIP_EXT):
            skipped_ext.append(rel)
            continue
        plan.append((os.path.join(folder, name), "p0mix-a4/" + rel))
for folder, dirs, files in os.walk(TOOLS):
    dirs[:] = sorted(dirs)
    rel_folder = os.path.relpath(folder, TOOLS).replace(os.sep, "/")
    rel_folder = "" if rel_folder == "." else rel_folder + "/"
    for name in sorted(files):
        plan.append((os.path.join(folder, name), "coder-tools-20261129/" + rel_folder + name))

os.makedirs(OUT, exist_ok=RESTORE)
for source, rel in plan:
    target = OUT + rel
    os.makedirs(os.path.dirname(target), exist_ok=True)
    shutil.copyfile(source, target)
with open(OUT + ".gitattributes", "wb") as handle:
    handle.write(b"# The hand-off package keeps the bytes of its files: prints with CRLF, patches and sources whose SHA-256 the\n"
                 b"# hand-over names (the same reason as `tests/parser/current/** -text`).\n* -text\n")
sections = {}
for _, rel in plan:
    sections[rel.split("/")[0]] = sections.get(rel.split("/")[0], 0) + 1
print("HANDOFF-PACK: %d files copied into steps/handoff/coder-20261129/: %s" % (len(plan), ", ".join("%s %d" % item for item in sorted(sections.items()))))
print("skipped: the scratch copies under %s; the files with the endings %s: %s" % (", ".join(SKIP), ", ".join(SKIP_EXT), ", ".join(skipped_ext)))
