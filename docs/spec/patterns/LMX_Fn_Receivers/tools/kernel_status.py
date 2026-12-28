#!/usr/bin/env python3
"""Probe each catalogue path with Tool and the LM3 interpreter.

Tool takes the address to request C for the method. The interpreter calls the
same path with local synthetic data. The calls do not assert API behaviour.
"""
import argparse
import csv
from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile

from assemble import PARTS, ROOT


RECIPE = 'recipe:\n    program: examples\n    product: "lmx.c"\n    checks:\n'
GROUP = re.compile(r'^([A-Za-z_]\w*)\s*:(?::|(?=\s*(?:#|$)))', re.MULTILINE)
TOKEN = re.compile(r"""\#[^\n]*|"(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*'|`[^`]*`|[A-Za-z_]\w*""")
PROBE = 'AstraKernelStatus:\n    return: int\n    run:\n{body}\n'
ENTRY = 'AstraKernelStatus\\run()\n'


def declarations():
    """Keep original top-level declarations, in the existing assembly order."""
    groups = {}
    paths = [name for name in PARTS if name.startswith('src/')]
    if set(paths) != {file.relative_to(ROOT).as_posix() for file in (ROOT / 'src').rglob('*.lmx')}:
        raise ValueError('assembly list differs from src')
    for name in paths:
        source = (ROOT / name).read_text(encoding='utf-8')
        starts = list(GROUP.finditer(source))
        for index, match in enumerate(starts):
            end = starts[index + 1].start() if index + 1 < len(starts) else len(source)
            group = match[1]
            if group in groups:
                raise ValueError(f'repeated top-level declaration {group} in {name}')
            groups[group] = source[match.start():end].rstrip() + '\n'
    # An identifier can refer to a top-level declaration, even in a TYPE or
    # copied declaration. This lexical closure may keep extra groups.
    dependencies = {
        group: (set(TOKEN.findall(source)) & groups.keys()) - {group}
        for group, source in groups.items()
    }
    return groups, dependencies


def closure(groups, dependencies, root):
    needed = set()
    pending = [root]
    while pending:
        group = pending.pop()
        if group not in needed:
            needed.add(group)
            pending.extend(dependencies[group] - needed)
    return '\n'.join(source for group, source in groups.items() if group in needed), len(needed)


def run(args, cwd, timeout, stdin=None):
    try:
        result = subprocess.run(args, cwd=cwd, input=stdin or '', text=True,
                                encoding='utf-8', errors='replace',
                                capture_output=True, timeout=timeout)
    except subprocess.TimeoutExpired as late:
        parts = [x.decode('utf-8', 'replace') if isinstance(x, bytes) else (x or '') for x in (late.stdout, late.stderr)]
        tail = [line.strip() for line in ''.join(parts).splitlines() if line.strip()][-3:]
        return 'timeout', f'{timeout}s elapsed; last lines: ' + ' | '.join(tail)
    output = (result.stdout + result.stderr).splitlines()
    return str(result.returncode), '\n'.join(output)


def first_refusal(log):
    # a `warning:` line is a diagnostic of a method that translates; the refusal is the first line that is not one
    lines = [line.strip() for line in log.splitlines() if line.strip() and 'warning:' not in line]
    if len(lines) >= 2 and lines[1].startswith('in '):
        return f'{lines[0]} [{lines[1]}]'
    return lines[0] if lines else ''


def has_definition(c_file, path):
    if not c_file.is_file():
        return False
    source = c_file.read_text(encoding='utf-8')
    if path is None:
        return '/*@ definition' in source
    group, method = path.split('\\', 1)
    # C rows record the owner twice. The second owner can contain a
    # specialization such as lmw_int_FxIdentity for a computed input type.
    start = re.escape(json.dumps(f'lm_program__{group}\\')[1:-1])
    end = re.escape(json.dumps('\\' + method.strip('`'))[1:-1])
    return any(
        # the kernel ends the mark in three ways: `SYM*/`, `SYM graph*/`, `SYM free*/`
        re.search(r'/\*@ definition ' + symbol + r'(?: \w+)?\*/', source)
        for symbol in re.findall(r'\{(\w+), \d+, "' + start + r'[^"\\]+' + end + '"', source)
    )


