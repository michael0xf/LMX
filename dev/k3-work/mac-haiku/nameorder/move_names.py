#!/usr/bin/env python3
# move_names.py (mac-haiku, 29 December 2026): the author's rule for a name that is used before its declaration. The moved unit is
# either a line or a block (a group with its body); the model is html/language.en.md: the group `@:` stands below `remember:` and
# `accumulate:`, on the same level.
#
#   unit line   the naming line moves under its declaration; the naming line and the declaration must be on one level.
#   unit block  the group that holds the naming lines (its header line and its body) moves under the declaration(s) it names,
#               below the last of them; the group and the declarations must be on one level.
#
# The table gives, per move, the numbers (1-based, of the file as it is now) and the exact texts, and the flags. The moves of one
# file are applied in one pass, so the numbers refer to the original file. A move that overlaps another, or whose insertion point
# lies inside another moved block, is refused. Every file is checked before it is written: no line is lost or added. A file with
# any refused move is not written (all or nothing).
#
#   python3 move_names.py TABLE.tsv [--root DIR] [--write] [--report OUT.tsv] [--diffdir DIR]
#
# Without --write nothing is written: the report and the diffs show what would change.
#
# TABLE.tsv columns (tab-separated; the first line is the header):
#   file           path relative to --root
#   unit           line (default) or block
#   naming_line    1-based number of the naming line, or of the group's header line for a block
#   naming_text    the exact text of that line
#   decl_line      1-based number of the declaration; for a block, several numbers separated by commas
#   decl_text      the exact text of the declaration line; for a block, the texts separated by ' || ' in the same order
#   dangerous      yes: the same name also stands on an enclosing level; among the moves that pass, these go first (opus)
#   by_index       yes: a level whose fields are read by index; not moved, listed for fable_pc
#   outer_binding  yes: today the line binds to the outer declaration; not moved, listed for opus
#   note           free text
#   data_body      data or body. Only data moves: a naming line or declaration inside the code of a method (body) is refused,
#                  whatever its dangerous flag or a grep says (opus, 29 December: code inside methods is not touched)
#   class          A or B of mac-numbers' table (the data classes that move), or agreed (a move that the author and opus settled
#                  by name: the root pages of the patterns). Any other class is refused.
#
# A row the guard refuses (a body row, or a class other than A, B or agreed) is not moved; the other moves of its file go on.
# A file with a move that the planner refuses is not written (all or nothing).
import argparse
import csv
import difflib
import pathlib

REQUIRED = ['file', 'naming_line', 'naming_text', 'decl_line', 'decl_text', 'data_body', 'class']
SEP = ' || '


def indent_of(line):
    return len(line) - len(line.lstrip(' '))


def block_last(lines, d):
    """The last non-blank line of the block that starts at line index d: the lines below it that are indented deeper."""
    base = indent_of(lines[d])
    last = d
    for j in range(d + 1, len(lines)):
        if lines[j].strip() == '':
            continue
        if indent_of(lines[j]) > base:
            last = j
        else:
            break
    return last


def read_table(path):
    moves = []
    with open(path, encoding='utf-8', newline='') as handle:
        reader = csv.DictReader(handle, delimiter='\t')
        names = [f for f in (reader.fieldnames or []) if f]
        missing = [c for c in REQUIRED if c not in names]
        if missing:
            raise SystemExit('table %s has no columns: %s' % (path, ', '.join(missing)))
        for row in reader:
            name = (row.get('file') or '').strip()
            if not name or name.startswith('#'):
                continue
            unit = (row.get('unit') or '').strip() or 'line'
            if unit not in ('line', 'block'):
                raise SystemExit('unit must be line or block, not %r (%s line %s)' % (unit, name, row['naming_line']))
            decls = [int(x) for x in row['decl_line'].split(',') if x.strip()]
            texts = row['decl_text'].split(SEP)
            if len(decls) != len(texts):
                raise SystemExit('decl_line and decl_text differ in count (%s line %s)' % (name, row['naming_line']))
            if unit == 'line' and len(decls) != 1:
                raise SystemExit('a line move has one declaration (%s line %s)' % (name, row['naming_line']))
            moves.append({
                'file': name,
                'unit': unit,
                'naming_line': int(row['naming_line']),
                'naming_text': row['naming_text'],
                'decls': decls,
                'decl_texts': texts,
                'dangerous': (row.get('dangerous') or '').strip() == 'yes',
                'by_index': (row.get('by_index') or '').strip() == 'yes',
                'outer': (row.get('outer_binding') or '').strip() == 'yes',
                'note': row.get('note') or '',
                'data_body': (row.get('data_body') or '').strip().lower(),
                'cls': (row.get('class') or '').strip(),
            })
    return moves


