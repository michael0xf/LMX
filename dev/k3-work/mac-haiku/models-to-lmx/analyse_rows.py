# analyse_rows.py (mac-haiku, 27 December 2026): reads the rows of run_store.py (one kernel, both roads) and prints them with the
# silent differences first, so that a refusal given as a number or a number given as words is seen before anything else.
#   python3 -B dev/k3-work/mac-haiku/models-to-lmx/analyse_rows.py ROWS.tsv [NAMES]
# A words answer that says a place is "not written" is a FORM refusal (the translator's form, not the contract); it is marked as such.
import csv
import sys

ORDER = ['WRONG (silent)', 'WRONG', 'CRASH', 'C не собрался', 'error', 'no answer (words)', 'not run', 'record', 'ok (exit code mod 256)', 'ok']


def tag(kind, value, verdict):
    if verdict == 'no answer (words)' and 'not written' in value:
        return 'FORM (not written)'
    return verdict


def main():
    path = sys.argv[1]
    only = set(sys.argv[2].split(',')) if len(sys.argv) > 2 else None
    with open(path, encoding='utf-8') as f:
        rows = [r for r in csv.DictReader(f, delimiter='\t') if only is None or r['program'] in only]
    rank = {v: i for i, v in enumerate(ORDER)}
    def worst(r):
        return min(rank.get(r['verdict translator'], 99), rank.get(r['verdict interpreter'], 99))
    rows.sort(key=worst)
    counts = {}
    for r in rows:
        for road in ('translator', 'interpreter'):
            v = r['verdict ' + road]
            counts[(road, v)] = counts.get((road, v), 0) + 1
    for r in rows:
        t = tag(r['translator kind'], r['translator value'], r['verdict translator'])
        i = tag(r['interpreter kind'], r['interpreter value'], r['verdict interpreter'])
        print(f"{r['program']:<12} exp {r['expected']:<8} T {t:<22} {r['translator value'][:70]!s:<72} I {i:<22} {r['interpreter value'][:70]}")
    print('\ncounts:')
    for (road, v), n in sorted(counts.items(), key=lambda kv: (kv[0][0], rank.get(kv[0][1], 99))):
        print(f'  {road:<11} {v:<26} {n}')


if __name__ == '__main__':
    main()
