import io
P = r'C:\Nyasha_Planet\LMX\build2\helper-ports-20261129\p09\build\build\register_expression_slices_examples.c'
lines = io.open(P, encoding='utf-8', newline='').read().split('\n')
out = []
removed = 0
for l in lines:
    if 'RSTRIP n=%zu' in l and 'text[0]' in l:
        removed += 1
        continue
    out.append(l)
io.open(P, 'w', encoding='utf-8', newline='').write('\n'.join(out))
print('removed', removed)
