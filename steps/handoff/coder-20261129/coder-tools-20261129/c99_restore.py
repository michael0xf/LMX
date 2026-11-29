"""Restore the bytes of the author's C99 bundle (the decision of Sol of 2026-11-25, SOL-ASTRA-C99-VENDOR-BYTES-20261125-01).

    python -I c99_restore.py audit    OUT_DIR          every line of the author's SHA256SUMS against the blob at HEAD;
                                                     the source of every missing or other one in the source archives
    python -I c99_restore.py apply    OUT_DIR          the proven bytes into the working tree: the CRLF ones back to
                                                     CRLF, the missing and the other one from the archives; the
                                                     index is not touched; the five .cmd are not touched
    python -I c99_restore.py index    OUT_DIR          after the attribute line: git add of the restored files, the
                                                     missing ones forced, the executable ones with the bit
    python -I c99_restore.py verify   OUT_DIR          every line against the blobs of the index; the five .cmd as a
                                                     checkout
    python -I c99_restore.py checkout COMMIT OUT_DIR   a clean checkout of the bundle paths of COMMIT into OUT_DIR/co,
                                                     then the same verification of the files on disk

The archives are read as data: a member is taken by its bytes and only when its SHA-256 is the author's line.
Nothing is extracted by a library's extract call and nothing is executed.
"""
import hashlib
import io
import json
import os
import subprocess
import sys
import tarfile
import zipfile
from pathlib import Path

REPO = "C:/Nyasha_Planet/LMX"
BUNDLE = "third_party/lmx_c99_bundle"
CMD = {"vendor/civetweb/build.cmd", "vendor/civetweb/mingw.cmd", "vendor/civetweb/test/windows.cgi.cmd",
       "vendor/civetweb/test/windows_fail.cgi.cmd", "vendor/civetweb/test/windows_fail_silent.cgi.cmd"}
TARS = (".tar", ".tgz", ".tar.gz", ".tar.bz2", ".tar.xz")


def sha(data):
    return hashlib.sha256(data).hexdigest()


def crlf(data):
    return data.replace(b"\r\n", b"\n").replace(b"\n", b"\r\n")


def git(*args, stdin=None):
    done = subprocess.run(["git", "-C", REPO] + list(args), input=stdin, capture_output=True)
    if done.returncode != 0:
        raise SystemExit("git %s failed: %s" % (" ".join(args[:3]), done.stderr.decode("utf-8", "replace")[:400]))
    return done.stdout


def long_path(path):
    """A path over MAX_PATH as Python reads it on Windows."""
    absolute = os.path.abspath(path)
    return absolute if absolute.startswith("\\\\?\\") else "\\\\?\\" + absolute


def read_file(path):
    with open(long_path(path), "rb") as handle:
        return handle.read()


def write_file(path, data):
    parent = os.path.dirname(path)
    if parent and not os.path.isdir(long_path(parent)):
        os.makedirs(long_path(parent))
    with open(long_path(path), "wb") as handle:
        handle.write(data)


def author_sums():
    rows = {}
    for line in git("show", "HEAD:" + BUNDLE + "/SHA256SUMS").decode("utf-8").split("\n"):
        line = line.rstrip("\r")
        if not line.strip() or line.startswith("#"):
            continue
        digest, path = line.split("  ", 1)
        rows[path.strip().lstrip("*")] = digest.lower()
    return rows


def tracked():
    """path relative to the bundle -> (mode, blob id) of every file of the bundle at HEAD."""
    rows = {}
    prefix = BUNDLE + "/"
    for record in git("ls-tree", "-r", "-z", "HEAD", "--", BUNDLE).split(b"\0"):
        if not record:
            continue
        meta, path = record.split(b"\t", 1)
        mode, kind, blob = meta.decode().split(" ")
        name = path.decode("utf-8")
        rows[name[len(prefix):] if name.startswith(prefix) else name] = (mode, blob)
    return rows


class Blobs:
    """Blobs by a request of `git cat-file --batch`, one request read to its end before the next is written."""

    def __init__(self):
        self.process = subprocess.Popen(["git", "-C", REPO, "cat-file", "--batch"], stdin=subprocess.PIPE, stdout=subprocess.PIPE)

    def get(self, request):
        self.process.stdin.write((request + "\n").encode("utf-8"))
        self.process.stdin.flush()
        header = self.process.stdout.readline().decode()
        parts = header.split()
        if len(parts) < 3 or parts[1] == "missing":
            return None
        data = self.process.stdout.read(int(parts[2]))
        self.process.stdout.read(1)
        return data

    def close(self):
        self.process.stdin.close()
        self.process.wait()


