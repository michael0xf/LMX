#!/usr/bin/env python3
# own_methods.py (haiku, 28 December 2026): the program's own part of two products of one row, by opus's method (no part of the product).
# A product's C = the kernel's methods (from the graph its tool carries) + the program's own. The program's own part is the product
# minus its own tool: the functions `/*@ definition l_... */` whose name (without the hash) its tool's C does not define; the entries of
# its tables of names (`static const lm_..._rows[N] = {{...},{...}}`) whose name its tool's tables do not hold; the other lines outside
# every definition that the tool's C does not hold (prototypes, R0, literals); and the top-level groups of its lmx.lmx whose header the
# tool's lmx.lmx does not hold. Names are compared WITHOUT their hash (a hash may depend on the tool). What the two tools' kernels
# differ in (a kernel function with another body, a kernel group with another text, the kernel size `(arena->system_end) = N`) is not
# the program's: it is printed apart after `|| kernel:`.
#   usage: own_methods.py BASE_PRODUCT NEW_PRODUCT BASE_TOOL NEW_TOOL
#   a product folder holds lmx.c and lmx.lmx; a tool folder holds its own lmx.c and lmx.lmx beside the binary.
# Output: 'own-equal: N own functions, N own table entries, N own lines, N own groups' or 'own-differs: cause | cause ...', then
# ' || kernel: ...'. Each difference shows the first differing character of the two sides, with a window around it.
import re
import sys

DEF = re.compile(r'^/\*@ definition (l_[A-Za-z0-9_]+)')
MARK = re.compile(r'^/\*@ ')
STAMP = re.compile(r'^/\* text ')
HASH = re.compile(r'_[0-9a-f]{16}(?![0-9A-Za-z_])')
TABLE = re.compile(r'^static const lm_\w+ \w+\[\d+\] = \{\{')
COUNT = re.compile(r'^static const lm_\w+ \w+_count\[\d+\] = \{\{\d+\}\};')
KSIZE = re.compile(r'\(arena->system_end\) = (\d+)U;')
WIN = 90
MORE = 6


def norm(text):
    """the text with the hash taken off every l_ name (the hash may depend on the tool; compared without it)."""
    return HASH.sub('', text)


def read(path):
    with open(path, 'rb') as f:
        return f.read().decode('utf-8', 'replace').split('\n')


def pair(a, b):
    """the first differing character of two lines, with a window of each side around it."""
    k, m = 0, min(len(a), len(b))
    while k < m and a[k] == b[k]:
        k += 1
    lo = max(0, k - 30)
    return 'char %d base [%s] new [%s]' % (k, a[lo:lo + WIN].replace('\t', ' '), b[lo:lo + WIN].replace('\t', ' '))


def first_diff(a, b):
    for k, (x, y) in enumerate(zip(a, b)):
        if x != y:
            return k
    if len(a) != len(b):
        return min(len(a), len(b))
    return None


def compare_seq(label, a, b):
    """the first difference of two ordered lists of lines: a cause text, or None."""
    if a == b:
        return None
    k = first_diff(a, b)
    left = a[k] if k < len(a) else ''
    right = b[k] if k < len(b) else ''
    return '%s: %d and %d; first difference at %d: %s' % (label, len(a), len(b), k + 1, pair(left, right) if left and right
                                                          else 'base [%s] new [%s]' % (left[:WIN], right[:WIN]))


def split_c(lines):
    """definitions: normalized name -> normalized body lines (up to the next marker); outside: the other normalized lines."""
    defs = {}
    outside = []
    i, n = 0, len(lines)
    while i < n:
        m = DEF.match(lines[i])
        if m:
            j = i + 1
            while j < n and not MARK.match(lines[j]):
                j += 1
            defs.setdefault(norm(m.group(1)), [norm(x) for x in lines[i + 1:j]])
            i = j
            continue
        outside.append(norm(lines[i]))
        i += 1
    return defs, outside


def table_entries(line):
    body = line[line.index('= {{') + 3:].rstrip()
    if body.endswith('}};'):
        body = body[:-3]
    elif body.endswith('}'):
        body = body[:-1]
    return [e.strip('{} ') for e in body.split('},{') if e.strip('{} ')]


def entry_name(entry):
    return entry.split(',', 1)[0].strip()


def parts(outside):
    tables, lines, ksize = [], [], None
    for line in outside:
        if not line.strip() or STAMP.match(line):
            continue
        if COUNT.match(line):
            # a count of the entries of a table (`lm_native_row_count[1] = {{2625}};`): the number of entries, not an entry
            continue
        if TABLE.match(line):
            tables.append(line)
            continue
        m = KSIZE.search(line)
        if m:
            ksize = m.group(1)
            continue
        lines.append(line)
    return tables, lines, ksize


def groups(lines):
    """top-level groups of an lmx text (normalized): a column-0 line that is neither a comment nor blank starts one."""
    out = []
    cur = None
    for line in lines:
        if line and not line[0].isspace() and not line.startswith('#'):
            cur = [line]
            out.append(cur)
        elif cur is not None:
            cur.append(line)
    return ['\n'.join(g) for g in out]


def header(group):
    return group.split('\n', 1)[0]


