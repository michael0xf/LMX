# PI03. Стабильная сортировка и unique

Любые элементы и явные callbacks: compare возвращает отрицательный/нулевой/положительный int, same — ноль или ненулевой int. sort стабилен, unique сохраняет первое вхождение. Пустой и единичный массив не вызывают callback; оба результата имеют новый внешний контейнер и сохраняют идентичность ссылочных элементов.

Это отдельное сравнение реализации. Клиенты Perl **не импортируют** этот модуль: они используют настоящий CORE/List::Util. LMX вызывает предлагаемое ядро.

## Граница реализации

Сравниваются собственные общие алгоритмы: итеративное слияние и последовательная проверка представителей. Штатные sort и List::Util::uniq используются только клиентами. Нет специализации элементов на int или ограничения числа аргументов функции данных.

## Размер

| Полный исходник | Непробельные символы | Все Unicode-символы | Непустые строки |
| --- | ---: | ---: | ---: |
| LMX | 1648 | 3185 | 84 |
| Perl | <span style="color:#176233"><u>1174</u></span> | 1745 | 55 |

## LMX

[Исходник](source/lmx/PI03.lmx). Корни извлекаются из канонических модулей; SHA-256 фиксируется в examples.json.

```lmx
FxSort:
    @: items compare
    return: @
    sort:
        throws: FxCallFailure FxKernelFailure FxTypeToken ReceiverIndex SequenceElement SequenceSize
        @: info := FxSeqInfo\get(items)
        int: count := length(items)
        @: current := FxSeqSlice\slice(items 0 count)
        if: count < 2
            return: current
        @: heldCompare := compare, scratch := FxSeqAllocate\make(info\lmx\arrayType count)
        int: width := 1
        while: width < count
            int: start := 0
            while: start < count
                int: middle := count
                if: width < count - start
                    middle := start + width
                int: end := count
                if: width < count - middle
                    end := middle + width
                int:
                    left := start
                    right := middle
                    at := start
                while: at < end
                    int: takeLeft := 0
                    if: right = end
                        takeLeft := 1
                    else:
                        if: left < middle
                            @:
                                a := FxSeqRead\read(current left)
                                b := FxSeqRead\read(current right)
                                answer := FxApply\apply(heldCompare, FxTwo\make(a b))
                            int: order := FxSeqInteger\read(answer)
                            takeLeft := order <= 0
                    ---
                    @: selected := 0
                    if: takeLeft != 0
                        selected := FxSeqRead\read(current left)
                        left += 1
                    else:
                        selected := FxSeqRead\read(current right)
                        right += 1
                    FxSeqStore\write(scratch at selected)
                    at += 1
                start := end
            @: previous := current
            current := scratch
            scratch := previous
            # Guard before doubling: count bounds the array length and bytes.
            if: width > count - width
                width := count
            else:
                width += width
        ---
        return: current

FxUnique:
    @: items same := 0
    return: @
    unique:
        throws: copy(@FxThrows\predicate) SequenceElement SequenceSize
        @: heldItems := items, info := FxSeqInfo\get(heldItems)
        int: count := length(heldItems)
        @: result := FxSeqAllocate\make(info\lmx\arrayType count), heldSame := 0
        if: count > 1
            heldSame := same
        int: used := 0, i := 0
        while: i < count
            @: item := FxSeqRead\read(heldItems i)
            int: duplicate := 0, j := 0
            while: j < used
                @: previous := FxSeqRead\read(result j)
                if: FxValueSame\test(previous item heldSame) != 0
                    duplicate := 1
                    break
                j += 1
            if: duplicate = 0
                FxSeqStore\write(result used item)
                used += 1
            i += 1
        sys\resize(result used)
        return: result
```

## Perl

[Исходник](source/perl/PI03.pm).

```perl
package PerlComparison::Ordering;
use strict;
use warnings;
sub arguments {
    my ($items, $operation) = @_;
    ref($items) eq 'ARRAY' or die "SequenceType\n";
    ref($operation) eq 'CODE' or die "CallableType\n";
}
sub integer {
    my ($value) = @_;
    defined($value) && !ref($value) && $value =~ /\A-?[0-9]+\z/
        or die "ComparisonType\n";
    return 0 + $value;
}
sub stable_sort {
    my ($items, $compare) = @_;
    arguments($items, $compare);
    my $current = [@$items];
    my $count = @$current;
    my $scratch = [];
    my $width = 1;
    while ($width < $count) {
        my $start = 0;
        while ($start < $count) {
            my $middle = $width < $count - $start ? $start + $width : $count;
            my $end = $width < $count - $middle ? $middle + $width : $count;
            my ($left, $right, $at) = ($start, $middle, $start);
            while ($at < $end) {
                my $take_left = $right == $end;
                if (!$take_left && $left < $middle) {
                    my $order = integer($compare->($current->[$left], $current->[$right]));
                    $take_left = $order <= 0;
                }
                $scratch->[$at++] = $take_left ? $current->[$left++] : $current->[$right++];
            }
            $start = $end;
        }
        ($current, $scratch) = ($scratch, $current);
        $width = $width > $count - $width ? $count : $width + $width;
    }
    return $current;
}
sub stable_unique {
    my ($items, $same) = @_;
    arguments($items, $same);
    my @out;
    ITEM: for my $item (@$items) {
        for my $previous (@out) {
            next ITEM if integer($same->($previous, $item)) != 0;
        }
        push @out, $item;
    }
    return \@out;
}
1;
```

## Проверка и ограничения

sort: O(n log n) сравнений, O(n) памяти. unique с произвольным same: O(n²) сравнений, O(n) памяти; это не универсальная хеш-таблица. Ошибка callback не меняет вход при соблюдении запрета менять source/ключи самим callback. List::Util::uniq имеет иной общий договор строкового равенства; P09 использует совпадающий целочисленный поддомен.

Запуск Perl: [отчёт](../validation/implementation_tests.json). LMX: **NOT_RUN**; проверка текста не подменяет запуск.

## Первичные источники

- <https://perldoc.perl.org/5.40.1/functions/sort>
- <https://perldoc.perl.org/5.40.1/sort>
- <https://perldoc.perl.org/5.40.1/List::Util#uniq>