def archive_members(root):
    """(archive, member, mode, bytes) of every file member of every archive and loose file under root."""
    for path in sorted(Path(root).rglob("*")):
        if not path.is_file():
            continue
        name = path.name.lower()
        if name.endswith(".zip"):
            with zipfile.ZipFile(str(path)) as archive:
                for member in archive.infolist():
                    if not member.is_dir():
                        yield str(path), member.filename, (member.external_attr >> 16) & 0o7777, archive.read(member)
        elif name.endswith(TARS):
            with tarfile.open(str(path)) as archive:
                for member in archive.getmembers():
                    if member.isfile():
                        handle = archive.extractfile(member)
                        yield str(path), member.name, member.mode, handle.read() if handle else b""
        elif path.parent.name == "loose":
            yield str(path), path.name, 0o644, path.read_bytes()


def audit(out):
    want = author_sums()
    tree = tracked()
    blobs = Blobs()
    rows = {}
    for path, digest in sorted(want.items()):
        if path in tree:
            data = blobs.get(tree[path][1])
            if data is None:
                rows[path] = [digest, "no blob", "", ""]
            elif sha(data) == digest:
                rows[path] = [digest, "exact", "", ""]
            elif sha(crlf(data)) == digest:
                rows[path] = [digest, "crlf_checkout" if path in CMD else "crlf_restore", "", ""]
            else:
                rows[path] = [digest, "other", "", ""]
        else:
            rows[path] = [digest, "missing", "", ""]
    blobs.close()
    tracked_not_in_sums = sorted(set(tree) - set(want))
    # the sources of the missing and other ones: by the author's digest alone
    by_digest = dict((rows[path][0], path) for path in rows if rows[path][1] in ("missing", "other"))
    opened = {}
    for archive, member, mode, data in archive_members(REPO + "/" + BUNDLE + "/source_archives"):
        digest = sha(data)
        if digest in by_digest and by_digest[digest] not in opened:
            opened[by_digest[digest]] = (archive.replace("\\", "/"), member, mode)
    for path, where in opened.items():
        rows[path][2] = "%s::%s" % (where[0].replace(REPO + "/", ""), where[1])
        rows[path][3] = oct(where[2])
    not_opened = [path for path in rows if rows[path][1] in ("missing", "other") and path not in opened]
    out.mkdir(parents=True, exist_ok=True)
    with io.open(out / "audit.tsv", "w", encoding="utf-8", newline="\n") as handle:
        handle.write("path\tauthor\tclass\tsource\tmode\n")
        for path in sorted(rows):
            handle.write("\t".join([path] + rows[path]) + "\n")
    counts = {}
    for path in rows:
        counts[rows[path][1]] = counts.get(rows[path][1], 0) + 1
    print("lines of the author's SHA256SUMS: %d; tracked under the bundle: %d; tracked and not in the sums: %s" % (
        len(want), len(tree), tracked_not_in_sums))
    print("classes: %s" % json.dumps(counts, sort_keys=True))
    print("found in the archives: %d; not found: %s" % (len(opened), not_opened))
    print("executables among the found: %d" % len([p for p in opened if opened[p][2] & 0o111]))
    return rows


def load(out):
    rows = {}
    for line in io.open(out / "audit.tsv", encoding="utf-8").read().splitlines()[1:]:
        path, digest, cls, source, mode = line.split("\t")
        rows[path] = (digest, cls, source, mode)
    return rows


def member_bytes(source):
    archive, member = source.split("::", 1)
    name = archive.lower()
    full = REPO + "/" + archive
    if name.endswith(".zip"):
        with zipfile.ZipFile(full) as handle:
            return handle.read(member)
    with tarfile.open(full) as handle:
        return handle.extractfile(member).read()


def paths_of(rows, classes):
    return sorted(path for path in rows if rows[path][1] in classes)


def apply(out):
    status = git("status", "--porcelain", "-z", "--", BUNDLE)
    if status:
        raise SystemExit("the working tree of the bundle is not clean: %d entries" % status.count(b"\0"))
    rows = load(out)
    tree = tracked()
    blobs = Blobs()
    written = {"crlf_restore": 0, "from the archives": 0}
    for path in sorted(rows):
        digest, cls, source, mode = rows[path]
        if cls == "crlf_restore":
            data = crlf(blobs.get(tree[path][1]))
        elif cls in ("missing", "other") and source:
            data = member_bytes(source)
        else:
            continue
        if sha(data) != digest:
            blobs.close()
            raise SystemExit("the bytes are not the author's: " + path)
        write_file("%s/%s/%s" % (REPO, BUNDLE, path), data)
        written["crlf_restore" if cls == "crlf_restore" else "from the archives"] += 1
    blobs.close()
    print("written into the working tree: %s; the index is not touched" % json.dumps(written))