def product_parts(product, tool):
    pdefs, pout = split_c(read(product + '/lmx.c'))
    tdefs, tout = split_c(read(tool + '/lmx.c'))
    ptables, plines, pk = parts(pout)
    ttables, tlines, tk = parts(tout)
    tool_names = {entry_name(e) for t in ttables for e in table_entries(t)}
    own_entries = [e for t in ptables for e in table_entries(t) if entry_name(e) not in tool_names]
    tool_lines = set(tlines)
    own_lines = [line for line in plines if line not in tool_lines]
    tgroups = [norm(x) for x in read(tool + '/lmx.lmx')]
    pgroups = [norm(x) for x in read(product + '/lmx.lmx')]
    tool_groups = groups(tgroups)
    prod_groups = groups(pgroups)
    tool_headers = {header(g) for g in tool_groups}
    tool_texts = set(tool_groups)
    own_groups = [g for g in prod_groups if header(g) not in tool_headers]
    kernel_groups = [g for g in prod_groups if header(g) in tool_headers and g not in tool_texts]
    own_defs = {k: v for k, v in pdefs.items() if k not in tdefs}
    kernel_defs = [k for k, v in pdefs.items() if k in tdefs and v != tdefs[k]]
    return {'defs': own_defs, 'entries': own_entries, 'lines': own_lines, 'groups': own_groups,
            'kernel_groups': kernel_groups, 'kernel_defs': kernel_defs, 'ksize': pk}


def main():
    base_product, new_product, base_tool, new_tool = sys.argv[1:5]
    B = product_parts(base_product, base_tool)
    N = product_parts(new_product, new_tool)
    causes = []
    numbers = []

    # 1. the program's own functions: the names, then each body line by line
    only_b = sorted(set(B['defs']) - set(N['defs']))
    only_n = sorted(set(N['defs']) - set(B['defs']))
    if only_b or only_n:
        causes.append('c-names (without the hash): only base %s; only new %s' % (only_b[:4], only_n[:4]))
    for name in sorted(set(B['defs']) & set(N['defs'])):
        a, b = B['defs'][name], N['defs'][name]
        if a != b:
            k = first_diff(a, b)
            left = a[k] if k < len(a) else ''
            right = b[k] if k < len(b) else ''
            # the cause of the difference: numbers only (kernel layout), names of called methods only (kernel structure), or other
            if len(a) == len(b) and [re.sub(r'\d+', '#', x) for x in a] == [re.sub(r'\d+', '#', x) for x in b]:
                kind = 'numbers only'
            elif len(a) == len(b) and [re.sub(r'\bl_\w+', 'L', x) for x in a] == [re.sub(r'\bl_\w+', 'L', x) for x in b]:
                kind = 'called names only'
            else:
                kind = 'other'
            if kind == 'numbers only':
                # the kernel's indexes (opus, 28 December 2026): equal but for indexes, not a difference of the program
                numbers.append(name)
                continue
            causes.append('c-body[%s] %s: body line %d, %s' % (kind, name, k + 1, pair(left, right) if left and right
                                                              else 'base [%s] new [%s]' % (left[:WIN], right[:WIN])))

    # 2. the program's own entries of its tables of names
    c = compare_seq('c-table entries', B['entries'], N['entries'])
    if c:
        causes.append(c)

    # 3. the program's own lines outside every definition: prototypes, R0, literals
    c = compare_seq('c-lines (own lines)', B['lines'], N['lines'])
    if c:
        causes.append(c)

    # 4. the program's own groups of lmx.lmx, in order
    c = compare_seq('text-groups (own groups)', [g for g in B['groups']], [g for g in N['groups']])
    if c:
        causes.append(c)

    kernel = []
    if B['ksize'] != N['ksize']:
        kernel.append('system_end base %s, new %s' % (B['ksize'], N['ksize']))
    if B['kernel_defs'] or N['kernel_defs']:
        kernel.append('kernel functions with another body: base %d, new %d (first %s)' % (
            len(B['kernel_defs']), len(N['kernel_defs']), (sorted(B['kernel_defs']) or sorted(N['kernel_defs']) or ['-'])[0]))
    if B['kernel_groups'] or N['kernel_groups']:
        kernel.append('kernel groups with another text: base %d, new %d (first %s)' % (
            len(B['kernel_groups']), len(N['kernel_groups']),
            (B['kernel_groups'] or N['kernel_groups'] or [''])[0].split('\n', 1)[0][:60]))
    kernel_text = (' || kernel (not the program): ' + '; '.join(kernel)) if kernel else ''

    if causes:
        shown = causes[:MORE]
        more = len(causes) - len(shown)
        text = 'own-differs: ' + ' | '.join(shown) + (' | (+%d more)' % more if more else '')
        if numbers:
            text += ' | equal but for indexes: %d own bodies (%s)' % (len(numbers), ', '.join(numbers[:4]))
    elif numbers:
        text = ('own-equal-but-indexes: %d own bodies differ only in numbers, the kernel\'s indexes (%s); the other own parts equal'
                % (len(numbers), ', '.join(numbers[:4])))
    else:
        text = ('own-equal: %d own functions, %d own table entries, %d own lines, %d own groups (names without the hash)'
                % (len(B['defs']), len(B['entries']), len(B['lines']), len(B['groups'])))
    print(text + kernel_text)


if __name__ == '__main__':
    main()
