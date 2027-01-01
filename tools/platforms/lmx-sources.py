"""Export the active LMX kernel, library and application sources at HEAD, including sparse paths."""
import argparse
from pathlib import Path
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[2]
# Ship src intact. The remaining inputs are active LMX
# modules for the shipped applications, independent of the kernel build.
KERNEL = ("src",)
LIBRARIES = ("api", "catalogue", "check", "crypto", "db", "door", "install",
             "math", "mcp", "number", "process", "service", "toy", "wwm")
ROOTS = KERNEL + tuple("lmx-dev/libraries/" + lib for lib in LIBRARIES) + (
    "docs/com.mtk.map/lmx_commander", "docs/com.mtk.map/http/app",
    "docs/com.mtk.map/http/shared", "docs/com.mtk.map/http/network",
    "docs/com.mtk.map/http/address.lm2", "docs/com.mtk.map/rights",
    "docs/com.mtk.map/src/native/pages.lm2",
    *("docs/com.mtk.map/src/" + module + ".lmx" for module in
      ("contracts", "collections", "storage", "cursor", "concurrency")),
    "docs/runtime_server/native", "docs/runtime_server/src/text_api.lmx",
)
SUFFIXES = (".l1", ".lm1", ".lm2", ".lm2part", ".lm3", ".lmx")


def is_source(name):
    if name.startswith("src/"):
        return True
    if not any(name == root or name.startswith(root + "/") for root in ROOTS):
        return False
    path = Path(name.lower())
    if path.suffix not in SUFFIXES or path.name.endswith(".help.lm2"):
        return False
    if name.startswith("lmx-dev/libraries/check/"):
        return name in ("lmx-dev/libraries/check/check.lm2", "lmx-dev/libraries/check/pty/files.lm2")
    if name == "lmx-dev/libraries/install/modules.lmx":
        return False
    return not set(path.parts[:-1]) & {"tests", "fixtures", "drafts", "old", "snapshots", "examples"}


def verify_src(archive, prefix=""):
    """Check the entire src tree, including tests, after packaging."""
    if (ROOT / ".git").exists():
        files = subprocess.check_output(["git", "ls-files", "-z", "--", "src"], cwd=ROOT)
        expected = set(filter(None, files.decode().split("\0")))
    else:
        expected = {p.relative_to(ROOT).as_posix() for p in (ROOT / "src").rglob("*") if p.is_file()}
    actual = [name[len(prefix):] for name in archive.namelist()
              if name.startswith(prefix) and not name.endswith("/")]
    if any(name.startswith(("lmx-dev/kernel-3/", "docs/core_catalog/", "dev/")) for name in actual):
        raise ValueError("Development files in the release")
    packed = [name for name in actual if name.startswith("src/")]
    if not expected or len(packed) != len(expected) or set(packed) != expected:
        raise ValueError(f"Unexpected src contents: {set(packed) ^ expected}")
    for name in packed:
        if archive.read(prefix + name) != (ROOT / name).read_bytes():
            raise ValueError(f"Changed source in package: {name}")
    print(len(packed), "src files checked")


def starter():
    """LMX units read by install/build.sh (compact-sdk) and compact/tool.sh."""
    lib = ROOT / "lmx-dev/libraries"
    for folder in ("crypto", "install", "install/compact", "process"):
        for path in sorted((lib / folder).glob("*.lm2")):
            yield path.relative_to(ROOT).as_posix()
    for path in ("api/table.lm2", "check/check.lm2", "check/pty/files.lm2",
                 "install/modules.v2.lmx"):
        yield (lib / path).relative_to(ROOT).as_posix()


def tracked():
    """Yield repository-relative paths and blob IDs in Git order."""
    if not (ROOT / ".git").exists():
        raise ValueError("tracked() requires a repository")
    tree = subprocess.check_output(['git', 'ls-tree', '-rz', 'HEAD', '--', *ROOTS], cwd=ROOT)
    for row in tree.decode().split('\0'):
        if not row:
            continue
        meta, name = row.split('\t', 1)
        if not is_source(name):
            continue
        mode, kind, oid = meta.split()
        if mode not in ('100644', '100755') or kind != 'blob':
            raise ValueError(f'Expected a regular source file: {name}')
        yield name, oid


def prefetch(files):
    # A sparse Actions checkout may lack most source blobs. Fetch only those
    # objects in batches instead of making one network request per file.
    available = subprocess.check_output(
        ['git', 'cat-file', '--batch-all-objects', '--unordered', '--batch-check=%(objectname)'],
        cwd=ROOT).decode().splitlines()
    missing = sorted({oid for _, oid in files}.difference(available))
    for start in range(0, len(missing), 1000):
        subprocess.run(['git', '-c', 'fetch.negotiationAlgorithm=noop', 'fetch', '--quiet',
                        '--no-tags', '--no-write-fetch-head', '--no-recurse-submodules',
                        '--filter=blob:none', '--stdin', 'origin'], cwd=ROOT, check=True,
                       input=''.join(oid + '\n' for oid in missing[start:start + 1000]).encode())


GUI = Path("docs/com.mtk.map/lmx_commander/native/gui")
MATH = (GUI / "math_examples.lm2").as_posix()


def archive_sources():
    # The local Android builder stages a clean git archive without an index.
    for name in ROOTS:
        root = ROOT / name
        for path in sorted(root.rglob("*") if root.is_dir() else [root]):
            rel = path.relative_to(ROOT).as_posix()
            if path.is_file() and is_source(rel):
                if path.is_symlink():
                    raise ValueError(f"Unexpected symlink: {rel}")
                yield rel, path.read_bytes()


def git_sources():
    """Yield (path, bytes) directly from Git, without line-ending conversion."""
    files = list(tracked())
    if not files:
        raise ValueError('No LMX sources at HEAD')
    prefetch(files)
    with subprocess.Popen(['git', 'cat-file', '--batch'], cwd=ROOT,
                          stdin=subprocess.PIPE, stdout=subprocess.PIPE) as git:
        for name, oid in files:
            git.stdin.write(oid.encode() + b'\n')
            git.stdin.flush()
            header = git.stdout.readline().split()
            if len(header) != 3 or header[:2] != [oid.encode(), b'blob']:
                raise ValueError(f'Missing source blob for {name}')
            data = git.stdout.read(int(header[2]))
            if git.stdout.read(1) != b'\n':
                raise ValueError(f'Incomplete source blob for {name}')
            yield name, data
        git.stdin.close()
        if git.wait():
            raise RuntimeError('git cat-file failed')


def sources():
    yield from git_sources() if (ROOT / ".git").exists() else archive_sources()
    # math.lm2 imports a generated LMX module. Use the application's
    # normal generator and keep only that module next to its caller.
    with tempfile.TemporaryDirectory() as work:
        src = Path(work) / "native/gui"
        src.mkdir(parents=True)
        subprocess.run(["sh", ROOT / GUI / "math_prebuild.sh", src], check=True)
        yield MATH, (src / "math_examples.lm2").read_bytes()


def export(dest):
    """Write to a new or empty directory, preserving the repository layout."""
    dest = Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    if any(dest.iterdir()):
        raise ValueError(f'Expected an empty source directory: {dest}')
    count = size = 0
    for name, data in sources():
        path = dest / name
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open('xb') as output:
            output.write(data)
        count += 1
        size += len(data)
    print(f'Exported {count} LMX sources, {size} bytes to {dest}')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('dest', type=Path)
    export(parser.parse_args().dest)
