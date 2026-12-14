# P05. Короткое замыкание any и all

## Общий наблюдаемый договор

Вернуть два булевых int: существует ли отрицательный элемент; все ли элементы меньше 10. На пустом списке результат [0,1].

Обе формы сохраняют один наблюдаемый договор; процедурная запись показывает управление и изменение данных, функциональная использует общие операции ядра.

Одно тело Below принимает threshold явным аргументом; partial фиксирует 0 для any и 10 для all. Обе операции сохраняют короткое замыкание. Контекст помощника передаётся явно через обычные аргументы и partial; у callback остаётся требуемое число незахваченных аргументов. Динамическая передача одноимённых полей не требуется.

## Вход и ожидаемое наблюдение

```json
{
  "arguments": [
    [
      -1,
      20
    ]
  ],
  "result": [
    1,
    0
  ]
}
```

## Размер полных клиентов

| Полный исходник | Непробельные символы | Все Unicode-символы | Непустые строки |
| --- | ---: | ---: | ---: |
| LMX процедурный | 192 | 444 | 20 |
| LMX функциональный | 265 | 353 | 12 |
| Perl | <span style="color:#176233"><u>123</u></span> | 166 | 7 |

Обе LMX-формы опубликованы и считаются независимо. Все определения, обработчики и ссылки на throws входят в полный размер. Выбор единственного LMX-варианта по длине не выполняется.

## LMX — процедурный

```lmx
Example:
    items :[]int
    return: @
    run:
        int:
            negative := 0
            below := 1
            i := 0
        while: i < length(items)
            if: items[i] < 0
                negative := 1
                break
            i += 1
        i := 0
        while: i < length(items)
            if: items[i] >= 10
                below := 0
                break
            i += 1
        return: (negative; below)
```

[Полный исходник](source/lmx/procedural/P05.lm3). 192 непробельных символов; 20 непустых строк. Все объявления и Throws включены.

## LMX — функциональный

```lmx
Below:
    int: threshold value
    return: int
    test:
        return: value < threshold

Example:
    items :[]int
    return: @
    run:
        throws: copy(@(partial\throws)) copy(@(any\throws)) copy(@(all\throws))
        negative :int any(items, partial(@(Below\test), (0)))
        return: (negative; all(items, partial(@(Below\test), (10))))
```

[Полный исходник](source/lmx/P05.lm3). 265 непробельных символов; 12 непустых строк. Все объявления и Throws включены.

## Perl

[Полный исходник](source/perl/P05.pl).

```perl
use strict;
use warnings;
use List::Util qw(any all);
sub example {
    my ($items) = @_;
    return [0 + (any { $_ < 0 } @$items), 0 + (all { $_ < 10 } @$items)];
}
```

## Общие библиотечные реализации

- any: [PI01](library_comparisons/PI01_comparision.md)
- all: [PI01](library_comparisons/PI01_comparision.md)
- partial: [полное тело ядра](../../patterns/LMX_Fn_Receivers/src/generic_functions.lmx); [общие зависимости](library_comparisons/shared_dependencies.lmx).

Тела библиотечного ядра сохранены в одном общем источнике и не размножаются для двух стилей. Иностранный клиент использует свои настоящие средства; соседние comparison-реализации он не импортирует.

## Проверка

Perl-клиенты проверяет [действительный harness](validation/client_tests.json). LMX: **NOT_RUN**; обе формы проверяются как исходники, без заявления runtime-приёмки.

## Первичные источники

- <https://perldoc.perl.org/5.40.1/List::Util#any>
- <https://perldoc.perl.org/5.40.1/List::Util#all>

## Все проверочные входы

Каждый случай проверяет полный результат и отсутствие изменения входов. prime_empty_pattern дополнительно создаёт ранее успешное regex-состояние Perl.

| Случай | Аргументы | Результат | Дополнительное условие |
| --- | --- | --- | --- |
| 1 | `[[-1,20]]` | `[1,0]` | — |
| 2 | `[[0,3]]` | `[0,1]` | — |
| 3 | `[[]]` | `[0,1]` | — |
