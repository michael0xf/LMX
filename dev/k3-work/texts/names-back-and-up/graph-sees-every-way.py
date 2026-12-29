# graph-sees-every-way.py ROOT: the final word of the author, 29 December 2026, in place of what contract.py beside it laid two hours before: «граф видит во все стороны, компиляция вызовов работает по своим
# правилам (удобным для си, то есть видимость иногда есть (catch) но чаще нет (переменные)». Then tools/build_semantics.py, tools/docs_spec_manifest.py . fix, the checks (mac-opus)
import os,re,sys
R=sys.argv[1]; S='docs/spec/'
def ed(f,L):
    p=os.path.join(R,f); s=open(p,encoding='utf-8',newline='').read()
    for a,b in L:
        if s.count(a)!=1: sys.exit('%s: %d places of %r'%(f,s.count(a),a[:90]))
        s=s.replace(a,b)
    open(p,'w',encoding='utf-8',newline='').write(s)
def cut(f,first,last,new):
    p=os.path.join(R,f); s=open(p,encoding='utf-8',newline='').read()
    if s.count(first)!=1: sys.exit('%s: %d places of %r'%(f,s.count(first),first[:90]))
    i=s.index(first); j=s.index(last,i)+len(last); open(p,'w',encoding='utf-8',newline='').write(s[:i]+new+s[j:])
B='provenance/semantics-book.md'; D='[the decision](../DECISIONS.md#initial-value-names-what-is-above)'; DR='[решение](../DECISIONS.md#initial-value-names-what-is-above)'
W='«граф видит во все стороны, компиляция вызовов работает по своим правилам (удобным для си, то есть видимость иногда есть (catch) но чаще нет (переменные)»'
cut(B,"A name is sought backward, and through the level above in any direction: on its own level only among","may behave in its own way.",
 "In the graph a name is seen in every direction: a declaration may stand above or below the place that names it, on any level, and `a :int b` with `b` declared below is lawful. The compilation of calls works by rules of its own, convenient for C: a local is visible from its declaration, and an operator may give visibility in its own way, as `catch`, `finally` and `case` do. The author's words, 29 December 2026: "+W+" ("+D+").")
cut(B,"Имя ищется назад и через верх в любую сторону: на своём уровне — только среди","может вести себя по-своему.",
 "В графе имя видно во все стороны: объявление может стоять и выше, и ниже места, которое его называет, на любом уровне, и `a :int b` с `b`, объявленным ниже, законно. Компиляция вызовов работает по своим правилам, удобным для C: локаль видна от своего объявления, а оператор может давать видимость по-своему, как `catch`, `finally` и `case`. Слова автора, 29 декабря 2026 года: "+W+" ("+DR+").")
ed(B,[
 ("It does not make an early DATA value reference such as `A: B` resolve to a `B` declared below on the same level, expose future CODE locals, or add a forward initialization pass.","It does not expose future CODE locals or add a forward initialization pass."),
 ("Раннее значение DATA вроде `A: B` от этого не получает B, объявленное ниже на том же уровне; будущие локали CODE не становятся видимыми, а проход инициализации вперёд не добавляется.","Будущие локали CODE от этого не становятся видимыми, а проход инициализации вперёд не добавляется."),
 ("If `A: B` occurs before the declaration of `B` on the same level of DATA, the earlier `B` can denote an already visible outer name. If the consumer requires a reference and there is no visible name, lookup fails. An atom stored as a word does not acquire a link to a later declaration.","In `A: B` of the graph the declaration of `B` may stand above or below. If the consumer requires a reference and the graph has no such name, lookup fails."),
 ("Если `A: B` встречается до объявления `B` на том же уровне DATA, раннее `B` может обозначать уже видимое внешнее имя. Если потребителю требуется ссылка, а видимого имени нет, разрешение отказывает. Атом, сохраняемый как слово, сам по себе не связывается с последующим объявлением.","В записи `A: B` графа объявление `B` может стоять и выше, и ниже. Если потребителю требуется ссылка, а такого имени в графе нет, разрешение отказывает."),
 ("A direct reference atom of the clean graph resolves backward, and through the level above in any direction: on its own level only to what is written above it, through the level above and further up to what is written above and below, including the Structure itself and its lexical ancestors.","A direct reference atom of the clean graph may name a declaration written above or below it, on its own level and on every enclosing level, including the Structure itself and its lexical ancestors."),
 ("resolution refuses an atom that names what stands below it on its own level.","resolution refuses an atom that names nothing."),
 ("So what stands below on the same level is reached by a transition: select","A field of another Structure is reached by a transition: select"),
 ("Прямой ссылочный атом чистого графа разрешается назад и через верх в любую сторону: на своём уровне — только к записанному выше, через уровень выше и дальше вверх — и к записанному выше, и к записанному ниже, включая саму Structure и её лексических предков.","Прямой ссылочный атом чистого графа может называть объявление, записанное и выше, и ниже его, на своём уровне и на любом объемлющем, включая саму Structure и её лексических предков."),
 ("разрешение отказывает атому, который называет записанное ниже на его собственном уровне.","разрешение отказывает атому, который ничего не называет."),
 ("Поэтому до записанного ниже на том же уровне доходят переходом:","До поля другой Structure доходят переходом:"),
 ("Every step of the reference is static: names back and through the level above in any direction, the scope sign","Every step of the reference is static: names of the graph in any direction, the scope sign"),
 ("Все шаги ссылки статические: имена назад и через верх в любую сторону, знак области","Все шаги ссылки статические: имена графа в любую сторону, знак области"),
 ("the grouper resolves it back, and through the level above in any direction.","the grouper resolves it in any direction."),
 ("группировщик разрешает его назад и через верх в любую сторону.","группировщик разрешает его в любую сторону."),
])
cut(S+'CORE.md',"are visible on their own level from their declaration onward","#initial-value-names-what-is-above)).","are visible in the graph in every direction, above and below the place that names them; the compilation of calls works by its own rules, convenient for C (the author, 29 December 2026; "+D+").")
cut(S+'CORE.md'," A reference atom inside DATA, such as `A: B` before the declaration of B on the same level,","does not get the later B.","")
cut(S+'L2_L3_CODING_INSTRUCTION.md',"are visible on their own level from their declaration onward","(the author, 29 December 2026).","are visible in the graph in every direction, above and\nbelow the place that names them; the compilation of calls works by its own rules,\nconvenient for C (the author, 29 December 2026).")
ed(S+'L2_L3_CODING_INSTRUCTION.md',[("control blocks; a bare name does not resolve to a later declaration of its own level.","control blocks, and a local is visible from its declaration."),
 ("A reference atom inside DATA, such as `A: B` before the declaration of B on the same level, does not get the later B.\n","")])
