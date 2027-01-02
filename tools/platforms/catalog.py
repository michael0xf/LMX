"""Generate download lists, release instructions and the library API size comparison."""
import argparse
import html
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'tools'))
from full import identifiers
from release_packages import (BASE, FREEDOS_SUFFIX, NT4_COMPACT_SUFFIX, NT4_FULL_SUFFIX,
                              NT4_SUFFIXES, freedos_version, inventory, nt4_version)

LIBRARIES = len(identifiers.canonical())
ARM64 = 'linux-arm64-gnu'
ARM64_SUFFIX = f'-{ARM64}.zip'
registry = Path(__file__).with_suffix('.json')
catalog = json.loads(registry.read_text(encoding='utf8'))
sizes = catalog.get('sizes')
targets, adapters = catalog['targets'], catalog['adapters']
views = ('window', 'terminal')
words = {
    'window': ('графика', 'graphics'), 'terminal': ('терминал', 'terminal'),
    'pending': ('в подготовке', 'in preparation'),
    'missing': ('нет сборки', 'no build'),
    'gdi': ('панели GDI проверены в SP6a · i686', 'GDI panels tested on SP6a · i686'),
    'console': ('панели Win32 Console проверены в SP6a · i686', 'Win32 Console panels tested on SP6a · i686'),
    'notest': ('проверен состав архива', 'archive contents checked'),
    'gnu': ('библиотека и клиенты для glibc', 'glibc library and clients'),
    'ndk': ('приложение запускали в эмуляторе Android x86-64, клиенты для обоих процессоров — в эмуляторе QEMU', 'app run on the Android x86-64 emulator, clients for both processors in QEMU'),
    'nt32checks': ('XP SP3 и Windows 7 SP1 в ВМ не проверены', 'XP SP3 and Windows 7 SP1 have not been tested in VMs'),
    'qemu': ('проверка в эмуляторе QEMU', 'under QEMU'),
    # The loader offers Preview ZIPs as intact files.
    'rv64-graphics': ('musl и SDL3 в архиве', 'includes musl and SDL3'),
    'commander-mir': ('musl и библиотеки в архиве', 'bundled musl and libraries'),
    'commander-wasi': ('общий ZIP · {0} статических библиотек · {1} доступны для динамической загрузки', 'shared ZIP · {0} static libraries · {1} dynamically loadable'),
}

def check(ok, message):
    if not ok:
        raise SystemExit(message)

def version(file):
    found = re.search(r'-(\d+(?:-abi1)?-r\d+)(?:-|\.)', file)
    check(found, f'Missing version in {file}')
    return found[1]


def linux_arm64(tag):
    """Linux ARM64 has a native glibc loader and its own Embedded SDK."""
    sdk = tag.replace('-r', '-abi1-r')
    return {
        'name': 'Linux ARM64', 'loader': [ARM64],
        'window': f'LMX-{tag}{ARM64_SUFFIX}',
        'terminal': f'LMX-Terminal-{tag}{ARM64_SUFFIX}',
        'sdk': f'LMX-Embedded-{sdk}{ARM64_SUFFIX}', 'compact': tag,
        'clients': {'window': f'LMX-Compact-{tag}{ARM64_SUFFIX}',
                    'terminal': f'LMX-Compact-Terminal-{tag}{ARM64_SUFFIX}'},
        'tested': ['C', 'Python', 'Fortran'], 'note': 'gnu',
    }


def desktop_files(target):
    return {target['sdk'], *target['clients'].values(), *(target[v] for v in views)}


def wasi_commander():
    """Return the shared Commander ZIP, or None for the old standalone panels."""
    wasi = [t for t in targets if t.get('previewNote') == 'commander-wasi']
    if not wasi:
        return None
    check(len(wasi) == 1, 'Expected one WASI target')
    preview = wasi[0].get('previews', {})
    check(set(preview) == set(views) and len(set(preview.values())) == 1,
          'Expected one WASI ZIP for both Commander interfaces')
    file = preview['window']
    return file if tuple(map(int, version(file).split('-r'))) >= (233, 35) else None


