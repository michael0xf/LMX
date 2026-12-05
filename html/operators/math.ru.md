# Математические операторы

Математические операторы — библиотеки Cephes, Embedded Artistry libc, SDL 3 и stb.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `math`.

Скалярные функции принимают числа; операции над последовательностями сводят несколько значений к результату. Матричные и поэлементные формы языка собраны в последнем разделе; отдельные матричные методы — в линейной алгебре.

[Базовые математические операторы](#base-operators).

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Cephes | [Справка](../../docs/core_catalog/bindings/base_cephes.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_cephes.lm3) | Элементарные и специальные математические функции, вероятностные распределения. |
| stb | [Справка](../../docs/core_catalog/bindings/base_stb.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_stb.lm3) | Загрузка и обработка изображений, шрифты, геометрия и вспомогательные контейнеры. |
| Embedded Artistry libc | [Справка](../../docs/core_catalog/bindings/bundles_extra_ea_libc.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3) | Строки, память и переносимые операции стандартной библиотеки. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

<a id="adapter-examples"></a>
## Примеры адаптеров на LMX

- [Обёртка `sqrt`: проверка аргумента и обработка `NumericDomain`](../../docs/core_catalog/core/wrapper_examples.lm3#L7)

### Проверка аргумента в обёртке

Обёртка проверяет аргумент перед нативным вызовом. Описание `return` находится рядом с параметром `value`, а обработчик `NumericDomain` — у вызывающего метода. `SqrtExampleClient\run()` возвращает `3.0`.

```lmx
L2:
    include: "<math.h>"

mathExample:
    sqrtContext:
        double: value
        required: value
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

- [`math\lmx_cephes_struve`](../../docs/core_catalog/bindings/base_cephes.lm3#L1120)

<a id="purpose-comparison"></a>
## Сравнение и классификация чисел

Сравнение выбирает порядок значений, а классификация определяет свойства числа: знак, конечность или специальное значение. Результат классификации используется как условие дальнейшего вычисления.

| Аргументы | Назначение и использование |
| --- | --- |
| `x` | Число для проверки конечности, NaN или знака. В `copysign` из `x` берётся модуль. |
| `y` | В `copysign` из `y` берётся знак результата. |

- [`math\SDL_copysign`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41984) — Перенести знак одного числа с плавающей точкой на другое.
- [`math\SDL_copysignf`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41993) — Перенести знак одного числа с плавающей точкой на другое.
- [`math\SDL_isinf`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42144)
- [`math\SDL_isinff`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42152)
- [`math\SDL_isnan`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42168)
- [`math\SDL_isnanf`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42176)
- [`math\lmx_cephes_isfinite`](../../docs/core_catalog/bindings/base_cephes.lm3#L753)
- [`math\lmx_cephes_isnan`](../../docs/core_catalog/bindings/base_cephes.lm3#L761)
- [`math\lmx_cephes_signbit`](../../docs/core_catalog/bindings/base_cephes.lm3#L1044)

<a id="purpose-arithmetic"></a>
## Арифметика

| Аргументы | Назначение и использование |
| --- | --- |
| `x`, `value` | Число для абсолютного значения; в `fmod` — делимое, в `modf` — число, разделяемое на целую и дробную части. |
| `y` | Делитель в `fmod`. В `modf` — адрес для целой части; дробная часть возвращается значением. |
| `a`, `b` | Целочисленные делимое `a` и делитель `b`; формы `div` возвращают частное и остаток. |
| `aa`, `bb`, `xx`, `yy0` | `aa` и `bb` — положительные параметры beta-распределения; `xx` — точка [0, 1] для `incbet`, `yy0` — вероятность [0, 1] для обратной `incbi`. |

- [`math\SDL_abs`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41894) — Вычислить абсолютное значение `x`.
- [`math\SDL_fabs`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42034) — Вычислить абсолютное значение `x`.
- [`math\SDL_fabsf`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42042) — Вычислить абсолютное значение `x`.
- [`math\SDL_fmod`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42066)
- [`math\SDL_fmodf`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42075)
- [`math\SDL_modf`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L57915) — Разделить `x` на целую и дробную части.
- [`math\SDL_modff`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L57928) — Разделить `x` на целую и дробную части.
- [`math\lmx_cephes_fabs`](../../docs/core_catalog/bindings/base_cephes.lm3#L570)
- [`math\lmx_cephes_incbet`](../../docs/core_catalog/bindings/base_cephes.lm3#L733)
- [`math\lmx_cephes_incbi`](../../docs/core_catalog/bindings/base_cephes.lm3#L743)
- [`math\lmx_ea_abs`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L532)
- [`math\lmx_ea_div`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L736)
- [`math\lmx_ea_fabs`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L540)
- [`math\lmx_ea_fabsf`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L548)
- [`math\lmx_ea_imaxabs`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L804)
- [`math\lmx_ea_imaxdiv`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L816)
- [`math\lmx_ea_labs`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L973)
- [`math\lmx_ea_ldiv`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L985)
- [`math\lmx_ea_llabs`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L998)
- [`math\lmx_ea_lldiv`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L1010)

<a id="example-capi_611d815c6d5a9e84"></a>
### Пример: `math\lmx_ea_abs`

Вычисление абсолютного значения -17.

```lmx
Examples:
    usage:
        int: value -17
        return: int
        run:
            return: C99Direct_capi_611d815c6d5a9e84\invoke(value := value)
```

В CODE этот пример можно вызвать с конкретными аргументами:

```lmx
C99Help_bundles_extra_ea_libc\Examples\usage\run(-17)
```

Результаты по порядку: `17`.


В проверке примера ожидается: `17`.

[Пример на LMX](../../docs/core_catalog/bindings/bundles_extra_ea_libc.help.lmx#L39) · [Тест на LMX](../../docs/core_catalog/bindings/bundles_extra_ea_libc.help.lmx#L53)


<a id="purpose-bits"></a>
## Битовые операции и сдвиги

**Аргументы:** `value`, `x` — Целочисленное слово: функция подсчитывает биты либо находит ближайшую степень двойки.

- [`math\SDL_HasExactlyOneBitSet32`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50916) — Проверить, что в 32-битном беззнаковом значении установлен ровно один бит.
- [`math\SDL_MostSignificantBitIndex32`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52039) — Получить индекс старшего установленного бита 32-битного числа.
- [`math\lmx_ea_fls`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L556)
- [`math\lmx_ea_flsl`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L749)
- [`math\lmx_ea_flsll`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L761)

<a id="purpose-rounding"></a>
## Округление и точность

`floor`, `ceil`, округление к ближайшему и усечение выбирают разные целые значения. Для отрицательного аргумента направление округления особенно существенно.

| Аргументы | Назначение и использование |
| --- | --- |
| `x` | Округляемое число. |
| `n`, `pw2` | Целый показатель степени двойки в `ldexp`: результат равен `x × 2^n`. |

- [`math\SDL_ceil`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41968) — Округлить `x` вверх до целого.
- [`math\SDL_ceilf`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41976) — Округлить `x` вверх до целого.
- [`math\SDL_floor`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42050) — Округлить `x` вниз до целого.
- [`math\SDL_floorf`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42058) — Округлить `x` вниз до целого.
- [`math\SDL_lround`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L57782) — Округлить `x` до ближайшего целого, представимого типом `long`.
- [`math\SDL_lroundf`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L57794) — Округлить `x` до ближайшего целого, представимого типом `long`.
- [`math\SDL_round`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42280) — Округлить `x` до ближайшего целого.
- [`math\SDL_roundf`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42288) — Округлить `x` до ближайшего целого.
- [`math\SDL_scalbn`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42296) — Умножить `x` на целую степень двойки.
- [`math\SDL_scalbnf`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42305) — Умножить `x` на целую степень двойки.
- [`math\SDL_trunc`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42378) — Отбросить дробную часть `x`.
- [`math\SDL_truncf`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42386) — Отбросить дробную часть `x`.
- [`math\lmx_cephes_ceil`](../../docs/core_catalog/bindings/base_cephes.lm3#L430)
- [`math\lmx_cephes_floor`](../../docs/core_catalog/bindings/base_cephes.lm3#L608)
- [`math\lmx_cephes_frexp`](../../docs/core_catalog/bindings/base_cephes.lm3#L1546)
- [`math\lmx_cephes_ldexp`](../../docs/core_catalog/bindings/base_cephes.lm3#L878)
- [`math\lmx_cephes_round`](../../docs/core_catalog/bindings/base_cephes.lm3#L1036)

<a id="purpose-trigonometry"></a>
## Тригонометрические функции

| Аргументы | Назначение и использование |
| --- | --- |
| `x`, `xx` | Аргумент функции. `sin`/`cos`/`tan`/`cot` принимают радианы, формы `*dg` — градусы; обратные тригонометрические функции возвращают радианы. |
| `y` | В `atan2(y, x)` — координата y; в `hypot(x, y)` — длина второго катета. |
| `d`, `m`, `s` | Градусы, угловые минуты и секунды для перевода в радианы методом `radian`. |

- [`math\SDL_acos`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41902) — Вычислить арккосинус `x`.
- [`math\SDL_acosf`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41910) — Вычислить арккосинус `x`.
- [`math\SDL_asin`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41918) — Вычислить арксинус `x`.
- [`math\SDL_asinf`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41926) — Вычислить арксинус `x`.
- [`math\SDL_atan`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41934) — Вычислить арктангенс `x`.
- [`math\SDL_atan2`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41942) — Вычислить арктангенс `y / x`, выбрав квадрант по знакам `x` и `y`.
- [`math\SDL_atan2f`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41951) — Вычислить арктангенс `y / x`, выбрав квадрант по знакам `x` и `y`.
- [`math\SDL_atanf`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41960) — Вычислить арктангенс `x`.
- [`math\SDL_cos`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42002) — Вычислить косинус `x`.
- [`math\SDL_cosf`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42010) — Вычислить косинус `x`.
- [`math\SDL_sin`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42314) — Вычислить синус `x`.
- [`math\SDL_sinf`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42322) — Вычислить синус `x`.
- [`math\SDL_tan`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42346) — Вычислить тангенс `x`.
- [`math\SDL_tanf`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42354) — Вычислить тангенс `x`.
- [`math\lmx_cephes_acos`](../../docs/core_catalog/bindings/base_cephes.lm3#L316)
- [`math\lmx_cephes_acosh`](../../docs/core_catalog/bindings/base_cephes.lm3#L324)
- [`math\lmx_cephes_asin`](../../docs/core_catalog/bindings/base_cephes.lm3#L332)
- [`math\lmx_cephes_asinh`](../../docs/core_catalog/bindings/base_cephes.lm3#L340)
- [`math\lmx_cephes_atan`](../../docs/core_catalog/bindings/base_cephes.lm3#L348)
- [`math\lmx_cephes_atan2`](../../docs/core_catalog/bindings/base_cephes.lm3#L356)
- [`math\lmx_cephes_atanh`](../../docs/core_catalog/bindings/base_cephes.lm3#L365)
- [`math\lmx_cephes_cos`](../../docs/core_catalog/bindings/base_cephes.lm3#L465)
- [`math\lmx_cephes_cosdg`](../../docs/core_catalog/bindings/base_cephes.lm3#L473)
- [`math\lmx_cephes_cosh`](../../docs/core_catalog/bindings/base_cephes.lm3#L481)
- [`math\lmx_cephes_cosm1`](../../docs/core_catalog/bindings/base_cephes.lm3#L489)
- [`math\lmx_cephes_cot`](../../docs/core_catalog/bindings/base_cephes.lm3#L497)
- [`math\lmx_cephes_cotdg`](../../docs/core_catalog/bindings/base_cephes.lm3#L505)
- [`math\lmx_cephes_hypot`](../../docs/core_catalog/bindings/base_cephes.lm3#L665)
- [`math\lmx_cephes_radian`](../../docs/core_catalog/bindings/base_cephes.lm3#L1026)
- [`math\lmx_cephes_sin`](../../docs/core_catalog/bindings/base_cephes.lm3#L1052)
- [`math\lmx_cephes_sindg`](../../docs/core_catalog/bindings/base_cephes.lm3#L1060)
- [`math\lmx_cephes_sinh`](../../docs/core_catalog/bindings/base_cephes.lm3#L1068)
- [`math\lmx_cephes_tan`](../../docs/core_catalog/bindings/base_cephes.lm3#L1129)
- [`math\lmx_cephes_tandg`](../../docs/core_catalog/bindings/base_cephes.lm3#L1137)
- [`math\lmx_cephes_tanh`](../../docs/core_catalog/bindings/base_cephes.lm3#L1145)

<a id="purpose-transcendental"></a>
## Степени, корни и специальные функции

| Аргументы | Назначение и использование |
| --- | --- |
| `x`, `y`, `a`, `b`, `c`, `n`, `nn`, `v` | Аргумент, степень, порядок или параметры функции: `pow(x, y)` вычисляет `x^y`; `n`/`nn`/`v` задают порядок Bessel, а `a`/`b`/`c` — параметры beta, gamma и гипергеометрических функций. |
| `ai`, `aip`, `bi`, `bip` | Четыре результата `airy`: Ai, её производная, Bi и её производная. |
| `y0` | Вероятность для обратной дополненной неполной gamma-функции `igami`. |
| `ret`, `err` | `ret` получает результат сложения или умножения с проверкой переполнения; `err` — оценку ошибки гипергеометрической функции. |
| `sign`, `type` | В `expx2` отрицательный `sign` выбирает `exp(−x²)`, иначе вычисляется `exp(x²)`. `type` выбирает поправку сходимости в `hyp2f0`. |

- [`math\SDL_exp`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42018) — Вычислить экспоненту `x`.
- [`math\SDL_expf`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42026) — Вычислить экспоненту `x`.
- [`math\SDL_log`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42224) — Вычислить натуральный логарифм `x`.
- [`math\SDL_log10`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42232) — Вычислить десятичный логарифм `x`.
- [`math\SDL_log10f`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42240) — Вычислить десятичный логарифм `x`.
- [`math\SDL_logf`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42248) — Вычислить натуральный логарифм `x`.
- [`math\SDL_pow`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42256) — Возвести `x` в степень `y`.
- [`math\SDL_powf`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42265) — Возвести `x` в степень `y`.
- [`math\SDL_size_add_check_overflow`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58073) — Сложить два целых числа с проверкой переполнения.
- [`math\SDL_size_add_check_overflow_builtin`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58087)
- [`math\SDL_size_mul_check_overflow`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58101) — Умножить два целых числа с проверкой переполнения.
- [`math\SDL_size_mul_check_overflow_builtin`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58115)
- [`math\SDL_sqrt`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42330) — Вычислить квадратный корень `x`.
- [`math\SDL_sqrtf`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42338) — Вычислить квадратный корень `x`.
- [`math\lmx_cephes_airy`](../../docs/core_catalog/bindings/base_cephes.lm3#L1189)
- [`math\lmx_cephes_beta`](../../docs/core_catalog/bindings/base_cephes.lm3#L403)
- [`math\lmx_cephes_cbrt`](../../docs/core_catalog/bindings/base_cephes.lm3#L422)
- [`math\lmx_cephes_erf`](../../docs/core_catalog/bindings/base_cephes.lm3#L513)
- [`math\lmx_cephes_erfc`](../../docs/core_catalog/bindings/base_cephes.lm3#L521)
- [`math\lmx_cephes_exp`](../../docs/core_catalog/bindings/base_cephes.lm3#L529)
- [`math\lmx_cephes_exp10`](../../docs/core_catalog/bindings/base_cephes.lm3#L537)
- [`math\lmx_cephes_exp2`](../../docs/core_catalog/bindings/base_cephes.lm3#L545)
- [`math\lmx_cephes_expm1`](../../docs/core_catalog/bindings/base_cephes.lm3#L553)
- [`math\lmx_cephes_expx2`](../../docs/core_catalog/bindings/base_cephes.lm3#L561)
- [`math\lmx_cephes_gamma`](../../docs/core_catalog/bindings/base_cephes.lm3#L616)
- [`math\lmx_cephes_hyp2f0`](../../docs/core_catalog/bindings/base_cephes.lm3#L1559)
- [`math\lmx_cephes_hyp2f1`](../../docs/core_catalog/bindings/base_cephes.lm3#L644)
- [`math\lmx_cephes_hyperg`](../../docs/core_catalog/bindings/base_cephes.lm3#L655)
- [`math\lmx_cephes_i0`](../../docs/core_catalog/bindings/base_cephes.lm3#L674)
- [`math\lmx_cephes_i0e`](../../docs/core_catalog/bindings/base_cephes.lm3#L682)
- [`math\lmx_cephes_i1`](../../docs/core_catalog/bindings/base_cephes.lm3#L690)
- [`math\lmx_cephes_i1e`](../../docs/core_catalog/bindings/base_cephes.lm3#L698)
- [`math\lmx_cephes_igam`](../../docs/core_catalog/bindings/base_cephes.lm3#L706)
- [`math\lmx_cephes_igamc`](../../docs/core_catalog/bindings/base_cephes.lm3#L715)
- [`math\lmx_cephes_igami`](../../docs/core_catalog/bindings/base_cephes.lm3#L724)
- [`math\lmx_cephes_iv`](../../docs/core_catalog/bindings/base_cephes.lm3#L769)
- [`math\lmx_cephes_j0`](../../docs/core_catalog/bindings/base_cephes.lm3#L778)
- [`math\lmx_cephes_j1`](../../docs/core_catalog/bindings/base_cephes.lm3#L786)
- [`math\lmx_cephes_jn`](../../docs/core_catalog/bindings/base_cephes.lm3#L794)
- [`math\lmx_cephes_jv`](../../docs/core_catalog/bindings/base_cephes.lm3#L803)
- [`math\lmx_cephes_k0`](../../docs/core_catalog/bindings/base_cephes.lm3#L812)
- [`math\lmx_cephes_k0e`](../../docs/core_catalog/bindings/base_cephes.lm3#L820)
- [`math\lmx_cephes_k1`](../../docs/core_catalog/bindings/base_cephes.lm3#L828)
- [`math\lmx_cephes_k1e`](../../docs/core_catalog/bindings/base_cephes.lm3#L836)
- [`math\lmx_cephes_kn`](../../docs/core_catalog/bindings/base_cephes.lm3#L844)
- [`math\lmx_cephes_lbeta`](../../docs/core_catalog/bindings/base_cephes.lm3#L869)
- [`math\lmx_cephes_lgam`](../../docs/core_catalog/bindings/base_cephes.lm3#L887)
- [`math\lmx_cephes_log`](../../docs/core_catalog/bindings/base_cephes.lm3#L895)
- [`math\lmx_cephes_log10`](../../docs/core_catalog/bindings/base_cephes.lm3#L903)
- [`math\lmx_cephes_log1p`](../../docs/core_catalog/bindings/base_cephes.lm3#L911)
- [`math\lmx_cephes_log2`](../../docs/core_catalog/bindings/base_cephes.lm3#L919)
- [`math\lmx_cephes_onef2`](../../docs/core_catalog/bindings/base_cephes.lm3#L1588)
- [`math\lmx_cephes_pow`](../../docs/core_catalog/bindings/base_cephes.lm3#L1000)
- [`math\lmx_cephes_powi`](../../docs/core_catalog/bindings/base_cephes.lm3#L1009)
- [`math\lmx_cephes_psi`](../../docs/core_catalog/bindings/base_cephes.lm3#L1018)
- [`math\lmx_cephes_sqrt`](../../docs/core_catalog/bindings/base_cephes.lm3#L1094)
- [`math\lmx_cephes_threef0`](../../docs/core_catalog/bindings/base_cephes.lm3#L1632)
- [`math\lmx_cephes_y0`](../../docs/core_catalog/bindings/base_cephes.lm3#L1153)
- [`math\lmx_cephes_y1`](../../docs/core_catalog/bindings/base_cephes.lm3#L1161)
- [`math\lmx_cephes_yn`](../../docs/core_catalog/bindings/base_cephes.lm3#L1169)
- [`math\lmx_cephes_yv`](../../docs/core_catalog/bindings/base_cephes.lm3#L1178)

<a id="example-capi_7cd9ed001749fd0e"></a>
### Пример: `math\SDL_sqrt`

Вычисление квадратного корня из 81 без инициализации экрана или аудиоустройства.

```lmx
Examples:
    usage:
        double: x 81.0
        return: double
        run:
            return: C99Direct_capi_7cd9ed001749fd0e\invoke(x := x)
```

В CODE этот пример можно вызвать с конкретными аргументами:

```lmx
C99Help_platform_extra_sdl3\Examples\usage\run(81.0)
```

Результаты по порядку: `9.0`.


Условия примера:

- Вспомогательная функция `SDL_sqrt` не требует `SDL_Init`; нативная библиотека должна быть подключена для выбранного платформенного профиля.

В проверке примера ожидается: `9.0`.

[Пример на LMX](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx#L44) · [Тест на LMX](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx#L58)


<a id="example-capi_24f08cafb8396540"></a>
### Пример: `math\lmx_cephes_erf`

Вычисление нечётной функции ошибок в нуле.

```lmx
Examples:
    usage:
        double: x 0.0
        return: double
        run:
            return: C99Direct_capi_24f08cafb8396540\invoke(x := x)
```

В CODE этот пример можно вызвать с конкретными аргументами:

```lmx
C99Help_base_cephes\Examples\usage\run(0.0)
```

Результаты по порядку: `0.0`.


В проверке примера ожидается: `0.0`.

[Пример на LMX](../../docs/core_catalog/bindings/base_cephes.help.lmx#L39) · [Тест на LMX](../../docs/core_catalog/bindings/base_cephes.help.lmx#L53)


<a id="purpose-complex"></a>
## Комплексная арифметика

Комплексные операции обрабатывают действительную и мнимую части вместе. Модуль возвращает вещественную величину; арифметические операции сохраняют комплексный результат.

| Аргументы | Назначение и использование |
| --- | --- |
| `z`, `a`, `b` | Комплексные числа с действительной и мнимой частями. В `cmov(a, b)` копирование идёт из `a` в `b`; `cneg(a)` меняет `a` на месте. |
| `w`, `c` | Место для комплексного результата. Для `csub`/`cdiv` порядок в Cephes — `b−a` и `b/a`. |

- [`math\lmx_cephes_cabs`](../../docs/core_catalog/bindings/base_cephes.lm3#L1205)
- [`math\lmx_cephes_cacos`](../../docs/core_catalog/bindings/base_cephes.lm3#L1217)
- [`math\lmx_cephes_cacosh`](../../docs/core_catalog/bindings/base_cephes.lm3#L1230)
- [`math\lmx_cephes_cadd`](../../docs/core_catalog/bindings/base_cephes.lm3#L1243)
- [`math\lmx_cephes_casin`](../../docs/core_catalog/bindings/base_cephes.lm3#L1257)
- [`math\lmx_cephes_casinh`](../../docs/core_catalog/bindings/base_cephes.lm3#L1270)
- [`math\lmx_cephes_catan`](../../docs/core_catalog/bindings/base_cephes.lm3#L1283)
- [`math\lmx_cephes_catanh`](../../docs/core_catalog/bindings/base_cephes.lm3#L1296)
- [`math\lmx_cephes_ccos`](../../docs/core_catalog/bindings/base_cephes.lm3#L1309)
- [`math\lmx_cephes_ccosh`](../../docs/core_catalog/bindings/base_cephes.lm3#L1322)
- [`math\lmx_cephes_ccot`](../../docs/core_catalog/bindings/base_cephes.lm3#L1335)
- [`math\lmx_cephes_cdiv`](../../docs/core_catalog/bindings/base_cephes.lm3#L1348)
- [`math\lmx_cephes_cexp`](../../docs/core_catalog/bindings/base_cephes.lm3#L1362)
- [`math\lmx_cephes_clog`](../../docs/core_catalog/bindings/base_cephes.lm3#L1389)
- [`math\lmx_cephes_cmov`](../../docs/core_catalog/bindings/base_cephes.lm3#L1402)
- [`math\lmx_cephes_cmul`](../../docs/core_catalog/bindings/base_cephes.lm3#L1415)
- [`math\lmx_cephes_cneg`](../../docs/core_catalog/bindings/base_cephes.lm3#L1429)
- [`math\lmx_cephes_cpow`](../../docs/core_catalog/bindings/base_cephes.lm3#L1441)
- [`math\lmx_cephes_csin`](../../docs/core_catalog/bindings/base_cephes.lm3#L1455)
- [`math\lmx_cephes_csinh`](../../docs/core_catalog/bindings/base_cephes.lm3#L1468)
- [`math\lmx_cephes_csqrt`](../../docs/core_catalog/bindings/base_cephes.lm3#L1481)
- [`math\lmx_cephes_csub`](../../docs/core_catalog/bindings/base_cephes.lm3#L1494)
- [`math\lmx_cephes_ctan`](../../docs/core_catalog/bindings/base_cephes.lm3#L1508)
- [`math\lmx_cephes_ctanh`](../../docs/core_catalog/bindings/base_cephes.lm3#L1521)

<a id="purpose-polynomials"></a>
## Вычисление полиномов

Передайте коэффициенты в порядке, который принимает выбранный вычислитель. Вычисление значения полинома и поиск его корней — отдельные задачи.

| Аргументы | Назначение и использование |
| --- | --- |
| `x` | Точка вычисления полинома или ряда. |
| `coef`, `N` | Коэффициенты Horner по убыванию степени и степень N: `polevl` читает N+1 коэффициент; `p1evl` подразумевает старший коэффициент 1. |
| `array`, `n` | Коэффициенты ряда Chebyshev и их число. |

- [`math\lmx_cephes_chbevl`](../../docs/core_catalog/bindings/base_cephes.lm3#L1375)
- [`math\lmx_cephes_p1evl`](../../docs/core_catalog/bindings/base_cephes.lm3#L1604)
- [`math\lmx_cephes_polevl`](../../docs/core_catalog/bindings/base_cephes.lm3#L1618)

<a id="purpose-random"></a>
## Случайные числа и распределения

| Аргументы | Назначение и использование |
| --- | --- |
| `k`, `n`, `p` | Число событий/испытаний и вероятность для биномиального или отрицательного биномиального распределения. |
| `x`, `y`, `y0` | Точка вычисления функции распределения либо вероятность для обратной функции. |
| `a`, `b`, `ia`, `ib`, `df`, `m` | Параметры формы, степени свободы или среднее соответствующего распределения. |

- [`math\lmx_cephes_bdtr`](../../docs/core_catalog/bindings/base_cephes.lm3#L373)
- [`math\lmx_cephes_bdtrc`](../../docs/core_catalog/bindings/base_cephes.lm3#L383)
- [`math\lmx_cephes_bdtri`](../../docs/core_catalog/bindings/base_cephes.lm3#L393)
- [`math\lmx_cephes_btdtr`](../../docs/core_catalog/bindings/base_cephes.lm3#L412)
- [`math\lmx_cephes_chdtr`](../../docs/core_catalog/bindings/base_cephes.lm3#L438)
- [`math\lmx_cephes_chdtrc`](../../docs/core_catalog/bindings/base_cephes.lm3#L447)
- [`math\lmx_cephes_chdtri`](../../docs/core_catalog/bindings/base_cephes.lm3#L456)
- [`math\lmx_cephes_drand`](../../docs/core_catalog/bindings/base_cephes.lm3#L1534)
- [`math\lmx_cephes_fdtr`](../../docs/core_catalog/bindings/base_cephes.lm3#L578)
- [`math\lmx_cephes_fdtrc`](../../docs/core_catalog/bindings/base_cephes.lm3#L588)
- [`math\lmx_cephes_fdtri`](../../docs/core_catalog/bindings/base_cephes.lm3#L598)
- [`math\lmx_cephes_gdtr`](../../docs/core_catalog/bindings/base_cephes.lm3#L624)
- [`math\lmx_cephes_gdtrc`](../../docs/core_catalog/bindings/base_cephes.lm3#L634)
- [`math\lmx_cephes_kolmogi`](../../docs/core_catalog/bindings/base_cephes.lm3#L853)
- [`math\lmx_cephes_kolmogorov`](../../docs/core_catalog/bindings/base_cephes.lm3#L861)
- [`math\lmx_cephes_nbdtr`](../../docs/core_catalog/bindings/base_cephes.lm3#L927)
- [`math\lmx_cephes_nbdtrc`](../../docs/core_catalog/bindings/base_cephes.lm3#L937)
- [`math\lmx_cephes_nbdtri`](../../docs/core_catalog/bindings/base_cephes.lm3#L947)
- [`math\lmx_cephes_ndtr`](../../docs/core_catalog/bindings/base_cephes.lm3#L957)
- [`math\lmx_cephes_ndtri`](../../docs/core_catalog/bindings/base_cephes.lm3#L965)
- [`math\lmx_cephes_pdtr`](../../docs/core_catalog/bindings/base_cephes.lm3#L973)
- [`math\lmx_cephes_pdtrc`](../../docs/core_catalog/bindings/base_cephes.lm3#L982)
- [`math\lmx_cephes_pdtri`](../../docs/core_catalog/bindings/base_cephes.lm3#L991)
- [`math\lmx_cephes_smirnov`](../../docs/core_catalog/bindings/base_cephes.lm3#L1076)
- [`math\lmx_cephes_smirnovi`](../../docs/core_catalog/bindings/base_cephes.lm3#L1085)
- [`math\lmx_cephes_stdtr`](../../docs/core_catalog/bindings/base_cephes.lm3#L1102)
- [`math\lmx_cephes_stdtri`](../../docs/core_catalog/bindings/base_cephes.lm3#L1111)

<a id="purpose-noise"></a>
## Процедурный шум

| Аргументы | Назначение и использование |
| --- | --- |
| `x`, `y`, `z` | Координаты точки трёхмерного шума. |
| `x_wrap`, `y_wrap`, `z_wrap` | Период повторения по осям; 0 выбирает стандартный период. |
| `lacunarity`, `gain`, `octaves`, `offset`, `seed` | Изменение частоты и амплитуды между октавами, число октав, смещение ridge и seed. |
| `dx`, `dy`, `dz` | Места для производных шума по координатам. |

- [`math\stb_perlin_fbm_noise3`](../../docs/core_catalog/bindings/base_stb.lm3#L2829)
- [`math\stb_perlin_noise3`](../../docs/core_catalog/bindings/base_stb.lm3#L2846)
- [`math\stb_perlin_noise3_derivatives`](../../docs/core_catalog/bindings/base_stb.lm3#L2863)
- [`math\stb_perlin_noise3_seed`](../../docs/core_catalog/bindings/base_stb.lm3#L2884)
- [`math\stb_perlin_noise3_wrap_nonpow2`](../../docs/core_catalog/bindings/base_stb.lm3#L2902)
- [`math\stb_perlin_ridge_noise3`](../../docs/core_catalog/bindings/base_stb.lm3#L2920)
- [`math\stb_perlin_turbulence_noise3`](../../docs/core_catalog/bindings/base_stb.lm3#L2938)

<a id="purpose-context"></a>
## Контексты, память и диагностика

**Аргументы:** `name`, `code` — Имя математической функции и код ошибки для обработчика диагностики Cephes.

- [`math\lmx_cephes_mtherr`](../../docs/core_catalog/bindings/base_cephes.lm3#L1575)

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
