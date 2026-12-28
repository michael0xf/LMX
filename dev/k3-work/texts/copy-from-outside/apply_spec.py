# apply_spec.py ROOT: the contract's twin of html 14.3.1 (the text is fable_pc's): a path from outside into a copy. To be laid together with kernel 231, not before: 230 still answers such a path.
# Afterwards: python3 tools/docs_spec_manifest.py ROOT fix
import sys
R=sys.argv[1].rstrip('/')+'/'
E0="The `copy` record remains written in the source graph; its namespace effect does not replace source syntax."
E=E0+" A path from outside, such as `Copied\\x`, reads what is written and does not see the result of the copy; to work with the fields of the result, take it into the frame: `c :@ (copy(@Original))`, then `c\\x`."
U0="В исходном графе остаётся запись `copy`; результат её потребления namespace не подменяет написанный исходник."
U=U0+" Путь извне, например `Copied\\x`, читает записанное и результата copy не видит; чтобы работать с полями результата, его берут в кадр: `c :@ (copy(@Original))`, затем `c\\x`."
def ed(f,*prs):
    s=open(R+f,encoding='utf-8',newline='').read()
    for a,c in prs:
        assert s.count(a)==1,(f,s.count(a),a[:70]); s=s.replace(a,c)
    open(R+f,'w',encoding='utf-8',newline='').write(s)
ed('docs/spec/LMX_semantics.en.md',(E0,E)); ed('docs/spec/LMX_semantics.ru.md',(U0,U)); ed('provenance/semantics-book.md',(E0,E),(U0,U))
print('the path into a copy lies in docs/spec')
