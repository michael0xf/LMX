# left_out_c.py FILE.c [more]: the calls of the kernel that leave a default out, taken from the C, where nothing can hide (opus, 24 December). A default that is left out is read by a path from the graph of the program:
# `l_Records_place_declared_to_ref_chosen…(l_Records_owner_index_…(… lm0_graph, 702U, "group"…)…)`. Told: the method whose body holds the read, how many such reads, and the names on the path. A method that only hands the pointer on
# is counted at the end and not listed: it needs the pointer because of the others
import re,sys
READ=re.compile(r'l_Records_place_declared_to_ref_chosen\w*\(')
for path in sys.argv[1:]:
    t=open(path,encoding='latin-1').read(); takes=0; found=0
    for m in re.finditer(r'^(?:static )?[^\n;{}]*?\b(l_\w+)\(([^\n]*)\)\n\{\n(.*?)\n\}\n',t,re.M|re.S):
        name,formals,body=m.groups()
        takes+=formals.startswith('KernelLmx * lm0_graph')
        paths={}
        for r in READ.finditer(body):
            i=r.end(); d=1
            while i<len(body) and d:
                d+= (body[i]=='(')-(body[i]==')'); i+=1
            inside=body[r.end():i-1]
            if 'lm0_graph' in inside:
                key='\\'.join(dict.fromkeys(x.replace('\\\\','\\') for x in re.findall(r'"([^"]*)"',inside))); paths[key]=paths.get(key,0)+1
        if paths:
            found+=sum(paths.values()); print(re.sub(r'_[0-9a-f]{16}$','',name)); [print(f'    {n} x {k}') for k,n in paths.items()]
    print(f'{path}: {found} reads of a default from the graph; {takes} methods take the pointer to it')