def validate():
    seen, files = set(), set()
    check(len(set(adapters)) == len(adapters) > 0, 'Check adapter list')
    if 'fullCoverage' in catalog:
        check(catalog['fullCoverage'] == LIBRARIES, 'Check Full inventory')
    for t in targets:
        for key in t['loader']:
            check(key not in seen and not key.endswith(('-window','-terminal')), key)
            seen.add(key)
        check(sum(k in t for k in ('port', 'standalone', 'clients')) == 1, t)
        if 'freedosCoverage' in t or 'freedos-i386' in t['loader']:
            check('freedos-i386' in t['loader'] and t.get('freedosCoverage') == LIBRARIES, t)
        if 'wasmCoverage' in t or t.get('previewNote') == 'commander-wasi':
            check(t.get('previewNote') == 'commander-wasi' and
                  t.get('wasmCoverage') == [LIBRARIES, LIBRARIES], t)
        if 'clients' in t:
            check(set(t['clients']) == set(views) and all(view in t for view in views), t)
            check('display' not in t or set(t['display']) == set(views), t)
        check('terminal' in t or 'window' in t, t)
        for view, file in t.get('previews', {}).items():
            check(view in views and t.get(view, 'missing') == 'missing', t)
            check(t.get('previewNote') in words and
                  re.fullmatch(r'LMX-Preview-\d+-r\d+-[a-z0-9_-]+\.zip', file), file)
            files.add(file)
        if 'sdk' in t:
            check(t['sdk'].startswith('LMX-Embedded-') and t['loader'] and
                  'clients' in t and re.fullmatch(r'\d+-r\d+', t['compact']) and
                  all(version(c) == t['compact'] for c in t['clients'].values()), t)
            files.add(t['sdk'])
        if 'sdk' in t or 'clients' in t:
            for k in ('tested', 'linked', 'unavailable'):
                a = t.get(k, [])
                check(len(a) == len(set(a)) and set(a) <= set(adapters), t)
            check(not set(t['tested']).intersection(t.get('unavailable', [])), t)
        for view in views:
            if view not in t:
                continue
            file = t[view]
            if file not in words:
                check(file.startswith('LMX-Terminal-' if view=='terminal' else 'LMX-'+version(file)) and
                      file.endswith(('.zip','.apk')) and t['loader'], file)
                files.add(file)
            if 'clients' in t:
                client = t['clients'][view]
                full = file
                if file == 'missing' and view == 'window' and view in t.get('previews', {}):
                    full = t['terminal'].replace('LMX-Terminal-', 'LMX-', 1)
                full = full.replace(NT4_FULL_SUFFIX, NT4_COMPACT_SUFFIX)
                check(client == full.replace('LMX-', 'LMX-Compact-', 1), client)
                files.add(client)
            if 'standalone' in t:
                loader = t['standalone'][view]
                check(loader == file.replace('LMX-', 'LMX-Loader-', 1), loader)
                files.add(loader)
    if 'freedos-i386' in seen:
        freedos_version(files)
    if 'windows-i686' in seen:
        nt4_version(files)
    arm_files = {f for f in files if f.endswith(ARM64_SUFFIX)}
    if arm_files or ARM64 in seen:
        linux = next(t for t in targets if 'linux-x86_64-gnu' in t['loader'])
        arm = next((t for t in targets if ARM64 in t['loader']), {})
        expected = linux_arm64(version(linux['window']))
        check(arm_files == desktop_files(expected) and
              all(arm.get(k) == expected[k] for k in ('loader', *views, 'sdk', 'compact', 'clients')),
              'Expected five Linux ARM64 ZIPs matching the common release')
    if sizes is not None:
        check(isinstance(sizes, dict), 'Expected sizes keyed by archive filename')
        check(set(sizes) == files, f'Check archive sizes for {sorted(files ^ sizes.keys())}')
        for name, pair in sizes.items():
            check(isinstance(pair, dict) and set(pair) == {'size', 'unpacked'} and
                  all(type(n) is int and n > 0 for n in pair.values()), f'Invalid byte counts for {name}')
    return files

