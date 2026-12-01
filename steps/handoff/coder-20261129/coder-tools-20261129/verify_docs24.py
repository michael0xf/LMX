"""Independent verification of the DOCS24 merge tree against the author's intended final state.

    python verify_docs24.py W_TREE OUT_DIR

1. OUT_DIR/spec is built from git HEAD by this script alone: the packet overlay (CHANGES_2026-11-24.json) and the
   author's expression grouping patch (its single diff block, `git apply -p0` in OUT_DIR, outside the repository).
   That is "theirs".
2. Every file of W_TREE/docs/spec is compared with theirs; every difference is printed and must be explained.
3. files.tsv of the helper's package is checked against git HEAD and the tree: the rows must be exactly the
   difference between HEAD and the tree under docs/spec, provenance and tests/doc_examples.
4. The Python render copies (PACKAGE-P1/tools) must render the tree's sources to the tree's generated documents,
   and the English ones must equal theirs.
Exit 1 when an unexplained difference or a manifest inconsistency is found.
"""
import hashlib
import io
import json
import os
import re
import shutil
import subprocess
import sys
import tarfile
import tempfile
from pathlib import Path

REPO = Path("C:/Nyasha_Planet/LMX")
TZ = REPO / "build2/codex_fix250generationchain01/runs/fable-m10-call-forms-20261116-01/fable/tz-20261121"
HELPER = TZ / "edition-20261124/helper"
PACKET = REPO / "docs/tasks/24-Nov-2026"
TOOLS = TZ / "edition-20261123-4/sonnet/PACKAGE-P1/tools"
# Differences the merge makes on purpose.
EXPLAINED = {
    "docs/spec/LMX_semantics.ru.md": "our three RU fixes (the English norm prevails)",
    "docs/spec/LMX_grammar.ru.md": "the origin line of the normal-form example is the English one",
    "docs/spec/ARCHIVE_MANIFEST.json": "manifests are rebuilt on the final tree by the packet's generator",
    "docs/spec/patterns/MANIFEST.sha256": "manifests are rebuilt on the final tree by the packet's generator",
    "docs/spec/patterns/LMX_Fn_Receivers/MANIFEST.json": "manifests are rebuilt on the final tree by the packet's generator",
    "docs/spec/patterns/examples/SBCL_comparison/MANIFEST.sha256": "manifests are rebuilt on the final tree by the packet's generator",
}
ROOTS = ("docs/spec", "provenance", "tests/doc_examples")


def sha(data):
    return hashlib.sha256(data).hexdigest()


def git(*args, data=None):
    return subprocess.run(["git", "-C", str(REPO), *args], input=data, capture_output=True, check=True).stdout


def head_files():
    """{path: bytes} of every tracked file under ROOTS at HEAD."""
    out = {}
    for line in git("ls-tree", "-r", "-z", "HEAD", "--", *ROOTS).split(b"\0"):
        if not line:
            continue
        meta, path = line.split(b"\t", 1)
        out[path.decode("utf-8")] = meta.split()[2].decode()
    batch = subprocess.run(["git", "-C", str(REPO), "cat-file", "--batch"], input="\n".join(sorted(set(out.values()))).encode(),
                           capture_output=True, check=True).stdout
    blobs = {}
    rest = batch
    while rest.strip():
        head, _, rest = rest.partition(b"\n")
        object_id, kind, size = head.split()
        size = int(size)
        blobs[object_id.decode()] = rest[:size]
        rest = rest[size + 1:]
    return {path: blobs[object_id] for path, object_id in out.items()}


def folder_files(root):
    out = {}
    for folder, _, names in os.walk(root):
        for name in names:
            path = Path(folder) / name
            if path.suffix == ".pyc" or "__pycache__" in path.parts:
                continue
            out[path.relative_to(root).as_posix()] = path
    return out


