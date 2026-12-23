# Устаревшие места после отмены неявного динамического связывания (haiku, 23 декабря 2026)

Правило (запись автора 23 декабря, `LMX_blog/2026-12-23-context-on-both-sides-allows-the-write.md`): неявное динамическое связывание отменено; модификатор назывался `private`, затем `dynamic`, теперь `context`. Запись разрешена, когда `context` стоит у обоих объявлений.

Ничего не удалено и не правлено: список ждёт решения Опуса.

## 1. LMX_blog: целые записи или разделы

- 2026-11-29-lexical-name-visibility.md:28–46. Раздел «Вычисляемый тип `dynamic: x`» (цитаты :32 и :46, ссылка :34). Весь раздел построен на `dynamic: x` без типа. Вариант: удалить раздел или переписать под `context: type(sample): x` (CORE.md:544).

## 2. LMX_blog: отдельные фразы (остальной текст записи верен)

- 2026-11-23.md:163: «динамическое связывание и явные аргументы действуют по существующим контрактам». Одна фраза.
- 2026-12-01-lmx-revision.md:30: «Ее нельзя спутать с переменной без типа "dynamic: x"» (внутри цитаты автора). Одна фраза.
- 2026-12-02-structures-are-data.md:34 (цитата) и :38: `dynamic: x` как пример, который построитель принимает. Вывод о данных верен; устарело имя.
- 2026-12-06-no-locks-in-arenas.md:101: список «`private`, … `dynamic` — модификаторы». Оба сняты. Одна строка.
- q/coder-self-answers-20261204.md:51, :64, :68: `dynamic` и `private` названы действующими модификаторами. :61 — первое чтение, которое сама запись поправила в :68. Остальное в разделе К3 (`L1`, `L3`, `Name :: DATA`) правила не касается.

## 3. LMX_blog: ложные совпадения (не устарели)

2026-12-20 («без слова `new`»); 2026-12-10 («неявным уровнем»); 2026-11-27 («неявной основой» и якорь `#dynamic-postfix`); 2026-12-01-type-prefix-forms (якорь); q/…20261212 (якоря и «связывание» имён); q/…20261205 (`marks_code_dynamic_read`, имя кода); 2026-12-05 («лексическое связывание»: лексическое не отменено).

## 4. docs/spec: предлагаемая фраза (место введения `context`)

docs/spec/CORE.md, §3.4 «Receiving `context` and visibility», после абзаца со строки 542:

EN: "`context` replaced the former implicit dynamic binding and the earlier modifier names `private:` and `dynamic:`; a write to a caller's place requires `context` on both sides."

RU (для LMX_semantics.ru.md там, где такой раздел есть): «`context` заменил прежнее неявное динамическое связывание и прежние имена модификатора `private:` и `dynamic:`; запись в место вызывающего требует `context` на обеих сторонах.»

## 5. docs/spec: устаревшие фразы

- TENSOR_EXPRESSIONS.md:1851: «использует обычное динамическое связывание LMX».
- patterns/COMPARISON_RULES.md:92: «динамическое связывание являются законными средствами LMX».
- GENERIC_OPERATIONS.md:19: «динамическое связывание … сохраняются».
- MONADIC_OPERATIONS.md:34: «Исходный граф, динамическое связывание, copy/merge …» среди достаточных механизмов.
- REVISION_2026-11-24.md:37: «`::`, `const` и `dynamic` сохраняют свои декларационные действия» (датированная ревизия; `dynamic` снят).
- patterns/LMX_Fn_Receivers/ADAPTER_IMPLEMENTATION.md:214: «dynamic binding» сохраняется.
- patterns/LMX_Fn_Receivers/TENSOR_OPERATIONS_IMPLEMENTATION.md:27: «use existing parent and dynamic binding».
- patterns/02_architecture_and_boundaries/013_pipe_and_filter_comparision.en.md:39: «unknown free names retain ordinary dynamic binding».

## 6. docs/spec: проверить (термин может относиться к `context`)

- OPERATION_FORMS.md:257: заголовок «6.3. Контекст и динамическое связывание»; :335.
- patterns/LMX_regression_examples.to_fable.en.md:279 («dynamic lookup may read …») и :875 («even if dynamic binding …»).
- patterns/LMX_examples_and_analogies.ru.md:2652: «динамическое связывание через свою декларацию `context`». По правилу верно, если речь о `context`.
- LMX_dynamic_binding_revision_2026-11-29.md: содержание верно (`dynamic: x` снято; `context: x` без типа недопустим). Устарели имя файла и папка `examples/dynamic_binding/`. Переименование решает автор.

## 7. Исторические и верные (не трогать)

- Исторические, датированные: RESTORATION_2026-11-23.md:3, :40 («историческая стадия»); patterns/LMX_Fn_Receivers/CORE_STANDARD_REVIEW_20261123.md:3, :65.
- Верные: CORE.md:544; TYPE_DECLARATION_FORMS.md:47; implementation-notes.ru.md:44–46; kernel-implementation.ru.md:692; L1_spec_ru.md:205; L2_spec_ru.md:527; examples/dynamic_binding/README.md (текст про `context`); LMX_semantics.en.md:2277; L1 и L2: «The former `private` receiver is removed».

## 8. html/: только наблюдение, авторские тексты не правлю

- html/LMX_semantics.en.md:3562: «The dynamic binding therefore selects the caller's existing `x`»; ru :3563. Пример описывает неявное динамическое связывание как действующее.
- html/LMX_semantics.en.md:3644: «no available lexical or permitted dynamic source» (и ru-версия): термин «permitted dynamic source».
- html/examples.en.md:42 и examples.ru.md:44: заголовок «Lexical and dynamic binding».
- html/LMX_semantics.en.md:2755: «dynamic sources»; html/LMX_semantics_guide.en.md:816: «When no dynamic source is selected».
