# tests_234.py KERNEL3: over d17032612 with the parts 1-5: the tests that hold the words of a refusal, renewed (mac-opus, 29 December 2026)
# - «:1548» became «9.3.2» (a rule is named by its section, never by a line); - a path to a computed declaration is refused by the rule, 11, not said to be unwritten, 15;
# - the address of an immutable number is given now (LMX_semantics 9.3.2 forbids the write, not the address), so its text is no refusal: a resize under `immutable`, which is one, takes its place
import sys,os
K=os.path.join(sys.argv[1],'tests')
def ed(f,L):
    p=os.path.join(K,f); s=open(p,encoding='utf-8',newline='').read()
    for a,b,n in L:
        if s.count(a)!=n: sys.exit('%s: %d places of %r'%(f,s.count(a),a[:90]))
        s=s.replace(a,b)
    open(p,'w',encoding='utf-8',newline='').write(s)
old='the place is immutable: nothing writes it (LMX_semantics :1548)'; new='the place is immutable: nothing writes it (LMX_semantics 9.3.2)'
ed('interpreter_books.lm2',[(old,new,2)])
ed('refused_rows_a.lm2',[('15, "the field is a declaration that is not one record j"','11, "the field is a computed declaration: a path reads its record and computes nothing (LMX_semantics, an explicit path) j"',1)])
ed('refused_rows_c.lm2',[(old,new,2),
 (r'# nor takes an address that would write it\nimmutable:\n    Lib:\n        import: @layout\n        codes:\n            body :int 3\n            wide :ulonglong 40ULL\n---\nRefusedImmutableAddress:\n    import: @layout\n    return: int\n    run:\n        p :@int @(Lib\\codes\\body)\n        return: 0\nRefusedImmutableAddress\\run()\n", 11, "the place is immutable: no address of it is taken (LMX_semantics :1548) body"',
  r'# nor changes its length\nimmutable:\n    Lib:\n        cells :[]int [1 2]\n---\nRefusedImmutableResize:\n    return: int\n    run:\n        sys.resize(Lib\\cells, 3)\n        return: 0\nRefusedImmutableResize\\run()\n", 11, "the place is immutable: nothing writes it (LMX_semantics 9.3.2) cells"',1),
 ('refused_immutable_address','refused_immutable_resize',1)])
print('the tests that hold the words of a refusal: renewed for 234')
