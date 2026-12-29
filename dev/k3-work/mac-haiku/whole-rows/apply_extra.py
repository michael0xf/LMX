#!/usr/bin/env python3
# whole-rows extension (mac-haiku, 29 December 2026; examples' request, after the book check): only the note of the row nested_count changes,
# to the book's own words: LMX_semantics 14.2, line 2494: «затем проверяет количество, форму и допуск до первой записи». The expectation
# (refused:11 and its words) stays as it is: the rows232 tool compares the words of a refusal. Nothing else is touched.
# Usage: apply_extra.py TREE   (TREE holds tools/lmx_dev/acceptance_cases.tsv; run it after examples' apply.py)
import pathlib, sys

root = pathlib.Path(sys.argv[1])
table = root / 'tools/lmx_dev/acceptance_cases.tsv'
lines = table.read_bytes().split(b'\n')
hits = [i for i, line in enumerate(lines) if line.split(b'\t')[0] == b'nested_count']
assert len(hits) == 1, ('nested_count rows', len(hits))
i = hits[0]
parts = lines[i].split(b'\t')
assert len(parts) == 5, ('fields', len(parts))
end = b'\r' if lines[i].endswith(b'\r') else b''
note = 'count is checked before the first store (LMX_semantics 14.2, line 2494: затем проверяет количество, форму и допуск до первой записи)'
parts[4] = note.encode() + end
lines[i] = b'\t'.join(parts)
table.write_bytes(b'\n'.join(lines))
print('nested_count: the note now cites LMX_semantics line 2494')
