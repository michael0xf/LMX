"""Run minizip in FreeDOS and read the resulting short-name disk directly."""
from hashlib import sha256
import os
from pathlib import Path
import shutil
from struct import unpack_from
import subprocess
from tempfile import TemporaryDirectory
from zipfile import ZipFile

from verify_freedos import FULL, ROOT, require, short_paths

HERE = Path(__file__).resolve().parent
BOOT = ROOT / 'dev/k3-work/astra-web/x86/dos/threads/boot.sh'
ZLIB = ROOT / 'third_party/lmx_c99_compact/vendor/zlib'


def fat16(image):
    """Read a boot.sh volume without accepting VFAT aliases or cross-linked data."""
    def read(offset, length):
        image.seek(offset)
        data = image.read(length)
        require(len(data) == length, 'Truncated FAT16 disk')
        return data

    partition = 512 * unpack_from('<I', read(0, 512), 446 + 8)[0]
    boot = read(partition, 512)
    sector, spc, reserved, fats, entries, _, _, spf = unpack_from('<HBHBHHBH', boot, 11)
    require(sector == 512 and spc and fats and entries and spf and boot[54:59] == b'FAT16',
            'Expected a DOS FAT16 volume')
    cluster_size = spc * sector
    table = read(partition + reserved * sector, sector * spf)
    root = partition + sector * (reserved + spf * fats)
    data = root + entries * 32
    visited = set()

    def chain(cluster):
        while cluster < 0xfff8:
            require(2 <= cluster < 0xfff0 and 2 * cluster + 2 <= len(table)
                    and cluster not in visited, f'Invalid or shared FAT cluster {cluster}')
            visited.add(cluster)
            yield read(data + (cluster - 2) * cluster_size, cluster_size)
            cluster = unpack_from('<H', table, cluster * 2)[0]

    def walk(prefix, directory):
        for offset in range(0, len(directory), 32):
            entry = directory[offset:offset + 32]
            if not entry[0]:
                return
            if entry[0] == 0xe5:
                continue
            require(entry[11] != 0x0f, f'Long filename record in {prefix}')
            if entry[11] & 8 or entry[0] == ord('.'):
                continue
            name = entry[:8].decode('ascii').rstrip()
            ext = entry[8:11].decode('ascii').rstrip()
            path = prefix + name + ('.' + ext if ext else '')
            start, size = unpack_from('<HI', entry, 26)
            if entry[11] & 16:
                yield from walk(path + '/', b''.join(chain(start)))
            else:
                body = b''.join(chain(start)) if start else b''
                require(size <= len(body) < size + cluster_size, f'Invalid cluster count for {path}')
                yield path, body[:size]

    yield from walk('', read(root, entries * 32))


def extract(zip_path, output_dir, info):
    """Return original archive name -> host path recovered from the guest disk."""
    output_dir = Path(output_dir).resolve()
    output_dir.mkdir(exist_ok=True, parents=True)
    with TemporaryDirectory(dir=output_dir) as folder:
        work = Path(folder)
        source = work / 'FULL.ZIP'
        shutil.copyfile(zip_path, source)
        require(sha256(source.read_bytes()).hexdigest() == info['sha256'], 'ZIP changed after inventory')
        with ZipFile(source) as package:
            files = short_paths(package)
            require(all(p.startswith('LMX/') and len(p) < 128 for p in files),
                    'Expected a FreeDOS Full tree with short paths')
            # Bootstrap the extractor with just these two ZIP members.
            # The client linker below receives only the DOS-extracted copies.
            command = [os.environ.get('DOS_CC', 'i586-pc-msdosdjgpp-gcc'), '-Os', '-march=i386',
                       '-std=gnu99', '-Wall', '-Wextra', '-Werror', '-DUSE_FILE32API', '-I' + str(ZLIB)]
            if info['version'] == '233-r34':
                command.append('-DLMX_R34_FOPEN')
            command.append(HERE / 'extract.c')
            for name in ('liblmx_minizip.a', 'libz.a'):
                alias = info['mapping'][name]
                (work / alias).write_bytes(package.read(FULL + alias))
                command.append(work / alias)
            subprocess.run([*command, '-lemu', '-lm', '-o', work / 'unzip.exe'], check=True)
            exe = work / 'UNZIP.EXE'
            (work / 'unzip.exe').rename(exe)
            disk = work / 'disk.img'
            # Keep a generous margin for 8.3 directory and cluster overhead.
            total = info['size'] + info['unpacked'] + 32 * 1024 * 1024
            cylinders = max(128, total // (512 * 16 * 63) + 1)
            require(cylinders <= 1024, 'Full archive exceeds FAT16 guest test geometry')
            env = dict(os.environ, TMPDIR=str(work), DOS_CYLINDERS=str(cylinders), DOS_STANDALONE='0',
                       DOS_EXPORT_DISK=str(disk), TIMEOUT=os.environ.get('DOS_EXTRACT_TIMEOUT', '1500'))
            env.setdefault('MEM', '48')
            for var in ('DOS_RESULT', 'NE2000_COM', 'NOISE_SYS'):
                env.pop(var, None)
            run = subprocess.run(['sh', BOOT, 'UNZIP', exe, source], stdout=subprocess.PIPE,
                                 stderr=subprocess.STDOUT, env=env)
            log = output_dir / 'extract.log'
            log.write_bytes(run.stdout)
            summary = f"PASS FAT16 {len(files)} files {info['unpacked']} bytes"
            require(not run.returncode and b'FreeDOS kernel' in run.stdout and
                    summary.encode() in run.stdout.splitlines(), f'FreeDOS extraction failed, see {log}')
            lookup = {p.upper(): p for p in files}
            wanted = {(FULL + short).upper(): (name, short) for name, short in info['mapping'].items()
                      if name.lower().endswith('.a')}
            paths = {}
            with disk.open('rb') as image:
                for path, body in fat16(image):
                    if path in ('UNZIP.EXE', 'FULL.ZIP'):
                        continue
                    require(path in lookup, f'Unexpected or duplicate DOS entry {path}')
                    member = lookup.pop(path)
                    require(body == package.read(member), f'FAT16 data changed: {member}')
                    if path in wanted:
                        name, short = wanted[path]
                        paths[name] = output_dir / short
                        paths[name].write_bytes(body)
            require(not lookup and len(paths) == len(wanted), f'Missing DOS files: {sorted(lookup)}')
            print(f"{summary}, no VFAT records, all bytes match {info['file']}", flush=True)
            return paths
