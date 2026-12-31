"""Generate the two download lists without making the UI part of a loader target."""
import argparse
import html
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'tools'))
from release_packages import BASE, inventory

catalog = json.loads(Path(__file__).with_suffix('.json').read_text(encoding='utf8'))
targets, adapters = catalog['targets'], catalog['adapters']
views = ('window', 'terminal')
words = {
    'window': ('графика', 'graphics'), 'terminal': ('терминал', 'terminal'),
    'pending': ('в подготовке', 'in preparation'),
    'missing': ('нет сборки', 'no build'),
    'gdi': ('панели GDI проверены в SP6a · i686', 'GDI panels tested on SP6a · i686'),
    'console': ('панели Win32 Console проверены в SP6a · i686', 'Win32 Console panels tested on SP6a · i686'),
    'mir': ('прототип Compact с нативными библиотеками', 'Compact prototype with native libraries'),
    'none': ('нет Embedded', 'no Embedded'),
    'notest': ('проверен состав архива', 'archive contents checked'),
    'gnu': ('библиотека для glibc, загрузчик также для musl', 'glibc library, loader also runs on musl'),
    'ndk': ('без запуска на устройстве', 'no device test'),
    'nt32checks': ('XP SP3 и Windows 7 SP1 в ВМ не проверены', 'XP SP3 and Windows 7 SP1 have not been tested in VMs'),
    'qemu': ('в QEMU', 'under QEMU'),
    # Preview ZIPs are standalone downloads, outside the module loader catalogue.
    'rv64-graphics': ('musl и SDL3 в архиве', 'includes musl and SDL3'),
    'commander-mir': ('musl и библиотеки в архиве', 'bundled musl and libraries'),
    'commander-wasi': ('панели Commander · общий ZIP', 'Commander panels · shared ZIP'),
}

def check(ok, message):
    if not ok:
        raise SystemExit(message)

def version(file):
    found = re.search(r'-(\d+(?:-abi1)?-r\d+)-', file)
    check(found, f'Missing version in {file}')
    return found[1]

def validate():
    seen, files = set(), set()
    check(len(set(adapters)) == len(adapters) > 0, 'Check adapter list')
    for t in targets:
        for key in t['loader']:
            check(key not in seen and not key.endswith(('-window','-terminal')), key)
            seen.add(key)
        check(sum(k in t for k in ('sdk','port','standalone','clients')) == 1, t)
        check('terminal' in t or 'window' in t, t)
        for view, file in t.get('previews', {}).items():
            check(view in views and t.get(view, 'missing') == 'missing', t)
            check(t.get('previewNote') in words and
                  re.fullmatch(r'LMX-Preview-\d+-r\d+-[a-z0-9_-]+\.zip', file), file)
            files.add(file)
        if 'sdk' in t:
            check(t['sdk'].startswith('LMX-Embedded-') and t['loader'] and
                  re.fullmatch(r'\d+-r\d+', t['compact']), t)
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
                check(set(t['display']) == set(t['clients']) == set(views), t)
                client = t['clients'][view]
                check(client == file.replace('LMX-', 'LMX-Compact-', 1), client)
                files.add(client)
            if 'standalone' in t:
                loader = t['standalone'][view]
                check(loader == file.replace('LMX-', 'LMX-Loader-', 1), loader)
                files.add(loader)
    return files

def rows(lang, compact, fallback=False, *, interface=None):
    ru = lang == 'ru'
    def word(k):
        return words[k][0 if ru else 1]
    for t in targets:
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
            notes = [word(t['previewNote'])] if preview else []
            if compact:
                if 'sdk' in t and file in words and file != 'pending':
                    yield title + (' — нет оконного модуля' if ru and view=='window' else
                                   ' — нет терминального модуля' if ru else
                                   ' — no window module' if view=='window' else ' — no terminal module')
                    continue
                if 'standalone' in t:
                    continue
                if 'clients' in t:
                    file = t['clients'][view]
                    library = {'windows-i686': 'lmx.dll', 'freedos-i386': 'LIBLMX.A'}.get(t['loader'][0])
                    notes.append(library + ' · ABI 1' if library else 'ABI 1')
                elif 'sdk' in t:
                    if file == 'pending':
                        notes.append('Commander в подготовке' if ru else 'Commander in preparation')
                    file = t['sdk']
                    if t.get('note') == 'ndk' and view == 'terminal':
                        notes.append('общий SDK, Terminal отдельно в Full' if ru else 'shared SDK, separate Terminal ZIP under Full')
                    else:
                        notes.append('Compact APK ' + t['compact'] if t.get('note')=='ndk' else 'ABI 1')
                else:
                    file = t['port']
                    notes.append(word('none'))
            if not compact and view == 'terminal' and t.get('note') == 'ndk':
                notes.append('нужна оболочка' if ru else 'requires a shell')
            if t.get('verification'):
                notes.append(word(t['verification']))
            if file in words:
                row = title + ' — ' + word(file)
            else:
                label = version(file) + ' · ' + title
                row = (f'<a download href="{BASE}{file}">{html.escape(label)}</a>' if fallback
                       else f'[{label}]({BASE}{file})')
            yield row + ''.join(' · '+n for n in notes)

def groups(lang, compact):
    labels = ('Графические сборки', 'Терминальные сборки') if lang == 'ru' else ('Graphical builds', 'Terminal builds')
    for view, title in zip(views, labels):
        yield view, ('compact' if compact else 'full') + '-' + view, title