def store_sizes():
    # Preserve the hand-formatted target definitions. Sparse checkout jobs
    # already include this registry, so --check needs no extra data file.
    text = registry.read_text(encoding='utf8')
    block = '{\n' + ',\n'.join(f'    "{k}": {json.dumps(sizes[k], sort_keys=True)}'
                               for k in sorted(sizes)) + '\n  }'
    if 'sizes' in catalog:
        start = re.search(r'"sizes"\s*:\s*', text).end()
        _, length = json.JSONDecoder().raw_decode(text[start:])
        text = text[:start] + block + text[start+length:]
    else:
        text = text.rstrip()[:-1].rstrip() + ',\n  "sizes": ' + block + '\n}\n'
    check(json.loads(text) == {**catalog, 'sizes': sizes}, 'Check the size table in catalog.json')
    registry.write_text(text, encoding='utf8')

def amount(n, lang):
    value = f'{n / 1_000_000:.2f}'
    return value.replace('.', ',') + ' МБ' if lang == 'ru' else value + ' MB'

def size_label(file, lang):
    if sizes is None:
        return ''
    download = amount(sizes[file]['size'], lang)
    unpacked = amount(sizes[file]['unpacked'], lang)
    return (f' ({download} для скачивания, {unpacked} после распаковки)' if lang == 'ru'
            else f' ({download} download, {unpacked} unpacked)')

def full_note(lang):
    count = catalog.get('fullCoverage')
    if lang == 'ru':
        return ('Full — полностью загруженный Compact. Вместе с графами ядра, библиотек и приложений поставляется двоичный код для выбранной платформы. '
                + (f'Каждая сборка Full содержит один и тот же набор из {count} библиотек Си. ' if count else '') +
                'Заголовки и примеры для других языков доступны в SDK и репозитории.')
    return ('Full is Compact with all modules. It includes the kernel, library and application graphs with native code built '
            'for the selected platform. ' +
            (f'Every Full build includes the same {count} C libraries. ' if count else '') +
            'Get headers and examples for other languages from the SDK or repository.')


def size_note(lang):
    return ('Размер после распаковки — сумма размеров файлов в ZIP или APK (1 МБ = 1 000 000 байт).'
            if lang == 'ru' else
            'Unpacked size is the sum of file sizes inside the ZIP or APK (1 MB = 1,000,000 bytes).')


def compact_targets():
    # Keep processor variants together in the compatibility and download lists.
    families = {}
    for target in targets:
        system = target['name'].split()[0]
        families.setdefault(system, []).append(target)
    return [t for family in families.values() for t in family]


