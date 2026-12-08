# base:xoshiro — справка по методам

Закреплённая версия исходников: `author source snapshot 2026-11-25`. Лицензия: LicenseRef-Public-Domain-and-Permissive.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени аргумента, его типу и контексту функции; источники приведены у соответствующей функции.

<a id="method-capi_f2f92e1e72142ad3"></a>
## `c99_gsl_rng_uniform`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@lmx_rng` | Состояние генератора из четырёх 64-битных слов xoshiro; установка seed инициализирует его, а выборка или переход изменяет состояние. † |

**Тип результата LMX:** `double`.

```c
static inline double c99_gsl_rng_uniform ( lmx_rng * rng )
```

Включено по умолчанию в полной математической цели. При этом используются текущие разрешающие реализации, выбранные вместо GPL Cubature.

**Нативный результат:** `double`.

**Форма вызова [`c99_gsl_rng_uniform`](../random.lm2#L3510):**

```lm2
random\xoshiro\c99_gsl_rng_uniform(input_rng)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [c99_gsl.h:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Fc99_gsl.h&lang=ru#line-34)

Источник: [c99_gsl.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/c99_gsl.h#L27) · [c99_gsl.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/c99_gsl.h#L34)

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

**Форма вызова [`lmx_rng_jump`](../random.lm2#L3533):**

```lm2
random\xoshiro\lmx_rng_jump(input_rng)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [scientific_rng.c:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fscientific_rng.c&lang=ru#line-61)

Источник: [lmx_rng.h:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_rng.h#L12)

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

**Форма вызова [`lmx_rng_jump_ce`](../random.lm2#L3498):**

```lm2
random\xoshiro\lmx_rng_jump_ce(input_rng input_c input_e)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [scientific_rng.c:164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fscientific_rng.c&lang=ru#line-164)

Источник: [lmx_rng.h:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_rng.h#L14)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Xorshift](https://ru.wikipedia.org/wiki/Xorshift) · [Исходники автора: xoshiro](https://prng.di.unimi.it/)


<a id="method-capi_6c3cf423212f5210"></a>
## `lmx_rng_jump_n`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@lmx_rng` | Состояние генератора из четырёх 64-битных слов xoshiro; установка seed инициализирует его, а выборка или переход изменяет состояние. † |
| `jump` | `const_uint64_t_array_4_parameter` | Расстояние перехода как 256-битное целое из четырёх 64-битных слов от младшего к старшему; это число шагов, а не полином перехода. † |

```c
void lmx_rng_jump_n ( lmx_rng * rng , const uint64_t jump [ 4 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_rng_jump_n`](../random.lm2#L3473):**

```lm2
random\xoshiro\lmx_rng_jump_n(input_rng input_jump)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [scientific_rng.c:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fscientific_rng.c&lang=ru#line-176)

Источник: [lmx_rng.h:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_rng.h#L15) · [scientific_rng.c:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/src/scientific_rng.c#L176)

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

**Форма вызова [`lmx_rng_long_jump`](../random.lm2#L3538):**

```lm2
random\xoshiro\lmx_rng_long_jump(input_rng)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [scientific_rng.c:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fscientific_rng.c&lang=ru#line-93)

Источник: [lmx_rng.h:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_rng.h#L13)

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

**Форма вызова [`lmx_rng_next`](../random.lm2#L3525):**

```lm2
random\xoshiro\lmx_rng_next(input_rng)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [scientific_rng.c:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fscientific_rng.c&lang=ru#line-38)

Источник: [lmx_rng.h:11](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_rng.h#L11)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Xorshift](https://ru.wikipedia.org/wiki/Xorshift) · [Исходники автора: xoshiro](https://prng.di.unimi.it/)


<a id="method-capi_57e95fda36331ea3"></a>
## `lmx_rng_seed`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@lmx_rng` | Состояние генератора из четырёх 64-битных слов xoshiro; установка seed инициализирует его, а выборка или переход изменяет состояние. † |
| `seed` | `uint64_t` | Начальное значение состояния генератора псевдослучайных чисел. † |

```c
void lmx_rng_seed ( lmx_rng * rng , uint64_t seed )
```

Семена перед первым использованием; SplitMix64 расширяет любое начальное значение 64 до допустимого состояния.

**Нативный результат:** `void`.

**Форма вызова [`lmx_rng_seed`](../random.lm2#L3485):**

```lm2
random\xoshiro\lmx_rng_seed(input_rng input_seed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [scientific_rng.c:228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fscientific_rng.c&lang=ru#line-228)

Источник: [lmx_rng.h:9](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_rng.h#L9) · [lmx_rng.h:10](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_rng.h#L10)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Xorshift](https://ru.wikipedia.org/wiki/Xorshift) · [Исходники автора: xoshiro](https://prng.di.unimi.it/)


<a id="method-capi_134ad63c085e06c4"></a>
## `lmx_rng_uniform`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@lmx_rng` | Состояние генератора из четырёх 64-битных слов xoshiro; установка seed инициализирует его, а выборка или переход изменяет состояние. † |

**Тип результата LMX:** `double`.

```c
double lmx_rng_uniform ( lmx_rng * rng )
```

Равномерный двоичный double в [0, 1),  с использованием старших bit 53.

**Нативный результат:** `double`.

**Форма вызова [`lmx_rng_uniform`](../random.lm2#L3516):**

```lm2
random\xoshiro\lmx_rng_uniform(input_rng)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [scientific_rng.c:232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fscientific_rng.c&lang=ru#line-232)

Источник: [lmx_rng.h:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_rng.h#L16) · [lmx_rng.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_rng.h#L17)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Непрерывное равномерное распределение](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%BF%D1%80%D0%B5%D1%80%D1%8B%D0%B2%D0%BD%D0%BE%D0%B5_%D1%80%D0%B0%D0%B2%D0%BD%D0%BE%D0%BC%D0%B5%D1%80%D0%BD%D0%BE%D0%B5_%D1%80%D0%B0%D1%81%D0%BF%D1%80%D0%B5%D0%B4%D0%B5%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Xorshift](https://ru.wikipedia.org/wiki/Xorshift) · [Исходники автора: xoshiro](https://prng.di.unimi.it/)
