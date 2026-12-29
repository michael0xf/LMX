# contract.py ROOT: «An Array of Structures» in provenance/semantics-book.md, both languages (the text is fable_pc's, 29 December 2026, by the order of the author of that day). It goes out with the
# kernel whose instances merge's copier makes. Then python3 tools/build_semantics.py, python3 tools/docs_spec_manifest.py . fix, and the manifest in the same commit: contracts232.sh does all (texts)
import sys,os
R=sys.argv[1]
EN='''**An Array of Structures.** A place declared with a Structure TYPE and no source holds a new instance of that Structure. The author, 29 December 2026: «В документации новый экземпляр создаёт только merge. Меняйте семантику на создание новых экземпляров». An instance is made in one way, merge's: the deep copy with one map ([14.3.3](#merge-graph-copy)); the place is filled as if the program had written `merge(@Model, ())` for it. Nothing of the instance is shared with Model. The instance keeps the parent that merge gives it; the Array holds it by its address and does not become its parent.

| Declaration | The elements | After `arr[0]\\n := 5` |
| --- | --- | --- |
| `arr :[2]Model` | Two new instances | Only the element 0 is changed; Model stays |
| `arr :[]Model [Model Model]` | Two new instances | Only the element 0 is changed; Model stays |
| `arr :[]Model [@Model @Model]` | Model itself, twice; its parent is not changed | Both elements and `Model\\n` are 5 |
| `arr :[]@Model` | Pointers; nothing is made | — |

The same holds at any depth: after `arr[0]\\detail\\n := 5` neither `arr[1]\\detail\\n` nor `Model\\detail\\n` changes. `sys.resize` adds new instances. `arr[1] := @Other` puts a reference; `arr[0] := Other` writes the fields of Other by position into the Structure that stands there.
'''
RU='''**Массив структур.** Место, объявленное с типом-структурой и без источника, держит новый экземпляр этой Structure. Автор, 29 декабря 2026 года: «В документации новый экземпляр создаёт только merge. Меняйте семантику на создание новых экземпляров». Экземпляр создаётся одним способом, способом merge: глубокой копией с единой картой ([14.3.3](#merge-graph-copy)); место заполняется так, как если бы программа написала для него `merge(@Model, ())`. С Model у экземпляра нет ничего общего. Экземпляр сохраняет parent, который дал ему merge; массив держит его адресом и его родителем не становится.

| Объявление | Элементы | После `arr[0]\\n := 5` |
| --- | --- | --- |
| `arr :[2]Model` | Два новых экземпляра | Меняется только элемент 0; Model прежняя |
| `arr :[]Model [Model Model]` | Два новых экземпляра | Меняется только элемент 0; Model прежняя |
| `arr :[]Model [@Model @Model]` | Сама Model, дважды; её parent не меняется | Оба элемента и `Model\\n` равны 5 |
| `arr :[]@Model` | Указатели; ничего не создаётся | — |

То же на любой глубине: после `arr[0]\\detail\\n := 5` не меняются ни `arr[1]\\detail\\n`, ни `Model\\detail\\n`. `sys.resize` добавляет новые экземпляры. `arr[1] := @Other` ставит ссылку; `arr[0] := Other` записывает поля Other по позиции в Structure, которая там стоит.
'''
def para(f,first,last,new):
    p=os.path.join(R,f); s=open(p,encoding='utf-8',newline='').read(); nl='\r\n' if '\r\n' in s else '\n'; s=s.replace('\r\n','\n')
    if s.count(first)!=1: sys.exit('%s: %d places of %r'%(f,s.count(first),first))
    i=s.index(first); j=s.index(last,i); j=s.index('\n',j)+1
    if j-i>4000: sys.exit('%s: the paragraph is longer than it was'%f)
    open(p,'w',encoding='utf-8',newline='').write((s[:i]+new+s[j:]).replace('\n',nl))
# the source of both editions; docs/spec/LMX_semantics.{en,ru}.md are built from it: python3 tools/build_semantics.py
para('provenance/semantics-book.md','**An Array of Structures.**','the same assignment turns the pointer.',EN)
para('provenance/semantics-book.md','**Массив структур.**','то же присваивание переставляет указатель.',RU)
print('the contract of an Array of Structures lies')