def plan_file(lines, moves):
    """Checks the moves of one file against its original lines. Returns (removed, inserts, rows)."""
    n = len(lines)
    naming_lines = {m['naming_line'] - 1 for m in moves}
    plans = []  # accepted moves: (move, removed index list, insertion index, rank)
    rows = []
    for m in sorted(moves, key=lambda m: (not m['dangerous'], m['naming_line'])):
        H = m['naming_line'] - 1
        decl = [d - 1 for d in m['decls']]
        problem = None
        rng = None
        at = None
        if not (0 <= H < n) or any(not (0 <= d < n) for d in decl):
            problem = 'line outside the file'
        elif lines[H].rstrip() != m['naming_text'].rstrip():
            problem = 'naming line text differs: the file has changed'
        elif any(lines[d].rstrip() != t.rstrip() for d, t in zip(decl, m['decl_texts'])):
            problem = 'declaration line text differs: the file has changed'
        elif m['unit'] == 'line':
            D = decl[0]
            if not H < D:
                problem = 'the naming line is not above its declaration'
            elif indent_of(lines[H]) != indent_of(lines[D]):
                problem = 'the naming line and its declaration are on different levels'
            elif D in naming_lines:
                problem = 'the declaration line is itself a naming line of another move'
            else:
                rng = [H]
                at = block_last(lines, D) + 1
        else:
            Eb = block_last(lines, H)
            if any(d <= Eb for d in decl):
                problem = 'a declaration of the block is not below the block'
            elif any(indent_of(lines[d]) != indent_of(lines[H]) for d in decl):
                problem = 'the block and its declarations are on different levels'
            elif any(d in naming_lines for d in decl):
                problem = 'a declaration of the block is itself a naming line of another move'
            else:
                rng = list(range(H, Eb + 1))
                at = max(block_last(lines, d) for d in decl) + 1
        if problem is None:
            for (_, rng2, at2, _) in plans:
                if set(rng) & set(rng2):
                    problem = 'overlaps a move already planned'
                    break
                if min(rng2) < at <= max(rng2):
                    problem = 'the insertion point lies inside a moved block already planned'
                    break
                if min(rng) < at2 <= max(rng):
                    problem = 'a moved block already planned is inserted inside this block'
                    break
        if problem:
            rows.append((m, 'refused', problem, None))
            continue
        plans.append((m, rng, at, 0 if m['dangerous'] else 1))
        rows.append((m, 'moved', 'under the declaration(s) at line(s) %s' % ', '.join(str(d + 1) for d in decl), at))
    removed = {}
    inserts = {}
    for m, rng, at, rank in plans:
        for idx in rng:
            removed[idx] = m
            inserts.setdefault(at, []).append((rank, idx, lines[idx]))
    return removed, inserts, rows


def build(lines, removed, inserts):
    out = []
    n = len(lines)
    for idx in range(n + 1):
        for _, _, text in sorted(inserts.get(idx, [])):
            out.append(text)
        if idx < n and idx not in removed:
            out.append(lines[idx])
    return out


