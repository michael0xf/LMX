# 9 декабря: у `c.sizeof` нет особой роли; у `call(code := @C)` нет особого поведения

Автор о строке нормы «Literal `c.sizeof` has the role of a C operator, not a C-function call» (дословно):

> этого я никогда вообще не вводил, это вас периодически глючит им из-за особой роли его в СИ. c.* это дверь в Си, мы
> их используем в ядре только как ядро lmx оберток (sizeof в том числе(

Об `call(code := @C)` «executes C itself, without looking for a child named code» (дословно):

> это не удалены нюансы старого правила о том что единственная структура раскрывается при передаче, сейчас никакого
> особого поведения нет,удаляй

Убрано: семантика (html), страница операторов, L2 (en/ru), грамматика (источник, раздел 22; запись приписывала правило
«уточнению автора от 2026-10-22» — впервые оно появилось в коммите `3332d0ab8` под общим именем репозитория),
kernel-implementation, implementation-notes, TYPE_REFERENCES, OPERATION_FORMS; фраза об `call` — из L1, L2,
kernel-implementation и инструкции по коду. Ветку `c.sizeof` в затравке убирает Haiku.

## Присваивание не привязано к месту слева

Автор о правиле «An assignment binds to the destination immediately to its left» (дословно): «я такого правила не вводил. Почеу только для ":=" ??????? Удаляй эот бред»

Присваивание группируется по приоритетам и своему шаблону left/right, как любая операция. Убрано: семантика 6.1.2 и 6.1.3 (html и источник), справочники, EXPRESSION_ALGORITHM, EXPRESSION_GROUPING; записка P4 — у Sonnet; проверочные случаи `docs/spec/validation/expression_grouping_cases_20261124.json` и их проверяющий инструмент — у Haiku.
