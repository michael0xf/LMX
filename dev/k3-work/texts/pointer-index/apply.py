# apply.py KERNELFOLDER: an index over a pointer to a Structure, `b[1]\x` for b :@Body, is refused by words; it gave C that does not build (find of cloud-sonnet-3; over ../path-read)
import sys
D=sys.argv[1]+'/'
def edit(f,pairs):
    t=open(D+f,encoding='utf-8').read()
    for a,b in pairs:
        if t.count(a)!=1: sys.exit('%s: %d times: %s'%(f,t.count(a),a[:120]))
        t=t.replace(a,b)
    open(D+f,'w',encoding='utf-8').write(t)
edit('walk.lm2',[(r"""                else:
                    celled :int -1
                    if: state\flat != 0 && (base_seen != 1 ||""",r"""                else:
                    # `b[1]` for b :@Body: a pointer holds the address of one Structure, whose neighbours in memory are none of the program's; C would step by the size of the kernel's own record
                    if: base_seen = 1 && state\found != 0 && Walk\state_model_to_ref_lmx\of_type(state state\found 0) != 0
                        return: Walk\state_form_to_int\note(state "an index over a pointer to one Structure" 0)
                    celled :int -1
                    if: state\flat != 0 && (base_seen != 1 ||""")])
