#!/usr/bin/env python3
"""Build and verify a local Git history candidate from a frozen mirror."""
import argparse
from functools import cache
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import tempfile

CUTOFF = 1796094000  # 2026-12-01 03:00 UTC
SIGNATURE_HEADERS = (b"gpgsig ", b"gpgsig-sha256 ", b"mergetag ")
ENV = dict(os.environ, GIT_NO_REPLACE_OBJECTS="1", GIT_NO_LAZY_FETCH="1")


def git(repo, *args, data=None):
    return subprocess.run(
        ["git", "-C", str(repo), *args], input=data, stdout=subprocess.PIPE,
        check=True, env=ENV,
    ).stdout


def object_parts(raw):
    headers, message = raw.split(b"\n\n", 1)
    return re.split(rb"\n(?! )", headers), message


def write_object(repo, kind, raw):
    return git(repo, "hash-object", "-w", "-t", kind, "--stdin", data=raw).decode().strip()


def refs(repo):
    lines = git(repo, "for-each-ref", "--format=%(refname)%09%(objectname)").splitlines()
    return dict(line.decode().split("\t") for line in lines)


def walk_graph(repo, tips):
    rows = git(
        repo, "rev-list", "--topo-order", "--reverse", "--timestamp", "--parents", "--stdin",
        data="".join(tip + "\n" for tip in tips).encode(),
    ).decode().splitlines()
    for row in rows:
        timestamp, oid, *parents = row.split()
        yield int(timestamp), oid, parents


def plan_graph(repo, tips, cutoff):
    kept = {}
    dropped = {}
    for timestamp, oid, parents in walk_graph(repo, tips):
        frontier = list(dict.fromkeys(
            ancestor for parent in parents for ancestor in dropped.get(parent, [parent])
        ))
        if cutoff is None or timestamp >= cutoff:
            kept[oid] = frontier
        else:
            dropped[oid] = frontier
    return kept, dropped


def leaves(repo, tree):
    rows = git(repo, "ls-tree", "-rz", "--full-tree", tree).split(b"\0")
    return dict((path, entry) for entry, path in
                (row.split(b"\t", 1) for row in rows if row))


def blob_of(entry):
    mode, kind, oid = entry.split()
    return oid.decode() if kind == b"blob" else None


def approved_deletions(manifest, protected):
    result = set()
    for oid, entry in manifest.items():
        if not isinstance(entry, dict):
            raise ValueError(f"Invalid inventory entry: {oid}")
        if (not re.fullmatch(r"[0-9a-f]{40}", oid)
                or not isinstance(entry.get("paths"), list) or not entry["paths"]
                or not entry.get("evidence") or not all(isinstance(p, str) for p in entry["paths"])
                or entry.get("blocked_uses")
                or not isinstance(entry.get("uses"), list)
                or any(not isinstance(use, dict) or use.get("mode") not in ("100644", "100755")
                       or use.get("path") not in entry["paths"]
                       or not isinstance(use.get("commits"), list) or not use["commits"]
                       or any(not isinstance(commit, str) or not re.fullmatch(r"[0-9a-f]{40}", commit)
                              for commit in use["commits"]) for use in entry["uses"])
                or set(entry["paths"]) != {use["path"] for use in entry["uses"]}):
            raise ValueError(f"Missing OID, paths or binary evidence: {oid}")
        if oid in protected:
            raise ValueError(f"Approved deletion includes protected main blob: {oid}")
        result.add(oid)
    return result


