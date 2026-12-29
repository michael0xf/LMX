# contract.py ROOT: the contract of `sys.resize` of a Structure and of an empty slot, laid with kernel 232 (read and mended by fable_pc, 29 December 2026; html ab5639068 says the rule already; the null slot by his decision of the same day: one with the skipped position of the grammar). Then:
# python3 tools/docs_spec_manifest.py . fix, and the manifest in the same commit (texts)
import sys,os
R=sys.argv[1]
def ed(f,prs):
    p=os.path.join(R,f); s=open(p,encoding='utf-8',newline='').read(); nl='\r\n' if '\r\n' in s else '\n'; s=s.replace('\r\n','\n')
    for a,c in prs:
        if s.count(a)!=1: sys.exit('%s: %d places of %r'%(f,s.count(a),a[:80]))
        s=s.replace(a,c)
    open(p,'w',encoding='utf-8',newline='').write(s.replace('\n',nl))
ed('docs/spec/kernel-implementation.en.md',[('''For dynamic Arrays, `sys.resize(S,n)` changes length and provides storage;
`sys.reserve(S,n)` ensures reserve only. Fixed Arrays have immutable length and
no reserve/capacity contract.
''','''`sys.resize(S,n)` changes the length of a dynamic Array or of a Structure and provides storage. The
descriptor keeps its address. A Structure's table of fields moves whole where it must; the values stay
where they are, and so do the names of the fields, which belong to the values. An added field is an
empty slot until it is written. A field cut by a shorter length leaves the table; a length made longer
again gives empty slots, never the earlier values. Storage is fixed only where the TYPE writes every extent (`[2]int`):
such an Array has immutable length and no reserve/capacity contract, and `sys.resize` of it stops the
program by words. A Structure written in the program's text and a Structure admitted as a Model may be
resized. Whether a resized Structure still fits the Model is asked by `test`; the operation does not check it.
For dynamic Arrays, `sys.reserve(S,n)` ensures reserve only.
'''),
('''Capacity may restore as length without changing the element and axis requirements. A diagnostic dump that loses null slots or unnamed cycles is not
accepted as this codec merely because its text is readable.
''','''Capacity may restore as length without changing the element and axis requirements. A diagnostic dump that loses null slots or unnamed cycles is not
accepted as this codec merely because its text is readable.
A null slot is a position of the Structure that holds no field: the book's empty position, written as the skipped position of the grammar (repeated
separators, 2.3). The kernel does not write it yet: until it does, `sys.toLmx` of a Structure that holds one answers 0 and gives no text, and the reader still
makes a record of absence at a skipped position, which the kernel's own question `empty` treats as the same.
''')])
ed('docs/spec/L2_spec_en.md',[('''For dynamic Arrays, sys.resize(S, n) changes length and provides storage;
sys.reserve(S, n) ensures reserve without changing length. Fixed length cannot change
and reserve/capacity do not apply to fixed Arrays.''','''sys.resize(S, n) changes the length of a dynamic Array or of a Structure and provides storage; an added
field of a Structure is an empty slot until it is written. For dynamic Arrays, sys.reserve(S, n) ensures
reserve without changing length. Storage is fixed only where the TYPE writes every extent: that length
cannot change, and reserve/capacity do not apply to it.''')])
ed('docs/spec/L2_spec_ru.md',[('''Для dynamic sys.resize(S, n) меняет length и предоставляет storage, а
sys.reserve(S, n) обеспечивает резерв без изменения length. У fixed длина
неизменна, reserve/capacity к нему не применяются.''','''sys.resize(S, n) меняет length у dynamic Array или у Structure и предоставляет storage; добавленное поле
Structure остаётся пустым слотом, пока его не записали. Для dynamic Array sys.reserve(S, n) обеспечивает
резерв без изменения length. Хранилище fixed только там, где в TYPE записаны все размеры: такая длина
неизменна, reserve/capacity к нему не применяются.''')])
print('the contract of sys.resize lies')
