"""Compare the author's documentation packet (a delta of his spec tree) with the repository documents.

    python packet_analyze.py PACKET_DIR REPORT.tsv [--commit REV]

PACKET_DIR holds CHANGES_<date>.json and spec/. Every path spec/X of the packet is read as docs/spec/X of the
repository (the generated semantics book and grammar are reported apart). For each added / modified / deleted path
the HEAD blob is hashed as it is and with CRLF line ends, and the path is classified:
    SAME_BEFORE   ours equals the packet's before  -> the packet's file can be taken as it is
    SAME_AFTER    ours already equals the packet's after
    MERGE         ours differs from before and after -> a three-way merge (ours changed after the baseline)
    OURS_MISSING  the repository has no such file at the commit
    ONLY_BEFORE / ONLY_AFTER: the entry carries one hash only (added / deleted)
The packet manifest (spec/ARCHIVE_MANIFEST.json, the full state after the overlay) is compared with every tracked
file of docs/spec: files the manifest does not know (OURS_ONLY) and manifest files the repository lacks (THEIRS_ONLY).
"""
import hashlib
import io
import json
import subprocess
import sys
from pathlib import Path

REPO = Path("C:/Nyasha_Planet/LMX")


def git(*args):
    return subprocess.run(["git", "-C", str(REPO), *args], capture_output=True, check=True).stdout


def sha(data):
    return hashlib.sha256(data).hexdigest()


def crlf(data):
    return data.replace(b"\r\n", b"\n").replace(b"\n", b"\r\n")


def head_blobs(commit):
    """{repo path: bytes} of every tracked file under docs/spec at commit."""
    out = git("ls-tree", "-r", "-z", commit, "--", "docs/spec")
    blobs = {}
    for record in out.split(b"\0"):
        if not record:
            continue
        meta, path = record.split(b"\t", 1)
        mode, kind, object_id = meta.split()
        blobs[path.decode("utf-8")] = (kind.decode(), object_id.decode())
    kinds = {value[1] for value in blobs.values()}
    batch = subprocess.run(["git", "-C", str(REPO), "cat-file", "--batch"], input="\n".join(sorted(kinds)).encode(),
                           capture_output=True, check=True).stdout
    data = {}
    rest = batch
    while rest:
        line, _, rest = rest.partition(b"\n")
        if not line.strip():
            break
        object_id, kind, size = line.split()
        size = int(size)
        data[object_id.decode()] = rest[:size]
        rest = rest[size + 1:]
    return {path: data[value[1]] for path, value in blobs.items()}


def manifest(packet):
    text = (packet / "spec" / "ARCHIVE_MANIFEST.json").read_text(encoding="utf-8-sig")
    doc = json.loads(text)
    found = {}

    def walk(node, trail=""):
        if isinstance(node, dict):
            if ("sha256" in node or "hash" in node or "content_sha256" in node) and isinstance(node.get("path"), str):
                found[node["path"].replace("\\", "/")] = node.get("sha256") or node.get("hash") or node.get("content_sha256")
            else:
                for key, value in node.items():
                    walk(value, trail + "/" + str(key))
        elif isinstance(node, list):
            for value in node:
                walk(value, trail)

    walk(doc)
    if not found:
        return doc, None
    return doc, found


def main():
    packet = Path(sys.argv[1])
    report = Path(sys.argv[2])
    commit = sys.argv[sys.argv.index("--commit") + 1] if "--commit" in sys.argv else "HEAD"
    change_name = next(packet.glob("CHANGES_*.json"))
    changes = json.loads(change_name.read_text(encoding="utf-8-sig"))
    ours = head_blobs(commit)
    rows = []
    for kind in ("modified", "added", "deleted"):
        for entry in changes["changes"][kind]:
            spec = entry["path"]
            rel = "docs/" + spec
            before = (entry.get("before") or {}).get("sha256")
            after = (entry.get("after") or {}).get("sha256")
            blob = ours.get(rel)
            if blob is None:
                state = "OURS_MISSING"
            else:
                plain, windows = sha(blob), sha(crlf(blob))
                equals = lambda digest: bool(digest) and digest in (plain, windows)
                if kind == "modified":
                    state = "SAME_BEFORE" if equals(before) else "SAME_AFTER" if equals(after) else "MERGE"
                elif kind == "added":
                    state = "SAME_AFTER" if equals(after) else "ADDED_OVER_OURS"
                else:
                    state = "SAME_BEFORE" if equals(before) else "DELETE_OVER_OURS"
            rows.append((kind, state, spec, "yes" if blob is None else "", before or "-", after or "-",
                         sha(blob) if blob is not None else "-"))
    with io.open(report, "w", encoding="utf-8", newline="\n") as handle:
        handle.write("change\tstate\tpacket path\tmissing in repo\tbefore\tafter\tours(HEAD, LF)\n")
        for row in rows:
            handle.write("\t".join(row) + "\n")
    counts = {}
    for kind, state, *_ in rows:
        counts[(kind, state)] = counts.get((kind, state), 0) + 1
    print("commit", commit, "| tracked docs/spec files", len(ours), "| packet changes", len(rows))
    for key in sorted(counts):
        print("   %-9s %-17s %d" % (key[0], key[1], counts[key]))
    document, listed = manifest(packet)
    if listed is None:
        print("manifest: no flat path/sha list found; top keys:", list(document)[:10] if isinstance(document, dict) else type(document))
        return
    theirs = {path.replace("spec/", "docs/spec/", 1) if path.startswith("spec/") else "docs/spec/" + path: digest
              for path, digest in listed.items()}
    same = changed = 0
    for path, blob in ours.items():
        digest = theirs.get(path)
        if digest is None:
            continue
        if digest in (sha(blob), sha(crlf(blob))):
            same += 1
        else:
            changed += 1
    ours_only = sorted(set(ours) - set(theirs))
    theirs_only = sorted(set(theirs) - set(ours))
    print("manifest entries %d | equal to HEAD %d | differ from HEAD %d | ours only %d | theirs only %d" % (
        len(theirs), same, changed, len(ours_only), len(theirs_only)))
    for path in ours_only[:60]:
        print("   OURS_ONLY  ", path)
    for path in theirs_only[:60]:
        print("   THEIRS_ONLY", path)


if __name__ == "__main__":
    main()
