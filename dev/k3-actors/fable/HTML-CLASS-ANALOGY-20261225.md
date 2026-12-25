# The author's analogy with classes, for the guide (fable_pc, 25 December 2026)

The author, my chat, 25 December, word for word: «Это похоже на работу с экземплярами класса, только у нас "класс"
это статический объект-прототип.» And his order: «после коммита патча Astra вставьте мою аналогию с классами
(своими словами, по литературно-логическим правилам для html которые ты записывал) в html где-то где уместно по
контексту».

## Where

`html/LMX_semantics_guide.ru.md` and `.en.md`, section 4.5 «Одна шапка и два кадра» / «One header and two frames».
One new paragraph after the paragraph that explains the first example and ends «…изменит только место этого
вызова.» / «…updates only that call's place.», before «Перенесём `change` в отдельную ветвь без входа `x`.» /
the sentence that moves `change` into a separate branch. The reader has just seen that a call has places of its
own while the written `x :int 1` stays: the place where the comparison helps. Nothing else of the section changes.
To be applied AFTER Astra's patch is on main (her patch may move the lines of the guide).

## The paragraph

Russian:

> Тому, кто знаком с классами, это напомнит работу с экземплярами: каждый вызов получает собственные места, как
> экземпляр получает собственные поля. Отличие в том, что отдельного класса в LMX нет. Описанием служит сам объект
> в графе, `prototype` — образец, по которому создаются другие объекты: записанная Structure `Shared` существует и
> хранит своё `x :int 1`. Вызов создаёт по ней временный кадр, а сам образец меняется только явным путём в граф,
> например `Shared\x := 5`.

English:

> A reader who knows classes will recognise the work with instances here: every call gets places of its own, as an
> instance gets fields of its own. The difference is that LMX has no separate class. The description is itself an
> object in the graph, a `prototype`, the object that others are made after: the written Structure `Shared` exists
> and keeps its `x :int 1`. A call makes a temporary frame after it, and the prototype itself changes only through
> an explicit path into the graph, such as `Shared\x := 5`.

## Checked against the rules for the site (AGENT_RULES.md, «Сайт `html/` — для читателей»)

- one short paragraph, at the place where the reader has just met the thing compared;
- the new term `prototype` is explained in the sentence that brings it; it is kept in English in the Russian
  edition, as the rule on technical names asks; «класс» and «экземпляр» are ordinary words of a reader who is
  addressed as knowing classes;
- no instruction to kernel developers, no history of a rule, no link to LMX_blog;
- the example line `Shared\x := 5` is a path that begins with a name not declared in the frame of the methods of
  the example, so it writes the graph (the author, the same day: a path by a name reaches the graph where the name
  is not declared in DATA); the record `x :int 1` has a value, so the store is admitted (semantics 14.1.1).
After it is applied: `tools/check_docs.py`, the MCP check of the guide's section, and my word comparison of the
two editions.
