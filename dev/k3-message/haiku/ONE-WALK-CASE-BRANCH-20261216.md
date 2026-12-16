# F3' — запись `case_branch_structures` снята с Binding (приёмка одного прохода)

Решение Opus от 16 декабря 2026: Binding заменяется одним проходом (one walk). Ядро само не пишет `case:` (в `kernel-3/kernel` нет ни одного такого модификатора), поэтому ремонт Binding для этой записи не начат. Запись удалена из `kernel-3/tests/binding-reference.txt` и из зеркал; здесь она принимается проходом. Исполнитель: Sonnet.

## Правило

Источник: `docs/spec/LMX_semantics.en.md`, якорь `choose-type-branch`, строки 909–944, правило `types.choose` («`case` branches and implementation selection»), статус normative. Цитата:

> The `case` modifier applies only to its direct children: `double:` and `float:` here are ordinary branch Structures, not variable groups. Their nested `x :double` and `x :float` remain argument declarations.

Из правила: прямые дети `case:` — обычные ветви-Structure, их вложенные объявления остаются объявлениями аргументов. Правило называет `x :double` и `x :float`; три остальные ветви записи (`lmx:`, `type:`, `length:`) того же вида и читаются так же.

## Источник записи (365 байт)

```text
probe:
    case:
        double:
            x :double
            return: double
        float:
            x :float
            return: float
        lmx:
            y :int 2
            return: int
        type:
            z :int 3
            return: int
        length:
            w :int 4
            return: int
    return: int
    run:
        return: 0
```

## Ожидаемые строки (236 байт)

Ожидаемое по правилу: пять объявлений аргументов, по одному на ветвь, в порядке источника.

```text
declaration x :double -> variable input 0 0 0 0
declaration x :float -> variable input 0 0 1 0
declaration y :int 2 -> variable input 0 0 2 0
declaration z :int 3 -> variable input 0 0 3 0
declaration w :int 4 -> variable input 0 0 4 0
```

Числа после `input` — нумерация из F3 (порядковый номер среди аргументов `probe`). Правило их не задаёт; проход подтверждает их своим правилом счёта.

## Наблюдение на F3' (gate 16 декабря, 523b97670)

Binding: `diag outcome 0`, `diag refusal rule set 0`, `diag used 0`; строк не записано. Ожидалось пять строк выше. Расхождение зафиксировано, ремонт не начат.

## Что осталось в F3'

- Переименования `case:` → `checks:` в `tests/binding_name_fault.lm2` и `tests/lower_case.lm2` сохранены (решение Opus: они верны по правилу).
- Прочие правки Binding (квадратные шаги, написания TYPE, записи слов) не затронуты.
