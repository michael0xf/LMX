import io

P = '/mnt/c/Nyasha_Planet/LMX/build2/coder-probes/d2core/l2_frontend_core.lm2'
F = '/mnt/c/Nyasha_Planet/LMX/dev/pointer_forms/helper/p2911/registry-validate-fn.txt'

s = io.open(P, encoding='utf-8', newline='').read()
fn = io.open(F, encoding='utf-8', newline='').read()
NL = chr(10)
anchor = 'end: lm_compiler_machine_validate' + NL
assert s.count(anchor) == 1, s.count(anchor)
s = s.replace(anchor, anchor + fn + NL)
io.open(P, 'w', encoding='utf-8', newline='').write(s)
print('appended', s.count(NL))
