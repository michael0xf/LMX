"""Run Regex fixture inputs on the two book roots, preserving receiver declarations."""
import argparse
import json
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from receivers import closure, TEXT, probe, ROOT, LIB

TESTS = LIB / 'tests/regex'
ROWS = {entry['id']: entry for entry in json.loads((TESTS / 'fixtures.json').read_text())['fixtures']}
PUBLIC = dict(re.findall(r'^\s*(\w+) :@ @\((Rx\w+\\\w+)\)', (LIB / 'src/public.lmx').read_text(), re.M))
CASES = ('span', 'value_address', 'value_array', '20', '03', 'has_prefix', 'has_suffix',
         'has_prefix_encoding', 'has_suffix_encoding', 'text_equal')


def program(body, extra=()):
    groups = list(extra)

    def by_path(match):
        name = match[0]
        if name in PUBLIC:
            path = PUBLIC[name]
            groups.append(path.split('\\')[0])
            return path
        if name in ('emptyPattern', 'neverPattern'):
            groups.append(name)
        return name

    body = re.sub(r'"(?:\\.|[^"\\])*"|(?<![\\\w])\w+(?=\()|\b(?:emptyPattern|neverPattern)\b',
                  by_path, body)
    order = dict.fromkeys(dep for key in groups for dep in closure(key))
    return ''.join(TEXT[key] + '\n\n' for key in order) + probe(body.strip().splitlines())


def fixture(key):
    entry = ROWS[key]
    source = (TESTS / entry['source']).read_text()
    lines = [line for line in source.splitlines() if line and not line.startswith('#')]
    return lines, entry['expected'].split(';')[0]


def text_equal():
    cases = json.loads((LIB / 'tests/standard_text_numeric_cases.json').read_text())['cases']
    rows = {case['id']: case for case in cases}
    lines = []
    for i, key in enumerate(('TN_EQ_EMPTY', 'TN_EQ_CASE', 'TN_EQ_NORM'), 1):
        row = rows[key]
        view = re.fullmatch(r'matches\((byteText|utf8Text)\(first\), second\)', row['operation'])
        if not view:
            raise ValueError(row['operation'])
        lines.append('# ' + key)
        for name in ('first', 'second'):
            literal = json.dumps(row['inputs'][name], ensure_ascii=False)
            lines.append(f'{name}{i} :[]char {literal}')
        lines.append(f'view{i} :@ {view[1]}(@first{i})')
        lines.append(f'if: matches(view{i} @second{i}) != {row["expected"]}')
        lines.append(f'    return: {i}')
    return program('\n'.join(lines + ['return: 42']))


def build(key):
    if key == 'text_equal':
        return text_equal()

    if key == 'value_address':
        # Keep Match before FxThrows on both revisions. Only the throws line differs.
        return program(r"""
if: @(RxMatchedValue\matchedValue) = 0
    return: 1
return: 42""", ('Match', 'RxMatchedValue'))

    if key == 'value_array':
        # A separate array-domain projection with the first range of fixture 03.
        lines, expected = fixture('03')
        given = re.search(r'utf8Text\(("[^"]*")\)', '\n'.join(lines))[1]
        if expected != '("a", "ab")':
            raise ValueError(expected)
        return program(rf"""
input :[]char {given}
RxSourceDomain\slice := @(RxArraySourceSlice\copyValue)
RxPreparedSource\units := @input
RxPreparedSource\view := @input
RxPreparedSource\domain := @RxSourceDomain
Match\source := @input
Match\prepared := @RxPreparedSource
Match\begin := 0
Match\end := 1
part :@ matchedValue(@Match)
view :@[]char (cast: (@[]char) part)
copyText :[]char view@
if: length(copyText) != 1 || copyText[0] != 'a'
    return: 1
return: 42""", ('RxArraySourceSlice',))

    lines, expected = fixture('20' if key == 'span' else key)
    if key in ('20', 'span'):
        if expected != '[1,2) with source retained':
            raise ValueError(expected)
        if key == 'span':
            # Only the Match fields read by this projection. No matching is claimed.
            given = re.search(r'utf8Text\(("[^"]*")\)', lines[0])[1]
            start = rf"""input :[]char {given}
view :@ @input
RxPreparedSource\view := view
Match\source := view
Match\prepared := @RxPreparedSource
Match\begin := 1
Match\end := 2
held :@Match @Match"""
        else:
            if lines[-1] != r'matchedSpan(result\value)':
                raise ValueError(lines[-1])
            start = lines[0] + r"""
if: result\present = 0
    return: 3
held :@Match result\value
view :@ held\source"""
        return program(start + r"""
span :@Span (cast: (@Span) matchedSpan(held))
if: span\begin != 1 || span\end != 2
    return: 1
if: span\source != view || span\prepared != held\prepared
    return: 2
return: 42""")

    if key == '03':
        if expected != '("a", "ab")' or lines[-1] != r'(matchedValue(first\value); matchedValue(whole\value))':
            raise ValueError(expected)
        return program('\n'.join(lines[:-1]) + r"""
if: first\present = 0 || whole\present = 0
    return: 3
a :@[]char matchedValue(first\value)
b :@[]char matchedValue(whole\value)
if: length(a@) != 1 || a@[0] != 'a'
    return: 1
if: length(b@) != 2 || b@[0] != 'a' || b@[1] != 'b'
    return: 2
return: 42""")
    if key.endswith('_encoding'):
        if expected != 'PatternEncoding':
            raise ValueError(expected)
        return program('\n'.join(lines) + """
return: 1
catch:
    PatternEncoding:
        return: 42""")

    # Test every item of the fixture tuple in its original order.
    names = lines.pop().strip('()').split('; ')
    values = [int(s) for s in expected.strip('()').split(', ')]
    if len(names) != len(values):
        raise ValueError(key)
    for i, (name, value) in enumerate(zip(names, values), 1):
        lines.extend([f'if: {name} != {value}', f'    return: {i}'])
    return program('\n'.join(lines + ['return: 42']))


def label(key):
    if key == 'value_address':
        declaration = TEXT['RxMatchedValue'].split('    matchedValue:', 1)[1]
        state = 'with_throws' if r'throws: copy(@(FxThrows\pattern))' in declaration else 'without_throws'
        return f'{key} ({state})'
    return key


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--show', action='store_true')
    parser.add_argument('--lm3', type=Path, help='run only the LM3 interpreter')
    parser.add_argument('cases', nargs='*')
    args = parser.parse_args()
    names = args.cases or CASES
    if not set(names) <= set(CASES):
        parser.error('choose from ' + ', '.join(CASES))
    if args.show:
        for key in names:
            print(build(key))
        return
    if args.lm3:
        passed = True
        for key in names:
            with TemporaryDirectory() as tmp:
                path = Path(tmp) / 'probe.lm3'
                path.write_text(build(key))
                result = subprocess.run([args.lm3.resolve()], cwd=tmp, input=str(path) + '\n',
                                        stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                                        timeout=65, text=True)
                print(label(key), 'LM3', result.returncode, result.stdout.strip(), sep='\t', flush=True)
                if result.returncode or result.stdout.strip() != '42':
                    passed = False
        return int(not passed)
    sys.path.insert(0, str(ROOT / 'dev/k3-work/astra-web/books'))
    import check as book
    passed = True
    for key in names:
        source = build(key)
        for path, entry in (('direct', book.DIRECT), ('letter', book.LETTER)):
            result = book.run_one(source, entry, False)
            print(label(key), path, result, sep='\t', flush=True)
            if result != '42':
                passed = False
    return int(not passed)


if __name__ == '__main__':
    sys.exit(main())
