# INTERPRETER-ON-PURPOSE-20261228 (finder, для fable_pc; только чтение; дословно)

## 1. Книги и договор

- docs/spec/CORE.md:339–351 (якорь `interpreter-thread`), дословно (первые 600 знаков):
  «**The interpreter is its own L3 Thread; the mode is chosen at `endturn`.** The choice to interpret or to run native code is made at `endturn`. The interpreter is itself a separate L3 Thread, even when it starts many independent copies of itself, one for each interpreted actor, so it cannot use the same graph at the same time as native code. The interpreter will still call native methods, all the more because it is native itself; that waits for the interpreter. The native part stays clean: it carries no API and no provision for the interpreter or for any future extension. The interpreter is at least one separate actor, perhaps several, and the compiled native part knows nothing of it. …»
- docs/DECISIONS.md:1137 (правило о нативных вызовах интерпретатора), дословно: «**Правило.** Интерпретатор вызывает нативные методы, а нативный код интерпретатор не вызывает: тот — отдельный актор, и скомпилированная часть о нём не знает.»
- docs/DECISIONS.md:(строка с «sys.compile» и «endturn»): «…я словами: нужны `sys.compile` и `endturn`, или Thread исполняется интерпретатором.» (найдена по поиску, номер строки не выписан).
- html/LMX_semantics.ru.md:3049 и en:3048 — «Результат — обычное значение: его сразу можно изучать, компоновать, изменять и интерпретировать.» (о результате преобразования, не о sys.interpreter).
- html/LMX_semantics.ru.md:4045 и en:4044 — договор SLJIT: «…interpreted tests, machine compilation and registration, then the boundary…» (en:4044, дословно: «A runtime backend such as SLJIT follows the corresponding contract—graph preparation, interpreted tests, machine compilation and registration, then the boundary—without requiring C text…»).
- В html книгах прямых абзацев с `sys.interpreter`, `sys.eval`, `sys.translate` рядом со словом «interpret» по поиску не найдено; таблица режимов (L2 interpreted, L2 native, gateway) в этих поисках не выделена.

## 2. Черновики (docs/runtime_server, KERNEL_REQUIREMENTS, lmx-dev/redesign/astra)

- docs/runtime_server/src/ports.lmx:41–48 (порты runtime): `prepareText`, `prepareGraph`, `execute` … `step`; подписи — `LmxServerStepAPI :: (@: scope execution; action :[]char; …)` (ports.lmx:28); слова «interpreter» в ports.lmx не встречаются.
- docs/runtime_server/src/core.lmx:78 — «step acts on the supplied execution, not on an implicit global debugger.»
- Поиск «interpreter / интерпретатор» рядом с «actor / Thread / clone / клон» в lmx-dev/redesign/astra и KERNEL_REQUIREMENTS.md — не сделан отдельно (в этом проходе не выполнено; см. предыдущие отчёты START-DRAFTS-20261228.md).

## 3. Ядро 230: `sys.interpreter(...)`

- В ядре `sys.interpreter` как имя операции по grep не найдено; `Names\arena_bytes_count\intern(state\arena "interpreter" 11U)` — `lmx-dev/kernel-3/kernel/interpreter.lm2:3871` (метод `state_failure_to_int`, группа `raised`), и `:12257` (метод `arena_group_method_arguments_result_rule_to_int`) — это имя для интерпретатора как внутреннее имя, не вход вызова.
- Программы, которые вызывают `sys.interpreter` явно — `lmx-dev/kernel-3/programs/debug_slice.lm2:71, 79, 87, 94`: `other\sys.interpreter(mode := "debug", action := "next")`, `… action := "write", stand := 1, call := 1, place := "rate", seen := old, value := new)`.
- Имена входов, видные в этих вызовах: `mode`, `action`, `stand`, `call`, `place`, `seen`, `value`. Допустимые значения `mode` (кроме "debug") и `action` (кроме "next", "write") в ядре по этим строкам не выписаны.
- Строки приёмки: `debug_slice`, `debug_live`, `debug_finished` (tools/lmx_dev/acceptance_cases.tsv; программы в lmx-dev/kernel-3/programs/). Точные строки и ожидания не выписывал.

## 4. Счёт строк приёмки (для fable_pc, по пункту 4)

- Строк с суффиксом `_letter` в имени: 73 (счёт по имени, см. POST-ASK-INTERP-20261228.tsv и сообщение fifth).
- Строк с текстом «by a letter» в колонке заметки: 66.
- Первые десять `_letter` имён (по порядку таблицы): deliver_letter, typed_head_letters, yield_letters_interpreted, root_letter_read, root_letter_write, group_letter, group_letter_word, field_no_value_int_letter, field_no_value_array_letter, field_no_value_after_letter.
- Первые десять строк «by a letter» в заметке: exchange, memory_returned, post_ends_turn, bool_result_interpreted, minus_of_minus_interpreted, array_group_inputs_interpreted, field_no_value_int_letter, field_no_value_array_letter, field_no_value_after_letter, field_no_value_absent_letter.

Не сделано: подробный поиск по lmx-dev/redesign/astra на слова «interpreter»/«клон» (п. 2); таблица режимов L2 interpreted / native / gateway в html не выделена (п. 1).
