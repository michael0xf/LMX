# coder: the block closers of the code added by s3g_kernel.py and s3g_kernel2.py (P0 code 13: a source level must
# decrease one step): after a one-line body closed by a deeper block the inner blocks need their `---`.
#   python -I s3g_closers.py FILE
import io
import sys

path = sys.argv[1]
text = io.open(path, encoding='utf-8', newline='').read()


def swap(old, new):
    global text
    assert text.count(old) == 1, 'found %d times: %r' % (text.count(old), old[:70])
    text = text.replace(old, new)


swap('            if: lmx_graph_primitive_branch(g, formal, lmx_graph_scalar_pool(g, formal)) = 0\n'
     '                status := 3\n'
     '        # The call of the one admitted pair as written',
     '            if: lmx_graph_primitive_branch(g, formal, lmx_graph_scalar_pool(g, formal)) = 0\n'
     '                status := 3\n'
     '            ---\n'
     '        # The call of the one admitted pair as written')
swap('            if: lmx_graph_primitive_branch(g, formal, lmx_graph_scalar_pool(g, formal)) = 0\n'
     '                status := 3\n'
     '        ---\n'
     '    if: status = 0 && lmx_graph_actual_pure(g, expression, 0U) != 0\n',
     '            if: lmx_graph_primitive_branch(g, formal, lmx_graph_scalar_pool(g, formal)) = 0\n'
     '                status := 3\n'
     '            ---\n'
     '        ---\n'
     '    if: status = 0 && lmx_graph_actual_pure(g, expression, 0U) != 0\n')
swap('                    if: status = 0 && stage = 0\n'
     '                        admitted := admitted + 1\n'
     '                ---\n'
     '            ---\n'
     '            if: status = 0 && admitted > 1\n'
     '                status := 3\n'
     '        ---\n',
     '                    if: status = 0 && stage = 0\n'
     '                        admitted := admitted + 1\n'
     '                    ---\n'
     '                ---\n'
     '            ---\n'
     '            if: status = 0 && admitted > 1\n'
     '                status := 3\n'
     '            ---\n'
     '        ---\n')
io.open(path, 'w', encoding='utf-8', newline='').write(text)
print('closers fixed')