cut(S+'L2_spec_en.md',"A name is sought backward, and through the level above","This holds for all lexical names, including","In the graph a name is seen in every direction, above and below the place that names it; the compilation of calls works by its own rules, convenient for C, and a local is visible from its declaration. This holds for all lexical names, including")
cut(S+'L2_spec_ru.md',"Имя ищется назад и через верх в любую сторону","Это верно для всех лексических имён, включая","В графе имя видно во все стороны, и выше, и ниже места, которое его называет; компиляция вызовов работает по своим правилам, удобным для C, и локаль видна от своего объявления. Это верно для всех лексических имён, включая")
ed(S+'L2_spec_en.md',[("This does not make a later declaration available to an earlier direct DATA reference atom of the same level or expose a future CODE local","This does not expose a future CODE local")])
ed(S+'L2_spec_ru.md',[("Это не делает позднее объявление доступным раннему непосредственному ссылочному атому DATA того же уровня и не открывает","Это не открывает")])
ed(S+'LMX_semantics_guide.en.md',[
 ("are visible on their own level from their declaration onward, and from the levels below whole.","are visible in the graph in every direction, above and below the place that names them."),
 (" A bare name is sought backward, and through the level above in any direction.",""),
 ("A bare name does not resolve to a later declaration of its own level; a written forward reference","A written reference into another Structure"),
])
ed(S+'LMX_semantics_guide.ru.md',[
 ("видны на своём уровне с объявления, а с уровней ниже — целиком.","видны в графе во все стороны: и выше, и ниже места, которое их называет."),
 ("Голое имя ищется назад и через верх в любую сторону. ",""),
 ("Голое имя не находит более позднего объявления своего же уровня; написанная ссылка вперёд","Написанная ссылка в другую Structure"),
])
ed(S+'implementation-notes.en.md',[("are sought backward, and through\nthe level above in any direction (the author, 29 December 2026): on its own level a name does not find what is written below it. A written forward reference","are visible in the graph in every\ndirection (the author, 29 December 2026). A written reference into another Structure")])
ed(S+'implementation-notes.ru.md',[("ищутся назад и через верх в любую сторону\n(автор, 29 декабря 2026 года): на своём уровне имя не находит записанного ниже. Написанная ссылка вперёд","видны в графе во все стороны\n(автор, 29 декабря 2026 года). Написанная ссылка в другую Structure")])
cut(S+'kernel-implementation.en.md',"A bare name declared below on the same level is not found:","they accept a name of the same level that is written below.","A bare name may be declared above or below: in the graph a name is seen in every direction (7.1). The author's words on the builder, 29 December 2026: «Построителю графа достаточно одного прохода. И он не может связывать всё. Неизвестные атомы он не связывает. У нас вызовы компилируются отдельно и там могут быть ссылки на data вверх и вперёд»; «Только при построении графа пожалуйста не вычисляйте \"где вызов\"!!! Граф в общем виде, исполнение и компиляция -- отдельно» (in English: “One pass is enough for the builder of the graph. And it cannot link everything. It does not link unknown atoms. Our calls are compiled apart, and there may be references to data upward and forward there”; “Only please, do not compute ‘where the call is’ while the graph is built! The graph in its general form; execution and compilation are apart”).")
cut(S+'kernel-implementation.ru.md',"Голое имя, объявленное ниже на том же уровне, не находится:","принимают имя того же уровня, записанное ниже.","Голое имя может быть объявлено и выше, и ниже: в графе имя видно во все стороны (7.1). Слова автора о построителе, 29 декабря 2026 года: «Построителю графа достаточно одного прохода. И он не может связывать всё. Неизвестные атомы он не связывает. У нас вызовы компилируются отдельно и там могут быть ссылки на data вверх и вперёд»; «Только при построении графа пожалуйста не вычисляйте \"где вызов\"!!! Граф в общем виде, исполнение и компиляция -- отдельно».")
ed(S+'kernel-implementation.en.md',[("a name backward or through the level above in any direction,","a name of the graph in any direction,")])
ed(S+'kernel-implementation.ru.md',[("имя назад или через верх в любую сторону,","имя графа в любую сторону,")])
print('the graph sees in every direction; the compilation of calls works by its own rules')