def verify(lines, out, removed):
    if len(out) != len(lines):
        return 'the line count changed: %d -> %d' % (len(lines), len(out))
    if sorted(out) != sorted(lines):
        return 'the lines changed beyond the moves'
    if len(removed) > 0 and out == lines:
        return 'nothing moved'
    return None


def main(argv=None):
    ap = argparse.ArgumentParser(description='Move each naming line or group under its declaration (the rule of 29 December 2026).')
    ap.add_argument('table')
    ap.add_argument('--root', default='.')
    ap.add_argument('--write', action='store_true')
    ap.add_argument('--report')
    ap.add_argument('--diffdir')
    args = ap.parse_args(argv)
    root = pathlib.Path(args.root)
    moves = read_table(args.table)
    by_file = {}
    rows = []
    for m in moves:
        if m['by_index']:
            rows.append((m, 'held', 'a level whose fields are read by index: list for fable_pc', None))
        elif m['outer']:
            rows.append((m, 'held', 'today it binds to the outer declaration: list for opus', None))
        elif m['data_body'] == 'body':
            rows.append((m, 'refused', 'code inside a method: not moved (opus, 29 December: only data lines move)', None))
        elif m['data_body'] != 'data':
            rows.append((m, 'refused', 'data_body is neither data nor body: not moved', None))
        elif m['cls'] not in ('A', 'B', 'agreed'):
            rows.append((m, 'refused', 'class %r is not A, B or agreed: not moved' % m['cls'], None))
        else:
            by_file.setdefault(m['file'], []).append(m)
    written = 0
    failed = 0
    for name in sorted(by_file):
        path = root / name
        raw = path.read_bytes().decode('utf-8')
        eol = '\r\n' if '\r\n' in raw else '\n'
        text = raw.replace('\r\n', '\n')
        final_nl = text.endswith('\n')
        lines = text.split('\n')
        if final_nl:
            lines = lines[:-1]
        removed, inserts, file_rows = plan_file(lines, by_file[name])
        if any(r[1] == 'refused' for r in file_rows):
            failed += 1
            rows.extend(file_rows)
            continue
        out = build(lines, removed, inserts)
        problem = verify(lines, out, removed)
        if problem:
            failed += 1
            rows.extend((m, 'refused', 'self-check: ' + problem, None) for (m, _, _, _) in file_rows)
            continue
        rows.extend(file_rows)
        if args.diffdir:
            diff_dir = pathlib.Path(args.diffdir)
            diff_dir.mkdir(parents=True, exist_ok=True)
            diff = difflib.unified_diff(lines, out, fromfile=name, tofile=name, lineterm='')
            (diff_dir / (name.replace('/', '__') + '.diff')).write_text('\n'.join(diff) + '\n', encoding='utf-8')
        if args.write:
            new_text = '\n'.join(out) + ('\n' if final_nl else '')
            path.write_bytes(new_text.replace('\n', eol).encode('utf-8'))
            written += 1
    if args.report:
        with open(args.report, 'w', encoding='utf-8') as handle:
            handle.write('file\tunit\tnaming_line\tdecl_line\tstatus\treason\tdangerous\tafter_line\n')
            for m, status, reason, after in rows:
                handle.write('%s\t%s\t%d\t%s\t%s\t%s\t%s\t%s\n' % (
                    m['file'], m['unit'], m['naming_line'], ','.join(str(d) for d in m['decls']), status, reason,
                    'yes' if m['dangerous'] else 'no', '' if after is None else after))
    moved = sum(1 for r in rows if r[1] == 'moved')
    held = sum(1 for r in rows if r[1] == 'held')
    refused_n = sum(1 for r in rows if r[1] == 'refused')
    print('moved %d, held %d, refused %d; files with a refusal or a failed check: %d; files written: %d%s' % (
        moved, held, refused_n, failed, written, '' if args.write else ' (dry run: nothing written)'))
    return 1 if failed or refused_n else 0


if __name__ == '__main__':
    raise SystemExit(main())
