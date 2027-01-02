"""Extract the ARM64 Android SDK system libraries and APEXes without mounts."""
from pathlib import Path
import os
import shutil
from struct import unpack_from
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile


def sdk_image():
    if os.environ.get('ANDROID_SYSTEM_IMG'):
        return Path(os.environ['ANDROID_SYSTEM_IMG']).resolve(strict=True)
    sdk = Path(os.environ['ANDROID_HOME'])
    manager = sdk / 'cmdline-tools/latest/bin/sdkmanager'
    requested = os.environ.get('ANDROID_ARM64_IMAGE')
    if not requested:
        # API 30 is the minimum supported by the Full archives. Prefer
        # plain AOSP, with Google APIs as the alternative SDK image.
        listing = subprocess.check_output([manager, '--list'], text=True)
        packages = {line.partition('|')[0].strip() for line in listing.splitlines()}
        for api in (30, 31, 32, 33, 34):
            for flavor in ('default', 'google_apis'):
                name = f'system-images;android-{api};{flavor};arm64-v8a'
                if name in packages:
                    requested = name
                    break
            if requested:
                break
        if not requested:
            raise SystemExit('No Android SDK ARM64 image for API 30 through 34')
    print('Android ARM64 SDK image', requested, flush=True)
    image = sdk.joinpath(*requested.split(';'), 'system.img')
    if not image.exists():
        subprocess.run([manager, requested], check=True)
    return image.resolve(strict=True)


def gpt_offset(source, size):
    # API 30 arm64-v8a r02 starts with a complete GPT disk. Its logical
    # partition sectors are relative to super, not the start of the disk.
    source.seek(512)
    header = source.read(92)
    if header[:8] != b'EFI PART':
        return 0
    lba, count, stride = unpack_from('<QII', header, 72)
    if count > 4096 or not 128 <= stride <= 4096 or 512*lba + count*stride > size:
        raise ValueError('Invalid Android GPT partition table')
    source.seek(512*lba)
    for _ in range(count):
        entry = source.read(stride)
        if not any(entry[:16]):
            continue
        name = entry[56:128].decode('utf-16le').rstrip('\0')
        first, last = unpack_from('<QQ', entry, 32)
        print('Android GPT', name, 'sectors', first, last, flush=True)
        if name in ('super', 'super_a', 'system', 'system_a'):
            if first > last or (last+1)*512 > size:
                raise ValueError('Invalid Android GPT partition range')
            return first*512
    raise ValueError('Missing super or system partition in Android GPT')


def system_partition(image, work):
    # Some SDKs ship a sparse super.img as system.img. Read the LP metadata
    # of the primary slot. libext2fs can read contiguous filesystems in place.
    print('Android image', image, image.stat().st_size, 'bytes', flush=True)
    if shutil.which('file'):
        subprocess.run(['file', image], check=False)
    subprocess.run(['df', '-h', image, work], check=False)
    with image.open('rb') as source:
        if source.read(4) == bytes.fromhex('3aff26ed'):
            print('Android sparse image, converting to raw', flush=True)
            raw = work / 'raw.img'
            subprocess.run(['simg2img', image, raw], check=True)
            image = raw
    with image.open('rb') as source:
        size = image.stat().st_size
        base = gpt_offset(source, size)
        source.seek(base + 4096)
        if source.read(4) != b'gDla':  # LP_METADATA_GEOMETRY_MAGIC
            return f'{image}?offset={base}' if base else image
        source.seek(base + 12288)
        header = source.read(128)
        if header[:4] != b'0PLA':
            raise ValueError('Invalid Android super metadata')
        start = base + 12288 + unpack_from('<I', header, 8)[0]
        parts, count, stride = unpack_from('<III', header, 80)
        extents, total, extent_size = unpack_from('<III', header, 92)
        for i in range(count):
            source.seek(start + parts + stride*i)
            name, first, number = unpack_from('<36s4xII', source.read(stride))
            if name.rstrip(b'\0') not in (b'system', b'system_a') or not number:
                continue
            if first + number > total:
                raise ValueError('Invalid system extent count')
            print('Android super at byte', base, 'system extents', number, flush=True)
            regions = []
            for j in range(first, first + number):
                source.seek(start + extents + extent_size*j)
                blocks, kind, offset, device = unpack_from('<QIQI', source.read(extent_size))
                position, length = base + offset*512, blocks*512
                if kind == 1:
                    regions.append((None, length))
                    continue
                if kind or device:
                    raise ValueError('Expected a linear extent on device zero')
                if position + length > size:
                    raise ValueError('Invalid Android system extent')
                if number == 1:
                    return f'{image}?offset={position}'
                regions.append((position, length))
            target = work / 'system.img'
            with target.open('wb') as out:
                for position, length in regions:
                    if position is None:
                        out.seek(length, 1)
                        continue
                    source.seek(position)
                    while length:
                        chunk = source.read(min(length, 1024*1024))
                        if not chunk:
                            raise ValueError('Incomplete system partition')
                        out.write(chunk)
                        length -= len(chunk)
                out.truncate()
            return target
    raise ValueError('Missing system partition in super image')


