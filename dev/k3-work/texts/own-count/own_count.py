# own_count.py OUTFOLDER CASE...: for each case of the acceptance table a test own_CASE.lm2 that holds the case compiled and runs its entry by the interpreter from the program's own graph.
# The rows of C calls and the addresses of methods are those of a real program; the case's own methods are left to the interpreter: their rows in the arena are renamed `address`.
# It prints `RESULT CASE ...` in the words of haiku's wrapper; the entry is OwnCase\run and gives 0 whatever the case gives.
import sys,os,re,glob
root=os.path.dirname(os.path.abspath(__file__)); root=os.path.normpath(os.path.join(root,'../../../..'))
table={}
for l in open(os.path.join(root,'tools/lmx_dev/acceptance_cases.tsv'),encoding='utf-8'):
    f=l.rstrip('\n').split('\t')
    if len(f)>3 and not l.startswith('#'): table[f[0]]=f
tests=os.path.join(root,'lmx-dev/kernel-3/tests')
MODES='immutable|independent|const|dynamic|required'
def named_in(s):
    # the names of a file's top level, and those that stand under a line of a mode, `immutable:`, one step in
    names=re.findall(r'^([A-Za-z_][A-Za-z0-9_]*):',s,re.M)
    for block in re.findall(r'^(?:%s):[ ]*\n((?:(?:[ ].*)?\n)+)'%MODES,s,re.M): names+=re.findall(r'^    ([A-Za-z_][A-Za-z0-9_]*):',block,re.M)
    return [n for n in names if n not in MODES.split('|')]
tops={}; text={}
for p in glob.glob(tests+'/*.lm2'):
    s=open(p,encoding='utf-8').read(); text[p]=s
    for m in named_in(s):
        if m not in ('include','import','end','external','const','layout','types','os'): tops.setdefault(m,p)
def named_c(path,out,case):
    # the C files that the case is built with stand in CASE.sources beside it; the wrapped case is built with the same
    s=path[:-4]+'.sources'
    if os.path.exists(s): open(os.path.join(out,'own_%s.sources'%case),'w',encoding='utf-8').write(open(s,encoding='utf-8').read())
def beside(path,out):
    # a case of a library lies in the library's tests: its folder is read too, and the files it leans on are laid beside own_CASE.lm2, where the preparation looks for them
    if os.path.dirname(path)==tests: return
    for p in glob.glob(os.path.dirname(path)+'/*.lm2'):
        s=open(p,encoding='utf-8').read(); text[p]=s
        for m in named_in(s):
            if m not in ('include','import','end','external','const','layout','types','os'): tops[m]=p
    todo=[path]; done=set()
    while todo:
        p=todo.pop()
        if p in done or os.path.dirname(p)!=os.path.dirname(path): continue
        done.add(p); to=os.path.join(out,os.path.basename(p))
        assert not os.path.exists(to) or open(to,encoding='utf-8').read()==text[p],to+' stands already and is another file'
        open(to,'w',encoding='utf-8').write(text[p])
        for m in set(re.findall(r'\b([A-Z][A-Za-z0-9_]*)\b',re.sub(r'#.*','',text[p]))):
            if m in tops: todo.append(tops[m])
def modules(path):
    # the modules of the case's file and of the files of the tests it leans on, at any remove
    seen,todo,names=set(),[path],[]
    while todo:
        p=todo.pop()
        if p in seen or p not in text: continue
        seen.add(p); names+=[m for m,q in tops.items() if q==p]
        for m in set(re.findall(r'\b([A-Z][A-Za-z0-9_]*)\b',re.sub(r'#.*','',text[p]))):
            if m in tops: todo.append(tops[m])
    return sorted(set(names))