def identify_binary(prefix):
    signatures = {
        b"\x1f\x8b\x08": "gzip", b"PK\x03\x04": "ZIP", b"7z\xbc\xaf\x27\x1c": "7-Zip",
        b"\xfd7zXZ\x00": "XZ", b"Rar!\x1a\x07": "RAR", b"\x28\xb5\x2f\xfd": "Zstandard",
        b"SQLite format 3\x00": "SQLite", b"\x7fELF": "ELF", b"\x00asm": "WebAssembly",
        b"\x89PNG\r\n\x1a\n": "PNG", b"\xff\xd8\xff": "JPEG", b"GIF87a": "GIF",
        b"GIF89a": "GIF", b"fLaC": "FLAC", b"OggS": "Ogg", b"\x1aE\xdf\xa3": "EBML",
    }
    for magic, kind in signatures.items():
        if prefix.startswith(magic):
            return kind
    if prefix.startswith(b"RIFF") and prefix[8:12] in (b"WAVE", b"WEBP", b"AVI "):
        return prefix[8:12].decode().strip()
    if prefix[:2] == b"MZ" and len(prefix) >= 64:
        offset = int.from_bytes(prefix[60:64], "little")
        if prefix[offset:offset + 4] == b"PE\0\0":
            return "PE"
    return None


BINARY_SUFFIXES = frozenset(
    ".gz .zip .7z .xz .rar .zst .db .sqlite .sqlite3 .elf .so .exe .dll .wasm "
    ".png .jpg .jpeg .gif .flac .ogg .webm .mkv .wav .webp .avi".split()
)


def binary_contexts(repo, tree_commits, removed, manifest):
    allowed = {oid: {(use["path"], use["mode"], commit) for use in manifest[oid]["uses"]
                     for commit in use["commits"]}
               for oid in removed}
    blocked = []
    for tree, commits in tree_commits.items():
        for path, entry in leaves(repo, tree).items():
            oid = blob_of(entry)
            if oid in removed:
                name, mode = os.fsdecode(path), entry.split()[0].decode()
                unapproved = [commit for commit in commits if (name, mode, commit) not in allowed[oid]]
                if unapproved:
                    blocked.append({"oid": oid, "path": name, "mode": mode, "commits": unapproved})
    return blocked


def snapshots(repo, commits):
    rows = git(repo, "show", "-s", "--format=%H %T", "--stdin",
               data=("\n".join(commits) + "\n").encode()).decode().splitlines()
    result = {}
    for row in rows:
        commit, tree = row.split()
        result.setdefault(tree, []).append(commit)
    return result


def blob_prefixes(repo, oids):
    with subprocess.Popen(["git", "-C", str(repo), "cat-file", "--batch"],
                          stdin=subprocess.PIPE, stdout=subprocess.PIPE, env=ENV) as batch:
        for oid in oids:
            batch.stdin.write(oid.encode() + b"\n")
            batch.stdin.flush()
            object_id, kind, size = batch.stdout.readline().split()
            if object_id.decode() != oid or kind != b"blob":
                raise ValueError(f"Unexpected object while reading {oid}")
            size = int(size)
            prefix = batch.stdout.read(min(size, 4096))
            remaining = size - len(prefix)
            while remaining:
                chunk = batch.stdout.read(min(remaining, 1024 * 1024))
                if not chunk:
                    raise ValueError(f"Incomplete blob: {oid}")
                remaining -= len(chunk)
            if batch.stdout.read(1) != b"\n":
                raise ValueError(f"Incomplete batch record: {oid}")
            yield oid, size, prefix
        batch.stdin.close()
        if batch.wait():
            raise ValueError("Git object inventory failed")


