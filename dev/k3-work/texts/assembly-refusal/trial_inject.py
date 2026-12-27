# only for a trial: the assembly refuses wherever a method that only a field names was written
import sys
q=sys.argv[1]+'/unit.lm2'; s=open(q,encoding='utf-8').read()
a='''                if: Unit\\state_sinks_to_int\\needs(state gnodes entry_kind groups gbound) != 0
'''
assert s.count(a)==1,s.count(a)
s=s.replace(a,'''                if: state\\aimed_from != 0U
                    Unit\\arena_refused_word_node_to_int\\note(state\\arena @(state\\unwritten) "TRIAL the assembly refuses" state\\wanted)
                    return: 1
'''+a); open(q,'w',encoding='utf-8').write(s); print('injected')
