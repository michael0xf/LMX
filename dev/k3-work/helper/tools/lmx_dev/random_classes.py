"""Classes of the parser_random differences: for each pair, the signs that the expected dump writes as atoms and the read
dump writes as frame heads (or the reverse), the number text that is spelled differently, and the shape left over."""
import re
import sys
import collections

sys.path.insert(0, __file__.rsplit('/', 1)[0])
import random_pairs as rp

SIGNS = [':=', '-', '+', '*', '/', '%', '\\', '?', ':', '=', '==', '!=', '<', '>', '<=', '>=', '&&', '||', '**',
         '!', '->', '::', '.', '--', '@', 'var@', '#']


def atoms_and_heads(lines):
    atoms, heads, groups = [], [], 0
    for l in lines:
        s = l.strip()
        m = re.match(r'frame head="((?:[^"\\]|\\.)*)"', s)
        if m:
            heads.append(m.group(1))
            continue
        m = re.match(r'atom "(.*)"$', s)
        if m:
            atoms.append(m.group(1))
            continue
        if 'structure fields=' in s:
            groups += 1
    return atoms, heads, groups


def signature(pair):
    ea, eh, eg = atoms_and_heads(pair['expected'])
    ra, rh, rg = atoms_and_heads(pair['read'])
    diff = []
    for s in SIGNS:
        e_flat = ea.count(s)
        r_head = rh.count(s)
        e_head = eh.count(s)
        r_flat = ra.count(s)
        if e_flat != r_flat or e_head != r_head:
            diff.append(s)
    return tuple(diff)


if __name__ == '__main__':
    pairs = rp.read_pairs(sys.argv[1])
    groups = collections.defaultdict(list)
    for p in pairs:
        groups[signature(p)].append(p)
    for sig, items in sorted(groups.items(), key=lambda kv: -len(kv[1])):
        fams = sorted({p['family'] for p in items}, key=lambda f: int(f or 0))
        print('%4d  signs %-28s families %s  records %s' % (len(items), ','.join(sig) or '(none)', ','.join(fams),
                                                       [p['index'] for p in items][:8]))


BINARY_OR_UNARY = {'-', '+', '*', '=', ':=', '::', '!', '&&', '||', '<', '>', '==', '!=', '<=', '>=', '/', '%', '**'}


def first_cause(pair):
    """One cause per pair, read off its first difference: the sign or head that the two dumps disagree about."""
    k, a, b = rp.first_difference(pair['expected'], pair['read'])
    text = a + ' ' + b
    if '"@' in text or 'head="@' in text or 'var@' in text or re.search(r'"[^"]*@"', text):
        return 'pointer glued to a name (@x, x@)'
    if '"\\\\' in text or 'head="\\\\' in text or '"\\"' in text or 'head="\\"' in text:
        return 'path step \\ (leading backslash)'
    if re.search(r'head="([^"]*)"', text) and any(s in re.findall(r'head="([^"]*)"', text) for s in BINARY_OR_UNARY):
        return 'operator written flat (binary or unary)'
    if re.search(r'atom "(%s)"' % '|'.join(re.escape(s) for s in BINARY_OR_UNARY), text):
        return 'operator written flat (binary or unary)'
    if '[' in text:
        return 'index suffix [...] glued to an expression'
    if pair['family'] == '9':
        return 'vertical body: a deeper line written as its own group'
    if pair['family'] == '13' and 'int' in text:
        return 'typed declaration with a comma'
    if re.search(r'atom "[:]"', text) or 'head=":"' in text:
        return 'colon with a space before it'
    return 'other'


OPERATORS = {'-', '+', '*', '=', ':=', '::', '!'}


def cause(pair):
    """One cause per pair, read from the signs in which its two dumps disagree (priority: pointer, operator, path,
    colon); a pair with no sign is named by its family, the shape of its difference."""
    sig = set(signature(pair))
    if sig & {'@', 'var@'}:
        return 'pointer glued to a name (@x, x@)'
    if sig & OPERATORS:
        return 'operator written flat (binary or unary)'
    if '\\' in sig:
        return 'path step written flat (leading backslash)'
    if ':' in sig:
        return 'colon with a space before it'
    return {'9': 'vertical body: a deeper line written as its own group',
            '13': 'typed declaration: comma between declarations',
            '7': 'index suffix [...] after a call (5.5)',
            '1': 'number with an exponent (hex float or float suffix)'}.get(pair['family'], 'other')
