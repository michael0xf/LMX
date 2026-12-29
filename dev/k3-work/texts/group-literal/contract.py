# contract.py ROOT: a group written in code as the source of `copy` and `merge` (the text of the book is fable_pc's, 29 December 2026; html is laid by opus in the same hour), with kernel 232. Then
# python3 tools/docs_spec_manifest.py . fix, and the manifest in the same commit (texts)
import sys,os
R=sys.argv[1]
def ed(f,prs):
    p=os.path.join(R,f); s=open(p,encoding='utf-8',newline='').read(); nl='\r\n' if '\r\n' in s else '\n'; s=s.replace('\r\n','\n')
    for a,c in prs:
        if s.count(a)!=1: sys.exit('%s: %d places of %r'%(f,s.count(a),a[:80]))
        s=s.replace(a,c)
    open(p,'w',encoding='utf-8',newline='').write(s.replace('\n',nl))
BOOK='''<a id="written-group-per-execution"></a>
A group written in code as an expression is evaluated at each execution: a new Structure of the frame is made after the written text, with records of its own, and the text in the graph does not change. This is how a source of `copy` and `merge` is written: `position :@ (copy((value :int 0)))`, `m :@ (merge(@Leaf, (value :int 2)))`. A computed field, such as `value :int n + 1`, is computed once at that execution, in the order written, and its value stands in the record of the new Structure. Two executions of `copy((value :int 0))` therefore give two Structures with two distinct records: `copy` stays shallow, but its source has just been made and belongs to nobody else. What is made lives like anything made in the frame: unless published explicitly, it goes with the frame.

'''
BOOK_RU='''<a id="written-group-per-execution"></a>
Группа, записанная в коде как выражение, вычисляется при каждом исполнении: по записанному тексту создаётся новая Структура кадра с собственными записями, а текст в графе не меняется. Так пишут источник `copy` и `merge`: `position :@ (copy((value :int 0)))`, `m :@ (merge(@Leaf, (value :int 2)))`. Вычисляемое поле, например `value :int n + 1`, считается при этом исполнении один раз, в порядке записи, и его значение стоит в записи новой Структуры. Поэтому два исполнения `copy((value :int 0))` дают две Структуры с двумя разными записями: `copy` остаётся поверхностным, но его источник создан только что и больше никому не принадлежит. Созданное живёт как всё созданное в кадре: если его не опубликовать явно, оно уходит вместе с кадром.

'''
a='<a id="merge-graph-copy"></a>\n### Deep graph copying belongs to merge\n'
b='<a id="merge-graph-copy"></a>\n### Глубокое копирование графа относится к merge\n'
# the source of both editions; docs/spec/LMX_semantics.{en,ru}.md are built from it: python3 tools/build_semantics.py
ed('provenance/semantics-book.md',[(b,BOOK_RU+b),(a,BOOK+a)])
a='''copying or grouping does not. New independent mutable records require their
own ordinary construction.
'''
ed('docs/spec/kernel-implementation.en.md',[(a,a+'''
<a id="written-group-source"></a>
A group written in code as a source, `copy((value :int 0))`, `merge(@Leaf, (value :int n + 1))`, is evaluated at each execution: the receiver is given a
Structure just made after the written text, with a record of its own for each field and no parent. Each computed value is computed once, in the order
written, and stands in that new record; the text in the graph is not changed. Copy stays shallow and merge deep over this source. The result of a merge
whose first source is a written group has the TYPE `lmx`.

The rule holds for every group written in code as an expression. Four debts of the kernel remain, none of them a rule of the language:

- a written group whose evaluation a condition or a cycle decides (`a && merge(…)`, a branch of `choose` or of `c ? x : y`, the condition of `while`) is refused by
  the translator: «a written group as a source where C decides whether it is computed: take it into a place of its own first»; the interpreter computes it,
  and only when it is reached;
- a computed field whose TYPE is neither a system TYPE nor a pointer to one is refused by the translator: «a field of a written group whose TYPE is no system
  TYPE or a pointer to one, or with no one value»; the interpreter computes it;
- a computed field of a group inside a written group is refused by both the translator and the interpreter: «a computed field of a group inside a written group»;
- a written group given to a pointer input is not made anew: the input takes the address of the written Structure of the graph. This is lawful only where no
  difference can be seen: every field is constant, and the receiver neither writes through the pointer nor keeps it. The translator does not check this yet.
''')])
print('the contract of a written group lies')
