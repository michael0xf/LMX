# Математические операторы

Математические операторы — библиотеки Cephes, Embedded Artistry libc, SDL 3 и stb.

[Все группы операторов](../operators.ru.md)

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

- `math\lmx_cephes_struve`

<a id="purpose-comparison"></a>
## Сравнение и классификация чисел

Сравнение выбирает порядок значений, а классификация определяет свойства числа: знак, конечность или специальное значение. Результат классификации используется как условие дальнейшего вычисления.

- `math\SDL_copysign` — Перенести знак одного числа с плавающей точкой на другое.
- `math\SDL_copysignf` — Перенести знак одного числа с плавающей точкой на другое.
- `math\SDL_isinf`
- `math\SDL_isinff`
- `math\SDL_isnan`
- `math\SDL_isnanf`
- `math\lmx_cephes_isfinite`
- `math\lmx_cephes_isnan`
- `math\lmx_cephes_signbit`

<a id="purpose-arithmetic"></a>
## Арифметика

- `math\SDL_abs` — Вычислить абсолютное значение `x`.
- `math\SDL_fabs` — Вычислить абсолютное значение `x`.
- `math\SDL_fabsf` — Вычислить абсолютное значение `x`.
- `math\SDL_fmod`
- `math\SDL_fmodf`
- `math\SDL_modf` — Разделить `x` на целую и дробную части.
- `math\SDL_modff` — Разделить `x` на целую и дробную части.
- `math\lmx_cephes_fabs`
- `math\lmx_cephes_incbet`
- `math\lmx_cephes_incbi`
- `math\lmx_ea_abs`
- `math\lmx_ea_div`
- `math\lmx_ea_fabs`
- `math\lmx_ea_fabsf`
- `math\lmx_ea_imaxabs`
- `math\lmx_ea_imaxdiv`
- `math\lmx_ea_labs`
- `math\lmx_ea_ldiv`
- `math\lmx_ea_llabs`
- `math\lmx_ea_lldiv`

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

- `math\SDL_HasExactlyOneBitSet32` — Проверить, что в 32-битном беззнаковом значении установлен ровно один бит.
- `math\SDL_MostSignificantBitIndex32` — Получить индекс старшего установленного бита 32-битного числа.
- `math\lmx_ea_fls`
- `math\lmx_ea_flsl`
- `math\lmx_ea_flsll`

<a id="purpose-rounding"></a>
## Округление и точность

`floor`, `ceil`, округление к ближайшему и усечение выбирают разные целые значения. Для отрицательного аргумента направление округления особенно существенно.

- `math\SDL_ceil` — Округлить `x` вверх до целого.
- `math\SDL_ceilf` — Округлить `x` вверх до целого.
- `math\SDL_floor` — Округлить `x` вниз до целого.
- `math\SDL_floorf` — Округлить `x` вниз до целого.
- `math\SDL_lround` — Округлить `x` до ближайшего целого, представимого типом `long`.
- `math\SDL_lroundf` — Округлить `x` до ближайшего целого, представимого типом `long`.
- `math\SDL_round` — Округлить `x` до ближайшего целого.
- `math\SDL_roundf` — Округлить `x` до ближайшего целого.
- `math\SDL_scalbn` — Умножить `x` на целую степень двойки.
- `math\SDL_scalbnf` — Умножить `x` на целую степень двойки.
- `math\SDL_trunc` — Отбросить дробную часть `x`.
- `math\SDL_truncf` — Отбросить дробную часть `x`.
- `math\lmx_cephes_ceil`
- `math\lmx_cephes_floor`
- `math\lmx_cephes_frexp`
- `math\lmx_cephes_ldexp`
- `math\lmx_cephes_round`

<a id="purpose-trigonometry"></a>
## Тригонометрические функции