def extract(image, paths, dest):
    dest.mkdir(exist_ok=True, parents=True)
    for path in paths:
        # rdump creates the last path component under the current directory.
        result = subprocess.run(['debugfs', '-R', f'rdump {path} .', image], cwd=dest, check=True,
                                stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, text=True)
        # debugfs can report errors with exit status zero. No root privileges
        # are needed to use the files and not every APEX has a lib64 directory.
        for message in result.stderr.splitlines():
            if message.startswith('debugfs ') or 'while changing ownership' in message:
                continue
            if dest.name != 'system' and 'File not found' in message:
                continue
            print('debugfs', path, message, flush=True)


def payload(package, work):
    with ZipFile(package) as archive:
        if package.suffix == '.capex':
            with archive.open('original_apex') as source, (work / 'original.apex').open('wb') as out:
                shutil.copyfileobj(source, out)
            return payload(work / 'original.apex', work)
        image = work / 'apex.img'
        with archive.open('apex_payload.img') as source, image.open('wb') as out:
            shutil.copyfileobj(source, out)
        return image


def prepare(root):
    if (root / 'system/bin/linker64').is_file() and (root / 'search').is_file():
        return
    if root.exists():
        raise SystemExit(f'Choose a fresh ANDROID_ARM64_ROOT directory: {root}')
    with TemporaryDirectory(dir=root.parent) as scratch:
        work = Path(scratch)
        tree = work / 'root'
        system = tree / 'system'
        partition = system_partition(sdk_image(), work)
        print('Android system filesystem', partition, flush=True)
        for directory in ('/', '/system'):
            print('debugfs ls', directory, flush=True)
            subprocess.run(['debugfs', '-R', f'ls {directory}', partition], check=False)
        for prefix in ('/system', ''):
            extract(partition, [prefix + '/lib64', prefix + '/apex'], system)
            if (system / 'lib64/libandroid.so').is_file():
                break
        else:
            subprocess.run(['df', '-h', work], check=False)
            raise ValueError('Cannot find libandroid.so in the Android system partition')
        # APEX packages may be raw, compressed or already flattened.
        apex = tree / 'apex'
        (system / 'apex').rename(apex)
        for package in sorted(apex.iterdir()):
            if package.suffix not in ('.apex', '.capex'):
                continue
            directory = apex / package.stem.removesuffix('.release').removesuffix('.debug')
            paths = ['/lib64']
            if directory.name == 'com.android.runtime':
                paths.append('/bin')
            if directory.name == 'com.android.i18n':
                paths.append('/etc')
            extract(payload(package, work), paths, directory)
            package.unlink()
        runtime = next((p for p in sorted(apex.glob('com.android.runtime*'))
                        if (p / 'bin/linker64').is_file() and (p / 'lib64/bionic/libc.so').is_file()), None)
        if not runtime:
            raise ValueError('Cannot find ARM64 linker64 and libc.so in the runtime APEX')
        linker = runtime / 'bin/linker64'
        with linker.open('rb') as binary:
            header = binary.read(20)
        if header[:6] != b'\x7fELF\x02\x01' or unpack_from('<H', header, 18)[0] != 183:
            raise ValueError('Expected AArch64 Android linker64')
        linker.chmod(0o755)
        paths = [runtime / 'lib64/bionic', system / 'lib64',
                 *sorted(p for p in apex.glob('*/lib64') if p.is_dir())]
        (tree / 'search').write_text(':'.join(str(root / p.relative_to(tree)) for p in paths))
        # Let qemu resolve the client's PT_INTERP. Executing the linker as
        # the client would make /proc/self/exe point at linker64.
        (system / 'bin').mkdir()
        (system / 'bin/linker64').symlink_to(os.path.relpath(linker, system / 'bin'))
        print('Android ARM64 loader', linker.relative_to(tree), 'library directories', len(paths))
        tree.rename(root)


if __name__ == '__main__':
    prepare(Path(sys.argv[1]).resolve())
