# KERNEL-GRAPH-READERS-20261228 (finder; страница к TSV того же имени; только чтение)

Кто во время работы читает граф ядра (cells ниже `arena\kernel_end` / `arena\system_end`, `kernel_names`, `kernel_spellings`, `kernel_table`). Полная таблица — KERNEL-GRAPH-READERS-20261228.tsv (столбец need: TEXT, NAME, SIGNATURE, ENTRY, BOUNDARY, IDENTITY).

## Главное
- Граф ядра читают три места, которые нужны во время работы: загрузка ядра (stub.lm2:275–307), привязка нативных строк по путям (stub.lm2:469–475; native_rows.lm2:123–166) и отбор своих методов программы (interpreter.lm2:2604–2624).
- Большинство остальных мест читают только границу (`kernel_end`, `system_end`) как число ячеек, без текста и без имени.
- Записи границ: tool.lm2:1597–1602, interpreter.lm2:12162–12163, unit.lm2:573–583.
- Трассировка по одному месту: stub.lm2:295 — NativeRows по путям, нужны NAME и ENTRY (машинный код строки); TEXT здесь не нужен, но текст ядра читается при загрузке (stub.lm2:275–288).

## Не проверено
- Что именно запрашивает `Interpreter\state_name_to_ref_lmx\found` (interpreter.lm2 выше 2604) — не читал.
- graph_tool.lm2 — читает корни и копирует граф; включает ли копия ячейки ядра, не проверено.
- tests/, programs/ и lmx-dev/libraries — только по grep имён; построчно не разбирал. mac-finder не вызывался: у меня нет его адреса в этой сессии.
- Acceptance `packages: test`: в tools/lmx_dev/acceptance_cases.tsv 0 строк с этим текстом в колонке заметки; где packages задаются, не проследил.
- docs/com.mtk.map и docs/runtime_server — первый grep ограничен head -60; не перепроверял.