def index(out):
    rows = load(out)
    back = paths_of(rows, ("crlf_restore",))
    new = paths_of(rows, ("missing", "other"))
    new = [path for path in new if rows[path][2]]
    executable = [path for path in new if int(rows[path][3], 8) & 0o111]
    prefix = BUNDLE + "/"
    (out / "add-back.txt").write_bytes("".join(prefix + path + "\n" for path in back).encode("utf-8"))
    (out / "add-new.txt").write_bytes("".join(prefix + path + "\n" for path in new).encode("utf-8"))
    (out / "add-exec.txt").write_bytes("".join(prefix + path + "\n" for path in executable).encode("utf-8"))
    git("add", "--pathspec-from-file=" + str(out / "add-back.txt"))
    git("add", "-f", "--pathspec-from-file=" + str(out / "add-new.txt"))
    git("update-index", "--chmod=+x", "--stdin", stdin=(out / "add-exec.txt").read_bytes())
    staged = git("diff", "--cached", "--name-only", "-z").decode("utf-8").split("\0")
    print("git add: %d back to CRLF, %d from the archives (%d of them executable); staged under the bundle: %d" % (
        len(back), len(new), len(executable), len([p for p in staged if p.startswith(prefix)])))


def verify_blob(want_digest, data, path):
    if data is None:
        return "no blob"
    if sha(data) == want_digest:
        return ""
    if path in CMD and sha(crlf(data)) == want_digest and b"\r" not in data:
        return ""
    return "other bytes"


def verify(out):
    rows = load(out)
    blobs = Blobs()
    bad = []
    checkout = 0
    for path in sorted(rows):
        verdict = verify_blob(rows[path][0], blobs.get(":" + BUNDLE + "/" + path), path)
        if verdict:
            bad.append("%s: %s" % (path, verdict))
        elif path in CMD:
            checkout += 1
    blobs.close()
    print("lines %d; equal to the author's bytes in the index: %d; of them as a checkout (i/lf, w/crlf): %d; bad: %d %s" % (
        len(rows), len(rows) - len(bad), checkout, len(bad), bad[:12]))
    with io.open(out / "verify-index.txt", "w", encoding="utf-8", newline="\n") as handle:
        handle.write("lines %d, bad %d\n" % (len(rows), len(bad)) + "\n".join(bad) + "\n")
    return not bad


def checkout(commit, out):
    rows = load(out)
    folder = out / ("co-" + commit[:9])
    if folder.exists():
        raise SystemExit("the checkout folder exists: " + str(folder))
    folder.mkdir(parents=True)
    listing = "".join(BUNDLE + "/" + path + "\n" for path in sorted(rows)).encode("utf-8")
    environment = dict(os.environ, GIT_INDEX_FILE=str(folder / "index"))
    for args in (["-c", "core.longpaths=true", "read-tree", commit], ["-c", "core.longpaths=true", "checkout-index", "-f",
                                                                      "--prefix=" + folder.as_posix() + "/", "--stdin"]):
        done = subprocess.run(["git", "-C", REPO] + args, input=listing if "--stdin" in args else None,
                              capture_output=True, env=environment)
        if done.returncode != 0:
            raise SystemExit("git %s failed: %s" % (args[2], done.stderr.decode("utf-8", "replace")[:600]))
    bad = []
    on_crlf = 0
    for path in sorted(rows):
        target = folder / BUNDLE / path
        if not target.is_file():
            bad.append("%s: not checked out" % path)
            continue
        data = read_file(str(target))
        digest = rows[path][0]
        if sha(data) == digest:
            on_crlf += path in CMD
        else:
            bad.append("%s: other bytes" % path)
    print("clean checkout %s: lines %d, files equal to the author's bytes on disk: %d (the .cmd among them: %d), bad: %d %s" % (
        commit[:9], len(rows), len(rows) - len(bad), on_crlf, len(bad), bad[:12]))
    with io.open(out / ("verify-checkout-" + commit[:9] + ".txt"), "w", encoding="utf-8", newline="\n") as handle:
        handle.write("commit %s\nlines %d, bad %d\n" % (commit, len(rows), len(bad)) + "\n".join(bad) + "\n")
    return not bad


def main():
    command = sys.argv[1]
    out = Path(sys.argv[2])
    if command == "audit":
        audit(out)
    elif command == "apply":
        apply(out)
    elif command == "index":
        index(out)
    elif command == "verify":
        raise SystemExit(0 if verify(out) else 1)
    elif command == "checkout":
        raise SystemExit(0 if checkout(sys.argv[2], Path(sys.argv[3])) else 1)
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    main()
