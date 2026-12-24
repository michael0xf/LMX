# apply_check.py TESTSFOLDER: interpreter_check.lm2: the four programs that end their turn have the outcome `ended`, no value 0
import sys,os
p=os.path.join(sys.argv[1],'interpreter_check.lm2'); L=open(p,encoding='utf-8').read().split('\n'); n=0
for i,l in enumerate(L):
    if 'InterpreterCheck\\text_expected_rule_to_int\\program(' in l and 'sys.endturn()' in l and l.endswith('" 0 0)'):
        L[i]=l[:-len(' 0 0)')]+' 0 "the turn ended")'; n+=1
assert n==4,n
t='\n'.join(L)
o='the call does not return; the answer is 0; a method'; assert t.count(o)==1; t=t.replace(o,'the call does not return; the run tells no value but that the turn ended; a method')
i=t.index('    text_expected_rule_to_int:\n') if '    text_expected_rule_to_int:\n' in t else -1; assert i>0
o='''                if: flow = Interpreter\\flows\\refused && said != 0
'''
j=t.index(o,i); t=t[:j]+'''                if: flow = Interpreter\\flows\\ended && result\\state != Static\\states\\known
                    said := "the turn ended"
                if: (flow = Interpreter\\flows\\refused || flow = Interpreter\\flows\\ended) && said != 0
'''+t[j+len(o):]
open(p,'w',encoding='utf-8').write(t); print('interpreter_check.lm2',n)
