"""Test a Full payload against a pinned published kit without altering its release."""
from hashlib import sha256
from pathlib import Path
import argparse
import shutil
import subprocess
import tempfile
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED
from stage import stage
from verify import require, verify


def candidate(original, sums, build, output, target):
    digest = sha256(original.read_bytes()).hexdigest()
    require(digest + '  ' + original.name in sums.read_text().splitlines(), 'Wrong base kit')
    output.mkdir(parents=True, exist_ok=True)
    dest = output / original.name
    with tempfile.TemporaryDirectory(dir=output) as temp, ZipFile(original) as base:
        # Older macOS releases put the kit contents directly at the ZIP
        # root, whereas Linux kits generally have one enclosing LMX folder.
        roots = [prefix for prefix in ('', 'LMX/') if prefix + 'LMX-Tool/lmx' in base.namelist()]
        require(len(roots) == 1, 'Expected one Full kit root')
        prefix = roots[0]
        kit = Path(temp) / prefix
        for path in ['LMX-Tool/lmx', 'LMX-Tool/lmx.build', 'LMX-Tool/lmx.lmx', 'LMX-Tool/lmx.c',
                     'core/tools/lmx_dev/target_row.sh']:
            base.extract(prefix + path, temp)
        (kit / 'LMX-Tool/lmx').chmod(0o755)
        stage(build, kit, target)
        with ZipFile(dest, 'x') as archive:
            for entry in base.infolist():
                if entry.filename.startswith(prefix + 'abi/full/'):
                    continue
                archive.writestr(entry, base.read(entry), compresslevel=6)
            for path in sorted((kit / 'abi/full').rglob('*')):
                if path.is_file():
                    info = ZipInfo(path.relative_to(temp).as_posix(), (2000, 1, 1, 0, 0, 0))
                    info.external_attr = (0o100755 if path.stat().st_mode & 0o111 else 0o100644) << 16
                    archive.writestr(info, path.read_bytes(), ZIP_DEFLATED, compresslevel=6)
        verify(dest)
        shutil.rmtree(kit / 'abi/full')
        with ZipFile(dest) as archive:
            require(archive.testzip() is None, 'Damaged archive')
            for name in archive.namelist():
                if name.startswith(prefix + 'abi/full/'):
                    archive.extract(name, temp)
        subprocess.run(['bash', kit / 'abi/full/check/check.sh'], check=True)
    (output / 'SHA256SUMS').write_text(sha256(dest.read_bytes()).hexdigest() + '  ' + dest.name + '\n')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ('original', 'sums', 'build', 'output'):
        parser.add_argument(key, type=Path)
    parser.add_argument('target')
    args = parser.parse_args()
    candidate(args.original, args.sums, args.build.resolve(), args.output.resolve(), args.target)
