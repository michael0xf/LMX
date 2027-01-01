#!/usr/bin/env python3
"""Audit a native Full image before packaging. Run in the linker's working directory.

Use GNU ld -Map=..., ld.lld -Map=... or Apple ld -map ... and keep the
unstripped image. Pass the original archives, plus any separate adapter objects.
--inputs reads one literal path per line. --required-exports takes one native
API name per line (C spelling on Darwin). --after verifies the shipped image.
The archive inventory is supplied independently of the linker map.
"""
import argparse
from collections import Counter
from functools import lru_cache
from hashlib import sha256
import json
import os
from pathlib import Path
import re
import struct
import subprocess
import sys


def run(tool, *args):
    p = subprocess.run([tool, *args], env=dict(os.environ, LC_ALL='C'),
                       text=True, encoding='utf-8', errors='replace', capture_output=True)
    # Some versions of nm return 0 when they cannot inspect an archive member.
    diagnostics = [s for s in p.stderr.splitlines() if s and not s.endswith('no symbols')]
    if p.returncode or diagnostics:
        raise ValueError(f'{tool} {args[-1]} ({p.returncode}): {p.stderr[:1200]}')
    return p.stdout.splitlines()


@lru_cache(maxsize=16384)
def canonical(name):
    return os.path.normcase(os.path.realpath(name))


member = re.compile(r'^(.+?\.(?:a|lib))\(([^()]+)\)', re.I)


def identity(s):
    m = member.match(s)
    if m:
        return canonical(m[1]), m[2]
    return canonical(s), ''


def map_entries(path):
    """Count loaded objects, never mentions in cross references or discarded input."""
    loaded = Counter()
    text_sections = Counter()
    indexed = {}
    sec = ''
    mode = ''
    discarded = []
    section = ''
    with open(path, encoding='utf-8', errors='replace') as f:
        for line in f:
            line = line.rstrip()
            if line.startswith('Archive member included'):
                mode = 'bfd'
                section = 'members'
            elif line == 'Discarded input sections':
                section = 'discard'
            elif line == 'Linker script and memory map':
                mode = 'bfd'
                section = 'live'
            elif re.match(r'^\s*VMA\s+LMA\s+Size\s+Align\s+Out\s+In\s+Symbol', line):
                mode = 'lld'
            elif line.startswith('# Object files:'):
                mode = 'ld64'
                section = 'members'
            elif mode == 'ld64' and line.startswith('# Dead Stripped Symbols'):
                section = 'discard'
            elif mode == 'ld64' and section == 'members':
                m = re.match(r'\[\s*(\d+)\]\s+(.+)', line)
                if m:
                    indexed[m[1]] = identity(m[2])
                    loaded[indexed[m[1]]] += 1
            elif mode == 'ld64' and section == 'discard':
                m = re.search(r'<<dead>>\s+0x[\da-fA-F]+\s+\[\s*(\d+)\]\s+(.+)', line)
                if m:
                    discarded.append((indexed[m[1]], m[2]))
            elif mode == 'lld':
                # LLD lists section contributions. GCC and clang emit one
                # plain .text per C object, even with -ffunction-sections.
                # Count that contribution to distinguish duplicate basenames.
                m = re.match(r'^\s*(?:[0-9a-fA-F]+\s+){4}(.+):\((.+)\)$', line)
                if m:
                    key = identity(m[1])
                    if m[2] == '.text':
                        text_sections[key] += 1
                    loaded[key] = max(1, text_sections[key])
            elif mode == 'bfd':
                if section == 'members':
                    if line and not line[0].isspace():
                        if member.match(line):
                            loaded[identity(line)] += 1
                        else:
                            section = ''
                elif section == 'live' and line.startswith('LOAD '):
                    loaded[identity(line[5:].strip())] += 1
                elif section == 'discard':
                    # GNU ld also drops zero-length sections and bookkeeping.
                    # Only flag non-empty discarded code or program data.
                    m = re.match(r'^ (\.[^ ]+)', line)
                    if m:
                        sec = m[1]
                    elif not line.startswith(' '):
                        sec = ''
                    m = re.search(r'0x[\da-f]+\s+0x([\da-f]+)\s+(.+)', line)
                    if m and int(m[1], 16) and re.match(r'^\.(?:text|data|bss|rodata|rdata)(?:[.$]|$)', sec):
                        discarded.append((identity(m[2]), sec))
    if not mode:
        raise ValueError('Unrecognized link map')
    return mode, loaded, discarded


