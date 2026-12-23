#!/usr/bin/env python3
# dev/k3-work/mac-haiku/make_interpreter_rows.py (mac-haiku, 23 December 2026): the interpreted rows of LMX programs, in the shape
# of INTERPRETER-ROWS-throws.txt. Each program's top unit is renamed main:, its include: line is dropped (the rows never had one),
# and the text is escaped as an LMX string (backslash, quote, newline). Each row ends with the expected value and the refusal code, 0 0.
# A check reads every row back and compares it with the program's text, so a bad escape stops the writing.
#   python3 -B make_interpreter_rows.py <out file> <TopUnit> <program file> [<TopUnit> <program file> ...]
import sys

PREFIX = '        failed := failed + InterpreterCheck\\text_expected_rule_to_int\\program("'
SUFFIX = '" 0 0)'


def program_text(path, top):
    with open(path, encoding='utf-8') as handle:
        lines = handle.read().split('\n')
    out = []
    for line in lines:
        if line.strip().startswith('include:'):
            continue
        if line == top + ':':
            line = 'main:'
        out.append(line)
    return '\n'.join(out)


def escape(text):
    return text.replace('\\', '\\\\').replace('"', '\\"').replace('\n', '\\n')


def unescape(text):
    out = []
    i = 0
    while i < len(text):
        if text[i] == '\\' and i + 1 < len(text):
            nxt = text[i + 1]
            out.append({'n': '\n', '\\': '\\', '"': '"'}[nxt])
            i += 2
        else:
            out.append(text[i])
            i += 1
    return ''.join(out)


def row(text):
    return PREFIX + escape(text) + SUFFIX


def read_back(line):
    assert line.startswith(PREFIX) and line.endswith(SUFFIX), 'row shape'
    return unescape(line[len(PREFIX):-len(SUFFIX)])


def main(argv):
    out_path = argv[0]
    pairs = argv[1:]
    if not pairs or len(pairs) % 2:
        sys.exit('usage: make_interpreter_rows.py <out> <TopUnit> <program> [...]')
    rows = []
    for i in range(0, len(pairs), 2):
        top, path = pairs[i], pairs[i + 1]
        text = program_text(path, top)
        line = row(text)
        assert read_back(line) == text, 'round trip fails for ' + path
        assert 'main:' in text.split('\n'), 'no main: line in ' + path
        rows.append(line)
    with open(out_path, 'w', encoding='utf-8') as handle:
        handle.write('\n'.join(rows) + '\n')
    print('wrote %d rows to %s' % (len(rows), out_path))


if __name__ == '__main__':
    main(sys.argv[1:])
