#!/usr/bin/env python3
# sync_prose.py (mac-haiku, 29 December 2026): the prose of the pattern-page templates in the LMX sections. A call on a local name
# is written with a path (`\`), not a dot: opus, 29 December: the dot is for packages alone; the generator already writes `\`,
# and the pages must match it. Only the lines of the table change; nothing else is touched.
#
# Table (tab-separated, the first line is the header): file, line, old, new.
#   file  path relative to --root;  line  1-based;  old  the exact text of that line;  new  the replacement line.
# Every line of a file is checked before anything is written: if one old line differs, the file is not written (all or nothing).
#
#   python3 sync_prose.py TABLE.tsv --root DIR [--write] [--report OUT.tsv]
#
# Without --write nothing is written.
import argparse
import csv
import pathlib


def main(argv=None):
    ap = argparse.ArgumentParser(description='Replace exact prose lines of the pattern-page templates (dot to path).')
    ap.add_argument('table')
    ap.add_argument('--root', default='.')
    ap.add_argument('--write', action='store_true')
    ap.add_argument('--report')
    args = ap.parse_args(argv)
    root = pathlib.Path(args.root)
    by_file = {}
    with open(args.table, encoding='utf-8', newline='') as handle:
        for row in csv.DictReader(handle, delimiter='\t'):
            name = (row.get('file') or '').strip()
            if not name or name.startswith('#'):
                continue
            by_file.setdefault(name, []).append((int(row['line']), row['old'], row['new']))
    report = []
    failed = 0
    written = 0
    changed = 0
    for name in sorted(by_file):
        path = root / name
        raw = path.read_bytes().decode('utf-8')
        eol = '\r\n' if '\r\n' in raw else '\n'
        text = raw.replace('\r\n', '\n')
        final_nl = text.endswith('\n')
        lines = text.split('\n')
        if final_nl:
            lines = lines[:-1]
        problems = []
        for ln, old, new in by_file[name]:
            if not (1 <= ln <= len(lines)):
                problems.append('line %d is outside the file' % ln)
            elif lines[ln - 1].rstrip() != old.rstrip():
                problems.append('line %d: the text differs' % ln)
            elif old == new:
                problems.append('line %d: old and new are the same' % ln)
        if problems:
            failed += 1
            report.extend('%s\t%s' % (name, p) for p in problems)
            continue
        for ln, old, new in by_file[name]:
            lines[ln - 1] = new
            changed += 1
        report.append('%s\tok\t%d line(s)' % (name, len(by_file[name])))
        if args.write:
            new_text = '\n'.join(lines) + ('\n' if final_nl else '')
            path.write_bytes(new_text.replace('\n', eol).encode('utf-8'))
            written += 1
    if args.report:
        pathlib.Path(args.report).write_text('\n'.join(report) + '\n', encoding='utf-8')
    print('files %d, lines changed %d, files with a refusal %d, files written %d%s' % (
        len(by_file), changed, failed, written, '' if args.write else ' (dry run: nothing written)'))
    return 1 if failed else 0


if __name__ == '__main__':
    raise SystemExit(main())