out=sys.argv[1]; os.makedirs(out,exist_ok=True)
for case in sys.argv[2:]:
    beside(os.path.normpath(os.path.join(tests,table[case][1])),out); named_c(os.path.normpath(os.path.join(tests,table[case][1])),out,case); entry=table[case][2]; steps=entry.split('\\'); G='Own'+''.join(w.capitalize() for w in case.split('_'))
    if entry=='-': print(case,'its entry is the root: not made'); continue
    walk=''.join('        at := %s\\holder_name\\step(at "%s" 1)\n        if: at = 0\n            return: 1\n%s'%(G,s,'        group := at\n' if k==len(steps)-2 else '') for k,s in enumerate(steps))
    marks=''.join('        at := %s\\holder_name\\step(group "%s" 0)\n        if: at != 0\n            left := left + %s\\arena_holder\\addressed(arena at)\n'%(G,m,G) for m in modules(os.path.normpath(os.path.join(tests,table[case][1]))))+'        at := group\n'
    open(os.path.join(out,'own_%s.lm2'%case),'w',encoding='utf-8').write('''include: "<stddef.h>"

# made by dev/k3-work/texts/own-count/own_count.py: the entry of the case `%s`, compiled with this program, run by the interpreter
%s:
    import: @layout
    holder_name:
        holder :@KernelLmx
        name :@char
        # 1 where the name is a step of the entry; a module that the translator has left out is no fault
        wanted :int
        return: @KernelLmx
        step:
            arena :@KernelArena Thread\\item_to_ref_KernelArena\\arena(Thread\\ref_lmx\\current())
            found :@@ Walk\\arena_named_to_ref_ref\\found(arena holder Names\\arena_bytes_count\\find(arena name Memory\\text\\measure(name)))
            if: found = 0 && wanted = 0
                return: 0
            if: found = 0
                c.printf("NOT-RUN %s no name %%s in the program\\n" name)
                return: 0
            return: (cast: (@KernelLmx) found@)
    ---
    arena_holder:
        arena :@KernelArena
        holder :@KernelLmx
        return: int
        # every method of the program under holder: its call goes to the interpreter, its address stays
        addressed:
            cells :@@ (cast: (@@) holder\\storage)
            changed :int 0
            at :size_t 0U
            while: at < length(holder)
                if: cells[at] != 0
                    if: Records\\value\\type_of((cast: (@byte) cells[at])) = Types\\arena_to_ref_lmx\\structure(arena)
                        under :@KernelLmx (cast: (@KernelLmx) cells[at])
                        if: under\\parent = holder
                            held :@KernelLmx Tables\\arena_key\\native(arena under)
                            if: held != 0
                                if: length(held) = 1U
                                    number :@@ (cast: (@@) held\\storage)
                                    if: Names\\arena_address_record\\bind(arena number[0] Names\\arena_bytes_count\\intern(arena "address" 7U)) = 0
                                        changed := changed + 1
                            changed := changed + %s\\arena_holder\\addressed(arena under)
                at := at + 1U
            return: changed
    ---
    return: int
    run:
        never :int 0
        if: never != 0
            %s()
        arena :@KernelArena Thread\\item_to_ref_KernelArena\\arena(Thread\\ref_lmx\\current())
        at :@KernelLmx Thread\\item_to_ref_lmx\\graph(Thread\\ref_lmx\\current())
        group :@KernelLmx at
        left :int 0
%s%s        its_row :@KernelLmx Tables\\arena_key\\native(arena at)
        if: its_row != 0
            # the entry too is the interpreter's
            if: Names\\arena_address_record\\bind(arena ((cast: (@@) its_row\\storage))[0] Names\\arena_bytes_count\\intern(arena "address" 7U)) != 0
                c.printf("NOT-RUN %s the entry would be run by its machine code\\n")
                return: 0
        value :@StaticValue (cast: (@StaticValue) Memory\\count_size\\allocate(1U sizeof(StaticValue)))
        if: value = 0
            return: 1
        rule :@char 0
        flow :int Interpreter\\arena_group_method_arguments_result_rule_to_int\\run(arena group at 0 value @rule 0 0)
        if: arena\\turn_ended != 0
            flow := Interpreter\\flows\\ended
        # a turn of the program ends the turn of this one: the letters go, and the next turn begins at the entry, as in a program that is not wrapped
        if: flow = Interpreter\\flows\\ended
            arena\\turn_ended := 0
            Memory\\address\\free(value)
            sys.endturn()
        if: flow = Interpreter\\flows\\returned
            c.printf("RESULT %s value state=%%d negative=%%d magnitude=%%llu (methods left to the interpreter: %%d)\\n" value\\state value\\negative value\\magnitude left)
        else:
            if: rule != 0
                c.printf("RESULT %s refused %%s\\n" rule)
            else:
                c.printf("RESULT %s flow %%d\\n" flow)
        Memory\\address\\free(value)
        return: 0
end: %s
'''%(case,G,case,G,entry,marks,walk,case,case,case,case,G)); print('own_%s.lm2'%case,G+'\\run')