- `math\SDL_acos` — Вычислить арккосинус `x`.
- `math\SDL_acosf` — Вычислить арккосинус `x`.
- `math\SDL_asin` — Вычислить арксинус `x`.
- `math\SDL_asinf` — Вычислить арксинус `x`.
- `math\SDL_atan` — Вычислить арктангенс `x`.
- `math\SDL_atan2` — Вычислить арктангенс `y / x`, выбрав квадрант по знакам `x` и `y`.
- `math\SDL_atan2f` — Вычислить арктангенс `y / x`, выбрав квадрант по знакам `x` и `y`.
- `math\SDL_atanf` — Вычислить арктангенс `x`.
- `math\SDL_cos` — Вычислить косинус `x`.
- `math\SDL_cosf` — Вычислить косинус `x`.
- `math\SDL_sin` — Вычислить синус `x`.
- `math\SDL_sinf` — Вычислить синус `x`.
- `math\SDL_tan` — Вычислить тангенс `x`.
- `math\SDL_tanf` — Вычислить тангенс `x`.
- `math\lmx_cephes_acos`
- `math\lmx_cephes_acosh`
- `math\lmx_cephes_asin`
- `math\lmx_cephes_asinh`
- `math\lmx_cephes_atan`
- `math\lmx_cephes_atan2`
- `math\lmx_cephes_atanh`
- `math\lmx_cephes_cos`
- `math\lmx_cephes_cosdg`
- `math\lmx_cephes_cosh`
- `math\lmx_cephes_cosm1`
- `math\lmx_cephes_cot`
- `math\lmx_cephes_cotdg`
- `math\lmx_cephes_hypot`
- `math\lmx_cephes_radian`
- `math\lmx_cephes_sin`
- `math\lmx_cephes_sindg`
- `math\lmx_cephes_sinh`
- `math\lmx_cephes_tan`
- `math\lmx_cephes_tandg`
- `math\lmx_cephes_tanh`

<a id="purpose-transcendental"></a>
## Степени, корни и специальные функции

- `math\SDL_exp` — Вычислить экспоненту `x`.
- `math\SDL_expf` — Вычислить экспоненту `x`.
- `math\SDL_log` — Вычислить натуральный логарифм `x`.
- `math\SDL_log10` — Вычислить десятичный логарифм `x`.
- `math\SDL_log10f` — Вычислить десятичный логарифм `x`.
- `math\SDL_logf` — Вычислить натуральный логарифм `x`.
- `math\SDL_pow` — Возвести `x` в степень `y`.
- `math\SDL_powf` — Возвести `x` в степень `y`.
- `math\SDL_size_add_check_overflow` — Сложить два целых числа с проверкой переполнения.
- `math\SDL_size_add_check_overflow_builtin`
- `math\SDL_size_mul_check_overflow` — Умножить два целых числа с проверкой переполнения.
- `math\SDL_size_mul_check_overflow_builtin`
- `math\SDL_sqrt` — Вычислить квадратный корень `x`.
- `math\SDL_sqrtf` — Вычислить квадратный корень `x`.
- `math\lmx_cephes_airy`
- `math\lmx_cephes_beta`
- `math\lmx_cephes_cbrt`
- `math\lmx_cephes_erf`
- `math\lmx_cephes_erfc`
- `math\lmx_cephes_exp`
- `math\lmx_cephes_exp10`
- `math\lmx_cephes_exp2`
- `math\lmx_cephes_expm1`
- `math\lmx_cephes_expx2`
- `math\lmx_cephes_gamma`
- `math\lmx_cephes_hyp2f0`
- `math\lmx_cephes_hyp2f1`
- `math\lmx_cephes_hyperg`
- `math\lmx_cephes_i0`
- `math\lmx_cephes_i0e`
- `math\lmx_cephes_i1`
- `math\lmx_cephes_i1e`
- `math\lmx_cephes_igam`
- `math\lmx_cephes_igamc`
- `math\lmx_cephes_igami`
- `math\lmx_cephes_iv`
- `math\lmx_cephes_j0`
- `math\lmx_cephes_j1`
- `math\lmx_cephes_jn`
- `math\lmx_cephes_jv`
- `math\lmx_cephes_k0`
- `math\lmx_cephes_k0e`
- `math\lmx_cephes_k1`
- `math\lmx_cephes_k1e`
- `math\lmx_cephes_kn`
- `math\lmx_cephes_lbeta`
- `math\lmx_cephes_lgam`
- `math\lmx_cephes_log`
- `math\lmx_cephes_log10`
- `math\lmx_cephes_log1p`
- `math\lmx_cephes_log2`
- `math\lmx_cephes_onef2`
- `math\lmx_cephes_pow`
- `math\lmx_cephes_powi`
- `math\lmx_cephes_psi`
- `math\lmx_cephes_sqrt`
- `math\lmx_cephes_threef0`
- `math\lmx_cephes_y0`
- `math\lmx_cephes_y1`
- `math\lmx_cephes_yn`
- `math\lmx_cephes_yv`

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