def rows(lang, compact, fallback=False, *, interface=None):
    ru = lang == 'ru'
    def word(k):
        return words[k][0 if ru else 1]
    ordered = compact_targets() if compact else targets
    wasi = wasi_commander()
    for t in ordered:
        for view in views:
            if interface is not None and interface != view:
                continue
            preview = None if compact else t.get('previews', {}).get(view)
            if view not in t and not preview:
                continue
            title = t['name'] + ' · ' + word(view)
            if t.get("display"):
                title += " " + t["display"][view]
            file = preview or t[view]
            notes = [word(t['previewNote']).format(*t.get('wasmCoverage', []))] if preview else []
            if preview and preview == wasi:
                launch = 'Запуск Commander' if ru else 'Start Commander'
                notes.insert(0, 'Commander' if fallback else f'[{launch}](commander-download.{lang}.md#wasm)')
            if compact:
                if 'clients' not in t:
                    continue
                file = t['clients'][view]
            if view == 'terminal' and t.get('note') == 'ndk':
                notes.append('нужна оболочка' if ru else 'requires a shell')
            if not compact and file.endswith(NT4_FULL_SUFFIX):
                notes.append(f'{LIBRARIES} статических библиотек и общая DLL' if ru else
                             f'{LIBRARIES} static libraries and a shared DLL')
            if not compact and t.get('freedosCoverage'):
                notes.append(f'{LIBRARIES} статических библиотек' if ru else f'{LIBRARIES} static libraries')
            if t.get('verification') and not (compact and t['verification'] == 'nt32checks'):
                notes.append(word(t['verification']))
            if file in words:
                row = title + ' — ' + word(file)
            else:
                label = version(file) + ' · ' + title
                row = (f'<a download href="{BASE}{file}">{html.escape(label)}</a>' if fallback
                       else f'[{label}]({BASE}{file})') + size_label(file, lang)
            yield row + ''.join(' · '+n for n in notes)

def groups(lang, compact):
    labels = ('Графические сборки', 'Терминальные сборки') if lang == 'ru' else ('Graphical builds', 'Terminal builds')
    for view, title in zip(views, labels):
        yield view, ('compact' if compact else 'full') + '-' + view, title

def download_list(lang, compact, indent=''):
    if sizes and not compact:
        yield f'{indent}- {full_note(lang)}'
        yield f'{indent}- {size_note(lang)}'
    for view, anchor, title in groups(lang, compact):
        yield f'{indent}- <a id="{anchor}"></a>**{title}**'
        for item in rows(lang, compact, interface=view):
            yield f'{indent}    - {item}'

def languages(lang):
    ru = lang == 'ru'
    def row(name, result):
        return f'| {name} | {result} |'

    def tested(names, python='Python'):
        other = [x for x in adapters if x not in names]
        if not other:
            return f'Все {len(names)}' if ru else f'All {len(names)}'
        if len(other) <= 3:
            return (f'{len(names)} из {len(adapters)} · все, кроме ' if ru else f'{len(names)} of {len(adapters)} · all except ') + ', '.join(other)
        return ', '.join(python if x == 'Python' else x for x in names)

    yield ('| Система и процессор | Проверенные языки |' if ru else
           '| System and processor | Languages tested |')
    yield '| --- | --- |'
    seen = set()
    for t in compact_targets():
        if 'clients' in t and 'sdk' not in t:
            if 'nt4' in t:
                check(set(t['nt4']) <= set(t['tested']), t)
                nt = 'Windows NT 4.0 SP6a · x86'
                yield row(nt, tested(t['nt4'], t.get('python', 'Python')))
                yield row('Windows 11 · 32-разрядная программа' if ru else 'Windows 11 · 32-bit application',
                          tested(t['tested']))
            else:
                yield row(t['name'], tested(t['tested'], t.get('python', 'Python')))
            continue
        if 'sdk' not in t or t['sdk'] in seen:
            continue
        seen.add(t['sdk'])
        name = ' / '.join(x['name'] for x in targets if x.get('sdk')==t['sdk'])
        checked, linked = t['tested'], t.get('linked', [])
        if checked:
            note = tested(checked)
        elif linked:
            note = ('Только сборка с библиотекой · ' if ru else 'Linking only · ') + ', '.join(linked)
        else:
            note = words['notest'][0 if ru else 1]
        if 'note' in t:
            note += ' · ' + words[t['note']][0 if ru else 1]
        if t.get('unavailable'):
            note += (' · недоступны ' if ru else ' · unavailable ') + ', '.join(t['unavailable'])
        yield row(name, note)


def section(text, start, end, lines):
    i = text.index(start)
    j = text.index(end, i+len(start))
    return text[:i] + '\n'.join(lines) + '\n' + text[j:]


