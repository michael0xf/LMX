"""Exercise both shipped Commander variants through real BIOS keyboard events.

python3 -B tools/full/dos/clients/launch.py --output /tmp/screens /path/to/*freedos-x86.zip
Set FREEDOS_BOOT and QEMU_I386 as for the other DOS tests. No resident DPMI host.
"""
import argparse
from functools import lru_cache
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
from time import sleep
from zipfile import ZipFile

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
from verify_freedos import ROOT, check_pair, check_published, require, verify

DOS = ROOT / 'dev/k3-work/astra-web/x86/dos'
FRAME = Path('frame.ppm')


def vga_font(rom):
    """QEMU's 8x16 VGA ROM font, supplemented by the same CP866 glyphs as the EXE."""
    # Find the first printable cells (space, '!') without pinning the ROM address.
    offset = rom.find(bytes(16) + bytes.fromhex('0000183c3c3c18181800181800000000'))
    require(offset >= 0, 'Cannot locate the QEMU VGA 8x16 font')
    glyphs = {rom[offset + i*16:offset + (i+1)*16]: chr(i + 32) for i in range(95)}
    extra = (DOS / 'full/screen/font.h').read_text(encoding='utf-8')
    for code, bitmap in re.findall(r'\[\d+\]=\{(0x\w+), \{([^}]+)\}', extra):
        glyphs[bytes(int(b, 16) for b in bitmap.split(','))] = chr(int(code, 16))
    return glyphs


class Graphics:
    """Recognise Commander cells in actual RGB pixels, independent of video RAM layout."""
    font = None

    @lru_cache(maxsize=4096)
    def cell(self, rgb):
        # Each cell has two colours. Its first pixel is background for the
        # letters and figures we check, also when the row is highlighted.
        bg = rgb[:3]
        rows = bytes(sum((rgb[p:p+3] != bg) << bit for bit, p in enumerate(range(y+21, y-1, -3)))
                     for y in range(0, len(rgb), 24))
        return self.font.get(rows, '?')

    def __call__(self, command):
        FRAME.unlink(missing_ok=True)
        command('screendump frame.ppm')
        for _ in range(150):
            if FRAME.is_file():
                data = FRAME.read_bytes()
                header = re.match(rb'P6\s+(\d+)\s+(\d+)\s+255\n', data)
                if header:
                    w, h = map(int, header.groups())
                    pixels = data[header.end():]
                    if len(pixels) == w*h*3:
                        break
            sleep(.02)
        else:
            raise RuntimeError('Cannot capture QEMU RGB screen')
        if (w, h) not in ((800, 600), (640, 480)):
            return f'Waiting for VESA/VGA, current resolution {w}x{h}'
        if not self.font:
            rom = Path('vga.rom')
            rom.unlink(missing_ok=True)
            command('pmemsave 0xc0000 65536 vga.rom')
            for _ in range(150):
                if rom.exists() and rom.stat().st_size == 65536:
                    break
                sleep(.02)
            data = rom.read_bytes()
            if not data.startswith(b'\x55\xaa'):
                return 'Waiting for VGA BIOS'
            self.font = vga_font(data)
        stride = 3*w
        lines = []
        for row in range(h//16):
            line = []
            for col in range(w//8):
                start = row*16*stride + col*24
                line.append(self.cell(b''.join(pixels[p:p+24] for p in range(start, start+16*stride, stride))))
            lines.append(''.join(line))
        return '\n'.join(lines)


def monitor(args):
    # Use one set of assertions for both real devices. Do not patch the EXE.
    spec = spec_from_file_location('commander_check', DOS / 'full/check.py')
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    graphics = Graphics() if os.environ['DOS_VARIANT'] == 'lmx' else None
    output = Path(os.environ['DOS_SCREENS'])
    index = 0

    def observed(text):
        nonlocal index
        index += 1
        prefix = output / f'screen-{index:02}'
        prefix.with_suffix('.txt').write_text(text + '\n', encoding='utf-8')
        if graphics:
            shutil.copyfile(FRAME, prefix.with_suffix('.ppm'))

    module.control(args, read_screen=graphics, observed=observed)


def launch(path, info, output):
    variant = info['variant']
    output = output.resolve() / variant
    output.mkdir(parents=True, exist_ok=True)
    print(f"Launching {info['file']} (sha256 {info['sha256']})", flush=True)
    with TemporaryDirectory() as tmp:
        work = Path(tmp)
        files = []
        require(sha256(path.read_bytes()).hexdigest() == info['sha256'], 'ZIP changed after inventory')
        with ZipFile(path) as package:
            # Only these files are needed to boot. In particular, CWSDPMI.EXE
            # must not be installed on the floppy or the guest's fixed disk.
            for name in ('LMX.EXE', 'LMX.LMX', 'LMX.DB'):
                files.append(work / name)
                files[-1].write_bytes(package.read('LMX/' + name))
        runner = work / 'monitor'
        runner.write_text('#!/bin/sh\nexec python3 -B "$UI_CHECK" --monitor "$@"\n')
        runner.chmod(0o700)
        env = dict(os.environ, DOS_STANDALONE='1', DOS_VARIANT=variant, DOS_SCREENS=str(output),
                   UI_CHECK=str(Path(__file__).resolve()), QEMU_I386=str(runner),
                   REAL_QEMU=os.environ.get('QEMU_I386') or 'qemu-system-i386')
        env.setdefault('MEM', '256')
        env.setdefault('TIMEOUT', '600')
        for key in ('DOS_EXPORT_DISK', 'DOS_RESULT', 'NE2000_COM', 'NOISE_SYS'):
            env.pop(key, None)
        result = subprocess.run(['sh', DOS / 'threads/boot.sh', 'lmx', *files], env=env,
                                stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        (output / 'launch.log').write_bytes(result.stdout)
        print(result.stdout.decode('utf-8', 'replace'), flush=True)
        require(not result.returncode and b'FreeDOS kernel' in result.stdout,
                f'FreeDOS launch failed, see {output}')
    print(f"PASS {variant} {info['version']} Commander, Calculator, SQLite, CP866, state and F10", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('zip', nargs='+', type=Path)
    parser.add_argument('--output', required=True, type=Path)
    parser.add_argument('--allow-partial', action='store_true', help='diagnose incomplete historical kits')
    parser.add_argument('--published', action='store_true', help='also check the site and signed catalogue')
    args = parser.parse_args()
    if len(args.zip) > 2:
        parser.error('Supply one or two ZIPs')
    results = [verify(p, allow_partial=args.allow_partial) for p in args.zip]
    if len(results) == 2:
        check_pair(*results)
    if args.published:
        check_published(results)
    for path, info in zip(args.zip, results):
        launch(path, info, args.output)


if __name__ == '__main__':
    if sys.argv[1:2] == ['--monitor']:
        monitor(sys.argv[2:])
    else:
        main()
