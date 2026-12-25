# records.py TESTSFOLDER: two records of the walk for the computed step, laid by words into walk-own-reference.txt
import sys,os
p=os.path.join(sys.argv[1],'walk-own-reference.txt'); s=open(p,encoding='utf-8').read()
i=s.index('== path_member_is_a_place 647 90\n'); j=s.index('== path_member_is_a_place_in_a_compound ',i); r=s[i:j]
src=r[r.index('\n')+1:r.index('list code')]
def rec(name,line,exp):
    a=src.replace('        q\\wide := 1\n','        %s\n'%line); assert a!=src
    return '== %s %d %d\n%s%s'%(name,len(a.encode()),len(exp.encode()),a,exp)
# «A computation Structure in a slot evaluates in the current frame and must return the pointer for the next transition»: `q\@a` is the place a of the frame, an int, and not a field of q;
# `q\(q)\wide` goes on from the pointer q
new=rec('path_ends_in_a_computed_step','q\\@a := 1','list code\n  (:= (\\ q<@Rec> (pre @ a<int>)<@int>)<int> 1<int>)<int>\ntext (@(lm_s\\formal_0))[0] := 1\n')+rec('path_goes_on_from_a_computed_step','q\\(q)\\wide := 1','list code\n  (:= (\\ q<@Rec> q<@Rec> wide<long>)<long> 1<long>)<long>\ntext (lm_s\\formal_19)\\wide := 1\n')
open(p,'w',encoding='utf-8').write(s[:j]+new+s[j:]); print('walk-own-reference.txt 2')
# the checker prints a computed step as the expression it is; the steps before it are not walked
p=os.path.join(sys.argv[1],'walk_check.lm2'); t=open(p,encoding='utf-8').read()
def lay(o,n):
    global t
    assert t.count(o)==1,o; t=t.replace(o,n)
lay('''                    if: use = 5 && at >= 1U
                        if: stepping = 0
''','''                    if: use = 5 && at != 0U && at = computed_at
                        computed :@@ inner + at
                        if: Printer\\arena_place\\field(arena computed) = Printer\\field\\group
                            computed := (cast: (@@) (cast: (@KernelLmx) computed@)\\storage)
                        used := WalkCheck\\state_slot_written_used_given_to_size_t\\tree(state computed written used 0)
                        stepping := Walk\\state_slot_out_to_int\\start(state computed bc)
                        at := at + 1U
                        continue
                    if: use = 5 && at >= 1U
                        state\\steptype := 0
                        if: stepping = 0 && at > computed_at
''')
lay('''                stepping :int 0
                bc :@WalkType 0
''','''                stepping :int 0
                computed_at :size_t 0U
                if: use = 5
                    computed_at := Operations\\list_slot_to_size_t\\computed_step(state\\ops slot)
                bc :@WalkType 0
''')
open(p,'w',encoding='utf-8').write(t); print('walk_check.lm2 2')
