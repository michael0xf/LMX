# Russian–English pairs: finds (mac-haiku, 23 December 2026)

Task: the first task in `START.md`. Finds only; nothing edited in `docs/spec`, `html/` or the other folders.

Pairing: `pair_russian.py` in this folder. A heading, a paragraph, a table row and a fenced code block are units; sections run from heading to heading; units are paired by order inside a section; a section whose two sides differ in unit count is shown as a gap.

Files as they stood on disk when read (the working copy, which has uncommitted edits by another agent):
- `docs/spec/LMX_semantics.ru.md` (working copy blob f3e5d971b, HEAD 0d7b8d1ea) and `docs/spec/LMX_semantics.en.md` (working copy e9da541db, HEAD 9b95b7e00). The working copy differs from HEAD at RU lines 169, 191, 343, 824, 1900, 3198 and EN lines 191, 342 (the wording of `lmx-link` and «link»). Those lines were read as they are on disk.
- `docs/spec/kernel-implementation.ru.md` (blob 783bda253) and `docs/spec/kernel-implementation.en.md` (blob c34115d21): the same in HEAD and in the working copy.

Counts: LMX_semantics 1866 pairs; kernel-implementation 318 pairs. Total 2184. Headings and table rows are pairs of their own, so the count is not the 1378 + 252 paragraphs of the texts note.

Format of a find: the pair number, the EN line, the RU line, the two sentences verbatim, and one sentence on the difference. Which side is right is not decided here; where `html/LMX_semantics.en.md` or `LMX_blog/` says so, it is quoted with file and line.

Read so far: 300 of 2184 (P0001–P0300, all of LMX_semantics up to line 737 in both files). Finds so far: 29 (see below; borderline ones are marked).

## Finds

### P0059 · EN 169 · RU 169 · the RHS of an assignment
- EN: "A bare or computed result preserves that occurrence as an actual."
- RU: "Это правило сохраняет одно вхождение и для вычисленного результата, и для RHS присваивания."
- Difference: the EN keeps the occurrence "as an actual" and does not mention assignment, while the RU names the assignment RHS as one of the cases.

### P0059 · EN 169 · RU 169 · the term "lmx link" — withdrawn
- Commit 0eebfd5f3 changed EN 169 to "A bare reference to a visible Structure is a link, not an implicit call.", which now matches RU 169. Not counted.

### P0062 · EN 176 · RU 176 · "existing" rendered as "прежняя"
- EN: "Existing conversion-table and `satisfies` contracts determine admission"
- RU: "Допуск определяют прежняя таблица конверсий и `satisfies`"
- Difference: "existing" (in force now) becomes "прежняя" (former), which suggests a replaced table; the table row at P0063 renders the same word as "Существующий".

### P0070 · EN 189 · RU 189 · "existing" rendered as "Прежний"
- EN: "The existing address/type access contract supplies that description to satisfies and the conversion table"
- RU: "Прежний договор доступа к адресу/типу подаёт это описание в satisfies и таблицу конверсий"
- Difference: the same "existing" → "former" shift as at P0062: the RU reads as an old contract, the EN as the one now in force.

### P0072 · EN 193 · RU 193 · owner of the group-value contract
- EN: "This is the pointer initializer's group-value contract, not automatic sole-group removal."
- RU: "Это договор значения-группы объявляющего метода, не автоматическое снятие единственной группы."
- Difference: the EN gives this contract to the pointer initializer, the RU to the declaring method.

### P0073 · EN 196 · RU 196 · "automatically" added
- EN: "When a call returns a local value, an address of a local place or the address of a computed result, LMX provides storage for the data the recipient needs after the call exits."
- RU: "При возврате локального значения, адреса локального места или адреса результата выражения LMX автоматически обеспечивает память для данных, нужных получателю после выхода из вызова."
- Difference: the RU adds "автоматически" (automatically), which the EN sentence does not say.

### P0075 · EN 206 · RU 206 · the sources of a missing value
- EN: "A missing required value source gives the ordinary argument error."
- RU: "При отсутствии аргумента, доступного лексического/контекстного источника или допустимого инициализатора обязательное заполнение завершается общей ошибкой аргументов."
- Difference: the RU lists three sources (an argument, a lexical or context source, an admissible initializer) where the EN says only "value source".

### P0075 · EN 206 · RU 206 · a sentence on one side only
- EN: "Declaring a pointer creates its place and required type descriptions, not a target Array instance."
- RU: "Наличие дескриптора не обещает неявных нулей примитивных элементов."
- Difference: the EN sentence about pointer declarations has no RU counterpart, and the RU sentence about implicit zeros has no EN counterpart.

