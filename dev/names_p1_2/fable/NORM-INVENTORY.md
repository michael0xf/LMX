# Инвентарь нормы для проверки дизайна П1.2

**Запрос:** FABLE-HAIKU-P12-NORM-20261129-01 (от fable_pc). **Исполнитель:** haiku. **Только чтение.** Правок проекта, сборок, lmx-dev и git-записей нет.

**Корпус.** `docs/spec/*.md` (55 файлов), `docs/spec/reference/*.md` и `docs/spec/reference/operation_forms`, `projects/*.md`, `LMX_blog/2026-11-25…28*.md` (все подходящие файлы), `next_core_tasks_v3.md` (по диапазонам попаданий). Английский текст нормативен; русские пары указаны, где есть расхождение, проверены две пары.

**Метод.** Четыре читателя (только Read/Grep) искали по набору формулировок на русском и английском. Каждая цитата затем проверена скриптом: файл существует, полная цитата (нормализованные пробелы) есть в окне ±3 строки от указанной. Всего 300 записей; по полной проверке 298 совпали, из них 8 — перенос строки внутри цитаты. Две записи ссылались на неверный файл или строку, исправлены в таблице (помечены «ИСПРАВЛЕНО»).

## Сводка по пунктам

Ниже — только то, что прямо сказано в проверенных цитатах. Если прямого ответа нет, это написано отдельно.

**(а) Допуск.** Допуск направленный и сравнивает полные описания типов, а не фактический размер. Текущая длина участвует только в value-dependent проверках: доступный размер берётся из TYPE и текущей длины (LMX_semantics.en.md:2946), значения-зависимые условия используют текущую длину и фактический полный тип (ARRAY_STORAGE.en.md:322). Правило для массивов: `[]A` допускает `[]B` тогда и только тогда, когда `A` допускает `B`; явные ограничения осей дополнительно требуют заявленный ранг и каждый размер (CORE_SEQUENCES_REGEX.en.md:220, 223). Неизвестные размеры не угадываются для прохождения допуска (CORE_SEQUENCES_REGEX.en.md:227). Успешный допуск не меняет фактическое хранилище и не переписывает Array под требование приёмника (CORE_SEQUENCES_REGEX.en.md:237). Массив — один входной аргумент независимо от числа элементов (LMX_semantics.en.md:1955). `[2]T` уточняет `[]T` (ARRAY_STORAGE.en.md:179). Прямого примера для `[3]int` → формал `[]int` или `[N]int` в проверенных файлах не найдено; вывод из цитат выше не назван самой нормой.

**(б) Тождество.** Тип определяется нормализованной полной левой частью (CORE_SEQUENCES_REGEX.en.md:15; L2_spec_en.md:273). Фиксированная ось `[N]T` — один заданный размер; открытая ось `[]T` и `[](N)T` — неуказанные размеры (LMX_semantics.en.md:2911; LMX_grammar.en.md:1719). `[]int` и `[5]int` — разные типы: фиксированный и неуказанный размер — разные требования (LMX_semantics.en.md:2936). `[]int` длины 2 и длины 3 — один TypeRef (LMX_semantics.en.md:2933). Длина значения, имена, резерв и границы строк инициализатора в тип не входят (LMX_semantics.en.md:2885, 2928; L2_spec_en.md:1338). `[][]int` и `[](2)int` совпадают, `[2][3]int` и `[3][2]int` различны (LMX_semantics.en.md:2836, 2837).

**(в) Передача.** Обычная передача Array или Structure переносит ссылку (LMX_semantics.en.md:466; LMX_semantics.en.md:2306; LMX_semantics_guide.en.md:668). Независимая копия создаётся только явно (LMX_semantics.en.md:3059). Явная запись по пути меняет адресованный общий объект; присваивание самому аргументу меняет только собственное место активации без обратной записи (LMX_semantics.en.md:461). Отсюда следует, что запись элемента через переданную ссылку видна вызывающему, но прямой фразы о записи элемента массива вызываемым в норме не найдено; вывод сделан по строке 461.

**(г) Строка.** Строка LMX — массив `[]char` точной длины без завершающего NUL (CORE_SEQUENCES_REGEX.en.md:587, 483; LMX_semantics.en.md:276). Литерал проверяется на совместимость при подготовке источника; явно типизированная текстовая запись сохраняет раннее допуску `[]char` (CORE_SEQUENCES_REGEX.en.md:593–594). `[]int`, `[]char`, `@int` и `@@int` не сливаются в один тип (CORE_SEQUENCES_REGEX.en.md:309). Допуск `"a+b"` формалом `[]int` не найден ни одной цитатой; агенты искали по формулировкам «строковый литерал», «[]int», «string literal» во всех вариантах, см. раздел «Не найдено».

**(д) Отказ.** Специфического для массивов отказа при несовпадении типа не найдено. Общие правила: набор кандидатов без допустимых — отказ, несколько — неоднозначность (CORE.md:384); если допуск не прошёл, действует обычная ошибка вызова (LMX_semantics.en.md:2052); несовместимое значение не заменяется значением по умолчанию (LMX_semantics.en.md:2114); имена не переназначаются (LMX_semantics.en.md:2142). Известные противоречия — диагностики транслятора, динамические — диагностики интерпретатора (ARRAY_STORAGE.en.md:636; LMX_semantics.en.md:2916). Неверный размер не обрезается и не переполняется (ARRAY_STORAGE.en.md:162).

**(е) `sys\place` и `sys\field`.** В `docs/spec`, `projects` и `LMX_blog/2026-11-26…28` эти имена не встречаются (моя проверка поиском по обоим написаниям); агенты дополнительно просмотрели весь `docs/` и тоже не нашли. Сигнатур и типа ключа для них в норме нет. Близкие правила для имени поля: идентификатор имеет ключ из длины и всех байтов токена (LMX_semantics.en.md:297); позиция, явно принимающая имя как строку, использует байты значения `[]char` (LMX_semantics.en.md:302); договор выбора места по значению `[]char` (reference/field-name-keys.md:47). Существующие имена `sys`, перечисленные в LMX_semantics.en.md:160: `sys\indexof`, `sys\name`, `sys\priority`, `sys\eval`.

**(ж) Уровни.** Интерпретатор вызывает стандартный `satisfies` для допуска, включая проверки принимающего места (LMX_semantics_guide.en.md:73). Подготовленный нативный код не добавляет автоматического runtime-`satisfies` (LMX_semantics_guide.en.md:74; LMX_semantics.en.md:391, 413). Нативный L2 компилируется без этих проверок (LMX_semantics.en.md:74; L2_spec_en.md:33); L3 — через обёртки с проверками (LMX_semantics.en.md:84). Проверки индексов в L3 описаны: только конечный элемент против полной длины дескриптора (LMX_semantics.en.md:3053; CORE.md:141). Прямого правила, что L3 проверяет тип или размер формального массива именно при допуске аргумента, в проверенных файлах не найдено.

## Не найдено (с перечнем поиска)

Ниже — перечень агентов. Файлы и термины указаны так, как их сообщил агент. Поиск по ключевым формулировкам я проверил сам только для `sys\place`/`sys\field` и фразы «automatic `@`».

## Таблица всех проверенных цитат

Статус: `OK` — полная цитата в окне ±3 строки; `OK (цитата переходит на следующую строку)`; `ИСПРАВЛЕНО` — ссылка агента исправлена мной. Пункты (а)–(ж) сохранены.


### (а) Допуск значения-массива формалом или местом с требованием типа массива

