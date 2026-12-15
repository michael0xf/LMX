# coder: put the corrected S3 rows into the tree with the canonical expectation of a measured run, after checking
# the run against the expectations written before it (NORM-S3-FIX.md): the three routes print the same AFTER block,
# the named observable lines stand in it, and a refusal row answers the named number in the interpreter and is
# stopped on the native and the forced route (their numeric answer is checked by the pinned run).
#   python -I s3fix_take.py RUN_DIR FIX_DIR TREE_GRAPH NAME [NAME ...]
import io
import sys

run, fix, graph = sys.argv[1:4]
WANT = {
    'deferred_numeric_type_refused': (['    int: touches 1', '    int: reached 0'], 4),
    'deferred_reference_type_refused': (['    int: touches 1', '    int: seen 0', '    int: p 0'], 4),
    'physical_reference_structure_refused': (
        ['    int: before 1', '    int: after 0', '    int: touches 1', '    int: p_checked 1'], 4),
    'deferred_reference_places': (
        ['    int: self_seen 41', '    int: given_seen 13', '    int: structure_seen 30', '    int: callable_seen 23',
         '    int: calls 0', '    int: touches 1'], 0),
    'ordinary_data_model': (
        ['    int: short_result 6', '    int: parts_result 16', '    int: to_x 0', '    int: change_local 17',
         '    int: relay_local 1'], 0),
    'ordinary_data_launch': (
        ['    int: copied 0', '    int: own 1', '    int: echo_local 1', '    int: mark_local 2'], 0),
    'place_reference_unknown': (['    int: v 1', '    int: before 1', '    int: prepared_p 1'], 5),
    'place_missing_selector_reached': (['    int: before 1', '    int: prepared_p 1', '    int: input_v 5'], 4),
}

for name in sys.argv[4:]:
    lines, answer = WANT[name]
    block = None
    for route in ('interp.log', 'native/run.log', 'forced/run.log'):
        text = io.open('%s/%s/%s' % (run, name, route), encoding='utf-8', errors='replace').read()
        b = text.index('GRAPH-AFTER-BEGIN\n') + len('GRAPH-AFTER-BEGIN\n')
        e = text.index('GRAPH-AFTER-END', b)
        current = text[b:e].replace('\r\n', '\n')
        if block is None:
            block = current
        assert current == block, '%s: the AFTER block of %s differs from the interpreter' % (name, route)
        if answer:
            if route == 'interp.log':
                assert 'graph: run answered %d' % answer in text, '%s: the interpreter does not answer %d' % (name, answer)
            else:
                assert 'R0 was stopped: its turn failed' in text, '%s: %s is not stopped' % (name, route)
        else:
            assert 'graph: run answered' not in text and 'was stopped' not in text, '%s: %s does not end' % (name, route)
    for line in lines:
        assert block.count(line + '\n') == 1, '%s: the AFTER block does not hold exactly once: %s' % (name, line)
    source = io.open('%s/%s.lm3' % (fix, name), encoding='utf-8', newline='').read()
    assert '\r' not in source and source.endswith('\n') and block.endswith('\n')
    io.open('%s/%s.lm3' % (graph, name), 'w', encoding='utf-8', newline='').write(source)
    io.open('%s/%s.expected' % (graph, name), 'w', encoding='utf-8', newline='').write(block)
    print('%-36s three routes equal | %d expected lines | answer %s | source %d lines' % (
        name, block.count('\n'), answer or 'none', source.count('\n')))
