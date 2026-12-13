# science_extra:erfa — справка по методам

Закреплённая версия исходников: `2.0.1`. Лицензия: BSD-3-Clause (уведомление для кода, производного от ERFA/SOFA, сохранено).

<a id="example"></a>
## Пример на LMX · `eraAnp`

Угол −0,1 радиана нужно записать в пределах одного оборота, начиная с нуля.

```lm2
PositiveAngle:
    return: double
    run:
        double: radians := -0.1
        return: astro\erfa\eraAnp(radians)
```

Добавив полный оборот, получаем примерно 6,183 радиана. Направление при этом сохраняется.

[`eraAnp`](#method-capi_d75e5c4f7bf302fb)

## Практические примеры

- [Календарная дата и юлианский день](#scenario-more_science_calendar_julian_day)

## Примеры вызовов

[`eraAnpm`](#worked-capi_f8c98d4361137977) · [`eraEpb`](#worked-capi_cff463e139ba6d73) · [`eraEpj`](#worked-capi_2d019c8fcddcccef) · [`eraEpv00`](#worked-capi_a181ee2fab5178d3)

[`eraFad03`](#worked-capi_22047e155dbb40be) · [`eraFk5hip`](#worked-capi_8e7131031ffefe61) · [`eraS00a`](#worked-capi_0afe551e5626306b)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

<a id="method-capi_bde448c0023b3706"></a>
## `eraA2af`

VectorMatrix/AngleOps

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ndp` | `int` | [in] Точность представления результата (см. примечание 1 в исходнике) |
| `angle` | `double` | [in] Угол в радианах |
| `sign` | `@char` | [out] Знак: '+' или '-' |
| `idmsf` | `@[]int` | [out] Градусы, угловые минуты, угловые секунды и дробная часть |

```c
void eraA2af ( int ndp , double angle , char * sign , int idmsf [ 4 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`eraA2af`](../astro.lm2#L3657):**

```lm2
astro\erfa\eraA2af(input_ndp input_angle input_sign input_idmsf)
```

**Реализация C:** [a2af.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fa2af.c&lang=ru#line-4)

Источник: [erfa.h:442](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-442) · [Адаптер LMX: astro.lm2:3646](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3646) · [erfa.h:443](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-443) · [Адаптер LMX: astro.lm2:3646](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3646) · [a2af.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fa2af.c&lang=ru#line-14) · [a2af.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fa2af.c&lang=ru#line-18) · [a2af.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fa2af.c&lang=ru#line-13) · [a2af.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fa2af.c&lang=ru#line-17)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_3ea308b92df3baa5"></a>
## `eraA2tf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ndp` | `int` | [in] Точность представления результата (см. примечание 1 в исходнике) |
| `angle` | `double` | [in] Угол в радианах |
| `sign` | `@char` | [out] Знак: '+' или '-' |
| `ihmsf` | `@[]int` | [out] Часы, минуты, секунды и дробная часть |

```c
void eraA2tf ( int ndp , double angle , char * sign , int ihmsf [ 4 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`eraA2tf`](../astro.lm2#L3671):**

```lm2
astro\erfa\eraA2tf(input_ndp input_angle input_sign input_ihmsf)
```

**Реализация C:** [a2tf.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fa2tf.c&lang=ru#line-4)

Источник: [erfa.h:444](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-444) · [Адаптер LMX: astro.lm2:3661](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3661) · [a2tf.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fa2tf.c&lang=ru#line-14) · [a2tf.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fa2tf.c&lang=ru#line-18) · [a2tf.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fa2tf.c&lang=ru#line-13) · [a2tf.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fa2tf.c&lang=ru#line-17)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_ff365e3a0423b5da"></a>
## `eraAb`

Астрономия/Астрометрия

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pnat` | `@[]double` | [in] Естественное направление на источник (единичный вектор) |
| `v` | `@[]double` | [in] Барицентрическая скорость наблюдателя в единицах скорости света c |
| `s` | `double` | [in] Расстояние между Солнцем и наблюдателем (а.е.) |
| `bm1` | `double` | [in] Величина sqrt(1-\|v\|^2), обратная фактору Лоренца |
| `ppr` | `@[]double` | [out] Собственное направление на источник (единичный вектор) |

```c
void eraAb ( double pnat [ 3 ] , double v [ 3 ] , double s , double bm1 , double ppr [ 3 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`eraAb`](../astro.lm2#L1023):**

```lm2
astro\erfa\eraAb(input_pnat input_v input_s input_bm1 input_ppr)
```

**Реализация C:** [ab.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fab.c&lang=ru#line-4)

Источник: [erfa.h:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-60) · [Адаптер LMX: astro.lm2:1010](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1010) · [erfa.h:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-61) · [Адаптер LMX: astro.lm2:1010](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1010) · [ab.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fab.c&lang=ru#line-18) · [ab.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fab.c&lang=ru#line-15) · [ab.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fab.c&lang=ru#line-21) · [ab.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fab.c&lang=ru#line-17) · [ab.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fab.c&lang=ru#line-16)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_f1f961242d064650"></a>
## `eraAe2hd`

Astronomy/HorizonEquatorial

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `az` | `double` | [in] Азимут (радианы) |
| `el` | `double` | [in] Высота над горизонтом (также называется углом возвышения; радианы) |
| `phi` | `double` | [in] Широта места наблюдения (радианы) |
| `ha` | `@double` | [out] Часовой угол (местный; радианы) |
| `dec` | `@double` | [out] Склонение (радианы) |

```c
void eraAe2hd ( double az , double el , double phi , double * ha , double * dec )
```

**Нативный результат:** `void`.

**Форма вызова [`eraAe2hd`](../astro.lm2#L2793):**

```lm2
astro\erfa\eraAe2hd(input_az input_el input_phi input_ha input_dec)
```

**Реализация C:** [ae2hd.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fae2hd.c&lang=ru#line-3)

Источник: [erfa.h:423](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-423) · [Адаптер LMX: astro.lm2:2780](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2780) · [erfa.h:424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-424) · [Адаптер LMX: astro.lm2:2780](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2780) · [ae2hd.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fae2hd.c&lang=ru#line-14) · [ae2hd.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fae2hd.c&lang=ru#line-20) · [ae2hd.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fae2hd.c&lang=ru#line-15) · [ae2hd.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fae2hd.c&lang=ru#line-19) · [ae2hd.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fae2hd.c&lang=ru#line-16)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_4129ce2fef72493d"></a>
## `eraAf2a`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `char` | [in] Знак: '-' означает отрицательное значение, любой другой — положительное |
| `ideg` | `int` | [in] Градусы |
| `iamin` | `int` | [in] Угловые минуты |
| `asec` | `double` | [in] Угловые секунды |
| `rad` | `@double` | [out] Угол в радианах |

**Тип результата LMX:** `int`.

```c
int eraAf2a ( char s , int ideg , int iamin , double asec , double * rad )
```

**Нативный результат:** `int`.

**Форма вызова [`eraAf2a`](../astro.lm2#L589):**

```lm2
astro\erfa\eraAf2a(input_s input_ideg input_iamin input_asec input_rad)
```

**Реализация C:** [af2a.c:5](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Faf2a.c&lang=ru#line-5)

Источник: [erfa.h:445](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-445) · [Адаптер LMX: astro.lm2:576](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-576) · [af2a.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Faf2a.c&lang=ru#line-17) · [af2a.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Faf2a.c&lang=ru#line-16) · [af2a.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Faf2a.c&lang=ru#line-15) · [af2a.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Faf2a.c&lang=ru#line-20) · [af2a.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Faf2a.c&lang=ru#line-14)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_d75e5c4f7bf302fb"></a>
## `eraAnp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `double` | [in] Угол (радианы) |

**Тип результата LMX:** `double`.

```c
double eraAnp ( double a )
```

**Нативный результат:** `double`.

**Пример LMX:**

```lm2
astro\erfa\eraAnp(-0.1)
```

Ожидаемый результат — `6.183185307179587`.

**Форма вызова [`eraAnp`](../astro.lm2#L12):**

```lm2
astro\erfa\eraAnp(input_a)
```

**Реализация C:** [anp.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fanp.c&lang=ru#line-4)

Источник: [erfa.h:446](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-446) · [Адаптер LMX: astro.lm2:7](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-7) · [anp.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fanp.c&lang=ru#line-13)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_f8c98d4361137977"></a>
## `eraAnpm`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `double` | [in] Угол (радианы) |

**Тип результата LMX:** `double`.

```c
double eraAnpm ( double a )
```

**Нативный результат:** `double`.

**Форма вызова [`eraAnpm`](../astro.lm2#L17):**

```lm2
astro\erfa\eraAnpm(input_a)
```

<a id="worked-capi_f8c98d4361137977"></a>
**Пример на LMX · `eraAnpm`**

Измерим отклонение результата `eraAnpm` от опорного значения `reference`.

```lm2
double: observed := astro\erfa\eraAnpm(a)
double: difference := observed - reference
```

Знак разности показывает направление отклонения. Например, для 2,5 и 2 получим 0,5.

**Реализация C:** [anpm.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fanpm.c&lang=ru#line-4)

Источник: [erfa.h:447](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-447) · [Адаптер LMX: astro.lm2:7](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-7) · [anpm.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fanpm.c&lang=ru#line-13)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_9641288de014e81e"></a>
## `eraApcg`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `date1` | `double` | [in] Первая часть юлианской даты по шкале TDB; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |
| `date2` | `double` | [in] Вторая часть юлианской даты по шкале TDB; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |
| `ebpv` | `@[][3]double` | [in] Барицентрические положение и скорость Земли (а.е., а.е./сут) |
| `ehp` | `@[]double` | [in] Гелиоцентрическое положение Земли (а.е.) |
| `astrom` | `@eraASTROM` | [out] Астрометрические параметры, не зависящие от конкретной звезды |

```c
void eraApcg ( double date1 , double date2 , double ebpv [ 2 ] [ 3 ] , double ehp [ 3 ] , eraASTROM * astrom )
```

**Нативный результат:** `void`.

**Форма вызова [`eraApcg`](../astro.lm2#L1410):**

```lm2
astro\erfa\eraApcg(input_date1 input_date2 input_ebpv input_ehp input_astrom)
```

**Реализация C:** [apcg.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapcg.c&lang=ru#line-3)

Источник: [erfa.h:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-63) · [Адаптер LMX: astro.lm2:1398](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1398) · [apcg.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapcg.c&lang=ru#line-26) · [apcg.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapcg.c&lang=ru#line-20) · [apcg.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapcg.c&lang=ru#line-21) · [apcg.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapcg.c&lang=ru#line-22) · [apcg.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapcg.c&lang=ru#line-23)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_c18a7e65781cbb04"></a>
## `eraApcg13`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `date1` | `double` | [in] Первая часть юлианской даты по шкале TDB; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |
| `date2` | `double` | [in] Вторая часть юлианской даты по шкале TDB; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |
| `astrom` | `@eraASTROM` | [out] Астрометрические параметры, не зависящие от конкретной звезды |

```c
void eraApcg13 ( double date1 , double date2 , eraASTROM * astrom )
```

**Нативный результат:** `void`.

**Форма вызова [`eraApcg13`](../astro.lm2#L3429):**

```lm2
astro\erfa\eraApcg13(input_date1 input_date2 input_astrom)
```

**Реализация C:** [apcg13.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapcg13.c&lang=ru#line-3)

Источник: [erfa.h:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-66) · [Адаптер LMX: astro.lm2:3421](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3421) · [apcg13.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapcg13.c&lang=ru#line-23) · [apcg13.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapcg13.c&lang=ru#line-19) · [apcg13.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapcg13.c&lang=ru#line-20)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_b1ce12b61a28f528"></a>
## `eraApci`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `date1` | `double` | [in] Первая часть юлианской даты по шкале TDB; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |
| `date2` | `double` | [in] Вторая часть юлианской даты по шкале TDB; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |
| `ebpv` | `@[][3]double` | [in] Барицентрические положение и скорость Земли (а.е., а.е./сут) |
| `ehp` | `@[]double` | [in] Гелиоцентрическое положение Земли (а.е.) |
| `x` | `double` | [in] Компоненты X,Y небесного промежуточного полюса CIP (компоненты единичного вектора); 1-й параметр группы `x, y` |
| `y` | `double` | [in] Компоненты X,Y небесного промежуточного полюса CIP (компоненты единичного вектора); 2-й параметр группы `x, y` |
| `s` | `double` | [in] Локатор s небесного промежуточного начала CIO (радианы) |
| `astrom` | `@eraASTROM` | [out] Астрометрические параметры, не зависящие от конкретной звезды |

```c
void eraApci ( double date1 , double date2 , double ebpv [ 2 ] [ 3 ] , double ehp [ 3 ] , double x , double y , double s , eraASTROM * astrom )
```

**Нативный результат:** `void`.

**Форма вызова [`eraApci`](../astro.lm2#L1393):**

```lm2
astro\erfa\eraApci(input_date1 input_date2 input_ebpv input_ehp input_x input_y input_s input_astrom)
```

**Реализация C:** [apci.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapci.c&lang=ru#line-3)

Источник: [erfa.h:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-67) · [Адаптер LMX: astro.lm2:1375](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1375) · [apci.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapci.c&lang=ru#line-30) · [apci.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapci.c&lang=ru#line-22) · [apci.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapci.c&lang=ru#line-23) · [apci.c:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapci.c&lang=ru#line-24) · [apci.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapci.c&lang=ru#line-25) · [apci.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapci.c&lang=ru#line-27) · [apci.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapci.c&lang=ru#line-26)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_f752eef5efb3ff57"></a>
## `eraApci13`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `date1` | `double` | [in] Первая часть юлианской даты по шкале TDB; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |
| `date2` | `double` | [in] Вторая часть юлианской даты по шкале TDB; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |
| `astrom` | `@eraASTROM` | [out] Астрометрические параметры, не зависящие от конкретной звезды |
| `eo` | `@double` | [out] Уравнение начал (ERA-GST, радианы) |

```c
void eraApci13 ( double date1 , double date2 , eraASTROM * astrom , double * eo )
```

**Нативный результат:** `void`.

**Форма вызова [`eraApci13`](../astro.lm2#L3477):**

```lm2
astro\erfa\eraApci13(input_date1 input_date2 input_astrom input_eo)
```

**Реализация C:** [apci13.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapci13.c&lang=ru#line-3)

Источник: [erfa.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-71) · [Адаптер LMX: astro.lm2:3467](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3467) · [apci13.c:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapci13.c&lang=ru#line-24) · [apci13.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapci13.c&lang=ru#line-20) · [apci13.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapci13.c&lang=ru#line-21) · [apci13.c:41](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapci13.c&lang=ru#line-41)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_2cabe8723cb5562f"></a>
## `eraApco`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `date1` | `double` | [in] Первая часть юлианской даты по шкале TDB; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |
| `date2` | `double` | [in] Вторая часть юлианской даты по шкале TDB; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |
| `ebpv` | `@[][3]double` | [in] Барицентрические положение и скорость Земли (а.е., а.е./сут, см. примечание 2 в исходнике) |
| `ehp` | `@[]double` | [in] Гелиоцентрическое положение Земли (а.е., см. примечание 2 в исходнике) |
| `x` | `double` | [in] Компоненты X,Y небесного промежуточного полюса CIP (компоненты единичного вектора); 1-й параметр группы `x, y` |
| `y` | `double` | [in] Компоненты X,Y небесного промежуточного полюса CIP (компоненты единичного вектора); 2-й параметр группы `x, y` |
| `s` | `double` | [in] Локатор s небесного промежуточного начала CIO (радианы) |
| `theta` | `double` | [in] Угол вращения Земли (радианы) |
| `elong` | `double` | [in] Долгота (радианы, восточная долгота положительна, см. примечание 3 в исходнике) |
| `phi` | `double` | [in] Широта (геодезическая величина, радианы, см. примечание 3 в исходнике) |
| `hm` | `double` | [in] Высота над эллипсоидом (м, геодезическая величина, см. примечание 3 в исходнике) |
| `xp` | `double` | [in] Координаты движения полюса (радианы, см. примечание 4 в исходнике); 1-й параметр группы `xp, yp` |
| `yp` | `double` | [in] Координаты движения полюса (радианы, см. примечание 4 в исходнике); 2-й параметр группы `xp, yp` |
| `sp` | `double` | [in] Локатор s' земного промежуточного начала TIO (радианы, см. примечание 4 в исходнике) |
| `refa` | `double` | [in] Константа рефракции A (радианы, см. примечание 5 в исходнике) |
| `refb` | `double` | [in] Константа рефракции B (радианы, см. примечание 5 в исходнике) |
| `astrom` | `@eraASTROM` | [out] Астрометрические параметры, не зависящие от конкретной звезды |

```c
void eraApco ( double date1 , double date2 , double ebpv [ 2 ] [ 3 ] , double ehp [ 3 ] , double x , double y , double s , double theta , double elong , double phi , double hm , double xp , double yp , double sp , double refa , double refb , eraASTROM * astrom )
```

**Нативный результат:** `void`.

**Форма вызова [`eraApco`](../astro.lm2#L1370):**

```lm2
astro\erfa\eraApco(input_date1 input_date2 input_ebpv input_ehp input_x input_y input_s input_theta input_elong input_phi input_hm input_xp input_yp input_sp input_refa input_refb input_astrom)
```

**Реализация C:** [apco.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapco.c&lang=ru#line-4)

Источник: [erfa.h:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-73) · [Адаптер LMX: astro.lm2:1334](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1334) · [apco.c:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapco.c&lang=ru#line-39) · [apco.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapco.c&lang=ru#line-23) · [apco.c:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapco.c&lang=ru#line-24) · [apco.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapco.c&lang=ru#line-25) · [apco.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapco.c&lang=ru#line-26) · [apco.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapco.c&lang=ru#line-30) · [apco.c:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapco.c&lang=ru#line-32) · [apco.c:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapco.c&lang=ru#line-31) · [apco.c:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapco.c&lang=ru#line-35) · [apco.c:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapco.c&lang=ru#line-36) · [apco.c:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapco.c&lang=ru#line-28) · [apco.c:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapco.c&lang=ru#line-34) · [apco.c:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapco.c&lang=ru#line-29) · [apco.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapco.c&lang=ru#line-27) · [apco.c:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapco.c&lang=ru#line-33)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_6392f7b04d673f98"></a>
## `eraApco13`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `utc1` | `double` | [in] Первая часть квазиюлианской даты по шкале UTC; полная дата равна `utc1 + utc2`. (см. примечания 1,2 в исходнике) |
| `utc2` | `double` | [in] Вторая часть квазиюлианской даты по шкале UTC; полная дата равна `utc1 + utc2`. (см. примечания 1,2 в исходнике) |
| `dut1` | `double` | [in] Разность UT1 − UTC (секунды, см. примечание 3 в исходнике) |
| `elong` | `double` | [in] Долгота (радианы, восточная долгота положительна, см. примечание 4 в исходнике) |
| `phi` | `double` | [in] Широта (геодезическая величина, радианы, см. примечание 4 в исходнике) |
| `hm` | `double` | [in] Высота над эллипсоидом (м, геодезическая величина, см. примечания 4,6 в исходнике) |
| `xp` | `double` | [in] Координаты движения полюса (радианы, см. примечание 5 в исходнике); 1-й параметр группы `xp, yp` |
| `yp` | `double` | [in] Координаты движения полюса (радианы, см. примечание 5 в исходнике); 2-й параметр группы `xp, yp` |
| `phpa` | `double` | [in] Давление в месте наблюдения (гПа = мбар, см. примечание 6 в исходнике) |
| `tc` | `double` | [in] Температура воздуха в месте наблюдения (°C) |
| `rh` | `double` | [in] Относительная влажность в месте наблюдения (диапазон 0–1) |
| `wl` | `double` | [in] Длина волны (мкм, см. примечание 7 в исходнике) |
| `astrom` | `@eraASTROM` | [out] Астрометрические параметры, не зависящие от конкретной звезды |
| `eo` | `@double` | [out] Уравнение начал (ERA-GST, радианы) |

**Тип результата LMX:** `int`.

```c
int eraApco13 ( double utc1 , double utc2 , double dut1 , double elong , double phi , double hm , double xp , double yp , double phpa , double tc , double rh , double wl , eraASTROM * astrom , double * eo )
```

**Нативный результат:** `int`.

**Форма вызова [`eraApco13`](../astro.lm2#L2130):**

```lm2
astro\erfa\eraApco13(input_utc1 input_utc2 input_dut1 input_elong input_phi input_hm input_xp input_yp input_phpa input_tc input_rh input_wl input_astrom input_eo)
```

**Реализация C:** [apco13.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapco13.c&lang=ru#line-4)

Источник: [erfa.h:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-80) · [Адаптер LMX: astro.lm2:2099](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2099) · [apco13.c:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapco13.c&lang=ru#line-37) · [apco13.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapco13.c&lang=ru#line-26) · [apco13.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapco13.c&lang=ru#line-27) · [apco13.c:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapco13.c&lang=ru#line-54) · [apco13.c:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapco13.c&lang=ru#line-29) · [apco13.c:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapco13.c&lang=ru#line-28) · [apco13.c:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapco13.c&lang=ru#line-31) · [apco13.c:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapco13.c&lang=ru#line-33) · [apco13.c:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapco13.c&lang=ru#line-32) · [apco13.c:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapco13.c&lang=ru#line-24) · [apco13.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapco13.c&lang=ru#line-25) · [apco13.c:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapco13.c&lang=ru#line-34) · [apco13.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapco13.c&lang=ru#line-30)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_11f913ec19c559ef"></a>
## `eraApcs`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `date1` | `double` | [in] Первая часть юлианской даты по шкале TDB; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |
| `date2` | `double` | [in] Вторая часть юлианской даты по шкале TDB; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |
| `pv` | `@[][3]double` | [in] Геоцентрические положение и скорость наблюдателя (м, м/с) |
| `ebpv` | `@[][3]double` | [in] Барицентрические положение и скорость Земли (а.е., а.е./сут) |
| `ehp` | `@[]double` | [in] Гелиоцентрическое положение Земли (а.е.) |
| `astrom` | `@eraASTROM` | [out] Астрометрические параметры, не зависящие от конкретной звезды |

```c
void eraApcs ( double date1 , double date2 , double pv [ 2 ] [ 3 ] , double ebpv [ 2 ] [ 3 ] , double ehp [ 3 ] , eraASTROM * astrom )
```

**Нативный результат:** `void`.

**Форма вызова [`eraApcs`](../astro.lm2#L1298):**

```lm2
astro\erfa\eraApcs(input_date1 input_date2 input_pv input_ebpv input_ehp input_astrom)
```

**Реализация C:** [apcs.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapcs.c&lang=ru#line-4)

Источник: [erfa.h:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-84) · [Адаптер LMX: astro.lm2:1284](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1284) · [apcs.c:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapcs.c&lang=ru#line-29) · [apcs.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapcs.c&lang=ru#line-22) · [apcs.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapcs.c&lang=ru#line-23) · [apcs.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapcs.c&lang=ru#line-25) · [apcs.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapcs.c&lang=ru#line-26) · [apcs.c:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapcs.c&lang=ru#line-24)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_b997d9b7d2b39929"></a>
## `eraApcs13`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `date1` | `double` | [in] Первая часть юлианской даты по шкале TDB; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |
| `date2` | `double` | [in] Вторая часть юлианской даты по шкале TDB; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |
| `pv` | `@[][3]double` | [in] Геоцентрические положение и скорость наблюдателя (см. примечание 3 в исходнике) |
| `astrom` | `@eraASTROM` | [out] Астрометрические параметры, не зависящие от конкретной звезды |

```c
void eraApcs13 ( double date1 , double date2 , double pv [ 2 ] [ 3 ] , eraASTROM * astrom )
```

**Нативный результат:** `void`.

**Форма вызова [`eraApcs13`](../astro.lm2#L1425):**

```lm2
astro\erfa\eraApcs13(input_date1 input_date2 input_pv input_astrom)
```

**Реализация C:** [apcs13.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapcs13.c&lang=ru#line-3)

Источник: [erfa.h:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-87) · [Адаптер LMX: astro.lm2:1415](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1415) · [apcs13.c:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapcs13.c&lang=ru#line-24) · [apcs13.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapcs13.c&lang=ru#line-19) · [apcs13.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapcs13.c&lang=ru#line-20) · [apcs13.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapcs13.c&lang=ru#line-21)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_b994973c0d659b75"></a>
## `eraAper`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `theta` | `double` | [in] Угол вращения Земли (радианы, см. примечание 2 в исходнике) |
| `astrom` | `@eraASTROM` | [in] Астрометрические параметры, не зависящие от конкретной звезды |

```c
void eraAper ( double theta , eraASTROM * astrom )
```

**Нативный результат:** `void`.

**Форма вызова [`eraAper`](../astro.lm2#L3589):**

```lm2
astro\erfa\eraAper(input_theta input_astrom)
```

**Реализация C:** [aper.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Faper.c&lang=ru#line-3)

Источник: [erfa.h:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-89) · [Адаптер LMX: astro.lm2:3583](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3583) · [aper.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Faper.c&lang=ru#line-14) · [aper.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Faper.c&lang=ru#line-13)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_da0fc0d436c2e8a7"></a>
## `eraAper13`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ut11` | `double` | [in] Первая часть юлианской даты по шкале UT1; полная дата равна `ut11 + ut12`. (см. примечание 1 в исходнике) |
| `ut12` | `double` | [in] Вторая часть юлианской даты по шкале UT1; полная дата равна `ut11 + ut12`. (см. примечание 1 в исходнике) |
| `astrom` | `@eraASTROM` | [in] Астрометрические параметры, не зависящие от конкретной звезды |

```c
void eraAper13 ( double ut11 , double ut12 , eraASTROM * astrom )
```

**Нативный результат:** `void`.

**Форма вызова [`eraAper13`](../astro.lm2#L3441):**

```lm2
astro\erfa\eraAper13(input_ut11 input_ut12 input_astrom)
```

**Реализация C:** [aper13.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Faper13.c&lang=ru#line-3)

Источник: [erfa.h:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-90) · [Адаптер LMX: astro.lm2:3433](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3433) · [aper13.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Faper13.c&lang=ru#line-15) · [aper13.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Faper13.c&lang=ru#line-13) · [aper13.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Faper13.c&lang=ru#line-14)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_1b652591afe78167"></a>
## `eraApio`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sp` | `double` | [in] Локатор s' земного промежуточного начала TIO (радианы, см. примечание 1 в исходнике) |
| `theta` | `double` | [in] Угол вращения Земли (радианы) |
| `elong` | `double` | [in] Долгота (радианы, восточная долгота положительна, см. примечание 2 в исходнике) |
| `phi` | `double` | [in] Геодезическая широта (радианы, см. примечание 2 в исходнике) |
| `hm` | `double` | [in] Высота над эллипсоидом (м, геодезическая величина см. примечание 2 в исходнике) |
| `xp` | `double` | [in] Координаты движения полюса (радианы, см. примечание 3 в исходнике); 1-й параметр группы `xp, yp` |
| `yp` | `double` | [in] Координаты движения полюса (радианы, см. примечание 3 в исходнике); 2-й параметр группы `xp, yp` |
| `refa` | `double` | [in] Константа рефракции A (радианы, см. примечание 4 в исходнике) |
| `refb` | `double` | [in] Константа рефракции B (радианы, см. примечание 4 в исходнике) |
| `astrom` | `@eraASTROM` | [out] Астрометрические параметры, не зависящие от конкретной звезды |

```c
void eraApio ( double sp , double theta , double elong , double phi , double hm , double xp , double yp , double refa , double refb , eraASTROM * astrom )
```

**Нативный результат:** `void`.

**Форма вызова [`eraApio`](../astro.lm2#L2247):**

```lm2
astro\erfa\eraApio(input_sp input_theta input_elong input_phi input_hm input_xp input_yp input_refa input_refb input_astrom)
```

**Реализация C:** [apio.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapio.c&lang=ru#line-4)

Источник: [erfa.h:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-91) · [Адаптер LMX: astro.lm2:2225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2225) · [apio.c:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapio.c&lang=ru#line-29) · [apio.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapio.c&lang=ru#line-21) · [apio.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapio.c&lang=ru#line-23) · [apio.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapio.c&lang=ru#line-22) · [apio.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapio.c&lang=ru#line-25) · [apio.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapio.c&lang=ru#line-26) · [apio.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapio.c&lang=ru#line-19) · [apio.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapio.c&lang=ru#line-20) · [apio.c:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapio.c&lang=ru#line-24)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_7d16dc7a278e65c0"></a>
## `eraApio13`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `utc1` | `double` | [in] Первая часть квазиюлианской даты по шкале UTC; полная дата равна `utc1 + utc2`. (см. примечания 1,2 в исходнике) |
| `utc2` | `double` | [in] Вторая часть квазиюлианской даты по шкале UTC; полная дата равна `utc1 + utc2`. (см. примечания 1,2 в исходнике) |
| `dut1` | `double` | [in] Разность UT1 − UTC (секунды) |
| `elong` | `double` | [in] Долгота (радианы, восточная долгота положительна, см. примечание 3 в исходнике) |
| `phi` | `double` | [in] Геодезическая широта (радианы, см. примечание 3 в исходнике) |
| `hm` | `double` | [in] Высота над эллипсоидом (м, геодезическая величина см. примечания 4,6 в исходнике) |
| `xp` | `double` | [in] Координаты движения полюса (радианы, см. примечание 5 в исходнике); 1-й параметр группы `xp, yp` |
| `yp` | `double` | [in] Координаты движения полюса (радианы, см. примечание 5 в исходнике); 2-й параметр группы `xp, yp` |
| `phpa` | `double` | [in] Давление в месте наблюдения (гПа = мбар, см. примечание 6 в исходнике) |
| `tc` | `double` | [in] Температура воздуха в месте наблюдения (°C) |
| `rh` | `double` | [in] Относительная влажность в месте наблюдения (диапазон 0–1) |
| `wl` | `double` | [in] Длина волны (мкм, см. примечание 7 в исходнике) |
| `astrom` | `@eraASTROM` | [out] Астрометрические параметры, не зависящие от конкретной звезды |

**Тип результата LMX:** `int`.

```c
int eraApio13 ( double utc1 , double utc2 , double dut1 , double elong , double phi , double hm , double xp , double yp , double phpa , double tc , double rh , double wl , eraASTROM * astrom )
```

**Нативный результат:** `int`.

**Форма вызова [`eraApio13`](../astro.lm2#L2220):**

```lm2
astro\erfa\eraApio13(input_utc1 input_utc2 input_dut1 input_elong input_phi input_hm input_xp input_yp input_phpa input_tc input_rh input_wl input_astrom)
```

**Реализация C:** [apio13.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapio13.c&lang=ru#line-4)

Источник: [erfa.h:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-95) · [Адаптер LMX: astro.lm2:2191](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2191) · [apio13.c:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapio13.c&lang=ru#line-32) · [apio13.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapio13.c&lang=ru#line-21) · [apio13.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapio13.c&lang=ru#line-22) · [apio13.c:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapio13.c&lang=ru#line-24) · [apio13.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapio13.c&lang=ru#line-23) · [apio13.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapio13.c&lang=ru#line-26) · [apio13.c:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapio13.c&lang=ru#line-28) · [apio13.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapio13.c&lang=ru#line-27) · [apio13.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapio13.c&lang=ru#line-19) · [apio13.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapio13.c&lang=ru#line-20) · [apio13.c:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapio13.c&lang=ru#line-29) · [apio13.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapio13.c&lang=ru#line-25)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_35e679a3d0933544"></a>
## `eraAtcc13`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rc` | `double` | [in] Прямое восхождение в ICRS на эпоху J2000.0 (радианы, см. примечание 1 в исходнике) |
| `dc` | `double` | [in] Склонение в ICRS на эпоху J2000.0 (радианы, см. примечание 1 в исходнике) |
| `pr` | `double` | [in] Собственное движение по прямому восхождению (рад/год, см. примечание 2 в исходнике) |
| `pd` | `double` | [in] Собственное движение по склонению (рад/год) |
| `px` | `double` | [in] Параллакс (угловые секунды) |
| `rv` | `double` | [in] Лучевая скорость (км/с, положительное значение при удалении) |
| `date1` | `double` | [in] Первая часть юлианской даты по шкале TDB; полная дата равна `date1 + date2`. (см. примечание 3 в исходнике) |
| `date2` | `double` | [in] Вторая часть юлианской даты по шкале TDB; полная дата равна `date1 + date2`. (см. примечание 3 в исходнике) |
| `ra` | `@double` | [out] Астрометрическое прямое восхождение в ICRS (радианы) |
| `da` | `@double` | [out] Астрометрическое склонение в ICRS (радианы) |

```c
void eraAtcc13 ( double rc , double dc , double pr , double pd , double px , double rv , double date1 , double date2 , double * ra , double * da )
```

**Нативный результат:** `void`.

**Форма вызова [`eraAtcc13`](../astro.lm2#L2303):**

```lm2
astro\erfa\eraAtcc13(input_rc input_dc input_pr input_pd input_px input_rv input_date1 input_date2 input_ra input_da)
```

**Реализация C:** [atcc13.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatcc13.c&lang=ru#line-3)

Источник: [erfa.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-99) · [Адаптер LMX: astro.lm2:2281](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2281) · [atcc13.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatcc13.c&lang=ru#line-26) · [atcc13.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatcc13.c&lang=ru#line-22) · [atcc13.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatcc13.c&lang=ru#line-23) · [atcc13.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatcc13.c&lang=ru#line-17) · [atcc13.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatcc13.c&lang=ru#line-19) · [atcc13.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatcc13.c&lang=ru#line-18) · [atcc13.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatcc13.c&lang=ru#line-20) · [atcc13.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatcc13.c&lang=ru#line-16) · [atcc13.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatcc13.c&lang=ru#line-21)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_5f36dfcc0cef4539"></a>
## `eraAtccq`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rc` | `double` | [in] Прямое восхождение в ICRS на эпоху J2000.0 (радианы) |
| `dc` | `double` | [in] Склонение в ICRS на эпоху J2000.0 (радианы) |
| `pr` | `double` | [in] Собственное движение по прямому восхождению (рад/год, см. примечание 3 в исходнике) |
| `pd` | `double` | [in] Собственное движение по склонению (рад/год) |
| `px` | `double` | [in] Параллакс (угловые секунды) |
| `rv` | `double` | [in] Лучевая скорость (км/с, положительное значение при удалении) |
| `astrom` | `@eraASTROM` | [in] Астрометрические параметры, не зависящие от конкретной звезды |
| `ra` | `@double` | [out] Астрометрическое прямое восхождение в ICRS (радианы) |
| `da` | `@double` | [out] Астрометрическое склонение в ICRS (радианы) |

```c
void eraAtccq ( double rc , double dc , double pr , double pd , double px , double rv , eraASTROM * astrom , double * ra , double * da )
```

**Нативный результат:** `void`.

**Форма вызова [`eraAtccq`](../astro.lm2#L2487):**

```lm2
astro\erfa\eraAtccq(input_rc input_dc input_pr input_pd input_px input_rv input_astrom input_ra input_da)
```

**Реализация C:** [atccq.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatccq.c&lang=ru#line-3)

Источник: [erfa.h:103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-103) · [Адаптер LMX: astro.lm2:2467](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2467) · [atccq.c:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatccq.c&lang=ru#line-29) · [atccq.c:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatccq.c&lang=ru#line-48) · [atccq.c:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatccq.c&lang=ru#line-24) · [atccq.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatccq.c&lang=ru#line-26) · [atccq.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatccq.c&lang=ru#line-25) · [atccq.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatccq.c&lang=ru#line-27) · [atccq.c:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatccq.c&lang=ru#line-28)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_9b9506036c1f2dc4"></a>
## `eraAtci13`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rc` | `double` | [in] Прямое восхождение в ICRS на эпоху J2000.0 (радианы, см. примечание 1 в исходнике) |
| `dc` | `double` | [in] Склонение в ICRS на эпоху J2000.0 (радианы, см. примечание 1 в исходнике) |
| `pr` | `double` | [in] Собственное движение по прямому восхождению (рад/год, см. примечание 2 в исходнике) |
| `pd` | `double` | [in] Собственное движение по склонению (рад/год) |
| `px` | `double` | [in] Параллакс (угловые секунды) |
| `rv` | `double` | [in] Лучевая скорость (км/с, положительное значение при удалении) |
| `date1` | `double` | [in] Первая часть юлианской даты по шкале TDB; полная дата равна `date1 + date2`. (см. примечание 3 в исходнике) |
| `date2` | `double` | [in] Вторая часть юлианской даты по шкале TDB; полная дата равна `date1 + date2`. (см. примечание 3 в исходнике) |
| `ri` | `@double` | [out] Геоцентрическое прямое восхождение в CIRS (радианы) |
| `di` | `@double` | [out] Геоцентрическое склонение в CIRS (радианы) |
| `eo` | `@double` | [out] Уравнение начал (ERA-GST, радианы, см. примечание 5 в исходнике) |

```c
void eraAtci13 ( double rc , double dc , double pr , double pd , double px , double rv , double date1 , double date2 , double * ri , double * di , double * eo )
```

**Нативный результат:** `void`.

**Форма вызова [`eraAtci13`](../astro.lm2#L2276):**

```lm2
astro\erfa\eraAtci13(input_rc input_dc input_pr input_pd input_px input_rv input_date1 input_date2 input_ri input_di input_eo)
```

**Реализация C:** [atci13.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatci13.c&lang=ru#line-3)

Источник: [erfa.h:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-106) · [Адаптер LMX: astro.lm2:2252](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2252) · [atci13.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatci13.c&lang=ru#line-21) · [atci13.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatci13.c&lang=ru#line-22) · [atci13.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatci13.c&lang=ru#line-16) · [atci13.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatci13.c&lang=ru#line-25) · [atci13.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatci13.c&lang=ru#line-26) · [atci13.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatci13.c&lang=ru#line-18) · [atci13.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatci13.c&lang=ru#line-17) · [atci13.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatci13.c&lang=ru#line-19) · [atci13.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatci13.c&lang=ru#line-15) · [atci13.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatci13.c&lang=ru#line-20)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_6de117ee0c709430"></a>
## `eraAtciq`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rc` | `double` | [in] Прямое восхождение в ICRS на эпоху J2000.0 (радианы, см. примечание 1 в исходнике) |
| `dc` | `double` | [in] Склонение в ICRS на эпоху J2000.0 (радианы, см. примечание 1 в исходнике) |
| `pr` | `double` | [in] Собственное движение по прямому восхождению (рад/год, см. примечание 2 в исходнике) |
| `pd` | `double` | [in] Собственное движение по склонению (рад/год) |
| `px` | `double` | [in] Параллакс (угловые секунды) |
| `rv` | `double` | [in] Лучевая скорость (км/с, положительное значение при удалении) |
| `astrom` | `@eraASTROM` | [in] Астрометрические параметры, не зависящие от конкретной звезды |
| `ri` | `@double` | [out] Прямое восхождение в CIRS (радианы) |
| `di` | `@double` | [out] Склонение в CIRS (радианы) |

```c
void eraAtciq ( double rc , double dc , double pr , double pd , double px , double rv , eraASTROM * astrom , double * ri , double * di )
```

**Нативный результат:** `void`.

**Форма вызова [`eraAtciq`](../astro.lm2#L2511):**

```lm2
astro\erfa\eraAtciq(input_rc input_dc input_pr input_pd input_px input_rv input_astrom input_ri input_di)
```

**Реализация C:** [atciq.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatciq.c&lang=ru#line-3)

Источник: [erfa.h:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-110) · [Адаптер LMX: astro.lm2:2491](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2491) · [atciq.c:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatciq.c&lang=ru#line-28) · [atciq.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatciq.c&lang=ru#line-23) · [atciq.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatciq.c&lang=ru#line-47) · [atciq.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatciq.c&lang=ru#line-25) · [atciq.c:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatciq.c&lang=ru#line-24) · [atciq.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatciq.c&lang=ru#line-26) · [atciq.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatciq.c&lang=ru#line-27)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_e79a904e5f5a16e2"></a>
## `eraAtciqn`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rc` | `double` | [in] Прямое восхождение в ICRS на эпоху J2000.0 (радианы) |
| `dc` | `double` | [in] Склонение в ICRS на эпоху J2000.0 (радианы) |
| `pr` | `double` | [in] Собственное движение по прямому восхождению (рад/год, см. примечание 3 в исходнике) |
| `pd` | `double` | [in] Собственное движение по склонению (рад/год) |
| `px` | `double` | [in] Параллакс (угловые секунды) |
| `rv` | `double` | [in] Лучевая скорость (км/с, положительное значение при удалении) |
| `astrom` | `@eraASTROM` | [in] Астрометрические параметры, не зависящие от конкретной звезды |
| `n` | `int` | [in] Количество тел (см. примечание 3 в исходнике) |
| `b` | `@[]eraLDBODY` | [in] Данные для каждого из n тел (см. примечания 3,4 в исходнике) |
| `ri` | `@double` | [out] Прямое восхождение в CIRS (радианы) |
| `di` | `@double` | [out] Склонение в CIRS (радианы) |

```c
void eraAtciqn ( double rc , double dc , double pr , double pd , double px , double rv , eraASTROM * astrom , int n , eraLDBODY b [ ] , double * ri , double * di )
```

**Нативный результат:** `void`.

**Форма вызова [`eraAtciqn`](../astro.lm2#L2462):**

```lm2
astro\erfa\eraAtciqn(input_rc input_dc input_pr input_pd input_px input_rv input_astrom input_n input_b input_ri input_di)
```

**Реализация C:** [atciqn.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatciqn.c&lang=ru#line-3)

Источник: [erfa.h:113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-113) · [Адаптер LMX: astro.lm2:2438](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2438) · [atciqn.c:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatciqn.c&lang=ru#line-32) · [atciqn.c:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatciqn.c&lang=ru#line-50) · [atciqn.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatciqn.c&lang=ru#line-27) · [atciqn.c:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatciqn.c&lang=ru#line-56) · [atciqn.c:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatciqn.c&lang=ru#line-49) · [atciqn.c:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatciqn.c&lang=ru#line-29) · [atciqn.c:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatciqn.c&lang=ru#line-28) · [atciqn.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatciqn.c&lang=ru#line-30) · [atciqn.c:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatciqn.c&lang=ru#line-31)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_e2f7313009c21a01"></a>
## `eraAtciqz`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rc` | `double` | [in] Астрометрическое прямое восхождение в ICRS (радианы) |
| `dc` | `double` | [in] Астрометрическое склонение в ICRS (радианы) |
| `astrom` | `@eraASTROM` | [in] Астрометрические параметры, не зависящие от конкретной звезды |
| `ri` | `@double` | [out] Прямое восхождение в CIRS (радианы) |
| `di` | `@double` | [out] Склонение в CIRS (радианы) |

```c
void eraAtciqz ( double rc , double dc , eraASTROM * astrom , double * ri , double * di )
```

**Нативный результат:** `void`.

**Форма вызова [`eraAtciqz`](../astro.lm2#L3494):**

```lm2
astro\erfa\eraAtciqz(input_rc input_dc input_astrom input_ri input_di)
```

**Реализация C:** [atciqz.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatciqz.c&lang=ru#line-3)

Источник: [erfa.h:116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-116) · [Адаптер LMX: astro.lm2:3482](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3482) · [atciqz.c:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatciqz.c&lang=ru#line-24) · [atciqz.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatciqz.c&lang=ru#line-23) · [atciqz.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatciqz.c&lang=ru#line-43)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_ff2ea1a979a80e1f"></a>
## `eraAtco13`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rc` | `double` | [in] Прямое восхождение в ICRS на эпоху J2000.0 (радианы, см. примечание 1 в исходнике) |
| `dc` | `double` | [in] Склонение в ICRS на эпоху J2000.0 (радианы, см. примечание 1 в исходнике) |
| `pr` | `double` | [in] Собственное движение по прямому восхождению (рад/год, см. примечание 2 в исходнике) |
| `pd` | `double` | [in] Собственное движение по склонению (рад/год) |
| `px` | `double` | [in] Параллакс (угловые секунды) |
| `rv` | `double` | [in] Лучевая скорость (км/с, положительное значение при удалении) |
| `utc1` | `double` | [in] Первая часть квазиюлианской даты по шкале UTC; полная дата равна `utc1 + utc2`. (см. примечания 3-4 в исходнике) |
| `utc2` | `double` | [in] Вторая часть квазиюлианской даты по шкале UTC; полная дата равна `utc1 + utc2`. (см. примечания 3-4 в исходнике) |
| `dut1` | `double` | [in] Разность UT1 − UTC (секунды, см. примечание 5 в исходнике) |
| `elong` | `double` | [in] Долгота (радианы, восточная долгота положительна, см. примечание 6 в исходнике) |
| `phi` | `double` | [in] Широта (геодезическая величина, радианы, см. примечание 6 в исходнике) |
| `hm` | `double` | [in] Высота над эллипсоидом (м, геодезическая величина, см. примечания 6,8 в исходнике) |
| `xp` | `double` | [in] Координаты движения полюса (радианы, см. примечание 7 в исходнике); 1-й параметр группы `xp, yp` |
| `yp` | `double` | [in] Координаты движения полюса (радианы, см. примечание 7 в исходнике); 2-й параметр группы `xp, yp` |
| `phpa` | `double` | [in] Давление в месте наблюдения (гПа = мбар, см. примечание 8 в исходнике) |
| `tc` | `double` | [in] Температура воздуха в месте наблюдения (°C) |
| `rh` | `double` | [in] Относительная влажность в месте наблюдения (диапазон 0–1) |
| `wl` | `double` | [in] Длина волны (мкм, см. примечание 9 в исходнике) |
| `aob` | `@double` | [out] Наблюдаемый азимут (радианы; север = 0, восток = 90°) |
| `zob` | `@double` | [out] Наблюдаемое зенитное расстояние (радианы) |
| `hob` | `@double` | [out] Наблюдаемый часовой угол (радианы) |
| `dob` | `@double` | [out] Наблюдаемое склонение (радианы) |
| `rob` | `@double` | [out] Наблюдаемое прямое восхождение (относительно CIO, радианы) |
| `eo` | `@double` | [out] Уравнение начал (ERA-GST, радианы) |

**Тип результата LMX:** `int`.

```c
int eraAtco13 ( double rc , double dc , double pr , double pd , double px , double rv , double utc1 , double utc2 , double dut1 , double elong , double phi , double hm , double xp , double yp , double phpa , double tc , double rh , double wl , double * aob , double * zob , double * hob , double * dob , double * rob , double * eo )
```

**Нативный результат:** `int`.

**Форма вызова [`eraAtco13`](../astro.lm2#L2186):**

```lm2
astro\erfa\eraAtco13(input_rc input_dc input_pr input_pd input_px input_rv input_utc1 input_utc2 input_dut1 input_elong input_phi input_hm input_xp input_yp input_phpa input_tc input_rh input_wl input_aob input_zob input_hob input_dob input_rob input_eo)
```

**Реализация C:** [atco13.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatco13.c&lang=ru#line-4)

Источник: [erfa.h:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-118) · [Адаптер LMX: astro.lm2:2135](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2135) · [atco13.c:41](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatco13.c&lang=ru#line-41) · [atciq.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatciq.c&lang=ru#line-23) · [atco13.c:174](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatco13.c&lang=ru#line-174) · [atco13.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatco13.c&lang=ru#line-44) · [atco13.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatco13.c&lang=ru#line-30) · [atco13.c:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatco13.c&lang=ru#line-31) · [atco13.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatco13.c&lang=ru#line-46) · [atco13.c:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatco13.c&lang=ru#line-33) · [atco13.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatco13.c&lang=ru#line-43) · [atco13.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatco13.c&lang=ru#line-25) · [atco13.c:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatco13.c&lang=ru#line-32) · [atco13.c:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatco13.c&lang=ru#line-35) · [atco13.c:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatco13.c&lang=ru#line-24) · [atco13.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatco13.c&lang=ru#line-26) · [atco13.c:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatco13.c&lang=ru#line-37) · [atco13.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatco13.c&lang=ru#line-45) · [atco13.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatco13.c&lang=ru#line-27) · [atco13.c:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatco13.c&lang=ru#line-36) · [atco13.c:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatco13.c&lang=ru#line-28) · [atco13.c:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatco13.c&lang=ru#line-29) · [atco13.c:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatco13.c&lang=ru#line-38) · [atco13.c:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatco13.c&lang=ru#line-34) · [atco13.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatco13.c&lang=ru#line-42)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_3697f0fcb511338c"></a>
## `eraAtic13`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ri` | `double` | [in] Геоцентрическое прямое восхождение в CIRS (радианы) |
| `di` | `double` | [in] Геоцентрическое склонение в CIRS (радианы) |
| `date1` | `double` | [in] Первая часть юлианской даты по шкале TDB; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |
| `date2` | `double` | [in] Вторая часть юлианской даты по шкале TDB; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |
| `rc` | `@double` | [out] Астрометрическое прямое восхождение в ICRS (радианы) |
| `dc` | `@double` | [out] Астрометрическое склонение в ICRS (радианы) |
| `eo` | `@double` | [out] Уравнение начал (ERA-GST, радианы, см. примечание 4 в исходнике) |

```c
void eraAtic13 ( double ri , double di , double date1 , double date2 , double * rc , double * dc , double * eo )
```

**Нативный результат:** `void`.

**Форма вызова [`eraAtic13`](../astro.lm2#L2724):**

```lm2
astro\erfa\eraAtic13(input_ri input_di input_date1 input_date2 input_rc input_dc input_eo)
```

**Реализация C:** [atic13.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatic13.c&lang=ru#line-3)

Источник: [erfa.h:125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-125) · [Адаптер LMX: astro.lm2:2708](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2708) · [atic13.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatic13.c&lang=ru#line-14) · [atic13.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatic13.c&lang=ru#line-15) · [atic13.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatic13.c&lang=ru#line-18) · [atic13.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatic13.c&lang=ru#line-13) · [atic13.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatic13.c&lang=ru#line-19)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_7e1fa7c37acdbbbe"></a>
## `eraAticq`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ri` | `double` | [in] Прямое восхождение в CIRS (радианы) |
| `di` | `double` | [in] Склонение в CIRS (радианы) |
| `astrom` | `@eraASTROM` | [in] Астрометрические параметры, не зависящие от конкретной звезды |
| `rc` | `@double` | [out] Астрометрическое прямое восхождение в ICRS (радианы) |
| `dc` | `@double` | [out] Астрометрическое склонение в ICRS (радианы) |

```c
void eraAticq ( double ri , double di , eraASTROM * astrom , double * rc , double * dc )
```

**Нативный результат:** `void`.

**Форма вызова [`eraAticq`](../astro.lm2#L3510):**

```lm2
astro\erfa\eraAticq(input_ri input_di input_astrom input_rc input_dc)
```

**Реализация C:** [aticq.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Faticq.c&lang=ru#line-3)

Источник: [erfa.h:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-128) · [Адаптер LMX: astro.lm2:3498](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3498) · [aticq.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Faticq.c&lang=ru#line-21) · [aticq.c:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Faticq.c&lang=ru#line-40) · [aticq.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Faticq.c&lang=ru#line-20)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_677019739754799e"></a>
## `eraAticqn`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ri` | `double` | [in] Прямое восхождение в CIRS (радианы) |
| `di` | `double` | [in] Склонение в CIRS (радианы) |
| `astrom` | `@eraASTROM` | [in] Астрометрические параметры, не зависящие от конкретной звезды |
| `n` | `int` | [in] Количество тел (см. примечание 3 в исходнике) |
| `b` | `@[]eraLDBODY` | [in] Данные для каждого из n тел (см. примечания 3,4 в исходнике) |
| `rc` | `@double` | [out] Астрометрическое прямое восхождение в ICRS (радианы) |
| `dc` | `@double` | [out] Астрометрическое склонение в ICRS (радианы) |

```c
void eraAticqn ( double ri , double di , eraASTROM * astrom , int n , eraLDBODY b [ ] , double * rc , double * dc )
```

**Нативный результат:** `void`.

**Форма вызова [`eraAticqn`](../astro.lm2#L3462):**

```lm2
astro\erfa\eraAticqn(input_ri input_di input_astrom input_n input_b input_rc input_dc)
```

**Реализация C:** [aticqn.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Faticqn.c&lang=ru#line-3)

Источник: [erfa.h:130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-130) · [Адаптер LMX: astro.lm2:3446](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3446) · [aticqn.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Faticqn.c&lang=ru#line-25) · [aticqn.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Faticqn.c&lang=ru#line-43) · [aticqn.c:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Faticqn.c&lang=ru#line-49) · [aticqn.c:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Faticqn.c&lang=ru#line-24) · [aticqn.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Faticqn.c&lang=ru#line-42)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_eca2081316433be3"></a>
## `eraAtio13`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ri` | `double` | [in] Прямое восхождение в CIRS (относительно CIO, радианы) |
| `di` | `double` | [in] Склонение в CIRS (радианы) |
| `utc1` | `double` | [in] Первая часть квазиюлианской даты по шкале UTC; полная дата равна `utc1 + utc2`. (см. примечания 1,2 в исходнике) |
| `utc2` | `double` | [in] Вторая часть квазиюлианской даты по шкале UTC; полная дата равна `utc1 + utc2`. (см. примечания 1,2 в исходнике) |
| `dut1` | `double` | [in] Разность UT1 − UTC (секунды, см. примечание 3 в исходнике) |
| `elong` | `double` | [in] Долгота (радианы, восточная долгота положительна, см. примечание 4 в исходнике) |
| `phi` | `double` | [in] Геодезическая широта (радианы, см. примечание 4 в исходнике) |
| `hm` | `double` | [in] Высота над эллипсоидом (м, геодезическая величина см. примечания 4,6 в исходнике) |
| `xp` | `double` | [in] Координаты движения полюса (радианы, см. примечание 5 в исходнике); 1-й параметр группы `xp, yp` |
| `yp` | `double` | [in] Координаты движения полюса (радианы, см. примечание 5 в исходнике); 2-й параметр группы `xp, yp` |
| `phpa` | `double` | [in] Давление в месте наблюдения (гПа = мбар, см. примечание 6 в исходнике) |
| `tc` | `double` | [in] Температура воздуха в месте наблюдения (°C) |
| `rh` | `double` | [in] Относительная влажность в месте наблюдения (диапазон 0–1) |
| `wl` | `double` | [in] Длина волны (мкм, см. примечание 7 в исходнике) |
| `aob` | `@double` | [out] Наблюдаемый азимут (радианы; север = 0, восток = 90°) |
| `zob` | `@double` | [out] Наблюдаемое зенитное расстояние (радианы) |
| `hob` | `@double` | [out] Наблюдаемый часовой угол (радианы) |
| `dob` | `@double` | [out] Наблюдаемое склонение (радианы) |
| `rob` | `@double` | [out] Наблюдаемое прямое восхождение (относительно CIO, радианы) |

**Тип результата LMX:** `int`.

```c
int eraAtio13 ( double ri , double di , double utc1 , double utc2 , double dut1 , double elong , double phi , double hm , double xp , double yp , double phpa , double tc , double rh , double wl , double * aob , double * zob , double * hob , double * dob , double * rob )
```

**Нативный результат:** `int`.

**Форма вызова [`eraAtio13`](../astro.lm2#L2094):**

```lm2
astro\erfa\eraAtio13(input_ri input_di input_utc1 input_utc2 input_dut1 input_elong input_phi input_hm input_xp input_yp input_phpa input_tc input_rh input_wl input_aob input_zob input_hob input_dob input_rob)
```

**Реализация C:** [atio13.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatio13.c&lang=ru#line-4)

Источник: [erfa.h:132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-132) · [Адаптер LMX: astro.lm2:2053](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2053) · [atio13.c:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatio13.c&lang=ru#line-34) · [atio13.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatio13.c&lang=ru#line-20) · [atio13.c:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatio13.c&lang=ru#line-37) · [atio13.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatio13.c&lang=ru#line-23) · [atio13.c:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatio13.c&lang=ru#line-24) · [atio13.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatio13.c&lang=ru#line-26) · [atio13.c:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatio13.c&lang=ru#line-36) · [atio13.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatio13.c&lang=ru#line-25) · [atio13.c:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatio13.c&lang=ru#line-28) · [atio13.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatio13.c&lang=ru#line-30) · [atio13.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatio13.c&lang=ru#line-19) · [atio13.c:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatio13.c&lang=ru#line-38) · [atio13.c:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatio13.c&lang=ru#line-29) · [atio13.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatio13.c&lang=ru#line-21) · [atio13.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatio13.c&lang=ru#line-22) · [atio13.c:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatio13.c&lang=ru#line-31) · [atio13.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatio13.c&lang=ru#line-27) · [atio13.c:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatio13.c&lang=ru#line-35)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_c3f2da91d5d49571"></a>
## `eraAtioq`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ri` | `double` | [in] Прямое восхождение в CIRS |
| `di` | `double` | [in] Склонение в CIRS |
| `astrom` | `@eraASTROM` | [in] Астрометрические параметры, не зависящие от конкретной звезды |
| `aob` | `@double` | [out] Наблюдаемый азимут (радианы; север = 0, восток = 90°) |
| `zob` | `@double` | [out] Наблюдаемое зенитное расстояние (радианы) |
| `hob` | `@double` | [out] Наблюдаемый часовой угол (радианы) |
| `dob` | `@double` | [out] Наблюдаемое склонение (радианы) |
| `rob` | `@double` | [out] Наблюдаемое прямое восхождение (относительно CIO, радианы) |

```c
void eraAtioq ( double ri , double di , eraASTROM * astrom , double * aob , double * zob , double * hob , double * dob , double * rob )
```

**Нативный результат:** `void`.

**Форма вызова [`eraAtioq`](../astro.lm2#L3533):**

```lm2
astro\erfa\eraAtioq(input_ri input_di input_astrom input_aob input_zob input_hob input_dob input_rob)
```

**Реализация C:** [atioq.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatioq.c&lang=ru#line-3)

Источник: [erfa.h:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-138) · [Адаптер LMX: astro.lm2:3515](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3515) · [atioq.c:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatioq.c&lang=ru#line-40) · [atioq.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatioq.c&lang=ru#line-21) · [atioq.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatioq.c&lang=ru#line-20) · [atioq.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatioq.c&lang=ru#line-43) · [atioq.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatioq.c&lang=ru#line-42) · [atioq.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatioq.c&lang=ru#line-19) · [atioq.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatioq.c&lang=ru#line-44) · [atioq.c:41](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatioq.c&lang=ru#line-41)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_38f8cab91a6cb835"></a>
## `eraAtoc13`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `type` | `const: @char` | [in] Тип координат: "R", "H" или "A" (см. примечания 1,2 в исходнике) |
| `ob1` | `double` | [in] Наблюдаемый азимут, часовой угол или прямое восхождение (радианы; азимут: север = 0, восток = 90°) |
| `ob2` | `double` | [in] Наблюдаемое зенитное расстояние или склонение (радианы) |
| `utc1` | `double` | [in] Первая часть квазиюлианской даты по шкале UTC; полная дата равна `utc1 + utc2`. (см. примечания 3,4 в исходнике) |
| `utc2` | `double` | [in] Вторая часть квазиюлианской даты по шкале UTC; полная дата равна `utc1 + utc2`. (см. примечания 3,4 в исходнике) |
| `dut1` | `double` | [in] Разность UT1 − UTC (секунды, см. примечание 5 в исходнике) |
| `elong` | `double` | [in] Долгота (радианы, восточная долгота положительна, см. примечание 6 в исходнике) |
| `phi` | `double` | [in] Геодезическая широта (радианы, см. примечание 6 в исходнике) |
| `hm` | `double` | [in] Высота над эллипсоидом (м, геодезическая величина см. примечания 6,8 в исходнике) |
| `xp` | `double` | [in] Координаты движения полюса (радианы, см. примечание 7 в исходнике); 1-й параметр группы `xp, yp` |
| `yp` | `double` | [in] Координаты движения полюса (радианы, см. примечание 7 в исходнике); 2-й параметр группы `xp, yp` |
| `phpa` | `double` | [in] Давление в месте наблюдения (гПа = мбар, см. примечание 8 в исходнике) |
| `tc` | `double` | [in] Температура воздуха в месте наблюдения (°C) |
| `rh` | `double` | [in] Относительная влажность в месте наблюдения (диапазон 0–1) |
| `wl` | `double` | [in] Длина волны (мкм, см. примечание 9 в исходнике) |
| `rc` | `@double` | [out] Астрометрическое прямое восхождение в ICRS (радианы) |
| `dc` | `@double` | [out] Астрометрическое склонение в ICRS (радианы) |

**Тип результата LMX:** `int`.

```c
int eraAtoc13 ( const char * type , double ob1 , double ob2 , double utc1 , double utc2 , double dut1 , double elong , double phi , double hm , double xp , double yp , double phpa , double tc , double rh , double wl , double * rc , double * dc )
```

**Нативный результат:** `int`.

**Форма вызова [`eraAtoc13`](../astro.lm2#L665):**

```lm2
astro\erfa\eraAtoc13(input_type input_ob1 input_ob2 input_utc1 input_utc2 input_dut1 input_elong input_phi input_hm input_xp input_yp input_phpa input_tc input_rh input_wl input_rc input_dc)
```

**Реализация C:** [atoc13.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatoc13.c&lang=ru#line-4)

Источник: [erfa.h:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-141) · [Адаптер LMX: astro.lm2:628](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-628) · [atoc13.c:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatoc13.c&lang=ru#line-35) · [atoc13.c:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatoc13.c&lang=ru#line-24) · [atoc13.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatoc13.c&lang=ru#line-25) · [atoc13.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatoc13.c&lang=ru#line-27) · [atoc13.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatoc13.c&lang=ru#line-20) · [atoc13.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatoc13.c&lang=ru#line-21) · [atoc13.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatoc13.c&lang=ru#line-26) · [atoc13.c:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatoc13.c&lang=ru#line-29) · [atoc13.c:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatoc13.c&lang=ru#line-31) · [atoc13.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatoc13.c&lang=ru#line-30) · [atoc13.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatoc13.c&lang=ru#line-19) · [atoc13.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatoc13.c&lang=ru#line-22) · [atoc13.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatoc13.c&lang=ru#line-23) · [atoc13.c:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatoc13.c&lang=ru#line-32) · [atoc13.c:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatoc13.c&lang=ru#line-28)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_4bc39aa12870d107"></a>
## `eraAtoi13`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `type` | `const: @char` | [in] Тип координат: "R", "H" или "A" (см. примечания 1,2 в исходнике) |
| `ob1` | `double` | [in] Наблюдаемый азимут, часовой угол или прямое восхождение (радианы; азимут: север = 0, восток = 90°) |
| `ob2` | `double` | [in] Наблюдаемое зенитное расстояние или склонение (радианы) |
| `utc1` | `double` | [in] Первая часть квазиюлианской даты по шкале UTC; полная дата равна `utc1 + utc2`. (см. примечания 3,4 в исходнике) |
| `utc2` | `double` | [in] Вторая часть квазиюлианской даты по шкале UTC; полная дата равна `utc1 + utc2`. (см. примечания 3,4 в исходнике) |
| `dut1` | `double` | [in] Разность UT1 − UTC (секунды, см. примечание 5 в исходнике) |
| `elong` | `double` | [in] Долгота (радианы, восточная долгота положительна, см. примечание 6 в исходнике) |
| `phi` | `double` | [in] Геодезическая широта (радианы, см. примечание 6 в исходнике) |
| `hm` | `double` | [in] Высота над эллипсоидом (м, см. примечания 6,8 в исходнике) |
| `xp` | `double` | [in] Координаты движения полюса (радианы, см. примечание 7 в исходнике); 1-й параметр группы `xp, yp` |
| `yp` | `double` | [in] Координаты движения полюса (радианы, см. примечание 7 в исходнике); 2-й параметр группы `xp, yp` |
| `phpa` | `double` | [in] Давление в месте наблюдения (гПа = мбар, см. примечание 8 в исходнике) |
| `tc` | `double` | [in] Температура воздуха в месте наблюдения (°C) |
| `rh` | `double` | [in] Относительная влажность в месте наблюдения (диапазон 0–1) |
| `wl` | `double` | [in] Длина волны (мкм, см. примечание 9 в исходнике) |
| `ri` | `@double` | [out] Прямое восхождение в CIRS (относительно CIO, радианы) |
| `di` | `@double` | [out] Склонение в CIRS (радианы) |

**Тип результата LMX:** `int`.

```c
int eraAtoi13 ( const char * type , double ob1 , double ob2 , double utc1 , double utc2 , double dut1 , double elong , double phi , double hm , double xp , double yp , double phpa , double tc , double rh , double wl , double * ri , double * di )
```

**Нативный результат:** `int`.

**Форма вызова [`eraAtoi13`](../astro.lm2#L706):**

```lm2
astro\erfa\eraAtoi13(input_type input_ob1 input_ob2 input_utc1 input_utc2 input_dut1 input_elong input_phi input_hm input_xp input_yp input_phpa input_tc input_rh input_wl input_ri input_di)
```

**Реализация C:** [atoi13.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatoi13.c&lang=ru#line-4)

Источник: [erfa.h:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-146) · [Адаптер LMX: astro.lm2:669](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-669) · [atoi13.c:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatoi13.c&lang=ru#line-35) · [atoi13.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatoi13.c&lang=ru#line-23) · [atoi13.c:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatoi13.c&lang=ru#line-24) · [atoi13.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatoi13.c&lang=ru#line-26) · [atoi13.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatoi13.c&lang=ru#line-19) · [atoi13.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatoi13.c&lang=ru#line-20) · [atoi13.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatoi13.c&lang=ru#line-25) · [atoi13.c:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatoi13.c&lang=ru#line-28) · [atoi13.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatoi13.c&lang=ru#line-30) · [atoi13.c:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatoi13.c&lang=ru#line-34) · [atoi13.c:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatoi13.c&lang=ru#line-29) · [atoi13.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatoi13.c&lang=ru#line-18) · [atoi13.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatoi13.c&lang=ru#line-21) · [atoi13.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatoi13.c&lang=ru#line-22) · [atoi13.c:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatoi13.c&lang=ru#line-31) · [atoi13.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatoi13.c&lang=ru#line-27)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_d852a2cf08b186c0"></a>
## `eraAtoiq`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `type` | `const: @char` | [in] Тип координат: "R", "H" или "A" (см. примечание 1 в исходнике) |
| `ob1` | `double` | [in] Наблюдаемый азимут, часовой угол или прямое восхождение (радианы; азимут: север = 0, восток = 90°) |
| `ob2` | `double` | [in] Наблюдаемое зенитное расстояние или склонение (радианы) |
| `astrom` | `@eraASTROM` | [in] Астрометрические параметры, не зависящие от конкретной звезды |
| `ri` | `@double` | [out] Прямое восхождение в CIRS (относительно CIO, радианы) |
| `di` | `@double` | [out] Склонение в CIRS (радианы) |

```c
void eraAtoiq ( const char * type , double ob1 , double ob2 , eraASTROM * astrom , double * ri , double * di )
```

**Нативный результат:** `void`.

**Форма вызова [`eraAtoiq`](../astro.lm2#L725):**

```lm2
astro\erfa\eraAtoiq(input_type input_ob1 input_ob2 input_astrom input_ri input_di)
```

**Реализация C:** [atoiq.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatoiq.c&lang=ru#line-3)

Источник: [erfa.h:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-151) · [Адаптер LMX: astro.lm2:711](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-711) · [atoiq.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatoiq.c&lang=ru#line-23) · [atoiq.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatoiq.c&lang=ru#line-43) · [atoiq.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatoiq.c&lang=ru#line-21) · [atoiq.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatoiq.c&lang=ru#line-22) · [atoiq.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatoiq.c&lang=ru#line-42) · [atoiq.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatoiq.c&lang=ru#line-20)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_1382de5cd58da2b9"></a>
## `eraBi00`

Астрономия/PrecNutPolar

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dpsibi` | `@double` | [out] Поправка по долготе |
| `depsbi` | `@double` | [out] Поправка к наклону эклиптики |
| `dra` | `@double` | [out] Прямое восхождение среднего равноденствия J2000.0 в ICRS |

```c
void eraBi00 ( double * dpsibi , double * depsbi , double * dra )
```

**Нативный результат:** `void`.

**Форма вызова [`eraBi00`](../astro.lm2#L3816):**

```lm2
astro\erfa\eraBi00(input_dpsibi input_depsbi input_dra)
```

**Реализация C:** [bi00.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fbi00.c&lang=ru#line-4)

Источник: [erfa.h:194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-194) · [Адаптер LMX: astro.lm2:3807](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3807) · [erfa.h:195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-195) · [Адаптер LMX: astro.lm2:3807](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3807) · [bi00.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fbi00.c&lang=ru#line-15) · [bi00.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fbi00.c&lang=ru#line-16)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_0f1392ca24809929"></a>
## `eraBp00`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `date1` | `double` | [in] Первая часть юлианской даты по шкале TT; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |
| `date2` | `double` | [in] Вторая часть юлианской даты по шкале TT; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |
| `rb` | `@[][3]double` | [out] Матрица смещения системы отсчёта (см. примечание 2 в исходнике) |
| `rp` | `@[][3]double` | [out] Матрица прецессии (см. примечание 3 в исходнике) |
| `rbp` | `@[][3]double` | [out] Матрица смещения системы отсчёта и прецессии (см. примечание 4 в исходнике) |

```c
void eraBp00 ( double date1 , double date2 , double rb [ 3 ] [ 3 ] , double rp [ 3 ] [ 3 ] , double rbp [ 3 ] [ 3 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`eraBp00`](../astro.lm2#L1603):**

```lm2
astro\erfa\eraBp00(input_date1 input_date2 input_rb input_rp input_rbp)
```

**Реализация C:** [bp00.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fbp00.c&lang=ru#line-4)

Источник: [erfa.h:196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-196) · [Адаптер LMX: astro.lm2:1591](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1591) · [bp00.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fbp00.c&lang=ru#line-14) · [bp00.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fbp00.c&lang=ru#line-17) · [bp00.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fbp00.c&lang=ru#line-19) · [bp00.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fbp00.c&lang=ru#line-18)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_cae8a0298ff8d917"></a>
## `eraBp06`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `date1` | `double` | [in] Первая часть юлианской даты по шкале TT; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |
| `date2` | `double` | [in] Вторая часть юлианской даты по шкале TT; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |
| `rb` | `@[][3]double` | [out] Матрица смещения системы отсчёта (см. примечание 2 в исходнике) |
| `rp` | `@[][3]double` | [out] Матрица прецессии (см. примечание 3 в исходнике) |
| `rbp` | `@[][3]double` | [out] Матрица смещения системы отсчёта и прецессии (см. примечание 4 в исходнике) |

```c
void eraBp06 ( double date1 , double date2 , double rb [ 3 ] [ 3 ] , double rp [ 3 ] [ 3 ] , double rbp [ 3 ] [ 3 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`eraBp06`](../astro.lm2#L1612):**

```lm2
astro\erfa\eraBp06(input_date1 input_date2 input_rb input_rp input_rbp)
```

**Реализация C:** [bp06.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fbp06.c&lang=ru#line-4)

Источник: [erfa.h:198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-198) · [Адаптер LMX: astro.lm2:1591](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1591) · [bp06.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fbp06.c&lang=ru#line-14) · [bp06.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fbp06.c&lang=ru#line-17) · [bp06.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fbp06.c&lang=ru#line-19) · [bp06.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fbp06.c&lang=ru#line-18)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_e6cd1feb1ba521aa"></a>
## `eraBpn2xy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rbpn` | `@[][3]double` | [in] Матрица перехода из небесной системы в истинную (см. примечание 1 в исходнике) |
| `x` | `@double` | [out] Координаты небесного промежуточного полюса (см. примечание 2 в исходнике); 1-й параметр группы `x, y` |
| `y` | `@double` | [out] Координаты небесного промежуточного полюса (см. примечание 2 в исходнике); 2-й параметр группы `x, y` |

```c
void eraBpn2xy ( double rbpn [ 3 ] [ 3 ] , double * x , double * y )
```

**Нативный результат:** `void`.

**Форма вызова [`eraBpn2xy`](../astro.lm2#L983):**

```lm2
astro\erfa\eraBpn2xy(input_rbpn input_x input_y)
```

**Реализация C:** [bpn2xy.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fbpn2xy.c&lang=ru#line-3)

Источник: [erfa.h:200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-200) · [Адаптер LMX: astro.lm2:975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-975) · [bpn2xy.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fbpn2xy.c&lang=ru#line-13) · [bpn2xy.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fbpn2xy.c&lang=ru#line-16)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_0d6bcb59a4b60397"></a>
## `eraC2i00a`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `date1` | `double` | [in] Первая часть юлианской даты по шкале TT; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |
| `date2` | `double` | [in] Вторая часть юлианской даты по шкале TT; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |
| `rc2i` | `@[][3]double` | [out] Матрица перехода из небесной системы в промежуточную (см. примечание 2 в исходнике) |

```c
void eraC2i00a ( double date1 , double date2 , double rc2i [ 3 ] [ 3 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`eraC2i00a`](../astro.lm2#L1476):**

```lm2
astro\erfa\eraC2i00a(input_date1 input_date2 input_rc2i)
```

**Реализация C:** [c2i00a.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2i00a.c&lang=ru#line-3)

Источник: [erfa.h:201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-201) · [Адаптер LMX: astro.lm2:1468](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1468) · [c2i00a.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2i00a.c&lang=ru#line-13) · [c2i00a.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2i00a.c&lang=ru#line-16)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_b926a4079219f0dd"></a>
## `eraC2i00b`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `date1` | `double` | [in] Первая часть юлианской даты по шкале TT; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |
| `date2` | `double` | [in] Вторая часть юлианской даты по шкале TT; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |
| `rc2i` | `@[][3]double` | [out] Матрица перехода из небесной системы в промежуточную (см. примечание 2 в исходнике) |

```c
void eraC2i00b ( double date1 , double date2 , double rc2i [ 3 ] [ 3 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`eraC2i00b`](../astro.lm2#L1483):**

```lm2
astro\erfa\eraC2i00b(input_date1 input_date2 input_rc2i)
```

**Реализация C:** [c2i00b.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2i00b.c&lang=ru#line-3)

Источник: [erfa.h:202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-202) · [Адаптер LMX: astro.lm2:1468](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1468) · [c2i00b.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2i00b.c&lang=ru#line-13) · [c2i00b.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2i00b.c&lang=ru#line-16)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_a604c98d74210608"></a>
## `eraC2i06a`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `date1` | `double` | [in] Первая часть юлианской даты по шкале TT; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |
| `date2` | `double` | [in] Вторая часть юлианской даты по шкале TT; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |
| `rc2i` | `@[][3]double` | [out] Матрица перехода из небесной системы в промежуточную (см. примечание 2 в исходнике) |

```c
void eraC2i06a ( double date1 , double date2 , double rc2i [ 3 ] [ 3 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`eraC2i06a`](../astro.lm2#L1490):**

```lm2
astro\erfa\eraC2i06a(input_date1 input_date2 input_rc2i)
```

**Реализация C:** [c2i06a.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2i06a.c&lang=ru#line-3)

Источник: [erfa.h:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-203) · [Адаптер LMX: astro.lm2:1468](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1468) · [c2i06a.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2i06a.c&lang=ru#line-13) · [c2i06a.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2i06a.c&lang=ru#line-16)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_eefcf8047ca96e1b"></a>
## `eraC2ibpn`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `date1` | `double` | [in] Первая часть юлианской даты по шкале TT; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |
| `date2` | `double` | [in] Вторая часть юлианской даты по шкале TT; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |
| `rbpn` | `@[][3]double` | [in] Матрица перехода из небесной системы в истинную (см. примечание 2 в исходнике) |
| `rc2i` | `@[][3]double` | [out] Матрица перехода из небесной системы в промежуточную (см. примечание 3 в исходнике) |

```c
void eraC2ibpn ( double date1 , double date2 , double rbpn [ 3 ] [ 3 ] , double rc2i [ 3 ] [ 3 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`eraC2ibpn`](../astro.lm2#L1586):**

```lm2
astro\erfa\eraC2ibpn(input_date1 input_date2 input_rbpn input_rc2i)
```

**Реализация C:** [c2ibpn.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2ibpn.c&lang=ru#line-3)

Источник: [erfa.h:204](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-204) · [Адаптер LMX: astro.lm2:1576](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1576) · [c2ibpn.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2ibpn.c&lang=ru#line-14) · [c2ibpn.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2ibpn.c&lang=ru#line-15) · [c2ibpn.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2ibpn.c&lang=ru#line-18)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_bd77b5e2a75decb6"></a>
## `eraC2ixy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `date1` | `double` | [in] Первая часть юлианской даты по шкале TT; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |
| `date2` | `double` | [in] Вторая часть юлианской даты по шкале TT; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |
| `x` | `double` | [in] Координаты небесного промежуточного полюса (см. примечание 2 в исходнике); 1-й параметр группы `x, y` |
| `y` | `double` | [in] Координаты небесного промежуточного полюса (см. примечание 2 в исходнике); 2-й параметр группы `x, y` |
| `rc2i` | `@[][3]double` | [out] Матрица перехода из небесной системы в промежуточную (см. примечание 3 в исходнике) |

```c
void eraC2ixy ( double date1 , double date2 , double x , double y , double rc2i [ 3 ] [ 3 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`eraC2ixy`](../astro.lm2#L1753):**

```lm2
astro\erfa\eraC2ixy(input_date1 input_date2 input_x input_y input_rc2i)
```

**Реализация C:** [c2ixy.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2ixy.c&lang=ru#line-3)

Источник: [erfa.h:206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-206) · [Адаптер LMX: astro.lm2:1741](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1741) · [c2ixy.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2ixy.c&lang=ru#line-14) · [c2ixy.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2ixy.c&lang=ru#line-18) · [c2ixy.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2ixy.c&lang=ru#line-15)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_3985e7f0805b1e70"></a>
## `eraC2ixys`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `double` | [in] Координаты небесного промежуточного полюса (см. примечание 1 в исходнике); 1-й параметр группы `x, y` |
| `y` | `double` | [in] Координаты небесного промежуточного полюса (см. примечание 1 в исходнике); 2-й параметр группы `x, y` |
| `s` | `double` | [in] Локатор s небесного промежуточного начала CIO (см. примечание 2 в исходнике) |
| `rc2i` | `@[][3]double` | [out] Матрица перехода из небесной системы в промежуточную (см. примечание 3 в исходнике) |

```c
void eraC2ixys ( double x , double y , double s , double rc2i [ 3 ] [ 3 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`eraC2ixys`](../astro.lm2#L1707):**

```lm2
astro\erfa\eraC2ixys(input_x input_y input_s input_rc2i)
```

**Реализация C:** [c2ixys.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2ixys.c&lang=ru#line-3)

Источник: [erfa.h:208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-208) · [Адаптер LMX: astro.lm2:1697](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1697) · [c2ixys.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2ixys.c&lang=ru#line-17) · [c2ixys.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2ixys.c&lang=ru#line-14) · [c2ixys.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2ixys.c&lang=ru#line-13)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_e197142b743eb051"></a>
## `eraC2s`

VectorMatrix/SphericalCartesian

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@[]double` | [in] Вектор положения |
| `theta` | `@double` | [out] Угол долготы (радианы) |
| `phi` | `@double` | [out] Угол широты (радианы) |

```c
void eraC2s ( double p [ 3 ] , double * theta , double * phi )
```

**Нативный результат:** `void`.

**Форма вызова [`eraC2s`](../astro.lm2#L1096):**

```lm2
astro\erfa\eraC2s(input_p input_theta input_phi)
```

**Реализация C:** [c2s.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2s.c&lang=ru#line-3)

Источник: [erfa.h:490](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-490) · [Адаптер LMX: astro.lm2:1087](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1087) · [erfa.h:491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-491) · [Адаптер LMX: astro.lm2:1087](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1087) · [c2s.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2s.c&lang=ru#line-12) · [c2s.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2s.c&lang=ru#line-16) · [c2s.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2s.c&lang=ru#line-15)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_d026b92b33e5e607"></a>
## `eraC2t00a`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tta` | `double` | [in] Первая часть юлианской даты по шкале TT; полная дата равна `tta + ttb`. (см. примечание 1 в исходнике) |
| `ttb` | `double` | [in] Вторая часть юлианской даты по шкале TT; полная дата равна `tta + ttb`. (см. примечание 1 в исходнике) |
| `uta` | `double` | [in] Первая часть юлианской даты по шкале UT1; полная дата равна `uta + utb`. (см. примечание 1 в исходнике) |
| `utb` | `double` | [in] Вторая часть юлианской даты по шкале UT1; полная дата равна `uta + utb`. (см. примечание 1 в исходнике) |
| `xp` | `double` | [in] Координаты небесного промежуточного полюса CIP (радианы, см. примечание 2 в исходнике); 1-й параметр группы `xp, yp` |
| `yp` | `double` | [in] Координаты небесного промежуточного полюса CIP (радианы, см. примечание 2 в исходнике); 2-й параметр группы `xp, yp` |
| `rc2t` | `@[][3]double` | [out] Матрица перехода из небесной системы в земную (см. примечание 3 в исходнике) |

```c
void eraC2t00a ( double tta , double ttb , double uta , double utb , double xp , double yp , double rc2t [ 3 ] [ 3 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`eraC2t00a`](../astro.lm2#L1869):**

```lm2
astro\erfa\eraC2t00a(input_tta input_ttb input_uta input_utb input_xp input_yp input_rc2t)
```

**Реализация C:** [c2t00a.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2t00a.c&lang=ru#line-3)

Источник: [erfa.h:209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-209) · [Адаптер LMX: astro.lm2:1853](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1853) · [c2t00a.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2t00a.c&lang=ru#line-19) · [c2t00a.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2t00a.c&lang=ru#line-14) · [c2t00a.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2t00a.c&lang=ru#line-15) · [c2t00a.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2t00a.c&lang=ru#line-16)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_80cce4532c2f5aa0"></a>
## `eraC2t00b`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tta` | `double` | [in] Первая часть юлианской даты по шкале TT; полная дата равна `tta + ttb`. (см. примечание 1 в исходнике) |
| `ttb` | `double` | [in] Вторая часть юлианской даты по шкале TT; полная дата равна `tta + ttb`. (см. примечание 1 в исходнике) |
| `uta` | `double` | [in] Первая часть юлианской даты по шкале UT1; полная дата равна `uta + utb`. (см. примечание 1 в исходнике) |
| `utb` | `double` | [in] Вторая часть юлианской даты по шкале UT1; полная дата равна `uta + utb`. (см. примечание 1 в исходнике) |
| `xp` | `double` | [in] Координаты полюса (радианы, см. примечание 2 в исходнике); 1-й параметр группы `xp, yp` |
| `yp` | `double` | [in] Координаты полюса (радианы, см. примечание 2 в исходнике); 2-й параметр группы `xp, yp` |
| `rc2t` | `@[][3]double` | [out] Матрица перехода из небесной системы в земную (см. примечание 3 в исходнике) |

```c
void eraC2t00b ( double tta , double ttb , double uta , double utb , double xp , double yp , double rc2t [ 3 ] [ 3 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`eraC2t00b`](../astro.lm2#L1880):**

```lm2
astro\erfa\eraC2t00b(input_tta input_ttb input_uta input_utb input_xp input_yp input_rc2t)
```

**Реализация C:** [c2t00b.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2t00b.c&lang=ru#line-3)

Источник: [erfa.h:211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-211) · [Адаптер LMX: astro.lm2:1853](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1853) · [c2t00b.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2t00b.c&lang=ru#line-19) · [c2t00b.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2t00b.c&lang=ru#line-14) · [c2t00b.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2t00b.c&lang=ru#line-15) · [c2t00b.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2t00b.c&lang=ru#line-16)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_322d0f7f73d34ac8"></a>
## `eraC2t06a`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tta` | `double` | [in] Первая часть юлианской даты по шкале TT; полная дата равна `tta + ttb`. (см. примечание 1 в исходнике) |
| `ttb` | `double` | [in] Вторая часть юлианской даты по шкале TT; полная дата равна `tta + ttb`. (см. примечание 1 в исходнике) |
| `uta` | `double` | [in] Первая часть юлианской даты по шкале UT1; полная дата равна `uta + utb`. (см. примечание 1 в исходнике) |
| `utb` | `double` | [in] Вторая часть юлианской даты по шкале UT1; полная дата равна `uta + utb`. (см. примечание 1 в исходнике) |
| `xp` | `double` | [in] Координаты полюса (радианы, см. примечание 2 в исходнике); 1-й параметр группы `xp, yp` |
| `yp` | `double` | [in] Координаты полюса (радианы, см. примечание 2 в исходнике); 2-й параметр группы `xp, yp` |
| `rc2t` | `@[][3]double` | [out] Матрица перехода из небесной системы в земную (см. примечание 3 в исходнике) |

```c
void eraC2t06a ( double tta , double ttb , double uta , double utb , double xp , double yp , double rc2t [ 3 ] [ 3 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`eraC2t06a`](../astro.lm2#L1891):**

```lm2
astro\erfa\eraC2t06a(input_tta input_ttb input_uta input_utb input_xp input_yp input_rc2t)
```

**Реализация C:** [c2t06a.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2t06a.c&lang=ru#line-3)

Источник: [erfa.h:213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-213) · [Адаптер LMX: astro.lm2:1853](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1853) · [c2t06a.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2t06a.c&lang=ru#line-20) · [c2t06a.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2t06a.c&lang=ru#line-15) · [c2t06a.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2t06a.c&lang=ru#line-16) · [c2t06a.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2t06a.c&lang=ru#line-17)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_20856b3514f7a915"></a>
## `eraC2tcio`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rc2i` | `@[][3]double` | [in] Матрица перехода из небесной системы в промежуточную |
| `era` | `double` | [in] Угол вращения Земли (радианы) |
| `rpom` | `@[][3]double` | [in] Матрица движения полюса |
| `rc2t` | `@[][3]double` | [out] Матрица перехода из небесной системы в земную |

```c
void eraC2tcio ( double rc2i [ 3 ] [ 3 ] , double era , double rpom [ 3 ] [ 3 ] , double rc2t [ 3 ] [ 3 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`eraC2tcio`](../astro.lm2#L970):**

```lm2
astro\erfa\eraC2tcio(input_rc2i input_era input_rpom input_rc2t)
```

**Реализация C:** [c2tcio.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2tcio.c&lang=ru#line-3)

Источник: [erfa.h:215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-215) · [Адаптер LMX: astro.lm2:960](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-960) · [c2tcio.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2tcio.c&lang=ru#line-16) · [c2tcio.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2tcio.c&lang=ru#line-15) · [c2tcio.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2tcio.c&lang=ru#line-20) · [c2tcio.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2tcio.c&lang=ru#line-17)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_ffbb72c297b40898"></a>
## `eraC2teqx`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rbpn` | `@[][3]double` | [in] Матрица перехода из небесной системы в истинную |
| `gst` | `double` | [in] Гринвичское звёздное время (истинное; радианы) |
| `rpom` | `@[][3]double` | [in] Матрица движения полюса |
| `rc2t` | `@[][3]double` | [out] Матрица перехода из небесной системы в земную (см. примечание 2 в исходнике) |

```c
void eraC2teqx ( double rbpn [ 3 ] [ 3 ] , double gst , double rpom [ 3 ] [ 3 ] , double rc2t [ 3 ] [ 3 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`eraC2teqx`](../astro.lm2#L956):**

```lm2
astro\erfa\eraC2teqx(input_rbpn input_gst input_rpom input_rc2t)
```

**Реализация C:** [c2teqx.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2teqx.c&lang=ru#line-3)

Источник: [erfa.h:217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-217) · [Адаптер LMX: astro.lm2:946](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-946) · [c2teqx.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2teqx.c&lang=ru#line-16) · [c2teqx.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2teqx.c&lang=ru#line-15) · [c2teqx.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2teqx.c&lang=ru#line-20) · [c2teqx.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2teqx.c&lang=ru#line-17)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_a8e722688b787874"></a>
## `eraC2tpe`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tta` | `double` | [in] Первая часть юлианской даты по шкале TT; полная дата равна `tta + ttb`. (см. примечание 1 в исходнике) |
| `ttb` | `double` | [in] Вторая часть юлианской даты по шкале TT; полная дата равна `tta + ttb`. (см. примечание 1 в исходнике) |
| `uta` | `double` | [in] Первая часть юлианской даты по шкале UT1; полная дата равна `uta + utb`. (см. примечание 1 в исходнике) |
| `utb` | `double` | [in] Вторая часть юлианской даты по шкале UT1; полная дата равна `uta + utb`. (см. примечание 1 в исходнике) |
| `dpsi` | `double` | [in] Компоненты нутации (см. примечание 2 в исходнике); 1-й параметр группы `dpsi, deps` |
| `deps` | `double` | [in] Компоненты нутации (см. примечание 2 в исходнике); 2-й параметр группы `dpsi, deps` |
| `xp` | `double` | [in] Координаты полюса (радианы, см. примечание 3 в исходнике); 1-й параметр группы `xp, yp` |
| `yp` | `double` | [in] Координаты полюса (радианы, см. примечание 3 в исходнике); 2-й параметр группы `xp, yp` |
| `rc2t` | `@[][3]double` | [out] Матрица перехода из небесной системы в земную (см. примечание 4 в исходнике) |

```c
void eraC2tpe ( double tta , double ttb , double uta , double utb , double dpsi , double deps , double xp , double yp , double rc2t [ 3 ] [ 3 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`eraC2tpe`](../astro.lm2#L1964):**

```lm2
astro\erfa\eraC2tpe(input_tta input_ttb input_uta input_utb input_dpsi input_deps input_xp input_yp input_rc2t)
```

**Реализация C:** [c2tpe.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2tpe.c&lang=ru#line-3)

Источник: [erfa.h:219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-219) · [Адаптер LMX: astro.lm2:1944](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1944) · [c2tpe.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2tpe.c&lang=ru#line-17) · [c2tpe.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2tpe.c&lang=ru#line-21) · [c2tpe.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2tpe.c&lang=ru#line-15) · [c2tpe.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2tpe.c&lang=ru#line-16) · [c2tpe.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2tpe.c&lang=ru#line-18)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_aaa8b17238543440"></a>
## `eraC2txy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tta` | `double` | [in] Первая часть юлианской даты по шкале TT; полная дата равна `tta + ttb`. (см. примечание 1 в исходнике) |
| `ttb` | `double` | [in] Вторая часть юлианской даты по шкале TT; полная дата равна `tta + ttb`. (см. примечание 1 в исходнике) |
| `uta` | `double` | [in] Первая часть юлианской даты по шкале UT1; полная дата равна `uta + utb`. (см. примечание 1 в исходнике) |
| `utb` | `double` | [in] Вторая часть юлианской даты по шкале UT1; полная дата равна `uta + utb`. (см. примечание 1 в исходнике) |
| `x` | `double` | [in] Координаты небесного промежуточного полюса (см. примечание 2 в исходнике); 1-й параметр группы `x, y` |
| `y` | `double` | [in] Координаты небесного промежуточного полюса (см. примечание 2 в исходнике); 2-й параметр группы `x, y` |
| `xp` | `double` | [in] Координаты полюса (радианы, см. примечание 3 в исходнике); 1-й параметр группы `xp, yp` |
| `yp` | `double` | [in] Координаты полюса (радианы, см. примечание 3 в исходнике); 2-й параметр группы `xp, yp` |
| `rc2t` | `@[][3]double` | [out] Матрица перехода из небесной системы в земную (см. примечание 4 в исходнике) |

```c
void eraC2txy ( double tta , double ttb , double uta , double utb , double x , double y , double xp , double yp , double rc2t [ 3 ] [ 3 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`eraC2txy`](../astro.lm2#L1988):**

```lm2
astro\erfa\eraC2txy(input_tta input_ttb input_uta input_utb input_x input_y input_xp input_yp input_rc2t)
```

**Реализация C:** [c2txy.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2txy.c&lang=ru#line-3)

Источник: [erfa.h:222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-222) · [Адаптер LMX: astro.lm2:1968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1968) · [c2txy.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2txy.c&lang=ru#line-21) · [c2txy.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2txy.c&lang=ru#line-15) · [c2txy.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2txy.c&lang=ru#line-16) · [c2txy.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2txy.c&lang=ru#line-17) · [c2txy.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2txy.c&lang=ru#line-18)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_d862494f7b336d95"></a>
## `eraCal2jd`

Астрономия/Календари

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `iy` | `int` | [in] Год григорианского календаря (см. примечание 1 в исходнике) |
| `im` | `int` | [in] Месяц григорианского календаря (см. примечание 1 в исходнике) |
| `id` | `int` | [in] День григорианского календаря (см. примечание 1 в исходнике) |
| `djm0` | `@double` | [out] Начало отсчёта модифицированной юлианской даты: всегда 2400000.5 |
| `djm` | `@double` | [out] Модифицированная юлианская дата на 0 часов |

**Тип результата LMX:** `int`.

```c
int eraCal2jd ( int iy , int im , int id , double * djm0 , double * djm )
```

**Нативный результат:** `int`.

**Форма вызова [`eraCal2jd`](../astro.lm2#L3739):**

```lm2
astro\erfa\eraCal2jd(input_iy input_im input_id input_djm0 input_djm)
```

**Реализация C:** [cal2jd.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fcal2jd.c&lang=ru#line-4)

Источник: [erfa.h:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-50) · [Адаптер LMX: astro.lm2:3725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3725) · [erfa.h:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-51) · [Адаптер LMX: astro.lm2:3725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3725) · [cal2jd.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fcal2jd.c&lang=ru#line-17) · [cal2jd.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fcal2jd.c&lang=ru#line-16) · [cal2jd.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fcal2jd.c&lang=ru#line-13)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

<a id="scenario-more_science_calendar_julian_day"></a>
**Календарная дата и юлианский день**

Преобразуем полночь 1 января 2000 года в двухчастную юлианскую дату. Раздельные части позволяют сохранять точность при работе с малыми временными интервалами.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/astro.lm2"

CalendarJulianDay:
    return: int
    run:
        double: base
        double: day
        double: fraction
        int: year
        int: month
        int: date
        Standard\assert(astro\eraCal2jd(2000 1 1 @base @day) = 0)
        Standard\assert(base + day = 2451544.5)
        Standard\assert(astro\eraJd2cal(base day @year @month @date @fraction) = 0)
        Standard\assert(year = 2000 && month = 1 && date = 1 && fraction = 0)
        Standard\puts("2000-01-01 00:00 = JD 2451544.5; calendar round trip passed")
        return: 0
```

Сумма частей равна 2451544.5; обратное преобразование даёт 2000-01-01 и нулевую долю суток.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_calendar_julian_day.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_calendar_julian_day.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_f257df4a71838d8e"></a>
## `eraCp`

VectorMatrix/CopyExtendExtract

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@[]double` | [in] Вектор положения для копирования |
| `c` | `@[]double` | [out] Копия входного значения |

```c
void eraCp ( double p [ 3 ] , double c [ 3 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`eraCp`](../astro.lm2#L541):**

```lm2
astro\erfa\eraCp(input_p input_c)
```

**Реализация C:** [cp.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fcp.c&lang=ru#line-3)

Источник: [erfa.h:457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-457) · [Адаптер LMX: astro.lm2:534](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-534) · [erfa.h:458](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-458) · [Адаптер LMX: astro.lm2:534](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-534) · [cp.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fcp.c&lang=ru#line-15) · [cp.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fcp.c&lang=ru#line-12)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_1a7bf4f302bc16f0"></a>
## `eraCpv`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pv` | `@[][3]double` | [in] Вектор положения и скорости для копирования |
| `c` | `@[][3]double` | [out] Копия входного значения |

```c
void eraCpv ( double pv [ 2 ] [ 3 ] , double c [ 2 ] [ 3 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`eraCpv`](../astro.lm2#L395):**

```lm2
astro\erfa\eraCpv(input_pv input_c)
```

**Реализация C:** [cpv.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fcpv.c&lang=ru#line-3)

Источник: [erfa.h:459](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-459) · [Адаптер LMX: astro.lm2:389](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-389) · [cpv.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fcpv.c&lang=ru#line-15) · [cpv.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fcpv.c&lang=ru#line-12)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_0c4ddeb7a8f5c811"></a>
## `eraCr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@[][3]double` | [in] Матрица поворота для копирования |
| `c` | `@[][3]double` | [out] Копия входного значения |

```c
void eraCr ( double r [ 3 ] [ 3 ] , double c [ 3 ] [ 3 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`eraCr`](../astro.lm2#L451):**

```lm2
astro\erfa\eraCr(input_r input_c)
```

**Реализация C:** [cr.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fcr.c&lang=ru#line-3)

Источник: [erfa.h:460](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-460) · [Адаптер LMX: astro.lm2:445](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-445) · [cr.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fcr.c&lang=ru#line-15) · [cr.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fcr.c&lang=ru#line-12)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_84563a7958ef2fa5"></a>
## `eraD2dtf`

Астрономия/Временные шкалы

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `scale` | `const: @char` | [in] Идентификатор шкалы времени (см. примечание 1 в исходнике) |
| `ndp` | `int` | [in] Точность представления результата (см. примечание 2 в исходнике) |
| `d1` | `double` | [in] Первая часть юлианской даты; полная дата равна `d1 + d2`. (см. примечания 3,4 в исходнике) |
| `d2` | `double` | [in] Вторая часть юлианской даты; полная дата равна `d1 + d2`. (см. примечания 3,4 в исходнике) |
| `iy` | `@int` | [out] Год григорианского календаря (см. примечание 5 в исходнике) |
| `im` | `@int` | [out] Месяц григорианского календаря (см. примечание 5 в исходнике) |
| `id` | `@int` | [out] День григорианского календаря (см. примечание 5 в исходнике) |
| `ihmsf` | `@[]int` | [out] Часы, минуты, секунды и дробная часть (см. примечание 1 в исходнике) |

**Тип результата LMX:** `int`.

```c
int eraD2dtf ( const char * scale , int ndp , double d1 , double d2 , int * iy , int * im , int * id , int ihmsf [ 4 ] )
```

**Нативный результат:** `int`.

**Форма вызова [`eraD2dtf`](../astro.lm2#L750):**

```lm2
astro\erfa\eraD2dtf(input_scale input_ndp input_d1 input_d2 input_iy input_im input_id input_ihmsf)
```

**Реализация C:** [d2dtf.c:5](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fd2dtf.c&lang=ru#line-5)

Источник: [erfa.h:390](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-390) · [Адаптер LMX: astro.lm2:730](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-730) · [erfa.h:391](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-391) · [Адаптер LMX: astro.lm2:730](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-730) · [d2dtf.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fd2dtf.c&lang=ru#line-18) · [d2dtf.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fd2dtf.c&lang=ru#line-21) · [d2dtf.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fd2dtf.c&lang=ru#line-22) · [d2dtf.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fd2dtf.c&lang=ru#line-17) · [d2dtf.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fd2dtf.c&lang=ru#line-16)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_cc8390b8546f6d6f"></a>
## `eraD2tf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ndp` | `int` | [in] Точность представления результата (см. примечание 1 в исходнике) |
| `days` | `double` | [in] Интервал в сутках |
| `sign` | `@char` | [out] Знак: '+' или '-' |
| `ihmsf` | `@[]int` | [out] Часы, минуты, секунды и дробная часть |

```c
void eraD2tf ( int ndp , double days , char * sign , int ihmsf [ 4 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`eraD2tf`](../astro.lm2#L3685):**

```lm2
astro\erfa\eraD2tf(input_ndp input_days input_sign input_ihmsf)
```

**Реализация C:** [d2tf.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fd2tf.c&lang=ru#line-4)

Источник: [erfa.h:448](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-448) · [Адаптер LMX: astro.lm2:3675](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3675) · [d2tf.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fd2tf.c&lang=ru#line-14) · [d2tf.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fd2tf.c&lang=ru#line-18) · [d2tf.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fd2tf.c&lang=ru#line-13) · [d2tf.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fd2tf.c&lang=ru#line-17)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_1672d6a71f0d69de"></a>
## `eraDat`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `iy` | `int` | [in] Год по шкале UTC (см. примечания 1 и 2 в исходнике) |
| `im` | `int` | [in] Месяц (см. примечание 2 в исходнике) |
| `id` | `int` | [in] День (см. примечания 2 и 3 в исходнике) |
| `fd` | `double` | [in] Дробная часть суток (см. примечание 4 в исходнике) |
| `deltat` | `@double` | [out] Разность TAI − UTC в секундах |

**Тип результата LMX:** `int`.

```c
int eraDat ( int iy , int im , int id , double fd , double * deltat )
```

**Нативный результат:** `int`.

**Форма вызова [`eraDat`](../astro.lm2#L3720):**

```lm2
astro\erfa\eraDat(input_iy input_im input_id input_fd input_deltat)
```

**Реализация C:** [dat.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fdat.c&lang=ru#line-4)

Источник: [erfa.h:393](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-393) · [Адаптер LMX: astro.lm2:3707](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3707) · [dat.c:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fdat.c&lang=ru#line-51) · [dat.c:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fdat.c&lang=ru#line-48) · [dat.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fdat.c&lang=ru#line-47) · [dat.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fdat.c&lang=ru#line-46) · [dat.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fdat.c&lang=ru#line-45)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_491474806ca8e7d9"></a>
## `eraDtdb`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `date1` | `double` | [in] Дата по шкале TDB (см. примечания 1-3 в исходнике); 1-й параметр группы `date1, date2` |
| `date2` | `double` | [in] Дата по шкале TDB (см. примечания 1-3 в исходнике); 2-й параметр группы `date1, date2` |
| `ut` | `double` | [in] Всемирное время (UT1, доля суток) |
| `elong` | `double` | [in] Долгота (восточная долгота положительна, радианы) |
| `u` | `double` | [in] Расстояние от оси вращения Земли (км) |
| `v` | `double` | [in] Расстояние к северу от плоскости экватора (км) |

**Тип результата LMX:** `double`.

```c
double eraDtdb ( double date1 , double date2 , double ut , double elong , double u , double v )
```

**Нативный результат:** `double`.

**Форма вызова [`eraDtdb`](../astro.lm2#L152):**

```lm2
astro\erfa\eraDtdb(input_date1 input_date2 input_ut input_elong input_u input_v)
```

**Реализация C:** [dtdb.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fdtdb.c&lang=ru#line-4)

Источник: [erfa.h:394](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-394) · [Адаптер LMX: astro.lm2:137](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-137) · [dtdb.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fdtdb.c&lang=ru#line-45) · [dtdb.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fdtdb.c&lang=ru#line-47) · [dtdb.c:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fdtdb.c&lang=ru#line-48) · [dtdb.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fdtdb.c&lang=ru#line-46) · [dtdb.c:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fdtdb.c&lang=ru#line-49)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_14e353024bc3ffa7"></a>
## `eraDtf2d`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `scale` | `const: @char` | [in] Идентификатор шкалы времени (см. примечание 1 в исходнике) |
| `iy` | `int` | [in] Год григорианского календаря (см. примечание 2 в исходнике) |
| `im` | `int` | [in] Месяц григорианского календаря (см. примечание 2 в исходнике) |
| `id` | `int` | [in] День григорианского календаря (см. примечание 2 в исходнике) |
| `ihr` | `int` | [in] Часы |
| `imn` | `int` | [in] Минуты |
| `sec` | `double` | [in] Секунды |
| `d1` | `@double` | [out] Первая часть юлианской даты; полная дата равна `d1 + d2`. (см. примечания 3,4 в исходнике) |
| `d2` | `@double` | [out] Вторая часть юлианской даты; полная дата равна `d1 + d2`. (см. примечания 3,4 в исходнике) |

**Тип результата LMX:** `int`.

```c
int eraDtf2d ( const char * scale , int iy , int im , int id , int ihr , int imn , double sec , double * d1 , double * d2 )
```

**Нативный результат:** `int`.

**Форма вызова [`eraDtf2d`](../astro.lm2#L776):**

```lm2
astro\erfa\eraDtf2d(input_scale input_iy input_im input_id input_ihr input_imn input_sec input_d1 input_d2)
```

**Реализация C:** [dtf2d.c:5](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fdtf2d.c&lang=ru#line-5)

Источник: [erfa.h:396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-396) · [Адаптер LMX: astro.lm2:755](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-755) · [dtf2d.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fdtf2d.c&lang=ru#line-23) · [dtf2d.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fdtf2d.c&lang=ru#line-18) · [dtf2d.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fdtf2d.c&lang=ru#line-19) · [dtf2d.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fdtf2d.c&lang=ru#line-17) · [dtf2d.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fdtf2d.c&lang=ru#line-20)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_5795082fb0d9b156"></a>
## `eraEceq06`

Astronomy/EclipticCoordinates

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `date1` | `double` | [in] Первая часть юлианской даты по шкале TT; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |
| `date2` | `double` | [in] Вторая часть юлианской даты по шкале TT; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |
| `dl` | `double` | [in] Эклиптическая долгота (радианы) |
| `db` | `double` | [in] Эклиптическая широта (радианы) |
| `dr` | `@double` | [out] Прямое восхождение в ICRS (радианы) |
| `dd` | `@double` | [out] Склонение в ICRS (радианы) |

```c
void eraEceq06 ( double date1 , double date2 , double dl , double db , double * dr , double * dd )
```

**Нативный результат:** `void`.

**Форма вызова [`eraEceq06`](../astro.lm2#L2593):**

```lm2
astro\erfa\eraEceq06(input_date1 input_date2 input_dl input_db input_dr input_dd)
```

**Реализация C:** [eceq06.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Feceq06.c&lang=ru#line-3)

Источник: [erfa.h:365](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-365) · [Адаптер LMX: astro.lm2:2578](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2578) · [erfa.h:366](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-366) · [Адаптер LMX: astro.lm2:2578](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2578) · [eceq06.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Feceq06.c&lang=ru#line-14) · [eceq06.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Feceq06.c&lang=ru#line-15) · [eceq06.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Feceq06.c&lang=ru#line-18)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_a140c0a9261f6966"></a>
## `eraEcm06`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `date1` | `double` | [in] Первая часть юлианской даты по шкале TT; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |
| `date2` | `double` | [in] Вторая часть юлианской даты по шкале TT; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |
| `rm` | `@[][3]double` | [out] Матрица поворота из ICRS в эклиптическую систему координат |

```c
void eraEcm06 ( double date1 , double date2 , double rm [ 3 ] [ 3 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`eraEcm06`](../astro.lm2#L1502):**

```lm2
astro\erfa\eraEcm06(input_date1 input_date2 input_rm)
```

**Реализация C:** [ecm06.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fecm06.c&lang=ru#line-3)

Источник: [erfa.h:368](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-368) · [Адаптер LMX: astro.lm2:1494](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1494) · [ecm06.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fecm06.c&lang=ru#line-12) · [ecm06.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fecm06.c&lang=ru#line-15)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_22796729158b9a98"></a>
## `eraEe00`

Астрономия/RotationAndTime

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `date1` | `double` | [in] Первая часть юлианской даты по шкале TT; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |
| `date2` | `double` | [in] Вторая часть юлианской даты по шкале TT; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |
| `epsa` | `double` | [in] Средний наклон эклиптики (см. примечание 2 в исходнике) |
| `dpsi` | `double` | [in] Нутация по долготе (см. примечание 3 в исходнике) |

**Тип результата LMX:** `double`.

```c
double eraEe00 ( double date1 , double date2 , double epsa , double dpsi )
```

**Нативный результат:** `double`.

**Форма вызова [`eraEe00`](../astro.lm2#L133):**

```lm2
astro\erfa\eraEe00(input_date1 input_date2 input_epsa input_dpsi)
```

**Реализация C:** [ee00.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fee00.c&lang=ru#line-3)

Источник: [erfa.h:303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-303) · [Адаптер LMX: astro.lm2:121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-121) · [erfa.h:304](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-304) · [Адаптер LMX: astro.lm2:121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-121) · [ee00.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fee00.c&lang=ru#line-13) · [ee00.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fee00.c&lang=ru#line-15) · [ee00.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fee00.c&lang=ru#line-14)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_7b97cc4d4fbe88d2"></a>
## `eraEe00a`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `date1` | `double` | [in] Первая часть юлианской даты по шкале TT; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |
| `date2` | `double` | [in] Вторая часть юлианской даты по шкале TT; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |

**Тип результата LMX:** `double`.

```c
double eraEe00a ( double date1 , double date2 )
```

**Нативный результат:** `double`.

**Форма вызова [`eraEe00a`](../astro.lm2#L51):**

```lm2
astro\erfa\eraEe00a(input_date1 input_date2)
```

**Реализация C:** [ee00a.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fee00a.c&lang=ru#line-3)

Источник: [erfa.h:305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-305) · [Адаптер LMX: astro.lm2:44](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-44) · [ee00a.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fee00a.c&lang=ru#line-12)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_15fdbada9272dd7e"></a>
## `eraEe00b`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `date1` | `double` | [in] Первая часть юлианской даты по шкале TT; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |
| `date2` | `double` | [in] Вторая часть юлианской даты по шкале TT; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |

**Тип результата LMX:** `double`.

```c
double eraEe00b ( double date1 , double date2 )
```

**Нативный результат:** `double`.

**Форма вызова [`eraEe00b`](../astro.lm2#L57):**

```lm2
astro\erfa\eraEe00b(input_date1 input_date2)
```

**Реализация C:** [ee00b.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fee00b.c&lang=ru#line-3)

Источник: [erfa.h:306](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-306) · [Адаптер LMX: astro.lm2:44](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-44) · [ee00b.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fee00b.c&lang=ru#line-13)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_886720143bbb84d1"></a>
## `eraEe06a`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `date1` | `double` | [in] Первая часть юлианской даты по шкале TT; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |
| `date2` | `double` | [in] Вторая часть юлианской даты по шкале TT; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |

**Тип результата LMX:** `double`.

```c
double eraEe06a ( double date1 , double date2 )
```

**Нативный результат:** `double`.

**Форма вызова [`eraEe06a`](../astro.lm2#L63):**

```lm2
astro\erfa\eraEe06a(input_date1 input_date2)
```

**Реализация C:** [ee06a.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fee06a.c&lang=ru#line-3)

Источник: [erfa.h:307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-307) · [Адаптер LMX: astro.lm2:44](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-44) · [ee06a.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fee06a.c&lang=ru#line-13)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_168114aa60da3dfd"></a>
## `eraEect00`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `date1` | `double` | [in] Первая часть юлианской даты по шкале TT; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |
| `date2` | `double` | [in] Вторая часть юлианской даты по шкале TT; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |

**Тип результата LMX:** `double`.

```c
double eraEect00 ( double date1 , double date2 )
```

**Нативный результат:** `double`.

**Форма вызова [`eraEect00`](../astro.lm2#L69):**

```lm2
astro\erfa\eraEect00(input_date1 input_date2)
```

**Реализация C:** [eect00.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Feect00.c&lang=ru#line-4)

Источник: [erfa.h:308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-308) · [Адаптер LMX: astro.lm2:44](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-44) · [eect00.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Feect00.c&lang=ru#line-14)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_0c754ba51202fdf5"></a>
## `eraEform`

Astronomy/GeodeticGeocentric

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Идентификатор эллипсоида (см. примечание 1 в исходнике) |
| `a` | `@double` | [out] Экваториальный радиус (м, см. примечание 2 в исходнике) |
| `f` | `@double` | [out] Сжатие эллипсоида (см. примечание 2 в исходнике) |

**Тип результата LMX:** `int`.

```c
int eraEform ( int n , double * a , double * f )
```

**Нативный результат:** `int`.

**Форма вызова [`eraEform`](../astro.lm2#L3754):**

```lm2
astro\erfa\eraEform(input_n input_a input_f)
```

**Реализация C:** [eform.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Feform.c&lang=ru#line-4)

Источник: [erfa.h:379](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-379) · [Адаптер LMX: astro.lm2:3744](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3744) · [erfa.h:380](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-380) · [Адаптер LMX: astro.lm2:3744](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3744) · [eform.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Feform.c&lang=ru#line-16) · [eform.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Feform.c&lang=ru#line-17) · [eform.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Feform.c&lang=ru#line-13)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_e5bb57e8fb25c33c"></a>
## `eraEo06a`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `date1` | `double` | [in] Первая часть юлианской даты по шкале TT; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |
| `date2` | `double` | [in] Вторая часть юлианской даты по шкале TT; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |

**Тип результата LMX:** `double`.

```c
double eraEo06a ( double date1 , double date2 )
```

**Нативный результат:** `double`.

**Форма вызова [`eraEo06a`](../astro.lm2#L75):**

```lm2
astro\erfa\eraEo06a(input_date1 input_date2)
```

**Реализация C:** [eo06a.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Feo06a.c&lang=ru#line-3)

Источник: [erfa.h:225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-225) · [Адаптер LMX: astro.lm2:44](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-44) · [eo06a.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Feo06a.c&lang=ru#line-12)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_c424759edced09b1"></a>
## `eraEors`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rnpb` | `@[][3]double` | [in] Матрица классической нутации × прецессии × смещения системы отсчёта |
| `s` | `double` | [in] Величина s в радианах (локатор CIO) |

**Тип результата LMX:** `double`.

```c
double eraEors ( double rnpb [ 3 ] [ 3 ] , double s )
```

**Нативный результат:** `double`.

**Форма вызова [`eraEors`](../astro.lm2#L868):**

```lm2
astro\erfa\eraEors(input_rnpb input_s)
```

**Реализация C:** [eors.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Feors.c&lang=ru#line-3)

Источник: [erfa.h:226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-226) · [Адаптер LMX: astro.lm2:861](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-861) · [eors.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Feors.c&lang=ru#line-13) · [eors.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Feors.c&lang=ru#line-14)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_cff463e139ba6d73"></a>
## `eraEpb`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dj1` | `double` | [in] Юлианская дата (см. примечания 3,4 в исходнике); 1-й параметр группы `dj1, dj2` |
| `dj2` | `double` | [in] Юлианская дата (см. примечания 3,4 в исходнике); 2-й параметр группы `dj1, dj2` |

**Тип результата LMX:** `double`.

```c
double eraEpb ( double dj1 , double dj2 )
```

**Нативный результат:** `double`.

**Форма вызова [`eraEpb`](../astro.lm2#L186):**

```lm2
astro\erfa\eraEpb(input_dj1 input_dj2)
```

<a id="worked-capi_cff463e139ba6d73"></a>
**Пример на LMX · `eraEpb`**

Передадим юлианскую дату эпохи J2000.0 двумя частями.

```lm2
double: day := 2451545.0
double: fraction := 0.0
double: measured := astro\erfa\eraEpb(day fraction)
```

Для другого времени того же дня достаточно изменить дробную часть даты.

**Реализация C:** [epb.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fepb.c&lang=ru#line-4)

Источник: [erfa.h:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-52) · [Адаптер LMX: astro.lm2:179](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-179) · [epb.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fepb.c&lang=ru#line-13)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_1e81448e2b4dbbc3"></a>
## `eraEpb2jd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `epb` | `double` | [in] Бесселева эпоха (например, 1957.3) |
| `djm0` | `@double` | [out] Начало отсчёта модифицированной юлианской даты: всегда 2400000.5 |
| `djm` | `@double` | [out] Модифицированная юлианская дата |

```c
void eraEpb2jd ( double epb , double * djm0 , double * djm )
```

**Нативный результат:** `void`.

**Форма вызова [`eraEpb2jd`](../astro.lm2#L3566):**

```lm2
astro\erfa\eraEpb2jd(input_epb input_djm0 input_djm)
```

**Реализация C:** [epb2jd.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fepb2jd.c&lang=ru#line-4)

Источник: [erfa.h:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-53) · [Адаптер LMX: astro.lm2:3558](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3558) · [epb2jd.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fepb2jd.c&lang=ru#line-17) · [epb2jd.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fepb2jd.c&lang=ru#line-16) · [epb2jd.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fepb2jd.c&lang=ru#line-13)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_2d019c8fcddcccef"></a>
## `eraEpj`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dj1` | `double` | [in] Юлианская дата (см. примечание 4 в исходнике); 1-й параметр группы `dj1, dj2` |
| `dj2` | `double` | [in] Юлианская дата (см. примечание 4 в исходнике); 2-й параметр группы `dj1, dj2` |

**Тип результата LMX:** `double`.

```c
double eraEpj ( double dj1 , double dj2 )
```

**Нативный результат:** `double`.

**Форма вызова [`eraEpj`](../astro.lm2#L192):**

```lm2
astro\erfa\eraEpj(input_dj1 input_dj2)
```

<a id="worked-capi_2d019c8fcddcccef"></a>
**Пример на LMX · `eraEpj`**

Переведём юлианскую дату 2451545,0 в номер юлианской эпохи.

```lm2
JulianEpoch:
    return: double
    run:
        double: day := 2451545.0
        double: fraction := 0.0
        return: astro\erfa\eraEpj(day fraction)
```

Результат 2000,0 соответствует эпохе J2000.0.

**Реализация C:** [epj.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fepj.c&lang=ru#line-4)

Источник: [erfa.h:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-54) · [Адаптер LMX: astro.lm2:179](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-179) · [epj.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fepj.c&lang=ru#line-13)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_6020d808bfe2a7d3"></a>
## `eraEpj2jd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `epj` | `double` | [in] Юлианская эпоха (например, 1996.8) |
| `djm0` | `@double` | [out] Начало отсчёта модифицированной юлианской даты: всегда 2400000.5 |
| `djm` | `@double` | [out] Модифицированная юлианская дата |

```c
void eraEpj2jd ( double epj , double * djm0 , double * djm )
```

**Нативный результат:** `void`.

**Форма вызова [`eraEpj2jd`](../astro.lm2#L3578):**

```lm2
astro\erfa\eraEpj2jd(input_epj input_djm0 input_djm)
```

**Реализация C:** [epj2jd.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fepj2jd.c&lang=ru#line-4)

Источник: [erfa.h:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-55) · [Адаптер LMX: astro.lm2:3570](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3570) · [epj2jd.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fepj2jd.c&lang=ru#line-17) · [epj2jd.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fepj2jd.c&lang=ru#line-16) · [epj2jd.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fepj2jd.c&lang=ru#line-13)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_a181ee2fab5178d3"></a>
## `eraEpv00`

Астрономия/Эфемериды

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `date1` | `double` | [in] Дата по шкале TDB (см. примечание 1 в исходнике); 1-й параметр группы `date1, date2` |
| `date2` | `double` | [in] Дата по шкале TDB (см. примечание 1 в исходнике); 2-й параметр группы `date1, date2` |
| `pvh` | `@[][3]double` | [out] Гелиоцентрические положение и скорость Земли |
| `pvb` | `@[][3]double` | [out] Барицентрические положение и скорость Земли |

**Тип результата LMX:** `int`.

```c
int eraEpv00 ( double date1 , double date2 , double pvh [ 2 ] [ 3 ] , double pvb [ 2 ] [ 3 ] )
```

**Нативный результат:** `int`.

**Форма вызова [`eraEpv00`](../astro.lm2#L1315):**

```lm2
astro\erfa\eraEpv00(input_date1 input_date2 input_pvh input_pvb)
```

<a id="worked-capi_a181ee2fab5178d3"></a>
**Пример на LMX · `eraEpv00`**

Сверим ответ `eraEpv00` с контрольным значением `expected` того же типа.

```lm2
int: observed := astro\erfa\eraEpv00(date1 date2 pvh pvb)
int: matches := observed = expected
```

Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

**Реализация C:** [epv00.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fepv00.c&lang=ru#line-4)

Источник: [erfa.h:172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-172) · [Адаптер LMX: astro.lm2:1303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1303) · [erfa.h:173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-173) · [Адаптер LMX: astro.lm2:1303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1303) · [epv00.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fepv00.c&lang=ru#line-15) · [epv00.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fepv00.c&lang=ru#line-19) · [epv00.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fepv00.c&lang=ru#line-18)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_22ac651c50c352a5"></a>
## `eraEqec06`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `date1` | `double` | [in] Первая часть юлианской даты по шкале TT; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |
| `date2` | `double` | [in] Вторая часть юлианской даты по шкале TT; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |
| `dr` | `double` | [in] Прямое восхождение в ICRS (радианы) |
| `dd` | `double` | [in] Склонение в ICRS (радианы) |
| `dl` | `@double` | [out] Эклиптическая долгота (радианы) |
| `db` | `@double` | [out] Эклиптическая широта (радианы) |

```c
void eraEqec06 ( double date1 , double date2 , double dr , double dd , double * dl , double * db )
```

**Нативный результат:** `void`.

**Форма вызова [`eraEqec06`](../astro.lm2#L2611):**

```lm2
astro\erfa\eraEqec06(input_date1 input_date2 input_dr input_dd input_dl input_db)
```

**Реализация C:** [eqec06.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Feqec06.c&lang=ru#line-3)

Источник: [erfa.h:369](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-369) · [Адаптер LMX: astro.lm2:2597](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2597) · [eqec06.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Feqec06.c&lang=ru#line-15) · [eqec06.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Feqec06.c&lang=ru#line-19) · [eqec06.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Feqec06.c&lang=ru#line-16)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_9de21b86113e84d5"></a>
## `eraEqeq94`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `date1` | `double` | [in] Дата по шкале TDB (см. примечание 1 в исходнике); 1-й параметр группы `date1, date2` |
| `date2` | `double` | [in] Дата по шкале TDB (см. примечание 1 в исходнике); 2-й параметр группы `date1, date2` |

**Тип результата LMX:** `double`.

```c
double eraEqeq94 ( double date1 , double date2 )
```

**Нативный результат:** `double`.

**Форма вызова [`eraEqeq94`](../astro.lm2#L81):**

```lm2
astro\erfa\eraEqeq94(input_date1 input_date2)
```

**Реализация C:** [eqeq94.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Feqeq94.c&lang=ru#line-4)

Источник: [erfa.h:309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-309) · [Адаптер LMX: astro.lm2:44](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-44) · [eqeq94.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Feqeq94.c&lang=ru#line-13)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_0dc6ed437c19e835"></a>
## `eraEra00`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dj1` | `double` | [in] Первая часть юлианской даты по шкале UT1; полная дата равна `dj1 + dj2`. (см. примечание в исходнике) |
| `dj2` | `double` | [in] Вторая часть юлианской даты по шкале UT1; полная дата равна `dj1 + dj2`. (см. примечание в исходнике) |

**Тип результата LMX:** `double`.

```c
double eraEra00 ( double dj1 , double dj2 )
```

**Нативный результат:** `double`.

**Форма вызова [`eraEra00`](../astro.lm2#L198):**

```lm2
astro\erfa\eraEra00(input_dj1 input_dj2)
```

**Реализация C:** [era00.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fera00.c&lang=ru#line-4)

Источник: [erfa.h:310](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-310) · [Адаптер LMX: astro.lm2:179](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-179) · [era00.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fera00.c&lang=ru#line-13)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_22047e155dbb40be"></a>
## `eraFad03`

Astronomy/FundamentalArgs

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `t` | `double` | [in] Время TDB в юлианских столетиях от J2000.0 (см. примечание 1 в исходнике) |

**Тип результата LMX:** `double`.

```c
double eraFad03 ( double t )
```

**Нативный результат:** `double`.

**Форма вызова [`eraFad03`](../astro.lm2#L227):**

```lm2
astro\erfa\eraFad03(input_t)
```

<a id="worked-capi_22047e155dbb40be"></a>
**Пример на LMX · `eraFad03`**

Измерим отклонение результата `eraFad03` от опорного значения `reference`.

```lm2
double: observed := astro\erfa\eraFad03(t)
double: difference := observed - reference
```

Знак разности показывает направление отклонения. Например, для 2,5 и 2 получим 0,5.

**Реализация C:** [fad03.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffad03.c&lang=ru#line-4)

Источник: [erfa.h:178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-178) · [Адаптер LMX: astro.lm2:221](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-221) · [erfa.h:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-179) · [Адаптер LMX: astro.lm2:221](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-221) · [fad03.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffad03.c&lang=ru#line-14)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_5bf2fc2cec699fa1"></a>
## `eraFae03`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `t` | `double` | [in] Время TDB в юлианских столетиях от J2000.0 (см. примечание 1 в исходнике) |

**Тип результата LMX:** `double`.

```c
double eraFae03 ( double t )
```

**Нативный результат:** `double`.

**Форма вызова [`eraFae03`](../astro.lm2#L232):**

```lm2
astro\erfa\eraFae03(input_t)
```

**Реализация C:** [fae03.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffae03.c&lang=ru#line-4)

Источник: [erfa.h:180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-180) · [Адаптер LMX: astro.lm2:221](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-221) · [fae03.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffae03.c&lang=ru#line-14)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_5f8c48e8a8d6b6e7"></a>
## `eraFaf03`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `t` | `double` | [in] Время TDB в юлианских столетиях от J2000.0 (см. примечание 1 в исходнике) |

**Тип результата LMX:** `double`.

```c
double eraFaf03 ( double t )
```

**Нативный результат:** `double`.

**Форма вызова [`eraFaf03`](../astro.lm2#L237):**

```lm2
astro\erfa\eraFaf03(input_t)
```

**Реализация C:** [faf03.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffaf03.c&lang=ru#line-4)

Источник: [erfa.h:181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-181) · [Адаптер LMX: astro.lm2:221](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-221) · [faf03.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffaf03.c&lang=ru#line-15)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_eb8db714fce43f5c"></a>
## `eraFaju03`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `t` | `double` | [in] Время TDB в юлианских столетиях от J2000.0 (см. примечание 1 в исходнике) |

**Тип результата LMX:** `double`.

```c
double eraFaju03 ( double t )
```

**Нативный результат:** `double`.

**Форма вызова [`eraFaju03`](../astro.lm2#L242):**

```lm2
astro\erfa\eraFaju03(input_t)
```

**Реализация C:** [faju03.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffaju03.c&lang=ru#line-4)

Источник: [erfa.h:182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-182) · [Адаптер LMX: astro.lm2:221](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-221) · [faju03.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffaju03.c&lang=ru#line-14)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_d3fbc4ea010dd6ef"></a>
## `eraFal03`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `t` | `double` | [in] Время TDB в юлианских столетиях от J2000.0 (см. примечание 1 в исходнике) |

**Тип результата LMX:** `double`.

```c
double eraFal03 ( double t )
```

**Нативный результат:** `double`.

**Форма вызова [`eraFal03`](../astro.lm2#L247):**

```lm2
astro\erfa\eraFal03(input_t)
```

**Реализация C:** [fal03.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffal03.c&lang=ru#line-4)

Источник: [erfa.h:183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-183) · [Адаптер LMX: astro.lm2:221](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-221) · [fal03.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffal03.c&lang=ru#line-14)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_464f30d393b4fe0d"></a>
## `eraFalp03`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `t` | `double` | [in] Время TDB в юлианских столетиях от J2000.0 (см. примечание 1 в исходнике) |

**Тип результата LMX:** `double`.

```c
double eraFalp03 ( double t )
```

**Нативный результат:** `double`.

**Форма вызова [`eraFalp03`](../astro.lm2#L252):**

```lm2
astro\erfa\eraFalp03(input_t)
```

**Реализация C:** [falp03.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffalp03.c&lang=ru#line-4)

Источник: [erfa.h:184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-184) · [Адаптер LMX: astro.lm2:221](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-221) · [falp03.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffalp03.c&lang=ru#line-14)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_3356a2b1cb73824a"></a>
## `eraFama03`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `t` | `double` | [in] Время TDB в юлианских столетиях от J2000.0 (см. примечание 1 в исходнике) |

**Тип результата LMX:** `double`.

```c
double eraFama03 ( double t )
```

**Нативный результат:** `double`.

**Форма вызова [`eraFama03`](../astro.lm2#L257):**

```lm2
astro\erfa\eraFama03(input_t)
```

**Реализация C:** [fama03.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffama03.c&lang=ru#line-4)

Источник: [erfa.h:185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-185) · [Адаптер LMX: astro.lm2:221](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-221) · [fama03.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffama03.c&lang=ru#line-14)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_d240f645b1163ca6"></a>
## `eraFame03`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `t` | `double` | [in] Время TDB в юлианских столетиях от J2000.0 (см. примечание 1 в исходнике) |

**Тип результата LMX:** `double`.

```c
double eraFame03 ( double t )
```

**Нативный результат:** `double`.

**Форма вызова [`eraFame03`](../astro.lm2#L262):**

```lm2
astro\erfa\eraFame03(input_t)
```

**Реализация C:** [fame03.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffame03.c&lang=ru#line-4)

Источник: [erfa.h:186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-186) · [Адаптер LMX: astro.lm2:221](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-221) · [fame03.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffame03.c&lang=ru#line-14)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_ff8d4cffa8328b35"></a>
## `eraFane03`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `t` | `double` | [in] Время TDB в юлианских столетиях от J2000.0 (см. примечание 1 в исходнике) |

**Тип результата LMX:** `double`.

```c
double eraFane03 ( double t )
```

**Нативный результат:** `double`.

**Форма вызова [`eraFane03`](../astro.lm2#L267):**

```lm2
astro\erfa\eraFane03(input_t)
```

**Реализация C:** [fane03.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffane03.c&lang=ru#line-4)

Источник: [erfa.h:187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-187) · [Адаптер LMX: astro.lm2:221](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-221) · [fane03.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffane03.c&lang=ru#line-14)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_b61a57aed52c8178"></a>
## `eraFaom03`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `t` | `double` | [in] Время TDB в юлианских столетиях от J2000.0 (см. примечание 1 в исходнике) |

**Тип результата LMX:** `double`.

```c
double eraFaom03 ( double t )
```

**Нативный результат:** `double`.

**Форма вызова [`eraFaom03`](../astro.lm2#L272):**

```lm2
astro\erfa\eraFaom03(input_t)
```

**Реализация C:** [faom03.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffaom03.c&lang=ru#line-4)

Источник: [erfa.h:188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-188) · [Адаптер LMX: astro.lm2:221](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-221) · [faom03.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffaom03.c&lang=ru#line-14)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_655d1eda1c937779"></a>
## `eraFapa03`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `t` | `double` | [in] Время TDB в юлианских столетиях от J2000.0 (см. примечание 1 в исходнике) |

**Тип результата LMX:** `double`.

```c
double eraFapa03 ( double t )
```

**Нативный результат:** `double`.

**Форма вызова [`eraFapa03`](../astro.lm2#L277):**

```lm2
astro\erfa\eraFapa03(input_t)
```

**Реализация C:** [fapa03.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffapa03.c&lang=ru#line-3)

Источник: [erfa.h:189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-189) · [Адаптер LMX: astro.lm2:221](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-221) · [fapa03.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffapa03.c&lang=ru#line-13)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_fb7d125a0bace9bc"></a>
## `eraFasa03`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `t` | `double` | [in] Время TDB в юлианских столетиях от J2000.0 (см. примечание 1 в исходнике) |

**Тип результата LMX:** `double`.

```c
double eraFasa03 ( double t )
```

**Нативный результат:** `double`.

**Форма вызова [`eraFasa03`](../astro.lm2#L282):**

```lm2
astro\erfa\eraFasa03(input_t)
```

**Реализация C:** [fasa03.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffasa03.c&lang=ru#line-4)

Источник: [erfa.h:190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-190) · [Адаптер LMX: astro.lm2:221](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-221) · [fasa03.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffasa03.c&lang=ru#line-14)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_a40e58ed44e8337f"></a>
## `eraFaur03`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `t` | `double` | [in] Время TDB в юлианских столетиях от J2000.0 (см. примечание 1 в исходнике) |

**Тип результата LMX:** `double`.

```c
double eraFaur03 ( double t )
```

**Нативный результат:** `double`.

**Форма вызова [`eraFaur03`](../astro.lm2#L287):**

```lm2
astro\erfa\eraFaur03(input_t)
```

**Реализация C:** [faur03.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffaur03.c&lang=ru#line-4)

Источник: [erfa.h:191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-191) · [Адаптер LMX: astro.lm2:221](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-221) · [faur03.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffaur03.c&lang=ru#line-14)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_a61f8622bd5a590f"></a>
## `eraFave03`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `t` | `double` | [in] Время TDB в юлианских столетиях от J2000.0 (см. примечание 1 в исходнике) |

**Тип результата LMX:** `double`.

```c
double eraFave03 ( double t )
```

**Нативный результат:** `double`.

**Форма вызова [`eraFave03`](../astro.lm2#L292):**

```lm2
astro\erfa\eraFave03(input_t)
```

**Реализация C:** [fave03.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffave03.c&lang=ru#line-4)

Источник: [erfa.h:192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-192) · [Адаптер LMX: astro.lm2:221](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-221) · [fave03.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffave03.c&lang=ru#line-14)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_80a86ba93eaa0b89"></a>
## `eraFk425`

Astronomy/StarCatalogs

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r1950` | `double` | [in] Прямое восхождение для B1950.0 (рад; все данные для B1950.0, FK4) |
| `d1950` | `double` | [in] Склонение для B1950.0 (рад; все данные для B1950.0, FK4) |
| `dr1950` | `double` | [in] Собственные движения для B1950.0 (рад/тропический год; все данные для B1950.0, FK4); 1-й параметр группы `dr1950, dd1950` |
| `dd1950` | `double` | [in] Собственные движения для B1950.0 (рад/тропический год; все данные для B1950.0, FK4); 2-й параметр группы `dr1950, dd1950` |
| `p1950` | `double` | [in] Параллакс (угловые секунды; все данные для B1950.0, FK4) |
| `v1950` | `double` | [in] Лучевая скорость (км/с, положительное значение означает удаление; все данные для B1950.0, FK4) |
| `r2000` | `@double` | [out] Прямое восхождение для J2000.0 (рад; все данные для J2000.0, FK5) |
| `d2000` | `@double` | [out] Склонение для J2000.0 (рад; все данные для J2000.0, FK5) |
| `dr2000` | `@double` | [out] Собственные движения для J2000.0 (рад/юлианский год; все данные для J2000.0, FK5); 1-й параметр группы `dr2000, dd2000` |
| `dd2000` | `@double` | [out] Собственные движения для J2000.0 (рад/юлианский год; все данные для J2000.0, FK5); 2-й параметр группы `dr2000, dd2000` |
| `p2000` | `@double` | [out] Параллакс (угловые секунды; все данные для J2000.0, FK5) |
| `v2000` | `@double` | [out] Лучевая скорость (км/с, положительное значение означает удаление; все данные для J2000.0, FK5) |

```c
void eraFk425 ( double r1950 , double d1950 , double dr1950 , double dd1950 , double p1950 , double v1950 , double * r2000 , double * d2000 , double * dr2000 , double * dd2000 , double * p2000 , double * v2000 )
```

**Нативный результат:** `void`.

**Форма вызова [`eraFk425`](../astro.lm2#L2339):**

```lm2
astro\erfa\eraFk425(input_r1950 input_d1950 input_dr1950 input_dd1950 input_p1950 input_v1950 input_r2000 input_d2000 input_dr2000 input_dd2000 input_p2000 input_v2000)
```

**Реализация C:** [fk425.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk425.c&lang=ru#line-4)

Источник: [erfa.h:328](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-328) · [Адаптер LMX: astro.lm2:2308](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2308) · [erfa.h:329](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-329) · [Адаптер LMX: astro.lm2:2308](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2308) · [fk425.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk425.c&lang=ru#line-21) · [fk425.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk425.c&lang=ru#line-27) · [fk425.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk425.c&lang=ru#line-22) · [fk425.c:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk425.c&lang=ru#line-28) · [fk425.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk425.c&lang=ru#line-23) · [fk425.c:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk425.c&lang=ru#line-29) · [fk425.c:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk425.c&lang=ru#line-24) · [fk425.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk425.c&lang=ru#line-30)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_b68a9880a1b134c6"></a>
## `eraFk45z`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r1950` | `double` | [in] Прямое восхождение в FK4 для равноденствия B1950.0 на указанную эпоху (рад) |
| `d1950` | `double` | [in] Склонение в FK4 для равноденствия B1950.0 на указанную эпоху (рад) |
| `bepoch` | `double` | [in] Бесселева эпоха (например, 1979.3) |
| `r2000` | `@double` | [out] Прямое восхождение в FK5 для J2000.0 (рад) |
| `d2000` | `@double` | [out] Склонение в FK5 для J2000.0 (рад) |

```c
void eraFk45z ( double r1950 , double d1950 , double bepoch , double * r2000 , double * d2000 )
```

**Нативный результат:** `void`.

**Форма вызова [`eraFk45z`](../astro.lm2#L2857):**

```lm2
astro\erfa\eraFk45z(input_r1950 input_d1950 input_bepoch input_r2000 input_d2000)
```

**Реализация C:** [fk45z.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk45z.c&lang=ru#line-4)

Источник: [erfa.h:335](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-335) · [Адаптер LMX: astro.lm2:2845](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2845) · [fk45z.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk45z.c&lang=ru#line-23) · [fk45z.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk45z.c&lang=ru#line-22) · [fk45z.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk45z.c&lang=ru#line-26)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_cdacf2dd329e4716"></a>
## `eraFk524`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r2000` | `double` | [in] Прямое восхождение для J2000.0 (рад; все данные для J2000.0, FK5) |
| `d2000` | `double` | [in] Склонение для J2000.0 (рад; все данные для J2000.0, FK5) |
| `dr2000` | `double` | [in] Собственные движения для J2000.0 (рад/юлианский год; все данные для J2000.0, FK5); 1-й параметр группы `dr2000, dd2000` |
| `dd2000` | `double` | [in] Собственные движения для J2000.0 (рад/юлианский год; все данные для J2000.0, FK5); 2-й параметр группы `dr2000, dd2000` |
| `p2000` | `double` | [in] Параллакс (угловые секунды; все данные для J2000.0, FK5) |
| `v2000` | `double` | [in] Лучевая скорость (км/с, положительное значение означает удаление; все данные для J2000.0, FK5) |
| `r1950` | `@double` | [out] Прямое восхождение для B1950.0 (рад; все данные для B1950.0, FK4) |
| `d1950` | `@double` | [out] Склонение для B1950.0 (рад; все данные для B1950.0, FK4) |
| `dr1950` | `@double` | [out] Собственные движения для B1950.0 (рад/тропический год; все данные для B1950.0, FK4); 1-й параметр группы `dr1950, dd1950` |
| `dd1950` | `@double` | [out] Собственные движения для B1950.0 (рад/тропический год; все данные для B1950.0, FK4); 2-й параметр группы `dr1950, dd1950` |
| `p1950` | `@double` | [out] Параллакс (угловые секунды; все данные для B1950.0, FK4) |
| `v1950` | `@double` | [out] Лучевая скорость (км/с, положительное значение означает удаление; все данные для B1950.0, FK4) |

```c
void eraFk524 ( double r2000 , double d2000 , double dr2000 , double dd2000 , double p2000 , double v2000 , double * r1950 , double * d1950 , double * dr1950 , double * dd1950 , double * p1950 , double * v1950 )
```

**Нативный результат:** `void`.

**Форма вызова [`eraFk524`](../astro.lm2#L2373):**

```lm2
astro\erfa\eraFk524(input_r2000 input_d2000 input_dr2000 input_dd2000 input_p2000 input_v2000 input_r1950 input_d1950 input_dr1950 input_dd1950 input_p1950 input_v1950)
```

**Реализация C:** [fk524.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk524.c&lang=ru#line-4)

Источник: [erfa.h:337](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-337) · [Адаптер LMX: astro.lm2:2343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2343) · [fk524.c:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk524.c&lang=ru#line-24) · [fk524.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk524.c&lang=ru#line-18) · [fk524.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk524.c&lang=ru#line-25) · [fk524.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk524.c&lang=ru#line-19) · [fk524.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk524.c&lang=ru#line-26) · [fk524.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk524.c&lang=ru#line-20) · [fk524.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk524.c&lang=ru#line-27) · [fk524.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk524.c&lang=ru#line-21)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_aedb50d0e2d979ca"></a>
## `eraFk52h`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r5` | `double` | [in] Прямое восхождение (радианы) |
| `d5` | `double` | [in] Склонение (радианы) |
| `dr5` | `double` | [in] Собственное движение по прямому восхождению (dRA/dt, рад/юлианский год) |
| `dd5` | `double` | [in] Собственное движение по склонению (dDec/dt, рад/юлианский год) |
| `px5` | `double` | [in] Параллакс (угловые секунды) |
| `rv5` | `double` | [in] Лучевая скорость (км/с, положительное значение означает удаление) |
| `rh` | `@double` | [out] Прямое восхождение (радианы) |
| `dh` | `@double` | [out] Склонение (радианы) |
| `drh` | `@double` | [out] Собственное движение по прямому восхождению (dRA/dt, рад/юлианский год) |
| `ddh` | `@double` | [out] Собственное движение по склонению (dDec/dt, рад/юлианский год) |
| `pxh` | `@double` | [out] Параллакс (угловые секунды) |
| `rvh` | `@double` | [out] Лучевая скорость (км/с, положительное значение означает удаление) |

```c
void eraFk52h ( double r5 , double d5 , double dr5 , double dd5 , double px5 , double rv5 , double * rh , double * dh , double * drh , double * ddh , double * pxh , double * rvh )
```

**Нативный результат:** `void`.

**Форма вызова [`eraFk52h`](../astro.lm2#L2403):**

```lm2
astro\erfa\eraFk52h(input_r5 input_d5 input_dr5 input_dd5 input_px5 input_rv5 input_rh input_dh input_drh input_ddh input_pxh input_rvh)
```

**Реализация C:** [fk52h.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk52h.c&lang=ru#line-3)

Источник: [erfa.h:343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-343) · [Адаптер LMX: astro.lm2:2377](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2377) · [fk52h.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk52h.c&lang=ru#line-16) · [fk52h.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk52h.c&lang=ru#line-18) · [fk52h.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk52h.c&lang=ru#line-26) · [fk52h.c:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk52h.c&lang=ru#line-24) · [fk52h.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk52h.c&lang=ru#line-17) · [fk52h.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk52h.c&lang=ru#line-25) · [fk52h.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk52h.c&lang=ru#line-19) · [fk52h.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk52h.c&lang=ru#line-27) · [fk52h.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk52h.c&lang=ru#line-15) · [fk52h.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk52h.c&lang=ru#line-23) · [fk52h.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk52h.c&lang=ru#line-20) · [fk52h.c:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk52h.c&lang=ru#line-28)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_61666c86b501ed2e"></a>
## `eraFk54z`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r2000` | `double` | [in] Прямое восхождение в FK5 для J2000.0 (рад) |
| `d2000` | `double` | [in] Склонение в FK5 для J2000.0 (рад) |
| `bepoch` | `double` | [in] Бесселева эпоха (например, 1950.0) |
| `r1950` | `@double` | [out] Прямое восхождение в FK4 для равноденствия B1950.0 на эпоху BEPOCH (рад) |
| `d1950` | `@double` | [out] Склонение в FK4 для равноденствия B1950.0 на эпоху BEPOCH (рад) |
| `dr1950` | `@double` | [out] Собственные движения в FK4 для B1950.0 (рад/тропический год); 1-й параметр группы `dr1950, dd1950` |
| `dd1950` | `@double` | [out] Собственные движения в FK4 для B1950.0 (рад/тропический год); 2-й параметр группы `dr1950, dd1950` |

```c
void eraFk54z ( double r2000 , double d2000 , double bepoch , double * r1950 , double * d1950 , double * dr1950 , double * dd1950 )
```

**Нативный результат:** `void`.

**Форма вызова [`eraFk54z`](../astro.lm2#L3016):**

```lm2
astro\erfa\eraFk54z(input_r2000 input_d2000 input_bepoch input_r1950 input_d1950 input_dr1950 input_dd1950)
```

**Реализация C:** [fk54z.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk54z.c&lang=ru#line-3)

Источник: [erfa.h:347](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-347) · [Адаптер LMX: astro.lm2:2998](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2998) · [fk54z.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk54z.c&lang=ru#line-16) · [fk54z.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk54z.c&lang=ru#line-19) · [fk54z.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk54z.c&lang=ru#line-15) · [fk54z.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk54z.c&lang=ru#line-20)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_8e7131031ffefe61"></a>
## `eraFk5hip`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r5h` | `@[][3]double` | [out] Матрица поворота FK5 относительно системы Hipparcos (см. примечание 2 в исходнике) |
| `s5h` | `@[]double` | [out] Вектор вращения FK5 относительно системы Hipparcos (см. примечание 3 в исходнике) |

```c
void eraFk5hip ( double r5h [ 3 ] [ 3 ] , double s5h [ 3 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`eraFk5hip`](../astro.lm2#L904):**

```lm2
astro\erfa\eraFk5hip(input_r5h input_s5h)
```

<a id="worked-capi_8e7131031ffefe61"></a>
**Пример на LMX · `eraFk5hip`**

Посчитаем вызовы `eraFk5hip` при обработке очередного элемента.

```lm2
if: hasItem
    astro\erfa\eraFk5hip(r5h s5h)
    calls += 1
```

Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

**Реализация C:** [fk5hip.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk5hip.c&lang=ru#line-4)

Источник: [erfa.h:350](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-350) · [Адаптер LMX: astro.lm2:898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-898) · [fk5hip.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk5hip.c&lang=ru#line-13) · [fk5hip.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk5hip.c&lang=ru#line-14)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_9e7dcf4d5f6e6ec4"></a>
## `eraFk5hz`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r5` | `double` | [in] Прямое восхождение в FK5 для равноденствия J2000.0 на указанную дату (радианы) |
| `d5` | `double` | [in] Склонение в FK5 для равноденствия J2000.0 на указанную дату (радианы) |
| `date1` | `double` | [in] Дата по шкале TDB (см. примечания 1,2 в исходнике); 1-й параметр группы `date1, date2` |
| `date2` | `double` | [in] Дата по шкале TDB (см. примечания 1,2 в исходнике); 2-й параметр группы `date1, date2` |
| `rh` | `@double` | [out] Прямое восхождение в системе Hipparcos (радианы) |
| `dh` | `@double` | [out] Склонение в системе Hipparcos (радианы) |

```c
void eraFk5hz ( double r5 , double d5 , double date1 , double date2 , double * rh , double * dh )
```

**Нативный результат:** `void`.

**Форма вызова [`eraFk5hz`](../astro.lm2#L2665):**

```lm2
astro\erfa\eraFk5hz(input_r5 input_d5 input_date1 input_date2 input_rh input_dh)
```

**Реализация C:** [fk5hz.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk5hz.c&lang=ru#line-4)

Источник: [erfa.h:351](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-351) · [Адаптер LMX: astro.lm2:2651](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2651) · [fk5hz.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk5hz.c&lang=ru#line-16) · [fk5hz.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk5hz.c&lang=ru#line-17) · [fk5hz.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk5hz.c&lang=ru#line-21) · [fk5hz.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk5hz.c&lang=ru#line-15) · [fk5hz.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk5hz.c&lang=ru#line-20)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_4309205f39b217ca"></a>
## `eraFw2m`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `gamb` | `double` | [in] Угол Фукусимы—Уильямса gamma_bar (радианы) |
| `phib` | `double` | [in] Угол Фукусимы—Уильямса phi_bar (радианы) |
| `psi` | `double` | [in] Угол Фукусимы—Уильямса psi (радианы) |
| `eps` | `double` | [in] Угол Фукусимы—Уильямса epsilon (радианы) |
| `r` | `@[][3]double` | [out] матрица вращения |

```c
void eraFw2m ( double gamb , double phib , double psi , double eps , double r [ 3 ] [ 3 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`eraFw2m`](../astro.lm2#L1769):**

```lm2
astro\erfa\eraFw2m(input_gamb input_phib input_psi input_eps input_r)
```

**Реализация C:** [fw2m.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffw2m.c&lang=ru#line-3)

Источник: [erfa.h:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-227) · [Адаптер LMX: astro.lm2:1757](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1757) · [fw2m.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffw2m.c&lang=ru#line-16) · [fw2m.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffw2m.c&lang=ru#line-13) · [fw2m.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffw2m.c&lang=ru#line-14) · [fw2m.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffw2m.c&lang=ru#line-15) · [fw2m.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffw2m.c&lang=ru#line-19)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_61da7f64009d3585"></a>
## `eraFw2xy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `gamb` | `double` | [in] Угол Фукусимы—Уильямса gamma_bar (радианы) |
| `phib` | `double` | [in] Угол Фукусимы—Уильямса phi_bar (радианы) |
| `psi` | `double` | [in] Угол Фукусимы—Уильямса psi (радианы) |
| `eps` | `double` | [in] Угол Фукусимы—Уильямса epsilon (радианы) |
| `x` | `@double` | [out] Компоненты X,Y единичного вектора небесного промежуточного полюса CIP; 1-й параметр группы `x, y` |
| `y` | `@double` | [out] Компоненты X,Y единичного вектора небесного промежуточного полюса CIP; 2-й параметр группы `x, y` |

```c
void eraFw2xy ( double gamb , double phib , double psi , double eps , double * x , double * y )
```

**Нативный результат:** `void`.

**Форма вызова [`eraFw2xy`](../astro.lm2#L2629):**

```lm2
astro\erfa\eraFw2xy(input_gamb input_phib input_psi input_eps input_x input_y)
```

**Реализация C:** [fw2xy.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffw2xy.c&lang=ru#line-3)

Источник: [erfa.h:229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-229) · [Адаптер LMX: astro.lm2:2615](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2615) · [fw2xy.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffw2xy.c&lang=ru#line-16) · [fw2xy.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffw2xy.c&lang=ru#line-13) · [fw2xy.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffw2xy.c&lang=ru#line-14) · [fw2xy.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffw2xy.c&lang=ru#line-15) · [fw2xy.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffw2xy.c&lang=ru#line-19)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_8a89ac616fdf1860"></a>
## `eraG2icrs`

Astronomy/GalacticCoordinates

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dl` | `double` | [in] Галактическая долгота (радианы) |
| `db` | `double` | [in] Галактическая широта (радианы) |
| `dr` | `@double` | [out] Прямое восхождение в ICRS (радианы) |
| `dd` | `@double` | [out] Склонение в ICRS (радианы) |

```c
void eraG2icrs ( double dl , double db , double * dr , double * dd )
```

**Нативный результат:** `void`.

**Форма вызова [`eraG2icrs`](../astro.lm2#L3114):**

```lm2
astro\erfa\eraG2icrs(input_dl input_db input_dr input_dd)
```

**Реализация C:** [g2icrs.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fg2icrs.c&lang=ru#line-4)

Источник: [erfa.h:375](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-375) · [Адаптер LMX: astro.lm2:3103](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3103) · [erfa.h:376](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-376) · [Адаптер LMX: astro.lm2:3103](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3103) · [g2icrs.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fg2icrs.c&lang=ru#line-14) · [g2icrs.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fg2icrs.c&lang=ru#line-18) · [g2icrs.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fg2icrs.c&lang=ru#line-13) · [g2icrs.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fg2icrs.c&lang=ru#line-17)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_9319bd88f71867a4"></a>
## `eraGc2gd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Идентификатор эллипсоида (см. примечание 1 в исходнике) |
| `xyz` | `@[]double` | [in] Геоцентрический вектор (см. примечание 2 в исходнике) |
| `elong` | `@double` | [out] Долгота (радианы, восточная долгота положительна, см. примечание 3 в исходнике) |
| `phi` | `@double` | [out] Широта (геодезическая величина, радианы, см. примечание 3 в исходнике) |
| `height` | `@double` | [out] Высота над эллипсоидом (геодезическая величина, см. примечания 2,3 в исходнике) |

**Тип результата LMX:** `int`.

```c
int eraGc2gd ( int n , double xyz [ 3 ] , double * elong , double * phi , double * height )
```

**Нативный результат:** `int`.

**Форма вызова [`eraGc2gd`](../astro.lm2#L3607):**

```lm2
astro\erfa\eraGc2gd(input_n input_xyz input_elong input_phi input_height)
```

**Реализация C:** [gc2gd.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgc2gd.c&lang=ru#line-4)

Источник: [erfa.h:381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-381) · [Адаптер LMX: astro.lm2:3594](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3594) · [gc2gd.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgc2gd.c&lang=ru#line-19) · [gc2gd.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgc2gd.c&lang=ru#line-21) · [gc2gd.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgc2gd.c&lang=ru#line-15) · [gc2gd.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgc2gd.c&lang=ru#line-20) · [gc2gd.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgc2gd.c&lang=ru#line-16)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_38e80c6131081f35"></a>
## `eraGc2gde`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `double` | [in] Экваториальный радиус (см. примечания 2,4 в исходнике) |
| `f` | `double` | [in] Сжатие эллипсоида (см. примечание 3 в исходнике) |
| `xyz` | `@[]double` | [in] Геоцентрический вектор (см. примечание 4 в исходнике) |
| `elong` | `@double` | [out] Долгота (радианы, восточная долгота положительна) |
| `phi` | `@double` | [out] Широта (геодезическая величина, радианы) |
| `height` | `@double` | [out] Высота над эллипсоидом (геодезическая величина, см. примечание 4 в исходнике) |

**Тип результата LMX:** `int`.

```c
int eraGc2gde ( double a , double f , double xyz [ 3 ] , double * elong , double * phi , double * height )
```

**Нативный результат:** `int`.

**Форма вызова [`eraGc2gde`](../astro.lm2#L1678):**

```lm2
astro\erfa\eraGc2gde(input_a input_f input_xyz input_elong input_phi input_height)
```

**Реализация C:** [gc2gde.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgc2gde.c&lang=ru#line-4)

Источник: [erfa.h:383](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-383) · [Адаптер LMX: astro.lm2:1663](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1663) · [gc2gde.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgc2gde.c&lang=ru#line-15) · [gc2gde.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgc2gde.c&lang=ru#line-20) · [gc2gde.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgc2gde.c&lang=ru#line-16) · [gc2gde.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgc2gde.c&lang=ru#line-22) · [gc2gde.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgc2gde.c&lang=ru#line-21) · [gc2gde.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgc2gde.c&lang=ru#line-17)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_001e11d2b327849b"></a>
## `eraGd2gc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Идентификатор эллипсоида (см. примечание 1 в исходнике) |
| `elong` | `double` | [in] Долгота (радианы, восточная долгота положительна, см. примечание 3 в исходнике) |
| `phi` | `double` | [in] Широта (геодезическая величина, радианы, см. примечание 3 в исходнике) |
| `height` | `double` | [in] Высота над эллипсоидом (геодезическая величина, см. примечания 2,3 в исходнике) |
| `xyz` | `@[]double` | [out] Геоцентрический вектор (см. примечание 2 в исходнике) |

**Тип результата LMX:** `int`.

```c
int eraGd2gc ( int n , double elong , double phi , double height , double xyz [ 3 ] )
```

**Нативный результат:** `int`.

**Форма вызова [`eraGd2gc`](../astro.lm2#L3625):**

```lm2
astro\erfa\eraGd2gc(input_n input_elong input_phi input_height input_xyz)
```

**Реализация C:** [gd2gc.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgd2gc.c&lang=ru#line-4)

Источник: [erfa.h:385](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-385) · [Адаптер LMX: astro.lm2:3612](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3612) · [gd2gc.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgd2gc.c&lang=ru#line-16) · [gd2gc.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgd2gc.c&lang=ru#line-18) · [gd2gc.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgd2gc.c&lang=ru#line-15) · [gd2gc.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgd2gc.c&lang=ru#line-17) · [gd2gc.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgd2gc.c&lang=ru#line-21)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_8a269af365036b05"></a>
## `eraGd2gce`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `double` | [in] Экваториальный радиус (см. примечания 1,3,4 в исходнике) |
| `f` | `double` | [in] Сжатие эллипсоида (см. примечания 2,4 в исходнике) |
| `elong` | `double` | [in] Долгота (радианы, восточная долгота положительна, см. примечание 4 в исходнике) |
| `phi` | `double` | [in] Широта (геодезическая величина, радианы, см. примечание 4 в исходнике) |
| `height` | `double` | [in] Высота над эллипсоидом (геодезическая величина, см. примечания 3,4 в исходнике) |
| `xyz` | `@[]double` | [out] Геоцентрический вектор (см. примечание 3 в исходнике) |

**Тип результата LMX:** `int`.

```c
int eraGd2gce ( double a , double f , double elong , double phi , double height , double xyz [ 3 ] )
```

**Нативный результат:** `int`.

**Форма вызова [`eraGd2gce`](../astro.lm2#L1806):**

```lm2
astro\erfa\eraGd2gce(input_a input_f input_elong input_phi input_height input_xyz)
```

**Реализация C:** [gd2gce.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgd2gce.c&lang=ru#line-4)

Источник: [erfa.h:387](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-387) · [Адаптер LMX: astro.lm2:1791](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1791) · [gd2gce.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgd2gce.c&lang=ru#line-15) · [gd2gce.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgd2gce.c&lang=ru#line-17) · [gd2gce.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgd2gce.c&lang=ru#line-16) · [gd2gce.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgd2gce.c&lang=ru#line-19) · [gd2gce.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgd2gce.c&lang=ru#line-18) · [gd2gce.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgd2gce.c&lang=ru#line-22)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_a8c0d5ac95784893"></a>
## `eraGetLeapSeconds`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `leapseconds` | `@@eraLEAPSECOND` | [out] Массив записей с годом, месяцем и разностью TAI − UTC |

**Тип результата LMX:** `int`.

```c
int eraGetLeapSeconds ( eraLEAPSECOND * * leapseconds )
```

**Нативный результат:** `int`.

**Форма вызова [`eraGetLeapSeconds`](../astro.lm2#L3826):**

```lm2
astro\erfa\eraGetLeapSeconds(input_leapseconds)
```

**Реализация C:** [erfadatextra.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfadatextra.c&lang=ru#line-25)

Источник: [erfaextra.h:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaextra.h&lang=ru#line-74) · [Адаптер LMX: astro.lm2:3821](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3821) · [erfadatextra.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfadatextra.c&lang=ru#line-30)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_935565e21b67b9de"></a>
## `eraGmst00`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `uta` | `double` | [in] Первая часть юлианской даты по шкале UT1; полная дата равна `uta + utb`. (см. примечания 1,2 в исходнике) |
| `utb` | `double` | [in] Вторая часть юлианской даты по шкале UT1; полная дата равна `uta + utb`. (см. примечания 1,2 в исходнике) |
| `tta` | `double` | [in] Первая часть юлианской даты по шкале TT; полная дата равна `tta + ttb`. (см. примечания 1,2 в исходнике) |
| `ttb` | `double` | [in] Вторая часть юлианской даты по шкале TT; полная дата равна `tta + ttb`. (см. примечания 1,2 в исходнике) |

**Тип результата LMX:** `double`.

```c
double eraGmst00 ( double uta , double utb , double tta , double ttb )
```

**Нативный результат:** `double`.

**Форма вызова [`eraGmst00`](../astro.lm2#L324):**

```lm2
astro\erfa\eraGmst00(input_uta input_utb input_tta input_ttb)
```

**Реализация C:** [gmst00.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgmst00.c&lang=ru#line-4)

Источник: [erfa.h:311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-311) · [Адаптер LMX: astro.lm2:313](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-313) · [gmst00.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgmst00.c&lang=ru#line-15) · [gmst00.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgmst00.c&lang=ru#line-14)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_53e5e20ffcb5d3f3"></a>
## `eraGmst06`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `uta` | `double` | [in] Первая часть юлианской даты по шкале UT1; полная дата равна `uta + utb`. (см. примечания 1,2 в исходнике) |
| `utb` | `double` | [in] Вторая часть юлианской даты по шкале UT1; полная дата равна `uta + utb`. (см. примечания 1,2 в исходнике) |
| `tta` | `double` | [in] Первая часть юлианской даты по шкале TT; полная дата равна `tta + ttb`. (см. примечания 1,2 в исходнике) |
| `ttb` | `double` | [in] Вторая часть юлианской даты по шкале TT; полная дата равна `tta + ttb`. (см. примечания 1,2 в исходнике) |

**Тип результата LMX:** `double`.

```c
double eraGmst06 ( double uta , double utb , double tta , double ttb )
```

**Нативный результат:** `double`.

**Форма вызова [`eraGmst06`](../astro.lm2#L332):**

```lm2
astro\erfa\eraGmst06(input_uta input_utb input_tta input_ttb)
```

**Реализация C:** [gmst06.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgmst06.c&lang=ru#line-4)

Источник: [erfa.h:312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-312) · [Адаптер LMX: astro.lm2:313](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-313) · [gmst06.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgmst06.c&lang=ru#line-14) · [gmst06.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgmst06.c&lang=ru#line-13)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_eda3c471c61a9754"></a>
## `eraGmst82`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dj1` | `double` | [in] Юлианская дата по шкале UT1 (см. примечание в исходнике); 1-й параметр группы `dj1, dj2` |
| `dj2` | `double` | [in] Юлианская дата по шкале UT1 (см. примечание в исходнике); 2-й параметр группы `dj1, dj2` |

**Тип результата LMX:** `double`.

```c
double eraGmst82 ( double dj1 , double dj2 )
```

**Нативный результат:** `double`.

**Форма вызова [`eraGmst82`](../astro.lm2#L204):**

```lm2
astro\erfa\eraGmst82(input_dj1 input_dj2)
```

**Реализация C:** [gmst82.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgmst82.c&lang=ru#line-4)

Источник: [erfa.h:313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-313) · [Адаптер LMX: astro.lm2:179](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-179) · [gmst82.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgmst82.c&lang=ru#line-13)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_20d4792532a4304b"></a>
## `eraGst00a`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `uta` | `double` | [in] Первая часть юлианской даты по шкале UT1; полная дата равна `uta + utb`. (см. примечания 1,2 в исходнике) |
| `utb` | `double` | [in] Вторая часть юлианской даты по шкале UT1; полная дата равна `uta + utb`. (см. примечания 1,2 в исходнике) |
| `tta` | `double` | [in] Первая часть юлианской даты по шкале TT; полная дата равна `tta + ttb`. (см. примечания 1,2 в исходнике) |
| `ttb` | `double` | [in] Вторая часть юлианской даты по шкале TT; полная дата равна `tta + ttb`. (см. примечания 1,2 в исходнике) |

**Тип результата LMX:** `double`.

```c
double eraGst00a ( double uta , double utb , double tta , double ttb )
```

**Нативный результат:** `double`.

**Форма вызова [`eraGst00a`](../astro.lm2#L340):**

```lm2
astro\erfa\eraGst00a(input_uta input_utb input_tta input_ttb)
```

**Реализация C:** [gst00a.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgst00a.c&lang=ru#line-3)

Источник: [erfa.h:314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-314) · [Адаптер LMX: astro.lm2:313](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-313) · [gst00a.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgst00a.c&lang=ru#line-14) · [gst00a.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgst00a.c&lang=ru#line-13)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_36a43bea025a80f9"></a>
## `eraGst00b`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `uta` | `double` | [in] Первая часть юлианской даты по шкале UT1; полная дата равна `uta + utb`. (см. примечания 1,2 в исходнике) |
| `utb` | `double` | [in] Вторая часть юлианской даты по шкале UT1; полная дата равна `uta + utb`. (см. примечания 1,2 в исходнике) |

**Тип результата LMX:** `double`.

```c
double eraGst00b ( double uta , double utb )
```

**Нативный результат:** `double`.

**Форма вызова [`eraGst00b`](../astro.lm2#L303):**

```lm2
astro\erfa\eraGst00b(input_uta input_utb)
```

**Реализация C:** [gst00b.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgst00b.c&lang=ru#line-3)

Источник: [erfa.h:315](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-315) · [Адаптер LMX: astro.lm2:296](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-296) · [gst00b.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgst00b.c&lang=ru#line-13)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_a8489185266070a3"></a>
## `eraGst06`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `uta` | `double` | [in] Первая часть юлианской даты по шкале UT1; полная дата равна `uta + utb`. (см. примечания 1,2 в исходнике) |
| `utb` | `double` | [in] Вторая часть юлианской даты по шкале UT1; полная дата равна `uta + utb`. (см. примечания 1,2 в исходнике) |
| `tta` | `double` | [in] Первая часть юлианской даты по шкале TT; полная дата равна `tta + ttb`. (см. примечания 1,2 в исходнике) |
| `ttb` | `double` | [in] Вторая часть юлианской даты по шкале TT; полная дата равна `tta + ttb`. (см. примечания 1,2 в исходнике) |
| `rnpb` | `@[][3]double` | [in] Матрица нутации × прецессии × смещения системы отсчёта |

**Тип результата LMX:** `double`.

```c
double eraGst06 ( double uta , double utb , double tta , double ttb , double rnpb [ 3 ] [ 3 ] )
```

**Нативный результат:** `double`.

**Форма вызова [`eraGst06`](../astro.lm2#L1786):**

```lm2
astro\erfa\eraGst06(input_uta input_utb input_tta input_ttb input_rnpb)
```

**Реализация C:** [gst06.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgst06.c&lang=ru#line-3)

Источник: [erfa.h:316](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-316) · [Адаптер LMX: astro.lm2:1773](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1773) · [gst06.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgst06.c&lang=ru#line-15) · [gst06.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgst06.c&lang=ru#line-14) · [gst06.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgst06.c&lang=ru#line-13)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_7ff690c64216005a"></a>
## `eraGst06a`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `uta` | `double` | [in] Первая часть юлианской даты по шкале UT1; полная дата равна `uta + utb`. (см. примечания 1,2 в исходнике) |
| `utb` | `double` | [in] Вторая часть юлианской даты по шкале UT1; полная дата равна `uta + utb`. (см. примечания 1,2 в исходнике) |
| `tta` | `double` | [in] Первая часть юлианской даты по шкале TT; полная дата равна `tta + ttb`. (см. примечания 1,2 в исходнике) |
| `ttb` | `double` | [in] Вторая часть юлианской даты по шкале TT; полная дата равна `tta + ttb`. (см. примечания 1,2 в исходнике) |

**Тип результата LMX:** `double`.

```c
double eraGst06a ( double uta , double utb , double tta , double ttb )
```

**Нативный результат:** `double`.

**Форма вызова [`eraGst06a`](../astro.lm2#L348):**

```lm2
astro\erfa\eraGst06a(input_uta input_utb input_tta input_ttb)
```

**Реализация C:** [gst06a.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgst06a.c&lang=ru#line-3)

Источник: [erfa.h:318](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-318) · [Адаптер LMX: astro.lm2:313](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-313) · [gst06a.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgst06a.c&lang=ru#line-14) · [gst06a.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgst06a.c&lang=ru#line-13)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_a1706a175bf5c7d5"></a>
## `eraGst94`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `uta` | `double` | [in] Первая часть юлианской даты по шкале UT1; полная дата равна `uta + utb`. (см. примечания 1,2 в исходнике) |
| `utb` | `double` | [in] Вторая часть юлианской даты по шкале UT1; полная дата равна `uta + utb`. (см. примечания 1,2 в исходнике) |

**Тип результата LMX:** `double`.

```c
double eraGst94 ( double uta , double utb )
```

**Нативный результат:** `double`.

**Форма вызова [`eraGst94`](../astro.lm2#L309):**

```lm2
astro\erfa\eraGst94(input_uta input_utb)
```

**Реализация C:** [gst94.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgst94.c&lang=ru#line-3)

Источник: [erfa.h:319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-319) · [Адаптер LMX: astro.lm2:296](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-296) · [gst94.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgst94.c&lang=ru#line-13)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_c42ee8ccb204c2c7"></a>
## `eraH2fk5`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rh` | `double` | [in] Прямое восхождение (радианы) |
| `dh` | `double` | [in] Склонение (радианы) |
| `drh` | `double` | [in] Собственное движение по прямому восхождению (dRA/dt, рад/юлианский год) |
| `ddh` | `double` | [in] Собственное движение по склонению (dDec/dt, рад/юлианский год) |
| `pxh` | `double` | [in] Параллакс (угловые секунды) |
| `rvh` | `double` | [in] Лучевая скорость (км/с, положительное значение означает удаление) |
| `r5` | `@double` | [out] Прямое восхождение (радианы) |
| `d5` | `@double` | [out] Склонение (радианы) |
| `dr5` | `@double` | [out] Собственное движение по прямому восхождению (dRA/dt, рад/юлианский год) |
| `dd5` | `@double` | [out] Собственное движение по склонению (dDec/dt, рад/юлианский год) |
| `px5` | `@double` | [out] Параллакс (угловые секунды) |
| `rv5` | `@double` | [out] Лучевая скорость (км/с, положительное значение означает удаление) |

```c
void eraH2fk5 ( double rh , double dh , double drh , double ddh , double pxh , double rvh , double * r5 , double * d5 , double * dr5 , double * dd5 , double * px5 , double * rv5 )
```

**Нативный результат:** `void`.

**Форма вызова [`eraH2fk5`](../astro.lm2#L2433):**

```lm2
astro\erfa\eraH2fk5(input_rh input_dh input_drh input_ddh input_pxh input_rvh input_r5 input_d5 input_dr5 input_dd5 input_px5 input_rv5)
```

**Реализация C:** [h2fk5.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fh2fk5.c&lang=ru#line-3)

Источник: [erfa.h:353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-353) · [Адаптер LMX: astro.lm2:2407](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2407) · [h2fk5.c:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fh2fk5.c&lang=ru#line-24) · [h2fk5.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fh2fk5.c&lang=ru#line-26) · [h2fk5.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fh2fk5.c&lang=ru#line-18) · [h2fk5.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fh2fk5.c&lang=ru#line-16) · [h2fk5.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fh2fk5.c&lang=ru#line-25) · [h2fk5.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fh2fk5.c&lang=ru#line-17) · [h2fk5.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fh2fk5.c&lang=ru#line-27) · [h2fk5.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fh2fk5.c&lang=ru#line-19) · [h2fk5.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fh2fk5.c&lang=ru#line-23) · [h2fk5.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fh2fk5.c&lang=ru#line-15) · [h2fk5.c:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fh2fk5.c&lang=ru#line-28) · [h2fk5.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fh2fk5.c&lang=ru#line-20)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_c1d9a23f88e92484"></a>
## `eraHd2ae`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ha` | `double` | [in] Часовой угол (местный; радианы) |
| `dec` | `double` | [in] Склонение (радианы) |
| `phi` | `double` | [in] Широта места наблюдения (радианы) |
| `az` | `@double` | [out] Азимут (радианы) |
| `el` | `@double` | [out] Высота над горизонтом (также называется углом возвышения; радианы) |

```c
void eraHd2ae ( double ha , double dec , double phi , double * az , double * el )
```

**Нативный результат:** `void`.

**Форма вызова [`eraHd2ae`](../astro.lm2#L2841):**

```lm2
astro\erfa\eraHd2ae(input_ha input_dec input_phi input_az input_el)
```

**Реализация C:** [hd2ae.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fhd2ae.c&lang=ru#line-4)

Источник: [erfa.h:426](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-426) · [Адаптер LMX: astro.lm2:2829](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2829) · [hd2ae.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fhd2ae.c&lang=ru#line-20) · [hd2ae.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fhd2ae.c&lang=ru#line-16) · [hd2ae.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fhd2ae.c&lang=ru#line-21) · [hd2ae.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fhd2ae.c&lang=ru#line-15) · [hd2ae.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fhd2ae.c&lang=ru#line-17)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_ce86a33a043a00e4"></a>
## `eraHd2pa`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ha` | `double` | [in] Часовой угол (радианы) |
| `dec` | `double` | [in] Склонение (радианы) |
| `phi` | `double` | [in] Широта места наблюдения (радианы) |

**Тип результата LMX:** `double`.

```c
double eraHd2pa ( double ha , double dec , double phi )
```

**Нативный результат:** `double`.

**Форма вызова [`eraHd2pa`](../astro.lm2#L217):**

```lm2
astro\erfa\eraHd2pa(input_ha input_dec input_phi)
```

**Реализация C:** [hd2pa.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fhd2pa.c&lang=ru#line-3)

Источник: [erfa.h:428](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-428) · [Адаптер LMX: astro.lm2:208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-208) · [hd2pa.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fhd2pa.c&lang=ru#line-13) · [hd2pa.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fhd2pa.c&lang=ru#line-12) · [hd2pa.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fhd2pa.c&lang=ru#line-14)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_d9cf81620e119b33"></a>
## `eraHfk5z`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rh` | `double` | [in] Прямое восхождение в системе Hipparcos (радианы) |
| `dh` | `double` | [in] Склонение в системе Hipparcos (радианы) |
| `date1` | `double` | [in] Дата по шкале TDB (см. примечание 1 в исходнике); 1-й параметр группы `date1, date2` |
| `date2` | `double` | [in] Дата по шкале TDB (см. примечание 1 в исходнике); 2-й параметр группы `date1, date2` |
| `r5` | `@double` | [out] Прямое восхождение (радианы) |
| `d5` | `@double` | [out] Склонение (радианы) |
| `dr5` | `@double` | [out] Собственное движение по прямому восхождению (рад/год, см. примечание 4 в исходнике) |
| `dd5` | `@double` | [out] Собственное движение по склонению (рад/год, см. примечание 4 в исходнике) |

```c
void eraHfk5z ( double rh , double dh , double date1 , double date2 , double * r5 , double * d5 , double * dr5 , double * dd5 )
```

**Нативный результат:** `void`.

**Форма вызова [`eraHfk5z`](../astro.lm2#L2747):**

```lm2
astro\erfa\eraHfk5z(input_rh input_dh input_date1 input_date2 input_r5 input_d5 input_dr5 input_dd5)
```

**Реализация C:** [hfk5z.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fhfk5z.c&lang=ru#line-4)

Источник: [erfa.h:357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-357) · [Адаптер LMX: astro.lm2:2729](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2729) · [hfk5z.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fhfk5z.c&lang=ru#line-21) · [hfk5z.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fhfk5z.c&lang=ru#line-17) · [hfk5z.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fhfk5z.c&lang=ru#line-23) · [hfk5z.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fhfk5z.c&lang=ru#line-16) · [hfk5z.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fhfk5z.c&lang=ru#line-22) · [hfk5z.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fhfk5z.c&lang=ru#line-20) · [hfk5z.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fhfk5z.c&lang=ru#line-15)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_d0f1c8dab6ba3b1b"></a>
## `eraIcrs2g`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dr` | `double` | [in] Прямое восхождение в ICRS (радианы) |
| `dd` | `double` | [in] Склонение в ICRS (радианы) |
| `dl` | `@double` | [out] Галактическая долгота (радианы) |
| `db` | `@double` | [out] Галактическая широта (радианы) |

```c
void eraIcrs2g ( double dr , double dd , double * dl , double * db )
```

**Нативный результат:** `void`.

**Форма вызова [`eraIcrs2g`](../astro.lm2#L3128):**

```lm2
astro\erfa\eraIcrs2g(input_dr input_dd input_dl input_db)
```

**Реализация C:** [icrs2g.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ficrs2g.c&lang=ru#line-3)

Источник: [erfa.h:377](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-377) · [Адаптер LMX: astro.lm2:3118](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3118) · [icrs2g.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ficrs2g.c&lang=ru#line-17) · [icrs2g.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ficrs2g.c&lang=ru#line-13) · [icrs2g.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ficrs2g.c&lang=ru#line-16) · [icrs2g.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ficrs2g.c&lang=ru#line-12)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_7448f064615586d6"></a>
## `eraIr`

VectorMatrix/Initialization

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@[][3]double` | [out] Матрица поворота |

```c
void eraIr ( double r [ 3 ] [ 3 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`eraIr`](../astro.lm2#L436):**

```lm2
astro\erfa\eraIr(input_r)
```

**Реализация C:** [ir.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fir.c&lang=ru#line-3)

Источник: [erfa.h:464](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-464) · [Адаптер LMX: astro.lm2:431](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-431) · [erfa.h:465](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-465) · [Адаптер LMX: astro.lm2:431](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-431) · [ir.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fir.c&lang=ru#line-12)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_306e36455a585a81"></a>
## `eraJd2cal`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dj1` | `double` | [in] Юлианская дата (см. примечания 1, 2 в исходнике); 1-й параметр группы `dj1, dj2` |
| `dj2` | `double` | [in] Юлианская дата (см. примечания 1, 2 в исходнике); 2-й параметр группы `dj1, dj2` |
| `iy` | `@int` | [out] Год |
| `im` | `@int` | [out] Месяц |
| `id` | `@int` | [out] День |
| `fd` | `@double` | [out] Дробная часть суток |

**Тип результата LMX:** `int`.

```c
int eraJd2cal ( double dj1 , double dj2 , int * iy , int * im , int * id , double * fd )
```

**Нативный результат:** `int`.

**Форма вызова [`eraJd2cal`](../astro.lm2#L3553):**

```lm2
astro\erfa\eraJd2cal(input_dj1 input_dj2 input_iy input_im input_id input_fd)
```

**Реализация C:** [jd2cal.c:5](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fjd2cal.c&lang=ru#line-5)

Источник: [erfa.h:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-56) · [Адаптер LMX: astro.lm2:3538](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3538) · [jd2cal.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fjd2cal.c&lang=ru#line-15) · [jd2cal.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fjd2cal.c&lang=ru#line-21) · [jd2cal.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fjd2cal.c&lang=ru#line-20) · [jd2cal.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fjd2cal.c&lang=ru#line-19) · [jd2cal.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fjd2cal.c&lang=ru#line-18)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_9ddad21dc7040360"></a>
## `eraJdcalf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ndp` | `int` | [in] Число десятичных знаков дробной части суток |
| `dj1` | `double` | [in] Две части юлианской даты: dj1 + dj2 (см. примечание 1 в исходнике); 1-й параметр группы `dj1, dj2` |
| `dj2` | `double` | [in] Две части юлианской даты: dj1 + dj2 (см. примечание 1 в исходнике); 2-й параметр группы `dj1, dj2` |
| `iymdf` | `@[]int` | [out] Год, месяц, день и дробная часть суток по григорианскому календарю |

**Тип результата LMX:** `int`.

```c
int eraJdcalf ( int ndp , double dj1 , double dj2 , int iymdf [ 4 ] )
```

**Нативный результат:** `int`.

**Форма вызова [`eraJdcalf`](../astro.lm2#L3641):**

```lm2
astro\erfa\eraJdcalf(input_ndp input_dj1 input_dj2 input_iymdf)
```

**Реализация C:** [jdcalf.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fjdcalf.c&lang=ru#line-4)

Источник: [erfa.h:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-58) · [Адаптер LMX: astro.lm2:3630](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3630) · [jdcalf.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fjdcalf.c&lang=ru#line-15) · [jdcalf.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fjdcalf.c&lang=ru#line-18) · [jdcalf.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fjdcalf.c&lang=ru#line-14)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_e5e07e6896ff9648"></a>
## `eraLd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `bm` | `double` | [in] Масса тела, вызывающего гравитационное отклонение (массы Солнца) |
| `p` | `@[]double` | [in] Направление от наблюдателя к источнику (единичный вектор) |
| `q` | `@[]double` | [in] Направление от тела к источнику (единичный вектор) |
| `e` | `@[]double` | [in] Направление от тела к наблюдателю (единичный вектор) |
| `em` | `double` | [in] Расстояние от тела до наблюдателя (а.е.) |
| `dlim` | `double` | [in] Ограничитель гравитационного отклонения света (см. примечание 4 в исходнике) |
| `p1` | `@[]double` | [out] Направление от наблюдателя на источник с учётом отклонения света (единичный вектор) |

```c
void eraLd ( double bm , double p [ 3 ] , double q [ 3 ] , double e [ 3 ] , double em , double dlim , double p1 [ 3 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`eraLd`](../astro.lm2#L1266):**

```lm2
astro\erfa\eraLd(input_bm input_p input_q input_e input_em input_dlim input_p1)
```

**Реализация C:** [ld.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fld.c&lang=ru#line-4)

Источник: [erfa.h:154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-154) · [Адаптер LMX: astro.lm2:1250](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1250) · [ld.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fld.c&lang=ru#line-15) · [ld.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fld.c&lang=ru#line-20) · [ld.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fld.c&lang=ru#line-18) · [ld.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fld.c&lang=ru#line-19) · [ld.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fld.c&lang=ru#line-16) · [ld.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fld.c&lang=ru#line-23) · [ld.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fld.c&lang=ru#line-17)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_60fe4944af12c910"></a>
## `eraLdn`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Количество тел (см. примечание 1 в исходнике) |
| `b` | `@[]eraLDBODY` | [in] Данные для каждого из n тел (см. примечания 1,2 в исходнике) |
| `ob` | `@[]double` | [in] Барицентрическое положение наблюдателя (а.е.) |
| `sc` | `@[]double` | [in] Координатное направление от наблюдателя к звезде (единичный вектор) |
| `sn` | `@[]double` | [out] Направление от наблюдателя на звезду с учётом отклонения света (единичный вектор) |

```c
void eraLdn ( int n , eraLDBODY b [ ] , double ob [ 3 ] , double sc [ 3 ] , double sn [ 3 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`eraLdn`](../astro.lm2#L3702):**

```lm2
astro\erfa\eraLdn(input_n input_b input_ob input_sc input_sn)
```

**Реализация C:** [ldn.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fldn.c&lang=ru#line-4)

Источник: [erfa.h:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-156) · [Адаптер LMX: astro.lm2:3690](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3690) · [ldn.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fldn.c&lang=ru#line-16) · [ldn.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fldn.c&lang=ru#line-15) · [ldn.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fldn.c&lang=ru#line-20) · [ldn.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fldn.c&lang=ru#line-21) · [ldn.c:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fldn.c&lang=ru#line-24)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_10be2e4f54b9597d"></a>
## `eraLdsun`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@[]double` | [in] Направление от наблюдателя к звезде (единичный вектор) |
| `e` | `@[]double` | [in] Направление от Солнца к наблюдателю (единичный вектор) |
| `em` | `double` | [in] Расстояние от Солнца до наблюдателя (а.е.) |
| `p1` | `@[]double` | [out] Направление от наблюдателя на звезду с учётом отклонения света (единичный вектор) |

```c
void eraLdsun ( double p [ 3 ] , double e [ 3 ] , double em , double p1 [ 3 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`eraLdsun`](../astro.lm2#L1038):**

```lm2
astro\erfa\eraLdsun(input_p input_e input_em input_p1)
```

**Реализация C:** [ldsun.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fldsun.c&lang=ru#line-3)

Источник: [erfa.h:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-158) · [Адаптер LMX: astro.lm2:1028](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1028) · [ldsun.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fldsun.c&lang=ru#line-13) · [ldsun.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fldsun.c&lang=ru#line-14) · [ldsun.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fldsun.c&lang=ru#line-12) · [ldsun.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fldsun.c&lang=ru#line-17)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_07ff2b10d45d65c3"></a>
## `eraLteceq`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `epj` | `double` | [in] Юлианская эпоха (TT) |
| `dl` | `double` | [in] Эклиптическая долгота (радианы) |
| `db` | `double` | [in] Эклиптическая широта (радианы) |
| `dr` | `@double` | [out] Прямое восхождение в ICRS (радианы) |
| `dd` | `@double` | [out] Склонение в ICRS (радианы) |

```c
void eraLteceq ( double epj , double dl , double db , double * dr , double * dd )
```

**Нативный результат:** `void`.

**Форма вызова [`eraLteceq`](../astro.lm2#L2809):**

```lm2
astro\erfa\eraLteceq(input_epj input_dl input_db input_dr input_dd)
```

**Реализация C:** [lteceq.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Flteceq.c&lang=ru#line-3)

Источник: [erfa.h:371](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-371) · [Адаптер LMX: astro.lm2:2797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2797) · [lteceq.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Flteceq.c&lang=ru#line-14) · [lteceq.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Flteceq.c&lang=ru#line-17) · [lteceq.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Flteceq.c&lang=ru#line-13)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_b0646f3beb0ed6da"></a>
## `eraLtecm`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `epj` | `double` | [in] Юлианская эпоха (TT) |
| `rm` | `@[][3]double` | [out] Матрица поворота из ICRS в эклиптическую систему координат |

```c
void eraLtecm ( double epj , double rm [ 3 ] [ 3 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`eraLtecm`](../astro.lm2#L1160):**

```lm2
astro\erfa\eraLtecm(input_epj input_rm)
```

**Реализация C:** [ltecm.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fltecm.c&lang=ru#line-4)

Источник: [erfa.h:372](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-372) · [Адаптер LMX: astro.lm2:1154](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1154) · [ltecm.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fltecm.c&lang=ru#line-13) · [ltecm.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fltecm.c&lang=ru#line-16)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_bc07d0569f2bfc6b"></a>
## `eraLteqec`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `epj` | `double` | [in] Юлианская эпоха (TT) |
| `dr` | `double` | [in] Прямое восхождение в ICRS (радианы) |
| `dd` | `double` | [in] Склонение в ICRS (радианы) |
| `dl` | `@double` | [out] Эклиптическая долгота (радианы) |
| `db` | `@double` | [out] Эклиптическая широта (радианы) |

```c
void eraLteqec ( double epj , double dr , double dd , double * dl , double * db )
```

**Нативный результат:** `void`.

**Форма вызова [`eraLteqec`](../astro.lm2#L2825):**

```lm2
astro\erfa\eraLteqec(input_epj input_dr input_dd input_dl input_db)
```

**Реализация C:** [lteqec.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Flteqec.c&lang=ru#line-3)

Источник: [erfa.h:373](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-373) · [Адаптер LMX: astro.lm2:2813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2813) · [lteqec.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Flteqec.c&lang=ru#line-17) · [lteqec.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Flteqec.c&lang=ru#line-14) · [lteqec.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Flteqec.c&lang=ru#line-13)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_b7f2f61b98cebd22"></a>
## `eraLtp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `epj` | `double` | [in] Юлианская эпоха (TT) |
| `rp` | `@[][3]double` | [out] Матрица прецессии от J2000.0 к указанной дате |

```c
void eraLtp ( double epj , double rp [ 3 ] [ 3 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`eraLtp`](../astro.lm2#L1170):**

```lm2
astro\erfa\eraLtp(input_epj input_rp)
```

**Реализация C:** [ltp.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fltp.c&lang=ru#line-3)

Источник: [erfa.h:231](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-231) · [Адаптер LMX: astro.lm2:1164](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1164) · [ltp.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fltp.c&lang=ru#line-12) · [ltp.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fltp.c&lang=ru#line-15)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_8e021044852681f3"></a>
## `eraLtpb`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `epj` | `double` | [in] Юлианская эпоха (TT) |
| `rpb` | `@[][3]double` | [out] Матрица прецессии и смещения системы отсчёта от J2000.0 к указанной дате |

```c
void eraLtpb ( double epj , double rpb [ 3 ] [ 3 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`eraLtpb`](../astro.lm2#L1180):**

```lm2
astro\erfa\eraLtpb(input_epj input_rpb)
```

**Реализация C:** [ltpb.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fltpb.c&lang=ru#line-4)

Источник: [erfa.h:232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-232) · [Адаптер LMX: astro.lm2:1174](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1174) · [ltpb.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fltpb.c&lang=ru#line-13) · [ltpb.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fltpb.c&lang=ru#line-16)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_d686904272bfb00e"></a>
## `eraLtpecl`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `epj` | `double` | [in] Юлианская эпоха (TT) |
| `vec` | `@[]double` | [out] Единичный вектор полюса эклиптики |

```c
void eraLtpecl ( double epj , double vec [ 3 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`eraLtpecl`](../astro.lm2#L1222):**

```lm2
astro\erfa\eraLtpecl(input_epj input_vec)
```

**Реализация C:** [ltpecl.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fltpecl.c&lang=ru#line-4)

Источник: [erfa.h:233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-233) · [Адаптер LMX: astro.lm2:1216](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1216) · [ltpecl.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fltpecl.c&lang=ru#line-13) · [ltpecl.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fltpecl.c&lang=ru#line-16)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_c98496e6d1d2fc6d"></a>
## `eraLtpequ`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `epj` | `double` | [in] Юлианская эпоха (TT) |
| `veq` | `@[]double` | [out] Единичный вектор полюса экватора |

```c
void eraLtpequ ( double epj , double veq [ 3 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`eraLtpequ`](../astro.lm2#L1232):**

```lm2
astro\erfa\eraLtpequ(input_epj input_veq)
```

**Реализация C:** [ltpequ.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fltpequ.c&lang=ru#line-4)

Источник: [erfa.h:234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-234) · [Адаптер LMX: astro.lm2:1226](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1226) · [ltpequ.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fltpequ.c&lang=ru#line-13) · [ltpequ.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fltpequ.c&lang=ru#line-16)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_efc8851b3578c9d6"></a>
## `eraMoon98`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `date1` | `double` | [in] Часть A даты по шкале TT (см. примечания 1,4 в исходнике) |
| `date2` | `double` | [in] Часть B даты по шкале TT (см. примечания 1,4 в исходнике) |
| `pv` | `@[][3]double` | [out] Положение и скорость Луны в GCRS (а.е., а.е./сут, см. примечание 5 в исходнике) |

```c
void eraMoon98 ( double date1 , double date2 , double pv [ 2 ] [ 3 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`eraMoon98`](../astro.lm2#L1279):**

```lm2
astro\erfa\eraMoon98(input_date1 input_date2 input_pv)
```

**Реализация C:** [moon98.c:5](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fmoon98.c&lang=ru#line-5)

Источник: [erfa.h:175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-175) · [Адаптер LMX: astro.lm2:1271](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1271) · [moon98.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fmoon98.c&lang=ru#line-16) · [moon98.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fmoon98.c&lang=ru#line-17) · [moon98.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fmoon98.c&lang=ru#line-20)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_04dbe3231e82a72c"></a>
## `eraNum00a`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `date1` | `double` | [in] Первая часть юлианской даты по шкале TT; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |
| `date2` | `double` | [in] Вторая часть юлианской даты по шкале TT; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |
| `rmatn` | `@[][3]double` | [out] Матрица нутации |

```c
void eraNum00a ( double date1 , double date2 , double rmatn [ 3 ] [ 3 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`eraNum00a`](../astro.lm2#L1514):**

```lm2
astro\erfa\eraNum00a(input_date1 input_date2 input_rmatn)
```

**Реализация C:** [num00a.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnum00a.c&lang=ru#line-3)

Источник: [erfa.h:235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-235) · [Адаптер LMX: astro.lm2:1506](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1506) · [num00a.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnum00a.c&lang=ru#line-12) · [num00a.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnum00a.c&lang=ru#line-15)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_46e1a617821dc77c"></a>
## `eraNum00b`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `date1` | `double` | [in] Первая часть юлианской даты по шкале TT; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |
| `date2` | `double` | [in] Вторая часть юлианской даты по шкале TT; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |
| `rmatn` | `@[][3]double` | [out] Матрица нутации |

```c
void eraNum00b ( double date1 , double date2 , double rmatn [ 3 ] [ 3 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`eraNum00b`](../astro.lm2#L1521):**

```lm2
astro\erfa\eraNum00b(input_date1 input_date2 input_rmatn)
```

**Реализация C:** [num00b.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnum00b.c&lang=ru#line-3)

Источник: [erfa.h:236](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-236) · [Адаптер LMX: astro.lm2:1506](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1506) · [num00b.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnum00b.c&lang=ru#line-12) · [num00b.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnum00b.c&lang=ru#line-15)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_7fb9df4aa33a644a"></a>
## `eraNum06a`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `date1` | `double` | [in] Первая часть юлианской даты по шкале TT; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |
| `date2` | `double` | [in] Вторая часть юлианской даты по шкале TT; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |
| `rmatn` | `@[][3]double` | [out] Матрица нутации |

```c
void eraNum06a ( double date1 , double date2 , double rmatn [ 3 ] [ 3 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`eraNum06a`](../astro.lm2#L1528):**

```lm2
astro\erfa\eraNum06a(input_date1 input_date2 input_rmatn)
```

**Реализация C:** [num06a.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnum06a.c&lang=ru#line-3)

Источник: [erfa.h:237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-237) · [Адаптер LMX: astro.lm2:1506](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1506) · [num06a.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnum06a.c&lang=ru#line-12) · [num06a.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnum06a.c&lang=ru#line-15)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_f7e99c4c45207030"></a>
## `eraNumat`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `epsa` | `double` | [in] Средний наклон эклиптики на указанную дату (см. примечание 1 в исходнике) |
| `dpsi` | `double` | [in] Компоненты нутации (см. примечание 2 в исходнике); 1-й параметр группы `dpsi, deps` |
| `deps` | `double` | [in] Компоненты нутации (см. примечание 2 в исходнике); 2-й параметр группы `dpsi, deps` |
| `rmatn` | `@[][3]double` | [out] Матрица нутации (см. примечание 3 в исходнике) |

```c
void eraNumat ( double epsa , double dpsi , double deps , double rmatn [ 3 ] [ 3 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`eraNumat`](../astro.lm2#L1693):**

```lm2
astro\erfa\eraNumat(input_epsa input_dpsi input_deps input_rmatn)
```

**Реализация C:** [numat.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnumat.c&lang=ru#line-3)

Источник: [erfa.h:238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-238) · [Адаптер LMX: astro.lm2:1683](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1683) · [numat.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnumat.c&lang=ru#line-13) · [numat.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnumat.c&lang=ru#line-12) · [numat.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnumat.c&lang=ru#line-16)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_65927e5a5251823d"></a>
## `eraNut00a`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `date1` | `double` | [in] Первая часть юлианской даты по шкале TT; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |
| `date2` | `double` | [in] Вторая часть юлианской даты по шкале TT; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |
| `dpsi` | `@double` | [out] Суммарная лунно-солнечная и планетная нутация (см. примечание 2 в исходнике); 1-й параметр группы `dpsi, deps` |
| `deps` | `@double` | [out] Суммарная лунно-солнечная и планетная нутация (см. примечание 2 в исходнике); 2-й параметр группы `dpsi, deps` |

```c
void eraNut00a ( double date1 , double date2 , double * dpsi , double * deps )
```

**Нативный результат:** `void`.

**Форма вызова [`eraNut00a`](../astro.lm2#L3047):**

```lm2
astro\erfa\eraNut00a(input_date1 input_date2 input_dpsi input_deps)
```

**Реализация C:** [nut00a.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnut00a.c&lang=ru#line-4)

Источник: [erfa.h:239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-239) · [Адаптер LMX: astro.lm2:3037](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3037) · [nut00a.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnut00a.c&lang=ru#line-14) · [nut00a.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnut00a.c&lang=ru#line-17)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_44ac6eb22c3f483c"></a>
## `eraNut00b`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `date1` | `double` | [in] Первая часть юлианской даты по шкале TT; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |
| `date2` | `double` | [in] Вторая часть юлианской даты по шкале TT; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |
| `dpsi` | `@double` | [out] Суммарная лунно-солнечная и планетная нутация (см. примечание 2 в исходнике); 1-й параметр группы `dpsi, deps` |
| `deps` | `@double` | [out] Суммарная лунно-солнечная и планетная нутация (см. примечание 2 в исходнике); 2-й параметр группы `dpsi, deps` |

```c
void eraNut00b ( double date1 , double date2 , double * dpsi , double * deps )
```

**Нативный результат:** `void`.

**Форма вызова [`eraNut00b`](../astro.lm2#L3055):**

```lm2
astro\erfa\eraNut00b(input_date1 input_date2 input_dpsi input_deps)
```

**Реализация C:** [nut00b.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnut00b.c&lang=ru#line-4)

Источник: [erfa.h:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-240) · [Адаптер LMX: astro.lm2:3037](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3037) · [nut00b.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnut00b.c&lang=ru#line-13) · [nut00b.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnut00b.c&lang=ru#line-16)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_993933c37341d545"></a>
## `eraNut06a`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `date1` | `double` | [in] Первая часть юлианской даты по шкале TT; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |
| `date2` | `double` | [in] Вторая часть юлианской даты по шкале TT; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |
| `dpsi` | `@double` | [out] Суммарная лунно-солнечная и планетная нутация (см. примечание 2 в исходнике); 1-й параметр группы `dpsi, deps` |
| `deps` | `@double` | [out] Суммарная лунно-солнечная и планетная нутация (см. примечание 2 в исходнике); 2-й параметр группы `dpsi, deps` |

```c
void eraNut06a ( double date1 , double date2 , double * dpsi , double * deps )
```

**Нативный результат:** `void`.

**Форма вызова [`eraNut06a`](../astro.lm2#L3063):**

```lm2
astro\erfa\eraNut06a(input_date1 input_date2 input_dpsi input_deps)
```

**Реализация C:** [nut06a.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnut06a.c&lang=ru#line-4)

Источник: [erfa.h:241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-241) · [Адаптер LMX: astro.lm2:3037](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3037) · [nut06a.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnut06a.c&lang=ru#line-14) · [nut06a.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnut06a.c&lang=ru#line-17)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_2c18d5b542494ebb"></a>
## `eraNut80`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `date1` | `double` | [in] Первая часть юлианской даты по шкале TT; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |
| `date2` | `double` | [in] Вторая часть юлианской даты по шкале TT; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |
| `dpsi` | `@double` | [out] Нутация по долготе (радианы) |
| `deps` | `@double` | [out] Нутация по наклону эклиптики (радианы) |

```c
void eraNut80 ( double date1 , double date2 , double * dpsi , double * deps )
```

**Нативный результат:** `void`.

**Форма вызова [`eraNut80`](../astro.lm2#L3071):**

```lm2
astro\erfa\eraNut80(input_date1 input_date2 input_dpsi input_deps)
```

**Реализация C:** [nut80.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnut80.c&lang=ru#line-4)

Источник: [erfa.h:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-242) · [Адаптер LMX: astro.lm2:3037](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3037) · [nut80.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnut80.c&lang=ru#line-13) · [nut80.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnut80.c&lang=ru#line-17) · [nut80.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnut80.c&lang=ru#line-16)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_bcd9d64dcb182e0b"></a>
## `eraNutm80`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `date1` | `double` | [in] Дата по шкале TDB (см. примечание 1 в исходнике); 1-й параметр группы `date1, date2` |
| `date2` | `double` | [in] Дата по шкале TDB (см. примечание 1 в исходнике); 2-й параметр группы `date1, date2` |
| `rmatn` | `@[][3]double` | [out] Матрица нутации |

```c
void eraNutm80 ( double date1 , double date2 , double rmatn [ 3 ] [ 3 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`eraNutm80`](../astro.lm2#L1535):**

```lm2
astro\erfa\eraNutm80(input_date1 input_date2 input_rmatn)
```

**Реализация C:** [nutm80.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnutm80.c&lang=ru#line-3)

Источник: [erfa.h:243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-243) · [Адаптер LMX: astro.lm2:1506](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1506) · [nutm80.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnutm80.c&lang=ru#line-12) · [nutm80.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnutm80.c&lang=ru#line-15)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_cf96cef6d16df9e8"></a>
## `eraObl06`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `date1` | `double` | [in] Первая часть юлианской даты по шкале TT; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |
| `date2` | `double` | [in] Вторая часть юлианской даты по шкале TT; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |

**Тип результата LMX:** `double`.

```c
double eraObl06 ( double date1 , double date2 )
```

**Нативный результат:** `double`.

**Форма вызова [`eraObl06`](../astro.lm2#L87):**

```lm2
astro\erfa\eraObl06(input_date1 input_date2)
```

**Реализация C:** [obl06.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fobl06.c&lang=ru#line-4)

Источник: [erfa.h:244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-244) · [Адаптер LMX: astro.lm2:44](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-44) · [obl06.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fobl06.c&lang=ru#line-13)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_d5faa0c84fc2ba63"></a>
## `eraObl80`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `date1` | `double` | [in] Первая часть юлианской даты по шкале TT; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |
| `date2` | `double` | [in] Вторая часть юлианской даты по шкале TT; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |

**Тип результата LMX:** `double`.

```c
double eraObl80 ( double date1 , double date2 )
```

**Нативный результат:** `double`.

**Форма вызова [`eraObl80`](../astro.lm2#L93):**

```lm2
astro\erfa\eraObl80(input_date1 input_date2)
```

**Реализация C:** [obl80.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fobl80.c&lang=ru#line-4)

Источник: [erfa.h:245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-245) · [Адаптер LMX: astro.lm2:44](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-44) · [obl80.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fobl80.c&lang=ru#line-13)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_e73dd73718b7d56b"></a>
## `eraP06e`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `date1` | `double` | [in] Первая часть юлианской даты по шкале TT; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |
| `date2` | `double` | [in] Вторая часть юлианской даты по шкале TT; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |
| `eps0` | `@double` | [out] Параметр прецессии epsilon_0 |
| `psia` | `@double` | [out] Параметр прецессии psi_A |
| `oma` | `@double` | [out] Параметр прецессии omega_A |
| `bpa` | `@double` | [out] Параметр прецессии P_A |
| `bqa` | `@double` | [out] Параметр прецессии Q_A |
| `pia` | `@double` | [out] Параметр прецессии pi_A |
| `bpia` | `@double` | [out] Параметр прецессии Pi_A |
| `epsa` | `@double` | [out] Наклон эклиптики epsilon_A |
| `chia` | `@double` | [out] Параметр прецессии chi_A |
| `za` | `@double` | [out] Параметр прецессии z_A |
| `zetaa` | `@double` | [out] Параметр прецессии zeta_A |
| `thetaa` | `@double` | [out] Параметр прецессии theta_A |
| `pa` | `@double` | [out] Параметр прецессии p_A |
| `gam` | `@double` | [out] Угол Фукусимы—Уильямса gamma_J2000 |
| `phi` | `@double` | [out] Угол Фукусимы—Уильямса phi_J2000 |
| `psi` | `@double` | [out] Угол Фукусимы—Уильямса psi_J2000 |

```c
void eraP06e ( double date1 , double date2 , double * eps0 , double * psia , double * oma , double * bpa , double * bqa , double * pia , double * bpia , double * epsa , double * chia , double * za , double * zetaa , double * thetaa , double * pa , double * gam , double * phi , double * psi )
```

**Нативный результат:** `void`.

**Форма вызова [`eraP06e`](../astro.lm2#L3416):**

```lm2
astro\erfa\eraP06e(input_date1 input_date2 input_eps0 input_psia input_oma input_bpa input_bqa input_pia input_bpia input_epsa input_chia input_za input_zetaa input_thetaa input_pa input_gam input_phi input_psi)
```

**Реализация C:** [p06e.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fp06e.c&lang=ru#line-4)

Источник: [erfa.h:246](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-246) · [Адаптер LMX: astro.lm2:3378](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3378) · [p06e.c:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fp06e.c&lang=ru#line-24) · [p06e.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fp06e.c&lang=ru#line-27) · [p06e.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fp06e.c&lang=ru#line-25) · [p06e.c:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fp06e.c&lang=ru#line-29) · [p06e.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fp06e.c&lang=ru#line-18) · [p06e.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fp06e.c&lang=ru#line-21) · [p06e.c:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fp06e.c&lang=ru#line-28) · [p06e.c:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fp06e.c&lang=ru#line-34) · [p06e.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fp06e.c&lang=ru#line-23) · [p06e.c:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fp06e.c&lang=ru#line-33) · [p06e.c:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fp06e.c&lang=ru#line-35) · [p06e.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fp06e.c&lang=ru#line-26) · [p06e.c:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fp06e.c&lang=ru#line-36) · [p06e.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fp06e.c&lang=ru#line-22) · [p06e.c:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fp06e.c&lang=ru#line-32) · [p06e.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fp06e.c&lang=ru#line-30) · [p06e.c:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fp06e.c&lang=ru#line-31)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_03f0bbbee1018129"></a>
## `eraP2pv`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@[]double` | [in] Вектор положения |
| `pv` | `@[][3]double` | [out] Вектор положения и скорости |

```c
void eraP2pv ( double p [ 3 ] , double pv [ 2 ] [ 3 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`eraP2pv`](../astro.lm2#L994):**

```lm2
astro\erfa\eraP2pv(input_p input_pv)
```

**Реализация C:** [p2pv.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fp2pv.c&lang=ru#line-3)

Источник: [erfa.h:461](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-461) · [Адаптер LMX: astro.lm2:988](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-988) · [p2pv.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fp2pv.c&lang=ru#line-12) · [p2pv.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fp2pv.c&lang=ru#line-15)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_fddd09db243795cd"></a>
## `eraP2s`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@[]double` | [in] Вектор положения |
| `theta` | `@double` | [out] Угол долготы (радианы) |
| `phi` | `@double` | [out] Угол широты (радианы) |
| `r` | `@double` | [out] Радиальное расстояние |

```c
void eraP2s ( double p [ 3 ] , double * theta , double * phi , double * r )
```

**Нативный результат:** `void`.

**Форма вызова [`eraP2s`](../astro.lm2#L1111):**

```lm2
astro\erfa\eraP2s(input_p input_theta input_phi input_r)
```

**Реализация C:** [p2s.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fp2s.c&lang=ru#line-3)

Источник: [erfa.h:492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-492) · [Адаптер LMX: astro.lm2:1101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1101) · [p2s.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fp2s.c&lang=ru#line-12) · [p2s.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fp2s.c&lang=ru#line-16) · [p2s.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fp2s.c&lang=ru#line-17) · [p2s.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fp2s.c&lang=ru#line-15)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_a0caf67b36370b1e"></a>
## `eraPap`

VectorMatrix/SeparationAndAngle

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@[]double` | [in] Направление на опорную точку |
| `b` | `@[]double` | [in] Направление на точку, позиционный угол которой нужно определить |

**Тип результата LMX:** `double`.

```c
double eraPap ( double a [ 3 ] , double b [ 3 ] )
```

**Нативный результат:** `double`.

**Форма вызова [`eraPap`](../astro.lm2#L500):**

```lm2
astro\erfa\eraPap(input_a input_b)
```

**Реализация C:** [pap.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpap.c&lang=ru#line-3)

Источник: [erfa.h:484](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-484) · [Адаптер LMX: astro.lm2:492](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-492) · [erfa.h:485](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-485) · [Адаптер LMX: astro.lm2:492](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-492) · [pap.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpap.c&lang=ru#line-12) · [pap.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpap.c&lang=ru#line-13)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_55eb6951dec08043"></a>
## `eraPas`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `al` | `double` | [in] Долгота точки A в радианах (например, прямое восхождение) |
| `ap` | `double` | [in] Широта точки A в радианах (например, склонение) |
| `bl` | `double` | [in] Долгота точки B |
| `bp` | `double` | [in] Широта точки B |

**Тип результата LMX:** `double`.

```c
double eraPas ( double al , double ap , double bl , double bp )
```

**Нативный результат:** `double`.

**Форма вызова [`eraPas`](../astro.lm2#L32):**

```lm2
astro\erfa\eraPas(input_al input_ap input_bl input_bp)
```

**Реализация C:** [pas.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpas.c&lang=ru#line-3)

Источник: [erfa.h:486](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-486) · [Адаптер LMX: astro.lm2:21](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-21) · [pas.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpas.c&lang=ru#line-12) · [pas.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpas.c&lang=ru#line-13) · [pas.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpas.c&lang=ru#line-14) · [pas.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpas.c&lang=ru#line-15)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_0617d01ad64e9ba2"></a>
## `eraPb06`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `date1` | `double` | [in] Первая часть юлианской даты по шкале TT; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |
| `date2` | `double` | [in] Вторая часть юлианской даты по шкале TT; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |
| `bzeta` | `@double` | [out] Первый поворот: угол в радианах по часовой стрелке вокруг оси z |
| `bz` | `@double` | [out] Третий поворот: угол в радианах по часовой стрелке вокруг оси z |
| `btheta` | `@double` | [out] Второй поворот: угол в радианах против часовой стрелки вокруг оси y |

```c
void eraPb06 ( double date1 , double date2 , double * bzeta , double * bz , double * btheta )
```

**Нативный результат:** `void`.

**Форма вызова [`eraPb06`](../astro.lm2#L3265):**

```lm2
astro\erfa\eraPb06(input_date1 input_date2 input_bzeta input_bz input_btheta)
```

**Реализация C:** [pb06.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpb06.c&lang=ru#line-3)

Источник: [erfa.h:252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-252) · [Адаптер LMX: astro.lm2:3253](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3253) · [pb06.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpb06.c&lang=ru#line-20) · [pb06.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpb06.c&lang=ru#line-19) · [pb06.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpb06.c&lang=ru#line-18) · [pb06.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpb06.c&lang=ru#line-15)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_46012da0a9b23792"></a>
## `eraPdp`

VectorMatrix/VectorOps

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@[]double` | [in] Первый вектор положения |
| `b` | `@[]double` | [in] Второй вектор положения |

**Тип результата LMX:** `double`.

```c
double eraPdp ( double a [ 3 ] , double b [ 3 ] )
```

**Нативный результат:** `double`.

**Форма вызова [`eraPdp`](../astro.lm2#L507):**

```lm2
astro\erfa\eraPdp(input_a input_b)
```

**Реализация C:** [pdp.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpdp.c&lang=ru#line-3)

Источник: [erfa.h:502](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-502) · [Адаптер LMX: astro.lm2:492](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-492) · [erfa.h:503](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-503) · [Адаптер LMX: astro.lm2:492](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-492) · [pdp.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpdp.c&lang=ru#line-12) · [pdp.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpdp.c&lang=ru#line-13)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_a9fed392bd892dfa"></a>
## `eraPfw06`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `date1` | `double` | [in] Первая часть юлианской даты по шкале TT; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |
| `date2` | `double` | [in] Вторая часть юлианской даты по шкале TT; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |
| `gamb` | `@double` | [out] Угол Фукусимы—Уильямса gamma_bar (радианы) |
| `phib` | `@double` | [out] Угол Фукусимы—Уильямса phi_bar (радианы) |
| `psib` | `@double` | [out] Угол Фукусимы—Уильямса psi_bar (радианы) |
| `epsa` | `@double` | [out] Угол Фукусимы—Уильямса epsilon_A (радианы) |

```c
void eraPfw06 ( double date1 , double date2 , double * gamb , double * phib , double * psib , double * epsa )
```

**Нативный результат:** `void`.

**Форма вызова [`eraPfw06`](../astro.lm2#L3373):**

```lm2
astro\erfa\eraPfw06(input_date1 input_date2 input_gamb input_phib input_psib input_epsa)
```

**Реализация C:** [pfw06.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpfw06.c&lang=ru#line-4)

Источник: [erfa.h:254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-254) · [Адаптер LMX: astro.lm2:3359](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3359) · [pfw06.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpfw06.c&lang=ru#line-14) · [pfw06.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpfw06.c&lang=ru#line-20) · [pfw06.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpfw06.c&lang=ru#line-17) · [pfw06.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpfw06.c&lang=ru#line-18) · [pfw06.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpfw06.c&lang=ru#line-19)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_2e4a79ca59c0ab83"></a>
## `eraPlan94`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `date1` | `double` | [in] Часть A даты по шкале TDB (см. примечание 1 в исходнике) |
| `date2` | `double` | [in] Часть B даты по шкале TDB (см. примечание 1 в исходнике) |
| `np` | `int` | [in] Номер планеты (1 = Меркурий, 2 = Венера, 3 = барицентр Земля—Луна (EMB), 4 = Марс, 5 = Юпитер, 6 = Сатурн, 7 = Уран, 8 = Нептун) |
| `pv` | `@[][3]double` | [out] Положение и скорость планеты (гелиоцентрические, J2000.0, а.е.,а.е./сут) |

**Тип результата LMX:** `int`.

```c
int eraPlan94 ( double date1 , double date2 , int np , double pv [ 2 ] [ 3 ] )
```

**Нативный результат:** `int`.

**Форма вызова [`eraPlan94`](../astro.lm2#L3032):**

```lm2
astro\erfa\eraPlan94(input_date1 input_date2 input_np input_pv)
```

**Реализация C:** [plan94.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fplan94.c&lang=ru#line-4)

Источник: [erfa.h:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-176) · [Адаптер LMX: astro.lm2:3021](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3021) · [plan94.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fplan94.c&lang=ru#line-17) · [plan94.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fplan94.c&lang=ru#line-18) · [plan94.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fplan94.c&lang=ru#line-19) · [plan94.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fplan94.c&lang=ru#line-23)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_1211587f2ddd1f98"></a>
## `eraPm`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@[]double` | [in] Вектор положения |

**Тип результата LMX:** `double`.

```c
double eraPm ( double p [ 3 ] )
```

**Нативный результат:** `double`.

**Форма вызова [`eraPm`](../astro.lm2#L522):**

```lm2
astro\erfa\eraPm(input_p)
```

**Реализация C:** [pm.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpm.c&lang=ru#line-3)

Источник: [erfa.h:504](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-504) · [Адаптер LMX: astro.lm2:517](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-517) · [pm.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpm.c&lang=ru#line-12)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_725fd345760f7b12"></a>
## `eraPmat00`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `date1` | `double` | [in] Первая часть юлианской даты по шкале TT; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |
| `date2` | `double` | [in] Вторая часть юлианской даты по шкале TT; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |
| `rbp` | `@[][3]double` | [out] Матрица смещения системы отсчёта и прецессии (см. примечание 2 в исходнике) |

```c
void eraPmat00 ( double date1 , double date2 , double rbp [ 3 ] [ 3 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`eraPmat00`](../astro.lm2#L1438):**

```lm2
astro\erfa\eraPmat00(input_date1 input_date2 input_rbp)
```

**Реализация C:** [pmat00.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmat00.c&lang=ru#line-3)

Источник: [erfa.h:256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-256) · [Адаптер LMX: astro.lm2:1430](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1430) · [pmat00.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmat00.c&lang=ru#line-13) · [pmat00.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmat00.c&lang=ru#line-16)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_e13128b09ebee9e1"></a>
## `eraPmat06`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `date1` | `double` | [in] Первая часть юлианской даты по шкале TT; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |
| `date2` | `double` | [in] Вторая часть юлианской даты по шкале TT; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |
| `rbp` | `@[][3]double` | [out] Матрица смещения системы отсчёта и прецессии (см. примечание 2 в исходнике) |

```c
void eraPmat06 ( double date1 , double date2 , double rbp [ 3 ] [ 3 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`eraPmat06`](../astro.lm2#L1445):**

```lm2
astro\erfa\eraPmat06(input_date1 input_date2 input_rbp)
```

**Реализация C:** [pmat06.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmat06.c&lang=ru#line-3)

Источник: [erfa.h:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-257) · [Адаптер LMX: astro.lm2:1430](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1430) · [pmat06.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmat06.c&lang=ru#line-13) · [pmat06.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmat06.c&lang=ru#line-16)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_431601e72cc80bd3"></a>
## `eraPmat76`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `date1` | `double` | [in] Конечная дата по шкале TT (см. примечание 1 в исходнике); 1-й параметр группы `date1, date2` |
| `date2` | `double` | [in] Конечная дата по шкале TT (см. примечание 1 в исходнике); 2-й параметр группы `date1, date2` |
| `rmatp` | `@[][3]double` | [out] Матрица прецессии от J2000.0 к дате date1 + date2 |

```c
void eraPmat76 ( double date1 , double date2 , double rmatp [ 3 ] [ 3 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`eraPmat76`](../astro.lm2#L1547):**

```lm2
astro\erfa\eraPmat76(input_date1 input_date2 input_rmatp)
```

**Реализация C:** [pmat76.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmat76.c&lang=ru#line-4)

Источник: [erfa.h:258](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-258) · [Адаптер LMX: astro.lm2:1539](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1539) · [pmat76.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmat76.c&lang=ru#line-13) · [pmat76.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmat76.c&lang=ru#line-16)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_89c0a274ef433bf9"></a>
## `eraPmp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@[]double` | [in] Первый вектор положения |
| `b` | `@[]double` | [in] Второй вектор положения |
| `amb` | `@[]double` | [out] Разность a и b |

```c
void eraPmp ( double a [ 3 ] , double b [ 3 ] , double amb [ 3 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`eraPmp`](../astro.lm2#L464):**

```lm2
astro\erfa\eraPmp(input_a input_b input_amb)
```

**Реализация C:** [pmp.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmp.c&lang=ru#line-3)

Источник: [erfa.h:505](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-505) · [Адаптер LMX: astro.lm2:456](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-456) · [pmp.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmp.c&lang=ru#line-12) · [pmp.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmp.c&lang=ru#line-16) · [pmp.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmp.c&lang=ru#line-13)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_9146216701150a2b"></a>
## `eraPmpx`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rc` | `double` | [in] Прямое восхождение в ICRS на эпоху каталога (радианы) |
| `dc` | `double` | [in] Склонение в ICRS на эпоху каталога (радианы) |
| `pr` | `double` | [in] Собственное движение по прямому восхождению (рад/год, см. примечание 1 в исходнике) |
| `pd` | `double` | [in] Собственное движение по склонению (рад/год) |
| `px` | `double` | [in] Параллакс (угловые секунды) |
| `rv` | `double` | [in] Лучевая скорость (км/с, положительное значение при удалении) |
| `pmt` | `double` | [in] Интервал времени для учёта собственного движения (относительно барицентра Солнечной системы, юлианские годы) |
| `pob` | `@[]double` | [in] Вектор от барицентра Солнечной системы к наблюдателю (а.е.) |
| `pco` | `@[]double` | [out] Координатное направление (единичный вектор в BCRS) |

```c
void eraPmpx ( double rc , double dc , double pr , double pd , double px , double rv , double pmt , double pob [ 3 ] , double pco [ 3 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`eraPmpx`](../astro.lm2#L1939):**

```lm2
astro\erfa\eraPmpx(input_rc input_dc input_pr input_pd input_px input_rv input_pmt input_pob input_pco)
```

**Реализация C:** [pmpx.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmpx.c&lang=ru#line-4)

Источник: [erfa.h:159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-159) · [Адаптер LMX: astro.lm2:1919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1919) · [pmpx.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmpx.c&lang=ru#line-15) · [pmpx.c:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmpx.c&lang=ru#line-24) · [pmpx.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmpx.c&lang=ru#line-17) · [pmpx.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmpx.c&lang=ru#line-20) · [pmpx.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmpx.c&lang=ru#line-21) · [pmpx.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmpx.c&lang=ru#line-16) · [pmpx.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmpx.c&lang=ru#line-18) · [pmpx.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmpx.c&lang=ru#line-19)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_a03069dffbf7f552"></a>
## `eraPmsafe`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ra1` | `double` | [in] Прямое восхождение на исходную эпоху (радианы) |
| `dec1` | `double` | [in] Склонение на исходную эпоху (радианы) |
| `pmr1` | `double` | [in] Собственное движение по прямому восхождению на исходную эпоху (рад/год) |
| `pmd1` | `double` | [in] Собственное движение по склонению на исходную эпоху (рад/год) |
| `px1` | `double` | [in] Параллакс на исходную эпоху (угловые секунды) |
| `rv1` | `double` | [in] Лучевая скорость на исходную эпоху (км/с, положительное значение означает удаление) |
| `ep1a` | `double` | [in] Часть A исходной эпохи (см. примечание 1 в исходнике) |
| `ep1b` | `double` | [in] Часть B исходной эпохи (см. примечание 1 в исходнике) |
| `ep2a` | `double` | [in] Часть A конечной эпохи (см. примечание 1 в исходнике) |
| `ep2b` | `double` | [in] Часть B конечной эпохи (см. примечание 1 в исходнике) |
| `ra2` | `@double` | [out] Прямое восхождение на конечную эпоху (радианы) |
| `dec2` | `@double` | [out] Склонение на конечную эпоху (радианы) |
| `pmr2` | `@double` | [out] Собственное движение по прямому восхождению на конечную эпоху (рад/год) |
| `pmd2` | `@double` | [out] Собственное движение по склонению на конечную эпоху (рад/год) |
| `px2` | `@double` | [out] Параллакс на конечную эпоху (угловые секунды) |
| `rv2` | `@double` | [out] Лучевая скорость на конечную эпоху (км/с, положительное значение означает удаление) |

**Тип результата LMX:** `int`.

```c
int eraPmsafe ( double ra1 , double dec1 , double pmr1 , double pmd1 , double px1 , double rv1 , double ep1a , double ep1b , double ep2a , double ep2b , double * ra2 , double * dec2 , double * pmr2 , double * pmd2 , double * px2 , double * rv2 )
```

**Нативный результат:** `int`.

**Форма вызова [`eraPmsafe`](../astro.lm2#L2028):**

```lm2
astro\erfa\eraPmsafe(input_ra1 input_dec1 input_pmr1 input_pmd1 input_px1 input_rv1 input_ep1a input_ep1b input_ep2a input_ep2b input_ra2 input_dec2 input_pmr2 input_pmd2 input_px2 input_rv2)
```

**Реализация C:** [pmsafe.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmsafe.c&lang=ru#line-3)

Источник: [erfa.h:162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-162) · [Адаптер LMX: astro.lm2:1993](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1993) · [pmsafe.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmsafe.c&lang=ru#line-18) · [pmsafe.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmsafe.c&lang=ru#line-30) · [pmsafe.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmsafe.c&lang=ru#line-23) · [pmsafe.c:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmsafe.c&lang=ru#line-24) · [pmsafe.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmsafe.c&lang=ru#line-25) · [pmsafe.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmsafe.c&lang=ru#line-26) · [pmsafe.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmsafe.c&lang=ru#line-20) · [pmsafe.c:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmsafe.c&lang=ru#line-32) · [pmsafe.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmsafe.c&lang=ru#line-19) · [pmsafe.c:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmsafe.c&lang=ru#line-31) · [pmsafe.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmsafe.c&lang=ru#line-21) · [pmsafe.c:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmsafe.c&lang=ru#line-33) · [pmsafe.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmsafe.c&lang=ru#line-17) · [pmsafe.c:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmsafe.c&lang=ru#line-29) · [pmsafe.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmsafe.c&lang=ru#line-22) · [pmsafe.c:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmsafe.c&lang=ru#line-34)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_58a213635e1f3c33"></a>
## `eraPn`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@[]double` | [in] Вектор положения |
| `r` | `@double` | [out] Модуль вектора |
| `u` | `@[]double` | [out] Единичный вектор |

```c
void eraPn ( double p [ 3 ] , double * r , double u [ 3 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`eraPn`](../astro.lm2#L1082):**

```lm2
astro\erfa\eraPn(input_p input_r input_u)
```

**Реализация C:** [pn.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn.c&lang=ru#line-3)

Источник: [erfa.h:506](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-506) · [Адаптер LMX: astro.lm2:1074](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1074) · [pn.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn.c&lang=ru#line-12) · [pn.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn.c&lang=ru#line-15) · [pn.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn.c&lang=ru#line-16)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_31173781bb289bc3"></a>
## `eraPn00`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `date1` | `double` | [in] Первая часть юлианской даты по шкале TT; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |
| `date2` | `double` | [in] Вторая часть юлианской даты по шкале TT; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |
| `dpsi` | `double` | [in] Компоненты нутации (см. примечание 2 в исходнике); 1-й параметр группы `dpsi, deps` |
| `deps` | `double` | [in] Компоненты нутации (см. примечание 2 в исходнике); 2-й параметр группы `dpsi, deps` |
| `epsa` | `@double` | [out] Средний наклон эклиптики (см. примечание 3 в исходнике) |
| `rb` | `@[][3]double` | [out] Матрица смещения системы отсчёта (см. примечание 4 в исходнике) |
| `rp` | `@[][3]double` | [out] Матрица прецессии (см. примечание 5 в исходнике) |
| `rbp` | `@[][3]double` | [out] Матрица смещения системы отсчёта и прецессии (см. примечание 6 в исходнике) |
| `rn` | `@[][3]double` | [out] Матрица нутации (см. примечание 7 в исходнике) |
| `rbpn` | `@[][3]double` | [out] Матрица перехода из GCRS в истинную систему координат (см. примечание 8 в исходнике) |

```c
void eraPn00 ( double date1 , double date2 , double dpsi , double deps , double * epsa , double rb [ 3 ] [ 3 ] , double rp [ 3 ] [ 3 ] , double rbp [ 3 ] [ 3 ] , double rn [ 3 ] [ 3 ] , double rbpn [ 3 ] [ 3 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`eraPn00`](../astro.lm2#L2538):**

```lm2
astro\erfa\eraPn00(input_date1 input_date2 input_dpsi input_deps input_epsa input_rb input_rp input_rbp input_rn input_rbpn)
```

**Реализация C:** [pn00.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn00.c&lang=ru#line-3)

Источник: [erfa.h:259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-259) · [Адаптер LMX: astro.lm2:2516](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2516) · [pn00.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn00.c&lang=ru#line-17) · [pn00.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn00.c&lang=ru#line-18) · [pn00.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn00.c&lang=ru#line-21) · [pn00.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn00.c&lang=ru#line-22) · [pn00.c:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn00.c&lang=ru#line-24) · [pn00.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn00.c&lang=ru#line-26) · [pn00.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn00.c&lang=ru#line-25) · [pn00.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn00.c&lang=ru#line-23)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_dd5b54774aeb471d"></a>
## `eraPn00a`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `date1` | `double` | [in] Первая часть юлианской даты по шкале TT; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |
| `date2` | `double` | [in] Вторая часть юлианской даты по шкале TT; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |
| `dpsi` | `@double` | [out] Компоненты нутации (см. примечание 2 в исходнике); 1-й параметр группы `dpsi, deps` |
| `deps` | `@double` | [out] Компоненты нутации (см. примечание 2 в исходнике); 2-й параметр группы `dpsi, deps` |
| `epsa` | `@double` | [out] Средний наклон эклиптики (см. примечание 3 в исходнике) |
| `rb` | `@[][3]double` | [out] Матрица смещения системы отсчёта (см. примечание 4 в исходнике) |
| `rp` | `@[][3]double` | [out] Матрица прецессии (см. примечание 5 в исходнике) |
| `rbp` | `@[][3]double` | [out] Матрица смещения системы отсчёта и прецессии (см. примечание 6 в исходнике) |
| `rn` | `@[][3]double` | [out] Матрица нутации (см. примечание 7 в исходнике) |
| `rbpn` | `@[][3]double` | [out] Матрица перехода из GCRS в истинную систему координат (см. примечания 8,9 в исходнике) |

```c
void eraPn00a ( double date1 , double date2 , double * dpsi , double * deps , double * epsa , double rb [ 3 ] [ 3 ] , double rp [ 3 ] [ 3 ] , double rbp [ 3 ] [ 3 ] , double rn [ 3 ] [ 3 ] , double rbpn [ 3 ] [ 3 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`eraPn00a`](../astro.lm2#L3326):**

```lm2
astro\erfa\eraPn00a(input_date1 input_date2 input_dpsi input_deps input_epsa input_rb input_rp input_rbp input_rn input_rbpn)
```

**Реализация C:** [pn00a.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn00a.c&lang=ru#line-3)

Источник: [erfa.h:263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-263) · [Адаптер LMX: astro.lm2:3304](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3304) · [pn00a.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn00a.c&lang=ru#line-17) · [pn00a.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn00a.c&lang=ru#line-20) · [pn00a.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn00a.c&lang=ru#line-21) · [pn00a.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn00a.c&lang=ru#line-22) · [pn00a.c:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn00a.c&lang=ru#line-24) · [pn00a.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn00a.c&lang=ru#line-26) · [pn00a.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn00a.c&lang=ru#line-25) · [pn00a.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn00a.c&lang=ru#line-23)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_bbfb71eb1e1cf729"></a>
## `eraPn00b`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `date1` | `double` | [in] Первая часть юлианской даты по шкале TT; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |
| `date2` | `double` | [in] Вторая часть юлианской даты по шкале TT; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |
| `dpsi` | `@double` | [out] Компоненты нутации (см. примечание 2 в исходнике); 1-й параметр группы `dpsi, deps` |
| `deps` | `@double` | [out] Компоненты нутации (см. примечание 2 в исходнике); 2-й параметр группы `dpsi, deps` |
| `epsa` | `@double` | [out] Средний наклон эклиптики (см. примечание 3 в исходнике) |
| `rb` | `@[][3]double` | [out] Матрица смещения системы отсчёта (см. примечание 4 в исходнике) |
| `rp` | `@[][3]double` | [out] Матрица прецессии (см. примечание 5 в исходнике) |
| `rbp` | `@[][3]double` | [out] Матрица смещения системы отсчёта и прецессии (см. примечание 6 в исходнике) |
| `rn` | `@[][3]double` | [out] Матрица нутации (см. примечание 7 в исходнике) |
| `rbpn` | `@[][3]double` | [out] Матрица перехода из GCRS в истинную систему координат (см. примечания 8,9 в исходнике) |

```c
void eraPn00b ( double date1 , double date2 , double * dpsi , double * deps , double * epsa , double rb [ 3 ] [ 3 ] , double rp [ 3 ] [ 3 ] , double rbp [ 3 ] [ 3 ] , double rn [ 3 ] [ 3 ] , double rbpn [ 3 ] [ 3 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`eraPn00b`](../astro.lm2#L3340):**

```lm2
astro\erfa\eraPn00b(input_date1 input_date2 input_dpsi input_deps input_epsa input_rb input_rp input_rbp input_rn input_rbpn)
```

**Реализация C:** [pn00b.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn00b.c&lang=ru#line-3)

Источник: [erfa.h:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-267) · [Адаптер LMX: astro.lm2:3304](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3304) · [pn00b.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn00b.c&lang=ru#line-17) · [pn00b.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn00b.c&lang=ru#line-20) · [pn00b.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn00b.c&lang=ru#line-21) · [pn00b.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn00b.c&lang=ru#line-22) · [pn00b.c:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn00b.c&lang=ru#line-24) · [pn00b.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn00b.c&lang=ru#line-26) · [pn00b.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn00b.c&lang=ru#line-25) · [pn00b.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn00b.c&lang=ru#line-23)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_2b0c4287886e31d5"></a>
## `eraPn06`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `date1` | `double` | [in] Первая часть юлианской даты по шкале TT; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |
| `date2` | `double` | [in] Вторая часть юлианской даты по шкале TT; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |
| `dpsi` | `double` | [in] Компоненты нутации (см. примечание 2 в исходнике); 1-й параметр группы `dpsi, deps` |
| `deps` | `double` | [in] Компоненты нутации (см. примечание 2 в исходнике); 2-й параметр группы `dpsi, deps` |
| `epsa` | `@double` | [out] Средний наклон эклиптики (см. примечание 3 в исходнике) |
| `rb` | `@[][3]double` | [out] Матрица смещения системы отсчёта (см. примечание 4 в исходнике) |
| `rp` | `@[][3]double` | [out] Матрица прецессии (см. примечание 5 в исходнике) |
| `rbp` | `@[][3]double` | [out] Матрица смещения системы отсчёта и прецессии (см. примечание 6 в исходнике) |
| `rn` | `@[][3]double` | [out] Матрица нутации (см. примечание 7 в исходнике) |
| `rbpn` | `@[][3]double` | [out] Матрица перехода из GCRS в истинную систему координат (см. примечания 8,9 в исходнике) |

```c
void eraPn06 ( double date1 , double date2 , double dpsi , double deps , double * epsa , double rb [ 3 ] [ 3 ] , double rp [ 3 ] [ 3 ] , double rbp [ 3 ] [ 3 ] , double rn [ 3 ] [ 3 ] , double rbpn [ 3 ] [ 3 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`eraPn06`](../astro.lm2#L2552):**

```lm2
astro\erfa\eraPn06(input_date1 input_date2 input_dpsi input_deps input_epsa input_rb input_rp input_rbp input_rn input_rbpn)
```

**Реализация C:** [pn06.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn06.c&lang=ru#line-4)

Источник: [erfa.h:271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-271) · [Адаптер LMX: astro.lm2:2516](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2516) · [pn06.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn06.c&lang=ru#line-18) · [pn06.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn06.c&lang=ru#line-19) · [pn06.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn06.c&lang=ru#line-22) · [pn06.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn06.c&lang=ru#line-23) · [pn06.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn06.c&lang=ru#line-25) · [pn06.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn06.c&lang=ru#line-27) · [pn06.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn06.c&lang=ru#line-26) · [pn06.c:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn06.c&lang=ru#line-24)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_f31af7d836933260"></a>
## `eraPn06a`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `date1` | `double` | [in] Первая часть юлианской даты по шкале TT; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |
| `date2` | `double` | [in] Вторая часть юлианской даты по шкале TT; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |
| `dpsi` | `@double` | [out] Компоненты нутации (см. примечание 2 в исходнике); 1-й параметр группы `dpsi, deps` |
| `deps` | `@double` | [out] Компоненты нутации (см. примечание 2 в исходнике); 2-й параметр группы `dpsi, deps` |
| `epsa` | `@double` | [out] Средний наклон эклиптики (см. примечание 3 в исходнике) |
| `rb` | `@[][3]double` | [out] Матрица смещения системы отсчёта (см. примечание 4 в исходнике) |
| `rp` | `@[][3]double` | [out] Матрица прецессии (см. примечание 5 в исходнике) |
| `rbp` | `@[][3]double` | [out] Матрица смещения системы отсчёта и прецессии (см. примечание 6 в исходнике) |
| `rn` | `@[][3]double` | [out] Матрица нутации (см. примечание 7 в исходнике) |
| `rbpn` | `@[][3]double` | [out] Матрица перехода из GCRS в истинную систему координат (см. примечания 8,9 в исходнике) |

```c
void eraPn06a ( double date1 , double date2 , double * dpsi , double * deps , double * epsa , double rb [ 3 ] [ 3 ] , double rp [ 3 ] [ 3 ] , double rbp [ 3 ] [ 3 ] , double rn [ 3 ] [ 3 ] , double rbpn [ 3 ] [ 3 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`eraPn06a`](../astro.lm2#L3354):**

```lm2
astro\erfa\eraPn06a(input_date1 input_date2 input_dpsi input_deps input_epsa input_rb input_rp input_rbp input_rn input_rbpn)
```

**Реализация C:** [pn06a.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn06a.c&lang=ru#line-3)

Источник: [erfa.h:275](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-275) · [Адаптер LMX: astro.lm2:3304](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3304) · [pn06a.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn06a.c&lang=ru#line-17) · [pn06a.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn06a.c&lang=ru#line-20) · [pn06a.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn06a.c&lang=ru#line-21) · [pn06a.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn06a.c&lang=ru#line-22) · [pn06a.c:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn06a.c&lang=ru#line-24) · [pn06a.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn06a.c&lang=ru#line-26) · [pn06a.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn06a.c&lang=ru#line-25) · [pn06a.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn06a.c&lang=ru#line-23)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_3a564a5b0ac52a3a"></a>
## `eraPnm00a`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `date1` | `double` | [in] Первая часть юлианской даты по шкале TT; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |
| `date2` | `double` | [in] Вторая часть юлианской даты по шкале TT; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |
| `rbpn` | `@[][3]double` | [out] Матрица смещения системы отсчёта, прецессии и нутации (см. примечание 2 в исходнике) |

```c
void eraPnm00a ( double date1 , double date2 , double rbpn [ 3 ] [ 3 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`eraPnm00a`](../astro.lm2#L1457):**

```lm2
astro\erfa\eraPnm00a(input_date1 input_date2 input_rbpn)
```

**Реализация C:** [pnm00a.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpnm00a.c&lang=ru#line-3)

Источник: [erfa.h:279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-279) · [Адаптер LMX: astro.lm2:1449](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1449) · [pnm00a.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpnm00a.c&lang=ru#line-13) · [pnm00a.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpnm00a.c&lang=ru#line-16)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_c3b1c88c57b0326e"></a>
## `eraPnm00b`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `date1` | `double` | [in] Первая часть юлианской даты по шкале TT; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |
| `date2` | `double` | [in] Вторая часть юлианской даты по шкале TT; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |
| `rbpn` | `@[][3]double` | [out] Матрица смещения системы отсчёта, прецессии и нутации (см. примечание 2 в исходнике) |

```c
void eraPnm00b ( double date1 , double date2 , double rbpn [ 3 ] [ 3 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`eraPnm00b`](../astro.lm2#L1464):**

```lm2
astro\erfa\eraPnm00b(input_date1 input_date2 input_rbpn)
```

**Реализация C:** [pnm00b.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpnm00b.c&lang=ru#line-3)

Источник: [erfa.h:280](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-280) · [Адаптер LMX: astro.lm2:1449](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1449) · [pnm00b.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpnm00b.c&lang=ru#line-13) · [pnm00b.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpnm00b.c&lang=ru#line-16)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_467676fb91f33166"></a>
## `eraPnm06a`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `date1` | `double` | [in] Первая часть юлианской даты по шкале TT; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |
| `date2` | `double` | [in] Вторая часть юлианской даты по шкале TT; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |
| `rnpb` | `@[][3]double` | [out] Матрица смещения системы отсчёта, прецессии и нутации (см. примечание 2 в исходнике) |

```c
void eraPnm06a ( double date1 , double date2 , double rnpb [ 3 ] [ 3 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`eraPnm06a`](../astro.lm2#L1571):**

```lm2
astro\erfa\eraPnm06a(input_date1 input_date2 input_rnpb)
```

**Реализация C:** [pnm06a.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpnm06a.c&lang=ru#line-3)

Источник: [erfa.h:281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-281) · [Адаптер LMX: astro.lm2:1563](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1563) · [pnm06a.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpnm06a.c&lang=ru#line-14) · [pnm06a.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpnm06a.c&lang=ru#line-17)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_bb18df9a705af6c8"></a>
## `eraPnm80`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `date1` | `double` | [in] Первая часть юлианской даты по шкале TT; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |
| `date2` | `double` | [in] Вторая часть юлианской даты по шкале TT; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |
| `rmatpn` | `@[][3]double` | [out] Совместная матрица прецессии и нутации |

```c
void eraPnm80 ( double date1 , double date2 , double rmatpn [ 3 ] [ 3 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`eraPnm80`](../astro.lm2#L1559):**

```lm2
astro\erfa\eraPnm80(input_date1 input_date2 input_rmatpn)
```

**Реализация C:** [pnm80.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpnm80.c&lang=ru#line-3)

Источник: [erfa.h:282](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-282) · [Адаптер LMX: astro.lm2:1551](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1551) · [pnm80.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpnm80.c&lang=ru#line-13) · [pnm80.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpnm80.c&lang=ru#line-16)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_630ad5a4c70b413d"></a>
## `eraPom00`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `xp` | `double` | [in] Координаты полюса (радианы, см. примечание 1 в исходнике); 1-й параметр группы `xp, yp` |
| `yp` | `double` | [in] Координаты полюса (радианы, см. примечание 1 в исходнике); 2-й параметр группы `xp, yp` |
| `sp` | `double` | [in] Локатор s' земного промежуточного начала TIO (радианы, см. примечание 2 в исходнике) |
| `rpom` | `@[][3]double` | [out] Матрица движения полюса (см. примечание 3 в исходнике) |

```c
void eraPom00 ( double xp , double yp , double sp , double rpom [ 3 ] [ 3 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`eraPom00`](../astro.lm2#L1721):**

```lm2
astro\erfa\eraPom00(input_xp input_yp input_sp input_rpom)
```

**Реализация C:** [pom00.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpom00.c&lang=ru#line-3)

Источник: [erfa.h:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-283) · [Адаптер LMX: astro.lm2:1711](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1711) · [pom00.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpom00.c&lang=ru#line-16) · [pom00.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpom00.c&lang=ru#line-13) · [pom00.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpom00.c&lang=ru#line-12)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_5aea49dd05f0f6a2"></a>
## `eraPpp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@[]double` | [in] Первый вектор положения |
| `b` | `@[]double` | [in] Второй вектор положения |
| `apb` | `@[]double` | [out] Сумма a и b |

```c
void eraPpp ( double a [ 3 ] , double b [ 3 ] , double apb [ 3 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`eraPpp`](../astro.lm2#L476):**

```lm2
astro\erfa\eraPpp(input_a input_b input_apb)
```

**Реализация C:** [ppp.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fppp.c&lang=ru#line-3)

Источник: [erfa.h:507](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-507) · [Адаптер LMX: astro.lm2:468](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-468) · [ppp.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fppp.c&lang=ru#line-12) · [ppp.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fppp.c&lang=ru#line-16) · [ppp.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fppp.c&lang=ru#line-13)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_14a5de8fcc65b38e"></a>
## `eraPpsp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@[]double` | [in] Первый вектор положения |
| `s` | `double` | [in] Скаляр (множитель для b) |
| `b` | `@[]double` | [in] Второй вектор положения |
| `apsb` | `@[]double` | [out] Сумма a и произведения s*b |

```c
void eraPpsp ( double a [ 3 ] , double s , double b [ 3 ] , double apsb [ 3 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`eraPpsp`](../astro.lm2#L1069):**

```lm2
astro\erfa\eraPpsp(input_a input_s input_b input_apsb)
```

**Реализация C:** [ppsp.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fppsp.c&lang=ru#line-3)

Источник: [erfa.h:508](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-508) · [Адаптер LMX: astro.lm2:1059](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1059) · [ppsp.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fppsp.c&lang=ru#line-12) · [ppsp.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fppsp.c&lang=ru#line-17) · [ppsp.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fppsp.c&lang=ru#line-14) · [ppsp.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fppsp.c&lang=ru#line-13)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_b711333f615992c4"></a>
## `eraPr00`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `date1` | `double` | [in] Первая часть юлианской даты по шкале TT; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |
| `date2` | `double` | [in] Вторая часть юлианской даты по шкале TT; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |
| `dpsipr` | `@double` | [out] Поправки прецессии (см. примечания 2,3 в исходнике); 1-й параметр группы `dpsipr, depspr` |
| `depspr` | `@double` | [out] Поправки прецессии (см. примечания 2,3 в исходнике); 2-й параметр группы `dpsipr, depspr` |

```c
void eraPr00 ( double date1 , double date2 , double * dpsipr , double * depspr )
```

**Нативный результат:** `void`.

**Форма вызова [`eraPr00`](../astro.lm2#L3085):**

```lm2
astro\erfa\eraPr00(input_date1 input_date2 input_dpsipr input_depspr)
```

**Реализация C:** [pr00.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpr00.c&lang=ru#line-4)

Источник: [erfa.h:284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-284) · [Адаптер LMX: astro.lm2:3075](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3075) · [pr00.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpr00.c&lang=ru#line-14) · [pr00.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpr00.c&lang=ru#line-17)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_53ae70c91e9d5979"></a>
## `eraPrec76`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `date01` | `double` | [in] Исходная дата по шкале TDB (см. примечание 1 в исходнике); 1-й параметр группы `date01, date02` |
| `date02` | `double` | [in] Исходная дата по шкале TDB (см. примечание 1 в исходнике); 2-й параметр группы `date01, date02` |
| `date11` | `double` | [in] Конечная дата по шкале TDB (см. примечание 1 в исходнике); 1-й параметр группы `date11, date12` |
| `date12` | `double` | [in] Конечная дата по шкале TDB (см. примечание 1 в исходнике); 2-й параметр группы `date11, date12` |
| `zeta` | `@double` | [out] Первый поворот: угол в радианах по часовой стрелке вокруг оси z |
| `z` | `@double` | [out] Третий поворот: угол в радианах по часовой стрелке вокруг оси z |
| `theta` | `@double` | [out] Второй поворот: угол в радианах против часовой стрелки вокруг оси y |

```c
void eraPrec76 ( double date01 , double date02 , double date11 , double date12 , double * zeta , double * z , double * theta )
```

**Нативный результат:** `void`.

**Форма вызова [`eraPrec76`](../astro.lm2#L2704):**

```lm2
astro\erfa\eraPrec76(input_date01 input_date02 input_date11 input_date12 input_zeta input_z input_theta)
```

**Реализация C:** [prec76.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fprec76.c&lang=ru#line-4)

Источник: [erfa.h:286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-286) · [Адаптер LMX: astro.lm2:2688](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2688) · [prec76.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fprec76.c&lang=ru#line-18) · [prec76.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fprec76.c&lang=ru#line-19) · [prec76.c:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fprec76.c&lang=ru#line-24) · [prec76.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fprec76.c&lang=ru#line-23) · [prec76.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fprec76.c&lang=ru#line-22)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_ccea65c4d349e75f"></a>
## `eraPv2p`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pv` | `@[][3]double` | [in] Вектор положения и скорости |
| `p` | `@[]double` | [out] Вектор положения |

```c
void eraPv2p ( double pv [ 2 ] [ 3 ] , double p [ 3 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`eraPv2p`](../astro.lm2#L800):**

```lm2
astro\erfa\eraPv2p(input_pv input_p)
```

**Реализация C:** [pv2p.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpv2p.c&lang=ru#line-3)

Источник: [erfa.h:462](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-462) · [Адаптер LMX: astro.lm2:794](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-794) · [pv2p.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpv2p.c&lang=ru#line-15) · [pv2p.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpv2p.c&lang=ru#line-12)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_72c52fa57a85e345"></a>
## `eraPv2s`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pv` | `@[][3]double` | [in] Вектор положения и скорости |
| `theta` | `@double` | [out] Угол долготы (радианы) |
| `phi` | `@double` | [out] Угол широты (радианы) |
| `r` | `@double` | [out] Радиальное расстояние |
| `td` | `@double` | [out] Скорость изменения theta |
| `pd` | `@double` | [out] Скорость изменения phi |
| `rd` | `@double` | [out] Скорость изменения r |

```c
void eraPv2s ( double pv [ 2 ] [ 3 ] , double * theta , double * phi , double * r , double * td , double * pd , double * rd )
```

**Нативный результат:** `void`.

**Форма вызова [`eraPv2s`](../astro.lm2#L856):**

```lm2
astro\erfa\eraPv2s(input_pv input_theta input_phi input_r input_td input_pd input_rd)
```

**Реализация C:** [pv2s.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpv2s.c&lang=ru#line-3)

Источник: [erfa.h:493](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-493) · [Адаптер LMX: astro.lm2:840](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-840) · [pv2s.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpv2s.c&lang=ru#line-21) · [pv2s.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpv2s.c&lang=ru#line-18) · [pv2s.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpv2s.c&lang=ru#line-14) · [pv2s.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpv2s.c&lang=ru#line-19) · [pv2s.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpv2s.c&lang=ru#line-22) · [pv2s.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpv2s.c&lang=ru#line-20) · [pv2s.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpv2s.c&lang=ru#line-17)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_924e83b3e06c27a0"></a>
## `eraPvdpv`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@[][3]double` | [in] Первый вектор положения и скорости |
| `b` | `@[][3]double` | [in] Второй вектор положения и скорости |
| `adb` | `@[]double` | [out] Скалярное произведение a и b (см. примечание в исходнике) |

```c
void eraPvdpv ( double a [ 2 ] [ 3 ] , double b [ 2 ] [ 3 ] , double adb [ 2 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`eraPvdpv`](../astro.lm2#L789):**

```lm2
astro\erfa\eraPvdpv(input_a input_b input_adb)
```

**Реализация C:** [pvdpv.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvdpv.c&lang=ru#line-3)

Источник: [erfa.h:509](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-509) · [Адаптер LMX: astro.lm2:781](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-781) · [pvdpv.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvdpv.c&lang=ru#line-12) · [pvdpv.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvdpv.c&lang=ru#line-16) · [pvdpv.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvdpv.c&lang=ru#line-13)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_f30f3d104f504308"></a>
## `eraPvm`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pv` | `@[][3]double` | [in] Вектор положения и скорости |
| `r` | `@double` | [out] Модуль компоненты положения |
| `s` | `@double` | [out] Модуль компоненты скорости |

```c
void eraPvm ( double pv [ 2 ] [ 3 ] , double * r , double * s )
```

**Нативный результат:** `void`.

**Форма вызова [`eraPvm`](../astro.lm2#L813):**

```lm2
astro\erfa\eraPvm(input_pv input_r input_s)
```

**Реализация C:** [pvm.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvm.c&lang=ru#line-3)

Источник: [erfa.h:510](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-510) · [Адаптер LMX: astro.lm2:805](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-805) · [pvm.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvm.c&lang=ru#line-12) · [pvm.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvm.c&lang=ru#line-15) · [pvm.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvm.c&lang=ru#line-16)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_1650c429e91e1fce"></a>
## `eraPvmpv`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@[][3]double` | [in] Первый вектор положения и скорости |
| `b` | `@[][3]double` | [in] Второй вектор положения и скорости |
| `amb` | `@[][3]double` | [out] Разность a и b |

```c
void eraPvmpv ( double a [ 2 ] [ 3 ] , double b [ 2 ] [ 3 ] , double amb [ 2 ] [ 3 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`eraPvmpv`](../astro.lm2#L361):**

```lm2
astro\erfa\eraPvmpv(input_a input_b input_amb)
```

**Реализация C:** [pvmpv.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvmpv.c&lang=ru#line-3)

Источник: [erfa.h:511](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-511) · [Адаптер LMX: astro.lm2:353](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-353) · [pvmpv.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvmpv.c&lang=ru#line-12) · [pvmpv.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvmpv.c&lang=ru#line-16) · [pvmpv.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvmpv.c&lang=ru#line-13)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_fc091eb467fb53e6"></a>
## `eraPvppv`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@[][3]double` | [in] Первый вектор положения и скорости |
| `b` | `@[][3]double` | [in] Второй вектор положения и скорости |
| `apb` | `@[][3]double` | [out] Сумма a и b |

```c
void eraPvppv ( double a [ 2 ] [ 3 ] , double b [ 2 ] [ 3 ] , double apb [ 2 ] [ 3 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`eraPvppv`](../astro.lm2#L373):**

```lm2
astro\erfa\eraPvppv(input_a input_b input_apb)
```

**Реализация C:** [pvppv.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvppv.c&lang=ru#line-3)

Источник: [erfa.h:512](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-512) · [Адаптер LMX: astro.lm2:365](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-365) · [pvppv.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvppv.c&lang=ru#line-12) · [pvppv.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvppv.c&lang=ru#line-16) · [pvppv.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvppv.c&lang=ru#line-13)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_247e308844c15175"></a>
## `eraPvstar`

Astronomy/SpaceMotion

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pv` | `@[][3]double` | [in] Вектор положения и скорости (а.е., а.е./сут) |
| `ra` | `@double` | [out] Прямое восхождение (радианы) |
| `dec` | `@double` | [out] Склонение (радианы) |
| `pmr` | `@double` | [out] Собственное движение по прямому восхождению (рад/год) |
| `pmd` | `@double` | [out] Собственное движение по склонению (рад/год) |
| `px` | `@double` | [out] Параллакс (угловые секунды) |
| `rv` | `@double` | [out] Лучевая скорость (км/с, положительное значение означает удаление) |

**Тип результата LMX:** `int`.

```c
int eraPvstar ( double pv [ 2 ] [ 3 ] , double * ra , double * dec , double * pmr , double * pmd , double * px , double * rv )
```

**Нативный результат:** `int`.

**Форма вызова [`eraPvstar`](../astro.lm2#L836):**

```lm2
astro\erfa\eraPvstar(input_pv input_ra input_dec input_pmr input_pmd input_px input_rv)
```

**Реализация C:** [pvstar.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvstar.c&lang=ru#line-4)

Источник: [erfa.h:321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-321) · [Адаптер LMX: astro.lm2:818](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-818) · [erfa.h:322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-322) · [Адаптер LMX: astro.lm2:818](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-818) · [pvstar.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvstar.c&lang=ru#line-18) · [pvstar.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvstar.c&lang=ru#line-20) · [pvstar.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvstar.c&lang=ru#line-19) · [pvstar.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvstar.c&lang=ru#line-14) · [pvstar.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvstar.c&lang=ru#line-21) · [pvstar.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvstar.c&lang=ru#line-17) · [pvstar.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvstar.c&lang=ru#line-22)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_6f80fdd849af0442"></a>
## `eraPvtob`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `elong` | `double` | [in] Долгота (радианы, восточная долгота положительна, см. примечание 1 в исходнике) |
| `phi` | `double` | [in] Широта (геодезическая величина, радианы, см. примечание 1 в исходнике) |
| `height` | `double` | [in] Высота над опорным эллипсоидом (геодезическая величина, м) |
| `xp` | `double` | [in] Координаты полюса (радианы, см. примечание 2 в исходнике); 1-й параметр группы `xp, yp` |
| `yp` | `double` | [in] Координаты полюса (радианы, см. примечание 2 в исходнике); 2-й параметр группы `xp, yp` |
| `sp` | `double` | [in] Локатор s' земного промежуточного начала TIO (радианы, см. примечание 2 в исходнике) |
| `theta` | `double` | [in] Угол вращения Земли (радианы, см. примечание 3 в исходнике) |
| `pv` | `@[][3]double` | [out] Вектор положения и скорости (м, м/с, CIRS) |

```c
void eraPvtob ( double elong , double phi , double height , double xp , double yp , double sp , double theta , double pv [ 2 ] [ 3 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`eraPvtob`](../astro.lm2#L1914):**

```lm2
astro\erfa\eraPvtob(input_elong input_phi input_height input_xp input_yp input_sp input_theta input_pv)
```

**Реализация C:** [pvtob.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvtob.c&lang=ru#line-4)

Источник: [erfa.h:167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-167) · [Адаптер LMX: astro.lm2:1896](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1896) · [pvtob.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvtob.c&lang=ru#line-15) · [pvtob.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvtob.c&lang=ru#line-17) · [pvtob.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvtob.c&lang=ru#line-16) · [pvtob.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvtob.c&lang=ru#line-23) · [pvtob.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvtob.c&lang=ru#line-19) · [pvtob.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvtob.c&lang=ru#line-20) · [pvtob.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvtob.c&lang=ru#line-18)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_6255a08c7a492a19"></a>
## `eraPvu`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dt` | `double` | [in] Интервал времени |
| `pv` | `@[][3]double` | [in] Вектор положения и скорости |
| `upv` | `@[][3]double` | [out] Обновлённое положение p; скорость v сохранена |

```c
void eraPvu ( double dt , double pv [ 2 ] [ 3 ] , double upv [ 2 ] [ 3 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`eraPvu`](../astro.lm2#L1124):**

```lm2
astro\erfa\eraPvu(input_dt input_pv input_upv)
```

**Реализация C:** [pvu.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvu.c&lang=ru#line-3)

Источник: [erfa.h:513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-513) · [Адаптер LMX: astro.lm2:1116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1116) · [pvu.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvu.c&lang=ru#line-12) · [pvu.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvu.c&lang=ru#line-13) · [pvu.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvu.c&lang=ru#line-16)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_173cbac2f675ecbe"></a>
## `eraPvup`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dt` | `double` | [in] Интервал времени |
| `pv` | `@[][3]double` | [in] Вектор положения и скорости |
| `p` | `@[]double` | [out] Вектор положения |

```c
void eraPvup ( double dt , double pv [ 2 ] [ 3 ] , double p [ 3 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`eraPvup`](../astro.lm2#L1149):**

```lm2
astro\erfa\eraPvup(input_dt input_pv input_p)
```

**Реализация C:** [pvup.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvup.c&lang=ru#line-3)

Источник: [erfa.h:514](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-514) · [Адаптер LMX: astro.lm2:1141](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1141) · [pvup.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvup.c&lang=ru#line-12) · [pvup.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvup.c&lang=ru#line-16) · [pvup.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvup.c&lang=ru#line-13)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_62a289c32c42fc7f"></a>
## `eraPvxpv`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@[][3]double` | [in] Первый вектор положения и скорости |
| `b` | `@[][3]double` | [in] Второй вектор положения и скорости |
| `axb` | `@[][3]double` | [out] Векторное произведение a и b |

```c
void eraPvxpv ( double a [ 2 ] [ 3 ] , double b [ 2 ] [ 3 ] , double axb [ 2 ] [ 3 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`eraPvxpv`](../astro.lm2#L385):**

```lm2
astro\erfa\eraPvxpv(input_a input_b input_axb)
```

**Реализация C:** [pvxpv.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvxpv.c&lang=ru#line-3)

Источник: [erfa.h:515](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-515) · [Адаптер LMX: astro.lm2:377](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-377) · [pvxpv.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvxpv.c&lang=ru#line-12) · [pvxpv.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvxpv.c&lang=ru#line-16) · [pvxpv.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvxpv.c&lang=ru#line-13)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_914b5519b824f9c3"></a>
## `eraPxp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@[]double` | [in] Первый вектор положения |
| `b` | `@[]double` | [in] Второй вектор положения |
| `axb` | `@[]double` | [out] Векторное произведение a и b |

```c
void eraPxp ( double a [ 3 ] , double b [ 3 ] , double axb [ 3 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`eraPxp`](../astro.lm2#L488):**

```lm2
astro\erfa\eraPxp(input_a input_b input_axb)
```

**Реализация C:** [pxp.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpxp.c&lang=ru#line-3)

Источник: [erfa.h:516](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-516) · [Адаптер LMX: astro.lm2:480](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-480) · [pxp.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpxp.c&lang=ru#line-12) · [pxp.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpxp.c&lang=ru#line-16) · [pxp.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpxp.c&lang=ru#line-13)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_b00c1b2a57321d9b"></a>
## `eraRefco`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `phpa` | `double` | [in] Давление в месте наблюдения (гПа = миллибар) |
| `tc` | `double` | [in] Температура воздуха в месте наблюдения (°C) |
| `rh` | `double` | [in] Относительная влажность в месте наблюдения (диапазон 0–1) |
| `wl` | `double` | [in] Длина волны (мкм) |
| `refa` | `@double` | [out] Коэффициент при tan Z (радианы) |
| `refb` | `@double` | [out] Коэффициент при tan^3 Z (радианы) |

```c
void eraRefco ( double phpa , double tc , double rh , double wl , double * refa , double * refb )
```

**Нативный результат:** `void`.

**Форма вызова [`eraRefco`](../astro.lm2#L2647):**

```lm2
astro\erfa\eraRefco(input_phpa input_tc input_rh input_wl input_refa input_refb)
```

**Реализация C:** [refco.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frefco.c&lang=ru#line-4)

Источник: [erfa.h:169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-169) · [Адаптер LMX: astro.lm2:2633](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2633) · [refco.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frefco.c&lang=ru#line-19) · [refco.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frefco.c&lang=ru#line-25) · [refco.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frefco.c&lang=ru#line-26) · [refco.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frefco.c&lang=ru#line-21) · [refco.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frefco.c&lang=ru#line-20) · [refco.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frefco.c&lang=ru#line-22)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_0003c13aa1446c24"></a>
## `eraRm2v`

VectorMatrix/RotationVectors

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@[][3]double` | [in] матрица вращения |
| `w` | `@[]double` | [out] Вектор вращения (см. примечание 1 в исходнике) |

```c
void eraRm2v ( double r [ 3 ] [ 3 ] , double w [ 3 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`eraRm2v`](../astro.lm2#L915):**

```lm2
astro\erfa\eraRm2v(input_r input_w)
```

**Реализация C:** [rm2v.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frm2v.c&lang=ru#line-3)

Источник: [erfa.h:480](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-480) · [Адаптер LMX: astro.lm2:908](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-908) · [erfa.h:481](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-481) · [Адаптер LMX: astro.lm2:908](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-908) · [rm2v.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frm2v.c&lang=ru#line-12) · [rm2v.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frm2v.c&lang=ru#line-15)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_1aad26e2bf9fe3b5"></a>
## `eraRv2m`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `w` | `@[]double` | [in] Вектор вращения (см. примечание 1 в исходнике) |
| `r` | `@[][3]double` | [out] матрица вращения |

```c
void eraRv2m ( double w [ 3 ] , double r [ 3 ] [ 3 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`eraRv2m`](../astro.lm2#L1005):**

```lm2
astro\erfa\eraRv2m(input_w input_r)
```

**Реализация C:** [rv2m.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frv2m.c&lang=ru#line-3)

Источник: [erfa.h:482](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-482) · [Адаптер LMX: astro.lm2:999](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-999) · [rv2m.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frv2m.c&lang=ru#line-15) · [rv2m.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frv2m.c&lang=ru#line-12)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_ffafccf0aa489ca5"></a>
## `eraRx`

VectorMatrix/BuildRotations

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `phi` | `double` | [in] Угол (радианы) |
| `r` | `@[][3]double` | [in,out] Матрица с применённым поворотом |

```c
void eraRx ( double phi , double r [ 3 ] [ 3 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`eraRx`](../astro.lm2#L1191):**

```lm2
astro\erfa\eraRx(input_phi input_r)
```

**Реализация C:** [rx.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frx.c&lang=ru#line-3)

Источник: [erfa.h:452](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-452) · [Адаптер LMX: astro.lm2:1184](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1184) · [erfa.h:453](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-453) · [Адаптер LMX: astro.lm2:1184](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1184) · [rx.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frx.c&lang=ru#line-12) · [rx.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frx.c&lang=ru#line-15)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_13a0b2a5781299af"></a>
## `eraRxp`

VectorMatrix/MatrixVectorProducts

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@[][3]double` | [in] Матрица поворота |
| `p` | `@[]double` | [in] Вектор положения |
| `rp` | `@[]double` | [out] Произведение матрицы r на вектор положения p |

```c
void eraRxp ( double r [ 3 ] [ 3 ] , double p [ 3 ] , double rp [ 3 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`eraRxp`](../astro.lm2#L929):**

```lm2
astro\erfa\eraRxp(input_r input_p input_rp)
```

**Реализация C:** [rxp.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frxp.c&lang=ru#line-3)

Источник: [erfa.h:474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-474) · [Адаптер LMX: astro.lm2:920](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-920) · [erfa.h:475](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-475) · [Адаптер LMX: astro.lm2:920](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-920) · [rxp.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frxp.c&lang=ru#line-13) · [rxp.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frxp.c&lang=ru#line-12) · [rxp.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frxp.c&lang=ru#line-16)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_d4b1dfb196dac001"></a>
## `eraRxpv`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@[][3]double` | [in] Матрица поворота |
| `pv` | `@[][3]double` | [in] Вектор положения и скорости |
| `rpv` | `@[][3]double` | [out] Результат применения матрицы r к вектору положения и скорости pv |

```c
void eraRxpv ( double r [ 3 ] [ 3 ] , double pv [ 2 ] [ 3 ] , double rpv [ 2 ] [ 3 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`eraRxpv`](../astro.lm2#L881):**

```lm2
astro\erfa\eraRxpv(input_r input_pv input_rpv)
```

**Реализация C:** [rxpv.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frxpv.c&lang=ru#line-3)

Источник: [erfa.h:476](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-476) · [Адаптер LMX: astro.lm2:873](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-873) · [rxpv.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frxpv.c&lang=ru#line-13) · [rxpv.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frxpv.c&lang=ru#line-12) · [rxpv.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frxpv.c&lang=ru#line-16)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_9d724135dc16fb82"></a>
## `eraRxr`

VectorMatrix/MatrixOps

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@[][3]double` | [in] Первая матрица поворота |
| `b` | `@[][3]double` | [in] Вторая матрица поворота |
| `atb` | `@[][3]double` | [out] Произведение a и b |

```c
void eraRxr ( double a [ 3 ] [ 3 ] , double b [ 3 ] [ 3 ] , double atb [ 3 ] [ 3 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`eraRxr`](../astro.lm2#L417):**

```lm2
astro\erfa\eraRxr(input_a input_b input_atb)
```

**Реализация C:** [rxr.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frxr.c&lang=ru#line-3)

Источник: [erfa.h:470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-470) · [Адаптер LMX: astro.lm2:408](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-408) · [erfa.h:471](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-471) · [Адаптер LMX: astro.lm2:408](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-408) · [rxr.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frxr.c&lang=ru#line-12) · [rxr.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frxr.c&lang=ru#line-16) · [rxr.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frxr.c&lang=ru#line-13)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_2878fa4197ef9687"></a>
## `eraRy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `theta` | `double` | [in] Угол (радианы) |
| `r` | `@[][3]double` | [in,out] Матрица с применённым поворотом |

```c
void eraRy ( double theta , double r [ 3 ] [ 3 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`eraRy`](../astro.lm2#L1211):**

```lm2
astro\erfa\eraRy(input_theta input_r)
```

**Реализация C:** [ry.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fry.c&lang=ru#line-3)

Источник: [erfa.h:454](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-454) · [Адаптер LMX: astro.lm2:1205](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1205) · [ry.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fry.c&lang=ru#line-15) · [ry.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fry.c&lang=ru#line-12)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_7af55ce6e6145a79"></a>
## `eraRz`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `psi` | `double` | [in] Угол (радианы) |
| `r` | `@[][3]double` | [in,out] Матрица с применённым поворотом |

```c
void eraRz ( double psi , double r [ 3 ] [ 3 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`eraRz`](../astro.lm2#L1201):**

```lm2
astro\erfa\eraRz(input_psi input_r)
```

**Реализация C:** [rz.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frz.c&lang=ru#line-3)

Источник: [erfa.h:455](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-455) · [Адаптер LMX: astro.lm2:1195](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1195) · [rz.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frz.c&lang=ru#line-12) · [rz.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frz.c&lang=ru#line-15)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_621d64311cdf694a"></a>
## `eraS00`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `date1` | `double` | [in] Первая часть юлианской даты по шкале TT; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |
| `date2` | `double` | [in] Вторая часть юлианской даты по шкале TT; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |
| `x` | `double` | [in] Координаты небесного промежуточного полюса CIP (см. примечание 3 в исходнике); 1-й параметр группы `x, y` |
| `y` | `double` | [in] Координаты небесного промежуточного полюса CIP (см. примечание 3 в исходнике); 2-й параметр группы `x, y` |

**Тип результата LMX:** `double`.

```c
double eraS00 ( double date1 , double date2 , double x , double y )
```

**Нативный результат:** `double`.

**Форма вызова [`eraS00`](../astro.lm2#L167):**

```lm2
astro\erfa\eraS00(input_date1 input_date2 input_x input_y)
```

**Реализация C:** [s00.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs00.c&lang=ru#line-4)

Источник: [erfa.h:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-289) · [Адаптер LMX: astro.lm2:156](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-156) · [s00.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs00.c&lang=ru#line-15) · [s00.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs00.c&lang=ru#line-16)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_0afe551e5626306b"></a>
## `eraS00a`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `date1` | `double` | [in] Первая часть юлианской даты по шкале TT; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |
| `date2` | `double` | [in] Вторая часть юлианской даты по шкале TT; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |

**Тип результата LMX:** `double`.

```c
double eraS00a ( double date1 , double date2 )
```

**Нативный результат:** `double`.

**Форма вызова [`eraS00a`](../astro.lm2#L99):**

```lm2
astro\erfa\eraS00a(input_date1 input_date2)
```

<a id="worked-capi_0afe551e5626306b"></a>
**Пример на LMX · `eraS00a`**

Передадим юлианскую дату эпохи J2000.0 двумя частями.

```lm2
double: day := 2451545.0
double: fraction := 0.0
double: measured := astro\erfa\eraS00a(day fraction)
```

Для другого времени того же дня достаточно изменить дробную часть даты.

**Реализация C:** [s00a.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs00a.c&lang=ru#line-3)

Источник: [erfa.h:290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-290) · [Адаптер LMX: astro.lm2:44](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-44) · [s00a.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs00a.c&lang=ru#line-14)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_3ff6f16c46bab0df"></a>
## `eraS00b`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `date1` | `double` | [in] Первая часть юлианской даты по шкале TT; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |
| `date2` | `double` | [in] Вторая часть юлианской даты по шкале TT; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |

**Тип результата LMX:** `double`.

```c
double eraS00b ( double date1 , double date2 )
```

**Нативный результат:** `double`.

**Форма вызова [`eraS00b`](../astro.lm2#L105):**

```lm2
astro\erfa\eraS00b(input_date1 input_date2)
```

**Реализация C:** [s00b.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs00b.c&lang=ru#line-3)

Источник: [erfa.h:291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-291) · [Адаптер LMX: astro.lm2:44](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-44) · [s00b.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs00b.c&lang=ru#line-14)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_7dfbcb94d5e76607"></a>
## `eraS06`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `date1` | `double` | [in] Первая часть юлианской даты по шкале TT; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |
| `date2` | `double` | [in] Вторая часть юлианской даты по шкале TT; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |
| `x` | `double` | [in] Координаты небесного промежуточного полюса CIP (см. примечание 3 в исходнике); 1-й параметр группы `x, y` |
| `y` | `double` | [in] Координаты небесного промежуточного полюса CIP (см. примечание 3 в исходнике); 2-й параметр группы `x, y` |

**Тип результата LMX:** `double`.

```c
double eraS06 ( double date1 , double date2 , double x , double y )
```

**Нативный результат:** `double`.

**Форма вызова [`eraS06`](../astro.lm2#L175):**

```lm2
astro\erfa\eraS06(input_date1 input_date2 input_x input_y)
```

**Реализация C:** [s06.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs06.c&lang=ru#line-4)

Источник: [erfa.h:292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-292) · [Адаптер LMX: astro.lm2:156](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-156) · [s06.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs06.c&lang=ru#line-15) · [s06.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs06.c&lang=ru#line-16)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_0ca2aeb745da2c50"></a>
## `eraS06a`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `date1` | `double` | [in] Первая часть юлианской даты по шкале TT; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |
| `date2` | `double` | [in] Вторая часть юлианской даты по шкале TT; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |

**Тип результата LMX:** `double`.

```c
double eraS06a ( double date1 , double date2 )
```

**Нативный результат:** `double`.

**Форма вызова [`eraS06a`](../astro.lm2#L111):**

```lm2
astro\erfa\eraS06a(input_date1 input_date2)
```

**Реализация C:** [s06a.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs06a.c&lang=ru#line-3)

Источник: [erfa.h:293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-293) · [Адаптер LMX: astro.lm2:44](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-44) · [s06a.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs06a.c&lang=ru#line-14)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_00e949a4d10d7562"></a>
## `eraS2c`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `theta` | `double` | [in] Угол долготы (радианы) |
| `phi` | `double` | [in] Угол широты (радианы) |
| `c` | `@[]double` | [out] Направляющие косинусы |

```c
void eraS2c ( double theta , double phi , double c [ 3 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`eraS2c`](../astro.lm2#L1625):**

```lm2
astro\erfa\eraS2c(input_theta input_phi input_c)
```

**Реализация C:** [s2c.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs2c.c&lang=ru#line-3)

Источник: [erfa.h:496](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-496) · [Адаптер LMX: astro.lm2:1617](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1617) · [s2c.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs2c.c&lang=ru#line-16) · [s2c.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs2c.c&lang=ru#line-13) · [s2c.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs2c.c&lang=ru#line-12)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_3c83e5d66dd6caa0"></a>
## `eraS2p`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `theta` | `double` | [in] Угол долготы (радианы) |
| `phi` | `double` | [in] Угол широты (радианы) |
| `r` | `double` | [in] Радиальное расстояние |
| `p` | `@[]double` | [out] Декартовы координаты |

```c
void eraS2p ( double theta , double phi , double r , double p [ 3 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`eraS2p`](../astro.lm2#L1736):**

```lm2
astro\erfa\eraS2p(input_theta input_phi input_r input_p)
```

**Реализация C:** [s2p.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs2p.c&lang=ru#line-3)

Источник: [erfa.h:497](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-497) · [Адаптер LMX: astro.lm2:1726](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1726) · [s2p.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs2p.c&lang=ru#line-17) · [s2p.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs2p.c&lang=ru#line-13) · [s2p.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs2p.c&lang=ru#line-14) · [s2p.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs2p.c&lang=ru#line-12)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_b60d234589f2793a"></a>
## `eraS2pv`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `theta` | `double` | [in] Угол долготы (радианы) |
| `phi` | `double` | [in] Угол широты (радианы) |
| `r` | `double` | [in] Радиальное расстояние |
| `td` | `double` | [in] Скорость изменения theta |
| `pd` | `double` | [in] Скорость изменения phi |
| `rd` | `double` | [in] Скорость изменения r |
| `pv` | `@[][3]double` | [out] Вектор положения и скорости |

```c
void eraS2pv ( double theta , double phi , double r , double td , double pd , double rd , double pv [ 2 ] [ 3 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`eraS2pv`](../astro.lm2#L1848):**

```lm2
astro\erfa\eraS2pv(input_theta input_phi input_r input_td input_pd input_rd input_pv)
```

**Реализация C:** [s2pv.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs2pv.c&lang=ru#line-3)

Источник: [erfa.h:498](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-498) · [Адаптер LMX: astro.lm2:1832](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1832) · [s2pv.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs2pv.c&lang=ru#line-18) · [s2pv.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs2pv.c&lang=ru#line-15) · [s2pv.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs2pv.c&lang=ru#line-22) · [s2pv.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs2pv.c&lang=ru#line-16) · [s2pv.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs2pv.c&lang=ru#line-19) · [s2pv.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs2pv.c&lang=ru#line-17) · [s2pv.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs2pv.c&lang=ru#line-14)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_42e45fe6f38ba8f1"></a>
## `eraS2xpv`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s1` | `double` | [in] Скалярный множитель для компоненты положения |
| `s2` | `double` | [in] Скалярный множитель для компоненты скорости |
| `pv` | `@[][3]double` | [in] Вектор положения и скорости |
| `spv` | `@[][3]double` | [out] Вектор положения и скорости: p умножен на s1, v умножен на s2 |

```c
void eraS2xpv ( double s1 , double s2 , double pv [ 2 ] [ 3 ] , double spv [ 2 ] [ 3 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`eraS2xpv`](../astro.lm2#L1329):**

```lm2
astro\erfa\eraS2xpv(input_s1 input_s2 input_pv input_spv)
```

**Реализация C:** [s2xpv.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs2xpv.c&lang=ru#line-3)

Источник: [erfa.h:517](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-517) · [Адаптер LMX: astro.lm2:1319](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1319) · [s2xpv.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs2xpv.c&lang=ru#line-14) · [s2xpv.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs2xpv.c&lang=ru#line-12) · [s2xpv.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs2xpv.c&lang=ru#line-13) · [s2xpv.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs2xpv.c&lang=ru#line-17)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_790e032e5187fc2c"></a>
## `eraSepp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@[]double` | [in] Первый вектор положения (не обязательно единичной длины) |
| `b` | `@[]double` | [in] Второй вектор положения (не обязательно единичной длины) |

**Тип результата LMX:** `double`.

```c
double eraSepp ( double a [ 3 ] , double b [ 3 ] )
```

**Нативный результат:** `double`.

**Форма вызова [`eraSepp`](../astro.lm2#L513):**

```lm2
astro\erfa\eraSepp(input_a input_b)
```

**Реализация C:** [sepp.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fsepp.c&lang=ru#line-3)

Источник: [erfa.h:487](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-487) · [Адаптер LMX: astro.lm2:492](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-492) · [sepp.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fsepp.c&lang=ru#line-12) · [sepp.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fsepp.c&lang=ru#line-13)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_72017a131272651b"></a>
## `eraSeps`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `al` | `double` | [in] Первая долгота (радианы) |
| `ap` | `double` | [in] Первая широта (радианы) |
| `bl` | `double` | [in] Вторая долгота (радианы) |
| `bp` | `double` | [in] Вторая широта (радианы) |

**Тип результата LMX:** `double`.

```c
double eraSeps ( double al , double ap , double bl , double bp )
```

**Нативный результат:** `double`.

**Форма вызова [`eraSeps`](../astro.lm2#L40):**

```lm2
astro\erfa\eraSeps(input_al input_ap input_bl input_bp)
```

**Реализация C:** [seps.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fseps.c&lang=ru#line-3)

Источник: [erfa.h:488](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-488) · [Адаптер LMX: astro.lm2:21](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-21) · [seps.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fseps.c&lang=ru#line-12) · [seps.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fseps.c&lang=ru#line-13) · [seps.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fseps.c&lang=ru#line-14) · [seps.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fseps.c&lang=ru#line-15)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_ad160e1e554f91c6"></a>
## `eraSetLeapSeconds`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `leapseconds` | `@eraLEAPSECOND` | [in] Массив записей с годом, месяцем и разностью TAI − UTC |
| `count` | `int` | [in] Число записей. При значении <= 0 таблица сбрасывается к встроенной версии. |

```c
void eraSetLeapSeconds ( eraLEAPSECOND * leapseconds , int count )
```

**Нативный результат:** `void`.

**Форма вызова [`eraSetLeapSeconds`](../astro.lm2#L3765):**

```lm2
astro\erfa\eraSetLeapSeconds(input_leapseconds input_count)
```

**Реализация C:** [erfadatextra.c:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfadatextra.c&lang=ru#line-49)

Источник: [erfaextra.h:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaextra.h&lang=ru#line-75) · [Адаптер LMX: astro.lm2:3759](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3759) · [erfadatextra.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfadatextra.c&lang=ru#line-55) · [erfadatextra.c:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfadatextra.c&lang=ru#line-54)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_829cb52971946b97"></a>
## `eraSofaVersion`

* Возвращает соответствующую версию SOFA, * как определено в configure.ac * в строковом format.

### Аргументы

Без аргументов.

**Тип результата LMX:** `const: @char`.

```c
const char * eraSofaVersion ( void )
```

**Нативный результат:** `const char *`.

**Форма вызова [`eraSofaVersion`](../astro.lm2#L3775):**

```lm2
astro\erfa\eraSofaVersion()
```

**Реализация C:** [erfaversion.c:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaversion.c&lang=ru#line-40)

Источник: [erfaextra.h:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaextra.h&lang=ru#line-57) · [Адаптер LMX: astro.lm2:3769](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3769) · [erfaextra.h:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaextra.h&lang=ru#line-62) · [Адаптер LMX: astro.lm2:3769](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3769)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_ad401db7ee77dc28"></a>
## `eraSp00`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `date1` | `double` | [in] Первая часть юлианской даты по шкале TT; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |
| `date2` | `double` | [in] Вторая часть юлианской даты по шкале TT; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |

**Тип результата LMX:** `double`.

```c
double eraSp00 ( double date1 , double date2 )
```

**Нативный результат:** `double`.

**Форма вызова [`eraSp00`](../astro.lm2#L117):**

```lm2
astro\erfa\eraSp00(input_date1 input_date2)
```

**Реализация C:** [sp00.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fsp00.c&lang=ru#line-4)

Источник: [erfa.h:294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-294) · [Адаптер LMX: astro.lm2:44](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-44) · [sp00.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fsp00.c&lang=ru#line-14)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_03ba7de34033ed33"></a>
## `eraStarpm`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ra1` | `double` | [in] Прямое восхождение на исходную эпоху (радианы) |
| `dec1` | `double` | [in] Склонение на исходную эпоху (радианы) |
| `pmr1` | `double` | [in] Собственное движение по прямому восхождению на исходную эпоху (рад/год) |
| `pmd1` | `double` | [in] Собственное движение по склонению на исходную эпоху (рад/год) |
| `px1` | `double` | [in] Параллакс на исходную эпоху (угловые секунды) |
| `rv1` | `double` | [in] Лучевая скорость на исходную эпоху (км/с, положительное значение означает удаление) |
| `ep1a` | `double` | [in] Часть A исходной эпохи (см. примечание 1 в исходнике) |
| `ep1b` | `double` | [in] Часть B исходной эпохи (см. примечание 1 в исходнике) |
| `ep2a` | `double` | [in] Часть A конечной эпохи (см. примечание 1 в исходнике) |
| `ep2b` | `double` | [in] Часть B конечной эпохи (см. примечание 1 в исходнике) |
| `ra2` | `@double` | [out] Прямое восхождение на конечную эпоху (радианы) |
| `dec2` | `@double` | [out] Склонение на конечную эпоху (радианы) |
| `pmr2` | `@double` | [out] Собственное движение по прямому восхождению на конечную эпоху (рад/год) |
| `pmd2` | `@double` | [out] Собственное движение по склонению на конечную эпоху (рад/год) |
| `px2` | `@double` | [out] Параллакс на конечную эпоху (угловые секунды) |
| `rv2` | `@double` | [out] Лучевая скорость на конечную эпоху (км/с, положительное значение означает удаление) |

**Тип результата LMX:** `int`.

```c
int eraStarpm ( double ra1 , double dec1 , double pmr1 , double pmd1 , double px1 , double rv1 , double ep1a , double ep1b , double ep2a , double ep2b , double * ra2 , double * dec2 , double * pmr2 , double * pmd2 , double * px2 , double * rv2 )
```

**Нативный результат:** `int`.

**Форма вызова [`eraStarpm`](../astro.lm2#L2048):**

```lm2
astro\erfa\eraStarpm(input_ra1 input_dec1 input_pmr1 input_pmd1 input_px1 input_rv1 input_ep1a input_ep1b input_ep2a input_ep2b input_ra2 input_dec2 input_pmr2 input_pmd2 input_px2 input_rv2)
```

**Реализация C:** [starpm.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fstarpm.c&lang=ru#line-4)

Источник: [erfa.h:359](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-359) · [Адаптер LMX: astro.lm2:1993](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1993) · [starpm.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fstarpm.c&lang=ru#line-18) · [starpm.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fstarpm.c&lang=ru#line-30) · [starpm.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fstarpm.c&lang=ru#line-23) · [starpm.c:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fstarpm.c&lang=ru#line-24) · [starpm.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fstarpm.c&lang=ru#line-25) · [starpm.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fstarpm.c&lang=ru#line-26) · [starpm.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fstarpm.c&lang=ru#line-20) · [starpm.c:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fstarpm.c&lang=ru#line-32) · [starpm.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fstarpm.c&lang=ru#line-19) · [starpm.c:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fstarpm.c&lang=ru#line-31) · [starpm.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fstarpm.c&lang=ru#line-21) · [starpm.c:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fstarpm.c&lang=ru#line-33) · [starpm.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fstarpm.c&lang=ru#line-17) · [starpm.c:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fstarpm.c&lang=ru#line-29) · [starpm.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fstarpm.c&lang=ru#line-22) · [starpm.c:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fstarpm.c&lang=ru#line-34)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_e1de34387e2598da"></a>
## `eraStarpv`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ra` | `double` | [in] Прямое восхождение (радианы) |
| `dec` | `double` | [in] Склонение (радианы) |
| `pmr` | `double` | [in] Собственное движение по прямому восхождению (рад/год) |
| `pmd` | `double` | [in] Собственное движение по склонению (рад/год) |
| `px` | `double` | [in] Параллакс (угловые секунды) |
| `rv` | `double` | [in] Лучевая скорость (км/с, положительное значение означает удаление) |
| `pv` | `@[][3]double` | [out] Вектор положения и скорости (а.е., а.е./сут) |

**Тип результата LMX:** `int`.

```c
int eraStarpv ( double ra , double dec , double pmr , double pmd , double px , double rv , double pv [ 2 ] [ 3 ] )
```

**Нативный результат:** `int`.

**Форма вызова [`eraStarpv`](../astro.lm2#L1828):**

```lm2
astro\erfa\eraStarpv(input_ra input_dec input_pmr input_pmd input_px input_rv input_pv)
```

**Реализация C:** [starpv.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fstarpv.c&lang=ru#line-4)

Источник: [erfa.h:324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-324) · [Адаптер LMX: astro.lm2:1811](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1811) · [starpv.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fstarpv.c&lang=ru#line-16) · [starpv.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fstarpv.c&lang=ru#line-18) · [starpv.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fstarpv.c&lang=ru#line-17) · [starpv.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fstarpv.c&lang=ru#line-23) · [starpv.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fstarpv.c&lang=ru#line-19) · [starpv.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fstarpv.c&lang=ru#line-15) · [starpv.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fstarpv.c&lang=ru#line-20)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_3e7ffb75bee67400"></a>
## `eraSxp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `double` | [in] Скаляр |
| `p` | `@[]double` | [in] Вектор положения |
| `sp` | `@[]double` | [out] Вектор положения p, умноженный на скаляр s |

```c
void eraSxp ( double s , double p [ 3 ] , double sp [ 3 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`eraSxp`](../astro.lm2#L1245):**

```lm2
astro\erfa\eraSxp(input_s input_p input_sp)
```

**Реализация C:** [sxp.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fsxp.c&lang=ru#line-3)

Источник: [erfa.h:518](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-518) · [Адаптер LMX: astro.lm2:1237](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1237) · [sxp.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fsxp.c&lang=ru#line-13) · [sxp.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fsxp.c&lang=ru#line-12) · [sxp.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fsxp.c&lang=ru#line-16)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_013c165b836e2c08"></a>
## `eraSxpv`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `double` | [in] Скаляр |
| `pv` | `@[][3]double` | [in] Вектор положения и скорости |
| `spv` | `@[][3]double` | [out] Вектор положения и скорости pv, умноженный на скаляр s |

```c
void eraSxpv ( double s , double pv [ 2 ] [ 3 ] , double spv [ 2 ] [ 3 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`eraSxpv`](../astro.lm2#L1136):**

```lm2
astro\erfa\eraSxpv(input_s input_pv input_spv)
```

**Реализация C:** [sxpv.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fsxpv.c&lang=ru#line-3)

Источник: [erfa.h:519](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-519) · [Адаптер LMX: astro.lm2:1128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1128) · [sxpv.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fsxpv.c&lang=ru#line-13) · [sxpv.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fsxpv.c&lang=ru#line-12) · [sxpv.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fsxpv.c&lang=ru#line-16)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_720b0ecd03d398dd"></a>
## `eraTaitt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tai1` | `double` | [in] Первая часть юлианской даты по шкале TAI; полная дата равна `tai1 + tai2`. |
| `tai2` | `double` | [in] Вторая часть юлианской даты по шкале TAI; полная дата равна `tai1 + tai2`. |
| `tt1` | `@double` | [out] Первая часть юлианской даты по шкале TT; полная дата равна `tt1 + tt2`. |
| `tt2` | `@double` | [out] Вторая часть юлианской даты по шкале TT; полная дата равна `tt1 + tt2`. |

**Тип результата LMX:** `int`.

```c
int eraTaitt ( double tai1 , double tai2 , double * tt1 , double * tt2 )
```

**Нативный результат:** `int`.

**Форма вызова [`eraTaitt`](../astro.lm2#L3143):**

```lm2
astro\erfa\eraTaitt(input_tai1 input_tai2 input_tt1 input_tt2)
```

**Реализация C:** [taitt.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftaitt.c&lang=ru#line-4)

Источник: [erfa.h:398](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-398) · [Адаптер LMX: astro.lm2:3132](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3132) · [taitt.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftaitt.c&lang=ru#line-14) · [taitt.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftaitt.c&lang=ru#line-17)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_69e08451d8750d34"></a>
## `eraTaiut1`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tai1` | `double` | [in] Первая часть юлианской даты по шкале TAI; полная дата равна `tai1 + tai2`. |
| `tai2` | `double` | [in] Вторая часть юлианской даты по шкале TAI; полная дата равна `tai1 + tai2`. |
| `dta` | `double` | [in] Разность UT1 − TAI в секундах |
| `ut11` | `@double` | [out] Первая часть юлианской даты по шкале UT1; полная дата равна `ut11 + ut12`. |
| `ut12` | `@double` | [out] Вторая часть юлианской даты по шкале UT1; полная дата равна `ut11 + ut12`. |

**Тип результата LMX:** `int`.

```c
int eraTaiut1 ( double tai1 , double tai2 , double dta , double * ut11 , double * ut12 )
```

**Нативный результат:** `int`.

**Форма вызова [`eraTaiut1`](../astro.lm2#L2874):**

```lm2
astro\erfa\eraTaiut1(input_tai1 input_tai2 input_dta input_ut11 input_ut12)
```

**Реализация C:** [taiut1.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftaiut1.c&lang=ru#line-4)

Источник: [erfa.h:399](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-399) · [Адаптер LMX: astro.lm2:2861](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2861) · [taiut1.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftaiut1.c&lang=ru#line-16) · [taiut1.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftaiut1.c&lang=ru#line-15) · [taiut1.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftaiut1.c&lang=ru#line-19)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_da4fad6d481de084"></a>
## `eraTaiutc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tai1` | `double` | [in] Первая часть юлианской даты по шкале TAI; полная дата равна `tai1 + tai2`. (см. примечание 1 в исходнике) |
| `tai2` | `double` | [in] Вторая часть юлианской даты по шкале TAI; полная дата равна `tai1 + tai2`. (см. примечание 1 в исходнике) |
| `utc1` | `@double` | [out] Первая часть квазиюлианской даты по шкале UTC; полная дата равна `utc1 + utc2`. (см. примечания 1-3 в исходнике) |
| `utc2` | `@double` | [out] Вторая часть квазиюлианской даты по шкале UTC; полная дата равна `utc1 + utc2`. (см. примечания 1-3 в исходнике) |

**Тип результата LMX:** `int`.

```c
int eraTaiutc ( double tai1 , double tai2 , double * utc1 , double * utc2 )
```

**Нативный результат:** `int`.

**Форма вызова [`eraTaiutc`](../astro.lm2#L3158):**

```lm2
astro\erfa\eraTaiutc(input_tai1 input_tai2 input_utc1 input_utc2)
```

**Реализация C:** [taiutc.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftaiutc.c&lang=ru#line-3)

Источник: [erfa.h:401](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-401) · [Адаптер LMX: astro.lm2:3147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3147) · [taiutc.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftaiutc.c&lang=ru#line-13) · [taiutc.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftaiutc.c&lang=ru#line-16)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_2bf88bd9a8ffa433"></a>
## `eraTcbtdb`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tcb1` | `double` | [in] Первая часть юлианской даты по шкале TCB; полная дата равна `tcb1 + tcb2`. |
| `tcb2` | `double` | [in] Вторая часть юлианской даты по шкале TCB; полная дата равна `tcb1 + tcb2`. |
| `tdb1` | `@double` | [out] Первая часть юлианской даты по шкале TDB; полная дата равна `tdb1 + tdb2`. |
| `tdb2` | `@double` | [out] Вторая часть юлианской даты по шкале TDB; полная дата равна `tdb1 + tdb2`. |

**Тип результата LMX:** `int`.

```c
int eraTcbtdb ( double tcb1 , double tcb2 , double * tdb1 , double * tdb2 )
```

**Нативный результат:** `int`.

**Форма вызова [`eraTcbtdb`](../astro.lm2#L3173):**

```lm2
astro\erfa\eraTcbtdb(input_tcb1 input_tcb2 input_tdb1 input_tdb2)
```

**Реализация C:** [tcbtdb.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftcbtdb.c&lang=ru#line-4)

Источник: [erfa.h:402](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-402) · [Адаптер LMX: astro.lm2:3162](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3162) · [tcbtdb.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftcbtdb.c&lang=ru#line-14) · [tcbtdb.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftcbtdb.c&lang=ru#line-17)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_100cca20ceb1c1db"></a>
## `eraTcgtt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tcg1` | `double` | [in] Первая часть юлианской даты по шкале TCG; полная дата равна `tcg1 + tcg2`. |
| `tcg2` | `double` | [in] Вторая часть юлианской даты по шкале TCG; полная дата равна `tcg1 + tcg2`. |
| `tt1` | `@double` | [out] Первая часть юлианской даты по шкале TT; полная дата равна `tt1 + tt2`. |
| `tt2` | `@double` | [out] Вторая часть юлианской даты по шкале TT; полная дата равна `tt1 + tt2`. |

**Тип результата LMX:** `int`.

```c
int eraTcgtt ( double tcg1 , double tcg2 , double * tt1 , double * tt2 )
```

**Нативный результат:** `int`.

**Форма вызова [`eraTcgtt`](../astro.lm2#L3188):**

```lm2
astro\erfa\eraTcgtt(input_tcg1 input_tcg2 input_tt1 input_tt2)
```

**Реализация C:** [tcgtt.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftcgtt.c&lang=ru#line-4)

Источник: [erfa.h:403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-403) · [Адаптер LMX: astro.lm2:3177](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3177) · [tcgtt.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftcgtt.c&lang=ru#line-14) · [tcgtt.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftcgtt.c&lang=ru#line-17)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_77b21084c415350d"></a>
## `eraTdbtcb`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tdb1` | `double` | [in] Первая часть юлианской даты по шкале TDB; полная дата равна `tdb1 + tdb2`. |
| `tdb2` | `double` | [in] Вторая часть юлианской даты по шкале TDB; полная дата равна `tdb1 + tdb2`. |
| `tcb1` | `@double` | [out] Первая часть юлианской даты по шкале TCB; полная дата равна `tcb1 + tcb2`. |
| `tcb2` | `@double` | [out] Вторая часть юлианской даты по шкале TCB; полная дата равна `tcb1 + tcb2`. |

**Тип результата LMX:** `int`.

```c
int eraTdbtcb ( double tdb1 , double tdb2 , double * tcb1 , double * tcb2 )
```

**Нативный результат:** `int`.

**Форма вызова [`eraTdbtcb`](../astro.lm2#L3203):**

```lm2
astro\erfa\eraTdbtcb(input_tdb1 input_tdb2 input_tcb1 input_tcb2)
```

**Реализация C:** [tdbtcb.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftdbtcb.c&lang=ru#line-4)

Источник: [erfa.h:404](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-404) · [Адаптер LMX: astro.lm2:3192](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3192) · [tdbtcb.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftdbtcb.c&lang=ru#line-17) · [tdbtcb.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftdbtcb.c&lang=ru#line-14)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_9114d3b4d1f7bdd8"></a>
## `eraTdbtt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tdb1` | `double` | [in] Первая часть юлианской даты по шкале TDB; полная дата равна `tdb1 + tdb2`. |
| `tdb2` | `double` | [in] Вторая часть юлианской даты по шкале TDB; полная дата равна `tdb1 + tdb2`. |
| `dtr` | `double` | [in] Разность TDB − TT в секундах |
| `tt1` | `@double` | [out] Первая часть юлианской даты по шкале TT; полная дата равна `tt1 + tt2`. |
| `tt2` | `@double` | [out] Вторая часть юлианской даты по шкале TT; полная дата равна `tt1 + tt2`. |

**Тип результата LMX:** `int`.

```c
int eraTdbtt ( double tdb1 , double tdb2 , double dtr , double * tt1 , double * tt2 )
```

**Нативный результат:** `int`.

**Форма вызова [`eraTdbtt`](../astro.lm2#L2891):**

```lm2
astro\erfa\eraTdbtt(input_tdb1 input_tdb2 input_dtr input_tt1 input_tt2)
```

**Реализация C:** [tdbtt.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftdbtt.c&lang=ru#line-4)

Источник: [erfa.h:405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-405) · [Адаптер LMX: astro.lm2:2878](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2878) · [tdbtt.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftdbtt.c&lang=ru#line-16) · [tdbtt.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftdbtt.c&lang=ru#line-15) · [tdbtt.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftdbtt.c&lang=ru#line-19)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_1466c81d2dad6cc5"></a>
## `eraTf2a`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `char` | [in] Знак: '-' означает отрицательное значение, любой другой — положительное |
| `ihour` | `int` | [in] Часы |
| `imin` | `int` | [in] Минуты |
| `sec` | `double` | [in] Секунды |
| `rad` | `@double` | [out] Угол в радианах |

**Тип результата LMX:** `int`.

```c
int eraTf2a ( char s , int ihour , int imin , double sec , double * rad )
```

**Нативный результат:** `int`.

**Форма вызова [`eraTf2a`](../astro.lm2#L623):**

```lm2
astro\erfa\eraTf2a(input_s input_ihour input_imin input_sec input_rad)
```

**Реализация C:** [tf2a.c:5](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftf2a.c&lang=ru#line-5)

Источник: [erfa.h:449](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-449) · [Адаптер LMX: astro.lm2:610](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-610) · [tf2a.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftf2a.c&lang=ru#line-15) · [tf2a.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftf2a.c&lang=ru#line-16) · [tf2a.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftf2a.c&lang=ru#line-20) · [tf2a.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftf2a.c&lang=ru#line-14) · [tf2a.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftf2a.c&lang=ru#line-17)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_6a25e7f41335fe72"></a>
## `eraTf2d`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `char` | [in] Знак: '-' означает отрицательное значение, любой другой — положительное |
| `ihour` | `int` | [in] Часы |
| `imin` | `int` | [in] Минуты |
| `sec` | `double` | [in] Секунды |
| `days` | `@double` | [out] Интервал в сутках |

**Тип результата LMX:** `int`.

```c
int eraTf2d ( char s , int ihour , int imin , double sec , double * days )
```

**Нативный результат:** `int`.

**Форма вызова [`eraTf2d`](../astro.lm2#L606):**

```lm2
astro\erfa\eraTf2d(input_s input_ihour input_imin input_sec input_days)
```

**Реализация C:** [tf2d.c:5](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftf2d.c&lang=ru#line-5)

Источник: [erfa.h:450](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-450) · [Адаптер LMX: astro.lm2:593](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-593) · [tf2d.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftf2d.c&lang=ru#line-20) · [tf2d.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftf2d.c&lang=ru#line-15) · [tf2d.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftf2d.c&lang=ru#line-16) · [tf2d.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftf2d.c&lang=ru#line-14) · [tf2d.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftf2d.c&lang=ru#line-17)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_ab7954310ea5d9d6"></a>
## `eraTpors`

Астрономия/Гномоника

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `xi` | `double` | [in] Прямоугольные координаты изображения звезды (см. примечание 2 в исходнике; радианы); 1-й параметр группы `xi, eta` |
| `eta` | `double` | [in] Прямоугольные координаты изображения звезды (см. примечание 2 в исходнике; радианы); 2-й параметр группы `xi, eta` |
| `a` | `double` | [in] Сферические координаты звезды (см. примечание 3 в исходнике; радианы); 1-й параметр группы `a, b` |
| `b` | `double` | [in] Сферические координаты звезды (см. примечание 3 в исходнике; радианы); 2-й параметр группы `a, b` |
| `a01` | `@double` | [out] Сферические координаты точки касания, решение 1 (радианы); 1-й параметр группы `a01, b01` |
| `b01` | `@double` | [out] Сферические координаты точки касания, решение 1 (радианы); 2-й параметр группы `a01, b01` |
| `a02` | `@double` | [out] Сферические координаты точки касания, решение 2 (радианы); 1-й параметр группы `a02, b02` |
| `b02` | `@double` | [out] Сферические координаты точки касания, решение 2 (радианы); 2-й параметр группы `a02, b02` |

**Тип результата LMX:** `int`.

```c
int eraTpors ( double xi , double eta , double a , double b , double * a01 , double * b01 , double * a02 , double * b02 )
```

**Нативный результат:** `int`.

**Форма вызова [`eraTpors`](../astro.lm2#L2775):**

```lm2
astro\erfa\eraTpors(input_xi input_eta input_a input_b input_a01 input_b01 input_a02 input_b02)
```

**Реализация C:** [tpors.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftpors.c&lang=ru#line-3)

Источник: [erfa.h:430](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-430) · [Адаптер LMX: astro.lm2:2751](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2751) · [erfa.h:431](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-431) · [Адаптер LMX: astro.lm2:2751](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2751) · [tpors.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftpors.c&lang=ru#line-16) · [tpors.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftpors.c&lang=ru#line-19) · [tpors.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftpors.c&lang=ru#line-20) · [tpors.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftpors.c&lang=ru#line-15)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_a55945cd2b0f7321"></a>
## `eraTporv`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `xi` | `double` | [in] Прямоугольные координаты изображения звезды (см. примечание 2 в исходнике); 1-й параметр группы `xi, eta` |
| `eta` | `double` | [in] Прямоугольные координаты изображения звезды (см. примечание 2 в исходнике); 2-й параметр группы `xi, eta` |
| `v` | `@[]double` | [in] Направляющие косинусы направления на звезду (см. примечание 3 в исходнике) |
| `v01` | `@[]double` | [out] Направляющие косинусы точки касания, решение 1 |
| `v02` | `@[]double` | [out] Направляющие косинусы точки касания, решение 2 |

**Тип результата LMX:** `int`.

```c
int eraTporv ( double xi , double eta , double v [ 3 ] , double v01 [ 3 ] , double v02 [ 3 ] )
```

**Нативный результат:** `int`.

**Форма вызова [`eraTporv`](../astro.lm2#L1643):**

```lm2
astro\erfa\eraTporv(input_xi input_eta input_v input_v01 input_v02)
```

**Реализация C:** [tporv.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftporv.c&lang=ru#line-3)

Источник: [erfa.h:433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-433) · [Адаптер LMX: astro.lm2:1630](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1630) · [tporv.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftporv.c&lang=ru#line-15) · [tporv.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftporv.c&lang=ru#line-16) · [tporv.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftporv.c&lang=ru#line-19) · [tporv.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftporv.c&lang=ru#line-20)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_199e0fdcff3ffb67"></a>
## `eraTpsts`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `xi` | `double` | [in] Прямоугольные координаты изображения звезды (см. примечание 2 в исходнике; радианы); 1-й параметр группы `xi, eta` |
| `eta` | `double` | [in] Прямоугольные координаты изображения звезды (см. примечание 2 в исходнике; радианы); 2-й параметр группы `xi, eta` |
| `a0` | `double` | [in] Сферические координаты точки касания (радианы); 1-й параметр группы `a0, b0` |
| `b0` | `double` | [in] Сферические координаты точки касания (радианы); 2-й параметр группы `a0, b0` |
| `a` | `@double` | [out] Сферические координаты звезды (радианы); 1-й параметр группы `a, b` |
| `b` | `@double` | [out] Сферические координаты звезды (радианы); 2-й параметр группы `a, b` |

```c
void eraTpsts ( double xi , double eta , double a0 , double b0 , double * a , double * b )
```

**Нативный результат:** `void`.

**Форма вызова [`eraTpsts`](../astro.lm2#L2683):**

```lm2
astro\erfa\eraTpsts(input_xi input_eta input_a0 input_b0 input_a input_b)
```

**Реализация C:** [tpsts.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftpsts.c&lang=ru#line-3)

Источник: [erfa.h:435](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-435) · [Адаптер LMX: astro.lm2:2669](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2669) · [tpsts.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftpsts.c&lang=ru#line-19) · [tpsts.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftpsts.c&lang=ru#line-16) · [tpsts.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftpsts.c&lang=ru#line-15)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_1a3f84e6700c045c"></a>
## `eraTpstv`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `xi` | `double` | [in] Прямоугольные координаты изображения звезды (см. примечание 2 в исходнике); 1-й параметр группы `xi, eta` |
| `eta` | `double` | [in] Прямоугольные координаты изображения звезды (см. примечание 2 в исходнике); 2-й параметр группы `xi, eta` |
| `v0` | `@[]double` | [in] Направляющие косинусы точки касания |
| `v` | `@[]double` | [out] Направляющие косинусы направления на звезду |

```c
void eraTpstv ( double xi , double eta , double v0 [ 3 ] , double v [ 3 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`eraTpstv`](../astro.lm2#L1658):**

```lm2
astro\erfa\eraTpstv(input_xi input_eta input_v0 input_v)
```

**Реализация C:** [tpstv.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftpstv.c&lang=ru#line-3)

Источник: [erfa.h:437](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-437) · [Адаптер LMX: astro.lm2:1648](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1648) · [tpstv.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftpstv.c&lang=ru#line-14) · [tpstv.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftpstv.c&lang=ru#line-18) · [tpstv.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftpstv.c&lang=ru#line-15)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_fccf0ba41cb92f11"></a>
## `eraTpxes`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `double` | [in] Сферические координаты звезды (радианы); 1-й параметр группы `a, b` |
| `b` | `double` | [in] Сферические координаты звезды (радианы); 2-й параметр группы `a, b` |
| `a0` | `double` | [in] Сферические координаты точки касания (радианы); 1-й параметр группы `a0, b0` |
| `b0` | `double` | [in] Сферические координаты точки касания (радианы); 2-й параметр группы `a0, b0` |
| `xi` | `@double` | [out] Прямоугольные координаты изображения звезды (см. примечание 2 в исходнике; радианы); 1-й параметр группы `xi, eta` |
| `eta` | `@double` | [out] Прямоугольные координаты изображения звезды (см. примечание 2 в исходнике; радианы); 2-й параметр группы `xi, eta` |

**Тип результата LMX:** `int`.

```c
int eraTpxes ( double a , double b , double a0 , double b0 , double * xi , double * eta )
```

**Нативный результат:** `int`.

**Форма вызова [`eraTpxes`](../astro.lm2#L2574):**

```lm2
astro\erfa\eraTpxes(input_a input_b input_a0 input_b0 input_xi input_eta)
```

**Реализация C:** [tpxes.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftpxes.c&lang=ru#line-3)

Источник: [erfa.h:438](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-438) · [Адаптер LMX: astro.lm2:2557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2557) · [tpxes.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftpxes.c&lang=ru#line-15) · [tpxes.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftpxes.c&lang=ru#line-16) · [tpxes.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftpxes.c&lang=ru#line-19)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_2748d3262367a39b"></a>
## `eraTpxev`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `v` | `@[]double` | [in] Направляющие косинусы направления на звезду (см. примечание 4 в исходнике) |
| `v0` | `@[]double` | [in] Направляющие косинусы точки касания (см. примечание 4 в исходнике) |
| `xi` | `@double` | [out] Координаты звезды на касательной плоскости; 1-й параметр группы `xi, eta` |
| `eta` | `@double` | [out] Координаты звезды на касательной плоскости; 2-й параметр группы `xi, eta` |

**Тип результата LMX:** `int`.

```c
int eraTpxev ( double v [ 3 ] , double v0 [ 3 ] , double * xi , double * eta )
```

**Нативный результат:** `int`.

**Форма вызова [`eraTpxev`](../astro.lm2#L1054):**

```lm2
astro\erfa\eraTpxev(input_v input_v0 input_xi input_eta)
```

**Реализация C:** [tpxev.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftpxev.c&lang=ru#line-3)

Источник: [erfa.h:440](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-440) · [Адаптер LMX: astro.lm2:1043](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1043) · [tpxev.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftpxev.c&lang=ru#line-18) · [tpxev.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftpxev.c&lang=ru#line-14) · [tpxev.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftpxev.c&lang=ru#line-15)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_fe6e091c5096977d"></a>
## `eraTr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@[][3]double` | [in] Матрица поворота |
| `rt` | `@[][3]double` | [out] Транспонированная матрица |

```c
void eraTr ( double r [ 3 ] [ 3 ] , double rt [ 3 ] [ 3 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`eraTr`](../astro.lm2#L427):**

```lm2
astro\erfa\eraTr(input_r input_rt)
```

**Реализация C:** [tr.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftr.c&lang=ru#line-3)

Источник: [erfa.h:472](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-472) · [Адаптер LMX: astro.lm2:421](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-421) · [tr.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftr.c&lang=ru#line-12) · [tr.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftr.c&lang=ru#line-15)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_e40fc85faea00690"></a>
## `eraTrxp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@[][3]double` | [in] Матрица поворота |
| `p` | `@[]double` | [in] Вектор положения |
| `trp` | `@[]double` | [out] Произведение транспонированной матрицы r на вектор положения p |

```c
void eraTrxp ( double r [ 3 ] [ 3 ] , double p [ 3 ] , double trp [ 3 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`eraTrxp`](../astro.lm2#L941):**

```lm2
astro\erfa\eraTrxp(input_r input_p input_trp)
```

**Реализация C:** [trxp.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftrxp.c&lang=ru#line-3)

Источник: [erfa.h:477](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-477) · [Адаптер LMX: astro.lm2:933](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-933) · [trxp.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftrxp.c&lang=ru#line-13) · [trxp.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftrxp.c&lang=ru#line-12) · [trxp.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftrxp.c&lang=ru#line-16)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_39e7252d42c6300e"></a>
## `eraTrxpv`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@[][3]double` | [in] Матрица поворота |
| `pv` | `@[][3]double` | [in] Вектор положения и скорости |
| `trpv` | `@[][3]double` | [out] Результат применения транспонированной матрицы r к вектору положения и скорости pv |

```c
void eraTrxpv ( double r [ 3 ] [ 3 ] , double pv [ 2 ] [ 3 ] , double trpv [ 2 ] [ 3 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`eraTrxpv`](../astro.lm2#L893):**

```lm2
astro\erfa\eraTrxpv(input_r input_pv input_trpv)
```

**Реализация C:** [trxpv.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftrxpv.c&lang=ru#line-3)

Источник: [erfa.h:478](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-478) · [Адаптер LMX: astro.lm2:885](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-885) · [trxpv.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftrxpv.c&lang=ru#line-13) · [trxpv.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftrxpv.c&lang=ru#line-12) · [trxpv.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftrxpv.c&lang=ru#line-16)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_4b2d637c0c9698ed"></a>
## `eraTttai`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tt1` | `double` | [in] Первая часть юлианской даты по шкале TT; полная дата равна `tt1 + tt2`. |
| `tt2` | `double` | [in] Вторая часть юлианской даты по шкале TT; полная дата равна `tt1 + tt2`. |
| `tai1` | `@double` | [out] Первая часть юлианской даты по шкале TAI; полная дата равна `tai1 + tai2`. |
| `tai2` | `@double` | [out] Вторая часть юлианской даты по шкале TAI; полная дата равна `tai1 + tai2`. |

**Тип результата LMX:** `int`.

```c
int eraTttai ( double tt1 , double tt2 , double * tai1 , double * tai2 )
```

**Нативный результат:** `int`.

**Форма вызова [`eraTttai`](../astro.lm2#L3218):**

```lm2
astro\erfa\eraTttai(input_tt1 input_tt2 input_tai1 input_tai2)
```

**Реализация C:** [tttai.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftttai.c&lang=ru#line-4)

Источник: [erfa.h:407](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-407) · [Адаптер LMX: astro.lm2:3207](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3207) · [tttai.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftttai.c&lang=ru#line-17) · [tttai.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftttai.c&lang=ru#line-14)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_e1226554e9e2cfe1"></a>
## `eraTttcg`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tt1` | `double` | [in] Первая часть юлианской даты по шкале TT; полная дата равна `tt1 + tt2`. |
| `tt2` | `double` | [in] Вторая часть юлианской даты по шкале TT; полная дата равна `tt1 + tt2`. |
| `tcg1` | `@double` | [out] Первая часть юлианской даты по шкале TCG; полная дата равна `tcg1 + tcg2`. |
| `tcg2` | `@double` | [out] Вторая часть юлианской даты по шкале TCG; полная дата равна `tcg1 + tcg2`. |

**Тип результата LMX:** `int`.

```c
int eraTttcg ( double tt1 , double tt2 , double * tcg1 , double * tcg2 )
```

**Нативный результат:** `int`.

**Форма вызова [`eraTttcg`](../astro.lm2#L3233):**

```lm2
astro\erfa\eraTttcg(input_tt1 input_tt2 input_tcg1 input_tcg2)
```

**Реализация C:** [tttcg.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftttcg.c&lang=ru#line-4)

Источник: [erfa.h:408](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-408) · [Адаптер LMX: astro.lm2:3222](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3222) · [tttcg.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftttcg.c&lang=ru#line-17) · [tttcg.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftttcg.c&lang=ru#line-14)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_1cb9cb9f27cba9bc"></a>
## `eraTttdb`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tt1` | `double` | [in] Первая часть юлианской даты по шкале TT; полная дата равна `tt1 + tt2`. |
| `tt2` | `double` | [in] Вторая часть юлианской даты по шкале TT; полная дата равна `tt1 + tt2`. |
| `dtr` | `double` | [in] Разность TDB − TT в секундах |
| `tdb1` | `@double` | [out] Первая часть юлианской даты по шкале TDB; полная дата равна `tdb1 + tdb2`. |
| `tdb2` | `@double` | [out] Вторая часть юлианской даты по шкале TDB; полная дата равна `tdb1 + tdb2`. |

**Тип результата LMX:** `int`.

```c
int eraTttdb ( double tt1 , double tt2 , double dtr , double * tdb1 , double * tdb2 )
```

**Нативный результат:** `int`.

**Форма вызова [`eraTttdb`](../astro.lm2#L2925):**

```lm2
astro\erfa\eraTttdb(input_tt1 input_tt2 input_dtr input_tdb1 input_tdb2)
```

**Реализация C:** [tttdb.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftttdb.c&lang=ru#line-4)

Источник: [erfa.h:409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-409) · [Адаптер LMX: astro.lm2:2912](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2912) · [tttdb.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftttdb.c&lang=ru#line-16) · [tttdb.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftttdb.c&lang=ru#line-19) · [tttdb.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftttdb.c&lang=ru#line-15)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_0544b8941b15bf93"></a>
## `eraTtut1`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tt1` | `double` | [in] Первая часть юлианской даты по шкале TT; полная дата равна `tt1 + tt2`. |
| `tt2` | `double` | [in] Вторая часть юлианской даты по шкале TT; полная дата равна `tt1 + tt2`. |
| `dt` | `double` | [in] Разность TT − UT1 в секундах |
| `ut11` | `@double` | [out] Первая часть юлианской даты по шкале UT1; полная дата равна `ut11 + ut12`. |
| `ut12` | `@double` | [out] Вторая часть юлианской даты по шкале UT1; полная дата равна `ut11 + ut12`. |

**Тип результата LMX:** `int`.

```c
int eraTtut1 ( double tt1 , double tt2 , double dt , double * ut11 , double * ut12 )
```

**Нативный результат:** `int`.

**Форма вызова [`eraTtut1`](../astro.lm2#L2908):**

```lm2
astro\erfa\eraTtut1(input_tt1 input_tt2 input_dt input_ut11 input_ut12)
```

**Реализация C:** [ttut1.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fttut1.c&lang=ru#line-4)

Источник: [erfa.h:411](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-411) · [Адаптер LMX: astro.lm2:2895](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2895) · [ttut1.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fttut1.c&lang=ru#line-16) · [ttut1.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fttut1.c&lang=ru#line-15) · [ttut1.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fttut1.c&lang=ru#line-19)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_f9f4c81d988afe20"></a>
## `eraUt1tai`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ut11` | `double` | [in] Первая часть юлианской даты по шкале UT1; полная дата равна `ut11 + ut12`. |
| `ut12` | `double` | [in] Вторая часть юлианской даты по шкале UT1; полная дата равна `ut11 + ut12`. |
| `dta` | `double` | [in] Разность UT1 − TAI в секундах |
| `tai1` | `@double` | [out] Первая часть юлианской даты по шкале TAI; полная дата равна `tai1 + tai2`. |
| `tai2` | `@double` | [out] Вторая часть юлианской даты по шкале TAI; полная дата равна `tai1 + tai2`. |

**Тип результата LMX:** `int`.

```c
int eraUt1tai ( double ut11 , double ut12 , double dta , double * tai1 , double * tai2 )
```

**Нативный результат:** `int`.

**Форма вызова [`eraUt1tai`](../astro.lm2#L2959):**

```lm2
astro\erfa\eraUt1tai(input_ut11 input_ut12 input_dta input_tai1 input_tai2)
```

**Реализация C:** [ut1tai.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fut1tai.c&lang=ru#line-4)

Источник: [erfa.h:413](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-413) · [Адаптер LMX: astro.lm2:2946](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2946) · [ut1tai.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fut1tai.c&lang=ru#line-16) · [ut1tai.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fut1tai.c&lang=ru#line-19) · [ut1tai.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fut1tai.c&lang=ru#line-15)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_d352980bb2e0c9e8"></a>
## `eraUt1tt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ut11` | `double` | [in] Первая часть юлианской даты по шкале UT1; полная дата равна `ut11 + ut12`. |
| `ut12` | `double` | [in] Вторая часть юлианской даты по шкале UT1; полная дата равна `ut11 + ut12`. |
| `dt` | `double` | [in] Разность TT − UT1 в секундах |
| `tt1` | `@double` | [out] Первая часть юлианской даты по шкале TT; полная дата равна `tt1 + tt2`. |
| `tt2` | `@double` | [out] Вторая часть юлианской даты по шкале TT; полная дата равна `tt1 + tt2`. |

**Тип результата LMX:** `int`.

```c
int eraUt1tt ( double ut11 , double ut12 , double dt , double * tt1 , double * tt2 )
```

**Нативный результат:** `int`.

**Форма вызова [`eraUt1tt`](../astro.lm2#L2942):**

```lm2
astro\erfa\eraUt1tt(input_ut11 input_ut12 input_dt input_tt1 input_tt2)
```

**Реализация C:** [ut1tt.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fut1tt.c&lang=ru#line-4)

Источник: [erfa.h:415](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-415) · [Адаптер LMX: astro.lm2:2929](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2929) · [ut1tt.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fut1tt.c&lang=ru#line-16) · [ut1tt.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fut1tt.c&lang=ru#line-19) · [ut1tt.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fut1tt.c&lang=ru#line-15)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_f3b8a0f419dad119"></a>
## `eraUt1utc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ut11` | `double` | [in] Первая часть юлианской даты по шкале UT1; полная дата равна `ut11 + ut12`. (см. примечание 1 в исходнике) |
| `ut12` | `double` | [in] Вторая часть юлианской даты по шкале UT1; полная дата равна `ut11 + ut12`. (см. примечание 1 в исходнике) |
| `dut1` | `double` | [in] Поправка Delta UT1: UT1 − UTC в секундах (см. примечание 2 в исходнике) |
| `utc1` | `@double` | [out] Первая часть квазиюлианской даты по шкале UTC; полная дата равна `utc1 + utc2`. (см. примечания 3,4 в исходнике) |
| `utc2` | `@double` | [out] Вторая часть квазиюлианской даты по шкале UTC; полная дата равна `utc1 + utc2`. (см. примечания 3,4 в исходнике) |

**Тип результата LMX:** `int`.

```c
int eraUt1utc ( double ut11 , double ut12 , double dut1 , double * utc1 , double * utc2 )
```

**Нативный результат:** `int`.

**Форма вызова [`eraUt1utc`](../astro.lm2#L2976):**

```lm2
astro\erfa\eraUt1utc(input_ut11 input_ut12 input_dut1 input_utc1 input_utc2)
```

**Реализация C:** [ut1utc.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fut1utc.c&lang=ru#line-4)

Источник: [erfa.h:417](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-417) · [Адаптер LMX: astro.lm2:2963](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2963) · [ut1utc.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fut1utc.c&lang=ru#line-16) · [ut1utc.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fut1utc.c&lang=ru#line-15) · [ut1utc.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fut1utc.c&lang=ru#line-19)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_43b09af049d9ef69"></a>
## `eraUtctai`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `utc1` | `double` | [in] Первая часть квазиюлианской даты по шкале UTC; полная дата равна `utc1 + utc2`. (см. примечания 1-4 в исходнике) |
| `utc2` | `double` | [in] Вторая часть квазиюлианской даты по шкале UTC; полная дата равна `utc1 + utc2`. (см. примечания 1-4 в исходнике) |
| `tai1` | `@double` | [out] Первая часть юлианской даты по шкале TAI; полная дата равна `tai1 + tai2`. (см. примечание 5 в исходнике) |
| `tai2` | `@double` | [out] Вторая часть юлианской даты по шкале TAI; полная дата равна `tai1 + tai2`. (см. примечание 5 в исходнике) |

**Тип результата LMX:** `int`.

```c
int eraUtctai ( double utc1 , double utc2 , double * tai1 , double * tai2 )
```

**Нативный результат:** `int`.

**Форма вызова [`eraUtctai`](../astro.lm2#L3248):**

```lm2
astro\erfa\eraUtctai(input_utc1 input_utc2 input_tai1 input_tai2)
```

**Реализация C:** [utctai.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Futctai.c&lang=ru#line-4)

Источник: [erfa.h:419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-419) · [Адаптер LMX: astro.lm2:3237](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3237) · [utctai.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Futctai.c&lang=ru#line-17) · [utctai.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Futctai.c&lang=ru#line-14)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_d4f8240129e0d054"></a>
## `eraUtcut1`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `utc1` | `double` | [in] Первая часть квазиюлианской даты по шкале UTC; полная дата равна `utc1 + utc2`. (см. примечания 1-4 в исходнике) |
| `utc2` | `double` | [in] Вторая часть квазиюлианской даты по шкале UTC; полная дата равна `utc1 + utc2`. (см. примечания 1-4 в исходнике) |
| `dut1` | `double` | [in] Поправка Delta UT1 = UT1 − UTC в секундах (см. примечание 5 в исходнике) |
| `ut11` | `@double` | [out] Первая часть юлианской даты по шкале UT1; полная дата равна `ut11 + ut12`. (см. примечание 6 в исходнике) |
| `ut12` | `@double` | [out] Вторая часть юлианской даты по шкале UT1; полная дата равна `ut11 + ut12`. (см. примечание 6 в исходнике) |

**Тип результата LMX:** `int`.

```c
int eraUtcut1 ( double utc1 , double utc2 , double dut1 , double * ut11 , double * ut12 )
```

**Нативный результат:** `int`.

**Форма вызова [`eraUtcut1`](../astro.lm2#L2993):**

```lm2
astro\erfa\eraUtcut1(input_utc1 input_utc2 input_dut1 input_ut11 input_ut12)
```

**Реализация C:** [utcut1.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Futcut1.c&lang=ru#line-3)

Источник: [erfa.h:420](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-420) · [Адаптер LMX: astro.lm2:2980](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2980) · [utcut1.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Futcut1.c&lang=ru#line-15) · [utcut1.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Futcut1.c&lang=ru#line-18) · [utcut1.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Futcut1.c&lang=ru#line-14)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_a3fc426a4cda2cba"></a>
## `eraVersion`

* Возвращает версию пакета, * как определено в configure.ac * в строковом format.

### Аргументы

Без аргументов.

**Тип результата LMX:** `const: @char`.

```c
const char * eraVersion ( void )
```

**Нативный результат:** `const char *`.

**Форма вызова [`eraVersion`](../astro.lm2#L3781):**

```lm2
astro\erfa\eraVersion()
```

<details>
<summary>Подробности из документации библиотеки</summary>

config.h определяет макросы информации о версии; он автоматически генерируется в процессе сборки autotools.
без него макросы придется определять явно при вызове compiler.

</details>

**Реализация C:** [erfaversion.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaversion.c&lang=ru#line-20)

Источник: [erfaversion.c:9](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaversion.c&lang=ru#line-9) · [erfaextra.h:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaextra.h&lang=ru#line-29) · [Адаптер LMX: astro.lm2:3769](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3769) · [erfaextra.h:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaextra.h&lang=ru#line-34) · [Адаптер LMX: astro.lm2:3769](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3769)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_b4865be6302a62a2"></a>
## `eraVersionMajor`

* Возвращает основную версию пакета, * как определено в configure.ac * как integer.

### Аргументы

Без аргументов.

**Тип результата LMX:** `int`.

```c
int eraVersionMajor ( void )
```

**Нативный результат:** `int`.

**Форма вызова [`eraVersionMajor`](../astro.lm2#L3790):**

```lm2
astro\erfa\eraVersionMajor()
```

**Реализация C:** [erfaversion.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaversion.c&lang=ru#line-25)

Источник: [erfaextra.h:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaextra.h&lang=ru#line-36) · [Адаптер LMX: astro.lm2:3784](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3784) · [erfaextra.h:41](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaextra.h&lang=ru#line-41) · [Адаптер LMX: astro.lm2:3784](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3784)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_fdd537f651c29220"></a>
## `eraVersionMicro`

* Возвращает микроверсию пакета * как определено в configure.ac * как integer

### Аргументы

Без аргументов.

**Тип результата LMX:** `int`.

```c
int eraVersionMicro ( void )
```

**Нативный результат:** `int`.

**Форма вызова [`eraVersionMicro`](../astro.lm2#L3796):**

```lm2
astro\erfa\eraVersionMicro()
```

**Реализация C:** [erfaversion.c:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaversion.c&lang=ru#line-35)

Источник: [erfaextra.h:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaextra.h&lang=ru#line-50) · [Адаптер LMX: astro.lm2:3784](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3784) · [erfaextra.h:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaextra.h&lang=ru#line-55) · [Адаптер LMX: astro.lm2:3784](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3784)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_1912fd28910e6539"></a>
## `eraVersionMinor`

* Возвращает дополнительную версию пакета, * как определено в configure.ac * как integer.

### Аргументы

Без аргументов.

**Тип результата LMX:** `int`.

```c
int eraVersionMinor ( void )
```

**Нативный результат:** `int`.

**Форма вызова [`eraVersionMinor`](../astro.lm2#L3802):**

```lm2
astro\erfa\eraVersionMinor()
```

**Реализация C:** [erfaversion.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaversion.c&lang=ru#line-30)

Источник: [erfaextra.h:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaextra.h&lang=ru#line-43) · [Адаптер LMX: astro.lm2:3784](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3784) · [erfaextra.h:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaextra.h&lang=ru#line-48) · [Адаптер LMX: astro.lm2:3784](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3784)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_d9a2cc0853c4b5fc"></a>
## `eraXy06`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `date1` | `double` | [in] Первая часть юлианской даты по шкале TT; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |
| `date2` | `double` | [in] Вторая часть юлианской даты по шкале TT; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |
| `x` | `@double` | [out] Координаты X,Y небесного промежуточного полюса CIP (см. примечание 2 в исходнике); 1-й параметр группы `x, y` |
| `y` | `@double` | [out] Координаты X,Y небесного промежуточного полюса CIP (см. примечание 2 в исходнике); 2-й параметр группы `x, y` |

```c
void eraXy06 ( double date1 , double date2 , double * x , double * y )
```

**Нативный результат:** `void`.

**Форма вызова [`eraXy06`](../astro.lm2#L3099):**

```lm2
astro\erfa\eraXy06(input_date1 input_date2 input_x input_y)
```

**Реализация C:** [xy06.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fxy06.c&lang=ru#line-4)

Источник: [erfa.h:295](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-295) · [Адаптер LMX: astro.lm2:3089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3089) · [xy06.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fxy06.c&lang=ru#line-14) · [xy06.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fxy06.c&lang=ru#line-17)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_13024ac1d68b8a86"></a>
## `eraXys00a`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `date1` | `double` | [in] Первая часть юлианской даты по шкале TT; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |
| `date2` | `double` | [in] Вторая часть юлианской даты по шкале TT; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |
| `x` | `@double` | [out] Координаты небесного промежуточного полюса (см. примечание 2 в исходнике); 1-й параметр группы `x, y` |
| `y` | `@double` | [out] Координаты небесного промежуточного полюса (см. примечание 2 в исходнике); 2-й параметр группы `x, y` |
| `s` | `@double` | [out] Локатор s небесного промежуточного начала CIO (см. примечание 3 в исходнике) |

```c
void eraXys00a ( double date1 , double date2 , double * x , double * y , double * s )
```

**Нативный результат:** `void`.

**Форма вызова [`eraXys00a`](../astro.lm2#L3281):**

```lm2
astro\erfa\eraXys00a(input_date1 input_date2 input_x input_y input_s)
```

**Реализация C:** [xys00a.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fxys00a.c&lang=ru#line-3)

Источник: [erfa.h:296](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-296) · [Адаптер LMX: astro.lm2:3269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3269) · [xys00a.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fxys00a.c&lang=ru#line-15) · [xys00a.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fxys00a.c&lang=ru#line-19) · [xys00a.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fxys00a.c&lang=ru#line-18)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_ab74c5ba44fee39c"></a>
## `eraXys00b`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `date1` | `double` | [in] Первая часть юлианской даты по шкале TT; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |
| `date2` | `double` | [in] Вторая часть юлианской даты по шкале TT; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |
| `x` | `@double` | [out] Координаты небесного промежуточного полюса (см. примечание 2 в исходнике); 1-й параметр группы `x, y` |
| `y` | `@double` | [out] Координаты небесного промежуточного полюса (см. примечание 2 в исходнике); 2-й параметр группы `x, y` |
| `s` | `@double` | [out] Локатор s небесного промежуточного начала CIO (см. примечание 3 в исходнике) |

```c
void eraXys00b ( double date1 , double date2 , double * x , double * y , double * s )
```

**Нативный результат:** `void`.

**Форма вызова [`eraXys00b`](../astro.lm2#L3290):**

```lm2
astro\erfa\eraXys00b(input_date1 input_date2 input_x input_y input_s)
```

**Реализация C:** [xys00b.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fxys00b.c&lang=ru#line-3)

Источник: [erfa.h:298](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-298) · [Адаптер LMX: astro.lm2:3269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3269) · [xys00b.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fxys00b.c&lang=ru#line-15) · [xys00b.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fxys00b.c&lang=ru#line-19) · [xys00b.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fxys00b.c&lang=ru#line-18)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_436c8f93896a53b3"></a>
## `eraXys06a`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `date1` | `double` | [in] Первая часть юлианской даты по шкале TT; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |
| `date2` | `double` | [in] Вторая часть юлианской даты по шкале TT; полная дата равна `date1 + date2`. (см. примечание 1 в исходнике) |
| `x` | `@double` | [out] Координаты небесного промежуточного полюса (см. примечание 2 в исходнике); 1-й параметр группы `x, y` |
| `y` | `@double` | [out] Координаты небесного промежуточного полюса (см. примечание 2 в исходнике); 2-й параметр группы `x, y` |
| `s` | `@double` | [out] Локатор s небесного промежуточного начала CIO (см. примечание 3 в исходнике) |

```c
void eraXys06a ( double date1 , double date2 , double * x , double * y , double * s )
```

**Нативный результат:** `void`.

**Форма вызова [`eraXys06a`](../astro.lm2#L3299):**

```lm2
astro\erfa\eraXys06a(input_date1 input_date2 input_x input_y input_s)
```

**Реализация C:** [xys06a.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fxys06a.c&lang=ru#line-3)

Источник: [erfa.h:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-300) · [Адаптер LMX: astro.lm2:3269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3269) · [xys06a.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fxys06a.c&lang=ru#line-15) · [xys06a.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fxys06a.c&lang=ru#line-19) · [xys06a.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fxys06a.c&lang=ru#line-18)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_4066e082bc59350a"></a>
## `eraZp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@[]double` | [out] Нулевой вектор положения |

```c
void eraZp ( double p [ 3 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`eraZp`](../astro.lm2#L530):**

```lm2
astro\erfa\eraZp(input_p)
```

**Реализация C:** [zp.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fzp.c&lang=ru#line-3)

Источник: [erfa.h:466](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-466) · [Адаптер LMX: astro.lm2:526](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-526) · [zp.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fzp.c&lang=ru#line-12)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_5d0bd9d99c1e60d3"></a>
## `eraZpv`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pv` | `@[][3]double` | [out] Нулевой вектор положения и скорости |

```c
void eraZpv ( double pv [ 2 ] [ 3 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`eraZpv`](../astro.lm2#L403):**

```lm2
astro\erfa\eraZpv(input_pv)
```

**Реализация C:** [zpv.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fzpv.c&lang=ru#line-3)

Источник: [erfa.h:467](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-467) · [Адаптер LMX: astro.lm2:399](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-399) · [zpv.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fzpv.c&lang=ru#line-12)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_b944969d956b00fb"></a>
## `eraZr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@[][3]double` | [out] Матрица поворота |

```c
void eraZr ( double r [ 3 ] [ 3 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`eraZr`](../astro.lm2#L441):**

```lm2
astro\erfa\eraZr(input_r)
```

**Реализация C:** [zr.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fzr.c&lang=ru#line-3)

Источник: [erfa.h:468](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-468) · [Адаптер LMX: astro.lm2:431](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-431) · [zr.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fzr.c&lang=ru#line-12)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)