| Файл | Строка | Цитата | Статус |
|---|---|---|---|
| `LMX_blog/2026-11-26-expression-reference-atoms.md` | 20 | в выражении ссылка на структуру, в случае если satisfies не показал оператор, это не подгруппа, а массив | OK |
| `LMX_blog/2026-11-26-expression-reference-atoms.md` | 22 | Установленный `0` сохраняет один Array. | OK |
| `docs/spec/ARRAY_STORAGE.en.md` | 129 | A size is an admission constraint, not a | OK |
| `docs/spec/ARRAY_STORAGE.en.md` | 162 | A negative, noninteger, unavailable, or unsupported size is diagnosed without truncation or wraparound. | OK |
| `docs/spec/ARRAY_STORAGE.en.md` | 166 | The obtained sizes belong to the complete ordinary type requirement. Reuse of | OK |
| `docs/spec/ARRAY_STORAGE.en.md` | 179 | `[2]T` refines `[]T`; an unsized declaration alone does not prove length 2. | OK |
| `docs/spec/ARRAY_STORAGE.en.md` | 180 | Admission checks the actual current extent whenever that fact is value-dependent. | OK |
| `docs/spec/ARRAY_STORAGE.en.md` | 318 | Compatibility remains directed ordinary admission between complete descriptions. | OK |
| `docs/spec/ARRAY_STORAGE.en.md` | 322 | Value-dependent conditions use the current length and actual complete type, | OK |
| `docs/spec/CORE_SEQUENCES_REGEX.en.md` | 220 | []A satisfies []B iff A satisfies B | OK |
| `docs/spec/CORE_SEQUENCES_REGEX.en.md` | 223 | Explicit axis constraints additionally require the declared rank and every | OK |
| `docs/spec/CORE_SEQUENCES_REGEX.en.md` | 226 | with an otherwise admissible unsized type can satisfy the receiving sized | OK |
| `docs/spec/CORE_SEQUENCES_REGEX.en.md` | 227 | Unknown extents cannot be guessed to pass admission. | OK |
| `docs/spec/CORE_SEQUENCES_REGEX.en.md` | 232 | The plain `[]T` contract is not silently frozen to | OK |
| `docs/spec/CORE_SEQUENCES_REGEX.en.md` | 237 | Successful admission does not change actual storage or retag the Array to the receiving requirement. | OK |
| `docs/spec/CORE_SEQUENCES_REGEX.en.md` | 65 | Named and anonymous square initializers share ordinary element admission. | OK |
| `docs/spec/GENERIC_EQUALITY.md` | 145 | `[]: xs` принимает любой Array. | OK |
| `docs/spec/L2_L3_CODING_INSTRUCTION.md` | 680 | Compatibility is directed admission between complete descriptions, not pointer equality. Receiving an existing ready object through another type does not retag or copy it. | OK |
| `docs/spec/L2_L3_CODING_INSTRUCTION.md` | 682 | Generic consumers admit compatible types; they cannot demand equality with bare []T when a fixed-size [5]T also satisfies the intended contract. | OK |
| `docs/spec/L2_spec_en.md` | 1340 | value-dependent bounds/size admission and concrete field maps retain their ordinary scope. | OK |
| `docs/spec/L2_spec_en.md` | 393 | shape is an error only at an operation needing information that TYPE plus length cannot determine; ordinary flat operations remain available. | OK |
| `docs/spec/L2_spec_en.md` | 403 | Compatibility is directed admission between complete descriptions, with declared rank/size constraints and value-dependent checks where applicable. | OK |
| `docs/spec/L2_spec_en.md` | 406 | Ready-value admission does not copy or retag an Array to the receiving requirement. | OK |
| `docs/spec/L2_spec_en.md` | 408 | A proof concerning mutable length is not a permanent result of a type-pair check. | OK |
| `docs/spec/LMX_grammar.en.md` | 1728 | retag a value or discard its full original requirement. Size-changing operations | OK |
| `docs/spec/LMX_grammar.en.md` | 1730 | respect written bounds, and a cached type pair cannot prove a mutable value's current size. | OK |
| `docs/spec/LMX_semantics.en.md` | 1626 | A sole Array RHS is admitted against the exact destination shape; | OK |
| `docs/spec/LMX_semantics.en.md` | 1955 | an Array is one input regardless of element count. | OK |
| `docs/spec/LMX_semantics.en.md` | 1970 | Types include the actual LMX requirements for typed references, Array elements and structural results, not just C sizes or raw tags. | OK |
| `docs/spec/LMX_semantics.en.md` | 2892 | respect written bounds, and a cached type pair cannot prove a mutable value's | OK |
| `docs/spec/LMX_semantics.en.md` | 2939 | Compatibility remains the existing directed admission between full descriptions. | OK |
| `docs/spec/LMX_semantics.en.md` | 2940 | Generic Array, element/storage requirements, specified rank and specified axis | OK |
| `docs/spec/LMX_semantics.en.md` | 2943 | compatibility test. Merely receiving an existing value through a more general | OK |
| `docs/spec/LMX_semantics.en.md` | 2946 | Available dimensions come only from TYPE plus current length. An unspecified | OK |
| `docs/spec/LMX_semantics.en.md` | 2967 | contract. It cannot silently turn `[5]int` into `[]int` or change specified axes. | OK |
| `docs/spec/LMX_semantics.en.md` | 3012 | Array's full normalized constructor requirement; another receiving place does | OK |
| `docs/spec/LMX_semantics.en.md` | 3029 | Reference identity proves the same type; directed compatibility can also admit | OK |
| `docs/spec/LMX_semantics_guide.en.md` | 270 | Passing through a generic requirement | OK |
| `docs/spec/REVIEW_NOTES.md` | 5 | Current array/operator rules are [TENSOR_EXPRESSIONS](TENSOR_EXPRESSIONS.md) | OK |
| `docs/spec/SIGNATURE_EXPRESSION_REVIEW.md` | 111 | При установленном `satisfies = 0` атом-ссылка на Structure в Expression передаёт один целый Array. | OK |
| `docs/spec/SIGNATURE_EXPRESSION_REVIEW.md` | 120 | Допуск группы как полного TYPE проверяется отдельно. | OK |
| `docs/spec/kernel-implementation.en.md` | 265 | with unknown extents; `[][3]int` derives 2 from six elements and rejects five. | OK |
| `next_core_tasks_v3.md` | 1075 | При установленном `0` сохранить один целый Array (`[]@`), | OK |
| `next_core_tasks_v3.md` | 2123 | при установленном `satisfies = 0` графовый | OK |
| `next_core_tasks_v3.md` | 548 | массив — без записи и без допуска; | OK |
| `projects/kernel-runtime.md` | 34 | различить точное равенство TypeRef и направленный допуск; | OK |

### (б) Тождество типов `[]T` и `[N]T`; открытая и фиксированная ось; длина значения