def probe(tool, runner, graph, translated_body, interpreted_body, timeout, path=None):
    with tempfile.TemporaryDirectory(prefix='lmx-fn-status-') as tmp:
        root = Path(tmp)
        (root / 'examples').mkdir()
        product = root / 'product'
        product.mkdir()
        recipe = root / 'recipe.lm2'
        recipe.write_text(RECIPE, encoding='utf-8')
        program = root / 'case.lm2'
        program.write_text(graph + '\n' + PROBE.format(body=translated_body) + ENTRY,
                           encoding='utf-8')
        code, log = run([tool, recipe, root, program, product], root, timeout)
        if code == '0':
            # Tool can leave a method for the interpreter while emitting C for
            # the caller. Require a definition for the addressed method too.
            translation = 'C' if has_definition(product / 'lmx.c', path) else 'no matching C definition'
        else:
            translation = first_refusal(log)
        script_file = root / 'case.lm3'
        script_file.write_text(graph + '\n' + PROBE.format(body=interpreted_body),
                               encoding='utf-8')
        interpreted, reply = run([runner], root, timeout, f'{script_file}\n')
        return code, translation, interpreted, first_refusal(reply)


def catalogue():
    for operation in json.loads((ROOT / 'catalog.json').read_text(encoding='utf-8')):
        for variant in operation['variants']:
            yield operation['name'], variant


def arguments(variant):
    values = []
    for declaration in variant['implementation_contract']['declared_inputs']:
        left, _, right = declaration.partition(':')
        type_name = (right if left.endswith(' ') else left).split()[0]
        if type_name == '[]char':
            value = '""'
        elif type_name == '@':
            value = '@fixture'
        elif type_name == 'lmx':
            value = '@int'
        else:
            value = '0'
        values.append(value)
    return ' '.join(values)


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('tool', type=Path)
    cli.add_argument('runner', type=Path)
    cli.add_argument('--jobs', type=int, default=1)
    cli.add_argument('--timeout', type=int, default=600)
    cli.add_argument('--match', default='.', help='regular expression on the public name')
    cli.add_argument('--body-only', action='store_true', help='omit other top-level declarations')
    cli.add_argument('--page', type=Path, help='write the Markdown page from these rows (the page is written anew each time)')
    cli.add_argument('--kernel', default='', help='the number of the kernel the rows were probed on, e.g. 224')
    cli.add_argument('--date', default='', help='the date of the run, e.g. 2026-12-26')
    cli.add_argument('--tool-id', default='', help='the identity of the Tool that was probed (a commit and the sha of its binary)')
    cli.add_argument('--runner-id', default='', help='the identity of the LM3 runner that was probed')
    args = cli.parse_args()
    tool, runner = args.tool.resolve(), args.runner.resolve()
    groups, dependencies = declarations()
    control = probe(tool, runner, '', '        return: 7', '        return: 7', args.timeout)
    if control != ('0', 'C', '0', '7'):
        cli.error(f'check Tool and LM3 command lines; control returned {control}')
    candidates = [case for case in catalogue() if re.search(args.match, case[0])]

    def check(case):
        name, variant = case
        path = variant['api']
        group, _ = path.split('\\', 1)
        graph, size = (groups[group], 1) if args.body_only else closure(groups, dependencies, group)
        address = f'        method :@ @({path})\n        return: method != 0'
        actuals = arguments(variant)
        call = f'        fixture :[3]int [1 2 3]\n        {path}({actuals})\n        return: 1'
        call_throws = f'        throws: copy(@({path}\\throws))\n' + call
        result = probe(tool, runner, graph, address, call, args.timeout, path)
        if 'neither caught nor declared' in result[3]:
            # the refusal says the method's failure is not declared by the caller: only then the caller declares it
            result = probe(tool, runner, graph, address, call_throws, args.timeout, path)
        return name, variant['family'], path, variant['source'], size, actuals, *result

    writer = csv.writer(sys.stdout, dialect='excel-tab', lineterminator='\n')
    rows = []
    writer.writerow(['name', 'family', 'path', 'source', 'groups', 'actuals', 'tool_status',
                     'first_tool_result', 'interpreter_status', 'interpreter_result'])
    with ThreadPoolExecutor(args.jobs) as pool:
        for row in pool.map(check, candidates):
            writer.writerow(row)
            sys.stdout.flush()
            rows.append(row)
    if args.page:
        write_page(args.page, rows, args.kernel, args.date, args.tool_id or identity(tool), args.runner_id or identity(runner))