def verification_guide(text, ru, wasi, files):
    # A partial release keeps the manifests for unaffected platforms. Group
    # links by the versions in the registry, including subsequent reunifications.
    lang = 'ru' if ru else 'en'
    def checksums(tags):
        def link(tag):
            title = f'контрольные суммы {tag}' if ru else f'{tag} checksums'
            return f'[{title}](downloads/{tag}/SHA256SUMS)'
        return ', '.join(link(tag) for tag in sorted(tags))

    packages = {version(f) for f in files if f != wasi and not f.startswith('LMX-Embedded-')
                and not f.endswith((FREEDOS_SUFFIX, *NT4_SUFFIXES))}
    dos = {version(f) for f in files if f.endswith(FREEDOS_SUFFIX)}
    nt = {version(f) for f in files if f.endswith(NT4_SUFFIXES)}
    sdk = {version(f) for f in files if f.startswith('LMX-Embedded-')}
    full_label = 'Full, Compact и Preview' if ru else 'Full, Compact and Preview'
    sdk_label = 'SDK LMX Embedded' if ru else 'LMX Embedded SDK'
    exceptions, separate = [], {}
    for tag in sorted(dos - packages):
        exceptions.append('FreeDOS')
        separate[tag] = [f'[FreeDOS](commander-download.{lang}.md#freedos)']
    for tag in sorted(nt - packages):
        exceptions.append('Windows NT x86')
        separate.setdefault(tag, []).append(f'[Windows NT x86](commander-download.{lang}.md#nt4)')
    if version(wasi) not in packages:
        exceptions.append('WASM')
        label = 'WASM для Node.js' if ru else 'WASM for Node.js'
        separate.setdefault(version(wasi), []).append(f'[{label}](commander-download.{lang}.md#wasm)')
    conjunction = ' и ' if ru else ' and '
    def listing(items):
        return ', '.join(items[:-1]) + conjunction + items[-1] if len(items) > 1 else items[0]
    qualifier = (' кроме ' if ru else ' except ') + listing(exceptions) if exceptions else ''
    lines = [f'- [{full_label}](index.html?lang={lang}#downloads){qualifier} — {checksums(packages)}.']
    for tag, labels in separate.items():
        lines.append(f'- {listing(labels)} — {checksums([tag])}.')
    lines.append(f'- [{sdk_label}](read.html?doc=language&lang={lang}#compact-sdk) — {checksums(sdk)}.')
    # Retire the original "all packages belong to one release" sentence.
    following = 'В имени SDK' if ru else 'In SDK filenames'
    return section(text, '- [Full, Compact ', following, lines + [''])


def legacy_versions(text, ru, files):
    dos = freedos_version(files)
    nt = nt4_version(files)
    versions = nt if dos == nt else f'(FreeDOS {dos}, Windows NT {nt})'
    title = ('Установка по требованию в Full и Compact' if ru else
             'On-demand installation in Full and Compact')
    text, n = re.subn(r'\*\*' + title + r' [^*\n]+\.\*\*', f'**{title} {versions}.**', text)
    check(n == 1, 'Review FreeDOS and NT installation instructions')
    return text


