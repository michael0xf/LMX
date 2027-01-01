"""Install a proven native Full payload in the tree used by release-kits.py."""
from hashlib import sha256
from verify import check_inventory, require
import argparse
import json
import os
from pathlib import Path
import platform
import shutil
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
COLLECTION = ROOT / 'third_party/lmx_c99_compact'


def notices(dest):
    files = {'LICENSE.integration', 'LICENSES.ru.md', 'SOURCES.json'}
    for component in json.loads((COLLECTION / 'SOURCES.json').read_text())['components']:
        for name in component['licenses_notices']:
            path = COLLECTION / name
            if path.is_dir():
                files.update(str(f.relative_to(COLLECTION)) for f in path.rglob('*') if f.is_file())
            else:
                files.add(name)
    for name in sorted(files):
        src = COLLECTION / name
        require(src.resolve(strict=True).is_relative_to(COLLECTION), name)
        (dest / name).parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(src, dest / name)


def stage(build, kit, target):
    arch = {'aarch64': 'arm64'}.get(platform.machine(), platform.machine())
    host = ('macos' if sys.platform == 'darwin' else 'linux') + '-' + arch
    require(target == host and sys.platform in ('darwin', 'linux'), 'Use a native Full builder for ' + target)
    native = build / 'native'
    name = 'liblmx_full.' + ('dylib' if sys.platform == 'darwin' else 'so')
    tool = kit / 'LMX-Tool/lmx'
    src = native / 'package' / name
    # Re-run the audit on these exact bytes, ignoring any stale JSON from CI.
    subprocess.run([sys.executable, '-B', HERE / 'audit.py', '--binary', 'native/' + name,
                    '--map', 'native/LINK.map', '--inputs', 'native/inputs.txt',
                    '--required-exports', HERE / 'required-exports.txt', '--expect-archives', '198',
                    '--after', src, '--output', 'native/report.json'], cwd=build, check=True)
    report = json.loads((native / 'report.json').read_text())
    check_inventory(report)
    report.update(target=target, binary=name, sha256=sha256(src.read_bytes()).hexdigest())
    for row in report['libraries']:
        row['path'] = Path(row['path']).name
    dest = kit / 'abi/full'
    dest.parent.mkdir(parents=True, exist_ok=True)
    require(not dest.exists(), 'Refusing to merge two Full images')
    with tempfile.TemporaryDirectory(dir=dest.parent) as tmp:
        payload = Path(tmp) / 'full'
        payload.mkdir()
        shutil.copy2(src, payload / name)
        # Classify private names before stripping. Verify the actual installed library too.
        scan = native / 'adapters'
        subprocess.run([sys.executable, '-B', HERE / 'adapters/check.py', native / name,
                        scan, '--tool', tool, '--sample', payload / 'check'], check=True)
        subprocess.run(['bash', payload / 'check/check.sh', tool, payload / name,
                        kit / 'core/tools/lmx_dev/target_row.sh'], check=True)
        for filename in ('coverage.json', 'adapters.tsv', 'review.tsv'):
            shutil.copyfile(scan / filename, payload / filename)
        smoke = json.loads((scan / 'run.json').read_text())
        require(smoke['status'] == 'passed', 'L2 adapter test failed')
        report['client'] = dict(smoke, sha256=report['sha256'])
        (payload / 'inventory.json').write_text(json.dumps(report, indent=2)+'\n')
        bindings = payload / 'bindings'
        bindings.mkdir()
        for source in sorted((ROOT / 'docs/core_catalog/bindings').glob('*.lm2')):
            if not source.name.endswith('.help.lm2'):
                shutil.copyfile(source, bindings / source.name)
        require((bindings / 'archive.lm2').is_file(), 'Missing catalogue bindings')
        # The public Mbed TLS context layout depends on these options. Ship
        # the same configuration as the library and its in-tree consumers.
        headers = payload / 'include'
        shutil.copytree(COLLECTION / 'vendor/mbedtls/include', headers)
        for sub in ('everest', 'p256-m'):
            extra = COLLECTION / 'vendor/mbedtls/3rdparty' / sub / 'include'
            if extra.is_dir():
                shutil.copytree(extra, headers, dirs_exist_ok=True)
        config = (COLLECTION / 'include/lmx_mbedtls_user_config.h').read_text()
        (headers / 'lmx_full_mbedtls.h').write_text(
            '#define MBEDTLS_ECDH_VARIANT_EVEREST_ENABLED\n'
            '#define MBEDTLS_PSA_P256M_DRIVER_ENABLED\n' + config)
        notices(payload / 'notices')
        shutil.copyfile(HERE / 'adapters/README.md', payload / 'README.md')
        os.rename(payload, dest)
    print('Full', target, name, report['sha256'], flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('build', type=Path)
    parser.add_argument('kit', type=Path)
    parser.add_argument('target')
    args = parser.parse_args()
    stage(args.build.resolve(strict=True), args.kit.resolve(strict=True), args.target)
