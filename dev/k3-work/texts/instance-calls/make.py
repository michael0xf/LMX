# A bare name in a method writes the call's own place; the field of the instance is written by a leading backslash (LMX_semantics 7.2.2: «A bare input x in an active call reads the selected logical place; `D\x` addresses the original graph»)
# make.py OUT: the probes of plan 72 (opus, 2 January 2027): a method called on an instance; each form with and without `independent:`, with the method straight in the Structure and in a block `up:`
import sys,os
O=sys.argv[1]; os.makedirs(O,exist_ok=True)
def model(ind,up):
    b=['Model:','    n :int 7']+(['    ---','    up:','        return: int','        run:','            \\n := \\n + 1','            return: \\n'] if up else ['    ---','    return: int','    bump:','        \\n := \\n + 1','        return: \\n'])
    return ['    independent:']+['        '+x for x in b] if ind else b
def prog(ind,up,before,body):
    m=model(ind,up); out=['ProbeData:','    x :int 1']
    if not ind: out+=m
    out+=['Probe:','    import: @layout']+(m if ind else [])+['    '+x for x in before]+['    return: int','    run:']+['        '+x for x in body]
    return '\n'.join(out)+'\n'
for ind in (0,1):
    for up in (0,1):
        c='up\\run' if up else 'bump'; t='%s%s'%('i' if ind else 'r','u' if up else 'd')
        F={'input':(['Go:','    target :@Model','    ---','    return: int','    call:','        return: target\\%s()'%c],['item :@Model (merge(@Model ()))','item\\n := 5','return: Probe\\Go\\call(item) * 10 + item\\n + Model\\n']),   # 6 6 7 = 73
           'local':([],['item :@Model (merge(@Model ()))','item\\n := 5','r :int item\\%s()'%c,'return: r * 10 + item\\n + Model\\n']),   # 73
           'index':([],['xs :[3]Model','xs[2]\\n := 20','i :size_t 1U + 1U','r :int xs[i]\\%s()'%c,'return: r * 2 + xs[2]\\n + xs[0]\\n']),   # 42+21+7 = 70
           'fixed':([],['xs :[3]Model','xs[2]\\n := 20','r :int xs[2]\\%s()'%c,'return: r * 2 + xs[2]\\n + xs[0]\\n']),   # 70
           'address':([],['a :@Model (merge(@Model ()))','a\\n := 5','fn :@Calls\\Host @(a\\%s)'%c,'r :int fn(@ProbeData)','return: r * 10 + a\\n + Model\\n'])}   # 73
        for k,(b,d) in F.items(): open(os.path.join(O,'%s_%s.lm2'%(k,t)),'w').write(prog(ind,up,b,d))
