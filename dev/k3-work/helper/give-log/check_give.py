#!/usr/bin/env python3
# check_give.py RUN_ERR OUT_C (helper, 29 December 2026): the GIVE ranges of one run (its stderr, from give_log.py) and the numbers of the `lm_e6[16] = `
# lines of its output C. Each printed number n, and n - 1, is looked up in the ranges [address, address + capacity) of the same run (the same ASLR). Prints the
# count of ranges, the numbers, and every hit: the address, the capacity and the position of the give among the GIVE lines (the order in the run).
import re
import sys

err_path, c_path = sys.argv[1], sys.argv[2]
ranges = []
for ln in open(err_path, encoding='utf-8', errors='replace'):
    if ln.startswith('GIVE '):
        parts = ln.split()
        if len(parts) == 3:
            ranges.append((int(parts[1]), int(parts[2]), len(ranges)))
nums = []
for ln in open(c_path, encoding='utf-8', errors='replace'):
    m = re.search(r'lm_e6\[16\] = (\d+)LL;', ln)
    if m:
        nums.append(int(m.group(1)))
print('GIVE ranges: %d (capacity > 0: %d)' % (len(ranges), sum(1 for r in ranges if r[1] > 0)))
print('lm_e6 numbers: %s' % nums)
for n in nums:
    for cand in (n, n - 1):
        hits = [r for r in ranges if r[0] <= cand < r[0] + r[1]]
        print('number %d, candidate %d (0x%x): hits %d %s' % (n, cand, cand, len(hits),
              [(hex(r[0]), r[1], 'give#%d' % r[2]) for r in hits[:5]]))