- `math\lmx_cephes_cabs`
- `math\lmx_cephes_cacos`
- `math\lmx_cephes_cacosh`
- `math\lmx_cephes_cadd`
- `math\lmx_cephes_casin`
- `math\lmx_cephes_casinh`
- `math\lmx_cephes_catan`
- `math\lmx_cephes_catanh`
- `math\lmx_cephes_ccos`
- `math\lmx_cephes_ccosh`
- `math\lmx_cephes_ccot`
- `math\lmx_cephes_cdiv`
- `math\lmx_cephes_cexp`
- `math\lmx_cephes_clog`
- `math\lmx_cephes_cmov`
- `math\lmx_cephes_cmul`
- `math\lmx_cephes_cneg`
- `math\lmx_cephes_cpow`
- `math\lmx_cephes_csin`
- `math\lmx_cephes_csinh`
- `math\lmx_cephes_csqrt`
- `math\lmx_cephes_csub`
- `math\lmx_cephes_ctan`
- `math\lmx_cephes_ctanh`

<a id="purpose-polynomials"></a>
## Вычисление полиномов

Передайте коэффициенты в порядке, который принимает выбранный вычислитель. Вычисление значения полинома и поиск его корней — отдельные задачи.

- `math\lmx_cephes_chbevl`
- `math\lmx_cephes_p1evl`
- `math\lmx_cephes_polevl`

<a id="purpose-random"></a>
## Случайные числа и распределения

- `math\lmx_cephes_bdtr`
- `math\lmx_cephes_bdtrc`
- `math\lmx_cephes_bdtri`
- `math\lmx_cephes_btdtr`
- `math\lmx_cephes_chdtr`
- `math\lmx_cephes_chdtrc`
- `math\lmx_cephes_chdtri`
- `math\lmx_cephes_drand`
- `math\lmx_cephes_fdtr`
- `math\lmx_cephes_fdtrc`
- `math\lmx_cephes_fdtri`
- `math\lmx_cephes_gdtr`
- `math\lmx_cephes_gdtrc`
- `math\lmx_cephes_kolmogi`
- `math\lmx_cephes_kolmogorov`
- `math\lmx_cephes_nbdtr`
- `math\lmx_cephes_nbdtrc`
- `math\lmx_cephes_nbdtri`
- `math\lmx_cephes_ndtr`
- `math\lmx_cephes_ndtri`
- `math\lmx_cephes_pdtr`
- `math\lmx_cephes_pdtrc`
- `math\lmx_cephes_pdtri`
- `math\lmx_cephes_smirnov`
- `math\lmx_cephes_smirnovi`
- `math\lmx_cephes_stdtr`
- `math\lmx_cephes_stdtri`

<a id="purpose-noise"></a>
## Процедурный шум

- `math\stb_perlin_fbm_noise3`
- `math\stb_perlin_noise3`
- `math\stb_perlin_noise3_derivatives`
- `math\stb_perlin_noise3_seed`
- `math\stb_perlin_noise3_wrap_nonpow2`
- `math\stb_perlin_ridge_noise3`
- `math\stb_perlin_turbulence_noise3`

<a id="purpose-context"></a>
## Контексты, память и диагностика

- `math\lmx_cephes_mtherr`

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