| Файл | Строка | Цитата | Статус |
|---|---|---|---|
| `LMX_blog/2026-11-26-prefix-types.md` | 11 | Даже если для []int нет capacity и его структура одна, все равно у него есть _общий для таких массивов служебный дескриптор описывающий данный тип_ | OK |
| `LMX_blog/2026-11-27-array-axis-sizes.md` | 6 | где sizes -- не число а массив чисел | OK |
| `docs/spec/ARRAY_STORAGE.en.md` | 215 | The TypeRefs of `[]int` arrays of different lengths point to the same system Structure describing the type `[]int`. | OK (цитата переходит на следующую строку) |
| `docs/spec/ARRAY_STORAGE.en.md` | 282 | Same TypeRef. The initializer lengths do not specialize the type. | OK |
| `docs/spec/ARRAY_STORAGE.en.md` | 283 | `[][]int` and `[](2)int` \| Same TypeRef: two axes without specified sizes. | OK |
| `docs/spec/ARRAY_STORAGE.en.md` | 285 | Different types: the ordered written constraints differ. | OK |
| `docs/spec/ARRAY_STORAGE.en.md` | 286 | Different complete requirements. | OK |
| `docs/spec/ARRAY_STORAGE.en.md` | 289 | Names, capacity, initializer lengths, row boundaries, and unused backing storage | OK |
| `docs/spec/ARRAY_STORAGE.en.md` | 296 | An Array created by `[][]int` retains two unspecified axes even when its | OK |
| `docs/spec/ARRAY_STORAGE.en.md` | 307 | Available shape is obtained from TYPE plus length. One unconstrained axis can | OK |
| `docs/spec/CORE_SEQUENCES_REGEX.en.md` | 122 | and `[[1 2] [3 4] [5 6]]` similarly validate three rows of two. Their TYPE stays | OK |
| `docs/spec/CORE_SEQUENCES_REGEX.en.md` | 123 | `[][]int`: the row boundaries neither specialize TypeRef nor persist as hidden | OK |
| `docs/spec/CORE_SEQUENCES_REGEX.en.md` | 139 | `[][3]int: var [1 2 3 4 5 6]` obtains shape `[2,3]` from its LEFT and length. | OK |
| `docs/spec/CORE_SEQUENCES_REGEX.en.md` | 15 | The normalized complete LEFT alone determines identity. `[]int` of length | OK |
| `docs/spec/CORE_SEQUENCES_REGEX.en.md` | 159 | `[][]int: [1 2 3 4 5 6]` is valid without guessing a shape. | OK |
| `docs/spec/CORE_SEQUENCES_REGEX.en.md` | 166 | `[](R)T` still denotes R unspecified axes; `[R]T` denotes one axis of size R. | OK |
| `docs/spec/CORE_SEQUENCES_REGEX.en.md` | 17 | `[3][2]int` are different requirements. Names, initializer rows, current length and | OK |
| `docs/spec/CORE_SEQUENCES_REGEX.en.md` | 176 | `[2]T` and `[3]T` differ; `[]T` fixes no | OK |
| `docs/spec/CORE_SEQUENCES_REGEX.en.md` | 21 | In TYPE, `[]T` contributes one unspecified axis and `[extent]T` one axis constrained | OK |
| `docs/spec/CORE_SEQUENCES_REGEX.en.md` | 259 | the constructor's complete LEFT is []int. Length three and reserve do not change | OK |
| `docs/spec/CORE_SEQUENCES_REGEX.en.md` | 260 | that type. A value constructed with `[3]int` has a different, compatible complete | OK |
| `docs/spec/CORE_SEQUENCES_REGEX.en.md` | 308 | contains neither names, row boundaries nor current length/capacity. Unspecified | OK |
| `docs/spec/CORE_SEQUENCES_REGEX.en.md` | 309 | axes remain unspecified. `[]int`, `[]char`, `@int` and `@@int` are not merged just | OK |
| `docs/spec/CORE_SEQUENCES_REGEX.ru.md` | 16 | `[][]int` и `[](2)int` равны; `[2][3]int` и `[3][2]int` различны. | OK |
| `docs/spec/L1_spec_en.md` | 33 | Equivalent `[][]int` and `[](2)int` share TypeRef; `[]int` lengths 2 and 3 share it; | OK |
| `docs/spec/L1_spec_en.md` | 34 | `[2][3]int` and `[3][2]int` differ. Initializer rows and reserve cannot specialize | OK |
| `docs/spec/L2_L3_CODING_INSTRUCTION.md` | 653 | lexical order and checks a nonnegative integer. `[](R)T` counts unspecified axes; [R]T constrains one axis. | OK |
| `docs/spec/L2_L3_CODING_INSTRUCTION.md` | 656 | The normalized complete LEFT alone determines TypeRef. Equal requirements reuse one immutable descriptor: [][]int equals `[](2)int`, []int lengths 2/3 share TYPE, | OK |
| `docs/spec/L2_spec_en.md` | 1338 | Only the normalized LEFT determines type identity; length and reserve do not. | OK |
| `docs/spec/L2_spec_en.md` | 160 | For `[]int`, a current extent comes from the object's length. For `[][3]int`, one | OK |
| `docs/spec/L2_spec_en.md` | 273 | The normalized complete LEFT determines TypeRef. Equivalent `[][]int` and `[](2)int` share it; `[]int` arrays of lengths 2 and 3 share it; `[2][3]int` and `[3][2]int` do not. Names, initializer rows, actual length and reserve are not | OK |
| `docs/spec/L2_spec_en.md` | 376 | Equal complete requirements share one description: `[][]int` equals `[](2)int`, but `[2][3]int` differs from `[3][2]int` and `[][3]int` differs from `[][]int`. | OK |
| `docs/spec/L2_spec_en.md` | 407 | Pointer equality means the same canonical type, not every permitted admission. | OK |
| `docs/spec/LMX_grammar.en.md` | 1648 | `[][]int: [1 2 3 4 5 6]` stores six elements without guessing `[2,3]` or `[3,2]`. | OK |
| `docs/spec/LMX_grammar.en.md` | 1719 | `[N]T` contributes one axis of size N; `[](N)T` contributes N unspecified | OK |
| `docs/spec/LMX_grammar.en.md` | 1722 | left requirement in a shared immutable system TYPE Structure. Equal requirements reuse its TypeRef; initializer lengths/rows, variable names and reserve are not part of type identity. | OK |
| `docs/spec/LMX_semantics.en.md` | 276 | A Structure is exactly the general reference-array `[]@`; it is not an artificial separate kind. | OK |
| `docs/spec/LMX_semantics.en.md` | 2817 | order; an empty pair leaves that size unspecified. | OK |
| `docs/spec/LMX_semantics.en.md` | 2836 | `[][]int` and `[](2)int` are the same normalized type, while | OK |
| `docs/spec/LMX_semantics.en.md` | 2837 | `[2][3]int` and `[3][2]int` are different types even at the same total length. | OK |
| `docs/spec/LMX_semantics.en.md` | 2885 | reuse its TypeRef; initializer lengths/rows, variable names and reserve are not | OK |
| `docs/spec/LMX_semantics.en.md` | 2911 | `[N]T` gives one axis of size N; `[](N)T` gives N axes with unspecified sizes; | OK |
| `docs/spec/LMX_semantics.en.md` | 2928 | Variable names, initializer values or row boundaries, | OK |
| `docs/spec/LMX_semantics.en.md` | 2933 | `[]int` used for length 2 and length 3 \| The same TypeRef. | OK |
| `docs/spec/LMX_semantics.en.md` | 2936 | Different TypeRefs: a fixed size and an unspecified size are different requirements. | OK |
| `docs/spec/LMX_semantics.en.md` | 2937 | Reuses the same canonical description; invocation does not force a new type. | OK |
| `docs/spec/LMX_semantics_guide.en.md` | 258 | with length two and three has the same type, `[][]int` equals `[](2)int`, and | OK |
| `docs/spec/TYPE_DECLARATION_FORMS.md` | 211 | The type of a constructor result is determined only by its normalized complete | OK |
| `docs/spec/TYPE_DECLARATION_FORMS.md` | 213 | by TypeRef. Initializer dimensions, names, capacity, and storage reserve do not | OK |
| `docs/spec/kernel-implementation.en.md` | 248 | to that shared description; initializer row boundaries, length and reserve do not refine it. `[]int` lengths 2 and 3 have the same type. | OK |
| `docs/spec/kernel-implementation.en.md` | 263 | Explicit initializer rows validate rectangularity and written constraints before flattening. They do not specialize TypeRef. | OK |
| `projects/kernel-runtime.md` | 9 | непустой одномерный массив целых неотрицательных размеров задаёт размеры по порядку. | OK |

### (в) Передача массива в вызов: значение, копия или ссылка; видимость записи элемента

