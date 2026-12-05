# Переход рукописных заголовков L1 на L2: что делать с записями до этапа ядра — вопрос автору

Дата: 2026-12-05. Задаёт исполнитель coder. Статус: **открыт**. Дизайн и полные факты —
[design/l1-to-l2](../../design/l1-to-l2/DESIGN-L1-TO-L2.md).

## Указание автора (5 декабря 2026, дословно)

«старайтесь не писать на lm1 -- надо сразу писать на lm2 либо сразу делать переход на lm2 (ты же говорил что полная
самосборка на lm2 есть)».

## Что найдено

Тела единиц самосборки — все L2. Живой рукописный L1 — 49 заголовков в базовой стадии отпечатка: 380 макросов C, 211
записей C, 44 типа-указателя на функцию, 2 перечисления, 694 прототипа; их читают источники L2 линии через `predef:`.
Пробы на frontend принятой сборки: макрос в L2 есть — `define: ИМЯ значение` попадает в порождённый заголовок и в C;
внешняя функция объявляется только заголовком L1; запись в модуле L2 отказывает: «a machine module declares a named
Structure: it has no graph to hold it».

## Три требования, которые для записей нельзя исполнить вместе

1. **Указание:** не писать на L1, перейти на L2 сейчас.
2. **Норма:** формы записи с раскладкой C в L2 нет: грамматика, §23 — «`c.` is not universal declarator, label, or
   C-tag syntax», «A method catalog does not add grammar»; ядро, [служебные структуры](../../docs/spec/kernel-implementation.en.md#no-service-structures), — «There is no service data outside Lmx data … Service tables and
   structures … are built on the same Lmx and are part of the graph». Запись `Имя:` с полями в L2 — Structure языка
   (ячейки в арене), не раскладка C; её смысл не может зависеть от того, машинный модуль или нет.
3. **Порядок плана (автор, 4 декабря):** сначала вся грамматика, затем снятие рабочего графа, затем арена
   `{тип значение}` (M15), затем ядро.

Записи C — состояние ядра вне Lmx. Перенести их на L2 «сейчас» можно либо новым правилом (против требования 2), либо
этапом ядра сейчас (против требования 3).

## Минимальный пример

`seed/linux/base/src/l2src/lmx_arena_blocks.h.lm1` (27 строк, 5 потребителей в линии):

```text
define: LMX_ARENA_BLOCKS_OK 0
define: LMX_ARENA_BLOCKS_INVALID 1

fnptr: LmxArenaBlockDisposer (@: void base; size_t: n) void

struct: LmxArenaBlock
    @: void base
    size_t: n
    unsigned: class
    LmxArenaBlockDisposer: dispose
    @: LmxArenaBlock next
end: LmxArenaBlock

prototype:
    fn: lmx_arena_blocks_push (@@: LmxArenaBlock head; @: LmxArenaBlock node) int
    fn: lmx_arena_blocks_remove (@@: LmxArenaBlock head; @: LmxArenaBlock node) int
    fn: lmx_arena_blocks_can_move (@@: LmxArenaBlock dst; @@: LmxArenaBlock src) int
    fn: lmx_arena_blocks_move_all (@@: LmxArenaBlock dst; @@: LmxArenaBlock src) int
    fn: lmx_arena_blocks_dispose_all (@@: LmxArenaBlock head) int
end: prototype
```

Две константы и пять прототипов переезжают в L2 сегодня (константы — строками `define:`, прототипы — порождёнными
заголовками единиц, где функции определены). Запись `LmxArenaBlock` и тип `LmxArenaBlockDisposer` — нет.

## Варианты

1. Записи уходят с этапом ядра (состояние ядра переезжает на Structures); до него заголовки записей заморожены, и
   правка поля в ядре ждёт этапа. Порядок плана не меняется.
2. Этап ядра поставить раньше остатка этапа грамматики.
3. Утвердить новую форму: та же запись Structure в машинном модуле означает запись с раскладкой C. Исполнитель её не
   предлагает: смысл записи зависит от места, служебные данные остаются вне Lmx.

## Что делается независимо от ответа

Новых авторских `.lm1` нет. Балласт снимается (девять нечитаемых заголовков, копии порождаемых заголовков, тела тестов
без бегуна). Константы (380 `define:`) переезжают в L2 первыми партиями. Прототипы — по мере того, как параметрам
перестают быть нужны записи.
