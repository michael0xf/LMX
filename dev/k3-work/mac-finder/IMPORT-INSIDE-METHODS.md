# `import` внутри тела метода (CODE): где есть в книгах. Только чтение (mac-finder, для fable_pc через mac-opus).

Что смотрел: html/*.md (49 файлов) и html/textbook/*.md — все огороженные блоки кода (606 блоков, 8 строк с `import`); docs/spec/*.md, docs/spec/patterns (включая .md и .lmx/.lm2), docs/com.mtk.map (.md, .lmx, .lm2) — всего 1007 файлов. Скрипт: scratchpad, правило — `import:` или `import(` в строке, чей предок — `if:`, `while:`, `run:`, `else:`, `catch:`, `post:`, `for:`, `each:` (CODE) либо группа-метод (имеет `return:`/`throws:` потомка).

## Итог по html и textbook

**В html и html/textbook `import` внутри тела метода НЕТ.** Все восемь строк `import` в огороженных блоках стоят на уровне групп: `Use:` (html/LMX_semantics.en.md:2986, 3011), `HelpSite:` (html/commander-service.en.md:36-37, там же `handle:` — отдельный метод ниже), верхний `import: @layout` и т.п. Это ответ «внутри метода нет».

## Итог по docs/spec и patterns и docs/com.mtk.map

Найдено 14 срабатываний; после проверки:

### A. Настоящий CODE (внутри `run:` или `if:`)
1. **docs/spec/patterns/LMX_examples_and_analogies.ru.md:1038** — группа `ImportProbe`, метод `run:` (строка 1036-1037):
   ```
   ImportProbe:
       return: int
       run:
           import: @Provider
           int:
               value := 99
   ```
   Здесь `import: @Provider` — оператор внутри `run:` (тело метода), до блока `int:` (CODE). Фраза рядом в шапке примера: Provider — источник полей; `copied := (merge(@Provider, ()))` ниже.

### B. Внутри метода, но до CODE — стоит среди полей группы-метода
Все следующие — `import: @X` первым ребёнком группы-метода, до `return:` или до `@:`. Это поле группы, как написано в самом примере, а не оператор. Список (docs/spec/patterns/LMX_regression_examples.to_fable.en.md):
- 948: `precedence:` → `import: @numeric_ops` (метод `arithmetic.precedence`, `return: 30 subtract 4 * 3`).
- 951: `association:` → `import: @numeric_ops` (`return: 30 subtract 4 subtract 3`).
- 982: `demo:` → `import: @several_ops`.
- 1052: `evaluation:`/`prepared:` → `import: @prepared_ops`.
- 1055: `raw:` → `import: @raw_ops`.
- 1095, 1098: `selection:`/`first`/`second` → `import: @selection_ops`.
- 1132: `origin:`/`read:` → `import: @origin_ops`.
- 1163: `references:`/`demo:` → `import: @reference_ops`.
- 1810: `PacketClient:`/`demo:` → `import: @Packet`, затем `@: first := create\small(), second := create\large()` (CODE после import; строки 1806-1812):
  ```
      demo:
          import: @Packet
          @: first := create\small(), second := create\large()
          Packet\payload := 99
          return: consume(first) + consume(second)
  ```
  Фраза рядом (после блока): «**Entry:** `PacketClient\demo()` → **22**. The retained products read **6** and **14**, despite the prototype's final payload **99**».

### C. Не импорт (ложные срабатывания)
- docs/com.mtk.map/src/native/bind_marks.lm2:94, 98 — строки `"^    import: @MapTypes\n"` внутри текста замены (строковый литерал HostRewrite.rule\apply). Это текст для записи, не `import` в коде.
- docs/com.mtk.map/src/io.lmx:296 — `import:` — имя группы внутри `MapSnapshotImport` (метод с `throws:`). Не `import:`-оператор, а группа с этим именем; проверьте, нужно ли это вообще считать.

## Фразы о совпадении имён (html и html/LMX_semantics.en.md, грамматика)

- html/LMX_semantics.en.md:383 — «For instance, `import(@A @B)` reads constant declarations at the root of `A` and then of `B`, including those under modifiers. … Ordinary variables stay with their source. **When a name repeats, select the occurrence explicitly.**»
- html/LMX_semantics.en.md:385 — «The declarations retain their contents, targets and parents. A nested `import` passes the fields to the enclosing operation. … **A reference to an ambiguous name requires an occurrence prefix.**»
- html/LMX_semantics.en.md:3018 — «Sources are consumed in their explicit order. `import(@A @B)` supplies two whole sources. … **Repeated named fields remain distinct occurrences. An ambiguous reference needs a prefix. Import has no merge-overlay rule.**»
- html/LMX_semantics.en.md:501 — «A repeated Structure declaration, even an empty one, creates another occurrence. **Once a same-named place appears on the same level, an ambiguous reference requires `(number)name`.**»
- html/LMX_semantics.en.md:1184 — «A call first resolves its explicitly named or referenced target under ordinary visibility. **An ambiguous target name needs an occurrence prefix**, as in `S\(1)func()`.»
- html/LMX_grammar.en.md:1098 — «An ordinary user Structure with the same name retains its own paths, such as `net\layers`. The name of a package is written with the dot everywhere, in the package's own file too; **an input, a field or a local of the same name does not hide it.**» (о пакетах, `import: math.*`)
- html/LMX_grammar.en.md:1102 — «One dot between an initial identifier and its first member is accepted for any identifier root: `library.member`, … `import: library.*`.»

Вывод для вопроса «видимость при совпадении»: книги говорят, что совпадение имени при импорте решается префиксом вхождения (`(number)name`, `S\(1)func()`), а не порядком или слиянием. Про импорт внутри CODE (случай A) книга прямо не говорит, что видимость там иная, — только пример `ImportProbe`.