### P0073 · EN 196 · RU 196 · "activation" rendered as "кадр"
- EN: "It does not retain the entire activation or extend arbitrary external memory lifetimes."
- RU: "Оно не удерживает весь кадр и не продлевает жизнь произвольной внешней памяти."
- Difference: `html/LMX_semantics.en.md:328` separates the activation (the call's working state) from the call frame (the places together), and the RU renders the same EN word as «активации» at P0110 (EN 280).

### P0109 · EN 278 · RU 279 · the arena clause
- EN: "Native descriptors reside in call tables in the Thread's arena."
- RU: "Native-дескрипторы находятся в таблицах call."
- Difference: the RU drops "in the Thread's arena", so the location of the native tables is not stated on the RU side.

### P0112 · EN 285 · RU 286 · priority of the canonical system TYPE
- EN: "The more specific canonical system TYPE contract, with priority for that object, is described below."
- RU: "Ветвь канонического системного TYPE описана отдельно ниже."
- Difference: the RU drops "more specific" and "with priority for that object" here, and states the priority in P0111 (RU 283) instead, where the EN has none.

### P0122 · EN 310 · RU 311 · "existing" rendered as "Прежняя"
- EN: "The existing Structure of three actual primary-field addresses."
- RU: "Прежняя Structure из трёх адресов настоящих полей основного заголовка."
- Difference: the same "existing" → "former" shift as at P0062; the RU calls the Structure "former" where the EN calls it "existing".

### P0123 · EN 311 · RU 312 · "existing" rendered as "Прежний"
- EN: "The existing current-DATA value contract."
- RU: "Прежний договор значения текущего DATA."
- Difference: the same "existing" → "former" shift; the RU row reads as an old contract.

### P0124 · EN 313–316 · RU 314–317 · borderline: "silently" against "автоматически"
- EN: "A user Structure that resembles a type description is not silently promoted to this branch."
- RU: "Пользовательская Structure, похожая на описание типа, не получает эту ветвь автоматически."
- Difference: the EN ("not silently") leaves room for a promotion that is not silent, while the RU ("автоматически", not automatically) excludes any automatic promotion, so the two conditions differ.

### P0139 · EN 364 · RU 365 · borderline: "the caller" against "вызывающего выражения"
- EN: "obtaining inputs from the caller follows contextual visibility."
- RU: "получение входов от вызывающего выражения подчиняется контекстной видимости."
- Difference: the EN names the caller, while the RU names the calling expression, which may be a different place from which inputs come.

### P0176 · EN 444 · RU 445 · "the interpreter" rendered as "Обходчик"
- EN: "The interpreter recognizes a simple head by its canonical pointer and uses ordinary expression resolution for a compound head."
- RU: "Обходчик узнаёт простую голову по её каноническому указателю, составная голова разрешается общим механизмом выражений."
- Difference: the EN names the interpreter and the RU the traverser («обходчик»), while P0050 renders the same EN opening ("The interpreter recognizes ... head") as «Интерпретатор распознаёт голову».

### P0182 · EN 457 · RU 458 · a clause on one side only
- EN: "complete model requirements remain part of their normalized descriptions."
- RU: (no counterpart; the RU sentence ends at «массив из одного элемента»)
- Difference: the EN closing clause, that complete model requirements stay in the normalized descriptions, has no RU counterpart.

### P0184 · EN 461 · RU 462 · "profile-precision" rendered as "выбранной точностью"
- EN: "The contract defines meaning: count, integer, rational, profile-precision number, complex value, atom, address, opaque resource or absence of content."
- RU: "Контракт задаёт смысл: счётное число, целое, рациональное, число с выбранной точностью, комплексное, атом, адрес, непрозрачный ресурс или отсутствие содержимого."
- Difference: the EN takes the precision from the profile, while the RU says it is chosen ("выбранной"); P0186 (RU 466) renders the same EN term as «с точностью профиля».

### P0191 · EN 481 · RU 482 · "require" rendered as "можно"
- EN: "Same-named ordinary Structure definitions remain separate and require explicit occurrence selection"
- RU: "Их можно выбрать явным индексом."
- Difference: the EN says same-named Structures require an explicit selection, while the RU says they can be selected by an index, which is an option and not a requirement.

### P0191 · EN 481 · RU 482 · "same-level declarations" narrowed to variables
- EN: "same-level declarations remain separate"
- RU: "Повторные объявления переменных на одном уровне остаются раздельными"
- Difference: the EN rule covers same-level declarations in general, while the RU restricts it to variables («объявления переменных»).

### P0204 · EN 510 · RU 511 · a clause missing in the RU
- EN: "Admission preserves the source value's actual type; it does not retag it or by itself specify transport."
- RU: "Принимающее место получает то же значение с его фактическим типом."
- Difference: the RU has no counterpart of "it does not retag it or by itself specify transport", and it gives the preservation to the receiving place where the EN gives it to admission.

### P0209 / P0210 · EN 522 · RU 521 · a sentence in another paragraph
- EN (P0210, EN 522): "This test phase is distinct from constructing the graph and from speculatively executing argument/default/test code while enumerating call candidates."
- RU (P0209, RU 521): "Эта фаза тестирования отлична от построения графа и от спекулятивного исполнения кода аргументов, умолчаний и test при перечислении кандидатов на вызов."
- Difference: the same sentence opens the next paragraph in the EN (P0210) and closes the previous paragraph in the RU (P0209), so the paragraph order differs.

### P0292 · EN 706 · RU 707 · "includes" against "может содержать"
- EN: "The canonical description family includes the required absence types."
- RU: "Семейство ссылок на типы может содержать нужные неинициализированные типы."
- Difference: the EN states as a fact that the family includes the absence types, the RU says it may contain them, and the RU calls the family «ссылок на типы» (references to types) where the EN says "description family".

### P0294 · EN 711 · RU 712 · a clause missing in the RU
- EN: "equal computed extents do not require equal local-description addresses."
- RU: (no counterpart; the RU adds «оно не интернируется автоматически в общую таблицу»)
- Difference: the EN clause about equal computed extents has no RU counterpart, and the RU adds a sentence on interning that this EN paragraph does not contain.

### P0294 · EN 711 · RU 712 · "complete" and "its lexical context" dropped
- EN: "A computed description retains the complete source expression and its lexical context"
- RU: "Вычисляемый тип сохраняет исходное структурное выражение"
- Difference: the RU drops "complete" and "its lexical context", so the part that is retained is narrower.

### P0294 · EN 711 · RU 712 · sentences added in the RU
- EN: (no counterpart in this paragraph)
- RU: "Описание указательного типа ссылается на описание цели, но не создаёт её экземпляр." (and «доступные до компиляции» in the sentence before it)
- Difference: the RU states that a pointer type's description refers to its target's description without creating an instance, which the EN paragraph does not say, and it adds «доступные до компиляции» to the ready descriptions.

### P0295 / P0296 · EN 718 · RU 719 · a sentence in another paragraph
- EN (P0296, EN 718): "In the C projection it is defined as sizeof(TypeRef); B = LMX_POINTER_SIZE."
- RU (P0295, RU 719): "C-проекция определяет её как sizeof(TypeRef); B = LMX_POINTER_SIZE."
- Difference: the same sentence closes the RU paragraph and opens the EN paragraph after it, so the paragraph order differs.

### P0297 · EN 724–731 · RU 727–734 · "existing" rendered as "прежний"
- EN: "their existing container/place contract supplies the type."
- RU: "тип даёт прежний договор контейнера/места."
- Difference: the same "existing" → "former" shift as at P0062 and P0070.

### P0298 · EN 733 · RU 736 · the term "structural boundaries" rendered as "хвосты"
- EN: "Ordinary indentation and explicit structural boundaries close forms according to the grammar."
- RU: "Обычные отступы и явные хвосты закрывают формы в соответствии с грамматикой."
- Difference: the RU renders «structural boundaries» as «хвосты» (trailers), while the same RU file uses «структурные границы» elsewhere (lines 1493 and 1806).

### P0310 · EN 770 · RU 762 · the scope of the statement about the flag
- EN: "No separate argument-passing flag participates in operator matching."
- RU: "Отдельного флага передачи аргументов в шаблоне нет."
- Difference: the EN limits the statement to operator matching (a flag may exist but takes no part in it), while the RU says there is no such flag in the template at all.

### P0335 · EN 850 · RU 824 · "reference variable" rendered as "переменную-указатель"
- EN: "`ptr :@ @KnownStruct` declares a reference variable"
- RU: "`ptr :@ @KnownStruct` объявляет переменную-указатель"
- Difference: the RU now says «переменную-указатель» (commit 0eebfd5f3; HEAD had «переменную-ссылку»), while the EN still says "reference variable", so the two books name the same declaration differently.

### P0335 · EN 850 · RU 824 · "reference-variable places" narrowed to "переменных"
- EN: "An assignment updates resolved primitive or reference-variable places."
- RU: "Присваивание обновляет разрешённые места примитивов или переменных."
- Difference: the RU drops the qualifier «reference-» and speaks of variables in general, while the EN limits the places to reference variables.

### P0056 · EN 163 · RU 163 · a clause only in the RU (new text, commit 0eebfd5f3)
- EN: (no counterpart in this paragraph)
- RU: "Переменная типа `lmx` читается как любая переменная-указатель: её значение — адрес, который в ней лежит."
- Difference: the RU adds «читается как любая переменная-указатель» (read like any pointer variable), which this EN paragraph does not say; the same words stand in EN 191 (P0071), and `html/LMX_semantics.en.md` has no such sentence (searched «read like», «address it holds»).

<!-- finds are added above this line -->