def main():
    tree = Path(sys.argv[1]).resolve()
    out = Path(sys.argv[2]).resolve()
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)
    # The author's state is built outside the repository: git apply inside a repository resolves paths from its root.
    out = Path(tempfile.mkdtemp(prefix="lmx_docs24_theirs_")).resolve()
    (out / "head").mkdir(parents=True)
    head = git("rev-parse", "HEAD").decode().strip()
    print("HEAD", head[:10])
    # 1. theirs: HEAD + packet + patch.
    archive = git("archive", "HEAD", "docs/spec")
    # Extracted by Python: the MSYS tar rewrites non-ASCII names (the Cyrillic names of the XLSX previews).
    with tarfile.open(fileobj=io.BytesIO(archive)) as tar:
        tar.extractall(str(out / "head"), filter="data")
    shutil.move(str(out / "head/docs/spec"), str(out / "spec"))
    changes = json.loads((PACKET / "CHANGES_2026-11-24.json").read_text(encoding="utf-8-sig"))
    for kind in ("modified", "added"):
        for entry in changes["changes"][kind]:
            data = (PACKET / entry["path"]).read_bytes()
            assert sha(data) == entry["after"]["sha256"], entry["path"]
            target = out / entry["path"]
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(data)
    for entry in changes["changes"]["deleted"]:
        (out / entry["path"]).unlink()
    source = (PACKET / "LMX_expression_grouping_patch_2026-11-24.md").read_text(encoding="utf-8")
    patch = source.split("````diff\n", 1)[1].split("\n````", 1)[0] + "\n"
    (out / "patch.diff").write_bytes(patch.encode("utf-8"))
    run = subprocess.run(["git", "apply", "--check", "-p0", str(out / "patch.diff")], cwd=str(out), capture_output=True, text=True)
    print("author's patch --check on the packet state:", "OK" if run.returncode == 0 else "FAIL " + run.stderr[:200])
    if run.returncode:
        raise SystemExit(1)
    run = subprocess.run(["git", "apply", "-p0", str(out / "patch.diff")], cwd=str(out), capture_output=True, text=True)
    print("author's patch applied:", "OK" if run.returncode == 0 else "FAIL " + run.stderr[:200])
    names = re.findall(r"^\+\+\+ (spec/\S+)", patch, re.M)
    print("patch touches %d files: %s" % (len(names), ", ".join(Path(n).name for n in names)))
    # 2. compare.
    theirs = folder_files(out / "spec")
    ours = folder_files(tree / "docs/spec")
    only_theirs = sorted(set(theirs) - set(ours))
    only_ours = sorted(set(ours) - set(theirs))
    differ = sorted(name for name in set(theirs) & set(ours) if theirs[name].read_bytes() != ours[name].read_bytes())
    unexplained = [name for name in differ if "docs/spec/" + name not in EXPLAINED]
    print("docs/spec: theirs %d files, tree %d files | only theirs %d | only tree %d | differ %d" % (
        len(theirs), len(ours), len(only_theirs), len(only_ours), len(differ)))
    for name in differ:
        print("   DIFFER %-70s %s" % (name, EXPLAINED.get("docs/spec/" + name, "UNEXPLAINED")))
    for name in only_theirs[:20]:
        print("   only theirs:", name)
    for name in only_ours[:20]:
        print("   only tree:  ", name)
    # every manifest entry must equal the tree file
    bad_manifests = []
    manifest = json.loads((tree / "docs/spec/ARCHIVE_MANIFEST.json").read_text(encoding="utf-8-sig"))
    for entry in manifest["files"]:
        path = tree / "docs/spec" / entry["path"].replace("spec/", "", 1) if entry["path"].startswith("spec/") else tree / "docs/spec" / entry["path"]
        if not path.is_file() or sha(path.read_bytes()) != entry["sha256"]:
            bad_manifests.append(entry["path"])
    listed = 0
    for line in io.open(tree / "docs/spec/patterns/MANIFEST.sha256", encoding="utf-8"):
        if "  " not in line.strip():
            continue
        digest, rel = line.strip().split("  ", 1)
        listed += 1
        path = tree / "docs/spec/patterns" / rel.lstrip("*")
        if not path.is_file() or sha(path.read_bytes()) != digest:
            bad_manifests.append("patterns/" + rel)
    print("manifests: ARCHIVE %d entries, patterns/MANIFEST.sha256 %d lines, mismatches %d %s" % (
        len(manifest["files"]), listed, len(bad_manifests), bad_manifests[:10]))
    # 3. files.tsv against HEAD and the tree.
    head_map = head_files()
    rows = [line.split("\t") for line in io.open(HELPER / "PACKAGE-DOCS24/files.tsv", encoding="utf-8").read().splitlines() if line]
    seen = set()
    problems = []
    for action, rel, base, new in rows:
        seen.add(rel)
        old = head_map.get(rel)
        path = tree / rel
        if action == "A":
            if old is not None:
                problems.append("A but in HEAD: " + rel)
        elif old is None or sha(old) != base:
            problems.append("base is not HEAD: " + rel)
        if action == "D":
            if path.exists():
                problems.append("D but in the tree: " + rel)
        elif not path.is_file() or sha(path.read_bytes()) != new:
            problems.append("new is not the tree: " + rel)
    tree_map = {rel.replace("\\", "/"): path for rel, path in folder_files(tree).items() if rel.startswith(ROOTS)}
    for rel in sorted(set(head_map) | set(tree_map)):
        if rel in seen:
            continue
        a, b = head_map.get(rel), tree_map.get(rel)
        if (a is None) != (b is None) or (a is not None and b is not None and a != b.read_bytes()):
            problems.append("missing row: " + rel)
    print("files.tsv: %d rows (A %d, M %d, D %d), problems %d %s" % (
        len(rows), sum(r[0] == "A" for r in rows), sum(r[0] == "M" for r in rows), sum(r[0] == "D" for r in rows), len(problems), problems[:12]))
    # 4. render.
    done = subprocess.run([sys.executable, "-I", str(TOOLS / "check_render.py"), str(tree)], capture_output=True, text=True, errors="replace")
    for line in done.stdout.splitlines():
        print("   render:", line[:150])
    print("check_render (tree renders to itself, rules clean): exit %d" % done.returncode)
    shutil.copyfile(out / "spec/LMX_semantics.en.md", out / "expected-en-semantics.md")
    (out / "expected").mkdir()
    for name in ("LMX_semantics.en.md", "LMX_grammar.en.md", "LMX_semantics.ru.md", "LMX_grammar.ru.md"):
        shutil.copyfile(out / "spec" / name, out / "expected" / name)
    done = subprocess.run([sys.executable, "-I", str(TOOLS / "check_render.py"), str(tree), "--expected", str(out / "expected")],
                          capture_output=True, text=True, errors="replace")
    for line in done.stdout.splitlines():
        print("   render/expected:", line[:150])
    print("check_render against theirs (English): exit %d" % done.returncode)
    raise SystemExit(1 if (unexplained or only_theirs or only_ours or bad_manifests or problems or done.returncode) else 0)


if __name__ == "__main__":
    main()
