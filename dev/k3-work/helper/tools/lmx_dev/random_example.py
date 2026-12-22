"""Prints the smallest example of one class: the source, and both dumps cut around the first difference."""
import sys
sys.path.insert(0, __file__.rsplit('/', 1)[0])
import random_pairs as rp
import random_classes as rc


def example(pairs, sig, span=3):
    items = [p for p in pairs if rc.signature(p) == sig]
    if not items:
        return None
    p = min(items, key=lambda q: len(q['source'] or ''))
    k, a, b = rp.first_difference(p['expected'], p['read'])
    lo = max(0, k - 1)
    return {'count': len(items), 'families': sorted({q['family'] for q in items}, key=lambda f: int(f or 0)),
            'record': p['index'], 'family': p['family'], 'source': p['source'],
            'expected': p['expected'][lo:k + span], 'read': p['read'][lo:k + span], 'line': k}


if __name__ == '__main__':
    pairs = rp.read_pairs(sys.argv[1])
    sig = tuple(sys.argv[2].split(',')) if sys.argv[2] != '-' else ()
    ex = example(pairs, sig)
    if ex:
        print('count %d families %s record %d family %s, first difference at line %d' % (
            ex['count'], ','.join(ex['families']), ex['record'], ex['family'], ex['line']))
        print('SOURCE:', repr(ex['source'])[:200])
        print('EXPECTED:', ex['expected'])
        print('READ:    ', ex['read'])
