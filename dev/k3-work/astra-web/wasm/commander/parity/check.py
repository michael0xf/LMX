#!/usr/bin/env python3
"""Inspect the two staged Commander builds and run the same cases on native and WASI."""
import argparse
from hashlib import sha256
import json
import os
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[6]
TESTS = ROOT / 'docs/com.mtk.map/lmx_commander/native/tests'
MODES = ('terminal', 'window')
ENTRY = r'NcDbCommand.app\run()'
# Use the native suite's actual input, events and assertions. These scripts take
# the path to an executable implementing the NC_SDL_CHECK event interface.
GUI = ('apps', 'menu_items', 'navigation', 'workspace', 'keyboard',
       'calculator', 'connections', 'state', 'zip_folder', 'input',
       'dialogs', 'processes', 'file_wrap', 'file_columns', 'studio',
       'system_db', 'picture_preview', 'sysinfo', 'rights')
SHORTCUT = re.compile(r'(?<![\w+])(?:(?:Ctrl|Alt|Shift)\+)+(?:F[0-9αβγ]+|\w+|[+\-*/])'
                      r'|(?<![\w+])F(?:[1-9]|1[0-2]|[αβγ])(?!\w)')
FRAME_DATE = re.compile(rb'(?<=  )\d\d-\d\d-\d\d \d\d:\d\d(?= |\n|$)')


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def asset(header, name):
    # build.sh writes the exact UTF-8 document as decimal bytes plus a NUL.
    match = re.search(r'nc_' + name + r'_doc\[\]\s*=\s*\{([\d,\s]+)\};', header)
    require(match, f'missing nc_{name}_doc in assets.h')
    raw = bytes(int(v) for v in match[1].split(','))
    require(raw.endswith(b'\0') and b'\0' not in raw[:-1], f'invalid nc_{name}_doc')
    return raw[:-1].decode('utf8')


def menus(text):
    # An id may appear under several menus with a different label or action.
    # Preserve its parent, position and multiplicity.
    groups = {}
    for block in re.split(r'(?m)^    item:\s*\n', text)[1:]:
        heading, *items = re.split(r'(?m)^            item:\s*\n', block)
        key = re.search(r'(?m)^        key: "([^"]+)"$', heading)
        require(key and key[1] not in groups, f'invalid menu {heading!r}')
        group = key[1]
        groups[group] = []
        for item in items:
            fields = dict(re.findall(r'(?m)^                (key|caption|action): "(.*)"$', item))
            require(fields.get('key') and fields.get('caption'), f'invalid entry in {group}: {item!r}')
            groups[group].append(fields)
    require({'APPS', 'COMMANDS', 'FILES', 'F9'} <= groups.keys(), 'missing Commander menus')
    return groups


def inventory(stage, mode):
    src = stage / 'src'
    require((src/'program.lm2').is_file(),
            f'{stage}: missing Commander sources, expected src/program.lm2')
    program = (src/'program.lm2').read_text(encoding='utf8').strip()
    require(program == ENTRY, f'{stage}: expected {ENTRY}, got {program!r}')
    recipe = (src/'recipe.lm2').read_text(encoding='utf8')
    require(re.search(r'(?m)^    start: full$', recipe), f'{stage}: full recipe required')
    graph = (stage/'product/lmx.lmx').read_bytes()
    require(graph.rstrip().endswith(b'\n' + ENTRY.encode()), f'{stage}: wrong translated entry point')
    required = {'NcWindow', 'NcState', 'CommanderTools', 'NcKeyboard', 'NcApi', 'NcDbCommand', 'NcConsole'}
    if mode == 'window':
        required |= {'NcPaint', 'NcMath'}
    names = {v.decode() for v in re.findall(rb'^([A-Za-z_][A-Za-z_0-9]*):', graph, re.M)}
    require(required <= names, f'{stage}: missing graph definitions {sorted(required - names)}')
    header = (stage/'assets.h').read_text(encoding='ascii')
    layout, menu = (asset(header, name) for name in ('layout', 'menus'))
    groups = menus(menu)
    commands = sorted({row['key'] for rows in groups.values() for row in rows})
    apps = [row['key'] for row in groups['APPS']]
    require({'CALC', 'NOTES', 'ARCHIVE', 'DATABASES', 'IDE'} <= set(apps), f'{stage}: incomplete Applications')
    for key in ('PAINT', 'MATH', 'TERMPANE'):
        require((key in commands) == (mode == 'window'), f'{stage}: wrong {mode} menu for {key}')
    api = list(dict.fromkeys(v.decode() for v in re.findall(rb'McpActions\.add\\tool\("([^"]+)"', graph)))
    require({'status', 'list', 'focus', 'copy', 'move', 'delete'} <= set(api), f'{stage}: missing Commander API commands')
    # Hints are an inventory of advertised keys. The PTY and GUI cases exercise
    # the bindings. An identical list alone says nothing about host support.
    shortcuts = sorted(set(SHORTCUT.findall(menu + '\n' + layout + '\n' + graph.decode('utf8'))))
    sources = {str(p.relative_to(src)): sha256(p.read_bytes()).hexdigest()
               for p in sorted(src.rglob('*.lm2'))}
    for name in ('window', 'actions_ui', 'db_command', 'console', 'keyboard', 'extra_state'):
        require(f'modules/{name}.lm2' in sources, f'{stage}: missing module {name}')
    return dict(applications=apps, menus=groups, commands=commands, api=api, shortcuts=shortcuts,
                sources=sources, graph=sha256(graph).hexdigest(), assets=sha256(header.encode()).hexdigest())