def wasi_guide(text, ru, release):
    if ru:
        title = 'Экспериментальные сборки'
        lines = [
            f'- **WASM · WASI · Node.js.** В ZIP {release} входят терминальная и графическая версии [Commander](commander.ru.md). Обе программы собраны из тех же исходников LMX, что и версии для Linux. В `programs/commander/` лежат исходники и рецепты сборки.',
            '',
            '<a id="wasm"></a>Распакуйте ZIP целиком и установите Node.js 24. В папке с `commander.mjs` выполните `node commander.mjs --terminal` для запуска в терминале или `node commander.mjs --gui` для запуска в окне. Можно указать две папки для левой и правой панелей, например `node commander.mjs --gui . /tmp`.',
            '',
            'На Linux для окна нужен X11 или XWayland с глубиной цвета 24 бита. Клиент X11 входит в ZIP. Для запуска через Tk установите Python 3 с Tk и задайте `LMX_WASI_WINDOW=tk`. Для встроенной консоли и некоторых операций с файлами нужен Python 3. Для воспроизведения звука нужен один из проигрывателей `paplay`, `aplay` или `ffplay`.',
            '',
            'Сценарий `commander.mjs` загружает `terminal/lmx.wasm` или `window/lmx.wasm` в зависимости от режима. Программы переводит `LMX-Tool/lmx.wasm`. Команда `node LMX-Tool/lmx.mjs --check` строит граф ядра из `core/src` и сверяет его с поставкой. Для самосборки переводчика установите Zig 0.17.1 и выполните `node LMX-Tool/rebuild.mjs`.',
        ]
    else:
        title = 'Experimental builds'
        lines = [
            f'- **WASM · WASI · Node.js.** One ZIP for {release} contains both the terminal and graphical versions of [Commander](commander.en.md). Both use the same LMX sources as the Linux builds. The sources and build recipes are in `programs/commander/`.',
            '',
            '<a id="wasm"></a>Extract the entire ZIP and install Node.js 24. In the folder containing `commander.mjs`, run `node commander.mjs --terminal` for a terminal session or `node commander.mjs --gui` for a window. You can specify the left and right folders, for example `node commander.mjs --gui . /tmp`.',
            '',
            'On Linux, the window requires a 24-bit X11 or XWayland display. The ZIP includes the X11 client. To use Tk, install Python 3 with Tk and set `LMX_WASI_WINDOW=tk`. The embedded shell and some file operations require Python 3. Audio playback requires `paplay`, `aplay` or `ffplay`.',
            '',
            'The `commander.mjs` script loads either `terminal/lmx.wasm` or `window/lmx.wasm` according to the selected mode. The translator is `LMX-Tool/lmx.wasm`. Run `node LMX-Tool/lmx.mjs --check` to translate the kernel from `core/src` and compare the graph with the copy in the ZIP. To rebuild the translator, install Zig 0.17.1 and run `node LMX-Tool/rebuild.mjs`.',
        ]
    following = ('Выполните ' if ru else 'Run ') + '`node abi/full/run.mjs programs/services`'
    text = re.sub(r'\*\*' + title + r'(?: for)? \d+-r\d+\*\*', f'**{title}**', text)
    return section(text, '- **WASM · WASI · Node.js.**', following, lines + [''])


def desktop_guide(path, text, ru):
    """Keep the x86-64 musl and compiler instructions specific to that CPU."""
    if any(ARM64 in t['loader'] for t in targets):
        text = re.sub(r'Linux x86-64(?=, Windows x64| (?:and|or|и|или) macOS)',
                      'Linux (x86-64, ARM64)', text)
        text = text.replace('Для встраивания в Linux x86-64 нужна glibc. Сам Commander использует musl.',
                            'В Linux x86-64 для встраивания нужна glibc, а Commander использует musl. '
                            'В Linux ARM64 и библиотеке, и Commander нужна glibc.')
        text = text.replace('Embedding on Linux x86-64 requires glibc. Commander itself uses musl.',
                            'On Linux x86-64 the library requires glibc and Commander uses musl. '
                            'On Linux ARM64 both the library and Commander require glibc.')
        text = text.replace('В Linux x86-64 для библиотеки нужна glibc.',
                            'В Linux на x86-64 и ARM64 для библиотеки нужна glibc.')
        text = text.replace('The Linux x86-64 library requires glibc.',
                            'The Linux libraries for x86-64 and ARM64 require glibc.')
    if path.name.startswith('commander-download.') and catalog.get('fullCoverage'):
        old = ('Для работы с PostgreSQL, MySQL и MongoDB в DOS потребуется перенести клиентские библиотеки.'
               if ru else 'Running PostgreSQL, MySQL and MongoDB clients on DOS requires a native port.')
        new = (f'В Full есть {LIBRARIES} статических библиотек, в том числе `liblmx_pq.a` и `libmongoc2.a`. '
               'В файле `ABI/FULL/FILES.TXT` указаны их короткие имена для DOS.'
               if ru else f'Full includes {LIBRARIES} static libraries, including `liblmx_pq.a` and `libmongoc2.a`. '
               'See `ABI/FULL/FILES.TXT` for the short DOS filenames.')
        text = text.replace(old, new)
    return text