def symbols(nm, path, fmt, inputs=False, dynamic=False):
    # -g only on input. A retained private function can have a local binding
    # after version scripting, visibility rules or the final executable link.
    if fmt == 'Mach-O' and inputs:
        names = set()
        for line in run(nm, '-m', '-g', path):
            # Apple nm may put one or more flags after "external", e.g.
            # "[cold func]" and "[no dead strip]". Audit the symbol itself.
            m = re.search(r'^[0-9a-fA-F]+\s+\([^)]+\).*\bexternal\s+'
                          r'(?:\[[^]]+\]\s+)*(\S+)', line)
            if m and 'weak external ' not in line:
                names.add(m[1].removeprefix('_'))
        return names
    flags = ['-P']
    if inputs:
        flags.append('-g')
    if dynamic:
        flags.append('-D')
    names = set()
    for line in run(nm, *flags, path):
        # POSIX output marks undefined symbols with U or lower-case w/v.
        # Weak definitions are eligible as final exports but not obligations.
        m = re.match(r'^(.+?)\s+([a-zA-Z])\s+([0-9a-fA-F]+)(?:\s|$)', line)
        if not m:
            continue
        name, kind = m[1], m[2]
        if kind not in ('ABCDGIRSTi' if inputs else 'ABCDGIRSTabcdgirstVW'):
            continue
        if fmt == 'Mach-O':
            name = name.removeprefix('_')
        elif fmt == 'ELF' and not inputs:
            name = name.split('@@', 1)[0]
        names.add(name)
    return names


def exports(args, path, fmt):
    if fmt == 'ELF':
        return symbols(args.nm, path, fmt, dynamic=True)
    if fmt == 'Mach-O':
        lines = run(args.objdump, '--macho', '--exports-trie', path)
        return {m[1].removeprefix('_') for line in lines
                if (m := re.match(r'^\s*0x[\da-fA-F]+\s+(\S+)', line))}
    # PE symbol tables include private entries, only named exports are
    # candidates for GetProcAddress. Support GNU and LLVM objdump.
    result = set()
    active = ''
    for line in run(args.objdump, '-p', path):
        if '[Ordinal/Name Pointer] Table' in line:
            active = 'gnu'
        elif line.startswith('Export Table:'):
            active = 'llvm'
        elif not line.strip():
            active = ''
        elif active == 'gnu':
            m = re.match(r'\s*\[\s*\d+\]\s+(?:\+base\[\s*\d+\]\s+\w+\s+)?(\S+)', line)
            if m:
                result.add(m[1])
        elif active == 'llvm':
            m = re.match(r'\s*\d+\s+0x[\da-fA-F]+\s+(\S+)', line)
            if m:
                result.add(m[1])
    return result


def pe_duplicate_data(objdump, path, final):
    """Match COFF link-once data by object, section and retained COMDAT name.

    MinGW emits pointers, TLS descriptors and SDK GUIDs in many units. GNU
    ld lists even required duplicate removal as discarded input. Never exempt
    code, ordinary data, or a COMDAT whose definition vanished from the PE.
    """
    duplicates = Counter()
    obj = ''
    section = ''
    for line in run(objdump, '-h', path):
        header = re.match(r'^(.+):\s+file format ', line)
        if header:
            obj = header[1]
        entry = re.match(r'^\s*\d+\s+(\.(?:rdata|data)\$\S+)\s+', line)
        if section:
            comdat = re.search(r'LINK_ONCE_\w+ \(COMDAT (\S+) \d+\)', line)
            if comdat and comdat[1] in final and section.split('$', 1)[1] == comdat[1]:
                duplicates[f'{obj} {section}'] += 1
        section = entry[1] if entry else ''
    return duplicates


def image(path):
    """Read section offsets directly. A stripped image need not have any symbols."""
    data = Path(path).read_bytes()

    def unpack(layout, offset):
        return struct.unpack_from('<' + layout, data, offset)

    sections = {}

    def section(name, offset, size):
        if name in ('.text', '.rodata', '.data', '.rdata', '__text', '__data', '__const', '__cstring') and size:
            if offset + size > len(data):
                raise ValueError(f'Truncated {name} in {path}')
            sections.setdefault(name, []).append(sha256(data[offset:offset + size]).hexdigest())

    if data.startswith(b'\x7fELF') and data[5] == 1:
        fmt = 'ELF'
        wide = data[4] == 2
        base, = unpack('Q' if wide else 'I', 40 if wide else 32)
        stride, count, names = unpack('HHH', 58 if wide else 46)

        def elf_span(i):
            return unpack('QQ' if wide else 'II', base + i*stride + (24 if wide else 16))

        strings, size = elf_span(names)
        for i in range(count):
            start, = unpack('I', base + i*stride)
            name = data[strings+start:data.index(b'\0', strings+start, strings+size)]
            section(name.decode('ascii', 'replace'), *elf_span(i))
    elif data.startswith(b'MZ'):
        fmt = 'PE'
        pe, = unpack('I', 60)
        if data[pe:pe+4] != b'PE\0\0':
            raise ValueError(f'Expected PE image in {path}')
        count, headers = unpack('H12xH', pe+6)
        for i in range(count):
            name, virtual, size, offset = unpack('8sI4xII', pe+24+headers+40*i)
            section(name.rstrip(b'\0').decode('ascii', 'replace'), offset, min(size, virtual))
    elif data.startswith(b'\xcf\xfa\xed\xfe'):
        fmt = 'Mach-O'
        pos = 32
        for _ in range(unpack('I', 16)[0]):
            cmd, size = unpack('II', pos)
            if cmd == 0x19:  # LC_SEGMENT_64
                for i in range(unpack('I', pos+64)[0]):
                    name, length, offset = unpack('16s24xQI', pos+72+i*80)
                    section(name.rstrip(b'\0').decode('ascii', 'replace'), offset, length)
            pos += size
    else:
        raise ValueError(f'Unsupported format in {path}, audit each target architecture separately')
    if not ('.text' in sections or '__text' in sections):
        raise ValueError(f'No code section in {path}')
    return fmt, sections


