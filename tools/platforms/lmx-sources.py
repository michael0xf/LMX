"""Export the active LMX kernel, library and application sources at HEAD, including sparse paths."""
import argparse
from pathlib import Path
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[2]
# Select the kernel, libraries, language interfaces and shipping applications
# by source tree. A test declaration is part of the file and stays intact.
ROOTS = (
    "src/kernel", "src/tool", "lmx-dev/kernel-3/kernel",
    "lmx-dev/kernel-3/recipe.lm2", "lmx-dev/kernel-3/tool-program.lm2",
    "lmx-dev/libraries", "docs/core_catalog/bindings", "docs/core_catalog/bridge",
    "docs/core_catalog/signature_adapters", "docs/core_catalog/signatures",
    "docs/core_catalog/types", "include_languages/src",
    "docs/com.mtk.map/lmx_commander", "docs/com.mtk.map/http",
    "docs/com.mtk.map/src", "docs/com.mtk.map/rights", "docs/com.mtk.map/world",
    "docs/runtime_server/native", "docs/runtime_server/src",
    "tools/astra_mcp/native", "dev/k3-work/astra-web/x86",
)
SUFFIXES = (".l1", ".lm1", ".lm2", ".lm2part", ".lm3", ".lmx")


def is_source(name):
    path = Path(name.lower())
    if path.suffix not in SUFFIXES:
        return False
    if name.startswith(("src/kernel/", "src/tool/", "lmx-dev/kernel-3/kernel/")):
        return True
    if name.startswith("lmx-dev/libraries/check/"):
        return True
    if set(path.parts[:-1]) & {"tests", "fixtures", "drafts", "old", "snapshots"}:
        return False
    return (not path.name.endswith(".help.lm2")
            and not name.startswith("docs/core_catalog/bindings/source/")
            and path.name != "_help_index.lmx")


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


def sources():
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
