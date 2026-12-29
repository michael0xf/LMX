# apply.py KERNEL: what the context keeps of the native descriptor is told to be asked again by a mark of its own, not by a write into the member `graph`: a method that names a member
# `graph` is taken for one that reaches the running graph (walk.lm2 reads_graph), so every program that copies, merges or joins started whole (opus's count, 28 December 2026; texts)
import sys,os
K=sys.argv[1]
def ed(f,prs):
    p=os.path.join(K,f); s=open(p,encoding='utf-8',newline='').read()
    for a,c in prs:
        if s.count(a)!=1: sys.exit('%s: %d places of %r'%(f,s.count(a),a[:90]))
        s=s.replace(a,c)
    open(p,'w',encoding='utf-8',newline='').write(s)
ed('layout.lm2',[('''            # the graph whose body was asked last and its native descriptor, 0 where it has none; graph is 0 where the answer is to be asked again
            graph :@KernelLmx, descriptor :@KernelLmx
''','''            # the graph whose body was asked last and its native descriptor, 0 where it has none; descriptor_stale is 1 where the answer is to be asked again. The mark is a
            # member of its own: a write into `graph` would make every method that binds a descriptor one that reaches the running graph (walk.lm2 reads_graph)
            graph :@KernelLmx, descriptor :@KernelLmx
            descriptor_stale :int
''')])
for f in ('tables.lm2','checkpoint.lm2'):
    ed(f,[('                    arena\\context\\graph := 0\n','                    arena\\context\\descriptor_stale := 1\n')])
ed('thread.lm2',[('''                if: context\\graph = graph
                    return: context\\descriptor
                context\\graph := graph
''','''                if: context\\graph = graph && context\\descriptor_stale = 0
                    return: context\\descriptor
                context\\descriptor_stale := 0
                context\\graph := graph
''')])
print('compact-start lies')
