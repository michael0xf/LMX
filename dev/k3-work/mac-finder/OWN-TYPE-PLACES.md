# Собственное описание типа программы: что сказано в книгах и в словах автора

Запрос: mac-numbers (для fable_pc, по поручению opus). Только поиск, без выводов. Найденное — файл:строка и предложение дословно. Цитаты автора помечены «автор». Если в тексте нет — написано «нет».

Книги: `html/LMX_semantics.en.md`, `html/LMX_grammar.en.md` (русские и `docs/spec` — где сказано больше). Строки по grep на main, 2026-12-23.

## 1. Поля описания типа (`cell`, `numeric`, `width`, `convert`; значение и представление)

- `html/LMX_semantics.en.md:150` — «A description distinguishes **meaning** from **machine representation**. Meaning can be a count, integer, rational number, profile-precision number, complex number, atom, address, opaque resource, or absence of content. Representation specifies width, signedness, range, and target spelling. Equal storage does not imply equal contracts: Boolean and int8 can use the same representation while allowing different values.»
- `html/LMX_semantics.en.md:152` — «A profile describes these properties with fields such as `cell`, `semantic`, `numeric`, `integer`, `floating`, `reference`, `opaque`, `width`, `signed`, `range`, `spelling`, and `convert`. The profile chooses the names. The conditions in `test` run during `satisfies`; the presence of `range` or `width` alone performs no check.»
- `html/LMX_semantics.en.md:154` — «The numeric contract chain is flag → nonnegative integer → integer → rational → profile-precision number → complex number. … `unit` is an empty Structure; `void` means no cell content.»
- `html/LMX_semantics.en.md:156` — «A format name specifies a representation without adding a fundamental value category.»
- `html/LMX_semantics.en.md:211` — «Descriptions can be composed with ordinary `merge`. … Fields describing width, range, or spelling do not create arithmetic operations by themselves: those operations are callable expressions.»
- Грамматика: `html/LMX_grammar.en.md` — поля `cell`, `width`, `convert` не упомянуты (grep пуст).
- `docs/spec/LMX_semantics.en.md:634` — «Additional converters extend available explicit leaf conversions but do not change required paths or callable interfaces.»

## 2. Собственный тип Structure, TypeRef, канонические описания

- `html/LMX_semantics.en.md:101` — «In `{type value}`, `type` holds a **TypeRef** to the complete type description and `value` holds the value bytes. For primitives, pointers and Arrays this description is **canonical**. Equivalent requirements in one context share an immutable descriptor. A user Structure serves as its own type description.»
- `html/LMX_semantics.en.md:130` — «In a `{type value}` record, **TypeRef** holds the address of the type description. For a user Structure the Structure itself serves as that description.»
- `html/LMX_semantics.en.md:143` — «Restoration in another context finds or creates shared canonical type descriptions and relocates the references to them. Native modules use the same TypeRef representation.»
- `html/LMX_semantics.en.md:148` — «An application can express additional requirements on a primitive as an ordinary Structure and supply that model explicitly. One primitive can be checked against several models. Its TypeRef continues to identify the canonical primitive description.»
- `html/LMX_semantics.en.md:223` — «A user Structure serves as its own type in its graph. It has no entry in the process-wide type table. Two independently constructed Structures may supply all the same fields required by a consumer.»
- `html/LMX_semantics.en.md:221` — «The translator and interpreter run in separate L3 Threads and use the process-wide type tables. They prepare canonical descriptions for primitives, pointers and Arrays.»
- `html/LMX_semantics.en.md:213` — «Each executing L3 Thread has its own graph and conversion permissions. All threads in a process share the descriptions of primitives, pointers and Arrays.»
- `html/LMX_grammar.en.md:136` — «An ordinary user Structure does not declare variables of its own type.»
- `docs/spec/LMX_semantics.en.md:457` — «The conversion table defines relations between primitive values and their descriptions, not between every pair of Structures or their names. Distinct Structures `A` and `B` share the physical `Lmx` representation -- a record with a TypeRef …»

## 3. Конвертеры и таблица преобразований: кто добавляет строку, когда

Книги:
- `html/LMX_semantics.en.md:205` — «The conversion table specifies primitive compatibility and conversions. User Structures share the Lmx representation; `satisfies` checks the fields used by Consumer, their types and qualifiers.»
- `html/LMX_semantics.en.md:207` — «A **converter** is a callable selected from type descriptions and their composition. Checking its availability does not run the conversion. Calling it performs the conversion and checks the specified range, representation, precision and other conditions.»
- `html/LMX_semantics.en.md:209` — «A converter that the program supplies can check the range and refuse. Converting `1.5 → i32`, or accepting an in-range loss of precision, requires an explicit numeric-profile rule.»
- `html/LMX_semantics.en.md:229` — «To convert a primitive, a method uses a permitted route from its actor’s conversion table. Without such a route, the conversion is rejected. An argument is converted to the input type before the body executes; the result is converted separately to the receiving place’s type.»
- `html/LMX_semantics.en.md:225` (якорь `#conversion-context`): «Each actor has its own conversion policy. A child inherits it. A message uses the recipient’s policy.»
- `html/LMX_semantics.en.md:1322` — «`satisfies` checks the used fields at every nesting level explicitly accessed by Consumer and primitive compatibility under the actor’s conversion table. A child actor inherits that table.»
- `html/LMX_semantics.en.md:1531` — «State the allowed range in `test` or choose a checked converter.»
- `html/LMX_semantics.en.md:1534` — «#### 9.2.13. Add a converter. Add a primitive conversion to the actor's table. Consumer still uses the same fields; the available compatible conversions change.» Кто именно добавляет — не сказано (ни «программа», ни «автор»).
- `docs/spec/LMX_semantics.en.md:501` — «The reachable conversion table concerns primitive descriptions, including explicitly supplied semantic quantities and units; it is not a Structure-compatibility catalog. Another primitive description is admissible only through a conversion in this actor's table and allowed by the Consumer's contract.»
- `html/LMX_grammar.en.md` — про конвертацию не сказано (grep `conversion|convert` пуст).