def download_list(lang, compact, indent=''):
    for view, anchor, title in groups(lang, compact):
        yield f'{indent}- <a id="{anchor}"></a>**{title}**'
        for item in rows(lang, compact, interface=view):
            yield f'{indent}    - {item}'

def languages(lang):
    ru = lang == 'ru'
    seen = set()
    for t in targets:
        if 'clients' in t:
            def native(names):
                return ', '.join(t.get('python', name) if name == 'Python' else name for name in names)
            if 'nt4' in t:
                check(set(t['nt4']) <= set(t['tested']), t)
                yield '- **' + t['name'] + ' · NT 4.0 SP6a** · ' + native(t['nt4'])
                yield '- **Windows 11 · WOW64 (x86)** · ' + ', '.join(t['tested'])
            else:
                yield '- **' + t['name'] + '** · ' + native(t['tested'])
            continue
        if 'sdk' not in t or t['sdk'] in seen:
            continue
        seen.add(t['sdk'])
        name = ' / '.join(x['name'] for x in targets if x.get('sdk')==t['sdk'])
        checked, linked = t['tested'], t.get('linked', [])
        other = [x for x in adapters if x not in checked]
        if not other:
            note = f'запущены все {len(checked)}' if ru else f'all {len(checked)} tested'
        elif len(other) <= 3:
            note = ('запущены все, кроме ' if ru else 'all tested except ') + ', '.join(other)
        elif checked:
            note = ('проверены ' if ru else 'tested ') + ', '.join(checked)
        elif linked:
            note = ('проверена линковка ' if ru else 'linked ') + ', '.join(linked)
        else:
            note = words['notest'][0 if ru else 1]
        if 'note' in t:
            note += ' · ' + words[t['note']][0 if ru else 1]
        if t.get('unavailable'):
            note += (' · недоступны ' if ru else ' · unavailable ') + ', '.join(t['unavailable'])
        yield f'- **{name}** · {note}'

def section(text, start, end, lines):
    i = text.index(start)
    j = text.index(end, i+len(start))
    return text[:i] + '\n'.join(lines) + '\n' + text[j:]

def render(path, text):
    if path.suffix == '.html':
        prefix = 'html/' if path.parent == ROOT else ''
        lines = ['      <h3 id="downloads">Full</h3>']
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
    info = '[Адаптеры и результаты проверок](#embedded)' if ru else '[Adapters and test results](#embedded)'
    heading = ('**Компактные сборки**' if ru else '**Compact builds**')
    intro = ('Compact содержит библиотеку LMX с ABI 1, заголовки, исходники адаптеров и загрузчик модулей. В обоих вариантах Windows NT x86 используется одна и та же `lmx.dll`, в обоих вариантах FreeDOS — одна и та же `LIBLMX.A`. Выберите интерфейс загрузчика. На остальных платформах ссылки на Embedded ведут к общему комплекту для обоих интерфейсов.'
             if ru else 'Compact includes the LMX ABI 1 library, headers, adapter sources and module loader. Both Windows NT x86 ZIPs share `lmx.dll`. Both FreeDOS ZIPs share `LIBLMX.A`. Pick the loader interface. On other platforms the Embedded links point to a shared kit for both interfaces.')
    compact = [f'<a id="compact"></a>{heading} · {info} · [SHA-256](verify-downloads.{lang}.md#commander)',
               '', intro, ''] + list(download_list(lang,True))
    for t in targets:
        if 'standalone' not in t:
            continue
        title = 'Отдельные загрузчики без библиотеки ABI 1' if ru else 'Standalone loaders without an ABI 1 library'
        compact.extend(['', f'**{title}**', ''])
        for view in views:
            file = t['standalone'][view]
            label = ' · '.join([version(file), t['name'], words[view][0 if ru else 1], t['display'][view]])
            compact.append(f'- [{label}]({BASE}{file})')
    text = section(text, '<a id="compact"></a>', '<a id="author"></a>', compact + [''])
    adapter_list = text.split('<a id="adapters"></a>')[1].split('<a id="compact"></a>')[0]
    labels = re.findall(r'^- \*\*(.+?)\*\* · ', adapter_list, re.M)
    labels = [name.split(' · ')[0].replace('Visual Basic .NET','VB.NET') for name in labels]
    check(labels==adapters, f'Check language index in {path}: {labels}')
    return section(text, '<a id="adapter-tests"></a>', '<a id="adapters"></a>', ['<a id="adapter-tests"></a>', *languages(lang), ''])

if __name__ == '__main__':
    args = argparse.ArgumentParser(description=__doc__)
    mode = args.add_mutually_exclusive_group(required=True)
    mode.add_argument('--write',action='store_true')
    mode.add_argument('--check',action='store_true')
    opts = args.parse_args()
    files = validate()
    for name in ('index.html','html/index.html','html/index.ru.md','html/index.en.md','html/language.ru.md','html/language.en.md'):
        path = ROOT / name
        old = path.read_text(encoding='utf8')
        new = render(path,old)
        if new != old:
            check(opts.write, f'Stale {name}. Run python3 tools/platforms/catalog.py --write')
            path.write_text(new,encoding='utf8')
    if opts.check:
        check(set(inventory()) == files, 'Check the SHA256SUMS manifests')
    print(f'{len(targets)} targets, {len(list(rows("en",False)))} Full rows, {len(list(rows("en",True)))} Compact rows, {len(adapters)} languages, {len(files)} files')
