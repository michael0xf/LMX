# Имена групп ядра, употреблённые голым именем (230)

TSV с каждой строкой: dev/k3-work/mac-finder/KERNEL-NAMES-USED.tsv (15044 совпадения).
Скрипт: /private/tmp/claude-501/s/794817755843/scratchpad/kernel_names.py (вход: все источники; выход — TSV и JSON).

## Что проверено запуском скрипта, а что нет
- **Проверено скриптом по всем файлам:** список групп ядра (из lmx-dev/kernel-3/kernel/*.lm2); поиск `Имя\` и `Имя(` в каждом источнике; признак «имя не объявлено в программе» (нет строки `Имя:` в файле); признак «программа содержит import/include» (строка `import:` или `include:`); признак «текст в кавычках» (нечётное число `"` перед совпадением).
- **Только на глаз (не скриптом):** какой именно путь интерпретатора или переводчика берёт имя; что значит `packages:` в пятой колонке (его в 14452 строках не сверял); что тексты в кавычках читает интерпретатор (только 72 из 147 с контекстом `sys.`/`interp`).
- **Допущение:** группы ядра = CamelCase-имена с отступом 4 под общей обёрткой `immutable:` (104 модуля, имена с отступом 4: 100). Строчные имена (`get`, `prototype`, `os`, `immutable`) не учитывались, так как путаются с полями. Группы без отступа в модулях — `immutable` (обёртка) и служебные типы (ArrayAxis, ArrayRank, …, ToolBuild), их в список не включал.

## Группы ядра (100)
AddressTable, Admission, Arena, Arrays, Builder, CDoor, CDoorRecords, Callback, Calls, Catalogue, Checkpoint, Child, Clock, Collection, CommonTable, Control, ConversionIndex, ConversionTable, Deliver, Document, Door, Exchange, ExecutionRoots, Executor, ExecutorMail, Fold, Graph, GraphPut, GraphTool, GraphTransfer, GraphWalk, Interpreter, InterpreterDebug, InterpreterNumbers, InterpreterPost, L1CName, L1EmitDecl, L1EmitExpr, L1EmitFn, L1EmitHeader, L1EmitStmt, L1Graph, L1Headers, L1Path, L1Platform, L1Receivers, L1State, L1Text, L1Unit, Literal, LowerOut, Manager, Memory, Message, Modifiers, Names, NativeRows, NativeThunks, Numbers, Operand, Operations, Orphan, Ownership, ParserService, Platform, Post, Printer, ProcessDeadline, Reader, Recipe, Records, Reparent, Retention, RunningLane, RunningWork, RuntimeRecords, Scan, Schedule, Service, Settle, Splice, SquareParts, Static, Stub, Tables, Target, Text, Thread, ThreadMail, Tool, Translator, Turn, Types, Unit, UnitCheck, UnitDeclarations, UnitText, Walk, WalkText, Writer

## Сводка
| вид источника | совпадений | из них в коде | в кавычках |
|---|---|---|---|
| acceptance (tests/ и programs/) | 14452 | 14305 | 147 |
| lmx-dev/libraries | 489 | 485 | 4 |
| docs/com.mtk.map/lmx_commander/native | 103 | 103 | 0 |
| html (примеры в ```lmx) | 0 | 0 | 0 |
| docs/spec/patterns/LMX_Fn_Receivers/src | 0 | 0 | 0 |

Всего: 15044 совпадения; число уникальных программ acceptance без import/include: 4.

## Программы без import/include, с голым именем ядра (9 совпадений, 4 программы)
| программа | строки | имена | строка приёмки и ожидание |
|---|---|---|---|
| lmx-dev/kernel-3/tests/p6_address_dump.lm2 | 20, 24, 25, 27, 29 | Memory, Platform | p6_address_dump ожид. 0 (печатает дерево адресов) |
| lmx-dev/kernel-3/programs/bare_call.lm2 | 5 | Platform | bare_call: refused:11 «the name is not declared Platform in BareCall\run» |
| lmx-dev/kernel-3/programs/bare_path.lm2 | 5 | Exchange | bare_path: refused:11 «the name is not declared Exchange in BarePath\run» |
| lmx-dev/kernel-3/programs/bare_thread_path.lm2 | 6 | Thread | bare_thread_path ожид. 0 («a constant of the kernel's Thread is read by the backslash path») |

Замечание: p6_address_dump и bare_thread_path ожидают 0 при голом употреблении имени ядра, а bare_call и bare_path ожидают отказ. Это противоречит правилу «программа не видит групп ядра голым именем», если оно вводится как общее. Решение — за автором.

## Тексты в кавычках в приёмке (147 совпадений)
Памятки: Memory 62, Thread 36, Platform 9, Writer 9, Unit 6, Clock 5. Это строки, которые переводчик или интерпретатор разбирают как текст программы (например, interpreter_inputs.lm2:38–44 `InterpreterInputs\text_expected\gives("main: …")`). Какие из них интерпретатор исполняет, не проверял.

## Libraries и commander
- lmx-dev/libraries: 489 (485 в коде, 4 в кавычках). Программы библиотек используют ядро без import, но библиотеки в приёмке не запускались отдельно — не проверял.
- docs/com.mtk.map/lmx_commander/native: 103 в коде. Файлы в каталоге проверены скриптом; смысл — на глаз не смотрел.

## Что не проверено
- Не запускал интерпретатор или переводчик ни на одной из программ, чтобы сравнить, что каждый видит. Вопрос «кто видит» решается запуском, этот файл говорит только о тексте.
- Групповые имена из `packages:` (колонка 5 приёмки) учтены как есть, без проверки пакетов.