def inventory_pair(root, window=None):
    return {mode: inventory(folder, mode) for mode, folder in zip(MODES,
            (root, window) if window else (root/'terminal', root/'window'))}


def kit_mode(native, kit, mode):
    """Compare release files with the actual Linux translation and embedded documents."""
    reference = native / mode
    sources = reference / 'src'
    packed = kit / 'programs/commander' / mode

    def paths(root):
        return sorted(p.relative_to(root).as_posix() for p in root.rglob('*') if p.is_file())

    def identical(a, b):
        require(b.is_file() and not b.is_symlink() and not a.samefile(b),
                f'{b}: expected an independent file from the ZIP')
        require(a.read_bytes() == b.read_bytes(), f'{b}: differs from {a}')

    names = paths(sources)
    compare(names, paths(packed), f'{mode}/sources')
    for name in names:
        identical(sources / name, packed / name)
    identical(reference / 'product/lmx.lmx', kit / mode / 'lmx.lmx')
    # The ZIP embeds the documents in the module, not in a separate assets.h.
    module = (kit / mode / 'lmx.wasm').read_bytes()
    require(module.startswith(b'\0asm\x01\0\0\0'), f'{mode}: expected a WASM module')
    header = (reference / 'assets.h').read_text(encoding='ascii')
    for name in ('menus', 'layout'):
        document = asset(header, name).encode('utf8') + b'\0'
        require(document in module, f'{mode}/lmx.wasm: missing or changed {name} document')
    return dict(sources=len(names), moduleSha256=sha256(module).hexdigest())


def compare(left, right, label):
    if left == right:
        return
    if isinstance(left, dict) and isinstance(right, dict):
        for key in left.keys() | right.keys():
            require(key in left and key in right, f'{label}: missing or additional {key}')
        for key in left:
            compare(left[key], right[key], f'{label}/{key}')
    if isinstance(left, list) and isinstance(right, list):
        for i, (a, b) in enumerate(zip(left, right)):
            compare(a, b, f'{label}[{i}]')
        raise ValueError(f'{label}: {len(left)} native entries, {len(right)} WASI entries')
    if isinstance(left, bytes) and isinstance(right, bytes):
        compare(left.decode('utf8').splitlines(keepends=True),
                right.decode('utf8').splitlines(keepends=True), label)
    raise ValueError(f'{label}: native {left!r}, WASI {right!r}')


def terminal_cases():
    source = (TESTS/'checks.lm2').read_text(encoding='utf8')
    cases = re.findall(r'c\.strcmp\(name "(\w+)"\) = 0', source)
    require({'api', 'actions', 'screens', 'archive', 'viewer', 'editor', 'trail', 'find',
             'apps', 'db_panels', 'terminals', 'ide'} <= set(cases), 'check PTY dispatch in checks.lm2')
    return cases


def checked(command, **kwargs):
    print('+', *command, file=sys.stderr, flush=True)
    subprocess.run(command, cwd=ROOT, check=True, stdout=sys.stderr, **kwargs)


