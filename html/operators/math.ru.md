# Математические операторы

[Все группы операторов](../operators.ru.md)

Группа: `math`.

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

## Библиотеки

- [Cephes](#library-base-cephes)
- [stb](#library-base-stb)
- [Embedded Artistry libc](#library-bundles-extra-ea-libc)
- [SDL3](#library-platform-extra-sdl3)

<a id="library-base-cephes"></a>
## Cephes

Вещественные элементарные, вероятностные и специальные функции в пространстве имён коллекции. Для каждой функции учитываются область определения и численные ошибки.

[Справка библиотеки](../../docs/core_catalog/bindings/base_cephes.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/base_cephes.lm3) · [Каталог операций](../../docs/core_catalog/catalog/base_cephes.lmx)

### Пример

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

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/base_cephes.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\lmx_cephes_acos`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L12) | `extern double lmx_cephes_acos ( double x )` |
| [`math\lmx_cephes_acosh`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L13) | `extern double lmx_cephes_acosh ( double x )` |
| [`math\lmx_cephes_airy`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L14) | `extern int lmx_cephes_airy ( double x , double * ai , double * aip , double * bi , double * bip )` |
| [`math\lmx_cephes_asin`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L15) | `extern double lmx_cephes_asin ( double x )` |
| [`math\lmx_cephes_asinh`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L16) | `extern double lmx_cephes_asinh ( double xx )` |
| [`math\lmx_cephes_atan`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L17) | `extern double lmx_cephes_atan ( double x )` |
| [`math\lmx_cephes_atan2`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L18) | `extern double lmx_cephes_atan2 ( double y , double x )` |
| [`math\lmx_cephes_atanh`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L19) | `extern double lmx_cephes_atanh ( double x )` |
| [`math\lmx_cephes_bdtr`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L20) | `extern double lmx_cephes_bdtr ( int k , int n , double p )` |
| [`math\lmx_cephes_bdtrc`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L21) | `extern double lmx_cephes_bdtrc ( int k , int n , double p )` |
| [`math\lmx_cephes_bdtri`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L22) | `extern double lmx_cephes_bdtri ( int k , int n , double y )` |
| [`math\lmx_cephes_beta`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L23) | `extern double lmx_cephes_beta ( double a , double b )` |
| [`math\lmx_cephes_btdtr`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L24) | `extern double lmx_cephes_btdtr ( double a , double b , double x )` |
| [`math\lmx_cephes_cabs`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L25) | `extern double lmx_cephes_cabs ( lmx_cephes_complex * z )` |
| [`math\lmx_cephes_cacos`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L26) | `extern void lmx_cephes_cacos ( lmx_cephes_complex * z , lmx_cephes_complex * w )` |
| [`math\lmx_cephes_cacosh`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L27) | `extern void lmx_cephes_cacosh ( lmx_cephes_complex * z , lmx_cephes_complex * w )` |
| [`math\lmx_cephes_cadd`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L28) | `extern void lmx_cephes_cadd ( lmx_cephes_complex * a , lmx_cephes_complex * b , lmx_cephes_complex * c )` |
| [`math\lmx_cephes_casin`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L29) | `extern void lmx_cephes_casin ( lmx_cephes_complex * z , lmx_cephes_complex * w )` |
| [`math\lmx_cephes_casinh`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L30) | `extern void lmx_cephes_casinh ( lmx_cephes_complex * z , lmx_cephes_complex * w )` |
| [`math\lmx_cephes_catan`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L31) | `extern void lmx_cephes_catan ( lmx_cephes_complex * z , lmx_cephes_complex * w )` |
| [`math\lmx_cephes_catanh`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L32) | `extern void lmx_cephes_catanh ( lmx_cephes_complex * z , lmx_cephes_complex * w )` |
| [`math\lmx_cephes_cbrt`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L33) | `extern double lmx_cephes_cbrt ( double x )` |
| [`math\lmx_cephes_ccos`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L34) | `extern void lmx_cephes_ccos ( lmx_cephes_complex * z , lmx_cephes_complex * w )` |
| [`math\lmx_cephes_ccosh`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L35) | `extern void lmx_cephes_ccosh ( lmx_cephes_complex * z , lmx_cephes_complex * w )` |
| [`math\lmx_cephes_ccot`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L36) | `extern void lmx_cephes_ccot ( lmx_cephes_complex * z , lmx_cephes_complex * w )` |
| [`math\lmx_cephes_cdiv`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L37) | `extern void lmx_cephes_cdiv ( lmx_cephes_complex * a , lmx_cephes_complex * b , lmx_cephes_complex * c )` |
| [`math\lmx_cephes_ceil`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L38) | `extern double lmx_cephes_ceil ( double x )` |
| [`math\lmx_cephes_cexp`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L39) | `extern void lmx_cephes_cexp ( lmx_cephes_complex * z , lmx_cephes_complex * w )` |
| [`math\lmx_cephes_chbevl`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L40) | `extern double lmx_cephes_chbevl ( double x , double * array , int n )` |
| [`math\lmx_cephes_chdtr`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L41) | `extern double lmx_cephes_chdtr ( double df , double x )` |
| [`math\lmx_cephes_chdtrc`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L42) | `extern double lmx_cephes_chdtrc ( double df , double x )` |
| [`math\lmx_cephes_chdtri`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L43) | `extern double lmx_cephes_chdtri ( double df , double y )` |
| [`math\lmx_cephes_clog`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L44) | `extern void lmx_cephes_clog ( lmx_cephes_complex * z , lmx_cephes_complex * w )` |
| [`math\lmx_cephes_cmov`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L45) | `extern void lmx_cephes_cmov ( void * a , void * b )` |
| [`math\lmx_cephes_cmul`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L46) | `extern void lmx_cephes_cmul ( lmx_cephes_complex * a , lmx_cephes_complex * b , lmx_cephes_complex * c )` |
| [`math\lmx_cephes_cneg`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L47) | `extern void lmx_cephes_cneg ( lmx_cephes_complex * a )` |
| [`math\lmx_cephes_cos`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L48) | `extern double lmx_cephes_cos ( double x )` |
| [`math\lmx_cephes_cosdg`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L49) | `extern double lmx_cephes_cosdg ( double x )` |
| [`math\lmx_cephes_cosh`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L50) | `extern double lmx_cephes_cosh ( double x )` |
| [`math\lmx_cephes_cosm1`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L51) | `extern double lmx_cephes_cosm1 ( double x )` |
| [`math\lmx_cephes_cot`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L52) | `extern double lmx_cephes_cot ( double x )` |
| [`math\lmx_cephes_cotdg`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L53) | `extern double lmx_cephes_cotdg ( double x )` |
| [`math\lmx_cephes_cpow`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L54) | `extern void lmx_cephes_cpow ( lmx_cephes_complex * a , lmx_cephes_complex * z , lmx_cephes_complex * w )` |
| [`math\lmx_cephes_csin`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L55) | `extern void lmx_cephes_csin ( lmx_cephes_complex * z , lmx_cephes_complex * w )` |
| [`math\lmx_cephes_csinh`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L56) | `extern void lmx_cephes_csinh ( lmx_cephes_complex * z , lmx_cephes_complex * w )` |
| [`math\lmx_cephes_csqrt`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L57) | `extern void lmx_cephes_csqrt ( lmx_cephes_complex * z , lmx_cephes_complex * w )` |
| [`math\lmx_cephes_csub`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L58) | `extern void lmx_cephes_csub ( lmx_cephes_complex * a , lmx_cephes_complex * b , lmx_cephes_complex * c )` |
| [`math\lmx_cephes_ctan`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L59) | `extern void lmx_cephes_ctan ( lmx_cephes_complex * z , lmx_cephes_complex * w )` |
| [`math\lmx_cephes_ctanh`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L60) | `extern void lmx_cephes_ctanh ( lmx_cephes_complex * z , lmx_cephes_complex * w )` |
| [`math\lmx_cephes_drand`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L61) | `extern int lmx_cephes_drand ( double * a )` |
| [`math\lmx_cephes_erf`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L62) | `extern double lmx_cephes_erf ( double x )` |
| [`math\lmx_cephes_erfc`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L63) | `extern double lmx_cephes_erfc ( double a )` |
| [`math\lmx_cephes_exp`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L64) | `extern double lmx_cephes_exp ( double x )` |
| [`math\lmx_cephes_exp10`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L65) | `extern double lmx_cephes_exp10 ( double x )` |
| [`math\lmx_cephes_exp2`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L66) | `extern double lmx_cephes_exp2 ( double x )` |
| [`math\lmx_cephes_expm1`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L67) | `extern double lmx_cephes_expm1 ( double x )` |
| [`math\lmx_cephes_expx2`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L68) | `extern double lmx_cephes_expx2 ( double x , int sign )` |
| [`math\lmx_cephes_fabs`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L69) | `extern double lmx_cephes_fabs ( double x )` |
| [`math\lmx_cephes_fdtr`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L70) | `extern double lmx_cephes_fdtr ( int ia , int ib , double x )` |
| [`math\lmx_cephes_fdtrc`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L71) | `extern double lmx_cephes_fdtrc ( int ia , int ib , double x )` |
| [`math\lmx_cephes_fdtri`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L72) | `extern double lmx_cephes_fdtri ( int ia , int ib , double y )` |
| [`math\lmx_cephes_floor`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L73) | `extern double lmx_cephes_floor ( double x )` |
| [`math\lmx_cephes_frexp`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L74) | `extern double lmx_cephes_frexp ( double x , int * pw2 )` |
| [`math\lmx_cephes_gamma`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L75) | `extern double lmx_cephes_gamma ( double x )` |
| [`math\lmx_cephes_gdtr`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L76) | `extern double lmx_cephes_gdtr ( double a , double b , double x )` |
| [`math\lmx_cephes_gdtrc`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L77) | `extern double lmx_cephes_gdtrc ( double a , double b , double x )` |
| [`math\lmx_cephes_hyp2f0`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L78) | `extern double lmx_cephes_hyp2f0 ( double a , double b , double x , int type , double * err )` |
| [`math\lmx_cephes_hyp2f1`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L79) | `extern double lmx_cephes_hyp2f1 ( double a , double b , double c , double x )` |
| [`math\lmx_cephes_hyperg`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L80) | `extern double lmx_cephes_hyperg ( double a , double b , double x )` |
| [`math\lmx_cephes_hypot`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L81) | `extern double lmx_cephes_hypot ( double x , double y )` |
| [`math\lmx_cephes_i0`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L82) | `extern double lmx_cephes_i0 ( double x )` |
| [`math\lmx_cephes_i0e`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L83) | `extern double lmx_cephes_i0e ( double x )` |
| [`math\lmx_cephes_i1`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L84) | `extern double lmx_cephes_i1 ( double x )` |
| [`math\lmx_cephes_i1e`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L85) | `extern double lmx_cephes_i1e ( double x )` |
| [`math\lmx_cephes_igam`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L86) | `extern double lmx_cephes_igam ( double a , double x )` |
| [`math\lmx_cephes_igamc`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L87) | `extern double lmx_cephes_igamc ( double a , double x )` |
| [`math\lmx_cephes_igami`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L88) | `extern double lmx_cephes_igami ( double a , double y0 )` |
| [`math\lmx_cephes_incbet`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L89) | `extern double lmx_cephes_incbet ( double aa , double bb , double xx )` |
| [`math\lmx_cephes_incbi`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L90) | `extern double lmx_cephes_incbi ( double aa , double bb , double yy0 )` |
| [`math\lmx_cephes_isfinite`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L91) | `extern int lmx_cephes_isfinite ( double x )` |
| [`math\lmx_cephes_isnan`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L92) | `extern int lmx_cephes_isnan ( double x )` |
| [`math\lmx_cephes_iv`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L93) | `extern double lmx_cephes_iv ( double v , double x )` |
| [`math\lmx_cephes_j0`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L94) | `extern double lmx_cephes_j0 ( double x )` |
| [`math\lmx_cephes_j1`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L95) | `extern double lmx_cephes_j1 ( double x )` |
| [`math\lmx_cephes_jn`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L96) | `extern double lmx_cephes_jn ( int n , double x )` |
| [`math\lmx_cephes_jv`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L97) | `extern double lmx_cephes_jv ( double n , double x )` |
| [`math\lmx_cephes_k0`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L98) | `extern double lmx_cephes_k0 ( double x )` |
| [`math\lmx_cephes_k0e`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L99) | `extern double lmx_cephes_k0e ( double x )` |
| [`math\lmx_cephes_k1`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L100) | `extern double lmx_cephes_k1 ( double x )` |
| [`math\lmx_cephes_k1e`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L101) | `extern double lmx_cephes_k1e ( double x )` |
| [`math\lmx_cephes_kn`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L102) | `extern double lmx_cephes_kn ( int nn , double x )` |
| [`math\lmx_cephes_kolmogi`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L103) | `extern double lmx_cephes_kolmogi ( double p )` |
| [`math\lmx_cephes_kolmogorov`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L104) | `extern double lmx_cephes_kolmogorov ( double y )` |
| [`math\lmx_cephes_lbeta`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L105) | `extern double lmx_cephes_lbeta ( double a , double b )` |
| [`math\lmx_cephes_ldexp`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L106) | `extern double lmx_cephes_ldexp ( double x , int pw2 )` |
| [`math\lmx_cephes_lgam`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L107) | `extern double lmx_cephes_lgam ( double x )` |
| [`math\lmx_cephes_log`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L108) | `extern double lmx_cephes_log ( double x )` |
| [`math\lmx_cephes_log10`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L109) | `extern double lmx_cephes_log10 ( double x )` |
| [`math\lmx_cephes_log1p`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L110) | `extern double lmx_cephes_log1p ( double x )` |
| [`math\lmx_cephes_log2`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L111) | `extern double lmx_cephes_log2 ( double x )` |
| [`math\lmx_cephes_mtherr`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L112) | `extern int lmx_cephes_mtherr ( char * name , int code )` |
| [`math\lmx_cephes_nbdtr`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L113) | `extern double lmx_cephes_nbdtr ( int k , int n , double p )` |
| [`math\lmx_cephes_nbdtrc`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L114) | `extern double lmx_cephes_nbdtrc ( int k , int n , double p )` |
| [`math\lmx_cephes_nbdtri`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L115) | `extern double lmx_cephes_nbdtri ( int k , int n , double p )` |
| [`math\lmx_cephes_ndtr`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L116) | `extern double lmx_cephes_ndtr ( double a )` |
| [`math\lmx_cephes_ndtri`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L117) | `extern double lmx_cephes_ndtri ( double y0 )` |
| [`math\lmx_cephes_onef2`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L118) | `extern double lmx_cephes_onef2 ( double a , double b , double c , double x , double * err )` |
| [`math\lmx_cephes_p1evl`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L119) | `extern double lmx_cephes_p1evl ( double x , double * coef , int N )` |
| [`math\lmx_cephes_pdtr`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L120) | `extern double lmx_cephes_pdtr ( int k , double m )` |
| [`math\lmx_cephes_pdtrc`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L121) | `extern double lmx_cephes_pdtrc ( int k , double m )` |
| [`math\lmx_cephes_pdtri`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L122) | `extern double lmx_cephes_pdtri ( int k , double y )` |
| [`math\lmx_cephes_polevl`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L123) | `extern double lmx_cephes_polevl ( double x , double * coef , int N )` |
| [`math\lmx_cephes_pow`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L124) | `extern double lmx_cephes_pow ( double x , double y )` |
| [`math\lmx_cephes_powi`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L125) | `extern double lmx_cephes_powi ( double x , int nn )` |
| [`math\lmx_cephes_psi`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L126) | `extern double lmx_cephes_psi ( double x )` |
| [`math\lmx_cephes_radian`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L127) | `extern double lmx_cephes_radian ( double d , double m , double s )` |
| [`math\lmx_cephes_round`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L128) | `extern double lmx_cephes_round ( double x )` |
| [`math\lmx_cephes_signbit`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L129) | `extern int lmx_cephes_signbit ( double x )` |
| [`math\lmx_cephes_sin`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L130) | `extern double lmx_cephes_sin ( double x )` |
| [`math\lmx_cephes_sindg`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L131) | `extern double lmx_cephes_sindg ( double x )` |
| [`math\lmx_cephes_sinh`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L132) | `extern double lmx_cephes_sinh ( double x )` |
| [`math\lmx_cephes_smirnov`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L133) | `extern double lmx_cephes_smirnov ( int n , double e )` |
| [`math\lmx_cephes_smirnovi`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L134) | `extern double lmx_cephes_smirnovi ( int n , double p )` |
| [`math\lmx_cephes_sqrt`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L135) | `extern double lmx_cephes_sqrt ( double x )` |
| [`math\lmx_cephes_stdtr`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L136) | `extern double lmx_cephes_stdtr ( int k , double t )` |
| [`math\lmx_cephes_stdtri`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L137) | `extern double lmx_cephes_stdtri ( int k , double p )` |
| [`math\lmx_cephes_struve`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L138) | `extern double lmx_cephes_struve ( double v , double x )` |
| [`math\lmx_cephes_tan`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L139) | `extern double lmx_cephes_tan ( double x )` |
| [`math\lmx_cephes_tandg`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L140) | `extern double lmx_cephes_tandg ( double x )` |
| [`math\lmx_cephes_tanh`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L141) | `extern double lmx_cephes_tanh ( double x )` |
| [`math\lmx_cephes_threef0`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L142) | `extern double lmx_cephes_threef0 ( double a , double b , double c , double x , double * err )` |
| [`math\lmx_cephes_y0`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L143) | `extern double lmx_cephes_y0 ( double x )` |
| [`math\lmx_cephes_y1`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L144) | `extern double lmx_cephes_y1 ( double x )` |
| [`math\lmx_cephes_yn`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L145) | `extern double lmx_cephes_yn ( int n , double x )` |
| [`math\lmx_cephes_yv`](../../third_party/lmx_c99_compact/include/lmx_cephes.h#L146) | `extern double lmx_cephes_yv ( double v , double x )` |

<a id="library-base-stb"></a>
## stb

Утилиты для изображений, текста, геометрии и вспомогательных задач с отдельными макросами реализации. Адаптер следует правилам реализации и владения своего заголовка.

[Справка библиотеки](../../docs/core_catalog/bindings/base_stb.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/base_stb.lm3) · [Каталог операций](../../docs/core_catalog/catalog/base_stb.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\stb_perlin_fbm_noise3`](../../third_party/lmx_c99_compact/vendor/stb/stb_perlin.h#L121) | `extern float stb_perlin_fbm_noise3 ( float x , float y , float z , float lacunarity , float gain , int octaves )` |
| [`math\stb_perlin_noise3`](../../third_party/lmx_c99_compact/vendor/stb/stb_perlin.h#L111) | `extern float stb_perlin_noise3 ( float x , float y , float z , int x_wrap , int y_wrap , int z_wrap )` |
| [`math\stb_perlin_noise3_derivatives`](../../third_party/lmx_c99_compact/vendor/stb/stb_perlin.h#L119) | `extern float stb_perlin_noise3_derivatives ( float x , float y , float z , int x_wrap , int y_wrap , int z_wrap , int seed , float * dx , float * dy , float * dz )` |
| [`math\stb_perlin_noise3_seed`](../../third_party/lmx_c99_compact/vendor/stb/stb_perlin.h#L117) | `extern float stb_perlin_noise3_seed ( float x , float y , float z , int x_wrap , int y_wrap , int z_wrap , int seed )` |
| [`math\stb_perlin_noise3_wrap_nonpow2`](../../third_party/lmx_c99_compact/vendor/stb/stb_perlin.h#L118) | `extern float stb_perlin_noise3_wrap_nonpow2 ( float x , float y , float z , int x_wrap , int y_wrap , int z_wrap , unsigned char seed )` |
| [`math\stb_perlin_ridge_noise3`](../../third_party/lmx_c99_compact/vendor/stb/stb_perlin.h#L120) | `extern float stb_perlin_ridge_noise3 ( float x , float y , float z , float lacunarity , float gain , float offset , int octaves )` |
| [`math\stb_perlin_turbulence_noise3`](../../third_party/lmx_c99_compact/vendor/stb/stb_perlin.h#L122) | `extern float stb_perlin_turbulence_noise3 ( float x , float y , float z , float lacunarity , float gain , int octaves )` |

<a id="library-bundles-extra-ea-libc"></a>
## Embedded Artistry libc

Переносимые libc-подобные операции в пространстве имён lmx_ea_, без конфликтов с libc системы. Операции памяти, потоков и форматирования сохраняют собственные правила владения.

[Справка библиотеки](../../docs/core_catalog/bindings/bundles_extra_ea_libc.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3) · [Каталог операций](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx)

### Пример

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

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/bundles_extra_ea_libc.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\lmx_ea_abs`](../../third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L64) | `int lmx_ea_abs ( int value )` |
| [`math\lmx_ea_div`](../../third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L68) | `div_t lmx_ea_div ( int a , int b )` |
| [`math\lmx_ea_fabs`](../../third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L81) | `double lmx_ea_fabs ( double value )` |
| [`math\lmx_ea_fabsf`](../../third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L80) | `float lmx_ea_fabsf ( float value )` |
| [`math\lmx_ea_fls`](../../third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L77) | `int lmx_ea_fls ( int value )` |
| [`math\lmx_ea_flsl`](../../third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L78) | `int lmx_ea_flsl ( long value )` |
| [`math\lmx_ea_flsll`](../../third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L79) | `int lmx_ea_flsll ( long long value )` |
| [`math\lmx_ea_imaxabs`](../../third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L67) | `intmax_t lmx_ea_imaxabs ( intmax_t value )` |
| [`math\lmx_ea_imaxdiv`](../../third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L71) | `imaxdiv_t lmx_ea_imaxdiv ( intmax_t a , intmax_t b )` |
| [`math\lmx_ea_labs`](../../third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L65) | `long lmx_ea_labs ( long value )` |
| [`math\lmx_ea_ldiv`](../../third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L69) | `ldiv_t lmx_ea_ldiv ( long a , long b )` |
| [`math\lmx_ea_llabs`](../../third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L66) | `long long lmx_ea_llabs ( long long value )` |
| [`math\lmx_ea_lldiv`](../../third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L70) | `lldiv_t lmx_ea_lldiv ( long long a , long long b )` |

<a id="library-platform-extra-sdl3"></a>
## SDL3

Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки.

[Справка библиотеки](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) · [Каталог операций](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx)

### Пример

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

- SDL\_sqrt is a utility function and does not require SDL\_Init; the native library must still be admitted for the selected platform profile.

В проверке примера ожидается: `9.0`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

#### `SDL3/SDL_bits.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\SDL_HasExactlyOneBitSet32`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_bits.h#L132) | Determine if a unsigned 32-bit value has exactly one bit set. `SDL_FORCE_INLINE bool SDL_HasExactlyOneBitSet32 ( Uint32 x )` |
| [`math\SDL_MostSignificantBitIndex32`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_bits.h#L65) | Get the index of the most significant (set) bit in a 32-bit number. `SDL_FORCE_INLINE int SDL_MostSignificantBitIndex32 ( Uint32 x )` |

#### `SDL3/SDL_stdinc.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\SDL_abs`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2121) | Compute the absolute value of \`x\`. `extern SDL_DECLSPEC int SDLCALL SDL_abs ( int x )` |
| [`math\SDL_acos`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4523) | Compute the arc cosine of \`x\`. `extern SDL_DECLSPEC double SDLCALL SDL_acos ( double x )` |
| [`math\SDL_acosf`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4553) | Compute the arc cosine of \`x\`. `extern SDL_DECLSPEC float SDLCALL SDL_acosf ( float x )` |
| [`math\SDL_asin`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4583) | Compute the arc sine of \`x\`. `extern SDL_DECLSPEC double SDLCALL SDL_asin ( double x )` |
| [`math\SDL_asinf`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4613) | Compute the arc sine of \`x\`. `extern SDL_DECLSPEC float SDLCALL SDL_asinf ( float x )` |
| [`math\SDL_atan`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4645) | Compute the arc tangent of \`x\`. `extern SDL_DECLSPEC double SDLCALL SDL_atan ( double x )` |
| [`math\SDL_atan2`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4713) | Compute the arc tangent of \`y / x\`, using the signs of x and y to adjust the result's quadrant. `extern SDL_DECLSPEC double SDLCALL SDL_atan2 ( double y , double x )` |
| [`math\SDL_atan2f`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4749) | Compute the arc tangent of \`y / x\`, using the signs of x and y to adjust the result's quadrant. `extern SDL_DECLSPEC float SDLCALL SDL_atan2f ( float y , float x )` |
| [`math\SDL_atanf`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4677) | Compute the arc tangent of \`x\`. `extern SDL_DECLSPEC float SDLCALL SDL_atanf ( float x )` |
| [`math\SDL_ceil`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4777) | Compute the ceiling of \`x\`. `extern SDL_DECLSPEC double SDLCALL SDL_ceil ( double x )` |
| [`math\SDL_ceilf`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4805) | Compute the ceiling of \`x\`. `extern SDL_DECLSPEC float SDLCALL SDL_ceilf ( float x )` |
| [`math\SDL_copysign`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4831) | Copy the sign of one floating-point value to another. `extern SDL_DECLSPEC double SDLCALL SDL_copysign ( double x , double y )` |
| [`math\SDL_copysignf`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4857) | Copy the sign of one floating-point value to another. `extern SDL_DECLSPEC float SDLCALL SDL_copysignf ( float x , float y )` |
| [`math\SDL_cos`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4885) | Compute the cosine of \`x\`. `extern SDL_DECLSPEC double SDLCALL SDL_cos ( double x )` |
| [`math\SDL_cosf`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4913) | Compute the cosine of \`x\`. `extern SDL_DECLSPEC float SDLCALL SDL_cosf ( float x )` |
| [`math\SDL_exp`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4945) | Compute the exponential of \`x\`. `extern SDL_DECLSPEC double SDLCALL SDL_exp ( double x )` |
| [`math\SDL_expf`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4977) | Compute the exponential of \`x\`. `extern SDL_DECLSPEC float SDLCALL SDL_expf ( float x )` |
| [`math\SDL_fabs`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4998) | Compute the absolute value of \`x\` `extern SDL_DECLSPEC double SDLCALL SDL_fabs ( double x )` |
| [`math\SDL_fabsf`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5019) | Compute the absolute value of \`x\` `extern SDL_DECLSPEC float SDLCALL SDL_fabsf ( float x )` |
| [`math\SDL_floor`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5047) | Compute the floor of \`x\`. `extern SDL_DECLSPEC double SDLCALL SDL_floor ( double x )` |
| [`math\SDL_floorf`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5075) | Compute the floor of \`x\`. `extern SDL_DECLSPEC float SDLCALL SDL_floorf ( float x )` |
| [`math\SDL_fmod`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5163) | `extern SDL_DECLSPEC double SDLCALL SDL_fmod ( double x , double y )` |
| [`math\SDL_fmodf`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5193) | `extern SDL_DECLSPEC float SDLCALL SDL_fmodf ( float x , float y )` |
| [`math\SDL_isinf`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5207) | `extern SDL_DECLSPEC int SDLCALL SDL_isinf ( double x )` |
| [`math\SDL_isinff`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5221) | `extern SDL_DECLSPEC int SDLCALL SDL_isinff ( float x )` |
| [`math\SDL_isnan`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5235) | `extern SDL_DECLSPEC int SDLCALL SDL_isnan ( double x )` |
| [`math\SDL_isnanf`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5249) | `extern SDL_DECLSPEC int SDLCALL SDL_isnanf ( float x )` |
| [`math\SDL_log`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5279) | Compute the natural logarithm of \`x\`. `extern SDL_DECLSPEC double SDLCALL SDL_log ( double x )` |
| [`math\SDL_log10`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5338) | Compute the base-10 logarithm of \`x\`. `extern SDL_DECLSPEC double SDLCALL SDL_log10 ( double x )` |
| [`math\SDL_log10f`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5368) | Compute the base-10 logarithm of \`x\`. `extern SDL_DECLSPEC float SDLCALL SDL_log10f ( float x )` |
| [`math\SDL_logf`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5308) | Compute the natural logarithm of \`x\`. `extern SDL_DECLSPEC float SDLCALL SDL_logf ( float x )` |
| [`math\SDL_lround`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5559) | Round \`x\` to the nearest integer representable as a long `extern SDL_DECLSPEC long SDLCALL SDL_lround ( double x )` |
| [`math\SDL_lroundf`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5588) | Round \`x\` to the nearest integer representable as a long `extern SDL_DECLSPEC long SDLCALL SDL_lroundf ( float x )` |
| [`math\SDL_modf`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5388) | Split \`x\` into integer and fractional parts `extern SDL_DECLSPEC double SDLCALL SDL_modf ( double x , double * y )` |
| [`math\SDL_modff`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5408) | Split \`x\` into integer and fractional parts `extern SDL_DECLSPEC float SDLCALL SDL_modff ( float x , float * y )` |
| [`math\SDL_pow`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5440) | Raise \`x\` to the power \`y\` `extern SDL_DECLSPEC double SDLCALL SDL_pow ( double x , double y )` |
| [`math\SDL_powf`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5472) | Raise \`x\` to the power \`y\` `extern SDL_DECLSPEC float SDLCALL SDL_powf ( float x , float y )` |
| [`math\SDL_round`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5501) | Round \`x\` to the nearest integer. `extern SDL_DECLSPEC double SDLCALL SDL_round ( double x )` |
| [`math\SDL_roundf`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5530) | Round \`x\` to the nearest integer. `extern SDL_DECLSPEC float SDLCALL SDL_roundf ( float x )` |
| [`math\SDL_scalbn`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5613) | Scale \`x\` by an integer power of two. `extern SDL_DECLSPEC double SDLCALL SDL_scalbn ( double x , int n )` |
| [`math\SDL_scalbnf`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5638) | Scale \`x\` by an integer power of two. `extern SDL_DECLSPEC float SDLCALL SDL_scalbnf ( float x , int n )` |
| [`math\SDL_sin`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5666) | Compute the sine of \`x\`. `extern SDL_DECLSPEC double SDLCALL SDL_sin ( double x )` |
| [`math\SDL_sinf`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5694) | Compute the sine of \`x\`. `extern SDL_DECLSPEC float SDLCALL SDL_sinf ( float x )` |
| [`math\SDL_size_add_check_overflow`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L6134) | Add two integers, checking for overflow. `SDL_FORCE_INLINE bool SDL_size_add_check_overflow ( size_t a , size_t b , size_t * ret )` |
| [`math\SDL_size_add_check_overflow_builtin`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L6147) | `SDL_FORCE_INLINE bool SDL_size_add_check_overflow_builtin ( size_t a , size_t b , size_t * ret )` |
| [`math\SDL_size_mul_check_overflow`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L6095) | Multiply two integers, checking for overflow. `SDL_FORCE_INLINE bool SDL_size_mul_check_overflow ( size_t a , size_t b , size_t * ret )` |
| [`math\SDL_size_mul_check_overflow_builtin`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L6109) | `SDL_FORCE_INLINE bool SDL_size_mul_check_overflow_builtin ( size_t a , size_t b , size_t * ret )` |
| [`math\SDL_sqrt`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5720) | Compute the square root of \`x\`. `extern SDL_DECLSPEC double SDLCALL SDL_sqrt ( double x )` |
| [`math\SDL_sqrtf`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5746) | Compute the square root of \`x\`. `extern SDL_DECLSPEC float SDLCALL SDL_sqrtf ( float x )` |
| [`math\SDL_tan`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5776) | Compute the tangent of \`x\`. `extern SDL_DECLSPEC double SDLCALL SDL_tan ( double x )` |
| [`math\SDL_tanf`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5806) | Compute the tangent of \`x\`. `extern SDL_DECLSPEC float SDLCALL SDL_tanf ( float x )` |
| [`math\SDL_trunc`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5104) | Truncate \`x\` to an integer. `extern SDL_DECLSPEC double SDLCALL SDL_trunc ( double x )` |
| [`math\SDL_truncf`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5133) | Truncate \`x\` to an integer. `extern SDL_DECLSPEC float SDLCALL SDL_truncf ( float x )` |

[Все группы операторов](../operators.ru.md)