def identity(file):
    """The commit beside a binary (its COMMIT file, if any) and the first 12 hex digits of its sha256."""
    import hashlib
    digest = hashlib.sha256(file.read_bytes()).hexdigest()[:12]
    commit = file.parent / 'COMMIT'
    return (commit.read_text(encoding='utf-8').strip() if commit.exists() else 'no COMMIT beside it') + ' sha256 ' + digest


# the fixed start of each cause of refusal; the rest of a refusal names what it is about and is not a cause of its own
CAUSES = (
    'the name is not declared',
    'a failure of the method called is neither caught nor declared',
    'a step through a bare `@` with no written value of a known model',
    'return: value in a method whose group describes no result',
    'The parent of what an input holds is not written yet',
    'the call gives more actuals than the method has inputs',
    'an Array is no address: the address of the Array is written',
    'the library of this method is not among the components of the build',
    'an operation whose operands only a conversion joins',
    'the conversion table has no route',
    'A name whose TYPE is not known here is not written yet',
    'the address of a method whose input has a computed declared value',
    'A statement that is a bare word is not written yet',
    'a field read through a bare pointer, whose Structure is not named at the place, is not written yet',
    'a path through a pointer to no Structure is not interpreted yet',
    'a place of this TYPE is not interpreted yet',
    'a call of what is not one method of the program is not interpreted yet',
    'a dereference of a null pointer',
    'a group of several expressions has no one value',
    'a return: with a value where the group describes no result is not interpreted yet',
    'a failure that no caller handles left the method that was started',
)


def words_table(rows):
    """The words of refusal by count, one table per road: the compiled road (Tool) and the interpreter (LM3)."""
    from collections import Counter
    def key(words):
        for cause in CAUSES:
            if words.startswith(cause):
                return cause
        return words.split(' [')[0].strip()
    compiled = Counter('timeout' if row[6] == 'timeout' else key(row[7]) for row in rows if row[6] != '0' or row[7] != 'C')
    interp = Counter('timeout' if row[8] == 'timeout' else key(row[9]) for row in rows if row[8] != '0' and row[9] != '')
    out = ['## Слова отказа по путям', '', '### Компилируемый путь (Tool)', '', '| слова | вариантов |', '|---|---|']
    out += ['| ' + w.replace('|', '\\|') + ' | ' + str(n) + ' |' for w, n in compiled.most_common()]
    out += ['', '### Интерпретатор (LM3)', '', '| слова | вариантов |', '|---|---|']
    out += ['| ' + w.replace('|', '\\|') + ' | ' + str(n) + ' |' for w, n in interp.most_common()]
    return out + ['']


def write_page(path, rows, kernel, date, tool_id, runner_id):
    """Write the page from the rows of one run: the figures, then the table. Prose stays out of it."""
    names = {row[0] for row in rows}
    tool_c = sum(1 for row in rows if row[6] == '0' and row[7] == 'C')
    tool_refused = sum(1 for row in rows if row[6] != '0')
    lm3_ok = sum(1 for row in rows if row[8] == '0')
    lines = [
        f'# Библиотека операций на ядре {kernel}' if kernel else '# Библиотека операций',
        '',
        f'Сгенерировано `tools/kernel_status.py` {date}. Ядро {kernel}. Tool: {tool_id}. LM3 runner: {runner_id}.',
        'Файл пишет сам скрипт: `kernel_status.py TOOL RUNNER --page KERNEL-STATUS.md --kernel N --date D`.',
        '',
        f'Имён: {len(names)}; вариантов: {len(rows)}. Tool дал C для {tool_c}, отказ или ошибка для {tool_refused}. LM3 ответил для {lm3_ok}.',
        '',
        '| имя | семейство | путь | Tool | LM3 |',
        '|---|---|---|---|---|',
    ]
    lines[7:7] = words_table(rows)
    for row in rows:
        name, family, api = row[0], row[1], row[2]
        tool_cell = row[7] if row[6] == '0' else f'{row[6]}: {row[7]}'
        lm3_cell = row[9] if row[8] == '0' else f'{row[8]}: {row[9]}'
        cells = [name, family, api, tool_cell[:120], lm3_cell[:120]]
        lines.append('| ' + ' | '.join(c.replace('|', '\\|') for c in cells) + ' |')
    Path(path).write_text('\n'.join(lines) + '\n', encoding='utf-8', newline='\n')


if __name__ == '__main__':
    main()