def render(path, text, files=None):
    if path.suffix == '.html':
        prefix = 'html/' if path.parent == ROOT else ''
        lines = ['      <h3 id="downloads">Full</h3>']
        if sizes:
            lines.append(f'      <p>{full_note("en")}</p>')
            lines.append(f'      <p>{size_note("en")}</p>')
        for view, anchor, title in groups('en', False):
            lines.append(f'      <h4 id="{anchor}">{title}</h4>')
            lines.append('      <ul>')
            lines.extend(f'        <li>{r}</li>' for r in rows('en',False,True,interface=view))
            lines.append('      </ul>')
        lines.append(f'      <p><a id="compact" href="{prefix}language.en.md#compact">Compact · Embedded</a> · '
                     f'<a href="{prefix}verify-downloads.en.md">Verify downloads</a> · '
                     f'<a href="{prefix}language.en.md#adapters">{len(adapters)} language adapters</a></p>')
        return section(text, '    <section><h2>Download LMX</h2>', '      <p><a href="'+prefix+'read.html?doc=commander', ['    <section><h2>Download LMX</h2>']+lines)
    lang = path.name.split('.')[1]
    ru = lang=='ru'
    text = desktop_guide(path, text, ru)
    if path.name.startswith(('commander-download.', 'verify-downloads.')):
        wasi = wasi_commander()
        if not wasi:
            return text
        files = files if files is not None else validate()
        text = legacy_versions(text, ru, files)
        if path.name.startswith('verify-downloads.'):
            return verification_guide(text, ru, wasi, files)
        return wasi_guide(text, ru, version(wasi))
    if path.name.startswith('c-api.'):
        # The opening example compares these two Linux x86-64 downloads.
        linux = next(t for t in targets if 'linux-x86_64-gnu' in t['loader'])
        intro, rest = text.split('<a id="sqlite"></a>', 1)
        for file, url in ((linux['sdk'], f'read.html?doc=language&lang={lang}#compact'),
                          (linux['window'], f'index.html?lang={lang}#downloads')):
            link = r'\[[^\]\n]+\]\(' + re.escape(url) + r'\)'
            pattern = '(' + link + r')(?: \([\d.,]+ (?:МБ|MB) [^()\n]+\))?'
            def current(match):
                label = re.sub(r'\d+(?:-abi1)?-r\d+', version(file), match[1])
                return label + size_label(file, lang)
            intro, count = re.subn(pattern, current, intro)
            check(count == 1, f'Check Linux download example in {path}')
        return intro + '<a id="sqlite"></a>' + rest
    if path.name.startswith('index.'):
        title = ('**Скачать LMX · полные сборки** · [Как проверить архив]' if ru else '**Download LMX · full builds** · [Verify downloads]')
        block = re.search(r'^(\d+)\. <a id="downloads"></a>.*\n(?:    (?:    )?- .*\n)*'
                          r'\d+\. <a id="compact"></a>.*$', text, re.M)
        check(block, f'Missing download list in {path}')
        number = int(block[1])
        full = [f'{number}. <a id="downloads"></a>{title}(verify-downloads.{lang}.md#commander)'] + list(download_list(lang,False,'    '))
        link = 'Скачать LMX Compact для встраивания' if ru else 'Download LMX Compact for embedding'
        full.append(f'{number + 1}. <a id="compact"></a>[{link}](read.html?doc=language&lang={lang}#compact)')
        return text[:block.start()] + '\n'.join(full) + text[block.end():]
    start, end = '<a id="compact-files"></a>', '<a id="access"></a>'
    compact = [start, '']
    compact.extend(download_list(lang, True))
    sdk_title = 'SDK для встраивания' if ru else 'SDKs for embedding'
    compact.extend(['', f'<a id="compact-sdk"></a>**{sdk_title}**', ''])
    for file in dict.fromkeys(t['sdk'] for t in compact_targets() if 'sdk' in t):
        labels = [t['name'] for t in targets if t.get('sdk') == file]
        label = version(file) + ' · ' + ' / '.join(labels)
        compact.append(f'- [{label}]({BASE}{file})' + size_label(file, lang))
    for t in targets:
        if 'standalone' not in t:
            continue
        title = 'Отдельные загрузчики без библиотеки ABI 1' if ru else 'Standalone loaders without an ABI 1 library'
        compact.extend(['', f'**{title}**', ''])
        for view in views:
            file = t['standalone'][view]
            label = ' · '.join([version(file), t['name'], words[view][0 if ru else 1], t['display'][view]])
            compact.append(f'- [{label}]({BASE}{file})' + size_label(file, lang))
    text = section(text, start, end, compact + [''])
    adapter_list = text.split('<a id="adapters"></a>')[1].split('<a id="compact"></a>')[0]
    labels = re.findall(r'^- \*\*(.+?)\*\* · ', adapter_list, re.M)
    labels = [name.split(' · ')[0].replace('Visual Basic .NET','VB.NET') for name in labels]
    check(labels==adapters, f'Check language index in {path}: {labels}')
    anchor = '<a id="adapter-tests"></a>'
    tests = [anchor, '', *languages(lang)]
    return section(text, anchor, '<a id="adapters"></a>', tests + [''])

