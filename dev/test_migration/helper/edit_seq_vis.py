import io, os
D = r'C:\Nyasha_Planet\LMX\docs\spec'
NL = chr(10)
def edit(fn, old, new):
    p = os.path.join(D, fn)
    t = io.open(p, encoding='utf-8', newline='').read()
    assert t.count(old) == 1, (fn, t.count(old), old[:70])
    t = t.replace(old, new)
    io.open(p, 'w', encoding='utf-8', newline='').write(t)
    print('edited', fn)

edit('LMX_semantics_guide.ru.md',
 'Переменные и const становятся видимыми последовательно в своих областях. Объявления Structure и callable сохраняют\nдвустороннюю видимость; переменная-указатель на функцию её не сохраняет. Новая локальная переменная ветви не выходит за\nпределы ветви.',
 'Переменные, const и объявления Structure и callable становятся видимыми с объявления на лексическом уровне и ниже;\nдвусторонней видимости голых имён нет ни в DATA, ни в CODE. Новая локальная переменная ветви не выходит за пределы\nветви. Ранее написанный код не разрешает голым именем более позднее объявление; написанная ссылка вперёд или цикл\nстроится только прямыми переходами от доступной базы по полям/слотам, например `S\\[n]x`; их собирает обычное\nпостроение чистого графа. При входе runtime заполняет только аргументы и исполняет CODE; запись с головой (`K: ...`)\nв CODE — вызов.')

edit('LMX_semantics_guide.en.md',
 'Variables and const become visible sequentially in their scopes. Structure/callable declarations retain\nbidirectional visibility; a function-pointer variable does not. A new branch local does not escape the branch.',
 'Variables, const, and Structure/callable declarations become visible from their declaration onward on the lexical\nlevel and below; bare-name two-way visibility exists neither in DATA nor in CODE. A new branch local does not escape\nthe branch. Previously written code does not resolve a bare name to a later declaration; a written forward reference\nor cycle is built only by direct hops from an accessible base over fields/slots, e.g. `S\\[n]x`; the ordinary\nclean-graph construction collects them. At entry the runtime fills only the arguments and executes CODE; a headed\nrecord (`K: ...`) in CODE is a call.')

edit('implementation-notes.ru.md',
 'Именованные Structure и callable сохраняют двустороннюю видимость;\nпеременные и const по M14 от 2026-11-15 последовательны. Циклические ссылки на именованные Structure не являются\nошибкой.',
 'Все имена — переменные, const, именованные Structure и callable — видимы с объявления на лексическом уровне и ниже;\nдвусторонней видимости голых имён нет (уточнение автора). Написанная ссылка вперёд или цикл строится прямыми\nпереходами от доступной базы по полям/слотам, например `S\\[n]x`, и собирается обычным построением чистого графа; цикл\nиз таких переходов не является ошибкой.')

edit('implementation-notes.en.md',
 'Named Structures and callables retain bidirectional visibility;\nvariables and const are sequential under M14 of 2026-11-15. Cyclic references to named Structures are no error.',
 'All names — variables, const, named Structures and callables — are visible from their declaration onward on the\nlexical level and below; bare-name two-way visibility is removed (author clarification). A written forward reference\nor cycle is built by direct hops from an accessible base over fields/slots, e.g. `S\\[n]x`, and is collected by the\nordinary clean-graph construction; a cycle of such hops is no error.')

edit('CORE.md',
 'Variables and const declarations become visible sequentially. Named Structures\nand callables retain their bidirectional visibility.',
 'All declarations — variables, const, named Structures and callables — become visible from their declaration onward\non the lexical level and below; bare-name two-way visibility is removed.')

edit('L2_L3_CODING_INSTRUCTION.md',
 'Variables and const declarations are visible sequentially; named Structures and\ncallables are visible in both directions. Namespace preparation does not expose\nfuture CODE locals or walk unentered branches.',
 'All declarations — variables, const, named Structures and callables — are visible from their declaration onward on\nthe lexical level and below; the namespace walker never looks forward, and bare names do not resolve to a later\ndeclaration. Namespace preparation does not expose future CODE locals or walk unentered branches.')
print('ALL EDITS DONE')
