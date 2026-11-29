# coder: verify the anchor table of helper against the files of the repository: every quote must be a byte-exact
# substring of line `line_from` of `file`; print the table for reading.
#   python -I docs_anchor_check.py REPO ANCHORS_TSV
import io
import sys

repo, table = sys.argv[1:3]
text = io.open(table, encoding='utf-8').read().split('\n')
header = text[0].split('\t')
print('columns:', header)
good = bad = 0
for line in text[1:]:
    if not line:
        continue
    r = line.split('\t')
    row = dict(zip(header, r))
    lines = io.open(repo + '/' + row['file'], encoding='utf-8').read().split('\n')
    n = int(row['line_from'])
    quoted = lines[n - 1]
    ok = row['quote'] in quoted and int(row['line_to']) >= n
    good += ok
    bad += not ok
    print('%s | %s %s | %s' % ('ok ' if ok else 'BAD', row['task'], row['file'].replace('docs/core_catalog/', 'c/').replace('docs/c99_archive/', 'a/'),
                               ('%s-%s' % (n, row['line_to'])) + ('' if ok else ' QUOTE NOT IN LINE: ' + quoted[:200])))
    print('      ' + row['quote'][:240])
print('anchors %d | quote found in its line %d | not found %d' % (good + bad, good, bad))
sys.exit(1 if bad else 0)
