"""Inventory of the frozen s5 stage at a git commit, from git objects only (stage 0, section 1 of design/stage-0/PLAN.md).

usage: python -I -B freeze_inventory.py [REV]

The stage is composed the way dev/leaf_writer/opus/l1/start_pf_s5.sh composes it at REV: the base tree is
dev/leaf_writer/opus/l1/tree1c (its inputs.sha256 is the manifest), and the overlays follow in the recipe's order and
are laid by the rules of dev/leaf_writer/opus/l1/overlay_tree.py: a later layer replaces an earlier one, and a file
outside the manifest must be declared in NEW-FILES.txt of its layer.

A manifest row that no git layer holds is a base-stage file of the recipe (build2/opus-s3/stage-s3-01 or the seed).
Here each such row is resolved in git: selfbuild/<path> when its content has the manifest digest, otherwise a tracked
seed/ copy <...>/<path> with the digest. A row with neither source is reported as base stage only.

Writes FREEZE-FILES.tsv next to this script and prints the report used by FREEZE.md.
"""
import hashlib
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
DEFAULT_REV = "493f3d277d22856e71fe75d72bf60b0f5d85f751"
BASE = "dev/leaf_writer/opus/l1/tree1c"
LEDGER = "lmx-dev/redesign/haiku/MODULE-LEDGER.md"
RECIPE = "dev/leaf_writer/opus/l1/start_pf_s5.sh"
EXECUTORS = ("sonnet", "helper", "haiku")
FROZEN_PATHS = ["selfbuild", "l1src", "l2src", "lm1"]
OVERLAY_PATHS = (
    [BASE] + ["dev/leaf_writer/%s/l1_3" % e for e in EXECUTORS]
    + ["dev/pointer_forms/%s" % e for e in EXECUTORS]
    + ["dev/pointer_forms/%s/s5" % e for e in EXECUTORS]
)


