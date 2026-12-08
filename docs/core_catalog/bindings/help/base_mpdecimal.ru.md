# base:mpdecimal — справка по методам

Закреплённая версия исходников: `4.0.1`. Лицензия: BSD-2-Clause.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени аргумента, его типу и контексту функции; источники приведены у соответствующей функции.

<a id="method-capi_54c0703bc5f4dc8d"></a>
## `mpd_abs`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи модуля a. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Десятичный аргумент для вычисления модуля a. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_abs ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_abs`](../number.lm2#L9569):**

```lm2
number\decimal\mpdecimal\abs(input_result input_a input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpsignal.c:457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-457)

Источник: [mpdecimal.h.in:597](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L597) · [mpsignal.c:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L457) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_d83777c31763d2b4"></a>
## `mpd_abs_uint`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@const_mpd_t` | [in] Десятичное число, модуль которого преобразуется в возвращаемое нативное беззнаковое целое; знак игнорируется. Нецелые, специальные и выходящие за диапазон значения сообщают состояние недопустимой операции. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

**Тип результата LMX:** `mpd_uint_t`.

```c
mpd_uint_t mpd_abs_uint ( const mpd_t * a , mpd_context_t * ctx )
```

**Нативный результат:** `mpd_uint_t`.

**Форма вызова [`mpd_abs_uint`](../number.lm2#L7140):**

```lm2
number\decimal\mpdecimal\abs_uint(input_a input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpsignal.c:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-289)

Источник: [mpdecimal.h.in:574](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L574) · [mpsignal.c:289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L289) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_d87a24f4dd762bd7"></a>
## `mpd_add`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект, в который записывается a + b с округлением по ctx. Нужна память десятичного объекта, например полученного от mpd_qnew или mpd_new; прежнее числовое значение этого объекта не участвует в операции. |
| `a` | `@const_mpd_t` | [in] Первое десятичное слагаемое. |
| `b` | `@const_mpd_t` | [in] Второе десятичное слагаемое. |
| `ctx` | `@mpd_context_t` | [in,out] Настройки точности, границ показателя, округления и clamp. Операция также добавляет флаги возникших состояний в ctx.status и вызывает обработчик для состояний, выбранных в ctx.traps. |

```c
void mpd_add ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_add`](../number.lm2#L9342):**

```lm2
number\decimal\mpdecimal\add(input_result input_a input_b input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpsignal.c:495](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-495)

Источник: [mpdecimal.h.in:601](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L601) · [mpsignal.c:494](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L494) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203) · [context.c:277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/context.c#L277) · [mpalloc.c:180](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpalloc.c#L180)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_68ad8e1a4e9c673c"></a>
## `mpd_add_i32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a + b. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Первое слагаемое. |
| `b` | `int32_t` | [in] Второе слагаемое. Этот вариант принимает b как нативное целое и преобразует его в десятичное число для вычисления. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_add_i32 ( mpd_t * result , const mpd_t * a , int32_t b , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_add_i32`](../number.lm2#L8003):**

```lm2
number\decimal\mpdecimal\add_i32(input_result input_a input_b input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpsignal.c:519](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-519)

Источник: [mpdecimal.h.in:603](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L603) · [mpsignal.c:519](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L519) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_ff35a1f3c059c417"></a>
## `mpd_add_i64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a + b. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Первое слагаемое. |
| `b` | `int64_t` | [in] Второе слагаемое. Этот вариант принимает b как нативное целое и преобразует его в десятичное число для вычисления. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_add_i64 ( mpd_t * result , const mpd_t * a , int64_t b , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_add_i64`](../number.lm2#L8118):**

```lm2
number\decimal\mpdecimal\add_i64(input_result input_a input_b input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpsignal.c:528](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-528)

Источник: [mpdecimal.h.in:651](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L651) · [mpsignal.c:528](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L528) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_5ab9787ad4aaa6f6"></a>
## `mpd_add_ssize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a + b. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Первое слагаемое. |
| `b` | `mpd_ssize_t` | [in] Второе слагаемое. Этот вариант принимает b как нативное целое и преобразует его в десятичное число для вычисления. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_add_ssize ( mpd_t * result , const mpd_t * a , mpd_ssize_t b , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_add_ssize`](../number.lm2#L8289):**

```lm2
number\decimal\mpdecimal\add_ssize(input_result input_a input_b input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpsignal.c:511](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-511)

Источник: [mpdecimal.h.in:602](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L602) · [mpsignal.c:511](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L511) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_934ac655faad512b"></a>
## `mpd_add_u32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a + b. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Первое слагаемое. |
| `b` | `uint32_t` | [in] Второе слагаемое. Этот вариант принимает b как нативное целое и преобразует его в десятичное число для вычисления. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_add_u32 ( mpd_t * result , const mpd_t * a , uint32_t b , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_add_u32`](../number.lm2#L9878):**

```lm2
number\decimal\mpdecimal\add_u32(input_result input_a input_b input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpsignal.c:545](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-545)

Источник: [mpdecimal.h.in:605](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L605) · [mpsignal.c:545](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L545) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_d6030886b3dd0a2d"></a>
## `mpd_add_u64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a + b. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Первое слагаемое. |
| `b` | `uint64_t` | [in] Второе слагаемое. Этот вариант принимает b как нативное целое и преобразует его в десятичное число для вычисления. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_add_u64 ( mpd_t * result , const mpd_t * a , uint64_t b , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_add_u64`](../number.lm2#L9993):**

```lm2
number\decimal\mpdecimal\add_u64(input_result input_a input_b input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpsignal.c:554](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-554)

Источник: [mpdecimal.h.in:652](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L652) · [mpsignal.c:554](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L554) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_47dc88f2ac17b13d"></a>
## `mpd_add_uint`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a + b. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Первое слагаемое. |
| `b` | `mpd_uint_t` | [in] Второе слагаемое. Этот вариант принимает b как нативное целое и преобразует его в десятичное число для вычисления. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_add_uint ( mpd_t * result , const mpd_t * a , mpd_uint_t b , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_add_uint`](../number.lm2#L8497):**

```lm2
number\decimal\mpdecimal\add_uint(input_result input_a input_b input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpsignal.c:537](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-537)

Источник: [mpdecimal.h.in:604](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L604) · [mpsignal.c:537](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L537) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_05f50e34b898f9de"></a>
## `mpd_addstatus_raise`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@mpd_context_t` | Контекст десятичной арифметики: точность, границы показателя степени, режим округления, перехватываемые состояния и флаги состояния. |
| `flags` | `uint32_t` | Биты десятичных состояний для записи и, у сигнализирующего варианта, проверки по включённым trap. † |

```c
void mpd_addstatus_raise ( mpd_context_t * ctx , uint32_t flags )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_addstatus_raise`](../number.lm2#L7390):**

```lm2
number\decimal\mpdecimal\addstatus_raise(input_ctx input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [context.c:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=ru#line-278)

Источник: [mpdecimal.h.in:293](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L293) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_5115331037ec5e03"></a>
## `mpd_adjexp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `@const_mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

**Тип результата LMX:** `mpd_ssize_t`.

```c
mpd_ssize_t mpd_adjexp ( const mpd_t * dec )
```

Скорректированный показатель

**Нативный результат:** `mpd_ssize_t`.

**Форма вызова [`mpd_adjexp`](../number.lm2#L10871):**

```lm2
number\decimal\mpdecimal\adjexp(input_dec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-201)

Источник: [mpdecimal.c:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L199) · [mpdecimal.h.in:678](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L678) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Показательная функция](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%BA%D0%B0%D0%B7%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_5b44749eaae8e04f"></a>
## `mpd_alloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `nmemb` | `mpd_size_t` | Количество выделяемых элементов памяти. † |
| `size` | `mpd_size_t` | Размер каждого выделяемого элемента в байтах. † |

**Тип результата LMX:** `@`.

```c
void * mpd_alloc ( mpd_size_t nmemb , mpd_size_t size )
```

malloc с проверкой переполнения

**Нативный результат:** `void *`.

**Форма вызова [`mpd_alloc`](../number.lm2#L10425):**

```lm2
number\decimal\mpdecimal\alloc(input_nmemb input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpalloc.c:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpalloc.c&lang=ru#line-81)

Источник: [mpalloc.c:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpalloc.c#L79) · [mpdecimal.h.in:780](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L780)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_76fc50d7bdb2d43c"></a>
## `mpd_and`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи поцифрового логического AND над a и b. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Первый логический десятичный операнд: неотрицательный, с нулевым показателем и цифрами коэффициента 0 или 1. |
| `b` | `@const_mpd_t` | [in] Второй логический десятичный операнд: неотрицательный, с нулевым показателем и цифрами коэффициента 0 или 1. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_and ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_and`](../number.lm2#L9354):**

```lm2
number\decimal\mpdecimal\and(input_result input_a input_b input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpsignal.c:324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-324)

Источник: [mpdecimal.h.in:581](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L581) · [mpsignal.c:324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L324) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_2be2cd5f09d47060"></a>
## `mpd_arith_sign`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `@const_mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

**Тип результата LMX:** `int`.

```c
int mpd_arith_sign ( const mpd_t * dec )
```

1, если десятичное число положительное, -1, если десятичное число отрицательное.

**Нативный результат:** `int`.

**Форма вызова [`mpd_arith_sign`](../number.lm2#L10729):**

```lm2
number\decimal\mpdecimal\arith_sign(input_dec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:391](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-391)

Источник: [mpdecimal.c:389](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L389) · [mpdecimal.h.in:717](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L717) · [mpdecimal.h.in:718](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L718) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_a40066e5124980e8"></a>
## `mpd_as_uint128_triple`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@const_mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

**Тип результата LMX:** `mpd_uint128_triple_t`.

```c
mpd_uint128_triple_t mpd_as_uint128_triple ( const mpd_t * a )
```

**Нативный результат:** `mpd_uint128_triple_t`.

**Форма вызова [`mpd_as_uint128_triple`](../number.lm2#L10683):**

```lm2
number\decimal\mpdecimal\as_uint128_triple(input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:9140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-9140)

Источник: [mpdecimal.h.in:346](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L346) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_1fa56f95eb64471d"></a>
## `mpd_basiccontext`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@mpd_context_t` | Контекст десятичной арифметики: точность, границы показателя степени, режим округления, перехватываемые состояния и флаги состояния. |

```c
void mpd_basiccontext ( mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_basiccontext`](../number.lm2#L10935):**

```lm2
number\decimal\mpdecimal\basiccontext(input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [context.c:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=ru#line-114)

Источник: [mpdecimal.h.in:273](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L273) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_c6b7d5595383d43f"></a>
## `mpd_calloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `nmemb` | `mpd_size_t` | Количество выделяемых элементов памяти. † |
| `size` | `mpd_size_t` | Размер каждого выделяемого элемента в байтах. † |

**Тип результата LMX:** `@`.

```c
void * mpd_calloc ( mpd_size_t nmemb , mpd_size_t size )
```

calloc с проверкой переполнения

**Нативный результат:** `void *`.

**Форма вызова [`mpd_calloc`](../number.lm2#L10432):**

```lm2
number\decimal\mpdecimal\calloc(input_nmemb input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpalloc.c:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpalloc.c&lang=ru#line-95)

Источник: [mpalloc.c:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpalloc.c#L93) · [mpdecimal.h.in:781](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L781)

**По теме:** [DevDocs: calloc (связанная операция C)](https://devdocs.io/c/memory/calloc) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_bedc06eac1fdc8ca"></a>
## `mpd_callocfunc_em`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `nmemb` | `size_t` | Количество выделяемых элементов памяти. † |
| `size` | `size_t` | Размер каждого выделяемого элемента в байтах. † |

**Тип результата LMX:** `@`.

```c
void * mpd_callocfunc_em ( size_t nmemb , size_t size )
```

эмулировать calloc, если он недоступен

**Нативный результат:** `void *`.

**Форма вызова [`mpd_callocfunc_em`](../number.lm2#L11076):**

```lm2
number\decimal\mpdecimal\callocfunc_em(input_nmemb input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpalloc.c:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpalloc.c&lang=ru#line-56)

Источник: [mpalloc.c:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpalloc.c#L54) · [mpdecimal.h.in:778](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L778)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_0f5a5ffbe62022d2"></a>
## `mpd_canonical`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `a` | `@const_mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `ctx` | `@mpd_context_t` | Контекст десятичной арифметики: точность, границы показателя степени, режим округления, перехватываемые состояния и флаги состояния. |

```c
void mpd_canonical ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_canonical`](../number.lm2#L9577):**

```lm2
number\decimal\mpdecimal\canonical(input_result input_a input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpsignal.c:341](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-341)

Источник: [mpdecimal.h.in:583](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L583) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_1f59d9a8652c9d20"></a>
## `mpd_ceil`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи наименьшего целого значения, не меньшего a. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Десятичный аргумент для вычисления наименьшего целого значения, не меньшего a. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_ceil ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_ceil`](../number.lm2#L9586):**

```lm2
number\decimal\mpdecimal\ceil(input_result input_a input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpsignal.c:945](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-945)

Источник: [mpdecimal.h.in:647](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L647) · [mpsignal.c:945](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L945) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: ceil (связанная операция C)](https://devdocs.io/c/numeric/math/ceil) · [Википедия: Округление](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D1%80%D1%83%D0%B3%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_fc7cb7e461644a1c"></a>
## `mpd_check_nan`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `a` | `@const_mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `ctx` | `@mpd_context_t` | Контекст десятичной арифметики: точность, границы показателя степени, режим округления, перехватываемые состояния и флаги состояния. |

**Тип результата LMX:** `int`.

```c
int mpd_check_nan ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Нативный результат:** `int`.

**Форма вызова [`mpd_check_nan`](../number.lm2#L9555):**

```lm2
number\decimal\mpdecimal\check_nan(input_result input_a input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpsignal.c:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-96)

Источник: [mpdecimal.h.in:556](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L556) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_238596d59f321874"></a>
## `mpd_check_nans`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `a` | `@const_mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `b` | `@const_mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `ctx` | `@mpd_context_t` | Контекст десятичной арифметики: точность, границы показателя степени, режим округления, перехватываемые состояния и флаги состояния. |

**Тип результата LMX:** `int`.

```c
int mpd_check_nans ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Нативный результат:** `int`.

**Форма вызова [`mpd_check_nans`](../number.lm2#L9306):**

```lm2
number\decimal\mpdecimal\check_nans(input_result input_a input_b input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpsignal.c:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-107)

Источник: [mpdecimal.h.in:557](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L557) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_210e99190114787b"></a>
## `mpd_class`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@const_mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `ctx` | `@const_mpd_context_t` | Контекст десятичной арифметики: точность, границы показателя степени, режим округления, перехватываемые состояния и флаги состояния. |

**Тип результата LMX:** `const_char_ptr`.

```c
const char * mpd_class ( const mpd_t * a , const mpd_context_t * ctx )
```

class операнда. Возвращает pointer на имя константы.

**Нативный результат:** `const char *`.

**Форма вызова [`mpd_class`](../number.lm2#L7014):**

```lm2
number\decimal\mpdecimal\class(input_a input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:2770](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2770)

Источник: [mpdecimal.c:2768](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2768) · [mpdecimal.h.in:436](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L436) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_3ab4989bee4c367e"></a>
## `mpd_clear_flags`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

```c
void mpd_clear_flags ( mpd_t * result )
```

Очистить flag, сохранив атрибуты memory.

**Нативный результат:** `void`.

**Форма вызова [`mpd_clear_flags`](../number.lm2#L10977):**

```lm2
number\decimal\mpdecimal\clear_flags(input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:725](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-725)

Источник: [mpdecimal.c:723](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L723) · [mpdecimal.h.in:749](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L749) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_f8f815a30849e2a4"></a>
## `mpd_cmp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@const_mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `b` | `@const_mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `ctx` | `@mpd_context_t` | Контекст десятичной арифметики: точность, границы показателя степени, режим округления, перехватываемые состояния и флаги состояния. |

**Тип результата LMX:** `int`.

```c
int mpd_cmp ( const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Нативный результат:** `int`.

**Форма вызова [`mpd_cmp`](../number.lm2#L7070):**

```lm2
number\decimal\mpdecimal\cmp(input_a input_b input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpsignal.c:465](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-465)

Источник: [mpdecimal.h.in:598](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L598) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_8889ab3be814e46d"></a>
## `mpd_cmp_total`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@const_mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `b` | `@const_mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

**Тип результата LMX:** `int`.

```c
int mpd_cmp_total ( const mpd_t * a , const mpd_t * b )
```

Сравните операнды, используя общий порядок.

**Нативный результат:** `int`.

**Форма вызова [`mpd_cmp_total`](../number.lm2#L10706):**

```lm2
number\decimal\mpdecimal\cmp_total(input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:2381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2381)

Источник: [mpdecimal.c:2379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2379) · [mpdecimal.h.in:463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L463) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_cf962dd08bc51b90"></a>
## `mpd_cmp_total_mag`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@const_mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `b` | `@const_mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

**Тип результата LMX:** `int`.

```c
int mpd_cmp_total_mag ( const mpd_t * a , const mpd_t * b )
```

Сравните величину операндов, используя общий порядок.

**Нативный результат:** `int`.

**Форма вызова [`mpd_cmp_total_mag`](../number.lm2#L10713):**

```lm2
number\decimal\mpdecimal\cmp_total_mag(input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:2444](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2444)

Источник: [mpdecimal.c:2442](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2442) · [mpdecimal.h.in:464](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L464) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_513390e4d0eabf7c"></a>
## `mpd_compare`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `a` | `@const_mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `b` | `@const_mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `ctx` | `@mpd_context_t` | Контекст десятичной арифметики: точность, границы показателя степени, режим округления, перехватываемые состояния и флаги состояния. |

**Тип результата LMX:** `int`.

```c
int mpd_compare ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Нативный результат:** `int`.

**Форма вызова [`mpd_compare`](../number.lm2#L9315):**

```lm2
number\decimal\mpdecimal\compare(input_result input_a input_b input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpsignal.c:475](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-475)

Источник: [mpdecimal.h.in:599](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L599) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_940d8725ef7370e8"></a>
## `mpd_compare_signal`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `a` | `@const_mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `b` | `@const_mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `ctx` | `@mpd_context_t` | Контекст десятичной арифметики: точность, границы показателя степени, режим округления, перехватываемые состояния и флаги состояния. |

**Тип результата LMX:** `int`.

```c
int mpd_compare_signal ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Нативный результат:** `int`.

**Форма вызова [`mpd_compare_signal`](../number.lm2#L9324):**

```lm2
number\decimal\mpdecimal\compare_signal(input_result input_a input_b input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpsignal.c:485](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-485)

Источник: [mpdecimal.h.in:600](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L600) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_14e96d582e165003"></a>
## `mpd_compare_total`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `a` | `@const_mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `b` | `@const_mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

**Тип результата LMX:** `int`.

```c
int mpd_compare_total ( mpd_t * result , const mpd_t * a , const mpd_t * b )
```

Сравните a и b в общем порядке, преобразуйте обычный integer результат в десятичный и сохраните его в 'result'. Для удобства возвращается integer результат сравнения.

**Нативный результат:** `int`.

**Форма вызова [`mpd_compare_total`](../number.lm2#L8782):**

```lm2
number\decimal\mpdecimal\compare_total(input_result input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:2433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2433)

Источник: [mpdecimal.c:2427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2427) · [mpdecimal.h.in:465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L465) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_e6a9e9adeb873489"></a>
## `mpd_compare_total_mag`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `a` | `@const_mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `b` | `@const_mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

**Тип результата LMX:** `int`.

```c
int mpd_compare_total_mag ( mpd_t * result , const mpd_t * a , const mpd_t * b )
```

Сравните величину a и b в общем порядке, преобразуйте обычный integer результат в десятичный и сохраните его в 'result'. Для удобства возвращается integer результат сравнения.

**Нативный результат:** `int`.

**Форма вызова [`mpd_compare_total_mag`](../number.lm2#L8791):**

```lm2
number\decimal\mpdecimal\compare_total_mag(input_result input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:2463](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2463)

Источник: [mpdecimal.c:2457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2457) · [mpdecimal.h.in:466](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L466) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_b98bc7f7cfa2925c"></a>
## `mpd_copy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Исходное десятичное число для копирования. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_copy ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_copy`](../number.lm2#L9595):**

```lm2
number\decimal\mpdecimal\copy(input_result input_a input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpsignal.c:332](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-332)

Источник: [mpdecimal.h.in:582](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L582) · [mpsignal.c:332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L332) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_c9321b91f625da4d"></a>
## `mpd_copy_abs`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи модуля a. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Исходное десятичное число для копирования. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_copy_abs ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_copy_abs`](../number.lm2#L9604):**

```lm2
number\decimal\mpdecimal\copy_abs(input_result input_a input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpsignal.c:347](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-347)

Источник: [mpdecimal.h.in:584](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L584) · [mpsignal.c:347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L347) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_3e9e565af4d31c34"></a>
## `mpd_copy_flags`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `a` | `@const_mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

```c
void mpd_copy_flags ( mpd_t * result , const mpd_t * a )
```

Копировать flag, сохраняя атрибуты результата в memory.

**Нативный результат:** `void`.

**Форма вызова [`mpd_copy_flags`](../number.lm2#L7915):**

```lm2
number\decimal\mpdecimal\copy_flags(input_result input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:740](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-740)

Источник: [mpdecimal.c:738](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L738) · [mpdecimal.h.in:751](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L751) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_547d9548bddad85a"></a>
## `mpd_copy_negate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a с изменённым знаком. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Исходное десятичное число для копирования. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_copy_negate ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_copy_negate`](../number.lm2#L9613):**

```lm2
number\decimal\mpdecimal\copy_negate(input_result input_a input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpsignal.c:356](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-356)

Источник: [mpdecimal.h.in:585](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L585) · [mpsignal.c:356](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L356) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_143cf3cda58797c6"></a>
## `mpd_copy_sign`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи значения a со знаком b. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Исходное десятичное число для копирования. |
| `b` | `@const_mpd_t` | [in] Десятичное число, от которого берётся только знак результата копирования. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_copy_sign ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_copy_sign`](../number.lm2#L9364):**

```lm2
number\decimal\mpdecimal\copy_sign(input_result input_a input_b input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpsignal.c:365](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-365)

Источник: [mpdecimal.h.in:586](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L586) · [mpsignal.c:365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L365) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_65243e90af971d6b"></a>
## `mpd_defaultcontext`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@mpd_context_t` | Контекст десятичной арифметики: точность, границы показателя степени, режим округления, перехватываемые состояния и флаги состояния. |

```c
void mpd_defaultcontext ( mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_defaultcontext`](../number.lm2#L10941):**

```lm2
number\decimal\mpdecimal\defaultcontext(input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [context.c:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=ru#line-100)

Источник: [mpdecimal.h.in:272](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L272) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_61aef8140fda7f80"></a>
## `mpd_del`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `@mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

```c
void mpd_del ( mpd_t * dec )
```

Бесплатная десятичная дробь

**Нативный результат:** `void`.

**Форма вызова [`mpd_del`](../number.lm2#L10968):**

```lm2
number\decimal\mpdecimal\del(input_dec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:463](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-463)

Источник: [mpdecimal.c:461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L461) · [mpdecimal.h.in:788](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L788) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_89dbb5502f148d02"></a>
## `mpd_dflt_traphandler`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@mpd_context_t` | Контекст десятичной арифметики: точность, границы показателя степени, режим округления, перехватываемые состояния и флаги состояния. |

```c
void mpd_dflt_traphandler ( mpd_context_t * )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_dflt_traphandler`](../number.lm2#L10915):**

```lm2
number\decimal\mpdecimal\dflt_traphandler(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [context.c:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=ru#line-36)

Источник: [mpdecimal.h.in:266](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L266) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_d2ebf9001f6855f8"></a>
## `mpd_digits_to_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `digits` | `mpd_ssize_t` | Число десятичных цифр коэффициента для вычисления числа слов хранения. † |

**Тип результата LMX:** `mpd_ssize_t`.

```c
mpd_ssize_t mpd_digits_to_size ( mpd_ssize_t digits )
```

размер коэффициента, необходимый для хранения 'digits'

Размер коэффициента, необходимый для хранения 'digits'

**Нативный результат:** `mpd_ssize_t`.

**Форма вызова [`mpd_digits_to_size`](../number.lm2#L10477):**

```lm2
number\decimal\mpdecimal\digits_to_size(input_digits)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-247)

Источник: [mpdecimal.c:245](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L245) · [mpdecimal.h.in:687](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L687) · [mpdecimal.h.in:688](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L688)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_60e1bbab199aaa2e"></a>
## `mpd_div`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `q` | `@mpd_t` | [out] Подготовленный десятичный объект, в который записывается a / b с округлением по ctx. Нужна память десятичного объекта, например полученного от mpd_qnew или mpd_new; прежнее числовое значение этого объекта не участвует в операции. |
| `a` | `@const_mpd_t` | [in] Десятичное делимое: числитель частного. |
| `b` | `@const_mpd_t` | [in] Десятичный делитель: знаменатель частного; нулевое значение обрабатывается по правилам флагов состояния десятичной арифметики. |
| `ctx` | `@mpd_context_t` | [in,out] Настройки точности, границ показателя, округления и clamp. Операция также добавляет флаги возникших состояний в ctx.status и вызывает обработчик для состояний, выбранных в ctx.traps. |

```c
void mpd_div ( mpd_t * q , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_div`](../number.lm2#L9254):**

```lm2
number\decimal\mpdecimal\div(input_q input_a input_b input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpsignal.c:615](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-615)

Источник: [mpdecimal.h.in:611](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L611) · [mpsignal.c:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L614) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203) · [context.c:277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/context.c#L277) · [mpalloc.c:180](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpalloc.c#L180)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_4087326395df3b88"></a>
## `mpd_div_i32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a / b. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Делимое (числитель). |
| `b` | `int32_t` | [in] Делитель (знаменатель). Этот вариант принимает b как нативное целое и преобразует его в десятичное число для вычисления. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_div_i32 ( mpd_t * result , const mpd_t * a , int32_t b , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_div_i32`](../number.lm2#L8014):**

```lm2
number\decimal\mpdecimal\div_i32(input_result input_a input_b input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpsignal.c:631](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-631)

Источник: [mpdecimal.h.in:613](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L613) · [mpsignal.c:631](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L631) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_450753ba58feee93"></a>
## `mpd_div_i64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a / b. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Делимое (числитель). |
| `b` | `int64_t` | [in] Делитель (знаменатель). Этот вариант принимает b как нативное целое и преобразует его в десятичное число для вычисления. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_div_i64 ( mpd_t * result , const mpd_t * a , int64_t b , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_div_i64`](../number.lm2#L8129):**

```lm2
number\decimal\mpdecimal\div_i64(input_result input_a input_b input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpsignal.c:640](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-640)

Источник: [mpdecimal.h.in:655](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L655) · [mpsignal.c:640](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L640) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_34bd045475ff1594"></a>
## `mpd_div_ssize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a / b. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Делимое (числитель). |
| `b` | `mpd_ssize_t` | [in] Делитель (знаменатель). Этот вариант принимает b как нативное целое и преобразует его в десятичное число для вычисления. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_div_ssize ( mpd_t * result , const mpd_t * a , mpd_ssize_t b , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_div_ssize`](../number.lm2#L8300):**

```lm2
number\decimal\mpdecimal\div_ssize(input_result input_a input_b input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpsignal.c:623](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-623)

Источник: [mpdecimal.h.in:612](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L612) · [mpsignal.c:623](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L623) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_b7f6baae61fd6c0d"></a>
## `mpd_div_u32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a / b. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Делимое (числитель). |
| `b` | `uint32_t` | [in] Делитель (знаменатель). Этот вариант принимает b как нативное целое и преобразует его в десятичное число для вычисления. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_div_u32 ( mpd_t * result , const mpd_t * a , uint32_t b , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_div_u32`](../number.lm2#L9889):**

```lm2
number\decimal\mpdecimal\div_u32(input_result input_a input_b input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpsignal.c:657](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-657)

Источник: [mpdecimal.h.in:615](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L615) · [mpsignal.c:657](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L657) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_b42ee3d1a7292eef"></a>
## `mpd_div_u64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a / b. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Делимое (числитель). |
| `b` | `uint64_t` | [in] Делитель (знаменатель). Этот вариант принимает b как нативное целое и преобразует его в десятичное число для вычисления. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_div_u64 ( mpd_t * result , const mpd_t * a , uint64_t b , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_div_u64`](../number.lm2#L10004):**

```lm2
number\decimal\mpdecimal\div_u64(input_result input_a input_b input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpsignal.c:666](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-666)

Источник: [mpdecimal.h.in:656](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L656) · [mpsignal.c:666](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L666) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_1ef91d7a09b0ec73"></a>
## `mpd_div_uint`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a / b. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Делимое (числитель). |
| `b` | `mpd_uint_t` | [in] Делитель (знаменатель). Этот вариант принимает b как нативное целое и преобразует его в десятичное число для вычисления. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_div_uint ( mpd_t * result , const mpd_t * a , mpd_uint_t b , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_div_uint`](../number.lm2#L8508):**

```lm2
number\decimal\mpdecimal\div_uint(input_result input_a input_b input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpsignal.c:649](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-649)

Источник: [mpdecimal.h.in:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L614) · [mpsignal.c:649](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L649) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_bb54c979b38dde56"></a>
## `mpd_divint`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `q` | `@mpd_t` | [out] Подготовленный десятичный объект для записи целой части частного a / b. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Делимое. |
| `b` | `@const_mpd_t` | [in] Делитель. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_divint ( mpd_t * q , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_divint`](../number.lm2#L9264):**

```lm2
number\decimal\mpdecimal\divint(input_q input_a input_b input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpsignal.c:683](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-683)

Источник: [mpdecimal.h.in:617](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L617) · [mpsignal.c:683](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L683) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_d7be5b6faaabec8e"></a>
## `mpd_divmod`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `q` | `@mpd_t` | [out] Подготовленный десятичный объект для целой части частного. |
| `r` | `@mpd_t` | [out] Подготовленный десятичный объект для остатка. |
| `a` | `@const_mpd_t` | [in] Делимое для вычисления частного и остатка. |
| `b` | `@const_mpd_t` | [in] Делитель для вычисления частного и остатка. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_divmod ( mpd_t * q , mpd_t * r , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_divmod`](../number.lm2#L10100):**

```lm2
number\decimal\mpdecimal\divmod(input_q input_r input_a input_b input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpsignal.c:675](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-675)

Источник: [mpdecimal.h.in:616](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L616) · [mpsignal.c:675](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L675) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_4d622cdac52ff6a9"></a>
## `mpd_etiny`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@const_mpd_context_t` | Контекст десятичной арифметики: точность, границы показателя степени, режим округления, перехватываемые состояния и флаги состояния. |

**Тип результата LMX:** `mpd_ssize_t`.

```c
mpd_ssize_t mpd_etiny ( const mpd_context_t * ctx )
```

Этини

**Нативный результат:** `mpd_ssize_t`.

**Форма вызова [`mpd_etiny`](../number.lm2#L10632):**

```lm2
number\decimal\mpdecimal\etiny(input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-208)

Источник: [mpdecimal.c:206](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L206) · [mpdecimal.h.in:679](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L679) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_9af891476ec58b63"></a>
## `mpd_etop`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@const_mpd_context_t` | Контекст десятичной арифметики: точность, границы показателя степени, режим округления, перехватываемые состояния и флаги состояния. |

**Тип результата LMX:** `mpd_ssize_t`.

```c
mpd_ssize_t mpd_etop ( const mpd_context_t * ctx )
```

Etop: используется для складывания с зажимом IEEE.

**Нативный результат:** `mpd_ssize_t`.

**Форма вызова [`mpd_etop`](../number.lm2#L10639):**

```lm2
number\decimal\mpdecimal\etop(input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-215)

Источник: [mpdecimal.c:213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L213) · [mpdecimal.h.in:680](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L680) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_911d210cfafc27e6"></a>
## `mpd_exp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи натуральной экспоненты a. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Десятичный аргумент для вычисления натуральной экспоненты a. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_exp ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_exp`](../number.lm2#L9622):**

```lm2
number\decimal\mpdecimal\exp(input_result input_a input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpsignal.c:691](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-691)

Источник: [mpdecimal.h.in:618](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L618) · [mpsignal.c:691](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L691) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: exp (связанная операция C)](https://devdocs.io/c/numeric/math/exp) · [Википедия: Показательная функция](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%BA%D0%B0%D0%B7%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_fae44d789ee3a2fa"></a>
## `mpd_exp_digits`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `exp` | `mpd_ssize_t` | Десятичный показатель, число цифр записи которого определяется. † |

**Тип результата LMX:** `int`.

```c
int mpd_exp_digits ( mpd_ssize_t exp )
```

количество цифр в показателе степени, неопределенное для MPD_SSIZE_MIN

Количество цифр в показателе степени. Не определено для MPD_SSIZE_MIN.

**Нативный результат:** `int`.

**Форма вызова [`mpd_exp_digits`](../number.lm2#L10487):**

```lm2
number\decimal\mpdecimal\exp_digits(input_exp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-257)

Источник: [mpdecimal.c:255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L255) · [mpdecimal.h.in:689](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L689) · [mpdecimal.h.in:690](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L690)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Показательная функция](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%BA%D0%B0%D0%B7%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_13ce664c69c3655c"></a>
## `mpd_export_u16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rdata` | `@@uint16_t` | Адрес указателя на выходной массив цифр; экспорт заполняет его цифрами выбранного основания. † |
| `rlen` | `size_t` | Доступная длина выходного массива в цифрах uint16_t или uint32_t. † |
| `base` | `uint32_t` | Основание внешнего представления беззнаковыми цифрами. † |
| `src` | `@const_mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `ctx` | `@mpd_context_t` | Контекст десятичной арифметики: точность, границы показателя степени, режим округления, перехватываемые состояния и флаги состояния. |

**Тип результата LMX:** `size_t`.

```c
size_t mpd_export_u16 ( uint16_t * * rdata , size_t rlen , uint32_t base , const mpd_t * src , mpd_context_t * ctx )
```

**Нативный результат:** `size_t`.

**Форма вызова [`mpd_export_u16`](../number.lm2#L10331):**

```lm2
number\decimal\mpdecimal\export_u16(input_rdata input_rlen input_base input_src input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpsignal.c:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-66)

Источник: [mpdecimal.h.in:553](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L553) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_6a144a1d01f65d62"></a>
## `mpd_export_u32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rdata` | `@@uint32_t` | Адрес указателя на выходной массив цифр; экспорт заполняет его цифрами выбранного основания. † |
| `rlen` | `size_t` | Доступная длина выходного массива в цифрах uint16_t или uint32_t. † |
| `base` | `uint32_t` | Основание внешнего представления беззнаковыми цифрами. † |
| `src` | `@const_mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `ctx` | `@mpd_context_t` | Контекст десятичной арифметики: точность, границы показателя степени, режим округления, перехватываемые состояния и флаги состояния. |

**Тип результата LMX:** `size_t`.

```c
size_t mpd_export_u32 ( uint32_t * * rdata , size_t rlen , uint32_t base , const mpd_t * src , mpd_context_t * ctx )
```

**Нативный результат:** `size_t`.

**Форма вызова [`mpd_export_u32`](../number.lm2#L10371):**

```lm2
number\decimal\mpdecimal\export_u32(input_rdata input_rlen input_base input_src input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpsignal.c:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-77)

Источник: [mpdecimal.h.in:554](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L554) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_661fc13c131a8684"></a>
## `mpd_finalize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [in,out] Уже вычисленный десятичный результат, который требуется округлить и привести к точности, границам показателя и правилам clamp контекста. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_finalize ( mpd_t * result , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_finalize`](../number.lm2#L10053):**

```lm2
number\decimal\mpdecimal\finalize(input_result input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpsignal.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-88)

Источник: [mpdecimal.h.in:555](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L555) · [mpsignal.c:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L88) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_ed38237e0b8e590b"></a>
## `mpd_floor`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи наибольшего целого значения, не превышающего a. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Десятичный аргумент для вычисления наибольшего целого значения, не превышающего a. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_floor ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_floor`](../number.lm2#L9631):**

```lm2
number\decimal\mpdecimal\floor(input_result input_a input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpsignal.c:937](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-937)

Источник: [mpdecimal.h.in:646](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L646) · [mpsignal.c:937](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L937) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: floor (связанная операция C)](https://devdocs.io/c/numeric/math/floor) · [Википедия: Округление](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D1%80%D1%83%D0%B3%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_01bc734b808fcb23"></a>
## `mpd_fma`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a * b + c с одним окончательным округлением. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Первый множитель. |
| `b` | `@const_mpd_t` | [in] Второй множитель. |
| `c` | `@const_mpd_t` | [in] Число, прибавляемое к точному произведению до окончательного округления. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_fma ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_t * c , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_fma`](../number.lm2#L9215):**

```lm2
number\decimal\mpdecimal\fma(input_result input_a input_b input_c input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpsignal.c:699](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-699)

Источник: [mpdecimal.h.in:619](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L619) · [mpsignal.c:699](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L699) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_7b783662234827b7"></a>
## `mpd_format`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `@const_mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `fmt` | `const_char_ptr` | Строка формата, описывающая преобразование значений в текст или из текста. † |
| `ctx` | `@mpd_context_t` | Контекст десятичной арифметики: точность, границы показателя степени, режим округления, перехватываемые состояния и флаги состояния. |

**Тип результата LMX:** `@char`.

```c
char * mpd_format ( const mpd_t * dec , const char * fmt , mpd_context_t * ctx )
```

Сигнальные оболочки для тихих function в mpdecimal.c.

**Нативный результат:** `char *`.

**Форма вызова [`mpd_format`](../number.lm2#L6981):**

```lm2
number\decimal\mpdecimal\format(input_dec input_fmt input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpsignal.c:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-38)

Источник: [mpsignal.c:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L34) · [mpdecimal.h.in:550](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L550) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Экспоненциальная запись](https://ru.wikipedia.org/wiki/%D0%AD%D0%BA%D1%81%D0%BF%D0%BE%D0%BD%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_d38f4f547251826e"></a>
## `mpd_fprint`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `@FILE` | Файловый поток C, используемый операцией. † |
| `dec` | `@const_mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

```c
void mpd_fprint ( FILE * file , const mpd_t * dec )
```

вывод в файл

Следующие две function в основном предназначены для отладки.

**Нативный результат:** `void`.

**Форма вызова [`mpd_fprint`](../number.lm2#L6883):**

```lm2
number\decimal\mpdecimal\fprint(input_file input_dec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [io.c:1583](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=ru#line-1583)

Источник: [io.c:1581](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/io.c#L1581) · [mpdecimal.h.in:385](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L385) · [mpdecimal.h.in:386](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L386) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_1bbb20a34c40ade4"></a>
## `mpd_from_uint128_triple`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `triple` | `@const_mpd_uint128_triple_t` | Структурное представление знака, 128-битного коэффициента и десятичного показателя для импорта. † |
| `status` | `@uint32_t` | Накопитель битовых флагов, в который побитовым OR добавляются состояния арифметики, преобразования или выделения памяти. † |

**Тип результата LMX:** `int`.

```c
int mpd_from_uint128_triple ( mpd_t * result , const mpd_uint128_triple_t * triple , uint32_t * status )
```

**Нативный результат:** `int`.

**Форма вызова [`mpd_from_uint128_triple`](../number.lm2#L10040):**

```lm2
number\decimal\mpdecimal\from_uint128_triple(input_result input_triple input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:8916](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-8916)

Источник: [mpdecimal.h.in:345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L345) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_435e1aecebe478d0"></a>
## `mpd_get_i32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@const_mpd_t` | [in] Десятичное число для преобразования в нативное целое, возвращаемое этим вариантом. Состояния преобразования сообщаются через status либо ctx. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

**Тип результата LMX:** `int32_t`.

```c
int32_t mpd_get_i32 ( const mpd_t * a , mpd_context_t * ctx )
```

**Нативный результат:** `int32_t`.

**Форма вызова [`mpd_get_i32`](../number.lm2#L7099):**

```lm2
number\decimal\mpdecimal\get_i32(input_a input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpsignal.c:254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-254)

Источник: [mpdecimal.h.in:575](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L575) · [mpsignal.c:254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L254) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_0afad6e2901594f6"></a>
## `mpd_get_i64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@const_mpd_t` | [in] Десятичное число для преобразования в нативное целое, возвращаемое этим вариантом. Состояния преобразования сообщаются через status либо ctx. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

**Тип результата LMX:** `int64_t`.

```c
int64_t mpd_get_i64 ( const mpd_t * a , mpd_context_t * ctx )
```

**Нативный результат:** `int64_t`.

**Форма вызова [`mpd_get_i64`](../number.lm2#L7112):**

```lm2
number\decimal\mpdecimal\get_i64(input_a input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpsignal.c:266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-266)

Источник: [mpdecimal.h.in:578](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L578) · [mpsignal.c:266](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L266) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_5242fb07e1bc2329"></a>
## `mpd_get_ssize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@const_mpd_t` | [in] Десятичное число для преобразования в нативное целое, возвращаемое этим вариантом. Состояния преобразования сообщаются через status либо ctx. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

**Тип результата LMX:** `mpd_ssize_t`.

```c
mpd_ssize_t mpd_get_ssize ( const mpd_t * a , mpd_context_t * ctx )
```

преобразовать mpd в integer со знаком

**Нативный результат:** `mpd_ssize_t`.

**Форма вызова [`mpd_get_ssize`](../number.lm2#L7126):**

```lm2
number\decimal\mpdecimal\get_ssize(input_a input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpsignal.c:243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-243)

Источник: [mpsignal.c:241](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L241) · [mpdecimal.h.in:572](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L572) · [mpsignal.c:243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L243) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_5b6b75c11601fb0b"></a>
## `mpd_get_u32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@const_mpd_t` | [in] Десятичное число для преобразования в нативное целое, возвращаемое этим вариантом. Состояния преобразования сообщаются через status либо ctx. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

**Тип результата LMX:** `uint32_t`.

```c
uint32_t mpd_get_u32 ( const mpd_t * a , mpd_context_t * ctx )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`mpd_get_u32`](../number.lm2#L7161):**

```lm2
number\decimal\mpdecimal\get_u32(input_a input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpsignal.c:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-300)

Источник: [mpdecimal.h.in:576](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L576) · [mpsignal.c:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L300) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_712d27a88a56aeaa"></a>
## `mpd_get_u64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@const_mpd_t` | [in] Десятичное число для преобразования в нативное целое, возвращаемое этим вариантом. Состояния преобразования сообщаются через status либо ctx. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

**Тип результата LMX:** `uint64_t`.

```c
uint64_t mpd_get_u64 ( const mpd_t * a , mpd_context_t * ctx )
```

**Нативный результат:** `uint64_t`.

**Форма вызова [`mpd_get_u64`](../number.lm2#L7174):**

```lm2
number\decimal\mpdecimal\get_u64(input_a input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpsignal.c:312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-312)

Источник: [mpdecimal.h.in:579](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L579) · [mpsignal.c:312](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L312) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_70c1fc322c4abf05"></a>
## `mpd_get_uint`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@const_mpd_t` | [in] Десятичное число для преобразования в нативное целое, возвращаемое этим вариантом. Состояния преобразования сообщаются через status либо ctx. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

**Тип результата LMX:** `mpd_uint_t`.

```c
mpd_uint_t mpd_get_uint ( const mpd_t * a , mpd_context_t * ctx )
```

**Нативный результат:** `mpd_uint_t`.

**Форма вызова [`mpd_get_uint`](../number.lm2#L7148):**

```lm2
number\decimal\mpdecimal\get_uint(input_a input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpsignal.c:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-278)

Источник: [mpdecimal.h.in:573](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L573) · [mpsignal.c:278](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L278) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_13172771ffe6e2ab"></a>
## `mpd_getclamp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@const_mpd_context_t` | Контекст десятичной арифметики: точность, границы показателя степени, режим округления, перехватываемые состояния и флаги состояния. |

**Тип результата LMX:** `int`.

```c
int mpd_getclamp ( const mpd_context_t * ctx )
```

**Нативный результат:** `int`.

**Форма вызова [`mpd_getclamp`](../number.lm2#L10609):**

```lm2
number\decimal\mpdecimal\getclamp(input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [context.c:184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=ru#line-184)

Источник: [mpdecimal.h.in:282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L282) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_145070c7718f46fe"></a>
## `mpd_getcr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@const_mpd_context_t` | Контекст десятичной арифметики: точность, границы показателя степени, режим округления, перехватываемые состояния и флаги состояния. |

**Тип результата LMX:** `int`.

```c
int mpd_getcr ( const mpd_context_t * ctx )
```

**Нативный результат:** `int`.

**Форма вызова [`mpd_getcr`](../number.lm2#L10615):**

```lm2
number\decimal\mpdecimal\getcr(input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [context.c:190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=ru#line-190)

Источник: [mpdecimal.h.in:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L283) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_6fedd5139b965241"></a>
## `mpd_getemax`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@const_mpd_context_t` | Контекст десятичной арифметики: точность, границы показателя степени, режим округления, перехватываемые состояния и флаги состояния. |

**Тип результата LMX:** `mpd_ssize_t`.

```c
mpd_ssize_t mpd_getemax ( const mpd_context_t * ctx )
```

**Нативный результат:** `mpd_ssize_t`.

**Форма вызова [`mpd_getemax`](../number.lm2#L10645):**

```lm2
number\decimal\mpdecimal\getemax(input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [context.c:154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=ru#line-154)

Источник: [mpdecimal.h.in:277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L277) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_4a1f18758f1a2cb7"></a>
## `mpd_getemin`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@const_mpd_context_t` | Контекст десятичной арифметики: точность, границы показателя степени, режим округления, перехватываемые состояния и флаги состояния. |

**Тип результата LMX:** `mpd_ssize_t`.

```c
mpd_ssize_t mpd_getemin ( const mpd_context_t * ctx )
```

**Нативный результат:** `mpd_ssize_t`.

**Форма вызова [`mpd_getemin`](../number.lm2#L10651):**

```lm2
number\decimal\mpdecimal\getemin(input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [context.c:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=ru#line-160)

Источник: [mpdecimal.h.in:278](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L278) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_08b7c7e3c17d284b"></a>
## `mpd_getprec`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@const_mpd_context_t` | Контекст десятичной арифметики: точность, границы показателя степени, режим округления, перехватываемые состояния и флаги состояния. |

**Тип результата LMX:** `mpd_ssize_t`.

```c
mpd_ssize_t mpd_getprec ( const mpd_context_t * ctx )
```

**Нативный результат:** `mpd_ssize_t`.

**Форма вызова [`mpd_getprec`](../number.lm2#L10657):**

```lm2
number\decimal\mpdecimal\getprec(input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [context.c:148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=ru#line-148)

Источник: [mpdecimal.h.in:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L276) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_7c729c39c08813ba"></a>
## `mpd_getround`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@const_mpd_context_t` | Контекст десятичной арифметики: точность, границы показателя степени, режим округления, перехватываемые состояния и флаги состояния. |

**Тип результата LMX:** `int`.

```c
int mpd_getround ( const mpd_context_t * ctx )
```

**Нативный результат:** `int`.

**Форма вызова [`mpd_getround`](../number.lm2#L10621):**

```lm2
number\decimal\mpdecimal\getround(input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [context.c:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=ru#line-166)

Источник: [mpdecimal.h.in:279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L279) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Округление](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D1%80%D1%83%D0%B3%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_ff82cbb5d5755068"></a>
## `mpd_getstatus`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@const_mpd_context_t` | Контекст десятичной арифметики: точность, границы показателя степени, режим округления, перехватываемые состояния и флаги состояния. |

**Тип результата LMX:** `uint32_t`.

```c
uint32_t mpd_getstatus ( const mpd_context_t * ctx )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`mpd_getstatus`](../number.lm2#L10667):**

```lm2
number\decimal\mpdecimal\getstatus(input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [context.c:178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=ru#line-178)

Источник: [mpdecimal.h.in:281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L281) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_529227235a96e38d"></a>
## `mpd_gettraps`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@const_mpd_context_t` | Контекст десятичной арифметики: точность, границы показателя степени, режим округления, перехватываемые состояния и флаги состояния. |

**Тип результата LMX:** `uint32_t`.

```c
uint32_t mpd_gettraps ( const mpd_context_t * ctx )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`mpd_gettraps`](../number.lm2#L10673):**

```lm2
number\decimal\mpdecimal\gettraps(input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [context.c:172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=ru#line-172)

Источник: [mpdecimal.h.in:280](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L280) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_c4ca99e5dfe1c8ed"></a>
## `mpd_ieee_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@mpd_context_t` | Контекст десятичной арифметики: точность, границы показателя степени, режим округления, перехватываемые состояния и флаги состояния. |
| `bits` | `int` | Требуемая разрядность формата обмена IEEE decimal в битах. † |

**Тип результата LMX:** `int`.

```c
int mpd_ieee_context ( mpd_context_t * ctx , int bits )
```

**Нативный результат:** `int`.

**Форма вызова [`mpd_ieee_context`](../number.lm2#L7280):**

```lm2
number\decimal\mpdecimal\ieee_context(input_ctx input_bits)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [context.c:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=ru#line-128)

Источник: [mpdecimal.h.in:274](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L274) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_08e799d296751bd7"></a>
## `mpd_import_u16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `srcdata` | `const_uint16_t_ptr` | Входной массив беззнаковых цифр в заданном основании, начиная с младшей. † |
| `srclen` | `size_t` | Число цифр заданного основания в srcdata. † |
| `srcsign` | `uint8_t` | Знак, присваиваемый импортируемому модулю числа. † |
| `base` | `uint32_t` | Основание внешнего представления беззнаковыми цифрами. † |
| `ctx` | `@mpd_context_t` | Контекст десятичной арифметики: точность, границы показателя степени, режим округления, перехватываемые состояния и флаги состояния. |

```c
void mpd_import_u16 ( mpd_t * result , const uint16_t * srcdata , size_t srclen , uint8_t srcsign , uint32_t base , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_import_u16`](../number.lm2#L7502):**

```lm2
number\decimal\mpdecimal\import_u16(input_result input_srcdata input_srclen input_srcsign input_base input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpsignal.c:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-48)

Источник: [mpdecimal.h.in:551](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L551) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_eccd2c01e9a87a8f"></a>
## `mpd_import_u32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `srcdata` | `const_uint32_t_ptr` | Входной массив беззнаковых цифр в заданном основании, начиная с младшей. † |
| `srclen` | `size_t` | Число цифр заданного основания в srcdata. † |
| `srcsign` | `uint8_t` | Знак, присваиваемый импортируемому модулю числа. † |
| `base` | `uint32_t` | Основание внешнего представления беззнаковыми цифрами. † |
| `ctx` | `@mpd_context_t` | Контекст десятичной арифметики: точность, границы показателя степени, режим округления, перехватываемые состояния и флаги состояния. |

```c
void mpd_import_u32 ( mpd_t * result , const uint32_t * srcdata , size_t srclen , uint8_t srcsign , uint32_t base , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_import_u32`](../number.lm2#L7546):**

```lm2
number\decimal\mpdecimal\import_u32(input_result input_srcdata input_srclen input_srcsign input_base input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpsignal.c:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-57)

Источник: [mpdecimal.h.in:552](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L552) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_a6f52e7342ecca20"></a>
## `mpd_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@mpd_context_t` | Контекст десятичной арифметики: точность, границы показателя степени, режим округления, перехватываемые состояния и флаги состояния. |
| `prec` | `mpd_ssize_t` | Требуемая арифметическая точность операции. † |

```c
void mpd_init ( mpd_context_t * ctx , mpd_ssize_t prec )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_init`](../number.lm2#L7359):**

```lm2
number\decimal\mpdecimal\init(input_ctx input_prec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [context.c:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=ru#line-67)

Источник: [mpdecimal.h.in:269](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L269) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_ac06d3393d94ae30"></a>
## `mpd_invert`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи поцифрового логического дополнения a. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Логический десятичный операнд: неотрицательное целое с нулевым показателем и цифрами коэффициента только 0 или 1. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_invert ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_invert`](../number.lm2#L9641):**

```lm2
number\decimal\mpdecimal\invert(input_result input_a input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpsignal.c:374](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-374)

Источник: [mpdecimal.h.in:587](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L587) · [mpsignal.c:374](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L374) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_e22525231df81cfb"></a>
## `mpd_invroot`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи величины 1/sqrt(a). Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Десятичный аргумент для вычисления величины 1/sqrt(a). |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_invroot ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_invroot`](../number.lm2#L9650):**

```lm2
number\decimal\mpdecimal\invroot(input_result input_a input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpsignal.c:961](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-961)

Источник: [mpdecimal.h.in:649](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L649) · [mpsignal.c:961](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L961) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_a2f12331cb3937ba"></a>
## `mpd_iscanonical`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `@const_mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

**Тип результата LMX:** `int`.

```c
int mpd_iscanonical ( const mpd_t * dec )
```

Канонический

**Нативный результат:** `int`.

**Форма вызова [`mpd_iscanonical`](../number.lm2#L10735):**

```lm2
number\decimal\mpdecimal\iscanonical(input_dec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-265)

Источник: [mpdecimal.c:263](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L263) · [mpdecimal.h.in:691](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L691) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_71ec1312554d65d6"></a>
## `mpd_isconst_data`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `@const_mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

**Тип результата LMX:** `int`.

```c
int mpd_isconst_data ( const mpd_t * dec )
```

Данные десятичной дроби являются константой

**Нативный результат:** `int`.

**Форма вызова [`mpd_isconst_data`](../number.lm2#L10741):**

```lm2
number\decimal\mpdecimal\isconst_data(input_dec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:440](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-440)

Источник: [mpdecimal.c:438](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L438) · [mpdecimal.h.in:725](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L725) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_5e5c6e384e7409b8"></a>
## `mpd_isdynamic`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `@const_mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

**Тип результата LMX:** `int`.

```c
int mpd_isdynamic ( const mpd_t * dec )
```

Динамический десятичный

**Нативный результат:** `int`.

**Форма вызова [`mpd_isdynamic`](../number.lm2#L10747):**

```lm2
number\decimal\mpdecimal\isdynamic(input_dec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-405)

Источник: [mpdecimal.c:403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L403) · [mpdecimal.h.in:720](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L720) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_d73a84583b8f4765"></a>
## `mpd_isdynamic_data`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `@const_mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

**Тип результата LMX:** `int`.

```c
int mpd_isdynamic_data ( const mpd_t * dec )
```

Данные десятичной дроби являются динамическими

**Нативный результат:** `int`.

**Форма вызова [`mpd_isdynamic_data`](../number.lm2#L10753):**

```lm2
number\decimal\mpdecimal\isdynamic_data(input_dec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-419)

Источник: [mpdecimal.c:417](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L417) · [mpdecimal.h.in:722](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L722) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_f5dd710f31057ab6"></a>
## `mpd_iseven`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `@const_mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

**Тип результата LMX:** `int`.

```c
int mpd_iseven ( const mpd_t * dec )
```

даже десятичное, определено только для целых чисел

Четное: Не определено для нецелых чисел!

**Нативный результат:** `int`.

**Форма вызова [`mpd_iseven`](../number.lm2#L10759):**

```lm2
number\decimal\mpdecimal\iseven(input_dec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:1042](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1042)

Источник: [mpdecimal.c:1040](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1040) · [mpdecimal.h.in:713](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L713) · [mpdecimal.h.in:714](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L714) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_6a6b415d6a11242a"></a>
## `mpd_isfinite`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `@const_mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

**Тип результата LMX:** `int`.

```c
int mpd_isfinite ( const mpd_t * dec )
```

Конечный

**Нативный результат:** `int`.

**Форма вызова [`mpd_isfinite`](../number.lm2#L10765):**

```lm2
number\decimal\mpdecimal\isfinite(input_dec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:273](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-273)

Источник: [mpdecimal.c:271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L271) · [mpdecimal.h.in:692](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L692) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_c7b483e2e0620cda"></a>
## `mpd_isinfinite`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `@const_mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

**Тип результата LMX:** `int`.

```c
int mpd_isinfinite ( const mpd_t * dec )
```

бесконечный

**Нативный результат:** `int`.

**Форма вызова [`mpd_isinfinite`](../number.lm2#L10771):**

```lm2
number\decimal\mpdecimal\isinfinite(input_dec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:280](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-280)

Источник: [mpdecimal.c:278](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L278) · [mpdecimal.h.in:693](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L693) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_fd44a07c1065ed64"></a>
## `mpd_isinteger`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `@const_mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

**Тип результата LMX:** `int`.

```c
int mpd_isinteger ( const mpd_t * dec )
```

integer

**Нативный результат:** `int`.

**Форма вызова [`mpd_isinteger`](../number.lm2#L10777):**

```lm2
number\decimal\mpdecimal\isinteger(input_dec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:963](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-963)

Источник: [mpdecimal.c:961](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L961) · [mpdecimal.h.in:694](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L694) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_f9b9bcda6a9ed3b3"></a>
## `mpd_isnan`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `@const_mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

**Тип результата LMX:** `int`.

```c
int mpd_isnan ( const mpd_t * dec )
```

NaN

**Нативный результат:** `int`.

**Форма вызова [`mpd_isnan`](../number.lm2#L10783):**

```lm2
number\decimal\mpdecimal\isnan(input_dec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-287)

Источник: [mpdecimal.c:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L285) · [mpdecimal.h.in:695](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L695) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_592e38f9dfe2d49d"></a>
## `mpd_isnegative`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `@const_mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

**Тип результата LMX:** `int`.

```c
int mpd_isnegative ( const mpd_t * dec )
```

Отрицательный

**Нативный результат:** `int`.

**Форма вызова [`mpd_isnegative`](../number.lm2#L10789):**

```lm2
number\decimal\mpdecimal\isnegative(input_dec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-294)

Источник: [mpdecimal.c:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L292) · [mpdecimal.h.in:696](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L696) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_0475f1eeda7df703"></a>
## `mpd_isnormal`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `@const_mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `ctx` | `@const_mpd_context_t` | Контекст десятичной арифметики: точность, границы показателя степени, режим округления, перехватываемые состояния и флаги состояния. |

**Тип результата LMX:** `int`.

```c
int mpd_isnormal ( const mpd_t * dec , const mpd_context_t * ctx )
```

Нормальный

**Нативный результат:** `int`.

**Форма вызова [`mpd_isnormal`](../number.lm2#L7027):**

```lm2
number\decimal\mpdecimal\isnormal(input_dec input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:350](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-350)

Источник: [mpdecimal.c:348](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L348) · [mpdecimal.h.in:705](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L705) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_e615780f3b646b67"></a>
## `mpd_isodd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `@const_mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

**Тип результата LMX:** `int`.

```c
int mpd_isodd ( const mpd_t * dec )
```

нечетное десятичное число, определено только для целых чисел

Нечетное десятичное число: не определено для нецелых чисел!

**Нативный результат:** `int`.

**Форма вызова [`mpd_isodd`](../number.lm2#L10795):**

```lm2
number\decimal\mpdecimal\isodd(input_dec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:1027](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1027)

Источник: [mpdecimal.c:1025](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1025) · [mpdecimal.h.in:711](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L711) · [mpdecimal.h.in:712](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L712) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_68c290204d363445"></a>
## `mpd_isoddcoeff`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `@const_mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

**Тип результата LMX:** `int`.

```c
int mpd_isoddcoeff ( const mpd_t * dec )
```

нечетный коэффициент

Нечетный коэффициент

**Нативный результат:** `int`.

**Форма вызова [`mpd_isoddcoeff`](../number.lm2#L10801):**

```lm2
number\decimal\mpdecimal\isoddcoeff(input_dec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:377](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-377)

Источник: [mpdecimal.c:375](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L375) · [mpdecimal.h.in:709](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L709) · [mpdecimal.h.in:710](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L710) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_c03cff54fa9a8e02"></a>
## `mpd_isoddword`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `word` | `mpd_uint_t` | Внутреннее слово коэффициента для проверки чётности, крайней десятичной цифры либо числа цифр. † |

**Тип результата LMX:** `int`.

```c
int mpd_isoddword ( mpd_uint_t word )
```

странное слово

Странное слово

**Нативный результат:** `int`.

**Форма вызова [`mpd_isoddword`](../number.lm2#L10565):**

```lm2
number\decimal\mpdecimal\isoddword(input_word)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:370](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-370)

Источник: [mpdecimal.c:368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L368) · [mpdecimal.h.in:707](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L707) · [mpdecimal.h.in:708](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L708)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_e041158fb91b2036"></a>
## `mpd_ispositive`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `@const_mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

**Тип результата LMX:** `int`.

```c
int mpd_ispositive ( const mpd_t * dec )
```

Позитивный

**Нативный результат:** `int`.

**Форма вызова [`mpd_ispositive`](../number.lm2#L10807):**

```lm2
number\decimal\mpdecimal\ispositive(input_dec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-301)

Источник: [mpdecimal.c:299](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L299) · [mpdecimal.h.in:697](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L697) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_8f6cb5d4c8418cfc"></a>
## `mpd_isqnan`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `@const_mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

**Тип результата LMX:** `int`.

```c
int mpd_isqnan ( const mpd_t * dec )
```

qNaN

**Нативный результат:** `int`.

**Форма вызова [`mpd_isqnan`](../number.lm2#L10813):**

```lm2
number\decimal\mpdecimal\isqnan(input_dec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-308)

Источник: [mpdecimal.c:306](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L306) · [mpdecimal.h.in:698](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L698) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_1a75c510f43ce698"></a>
## `mpd_isshared_data`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `@const_mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

**Тип результата LMX:** `int`.

```c
int mpd_isshared_data ( const mpd_t * dec )
```

Данные десятичной дроби являются общими

**Нативный результат:** `int`.

**Форма вызова [`mpd_isshared_data`](../number.lm2#L10819):**

```lm2
number\decimal\mpdecimal\isshared_data(input_dec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-433)

Источник: [mpdecimal.c:431](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L431) · [mpdecimal.h.in:724](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L724) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_358fd1cd648c302d"></a>
## `mpd_issigned`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `@const_mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

**Тип результата LMX:** `int`.

```c
int mpd_issigned ( const mpd_t * dec )
```

Подписано

**Нативный результат:** `int`.

**Форма вызова [`mpd_issigned`](../number.lm2#L10825):**

```lm2
number\decimal\mpdecimal\issigned(input_dec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:315](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-315)

Источник: [mpdecimal.c:313](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L313) · [mpdecimal.h.in:699](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L699) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_20e50fd967f98896"></a>
## `mpd_issnan`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `@const_mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

**Тип результата LMX:** `int`.

```c
int mpd_issnan ( const mpd_t * dec )
```

sNaN

**Нативный результат:** `int`.

**Форма вызова [`mpd_issnan`](../number.lm2#L10831):**

```lm2
number\decimal\mpdecimal\issnan(input_dec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-322)

Источник: [mpdecimal.c:320](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L320) · [mpdecimal.h.in:700](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L700) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_5061a32c3bfa2262"></a>
## `mpd_isspecial`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `@const_mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

**Тип результата LMX:** `int`.

```c
int mpd_isspecial ( const mpd_t * dec )
```

Специальный

**Нативный результат:** `int`.

**Форма вызова [`mpd_isspecial`](../number.lm2#L10837):**

```lm2
number\decimal\mpdecimal\isspecial(input_dec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:329](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-329)

Источник: [mpdecimal.c:327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L327) · [mpdecimal.h.in:701](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L701) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_bcc6e5530a67a0fb"></a>
## `mpd_isstatic`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `@const_mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

**Тип результата LMX:** `int`.

```c
int mpd_isstatic ( const mpd_t * dec )
```

Статическая десятичная дробь

**Нативный результат:** `int`.

**Форма вызова [`mpd_isstatic`](../number.lm2#L10843):**

```lm2
number\decimal\mpdecimal\isstatic(input_dec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:412](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-412)

Источник: [mpdecimal.c:410](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L410) · [mpdecimal.h.in:721](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L721) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_262d570a2a8963ff"></a>
## `mpd_isstatic_data`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `@const_mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

**Тип результата LMX:** `int`.

```c
int mpd_isstatic_data ( const mpd_t * dec )
```

Данные десятичной дроби являются статическими

**Нативный результат:** `int`.

**Форма вызова [`mpd_isstatic_data`](../number.lm2#L10849):**

```lm2
number\decimal\mpdecimal\isstatic_data(input_dec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:426](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-426)

Источник: [mpdecimal.c:424](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L424) · [mpdecimal.h.in:723](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L723) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_e046a8b57bffed16"></a>
## `mpd_issubnormal`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `@const_mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `ctx` | `@const_mpd_context_t` | Контекст десятичной арифметики: точность, границы показателя степени, режим округления, перехватываемые состояния и флаги состояния. |

**Тип результата LMX:** `int`.

```c
int mpd_issubnormal ( const mpd_t * dec , const mpd_context_t * ctx )
```

Субнормальный

**Нативный результат:** `int`.

**Форма вызова [`mpd_issubnormal`](../number.lm2#L7035):**

```lm2
number\decimal\mpdecimal\issubnormal(input_dec input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:360](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-360)

Источник: [mpdecimal.c:358](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L358) · [mpdecimal.h.in:706](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L706) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_e851652c9faba5b2"></a>
## `mpd_iszero`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `@const_mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

**Тип результата LMX:** `int`.

```c
int mpd_iszero ( const mpd_t * dec )
```

Ноль

**Нативный результат:** `int`.

**Форма вызова [`mpd_iszero`](../number.lm2#L10855):**

```lm2
number\decimal\mpdecimal\iszero(input_dec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-336)

Источник: [mpdecimal.c:334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L334) · [mpdecimal.h.in:702](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L702) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_a8f774903c308497"></a>
## `mpd_iszerocoeff`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `@const_mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

**Тип результата LMX:** `int`.

```c
int mpd_iszerocoeff ( const mpd_t * dec )
```

не определено для специальных номеров

Проверка на ноль, если специальные предложения уже исключены

**Нативный результат:** `int`.

**Форма вызова [`mpd_iszerocoeff`](../number.lm2#L10861):**

```lm2
number\decimal\mpdecimal\iszerocoeff(input_dec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-343)

Источник: [mpdecimal.c:341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L341) · [mpdecimal.h.in:703](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L703) · [mpdecimal.h.in:704](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L704) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_9852f93ef4ffacc6"></a>
## `mpd_ln`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи натурального логарифма a. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Десятичный аргумент для вычисления натурального логарифма a. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_ln ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_ln`](../number.lm2#L9659):**

```lm2
number\decimal\mpdecimal\ln(input_result input_a input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpsignal.c:708](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-708)

Источник: [mpdecimal.h.in:620](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L620) · [mpsignal.c:708](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L708) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Показательная функция](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%BA%D0%B0%D0%B7%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_0592de724d7cafab"></a>
## `mpd_log10`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи десятичного логарифма a. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Десятичный аргумент для вычисления десятичного логарифма a. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_log10 ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_log10`](../number.lm2#L9668):**

```lm2
number\decimal\mpdecimal\log10(input_result input_a input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpsignal.c:716](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-716)

Источник: [mpdecimal.h.in:621](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L621) · [mpsignal.c:716](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L716) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: log10 (связанная операция C)](https://devdocs.io/c/numeric/math/log10) · [Википедия: Показательная функция](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%BA%D0%B0%D0%B7%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_6056ebc35b53b4b3"></a>
## `mpd_logb`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи скорректированного десятичного показателя a в виде десятичного числа. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Десятичный аргумент для вычисления скорректированного десятичного показателя a в виде десятичного числа. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_logb ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_logb`](../number.lm2#L9677):**

```lm2
number\decimal\mpdecimal\logb(input_result input_a input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpsignal.c:382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-382)

Источник: [mpdecimal.h.in:588](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L588) · [mpsignal.c:382](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L382) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_acb9bf6efca24a86"></a>
## `mpd_lsd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `word` | `mpd_uint_t` | Внутреннее слово коэффициента для проверки чётности, крайней десятичной цифры либо числа цифр. † |

**Тип результата LMX:** `mpd_uint_t`.

```c
mpd_uint_t mpd_lsd ( mpd_uint_t word )
```

младшая значащая цифра слова

Младшая значащая цифра слова

**Нативный результат:** `mpd_uint_t`.

**Форма вызова [`mpd_lsd`](../number.lm2#L10549):**

```lm2
number\decimal\mpdecimal\lsd(input_word)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-240)

Источник: [mpdecimal.c:238](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L238) · [mpdecimal.h.in:685](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L685) · [mpdecimal.h.in:686](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L686)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_e760e0d7a553359f"></a>
## `mpd_lsnprint_flags`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@char` | Буфер для текстового списка имён десятичных состояний. † |
| `nmemb` | `int` | Вместимость выходного буфера описания состояний в символах. † |
| `flags` | `uint32_t` | Битовая маска состояний, имена включённых битов которой выводятся. † |
| `flag_string` | `const_char_ptr_array_parameter` | Таблица имён битов десятичных состояний либо сигналов. † |

**Тип результата LMX:** `int`.

```c
int mpd_lsnprint_flags ( char * dest , int nmemb , uint32_t flags , const char * flag_string [ ] )
```

условия печати в buffer в виде списка

**Нативный результат:** `int`.

**Форма вызова [`mpd_lsnprint_flags`](../number.lm2#L6932):**

```lm2
number\decimal\mpdecimal\lsnprint_flags(input_dest input_nmemb input_flags input_flag_string)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [io.c:1503](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=ru#line-1503)

Источник: [io.c:1501](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/io.c#L1501) · [mpdecimal.h.in:382](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L382)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_36313788b7d65c73"></a>
## `mpd_lsnprint_signals`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@char` | Буфер для текстового списка имён десятичных состояний. † |
| `nmemb` | `int` | Вместимость выходного буфера описания состояний в символах. † |
| `flags` | `uint32_t` | Битовая маска состояний, имена включённых битов которой выводятся. † |
| `signal_string` | `const_char_ptr_array_parameter` | Таблица имён битов десятичных состояний либо сигналов. † |

**Тип результата LMX:** `int`.

```c
int mpd_lsnprint_signals ( char * dest , int nmemb , uint32_t flags , const char * signal_string [ ] )
```

вывести сигналы в buffer в виде списка

**Нативный результат:** `int`.

**Форма вызова [`mpd_lsnprint_signals`](../number.lm2#L6948):**

```lm2
number\decimal\mpdecimal\lsnprint_signals(input_dest input_nmemb input_flags input_signal_string)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [io.c:1539](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=ru#line-1539)

Источник: [io.c:1537](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/io.c#L1537) · [mpdecimal.h.in:383](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L383)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_93d79bb5ae1d6dfb"></a>
## `mpd_max`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи большего из a и b. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Первое сравниваемое десятичное число. |
| `b` | `@const_mpd_t` | [in] Второе сравниваемое десятичное число. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_max ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_max`](../number.lm2#L9374):**

```lm2
number\decimal\mpdecimal\max(input_result input_a input_b input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpsignal.c:724](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-724)

Источник: [mpdecimal.h.in:622](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L622) · [mpsignal.c:724](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L724) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_a91ab4677f5752cc"></a>
## `mpd_max_mag`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи выбранного значения с большей абсолютной величиной. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Первое число, сравниваемое по абсолютной величине. |
| `b` | `@const_mpd_t` | [in] Второе число, сравниваемое по абсолютной величине. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_max_mag ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_max_mag`](../number.lm2#L9384):**

```lm2
number\decimal\mpdecimal\max_mag(input_result input_a input_b input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpsignal.c:732](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-732)

Источник: [mpdecimal.h.in:623](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L623) · [mpsignal.c:732](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L732) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_1befae0ab82d0953"></a>
## `mpd_maxcoeff`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `ctx` | `@mpd_context_t` | Контекст десятичной арифметики: точность, границы показателя степени, режим округления, перехватываемые состояния и флаги состояния. |

```c
void mpd_maxcoeff ( mpd_t * result , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_maxcoeff`](../number.lm2#L10060):**

```lm2
number\decimal\mpdecimal\maxcoeff(input_result input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpsignal.c:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-126)

Источник: [mpdecimal.h.in:559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L559) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_2e1278f284eda99b"></a>
## `mpd_maxcontext`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@mpd_context_t` | Контекст десятичной арифметики: точность, границы показателя степени, режим округления, перехватываемые состояния и флаги состояния. |

```c
void mpd_maxcontext ( mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_maxcontext`](../number.lm2#L10947):**

```lm2
number\decimal\mpdecimal\maxcontext(input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [context.c:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=ru#line-86)

Источник: [mpdecimal.h.in:271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L271) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_02d329312e25acd8"></a>
## `mpd_min`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи меньшего из a и b. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Первое сравниваемое десятичное число. |
| `b` | `@const_mpd_t` | [in] Второе сравниваемое десятичное число. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_min ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_min`](../number.lm2#L9394):**

```lm2
number\decimal\mpdecimal\min(input_result input_a input_b input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpsignal.c:740](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-740)

Источник: [mpdecimal.h.in:624](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L624) · [mpsignal.c:740](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L740) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_f4a3d6c350632d60"></a>
## `mpd_min_mag`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи выбранного значения с меньшей абсолютной величиной. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Первое число, сравниваемое по абсолютной величине. |
| `b` | `@const_mpd_t` | [in] Второе число, сравниваемое по абсолютной величине. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_min_mag ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_min_mag`](../number.lm2#L9404):**

```lm2
number\decimal\mpdecimal\min_mag(input_result input_a input_b input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpsignal.c:748](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-748)

Источник: [mpdecimal.h.in:625](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L625) · [mpsignal.c:748](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L748) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_992d33353bcc8903"></a>
## `mpd_minalloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

```c
void mpd_minalloc ( mpd_t * result )
```

Уменьшите размер memory для коэффициента до MPD_MINALLOC. Теоретически, realloc может дать сбой даже при уменьшении размера memory. Но в этом случае старая область memory всегда достаточно велика, поэтому проверка MPD_Malloc_error не является обязательной.

**Нативный результат:** `void`.

**Форма вызова [`mpd_minalloc`](../number.lm2#L10985):**

```lm2
number\decimal\mpdecimal\minalloc(input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-572)

Источник: [mpdecimal.c:565](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L565) · [mpdecimal.h.in:793](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L793) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_ee73ef4823f9361a"></a>
## `mpd_minus`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи числа с противоположным знаком к a. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Десятичный аргумент для вычисления числа с противоположным знаком к a. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_minus ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_minus`](../number.lm2#L9686):**

```lm2
number\decimal\mpdecimal\minus(input_result input_a input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpsignal.c:756](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-756)

Источник: [mpdecimal.h.in:626](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L626) · [mpsignal.c:756](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L756) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_751febe7d1019078"></a>
## `mpd_msd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `word` | `mpd_uint_t` | Внутреннее слово коэффициента для проверки чётности, крайней десятичной цифры либо числа цифр. † |

**Тип результата LMX:** `mpd_uint_t`.

```c
mpd_uint_t mpd_msd ( mpd_uint_t word )
```

самая значащая цифра слова

Самая значащая цифра слова

**Нативный результат:** `mpd_uint_t`.

**Форма вызова [`mpd_msd`](../number.lm2#L10555):**

```lm2
number\decimal\mpdecimal\msd(input_word)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-230)

Источник: [mpdecimal.c:228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L228) · [mpdecimal.h.in:683](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L683) · [mpdecimal.h.in:684](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L684)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_e04b279200f89c9e"></a>
## `mpd_msword`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `@const_mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

**Тип результата LMX:** `mpd_uint_t`.

```c
mpd_uint_t mpd_msword ( const mpd_t * dec )
```

Самое значимое слово

**Нативный результат:** `mpd_uint_t`.

**Форма вызова [`mpd_msword`](../number.lm2#L10887):**

```lm2
number\decimal\mpdecimal\msword(input_dec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-222)

Источник: [mpdecimal.c:220](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L220) · [mpdecimal.h.in:681](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L681) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_658171793694bd94"></a>
## `mpd_mul`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект, в который записывается a * b с округлением по ctx. Нужна память десятичного объекта, например полученного от mpd_qnew или mpd_new; прежнее числовое значение этого объекта не участвует в операции. |
| `a` | `@const_mpd_t` | [in] Первый десятичный множитель. |
| `b` | `@const_mpd_t` | [in] Второй десятичный множитель. |
| `ctx` | `@mpd_context_t` | [in,out] Настройки точности, границ показателя, округления и clamp. Операция также добавляет флаги возникших состояний в ctx.status и вызывает обработчик для состояний, выбранных в ctx.traps. |

```c
void mpd_mul ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_mul`](../number.lm2#L9416):**

```lm2
number\decimal\mpdecimal\mul(input_result input_a input_b input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpsignal.c:764](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-764)

Источник: [mpdecimal.h.in:627](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L627) · [mpsignal.c:763](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L763) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203) · [context.c:277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/context.c#L277) · [mpalloc.c:180](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpalloc.c#L180)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_7d4fbb46411386b2"></a>
## `mpd_mul_i32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a * b. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Первый множитель. |
| `b` | `int32_t` | [in] Второй множитель. Этот вариант принимает b как нативное целое и преобразует его в десятичное число для вычисления. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_mul_i32 ( mpd_t * result , const mpd_t * a , int32_t b , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_mul_i32`](../number.lm2#L8025):**

```lm2
number\decimal\mpdecimal\mul_i32(input_result input_a input_b input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpsignal.c:780](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-780)

Источник: [mpdecimal.h.in:629](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L629) · [mpsignal.c:780](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L780) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_6dfc76af2e264aa9"></a>
## `mpd_mul_i64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a * b. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Первый множитель. |
| `b` | `int64_t` | [in] Второй множитель. Этот вариант принимает b как нативное целое и преобразует его в десятичное число для вычисления. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_mul_i64 ( mpd_t * result , const mpd_t * a , int64_t b , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_mul_i64`](../number.lm2#L8140):**

```lm2
number\decimal\mpdecimal\mul_i64(input_result input_a input_b input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpsignal.c:789](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-789)

Источник: [mpdecimal.h.in:657](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L657) · [mpsignal.c:789](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L789) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_7163c5353185566f"></a>
## `mpd_mul_ssize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a * b. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Первый множитель. |
| `b` | `mpd_ssize_t` | [in] Второй множитель. Этот вариант принимает b как нативное целое и преобразует его в десятичное число для вычисления. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_mul_ssize ( mpd_t * result , const mpd_t * a , mpd_ssize_t b , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_mul_ssize`](../number.lm2#L8311):**

```lm2
number\decimal\mpdecimal\mul_ssize(input_result input_a input_b input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpsignal.c:772](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-772)

Источник: [mpdecimal.h.in:628](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L628) · [mpsignal.c:772](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L772) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_1b7c6b1492f30dbf"></a>
## `mpd_mul_u32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a * b. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Первый множитель. |
| `b` | `uint32_t` | [in] Второй множитель. Этот вариант принимает b как нативное целое и преобразует его в десятичное число для вычисления. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_mul_u32 ( mpd_t * result , const mpd_t * a , uint32_t b , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_mul_u32`](../number.lm2#L9900):**

```lm2
number\decimal\mpdecimal\mul_u32(input_result input_a input_b input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpsignal.c:806](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-806)

Источник: [mpdecimal.h.in:631](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L631) · [mpsignal.c:806](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L806) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_93dce99ed77f0eba"></a>
## `mpd_mul_u64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a * b. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Первый множитель. |
| `b` | `uint64_t` | [in] Второй множитель. Этот вариант принимает b как нативное целое и преобразует его в десятичное число для вычисления. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_mul_u64 ( mpd_t * result , const mpd_t * a , uint64_t b , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_mul_u64`](../number.lm2#L10015):**

```lm2
number\decimal\mpdecimal\mul_u64(input_result input_a input_b input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpsignal.c:815](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-815)

Источник: [mpdecimal.h.in:658](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L658) · [mpsignal.c:815](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L815) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_8fddc64a4c26fa30"></a>
## `mpd_mul_uint`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a * b. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Первый множитель. |
| `b` | `mpd_uint_t` | [in] Второй множитель. Этот вариант принимает b как нативное целое и преобразует его в десятичное число для вычисления. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_mul_uint ( mpd_t * result , const mpd_t * a , mpd_uint_t b , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_mul_uint`](../number.lm2#L8519):**

```lm2
number\decimal\mpdecimal\mul_uint(input_result input_a input_b input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpsignal.c:798](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-798)

Источник: [mpdecimal.h.in:630](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L630) · [mpsignal.c:798](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L798) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_a5ecc508be7676bd"></a>
## `mpd_new`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@mpd_context_t` | Контекст десятичной арифметики: точность, границы показателя степени, режим округления, перехватываемые состояния и флаги состояния. |

**Тип результата LMX:** `@mpd_t`.

```c
mpd_t * mpd_new ( mpd_context_t * ctx )
```

Выделите новую десятичную дробь. Вызывающий абонент может проверить NULL или MPD_Malloc_error. Вызывается при ошибке.

**Нативный результат:** `mpd_t *`.

**Форма вызова [`mpd_new`](../number.lm2#L10926):**

```lm2
number\decimal\mpdecimal\new(input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpalloc.c:189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpalloc.c&lang=ru#line-189)

Источник: [mpalloc.c:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpalloc.c#L186) · [mpdecimal.h.in:786](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L786) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_6ac4f06f9d02a7f7"></a>
## `mpd_next_minus`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи наибольшего представимого десятичного числа, меньшего a. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Десятичный аргумент для вычисления наибольшего представимого десятичного числа, меньшего a. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_next_minus ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_next_minus`](../number.lm2#L9695):**

```lm2
number\decimal\mpdecimal\next_minus(input_result input_a input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpsignal.c:824](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-824)

Источник: [mpdecimal.h.in:632](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L632) · [mpsignal.c:824](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L824) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_0d6b603ec2cf368e"></a>
## `mpd_next_plus`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи наименьшего представимого десятичного числа, большего a. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Десятичный аргумент для вычисления наименьшего представимого десятичного числа, большего a. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_next_plus ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_next_plus`](../number.lm2#L9704):**

```lm2
number\decimal\mpdecimal\next_plus(input_result input_a input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpsignal.c:832](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-832)

Источник: [mpdecimal.h.in:633](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L633) · [mpsignal.c:832](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L832) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_d674b8be1dd7f132"></a>
## `mpd_next_toward`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи следующего представимого десятичного числа от a в направлении b. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Исходное десятичное число. |
| `b` | `@const_mpd_t` | [in] Целевое число, задающее направление шага среди представимых чисел. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_next_toward ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_next_toward`](../number.lm2#L9426):**

```lm2
number\decimal\mpdecimal\next_toward(input_result input_a input_b input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpsignal.c:840](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-840)

Источник: [mpdecimal.h.in:634](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L634) · [mpsignal.c:840](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L840) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_1bc23dd33b6e319e"></a>
## `mpd_or`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи поцифрового логического OR над a и b. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Первый логический десятичный операнд: неотрицательный, с нулевым показателем и цифрами коэффициента 0 или 1. |
| `b` | `@const_mpd_t` | [in] Второй логический десятичный операнд: неотрицательный, с нулевым показателем и цифрами коэффициента 0 или 1. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_or ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_or`](../number.lm2#L9438):**

```lm2
number\decimal\mpdecimal\or(input_result input_a input_b input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpsignal.c:390](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-390)

Источник: [mpdecimal.h.in:589](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L589) · [mpsignal.c:390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L390) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_a808ad21e2c84351"></a>
## `mpd_parse_fmt_str`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `spec` | `@mpd_spec_t` | Настройки форматирования десятичного числа: ширина поля, точность, форма записи, выравнивание, знак и разделители разрядов. |
| `fmt` | `const_char_ptr` | Спецификация формата для разбора в дескриптор форматирования десятичного числа. † |
| `caps` | `int` | Начальное предпочтение прописных или строчных букв при форматировании. † |

**Тип результата LMX:** `int`.

```c
int mpd_parse_fmt_str ( mpd_spec_t * spec , const char * fmt , int caps )
```

**Нативный результат:** `int`.

**Форма вызова [`mpd_parse_fmt_str`](../number.lm2#L7405):**

```lm2
number\decimal\mpdecimal\parse_fmt_str(input_spec input_fmt input_caps)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [io.c:790](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=ru#line-790)

Источник: [mpdecimal.h.in:373](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L373) · [mpdecimal.h.in:354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L354)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Экспоненциальная запись](https://ru.wikipedia.org/wiki/%D0%AD%D0%BA%D1%81%D0%BF%D0%BE%D0%BD%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_3cf0f91b99ff1b71"></a>
## `mpd_plus`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a с округлением по контексту. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Десятичный аргумент для вычисления a с округлением по контексту. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_plus ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_plus`](../number.lm2#L9713):**

```lm2
number\decimal\mpdecimal\plus(input_result input_a input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpsignal.c:848](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-848)

Источник: [mpdecimal.h.in:635](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L635) · [mpsignal.c:848](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L848) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_0ef0772c3b4bcb54"></a>
## `mpd_pow`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи base в степени exp. Хранимое числовое значение заменяется результатом. |
| `base` | `@const_mpd_t` | [in] Десятичное основание степени. |
| `exp` | `@const_mpd_t` | [in] Десятичный показатель степени. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_pow ( mpd_t * result , const mpd_t * base , const mpd_t * exp , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_pow`](../number.lm2#L9520):**

```lm2
number\decimal\mpdecimal\pow(input_result input_base input_exp input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpsignal.c:856](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-856)

Источник: [mpdecimal.h.in:636](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L636) · [mpsignal.c:856](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L856) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: pow (связанная операция C)](https://devdocs.io/c/numeric/math/pow) · [Википедия: Возведение в степень](https://ru.wikipedia.org/wiki/%D0%92%D0%BE%D0%B7%D0%B2%D0%B5%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5_%D0%B2_%D1%81%D1%82%D0%B5%D0%BF%D0%B5%D0%BD%D1%8C) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_cec3100ecd97d96f"></a>
## `mpd_powmod`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи base в степени exp по модулю mod. Хранимое числовое значение заменяется результатом. |
| `base` | `@const_mpd_t` | [in] Десятичное основание степени. |
| `exp` | `@const_mpd_t` | [in] Десятичный показатель степени. |
| `mod` | `@const_mpd_t` | [in] Модуль, по которому сокращается результат степени; операнды модульной степени должны иметь целые значения. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_powmod ( mpd_t * result , const mpd_t * base , const mpd_t * exp , const mpd_t * mod , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_powmod`](../number.lm2#L9234):**

```lm2
number\decimal\mpdecimal\powmod(input_result input_base input_exp input_mod input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpsignal.c:864](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-864)

Источник: [mpdecimal.h.in:637](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L637) · [mpsignal.c:864](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L864) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Возведение в степень](https://ru.wikipedia.org/wiki/%D0%92%D0%BE%D0%B7%D0%B2%D0%B5%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5_%D0%B2_%D1%81%D1%82%D0%B5%D0%BF%D0%B5%D0%BD%D1%8C) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_8aadd68b829eada2"></a>
## `mpd_print`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `@const_mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

```c
void mpd_print ( const mpd_t * dec )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_print`](../number.lm2#L10905):**

```lm2
number\decimal\mpdecimal\print(input_dec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [io.c:1598](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=ru#line-1598)

Источник: [mpdecimal.h.in:387](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L387) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_b99290af41e6056e"></a>
## `mpd_qabs`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи модуля a. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Десятичный аргумент для вычисления модуля a. |
| `ctx` | `@const_mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qabs ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

Абсолютное значение А. Если a отрицательно, результат такой же, как и результат операции минус. В противном случае результат является результатом операции плюс.

**Нативный результат:** `void`.

**Форма вызова [`mpd_qabs`](../number.lm2#L8567):**

```lm2
number\decimal\mpdecimal\qabs(input_result input_a input_ctx input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:3291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3291)

Источник: [mpdecimal.c:3285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3285) · [mpdecimal.h.in:474](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L474) · [mpdecimal.c:3291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3291) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_71229a12ce10b866"></a>
## `mpd_qabs_uint`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `@const_mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `status` | `@uint32_t` | Накопитель битовых флагов, в который побитовым OR добавляются состояния арифметики, преобразования или выделения памяти. † |

**Тип результата LMX:** `mpd_uint_t`.

```c
mpd_uint_t mpd_qabs_uint ( const mpd_t * dec , uint32_t * status )
```

То же, что и выше, но получает абсолютное значение, т. е. знак игнорируется.

**Нативный результат:** `mpd_uint_t`.

**Форма вызова [`mpd_qabs_uint`](../number.lm2#L7223):**

```lm2
number\decimal\mpdecimal\qabs_uint(input_dec input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:1405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1405)

Источник: [mpdecimal.c:1403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1403) · [mpdecimal.h.in:422](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L422) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_b79dfc9443157755"></a>
## `mpd_qadd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект, в который записывается a + b с округлением по ctx. Нужна память десятичного объекта, например полученного от mpd_qnew или mpd_new; прежнее числовое значение этого объекта не участвует в операции. |
| `a` | `@const_mpd_t` | [in] Первое десятичное слагаемое. |
| `b` | `@const_mpd_t` | [in] Второе десятичное слагаемое. |
| `ctx` | `@const_mpd_context_t` | [in] Настройки вычисления результата: десятичная точность, границы показателя степени, режим округления и clamp. Эта quiet-операция сообщает новые состояния через status. |
| `status` | `@uint32_t` | [in,out] Накопитель флагов состояний, возникших при вычислении, например округления, неточного результата или деления на ноль. Новые биты добавляются побитовым OR; начальное значение 0 позволяет получить состояния только этого вызова. |

```c
void mpd_qadd ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

Добавьте а и б.

**Нативный результат:** `void`.

**Форма вызова [`mpd_qadd`](../number.lm2#L8931):**

```lm2
number\decimal\mpdecimal\qadd(input_result input_a input_b input_ctx input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:3493](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3493)

Источник: [mpdecimal.c:3491](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3491) · [mpdecimal.h.in:488](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L488) · [mpdecimal.c:3492](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3492) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203) · [mpalloc.c:180](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpalloc.c#L180) · [mpdecimal.h.in:216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L216)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_606e3e1110cf4caa"></a>
## `mpd_qadd_i32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a + b. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Первое слагаемое. |
| `b` | `int32_t` | [in] Второе слагаемое. Этот вариант принимает b как нативное целое и преобразует его в десятичное число для вычисления. |
| `ctx` | `@const_mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qadd_i32 ( mpd_t * result , const mpd_t * a , int32_t b , const mpd_context_t * ctx , uint32_t * status )
```

Добавьте десятичную дробь и int32_t.

**Нативный результат:** `void`.

**Форма вызова [`mpd_qadd_i32`](../number.lm2#L7944):**

```lm2
number\decimal\mpdecimal\qadd_i32(input_result input_a input_b input_ctx input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:3611](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3611)

Источник: [mpdecimal.c:3609](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3609) · [mpdecimal.h.in:490](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L490) · [mpdecimal.c:3611](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3611) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_883b11bcdea005c4"></a>
## `mpd_qadd_i64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a + b. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Первое слагаемое. |
| `b` | `int64_t` | [in] Второе слагаемое. Этот вариант принимает b как нативное целое и преобразует его в десятичное число для вычисления. |
| `ctx` | `@const_mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qadd_i64 ( mpd_t * result , const mpd_t * a , int64_t b , const mpd_context_t * ctx , uint32_t * status )
```

Добавьте десятичную дробь и int64_t.

**Нативный результат:** `void`.

**Форма вызова [`mpd_qadd_i64`](../number.lm2#L8058):**

```lm2
number\decimal\mpdecimal\qadd_i64(input_result input_a input_b input_ctx input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [mpdecimal.c:3628](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3628) · [mpdecimal.c:3644](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3644)

Источник: [mpdecimal.c:3626](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3626) · [mpdecimal.h.in:522](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L522) · [mpdecimal.c:3628](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3628) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_e0f96347066959b0"></a>
## `mpd_qadd_ssize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a + b. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Первое слагаемое. |
| `b` | `mpd_ssize_t` | [in] Второе слагаемое. Этот вариант принимает b как нативное целое и преобразует его в десятичное число для вычисления. |
| `ctx` | `@const_mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qadd_ssize ( mpd_t * result , const mpd_t * a , mpd_ssize_t b , const mpd_context_t * ctx , uint32_t * status )
```

Добавьте десятичную дробь и mpd_ssize_t.

**Нативный результат:** `void`.

**Форма вызова [`mpd_qadd_ssize`](../number.lm2#L8173):**

```lm2
number\decimal\mpdecimal\qadd_ssize(input_result input_a input_b input_ctx input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:3555](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3555)

Источник: [mpdecimal.c:3553](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3553) · [mpdecimal.h.in:489](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L489) · [mpdecimal.c:3555](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3555) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_ddd8e28f7c76f34b"></a>
## `mpd_qadd_u32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a + b. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Первое слагаемое. |
| `b` | `uint32_t` | [in] Второе слагаемое. Этот вариант принимает b как нативное целое и преобразует его в десятичное число для вычисления. |
| `ctx` | `@const_mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qadd_u32 ( mpd_t * result , const mpd_t * a , uint32_t b , const mpd_context_t * ctx , uint32_t * status )
```

Добавьте десятичную дробь и uint32_t.

**Нативный результат:** `void`.

**Форма вызова [`mpd_qadd_u32`](../number.lm2#L9819):**

```lm2
number\decimal\mpdecimal\qadd_u32(input_result input_a input_b input_ctx input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:3619](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3619)

Источник: [mpdecimal.c:3617](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3617) · [mpdecimal.h.in:492](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L492) · [mpdecimal.c:3619](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3619) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_3ca6baf373ac8d93"></a>
## `mpd_qadd_u64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a + b. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Первое слагаемое. |
| `b` | `uint64_t` | [in] Второе слагаемое. Этот вариант принимает b как нативное целое и преобразует его в десятичное число для вычисления. |
| `ctx` | `@const_mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qadd_u64 ( mpd_t * result , const mpd_t * a , uint64_t b , const mpd_context_t * ctx , uint32_t * status )
```

Добавьте десятичную дробь и uint64_t.

**Нативный результат:** `void`.

**Форма вызова [`mpd_qadd_u64`](../number.lm2#L9933):**

```lm2
number\decimal\mpdecimal\qadd_u64(input_result input_a input_b input_ctx input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [mpdecimal.c:3636](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3636) · [mpdecimal.c:3658](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3658)

Источник: [mpdecimal.c:3634](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3634) · [mpdecimal.h.in:523](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L523) · [mpdecimal.c:3636](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3636) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_b0dfb4fa5a0cb834"></a>
## `mpd_qadd_uint`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a + b. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Первое слагаемое. |
| `b` | `mpd_uint_t` | [in] Второе слагаемое. Этот вариант принимает b как нативное целое и преобразует его в десятичное число для вычисления. |
| `ctx` | `@const_mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qadd_uint ( mpd_t * result , const mpd_t * a , mpd_uint_t b , const mpd_context_t * ctx , uint32_t * status )
```

Добавьте десятичную дробь и mpd_uint_t.

**Нативный результат:** `void`.

**Форма вызова [`mpd_qadd_uint`](../number.lm2#L8437):**

```lm2
number\decimal\mpdecimal\qadd_uint(input_result input_a input_b input_ctx input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:3569](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3569)

Источник: [mpdecimal.c:3567](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3567) · [mpdecimal.h.in:491](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L491) · [mpdecimal.c:3569](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3569) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_4f79ca6e450aac40"></a>
## `mpd_qand`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи поцифрового логического AND над a и b. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Первый логический десятичный операнд: неотрицательный, с нулевым показателем и цифрами коэффициента 0 или 1. |
| `b` | `@const_mpd_t` | [in] Второй логический десятичный операнд: неотрицательный, с нулевым показателем и цифрами коэффициента 0 или 1. |
| `ctx` | `@const_mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qand ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

Логическое И

**Нативный результат:** `void`.

**Форма вызова [`mpd_qand`](../number.lm2#L8946):**

```lm2
number\decimal\mpdecimal\qand(input_result input_a input_b input_ctx input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:2679](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2679)

Источник: [mpdecimal.c:2677](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2677) · [mpdecimal.h.in:445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L445) · [mpdecimal.c:2679](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2679) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_e5c59dd6791dd0ee"></a>
## `mpd_qceil`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи наименьшего целого значения, не меньшего a. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Десятичный аргумент для вычисления наименьшего целого значения, не меньшего a. |
| `ctx` | `@const_mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qceil ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_qceil`](../number.lm2#L8578):**

```lm2
number\decimal\mpdecimal\qceil(input_result input_a input_ctx input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:7519](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-7519)

Источник: [mpdecimal.h.in:472](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L472) · [mpdecimal.c:7519](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L7519) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: ceil (связанная операция C)](https://devdocs.io/c/numeric/math/ceil) · [Википедия: Округление](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D1%80%D1%83%D0%B3%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_670008978d38ee2a"></a>
## `mpd_qcheck_nan`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `nanresult` | `@mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `a` | `@const_mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `ctx` | `@const_mpd_context_t` | Контекст десятичной арифметики: точность, границы показателя степени, режим округления, перехватываемые состояния и флаги состояния. |
| `status` | `@uint32_t` | Накопитель битовых флагов, в который побитовым OR добавляются состояния арифметики, преобразования или выделения памяти. † |

**Тип результата LMX:** `int`.

```c
int mpd_qcheck_nan ( mpd_t * nanresult , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

тихие function

Проверьте, является ли операнд NaN, скопируйте его в результат и верните 1, если это так. Копирование может завершиться неудачей, поскольку NaN могут иметь payload, которая не помещается в MPD_MINALLOC.

**Нативный результат:** `int`.

**Форма вызова [`mpd_qcheck_nan`](../number.lm2#L8548):**

```lm2
number\decimal\mpdecimal\qcheck_nan(input_nanresult input_a input_ctx input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:1622](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1622)

Источник: [mpdecimal.c:1616](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1616) · [mpdecimal.h.in:431](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L431) · [mpdecimal.h.in:432](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L432) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_bcc60070c8ec89c0"></a>
## `mpd_qcheck_nans`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `nanresult` | `@mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `a` | `@const_mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `b` | `@const_mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `ctx` | `@const_mpd_context_t` | Контекст десятичной арифметики: точность, границы показателя степени, режим округления, перехватываемые состояния и флаги состояния. |
| `status` | `@uint32_t` | Накопитель битовых флагов, в который побитовым OR добавляются состояния арифметики, преобразования или выделения памяти. † |

**Тип результата LMX:** `int`.

```c
int mpd_qcheck_nans ( mpd_t * nanresult , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

Проверьте, является ли какой-либо операнд NaN, скопируйте его в результат и верните 1, если это так. Копирование может завершиться неудачей, поскольку NaN могут иметь payload, которая не помещается в MPD_MINALLOC.

**Нативный результат:** `int`.

**Форма вызова [`mpd_qcheck_nans`](../number.lm2#L8812):**

```lm2
number\decimal\mpdecimal\qcheck_nans(input_nanresult input_a input_b input_ctx input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:1641](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1641)

Источник: [mpdecimal.c:1635](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1635) · [mpdecimal.h.in:433](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L433) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_020356dd5cf38d5f"></a>
## `mpd_qcmp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@const_mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `b` | `@const_mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `status` | `@uint32_t` | Накопитель битовых флагов, в который побитовым OR добавляются состояния арифметики, преобразования или выделения памяти. † |

**Тип результата LMX:** `int`.

```c
int mpd_qcmp ( const mpd_t * a , const mpd_t * b , uint32_t * status )
```

Сравните два значения и верните integer результат.

**Нативный результат:** `int`.

**Форма вызова [`mpd_qcmp`](../number.lm2#L7085):**

```lm2
number\decimal\mpdecimal\qcmp(input_a input_b input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:2326](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2326)

Источник: [mpdecimal.c:2324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2324) · [mpdecimal.h.in:460](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L460) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_7f9ce503b5d41254"></a>
## `mpd_qcompare`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `a` | `@const_mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `b` | `@const_mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `ctx` | `@const_mpd_context_t` | Контекст десятичной арифметики: точность, границы показателя степени, режим округления, перехватываемые состояния и флаги состояния. |
| `status` | `@uint32_t` | Накопитель битовых флагов, в который побитовым OR добавляются состояния арифметики, преобразования или выделения памяти. † |

**Тип результата LMX:** `int`.

```c
int mpd_qcompare ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

Сравните a и b, преобразуйте обычный integer результат в десятичный и сохраните его в 'result'. Для удобства возвращается integer результат сравнения. Сравнения с участием NaN возвращают NaN/INT_MAX.

**Нативный результат:** `int`.

**Форма вызова [`mpd_qcompare`](../number.lm2#L8898):**

```lm2
number\decimal\mpdecimal\qcompare(input_result input_a input_b input_ctx input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:2344](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2344)

Источник: [mpdecimal.c:2338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2338) · [mpdecimal.h.in:461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L461) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_efb7fa4825a621ec"></a>
## `mpd_qcompare_signal`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `a` | `@const_mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `b` | `@const_mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `ctx` | `@const_mpd_context_t` | Контекст десятичной арифметики: точность, границы показателя степени, режим округления, перехватываемые состояния и флаги состояния. |
| `status` | `@uint32_t` | Накопитель битовых флагов, в который побитовым OR добавляются состояния арифметики, преобразования или выделения памяти. † |

**Тип результата LMX:** `int`.

```c
int mpd_qcompare_signal ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

То же, что mpd_compare(), но сигнал для всех NaN, т. е. также для тихих NaN.

**Нативный результат:** `int`.

**Форма вызова [`mpd_qcompare_signal`](../number.lm2#L8909):**

```lm2
number\decimal\mpdecimal\qcompare_signal(input_result input_a input_b input_ctx input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:2362](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2362)

Источник: [mpdecimal.c:2360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2360) · [mpdecimal.h.in:462](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L462) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_9b320d3db0ab648d"></a>
## `mpd_qcopy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Исходное десятичное число для копирования. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

**Тип результата LMX:** `int`.

```c
int mpd_qcopy ( mpd_t * result , const mpd_t * a , uint32_t * status )
```

Скопируйте десятичную дробь. В случае ошибки статус устанавливается на MPD_Malloc_error.

**Нативный результат:** `int`.

**Форма вызова [`mpd_qcopy`](../number.lm2#L9777):**

```lm2
number\decimal\mpdecimal\qcopy(input_result input_a input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:2001](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2001)

Источник: [mpdecimal.c:1997](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1997) · [mpdecimal.h.in:438](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L438) · [mpdecimal.c:2001](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2001) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_c5a62eca2e305b12"></a>
## `mpd_qcopy_abs`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи модуля a. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Исходное десятичное число для копирования. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

**Тип результата LMX:** `int`.

```c
int mpd_qcopy_abs ( mpd_t * result , const mpd_t * a , uint32_t * status )
```

Скопируйте десятичную дробь и установите положительный знак. В случае ошибки статус устанавливается на MPD_Malloc_error.

**Нативный результат:** `int`.

**Форма вызова [`mpd_qcopy_abs`](../number.lm2#L9787):**

```lm2
number\decimal\mpdecimal\qcopy_abs(input_result input_a input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:2080](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2080)

Источник: [mpdecimal.c:2075](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2075) · [mpdecimal.h.in:441](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L441) · [mpdecimal.c:2080](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2080) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_8659fee3d7ef72f3"></a>
## `mpd_qcopy_cxx`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `a` | `@const_mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

**Тип результата LMX:** `int`.

```c
int mpd_qcopy_cxx ( mpd_t * result , const mpd_t * a )
```

То же, что mpd_qcopy, но в случае ошибки не присваивайте результату значение NaN.

**Нативный результат:** `int`.

**Форма вызова [`mpd_qcopy_cxx`](../number.lm2#L7904):**

```lm2
number\decimal\mpdecimal\qcopy_cxx(input_result input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:2020](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2020)

Источник: [mpdecimal.c:2018](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2018) · [mpdecimal.h.in:439](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L439) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_75203af1e97af0bd"></a>
## `mpd_qcopy_negate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a с изменённым знаком. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Исходное десятичное число для копирования. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

**Тип результата LMX:** `int`.

```c
int mpd_qcopy_negate ( mpd_t * result , const mpd_t * a , uint32_t * status )
```

Скопируйте десятичную дробь и отмените знак. В случае ошибки статус устанавливается на MPD_Malloc_error.

**Нативный результат:** `int`.

**Форма вызова [`mpd_qcopy_negate`](../number.lm2#L9797):**

```lm2
number\decimal\mpdecimal\qcopy_negate(input_result input_a input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:2094](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2094)

Источник: [mpdecimal.c:2089](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2089) · [mpdecimal.h.in:442](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L442) · [mpdecimal.c:2094](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2094) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_149f4d77a49a1627"></a>
## `mpd_qcopy_sign`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи значения a со знаком b. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Исходное десятичное число для копирования. |
| `b` | `@const_mpd_t` | [in] Десятичное число, от которого берётся только знак результата копирования. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

**Тип результата LMX:** `int`.

```c
int mpd_qcopy_sign ( mpd_t * result , const mpd_t * a , const mpd_t * b , uint32_t * status )
```

Скопируйте десятичную дробь, установив знак первого операнда на знак второго операнда. В случае ошибки статус устанавливается на MPD_Malloc_error.

**Нативный результат:** `int`.

**Форма вызова [`mpd_qcopy_sign`](../number.lm2#L9540):**

```lm2
number\decimal\mpdecimal\qcopy_sign(input_result input_a input_b input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:2108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2108)

Источник: [mpdecimal.c:2103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2103) · [mpdecimal.h.in:443](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L443) · [mpdecimal.c:2108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2108) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_675e1a28f6926ab4"></a>
## `mpd_qdiv`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `q` | `@mpd_t` | [out] Подготовленный десятичный объект, в который записывается a / b с округлением по ctx. Нужна память десятичного объекта, например полученного от mpd_qnew или mpd_new; прежнее числовое значение этого объекта не участвует в операции. |
| `a` | `@const_mpd_t` | [in] Десятичное делимое: числитель частного. |
| `b` | `@const_mpd_t` | [in] Десятичный делитель: знаменатель частного; нулевое значение обрабатывается по правилам флагов состояния десятичной арифметики. |
| `ctx` | `@const_mpd_context_t` | [in] Настройки вычисления результата: десятичная точность, границы показателя степени, режим округления и clamp. Эта quiet-операция сообщает новые состояния через status. |
| `status` | `@uint32_t` | [in,out] Накопитель флагов состояний, возникших при вычислении, например округления, неточного результата или деления на ноль. Новые биты добавляются побитовым OR; начальное значение 0 позволяет получить состояния только этого вызова. |

```c
void mpd_qdiv ( mpd_t * q , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

Разделить а на б.

**Нативный результат:** `void`.

**Форма вызова [`mpd_qdiv`](../number.lm2#L8835):**

```lm2
number\decimal\mpdecimal\qdiv(input_q input_a input_b input_ctx input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:3877](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3877)

Источник: [mpdecimal.c:3875](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3875) · [mpdecimal.h.in:504](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L504) · [mpdecimal.c:3876](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3876) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203) · [mpalloc.c:180](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpalloc.c#L180) · [mpdecimal.h.in:216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L216)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_ff9f4e346eb8a039"></a>
## `mpd_qdiv_i32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a / b. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Делимое (числитель). |
| `b` | `int32_t` | [in] Делитель (знаменатель). Этот вариант принимает b как нативное целое и преобразует его в десятичное число для вычисления. |
| `ctx` | `@const_mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qdiv_i32 ( mpd_t * result , const mpd_t * a , int32_t b , const mpd_context_t * ctx , uint32_t * status )
```

Разделите десятичную дробь на int32_t.

**Нативный результат:** `void`.

**Форма вызова [`mpd_qdiv_i32`](../number.lm2#L7958):**

```lm2
number\decimal\mpdecimal\qdiv_i32(input_result input_a input_b input_ctx input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:4219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-4219)

Источник: [mpdecimal.c:4217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L4217) · [mpdecimal.h.in:506](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L506) · [mpdecimal.c:4219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L4219) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_ca1392721b2366b2"></a>
## `mpd_qdiv_i64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a / b. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Делимое (числитель). |
| `b` | `int64_t` | [in] Делитель (знаменатель). Этот вариант принимает b как нативное целое и преобразует его в десятичное число для вычисления. |
| `ctx` | `@const_mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qdiv_i64 ( mpd_t * result , const mpd_t * a , int64_t b , const mpd_context_t * ctx , uint32_t * status )
```

Разделите десятичную дробь на int64_t.

**Нативный результат:** `void`.

**Форма вызова [`mpd_qdiv_i64`](../number.lm2#L8072):**

```lm2
number\decimal\mpdecimal\qdiv_i64(input_result input_a input_b input_ctx input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [mpdecimal.c:4236](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-4236) · [mpdecimal.c:4252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-4252)

Источник: [mpdecimal.c:4234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L4234) · [mpdecimal.h.in:528](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L528) · [mpdecimal.c:4236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L4236) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_016297d8bbf3779c"></a>
## `mpd_qdiv_ssize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a / b. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Делимое (числитель). |
| `b` | `mpd_ssize_t` | [in] Делитель (знаменатель). Этот вариант принимает b как нативное целое и преобразует его в десятичное число для вычисления. |
| `ctx` | `@const_mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qdiv_ssize ( mpd_t * result , const mpd_t * a , mpd_ssize_t b , const mpd_context_t * ctx , uint32_t * status )
```

Разделите десятичную дробь на mpd_ssize_t.

**Нативный результат:** `void`.

**Форма вызова [`mpd_qdiv_ssize`](../number.lm2#L8187):**

```lm2
number\decimal\mpdecimal\qdiv_ssize(input_result input_a input_b input_ctx input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:4191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-4191)

Источник: [mpdecimal.c:4189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L4189) · [mpdecimal.h.in:505](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L505) · [mpdecimal.c:4191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L4191) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_db968b725c18c373"></a>
## `mpd_qdiv_u32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a / b. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Делимое (числитель). |
| `b` | `uint32_t` | [in] Делитель (знаменатель). Этот вариант принимает b как нативное целое и преобразует его в десятичное число для вычисления. |
| `ctx` | `@const_mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qdiv_u32 ( mpd_t * result , const mpd_t * a , uint32_t b , const mpd_context_t * ctx , uint32_t * status )
```

Разделите десятичную дробь на uint32_t.

**Нативный результат:** `void`.

**Форма вызова [`mpd_qdiv_u32`](../number.lm2#L9833):**

```lm2
number\decimal\mpdecimal\qdiv_u32(input_result input_a input_b input_ctx input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:4227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-4227)

Источник: [mpdecimal.c:4225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L4225) · [mpdecimal.h.in:508](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L508) · [mpdecimal.c:4227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L4227) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_efb3d7b071d5a085"></a>
## `mpd_qdiv_u64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a / b. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Делимое (числитель). |
| `b` | `uint64_t` | [in] Делитель (знаменатель). Этот вариант принимает b как нативное целое и преобразует его в десятичное число для вычисления. |
| `ctx` | `@const_mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qdiv_u64 ( mpd_t * result , const mpd_t * a , uint64_t b , const mpd_context_t * ctx , uint32_t * status )
```

Разделите десятичную дробь на uint64_t.

**Нативный результат:** `void`.

**Форма вызова [`mpd_qdiv_u64`](../number.lm2#L9947):**

```lm2
number\decimal\mpdecimal\qdiv_u64(input_result input_a input_b input_ctx input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [mpdecimal.c:4244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-4244) · [mpdecimal.c:4266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-4266)

Источник: [mpdecimal.c:4242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L4242) · [mpdecimal.h.in:529](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L529) · [mpdecimal.c:4244](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L4244) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_e3cb76cb8e47cd87"></a>
## `mpd_qdiv_uint`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a / b. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Делимое (числитель). |
| `b` | `mpd_uint_t` | [in] Делитель (знаменатель). Этот вариант принимает b как нативное целое и преобразует его в десятичное число для вычисления. |
| `ctx` | `@const_mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qdiv_uint ( mpd_t * result , const mpd_t * a , mpd_uint_t b , const mpd_context_t * ctx , uint32_t * status )
```

Разделите десятичную дробь на mpd_uint_t.

**Нативный результат:** `void`.

**Форма вызова [`mpd_qdiv_uint`](../number.lm2#L8451):**

```lm2
number\decimal\mpdecimal\qdiv_uint(input_result input_a input_b input_ctx input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:4205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-4205)

Источник: [mpdecimal.c:4203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L4203) · [mpdecimal.h.in:507](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L507) · [mpdecimal.c:4205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L4205) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_6bf299916a8ad17c"></a>
## `mpd_qdivint`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `q` | `@mpd_t` | [out] Подготовленный десятичный объект для записи целой части частного a / b. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Делимое. |
| `b` | `@const_mpd_t` | [in] Делитель. |
| `ctx` | `@const_mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qdivint ( mpd_t * q , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_qdivint`](../number.lm2#L8847):**

```lm2
number\decimal\mpdecimal\qdivint(input_q input_a input_b input_ctx input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:4147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-4147)

Источник: [mpdecimal.h.in:509](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L509) · [mpdecimal.c:4147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L4147) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_340202c4d1e70c89"></a>
## `mpd_qdivmod`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `q` | `@mpd_t` | [out] Подготовленный десятичный объект для целой части частного. |
| `r` | `@mpd_t` | [out] Подготовленный десятичный объект для остатка. |
| `a` | `@const_mpd_t` | [in] Делимое для вычисления частного и остатка. |
| `b` | `@const_mpd_t` | [in] Делитель для вычисления частного и остатка. |
| `ctx` | `@const_mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qdivmod ( mpd_t * q , mpd_t * r , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

integer деление с остатком.

**Нативный результат:** `void`.

**Форма вызова [`mpd_qdivmod`](../number.lm2#L10082):**

```lm2
number\decimal\mpdecimal\qdivmod(input_q input_r input_a input_b input_ctx input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:4094](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-4094)

Источник: [mpdecimal.c:4092](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L4092) · [mpdecimal.h.in:512](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L512) · [mpdecimal.c:4094](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L4094) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_aef3fb57ade467d9"></a>
## `mpd_qexp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи натуральной экспоненты a. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Десятичный аргумент для вычисления натуральной экспоненты a. |
| `ctx` | `@const_mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qexp ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

опыт(а)

**Нативный результат:** `void`.

**Форма вызова [`mpd_qexp`](../number.lm2#L8590):**

```lm2
number\decimal\mpdecimal\qexp(input_result input_a input_ctx input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:4494](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-4494)

Источник: [mpdecimal.c:4492](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L4492) · [mpdecimal.h.in:515](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L515) · [mpdecimal.c:4494](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L4494) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: exp (связанная операция C)](https://devdocs.io/c/numeric/math/exp) · [Википедия: Показательная функция](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%BA%D0%B0%D0%B7%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_9647db99b3d1b28f"></a>
## `mpd_qexport_u16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rdata` | `@@uint16_t` | Адрес указателя на выходной массив цифр; экспорт заполняет его цифрами выбранного основания. † |
| `rlen` | `size_t` | Доступная длина выходного массива в цифрах uint16_t или uint32_t. † |
| `base` | `uint32_t` | Основание внешнего представления беззнаковыми цифрами. † |
| `src` | `@const_mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `status` | `@uint32_t` | Накопитель битовых флагов, в который побитовым OR добавляются состояния арифметики, преобразования или выделения памяти. † |

**Тип результата LMX:** `size_t`.

```c
size_t mpd_qexport_u16 ( uint16_t * * rdata , size_t rlen , uint32_t base , const mpd_t * src , uint32_t * status )
```

Преобразуйте integer mpd_t в integer множественной точности с основанием <= 2**16. . Наименьшее значащее слово результата — (*rdata)[0].

Если rdata — NULL, пространство выделяется function, а rlen не имеет значения.
В случае ошибки любое выделенное storage освобождается, а rdata возвращается к NULL.

Если rdata не NULL, он должен быть выделен одной из function выделения libmpdec, и rlen должен быть правильным. При необходимости function изменит размер rdata. В случае ошибки вызывающая сторона должна освободить rdata.

**Результат:** В случае успеха — точная длина rdata, в противном случае SIZE_MAX.

**Форма вызова [`mpd_qexport_u16`](../number.lm2#L10352):**

```lm2
number\decimal\mpdecimal\qexport_u16(input_rdata input_rlen input_base input_src input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:8522](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-8522)

Источник: [mpdecimal.c:8506](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L8506) · [mpdecimal.h.in:540](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L540) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_0805eaa8914e5267"></a>
## `mpd_qexport_u32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rdata` | `@@uint32_t` | Адрес указателя на выходной массив цифр; экспорт заполняет его цифрами выбранного основания. † |
| `rlen` | `size_t` | Доступная длина выходного массива в цифрах uint16_t или uint32_t. † |
| `base` | `uint32_t` | Основание внешнего представления беззнаковыми цифрами. † |
| `src` | `@const_mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `status` | `@uint32_t` | Накопитель битовых флагов, в который побитовым OR добавляются состояния арифметики, преобразования или выделения памяти. † |

**Тип результата LMX:** `size_t`.

```c
size_t mpd_qexport_u32 ( uint32_t * * rdata , size_t rlen , uint32_t base , const mpd_t * src , uint32_t * status )
```

Преобразуйте integer mpd_t в integer множественной точности с основанием <= UINT32_MAX. Наименее значимое слово результата — (*rdata)[0].

Если rdata — NULL, пространство выделяется function, а rlen не имеет значения.
В случае ошибки любое выделенное storage освобождается, а rdata возвращается к NULL.

Если rdata не NULL, он должен быть выделен одной из function выделения libmpdec, и rlen должен быть правильным. При необходимости function изменит размер rdata. В случае ошибки вызывающая сторона должна освободить rdata.

**Результат:** В случае успеха — точная длина rdata, в противном случае SIZE_MAX.

**Форма вызова [`mpd_qexport_u32`](../number.lm2#L10392):**

```lm2
number\decimal\mpdecimal\qexport_u32(input_rdata input_rlen input_base input_src input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:8601](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-8601)

Источник: [mpdecimal.c:8585](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L8585) · [mpdecimal.h.in:542](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L542) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_b2f41b533db33542"></a>
## `mpd_qfinalize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [in,out] Уже вычисленный десятичный результат, который требуется округлить и привести к точности, границам показателя и правилам clamp контекста. |
| `ctx` | `@const_mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qfinalize ( mpd_t * result , const mpd_context_t * ctx , uint32_t * status )
```

Завершите все операции.

**Нативный результат:** `void`.

**Форма вызова [`mpd_qfinalize`](../number.lm2#L7882):**

```lm2
number\decimal\mpdecimal\qfinalize(input_result input_ctx input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:1965](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1965)

Источник: [mpdecimal.c:1963](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1963) · [mpdecimal.h.in:434](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L434) · [mpdecimal.c:1965](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1965) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_093dd491fc821701"></a>
## `mpd_qfloor`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи наибольшего целого значения, не превышающего a. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Десятичный аргумент для вычисления наибольшего целого значения, не превышающего a. |
| `ctx` | `@const_mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qfloor ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_qfloor`](../number.lm2#L8601):**

```lm2
number\decimal\mpdecimal\qfloor(input_result input_a input_ctx input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:7502](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-7502)

Источник: [mpdecimal.h.in:471](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L471) · [mpdecimal.c:7502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L7502) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: floor (связанная операция C)](https://devdocs.io/c/numeric/math/floor) · [Википедия: Округление](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D1%80%D1%83%D0%B3%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_ec520e2df1f1eab2"></a>
## `mpd_qfma`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a * b + c с одним окончательным округлением. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Первый множитель. |
| `b` | `@const_mpd_t` | [in] Второй множитель. |
| `c` | `@const_mpd_t` | [in] Число, прибавляемое к точному произведению до окончательного округления. |
| `ctx` | `@const_mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qfma ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_t * c , const mpd_context_t * ctx , uint32_t * status )
```

Слитное умножение-сложение: (a * b) + c, с одним окончательным округлением.

**Нативный результат:** `void`.

**Форма вызова [`mpd_qfma`](../number.lm2#L9173):**

```lm2
number\decimal\mpdecimal\qfma(input_result input_a input_b input_c input_ctx input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:4635](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-4635)

Источник: [mpdecimal.c:4633](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L4633) · [mpdecimal.h.in:503](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L503) · [mpdecimal.c:4635](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L4635) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_9debdd19922f91b2"></a>
## `mpd_qformat`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `@const_mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `fmt` | `const_char_ptr` | Строка формата, описывающая преобразование значений в текст или из текста. † |
| `ctx` | `@const_mpd_context_t` | Контекст десятичной арифметики: точность, границы показателя степени, режим округления, перехватываемые состояния и флаги состояния. |
| `status` | `@uint32_t` | Накопитель битовых флагов, в который побитовым OR добавляются состояния арифметики, преобразования или выделения памяти. † |

**Тип результата LMX:** `@char`.

```c
char * mpd_qformat ( const mpd_t * dec , const char * fmt , const mpd_context_t * ctx , uint32_t * status )
```

**Нативный результат:** `char *`.

**Форма вызова [`mpd_qformat`](../number.lm2#L6965):**

```lm2
number\decimal\mpdecimal\qformat(input_dec input_fmt input_ctx input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [io.c:1413](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=ru#line-1413)

Источник: [mpdecimal.h.in:375](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L375) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Экспоненциальная запись](https://ru.wikipedia.org/wiki/%D0%AD%D0%BA%D1%81%D0%BF%D0%BE%D0%BD%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_decd3c79bbfa1a25"></a>
## `mpd_qformat_spec`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `@const_mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `spec` | `@const_mpd_spec_t` | Настройки форматирования десятичного числа: ширина поля, точность, форма записи, выравнивание, знак и разделители разрядов. |
| `ctx` | `@const_mpd_context_t` | Контекст десятичной арифметики: точность, границы показателя степени, режим округления, перехватываемые состояния и флаги состояния. |
| `status` | `@uint32_t` | Накопитель битовых флагов, в который побитовым OR добавляются состояния арифметики, преобразования или выделения памяти. † |

**Тип результата LMX:** `@char`.

```c
char * mpd_qformat_spec ( const mpd_t * dec , const mpd_spec_t * spec , const mpd_context_t * ctx , uint32_t * status )
```

Возвращает строковое представление mpd_t, отформатированное в соответствии с 'spec'. Предполагается, что спецификация format действительна. Ошибки memory отображаются как обычно. Эта function работает тихо.

**Нативный результат:** `char *`.

**Форма вызова [`mpd_qformat_spec`](../number.lm2#L7055):**

```lm2
number\decimal\mpdecimal\qformat_spec(input_dec input_spec input_ctx input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [io.c:1256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=ru#line-1256)

Источник: [io.c:1250](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/io.c#L1250) · [mpdecimal.h.in:374](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L374) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300) · [mpdecimal.h.in:354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L354)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Экспоненциальная запись](https://ru.wikipedia.org/wiki/%D0%AD%D0%BA%D1%81%D0%BF%D0%BE%D0%BD%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_9e35051f12bc7545"></a>
## `mpd_qget_i32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `@const_mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `status` | `@uint32_t` | Накопитель битовых флагов, в который побитовым OR добавляются состояния арифметики, преобразования или выделения памяти. † |

**Тип результата LMX:** `int32_t`.

```c
int32_t mpd_qget_i32 ( const mpd_t * dec , uint32_t * status )
```

спокойно получить int32_t из десятичной дроби

**Нативный результат:** `int32_t`.

**Форма вызова [`mpd_qget_i32`](../number.lm2#L7187):**

```lm2
number\decimal\mpdecimal\qget_i32(input_dec input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [mpdecimal.c:1557](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1557) · [mpdecimal.c:1605](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1605)

Источник: [mpdecimal.c:1555](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1555) · [mpdecimal.h.in:424](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L424) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_41254ebc3e87e90a"></a>
## `mpd_qget_i64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `@const_mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `status` | `@uint32_t` | Накопитель битовых флагов, в который побитовым OR добавляются состояния арифметики, преобразования или выделения памяти. † |

**Тип результата LMX:** `int64_t`.

```c
int64_t mpd_qget_i64 ( const mpd_t * dec , uint32_t * status )
```

спокойно получить int64_t из десятичной дроби

**Нативный результат:** `int64_t`.

**Форма вызова [`mpd_qget_i64`](../number.lm2#L7199):**

```lm2
number\decimal\mpdecimal\qget_i64(input_dec input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [mpdecimal.c:1531](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1531) · [mpdecimal.c:1587](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1587)

Источник: [mpdecimal.c:1529](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1529) · [mpdecimal.h.in:427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L427) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_17241ea38e45538a"></a>
## `mpd_qget_ssize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `@const_mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `status` | `@uint32_t` | Накопитель битовых флагов, в который побитовым OR добавляются состояния арифметики, преобразования или выделения памяти. † |

**Тип результата LMX:** `mpd_ssize_t`.

```c
mpd_ssize_t mpd_qget_ssize ( const mpd_t * dec , uint32_t * status )
```

спокойно получить integer type C из mpd_t

спокойно получить mpd_ssize_t из десятичной дроби

**Нативный результат:** `mpd_ssize_t`.

**Форма вызова [`mpd_qget_ssize`](../number.lm2#L7211):**

```lm2
number\decimal\mpdecimal\qget_ssize(input_dec input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:1412](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1412)

Источник: [mpdecimal.c:1410](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1410) · [mpdecimal.h.in:419](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L419) · [mpdecimal.h.in:420](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L420) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_dc79ed094fd93a9a"></a>
## `mpd_qget_u32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `@const_mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `status` | `@uint32_t` | Накопитель битовых флагов, в который побитовым OR добавляются состояния арифметики, преобразования или выделения памяти. † |

**Тип результата LMX:** `uint32_t`.

```c
uint32_t mpd_qget_u32 ( const mpd_t * dec , uint32_t * status )
```

спокойно получить uint32_t из десятичной дроби

**Нативный результат:** `uint32_t`.

**Форма вызова [`mpd_qget_u32`](../number.lm2#L7242):**

```lm2
number\decimal\mpdecimal\qget_u32(input_dec input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [mpdecimal.c:1538](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1538) · [mpdecimal.c:1598](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1598)

Источник: [mpdecimal.c:1536](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1536) · [mpdecimal.h.in:425](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L425) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_e1fc065c9085093b"></a>
## `mpd_qget_u64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `@const_mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `status` | `@uint32_t` | Накопитель битовых флагов, в который побитовым OR добавляются состояния арифметики, преобразования или выделения памяти. † |

**Тип результата LMX:** `uint64_t`.

```c
uint64_t mpd_qget_u64 ( const mpd_t * dec , uint32_t * status )
```

спокойно получить uint64_t из десятичной дроби

**Нативный результат:** `uint64_t`.

**Форма вызова [`mpd_qget_u64`](../number.lm2#L7254):**

```lm2
number\decimal\mpdecimal\qget_u64(input_dec input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [mpdecimal.c:1524](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1524) · [mpdecimal.c:1577](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1577)

Источник: [mpdecimal.c:1522](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1522) · [mpdecimal.h.in:428](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L428) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_d90f35955c7ddbdf"></a>
## `mpd_qget_uint`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `@const_mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `status` | `@uint32_t` | Накопитель битовых флагов, в который побитовым OR добавляются состояния арифметики, преобразования или выделения памяти. † |

**Тип результата LMX:** `mpd_uint_t`.

```c
mpd_uint_t mpd_qget_uint ( const mpd_t * dec , uint32_t * status )
```

Устанавливает Invalid_operation для: - специальных чисел - отрицательных чисел (кроме отрицательного нуля) - нецелых чисел - переполнения

**Нативный результат:** `mpd_uint_t`.

**Форма вызова [`mpd_qget_uint`](../number.lm2#L7230):**

```lm2
number\decimal\mpdecimal\qget_uint(input_dec input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:1398](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1398)

Источник: [mpdecimal.c:1390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1390) · [mpdecimal.h.in:421](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L421) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_28e1cc46235459ac"></a>
## `mpd_qimport_u16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `srcdata` | `const_uint16_t_ptr` | Входной массив беззнаковых цифр в заданном основании, начиная с младшей. † |
| `srclen` | `size_t` | Число цифр заданного основания в srcdata. † |
| `srcsign` | `uint8_t` | Знак, присваиваемый импортируемому модулю числа. † |
| `srcbase` | `uint32_t` | Основание внешнего представления беззнаковыми цифрами. † |
| `ctx` | `@const_mpd_context_t` | Контекст десятичной арифметики: точность, границы показателя степени, режим округления, перехватываемые состояния и флаги состояния. |
| `status` | `@uint32_t` | Накопитель битовых флагов, в который побитовым OR добавляются состояния арифметики, преобразования или выделения памяти. † |

```c
void mpd_qimport_u16 ( mpd_t * result , const uint16_t * srcdata , size_t srclen , uint8_t srcsign , uint32_t srcbase , const mpd_context_t * ctx , uint32_t * status )
```

Преобразует integer множественной точности с основанием <= UINT16_MAX+1  в mpd_t. Наименее значимое слово источника — srcdata[0].

**Нативный результат:** `void`.

**Форма вызова [`mpd_qimport_u16`](../number.lm2#L7482):**

```lm2
number\decimal\mpdecimal\qimport_u16(input_result input_srcdata input_srclen input_srcsign input_srcbase input_ctx input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:8684](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-8684)

Источник: [mpdecimal.c:8679](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L8679) · [mpdecimal.h.in:534](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L534) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_2d674b5c4eb091cc"></a>
## `mpd_qimport_u32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `srcdata` | `const_uint32_t_ptr` | Входной массив беззнаковых цифр в заданном основании, начиная с младшей. † |
| `srclen` | `size_t` | Число цифр заданного основания в srcdata. † |
| `srcsign` | `uint8_t` | Знак, присваиваемый импортируемому модулю числа. † |
| `srcbase` | `uint32_t` | Основание внешнего представления беззнаковыми цифрами. † |
| `ctx` | `@const_mpd_context_t` | Контекст десятичной арифметики: точность, границы показателя степени, режим округления, перехватываемые состояния и флаги состояния. |
| `status` | `@uint32_t` | Накопитель битовых флагов, в который побитовым OR добавляются состояния арифметики, преобразования или выделения памяти. † |

```c
void mpd_qimport_u32 ( mpd_t * result , const uint32_t * srcdata , size_t srclen , uint8_t srcsign , uint32_t srcbase , const mpd_context_t * ctx , uint32_t * status )
```

Преобразует integer множественной точности с основанием <= UINT32_MAX в mpd_t. Наименее значимое слово источника — srcdata[0].

**Нативный результат:** `void`.

**Форма вызова [`mpd_qimport_u32`](../number.lm2#L7526):**

```lm2
number\decimal\mpdecimal\qimport_u32(input_result input_srcdata input_srclen input_srcsign input_srcbase input_ctx input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:8738](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-8738)

Источник: [mpdecimal.c:8733](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L8733) · [mpdecimal.h.in:537](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L537) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_e3ebf7c4fd9cc377"></a>
## `mpd_qinvert`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи поцифрового логического дополнения a. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Логический десятичный операнд: неотрицательное целое с нулевым показателем и цифрами коэффициента только 0 или 1. |
| `ctx` | `@const_mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qinvert ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

Логическое исключающее ИЛИ

**Нативный результат:** `void`.

**Форма вызова [`mpd_qinvert`](../number.lm2#L8614):**

```lm2
number\decimal\mpdecimal\qinvert(input_result input_a input_ctx input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:2802](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2802)

Источник: [mpdecimal.c:2800](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2800) · [mpdecimal.h.in:446](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L446) · [mpdecimal.c:2802](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2802) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_9bd682fa5402afbe"></a>
## `mpd_qinvroot`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи величины 1/sqrt(a). Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Десятичный аргумент для вычисления величины 1/sqrt(a). |
| `ctx` | `@const_mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qinvroot ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_qinvroot`](../number.lm2#L8625):**

```lm2
number\decimal\mpdecimal\qinvroot(input_result input_a input_ctx input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:7996](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-7996)

Источник: [mpdecimal.h.in:520](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L520) · [mpdecimal.c:7996](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L7996) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_fabd6609c690af90"></a>
## `mpd_qln`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи натурального логарифма a. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Десятичный аргумент для вычисления натурального логарифма a. |
| `ctx` | `@const_mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qln ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

пер(а)

**Нативный результат:** `void`.

**Форма вызова [`mpd_qln`](../number.lm2#L8637):**

```lm2
number\decimal\mpdecimal\qln(input_result input_a input_ctx input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:5059](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-5059)

Источник: [mpdecimal.c:5057](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L5057) · [mpdecimal.h.in:517](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L517) · [mpdecimal.c:5059](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L5059) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Показательная функция](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%BA%D0%B0%D0%B7%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_37a30720fef15926"></a>
## `mpd_qln10`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `prec` | `mpd_ssize_t` | Требуемая арифметическая точность операции. † |
| `status` | `@uint32_t` | Накопитель битовых флагов, в который побитовым OR добавляются состояния арифметики, преобразования или выделения памяти. † |

```c
void mpd_qln10 ( mpd_t * result , mpd_ssize_t prec , uint32_t * status )
```

Установите 'result' в журнал (10). Ошибка Ulp: abs(result - log(10)) < ulp(log(10)) Относительная ошибка: abs(result - log(10)) < 5 * 10**-prec * log(10)

Примечание. Относительная ошибка не выводится из ошибки ulp, а рассчитывается отдельно с использованием того факта, что 23/10 < log(10) < 24/10.

**Нативный результат:** `void`.

**Форма вызова [`mpd_qln10`](../number.lm2#L7806):**

```lm2
number\decimal\mpdecimal\qln10(input_result input_prec input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:4753](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-4753)

Источник: [mpdecimal.c:4744](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L4744) · [mpdecimal.h.in:516](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L516) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_8a17312f63bd317b"></a>
## `mpd_qlog10`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи десятичного логарифма a. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Десятичный аргумент для вычисления десятичного логарифма a. |
| `ctx` | `@const_mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qlog10 ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

log10(а)

**Нативный результат:** `void`.

**Форма вызова [`mpd_qlog10`](../number.lm2#L8649):**

```lm2
number\decimal\mpdecimal\qlog10(input_result input_a input_ctx input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:5251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-5251)

Источник: [mpdecimal.c:5249](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L5249) · [mpdecimal.h.in:518](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L518) · [mpdecimal.c:5251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L5251) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: log10 (связанная операция C)](https://devdocs.io/c/numeric/math/log10) · [Википедия: Показательная функция](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%BA%D0%B0%D0%B7%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_a5f5f85a75b8edd7"></a>
## `mpd_qlogb`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи скорректированного десятичного показателя a в виде десятичного числа. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Десятичный аргумент для вычисления скорректированного десятичного показателя a в виде десятичного числа. |
| `ctx` | `@const_mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qlogb ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

Экспонента величины старшей цифры операнда.

**Нативный результат:** `void`.

**Форма вызова [`mpd_qlogb`](../number.lm2#L8661):**

```lm2
number\decimal\mpdecimal\qlogb(input_result input_a input_ctx input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:2850](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2850)

Источник: [mpdecimal.c:2848](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2848) · [mpdecimal.h.in:447](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L447) · [mpdecimal.c:2850](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2850) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_9e3d6c3a1bd9eabb"></a>
## `mpd_qmax`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи большего из a и b. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Первое сравниваемое десятичное число. |
| `b` | `@const_mpd_t` | [in] Второе сравниваемое десятичное число. |
| `ctx` | `@const_mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qmax ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

Максимум из двух операндов. Внимание: если один операнд является молчаливым NaN, а другой — числовым, возвращается числовой операнд. Возможно, это не то, чего можно ожидать.

**Нативный результат:** `void`.

**Форма вызова [`mpd_qmax`](../number.lm2#L8960):**

```lm2
number\decimal\mpdecimal\qmax(input_result input_a input_b input_ctx input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:5416](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-5416)

Источник: [mpdecimal.c:5410](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L5410) · [mpdecimal.h.in:475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L475) · [mpdecimal.c:5416](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L5416) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_0cb14819fcddb332"></a>
## `mpd_qmax_mag`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи выбранного значения с большей абсолютной величиной. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Первое число, сравниваемое по абсолютной величине. |
| `b` | `@const_mpd_t` | [in] Второе число, сравниваемое по абсолютной величине. |
| `ctx` | `@const_mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qmax_mag ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

Максимальная величина: То же, что и mpd_max(), но операнды сравниваются без учета их знака.

**Нативный результат:** `void`.

**Форма вызова [`mpd_qmax_mag`](../number.lm2#L8973):**

```lm2
number\decimal\mpdecimal\qmax_mag(input_result input_a input_b input_ctx input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:5452](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-5452)

Источник: [mpdecimal.c:5447](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L5447) · [mpdecimal.h.in:476](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L476) · [mpdecimal.c:5452](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L5452) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_93920f6cab7b1740"></a>
## `mpd_qmaxcoeff`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `ctx` | `@const_mpd_context_t` | Контекст десятичной арифметики: точность, границы показателя степени, режим округления, перехватываемые состояния и флаги состояния. |
| `status` | `@uint32_t` | Накопитель битовых флагов, в который побитовым OR добавляются состояния арифметики, преобразования или выделения памяти. † |

```c
void mpd_qmaxcoeff ( mpd_t * result , const mpd_context_t * ctx , uint32_t * status )
```

Установите коэффициент на все девятки.

**Нативный результат:** `void`.

**Форма вызова [`mpd_qmaxcoeff`](../number.lm2#L7891):**

```lm2
number\decimal\mpdecimal\qmaxcoeff(input_result input_ctx input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:786](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-786)

Источник: [mpdecimal.c:784](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L784) · [mpdecimal.h.in:399](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L399) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_8a9ca3aa9ce56c3e"></a>
## `mpd_qmin`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи меньшего из a и b. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Первое сравниваемое десятичное число. |
| `b` | `@const_mpd_t` | [in] Второе сравниваемое десятичное число. |
| `ctx` | `@const_mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qmin ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

Минимум из двух операндов. Внимание: если один операнд является молчаливым NaN, а другой — числовым, возвращается числовой операнд. Возможно, это не то, чего можно ожидать.

**Нативный результат:** `void`.

**Форма вызова [`mpd_qmin`](../number.lm2#L8987):**

```lm2
number\decimal\mpdecimal\qmin(input_result input_a input_b input_ctx input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:5489](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-5489)

Источник: [mpdecimal.c:5483](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L5483) · [mpdecimal.h.in:477](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L477) · [mpdecimal.c:5489](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L5489) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_d2a60ea2ddc2db9a"></a>
## `mpd_qmin_mag`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи выбранного значения с меньшей абсолютной величиной. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Первое число, сравниваемое по абсолютной величине. |
| `b` | `@const_mpd_t` | [in] Второе число, сравниваемое по абсолютной величине. |
| `ctx` | `@const_mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qmin_mag ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

Минимальная величина: То же, что и mpd_min(), но операнды сравниваются без учета их знака.

**Нативный результат:** `void`.

**Форма вызова [`mpd_qmin_mag`](../number.lm2#L9000):**

```lm2
number\decimal\mpdecimal\qmin_mag(input_result input_a input_b input_ctx input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:5525](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-5525)

Источник: [mpdecimal.c:5520](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L5520) · [mpdecimal.h.in:478](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L478) · [mpdecimal.c:5525](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L5525) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_ef03962884862062"></a>
## `mpd_qminus`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи числа с противоположным знаком к a. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Десятичный аргумент для вычисления числа с противоположным знаком к a. |
| `ctx` | `@const_mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qminus ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

Как operator минус.

**Нативный результат:** `void`.

**Форма вызова [`mpd_qminus`](../number.lm2#L8673):**

```lm2
number\decimal\mpdecimal\qminus(input_result input_a input_ctx input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:6244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-6244)

Источник: [mpdecimal.c:6242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L6242) · [mpdecimal.h.in:479](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L479) · [mpdecimal.c:6244](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L6244) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_d863b5fe7cab85b2"></a>
## `mpd_qmul`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект, в который записывается a * b с округлением по ctx. Нужна память десятичного объекта, например полученного от mpd_qnew или mpd_new; прежнее числовое значение этого объекта не участвует в операции. |
| `a` | `@const_mpd_t` | [in] Первый десятичный множитель. |
| `b` | `@const_mpd_t` | [in] Второй десятичный множитель. |
| `ctx` | `@const_mpd_context_t` | [in] Настройки вычисления результата: десятичная точность, границы показателя степени, режим округления и clamp. Эта quiet-операция сообщает новые состояния через status. |
| `status` | `@uint32_t` | [in,out] Накопитель флагов состояний, возникших при вычислении, например округления, неточного результата или деления на ноль. Новые биты добавляются побитовым OR; начальное значение 0 позволяет получить состояния только этого вызова. |

```c
void mpd_qmul ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

Умножьте а и б.

**Нативный результат:** `void`.

**Форма вызова [`mpd_qmul`](../number.lm2#L9015):**

```lm2
number\decimal\mpdecimal\qmul(input_result input_a input_b input_ctx input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:6135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-6135)

Источник: [mpdecimal.c:6133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L6133) · [mpdecimal.h.in:498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L498) · [mpdecimal.c:6134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L6134) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203) · [mpalloc.c:180](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpalloc.c#L180) · [mpdecimal.h.in:216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L216)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_19d79e50d213d26b"></a>
## `mpd_qmul_i32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a * b. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Первый множитель. |
| `b` | `int32_t` | [in] Второй множитель. Этот вариант принимает b как нативное целое и преобразует его в десятичное число для вычисления. |
| `ctx` | `@const_mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qmul_i32 ( mpd_t * result , const mpd_t * a , int32_t b , const mpd_context_t * ctx , uint32_t * status )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_qmul_i32`](../number.lm2#L7971):**

```lm2
number\decimal\mpdecimal\qmul_i32(input_result input_a input_b input_ctx input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:6185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-6185)

Источник: [mpdecimal.h.in:500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L500) · [mpdecimal.c:6185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L6185) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_ac9baed4b96110e0"></a>
## `mpd_qmul_i64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a * b. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Первый множитель. |
| `b` | `int64_t` | [in] Второй множитель. Этот вариант принимает b как нативное целое и преобразует его в десятичное число для вычисления. |
| `ctx` | `@const_mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qmul_i64 ( mpd_t * result , const mpd_t * a , int64_t b , const mpd_context_t * ctx , uint32_t * status )
```

Умножьте десятичную дробь на int64_t.

**Нативный результат:** `void`.

**Форма вызова [`mpd_qmul_i64`](../number.lm2#L8086):**

```lm2
number\decimal\mpdecimal\qmul_i64(input_result input_a input_b input_ctx input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [mpdecimal.c:6200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-6200) · [mpdecimal.c:6215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-6215)

Источник: [mpdecimal.c:6213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L6213) · [mpdecimal.h.in:526](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L526) · [mpdecimal.c:6200](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L6200) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_5e29d02cfcb3c6b0"></a>
## `mpd_qmul_ssize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a * b. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Первый множитель. |
| `b` | `mpd_ssize_t` | [in] Второй множитель. Этот вариант принимает b как нативное целое и преобразует его в десятичное число для вычисления. |
| `ctx` | `@const_mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qmul_ssize ( mpd_t * result , const mpd_t * a , mpd_ssize_t b , const mpd_context_t * ctx , uint32_t * status )
```

Умножьте десятичную дробь на mpd_ssize_t.

**Нативный результат:** `void`.

**Форма вызова [`mpd_qmul_ssize`](../number.lm2#L8201):**

```lm2
number\decimal\mpdecimal\qmul_ssize(input_result input_a input_b input_ctx input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:6158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-6158)

Источник: [mpdecimal.c:6156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L6156) · [mpdecimal.h.in:499](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L499) · [mpdecimal.c:6158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L6158) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_6f919e037927ea8c"></a>
## `mpd_qmul_u32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a * b. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Первый множитель. |
| `b` | `uint32_t` | [in] Второй множитель. Этот вариант принимает b как нативное целое и преобразует его в десятичное число для вычисления. |
| `ctx` | `@const_mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qmul_u32 ( mpd_t * result , const mpd_t * a , uint32_t b , const mpd_context_t * ctx , uint32_t * status )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_qmul_u32`](../number.lm2#L9846):**

```lm2
number\decimal\mpdecimal\qmul_u32(input_result input_a input_b input_ctx input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:6192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-6192)

Источник: [mpdecimal.h.in:502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L502) · [mpdecimal.c:6192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L6192) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_49006c534c2dcd4a"></a>
## `mpd_qmul_u64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a * b. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Первый множитель. |
| `b` | `uint64_t` | [in] Второй множитель. Этот вариант принимает b как нативное целое и преобразует его в десятичное число для вычисления. |
| `ctx` | `@const_mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qmul_u64 ( mpd_t * result , const mpd_t * a , uint64_t b , const mpd_context_t * ctx , uint32_t * status )
```

Умножьте десятичную дробь на uint64_t.

**Нативный результат:** `void`.

**Форма вызова [`mpd_qmul_u64`](../number.lm2#L9961):**

```lm2
number\decimal\mpdecimal\qmul_u64(input_result input_a input_b input_ctx input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [mpdecimal.c:6207](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-6207) · [mpdecimal.c:6229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-6229)

Источник: [mpdecimal.c:6227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L6227) · [mpdecimal.h.in:527](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L527) · [mpdecimal.c:6207](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L6207) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_75a1678993e9aeb6"></a>
## `mpd_qmul_uint`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a * b. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Первый множитель. |
| `b` | `mpd_uint_t` | [in] Второй множитель. Этот вариант принимает b как нативное целое и преобразует его в десятичное число для вычисления. |
| `ctx` | `@const_mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qmul_uint ( mpd_t * result , const mpd_t * a , mpd_uint_t b , const mpd_context_t * ctx , uint32_t * status )
```

Умножьте десятичную дробь на mpd_uint_t.

**Нативный результат:** `void`.

**Форма вызова [`mpd_qmul_uint`](../number.lm2#L8465):**

```lm2
number\decimal\mpdecimal\qmul_uint(input_result input_a input_b input_ctx input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:6172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-6172)

Источник: [mpdecimal.c:6170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L6170) · [mpdecimal.h.in:501](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L501) · [mpdecimal.c:6172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L6172) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_19c3ecc32242fd28"></a>
## `mpd_qncopy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@const_mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

**Тип результата LMX:** `@mpd_t`.

```c
mpd_t * mpd_qncopy ( const mpd_t * a )
```

Верните вновь выделенную копию операнда. В случае ошибки статус устанавливается на MPD_Malloc_error, а return value — NULL.

**Нативный результат:** `mpd_t *`.

**Форма вызова [`mpd_qncopy`](../number.lm2#L10694):**

```lm2
number\decimal\mpdecimal\qncopy(input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:2059](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2059)

Источник: [mpdecimal.c:2054](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2054) · [mpdecimal.h.in:440](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L440) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_b31e30c78061e850"></a>
## `mpd_qnew`

### Аргументы

Без аргументов.

**Тип результата LMX:** `@mpd_t`.

```c
mpd_t * mpd_qnew ( void )
```

Выделите новую десятичную дробь с коэффициентом длины MPD_MINALLOC. В случае ошибки return value — NULL.

**Нативный результат:** `mpd_t *`.

**Форма вызова [`mpd_qnew`](../number.lm2#L10598):**

```lm2
number\decimal\mpdecimal\qnew()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [mpalloc.c:181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpalloc.c&lang=ru#line-181)

Источник: [mpalloc.c:178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpalloc.c#L178) · [mpdecimal.h.in:785](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L785)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_745e861197f94930"></a>
## `mpd_qnew_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `nwords` | `mpd_ssize_t` | Требуемая вместимость коэффициента в словах mpd_uint_t. † |

**Тип результата LMX:** `@mpd_t`.

```c
mpd_t * mpd_qnew_size ( mpd_ssize_t nwords )
```

Выделите новую десятичную дробь с коэффициентом длины 'nwords'. В случае ошибки return value — NULL.

**Нативный результат:** `mpd_t *`.

**Форма вызова [`mpd_qnew_size`](../number.lm2#L10508):**

```lm2
number\decimal\mpdecimal\qnew_size(input_nwords)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpalloc.c:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpalloc.c&lang=ru#line-152)

Источник: [mpalloc.c:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpalloc.c#L149) · [mpdecimal.h.in:787](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L787)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_5b9fecbb7b8cfaf0"></a>
## `mpd_qnext_minus`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи наибольшего представимого десятичного числа, меньшего a. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Десятичный аргумент для вычисления наибольшего представимого десятичного числа, меньшего a. |
| `ctx` | `@const_mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qnext_minus ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

Наибольшее представимое число, меньшее операнда.

**Нативный результат:** `void`.

**Форма вызова [`mpd_qnext_minus`](../number.lm2#L8685):**

```lm2
number\decimal\mpdecimal\qnext_minus(input_result input_a input_ctx input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:6286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-6286)

Источник: [mpdecimal.c:6284](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L6284) · [mpdecimal.h.in:481](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L481) · [mpdecimal.c:6286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L6286) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_96d85cd8365ae635"></a>
## `mpd_qnext_plus`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи наименьшего представимого десятичного числа, большего a. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Десятичный аргумент для вычисления наименьшего представимого десятичного числа, большего a. |
| `ctx` | `@const_mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qnext_plus ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

Наименьшее представимое число, большее операнда.

**Нативный результат:** `void`.

**Форма вызова [`mpd_qnext_plus`](../number.lm2#L8697):**

```lm2
number\decimal\mpdecimal\qnext_plus(input_result input_a input_ctx input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:6333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-6333)

Источник: [mpdecimal.c:6331](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L6331) · [mpdecimal.h.in:482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L482) · [mpdecimal.c:6333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L6333) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_e26da8851357f325"></a>
## `mpd_qnext_toward`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи следующего представимого десятичного числа от a в направлении b. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Исходное десятичное число. |
| `b` | `@const_mpd_t` | [in] Целевое число, задающее направление шага среди представимых чисел. |
| `ctx` | `@const_mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qnext_toward ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

Число, ближайшее к первому операнду и направленное ко второму операнду.

**Нативный результат:** `void`.

**Форма вызова [`mpd_qnext_toward`](../number.lm2#L9028):**

```lm2
number\decimal\mpdecimal\qnext_toward(input_result input_a input_b input_ctx input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:6383](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-6383)

Источник: [mpdecimal.c:6378](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L6378) · [mpdecimal.h.in:483](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L483) · [mpdecimal.c:6383](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L6383) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_488391b1388b7c4c"></a>
## `mpd_qor`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи поцифрового логического OR над a и b. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Первый логический десятичный операнд: неотрицательный, с нулевым показателем и цифрами коэффициента 0 или 1. |
| `b` | `@const_mpd_t` | [in] Второй логический десятичный операнд: неотрицательный, с нулевым показателем и цифрами коэффициента 0 или 1. |
| `ctx` | `@const_mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qor ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

Логическое Или

**Нативный результат:** `void`.

**Форма вызова [`mpd_qor`](../number.lm2#L9043):**

```lm2
number\decimal\mpdecimal\qor(input_result input_a input_b input_ctx input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:2870](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2870)

Источник: [mpdecimal.c:2868](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2868) · [mpdecimal.h.in:448](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L448) · [mpdecimal.c:2870](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2870) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_6466e823e524dba1"></a>
## `mpd_qplus`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a с округлением по контексту. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Десятичный аргумент для вычисления a с округлением по контексту. |
| `ctx` | `@const_mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qplus ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

Как operator плюс.

**Нативный результат:** `void`.

**Форма вызова [`mpd_qplus`](../number.lm2#L8709):**

```lm2
number\decimal\mpdecimal\qplus(input_result input_a input_ctx input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:6265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-6265)

Источник: [mpdecimal.c:6263](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L6263) · [mpdecimal.h.in:480](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L480) · [mpdecimal.c:6265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L6265) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_79193ceb05a901f3"></a>
## `mpd_qpow`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи base в степени exp. Хранимое числовое значение заменяется результатом. |
| `base` | `@const_mpd_t` | [in] Десятичное основание степени. |
| `exp` | `@const_mpd_t` | [in] Десятичный показатель степени. |
| `ctx` | `@const_mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qpow ( mpd_t * result , const mpd_t * base , const mpd_t * exp , const mpd_context_t * ctx , uint32_t * status )
```

Степенная function: base**exp

**Нативный результат:** `void`.

**Форма вызова [`mpd_qpow`](../number.lm2#L9150):**

```lm2
number\decimal\mpdecimal\qpow(input_result input_base input_exp input_ctx input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:6851](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-6851)

Источник: [mpdecimal.c:6849](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L6849) · [mpdecimal.h.in:513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L513) · [mpdecimal.c:6851](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L6851) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: pow (связанная операция C)](https://devdocs.io/c/numeric/math/pow) · [Википедия: Возведение в степень](https://ru.wikipedia.org/wiki/%D0%92%D0%BE%D0%B7%D0%B2%D0%B5%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5_%D0%B2_%D1%81%D1%82%D0%B5%D0%BF%D0%B5%D0%BD%D1%8C) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_af078543fe38acf7"></a>
## `mpd_qpowmod`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи base в степени exp по модулю mod. Хранимое числовое значение заменяется результатом. |
| `base` | `@const_mpd_t` | [in] Десятичное основание степени. |
| `exp` | `@const_mpd_t` | [in] Десятичный показатель степени. |
| `mod` | `@const_mpd_t` | [in] Модуль, по которому сокращается результат степени; операнды модульной степени должны иметь целые значения. |
| `ctx` | `@const_mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qpowmod ( mpd_t * result , const mpd_t * base , const mpd_t * exp , const mpd_t * mod , const mpd_context_t * ctx , uint32_t * status )
```

function powmod: (base**exp) % mod

**Нативный результат:** `void`.

**Форма вызова [`mpd_qpowmod`](../number.lm2#L9196):**

```lm2
number\decimal\mpdecimal\qpowmod(input_result input_base input_exp input_mod input_ctx input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:6972](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-6972)

Источник: [mpdecimal.c:6970](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L6970) · [mpdecimal.h.in:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L514) · [mpdecimal.c:6972](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L6972) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Возведение в степень](https://ru.wikipedia.org/wiki/%D0%92%D0%BE%D0%B7%D0%B2%D0%B5%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5_%D0%B2_%D1%81%D1%82%D0%B5%D0%BF%D0%B5%D0%BD%D1%8C) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_67cacf9280bf8050"></a>
## `mpd_qquantize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a, округлённого к показателю степени, заданному b. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Десятичное число, которое округляется к заданному кванту. |
| `b` | `@const_mpd_t` | [in] Десятичное число, показатель которого задаёт квант результата; коэффициент b не задаёт числовое значение результата. |
| `ctx` | `@const_mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qquantize ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_qquantize`](../number.lm2#L9056):**

```lm2
number\decimal\mpdecimal\qquantize(input_result input_a input_b input_ctx input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:7104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-7104)

Источник: [mpdecimal.h.in:484](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L484) · [mpdecimal.c:7104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L7104) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Округление](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D1%80%D1%83%D0%B3%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_e485cf6bd2ae63ed"></a>
## `mpd_qreduce`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a с удалёнными незначащими завершающими нулями коэффициента. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Десятичный аргумент для вычисления a с удалёнными незначащими завершающими нулями коэффициента. |
| `ctx` | `@const_mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qreduce ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_qreduce`](../number.lm2#L8720):**

```lm2
number\decimal\mpdecimal\qreduce(input_result input_a input_ctx input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:7178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-7178)

Источник: [mpdecimal.h.in:487](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L487) · [mpdecimal.c:7178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L7178) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_1673691791886939"></a>
## `mpd_qrem`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@mpd_t` | [out] Подготовленный десятичный объект для записи остатка от деления a на b. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Делимое, остаток которого вычисляется. |
| `b` | `@const_mpd_t` | [in] Делитель, по которому вычисляется остаток. |
| `ctx` | `@const_mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qrem ( mpd_t * r , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_qrem`](../number.lm2#L8866):**

```lm2
number\decimal\mpdecimal\qrem(input_r input_a input_b input_ctx input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:7215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-7215)

Источник: [mpdecimal.h.in:510](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L510) · [mpdecimal.c:7215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L7215) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_df72f2e9d547c6ed"></a>
## `mpd_qrem_near`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@mpd_t` | [out] Подготовленный десятичный объект для записи остатка для ближайшего целого частного; при равенстве выбирается чётное частное. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Делимое. |
| `b` | `@const_mpd_t` | [in] Делитель. |
| `ctx` | `@const_mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qrem_near ( mpd_t * r , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_qrem_near`](../number.lm2#L8878):**

```lm2
number\decimal\mpdecimal\qrem_near(input_r input_a input_b input_ctx input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:7252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-7252)

Источник: [mpdecimal.h.in:511](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L511) · [mpdecimal.c:7252](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L7252) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_c04bca4415f09a4d"></a>
## `mpd_qrescale`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a, приведённого к десятичному показателю exp. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Десятичное число, квант которого изменяется. |
| `exp` | `mpd_ssize_t` | [in] Требуемый десятичный показатель результата, задающий позицию младшей цифры коэффициента. |
| `ctx` | `@const_mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qrescale ( mpd_t * result , const mpd_t * a , mpd_ssize_t exp , const mpd_context_t * ctx , uint32_t * status )
```

Измените масштаб числа так, чтобы оно имело показатель 'exp'. Не учитывает точность context, emax, emin, но использует режим округления. Специальные номера спокойно копируются. Ограничения:

MPD_MIN_ETINY <= exp <= MPD_MAX_EMAX+1
result->цифры <= MPD_MAX_PREC+1

**Нативный результат:** `void`.

**Форма вызова [`mpd_qrescale`](../number.lm2#L8237):**

```lm2
number\decimal\mpdecimal\qrescale(input_result input_a input_exp input_ctx input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:7403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-7403)

Источник: [mpdecimal.c:7394](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L7394) · [mpdecimal.h.in:485](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L485) · [mpdecimal.c:7403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L7403) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Округление](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D1%80%D1%83%D0%B3%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_c39d576f5003d26d"></a>
## `mpd_qrescale_fmt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a, приведённого к десятичному показателю exp. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Десятичное число, квант которого изменяется. |
| `exp` | `mpd_ssize_t` | [in] Требуемый десятичный показатель результата, задающий позицию младшей цифры коэффициента. |
| `ctx` | `@const_mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qrescale_fmt ( mpd_t * result , const mpd_t * a , mpd_ssize_t exp , const mpd_context_t * ctx , uint32_t * status )
```

То же, что mpd_qrescale, но с ослабленными ограничениями. Результат этой function следует использовать только для форматирования числа и никогда в качестве входных данных для других операций.

MPD_MIN_ETINY-MPD_MAX_PREC <= exp <= MPD_MAX_EMAX+1
result->цифры <= MPD_MAX_PREC+1

**Нативный результат:** `void`.

**Форма вызова [`mpd_qrescale_fmt`](../number.lm2#L8252):**

```lm2
number\decimal\mpdecimal\qrescale_fmt(input_result input_a input_exp input_ctx input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:7423](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-7423)

Источник: [mpdecimal.c:7414](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L7414) · [mpdecimal.h.in:486](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L486) · [mpdecimal.c:7423](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L7423) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Округление](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D1%80%D1%83%D0%B3%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_920e4c6e112d2fa5"></a>
## `mpd_qresize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `nwords` | `mpd_ssize_t` | Требуемая вместимость коэффициента в словах mpd_uint_t. † |
| `status` | `@uint32_t` | Накопитель битовых флагов, в который побитовым OR добавляются состояния арифметики, преобразования или выделения памяти. † |

**Тип результата LMX:** `int`.

```c
int mpd_qresize ( mpd_t * result , mpd_ssize_t nwords , uint32_t * status )
```

Измените размер коэффициента. Существующие данные до 'nwords' остаются нетронутыми. В случае успеха верните 1, в противном случае — 0.

Инвариант ввода: MPD_MINALLOC <= result->alloc.

Случай nwords == result->alloc:
'result' не изменен. Верните 1.

Регистровые слова > результат->выделить:
Успех перераспределения случая:
Значение 'result' не меняется. Верните 1.
Ошибка перераспределения регистра:
'result' имеет значение NaN, статус обновляется с помощью MPD_Malloc_error. Верните 0.

Регистр nwords < result->alloc:
Случай is_static_data или сбой перераспределения [1]:
'result'  не изменился. Верните 1.
Успех перераспределения случая:
Значение результата неопределенное (ожидаемое). Возврат 1.

[1] В этом случае старая (теперь увеличенная) область все еще действительна.

**Нативный результат:** `int`.

**Форма вызова [`mpd_qresize`](../number.lm2#L7784):**

```lm2
number\decimal\mpdecimal\qresize(input_result input_nwords input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:498](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-498)

Источник: [mpdecimal.c:473](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L473) · [mpdecimal.h.in:791](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L791) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_3a751992f1d4af59"></a>
## `mpd_qresize_zero`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `nwords` | `mpd_ssize_t` | Требуемая вместимость коэффициента в словах mpd_uint_t. † |
| `status` | `@uint32_t` | Накопитель битовых флагов, в который побитовым OR добавляются состояния арифметики, преобразования или выделения памяти. † |

**Тип результата LMX:** `int`.

```c
int mpd_qresize_zero ( mpd_t * result , mpd_ssize_t nwords , uint32_t * status )
```

То же, что mpd_qresize, но полный коэффициент (включая старую область memory!) инициализируется нулем.

**Нативный результат:** `int`.

**Форма вызова [`mpd_qresize_zero`](../number.lm2#L7792):**

```lm2
number\decimal\mpdecimal\qresize_zero(input_result input_nwords input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:543](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-543)

Источник: [mpdecimal.c:540](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L540) · [mpdecimal.h.in:792](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L792) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_c9a9330bfe182707"></a>
## `mpd_qrotate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи коэффициента a, циклически сдвинутого на b десятичных цифр в пределах точности контекста. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Десятичное число, цифры коэффициента которого циклически сдвигаются. |
| `b` | `@const_mpd_t` | [in] Знаковое число цифр, представленное как целое с нулевым показателем; положительное означает сдвиг влево, отрицательное — вправо. |
| `ctx` | `@const_mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qrotate ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

Поверните коэффициент 'a' на цифры 'b'. 'b' должно быть integer с показателем 0.

**Нативный результат:** `void`.

**Форма вызова [`mpd_qrotate`](../number.lm2#L9070):**

```lm2
number\decimal\mpdecimal\qrotate(input_result input_a input_b input_ctx input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:2966](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2966)

Источник: [mpdecimal.c:2961](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2961) · [mpdecimal.h.in:453](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L453) · [mpdecimal.c:2966](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2966) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_6ac06cb7ec3cc9c9"></a>
## `mpd_qround_to_int`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a, округлённого до целого по режиму контекста. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Десятичный аргумент для вычисления a, округлённого до целого по режиму контекста. |
| `ctx` | `@const_mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qround_to_int ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_qround_to_int`](../number.lm2#L8732):**

```lm2
number\decimal\mpdecimal\qround_to_int(input_result input_a input_ctx input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:7483](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-7483)

Источник: [mpdecimal.h.in:469](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L469) · [mpdecimal.c:7483](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L7483) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Числовые преобразования в C: по теме](https://devdocs.io/c/language/conversion) · [Википедия: Округление](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D1%80%D1%83%D0%B3%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_8956a9c8b7048a50"></a>
## `mpd_qround_to_intx`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a, округлённого до целого с сообщением о неточности и округлении. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Десятичный аргумент для вычисления a, округлённого до целого с сообщением о неточности и округлении. |
| `ctx` | `@const_mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qround_to_intx ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_qround_to_intx`](../number.lm2#L8744):**

```lm2
number\decimal\mpdecimal\qround_to_intx(input_result input_a input_ctx input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:7476](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-7476)

Источник: [mpdecimal.h.in:468](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L468) · [mpdecimal.c:7476](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L7476) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Округление](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D1%80%D1%83%D0%B3%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_2db6aa67476e26f4"></a>
## `mpd_qscaleb`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a, умноженного на 10 в степени b. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Десятичное число, показатель которого изменяется. |
| `b` | `@const_mpd_t` | [in] Целое приращение показателя, представленное с нулевым десятичным показателем; реализация проверяет допустимый диапазон, зависящий от контекста. |
| `ctx` | `@const_mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qscaleb ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

b должно быть integer с показателем 0 и находиться в диапазоне +-2*(emax + prec). XXX: На мой взгляд +-(2*emax + prec) было бы более разумно. Результатом является a со значением b, добавленным к его показателю.

**Нативный результат:** `void`.

**Форма вызова [`mpd_qscaleb`](../number.lm2#L9085):**

```lm2
number\decimal\mpdecimal\qscaleb(input_result input_a input_b input_ctx input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:3042](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3042)

Источник: [mpdecimal.c:3036](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3036) · [mpdecimal.h.in:449](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L449) · [mpdecimal.c:3042](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3042) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_30a11435d6e09686"></a>
## `mpd_qset_i32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи переданного нативного целого в виде десятичного числа. Хранимое числовое значение заменяется результатом. |
| `a` | `int32_t` | [in] Нативное целое, которое записывается в десятичный объект. |
| `ctx` | `@const_mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qset_i32 ( mpd_t * result , int32_t a , const mpd_context_t * ctx , uint32_t * status )
```

спокойно установите десятичную дробь из int32_t

**Нативный результат:** `void`.

**Форма вызова [`mpd_qset_i32`](../number.lm2#L7565):**

```lm2
number\decimal\mpdecimal\qset_i32(input_result input_a input_ctx input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:1183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1183)

Источник: [mpdecimal.c:1181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1181) · [mpdecimal.h.in:403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L403) · [mpdecimal.c:1183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1183) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_e90730f1fcd7cc7e"></a>
## `mpd_qset_i64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи переданного нативного целого в виде десятичного числа. Хранимое числовое значение заменяется результатом. |
| `a` | `int64_t` | [in] Нативное целое, которое записывается в десятичный объект. |
| `ctx` | `@const_mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qset_i64 ( mpd_t * result , int64_t a , const mpd_context_t * ctx , uint32_t * status )
```

спокойно установите десятичную дробь из int64_t

**Нативный результат:** `void`.

**Форма вызова [`mpd_qset_i64`](../number.lm2#L7622):**

```lm2
number\decimal\mpdecimal\qset_i64(input_result input_a input_ctx input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:1262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1262)

Источник: [mpdecimal.c:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1260) · [mpdecimal.h.in:407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L407) · [mpdecimal.c:1262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1262) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_c79286b082b0cf21"></a>
## `mpd_qset_i64_exact`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `a` | `int64_t` | Нативное 64-битное целое для точной записи в десятичный объект. † |
| `status` | `@uint32_t` | Накопитель битовых флагов, в который побитовым OR добавляются состояния арифметики, преобразования или выделения памяти. † |

```c
void mpd_qset_i64_exact ( mpd_t * result , int64_t a , uint32_t * status )
```

спокойно установите десятичную дробь из int64_t, используйте maxcontext для преобразования

**Нативный результат:** `void`.

**Форма вызова [`mpd_qset_i64_exact`](../number.lm2#L7674):**

```lm2
number\decimal\mpdecimal\qset_i64_exact(input_result input_a input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:1274](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1274)

Источник: [mpdecimal.c:1272](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1272) · [mpdecimal.h.in:409](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L409) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_a477bc711ace37b5"></a>
## `mpd_qset_ssize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи переданного нативного целого в виде десятичного числа. Хранимое числовое значение заменяется результатом. |
| `a` | `mpd_ssize_t` | [in] Нативное целое, которое записывается в десятичный объект. |
| `ctx` | `@const_mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qset_ssize ( mpd_t * result , mpd_ssize_t a , const mpd_context_t * ctx , uint32_t * status )
```

спокойно присвойте integer type C mpd_t

спокойно установите десятичную дробь из mpd_ssize_t

**Нативный результат:** `void`.

**Форма вызова [`mpd_qset_ssize`](../number.lm2#L7707):**

```lm2
number\decimal\mpdecimal\qset_ssize(input_result input_a input_ctx input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:1165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1165)

Источник: [mpdecimal.c:1163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1163) · [mpdecimal.h.in:401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L401) · [mpdecimal.h.in:402](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L402) · [mpdecimal.c:1165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1165) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_b790c46b3c00b5e5"></a>
## `mpd_qset_string`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `@mpd_t` | [out] Подготовленный десятичный объект для записи десятичного значения, разобранного из s. Хранимое числовое значение заменяется результатом. |
| `s` | `const_char_ptr` | [in] Завершённый нулём текст десятичного числа: знак, коэффициент, необязательный показатель либо поддерживаемая запись специального значения. |
| `ctx` | `@const_mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qset_string ( mpd_t * dec , const char * s , const mpd_context_t * ctx , uint32_t * status )
```

присвоение из string

преобразовать string символов в десятичную дробь

**Нативный результат:** `void`.

**Форма вызова [`mpd_qset_string`](../number.lm2#L7425):**

```lm2
number\decimal\mpdecimal\qset_string(input_dec input_s input_ctx input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [io.c:198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=ru#line-198)

Источник: [io.c:196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/io.c#L196) · [mpdecimal.h.in:389](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L389) · [mpdecimal.h.in:390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L390) · [io.c:198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/io.c#L198) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Экспоненциальная запись](https://ru.wikipedia.org/wiki/%D0%AD%D0%BA%D1%81%D0%BF%D0%BE%D0%BD%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_9c6a984297435eba"></a>
## `mpd_qset_string_exact`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `@mpd_t` | [out] Подготовленный десятичный объект для записи десятичного значения, разобранного из s. Хранимое числовое значение заменяется результатом. |
| `s` | `const_char_ptr` | [in] Завершённый нулём текст десятичного числа: знак, коэффициент, необязательный показатель либо поддерживаемая запись специального значения. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qset_string_exact ( mpd_t * dec , const char * s , uint32_t * status )
```

преобразовать string символов в десятичную дробь, использовать maxcontext для преобразования

**Нативный результат:** `void`.

**Форма вызова [`mpd_qset_string_exact`](../number.lm2#L7458):**

```lm2
number\decimal\mpdecimal\qset_string_exact(input_dec input_s input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [io.c:330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=ru#line-330)

Источник: [io.c:328](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/io.c#L328) · [mpdecimal.h.in:391](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L391) · [io.c:330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/io.c#L330) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Экспоненциальная запись](https://ru.wikipedia.org/wiki/%D0%AD%D0%BA%D1%81%D0%BF%D0%BE%D0%BD%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_ac12e26543937568"></a>
## `mpd_qset_u32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи переданного нативного целого в виде десятичного числа. Хранимое числовое значение заменяется результатом. |
| `a` | `uint32_t` | [in] Нативное целое, которое записывается в десятичный объект. |
| `ctx` | `@const_mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qset_u32 ( mpd_t * result , uint32_t a , const mpd_context_t * ctx , uint32_t * status )
```

спокойно установите десятичную дробь из uint32_t

**Нативный результат:** `void`.

**Форма вызова [`mpd_qset_u32`](../number.lm2#L10119):**

```lm2
number\decimal\mpdecimal\qset_u32(input_result input_a input_ctx input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:1191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1191)

Источник: [mpdecimal.c:1189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1189) · [mpdecimal.h.in:405](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L405) · [mpdecimal.c:1191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1191) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_beabe232dc00a5ce"></a>
## `mpd_qset_u64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи переданного нативного целого в виде десятичного числа. Хранимое числовое значение заменяется результатом. |
| `a` | `uint64_t` | [in] Нативное целое, которое записывается в десятичный объект. |
| `ctx` | `@const_mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qset_u64 ( mpd_t * result , uint64_t a , const mpd_context_t * ctx , uint32_t * status )
```

спокойно установите десятичную дробь из uint64_t

**Нативный результат:** `void`.

**Форма вызова [`mpd_qset_u64`](../number.lm2#L10190):**

```lm2
number\decimal\mpdecimal\qset_u64(input_result input_a input_ctx input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:1295](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1295)

Источник: [mpdecimal.c:1293](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1293) · [mpdecimal.h.in:408](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L408) · [mpdecimal.c:1295](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1295) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_b38e775e5300a3e0"></a>
## `mpd_qset_u64_exact`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `a` | `uint64_t` | Нативное 64-битное целое для точной записи в десятичный объект. † |
| `status` | `@uint32_t` | Накопитель битовых флагов, в который побитовым OR добавляются состояния арифметики, преобразования или выделения памяти. † |

```c
void mpd_qset_u64_exact ( mpd_t * result , uint64_t a , uint32_t * status )
```

спокойно установите десятичную дробь из uint64_t, используйте maxcontext для преобразования

**Нативный результат:** `void`.

**Форма вызова [`mpd_qset_u64_exact`](../number.lm2#L10242):**

```lm2
number\decimal\mpdecimal\qset_u64_exact(input_result input_a input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:1307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1307)

Источник: [mpdecimal.c:1305](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1305) · [mpdecimal.h.in:410](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L410) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_9e47ba39072b00e2"></a>
## `mpd_qset_uint`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи переданного нативного целого в виде десятичного числа. Хранимое числовое значение заменяется результатом. |
| `a` | `mpd_uint_t` | [in] Нативное целое, которое записывается в десятичный объект. |
| `ctx` | `@const_mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qset_uint ( mpd_t * result , mpd_uint_t a , const mpd_context_t * ctx , uint32_t * status )
```

спокойно установите десятичную дробь из mpd_uint_t

**Нативный результат:** `void`.

**Форма вызова [`mpd_qset_uint`](../number.lm2#L7825):**

```lm2
number\decimal\mpdecimal\qset_uint(input_result input_a input_ctx input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:1174](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1174)

Источник: [mpdecimal.c:1172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1172) · [mpdecimal.h.in:404](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L404) · [mpdecimal.c:1174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1174) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_7bc1d0ca456c40b5"></a>
## `mpd_qsetclamp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@mpd_context_t` | Контекст десятичной арифметики: точность, границы показателя степени, режим округления, перехватываемые состояния и флаги состояния. |
| `c` | `int` | Булева настройка 0/1 ограничения показателя по IEEE. † |

**Тип результата LMX:** `int`.

```c
int mpd_qsetclamp ( mpd_context_t * ctx , int c )
```

**Нативный результат:** `int`.

**Форма вызова [`mpd_qsetclamp`](../number.lm2#L7292):**

```lm2
number\decimal\mpdecimal\qsetclamp(input_ctx input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [context.c:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=ru#line-257)

Источник: [mpdecimal.h.in:291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L291) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_b3defecdc90d59ac"></a>
## `mpd_qsetcr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@mpd_context_t` | Контекст десятичной арифметики: точность, границы показателя степени, режим округления, перехватываемые состояния и флаги состояния. |
| `c` | `int` | Булева настройка 0/1 allcr, запрашивающая корректное округление трансцендентных результатов. † |

**Тип результата LMX:** `int`.

```c
int mpd_qsetcr ( mpd_context_t * ctx , int c )
```

**Нативный результат:** `int`.

**Форма вызова [`mpd_qsetcr`](../number.lm2#L7299):**

```lm2
number\decimal\mpdecimal\qsetcr(input_ctx input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [context.c:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=ru#line-267)

Источник: [mpdecimal.h.in:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L292) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_badf01ca7f5be8f3"></a>
## `mpd_qsetemax`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@mpd_context_t` | Контекст десятичной арифметики: точность, границы показателя степени, режим округления, перехватываемые состояния и флаги состояния. |
| `emax` | `mpd_ssize_t` | Максимально допустимый скорректированный десятичный показатель в арифметическом контексте. † |

**Тип результата LMX:** `int`.

```c
int mpd_qsetemax ( mpd_context_t * ctx , mpd_ssize_t emax )
```

**Нативный результат:** `int`.

**Форма вызова [`mpd_qsetemax`](../number.lm2#L7324):**

```lm2
number\decimal\mpdecimal\qsetemax(input_ctx input_emax)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [context.c:207](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=ru#line-207)

Источник: [mpdecimal.h.in:286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L286) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_0dfc82c6c596b814"></a>
## `mpd_qsetemin`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@mpd_context_t` | Контекст десятичной арифметики: точность, границы показателя степени, режим округления, перехватываемые состояния и флаги состояния. |
| `emin` | `mpd_ssize_t` | Минимально допустимый скорректированный десятичный показатель в арифметическом контексте. † |

**Тип результата LMX:** `int`.

```c
int mpd_qsetemin ( mpd_context_t * ctx , mpd_ssize_t emin )
```

**Нативный результат:** `int`.

**Форма вызова [`mpd_qsetemin`](../number.lm2#L7336):**

```lm2
number\decimal\mpdecimal\qsetemin(input_ctx input_emin)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [context.c:217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=ru#line-217)

Источник: [mpdecimal.h.in:287](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L287) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_5629f1f936262237"></a>
## `mpd_qsetprec`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@mpd_context_t` | Контекст десятичной арифметики: точность, границы показателя степени, режим округления, перехватываемые состояния и флаги состояния. |
| `prec` | `mpd_ssize_t` | Требуемая арифметическая точность операции. † |

**Тип результата LMX:** `int`.

```c
int mpd_qsetprec ( mpd_context_t * ctx , mpd_ssize_t prec )
```

**Нативный результат:** `int`.

**Форма вызова [`mpd_qsetprec`](../number.lm2#L7348):**

```lm2
number\decimal\mpdecimal\qsetprec(input_ctx input_prec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [context.c:197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=ru#line-197)

Источник: [mpdecimal.h.in:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L285) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_efb307872f0d6af7"></a>
## `mpd_qsetround`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@mpd_context_t` | Контекст десятичной арифметики: точность, границы показателя степени, режим округления, перехватываемые состояния и флаги состояния. |
| `newround` | `int` | Новый режим десятичного округления. † |

**Тип результата LMX:** `int`.

```c
int mpd_qsetround ( mpd_context_t * ctx , int newround )
```

**Нативный результат:** `int`.

**Форма вызова [`mpd_qsetround`](../number.lm2#L7311):**

```lm2
number\decimal\mpdecimal\qsetround(input_ctx input_newround)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [context.c:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=ru#line-227)

Источник: [mpdecimal.h.in:288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L288) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Округление](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D1%80%D1%83%D0%B3%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_00050a387be62d53"></a>
## `mpd_qsetstatus`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@mpd_context_t` | [in,out] Десятичный контекст, сохранённые флаги состояния которого заменяются значением flags. |
| `flags` | `uint32_t` | [in] Новая полная битовая маска состояний. Значения больше MPD_Max_status отклоняются; setter заменяет прежнюю маску, не добавляет биты к ней и не вызывает trap. |

**Тип результата LMX:** `int`.

```c
int mpd_qsetstatus ( mpd_context_t * ctx , uint32_t flags )
```

**Нативный результат:** `int`.

**Форма вызова [`mpd_qsetstatus`](../number.lm2#L7372):**

```lm2
number\decimal\mpdecimal\qsetstatus(input_ctx input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [context.c:247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=ru#line-247)

Источник: [mpdecimal.h.in:290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L290) · [context.c:246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/context.c#L246) · [mpdecimal.h.in:216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L216)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_33ac85a9f1945ec6"></a>
## `mpd_qsettraps`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@mpd_context_t` | Контекст десятичной арифметики: точность, границы показателя степени, режим округления, перехватываемые состояния и флаги состояния. |
| `flags` | `uint32_t` | Битовая маска десятичных состояний, вызывающих trap. † |

**Тип результата LMX:** `int`.

```c
int mpd_qsettraps ( mpd_context_t * ctx , uint32_t flags )
```

**Нативный результат:** `int`.

**Форма вызова [`mpd_qsettraps`](../number.lm2#L7379):**

```lm2
number\decimal\mpdecimal\qsettraps(input_ctx input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [context.c:237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=ru#line-237)

Источник: [mpdecimal.h.in:289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L289) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_c8c308eeae705e29"></a>
## `mpd_qshift`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи коэффициента a, сдвинутого на b десятичных цифр. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Десятичное число, коэффициент которого сдвигается. |
| `b` | `@const_mpd_t` | [in] Знаковое число десятичных цифр сдвига, представленное как целое с нулевым показателем; положительное задаёт сдвиг влево, отрицательное — вправо. |
| `ctx` | `@const_mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qshift ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

То же, что и mpd_shiftn(), но сдвиг задается десятичной дробью b, которая должна быть integer с нулевым показателем степени. Бесконечность остается бесконечностью.

**Нативный результат:** `void`.

**Форма вызова [`mpd_qshift`](../number.lm2#L9100):**

```lm2
number\decimal\mpdecimal\qshift(input_result input_a input_b input_ctx input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:3144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3144)

Источник: [mpdecimal.c:3139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3139) · [mpdecimal.h.in:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L457) · [mpdecimal.c:3144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3144) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_658f87de6557b09a"></a>
## `mpd_qshiftl`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `a` | `@const_mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `n` | `mpd_ssize_t` | Число десятичных цифр коэффициента для сдвига влево или вправо. † |
| `status` | `@uint32_t` | Накопитель битовых флагов, в который побитовым OR добавляются состояния арифметики, преобразования или выделения памяти. † |

**Тип результата LMX:** `int`.

```c
int mpd_qshiftl ( mpd_t * result , const mpd_t * a , mpd_ssize_t n , uint32_t * status )
```

Сдвиг коэффициента операнда влево, без проверки специальных значений. Оба операнда могут быть одним и тем же pointer. Если длину результата необходимо увеличить, mpd_qresize() может завершиться неудачей с MPD_Malloc_error.

**Нативный результат:** `int`.

**Форма вызова [`mpd_qshiftl`](../number.lm2#L8397):**

```lm2
number\decimal\mpdecimal\qshiftl(input_result input_a input_n input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:2503](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2503)

Источник: [mpdecimal.c:2497](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2497) · [mpdecimal.h.in:454](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L454) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_8eeb727359cdd77d"></a>
## `mpd_qshiftn`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `a` | `@const_mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `n` | `mpd_ssize_t` | Знаковое число десятичных позиций сдвига; знак выбирает сдвиг влево либо вправо. † |
| `ctx` | `@const_mpd_context_t` | Контекст десятичной арифметики: точность, границы показателя степени, режим округления, перехватываемые состояния и флаги состояния. |
| `status` | `@uint32_t` | Накопитель битовых флагов, в который побитовым OR добавляются состояния арифметики, преобразования или выделения памяти. † |

```c
void mpd_qshiftn ( mpd_t * result , const mpd_t * a , mpd_ssize_t n , const mpd_context_t * ctx , uint32_t * status )
```

Сдвиньте коэффициент на n цифр, положительное n — сдвиг влево. В случае сдвига влево результат обезглавливается, чтобы соответствовать точности context. Если вы этого не хотите, используйте mpd_shiftl().

**Нативный результат:** `void`.

**Форма вызова [`mpd_qshiftn`](../number.lm2#L8271):**

```lm2
number\decimal\mpdecimal\qshiftn(input_result input_a input_n input_ctx input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:3112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3112)

Источник: [mpdecimal.c:3106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3106) · [mpdecimal.h.in:458](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L458) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_4f304f75db6656d5"></a>
## `mpd_qshiftr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `a` | `@const_mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `n` | `mpd_ssize_t` | Число десятичных цифр коэффициента для сдвига влево или вправо. † |
| `status` | `@uint32_t` | Накопитель битовых флагов, в который побитовым OR добавляются состояния арифметики, преобразования или выделения памяти. † |

**Тип результата LMX:** `mpd_uint_t`.

```c
mpd_uint_t mpd_qshiftr ( mpd_t * result , const mpd_t * a , mpd_ssize_t n , uint32_t * status )
```

Сдвиг коэффициента операнда вправо, без проверки специальных значений. Оба операнда могут быть одним и тем же pointer. Возвращает индикатор округления, который будет использоваться функцией mpd_rnd_incr(). Если длину результата необходимо увеличить, mpd_qcopy() или mpd_qresize() может завершиться неудачей с MPD_Malloc_error. В этих случаях возвращается MPD_UINT_MAX.

**Нативный результат:** `mpd_uint_t`.

**Форма вызова [`mpd_qshiftr`](../number.lm2#L8415):**

```lm2
number\decimal\mpdecimal\qshiftr(input_result input_a input_n input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:2630](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2630)

Источник: [mpdecimal.c:2622](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2622) · [mpdecimal.h.in:455](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L455) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_749f22bbac3b28ab"></a>
## `mpd_qshiftr_inplace`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `n` | `mpd_ssize_t` | Число десятичных цифр коэффициента для сдвига влево или вправо. † |

**Тип результата LMX:** `mpd_uint_t`.

```c
mpd_uint_t mpd_qshiftr_inplace ( mpd_t * result , mpd_ssize_t n )
```

Заместительный сдвиг коэффициента вправо, без проверки на спец. Возвращает индикатор округления для mpd_rnd_incr(). function не может дать сбой.

**Нативный результат:** `mpd_uint_t`.

**Форма вызова [`mpd_qshiftr_inplace`](../number.lm2#L7688):**

```lm2
number\decimal\mpdecimal\qshiftr_inplace(input_result input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:2593](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2593)

Источник: [mpdecimal.c:2587](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2587) · [mpdecimal.h.in:456](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L456) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_f86e399e7488426c"></a>
## `mpd_qsqrt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи квадратного корня из a. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Десятичный аргумент для вычисления квадратного корня из a. |
| `ctx` | `@const_mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qsqrt ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_qsqrt`](../number.lm2#L8755):**

```lm2
number\decimal\mpdecimal\qsqrt(input_result input_a input_ctx input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:8168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-8168)

Источник: [mpdecimal.h.in:519](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L519) · [mpdecimal.c:8168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L8168) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: sqrt (связанная операция C)](https://devdocs.io/c/numeric/math/sqrt) · [Википедия: Корень (математика)](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D0%B5%D0%BD%D1%8C_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_e163903178c6d215"></a>
## `mpd_qsset_i32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Статический десятичный объект с уже подготовленным буфером коэффициента минимум на два слова mpd_uint_t для записи переданного нативного целого в виде десятичного числа. Этот вариант непосредственно использует переданный буфер. |
| `a` | `int32_t` | [in] Нативное целое, которое записывается в десятичный объект. |
| `ctx` | `@const_mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qsset_i32 ( mpd_t * result , int32_t a , const mpd_context_t * ctx , uint32_t * status )
```

спокойно установите статическую десятичную дробь из int32_t

**Нативный результат:** `void`.

**Форма вызова [`mpd_qsset_i32`](../number.lm2#L7578):**

```lm2
number\decimal\mpdecimal\qsset_i32(input_result input_a input_ctx input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:1131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1131)

Источник: [mpdecimal.c:1129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1129) · [mpdecimal.h.in:415](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L415) · [mpdecimal.c:1131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1131) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_13254895d9bdcdab"></a>
## `mpd_qsset_i64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Статический десятичный объект с уже подготовленным буфером коэффициента минимум на два слова mpd_uint_t для записи переданного нативного целого в виде десятичного числа. Этот вариант непосредственно использует переданный буфер. |
| `a` | `int64_t` | [in] Нативное целое, которое записывается в десятичный объект. |
| `ctx` | `@const_mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qsset_i64 ( mpd_t * result , int64_t a , const mpd_context_t * ctx , uint32_t * status )
```

спокойно установите статическую десятичную дробь из int64_t

**Нативный результат:** `void`.

**Форма вызова [`mpd_qsset_i64`](../number.lm2#L7635):**

```lm2
number\decimal\mpdecimal\qsset_i64(input_result input_a input_ctx input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:1148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1148)

Источник: [mpdecimal.c:1146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1146) · [mpdecimal.h.in:667](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L667) · [mpdecimal.c:1148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1148) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_0cebec6b55f2d282"></a>
## `mpd_qsset_ssize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Статический десятичный объект с уже подготовленным буфером коэффициента минимум на два слова mpd_uint_t для записи переданного нативного целого в виде десятичного числа. Этот вариант непосредственно использует переданный буфер. |
| `a` | `mpd_ssize_t` | [in] Нативное целое, которое записывается в десятичный объект. |
| `ctx` | `@const_mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qsset_ssize ( mpd_t * result , mpd_ssize_t a , const mpd_context_t * ctx , uint32_t * status )
```

спокойно присвойте integer type C mpd_t со статическим коэффициентом

спокойно установите статическую десятичную дробь из mpd_ssize_t

**Нативный результат:** `void`.

**Форма вызова [`mpd_qsset_ssize`](../number.lm2#L7720):**

```lm2
number\decimal\mpdecimal\qsset_ssize(input_result input_a input_ctx input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:1097](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1097)

Источник: [mpdecimal.c:1095](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1095) · [mpdecimal.h.in:413](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L413) · [mpdecimal.h.in:414](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L414) · [mpdecimal.c:1097](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1097) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_811b08b4f675a6e2"></a>
## `mpd_qsset_u32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Статический десятичный объект с уже подготовленным буфером коэффициента минимум на два слова mpd_uint_t для записи переданного нативного целого в виде десятичного числа. Этот вариант непосредственно использует переданный буфер. |
| `a` | `uint32_t` | [in] Нативное целое, которое записывается в десятичный объект. |
| `ctx` | `@const_mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qsset_u32 ( mpd_t * result , uint32_t a , const mpd_context_t * ctx , uint32_t * status )
```

спокойно установите статическую десятичную дробь из uint32_t

**Нативный результат:** `void`.

**Форма вызова [`mpd_qsset_u32`](../number.lm2#L10132):**

```lm2
number\decimal\mpdecimal\qsset_u32(input_result input_a input_ctx input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:1139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1139)

Источник: [mpdecimal.c:1137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1137) · [mpdecimal.h.in:417](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L417) · [mpdecimal.c:1139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1139) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_e942bb9198ed978d"></a>
## `mpd_qsset_u64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Статический десятичный объект с уже подготовленным буфером коэффициента минимум на два слова mpd_uint_t для записи переданного нативного целого в виде десятичного числа. Этот вариант непосредственно использует переданный буфер. |
| `a` | `uint64_t` | [in] Нативное целое, которое записывается в десятичный объект. |
| `ctx` | `@const_mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qsset_u64 ( mpd_t * result , uint64_t a , const mpd_context_t * ctx , uint32_t * status )
```

спокойно установите статическую десятичную дробь из uint64_t

**Нативный результат:** `void`.

**Форма вызова [`mpd_qsset_u64`](../number.lm2#L10203):**

```lm2
number\decimal\mpdecimal\qsset_u64(input_result input_a input_ctx input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:1156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1156)

Источник: [mpdecimal.c:1154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1154) · [mpdecimal.h.in:668](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L668) · [mpdecimal.c:1156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1156) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_f37720e9e6a0f6bf"></a>
## `mpd_qsset_uint`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Статический десятичный объект с уже подготовленным буфером коэффициента минимум на два слова mpd_uint_t для записи переданного нативного целого в виде десятичного числа. Этот вариант непосредственно использует переданный буфер. |
| `a` | `mpd_uint_t` | [in] Нативное целое, которое записывается в десятичный объект. |
| `ctx` | `@const_mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qsset_uint ( mpd_t * result , mpd_uint_t a , const mpd_context_t * ctx , uint32_t * status )
```

спокойно установите статическую десятичную дробь из mpd_uint_t

**Нативный результат:** `void`.

**Форма вызова [`mpd_qsset_uint`](../number.lm2#L7838):**

```lm2
number\decimal\mpdecimal\qsset_uint(input_result input_a input_ctx input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:1122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1122)

Источник: [mpdecimal.c:1120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1120) · [mpdecimal.h.in:416](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L416) · [mpdecimal.c:1122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1122) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_5fc2e21609a0d300"></a>
## `mpd_qsub`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект, в который записывается a - b с округлением по ctx. Нужна память десятичного объекта, например полученного от mpd_qnew или mpd_new; прежнее числовое значение этого объекта не участвует в операции. |
| `a` | `@const_mpd_t` | [in] Десятичное уменьшаемое: число, из которого вычитается b. |
| `b` | `@const_mpd_t` | [in] Десятичное вычитаемое: число, которое вычитается из a. |
| `ctx` | `@const_mpd_context_t` | [in] Настройки вычисления результата: десятичная точность, границы показателя степени, режим округления и clamp. Эта quiet-операция сообщает новые состояния через status. |
| `status` | `@uint32_t` | [in,out] Накопитель флагов состояний, возникших при вычислении, например округления, неточного результата или деления на ноль. Новые биты добавляются побитовым OR; начальное значение 0 позволяет получить состояния только этого вызова. |

```c
void mpd_qsub ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

Вычтите б из а.

**Нативный результат:** `void`.

**Форма вызова [`mpd_qsub`](../number.lm2#L9115):**

```lm2
number\decimal\mpdecimal\qsub(input_result input_a input_b input_ctx input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:3524](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3524)

Источник: [mpdecimal.c:3522](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3522) · [mpdecimal.h.in:493](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L493) · [mpdecimal.c:3523](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3523) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203) · [mpalloc.c:180](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpalloc.c#L180) · [mpdecimal.h.in:216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L216)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_424ad2423d51f09d"></a>
## `mpd_qsub_i32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a - b. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Уменьшаемое: число, из которого вычитается b. |
| `b` | `int32_t` | [in] Вычитаемое: число, которое вычитается из a. Этот вариант принимает b как нативное целое и преобразует его в десятичное число для вычисления. |
| `ctx` | `@const_mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qsub_i32 ( mpd_t * result , const mpd_t * a , int32_t b , const mpd_context_t * ctx , uint32_t * status )
```

Вычтите int32_t из десятичной дроби.

**Нативный результат:** `void`.

**Форма вызова [`mpd_qsub_i32`](../number.lm2#L7985):**

```lm2
number\decimal\mpdecimal\qsub_i32(input_result input_a input_b input_ctx input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:3673](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3673)

Источник: [mpdecimal.c:3671](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3671) · [mpdecimal.h.in:495](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L495) · [mpdecimal.c:3673](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3673) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_bf4435d33ecb474c"></a>
## `mpd_qsub_i64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a - b. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Уменьшаемое: число, из которого вычитается b. |
| `b` | `int64_t` | [in] Вычитаемое: число, которое вычитается из a. Этот вариант принимает b как нативное целое и преобразует его в десятичное число для вычисления. |
| `ctx` | `@const_mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qsub_i64 ( mpd_t * result , const mpd_t * a , int64_t b , const mpd_context_t * ctx , uint32_t * status )
```

Вычтите int64_t из десятичной дроби.

**Нативный результат:** `void`.

**Форма вызова [`mpd_qsub_i64`](../number.lm2#L8100):**

```lm2
number\decimal\mpdecimal\qsub_i64(input_result input_a input_b input_ctx input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [mpdecimal.c:3690](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3690) · [mpdecimal.c:3706](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3706)

Источник: [mpdecimal.c:3688](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3688) · [mpdecimal.h.in:524](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L524) · [mpdecimal.c:3690](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3690) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_0c89616659ab257a"></a>
## `mpd_qsub_ssize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a - b. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Уменьшаемое: число, из которого вычитается b. |
| `b` | `mpd_ssize_t` | [in] Вычитаемое: число, которое вычитается из a. Этот вариант принимает b как нативное целое и преобразует его в десятичное число для вычисления. |
| `ctx` | `@const_mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qsub_ssize ( mpd_t * result , const mpd_t * a , mpd_ssize_t b , const mpd_context_t * ctx , uint32_t * status )
```

Вычтите mpd_ssize_t из десятичной дроби.

**Нативный результат:** `void`.

**Форма вызова [`mpd_qsub_ssize`](../number.lm2#L8215):**

```lm2
number\decimal\mpdecimal\qsub_ssize(input_result input_a input_b input_ctx input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:3583](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3583)

Источник: [mpdecimal.c:3581](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3581) · [mpdecimal.h.in:494](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L494) · [mpdecimal.c:3583](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3583) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_373a884711400340"></a>
## `mpd_qsub_u32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a - b. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Уменьшаемое: число, из которого вычитается b. |
| `b` | `uint32_t` | [in] Вычитаемое: число, которое вычитается из a. Этот вариант принимает b как нативное целое и преобразует его в десятичное число для вычисления. |
| `ctx` | `@const_mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qsub_u32 ( mpd_t * result , const mpd_t * a , uint32_t b , const mpd_context_t * ctx , uint32_t * status )
```

Вычтите uint32_t из десятичной дроби.

**Нативный результат:** `void`.

**Форма вызова [`mpd_qsub_u32`](../number.lm2#L9860):**

```lm2
number\decimal\mpdecimal\qsub_u32(input_result input_a input_b input_ctx input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:3681](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3681)

Источник: [mpdecimal.c:3679](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3679) · [mpdecimal.h.in:497](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L497) · [mpdecimal.c:3681](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3681) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_4dc04436fb9438c7"></a>
## `mpd_qsub_u64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a - b. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Уменьшаемое: число, из которого вычитается b. |
| `b` | `uint64_t` | [in] Вычитаемое: число, которое вычитается из a. Этот вариант принимает b как нативное целое и преобразует его в десятичное число для вычисления. |
| `ctx` | `@const_mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qsub_u64 ( mpd_t * result , const mpd_t * a , uint64_t b , const mpd_context_t * ctx , uint32_t * status )
```

Вычтите uint64_t из десятичной дроби.

**Нативный результат:** `void`.

**Форма вызова [`mpd_qsub_u64`](../number.lm2#L9975):**

```lm2
number\decimal\mpdecimal\qsub_u64(input_result input_a input_b input_ctx input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [mpdecimal.c:3698](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3698) · [mpdecimal.c:3720](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3720)

Источник: [mpdecimal.c:3696](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3696) · [mpdecimal.h.in:525](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L525) · [mpdecimal.c:3698](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3698) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_1b5f3e8fdb2876bb"></a>
## `mpd_qsub_uint`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a - b. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Уменьшаемое: число, из которого вычитается b. |
| `b` | `mpd_uint_t` | [in] Вычитаемое: число, которое вычитается из a. Этот вариант принимает b как нативное целое и преобразует его в десятичное число для вычисления. |
| `ctx` | `@const_mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qsub_uint ( mpd_t * result , const mpd_t * a , mpd_uint_t b , const mpd_context_t * ctx , uint32_t * status )
```

Вычтите mpd_uint_t из десятичной дроби.

**Нативный результат:** `void`.

**Форма вызова [`mpd_qsub_uint`](../number.lm2#L8479):**

```lm2
number\decimal\mpdecimal\qsub_uint(input_result input_a input_b input_ctx input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:3597](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3597)

Источник: [mpdecimal.c:3595](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3595) · [mpdecimal.h.in:496](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L496) · [mpdecimal.c:3597](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3597) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_e49e59c223fd51e0"></a>
## `mpd_qtrunc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи целой части a, усечённой к нулю. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Десятичный аргумент для вычисления целой части a, усечённой к нулю. |
| `ctx` | `@const_mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qtrunc ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_qtrunc`](../number.lm2#L8766):**

```lm2
number\decimal\mpdecimal\qtrunc(input_result input_a input_ctx input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:7490](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-7490)

Источник: [mpdecimal.h.in:470](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L470) · [mpdecimal.c:7490](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L7490) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: trunc (связанная операция C)](https://devdocs.io/c/numeric/math/trunc) · [Википедия: Округление](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D1%80%D1%83%D0%B3%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_416c8d6d5b87b32e"></a>
## `mpd_quantize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `a` | `@const_mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `b` | `@const_mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `ctx` | `@mpd_context_t` | Контекст десятичной арифметики: точность, границы показателя степени, режим округления, перехватываемые состояния и флаги состояния. |

```c
void mpd_quantize ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_quantize`](../number.lm2#L9447):**

```lm2
number\decimal\mpdecimal\quantize(input_result input_a input_b input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpsignal.c:873](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-873)

Источник: [mpdecimal.h.in:638](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L638) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203)

**По теме:** [DevDocs: Числовые преобразования в C: по теме](https://devdocs.io/c/language/conversion) · [Википедия: Округление](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D1%80%D1%83%D0%B3%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_cf938dd69d1ba55e"></a>
## `mpd_qxor`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи поцифрового логического XOR над a и b. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Первый логический десятичный операнд: неотрицательный, с нулевым показателем и цифрами коэффициента 0 или 1. |
| `b` | `@const_mpd_t` | [in] Второй логический десятичный операнд: неотрицательный, с нулевым показателем и цифрами коэффициента 0 или 1. |
| `ctx` | `@const_mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qxor ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

Логическое исключающее ИЛИ

**Нативный результат:** `void`.

**Форма вызова [`mpd_qxor`](../number.lm2#L9130):**

```lm2
number\decimal\mpdecimal\qxor(input_result input_a input_b input_ctx input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:3189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3189)

Источник: [mpdecimal.c:3187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3187) · [mpdecimal.h.in:450](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L450) · [mpdecimal.c:3189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3189) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_f065b1982630f0cd"></a>
## `mpd_radix`

### Аргументы

Без аргументов.

**Тип результата LMX:** `long`.

```c
long mpd_radix ( void )
```

Радикс

**Нативный результат:** `long`.

**Форма вызова [`mpd_radix`](../number.lm2#L10589):**

```lm2
number\decimal\mpdecimal\radix()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [mpdecimal.c:398](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-398)

Источник: [mpdecimal.c:396](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L396) · [mpdecimal.h.in:719](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L719)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_7432ef6918014c08"></a>
## `mpd_realloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ptr` | `@` | Ранее выделенная память, размер которой изменяется. † |
| `nmemb` | `mpd_size_t` | Количество выделяемых элементов памяти. † |
| `size` | `mpd_size_t` | Размер каждого выделяемого элемента в байтах. † |
| `err` | `@uint8_t` | Флаг ошибки при переполнении расчёта размера либо неудаче перевыделения памяти. † |

**Тип результата LMX:** `@`.

```c
void * mpd_realloc ( void * ptr , mpd_size_t nmemb , mpd_size_t size , uint8_t * err )
```

realloc с проверкой переполнения

**Нативный результат:** `void *`.

**Форма вызова [`mpd_realloc`](../number.lm2#L6900):**

```lm2
number\decimal\mpdecimal\realloc(input_ptr input_nmemb input_size input_err)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpalloc.c:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpalloc.c&lang=ru#line-109)

Источник: [mpalloc.c:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpalloc.c#L107) · [mpdecimal.h.in:782](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L782)

**По теме:** [DevDocs: realloc (связанная операция C)](https://devdocs.io/c/memory/realloc) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_9c6e3b286c77684b"></a>
## `mpd_reduce`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a с удалёнными незначащими завершающими нулями коэффициента. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Десятичный аргумент для вычисления a с удалёнными незначащими завершающими нулями коэффициента. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_reduce ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_reduce`](../number.lm2#L9722):**

```lm2
number\decimal\mpdecimal\reduce(input_result input_a input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpsignal.c:889](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-889)

Источник: [mpdecimal.h.in:640](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L640) · [mpsignal.c:889](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L889) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_930566aece8b5697"></a>
## `mpd_rem`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@mpd_t` | [out] Подготовленный десятичный объект для записи остатка от деления a на b. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Делимое, остаток которого вычисляется. |
| `b` | `@const_mpd_t` | [in] Делитель, по которому вычисляется остаток. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_rem ( mpd_t * r , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_rem`](../number.lm2#L9280):**

```lm2
number\decimal\mpdecimal\rem(input_r input_a input_b input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpsignal.c:897](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-897)

Источник: [mpdecimal.h.in:641](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L641) · [mpsignal.c:897](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L897) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_e3dfa222a01b0454"></a>
## `mpd_rem_near`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@mpd_t` | [out] Подготовленный десятичный объект для записи остатка для ближайшего целого частного; при равенстве выбирается чётное частное. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Делимое. |
| `b` | `@const_mpd_t` | [in] Делитель. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_rem_near ( mpd_t * r , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_rem_near`](../number.lm2#L9290):**

```lm2
number\decimal\mpdecimal\rem_near(input_r input_a input_b input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpsignal.c:905](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-905)

Источник: [mpdecimal.h.in:642](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L642) · [mpsignal.c:905](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L905) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_e46e832305fff667"></a>
## `mpd_rescale`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a, приведённого к десятичному показателю exp. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Десятичное число, квант которого изменяется. |
| `exp` | `mpd_ssize_t` | [in] Требуемый десятичный показатель результата, задающий позицию младшей цифры коэффициента. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_rescale ( mpd_t * result , const mpd_t * a , mpd_ssize_t exp , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_rescale`](../number.lm2#L8339):**

```lm2
number\decimal\mpdecimal\rescale(input_result input_a input_exp input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpsignal.c:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-881)

Источник: [mpdecimal.h.in:639](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L639) · [mpsignal.c:881](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L881) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Округление](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D1%80%D1%83%D0%B3%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_01ef105f22ef7c50"></a>
## `mpd_resize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `nwords` | `mpd_ssize_t` | Требуемая вместимость коэффициента в словах mpd_uint_t. † |
| `ctx` | `@mpd_context_t` | Контекст десятичной арифметики: точность, границы показателя степени, режим округления, перехватываемые состояния и флаги состояния. |

**Тип результата LMX:** `int`.

```c
int mpd_resize ( mpd_t * result , mpd_ssize_t nwords , mpd_context_t * ctx )
```

**Нативный результат:** `int`.

**Форма вызова [`mpd_resize`](../number.lm2#L7761):**

```lm2
number\decimal\mpdecimal\resize(input_result input_nwords input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:588](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-588)

Источник: [mpdecimal.h.in:795](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L795) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_887ddb8c87d29948"></a>
## `mpd_resize_zero`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `nwords` | `mpd_ssize_t` | Требуемая вместимость коэффициента в словах mpd_uint_t. † |
| `ctx` | `@mpd_context_t` | Контекст десятичной арифметики: точность, границы показателя степени, режим округления, перехватываемые состояния и флаги состояния. |

**Тип результата LMX:** `int`.

```c
int mpd_resize_zero ( mpd_t * result , mpd_ssize_t nwords , mpd_context_t * ctx )
```

**Нативный результат:** `int`.

**Форма вызова [`mpd_resize_zero`](../number.lm2#L7769):**

```lm2
number\decimal\mpdecimal\resize_zero(input_result input_nwords input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-599)

Источник: [mpdecimal.h.in:796](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L796) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_c5c5029b23f8741e"></a>
## `mpd_rotate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи коэффициента a, циклически сдвинутого на b десятичных цифр в пределах точности контекста. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Десятичное число, цифры коэффициента которого циклически сдвигаются. |
| `b` | `@const_mpd_t` | [in] Знаковое число цифр, представленное как целое с нулевым показателем; положительное означает сдвиг влево, отрицательное — вправо. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_rotate ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_rotate`](../number.lm2#L9458):**

```lm2
number\decimal\mpdecimal\rotate(input_result input_a input_b input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpsignal.c:398](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-398)

Источник: [mpdecimal.h.in:590](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L590) · [mpsignal.c:398](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L398) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_86352a1681e974ab"></a>
## `mpd_round_to_int`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a, округлённого до целого по режиму контекста. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Десятичный аргумент для вычисления a, округлённого до целого по режиму контекста. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_round_to_int ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_round_to_int`](../number.lm2#L9732):**

```lm2
number\decimal\mpdecimal\round_to_int(input_result input_a input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpsignal.c:921](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-921)

Источник: [mpdecimal.h.in:644](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L644) · [mpsignal.c:921](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L921) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Числовые преобразования в C: по теме](https://devdocs.io/c/language/conversion) · [Википедия: Округление](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D1%80%D1%83%D0%B3%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_b9c598e307f2610e"></a>
## `mpd_round_to_intx`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a, округлённого до целого с сообщением о неточности и округлении. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Десятичный аргумент для вычисления a, округлённого до целого с сообщением о неточности и округлении. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_round_to_intx ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_round_to_intx`](../number.lm2#L9742):**

```lm2
number\decimal\mpdecimal\round_to_intx(input_result input_a input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpsignal.c:913](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-913)

Источник: [mpdecimal.h.in:643](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L643) · [mpsignal.c:913](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L913) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Округление](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D1%80%D1%83%D0%B3%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_efadacc0e1ed6a0d"></a>
## `mpd_same_quantum`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@const_mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `b` | `@const_mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

**Тип результата LMX:** `int`.

```c
int mpd_same_quantum ( const mpd_t * a , const mpd_t * b )
```

**Нативный результат:** `int`.

**Форма вызова [`mpd_same_quantum`](../number.lm2#L10719):**

```lm2
number\decimal\mpdecimal\same_quantum(input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:7536](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-7536)

Источник: [mpdecimal.h.in:451](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L451) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_5d7cba2ff2aa429f"></a>
## `mpd_scaleb`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a, умноженного на 10 в степени b. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Десятичное число, показатель которого изменяется. |
| `b` | `@const_mpd_t` | [in] Целое приращение показателя, представленное с нулевым десятичным показателем; реализация проверяет допустимый диапазон, зависящий от контекста. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_scaleb ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_scaleb`](../number.lm2#L9469):**

```lm2
number\decimal\mpdecimal\scaleb(input_result input_a input_b input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpsignal.c:406](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-406)

Источник: [mpdecimal.h.in:591](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L591) · [mpsignal.c:406](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L406) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_7cdd6d59b4a78de9"></a>
## `mpd_set_const_data`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

```c
void mpd_set_const_data ( mpd_t * result )
```

Установить данные в константу

**Нативный результат:** `void`.

**Форма вызова [`mpd_set_const_data`](../number.lm2#L10991):**

```lm2
number\decimal\mpdecimal\set_const_data(input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:717](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-717)

Источник: [mpdecimal.c:715](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L715) · [mpdecimal.h.in:748](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L748) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_696c1de3b48d09ac"></a>
## `mpd_set_dynamic`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

```c
void mpd_set_dynamic ( mpd_t * result )
```

Установить динамический

**Нативный результат:** `void`.

**Форма вызова [`mpd_set_dynamic`](../number.lm2#L10997):**

```lm2
number\decimal\mpdecimal\set_dynamic(input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:680](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-680)

Источник: [mpdecimal.c:678](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L678) · [mpdecimal.h.in:743](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L743) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_7fa2e124afca33ec"></a>
## `mpd_set_dynamic_data`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

```c
void mpd_set_dynamic_data ( mpd_t * result )
```

Установите динамические данные

**Нативный результат:** `void`.

**Форма вызова [`mpd_set_dynamic_data`](../number.lm2#L11003):**

```lm2
number\decimal\mpdecimal\set_dynamic_data(input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:694](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-694)

Источник: [mpdecimal.c:692](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L692) · [mpdecimal.h.in:745](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L745) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_4a879a9d551a11b3"></a>
## `mpd_set_flags`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `flags` | `uint8_t` | Флаги представления десятичного объекта, отличные от флагов арифметических состояний. † |

```c
void mpd_set_flags ( mpd_t * result , uint8_t flags )
```

Установите flag, сохраняющие атрибуты memory.

**Нативный результат:** `void`.

**Форма вызова [`mpd_set_flags`](../number.lm2#L10254):**

```lm2
number\decimal\mpdecimal\set_flags(input_result input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:732](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-732)

Источник: [mpdecimal.c:730](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L730) · [mpdecimal.h.in:750](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L750) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_06e17d7748be1163"></a>
## `mpd_set_i32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи переданного нативного целого в виде десятичного числа. Хранимое числовое значение заменяется результатом. |
| `a` | `int32_t` | [in] Нативное целое, которое записывается в десятичный объект. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_set_i32 ( mpd_t * result , int32_t a , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_set_i32`](../number.lm2#L7593):**

```lm2
number\decimal\mpdecimal\set_i32(input_result input_a input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpsignal.c:197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-197)

Источник: [mpdecimal.h.in:565](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L565) · [mpsignal.c:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L197) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_eb87744862b1323b"></a>
## `mpd_set_i64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи переданного нативного целого в виде десятичного числа. Хранимое числовое значение заменяется результатом. |
| `a` | `int64_t` | [in] Нативное целое, которое записывается в десятичный объект. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_set_i64 ( mpd_t * result , int64_t a , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_set_i64`](../number.lm2#L7650):**

```lm2
number\decimal\mpdecimal\set_i64(input_result input_a input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpsignal.c:206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-206)

Источник: [mpdecimal.h.in:569](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L569) · [mpsignal.c:206](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L206) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_9c9572159f27bf97"></a>
## `mpd_set_infinity`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

```c
void mpd_set_infinity ( mpd_t * result )
```

Установить бесконечность

**Нативный результат:** `void`.

**Форма вызова [`mpd_set_infinity`](../number.lm2#L11009):**

```lm2
number\decimal\mpdecimal\set_infinity(input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:642](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-642)

Источник: [mpdecimal.c:640](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L640) · [mpdecimal.h.in:738](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L738) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_fb680819e2214c44"></a>
## `mpd_set_negative`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

```c
void mpd_set_negative ( mpd_t * result )
```

Установить на отрицательный

**Нативный результат:** `void`.

**Форма вызова [`mpd_set_negative`](../number.lm2#L11015):**

```lm2
number\decimal\mpdecimal\set_negative(input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:666](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-666)

Источник: [mpdecimal.c:664](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L664) · [mpdecimal.h.in:741](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L741) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_62db07bba1f38cc0"></a>
## `mpd_set_positive`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

```c
void mpd_set_positive ( mpd_t * result )
```

Настройтесь на позитив

**Нативный результат:** `void`.

**Форма вызова [`mpd_set_positive`](../number.lm2#L11021):**

```lm2
number\decimal\mpdecimal\set_positive(input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:673](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-673)

Источник: [mpdecimal.c:671](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L671) · [mpdecimal.h.in:742](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L742) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_c2f97f04a02f75a1"></a>
## `mpd_set_qnan`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

```c
void mpd_set_qnan ( mpd_t * result )
```

Установить qNaN

**Нативный результат:** `void`.

**Форма вызова [`mpd_set_qnan`](../number.lm2#L11027):**

```lm2
number\decimal\mpdecimal\set_qnan(input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:650](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-650)

Источник: [mpdecimal.c:648](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L648) · [mpdecimal.h.in:739](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L739) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_845fb43957813535"></a>
## `mpd_set_shared_data`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

```c
void mpd_set_shared_data ( mpd_t * result )
```

Сделать данные общими

**Нативный результат:** `void`.

**Форма вызова [`mpd_set_shared_data`](../number.lm2#L11033):**

```lm2
number\decimal\mpdecimal\set_shared_data(input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:709](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-709)

Источник: [mpdecimal.c:707](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L707) · [mpdecimal.h.in:747](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L747) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_bcabcce5036cb73e"></a>
## `mpd_set_sign`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `sign` | `uint8_t` | Знаковый бит для десятичного значения. † |

```c
void mpd_set_sign ( mpd_t * result , uint8_t sign )
```

Установить знак

**Нативный результат:** `void`.

**Форма вызова [`mpd_set_sign`](../number.lm2#L10265):**

```lm2
number\decimal\mpdecimal\set_sign(input_result input_sign)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:624](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-624)

Источник: [mpdecimal.c:622](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L622) · [mpdecimal.h.in:735](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L735) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_6f0371a9040fc06d"></a>
## `mpd_set_snan`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

```c
void mpd_set_snan ( mpd_t * result )
```

Установить sNaN

**Нативный результат:** `void`.

**Форма вызова [`mpd_set_snan`](../number.lm2#L11039):**

```lm2
number\decimal\mpdecimal\set_snan(input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:658](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-658)

Источник: [mpdecimal.c:656](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L656) · [mpdecimal.h.in:740](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L740) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_a209d3fa84fe84a6"></a>
## `mpd_set_ssize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи переданного нативного целого в виде десятичного числа. Хранимое числовое значение заменяется результатом. |
| `a` | `mpd_ssize_t` | [in] Нативное целое, которое записывается в десятичный объект. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_set_ssize ( mpd_t * result , mpd_ssize_t a , mpd_context_t * ctx )
```

установить mpd из integer со знаком

**Нативный результат:** `void`.

**Форма вызова [`mpd_set_ssize`](../number.lm2#L7736):**

```lm2
number\decimal\mpdecimal\set_ssize(input_result input_a input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpsignal.c:189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-189)

Источник: [mpsignal.c:187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L187) · [mpdecimal.h.in:564](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L564) · [mpsignal.c:189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L189) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_fe43a77da9c31e6d"></a>
## `mpd_set_static`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

```c
void mpd_set_static ( mpd_t * result )
```

Статический

**Нативный результат:** `void`.

**Форма вызова [`mpd_set_static`](../number.lm2#L11045):**

```lm2
number\decimal\mpdecimal\set_static(input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:687](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-687)

Источник: [mpdecimal.c:685](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L685) · [mpdecimal.h.in:744](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L744) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_99cd67865d0c4ad2"></a>
## `mpd_set_static_data`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

```c
void mpd_set_static_data ( mpd_t * result )
```

Установить статические данные

**Нативный результат:** `void`.

**Форма вызова [`mpd_set_static_data`](../number.lm2#L11051):**

```lm2
number\decimal\mpdecimal\set_static_data(input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:701](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-701)

Источник: [mpdecimal.c:699](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L699) · [mpdecimal.h.in:746](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L746) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_eb39b3f1d3245c8c"></a>
## `mpd_set_string`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи десятичного значения, разобранного из s. Хранимое числовое значение заменяется результатом. |
| `s` | `const_char_ptr` | [in] Завершённый нулём текст десятичного числа: знак, коэффициент, необязательный показатель либо поддерживаемая запись специального значения. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_set_string ( mpd_t * result , const char * s , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_set_string`](../number.lm2#L7441):**

```lm2
number\decimal\mpdecimal\set_string(input_result input_s input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpsignal.c:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-118)

Источник: [mpdecimal.h.in:558](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L558) · [mpsignal.c:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L118) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Экспоненциальная запись](https://ru.wikipedia.org/wiki/%D0%AD%D0%BA%D1%81%D0%BF%D0%BE%D0%BD%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_fa9d843549a2d233"></a>
## `mpd_set_u32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи переданного нативного целого в виде десятичного числа. Хранимое числовое значение заменяется результатом. |
| `a` | `uint32_t` | [in] Нативное целое, которое записывается в десятичный объект. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_set_u32 ( mpd_t * result , uint32_t a , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_set_u32`](../number.lm2#L10147):**

```lm2
number\decimal\mpdecimal\set_u32(input_result input_a input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpsignal.c:224](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-224)

Источник: [mpdecimal.h.in:567](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L567) · [mpsignal.c:224](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L224) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_ed1508852758315e"></a>
## `mpd_set_u64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи переданного нативного целого в виде десятичного числа. Хранимое числовое значение заменяется результатом. |
| `a` | `uint64_t` | [in] Нативное целое, которое записывается в десятичный объект. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_set_u64 ( mpd_t * result , uint64_t a , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_set_u64`](../number.lm2#L10218):**

```lm2
number\decimal\mpdecimal\set_u64(input_result input_a input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpsignal.c:233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-233)

Источник: [mpdecimal.h.in:570](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L570) · [mpsignal.c:233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L233) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_c061783771108727"></a>
## `mpd_set_uint`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи переданного нативного целого в виде десятичного числа. Хранимое числовое значение заменяется результатом. |
| `a` | `mpd_uint_t` | [in] Нативное целое, которое записывается в десятичный объект. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_set_uint ( mpd_t * result , mpd_uint_t a , mpd_context_t * ctx )
```

установить mpd из unsigned integer

**Нативный результат:** `void`.

**Форма вызова [`mpd_set_uint`](../number.lm2#L7854):**

```lm2
number\decimal\mpdecimal\set_uint(input_result input_a input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpsignal.c:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-216)

Источник: [mpsignal.c:214](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L214) · [mpdecimal.h.in:566](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L566) · [mpsignal.c:216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L216) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_20c51e6173227caf"></a>
## `mpd_setdigits`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

```c
void mpd_setdigits ( mpd_t * result )
```

установить количество десятичных цифр в коэффициенте

Установите цифры. Предположение: result->len инициализирован и > 0.

**Нативный результат:** `void`.

**Форма вызова [`mpd_setdigits`](../number.lm2#L11057):**

```lm2
number\decimal\mpdecimal\setdigits(input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:616](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-616)

Источник: [mpdecimal.c:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L614) · [mpdecimal.h.in:733](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L733) · [mpdecimal.h.in:734](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L734) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_d984798d3580c9d6"></a>
## `mpd_seterror`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `flags` | `uint32_t` | Биты десятичных состояний для записи и, у сигнализирующего варианта, проверки по включённым trap. † |
| `status` | `@uint32_t` | Накопитель битовых флагов, в который побитовым OR добавляются состояния арифметики, преобразования или выделения памяти. † |

```c
void mpd_seterror ( mpd_t * result , uint32_t flags , uint32_t * status )
```

установлен в NaN с flag ошибок

Установить результат NaN со статусом ошибки

**Нативный результат:** `void`.

**Форма вызова [`mpd_seterror`](../number.lm2#L10171):**

```lm2
number\decimal\mpdecimal\seterror(input_result input_flags input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:1086](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1086)

Источник: [mpdecimal.c:1084](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1084) · [mpdecimal.h.in:393](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L393) · [mpdecimal.h.in:394](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L394) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_449b5b3db138e472"></a>
## `mpd_setminalloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `mpd_ssize_t` | Минимальный выделяемый размер коэффициента в словах mpd_uint_t. † |

```c
void mpd_setminalloc ( mpd_ssize_t n )
```

Установите гарантированное минимальное количество слов-коэффициентов. function можно использовать один раз при запуске программы. Установка MPD_MINALLOC значений, выходящих за пределы допустимого диапазона, является катастрофической ошибкой, поэтому в этом случае function завершается, а не полагается на то, что пользователь проверит return value.

**Нативный результат:** `void`.

**Форма вызова [`mpd_setminalloc`](../number.lm2#L10498):**

```lm2
number\decimal\mpdecimal\setminalloc(input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [context.c:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=ru#line-50)

Источник: [context.c:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/context.c#L45) · [mpdecimal.h.in:268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L268)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_73e9658e26b13252"></a>
## `mpd_setspecial`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `sign` | `uint8_t` | Знаковый бит для десятичного значения. † |
| `type` | `uint8_t` | Категория специального значения, например бесконечность или NaN. † |

```c
void mpd_setspecial ( mpd_t * result , uint8_t sign , uint8_t type )
```

установить специальное значение со знаком и type

Установить специальный номер из тройки

**Нативный результат:** `void`.

**Форма вызова [`mpd_setspecial`](../number.lm2#L10279):**

```lm2
number\decimal\mpdecimal\setspecial(input_result input_sign input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:1076](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1076)

Источник: [mpdecimal.c:1074](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1074) · [mpdecimal.h.in:395](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L395) · [mpdecimal.h.in:396](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L396) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_ff500135bebfbb6d"></a>
## `mpd_sh_alloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `struct_size` | `mpd_size_t` | Дополнительный размер начальной структуры в байтах, выделяемой вместе с массивом элементов. † |
| `nmemb` | `mpd_size_t` | Количество выделяемых элементов памяти. † |
| `size` | `mpd_size_t` | Размер каждого выделяемого элемента в байтах. † |

**Тип результата LMX:** `@`.

```c
void * mpd_sh_alloc ( mpd_size_t struct_size , mpd_size_t nmemb , mpd_size_t size )
```

struct hack malloc с проверкой переполнения

**Нативный результат:** `void *`.

**Форма вызова [`mpd_sh_alloc`](../number.lm2#L10446):**

```lm2
number\decimal\mpdecimal\sh_alloc(input_struct_size input_nmemb input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpalloc.c:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpalloc.c&lang=ru#line-131)

Источник: [mpalloc.c:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpalloc.c#L129) · [mpdecimal.h.in:783](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L783)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_ebbd3b7c86b18cb7"></a>
## `mpd_shift`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи коэффициента a, сдвинутого на b десятичных цифр. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Десятичное число, коэффициент которого сдвигается. |
| `b` | `@const_mpd_t` | [in] Знаковое число десятичных цифр сдвига, представленное как целое с нулевым показателем; положительное задаёт сдвиг влево, отрицательное — вправо. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_shift ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_shift`](../number.lm2#L9480):**

```lm2
number\decimal\mpdecimal\shift(input_result input_a input_b input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpsignal.c:441](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-441)

Источник: [mpdecimal.h.in:595](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L595) · [mpsignal.c:441](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L441) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_73d0eed52429178c"></a>
## `mpd_shiftl`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `a` | `@const_mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `n` | `mpd_ssize_t` | Число десятичных цифр коэффициента для сдвига влево или вправо. † |
| `ctx` | `@mpd_context_t` | Контекст десятичной арифметики: точность, границы показателя степени, режим округления, перехватываемые состояния и флаги состояния. |

```c
void mpd_shiftl ( mpd_t * result , const mpd_t * a , mpd_ssize_t n , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_shiftl`](../number.lm2#L8370):**

```lm2
number\decimal\mpdecimal\shiftl(input_result input_a input_n input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpsignal.c:414](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-414)

Источник: [mpdecimal.h.in:592](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L592) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_955eea628b7a2a13"></a>
## `mpd_shiftn`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `a` | `@const_mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `n` | `mpd_ssize_t` | Знаковое число десятичных позиций сдвига; знак выбирает сдвиг влево либо вправо. † |
| `ctx` | `@mpd_context_t` | Контекст десятичной арифметики: точность, границы показателя степени, режим округления, перехватываемые состояния и флаги состояния. |

```c
void mpd_shiftn ( mpd_t * result , const mpd_t * a , mpd_ssize_t n , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_shiftn`](../number.lm2#L8379):**

```lm2
number\decimal\mpdecimal\shiftn(input_result input_a input_n input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpsignal.c:433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-433)

Источник: [mpdecimal.h.in:594](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L594) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_8af0624450a22123"></a>
## `mpd_shiftr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `a` | `@const_mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `n` | `mpd_ssize_t` | Число десятичных цифр коэффициента для сдвига влево или вправо. † |
| `ctx` | `@mpd_context_t` | Контекст десятичной арифметики: точность, границы показателя степени, режим округления, перехватываемые состояния и флаги состояния. |

**Тип результата LMX:** `mpd_uint_t`.

```c
mpd_uint_t mpd_shiftr ( mpd_t * result , const mpd_t * a , mpd_ssize_t n , mpd_context_t * ctx )
```

**Нативный результат:** `mpd_uint_t`.

**Форма вызова [`mpd_shiftr`](../number.lm2#L8355):**

```lm2
number\decimal\mpdecimal\shiftr(input_result input_a input_n input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpsignal.c:422](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-422)

Источник: [mpdecimal.h.in:593](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L593) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_d34a5e3ddeed4266"></a>
## `mpd_sign`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `@const_mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t mpd_sign ( const mpd_t * dec )
```

0, если десятичное число положительное, 1, если десятичное число отрицательное.

**Нативный результат:** `uint8_t`.

**Форма вызова [`mpd_sign`](../number.lm2#L10897):**

```lm2
number\decimal\mpdecimal\sign(input_dec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:384](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-384)

Источник: [mpdecimal.c:382](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L382) · [mpdecimal.h.in:715](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L715) · [mpdecimal.h.in:716](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L716) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_6b30829bfd70e2c6"></a>
## `mpd_signcpy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `a` | `@const_mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

```c
void mpd_signcpy ( mpd_t * result , const mpd_t * a )
```

скопировать знак из другой десятичной дроби

Скопировать знак из другой десятичной дроби

**Нативный результат:** `void`.

**Форма вызова [`mpd_signcpy`](../number.lm2#L7922):**

```lm2
number\decimal\mpdecimal\signcpy(input_result input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:632](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-632)

Источник: [mpdecimal.c:630](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L630) · [mpdecimal.h.in:736](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L736) · [mpdecimal.h.in:737](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L737) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_ec944a3a3d0217e0"></a>
## `mpd_sizeinbase`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@const_mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `base` | `uint32_t` | Основание внешнего представления беззнаковыми цифрами. † |

**Тип результата LMX:** `size_t`.

```c
size_t mpd_sizeinbase ( const mpd_t * a , uint32_t base )
```

Пространство, необходимое для представления integer mpd_t в базе 'base'.

**Нативный результат:** `size_t`.

**Форма вызова [`mpd_sizeinbase`](../number.lm2#L7267):**

```lm2
number\decimal\mpdecimal\sizeinbase(input_a input_base)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:8225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-8225)

Источник: [mpdecimal.c:8223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L8223) · [mpdecimal.h.in:533](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L533) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_2f8fb6fa09f49f91"></a>
## `mpd_snprint_flags`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@char` | Буфер для текстового списка имён десятичных состояний. † |
| `nmemb` | `int` | Вместимость выходного буфера описания состояний в символах. † |
| `flags` | `uint32_t` | Битовая маска состояний, имена включённых битов которой выводятся. † |

**Тип результата LMX:** `int`.

```c
int mpd_snprint_flags ( char * dest , int nmemb , uint32_t flags )
```

условия печати в buffer, разделенные пробелами

**Нативный результат:** `int`.

**Форма вызова [`mpd_snprint_flags`](../number.lm2#L6915):**

```lm2
number\decimal\mpdecimal\snprint_flags(input_dest input_nmemb input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [io.c:1478](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=ru#line-1478)

Источник: [io.c:1476](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/io.c#L1476) · [mpdecimal.h.in:381](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L381)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_d37617e3865b5ae4"></a>
## `mpd_sqrt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи квадратного корня из a. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Десятичный аргумент для вычисления квадратного корня из a. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_sqrt ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_sqrt`](../number.lm2#L9751):**

```lm2
number\decimal\mpdecimal\sqrt(input_result input_a input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpsignal.c:953](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-953)

Источник: [mpdecimal.h.in:648](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L648) · [mpsignal.c:953](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L953) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: sqrt (связанная операция C)](https://devdocs.io/c/numeric/math/sqrt) · [Википедия: Корень (математика)](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D0%B5%D0%BD%D1%8C_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_99e68c4ab8f4d054"></a>
## `mpd_sset_i32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Статический десятичный объект с уже подготовленным буфером коэффициента минимум на два слова mpd_uint_t для записи переданного нативного целого в виде десятичного числа. Этот вариант непосредственно использует переданный буфер. |
| `a` | `int32_t` | [in] Нативное целое, которое записывается в десятичный объект. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_sset_i32 ( mpd_t * result , int32_t a , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_sset_i32`](../number.lm2#L7603):**

```lm2
number\decimal\mpdecimal\sset_i32(input_result input_a input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpsignal.c:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-143)

Источник: [mpdecimal.h.in:561](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L561) · [mpsignal.c:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L143) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_43d6f20a463f848f"></a>
## `mpd_sset_i64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Статический десятичный объект с уже подготовленным буфером коэффициента минимум на два слова mpd_uint_t для записи переданного нативного целого в виде десятичного числа. Этот вариант непосредственно использует переданный буфер. |
| `a` | `int64_t` | [in] Нативное целое, которое записывается в десятичный объект. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_sset_i64 ( mpd_t * result , int64_t a , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_sset_i64`](../number.lm2#L7660):**

```lm2
number\decimal\mpdecimal\sset_i64(input_result input_a input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpsignal.c:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-152)

Источник: [mpdecimal.h.in:669](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L669) · [mpsignal.c:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L152) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_3d124cfe6ed39ab2"></a>
## `mpd_sset_ssize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Статический десятичный объект с уже подготовленным буфером коэффициента минимум на два слова mpd_uint_t для записи переданного нативного целого в виде десятичного числа. Этот вариант непосредственно использует переданный буфер. |
| `a` | `mpd_ssize_t` | [in] Нативное целое, которое записывается в десятичный объект. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_sset_ssize ( mpd_t * result , mpd_ssize_t a , mpd_context_t * ctx )
```

установить статический mpd из integer со знаком

**Нативный результат:** `void`.

**Форма вызова [`mpd_sset_ssize`](../number.lm2#L7747):**

```lm2
number\decimal\mpdecimal\sset_ssize(input_result input_a input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpsignal.c:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-135)

Источник: [mpsignal.c:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L133) · [mpdecimal.h.in:560](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L560) · [mpsignal.c:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L135) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_db361987e08c9cc8"></a>
## `mpd_sset_u32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Статический десятичный объект с уже подготовленным буфером коэффициента минимум на два слова mpd_uint_t для записи переданного нативного целого в виде десятичного числа. Этот вариант непосредственно использует переданный буфер. |
| `a` | `uint32_t` | [in] Нативное целое, которое записывается в десятичный объект. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_sset_u32 ( mpd_t * result , uint32_t a , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_sset_u32`](../number.lm2#L10157):**

```lm2
number\decimal\mpdecimal\sset_u32(input_result input_a input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpsignal.c:170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-170)

Источник: [mpdecimal.h.in:563](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L563) · [mpsignal.c:170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L170) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_03cd21ef3f5b8a7f"></a>
## `mpd_sset_u64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Статический десятичный объект с уже подготовленным буфером коэффициента минимум на два слова mpd_uint_t для записи переданного нативного целого в виде десятичного числа. Этот вариант непосредственно использует переданный буфер. |
| `a` | `uint64_t` | [in] Нативное целое, которое записывается в десятичный объект. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_sset_u64 ( mpd_t * result , uint64_t a , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_sset_u64`](../number.lm2#L10228):**

```lm2
number\decimal\mpdecimal\sset_u64(input_result input_a input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpsignal.c:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-179)

Источник: [mpdecimal.h.in:670](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L670) · [mpsignal.c:179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L179) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_c380eb506f2570ac"></a>
## `mpd_sset_uint`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Статический десятичный объект с уже подготовленным буфером коэффициента минимум на два слова mpd_uint_t для записи переданного нативного целого в виде десятичного числа. Этот вариант непосредственно использует переданный буфер. |
| `a` | `mpd_uint_t` | [in] Нативное целое, которое записывается в десятичный объект. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_sset_uint ( mpd_t * result , mpd_uint_t a , mpd_context_t * ctx )
```

установить статический mpd из unsigned integer

**Нативный результат:** `void`.

**Форма вызова [`mpd_sset_uint`](../number.lm2#L7865):**

```lm2
number\decimal\mpdecimal\sset_uint(input_result input_a input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpsignal.c:162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-162)

Источник: [mpsignal.c:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L160) · [mpdecimal.h.in:562](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L562) · [mpsignal.c:162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L162) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_17e994e2adea7842"></a>
## `mpd_sub`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект, в который записывается a - b с округлением по ctx. Нужна память десятичного объекта, например полученного от mpd_qnew или mpd_new; прежнее числовое значение этого объекта не участвует в операции. |
| `a` | `@const_mpd_t` | [in] Десятичное уменьшаемое: число, из которого вычитается b. |
| `b` | `@const_mpd_t` | [in] Десятичное вычитаемое: число, которое вычитается из a. |
| `ctx` | `@mpd_context_t` | [in,out] Настройки точности, границ показателя, округления и clamp. Операция также добавляет флаги возникших состояний в ctx.status и вызывает обработчик для состояний, выбранных в ctx.traps. |

```c
void mpd_sub ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_sub`](../number.lm2#L9492):**

```lm2
number\decimal\mpdecimal\sub(input_result input_a input_b input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpsignal.c:503](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-503)

Источник: [mpdecimal.h.in:606](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L606) · [mpsignal.c:502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L502) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203) · [context.c:277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/context.c#L277) · [mpalloc.c:180](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpalloc.c#L180)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_6c7b4439dea41840"></a>
## `mpd_sub_i32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a - b. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Уменьшаемое: число, из которого вычитается b. |
| `b` | `int32_t` | [in] Вычитаемое: число, которое вычитается из a. Этот вариант принимает b как нативное целое и преобразует его в десятичное число для вычисления. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_sub_i32 ( mpd_t * result , const mpd_t * a , int32_t b , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_sub_i32`](../number.lm2#L8036):**

```lm2
number\decimal\mpdecimal\sub_i32(input_result input_a input_b input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpsignal.c:571](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-571)

Источник: [mpdecimal.h.in:608](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L608) · [mpsignal.c:571](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L571) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_cf648ea1e37d78bf"></a>
## `mpd_sub_i64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a - b. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Уменьшаемое: число, из которого вычитается b. |
| `b` | `int64_t` | [in] Вычитаемое: число, которое вычитается из a. Этот вариант принимает b как нативное целое и преобразует его в десятичное число для вычисления. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_sub_i64 ( mpd_t * result , const mpd_t * a , int64_t b , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_sub_i64`](../number.lm2#L8151):**

```lm2
number\decimal\mpdecimal\sub_i64(input_result input_a input_b input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpsignal.c:580](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-580)

Источник: [mpdecimal.h.in:653](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L653) · [mpsignal.c:580](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L580) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_48eeae7501a0b7f7"></a>
## `mpd_sub_ssize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a - b. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Уменьшаемое: число, из которого вычитается b. |
| `b` | `mpd_ssize_t` | [in] Вычитаемое: число, которое вычитается из a. Этот вариант принимает b как нативное целое и преобразует его в десятичное число для вычисления. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_sub_ssize ( mpd_t * result , const mpd_t * a , mpd_ssize_t b , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_sub_ssize`](../number.lm2#L8322):**

```lm2
number\decimal\mpdecimal\sub_ssize(input_result input_a input_b input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpsignal.c:563](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-563)

Источник: [mpdecimal.h.in:607](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L607) · [mpsignal.c:563](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L563) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_f208c54809865e57"></a>
## `mpd_sub_u32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a - b. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Уменьшаемое: число, из которого вычитается b. |
| `b` | `uint32_t` | [in] Вычитаемое: число, которое вычитается из a. Этот вариант принимает b как нативное целое и преобразует его в десятичное число для вычисления. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_sub_u32 ( mpd_t * result , const mpd_t * a , uint32_t b , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_sub_u32`](../number.lm2#L9911):**

```lm2
number\decimal\mpdecimal\sub_u32(input_result input_a input_b input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpsignal.c:597](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-597)

Источник: [mpdecimal.h.in:610](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L610) · [mpsignal.c:597](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L597) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_11a7b35a18b2263b"></a>
## `mpd_sub_u64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a - b. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Уменьшаемое: число, из которого вычитается b. |
| `b` | `uint64_t` | [in] Вычитаемое: число, которое вычитается из a. Этот вариант принимает b как нативное целое и преобразует его в десятичное число для вычисления. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_sub_u64 ( mpd_t * result , const mpd_t * a , uint64_t b , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_sub_u64`](../number.lm2#L10026):**

```lm2
number\decimal\mpdecimal\sub_u64(input_result input_a input_b input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpsignal.c:606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-606)

Источник: [mpdecimal.h.in:654](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L654) · [mpsignal.c:606](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L606) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_7aedc756f877e822"></a>
## `mpd_sub_uint`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a - b. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Уменьшаемое: число, из которого вычитается b. |
| `b` | `mpd_uint_t` | [in] Вычитаемое: число, которое вычитается из a. Этот вариант принимает b как нативное целое и преобразует его в десятичное число для вычисления. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_sub_uint ( mpd_t * result , const mpd_t * a , mpd_uint_t b , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_sub_uint`](../number.lm2#L8530):**

```lm2
number\decimal\mpdecimal\sub_uint(input_result input_a input_b input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpsignal.c:589](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-589)

Источник: [mpdecimal.h.in:609](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L609) · [mpsignal.c:589](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L589) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_be3b64fd80f351ac"></a>
## `mpd_to_eng`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `@const_mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `fmt` | `int` | Ненулевое значение выбирает прописные буквы в записи числа, нуль — строчные. † |

**Тип результата LMX:** `@char`.

```c
char * mpd_to_eng ( const mpd_t * dec , int fmt )
```

**Нативный результат:** `char *`.

**Форма вызова [`mpd_to_eng`](../number.lm2#L6993):**

```lm2
number\decimal\mpdecimal\to_eng(input_dec input_fmt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [io.c:660](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=ru#line-660)

Источник: [mpdecimal.h.in:369](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L369) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Экспоненциальная запись](https://ru.wikipedia.org/wiki/%D0%AD%D0%BA%D1%81%D0%BF%D0%BE%D0%BD%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_27bc65fbb08e2ac4"></a>
## `mpd_to_eng_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `res` | `@@char` | Место для указателя на сформированную числовую строку. † |
| `dec` | `@const_mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `fmt` | `int` | Ненулевое значение выбирает прописные буквы в записи числа, нуль — строчные. † |

**Тип результата LMX:** `mpd_ssize_t`.

```c
mpd_ssize_t mpd_to_eng_size ( char * * res , const mpd_t * dec , int fmt )
```

**Нативный результат:** `mpd_ssize_t`.

**Форма вызова [`mpd_to_eng_size`](../number.lm2#L10305):**

```lm2
number\decimal\mpdecimal\to_eng_size(input_res input_dec input_fmt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [io.c:680](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=ru#line-680)

Источник: [mpdecimal.h.in:371](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L371) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Экспоненциальная запись](https://ru.wikipedia.org/wiki/%D0%AD%D0%BA%D1%81%D0%BF%D0%BE%D0%BD%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_c66a0b2cee26d33b"></a>
## `mpd_to_sci`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `@const_mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `fmt` | `int` | Ненулевое значение выбирает прописные буквы в записи числа, нуль — строчные. † |

**Тип результата LMX:** `@char`.

```c
char * mpd_to_sci ( const mpd_t * dec , int fmt )
```

вывод в string

**Нативный результат:** `char *`.

**Форма вызова [`mpd_to_sci`](../number.lm2#L7000):**

```lm2
number\decimal\mpdecimal\to_sci(input_dec input_fmt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [io.c:649](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=ru#line-649)

Источник: [mpdecimal.h.in:367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L367) · [mpdecimal.h.in:368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L368) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_bb338f5ca9b58195"></a>
## `mpd_to_sci_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `res` | `@@char` | Место для указателя на сформированную числовую строку. † |
| `dec` | `@const_mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `fmt` | `int` | Ненулевое значение выбирает прописные буквы в записи числа, нуль — строчные. † |

**Тип результата LMX:** `mpd_ssize_t`.

```c
mpd_ssize_t mpd_to_sci_size ( char * * res , const mpd_t * dec , int fmt )
```

**Нативный результат:** `mpd_ssize_t`.

**Форма вызова [`mpd_to_sci_size`](../number.lm2#L10312):**

```lm2
number\decimal\mpdecimal\to_sci_size(input_res input_dec input_fmt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [io.c:671](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=ru#line-671)

Источник: [mpdecimal.h.in:370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L370) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_d473c0bb2cc674ce"></a>
## `mpd_trail_zeros`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `@const_mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

**Тип результата LMX:** `mpd_ssize_t`.

```c
mpd_ssize_t mpd_trail_zeros ( const mpd_t * dec )
```

Возвращает количество конечных нулей. Никакие ошибки невозможны.

**Нативный результат:** `mpd_ssize_t`.

**Форма вызова [`mpd_trail_zeros`](../number.lm2#L10877):**

```lm2
number\decimal\mpdecimal\trail_zeros(input_dec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:927](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-927)

Источник: [mpdecimal.c:925](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L925) · [mpdecimal.h.in:726](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L726) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_3dd4a717653dfa48"></a>
## `mpd_trunc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи целой части a, усечённой к нулю. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Десятичный аргумент для вычисления целой части a, усечённой к нулю. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_trunc ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_trunc`](../number.lm2#L9760):**

```lm2
number\decimal\mpdecimal\trunc(input_result input_a input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpsignal.c:929](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-929)

Источник: [mpdecimal.h.in:645](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L645) · [mpsignal.c:929](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L929) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: trunc (связанная операция C)](https://devdocs.io/c/numeric/math/trunc) · [Википедия: Округление](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D1%80%D1%83%D0%B3%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_d88161a96035c632"></a>
## `mpd_uint_zero`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@mpd_uint_t` | Массив слов коэффициента для заполнения нулями. † |
| `len` | `mpd_size_t` | Число обнуляемых слов коэффициента. † |

```c
void mpd_uint_zero ( mpd_uint_t * dest , mpd_size_t len )
```

Заполните пункт назначения нулями

**Нативный результат:** `void`.

**Форма вызова [`mpd_uint_zero`](../number.lm2#L10291):**

```lm2
number\decimal\mpdecimal\uint_zero(input_dest input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:452](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-452)

Источник: [mpdecimal.c:450](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L450) · [mpdecimal.h.in:790](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L790)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_3f01da1f9709f10c"></a>
## `mpd_validate_lconv`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `spec` | `@mpd_spec_t` | Настройки форматирования десятичного числа: ширина поля, точность, форма записи, выравнивание, знак и разделители разрядов. |

**Тип результата LMX:** `int`.

```c
int mpd_validate_lconv ( mpd_spec_t * spec )
```

**Нативный результат:** `int`.

**Форма вызова [`mpd_validate_lconv`](../number.lm2#L10958):**

```lm2
number\decimal\mpdecimal\validate_lconv(input_spec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [io.c:767](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=ru#line-767)

Источник: [mpdecimal.h.in:372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L372) · [mpdecimal.h.in:354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L354)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_e8ef50354fd09630"></a>
## `mpd_version`

### Аргументы

Без аргументов.

**Тип результата LMX:** `const_char_ptr`.

```c
const char * mpd_version ( void )
```

**Нативный результат:** `const char *`.

**Форма вызова [`mpd_version`](../number.lm2#L10580):**

```lm2
number\decimal\mpdecimal\version()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [mpdecimal.c:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-129)

Источник: [mpdecimal.h.in:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L76)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_d105d3542d797f06"></a>
## `mpd_word_digits`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `word` | `mpd_uint_t` | Внутреннее слово коэффициента для проверки чётности, крайней десятичной цифры либо числа цифр. † |

**Тип результата LMX:** `int`.

```c
int mpd_word_digits ( mpd_uint_t word )
```

Цифры в слове, в первую очередь, полезны для самого значимого слова.

**Нативный результат:** `int`.

**Форма вызова [`mpd_word_digits`](../number.lm2#L10571):**

```lm2
number\decimal\mpdecimal\word_digits(input_word)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [mpdecimal.c:142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-142) · [mpdecimal.c:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-179)

Источник: [mpdecimal.c:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L140) · [mpdecimal.h.in:682](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L682)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_89c6527768ba62f2"></a>
## `mpd_xor`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи поцифрового логического XOR над a и b. Хранимое числовое значение заменяется результатом. |
| `a` | `@const_mpd_t` | [in] Первый логический десятичный операнд: неотрицательный, с нулевым показателем и цифрами коэффициента 0 или 1. |
| `b` | `@const_mpd_t` | [in] Второй логический десятичный операнд: неотрицательный, с нулевым показателем и цифрами коэффициента 0 или 1. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_xor ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_xor`](../number.lm2#L9504):**

```lm2
number\decimal\mpdecimal\xor(input_result input_a input_b input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpsignal.c:449](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-449)

Источник: [mpdecimal.h.in:596](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L596) · [mpsignal.c:449](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L449) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_535f4954735a01ca"></a>
## `mpd_zerocoeff`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

```c
void mpd_zerocoeff ( mpd_t * result )
```

установить коэффициент равным нулю или всем девяткам

Установить коэффициент равным нулю

**Нативный результат:** `void`.

**Форма вызова [`mpd_zerocoeff`](../number.lm2#L11063):**

```lm2
number\decimal\mpdecimal\zerocoeff(input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpdecimal.c:776](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-776)

Источник: [mpdecimal.c:774](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L774) · [mpdecimal.h.in:397](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L397) · [mpdecimal.h.in:398](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L398) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)
