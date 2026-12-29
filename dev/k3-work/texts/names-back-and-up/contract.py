# contract.py ROOT: a name is sought backward, and through the level above in any direction (the author, 29 December 2026; docs/DECISIONS.md #initial-value-names-what-is-above; the sentence of the book is
# fable_pc's): the twins in docs/spec and their source. Then tools/build_semantics.py, tools/docs_spec_manifest.py . fix, the checks (mac-opus)
import os,sys
R=sys.argv[1]; S='docs/spec/'
def ed(f,L):
    p=os.path.join(R,f); s=open(p,encoding='utf-8',newline='').read()
    for a,b in L:
        if s.count(a)!=1: sys.exit('%s: %d places of %r'%(f,s.count(a),a[:90]))
        s=s.replace(a,b)
    open(p,'w',encoding='utf-8',newline='').write(s)
D='[the decision](../DECISIONS.md#initial-value-names-what-is-above)'; DR='[решение](../DECISIONS.md#initial-value-names-what-is-above)'
ed('provenance/semantics-book.md',[
 ("Visibility is checked when the relevant use is reached, not by executing a method body while its DATA declaration is being constructed.",
  "A name is sought backward, and through the level above in any direction: on its own level only among what is written above it, through the level above and further up among what is written above and below (the author, 29 December 2026; "+D+"). That the CODE of a method sees the fields of its DATA follows from this and is no exception. An operator, such as `catch`, `finally` or `case`, may behave in its own way.\n\nVisibility is checked when the relevant use is reached, not by executing a method body while its DATA declaration is being constructed."),
 ("It does not make an early DATA value reference such as `A: B` resolve before `B` is declared, expose","It does not make an early DATA value reference such as `A: B` resolve to a `B` declared below on the same level, expose"),
 ("If `A: B` occurs before the declaration of `B` in the same DATA,","If `A: B` occurs before the declaration of `B` on the same level of DATA,"),
 ("The clean graph allows direct reference atoms only backward and upward along the lexical tree: to what is written earlier on the same level and on the enclosing levels, including the Structure itself and its lexical ancestors.",
  "A direct reference atom of the clean graph resolves backward, and through the level above in any direction: on its own level only to what is written above it, through the level above and further up to what is written above and below, including the Structure itself and its lexical ancestors."),
 ("resolution refuses a forward reference atom.","resolution refuses an atom that names what stands below it on its own level."),
 ("So a forward reference is made by a transition:","So what stands below on the same level is reached by a transition:"),
 ("Every step of the reference is static: names back and up, the scope sign","Every step of the reference is static: names back and through the level above in any direction, the scope sign"),
 ("Видимость проверяется при достижении соответствующего употребления, а не исполнением тела метода при построении его объявления DATA.",
  "Имя ищется назад и через верх в любую сторону: на своём уровне — только среди записанного выше, через уровень выше и дальше вверх — и среди записанного выше, и среди записанного ниже (автор, 29 декабря 2026 года; "+DR+"). То, что CODE метода видит поля своей DATA, следует из этого правила и исключением не является. Оператор, например `catch`, `finally` или `case`, может вести себя по-своему.\n\nВидимость проверяется при достижении соответствующего употребления, а не исполнением тела метода при построении его объявления DATA."),
 ("Раннее значение DATA вроде `A: B` от этого не получает B до его объявления;","Раннее значение DATA вроде `A: B` от этого не получает B, объявленное ниже на том же уровне;"),
 ("Если `A: B` встречается до объявления `B` в той же DATA,","Если `A: B` встречается до объявления `B` на том же уровне DATA,"),
 ("Чистый граф позволяет непосредственные ссылки-атомы только назад и вверх по лексическому дереву: на записанное раньше на своём уровне и на объемлющих уровнях, включая саму Structure и её лексических предков.",
  "Прямой ссылочный атом чистого графа разрешается назад и через верх в любую сторону: на своём уровне — только к записанному выше, через уровень выше и дальше вверх — и к записанному выше, и к записанному ниже, включая саму Structure и её лексических предков."),
 ("ссылке-атому вперёд отказывает разрешение.","разрешение отказывает атому, который называет записанное ниже на его собственном уровне."),
 ("Поэтому сослаться вперёд можно переходом:","Поэтому до записанного ниже на том же уровне доходят переходом:"),
 ("Все шаги ссылки статические: имена назад и вверх, знак области","Все шаги ссылки статические: имена назад и через верх в любую сторону, знак области"),
])
ed(S+'L2_L3_CODING_INSTRUCTION.md',[
 ("are visible from their declaration onward in their DATA scope and below. CODE locals remain within their activation and its nested control blocks; the namespace walker never looks forward, and bare names do not resolve to a later\ndeclaration.",
  "are visible on their own level from their declaration onward, and from the levels\nbelow whole: a name is sought backward, and through the level above in any direction\n(the author, 29 December 2026). CODE locals remain within their activation and its nested\ncontrol blocks; a bare name does not resolve to a later declaration of its own level."),
 ("such as `A: B` before the declaration of B, does not get the later B.","such as `A: B` before the declaration of B on the same level, does not get the later B."),
])
ed(S+'L2_spec_en.md',[
 ("In DATA and CODE all lexical names are visible from their declaration onward in their scope and below, including","A name is sought backward, and through the level above in any direction: on its own level only among what is written above it, through the level above among what is written above and below. This holds for all lexical names, including"),
 ("This does not make a later declaration available to an earlier direct DATA reference atom","This does not make a later declaration available to an earlier direct DATA reference atom of the same level"),
])
ed(S+'L2_spec_ru.md',[
 ("В DATA и CODE все лексические имена видны с объявления в своей области и ниже, включая Structure,","Имя ищется назад и через верх в любую сторону: на своём уровне — только среди записанного выше, через уровень выше — и среди записанного выше, и среди записанного ниже. Это верно для всех лексических имён, включая Structure,"),
 ("Это не делает позднее объявление доступным раннему непосредственному ссылочному атому DATA","Это не делает позднее объявление доступным раннему непосредственному ссылочному атому DATA того же уровня"),
])
ed(S+'LMX_semantics_guide.en.md',[
 ("become visible from their declaration onward in the lexical DATA scope and below.","are visible on their own level from their declaration onward, and from the levels below whole."),
 ("Bare-name two-way visibility exists neither in DATA nor in CODE.","A bare name is sought backward, and through the level above in any direction."),
 ("Previously written code does not resolve a bare name to a later declaration; a written forward reference","A bare name does not resolve to a later declaration of its own level; a written forward reference"),
])
ed(S+'LMX_semantics_guide.ru.md',[
 ("видны с объявления в лексической области DATA и ниже.","видны на своём уровне с объявления, а с уровней ниже — целиком."),
 ("Двусторонней видимости голых имён нет ни в DATA, ни в CODE.","Голое имя ищется назад и через верх в любую сторону."),
 ("Ранее написанный код не разрешает голым именем более позднее объявление;","Голое имя не находит более позднего объявления своего же уровня;"),
])
ed(S+'implementation-notes.en.md',[("are visible from their declaration onward on the\nlexical level and below; bare-name two-way visibility is removed (author clarification).","are sought backward, and through\nthe level above in any direction (the author, 29 December 2026): on its own level a name does not find what is written below it.")])
ed(S+'implementation-notes.ru.md',[("видимы с объявления на лексическом уровне и ниже;\nдвусторонней видимости голых имён нет (уточнение автора).","ищутся назад и через верх в любую сторону\n(автор, 29 декабря 2026 года): на своём уровне имя не находит записанного ниже.")])
ed(S+'kernel-implementation.en.md',[
 ("Every step of the reference is static: a name backward or upward,","Every step of the reference is static: a name backward or through the level above in any direction,"),
 ("A bare name declared later is not found:","A bare name declared below on the same level is not found:"),
 ("because a matching declaration appears later (7.1).","because a matching declaration appears later (7.1). The builder makes one pass and does not link an unknown atom. The kernels 231, 232 and 233 depart in one thing: they accept a name of the same level that is written below."),
])
ed(S+'kernel-implementation.ru.md',[
 ("Все шаги ссылки статические: имя назад или вверх,","Все шаги ссылки статические: имя назад или через верх в любую сторону,"),
 ("Голое имя, объявленное ниже, не находится:","Голое имя, объявленное ниже на том же уровне, не находится:"),
 ("что подходящее объявление появилось позже (7.1).","что подходящее объявление появилось позже (7.1). Построитель делает один проход и неизвестный атом не связывает. Ядра 231, 232 и 233 отступают в одном: принимают имя того же уровня, записанное ниже."),
])
ed(S+'CORE.md',[
 ("become visible from their declaration onward in their DATA scope and below. CODE locals remain within that activation and its nested control blocks; bare-name two-way visibility is removed.",
  "are visible on their own level from their declaration onward, and from the levels below whole: a name is sought backward, and through the level above in any direction (the author, 29 December 2026; "+D+"). CODE locals remain within that activation and its nested control blocks."),
 ("such as `A: B` before the declaration of B, does not get the later B.","such as `A: B` before the declaration of B on the same level, does not get the later B."),
])
ed('provenance/semantics-book.md',[
 ("the grouper resolves it back and up through the graph (","the grouper resolves it back, and through the level above in any direction ("),
 ("группировщик разрешает его назад и вверх по графу (","группировщик разрешает его назад и через верх в любую сторону ("),
])
print('a name is sought backward, and through the level above in any direction')