def inventory(source, expected_main, expected_refs, mode):
    full_mirror(source)
    if refs(source) != expected_refs or expected_refs["refs/heads/main"] != expected_main:
        raise ValueError("Frozen source refs differ from the inventory")
    tips = [git(source, "rev-parse", oid + "^{commit}").decode().strip()
            for ref, oid in expected_refs.items() if ref.startswith(("refs/heads/", "refs/tags/"))]
    kept, _ = plan_graph(source, tips, CUTOFF if mode == "date-binary" else None)
    protected = {blob_of(entry) for entry in leaves(source, expected_main).values()}
    trees = snapshots(source, kept)
    paths = {}
    for tree, commits in sorted(trees.items()):
        for path, entry in leaves(source, tree).items():
            oid = blob_of(entry)
            if oid and oid not in protected:
                context = os.fsdecode(path), entry.split()[0].decode()
                paths.setdefault(oid, {}).setdefault(context, set()).update(commits)
    findings = {}
    for oid, size, prefix in blob_prefixes(source, sorted(paths)):
        names = paths[oid]
        evidence = identify_binary(prefix)
        if evidence:
            allowed = [(path, mode) for path, mode in sorted(names)
                       if Path(path).suffix.lower() in BINARY_SUFFIXES and mode in ("100644", "100755")]
            blocked = sorted(names.keys() - set(allowed))
            findings[oid] = {
                "paths": sorted({path for path, _ in allowed}), "evidence": evidence, "bytes": size,
                "uses": [{"path": path, "mode": mode, "commits": sorted(names[path, mode])}
                         for path, mode in allowed],
                "blocked_uses": [{"path": path, "mode": mode, "commits": sorted(names[path, mode])}
                                 for path, mode in blocked],
            }
    return findings


def tree_filter(repo, removed):
    @cache
    def filter_tree(oid):
        original = git(repo, "cat-file", "tree", oid)
        filtered = bytearray()
        cursor = 0
        while cursor < len(original):
            end = original.index(b"\0", cursor)
            entry = original[cursor:end + 1]
            child = original[end + 1:end + 21].hex()
            cursor = end + 21
            mode = entry.split(b" ", 1)[0]
            if mode == b"40000":
                child, empty = filter_tree(child)
                if empty:
                    continue
            elif mode != b"160000" and child in removed:
                continue
            filtered.extend(entry + bytes.fromhex(child))
        if filtered == original:
            return oid, False
        return write_object(repo, "tree", filtered), not filtered

    return filter_tree


def mapped_commit(repo, old, parents, filter_tree):
    original = git(repo, "cat-file", "commit", old)
    headers, message = object_parts(original)
    old_tree = headers[0].split()[1].decode()
    tree, _ = filter_tree(old_tree)
    new_headers = [b"tree " + tree.encode()]
    new_headers.extend(b"parent " + parent.encode() for parent in parents)
    new_headers.extend(header for header in headers[1:] if not header.startswith(b"parent "))
    if new_headers == headers:
        return old, old_tree, tree
    unsigned = [header for header in new_headers if not header.startswith(SIGNATURE_HEADERS)]
    raw = b"\n".join(unsigned) + b"\n\n" + message
    return write_object(repo, "commit", raw), old_tree, tree


def remap_tag(repo, old, mapping, dropped):
    kind = git(repo, "cat-file", "-t", old).strip()
    if kind == b"commit":
        if old in mapping:
            return mapping[old]
        frontier = dropped[old]
        if len(frontier) > 1:
            raise ValueError(f"Old ref tip has multiple retained frontiers: {old}")
        return mapping[frontier[0]] if frontier else None
    if kind != b"tag":
        raise ValueError(f"Tag points to unsupported object type {kind!r}: {old}")
    raw = git(repo, "cat-file", "tag", old)
    first, rest = raw.split(b"\n", 1)
    target = first.removeprefix(b"object ").decode()
    new_target = remap_tag(repo, target, mapping, dropped)
    if new_target is None:
        return None
    if new_target == target:
        return old
    headers, message = object_parts(rest)
    signature = re.search(rb"(?m)^-----BEGIN (?:PGP SIGNATURE|SSH SIGNATURE|SIGNED MESSAGE)-----", message)
    if signature:
        message = message[:signature.start()]
    content = b"object " + new_target.encode() + b"\n" + b"\n".join(headers) + b"\n\n" + message
    return write_object(repo, "tag", content)


def verify_tree(repo, old_tree, new_tree, removed):
    if old_tree == new_tree:
        return set()
    changes = git(repo, "diff-tree", "--no-commit-id", "-r", "--raw", "-z",
                  "--no-renames", "--no-abbrev", old_tree, new_tree).split(b"\0")
    found = set()
    for metadata, path in zip(changes[:-1:2], changes[1:-1:2], strict=True):
        _, _, old_oid, _, status = metadata.split()
        oid = old_oid.decode()
        if status != b"D" or oid not in removed:
            raise ValueError(f"Unexpected tree difference: {path!r} {metadata!r}")
        found.add((oid, os.fsdecode(path)))
    return found


