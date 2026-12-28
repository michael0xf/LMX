# TYPE-AS-VALUE-20261228 (finder, для fable_pc; только чтение; дословно, без пересказа)

Вопрос: решение по черновику последовательностей — `sequences_core.lmx:40` `@: out := (arrayType: [])` и `sequences.lmx:119` `FxSeqAllocate\make([]@, 0)` (ядро 230 обе формы не переводит). Ниже — что книги и договоры говорят о безымянном значении по типу, о типе как аргументе и о новом пустом массиве.

Сверка строк: `src/sequences_core.lmx:40` — `@: out := (arrayType: []), info := FxSeqInfo\get(out)` (в файле строка 40; в LMX_Receivers.lmx — строка 1735 с тем же текстом). `src/sequences.lmx:119` — в этом фрагменте строки 117–120 цикла `part :@ FxSeqRead\read(parts i)`; строка с `FxSeqAllocate\make([]@, 0)` в sequences.lmx по grep не подтвердилась — в LMX_Receivers.lmx есть `@: out := FxSeqAllocate\make(arrayType 0), outInfo := FxSeqInfo\get(out)` (строка 2481). Вопрос о форме `[]@` в этом месте — проверить вручную.

## 1. Безымянное значение по типу (группа типа с членом без имени)

- html/LMX_semantics.ru.md:655 — «Любая группа — массив LMX, именованный или безымянный; скобки обозначают её границу. При вычислении группировщик обрабатывает выражения, не переписывая исходный граф:»
- html/LMX_semantics.ru.md:1971 — «Именованные и безымянные группы — массивы LMX. В вычисляемом выражении имя объявленной структуры обозначает группу её содержимого. Если член группы сам является таким именем, раскрытие продолжается.»
- html/LMX_semantics.ru.md:2003 — «Объявление `held :@ (group)`, в том числе `held :@ ()`, создаёт указатель на написанную безымянную структуру. Чтобы затем перенаправить другой указатель на вновь построенную группу, можно сначала записать `replacement :@ (copy(@Source))`, а затем `p := replacement`.»
- html/LMX_semantics.ru.md:2695 (таблица): «Канонические указатели `@[]char` на строки имён. У безымянного поля указатель не инициали…» (обрезано, про имена полей).
- Фразы «безымянное значение типа», «typed value» в ru/en книгах по этим словам не найдено; в html/LMX_semantics.en.md строка 109 — «Runtime values are allocated … `type` holds a TypeRef to the complete type description and `value` holds the value bytes.»

## 2. Тип как аргумент (TypeRef, дескриптор типа, `T :lmx`, `T := type(x)`)

- html/LMX_semantics.ru.md:642 — «**Когда метод получает тип автоматически?** Пусть у него есть вход `T :lmx`. Если другой вход того же DATA использует `T` как тип, например `left :T`, `T: left right`, `items :[]T` или `p :@T`, метод получает дескриптор типа автоматически. Это действует и при обычном вызове.»
- Там же (продолжение, строки 643–644): «Тип `T` определяют только аргументы, переданные во входы этого типа. Вход со своим типом приводит аргумент к нему и в выводе `T` не участвует. Пропущенный аргумент сведений о типе не даёт. Если все входы типа `T` пропущены, тип указывают явно, например `T := type(x)`.»
- html/LMX_semantics.en.md:128 — «If a method expects a type description (TYPE), data (DATA) or a whole object (WHOLE), it reads the argument in that role. Only the occurrences it needs are evaluated.»
- html/LMX_semantics.en.md:140 — «In a `{type value}` record, **TypeRef** holds the address of the type description. For a user Structure the Structure itself serves as that description.»
- html/LMX_semantics.ru.md:109–111 — `{type value}`, TypeRef: «В записи `{type value}` поле **TypeRef** содержит адрес описания типа.» (строка 140 ru).
- Фраза «type as a value» / «тип как значение» дословно в en/ru книге не найдена; ближайшее — строки выше.

## 3. Новый пустой массив известного при исполнении типа

- docs/spec/patterns/LMX_Fn_Receivers/SEQUENCES_IMPLEMENTATION.md:207–212 — «`FxSeqAllocate\make(arrayType count)` resolves the complete linear TypeRef as a declaration head, constructs its empty value with `(arrayType: [])`, checks `maxLength`, and uses existing `sys.resize`. This existing helper is restricted to a linear requirement without a fixed length. A nonempty fixed requirement such as `[2][3]int` cannot first construct an empty value and resize it, nor can a completed generic `[]int` be secretly retagged. Such results must …»
- SEQUENCES_IMPLEMENTATION.md:254–256 — «Prefix types use the shared interner: `[]T`, `[N]T`, `@T`, and arbitrary finite depths are not privately implemented by collections. `[]: pending` remains any-array uninit, distinct from `[]@: pending` and from an initialized empty array.»
- KERNEL_REQUIREMENTS.md:448 — «own default; a missing required source is an error, not an empty Array value.»
- html/LMX_semantics.en.md:2005 — «An Array instance arises under the common place-filling rules. A supplied actual replaces its own default; an unused default is not evaluated. A computed type first recei…» (обрезано).
- Слов «allocate», «full-type construction», «construction boundary» в книгах (html) по поиску не найдено.

## Что не найдено

- Прямого абзаца в книгах о форме `(T: [])` (безымянная группа с типом и пустым содержимым) и о `[]@` как значении не найдено; в html/LMX_grammar.* по поиску «(\[\]» пусто.
- Раздел 6.2 — абзац «Когда метод получает тип автоматически?» — html/LMX_semantics.ru.md:642 (найден, см. п. 2).
