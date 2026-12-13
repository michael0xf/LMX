# P10. Частотная таблица с порядком первых вхождений

## Что делает программа

Для списка целых кодов вернуть пары [код,число вхождений], расположенные по первому появлению кода, а не по произвольному порядку хеша.

Задача в обоих вариантах одна. Процедурная запись показывает управление и изменение данных, функциональная использует общие операции ядра.

Общий identity сохраняет готовую запись ключа. map переводит готовые FxGroup в наблюдаемые пары; ручной второй обход и resize не повторяются. FxGroup принимается напрямую по действующему typed-value договору.

## Входные данные и результат

```json
{
  "arguments": [
    [
      2,
      1,
      2,
      3,
      1,
      2
    ]
  ],
  "result": [
    [
      2,
      3
    ],
    [
      1,
      2
    ],
    [
      3,
      1
    ]
  ]
}
```

## Размер примеров

| Полный исходник | Непробельные символы | Все Unicode-символы | Непустые строки |
| --- | ---: | ---: | ---: |
| LMX процедурный | 300 | 526 | 18 |
| LMX функциональный | 192 | 262 | 11 |
| Perl | <span style="color:#176233"><u>166</u></span> | 237 | 11 |

Обе LMX-формы опубликованы и считаются независимо. Все определения, обработчики и ссылки на throws входят в полный размер. Выбор единственного LMX-варианта по длине не выполняется.

## LMX — процедурный

```lmx
Example:
    []int: items
    return: @
    run:
        throws: copy(@FxSeqPush\append\throws) copy(@record\throws)
        []@: out := []
        int: i := 0
        while: i < length(items)
            int: j := 0
            while: j < length(out) && \out[j]\[0] != items[i]
                j += 1
            if: j = length(out)
                FxSeqPush\append(out, ((items[i]; 0) record))
            @: row := out[j]
            int: count := \row[1]
            row[1] := ((count + 1) record)
            i += 1
        return: out
```

[Полный исходник](source/lmx/procedural/P10.lm3). 300 непробельных символов; 18 непустых строк. Все объявления и Throws включены.

## LMX — функциональный

```lmx
Frequency:
    @FxGroup: group
    return: @
    row:
        return: (\group\key; length(group\[]int\items))

Example:
    []int: items
    return: @
    run:
        throws: copy(@map\throws) copy(@groupBy\throws)
        return: map(groupBy(items), @Frequency\row)
```

[Полный исходник](source/lmx/P10.lm3). 192 непробельных символов; 11 непустых строк. Все объявления и Throws включены.

## Perl

[Полный исходник](source/perl/P10.pl).

```perl
use strict;
use warnings;
sub example {
    my ($items) = @_;
    my (%count, @order);
    for (@$items) {
        push @order, $_ unless exists $count{$_};
        ++$count{$_};
    }
    return [map { [0 + $_, $count{$_}] } @order];
}
```

## Общие библиотечные реализации

- groupBy: [PI04](library_comparisons/PI04_comparision.md)
- map: [PI01](library_comparisons/PI01_comparision.md)

Тела библиотечного ядра сохранены в одном общем источнике и не размножаются для двух стилей. Иностранный клиент использует свои настоящие средства; соседние comparison-реализации он не импортирует.

## Первичные источники

- <https://perldoc.perl.org/5.40.1/perldsc#HASHES-OF-ARRAYS>
- <https://perldoc.perl.org/5.40.1/functions/exists>

## Входные данные

Каждый случай проверяет полный результат и отсутствие изменения входов. prime_empty_pattern дополнительно создаёт ранее успешное regex-состояние Perl.

| Случай | Аргументы | Результат | Дополнительное условие |
| --- | --- | --- | --- |
| 1 | `[[2,1,2,3,1,2]]` | `[[2,3],[1,2],[3,1]]` | — |
| 2 | `[[]]` | `[]` | — |
| 3 | `[[0,0]]` | `[[0,2]]` | — |
