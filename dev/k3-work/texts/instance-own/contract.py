# contract.py ROOT: «An Array of Structures» in docs/spec/LMX_semantics.{en,ru}.md and provenance/semantics-book.md (the text is fable_pc's, 29 December 2026, from the author's words of that day), and the
# debt of the kernel beside it, with kernel 232. Then python3 tools/docs_spec_manifest.py . fix, and the manifest in the same commit (texts)
import sys,os
R=sys.argv[1]
EN='''**An Array of Structures.** In `[]Model` the name `Model` is a requirement for the target of each element: an element holds a reference to an existing Structure compatible with Model. The author, 29 December 2026: «Это пример не двух Model, а массива указателей на совместимые с Model структуры.» The book says the same of these declarations: «Model denotes an existing admissible value», «References to Model retain the same target» ([the book, guide 6.2](../../html/LMX_semantics_guide.en.md#sized-array-declarations)). No declaration makes a Structure for an element. `[]Model` and `[]@Model` mean the same; `type` answers the TYPE as it is written.

| Declaration | The elements | After `arr[0]\\n := 5` |
| --- | --- | --- |
| `arr :[2]Model` | Two places with no target | The step stops at the empty reference |
| `arr :[]Model [@Model @Model]` | Model itself, twice; its parent is not changed | Both elements and `Model\\n` are 5 |
| `arr :[]Model [(merge(@Model, ())) (merge(@Model, ()))]` | Two Structures of the program's own, each a deep copy by one map | Only the element 0 is changed; `Model\\n` stays |

`arr[1] := @Other` turns the reference. `arr[0] := Other` writes the fields of Other by position into the Structure the element refers to, in the second form into Model itself. `sys.resize` adds places with no target. A program that wants Structures of its own writes them, by `merge` or as groups in the list; `copy(@Model)` is shallow and shares Model's records.

A debt of the kernel: up to kernel 232 a declaration without a list, and `sys.resize`, make hidden incomplete copies of Model for the elements. Where Model holds a Structure of data or an Array, whose storage such copies would share, kernel 232 stops the program by words. The hidden copies go in kernel 233, and `[]Model` and `[]@Model` get one description of their storage, steps and assignment.
'''
RU='''**Массив структур.** В `[]Model` имя `Model` — требование к цели каждого элемента: элемент хранит ссылку на существующую Structure, совместимую с Model. Автор, 29 декабря 2026 года: «Это пример не двух Model, а массива указателей на совместимые с Model структуры.» То же говорит книга об этих объявлениях: «Model обозначает существующее допустимое значение», «Ссылки на Model сохраняют ту же цель» ([книга, путеводитель 6.2](../../html/LMX_semantics_guide.ru.md#sized-array-declarations)). Никакое объявление не создаёт Structure для элемента. `[]Model` и `[]@Model` означают одно и то же; `type` отвечает TYPE так, как он записан.

| Объявление | Элементы | После `arr[0]\\n := 5` |
| --- | --- | --- |
| `arr :[2]Model` | Два места без цели | Шаг останавливается на пустой ссылке |
| `arr :[]Model [@Model @Model]` | Сама Model, дважды; её parent не меняется | Оба элемента и `Model\\n` равны 5 |
| `arr :[]Model [(merge(@Model, ())) (merge(@Model, ()))]` | Две собственные Structure программы, каждая — глубокая копия с единой картой | Меняется только элемент 0; `Model\\n` прежняя |

`arr[1] := @Other` поворачивает ссылку. `arr[0] := Other` записывает поля Other по позиции в Structure, на которую ссылается элемент, во второй форме — в саму Model. `sys.resize` добавляет места без цели. Программа, которой нужны собственные Structure, пишет их: через `merge` или группами в списке; `copy(@Model)` поверхностный и делит записи с Model.

Долг ядра: ядра до 232 включительно при объявлении без списка и при `sys.resize` создают для элементов скрытые неполные копии Model. Там, где у Model есть структура с данными или массив, хранилище которых такие копии делили бы, ядро 232 останавливает программу словами. Скрытые копии уходят в ядре 233, и `[]Model` и `[]@Model` получают одно описание хранения, шагов и присваивания.
'''
def para(f,first,last,new):
    p=os.path.join(R,f); s=open(p,encoding='utf-8',newline='').read(); nl='\r\n' if '\r\n' in s else '\n'; s=s.replace('\r\n','\n')
    if s.count(first)!=1: sys.exit('%s: %d places of %r'%(f,s.count(first),first))
    i=s.index(first); j=s.index(last,i); j=s.index('\n',j)+1
    if j-i>4000: sys.exit('%s: the paragraph is longer than it was'%f)
    open(p,'w',encoding='utf-8',newline='').write((s[:i]+new+s[j:]).replace('\n',nl))
para('docs/spec/LMX_semantics.en.md','**An Array of Structures.**','the same assignment turns the pointer.',EN)
para('docs/spec/LMX_semantics.ru.md','**Массив структур.**','то же присваивание переставляет указатель.',RU)
para('provenance/semantics-book.md','**An Array of Structures.**','the same assignment turns the pointer.',EN)
print('the contract of an Array of Structures lies')
