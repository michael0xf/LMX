from pathlib import Path
p=Path('selfbuild/tools/build.lm2')
b=p.read_bytes()
old=rb'LMX_TYPE_UNINIT_GRAPH_LMX_REF 1001029\n'
assert b.count(old)==1
p.write_bytes(b.replace(old,old+rb'    LMX_TYPE_UNINIT_ARRAY 1001030\n'))