def lines(paths):
    for path in paths:
        for s in Path(path).read_text(encoding='utf-8').splitlines():
            if s.strip() and not s.lstrip().startswith('#'):
                yield s.strip()


def audit(args):
    files = args.files + list(lines(args.inputs))
    if not files or len(files) != len({canonical(p) for p in files}):
        raise ValueError('Expected a non-empty list of unique inputs')
    fmt, sections = image(args.binary)
    mode, loaded, discarded = map_entries(args.map)
    if (mode == 'ld64') != (fmt == 'Mach-O'):
        raise ValueError(f'{mode} map does not match {fmt} image')
    final = symbols(args.nm, args.binary, fmt)
    public = exports(args, args.binary, fmt)
    required = set(lines(args.required_exports))
    if args.required_exports and not required:
        raise ValueError('Empty required export manifest')
    report = dict(binary=args.binary, format=fmt, linker=mode, archives=0, objects=0, mapped=0,
                  archiveObjects=0, expectedArchives=args.expect_archives,
                  sections=sections, exports=len(public), requiredExports=len(required),
                  missingExports=sorted(required-public), libraries=[])
    all_strong = set()
    for path in files:
        archive = path.lower().endswith(('.a', '.lib'))
        report['archives'] += int(archive)
        objects = run(args.ar, 't', path) if archive else ['']
        if archive and fmt == 'Mach-O':
            # BSD ar may include its own index in the listing.
            objects = [o for o in objects if o not in ('__.SYMDEF', '__.SYMDEF SORTED',
                                                       '__.SYMDEF_64', '__.SYMDEF_64 SORTED')]
        if archive:
            report['archiveObjects'] += len(objects)
        expected = Counter((canonical(path), obj) for obj in objects)
        missing = [name or path for _, name in (expected-loaded).elements()]
        lost = [f'{name} {sec}' for (base, name), sec in discarded if base == canonical(path)]
        coalesced = []
        if fmt == 'PE' and lost and archive:
            confirmed = Counter(lost) & pe_duplicate_data(args.objdump, path, final)
            coalesced = list(confirmed.elements())
            lost = list((Counter(lost) - confirmed).elements())
        strong = symbols(args.nm, path, fmt, inputs=True)
        absent = sorted(strong-final)
        row = dict(path=path, objects=len(objects), mapped=len(objects)-len(missing),
                   strong=len(strong), exported=len(strong & public),
                   missingObjects=missing, missingSymbols=absent, discarded=lost,
                   ok=bool(objects) and not (missing or absent or lost))
        if coalesced:
            row['coalescedData'] = coalesced
        report['objects'] += len(objects)
        report['mapped'] += row['mapped']
        report['libraries'].append(row)
        all_strong.update(strong)
    report.update(strong=len(all_strong), missing=len(all_strong-final),
                  internalOnly=sorted((all_strong & final)-public))
    if args.after:
        report['sectionsMatch'] = image(args.after) == (fmt, sections)
        report['exportsMatch'] = exports(args, args.after, fmt) == public
    report['ok'] = bool(all_strong) and all(row['ok'] for row in report['libraries']) and (
        args.expect_archives is None or report['archives'] == args.expect_archives
    ) and not report['missingExports'] and report.get('sectionsMatch', True) and report.get('exportsMatch', True)
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ['binary', 'map', 'output']:
        parser.add_argument('--'+name, required=True)
    parser.add_argument('--after')
    parser.add_argument('--expect-archives', type=int)
    for name in ['inputs', 'required-exports']:
        parser.add_argument('--'+name, action='append', default=[])
    for tool in ['ar', 'nm', 'objdump']:
        parser.add_argument('--'+tool, default=os.getenv(tool.upper(), tool))
    parser.add_argument('files', nargs='*')
    args = parser.parse_args()
    try:
        report = audit(args)
    except (OSError, ValueError, struct.error, KeyError, IndexError) as e:
        report = dict(ok=False, error=str(e))
    Path(args.output).write_text(json.dumps(report, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
    print(json.dumps({k: v for k, v in report.items() if k not in ('libraries', 'internalOnly', 'sections')}))
    return 0 if report['ok'] else 1


if __name__ == '__main__':
    sys.exit(main())
