# apply_tests.py KERNEL3 (the folder that holds tests/): refused_rows_d.lm2 asked for the refusal «an Array field with a written value in a Structure held by value is not filled yet»; merge's copier fills such a
# field, so the row goes, and instance_text_field.lm2 and instance_array_field.lm2 ask for the value (texts, 29 December 2026; found by mac)
import sys,os,re
p=os.path.join(sys.argv[1],'tests/refused_rows_d.lm2'); s=open(p,encoding='utf-8',newline='').read()
L=s.split('\n'); at=[i for i,l in enumerate(L) if 'refused_array_field_text' in l]
if len(at)!=1 or 'RefusedRowsD\\first\\ask(' not in L[at[0]-2] or 'bad := bad + 1' not in L[at[0]+1]: sys.exit('refused_rows_d.lm2 has another shape')
del L[at[0]-2:at[0]+2]
open(p,'w',encoding='utf-8',newline='').write('\n'.join(L)); print('refused_rows_d: the row of the Array field is gone')