def git(args):
    done = subprocess.run(["git", "-C", ROOT] + args, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if done.returncode != 0:
        raise SystemExit("git %s: %s" % (" ".join(args), done.stderr.decode("utf-8", "replace").strip()))
    return done.stdout


def ls_tree(rev, prefix):
    """Blob paths under prefix at rev, mapped to their git blob ids."""
    files = {}
    for record in git(["ls-tree", "-r", "-z", rev, "--", prefix]).split(b"\0"):
        if not record:
            continue
        meta, path = record.split(b"\t", 1)
        _mode, kind, sha = meta.decode("utf-8").split()
        if kind == "blob":
            files[path.decode("utf-8")] = sha
    return files


def read_blobs(shas):
    unique = sorted(set(shas))
    blobs = {}
    if not unique:
        return blobs
    done = subprocess.run(["git", "-C", ROOT, "cat-file", "--batch"], input=("\n".join(unique) + "\n").encode("utf-8"),
                          stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if done.returncode != 0:
        raise SystemExit("git cat-file failed")
    out = done.stdout
    pos = 0
    for sha in unique:
        end = out.index(b"\n", pos)
        _sha, kind, size = out[pos:end].decode("utf-8").split()
        if kind != "blob":
            raise SystemExit("object %s is %s" % (sha, kind))
        size = int(size)
        blobs[sha] = out[end + 1:end + 1 + size]
        pos = end + 1 + size + 1
    return blobs


def digest(data):
    return hashlib.sha256(data).hexdigest()


def parse_manifest(data):
    rows = {}
    for line in data.decode("utf-8").split("\n"):
        if line.strip():
            value, rel = line.split("  ", 1)
            rows[rel] = value
    return rows


def layer_specs():
    specs = []
    for name in EXECUTORS:
        specs.append(("l1_3/" + name, "dev/leaf_writer/%s/l1_3" % name, None))
    for name in EXECUTORS:
        # the recipe archives only dev/pointer_forms/<e>/src and /tools into its overlay tree
        specs.append(("pf/" + name, "dev/pointer_forms/%s" % name, ("src/", "tools/")))
    for name in EXECUTORS:
        specs.append(("s5/" + name, "dev/pointer_forms/%s/s5" % name, None))
    return specs


def main():
    rev = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_REV
    print("REV", rev)

    base_files = {path[len(BASE) + 1:]: sha for path, sha in ls_tree(rev, BASE).items()}
    manifest_sha = base_files["inputs.sha256"]
    layers = []
    for name, folder, only in layer_specs():
        files = {}
        for path, sha in ls_tree(rev, folder).items():
            rel = path[len(folder) + 1:]
            if only is None or rel.startswith(only):
                files[rel] = sha
        if files:
            layers.append((name, files))

    blob_shas = list(base_files.values()) + [sha for _n, files in layers for sha in files.values()]
    selfbuild_tree = {path[len("selfbuild/"):]: sha for path, sha in ls_tree(rev, "selfbuild").items()}
    seed_tree = ls_tree(rev, "seed")
    blob_shas += list(selfbuild_tree.values()) + list(seed_tree.values())
    blobs = read_blobs(blob_shas)
    manifest = parse_manifest(blobs[manifest_sha])

    # compose the way overlay_tree.py does
    final = {rel: ("tree1c", sha) for rel, sha in base_files.items()}
    new_files, conflicts = [], []
    for name, files in layers:
        declared = set()
        if "NEW-FILES.txt" in files:
            for line in blobs[files["NEW-FILES.txt"]].decode("utf-8").splitlines():
                row = line.split("#", 1)[0].strip()
                if row:
                    if row not in files:
                        raise SystemExit("NEW-FILES.txt names a file the layer does not hold: %s (%s)" % (row, name))
                    declared.add(row)
        for rel in sorted(files):
            if "/" not in rel:
                continue
            if rel not in manifest:
                if rel not in declared:
                    raise SystemExit("not in inputs.sha256: %s (from %s)" % (rel, name))
                if rel not in new_files:
                    new_files.append(rel)
            if rel in final:
                conflicts.append((rel, final[rel][0], name))
            final[rel] = (name, files[rel])

    missing = sorted(rel for rel in manifest if rel not in final)
    git_held = len(manifest) - len(missing)

    # resolve the manifest rows that no layer holds
    resolved = {}
    by_name = {}
    for path, sha in seed_tree.items():
        by_name.setdefault(os.path.basename(path), []).append((path, sha))
    unresolved = []
    for rel in missing:
        want = manifest[rel]
        if rel in selfbuild_tree and digest(blobs[selfbuild_tree[rel]]) == want:
            resolved[rel] = ("selfbuild/" + rel, selfbuild_tree[rel])
            continue
        hit = None
        for path, sha in by_name.get(os.path.basename(rel), []):
            if path.endswith("/" + rel) and digest(blobs[sha]) == want:
                hit = (path, sha)
                break
        if hit:
            resolved[rel] = hit
        else:
            unresolved.append(rel)

    # the module comparison, over the directories the ledger names
    ledger_dirs, ledger = set(), set()
    for line in open(os.path.join(ROOT, LEDGER), encoding="utf-8").read().split("\n"):
        if not line.startswith("| `"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) >= 2 and cells[0].startswith("`"):
            ledger.add("%s/%s" % (cells[1], cells[0].strip("`")))
            ledger_dirs.add(cells[1])
    stage = set()
    for rel in list(final) + missing:
        directory, _sep, name = rel.rpartition("/")
        if name.endswith(".lm2") and directory in ledger_dirs:
            stage.add("%s/%s" % (directory, name))

    # the TSV listing
    rows = []
    for rel in sorted(set(final) | set(missing)):
        if rel in final:
            origin, sha = final[rel]
            source = "new file of " + origin if rel in new_files else origin
            rows.append((rel, source, digest(blobs[sha]), ""))
        elif rel in resolved:
            path, _sha = resolved[rel]
            if path.startswith("selfbuild/"):
                rows.append((rel, "selfbuild", manifest[rel], path))
            else:
                rows.append((rel, "seed copy", manifest[rel], path))
        else:
            rows.append((rel, "base stage only", manifest[rel], "no git source"))
    tsv_path = os.path.join(HERE, "FREEZE-FILES.tsv")
    with open(tsv_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write("path\tsource\tsha256\tdetail\n")
        for rel, source, value, detail in rows:
            handle.write("%s\t%s\t%s\t%s\n" % (rel, source, value, detail))

    counts = {}
    for _rel, source, _value, _detail in rows:
        counts[source] = counts.get(source, 0) + 1
    print("== frozen stage by source:", sorted(counts.items()))
    print("== base tree", BASE, "files:", len(base_files), "| manifest rows:", len(manifest))
    for name, files in layers:
        print("== layer %-10s files: %d" % (name, len(files)))
    print("== new files declared and entered in the manifest:", len(new_files), new_files)
    kinds = {}
    for rel, first, second in conflicts:
        kind = "base->overlay" if first == "tree1c" else "overlay->overlay"
        kinds[kind] = kinds.get(kind, 0) + 1
    print("== path conflicts (a later layer replaces an earlier one):", len(conflicts), kinds)
    pairs = {}
    for _rel, first, second in conflicts:
        pairs[(first, second)] = pairs.get((first, second), 0) + 1
    for (first, second), count in sorted(pairs.items(), key=lambda kv: -kv[1]):
        print("     %3d  %s -> %s" % (count, first, second))
    print("== frozen stage files:", len(rows), "= git composition", len(final), "+ manifest rows not in git", len(missing))
    print("== manifest rows held by git:", git_held, "| resolved from selfbuild:",
          sum(1 for rel in missing if rel in resolved and resolved[rel][0].startswith("selfbuild/")),
          "| resolved from seed copies:", sum(1 for rel in missing if rel in resolved and resolved[rel][0].startswith("seed/")),
          "| base stage only:", len(unresolved))
    for rel in unresolved:
        print("     base stage only:", rel)
    non_manifest = sorted(rel for rel in final if rel not in manifest and rel not in new_files)
    print("== git files outside the manifest and not new:", len(non_manifest), non_manifest)
    print("== modules (%s, *.lm2): stage %d | ledger %d | in both %d" % (
        ", ".join(sorted(ledger_dirs)), len(stage), len(ledger), len(stage & ledger)))
    print("== ledger modules not in the stage:", len(ledger - stage))
    for key in sorted(ledger - stage):
        print("     ledger only:", key)
    print("== stage modules not in the ledger:", len(stage - ledger))
    for key in sorted(stage - ledger):
        print("     stage only:", key)
    print("== freeze record at HEAD (commits after REV)")
    head_count = git(["rev-list", "--count", "HEAD"]).decode().strip()
    print("   HEAD commits:", head_count)
    for path in FROZEN_PATHS:
        count = git(["rev-list", "--count", "%s..HEAD" % rev, "--", path]).decode().strip()
        print("   %-28s %s" % (path, count))
    for path in OVERLAY_PATHS + [RECIPE]:
        count = git(["rev-list", "--count", "%s..HEAD" % rev, "--", path]).decode().strip()
        print("   %-28s %s" % (path, count))


if __name__ == "__main__":
    sys.exit(main())