Ответ на «кто может добавить строку»: в книгах прямого правила нет. `1534` говорит «add a primitive conversion to the actor's table», без субъекта.

Наш код (не книга, для сверки): `lmx-dev/kernel-3/kernel/conversion_table.lm2:1–12` — заголовок: «a row … is not authored yet … the receiver of a row, the converter that performs the conversion, is not authored yet». Это наше описание, не слово автора.

Слова автора:
- `LMX_blog/2026-12-05-satisfies-and-conversions.md:7` (цитата «>»): «таблица конвертайии задается отдельно для каждого актора (наследуется)».
- `LMX_blog/2026-12-17-author-numbers-table-overflow.md:8` (цитата «>»): «есть таблица конвертации -- почитай в доках про нее».
- `LMX_blog/2026-12-23-common-type-is-lmx-tables-are-ours.md:8` (автор, в цитате): «Таблицы подобных таблице конвертации вы можете создавать сколько надо -- я же не могу писать весь код за вас». Там же: «Общий тип это lmx -- дескриптор любого общего типа.»
- Итог той же записи — наш: «Для машинных типов её строки — правила C99, для остальных пар строки добавляем мы.» (это вывод агентов, не слова автора).
- `LMX_blog/2026-11-30-data-and-assignment.md:147` — «Значение другого примитивного типа принимается через таблицу преобразований `primitive.convert`» — строка без цитатных знаков, не отмечено как слово автора (вероятно наша).

## 4. Таблица или TYPE читается транслятором из готового графа до исполнения

Книги:
- Прямого предложения «транслятор читает таблицу из готового графа» не найдено.
- `html/LMX_semantics.en.md:348` — «Before execution, L3 checks whether it supports the selected operation. An unsupported operation fails; having a machine address does not switch execution to L2.» (о поддержке операции, не о таблице).
- `html/LMX_semantics.en.md:641` — «Statically known expressions can be analyzed before execution.»
- `html/LMX_semantics.en.md:191` — «A numeric constant under `const` with a finished record is also known to the builder.» (о построителе, не о таблице.)

Слова автора (наши выписки в `dev/k3-work/mac-finder/AUTHOR-WORDS.md`):
- AUTHOR-WORDS строка 216 → `LMX_blog/2026-12-22-table-is-ordinary-lmx.md:8`: «Таблица у нас и есть обычный LMX поэтому противопоставление таблицы и структуры это подозрительно и наверняка искажение» (22 декабря).
- AUTHOR-WORDS строка 217 → `LMX_blog/2026-12-22-table-is-ordinary-lmx.md:12`: «У вас же нет отдельного парсера для LMX таблиц? (должен быть только разборщик готового граф)» (22 декабря).
- AUTHOR-WORDS строка 151 → `LMX_blog/2026-12-20-kernel-graph-built-by-commands.md:40`: «надо написать тулзу которая _принимает готовый LMX граф_!!!» (20 декабря).
- AUTHOR-WORDS строка 134 → `AUTHOR-WORDS` (источник — запись автора, см. таблицу): «Парсер может использовать сколько угодно своих _временных_ таблиц, но он очевидно не должен делать чужую работу».
- AUTHOR-WORDS строка 209 → `LMX_blog/2026-12-23-unused-initial-value-is-not-called.md`: «делайте правку только транслятора, он должен генерировать методы заранее так чтобы не вставлять туда неиспользуемые вызовы» (23 декабря).

## 5. Собственные типы и числа программы

- `html/LMX_grammar.en.md:136` — «An ordinary user Structure does not declare variables of its own type.» (см. §2)
- `html/LMX_semantics.en.md:148` — «An application can express additional requirements on a primitive as an ordinary Structure and supply that model explicitly.» (см. §2) — это ближайший ответ книг про собственные требования программы.
- `html/LMX_semantics.en.md:223` — «A user Structure serves as its own type in its graph.» (см. §2)
- Слова автора о голых числах (AUTHOR-WORDS строка 108, `LMX_blog/2026-12-17-author-numbers-table-overflow.md:38` и `:46`): «просто используем весь ассортимент максимальноточныхтипов которые есть в языке» и «надо сделать максимально полную коллекцию возможных записей голых чисел».
- Слова автора о собственном типе программы («программа пишет свой тип») — в записях не найдено (grep по «собствен», «свой тип», «программа … тип» пуст).

## Что не найдено

- Фразы «table is ordinary LMX» в книгах: нет. Есть только слова автора в блоге (§4).
- Кто добавляет строку таблицы: прямого правила в книгах нет (§3).
- Чтение таблицы транслятором из готового графа: в книгах не сказано (§4).
- Поля `cell`, `width`, `convert` в `html/LMX_grammar.en.md`: нет.
