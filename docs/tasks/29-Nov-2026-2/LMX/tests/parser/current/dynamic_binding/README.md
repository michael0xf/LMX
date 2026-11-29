# Точные входы из документации: dynamic и явные actuals

Десять `.lmx` файлов — побайтовые копии семи canonical dynamic-примеров,
`array_expressions/fused_update.lm3` и
`assignment_forms/012_fused_assignment.lm3`, а также исправленного
`array_expressions/matrix_bridge_models.lm3`. Соответствие путей и SHA-256
зафиксировано в [pending.json](pending.json).

Статус production P0 и runtime: **NOT_RUN**. В текущем снимке нет production
Graph/P0 executable и `selfbuild/src`, поэтому для новых байтов не созданы
вымышленные `.tree` или `.out`. Эти десять файлов пока **не зарегистрированы**
в `current/expectations.json`; его прежние 697 entries и их голдены сохранены.
Список pending не подаётся существующему runner вместо его штатной схемы.

Для включения в текущий `parser-suite` сначала снять фактические деревья
существующим production graph tool, проверить полное содержание и диапазоны
и только затем добавить обычные `stdout_exact`/`stdout_file` expectations.
Использовать те же `parser-bounds` и parts, если нужно проверить потоковую
подачу. Не подменять точную проверку дерева одной проверкой exit=0.

P0 отвечает за общий граф; position/formal/own/external и политика записи
проверяются последующими стадиями. Например, `006` и write-вызов `007` должны
быть синтаксически допустимы, а их ожидаемые отказы относятся к достигнутому
семантическому требованию. Не считать произвольное падение P0 их успешной
приёмкой.

18 семантических наблюдений и проверки signature/reflection/partial указаны в
[L2 pending expectations](../../../l2/dynamic_binding/expectations.pending.json).
Отдельного парсера, типов-заглушек, нового вызывающего протокола и runtime
receipt из статической синхронизации здесь нет.
