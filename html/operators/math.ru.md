# Математические операторы

Математические операторы — библиотеки Cephes, Embedded Artistry libc, SDL 3 и stb.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `math`.

Скалярные функции принимают числа; операции над последовательностями сводят несколько значений к результату. Матричные и поэлементные формы языка собраны в последнем разделе; отдельные матричные методы — в линейной алгебре.

[Базовые математические операторы](#base-operators).

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Cephes | [Справка](../../docs/core_catalog/bindings/base_cephes.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/math.lm2#L17) | Элементарные и специальные математические функции, вероятностные распределения. |
| stb | [Справка](../../docs/core_catalog/bindings/base_stb.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/math.lm2#L46853) | Загрузка и обработка изображений, шрифты, геометрия и вспомогательные контейнеры. |
| Embedded Artistry libc | [Справка](../../docs/core_catalog/bindings/bundles_extra_ea_libc.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/math.lm2#L1099) | Строки, память и переносимые операции стандартной библиотеки. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/math.lm2#L44675) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

<a id="adapter-examples"></a>
## Примеры адаптеров на LMX

- [Обёртка `sqrt`: проверка аргумента и обработка `NumericDomain`](../../docs/core_catalog/core/wrapper_examples.lm2#L6)

### Проверка аргумента в обёртке

Обёртка проверяет аргумент перед нативным вызовом. Описание `return` находится рядом с параметром `value`, а обработчик `NumericDomain` — у вызывающего метода. `SqrtExampleClient\run()` возвращает `3.0`.

```lmx
L2:
    include: "<math.h>"

mathExample:
    sqrtContext:
        double: value
        return: double
        sqrt:
            throws: NumericDomain
            if: value < 0
                throw: NumericDomain()
            L2:
                return: c.sqrt(value)
    ---
    @: sqrt @sqrtContext\sqrt

SqrtExampleClient:
    return: double
    run:
        return: mathExample\sqrt(9.0)
        catch:
            NumericDomain:
                return: -1.0
```

## Связанные группы

- [Фильтры](math-filter.ru.md) — `math\filter`.
- [Аппроксимация](math-fit.ru.md) — `math\fit`.
- [Численное интегрирование](math-integrate.ru.md) — `math\integrate`.
- [Линейная алгебра](math-linear.ru.md) — `math\linear`.
- [Дифференциальные уравнения](math-ode.ru.md) — `math\ode`.
- [Оптимизация](math-optimize.ru.md) — `math\optimize`.
- [Сплайны](math-spline.ru.md) — `math\spline`.
- [Преобразования сигналов](math-transform.ru.md) — `math\transform`.

## Стандартные методы

| Метод | Форма | Действие |
| --- | --- | --- |
| [`math\argMax`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx#L90) | `argMax(items)` | Вернуть индекс первого максимального значения, считая с нуля. |
| [`math\argMin`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx#L82) | `argMin(items)` | Вернуть индекс первого минимального значения, считая с нуля. |
| [`math\clamp`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx#L141) | `clamp(value, lower, upper)` | Ограничить значение включительным интервалом; обратные границы дают NumericDomain. |
| [`math\divMod`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx#L187) | `divMod(dividend, divisor)` | Вернуть точное целочисленное частное с округлением вниз и остаток со знаком делителя. |
| [`math\extrema`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx#L98) | `extrema(items)` | Вернуть пару исходных минимального и максимального значений. |
| [`math\gcd`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx#L159) | `gcd(first, second)` | Вычислить точный неотрицательный наибольший общий делитель; для двух нулей результат 0. |
| [`math\lcm`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx#L174) | `lcm(first, second)` | Вычислить точное неотрицательное наименьшее общее кратное; нулевой вход даёт 0. |
| [`math\max`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx#L124) | `max(first, second)` | Выбрать большее из двух значений; при равенстве сохранить первое. |
| [`math\maximum`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx#L74) | `maximum(items)` | Вернуть первое максимальное значение; пустой источник даёт SequenceSize. |
| [`math\min`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx#L117) | `min(first, second)` | Выбрать меньшее из двух значений; при равенстве сохранить первое. |
| [`math\minMax`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx#L131) | `minMax(first, second)` | Вернуть два исходных значения в неубывающем порядке. |
| [`math\minimum`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx#L66) | `minimum(items)` | Вернуть первое минимальное значение; пустой источник даёт SequenceSize. |
| [`math\product`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx#L38) | `product(items, initial)` | Перемножить числовые элементы с начальной записью `initial`. По умолчанию `initial` — `(1 record)`, указатель на `{int 1}`; см. [`call\record`](call.ru.md). |
| [`math\sign`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx#L150) | `sign(value)` | Вернуть int -1, 0 или 1 по знаку упорядоченного числового значения. |
| [`math\sum`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx#L30) | `sum(items, initial)` | Сложить числовые элементы с начальной записью `initial`. По умолчанию `initial` — `(0 record)`, указатель на `{int 0}`; см. [`call\record`](call.ru.md). |

[Полные контракты методов](../../docs/core_catalog/core/inventory.lmx)

## Содержание

- [Преобразование и форматирование](#purpose-conversion)
- [Сравнение и классификация чисел](#purpose-comparison)
- [Арифметика](#purpose-arithmetic)
- [Битовые операции и сдвиги](#purpose-bits)
- [Округление и точность](#purpose-rounding)
- [Тригонометрические функции](#purpose-trigonometry)
- [Степени, корни и специальные функции](#purpose-transcendental)
- [Комплексная арифметика](#purpose-complex)
- [Вычисление полиномов](#purpose-polynomials)
- [Случайные числа и распределения](#purpose-random)
- [Процедурный шум](#purpose-noise)
- [Контексты, память и диагностика](#purpose-context)

<a id="purpose-conversion"></a>
## Преобразование и форматирование

**Аргументы:** `v`, `x` — Порядок `v` и вещественный аргумент `x` функции Struve.

- [`math\struve`](../../docs/core_catalog/bindings/math.lm2#L400)

<a id="purpose-comparison"></a>
## Сравнение и классификация чисел

Сравнение выбирает порядок значений, а классификация определяет свойства числа: знак, конечность или специальное значение. Результат классификации используется как условие дальнейшего вычисления.

| Аргументы | Назначение и использование |
| --- | --- |
| `x` | Число для проверки конечности, NaN или знака. В `copysign` из `x` берётся модуль. |
| `y` | В `copysign` из `y` берётся знак результата. |

- [`math\copysign`](../../docs/core_catalog/bindings/math.lm2#L44813) — Перенести знак одного числа с плавающей точкой на другое.
- [`math\copysignf`](../../docs/core_catalog/bindings/math.lm2#L44874) — Перенести знак одного числа с плавающей точкой на другое.
- [`math\isinf`](../../docs/core_catalog/bindings/math.lm2#L44804)
- [`math\isinff`](../../docs/core_catalog/bindings/math.lm2#L44865)
- [`math\isnan`](../../docs/core_catalog/bindings/math.lm2#L44806)
- [`math\isnanf`](../../docs/core_catalog/bindings/math.lm2#L44867)
- [`math\isfinite`](../../docs/core_catalog/bindings/math.lm2#L506)
- [`math\cephes\isnan`](../../docs/core_catalog/bindings/math.lm2#L508)
- [`math\signbit`](../../docs/core_catalog/bindings/math.lm2#L510)

<a id="purpose-arithmetic"></a>
## Арифметика

| Аргументы | Назначение и использование |
| --- | --- |
| `x`, `value` | Число для абсолютного значения; в `fmod` — делимое, в `modf` — число, разделяемое на целую и дробную части. |
| `y` | Делитель в `fmod`. В `modf` — адрес для целой части; дробная часть возвращается значением. |
| `a`, `b` | Целочисленные делимое `a` и делитель `b`; формы `div` возвращают частное и остаток. |
| `aa`, `bb`, `xx`, `yy0` | `aa` и `bb` — положительные параметры beta-распределения; `xx` — точка [0, 1] для `incbet`, `yy0` — вероятность [0, 1] для обратной `incbi`. |

- [`math\abs`](../../docs/core_catalog/bindings/math.lm2#L44892) — Вычислить абсолютное значение `x`.
- [`math\fabs`](../../docs/core_catalog/bindings/math.lm2#L44782) — Вычислить абсолютное значение `x`.
- [`math\fabsf`](../../docs/core_catalog/bindings/math.lm2#L44843) — Вычислить абсолютное значение `x`.
- [`math\fmod`](../../docs/core_catalog/bindings/math.lm2#L44815)
- [`math\fmodf`](../../docs/core_catalog/bindings/math.lm2#L44876)
- [`math\modf`](../../docs/core_catalog/bindings/math.lm2#L44704) — Разделить `x` на целую и дробную части.
- [`math\modff`](../../docs/core_catalog/bindings/math.lm2#L44716) — Разделить `x` на целую и дробную части.
- [`math\cephes\fabs`](../../docs/core_catalog/bindings/math.lm2#L444)
- [`math\incbet`](../../docs/core_catalog/bindings/math.lm2#L305)
- [`math\incbi`](../../docs/core_catalog/bindings/math.lm2#L313)
- [`math\lmx_ea_abs`](../../docs/core_catalog/bindings/math.lm2#L1206)
- [`math\lmx_ea_div`](../../docs/core_catalog/bindings/math.lm2#L1106)
- [`math\lmx_ea_fabs`](../../docs/core_catalog/bindings/math.lm2#L1192)
- [`math\lmx_ea_fabsf`](../../docs/core_catalog/bindings/math.lm2#L1199)
- [`math\lmx_ea_imaxabs`](../../docs/core_catalog/bindings/math.lm2#L1182)
- [`math\lmx_ea_imaxdiv`](../../docs/core_catalog/bindings/math.lm2#L1172)
- [`math\lmx_ea_labs`](../../docs/core_catalog/bindings/math.lm2#L1160)
- [`math\lmx_ea_ldiv`](../../docs/core_catalog/bindings/math.lm2#L1145)
- [`math\lmx_ea_llabs`](../../docs/core_catalog/bindings/math.lm2#L1133)
- [`math\lmx_ea_lldiv`](../../docs/core_catalog/bindings/math.lm2#L1118)

<a id="example-capi_611d815c6d5a9e84"></a>
### Пример: `math\lmx_ea_abs`

Вычисление абсолютного значения -17.

```lmx
Examples:
    usage:
        int: value -17
        return: int
        run:
            return: math\lmx_ea_abs(value := value)
```

В CODE этот пример можно вызвать с конкретными аргументами:

```lmx
C99Help_bundles_extra_ea_libc\Examples\usage\run(-17)
```

Результаты по порядку: `17`.


В проверке примера ожидается: `17`.

[Пример на LMX](../../docs/core_catalog/bindings/bundles_extra_ea_libc.help.lmx#L41) · [Тест на LMX](../../docs/core_catalog/bindings/bundles_extra_ea_libc.help.lmx#L55)


<a id="purpose-bits"></a>
## Битовые операции и сдвиги

**Аргументы:** `value`, `x` — Целочисленное слово: функция подсчитывает биты либо находит ближайшую степень двойки.

- [`math\HasExactlyOneBitSet32`](../../docs/core_catalog/bindings/math.lm2#L44755) — Проверить, что в 32-битном беззнаковом значении установлен ровно один бит.
- [`math\MostSignificantBitIndex32`](../../docs/core_catalog/bindings/math.lm2#L44760) — Получить индекс старшего установленного бита 32-битного числа.
- [`math\lmx_ea_fls`](../../docs/core_catalog/bindings/math.lm2#L1208)
- [`math\lmx_ea_flsl`](../../docs/core_catalog/bindings/math.lm2#L1155)
- [`math\lmx_ea_flsll`](../../docs/core_catalog/bindings/math.lm2#L1128)

<a id="purpose-rounding"></a>
## Округление и точность

`floor`, `ceil`, округление к ближайшему и усечение выбирают разные целые значения. Для отрицательного аргумента направление округления особенно существенно.

| Аргументы | Назначение и использование |
| --- | --- |
| `x` | Округляемое число. |
| `n`, `pw2` | Целый показатель степени двойки в `ldexp`: результат равен `x × 2^n`. |

- [`math\ceil`](../../docs/core_catalog/bindings/math.lm2#L44776) — Округлить `x` вверх до целого.
- [`math\ceilf`](../../docs/core_catalog/bindings/math.lm2#L44837) — Округлить `x` вверх до целого.
- [`math\floor`](../../docs/core_catalog/bindings/math.lm2#L44784) — Округлить `x` вниз до целого.
- [`math\floorf`](../../docs/core_catalog/bindings/math.lm2#L44845) — Округлить `x` вниз до целого.
- [`math\lround`](../../docs/core_catalog/bindings/math.lm2#L44681) — Округлить `x` до ближайшего целого, представимого типом `long`.
- [`math\lroundf`](../../docs/core_catalog/bindings/math.lm2#L44692) — Округлить `x` до ближайшего целого, представимого типом `long`.
- [`math\round`](../../docs/core_catalog/bindings/math.lm2#L44790) — Округлить `x` до ближайшего целого.
- [`math\roundf`](../../docs/core_catalog/bindings/math.lm2#L44851) — Округлить `x` до ближайшего целого.
- [`math\scalbn`](../../docs/core_catalog/bindings/math.lm2#L44900) — Умножить `x` на целую степень двойки.
- [`math\scalbnf`](../../docs/core_catalog/bindings/math.lm2#L44908) — Умножить `x` на целую степень двойки.
- [`math\trunc`](../../docs/core_catalog/bindings/math.lm2#L44798) — Отбросить дробную часть `x`.
- [`math\truncf`](../../docs/core_catalog/bindings/math.lm2#L44859) — Отбросить дробную часть `x`.
- [`math\cephes\ceil`](../../docs/core_catalog/bindings/math.lm2#L420)
- [`math\cephes\floor`](../../docs/core_catalog/bindings/math.lm2#L446)
- [`math\frexp`](../../docs/core_catalog/bindings/math.lm2#L59)
- [`math\ldexp`](../../docs/core_catalog/bindings/math.lm2#L559)
- [`math\cephes\round`](../../docs/core_catalog/bindings/math.lm2#L482)

<a id="purpose-trigonometry"></a>
## Тригонометрические функции

| Аргументы | Назначение и использование |
| --- | --- |
| `x`, `xx` | Аргумент функции. `sin`/`cos`/`tan`/`cot` принимают радианы, формы `*dg` — градусы; обратные тригонометрические функции возвращают радианы. |
| `y` | В `atan2(y, x)` — координата y; в `hypot(x, y)` — длина второго катета. |
| `d`, `m`, `s` | Градусы, угловые минуты и секунды для перевода в радианы методом `radian`. |

- [`math\acos`](../../docs/core_catalog/bindings/math.lm2#L44770) — Вычислить арккосинус `x`.
- [`math\acosf`](../../docs/core_catalog/bindings/math.lm2#L44831) — Вычислить арккосинус `x`.
- [`math\asin`](../../docs/core_catalog/bindings/math.lm2#L44772) — Вычислить арксинус `x`.
- [`math\asinf`](../../docs/core_catalog/bindings/math.lm2#L44833) — Вычислить арксинус `x`.
- [`math\atan`](../../docs/core_catalog/bindings/math.lm2#L44774) — Вычислить арктангенс `x`.
- [`math\atan2`](../../docs/core_catalog/bindings/math.lm2#L44824) — Вычислить арктангенс `y / x`, выбрав квадрант по знакам `x` и `y`.
- [`math\atan2f`](../../docs/core_catalog/bindings/math.lm2#L44885) — Вычислить арктангенс `y / x`, выбрав квадрант по знакам `x` и `y`.
- [`math\atanf`](../../docs/core_catalog/bindings/math.lm2#L44835) — Вычислить арктангенс `x`.
- [`math\cos`](../../docs/core_catalog/bindings/math.lm2#L44778) — Вычислить косинус `x`.
- [`math\cosf`](../../docs/core_catalog/bindings/math.lm2#L44839) — Вычислить косинус `x`.
- [`math\sin`](../../docs/core_catalog/bindings/math.lm2#L44792) — Вычислить синус `x`.
- [`math\sinf`](../../docs/core_catalog/bindings/math.lm2#L44853) — Вычислить синус `x`.
- [`math\tan`](../../docs/core_catalog/bindings/math.lm2#L44796) — Вычислить тангенс `x`.
- [`math\tanf`](../../docs/core_catalog/bindings/math.lm2#L44857) — Вычислить тангенс `x`.
- [`math\cephes\acos`](../../docs/core_catalog/bindings/math.lm2#L408)
- [`math\acosh`](../../docs/core_catalog/bindings/math.lm2#L410)
- [`math\cephes\asin`](../../docs/core_catalog/bindings/math.lm2#L412)
- [`math\asinh`](../../docs/core_catalog/bindings/math.lm2#L516)
- [`math\cephes\atan`](../../docs/core_catalog/bindings/math.lm2#L414)
- [`math\cephes\atan2`](../../docs/core_catalog/bindings/math.lm2#L544)
- [`math\atanh`](../../docs/core_catalog/bindings/math.lm2#L416)
- [`math\cephes\cos`](../../docs/core_catalog/bindings/math.lm2#L422)
- [`math\cosdg`](../../docs/core_catalog/bindings/math.lm2#L424)
- [`math\cosh`](../../docs/core_catalog/bindings/math.lm2#L426)
- [`math\cosm1`](../../docs/core_catalog/bindings/math.lm2#L428)
- [`math\cot`](../../docs/core_catalog/bindings/math.lm2#L430)
- [`math\cotdg`](../../docs/core_catalog/bindings/math.lm2#L432)
- [`math\hypot`](../../docs/core_catalog/bindings/math.lm2#L523)
- [`math\radian`](../../docs/core_catalog/bindings/math.lm2#L378)
- [`math\cephes\sin`](../../docs/core_catalog/bindings/math.lm2#L484)
- [`math\sindg`](../../docs/core_catalog/bindings/math.lm2#L486)
- [`math\sinh`](../../docs/core_catalog/bindings/math.lm2#L488)
- [`math\cephes\tan`](../../docs/core_catalog/bindings/math.lm2#L492)
- [`math\tandg`](../../docs/core_catalog/bindings/math.lm2#L494)
- [`math\tanh`](../../docs/core_catalog/bindings/math.lm2#L496)

<a id="purpose-transcendental"></a>
## Степени, корни и специальные функции

| Аргументы | Назначение и использование |
| --- | --- |
| `x`, `y`, `a`, `b`, `c`, `n`, `nn`, `v` | Аргумент, степень, порядок или параметры функции: `pow(x, y)` вычисляет `x^y`; `n`/`nn`/`v` задают порядок Bessel, а `a`/`b`/`c` — параметры beta, gamma и гипергеометрических функций. |
| `ai`, `aip`, `bi`, `bip` | Четыре результата `airy`: Ai, её производная, Bi и её производная. |
| `y0` | Вероятность для обратной дополненной неполной gamma-функции `igami`. |
| `ret`, `err` | `ret` получает результат сложения или умножения с проверкой переполнения; `err` — оценку ошибки гипергеометрической функции. |
| `sign`, `type` | В `expx2` отрицательный `sign` выбирает `exp(−x²)`, иначе вычисляется `exp(x²)`. `type` выбирает поправку сходимости в `hyp2f0`. |

- [`math\exp`](../../docs/core_catalog/bindings/math.lm2#L44780) — Вычислить экспоненту `x`.
- [`math\expf`](../../docs/core_catalog/bindings/math.lm2#L44841) — Вычислить экспоненту `x`.
- [`math\log`](../../docs/core_catalog/bindings/math.lm2#L44786) — Вычислить натуральный логарифм `x`.
- [`math\log10`](../../docs/core_catalog/bindings/math.lm2#L44788) — Вычислить десятичный логарифм `x`.
- [`math\log10f`](../../docs/core_catalog/bindings/math.lm2#L44847) — Вычислить десятичный логарифм `x`.
- [`math\logf`](../../docs/core_catalog/bindings/math.lm2#L44849) — Вычислить натуральный логарифм `x`.
- [`math\pow`](../../docs/core_catalog/bindings/math.lm2#L44817) — Возвести `x` в степень `y`.
- [`math\powf`](../../docs/core_catalog/bindings/math.lm2#L44878) — Возвести `x` в степень `y`.
- [`math\size_add_check_overflow`](../../docs/core_catalog/bindings/math.lm2#L44729) — Сложить два целых числа с проверкой переполнения.
- [`math\size_add_check_overflow_builtin`](../../docs/core_catalog/bindings/math.lm2#L44734)
- [`math\size_mul_check_overflow`](../../docs/core_catalog/bindings/math.lm2#L44739) — Умножить два целых числа с проверкой переполнения.
- [`math\size_mul_check_overflow_builtin`](../../docs/core_catalog/bindings/math.lm2#L44744)
- [`math\sqrt`](../../docs/core_catalog/bindings/math.lm2#L44794) — Вычислить квадратный корень `x`.
- [`math\sqrtf`](../../docs/core_catalog/bindings/math.lm2#L44855) — Вычислить квадратный корень `x`.
- [`math\airy`](../../docs/core_catalog/bindings/math.lm2#L104)
- [`math\beta`](../../docs/core_catalog/bindings/math.lm2#L320)
- [`math\cbrt`](../../docs/core_catalog/bindings/math.lm2#L418)
- [`math\erf`](../../docs/core_catalog/bindings/math.lm2#L434)
- [`math\erfc`](../../docs/core_catalog/bindings/math.lm2#L288)
- [`math\cephes\exp`](../../docs/core_catalog/bindings/math.lm2#L436)
- [`math\exp10`](../../docs/core_catalog/bindings/math.lm2#L438)
- [`math\exp2`](../../docs/core_catalog/bindings/math.lm2#L440)
- [`math\expm1`](../../docs/core_catalog/bindings/math.lm2#L442)
- [`math\expx2`](../../docs/core_catalog/bindings/math.lm2#L566)
- [`math\gamma`](../../docs/core_catalog/bindings/math.lm2#L448)
- [`math\hyp2f0`](../../docs/core_catalog/bindings/math.lm2#L47)
- [`math\hyp2f1`](../../docs/core_catalog/bindings/math.lm2#L331)
- [`math\hyperg`](../../docs/core_catalog/bindings/math.lm2#L345)
- [`math\i0`](../../docs/core_catalog/bindings/math.lm2#L450)
- [`math\i0e`](../../docs/core_catalog/bindings/math.lm2#L452)
- [`math\i1`](../../docs/core_catalog/bindings/math.lm2#L454)
- [`math\i1e`](../../docs/core_catalog/bindings/math.lm2#L456)
- [`math\igam`](../../docs/core_catalog/bindings/math.lm2#L352)
- [`math\igamc`](../../docs/core_catalog/bindings/math.lm2#L354)
- [`math\igami`](../../docs/core_catalog/bindings/math.lm2#L297)
- [`math\iv`](../../docs/core_catalog/bindings/math.lm2#L398)
- [`math\j0`](../../docs/core_catalog/bindings/math.lm2#L458)
- [`math\j1`](../../docs/core_catalog/bindings/math.lm2#L460)
- [`math\jn`](../../docs/core_catalog/bindings/math.lm2#L625)
- [`math\jv`](../../docs/core_catalog/bindings/math.lm2#L385)
- [`math\k0`](../../docs/core_catalog/bindings/math.lm2#L462)
- [`math\k0e`](../../docs/core_catalog/bindings/math.lm2#L464)
- [`math\k1`](../../docs/core_catalog/bindings/math.lm2#L466)
- [`math\k1e`](../../docs/core_catalog/bindings/math.lm2#L468)
- [`math\kn`](../../docs/core_catalog/bindings/math.lm2#L611)
- [`math\lbeta`](../../docs/core_catalog/bindings/math.lm2#L322)
- [`math\lgam`](../../docs/core_catalog/bindings/math.lm2#L470)
- [`math\cephes\log`](../../docs/core_catalog/bindings/math.lm2#L472)
- [`math\cephes\log10`](../../docs/core_catalog/bindings/math.lm2#L474)
- [`math\log1p`](../../docs/core_catalog/bindings/math.lm2#L476)
- [`math\log2`](../../docs/core_catalog/bindings/math.lm2#L478)
- [`math\onef2`](../../docs/core_catalog/bindings/math.lm2#L27)
- [`math\cephes\pow`](../../docs/core_catalog/bindings/math.lm2#L525)
- [`math\powi`](../../docs/core_catalog/bindings/math.lm2#L552)
- [`math\psi`](../../docs/core_catalog/bindings/math.lm2#L480)
- [`math\cephes\sqrt`](../../docs/core_catalog/bindings/math.lm2#L490)
- [`math\threef0`](../../docs/core_catalog/bindings/math.lm2#L32)
- [`math\y0`](../../docs/core_catalog/bindings/math.lm2#L498)
- [`math\y1`](../../docs/core_catalog/bindings/math.lm2#L500)
- [`math\yn`](../../docs/core_catalog/bindings/math.lm2#L627)
- [`math\yv`](../../docs/core_catalog/bindings/math.lm2#L402)

<a id="example-capi_7cd9ed001749fd0e"></a>
### Пример: `math\sqrt`

Вычисление квадратного корня из 81 без инициализации экрана или аудиоустройства.

```lmx
Examples:
    usage:
        double: x 81.0
        return: double
        run:
            return: math\sqrt(x := x)
```

В CODE этот пример можно вызвать с конкретными аргументами:

```lmx
C99Help_platform_extra_sdl3\Examples\usage\run(81.0)
```

Результаты по порядку: `9.0`.


Условия примера:

- Вспомогательная функция `SDL_sqrt` не требует `SDL_Init`; нативная библиотека должна быть подключена для выбранного платформенного профиля.

В проверке примера ожидается: `9.0`.

[Пример на LMX](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx#L46) · [Тест на LMX](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx#L60)


<a id="example-capi_24f08cafb8396540"></a>
### Пример: `math\erf`

Вычисление нечётной функции ошибок в нуле.

```lmx
Examples:
    usage:
        double: x 0.0
        return: double
        run:
            return: math\erf(x := x)
```

В CODE этот пример можно вызвать с конкретными аргументами:

```lmx
C99Help_base_cephes\Examples\usage\run(0.0)
```

Результаты по порядку: `0.0`.


В проверке примера ожидается: `0.0`.

[Пример на LMX](../../docs/core_catalog/bindings/base_cephes.help.lmx#L41) · [Тест на LMX](../../docs/core_catalog/bindings/base_cephes.help.lmx#L55)


<a id="purpose-complex"></a>
## Комплексная арифметика

Комплексные операции обрабатывают действительную и мнимую части вместе. Модуль возвращает вещественную величину; арифметические операции сохраняют комплексный результат.

| Аргументы | Назначение и использование |
| --- | --- |
| `z`, `a`, `b` | Комплексные числа с действительной и мнимой частями. В `cmov(a, b)` копирование идёт из `a` в `b`; `cneg(a)` меняет `a` на месте. |
| `w`, `c` | Место для комплексного результата. Для `csub`/`cdiv` порядок в Cephes — `b−a` и `b/a`. |

- [`math\cabs`](../../docs/core_catalog/bindings/math.lm2#L192)
- [`math\cacos`](../../docs/core_catalog/bindings/math.lm2#L203)
- [`math\cacosh`](../../docs/core_catalog/bindings/math.lm2#L208)
- [`math\cadd`](../../docs/core_catalog/bindings/math.lm2#L155)
- [`math\casin`](../../docs/core_catalog/bindings/math.lm2#L213)
- [`math\casinh`](../../docs/core_catalog/bindings/math.lm2#L218)
- [`math\catan`](../../docs/core_catalog/bindings/math.lm2#L223)
- [`math\catanh`](../../docs/core_catalog/bindings/math.lm2#L228)
- [`math\ccos`](../../docs/core_catalog/bindings/math.lm2#L233)
- [`math\ccosh`](../../docs/core_catalog/bindings/math.lm2#L238)
- [`math\ccot`](../../docs/core_catalog/bindings/math.lm2#L243)
- [`math\cdiv`](../../docs/core_catalog/bindings/math.lm2#L160)
- [`math\cexp`](../../docs/core_catalog/bindings/math.lm2#L248)
- [`math\clog`](../../docs/core_catalog/bindings/math.lm2#L253)
- [`math\cmov`](../../docs/core_catalog/bindings/math.lm2#L143)
- [`math\cmul`](../../docs/core_catalog/bindings/math.lm2#L165)
- [`math\cneg`](../../docs/core_catalog/bindings/math.lm2#L127)
- [`math\cpow`](../../docs/core_catalog/bindings/math.lm2#L182)
- [`math\csin`](../../docs/core_catalog/bindings/math.lm2#L258)
- [`math\csinh`](../../docs/core_catalog/bindings/math.lm2#L263)
- [`math\csqrt`](../../docs/core_catalog/bindings/math.lm2#L268)
- [`math\csub`](../../docs/core_catalog/bindings/math.lm2#L170)
- [`math\ctan`](../../docs/core_catalog/bindings/math.lm2#L273)
- [`math\ctanh`](../../docs/core_catalog/bindings/math.lm2#L278)

<a id="purpose-polynomials"></a>
## Вычисление полиномов

Передайте коэффициенты в порядке, который принимает выбранный вычислитель. Вычисление значения полинома и поиск его корней — отдельные задачи.

| Аргументы | Назначение и использование |
| --- | --- |
| `x` | Точка вычисления полинома или ряда. |
| `coef`, `N` | Коэффициенты Horner по убыванию степени и степень N: `polevl` читает N+1 коэффициент; `p1evl` подразумевает старший коэффициент 1. |
| `array`, `n` | Коэффициенты ряда Chebyshev и их число. |

- [`math\chbevl`](../../docs/core_catalog/bindings/math.lm2#L72)
- [`math\p1evl`](../../docs/core_catalog/bindings/math.lm2#L84)
- [`math\polevl`](../../docs/core_catalog/bindings/math.lm2#L89)

<a id="purpose-random"></a>
## Случайные числа и распределения

| Аргументы | Назначение и использование |
| --- | --- |
| `k`, `n`, `p` | Число событий/испытаний и вероятность для биномиального или отрицательного биномиального распределения. |
| `x`, `y`, `y0` | Точка вычисления функции распределения либо вероятность для обратной функции. |
| `a`, `b`, `ia`, `ib`, `df`, `m` | Параметры формы, степени свободы или среднее соответствующего распределения. |

- [`math\bdtr`](../../docs/core_catalog/bindings/math.lm2#L654)
- [`math\bdtrc`](../../docs/core_catalog/bindings/math.lm2#L656)
- [`math\bdtri`](../../docs/core_catalog/bindings/math.lm2#L670)
- [`math\btdtr`](../../docs/core_catalog/bindings/math.lm2#L339)
- [`math\chdtr`](../../docs/core_catalog/bindings/math.lm2#L361)
- [`math\chdtrc`](../../docs/core_catalog/bindings/math.lm2#L363)
- [`math\chdtri`](../../docs/core_catalog/bindings/math.lm2#L370)
- [`math\drand`](../../docs/core_catalog/bindings/math.lm2#L132)
- [`math\fdtr`](../../docs/core_catalog/bindings/math.lm2#L636)
- [`math\fdtrc`](../../docs/core_catalog/bindings/math.lm2#L638)
- [`math\fdtri`](../../docs/core_catalog/bindings/math.lm2#L646)
- [`math\gdtr`](../../docs/core_catalog/bindings/math.lm2#L341)
- [`math\gdtrc`](../../docs/core_catalog/bindings/math.lm2#L343)
- [`math\kolmogi`](../../docs/core_catalog/bindings/math.lm2#L391)
- [`math\kolmogorov`](../../docs/core_catalog/bindings/math.lm2#L531)
- [`math\nbdtr`](../../docs/core_catalog/bindings/math.lm2#L658)
- [`math\nbdtrc`](../../docs/core_catalog/bindings/math.lm2#L660)
- [`math\nbdtri`](../../docs/core_catalog/bindings/math.lm2#L662)
- [`math\ndtr`](../../docs/core_catalog/bindings/math.lm2#L290)
- [`math\ndtri`](../../docs/core_catalog/bindings/math.lm2#L537)
- [`math\pdtr`](../../docs/core_catalog/bindings/math.lm2#L574)
- [`math\pdtrc`](../../docs/core_catalog/bindings/math.lm2#L576)
- [`math\pdtri`](../../docs/core_catalog/bindings/math.lm2#L597)
- [`math\smirnov`](../../docs/core_catalog/bindings/math.lm2#L604)
- [`math\smirnovi`](../../docs/core_catalog/bindings/math.lm2#L618)
- [`math\stdtr`](../../docs/core_catalog/bindings/math.lm2#L590)
- [`math\stdtri`](../../docs/core_catalog/bindings/math.lm2#L583)

<a id="purpose-noise"></a>
## Процедурный шум

| Аргументы | Назначение и использование |
| --- | --- |
| `x`, `y`, `z` | Координаты точки трёхмерного шума. |
| `x_wrap`, `y_wrap`, `z_wrap` | Период повторения по осям; 0 выбирает стандартный период. |
| `lacunarity`, `gain`, `octaves`, `offset`, `seed` | Изменение частоты и амплитуды между октавами, число октав, смещение ridge и seed. |
| `dx`, `dy`, `dz` | Места для производных шума по координатам. |

- [`math\stb_perlin_fbm_noise3`](../../docs/core_catalog/bindings/math.lm2#L46881)
- [`math\stb_perlin_noise3`](../../docs/core_catalog/bindings/math.lm2#L46902)
- [`math\stb_perlin_noise3_derivatives`](../../docs/core_catalog/bindings/math.lm2#L46939)
- [`math\stb_perlin_noise3_seed`](../../docs/core_catalog/bindings/math.lm2#L46919)
- [`math\stb_perlin_noise3_wrap_nonpow2`](../../docs/core_catalog/bindings/math.lm2#L46956)
- [`math\stb_perlin_ridge_noise3`](../../docs/core_catalog/bindings/math.lm2#L46865)
- [`math\stb_perlin_turbulence_noise3`](../../docs/core_catalog/bindings/math.lm2#L46886)

<a id="purpose-context"></a>
## Контексты, память и диагностика

**Аргументы:** `name`, `code` — Имя математической функции и код ошибки для обработчика диагностики Cephes.

- [`math\mtherr`](../../docs/core_catalog/bindings/math.lm2#L116)

<a id="base-operators"></a>
## Базовые математические операторы

<a id="base-arithmetic"></a>
### Выражения и числовые операции

Бинарный оператор получает один левый и один правый операнд. Каждый из них может быть целой группой или массивом. Для аналогов C действуют те же относительные приоритеты и ассоциативность; дополнительные и пользовательские операции расширяют эту таблицу.

| Запись | Действие |
| --- | --- |
| `a + b`, `a - b` | Сложение и вычитание. |
| `+a`, `-a` | Унарный плюс и смена знака. |
| `a * b`, `a / b` | Умножение и деление по числовому контракту операндов. |
| `a % b` | Остаток от деления. |
| `a ** b` | Степень; цепочка группируется справа: `2 ** 3 ** 2` равно 512. |
| `a = b`, `a != b` | Равенство и неравенство. |
| `a < b`, `a <= b`, `a > b`, `a >= b` | Сравнение порядка. |
| `a & b`, `a \| b`, `a ^ b` | Побитовые AND, OR и XOR. |
| `~a` | Побитовая инверсия. |
| `a << n`, `a >> n` | Сдвиги битов. |
| `!a` | Логическое отрицание. |
| `a && b` | Логическое AND; правая часть нужна при истинной левой. |
| `a \|\| b` | Логическое OR; правая часть нужна при ложной левой. |
| `linear(expression)` | Вычислить операции слева направо на текущем уровне группировки. |

Степень связывается сильнее унарного знака слева и допускает его справа: `-2 ** 2` означает `-(2 ** 2)`, а `2 ** -2` — `2 ** (-2)`. Обычные операции над Array применяются поэлементно.

```lmx
int: normal 2 + 3 * 4
int: sequential linear(2 + 3 * 4)
```

Здесь `normal = 14`, `sequential = 20`. Вложенные группы в обоих случаях сохраняют собственные границы.

[Expression и приоритеты](../LMX_semantics.ru.md#assignment-inside-expression) · [Контракты форм операций](../../docs/spec/OPERATION_FORMS.md)

<a id="base-updates"></a>
### Операции с присваиванием

| Запись | Действие |
| --- | --- |
| `+=`, `-=`, `*=`, `/=`, `%=`, `**=` | Выполнить соответствующую числовую операцию и записать результат в левое место. |
| `<<=`, `>>=`, `&=`, `^=`, `\|=` | Выполнить сдвиг или побитовую операцию с записью в левое место. |
| `++place`, `--place` | Изменить место на единицу и вернуть новое значение. |
| `place++`, `place--` | Изменить место на единицу и вернуть прежнее значение. |

Составное присваивание и инкремент выбирают место один раз.

<a id="base-array-operations"></a>
### Массивные и матричные формы

| Запись | Действие |
| --- | --- |
| `A [+] B`, `A [-] B` | Сложение и вычитание целых матриц. |
| `[-] A` | Смена знака матрицы. |
| `A [*] B` | Векторное, матричное или batch-произведение. |
| `A [\] B` | Решить `A X = B` относительно X. |
| `A [/] B` | Решить `X B = A` относительно X. |
| `A [**] p` | Целая степень квадратной матрицы. |
| `A [=] B`, `A [!=] B` | Сравнить матрицы целиком и вернуть одно логическое значение. |
| `A [* ()] B` | Внешнее произведение: список связанных осей явно пуст. |
| `A [* i:j] B` | Связать оси i и j и суммировать по общей координате. |
| `A [op i=j] B` | Сохранить общую координату связанных осей в результате. |
| `A [op i*j] B` | Соединить две независимые координаты в одну ось. |
| `[+ axis:] A`, `[* axis:] A` | Сумма или произведение вдоль выбранной оси. |
| `[+ :] A` | Сумма по всем осям. |
| `[+ i:j] A`, `[* i:j] A` | Сумма или произведение по диагонали выбранных осей. |
| `[* i=j] A` | Выбрать диагональ без reduction. |
| `[* -> axes] A` | Переставить оси. |
| `A .(d)op B` | Передать операции параметр `depth`. |
| `fuse(expression)` | Выполнить выражение по выбранному поддерживаемому плану объединённого вычисления. |

Здесь `op` обозначает выбранный метод, а `axes` — список номеров осей. Для стандартного Map положительная глубина d проходит d внешних осей; явный 0 задаёт максимальную глубину. Отсутствие модификатора сохраняет поведение операции по умолчанию: `A * B` умножает элементы, `A [*] B` — матрицы.

Индексы осей начинаются с нуля. У `[\]` квадратной невырожденной должна быть A, у `[/]` — B. Методы факторизации, обратной матрицы и матричных функций входят в группу [`math\linear`](math-linear.ru.md).

[Массивные операции](../LMX_semantics.ru.md#array-operations) · [Полные матричные контракты](../../docs/spec/TENSOR_EXPRESSIONS.md#matrix-contracts) · [Depth](../../docs/spec/OPERATOR_DEPTH.ru.md)

[Все группы операторов](../operators.ru.md)
