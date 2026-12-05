# Математические операторы

Математические операторы — библиотеки Cephes, Embedded Artistry libc, SDL 3 и stb.

[Все группы операторов](../operators.ru.md)

Группа: `math`.

[Базовые математические операторы](#base-operators).

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| Cephes | [Справка](../../docs/core_catalog/bindings/base_cephes.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_cephes.lm3) | [Каталог](../../docs/core_catalog/catalog/base_cephes.lmx) |
| stb | [Справка](../../docs/core_catalog/bindings/base_stb.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_stb.lm3) | [Каталог](../../docs/core_catalog/catalog/base_stb.lmx) |
| Embedded Artistry libc | [Справка](../../docs/core_catalog/bindings/bundles_extra_ea_libc.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3) | [Каталог](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx) |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | [Каталог](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx) |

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

- [`math\lmx_cephes_struve`](../../docs/core_catalog/catalog/base_cephes.lmx#L172)

<a id="purpose-comparison"></a>
## Сравнение и классификация чисел

- [`math\SDL_copysign`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6216) — Перенести знак одного числа с плавающей точкой на другое.
- [`math\SDL_copysignf`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6217) — Перенести знак одного числа с плавающей точкой на другое.
- [`math\SDL_isinf`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6278)
- [`math\SDL_isinff`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6279)
- [`math\SDL_isnan`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6281)
- [`math\SDL_isnanf`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6282)
- [`math\lmx_cephes_isfinite`](../../docs/core_catalog/catalog/base_cephes.lmx#L125)
- [`math\lmx_cephes_isnan`](../../docs/core_catalog/catalog/base_cephes.lmx#L126)
- [`math\lmx_cephes_signbit`](../../docs/core_catalog/catalog/base_cephes.lmx#L163)

<a id="purpose-arithmetic"></a>
## Арифметика

- [`math\SDL_abs`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6188) — Вычислить абсолютное значение `x`.
- [`math\SDL_fabs`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6226) — Вычислить абсолютное значение `x`.
- [`math\SDL_fabsf`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6227) — Вычислить абсолютное значение `x`.
- [`math\SDL_fmod`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6230)
- [`math\SDL_fmodf`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6231)
- [`math\SDL_modf`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6308) — Разделить `x` на целую и дробную части.
- [`math\SDL_modff`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6309) — Разделить `x` на целую и дробную части.
- [`math\lmx_cephes_fabs`](../../docs/core_catalog/catalog/base_cephes.lmx#L103)
- [`math\lmx_cephes_incbet`](../../docs/core_catalog/catalog/base_cephes.lmx#L123)
- [`math\lmx_cephes_incbi`](../../docs/core_catalog/catalog/base_cephes.lmx#L124)
- [`math\lmx_ea_abs`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L44)
- [`math\lmx_ea_div`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L47)
- [`math\lmx_ea_fabs`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L48)
- [`math\lmx_ea_fabsf`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L49)
- [`math\lmx_ea_imaxabs`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L55)
- [`math\lmx_ea_imaxdiv`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L56)
- [`math\lmx_ea_labs`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L82)
- [`math\lmx_ea_ldiv`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L83)
- [`math\lmx_ea_llabs`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L84)
- [`math\lmx_ea_lldiv`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L85)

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

В проверке примера ожидается: `17`.

[Пример и проверка результата](../../docs/core_catalog/bindings/bundles_extra_ea_libc.help.lmx)

<a id="purpose-bits"></a>
## Битовые операции и сдвиги

- [`math\SDL_HasExactlyOneBitSet32`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5442) — Проверить, что в 32-битном беззнаковом значении установлен ровно один бит.
- [`math\SDL_MostSignificantBitIndex32`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5624) — Получить индекс старшего установленного бита 32-битного числа.
- [`math\lmx_ea_fls`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L50)
- [`math\lmx_ea_flsl`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L51)
- [`math\lmx_ea_flsll`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L52)

<a id="purpose-rounding"></a>
## Округление и точность

- [`math\SDL_ceil`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6211) — Округлить `x` вверх до целого.
- [`math\SDL_ceilf`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6212) — Округлить `x` вверх до целого.
- [`math\SDL_floor`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6228) — Округлить `x` вниз до целого.
- [`math\SDL_floorf`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6229) — Округлить `x` вниз до целого.
- [`math\SDL_lround`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6294) — Округлить `x` до ближайшего целого, представимого типом `long`.
- [`math\SDL_lroundf`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6295) — Округлить `x` до ближайшего целого, представимого типом `long`.
- [`math\SDL_round`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6324) — Округлить `x` до ближайшего целого.
- [`math\SDL_roundf`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6325) — Округлить `x` до ближайшего целого.
- [`math\SDL_scalbn`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6326) — Умножить `x` на целую степень двойки.
- [`math\SDL_scalbnf`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6327) — Умножить `x` на целую степень двойки.
- [`math\SDL_trunc`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6382) — Отбросить дробную часть `x`.
- [`math\SDL_truncf`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6383) — Отбросить дробную часть `x`.
- [`math\lmx_cephes_ceil`](../../docs/core_catalog/catalog/base_cephes.lmx#L72)
- [`math\lmx_cephes_floor`](../../docs/core_catalog/catalog/base_cephes.lmx#L107)
- [`math\lmx_cephes_frexp`](../../docs/core_catalog/catalog/base_cephes.lmx#L108)
- [`math\lmx_cephes_ldexp`](../../docs/core_catalog/catalog/base_cephes.lmx#L140)
- [`math\lmx_cephes_round`](../../docs/core_catalog/catalog/base_cephes.lmx#L162)

<a id="purpose-trigonometry"></a>
## Тригонометрические функции

- [`math\SDL_acos`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6189) — Вычислить арккосинус `x`.
- [`math\SDL_acosf`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6190) — Вычислить арккосинус `x`.
- [`math\SDL_asin`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6194) — Вычислить арксинус `x`.
- [`math\SDL_asinf`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6195) — Вычислить арксинус `x`.
- [`math\SDL_atan`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6201) — Вычислить арктангенс `x`.
- [`math\SDL_atan2`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6202) — Вычислить арктангенс `y / x`, выбрав квадрант по знакам `x` и `y`.
- [`math\SDL_atan2f`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6203) — Вычислить арктангенс `y / x`, выбрав квадрант по знакам `x` и `y`.
- [`math\SDL_atanf`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6204) — Вычислить арктангенс `x`.
- [`math\SDL_cos`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6218) — Вычислить косинус `x`.
- [`math\SDL_cosf`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6219) — Вычислить косинус `x`.
- [`math\SDL_sin`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6329) — Вычислить синус `x`.
- [`math\SDL_sinf`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6330) — Вычислить синус `x`.
- [`math\SDL_tan`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6378) — Вычислить тангенс `x`.
- [`math\SDL_tanf`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6379) — Вычислить тангенс `x`.
- [`math\lmx_cephes_acos`](../../docs/core_catalog/catalog/base_cephes.lmx#L46)
- [`math\lmx_cephes_acosh`](../../docs/core_catalog/catalog/base_cephes.lmx#L47)
- [`math\lmx_cephes_asin`](../../docs/core_catalog/catalog/base_cephes.lmx#L49)
- [`math\lmx_cephes_asinh`](../../docs/core_catalog/catalog/base_cephes.lmx#L50)
- [`math\lmx_cephes_atan`](../../docs/core_catalog/catalog/base_cephes.lmx#L51)
- [`math\lmx_cephes_atan2`](../../docs/core_catalog/catalog/base_cephes.lmx#L52)
- [`math\lmx_cephes_atanh`](../../docs/core_catalog/catalog/base_cephes.lmx#L53)
- [`math\lmx_cephes_cos`](../../docs/core_catalog/catalog/base_cephes.lmx#L82)
- [`math\lmx_cephes_cosdg`](../../docs/core_catalog/catalog/base_cephes.lmx#L83)
- [`math\lmx_cephes_cosh`](../../docs/core_catalog/catalog/base_cephes.lmx#L84)
- [`math\lmx_cephes_cosm1`](../../docs/core_catalog/catalog/base_cephes.lmx#L85)
- [`math\lmx_cephes_cot`](../../docs/core_catalog/catalog/base_cephes.lmx#L86)
- [`math\lmx_cephes_cotdg`](../../docs/core_catalog/catalog/base_cephes.lmx#L87)
- [`math\lmx_cephes_hypot`](../../docs/core_catalog/catalog/base_cephes.lmx#L115)
- [`math\lmx_cephes_radian`](../../docs/core_catalog/catalog/base_cephes.lmx#L161)
- [`math\lmx_cephes_sin`](../../docs/core_catalog/catalog/base_cephes.lmx#L164)
- [`math\lmx_cephes_sindg`](../../docs/core_catalog/catalog/base_cephes.lmx#L165)
- [`math\lmx_cephes_sinh`](../../docs/core_catalog/catalog/base_cephes.lmx#L166)
- [`math\lmx_cephes_tan`](../../docs/core_catalog/catalog/base_cephes.lmx#L173)
- [`math\lmx_cephes_tandg`](../../docs/core_catalog/catalog/base_cephes.lmx#L174)
- [`math\lmx_cephes_tanh`](../../docs/core_catalog/catalog/base_cephes.lmx#L175)

<a id="purpose-transcendental"></a>
## Степени, корни и специальные функции

- [`math\SDL_exp`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6224) — Вычислить экспоненту `x`.
- [`math\SDL_expf`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6225) — Вычислить экспоненту `x`.
- [`math\SDL_log`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6290) — Вычислить натуральный логарифм `x`.
- [`math\SDL_log10`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6291) — Вычислить десятичный логарифм `x`.
- [`math\SDL_log10f`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6292) — Вычислить десятичный логарифм `x`.
- [`math\SDL_logf`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6293) — Вычислить натуральный логарифм `x`.
- [`math\SDL_pow`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6311) — Возвести `x` в степень `y`.
- [`math\SDL_powf`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6312) — Возвести `x` в степень `y`.
- [`math\SDL_size_add_check_overflow`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6332) — Сложить два целых числа с проверкой переполнения.
- [`math\SDL_size_add_check_overflow_builtin`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6333)
- [`math\SDL_size_mul_check_overflow`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6336) — Умножить два целых числа с проверкой переполнения.
- [`math\SDL_size_mul_check_overflow_builtin`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6337)
- [`math\SDL_sqrt`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6340) — Вычислить квадратный корень `x`.
- [`math\SDL_sqrtf`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6341) — Вычислить квадратный корень `x`.
- [`math\lmx_cephes_airy`](../../docs/core_catalog/catalog/base_cephes.lmx#L48)
- [`math\lmx_cephes_beta`](../../docs/core_catalog/catalog/base_cephes.lmx#L57)
- [`math\lmx_cephes_cbrt`](../../docs/core_catalog/catalog/base_cephes.lmx#L67)
- [`math\lmx_cephes_erf`](../../docs/core_catalog/catalog/base_cephes.lmx#L96)
- [`math\lmx_cephes_erfc`](../../docs/core_catalog/catalog/base_cephes.lmx#L97)
- [`math\lmx_cephes_exp`](../../docs/core_catalog/catalog/base_cephes.lmx#L98)
- [`math\lmx_cephes_exp10`](../../docs/core_catalog/catalog/base_cephes.lmx#L99)
- [`math\lmx_cephes_exp2`](../../docs/core_catalog/catalog/base_cephes.lmx#L100)
- [`math\lmx_cephes_expm1`](../../docs/core_catalog/catalog/base_cephes.lmx#L101)
- [`math\lmx_cephes_expx2`](../../docs/core_catalog/catalog/base_cephes.lmx#L102)
- [`math\lmx_cephes_gamma`](../../docs/core_catalog/catalog/base_cephes.lmx#L109)
- [`math\lmx_cephes_hyp2f0`](../../docs/core_catalog/catalog/base_cephes.lmx#L112)
- [`math\lmx_cephes_hyp2f1`](../../docs/core_catalog/catalog/base_cephes.lmx#L113)
- [`math\lmx_cephes_hyperg`](../../docs/core_catalog/catalog/base_cephes.lmx#L114)
- [`math\lmx_cephes_i0`](../../docs/core_catalog/catalog/base_cephes.lmx#L116)
- [`math\lmx_cephes_i0e`](../../docs/core_catalog/catalog/base_cephes.lmx#L117)
- [`math\lmx_cephes_i1`](../../docs/core_catalog/catalog/base_cephes.lmx#L118)
- [`math\lmx_cephes_i1e`](../../docs/core_catalog/catalog/base_cephes.lmx#L119)
- [`math\lmx_cephes_igam`](../../docs/core_catalog/catalog/base_cephes.lmx#L120)
- [`math\lmx_cephes_igamc`](../../docs/core_catalog/catalog/base_cephes.lmx#L121)
- [`math\lmx_cephes_igami`](../../docs/core_catalog/catalog/base_cephes.lmx#L122)
- [`math\lmx_cephes_iv`](../../docs/core_catalog/catalog/base_cephes.lmx#L127)
- [`math\lmx_cephes_j0`](../../docs/core_catalog/catalog/base_cephes.lmx#L128)
- [`math\lmx_cephes_j1`](../../docs/core_catalog/catalog/base_cephes.lmx#L129)
- [`math\lmx_cephes_jn`](../../docs/core_catalog/catalog/base_cephes.lmx#L130)
- [`math\lmx_cephes_jv`](../../docs/core_catalog/catalog/base_cephes.lmx#L131)
- [`math\lmx_cephes_k0`](../../docs/core_catalog/catalog/base_cephes.lmx#L132)
- [`math\lmx_cephes_k0e`](../../docs/core_catalog/catalog/base_cephes.lmx#L133)
- [`math\lmx_cephes_k1`](../../docs/core_catalog/catalog/base_cephes.lmx#L134)
- [`math\lmx_cephes_k1e`](../../docs/core_catalog/catalog/base_cephes.lmx#L135)
- [`math\lmx_cephes_kn`](../../docs/core_catalog/catalog/base_cephes.lmx#L136)
- [`math\lmx_cephes_lbeta`](../../docs/core_catalog/catalog/base_cephes.lmx#L139)
- [`math\lmx_cephes_lgam`](../../docs/core_catalog/catalog/base_cephes.lmx#L141)
- [`math\lmx_cephes_log`](../../docs/core_catalog/catalog/base_cephes.lmx#L142)
- [`math\lmx_cephes_log10`](../../docs/core_catalog/catalog/base_cephes.lmx#L143)
- [`math\lmx_cephes_log1p`](../../docs/core_catalog/catalog/base_cephes.lmx#L144)
- [`math\lmx_cephes_log2`](../../docs/core_catalog/catalog/base_cephes.lmx#L145)
- [`math\lmx_cephes_onef2`](../../docs/core_catalog/catalog/base_cephes.lmx#L152)
- [`math\lmx_cephes_pow`](../../docs/core_catalog/catalog/base_cephes.lmx#L158)
- [`math\lmx_cephes_powi`](../../docs/core_catalog/catalog/base_cephes.lmx#L159)
- [`math\lmx_cephes_psi`](../../docs/core_catalog/catalog/base_cephes.lmx#L160)
- [`math\lmx_cephes_sqrt`](../../docs/core_catalog/catalog/base_cephes.lmx#L169)
- [`math\lmx_cephes_threef0`](../../docs/core_catalog/catalog/base_cephes.lmx#L176)
- [`math\lmx_cephes_y0`](../../docs/core_catalog/catalog/base_cephes.lmx#L177)
- [`math\lmx_cephes_y1`](../../docs/core_catalog/catalog/base_cephes.lmx#L178)
- [`math\lmx_cephes_yn`](../../docs/core_catalog/catalog/base_cephes.lmx#L179)
- [`math\lmx_cephes_yv`](../../docs/core_catalog/catalog/base_cephes.lmx#L180)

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

В проверке примера ожидается: `0.0`.

[Пример и проверка результата](../../docs/core_catalog/bindings/base_cephes.help.lmx)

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

Условия примера:

- Вспомогательная функция `SDL_sqrt` не требует `SDL_Init`; нативная библиотека должна быть подключена для выбранного платформенного профиля.

В проверке примера ожидается: `9.0`.

[Пример и проверка результата](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx)

<a id="purpose-complex"></a>
## Комплексная арифметика

- [`math\lmx_cephes_cabs`](../../docs/core_catalog/catalog/base_cephes.lmx#L59)
- [`math\lmx_cephes_cacos`](../../docs/core_catalog/catalog/base_cephes.lmx#L60)
- [`math\lmx_cephes_cacosh`](../../docs/core_catalog/catalog/base_cephes.lmx#L61)
- [`math\lmx_cephes_cadd`](../../docs/core_catalog/catalog/base_cephes.lmx#L62)
- [`math\lmx_cephes_casin`](../../docs/core_catalog/catalog/base_cephes.lmx#L63)
- [`math\lmx_cephes_casinh`](../../docs/core_catalog/catalog/base_cephes.lmx#L64)
- [`math\lmx_cephes_catan`](../../docs/core_catalog/catalog/base_cephes.lmx#L65)
- [`math\lmx_cephes_catanh`](../../docs/core_catalog/catalog/base_cephes.lmx#L66)
- [`math\lmx_cephes_ccos`](../../docs/core_catalog/catalog/base_cephes.lmx#L68)
- [`math\lmx_cephes_ccosh`](../../docs/core_catalog/catalog/base_cephes.lmx#L69)
- [`math\lmx_cephes_ccot`](../../docs/core_catalog/catalog/base_cephes.lmx#L70)
- [`math\lmx_cephes_cdiv`](../../docs/core_catalog/catalog/base_cephes.lmx#L71)
- [`math\lmx_cephes_cexp`](../../docs/core_catalog/catalog/base_cephes.lmx#L73)
- [`math\lmx_cephes_clog`](../../docs/core_catalog/catalog/base_cephes.lmx#L78)
- [`math\lmx_cephes_cmov`](../../docs/core_catalog/catalog/base_cephes.lmx#L79)
- [`math\lmx_cephes_cmul`](../../docs/core_catalog/catalog/base_cephes.lmx#L80)
- [`math\lmx_cephes_cneg`](../../docs/core_catalog/catalog/base_cephes.lmx#L81)
- [`math\lmx_cephes_cpow`](../../docs/core_catalog/catalog/base_cephes.lmx#L88)
- [`math\lmx_cephes_csin`](../../docs/core_catalog/catalog/base_cephes.lmx#L89)
- [`math\lmx_cephes_csinh`](../../docs/core_catalog/catalog/base_cephes.lmx#L90)
- [`math\lmx_cephes_csqrt`](../../docs/core_catalog/catalog/base_cephes.lmx#L91)
- [`math\lmx_cephes_csub`](../../docs/core_catalog/catalog/base_cephes.lmx#L92)
- [`math\lmx_cephes_ctan`](../../docs/core_catalog/catalog/base_cephes.lmx#L93)
- [`math\lmx_cephes_ctanh`](../../docs/core_catalog/catalog/base_cephes.lmx#L94)

<a id="purpose-polynomials"></a>
## Вычисление полиномов

- [`math\lmx_cephes_chbevl`](../../docs/core_catalog/catalog/base_cephes.lmx#L74)
- [`math\lmx_cephes_p1evl`](../../docs/core_catalog/catalog/base_cephes.lmx#L153)
- [`math\lmx_cephes_polevl`](../../docs/core_catalog/catalog/base_cephes.lmx#L157)

<a id="purpose-random"></a>
## Случайные числа и распределения

- [`math\lmx_cephes_bdtr`](../../docs/core_catalog/catalog/base_cephes.lmx#L54)
- [`math\lmx_cephes_bdtrc`](../../docs/core_catalog/catalog/base_cephes.lmx#L55)
- [`math\lmx_cephes_bdtri`](../../docs/core_catalog/catalog/base_cephes.lmx#L56)
- [`math\lmx_cephes_btdtr`](../../docs/core_catalog/catalog/base_cephes.lmx#L58)
- [`math\lmx_cephes_chdtr`](../../docs/core_catalog/catalog/base_cephes.lmx#L75)
- [`math\lmx_cephes_chdtrc`](../../docs/core_catalog/catalog/base_cephes.lmx#L76)
- [`math\lmx_cephes_chdtri`](../../docs/core_catalog/catalog/base_cephes.lmx#L77)
- [`math\lmx_cephes_drand`](../../docs/core_catalog/catalog/base_cephes.lmx#L95)
- [`math\lmx_cephes_fdtr`](../../docs/core_catalog/catalog/base_cephes.lmx#L104)
- [`math\lmx_cephes_fdtrc`](../../docs/core_catalog/catalog/base_cephes.lmx#L105)
- [`math\lmx_cephes_fdtri`](../../docs/core_catalog/catalog/base_cephes.lmx#L106)
- [`math\lmx_cephes_gdtr`](../../docs/core_catalog/catalog/base_cephes.lmx#L110)
- [`math\lmx_cephes_gdtrc`](../../docs/core_catalog/catalog/base_cephes.lmx#L111)
- [`math\lmx_cephes_kolmogi`](../../docs/core_catalog/catalog/base_cephes.lmx#L137)
- [`math\lmx_cephes_kolmogorov`](../../docs/core_catalog/catalog/base_cephes.lmx#L138)
- [`math\lmx_cephes_nbdtr`](../../docs/core_catalog/catalog/base_cephes.lmx#L147)
- [`math\lmx_cephes_nbdtrc`](../../docs/core_catalog/catalog/base_cephes.lmx#L148)
- [`math\lmx_cephes_nbdtri`](../../docs/core_catalog/catalog/base_cephes.lmx#L149)
- [`math\lmx_cephes_ndtr`](../../docs/core_catalog/catalog/base_cephes.lmx#L150)
- [`math\lmx_cephes_ndtri`](../../docs/core_catalog/catalog/base_cephes.lmx#L151)
- [`math\lmx_cephes_pdtr`](../../docs/core_catalog/catalog/base_cephes.lmx#L154)
- [`math\lmx_cephes_pdtrc`](../../docs/core_catalog/catalog/base_cephes.lmx#L155)
- [`math\lmx_cephes_pdtri`](../../docs/core_catalog/catalog/base_cephes.lmx#L156)
- [`math\lmx_cephes_smirnov`](../../docs/core_catalog/catalog/base_cephes.lmx#L167)
- [`math\lmx_cephes_smirnovi`](../../docs/core_catalog/catalog/base_cephes.lmx#L168)
- [`math\lmx_cephes_stdtr`](../../docs/core_catalog/catalog/base_cephes.lmx#L170)
- [`math\lmx_cephes_stdtri`](../../docs/core_catalog/catalog/base_cephes.lmx#L171)

<a id="purpose-noise"></a>
## Процедурный шум

- [`math\stb_perlin_fbm_noise3`](../../docs/core_catalog/catalog/base_stb.lmx#L556)
- [`math\stb_perlin_noise3`](../../docs/core_catalog/catalog/base_stb.lmx#L557)
- [`math\stb_perlin_noise3_derivatives`](../../docs/core_catalog/catalog/base_stb.lmx#L558)
- [`math\stb_perlin_noise3_seed`](../../docs/core_catalog/catalog/base_stb.lmx#L560)
- [`math\stb_perlin_noise3_wrap_nonpow2`](../../docs/core_catalog/catalog/base_stb.lmx#L561)
- [`math\stb_perlin_ridge_noise3`](../../docs/core_catalog/catalog/base_stb.lmx#L562)
- [`math\stb_perlin_turbulence_noise3`](../../docs/core_catalog/catalog/base_stb.lmx#L563)

<a id="purpose-context"></a>
## Контексты, память и диагностика

- [`math\lmx_cephes_mtherr`](../../docs/core_catalog/catalog/base_cephes.lmx#L146)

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
