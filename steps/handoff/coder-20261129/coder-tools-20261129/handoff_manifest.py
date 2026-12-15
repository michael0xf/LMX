# Working tool of coder: the package steps/handoff/coder-20261129/ is finished for git: (1) its copy of the tools is made
# equal to the copy under build2 (the tools written for the package itself included); (2) every file of the package that
# has a source under build2 is compared with it byte for byte; (3) `files.sha256` is written (the hash and the path of
# every file of the package, except the list itself); (4) the list of the paths to stage is written for
# `git add --pathspec-from-file` (the hand-over and every file of the package by its exact path).
#   python -I handoff_manifest.py REPO OUT_PATHS_FILE
import hashlib
import os
import sys

repo, paths_file = sys.argv[1:3]
B = repo + "/build2/coder-grammar-20261127/"
A = B + "p0mix-a4/"
PACK = repo + "/steps/handoff/coder-20261129/"


def digest(path):
    with open(path, "rb") as handle:
        return hashlib.file_digest(handle, "sha256").hexdigest()


def source_of(rel):
    first, _, rest = rel.partition("/")
    if first == "designs":
        return B + rest
    if first == "p0mix-a4":
        return A + rest
    if first == "coder-tools-20261129":
        return B + rel
    return None


# (1) the tools of the package = the copy under build2
tools_copy = B + "coder-tools-20261129/"
synced = 0
for name in sorted(os.listdir(tools_copy)):
    full = tools_copy + name
    if not os.path.isfile(full):
        continue
    target = PACK + "coder-tools-20261129/" + name
    if not os.path.exists(target) or digest(target) != digest(full):
        with open(full, "rb") as a, open(target, "wb") as b:
            b.write(a.read())
        synced += 1
extra = sorted(set(os.listdir(PACK + "coder-tools-20261129")) - set(os.listdir(tools_copy)))
if extra:
    raise SystemExit("HANDOFF-MANIFEST-REFUSED: files of the package that the copy under build2 does not hold: %r" % extra)
print("tools of the package: %d files; copied anew or refreshed: %d" % (len(os.listdir(PACK + "coder-tools-20261129")), synced))

# (2) the files of the package against their sources
rows = []
compared = 0
problems = []
for folder, dirs, files in os.walk(PACK):
    dirs[:] = sorted(dirs)
    for name in sorted(files):
        full = os.path.join(folder, name)
        rel = os.path.relpath(full, PACK).replace(os.sep, "/")
        if rel == "files.sha256":
            continue
        rows.append((digest(full), rel, os.path.getsize(full)))
        origin = source_of(rel)
        if origin:
            compared += 1
            if not os.path.exists(origin) or digest(origin) != rows[-1][0]:
                problems.append(rel)
if problems:
    raise SystemExit("HANDOFF-MANIFEST-REFUSED: the package differs from its sources: %r" % problems)
rows.sort(key=lambda row: row[1])
with open(PACK + "files.sha256", "w", encoding="utf-8", newline="\n") as handle:
    for sha, rel, _ in rows:
        handle.write("%s  %s\n" % (sha, rel))
sections = {}
for _, rel, size in rows:
    part = sections.setdefault(rel.split("/")[0], [0, 0])
    part[0] += 1
    part[1] += size
print("HANDOFF-MANIFEST: files %d (%d compared with their sources under build2, equal) | bytes %d | largest %d" % (
    len(rows), compared, sum(size for _, _, size in rows), max(size for _, _, size in rows)))
for name in sorted(sections):
    print("  %-24s files %4d  bytes %8d" % (name, sections[name][0], sections[name][1]))
staging = ["from_coder.md"] + ["steps/handoff/coder-20261129/" + rel for _, rel, _ in rows] + ["steps/handoff/coder-20261129/files.sha256"]
with open(paths_file, "w", encoding="utf-8", newline="\n") as handle:
    handle.write("\n".join(staging) + "\n")
print("paths to stage: %d (written to %s)" % (len(staging), paths_file.replace(os.sep, "/")[-50:]))