def full_mirror(source):
    if git(source, "rev-parse", "--is-bare-repository").strip() != b"true":
        raise ValueError("Input must be a frozen, independent bare mirror")
    if git(source, "rev-parse", "--is-shallow-repository").strip() != b"false":
        raise ValueError("Input is shallow")
    if git(source, "rev-parse", "--show-object-format").strip() != b"sha1":
        raise ValueError("This implementation expects a SHA-1 object store")
    if list((source / "objects/pack").glob("*.promisor")) or (source / "objects/info/alternates").exists():
        raise ValueError("Input has promised or alternate objects")


def run(source, output, mode, manifest, expected_main, expected_refs=None):
    full_mirror(source)
    original = refs(source)
    if expected_refs is not None and original != expected_refs:
        raise ValueError("Frozen mirror refs differ from the supplied inventory")
    main = original["refs/heads/main"]
    if main != expected_main:
        raise ValueError("Frozen main differs from the supplied S")
    tracked = {ref: oid for ref, oid in original.items() if ref.startswith(("refs/heads/", "refs/tags/"))}
    tips = [git(source, "rev-parse", oid + "^{commit}").decode().strip() for oid in tracked.values()]
    cutoff = CUTOFF if mode == "date-binary" else None
    kept, dropped = plan_graph(source, tips, cutoff)
    main_tree = git(source, "rev-parse", main + "^{tree}").decode().strip()
    protected = {blob_of(entry) for entry in leaves(source, main_tree).values()}
    removed = approved_deletions(manifest, protected)
    mismatched_evidence = []
    for oid, _, prefix in blob_prefixes(source, sorted(removed)):
        actual = identify_binary(prefix)
        if actual is None or actual != manifest[oid]["evidence"]:
            mismatched_evidence.append((oid, manifest[oid]["evidence"], actual))
    if mismatched_evidence:
        raise ValueError(f"Binary evidence does not match blob content: {mismatched_evidence!r}")
    if output.exists() or source in output.parents:
        raise ValueError("Output must be a new directory outside the mirror")
    output.mkdir()
    ref_conflicts = []
    for ref, old in tracked.items():
        tip = git(source, "rev-parse", old + "^{commit}").decode().strip()
        if len(dropped.get(tip, [])) > 1:
            ref_conflicts.append({"ref": ref, "old": old, "tip": tip, "frontier": dropped[tip]})
    blocked_uses = binary_contexts(source, snapshots(source, kept), removed, manifest) if removed else []
    if ref_conflicts or blocked_uses:
        report = {"S": main, "mode": mode, "ref_conflicts": ref_conflicts, "binary_conflicts": blocked_uses}
        (output / "conflicts.json").write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
        raise ValueError("Blocked by ref frontiers or unapproved binary use. See conflicts.json")
    mapping, publication, tree_pairs = {}, {}, {}
    with tempfile.TemporaryDirectory(dir=output) as stage:
        staging = Path(stage)
        git(staging, "init", "--bare", "--initial-branch=main")
        (staging / "objects/info/alternates").write_text(
            (source / "objects").as_posix() + "\n", encoding="utf-8", newline="\n",
        )
        filter_tree = tree_filter(staging, removed)
        for old, parents in kept.items():
            new_parents = [mapping[parent] for parent in parents]
            new, old_tree, new_tree = mapped_commit(staging, old, new_parents, filter_tree)
            new_headers, new_message = object_parts(git(staging, "cat-file", "commit", new))
            old_headers, old_message = object_parts(git(source, "cat-file", "commit", old))
            prefix = (b"tree ", b"parent ", *SIGNATURE_HEADERS)
            if (new_message != old_message
                    or [h for h in new_headers if not h.startswith(prefix)]
                    != [h for h in old_headers if not h.startswith(prefix)]):
                raise ValueError(f"Commit metadata verification failed: {old}")
            mapping[old] = new
            tree_pairs[old_tree] = new_tree
            actual = git(staging, "show", "-s", "--format=%P", new).decode().split()
            if actual != new_parents:
                raise ValueError(f"Parent verification failed: {old}")
        if len(set(mapping.values())) != len(mapping):
            raise ValueError("Distinct original commits collapsed to a single Git object")
        verified_paths = set()
        for old_tree, new_tree in tree_pairs.items():
            verified_paths.update(verify_tree(staging, old_tree, new_tree, removed))
        if removed != {oid for oid, _ in verified_paths}:
            raise ValueError("Inventory contains OIDs outside the retained snapshots")
        for oid, path in verified_paths:
            if path not in manifest[oid]["paths"]:
                raise ValueError(f"Unrecorded binary alias: {oid} {path!r}")
        for ref, oid in tracked.items():
            new = remap_tag(staging, oid, mapping, dropped)
            publication[ref] = {"old": oid, "new": new}
            if new is not None:
                git(staging, "update-ref", ref, new)
        new_main = publication["refs/heads/main"]["new"]
        if new_main is None or git(staging, "rev-parse", new_main + "^{tree}").decode().strip() != main_tree:
            raise ValueError("Candidate main tree differs from S")
        full = output / "candidate.git"
        git(output, "clone", "--no-local", "--mirror", str(staging), str(full))
    full_mirror(full)
    git(full, "fsck", "--full")
    if refs(full) != {ref: row["new"] for ref, row in publication.items() if row["new"]}:
        raise ValueError("Candidate ref mismatch")
    if cutoff is not None and any(time < cutoff for time, _, _ in walk_graph(full, refs(full).values())):
        raise ValueError("Candidate has a commit before the cutoff")
    reachable = set(git(full, "rev-list", "--objects", "--all", "--no-object-names").decode().splitlines())
    if not set(mapping.values()) <= reachable:
        raise ValueError("Candidate refs do not reach every retained commit")
    if removed & reachable or not protected - {None} <= reachable:
        raise ValueError("Candidate binary reachability check failed")
    if refs(source) != original:
        raise ValueError("Source refs moved during the run")
    report = {
        "S": main, "N": new_main, "main_tree": main_tree, "mode": mode, "cutoff": cutoff,
        "git_version": git(source, "--version").decode().strip(),
        "tool_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "source_pack_bytes": sum(p.stat().st_size for p in source.glob("objects/pack/*.pack")),
        "refs": publication, "read_only_refs": {k: v for k, v in original.items() if k not in tracked},
        "commits": mapping, "dropped_frontiers": dropped, "approved_removals": manifest,
        "checks": {"tree_pairs": len(tree_pairs), "commits": len(mapping), "fsck": 0},
        "pack_bytes": sum(p.stat().st_size for p in full.glob("objects/pack/*.pack")),
        "git_bytes": sum(p.stat().st_size for p in full.rglob("*") if p.is_file()),
    }
    (output / "report.json").write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--mode", choices=["date-binary", "binary-only"], required=True)
    operation = parser.add_mutually_exclusive_group(required=True)
    operation.add_argument("--approved", type=Path)
    operation.add_argument("--inventory", action="store_true")
    parser.add_argument("--main", required=True)
    parser.add_argument("--refs", type=Path, required=True)
    args = parser.parse_args()
    source, output = args.source.resolve(), args.output.resolve()
    expected_refs = json.loads(args.refs.read_text())
    if args.inventory:
        if source in output.parents:
            raise ValueError("Write the inventory outside the mirror")
        candidates = inventory(source, args.main, expected_refs, args.mode)
        with output.open("x") as result:
            json.dump(candidates, result, indent=2, sort_keys=True)
            result.write("\n")
    else:
        run(source, output, args.mode, json.loads(args.approved.read_text()), args.main, expected_refs)


if __name__ == "__main__":
    main()
