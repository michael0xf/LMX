# apply_delta.py KERNELFOLDER, over root-group (opus, 27 December): the local of the root for `Rs :@ (` fields `)` is declared as the method that takes it wants it, by the TYPE written, `@`.
# It was declared by what stands in it, `KernelLmx *`, and handed as `void **`: TinyCC and GCC 14 refuse that
import sys
def ed(f,*prs):
    q=sys.argv[1]+'/'+f; s=open(q,encoding='utf-8').read()
    for a,c in prs:
        assert s.count(a)==1,(f,s.count(a),a[:130]); s=s.replace(a,c)
    open(q,'w',encoding='utf-8').write(s)
ed('walk.lm2',('''                if: local_model != 0
                    word := Names\\arena_bytes_count\\intern(arena "@KernelLmx" 10U)
''','''                if: local_model != 0 && (state\\method != state\\code_root || Printer\\arena_name_word\\equals(arena word "@") = 0)
                    word := Names\\arena_bytes_count\\intern(arena "@KernelLmx" 10U)
'''))
print('root-group delta lies')