def session_frame(data):
    """Validate the two live process columns in the 96 x 20 actions fixture."""
    lines = data.decode('utf-8').splitlines(keepends=True)
    require(len(lines) == 20 and lines[2].startswith('Left > Processes F5 Refresh'),
            'sessions.txt: expected the active Processes panel')
    status = re.fullmatch(r' 1 / ([1-9][0-9]*)  LMX Commander +', lines[18][:47])
    require(status and lines[18][47:48] == '│', 'sessions.txt: invalid process count or selection')
    count = int(status[1])
    require(count > 3, 'sessions.txt: no live processes listed')
    # NcColumns.layout.rows fills columns downwards and balances short lists.
    # Three sessions precede the live processes. A full page has 2 x 14 slots.
    height = min(14, (count + 1) // 2)
    cells = lines[4:18]
    fixed = ('  1  Left', '  2  Right', '  3  PTY #1 cat -n')
    previous = 0
    for column in range(2):
        for row, line in enumerate(cells):
            require(line[23:24] == '│' and line[47:48] in ('│', '↔'),
                    f'sessions.txt: wrong divider at row {row + 5}')
            i = column * height + row
            cell = line[24 * column:24 * column + 23]
            if row >= height or i >= count:
                require(cell == ' ' * 23, f'sessions.txt: unexpected entry at {column},{row}')
            elif i < len(fixed):
                require(cell == fixed[i].ljust(21) + '… ', f'sessions.txt: changed session {i + 1}')
            else:
                pid = re.fullmatch(r'PID ([1-9][0-9]*)  (.+)… ', cell)
                require(pid and pid[2].strip() and pid[2].isprintable() and int(pid[1]) > previous,
                        f'sessions.txt: invalid or unordered process at {column},{row}: {cell!r}')
                previous = int(pid[1])
    # Only after the full layout and ordering checks remove volatile process
    # names, numbers and count. Preserve the other panel and all dividers.
    for row, line in enumerate(cells):
        left = fixed[row].ljust(21) + '… ' if row < len(fixed) else ' ' * 23
        lines[4 + row] = left + line[23] + ' ' * 23 + line[47:]
    lines[18] = ' 1 / <count>  LMX Commander'.ljust(47) + lines[18][47:]
    return ''.join(lines).encode('utf-8')


def frames(path):
    result = {}
    for file in sorted(path.rglob('*.txt')):
        require(file.name != 'failure.txt', f'{file}: failed PTY scenario')
        data = file.read_bytes()
        if file.name == 'sessions.txt':
            data = session_frame(data)
        result[file.relative_to(path).as_posix()] = FRAME_DATE.sub(b'<mtime>', data)
    require(result, f'{path}: no PTY frames')
    return result


def terminal(tool, executable, path, cases):
    path.mkdir()
    env = os.environ.copy()
    for name in ('CHECK_SILENT', 'CHECK_FAILURES', 'PYTHONOPTIMIZE', 'LMX_TEST_AUDIO'):
        env.pop(name, None)
    env.setdefault('CC', 'gcc')
    env['CHECK_FRAMES'] = str(path)
    checked(['sh', TESTS/'pty.sh', tool, executable, *cases], env=env)
    return frames(path)


def workspace(path, applications):
    data = path / 'data'
    files = {p.relative_to(data).as_posix(): p.read_bytes()
             for p in sorted(data.rglob('*')) if p.is_file()}
    require(files.get('lastState.lmx'), f'{data}: missing workspace')
    files['lastState.lmx'] = files['lastState.lmx'].replace(os.fsencode(path), b'$HOME')
    # Files and desktop applications are menus, not built-in .link targets.
    expected = sorted(f'application: "{key}"\n'.encode('utf8') for key in applications
                      if key not in ('BROWSE', 'DESKTOP'))
    for pattern in ('app/*.link', '.imported/*.lmx'):
        actual = sorted(files[p.relative_to(data).as_posix()] for p in data.glob(pattern))
        compare(expected, actual, f'{data}/{pattern} vs Applications menu')
    return files


def window(executable, path, cases, applications):
    for case in cases:
        if case != 'state':
            checked([sys.executable, '-B', TESTS/f'{case}_sdl.py', executable])
    # Use the same restart/restore assertions and retain the final workspace
    # for direct comparison before deleting the private temporary directory.
    path.mkdir()
    checked([sys.executable, '-B', '-c',
             'import sys; from pathlib import Path; sys.path.insert(0, sys.argv[1]); '
             'from state_sdl import check; check(Path(sys.argv[2]), Path(sys.argv[3]))',
             TESTS, executable, path])
    return workspace(path, applications)


def summary(files):
    return dict(files=len(files), links=sum(p.endswith('.link') for p in files),
                bytes=len(files['lastState.lmx']), sha256=sha256(files['lastState.lmx']).hexdigest())


def run(args, inventory):
    require(__debug__ and not os.environ.get('PYTHONOPTIMIZE'), 'test assertions must be enabled')
    cases = terminal_cases() if args.action == 'run' else []
    modes = MODES if cases else (('window',) if args.action == 'state' else ('terminal',))
    gui = GUI if cases else ('state',) if 'window' in modes else ()
    report = dict(pty=cases, window=gui)
    with TemporaryDirectory(prefix='lmx-parity-') as work:
        results = {}
        for mode in modes:
            applications = inventory[mode]['applications']
            native = getattr(args, 'native_' + mode).resolve(strict=True)
            wasm = getattr(args, 'wasm_' + mode).resolve(strict=True)
            require(not native.samefile(wasm), f'{mode}: supply two independent executables')
            hosts = [('native', native), ('wasm', wasm)]
            if mode == 'terminal':
                from state_pty import check_terminal
                for host, exe in hosts:
                    results[host] = check_terminal(exe, Path(work)/(host + '-restart'), applications)
                compare(results['native'], results['wasm'], 'terminal workspace')
                report['terminal_workspace'] = summary(results['native'])
                if not cases:
                    continue
                for host, exe in hosts:
                    results[host] = terminal(args.tool.resolve(strict=True), exe, Path(work)/host, cases)
                # AppsCheck saves player.txt only in the special CHECK_SILENT build.
                expected = {f.name for f in (TESTS/'frames').glob('*.txt')} - {'player.txt'}
                require(expected and expected <= results['native'].keys(), 'missing native PTY frames')
                compare(results['native'], results['wasm'], mode)
                report['frames'] = sorted(results['native'])
            else:
                for host, exe in hosts:
                    results[host] = window(exe, Path(work)/(host + '-window'), gui, applications)
                compare(results['native'], results['wasm'], mode)
                report['workspace'] = summary(results['native'])
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(required=True, dest='action')
    inv = sub.add_parser('inventory')
    inv.add_argument('stage', type=Path)
    inv.add_argument('window', nargs='?', type=Path, help='if supplied, stage is the terminal directory')
    for action in ('compare', 'run', 'state', 'terminal-state', 'frames', 'kit'):
        cmd = sub.add_parser(action)
        for name in ('native', 'wasm'):
            cmd.add_argument(name, type=Path)
        if action in ('run', 'state', 'terminal-state'):
            names = ['tool'] if action == 'run' else []
            if action != 'terminal-state':
                names.extend(('native-window', 'wasm-window'))
            if action != 'state':
                names.extend(('native-terminal', 'wasm-terminal'))
            for name in names:
                cmd.add_argument('--' + name, required=True, type=Path)
    args = parser.parse_args()
    if args.action == 'inventory':
        report = dict(stage=inventory_pair(args.stage, args.window))
    elif args.action == 'kit':
        require(not (args.wasm/'programs/panels').exists() and not (args.wasm/'lmx.wasm').exists(),
                'unexpected legacy WASI panels')
        report = dict(stage=inventory_pair(args.native),
                      kit={mode: kit_mode(args.native, args.wasm, mode) for mode in MODES})
    elif args.action == 'frames':
        require(not args.native.samefile(args.wasm), 'supply two independent capture directories')
        native = frames(args.native)
        compare(native, frames(args.wasm), 'terminal')
        report = dict(frames=sorted(native))
    else:
        native = inventory_pair(args.native)
        wasm = inventory_pair(args.wasm)
        for mode in MODES:
            require(not (args.native/mode/'product/lmx.lmx').samefile(args.wasm/mode/'product/lmx.lmx'),
                    f'{mode}: supply two independent builds')
        compare(native, wasm, 'Commander')
        report = dict(stage=native)
        if args.action in ('run', 'state', 'terminal-state'):
            report['scenarios'] = run(args, native)
    report['check'] = args.action
    json.dump(report, sys.stdout, ensure_ascii=False, indent=2)
    print()


if __name__ == '__main__':
    try:
        main()
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        sys.exit(f'Commander comparison failed: {error}')
