"""Make two client editions from a validated ABI kit, retaining all adapters."""
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED
import re
import sys

GUI = b'''#!/bin/sh
cd "$(dirname "$0")" || exit 1
out=$(./compact/lmx check 2>&1 && ./compact/lmx install list 2>&1)
rc=$?
if command -v zenity >/dev/null; then
    printf '%s\\n' "$out" | zenity --title="LMX Compact" --text-info --width=640 --height=480
elif command -v xmessage >/dev/null; then
    printf '%s\\n' "$out" | xmessage -title "LMX Compact" -file -
else
    printf '%s\\n' "$out"
    echo 'Install zenity or xmessage for the graphical report.' >&2
    exit 2
fi
exit "$rc"
'''


def check(value, label):
    if not value:
        raise ValueError(label)


def package(path, version, out):
    match = re.fullmatch(r'LMX-Embedded-\d+-abi1-r\d+-(linux-(?:x86_64|arm64-gnu|riscv64-musl)|macos-(?:x86_64|arm64)|windows-x64)\.zip', path.name)
    check(match and re.fullmatch(r'\d+-r\d+', version), path)
    system = match[1]
    rv = system.endswith('musl')
    win = system == 'windows-x64'
    mac = system.startswith('macos-')
    lib = 'lmx.dll' if win else 'liblmx.dylib' if mac else 'liblmx.so'
    cli = 'compact/lmx' if rv else 'lmx-cli.exe' if win else 'lmx-cli'
    gui = 'lmx-gui.exe' if win else 'lmx-gui'
    source = {}
    with ZipFile(path) as archive:
        for item in archive.infolist():
            name = item.filename.removeprefix('LMX-Embedded/')
            check(name != item.filename and re.fullmatch(r'[a-zA-Z0-9_./+-]+', name)
                  and not name.startswith('/') and '..' not in name and name not in source
                  and 0 < item.file_size < 128 * 1024**2, name)
            # First-run state is private to the installation.
            if name.startswith('data/'):
                check(name == 'data/modules/modules.v2.lmx', name)
                continue
            check(not name.lower().endswith(('.sqlite', '.db', 'lmx.lmx')), name)
            source[name] = (archive.read(item), (item.external_attr >> 16) & 0o111)
    api = Path(__file__).resolve().parents[2] / 'lmx-dev/libraries/api'
    exports = source['exports.txt'][0].decode('ascii').splitlines()
    old = {'lmx_loader_check', 'lmx_loader_apply'}
    current = old | {'lmx_loader_list', 'lmx_loader_install'}
    header = source['lmx_loader.h'][0].decode()
    loader = set(re.findall(r'^LI_API int (lmx_loader_\w+)\(', header, re.M))
    check(loader in (old, current) and len(exports) == 32 + len(loader)
          and exports == sorted(set(exports)) and loader <= set(exports), 'ABI 1')
    if not rv:
        for leaf in ('lmx.pas', 'checkpas.pas', 'nt4rtl.py', 'README.md'):
            payload = api.joinpath('pascal', leaf).read_bytes()
            if leaf == 'lmx.pas' and loader == old:
                # Do not promise the added loader entry points with an older DLL.
                payload = re.sub(rb'^function lmx_loader_(?:list|install)\(.*\n', b'', payload, flags=re.M)
            source['pascal/' + leaf] = (payload, False)
        for leaf in ('check_abi.py', 'cpp/check.cpp'):
            source['bindings/' + leaf] = (api.joinpath('bindings', leaf).read_bytes(), False)
    if rv:
        source[gui] = GUI, True
    if mac:
        source['LMX-Compact.command'] = b'#!/bin/sh\nexec "$(dirname "$0")/lmx-gui"\n', True
    for name in (lib, cli, gui, 'lmx.h', 'lmx_loader.h', 'bindings/files.txt', 'lmx/_api.py',
                 'bindings/cpp/lmx.hpp', 'fortran/lmx.f90', 'check.c', 'example.py'):
        check(name in source, name)
    for leaf in source['bindings/files.txt'][0].decode().splitlines():
        check('bindings/' + leaf in source, leaf)
    guide = source['bindings/README.md'][0].decode()
    if not rv:
        guide = guide.split('## One request from any host')[0].replace(
            '`message.c` and `actors.c`', '`example.c` and `check.c`')
        guide += '\nCompact supplies the document API and module loader. Message examples need an application handler.\n'
    source['bindings/README.md'] = (guide.encode(), False)
    source['ABI.md'] = source['ABI.md'][0] + (
        b'\nFortran: fortran/lmx.f90. ' + (b'' if rv else b'Free Pascal: pascal/lmx.pas. ') +
        b'Before an online installation, refresh the signed catalogue with '
        + cli.encode() + b' install list --online --yes.\n'), False
    for product in ('sdk', 'graphics', 'terminal'):
        both = product == 'sdk'
        root = 'LMX-Embedded/' if both else 'LMX/'
        stem = path.stem if both else 'LMX-Compact-' + ('Terminal-' if product == 'terminal' else '') + version + '-' + system
        selected = dict(source)
        if product == 'terminal':
            for key in (gui, 'gui.c', 'LMX-Compact.command'):
                selected.pop(key, None)
        start = 'LMX-Compact.command' if mac else gui
        if both:
            selected['README.md'] = (source['README.md'][0] + f'\nGraphical report: `{start}`. Terminal: `{cli} check`.\n'.encode(), False)
        else:
            run = start if product == 'graphics' else cli + ' check'
            tip = ''
            if product == 'graphics' and not win and not mac:
                tip = 'Для окна требуется zenity или xmessage. Linux requires zenity or xmessage for the window.'
            selected['README.md'] = (f"""# LMX Compact · ABI 1 · {system}

Распакуйте ZIP. Запустите `{run}` в каталоге LMX. {tip}
Подключайте `{lib}` к программе через адаптер своего языка.
См. ABI.md, bindings/, lmx/ (Python), fortran/ и example.c.
Для загрузчика выполните `{cli} --help`. В Unix добавьте ./ перед командой.

Extract the archive. Run `{run}` in LMX, using ./ on Unix.
Pass the path of `{lib}` to your language adapter. See ABI.md, example.c,
bindings/, lmx/ (Python) and fortran/. Use `{cli} --help` for loader actions.
""".encode(), False)
        folder = out / stem
        folder.mkdir(parents=True)
        dest = folder / (stem + '.zip')
        with ZipFile(dest, 'x') as archive:
            for name, (data, executable) in sorted(selected.items()):
                item = ZipInfo(root + name, (2000, 1, 1, 0, 0, 0))
                item.create_system = 3
                item.external_attr = (0o100755 if executable else 0o100644) << 16
                archive.writestr(item, data, ZIP_DEFLATED, compresslevel=9)
        with ZipFile(dest) as archive:
            check(archive.testzip() is None and archive.read(root + lib) == source[lib][0], dest)
        line = f'{sha256(dest.read_bytes()).hexdigest()}  {dest.name}\n'
        (folder / 'SHA256SUMS').write_text(line)
        print(line, end='')


if __name__ == '__main__':
    package(Path(sys.argv[1]), sys.argv[2], Path(sys.argv[3]))
