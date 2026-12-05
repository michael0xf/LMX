import io, re

P = '/mnt/c/Nyasha_Planet/LMX/build2/coder-probes/d2core/l2_frontend_core.lm2'
NEW = 'root_call'

s = io.open(P, encoding='utf-8', newline='').read()
NL = chr(10)
start = s.find('fn: lm_compiler_registry_validate')
end = s.find('end: lm_compiler_registry_validate')
assert start > 0 and end > start
region = s[start:end + len('end: lm_compiler_registry_validate')]
region_fixed = re.sub(r'\bnode\b', NEW, region)
s = s[:start] + region_fixed + s[end:]
io.open(P, 'w', encoding='utf-8', newline='').write(s)
print('word-boundary rename done:', region_fixed.count(NEW))
