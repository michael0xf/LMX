import io
t = io.open('selfbuild/src/l2src/l2_graph_tool.lm2', encoding='utf-8', newline='').read()
s = io.open('C:/Users/mtkra/AppData/Local/Temp/lmx_coder_assemble/s3g_emitter.py', encoding='utf-8').read()
i = s.index("swap('fn: lm_graph_emit_explicit_call (")
j = t.index('fn: lm_graph_emit_explicit_call (')
a = s[i + len("swap('"):]
b = t[j:]
k = 0
while k < 200 and a[k] == b[k]:
    k += 1
print(k, repr(a[k - 20:k + 30]), repr(b[k - 20:k + 30]))
