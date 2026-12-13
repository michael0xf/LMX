# base:xoshiro — справка по методам

Закреплённая версия исходников: `author source snapshot 2026-11-25`. Лицензия: LicenseRef-Public-Domain-and-Permissive.

<a id="example"></a>
## Пример на LMX · `lmx_rng_next`

Подготовим генератор xoshiro с четырьмя словами состояния `[1, 2, 3, 4]`. Запросим первое число.

```lm2
FirstDraw:
    @random\xoshiro\lmx_rng: generator
    return: uint64_t
    run:
        return: random\xoshiro\lmx_rng_next(generator)
```

Получим 11520. Вызов меняет состояние, поэтому для повторения последовательности нужно заново установить все четыре слова.

[`lmx_rng_next`](#method-capi_7976a554554eb93e)

## Практические примеры

- [Повторение случайных координат](#scenario-more_science_repeatable_uniform)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_f2f92e1e72142ad3"></a>
## `c99_gsl_rng_uniform`

Включено по умолчанию в полной математической цели. При этом используются текущие разрешающие реализации, выбранные вместо GPL Cubature.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@lmx_rng` | Состояние генератора из четырёх 64-битных слов xoshiro; установка seed инициализирует его, а выборка или переход изменяет состояние. † |

**Тип результата LMX:** `double`.

```c
static inline double c99_gsl_rng_uniform ( lmx_rng * rng )
```

**Нативный результат:** `double`.

**Форма вызова [`c99_gsl_rng_uniform`](../random.lm2#L3501):**

```lm2
random\xoshiro\c99_gsl_rng_uniform(input_rng)
```

**Реализация в заголовке:** [c99_gsl.h:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Fc99_gsl.h&lang=ru#line-34) · [Адаптер LMX: random.lm2:3493](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3493)

Источник: [c99_gsl.h:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Fc99_gsl.h&lang=ru#line-27) · [Адаптер LMX: random.lm2:3493](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3493) · [c99_gsl.h:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Fc99_gsl.h&lang=ru#line-34) · [Адаптер LMX: random.lm2:3493](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3493)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Непрерывное равномерное распределение](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%BF%D1%80%D0%B5%D1%80%D1%8B%D0%B2%D0%BD%D0%BE%D0%B5_%D1%80%D0%B0%D0%B2%D0%BD%D0%BE%D0%BC%D0%B5%D1%80%D0%BD%D0%BE%D0%B5_%D1%80%D0%B0%D1%81%D0%BF%D1%80%D0%B5%D0%B4%D0%B5%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Xorshift](https://ru.wikipedia.org/wiki/Xorshift) · [Исходники автора: xoshiro](https://prng.di.unimi.it/)


<a id="method-capi_f2777f54811d33f3"></a>
## `lmx_rng_jump`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@lmx_rng` | Состояние генератора из четырёх 64-битных слов xoshiro; установка seed инициализирует его, а выборка или переход изменяет состояние. † |

```c
void lmx_rng_jump ( lmx_rng * rng )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_rng_jump`](../random.lm2#L3527):**

```lm2
random\xoshiro\lmx_rng_jump(input_rng)
```

**Реализация C:** [scientific_rng.c:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fscientific_rng.c&lang=ru#line-61)

Источник: [lmx_rng.h:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_rng.h&lang=ru#line-12) · [Адаптер LMX: random.lm2:3522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3522)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Xorshift](https://ru.wikipedia.org/wiki/Xorshift) · [Исходники автора: xoshiro](https://prng.di.unimi.it/)


<a id="method-capi_00e5ef6fcc01711f"></a>
## `lmx_rng_jump_ce`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@lmx_rng` | Состояние генератора из четырёх 64-битных слов xoshiro; установка seed инициализирует его, а выборка или переход изменяет состояние. † |
| `c` | `uint64_t` | Множитель расстояния перехода: пропустить c × 2^e шагов генератора. † |
| `e` | `uint32_t` | Показатель степени двойки в расстоянии перехода c × 2^e. † |

```c
void lmx_rng_jump_ce ( lmx_rng * rng , uint64_t c , uint32_t e )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_rng_jump_ce`](../random.lm2#L3488):**

```lm2
random\xoshiro\lmx_rng_jump_ce(input_rng input_c input_e)
```

**Реализация C:** [scientific_rng.c:164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fscientific_rng.c&lang=ru#line-164)

Источник: [lmx_rng.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_rng.h&lang=ru#line-14) · [Адаптер LMX: random.lm2:3479](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3479)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Xorshift](https://ru.wikipedia.org/wiki/Xorshift) · [Исходники автора: xoshiro](https://prng.di.unimi.it/)


<a id="method-capi_6c3cf423212f5210"></a>
## `lmx_rng_jump_n`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@lmx_rng` | Состояние генератора из четырёх 64-битных слов xoshiro; установка seed инициализирует его, а выборка или переход изменяет состояние. † |
| `jump` | `const: @[]uint64_t` | Расстояние перехода как 256-битное целое из четырёх 64-битных слов от младшего к старшему; это число шагов, а не полином перехода. † |

```c
void lmx_rng_jump_n ( lmx_rng * rng , const uint64_t jump [ 4 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_rng_jump_n`](../random.lm2#L3461):**

```lm2
random\xoshiro\lmx_rng_jump_n(input_rng input_jump)
```

**Реализация C:** [scientific_rng.c:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fscientific_rng.c&lang=ru#line-176)

Источник: [lmx_rng.h:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_rng.h&lang=ru#line-15) · [Адаптер LMX: random.lm2:3453](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3453) · [scientific_rng.c:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fscientific_rng.c&lang=ru#line-176)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Xorshift](https://ru.wikipedia.org/wiki/Xorshift) · [Исходники автора: xoshiro](https://prng.di.unimi.it/)


<a id="method-capi_ad1bf3aec6be9f2e"></a>
## `lmx_rng_long_jump`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@lmx_rng` | Состояние генератора из четырёх 64-битных слов xoshiro; установка seed инициализирует его, а выборка или переход изменяет состояние. † |

```c
void lmx_rng_long_jump ( lmx_rng * rng )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_rng_long_jump`](../random.lm2#L3533):**

```lm2
random\xoshiro\lmx_rng_long_jump(input_rng)
```

**Реализация C:** [scientific_rng.c:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fscientific_rng.c&lang=ru#line-93)

Источник: [lmx_rng.h:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_rng.h&lang=ru#line-13) · [Адаптер LMX: random.lm2:3522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3522)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Xorshift](https://ru.wikipedia.org/wiki/Xorshift) · [Исходники автора: xoshiro](https://prng.di.unimi.it/)


<a id="method-capi_7976a554554eb93e"></a>
## `lmx_rng_next`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@lmx_rng` | Состояние генератора из четырёх 64-битных слов xoshiro; установка seed инициализирует его, а выборка или переход изменяет состояние. † |

**Тип результата LMX:** `uint64_t`.

```c
uint64_t lmx_rng_next ( lmx_rng * rng )
```

**Нативный результат:** `uint64_t`.

**Форма вызова [`lmx_rng_next`](../random.lm2#L3518):**

```lm2
random\xoshiro\lmx_rng_next(input_rng)
```

**Реализация C:** [scientific_rng.c:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fscientific_rng.c&lang=ru#line-38)

Источник: [lmx_rng.h:11](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_rng.h&lang=ru#line-11) · [Адаптер LMX: random.lm2:3512](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3512)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Xorshift](https://ru.wikipedia.org/wiki/Xorshift) · [Исходники автора: xoshiro](https://prng.di.unimi.it/)


<a id="method-capi_57e95fda36331ea3"></a>
## `lmx_rng_seed`

Семена перед первым использованием; SplitMix64 расширяет любое начальное значение 64 до допустимого состояния.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@lmx_rng` | Состояние генератора из четырёх 64-битных слов xoshiro; установка seed инициализирует его, а выборка или переход изменяет состояние. † |
| `seed` | `uint64_t` | Начальное значение состояния генератора псевдослучайных чисел. † |

```c
void lmx_rng_seed ( lmx_rng * rng , uint64_t seed )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_rng_seed`](../random.lm2#L3474):**

```lm2
random\xoshiro\lmx_rng_seed(input_rng input_seed)
```

**Реализация C:** [scientific_rng.c:228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fscientific_rng.c&lang=ru#line-228)

Источник: [lmx_rng.h:9](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_rng.h&lang=ru#line-9) · [Адаптер LMX: random.lm2:3466](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3466) · [lmx_rng.h:10](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_rng.h&lang=ru#line-10) · [Адаптер LMX: random.lm2:3466](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3466)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Xorshift](https://ru.wikipedia.org/wiki/Xorshift) · [Исходники автора: xoshiro](https://prng.di.unimi.it/)


<a id="method-capi_134ad63c085e06c4"></a>
## `lmx_rng_uniform`

Равномерный двоичный double в [0, 1),  с использованием старших bit 53.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@lmx_rng` | Состояние генератора из четырёх 64-битных слов xoshiro; установка seed инициализирует его, а выборка или переход изменяет состояние. † |

**Тип результата LMX:** `double`.

```c
double lmx_rng_uniform ( lmx_rng * rng )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_rng_uniform`](../random.lm2#L3508):**

```lm2
random\xoshiro\lmx_rng_uniform(input_rng)
```

**Реализация C:** [scientific_rng.c:232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fscientific_rng.c&lang=ru#line-232)

Источник: [lmx_rng.h:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_rng.h&lang=ru#line-16) · [Адаптер LMX: random.lm2:3493](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3493) · [lmx_rng.h:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_rng.h&lang=ru#line-17) · [Адаптер LMX: random.lm2:3493](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-3493)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Непрерывное равномерное распределение](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%BF%D1%80%D0%B5%D1%80%D1%8B%D0%B2%D0%BD%D0%BE%D0%B5_%D1%80%D0%B0%D0%B2%D0%BD%D0%BE%D0%BC%D0%B5%D1%80%D0%BD%D0%BE%D0%B5_%D1%80%D0%B0%D1%81%D0%BF%D1%80%D0%B5%D0%B4%D0%B5%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Xorshift](https://ru.wikipedia.org/wiki/Xorshift) · [Исходники автора: xoshiro](https://prng.di.unimi.it/)

<a id="scenario-more_science_repeatable_uniform"></a>
**Повторение случайных координат**

Два генератора xoshiro256** получат одно и то же зерно 2026. Сравним восемь равномерных координат в полуинтервале [0,1).

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/random.lm2"

RepeatableUniform:
    return: int
    run:
        random\xoshiro\lmx_rng: a
        random\xoshiro\lmx_rng: b
        random\lmx_rng_seed(@a 2026)
        random\lmx_rng_seed(@b 2026)
        double: first := 0
        int: i := 0
        while: i < 8
            double: x := random\lmx_rng_uniform(@a)
            double: y := random\lmx_rng_uniform(@b)
            Standard\assert(x = y && x >= 0 && x < 1)
            if: i = 0
                first := x
            i := i + 1
        Standard\assert(first = 0.5737315027932676)
        Standard\puts("8 uniform coordinates reproduced in [0,1)")
        return: 0
```

Все восемь пар совпадают и остаются в заданных границах. Первый отсчёт дополнительно сверяется с эталоном 0.5737315027932676; одинаковое зерно воспроизводит весь набор.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_repeatable_uniform.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_repeatable_uniform.lm3&lang=ru&ref=main#line-1)
