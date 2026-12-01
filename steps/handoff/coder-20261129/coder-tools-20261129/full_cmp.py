# coder: compare two runs of the full list (the suite log of each) line by line: every PASS/FAIL line without its
# numbers of time and size, so that only changed verdicts or changed reasons remain.
#   python -I full_cmp.py OLD_DIR NEW_DIR
import io
import re
import sys


def lines(folder):
    text = io.open(folder + '/full-suite.log', encoding='utf-8', errors='replace').read().split('\n')
    out = []
    for line in text:
        if line.startswith(('PASS ', 'FAIL ', 'SUITE ')):
            line = re.sub(r'C:/\S+', 'P', line)
            line = re.sub(r'[0-9a-f]{12,}', 'H', line)
            if line.startswith('SUITE '):
                line = re.sub(r'\d+(?:\.\d+)?', 'N', line)
            out.append(line.strip())
    return out


old, new = lines(sys.argv[1]), lines(sys.argv[2])
so, sn = set(old), set(new)
print('old lines %d | new lines %d | only old %d | only new %d' % (len(old), len(new), len(so - sn), len(sn - so)))
for line in sorted(so - sn)[:40]:
    print('   - ' + line[:220])
for line in sorted(sn - so)[:40]:
    print('   + ' + line[:220])
sys.exit(1 if so != sn else 0)