if __name__ == '__main__':
    args = argparse.ArgumentParser(description=__doc__)
    mode = args.add_mutually_exclusive_group(required=True)
    mode.add_argument('--write',action='store_true')
    mode.add_argument('--check',action='store_true')
    args.add_argument('--sizes', type=Path, help='with --write, import byte counts by archive name into catalog.json')
    opts = args.parse_args()
    if opts.sizes:
        check(opts.write, 'Import sizes with --write')
        sizes = json.loads(opts.sizes.read_text(encoding='utf8'))
        check(isinstance(sizes, dict), 'Expected a JSON object of archive sizes')
    files = validate()
    names = ['index.html','html/index.html','html/index.ru.md','html/index.en.md','html/language.ru.md','html/language.en.md']
    if sizes:
        names += ['html/c-api.ru.md', 'html/c-api.en.md']
    if wasi_commander():
        names += [f'html/{page}.{lang}.md' for page in ('commander-download', 'verify-downloads') for lang in ('ru', 'en')]
    if opts.sizes:
        store_sizes()
    for name in names:
        path = ROOT / name
        old = path.read_text(encoding='utf8')
        new = render(path, old, files)
        if new != old:
            check(opts.write, f'Stale {name}. Run python3 tools/platforms/catalog.py --write')
            path.write_text(new,encoding='utf8')
    if opts.check:
        checksums = inventory()
        check(set(checksums) == files, 'Check the SHA256SUMS manifests')
        for tag in {version(f) for f in files}:
            manifest = ROOT / 'html/downloads' / tag / 'SHA256SUMS'
            rows_for_tag = {f'{digest}  {f}' for f, digest in checksums.items() if version(f) == tag}
            check(manifest.is_file() and set(manifest.read_text(encoding='ascii').splitlines()) == rows_for_tag,
                  f'Check package versions in {manifest}')
    print(f'{len(targets)} targets, {len(list(rows("en",False)))} Full rows, {len(list(rows("en",True)))} Compact rows, {len(adapters)} languages, {len(files)} files')
