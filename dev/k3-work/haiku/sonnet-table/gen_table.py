# gen_table.py (haiku, 24 December 2026; sonnet's request on behalf of opus): one probe per kind of statement, twice: the same statements in an
# ordinary while: loop of run (the plain version), and in the body of a receiver whose loop calls the body (the receiver version, the piece is
# handed by a trailing block as piece_call.lm2 does). Each program returns one value through its run; the expected exit is that value, worked out
# by hand from the loop: three passes of the loop, the body run once a pass. Writes plain_<kind>.lm2 and recv_<kind>.lm2 beside this file and
# probes_sonnet.tsv (the driver's table). No kernel file is written here.
import os

HERE = os.path.dirname(os.path.abspath(__file__))

# kind: (body lines at depth 0 of the body, expected exit, note, extra top-level lines of the program (depth 1), extra decls of run (depth 2))
KINDS = [
    ('assign', ['total := total + 2'], 6, 'assignment := with a caller place', [], []),
    ('plus_eq', ['total += 5'], 15, 'compound assignment +=', [], []),
    ('decl_init', ['local :int 4', 'total += local'], 12, 'declaration with an initial value, then used', [], []),
    ('decl_no_init', ['local :int', 'local := 4', 'total += local'], 12, 'declaration without a value, then assigned', [], []),
    ('if_else', ['if: total < 100', '    total += 3', 'else:', '    total += 1'], 9, 'if: with else:', [], []),
    ('nested_while', ['m :int 0', 'while: m < 2', '    m += 1', '    total += 1'], 6, 'nested while: inside the body', [], []),
    ('break', ['total += 4', 'if: total >= 8', '    break'], 8, 'break leaves the loop', [], []),
    ('continue', ['total += 1', 'if: total < 5', '    continue', 'total += 10'], 3, 'continue skips the rest of a pass', [], []),
    ('return_value', ['total += 4', 'if: total >= 8', '    return: total'], 8, 'return with a value from inside the body', [], []),
    ('call_with_body', ['total += Helper\\run(2)'], 12, 'a call with a value inside the body (x := f(...), in the sum)',
     ['Helper:', '    x :int', '    return: int', '    run:', '        return: x * 2', '---'], []),
    ('caller_array', ['total += items[1]'], 6, 'an array of the caller, read at a fixed index',
     [], ['items :[3]int [1 2 3]']),
    ('pointer', ['pointer@ := pointer@ + 2'], 6, 'a pointer of the caller written through @',
     [], ['pointer :@int', 'pointer := @total']),
    ('group_parens', ['total := (total + 2)'], 6, 'an expression in brackets', [], []),
]


def indent(lines, depth):
    return [('    ' * depth) + l if l else l for l in lines]


def with_top(lines, top):
    # a group of the program is named by its full path (piece_call.lm2 names PieceCall\receiver\twice)
    return [l.replace('Helper\\run', '%s\\Helper\\run' % top) for l in lines]


def plain(kind, body, extra_top, extra_run):
    body = with_top(body, 'Plain_%s' % kind)
    out = ['# probe (haiku, for sonnet): kind %s, the plain version: the body in an ordinary while: loop of run' % kind,
           'Plain_%s:' % kind, '    import: @layout', '    return: int']
    out += indent(extra_top, 1)
    out += ['    run:', '        total :int 0', '        k :int 0'] + indent(extra_run, 2)
    out += ['        while: k < 3', '            k += 1'] + indent(body, 3)
    out += ['        return: total', '']
    return '\n'.join(out)


def receiver(kind, body, extra_top, extra_run):
    body = with_top(body, 'Recv_%s' % kind)
    out = ['# probe (haiku, for sonnet): kind %s, the receiver version: the same body handed to the receiver'"'"'s @: body, its loop calls it' % kind,
           'Recv_%s:' % kind, '    import: @layout', '    return: int']
    out += indent(extra_top, 1)
    # the receiver has a first input that is only there to take the first actual (the place @total); the piece after the call is then ONE block
    # (sonnet, 24 December: under `name:` without an argument each line is an actual of its own; with one argument the block is one piece)
    out += ['    Looper:', '        first :@int', '        @: body', '        run:', '            k :int 0', '            while: k < 3', '                k += 1',
            '                body()', '    ---', '    run:', '        total :int 0'] + indent(extra_run, 2)
    out += ['        Recv_%s\\Looper\\run: @total' % kind] + indent(body, 3)
    out += ['        return: total', '']
    return '\n'.join(out)


rows = ['# case\tfile\tentry\texpected\tnote']
for kind, body, expected, note, extra_top, extra_run in KINDS:
    p = plain(kind, body, extra_top, extra_run)
    r = receiver(kind, body, extra_top, extra_run)
    io_open = open
    with io_open(os.path.join(HERE, 'plain_%s.lm2' % kind), 'w', encoding='utf-8', newline='\n') as f:
        f.write(p)
    with io_open(os.path.join(HERE, 'recv_%s.lm2' % kind), 'w', encoding='utf-8', newline='\n') as f:
        f.write(r)
    rows.append('plain_%s\tplain_%s.lm2\tPlain_%s\\run\t%d\t%s, plain' % (kind, kind, kind, expected, note))
    rows.append('recv_%s\trecv_%s.lm2\tRecv_%s\\run\t%d\t%s, receiver' % (kind, kind, kind, expected, note))
with open(os.path.join(HERE, 'probes_sonnet.tsv'), 'w', encoding='utf-8', newline='\n') as f:
    f.write('\n'.join(rows) + '\n')
print('written %d kinds x 2 programs; table %d rows' % (len(KINDS), len(rows) - 1))