| Файл | Строка | Цитата | Статус |
|---|---|---|---|
| `docs/spec/ARRAY_STORAGE.en.md` | 328 | Array admitted through a compatible declaration or alias is neither copied nor retagged | OK |
| `docs/spec/ARRAY_STORAGE.en.md` | 580 | ordinary reference identity/admission; checking it does not copy or reshape it. | OK |
| `docs/spec/ARRAY_STORAGE.en.md` | 644 | Rank does not prohibit flat traversal, selection, or element writes. | OK |
| `docs/spec/CORE.md` | 232 | \| Explicit actual, own initializer, autofill \| Own activation place \| Changes that place \| | OK |
| `docs/spec/CORE.md` | 463 | `@: ptr Struct` passes the ordinary reference. `@Struct` explicitly requests a numeric address | OK |
| `docs/spec/CORE.md` | 464–465 | Reference passing adds no automatic `@`. | ИСПРАВЛЕНО: агент дал L2_spec_en.md:1280 — фразы там нет. Фраза найдена в CORE.md:464–465. |
| `docs/spec/CORE_SEQUENCES_REGEX.en.md` | 179 | with no alias-induced specialization, retagging or implicit copy. | OK |
| `docs/spec/CORE_SEQUENCES_REGEX.en.md` | 303 | admission through `[]` or `@` performs no copy, creates no wrapper, and does not change `parent`; | OK |
| `docs/spec/CORE_SEQUENCES_REGEX.en.md` | 355 | New selection results have a new outer container; referenced targets and | OK |
| `docs/spec/CORE_SEQUENCES_REGEX.en.md` | 356 | Dense selection copies values. | OK |
| `docs/spec/CORE_SEQUENCES_REGEX.en.md` | 75 | A type expression performs no copy, initializer execution, or compilation. | OK |
| `docs/spec/FABLE_CLARIFICATIONS.md` | 107 | Объявление передаётся **целой DATA Structure на обычную позицию**. | OK |
| `docs/spec/L1_spec_en.md` | 286 | Local frames are not published. Load-dirty, the shared direct-access cache, and flush() are cancelled; explicit writes are observed through actual aliases in execution order. | OK |
| `docs/spec/L2_spec_en.md` | 1230 | With mode 0, `left` receives a reference to the prepared left value and `right` an Array of | OK |
| `docs/spec/L2_spec_en.md` | 1342 | full descriptions and relocates them. An admitted Array<A> keeps actual A storage and stride. | OK |
| `docs/spec/L2_spec_en.md` | 673 | same-named local place of the caller (an own cell, not an alias: with `x = 5` in the caller and a write `x := 9` in the callee, the caller keeps 5; | OK |
| `docs/spec/L2_spec_en.md` | 683 | a permitted write `x := v` changes it, and `@x` addresses the caller's real place. The write is immediate, without a copy | OK |
| `docs/spec/L2_spec_en.md` | 838 | Local frames are not published. Load-dirty, the shared direct-access cache, and flush() are cancelled; explicit writes are observed through actual aliases in execution order. | OK |
| `docs/spec/LMX_semantics.en.md` | 2306 | Ordinary passing copies a mutable primitive's value and a Structure or Array's reference; | OK |
| `docs/spec/LMX_semantics.en.md` | 2320 | Supplying a value fills an own cell and does not create an alias: a write into it does not change the caller's place. | OK |
| `docs/spec/LMX_semantics.en.md` | 2489 | The new transparent way changes the caller's `x` to 9 | OK |
| `docs/spec/LMX_semantics.en.md` | 2581 | A local assignment to an own place does not write back. | OK |
| `docs/spec/LMX_semantics.en.md` | 2581 | This does not deep-copy all referenced objects: explicitly passed references retain target identity. | OK |
| `docs/spec/LMX_semantics.en.md` | 2581 | explicit writes are observed through its actual aliases in execution order | OK |
| `docs/spec/LMX_semantics.en.md` | 3059 | An Array copy has separate backing; passing a reference does not itself create it. | OK |
| `docs/spec/LMX_semantics.en.md` | 461 | An explicit path write changes the addressed shared referent; | OK |
| `docs/spec/LMX_semantics.en.md` | 466 | Ordinary Structure or Array passing transports a reference. | OK |
| `docs/spec/LMX_semantics_guide.en.md` | 668 | For a reference, the reference is copied, not the object. | OK |
| `docs/spec/MONADIC_OPERATIONS.md` | 115 | переданные `0`, пустая строка, пустая Structure и нулевая ссылка остаются полноценными переданными значениями. | OK |
| `docs/spec/TENSOR_EXPRESSIONS.md` | 63 | Готовый Array остаётся одним actual до принятия методом. Общий массивный метод читает нужные элементы сам. | OK |
| `docs/spec/TENSOR_EXPRESSIONS.md` | 65 | поэлементное присваивание получает реальные места, а не их копии. | OK |
| `docs/spec/TYPE_DECLARATION_FORMS.md` | 214 | An existing ready object admitted through a compatible requirement is not copied or retagged. | OK |
| `docs/spec/TYPE_DECLARATION_FORMS.md` | 497 | Ordinary admission of a ready Array through a compatible declaration or alias does not copy or retag it. | OK |
| `docs/spec/TYPE_DECLARATION_FORMS.md` | 98 | The square constructor admits each element against the complete left requirement and retains its actual value, reference identity and supported storage profile. | OK |
| `docs/spec/kernel-implementation.en.md` | 1166 | Own places or immediate transparent caller aliases, with no graph publication (§6.3–6.6) | OK |
| `docs/spec/kernel-implementation.en.md` | 330 | are interchangeable in common indexing, named paths where names exist, admission, copying, and | OK |
| `docs/spec/kernel-implementation.en.md` | 521 | reference is required; suitable existing storage is reused. This does not require a union, mandatory argument copies, or universal value wrappers. | OK |
| `next_core_tasks_v3.md` | 2123 | при установленном `satisfies = 0` графовый | OK |
| `projects/kernel-runtime.md` | 41 | Принятый готовый вход с более полным типом сохраняет свой TYPE. | OK |
| `projects/tensor-expressions.md` | 115 | готовый Array и VALUE `[arr2]` сохраняют контейнер, идентичность и размерность. | OK |

### (г) Строковый литерал `"a+b"` как `[]char`; допуск формалом `[]char` и `[]int`

| Файл | Строка | Цитата | Статус |
|---|---|---|---|
| `docs/spec/ARRAY_EXPRESSIONS.en.md` | 7 | Text is likewise an Array with its declared character element type. | OK |
| `docs/spec/CORE_FUNCTIONS.md` | 263 | The text publication supplies only the empty-text default and exact `[]char` result | OK |
| `docs/spec/CORE_FUNCTIONS.md` | 274 | text publication preserves the exact `[]char` result | OK |
| `docs/spec/CORE_SEQUENCES_REGEX.en.md` | 309 | axes remain unspecified. `[]int`, `[]char`, `@int` and `@@int` are not merged just | OK |
| `docs/spec/CORE_SEQUENCES_REGEX.en.md` | 483 | A char array is an array of physical char elements of exact length: an inner NUL is an ordinary element, and no terminator is added. | OK |
| `docs/spec/CORE_SEQUENCES_REGEX.en.md` | 587 | An LMX string is an array of type `[]char`, so | OK |
| `docs/spec/CORE_SEQUENCES_REGEX.en.md` | 593 | Domain-dependent literal compatibility is checked when the source is prepared | OK |
| `docs/spec/CORE_SEQUENCES_REGEX.en.md` | 594 | for matching; an explicitly typed text entry can preserve early []char admission | OK |
| `docs/spec/GENERIC_EQUALITY.md` | 13 | Вход допускает типизированные плотные массивы, строки, массивы ссылок, | OK |
| `docs/spec/GENERIC_EQUALITY.md` | 156 | Точное сравнение последовательностей символов: длина, регистр и каждый элемент значимы, включая нулевой символ. | OK |
| `docs/spec/GENERIC_EQUALITY.md` | 222 | Тип контейнера сохраняется; нет принудительного преобразования в `[]int` или `[]@`. | OK |
| `docs/spec/GENERIC_OPERATIONS.md` | 394 | литералы и классы принимают `[]char`, предикат — `int`. | OK |
| `docs/spec/GENERIC_OPERATIONS.md` | 568 | его адаптивное представление проверяет `[]char` до общей фабрики | OK |
| `docs/spec/L2_spec_en.md` | 1285 | signature is `PrioritySignature :: ([]char: name; return: int)`. It uses the same visibility and | OK |
| `docs/spec/L2_spec_en.md` | 1355 | `.:` is broadcast assignment to a slice. Structure `[]@` and text `[]char` participate under the same rule; actual cell types determine operation admission. | OK |
| `docs/spec/L2_spec_en.md` | 338 | Strings remain exact-length char Arrays without trailing NUL; NUL belongs to the C door. | OK |
| `docs/spec/L2_spec_ru.md` | 1278 | `PrioritySignature :: ([]char: name; return: int)`. Он использует ту же видимость | ИСПРАВЛЕНО: агент дал L2_spec_en.md:1278 — это русский текст. Русская строка — L2_spec_ru.md:1278; английская — L2_spec_en.md:1285. |
| `docs/spec/L2_spec_ru.md` | 1344 | Structure `[]@` и текст `[]char` участвуют на общем | OK |
| `docs/spec/L2_spec_ru.md` | 328 | Строки остаются массивами char | OK |
| `docs/spec/LMX_grammar.en.md` | 146 | Double-quoted strings and single-quoted character constants follow ANSI C/C99 | OK |
| `docs/spec/LMX_semantics.en.md` | 1193 | A ready Array, string, returned Structure or named whole value stays one item. | OK |
| `docs/spec/LMX_semantics.en.md` | 1204 | the variable-kind string and the time limit in milliseconds each occupy one position in `right`. | OK |
| `docs/spec/LMX_semantics.en.md` | 1449 | In both cases the whole Array is passed; the characters do not become a chain of actual arguments | OK |
| `docs/spec/LMX_semantics.en.md` | 2021 | In CODE, `chosen(text := "x"; count := 3)` maps text to position 2 | OK |
| `docs/spec/LMX_semantics.en.md` | 2021 | `[Array<char>, int]` does not match `[int, Array<char>]`. | OK |
| `docs/spec/LMX_semantics.en.md` | 276 | Strings are exact-length `[]char` values without an implied trailing NUL; | OK |
| `docs/spec/LMX_semantics.en.md` | 302 | A position that explicitly accepts a name as a string uses the bytes of the `[]char` value. | OK |
| `docs/spec/LMX_semantics.en.md` | 308 | User character Arrays are ordinary string values, not canonical identifiers. | OK |
| `docs/spec/LMX_semantics.en.md` | 3317 | The three-byte external name `a+b` requires an explicit string name; | OK |
| `docs/spec/LMX_semantics_guide.en.md` | 496 | A candidate with inputs int then `Array<char>` can match even with different names. | OK |
| `docs/spec/MONADIC_OPERATIONS.md` | 134 | Публичный вход конструктора потребляет одно значение целиком: строку, массив, | OK |
| `docs/spec/MONADIC_OPERATIONS.md` | 85 | private: []char: body | OK |
| `docs/spec/TENSOR_EXPRESSIONS.md` | 52 | Текст остаётся Array своего символьного типа. | OK |
| `docs/spec/TYPE_DECLARATION_FORMS.md` | 593 | text remains an Array of its character type. | OK |
| `docs/spec/implementation-notes.en.md` | 235 | sys\name consumes an identifier spelling and returns a normal char Array without | OK |
| `docs/spec/implementation-notes.en.md` | 61 | A method with types `[int, Array<char>]` | OK |
| `docs/spec/kernel-implementation.en.md` | 544 | role. The descriptive contract is `PrioritySignature :: ([]char: name; return: int)`. | OK |
| `docs/spec/kernel-implementation.en.md` | 775 | User string values are ordinary char Arrays and are not universally interned. | OK (цитата переходит на следующую строку) |
| `docs/spec/reference/field-name-keys.md` | 20 | Строковый запрос `"a+b"` выбирает его по этим трём байтам. | OK |
| `docs/spec/reference/field-name-keys.md` | 40 | Их содержимое не разбивается на выражение, путь или несколько полей. | OK |
| `docs/spec/reference/field-name-keys.md` | 9 | ключом служат длина и содержимое строкового значения `[]char`. | OK |
| `docs/spec/reference/field-name-keys.md` | 9 | В позиции значения строка остаётся данными. | OK |
| `projects/graph-input.md` | 28 | При передаче того же текста обычным аргументом он остаётся `[]char`. | OK |
| `projects/graph-input.md` | 9 | Утвердить одну форму создания и выбора по значению `[]char` для литерала и вычисляемого выражения. | OK |

### (д) Отказ при несовпадении типа массива при допуске аргумента

| Файл | Строка | Цитата | Статус |
|---|---|---|---|
| `docs/spec/ARRAY_STORAGE.en.md` | 374 | Invalid or unavailable TYPE references receive the ordinary type refusal and lifetime rules. | OK (цитата переходит на следующую строку) |
| `docs/spec/ARRAY_STORAGE.en.md` | 631 | The same applies to compatible admission of a ready value: accepting it cannot | OK |
| `docs/spec/ARRAY_STORAGE.en.md` | 636 | Known contradictions are translator diagnostics; genuinely dynamic contradictions are interpreter diagnostics. | OK (цитата переходит на следующую строку) |
| `docs/spec/CORE.md` | 384 | No admitted candidate is refusal; exactly one is selected; multiple candidates, including two readings of one declaration, are ambiguity. | OK |
| `docs/spec/CORE.md` | 405 | not recursively discover every nested `test` in DATA. A reached actual admission performs its required receiving checks; a false check stops later checks. | OK |
| `docs/spec/CORE.md` | 451 | A missing actual differs from an explicitly empty Array and follows ordinary method admission. | OK |
| `docs/spec/CORE_SEQUENCES_REGEX.en.md` | 100 | The indexed destination must already exist and admit the RHS. | OK |
| `docs/spec/CORE_SEQUENCES_REGEX.en.md` | 395 | Range/type errors leave target unchanged; | OK |
| `docs/spec/CORE_SEQUENCES_REGEX.en.md` | 455 | Unequal lengths of numeric arrays or of a mask; rows of unequal length | OK |
| `docs/spec/CORE_SEQUENCES_REGEX.en.md` | 459 | An element not admissible for a dense target; a mask element that is not int | OK |
| `docs/spec/CORE_SEQUENCES_REGEX.en.md` | 642 | An incompatible callback, a wrong value in place of a Pattern | OK |
| `docs/spec/FABLE_CLARIFICATIONS.md` | 109 | Лишний позиционный actual отклоняет кандидата до выполнения initializer и входа в тело. | OK |
| `docs/spec/FABLE_CLARIFICATIONS.md` | 76 | Для этой ситуации действует уже установленное имя **`interpreter`**, то есть обработчик `catch: interpreter ()`. | OK |
| `docs/spec/FABLE_CLARIFICATIONS.md` | 78 | Известное несоответствие, обнаруженное при построении или трансляции графа, остаётся диагностикой стадии и не перехватывается выполняемой программой. | OK |
| `docs/spec/GENERIC_EQUALITY.md` | 158 | Несовместимость сохраняет штатную ошибку. | OK |
| `docs/spec/GENERIC_EQUALITY.md` | 186 | Ошибки ядра, допуска элемента и размера сохраняются. | OK |
| `docs/spec/L2_L3_CODING_INSTRUCTION.md` | 272 | The readings have equal standing. No candidate means refusal, one means a selected call, and more than one means ambiguity. | OK |
| `docs/spec/L2_L3_CODING_INSTRUCTION.md` | 712 | Universal sequences inspect actual dense/reference storage; they do not cast dense T to void**. | OK (цитата переходит на следующую строку) |
| `docs/spec/L2_spec_en.md` | 1062 | Receiving a selected actual still applies the required conversion at actual consumption: `u16(256)` into `u8` can fail its range check. | OK |
| `docs/spec/L2_spec_en.md` | 643 | candidates is a refusal; exactly one is executed without re-expansion; more than one is an ambiguity error. | OK |
| `docs/spec/LMX_grammar.en.md` | 1651 | exactly by the positive product of specified axes. `[][3]int: [1 2 3 4 5]` is invalid, as are contradictory explicit rows, violated written extents and negative or noninteger extent results. No zero padding or truncation repairs | OK |
| `docs/spec/LMX_semantics.en.md` | 1589 | and each value passes its normal admission. A count mismatch is refused | OK |
| `docs/spec/LMX_semantics.en.md` | 1626 | Shape and target admission are checked after obtaining the required RHS and before the first store; | OK |
| `docs/spec/LMX_semantics.en.md` | 1628 | `matrix[:][:] := row` rejects its different shape. | OK |
| `docs/spec/LMX_semantics.en.md` | 2052 | If no receiving position exists or admission fails, the ordinary call error applies. | OK |
| `docs/spec/LMX_semantics.en.md` | 2052 | Excess actuals reject a candidate during call-shape checking | OK |
| `docs/spec/LMX_semantics.en.md` | 2112 | a failure stops later actuals and prevents body entry. | OK |
| `docs/spec/LMX_semantics.en.md` | 2114 | An incompatible value is not replaced by a default. | OK |
| `docs/spec/LMX_semantics.en.md` | 2142 | Ordinary admission fails; there is no name-based remapping | OK |
| `docs/spec/LMX_semantics.en.md` | 2288 | The fn-match is refused; the coinciding names do not rearrange the positions | OK |
| `docs/spec/LMX_semantics.en.md` | 2296 | The fn-match rejects the incompatible type form | OK |
| `docs/spec/LMX_semantics.en.md` | 2569 | Failure of input requiredness is a call-admission refusal; | OK |
| `docs/spec/LMX_semantics.en.md` | 2788 | Expected input errors use an explicit condition and declared failure rather than a diagnostic abort. | OK |
| `docs/spec/LMX_semantics.en.md` | 2848 | is invalid, as are contradictory explicit rows, violated written extents and | OK |
| `docs/spec/LMX_semantics.en.md` | 2916 | Statically established violations are translator diagnostics; reached dynamic | OK |
| `docs/spec/LMX_semantics.en.md` | 2954 | operation needing undetermined axes diagnoses that missing information. | OK |
| `docs/spec/LMX_semantics.en.md` | 4591 | an incompatible actual is not replaced by the default | OK |
| `docs/spec/LMX_semantics_guide.en.md` | 280 | Missing required dimensions cause the reached operation's diagnostic, | OK |
| `docs/spec/MONADIC_OPERATIONS.md` | 115 | Поэтому отсутствие аргумента отвергается | OK |
| `docs/spec/MONADIC_OPERATIONS.md` | 357 | несовместимый аргумент или результат другого семейства отвергается обычным принятием. | OK |
| `docs/spec/OPERATION_FORMS.md` | 429 | Ошибки определения места, профильного шага и admission сохраняют имя/payload и прежнюю последовательность эффектов. | OK |
| `docs/spec/OPERATION_FORMS.md` | 439 | Admission failure текущего actual предотвращает эффекты последующего. | OK |
| `docs/spec/OPERATION_FORMS.md` | 505 | `:=` получает снимок RHS и проверяет назначения до stores. | OK |
| `docs/spec/TYPE_DECLARATION_FORMS.md` | 243 | 3/3/4. These are translator/interpreter diagnostics, not new LMX throw types. | OK |
| `docs/spec/TYPE_DECLARATION_FORMS.md` | 511 | they do not guess a complete shape. Missing dimensions are an error only when | OK |
| `docs/spec/kernel-implementation.en.md` | 1335 | uses ordinary admission, conversions and call rules, and never takes a native entry from an incompatible prototype. | OK |
| `docs/spec/kernel-implementation.en.md` | 332 | A category label alone is not grounds for refusal. | OK |
| `docs/spec/kernel-implementation.en.md` | 515 | a dense numeric Array is never cast to Array<@>. | OK |
| `docs/spec/reference/operation_forms/translator_reference.py` | 62 | # The existing lowering owns roles, argument admission, effects and scope. | OK |
| `next_core_tasks_v3.md` | 2114 | а допуск заполняет только место `int` | OK |
| `projects/tensor-expressions.md` | 236 | snapshot и admission выполняются до первого store по договору bulk-записи. | OK |

### (е) `sys\place` и `sys\field`: сигнатуры и тип ключа

| Файл | Строка | Цитата | Статус |
|---|---|---|---|
| `docs/spec/L2_spec_en.md` | 196 | `sys\indexof(field parent)` returns the physical index of the unique occurrence of `field` among | OK |
| `docs/spec/LMX_semantics.en.md` | 160 | `sys\indexof`, `sys\name`, `sys\priority`, and `sys\eval`. | OK |
| `docs/spec/LMX_semantics.en.md` | 1666 | `D\field` (a path from the data Structure `D`), `S[n]`, and `S\[n]field` use ordinary addressing. | OK |
| `docs/spec/LMX_semantics.en.md` | 183 | `sys\indexof(field parent)` returns the physical index of the unique occurrence of `field` among | OK |
| `docs/spec/LMX_semantics.en.md` | 297 | A written identifier's key is the length and every byte of its token. | OK |
| `docs/spec/LMX_semantics.en.md` | 302 | `"a+b"` can select an external field whose three-byte key is `61 2B 62`. | OK |
| `docs/spec/LMX_semantics.en.md` | 304 | Selection receives that owner, the key and an occurrence index when needed. | OK |
| `docs/spec/LMX_semantics.en.md` | 304 | The grammar still needs to specify common source notation for this pair. | OK |
| `docs/spec/TENSOR_EXPRESSIONS.md` | 1580 | отдельная вымышленная функция вроде `sys\installTensorParent` не требуется. | OK |
| `docs/spec/reference/field-name-keys.md` | 38 | Голова ресивера, имя поля, формальный параметр, имя фактического аргумента, имя типа | OK |
| `docs/spec/reference/field-name-keys.md` | 41 | Получает записанный идентификатор. | OK |
| `docs/spec/reference/field-name-keys.md` | 42 | `sys\priority("+")` запрашивает эту операцию. | OK |
| `docs/spec/reference/field-name-keys.md` | 47 | Договор определяет создание и выбор одного и того же места по значению `[]char`. | OK |

### (ж) «Проверка по уровням»: что проверяет L3 и что не проверяет нативный L2

| Файл | Строка | Цитата | Статус |
|---|---|---|---|
| `docs/spec/ARRAY_STORAGE.en.md` | 448 | Retaining extents does not add per-coordinate upper-bound checks: existing | OK |
| `docs/spec/ARRAY_STORAGE.en.md` | 450 | scalar Array indexing never means from-end access. Interpreted L2/L3 and | OK |
| `docs/spec/CORE.md` | 141 | Interpreted L2 and L3 check the reached final element under the common Array contract; native L2 does not add an automatic bounds check. | OK (цитата переходит на следующую строку) |
| `docs/spec/CORE.md` | 396 | running its body, initializers, or `test`. The interpreter invokes standard `satisfies` at reached call admissions; prepared native calls use their prepared contracts without an automatic runtime `satisfies` call. | OK |
| `docs/spec/CORE_SEQUENCES_REGEX.en.md` | 171 | operation are translator/interpreter diagnostics, without a new user exception family. | OK |
| `docs/spec/CORE_SEQUENCES_REGEX.en.md` | 237 | A cached value-dependent fact or native backing specialization needs a valid guard/proof after a possibly mutating call; | OK |
| `docs/spec/CORE_SEQUENCES_REGEX.en.md` | 316 | Prepared native code keeps the same type contract without automatic tracking of graph writes. | OK |
| `docs/spec/FABLE_CLARIFICATIONS.md` | 166 | Нативный L2 не добавляет проверок границ; интерпретируемый L2 выполняет их. | OK |
| `docs/spec/GENERIC_EQUALITY.md` | 238 | Проверки типизированного чтения, записи, вызовов и отказов выполнить во всех предусмотренных проектом сочетаниях интерпретируемого и native-кода: I→I, I→N, N→I, N→N. | OK |
| `docs/spec/INTERPRETER_AND_NATIVE.md` | 144 | Операции без этих автоматических проверок, согласно контракту нативного L2. | OK |
| `docs/spec/INTERPRETER_AND_NATIVE.md` | 153 | Нативному коду не следует добавлять новую универсальную проверку допуска на каждом вызове. | OK |
| `docs/spec/INTERPRETER_AND_NATIVE.md` | 46 | Общие правила разрешения, выбора объявления и сопоставления фактических и формальных аргументов | OK |
| `docs/spec/L2_spec_en.md` | 1063 | A primitive write does not acquire an extra automatic `satisfies` call or rerun all user tests merely because it changes a value. | OK (цитата переходит на следующую строку) |
| `docs/spec/L2_spec_en.md` | 1079 | engine with two requirement rules; existing boundaries between interface checks, conversion, `test`, and prepared native execution remain | OK |
| `docs/spec/L2_spec_en.md` | 33 | Native L3 code calls the wrappers; native L2 code is compiled without these checks | OK |
| `docs/spec/L2_spec_ru.md` | 1088 | В нативном коде L2 индекс не получает автоматической проверки границ; проверяемый доступ принадлежит L3 | OK (цитата переходит на следующую строку) |
| `docs/spec/LMX_grammar.en.md` | 1394 | Interpreted L2 checks Array bounds; native L2's omitted check does not authorize invalid indexes. | OK |
| `docs/spec/LMX_semantics.en.md` | 157 | `sys\checkL3(S)` (whether the body belongs to level L3: the L2 operations in it) | OK |
| `docs/spec/LMX_semantics.en.md` | 3051 | L3 adds checked access, not a different primitive representation. | OK |
| `docs/spec/LMX_semantics.en.md` | 3053 | L3 checks only the final element against the descriptor's total length | OK |
| `docs/spec/LMX_semantics.en.md` | 3053 | linear index 6 raises implicit `throw: interpreter` rather than returning `None`. | OK |
| `docs/spec/LMX_semantics.en.md` | 3055 | works without them (the author's decision of 2026-11-18). | OK |
| `docs/spec/LMX_semantics.en.md` | 3057 | Native L2 omits those automatic checks; their absence does not make an invalid Array access valid. | OK |
| `docs/spec/LMX_semantics.en.md` | 3086 | A high-level wrapper defines ownership, borrow duration, null policy, bounds, element type, mutation, failures and result. | OK |
| `docs/spec/LMX_semantics.en.md` | 391 | Prepared native execution does not add automatic runtime `satisfies`; | OK |
| `docs/spec/LMX_semantics.en.md` | 413 | prepared native code does not add an automatic runtime admission layer. | OK |
| `docs/spec/LMX_semantics.en.md` | 72 | an array element is checked against the explicitly stored length, pointers are wrapped. | OK |
| `docs/spec/LMX_semantics.en.md` | 74 | native L2 code is compiled without these checks (the author's decision of 2026-11-18). | OK |
| `docs/spec/LMX_semantics.en.md` | 78 | The unchecked form of an operation is what native L2 code compiles; | OK |
| `docs/spec/LMX_semantics.en.md` | 84 | \| L3 \| checks: the L3 wrappers \| checks: the same wrappers \| | OK |
| `docs/spec/LMX_semantics.en.md` | 85 | none: the operation as written, as in C | OK |
| `docs/spec/LMX_semantics_guide.en.md` | 278 | and check the final element; native L2 adds no automatic check. | OK |
| `docs/spec/LMX_semantics_guide.en.md` | 73 | The interpreter invokes standard `satisfies` for admission, including the checks required at that receiving site. | OK |
| `docs/spec/LMX_semantics_guide.en.md` | 74 | The prepared contract is used without an automatic runtime `satisfies` call. | OK |
| `docs/spec/MONADIC_OPERATIONS.md` | 239 | Сохранение истинного `R` обязательно проверить на интерпретируемом и native-путях. | OK |
| `docs/spec/OPERATION_FORMS.md` | 171 | прежние L2/L3 checks | OK |
| `docs/spec/REVIEW_NOTES.md` | 124 | Nonexecuting construction checks; explicit interpreted build tests (after L1/C generation, before machine compilation); interpreted reached-call satisfies; prepared native contract; explicit satisfies in either path | OK |
| `docs/spec/SIGNATURE_EXPRESSION_REVIEW.md` | 111 | Неоднозначные чтения отклоняет транслятор. | OK |
| `docs/spec/TERNARY_AND_SLICES.en.md` | 134 | reached computed indexes are checked by L3 and by interpreted execution of **both** L2 and L3. | OK |
| `docs/spec/TERNARY_AND_SLICES.en.md` | 136 | Native L2 adds no automatic bounds check. | OK |
| `docs/spec/implementation-notes.en.md` | 101 | parser, name resolution, admission, and generator as other machine L2 code. | OK |
| `docs/spec/implementation-notes.en.md` | 522 | Native L2 adds no automatic bounds check; interpreted L2 and L3 keep the existing | OK |
| `docs/spec/implementation-notes.en.md` | 83 | binding, actual selection, common admission, expression evaluation, copying, native bridging, | OK |
| `docs/spec/kernel-implementation.en.md` | 1290 | refusal. No second checking engine, no new global table of correspondences and no extra checks at every prepared native access are added. | OK |
| `docs/spec/kernel-implementation.en.md` | 1382 | The following traversal checks belong to the selected standard Array profile, not universal argument transport. | OK |
| `docs/spec/kernel-implementation.en.md` | 336 | Native L2 indexing emits its offset without automatic bounds checks; interpreted L2 uses the checked wrappers. | OK |
| `docs/spec/kernel-implementation.en.md` | 337 | adjacent indexes to one linear index and checks it against current length. | OK |
| `next_core_tasks_v3.md` | 1078 | с двумя возможными ролями — отказ при трансляции и при подготовке интерпретируемого выражения, | OK |
| `next_core_tasks_v3.md` | 241 | интерпретируемый L2 и оба L3 (нативный и интерпретируемый) используют один и тот же код обёрток L3 — | OK |
| `next_core_tasks_v3.md` | 249 | проверки Array и указателей в L3 и интерпретируемом L2 остаются, полностью без проверок — только нативный L2. | OK |
| `next_core_tasks_v3.md` | 282 | Интерпретатор сохраняет существующие общие проверки L3 — соразмерные, не полный аудит и не доказательство корректности. | OK |
| `next_core_tasks_v3.md` | 285 | снимаются проверки нативного L2, интерпретируемый L2 и L3 идут через общий проверяемый код L3. | OK |
| `next_core_tasks_v3.md` | 454 | Native L2 использует raw read/store/reference; checked Array проверяет полный индекс до адресации. | OK |
| `next_core_tasks_v3.md` | 6841 | категорию не выбирает, CHECK допускает приём, как у уровня Array, native и обходчик вызывают приёмник | OK |

## Не найдено

- **(а (explicit actual-length check for fixed-size formal))** 
  - Просмотрено: Files: LMX_semantics.en.md, LMX_semantics.ru.md, LMX_semantics_guide.en.md, LMX_semantics_guide.ru.md (grep). Terms: current size, current length, actual size, actual length, fixed size, size requirement, length requirement, shape requirement, shape check, extent check, admission, admit, admitted, directed, axis constraint, [N]T. Result: no sentence states that a fixed-size formal [N]T compares the current length of the actual at call admission; the nearest rules are lines 2892-2893, 2946-2947, 1626 and 2847-2848 of LMX_semantics.en.md.
- **(в (caller sees callee element write))** 
  - Просмотрено: Files: all four semantics files. Terms: write-back, writeback, shared referent, caller's place, own place, visible to the caller, the caller sees/observes, element/slot with write/assign/store and alias/shared/caller/visible. Result: no sentence states whether a callee's element write into an Array argument is visible to the caller; only the general reference-transport and shared-referent rules (lines 461, 466, 2306, 2581, 3059) were found.
- **(г ("a+b" or string literal to []int formal))** 
  - Просмотрено: Files: all four semantics files. Terms: string literal, literal, string, strings, []char, []int, Array<char>, string.{0,60}[]int, []int.{0,80}", "[^"]{1,20}".{0,80}[]int. Result: no statement on admitting a string literal to a []int formal; the []char rules (lines 276, 302, 1193, 1449, 2021) were found.
- **(д (refusal text for array type mismatch at argument admission))** 
  - Просмотрено: Files: all four semantics files. Terms: incompatible value, incompatible actual, call error, admission fails, refus*, mismatch, does not match, rejects, rejected, diagnos*, not admissible, is not admitted. Result: no specific Array-type-mismatch refusal text; only the general call-admission refusal, fn-match refusal and sized-postfix diagnostic rules were found.
- **(е (sys\place and sys\field: signatures and key type))** 
  - Просмотрено: Files: all four semantics files. Terms: sys\place, sys\field, sys\key, sys.(place|field|key), sys\+(place|field|key), \+(place|field)\b, \key, sys\ names listing (grep -o sys\\[a-zA-Z_]+ on LMX_semantics.en.md, 106 hits). Result: neither sys\place nor sys\field appears in any of the four files; the sys group list (lines 155-160) does not contain them. Closest entries are reported in findings.
- **(ж (admission-specific level rule for array type or shape))** 
  - Просмотрено: Files: all four semantics files. Terms: checkL3, level L3, L3 level/check/body/layer/wrapper, L3.{0,60}check|admission|array, native L2, native code does not, prepared native code, wrapper, checks by level. Result: the level split is stated only for element/index access, address operations and runtime satisfies; no level-specific rule for type or shape admission of an Array was found.
- **(а)** 
  - Просмотрено: Scope files (12 listed in docs/spec) with terms: array, массив, formal, формал, формальн, actual, фактическ, TypeRef, admission, допуск, размер, length, extent, size; also docs/spec ARRAY_EXPRESSIONS hits seen but out of scope.
- **(в)** 
  - Просмотрено: Scope files with terms: copy, копия, копирование, reference, ссылк, by reference, pass, передач, передаёт, write, запись элемента, element, slot, cell, alias, псевдоним, by value. No sentence states whether an element written by a callee through an explicit array actual is visible to the caller; nearest rules are listed in findings (call-frame norm, binding table, autofill, transparent caller place).
- **(г)** 
  - Просмотрено: Scope files with terms: string literal, строков, literal, литерал, quoted, quote, кавыч, char, char Array, []char, text, текст, Text, text []char. No sentence states the type of the literal "a+b" or whether it is admitted to a []char or []int formal. Only the lexical rule (LMX_grammar.en.md:146), char-Array statements and []char descriptive signatures were found.
- **(д)** 
  - Просмотрено: Scope files with terms: mismatch, несоответств, refusal, отказ, отклон, reject, incompatible, несовмест, admission, допуск, не допуска. No array-specific sentence states the refusal outcome of a wrong array type at argument admission; only general candidate-selection refusals, consumption checks and declaration-shape errors were found.
- **(е)** 
  - Просмотрено: Scope files with terms: sys\place, sys\field, sys place, sys field, place(, field(, key, ключ, sys.{0,3}(place|field). Whole docs/ tree checked for sys\field, sys\place, sys\key: no files. Only sys\indexof(field parent) (L2_spec_en.md:196), sys\descriptor, sys\priority, sys\name, sys\capacity, sys\native and similar forms exist; no signature or key type for sys\place or sys\field is stated anywhere in the scope.
- **(ж)** 
  - Просмотрено: Scope files with terms: L3, L2, native, нативн, level, уровн, check, проверк, checkL3, sys\check, bounds, границ, admission, допуск, satisfies. No sentence states which admission check (for an array formal) the L3 level performs at a call; the docs state only bounds checks, L3 wrappers and satisfies at reached call admissions.
- **(а)** 
  - Просмотрено: Formal-parameter admission of an array type (`[]T`, `[N]T` formal against an actual): grepped docs/spec (TYPE_DECLARATION_FORMS.md, ARRAY_STORAGE.en.md, ARRAY_STORAGE.ru.md, ARRAY_EXPRESSIONS.ru.md, FABLE_CLARIFICATIONS.md, OPERATION_FORMS.md, GENERIC_OPERATIONS.md, TENSOR_EXPRESSIONS.md, implementation-notes.*.md, reference/field-name-keys.md) and projects/*.md with допуск, admission, admit, формал, формальн, formal, parameter, аргумент, argument, TypeRef. Only general admission statements and name-key rules were found; no sentence says whether a formal of type []T compares TypeRef or the actual length at a call.
- **(в)** 
  - Просмотрено: Whether the caller sees an element write made by the callee, and whether an array actual is passed by value, copy or reference: grepped the same scope files for copy/копия/копирова, reference/ссылк, pass/передач/передаётся, argument/actual, by reference/by value, visible/видит/видна, записыва/запись элемент, element write. No sentence in scope states caller visibility of callee element writes.
- **(г)** 
  - Просмотрено: Admission of a string literal (`[]char`) to a `[]int` formal or to a `[]int` place: grepped scope files for \[\]int combined with char/text/текст/строк, and text/string/строк/текст in ARRAY_STORAGE.en.md and TYPE_DECLARATION_FORMS.md. No statement covers text admitted to []int.
- **(е)** 
  - Просмотрено: sys\place and sys\field, in both spellings: grepped all of docs/ (sys\\(place|field), case-insensitive) and projects/ (sys\\place, sys\\field); no matches. Also grepped sys\\[a-z]+ in TENSOR_EXPRESSIONS.md (2 hits, quoted above) and reference/field-name-keys.md (sys\\name, sys\\priority only). Key type for sys operations is in reference/field-name-keys.md:47 (finding recorded). Outside scope, not read: LMX_semantics.en.md#admission, linked from FABLE_CLARIFICATIONS.md:80.
- **(ж)** 
  - Просмотрено: A statement that L3 or native L2 checks array admission (not index access) by level: grepped scope files for L3, L2, native, нативн, уровн, level combined with check/проверк/diagnos/admission/допуск, and grepped bare \bL3\b in scope. Only index-bound and field/index-role statements were found (recorded above).
- **(д)** 
  - Просмотрено: Refusal or response specific to an array-type mismatch when an argument is admitted: grepped scope files for mismatch, incompatib, not admitted, does not admit, rejected, refus, reject, отказ, несоответств, диагност, combined with Array/array/тип/TypeRef/extent/length/admission/допуск. Only general admission-stage and shape-diagnostic statements were found (recorded above); no array-argument-specific refusal text.
- **(е)** 
  - Просмотрено: sys\place, sys\field, sys\\place, sys\\field, bare place/field and key/ключ terms in: docs/spec/CORE_SEQUENCES_REGEX.en.md, CORE_SEQUENCES_REGEX.ru.md, GENERIC_EQUALITY.md, MONADIC_OPERATIONS.md, REVISION_2026-11-24.md, REVIEW_NOTES.md, SIGNATURE_EXPRESSION_REVIEW.md; all docs/spec/*.md at top level (sys place/field pattern: no files); LMX_blog 2026-11-25..28 (no 25 file exists; 26-28 files have no sys\place or sys\field); next_core_tasks_v3.md (0 hits). No signature or key type for sys\place or sys\field found in scope.
- **(г)** 
  - Просмотрено: a+b, a\+b, "a+b", string literal, строков литерал, char, []int, []char in the 7 spec files, LMX_blog 2026-11-26..28, next_core_tasks_v3.md. Found only: LMX string is []char (CORE en 587), char array exact length (483), literal compatibility at matching preparation (593-594), []int and []char not merged (309). No statement on admission of a string literal to a []char or []int formal, and no statement whether char satisfies int (the element relation of CORE en 220 is not resolved for char/int in scope).
- **(в)** 
  - Просмотрено: callee, caller, вызывающ, вызываем, passed by, по ссылке, передаётся по, shared, share, mutat, writes to, write element, запись элемента, copy, копи in the 7 spec files and LMX_blog 2026-11-25..28 (no hit). No statement says whether a write to an array element made by the callee is visible to the caller after an array argument is passed; only admission-without-copy (CORE en 303) and selection-copies (CORE en 355-356) statements exist.
- **(д)** 
  - Просмотрено: admission, admit, admiss, допуск, допуска, допускает, отвергает, отвергается, отказ, отказыва, несоответств, mismatch, refus, reject, отклон in the 7 spec files, LMX_blog 2026-11-25..28. No named error for an array type mismatch at argument admission was found; the only general wording is The ordinary LMX admission error (CORE en 642) and the SequenceElement, FxShape rows (CORE en 455, 459).
- **(ж)** 
  - Просмотрено: L3, L2, уровн, level, interpreted, интерпретир, interpreter, native, нативн, wrapper, обёртк, оболочк, translator, транслятор, CHECK, check, проверк in the 7 spec files, LMX_blog 2026-11-25..28 and next_core_tasks_v3.md (hit ranges). No statement says that L3 checks array admission while native L2 does not; the found statements (plan 241, 249, 285, 454, 6841) concern index and pointer checks, and REVIEW_NOTES line 124 lists admission stages without assigning arrays to a level.

## Ограничения

- Проверены цитаты и строки, а не смысл каждого утверждения; смысл в сводке выведен из цитат и отмечен там, где это вывод.
- Русские пары проверены выборочно: `L2_spec_ru.md:1088` и `L2_spec_ru.md:1278`. Полной сверки ru/en нет.
- Поиск «не найдено» агентов не перепроверен, кроме `sys\\place`/`sys\\field` и фразы «automatic `@`».
- Файлы, которые агенты читали для поиска, перечислены в разделе «Не найдено» выше (по каждому пункту).
