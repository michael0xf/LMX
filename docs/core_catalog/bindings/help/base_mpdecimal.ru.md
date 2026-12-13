# base:mpdecimal — справка по методам

Закреплённая версия исходников: `4.0.1`. Лицензия: BSD-2-Clause.

<a id="example"></a>
## Пример на LMX · `mpd_radix`

Сколько единиц даёт цифра 1 на две позиции левее разряда единиц? Узнаем основание системы счисления библиотеки mpdecimal.

```lm2
HundredsPlace:
    return: long
    run:
        long: base := number\decimal\mpdecimal\radix()
        return: base * base
```

Основание равно 10. Каждый шаг влево умножает вес разряда на 10, поэтому два шага дают 100.

[`mpd_radix`](#method-capi_f065b1982630f0cd)

## Практические примеры

- [Округление денежной суммы до сотых](#scenario-more_science_round_money_to_cents)

## Примеры вызовов

[`mpd_digits_to_size`](#worked-capi_d2ebf9001f6855f8) · [`mpd_exp_digits`](#worked-capi_fae44d789ee3a2fa) · [`mpd_qnew_size`](#worked-capi_745e861197f94930) · [`mpd_qshiftr_inplace`](#worked-capi_749f22bbac3b28ab)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_54c0703bc5f4dc8d"></a>
## `mpd_abs`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи модуля a. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Десятичный аргумент для вычисления модуля a. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_abs ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_abs`](../number.lm2#L9740):**

```lm2
number\decimal\mpdecimal\abs(input_result input_a input_ctx)
```

**Реализация C:** [mpsignal.c:457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-457)

Источник: [mpdecimal.h.in:597](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-597) · [Адаптер LMX: number.lm2:9730](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9730) · [mpsignal.c:457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-457) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:9730](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9730)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_d83777c31763d2b4"></a>
## `mpd_abs_uint`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mpd_t` | [in] Десятичное число, модуль которого преобразуется в возвращаемое нативное беззнаковое целое; знак игнорируется. Нецелые, специальные и выходящие за диапазон значения сообщают состояние недопустимой операции. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

**Тип результата LMX:** `mpd_uint_t`.

```c
mpd_uint_t mpd_abs_uint ( const mpd_t * a , mpd_context_t * ctx )
```

**Нативный результат:** `mpd_uint_t`.

**Форма вызова [`mpd_abs_uint`](../number.lm2#L7220):**

```lm2
number\decimal\mpdecimal\abs_uint(input_a input_ctx)
```

**Реализация C:** [mpsignal.c:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-289)

Источник: [mpdecimal.h.in:574](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-574) · [Адаптер LMX: number.lm2:7210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7210) · [mpsignal.c:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-289) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:7210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7210)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_d87a24f4dd762bd7"></a>
## `mpd_add`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект, в который записывается a + b с округлением по ctx. Нужна память десятичного объекта, например полученного от mpd_qnew или mpd_new; прежнее числовое значение этого объекта не участвует в операции. |
| `a` | `const: @mpd_t` | [in] Первое десятичное слагаемое. |
| `b` | `const: @mpd_t` | [in] Второе десятичное слагаемое. |
| `ctx` | `@mpd_context_t` | [in,out] Настройки точности, границ показателя, округления и clamp. Операция также добавляет флаги возникших состояний в ctx.status и вызывает обработчик для состояний, выбранных в ctx.traps. |

```c
void mpd_add ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_add`](../number.lm2#L9508):**

```lm2
number\decimal\mpdecimal\add(input_result input_a input_b input_ctx)
```

**Реализация C:** [mpsignal.c:495](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-495)

Источник: [mpdecimal.h.in:601](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-601) · [Адаптер LMX: number.lm2:9494](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9494) · [mpsignal.c:494](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-494) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [Адаптер LMX: number.lm2:9494](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9494) · [context.c:277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=ru#line-277) · [mpalloc.c:180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpalloc.c&lang=ru#line-180)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_68ad8e1a4e9c673c"></a>
## `mpd_add_i32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a + b. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Первое слагаемое. |
| `b` | `int32_t` | [in] Второе слагаемое. Этот вариант принимает b как нативное целое и преобразует его в десятичное число для вычисления. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_add_i32 ( mpd_t * result , const mpd_t * a , int32_t b , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_add_i32`](../number.lm2#L8124):**

```lm2
number\decimal\mpdecimal\add_i32(input_result input_a input_b input_ctx)
```

**Реализация C:** [mpsignal.c:519](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-519)

Источник: [mpdecimal.h.in:603](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-603) · [Адаптер LMX: number.lm2:8111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8111) · [mpsignal.c:519](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-519) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:8111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8111)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_ff35a1f3c059c417"></a>
## `mpd_add_i64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a + b. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Первое слагаемое. |
| `b` | `int64_t` | [in] Второе слагаемое. Этот вариант принимает b как нативное целое и преобразует его в десятичное число для вычисления. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_add_i64 ( mpd_t * result , const mpd_t * a , int64_t b , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_add_i64`](../number.lm2#L8239):**

```lm2
number\decimal\mpdecimal\add_i64(input_result input_a input_b input_ctx)
```

**Реализация C:** [mpsignal.c:528](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-528)

Источник: [mpdecimal.h.in:651](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-651) · [Адаптер LMX: number.lm2:8226](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8226) · [mpsignal.c:528](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-528) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:8226](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8226)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_5ab9787ad4aaa6f6"></a>
## `mpd_add_ssize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a + b. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Первое слагаемое. |
| `b` | `mpd_ssize_t` | [in] Второе слагаемое. Этот вариант принимает b как нативное целое и преобразует его в десятичное число для вычисления. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_add_ssize ( mpd_t * result , const mpd_t * a , mpd_ssize_t b , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_add_ssize`](../number.lm2#L8413):**

```lm2
number\decimal\mpdecimal\add_ssize(input_result input_a input_b input_ctx)
```

**Реализация C:** [mpsignal.c:511](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-511)

Источник: [mpdecimal.h.in:602](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-602) · [Адаптер LMX: number.lm2:8400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8400) · [mpsignal.c:511](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-511) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:8400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8400)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_934ac655faad512b"></a>
## `mpd_add_u32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a + b. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Первое слагаемое. |
| `b` | `uint32_t` | [in] Второе слагаемое. Этот вариант принимает b как нативное целое и преобразует его в десятичное число для вычисления. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_add_u32 ( mpd_t * result , const mpd_t * a , uint32_t b , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_add_u32`](../number.lm2#L10051):**

```lm2
number\decimal\mpdecimal\add_u32(input_result input_a input_b input_ctx)
```

**Реализация C:** [mpsignal.c:545](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-545)

Источник: [mpdecimal.h.in:605](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-605) · [Адаптер LMX: number.lm2:10038](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10038) · [mpsignal.c:545](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-545) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:10038](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10038)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_d6030886b3dd0a2d"></a>
## `mpd_add_u64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a + b. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Первое слагаемое. |
| `b` | `uint64_t` | [in] Второе слагаемое. Этот вариант принимает b как нативное целое и преобразует его в десятичное число для вычисления. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_add_u64 ( mpd_t * result , const mpd_t * a , uint64_t b , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_add_u64`](../number.lm2#L10166):**

```lm2
number\decimal\mpdecimal\add_u64(input_result input_a input_b input_ctx)
```

**Реализация C:** [mpsignal.c:554](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-554)

Источник: [mpdecimal.h.in:652](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-652) · [Адаптер LMX: number.lm2:10153](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10153) · [mpsignal.c:554](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-554) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:10153](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10153)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_47dc88f2ac17b13d"></a>
## `mpd_add_uint`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a + b. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Первое слагаемое. |
| `b` | `mpd_uint_t` | [in] Второе слагаемое. Этот вариант принимает b как нативное целое и преобразует его в десятичное число для вычисления. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_add_uint ( mpd_t * result , const mpd_t * a , mpd_uint_t b , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_add_uint`](../number.lm2#L8633):**

```lm2
number\decimal\mpdecimal\add_uint(input_result input_a input_b input_ctx)
```

**Реализация C:** [mpsignal.c:537](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-537)

Источник: [mpdecimal.h.in:604](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-604) · [Адаптер LMX: number.lm2:8620](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8620) · [mpsignal.c:537](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-537) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:8620](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8620)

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

**Форма вызова [`mpd_addstatus_raise`](../number.lm2#L7486):**

```lm2
number\decimal\mpdecimal\addstatus_raise(input_ctx input_flags)
```

**Реализация C:** [context.c:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=ru#line-278)

Источник: [mpdecimal.h.in:293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-293) · [Адаптер LMX: number.lm2:7478](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7478) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [Адаптер LMX: number.lm2:7478](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7478)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_5115331037ec5e03"></a>
## `mpd_adjexp`

Скорректированный показатель

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `const: @mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

**Тип результата LMX:** `mpd_ssize_t`.

```c
mpd_ssize_t mpd_adjexp ( const mpd_t * dec )
```

**Нативный результат:** `mpd_ssize_t`.

**Форма вызова [`mpd_adjexp`](../number.lm2#L11104):**

```lm2
number\decimal\mpdecimal\adjexp(input_dec)
```

**Реализация C:** [mpdecimal.c:201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-201)

Источник: [mpdecimal.c:199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-199) · [mpdecimal.h.in:678](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-678) · [Адаптер LMX: number.lm2:11097](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-11097) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:11097](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-11097)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Показательная функция](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%BA%D0%B0%D0%B7%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_5b44749eaae8e04f"></a>
## `mpd_alloc`

malloc с проверкой переполнения

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `nmemb` | `mpd_size_t` | Количество выделяемых элементов памяти. † |
| `size` | `mpd_size_t` | Размер каждого выделяемого элемента в байтах. † |

**Тип результата LMX:** `@`.

```c
void * mpd_alloc ( mpd_size_t nmemb , mpd_size_t size )
```

**Нативный результат:** `void *`.

**Форма вызова [`mpd_alloc`](../number.lm2#L10622):**

```lm2
number\decimal\mpdecimal\alloc(input_nmemb input_size)
```

**Реализация C:** [mpalloc.c:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpalloc.c&lang=ru#line-81)

Источник: [mpalloc.c:79](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpalloc.c&lang=ru#line-79) · [mpdecimal.h.in:780](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-780) · [Адаптер LMX: number.lm2:10614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10614)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_76fc50d7bdb2d43c"></a>
## `mpd_and`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи поцифрового логического AND над a и b. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Первый логический десятичный операнд: неотрицательный, с нулевым показателем и цифрами коэффициента 0 или 1. |
| `b` | `const: @mpd_t` | [in] Второй логический десятичный операнд: неотрицательный, с нулевым показателем и цифрами коэффициента 0 или 1. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_and ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_and`](../number.lm2#L9520):**

```lm2
number\decimal\mpdecimal\and(input_result input_a input_b input_ctx)
```

**Реализация C:** [mpsignal.c:324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-324)

Источник: [mpdecimal.h.in:581](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-581) · [Адаптер LMX: number.lm2:9494](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9494) · [mpsignal.c:324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-324) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:9494](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9494)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_2be2cd5f09d47060"></a>
## `mpd_arith_sign`

1, если десятичное число положительное, -1, если десятичное число отрицательное.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `const: @mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

**Тип результата LMX:** `int`.

```c
int mpd_arith_sign ( const mpd_t * dec )
```

**Нативный результат:** `int`.

**Форма вызова [`mpd_arith_sign`](../number.lm2#L10939):**

```lm2
number\decimal\mpdecimal\arith_sign(input_dec)
```

**Реализация C:** [mpdecimal.c:391](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-391)

Источник: [mpdecimal.c:389](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-389) · [mpdecimal.h.in:717](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-717) · [Адаптер LMX: number.lm2:10932](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10932) · [mpdecimal.h.in:718](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-718) · [Адаптер LMX: number.lm2:10932](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10932) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:10932](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10932)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_a40066e5124980e8"></a>
## `mpd_as_uint128_triple`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

**Тип результата LMX:** `mpd_uint128_triple_t`.

```c
mpd_uint128_triple_t mpd_as_uint128_triple ( const mpd_t * a )
```

**Нативный результат:** `mpd_uint128_triple_t`.

**Форма вызова [`mpd_as_uint128_triple`](../number.lm2#L10885):**

```lm2
number\decimal\mpdecimal\as_uint128_triple(input_a)
```

**Реализация C:** [mpdecimal.c:9140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-9140)

Источник: [mpdecimal.h.in:346](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-346) · [Адаптер LMX: number.lm2:10879](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10879) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:10879](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10879)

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

**Форма вызова [`mpd_basiccontext`](../number.lm2#L11172):**

```lm2
number\decimal\mpdecimal\basiccontext(input_ctx)
```

**Реализация C:** [context.c:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=ru#line-114)

Источник: [mpdecimal.h.in:273](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-273) · [Адаптер LMX: number.lm2:11167](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-11167) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [Адаптер LMX: number.lm2:11167](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-11167)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_c6b7d5595383d43f"></a>
## `mpd_calloc`

calloc с проверкой переполнения

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `nmemb` | `mpd_size_t` | Количество выделяемых элементов памяти. † |
| `size` | `mpd_size_t` | Размер каждого выделяемого элемента в байтах. † |

**Тип результата LMX:** `@`.

```c
void * mpd_calloc ( mpd_size_t nmemb , mpd_size_t size )
```

**Нативный результат:** `void *`.

**Форма вызова [`mpd_calloc`](../number.lm2#L10629):**

```lm2
number\decimal\mpdecimal\calloc(input_nmemb input_size)
```

**Реализация C:** [mpalloc.c:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpalloc.c&lang=ru#line-95)

Источник: [mpalloc.c:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpalloc.c&lang=ru#line-93) · [mpdecimal.h.in:781](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-781) · [Адаптер LMX: number.lm2:10614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10614)

**По теме:** [DevDocs: calloc (связанная операция C)](https://devdocs.io/c/memory/calloc) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_bedc06eac1fdc8ca"></a>
## `mpd_callocfunc_em`

эмулировать calloc, если он недоступен

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `nmemb` | `size_t` | Количество выделяемых элементов памяти. † |
| `size` | `size_t` | Размер каждого выделяемого элемента в байтах. † |

**Тип результата LMX:** `@`.

```c
void * mpd_callocfunc_em ( size_t nmemb , size_t size )
```

**Нативный результат:** `void *`.

**Форма вызова [`mpd_callocfunc_em`](../number.lm2#L11329):**

```lm2
number\decimal\mpdecimal\callocfunc_em(input_nmemb input_size)
```

**Реализация C:** [mpalloc.c:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpalloc.c&lang=ru#line-56)

Источник: [mpalloc.c:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpalloc.c&lang=ru#line-54) · [mpdecimal.h.in:778](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-778) · [Адаптер LMX: number.lm2:11321](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-11321)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_0f5a5ffbe62022d2"></a>
## `mpd_canonical`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `a` | `const: @mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `ctx` | `@mpd_context_t` | Контекст десятичной арифметики: точность, границы показателя степени, режим округления, перехватываемые состояния и флаги состояния. |

```c
void mpd_canonical ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_canonical`](../number.lm2#L9750):**

```lm2
number\decimal\mpdecimal\canonical(input_result input_a input_ctx)
```

**Реализация C:** [mpsignal.c:341](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-341)

Источник: [mpdecimal.h.in:583](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-583) · [Адаптер LMX: number.lm2:9730](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9730) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:9730](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9730) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [Адаптер LMX: number.lm2:9730](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9730)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_1f59d9a8652c9d20"></a>
## `mpd_ceil`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи наименьшего целого значения, не меньшего a. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Десятичный аргумент для вычисления наименьшего целого значения, не меньшего a. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_ceil ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_ceil`](../number.lm2#L9759):**

```lm2
number\decimal\mpdecimal\ceil(input_result input_a input_ctx)
```

**Реализация C:** [mpsignal.c:945](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-945)

Источник: [mpdecimal.h.in:647](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-647) · [Адаптер LMX: number.lm2:9730](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9730) · [mpsignal.c:945](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-945) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:9730](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9730)

**По теме:** [DevDocs: ceil (связанная операция C)](https://devdocs.io/c/numeric/math/ceil) · [Википедия: Округление](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D1%80%D1%83%D0%B3%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_fc7cb7e461644a1c"></a>
## `mpd_check_nan`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `a` | `const: @mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `ctx` | `@mpd_context_t` | Контекст десятичной арифметики: точность, границы показателя степени, режим округления, перехватываемые состояния и флаги состояния. |

**Тип результата LMX:** `int`.

```c
int mpd_check_nan ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Нативный результат:** `int`.

**Форма вызова [`mpd_check_nan`](../number.lm2#L9726):**

```lm2
number\decimal\mpdecimal\check_nan(input_result input_a input_ctx)
```

**Реализация C:** [mpsignal.c:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-96)

Источник: [mpdecimal.h.in:556](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-556) · [Адаптер LMX: number.lm2:9714](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9714) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:9714](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9714) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [Адаптер LMX: number.lm2:9714](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9714)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_238596d59f321874"></a>
## `mpd_check_nans`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `a` | `const: @mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `b` | `const: @mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `ctx` | `@mpd_context_t` | Контекст десятичной арифметики: точность, границы показателя степени, режим округления, перехватываемые состояния и флаги состояния. |

**Тип результата LMX:** `int`.

```c
int mpd_check_nans ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Нативный результат:** `int`.

**Форма вызова [`mpd_check_nans`](../number.lm2#L9466):**

```lm2
number\decimal\mpdecimal\check_nans(input_result input_a input_b input_ctx)
```

**Реализация C:** [mpsignal.c:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-107)

Источник: [mpdecimal.h.in:557](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-557) · [Адаптер LMX: number.lm2:9451](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9451) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:9451](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9451) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [Адаптер LMX: number.lm2:9451](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9451)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_210e99190114787b"></a>
## `mpd_class`

class операнда. Возвращает pointer на имя константы.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `ctx` | `const: @mpd_context_t` | Контекст десятичной арифметики: точность, границы показателя степени, режим округления, перехватываемые состояния и флаги состояния. |

**Тип результата LMX:** `const: @char`.

```c
const char * mpd_class ( const mpd_t * a , const mpd_context_t * ctx )
```

**Нативный результат:** `const char *`.

**Форма вызова [`mpd_class`](../number.lm2#L7085):**

```lm2
number\decimal\mpdecimal\class(input_a input_ctx)
```

**Реализация C:** [mpdecimal.c:2770](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2770)

Источник: [mpdecimal.c:2768](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2768) · [mpdecimal.h.in:436](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-436) · [Адаптер LMX: number.lm2:7075](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7075) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:7075](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7075) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [Адаптер LMX: number.lm2:7075](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7075)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_3ab4989bee4c367e"></a>
## `mpd_clear_flags`

Очистить flag, сохранив атрибуты memory.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

```c
void mpd_clear_flags ( mpd_t * result )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_clear_flags`](../number.lm2#L11216):**

```lm2
number\decimal\mpdecimal\clear_flags(input_result)
```

**Реализация C:** [mpdecimal.c:725](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-725)

Источник: [mpdecimal.c:723](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-723) · [mpdecimal.h.in:749](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-749) · [Адаптер LMX: number.lm2:11210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-11210) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:11210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-11210)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_f8f815a30849e2a4"></a>
## `mpd_cmp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `b` | `const: @mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `ctx` | `@mpd_context_t` | Контекст десятичной арифметики: точность, границы показателя степени, режим округления, перехватываемые состояния и флаги состояния. |

**Тип результата LMX:** `int`.

```c
int mpd_cmp ( const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Нативный результат:** `int`.

**Форма вызова [`mpd_cmp`](../number.lm2#L7147):**

```lm2
number\decimal\mpdecimal\cmp(input_a input_b input_ctx)
```

**Реализация C:** [mpsignal.c:465](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-465)

Источник: [mpdecimal.h.in:598](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-598) · [Адаптер LMX: number.lm2:7135](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7135) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:7135](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7135) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [Адаптер LMX: number.lm2:7135](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7135)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_8889ab3be814e46d"></a>
## `mpd_cmp_total`

Сравните операнды, используя общий порядок.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `b` | `const: @mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

**Тип результата LMX:** `int`.

```c
int mpd_cmp_total ( const mpd_t * a , const mpd_t * b )
```

**Нативный результат:** `int`.

**Форма вызова [`mpd_cmp_total`](../number.lm2#L10911):**

```lm2
number\decimal\mpdecimal\cmp_total(input_a input_b)
```

**Реализация C:** [mpdecimal.c:2381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2381)

Источник: [mpdecimal.c:2379](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2379) · [mpdecimal.h.in:463](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-463) · [Адаптер LMX: number.lm2:10901](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10901) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:10901](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10901)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_cf962dd08bc51b90"></a>
## `mpd_cmp_total_mag`

Сравните величину операндов, используя общий порядок.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `b` | `const: @mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

**Тип результата LMX:** `int`.

```c
int mpd_cmp_total_mag ( const mpd_t * a , const mpd_t * b )
```

**Нативный результат:** `int`.

**Форма вызова [`mpd_cmp_total_mag`](../number.lm2#L10920):**

```lm2
number\decimal\mpdecimal\cmp_total_mag(input_a input_b)
```

**Реализация C:** [mpdecimal.c:2444](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2444)

Источник: [mpdecimal.c:2442](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2442) · [mpdecimal.h.in:464](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-464) · [Адаптер LMX: number.lm2:10901](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10901) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:10901](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10901)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_513390e4d0eabf7c"></a>
## `mpd_compare`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `a` | `const: @mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `b` | `const: @mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `ctx` | `@mpd_context_t` | Контекст десятичной арифметики: точность, границы показателя степени, режим округления, перехватываемые состояния и флаги состояния. |

**Тип результата LMX:** `int`.

```c
int mpd_compare ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Нативный результат:** `int`.

**Форма вызова [`mpd_compare`](../number.lm2#L9478):**

```lm2
number\decimal\mpdecimal\compare(input_result input_a input_b input_ctx)
```

**Реализация C:** [mpsignal.c:475](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-475)

Источник: [mpdecimal.h.in:599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-599) · [Адаптер LMX: number.lm2:9451](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9451) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:9451](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9451) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [Адаптер LMX: number.lm2:9451](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9451)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_940d8725ef7370e8"></a>
## `mpd_compare_signal`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `a` | `const: @mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `b` | `const: @mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `ctx` | `@mpd_context_t` | Контекст десятичной арифметики: точность, границы показателя степени, режим округления, перехватываемые состояния и флаги состояния. |

**Тип результата LMX:** `int`.

```c
int mpd_compare_signal ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Нативный результат:** `int`.

**Форма вызова [`mpd_compare_signal`](../number.lm2#L9490):**

```lm2
number\decimal\mpdecimal\compare_signal(input_result input_a input_b input_ctx)
```

**Реализация C:** [mpsignal.c:485](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-485)

Источник: [mpdecimal.h.in:600](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-600) · [Адаптер LMX: number.lm2:9451](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9451) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:9451](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9451) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [Адаптер LMX: number.lm2:9451](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9451)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_14e96d582e165003"></a>
## `mpd_compare_total`

Сравните a и b в общем порядке, преобразуйте обычный integer результат в десятичный и сохраните его в 'result'. Для удобства возвращается integer результат сравнения.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `a` | `const: @mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `b` | `const: @mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

**Тип результата LMX:** `int`.

```c
int mpd_compare_total ( mpd_t * result , const mpd_t * a , const mpd_t * b )
```

**Нативный результат:** `int`.

**Форма вызова [`mpd_compare_total`](../number.lm2#L8924):**

```lm2
number\decimal\mpdecimal\compare_total(input_result input_a input_b)
```

**Реализация C:** [mpdecimal.c:2433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2433)

Источник: [mpdecimal.c:2427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2427) · [mpdecimal.h.in:465](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-465) · [Адаптер LMX: number.lm2:8910](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8910) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:8910](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8910)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_e6a9e9adeb873489"></a>
## `mpd_compare_total_mag`

Сравните величину a и b в общем порядке, преобразуйте обычный integer результат в десятичный и сохраните его в 'result'. Для удобства возвращается integer результат сравнения.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `a` | `const: @mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `b` | `const: @mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

**Тип результата LMX:** `int`.

```c
int mpd_compare_total_mag ( mpd_t * result , const mpd_t * a , const mpd_t * b )
```

**Нативный результат:** `int`.

**Форма вызова [`mpd_compare_total_mag`](../number.lm2#L8936):**

```lm2
number\decimal\mpdecimal\compare_total_mag(input_result input_a input_b)
```

**Реализация C:** [mpdecimal.c:2463](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2463)

Источник: [mpdecimal.c:2457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2457) · [mpdecimal.h.in:466](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-466) · [Адаптер LMX: number.lm2:8910](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8910) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:8910](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8910)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_b98bc7f7cfa2925c"></a>
## `mpd_copy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Исходное десятичное число для копирования. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_copy ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_copy`](../number.lm2#L9768):**

```lm2
number\decimal\mpdecimal\copy(input_result input_a input_ctx)
```

**Реализация C:** [mpsignal.c:332](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-332)

Источник: [mpdecimal.h.in:582](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-582) · [Адаптер LMX: number.lm2:9730](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9730) · [mpsignal.c:332](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-332) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:9730](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9730)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_c9321b91f625da4d"></a>
## `mpd_copy_abs`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи модуля a. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Исходное десятичное число для копирования. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_copy_abs ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_copy_abs`](../number.lm2#L9777):**

```lm2
number\decimal\mpdecimal\copy_abs(input_result input_a input_ctx)
```

**Реализация C:** [mpsignal.c:347](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-347)

Источник: [mpdecimal.h.in:584](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-584) · [Адаптер LMX: number.lm2:9730](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9730) · [mpsignal.c:347](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-347) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:9730](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9730)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_3e9e565af4d31c34"></a>
## `mpd_copy_flags`

Копировать flag, сохраняя атрибуты результата в memory.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `a` | `const: @mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

```c
void mpd_copy_flags ( mpd_t * result , const mpd_t * a )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_copy_flags`](../number.lm2#L8034):**

```lm2
number\decimal\mpdecimal\copy_flags(input_result input_a)
```

**Реализация C:** [mpdecimal.c:740](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-740)

Источник: [mpdecimal.c:738](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-738) · [mpdecimal.h.in:751](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-751) · [Адаптер LMX: number.lm2:8025](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8025) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:8025](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8025)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_547d9548bddad85a"></a>
## `mpd_copy_negate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a с изменённым знаком. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Исходное десятичное число для копирования. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_copy_negate ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_copy_negate`](../number.lm2#L9786):**

```lm2
number\decimal\mpdecimal\copy_negate(input_result input_a input_ctx)
```

**Реализация C:** [mpsignal.c:356](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-356)

Источник: [mpdecimal.h.in:585](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-585) · [Адаптер LMX: number.lm2:9730](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9730) · [mpsignal.c:356](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-356) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:9730](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9730)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_143cf3cda58797c6"></a>
## `mpd_copy_sign`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи значения a со знаком b. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Исходное десятичное число для копирования. |
| `b` | `const: @mpd_t` | [in] Десятичное число, от которого берётся только знак результата копирования. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_copy_sign ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_copy_sign`](../number.lm2#L9530):**

```lm2
number\decimal\mpdecimal\copy_sign(input_result input_a input_b input_ctx)
```

**Реализация C:** [mpsignal.c:365](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-365)

Источник: [mpdecimal.h.in:586](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-586) · [Адаптер LMX: number.lm2:9494](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9494) · [mpsignal.c:365](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-365) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:9494](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9494)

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

**Форма вызова [`mpd_defaultcontext`](../number.lm2#L11178):**

```lm2
number\decimal\mpdecimal\defaultcontext(input_ctx)
```

**Реализация C:** [context.c:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=ru#line-100)

Источник: [mpdecimal.h.in:272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-272) · [Адаптер LMX: number.lm2:11167](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-11167) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [Адаптер LMX: number.lm2:11167](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-11167)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_61aef8140fda7f80"></a>
## `mpd_del`

Бесплатная десятичная дробь

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `@mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

```c
void mpd_del ( mpd_t * dec )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_del`](../number.lm2#L11206):**

```lm2
number\decimal\mpdecimal\del(input_dec)
```

**Реализация C:** [mpdecimal.c:463](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-463)

Источник: [mpdecimal.c:461](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-461) · [mpdecimal.h.in:788](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-788) · [Адаптер LMX: number.lm2:11200](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-11200) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:11200](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-11200)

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

**Форма вызова [`mpd_dflt_traphandler`](../number.lm2#L11152):**

```lm2
number\decimal\mpdecimal\dflt_traphandler(input_arg1)
```

**Реализация C:** [context.c:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=ru#line-36)

Источник: [mpdecimal.h.in:266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-266) · [Адаптер LMX: number.lm2:11147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-11147) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [Адаптер LMX: number.lm2:11147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-11147)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_d2ebf9001f6855f8"></a>
## `mpd_digits_to_size`

размер коэффициента, необходимый для хранения 'digits'

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `digits` | `mpd_ssize_t` | Число десятичных цифр коэффициента для вычисления числа слов хранения. † |

**Тип результата LMX:** `mpd_ssize_t`.

```c
mpd_ssize_t mpd_digits_to_size ( mpd_ssize_t digits )
```

**Нативный результат:** `mpd_ssize_t`.

**Форма вызова [`mpd_digits_to_size`](../number.lm2#L10674):**

```lm2
number\decimal\mpdecimal\digits_to_size(input_digits)
```

<a id="worked-capi_d2ebf9001f6855f8"></a>
**Пример на LMX · `mpd_digits_to_size`**

Соберём входные данные для `digits_to_size` в одном описании метода.

```lm2
ReadDigitsToSize:
    number\decimal\mpdecimal\mpd_ssize_t: digits
    return: number\decimal\mpdecimal\mpd_ssize_t
    run:
        return: number\decimal\mpdecimal\digits_to_size(digits)
```

При вызове `run` получим значение типа `mpd_ssize_t`. Его можно передать следующему методу с таким же типом входа.

<details>
<summary>Подробности из документации библиотеки</summary>

Размер коэффициента, необходимый для хранения 'digits'

</details>

**Реализация C:** [mpdecimal.c:247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-247)

Источник: [mpdecimal.c:245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-245) · [mpdecimal.h.in:687](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-687) · [Адаптер LMX: number.lm2:10668](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10668) · [mpdecimal.h.in:688](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-688) · [Адаптер LMX: number.lm2:10668](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10668)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_60e1bbab199aaa2e"></a>
## `mpd_div`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `q` | `@mpd_t` | [out] Подготовленный десятичный объект, в который записывается a / b с округлением по ctx. Нужна память десятичного объекта, например полученного от mpd_qnew или mpd_new; прежнее числовое значение этого объекта не участвует в операции. |
| `a` | `const: @mpd_t` | [in] Десятичное делимое: числитель частного. |
| `b` | `const: @mpd_t` | [in] Десятичный делитель: знаменатель частного; нулевое значение обрабатывается по правилам флагов состояния десятичной арифметики. |
| `ctx` | `@mpd_context_t` | [in,out] Настройки точности, границ показателя, округления и clamp. Операция также добавляет флаги возникших состояний в ctx.status и вызывает обработчик для состояний, выбранных в ctx.traps. |

```c
void mpd_div ( mpd_t * q , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_div`](../number.lm2#L9411):**

```lm2
number\decimal\mpdecimal\div(input_q input_a input_b input_ctx)
```

**Реализация C:** [mpsignal.c:615](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-615)

Источник: [mpdecimal.h.in:611](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-611) · [Адаптер LMX: number.lm2:9396](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9396) · [mpsignal.c:614](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-614) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [Адаптер LMX: number.lm2:9396](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9396) · [context.c:277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=ru#line-277) · [mpalloc.c:180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpalloc.c&lang=ru#line-180)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_4087326395df3b88"></a>
## `mpd_div_i32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a / b. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Делимое (числитель). |
| `b` | `int32_t` | [in] Делитель (знаменатель). Этот вариант принимает b как нативное целое и преобразует его в десятичное число для вычисления. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_div_i32 ( mpd_t * result , const mpd_t * a , int32_t b , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_div_i32`](../number.lm2#L8135):**

```lm2
number\decimal\mpdecimal\div_i32(input_result input_a input_b input_ctx)
```

**Реализация C:** [mpsignal.c:631](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-631)

Источник: [mpdecimal.h.in:613](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-613) · [Адаптер LMX: number.lm2:8111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8111) · [mpsignal.c:631](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-631) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:8111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8111)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_450753ba58feee93"></a>
## `mpd_div_i64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a / b. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Делимое (числитель). |
| `b` | `int64_t` | [in] Делитель (знаменатель). Этот вариант принимает b как нативное целое и преобразует его в десятичное число для вычисления. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_div_i64 ( mpd_t * result , const mpd_t * a , int64_t b , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_div_i64`](../number.lm2#L8250):**

```lm2
number\decimal\mpdecimal\div_i64(input_result input_a input_b input_ctx)
```

**Реализация C:** [mpsignal.c:640](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-640)

Источник: [mpdecimal.h.in:655](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-655) · [Адаптер LMX: number.lm2:8226](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8226) · [mpsignal.c:640](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-640) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:8226](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8226)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_34bd045475ff1594"></a>
## `mpd_div_ssize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a / b. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Делимое (числитель). |
| `b` | `mpd_ssize_t` | [in] Делитель (знаменатель). Этот вариант принимает b как нативное целое и преобразует его в десятичное число для вычисления. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_div_ssize ( mpd_t * result , const mpd_t * a , mpd_ssize_t b , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_div_ssize`](../number.lm2#L8424):**

```lm2
number\decimal\mpdecimal\div_ssize(input_result input_a input_b input_ctx)
```

**Реализация C:** [mpsignal.c:623](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-623)

Источник: [mpdecimal.h.in:612](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-612) · [Адаптер LMX: number.lm2:8400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8400) · [mpsignal.c:623](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-623) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:8400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8400)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_b7f6baae61fd6c0d"></a>
## `mpd_div_u32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a / b. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Делимое (числитель). |
| `b` | `uint32_t` | [in] Делитель (знаменатель). Этот вариант принимает b как нативное целое и преобразует его в десятичное число для вычисления. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_div_u32 ( mpd_t * result , const mpd_t * a , uint32_t b , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_div_u32`](../number.lm2#L10062):**

```lm2
number\decimal\mpdecimal\div_u32(input_result input_a input_b input_ctx)
```

**Реализация C:** [mpsignal.c:657](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-657)

Источник: [mpdecimal.h.in:615](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-615) · [Адаптер LMX: number.lm2:10038](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10038) · [mpsignal.c:657](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-657) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:10038](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10038)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_b42ee3d1a7292eef"></a>
## `mpd_div_u64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a / b. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Делимое (числитель). |
| `b` | `uint64_t` | [in] Делитель (знаменатель). Этот вариант принимает b как нативное целое и преобразует его в десятичное число для вычисления. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_div_u64 ( mpd_t * result , const mpd_t * a , uint64_t b , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_div_u64`](../number.lm2#L10177):**

```lm2
number\decimal\mpdecimal\div_u64(input_result input_a input_b input_ctx)
```

**Реализация C:** [mpsignal.c:666](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-666)

Источник: [mpdecimal.h.in:656](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-656) · [Адаптер LMX: number.lm2:10153](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10153) · [mpsignal.c:666](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-666) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:10153](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10153)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_1ef91d7a09b0ec73"></a>
## `mpd_div_uint`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a / b. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Делимое (числитель). |
| `b` | `mpd_uint_t` | [in] Делитель (знаменатель). Этот вариант принимает b как нативное целое и преобразует его в десятичное число для вычисления. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_div_uint ( mpd_t * result , const mpd_t * a , mpd_uint_t b , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_div_uint`](../number.lm2#L8644):**

```lm2
number\decimal\mpdecimal\div_uint(input_result input_a input_b input_ctx)
```

**Реализация C:** [mpsignal.c:649](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-649)

Источник: [mpdecimal.h.in:614](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-614) · [Адаптер LMX: number.lm2:8620](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8620) · [mpsignal.c:649](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-649) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:8620](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8620)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_bb54c979b38dde56"></a>
## `mpd_divint`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `q` | `@mpd_t` | [out] Подготовленный десятичный объект для записи целой части частного a / b. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Делимое. |
| `b` | `const: @mpd_t` | [in] Делитель. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_divint ( mpd_t * q , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_divint`](../number.lm2#L9421):**

```lm2
number\decimal\mpdecimal\divint(input_q input_a input_b input_ctx)
```

**Реализация C:** [mpsignal.c:683](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-683)

Источник: [mpdecimal.h.in:617](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-617) · [Адаптер LMX: number.lm2:9396](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9396) · [mpsignal.c:683](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-683) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:9396](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9396)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_d7be5b6faaabec8e"></a>
## `mpd_divmod`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `q` | `@mpd_t` | [out] Подготовленный десятичный объект для целой части частного. |
| `r` | `@mpd_t` | [out] Подготовленный десятичный объект для остатка. |
| `a` | `const: @mpd_t` | [in] Делимое для вычисления частного и остатка. |
| `b` | `const: @mpd_t` | [in] Делитель для вычисления частного и остатка. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_divmod ( mpd_t * q , mpd_t * r , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_divmod`](../number.lm2#L10277):**

```lm2
number\decimal\mpdecimal\divmod(input_q input_r input_a input_b input_ctx)
```

**Реализация C:** [mpsignal.c:675](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-675)

Источник: [mpdecimal.h.in:616](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-616) · [Адаптер LMX: number.lm2:10264](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10264) · [mpsignal.c:675](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-675) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:10264](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10264)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_4d622cdac52ff6a9"></a>
## `mpd_etiny`

Этини

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `const: @mpd_context_t` | Контекст десятичной арифметики: точность, границы показателя степени, режим округления, перехватываемые состояния и флаги состояния. |

**Тип результата LMX:** `mpd_ssize_t`.

```c
mpd_ssize_t mpd_etiny ( const mpd_context_t * ctx )
```

**Нативный результат:** `mpd_ssize_t`.

**Форма вызова [`mpd_etiny`](../number.lm2#L10833):**

```lm2
number\decimal\mpdecimal\etiny(input_ctx)
```

**Реализация C:** [mpdecimal.c:208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-208)

Источник: [mpdecimal.c:206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-206) · [mpdecimal.h.in:679](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-679) · [Адаптер LMX: number.lm2:10826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10826) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [Адаптер LMX: number.lm2:10826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10826)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_9af891476ec58b63"></a>
## `mpd_etop`

Etop: используется для складывания с зажимом IEEE.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `const: @mpd_context_t` | Контекст десятичной арифметики: точность, границы показателя степени, режим округления, перехватываемые состояния и флаги состояния. |

**Тип результата LMX:** `mpd_ssize_t`.

```c
mpd_ssize_t mpd_etop ( const mpd_context_t * ctx )
```

**Нативный результат:** `mpd_ssize_t`.

**Форма вызова [`mpd_etop`](../number.lm2#L10840):**

```lm2
number\decimal\mpdecimal\etop(input_ctx)
```

**Реализация C:** [mpdecimal.c:215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-215)

Источник: [mpdecimal.c:213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-213) · [mpdecimal.h.in:680](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-680) · [Адаптер LMX: number.lm2:10826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10826) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [Адаптер LMX: number.lm2:10826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10826)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_911d210cfafc27e6"></a>
## `mpd_exp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи натуральной экспоненты a. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Десятичный аргумент для вычисления натуральной экспоненты a. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_exp ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_exp`](../number.lm2#L9795):**

```lm2
number\decimal\mpdecimal\exp(input_result input_a input_ctx)
```

**Реализация C:** [mpsignal.c:691](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-691)

Источник: [mpdecimal.h.in:618](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-618) · [Адаптер LMX: number.lm2:9730](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9730) · [mpsignal.c:691](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-691) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:9730](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9730)

**По теме:** [DevDocs: exp (связанная операция C)](https://devdocs.io/c/numeric/math/exp) · [Википедия: Показательная функция](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%BA%D0%B0%D0%B7%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_fae44d789ee3a2fa"></a>
## `mpd_exp_digits`

количество цифр в показателе степени, неопределенное для MPD_SSIZE_MIN

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `exp` | `mpd_ssize_t` | Десятичный показатель, число цифр записи которого определяется. † |

**Тип результата LMX:** `int`.

```c
int mpd_exp_digits ( mpd_ssize_t exp )
```

**Нативный результат:** `int`.

**Форма вызова [`mpd_exp_digits`](../number.lm2#L10684):**

```lm2
number\decimal\mpdecimal\exp_digits(input_exp)
```

<a id="worked-capi_fae44d789ee3a2fa"></a>
**Пример на LMX · `mpd_exp_digits`**

Сверим ответ `exp_digits` с контрольным значением `expected` того же типа.

```lm2
int: observed := number\decimal\mpdecimal\exp_digits(exp)
int: matches := observed = expected
```

Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

<details>
<summary>Подробности из документации библиотеки</summary>

Количество цифр в показателе степени. Не определено для MPD_SSIZE_MIN.

</details>

**Реализация C:** [mpdecimal.c:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-257)

Источник: [mpdecimal.c:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-255) · [mpdecimal.h.in:689](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-689) · [Адаптер LMX: number.lm2:10678](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10678) · [mpdecimal.h.in:690](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-690) · [Адаптер LMX: number.lm2:10678](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10678)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Показательная функция](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%BA%D0%B0%D0%B7%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_13ce664c69c3655c"></a>
## `mpd_export_u16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rdata` | `@@uint16_t` | Адрес указателя на выходной массив цифр; экспорт заполняет его цифрами выбранного основания. † |
| `rlen` | `size_t` | Доступная длина выходного массива в цифрах uint16_t или uint32_t. † |
| `base` | `uint32_t` | Основание внешнего представления беззнаковыми цифрами. † |
| `src` | `const: @mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `ctx` | `@mpd_context_t` | Контекст десятичной арифметики: точность, границы показателя степени, режим округления, перехватываемые состояния и флаги состояния. |

**Тип результата LMX:** `size_t`.

```c
size_t mpd_export_u16 ( uint16_t * * rdata , size_t rlen , uint32_t base , const mpd_t * src , mpd_context_t * ctx )
```

**Нативный результат:** `size_t`.

**Форма вызова [`mpd_export_u16`](../number.lm2#L10520):**

```lm2
number\decimal\mpdecimal\export_u16(input_rdata input_rlen input_base input_src input_ctx)
```

**Реализация C:** [mpsignal.c:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-66)

Источник: [mpdecimal.h.in:553](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-553) · [Адаптер LMX: number.lm2:10504](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10504) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [Адаптер LMX: number.lm2:10504](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10504) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:10504](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10504)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_6a144a1d01f65d62"></a>
## `mpd_export_u32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rdata` | `@@uint32_t` | Адрес указателя на выходной массив цифр; экспорт заполняет его цифрами выбранного основания. † |
| `rlen` | `size_t` | Доступная длина выходного массива в цифрах uint16_t или uint32_t. † |
| `base` | `uint32_t` | Основание внешнего представления беззнаковыми цифрами. † |
| `src` | `const: @mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `ctx` | `@mpd_context_t` | Контекст десятичной арифметики: точность, границы показателя степени, режим округления, перехватываемые состояния и флаги состояния. |

**Тип результата LMX:** `size_t`.

```c
size_t mpd_export_u32 ( uint32_t * * rdata , size_t rlen , uint32_t base , const mpd_t * src , mpd_context_t * ctx )
```

**Нативный результат:** `size_t`.

**Форма вызова [`mpd_export_u32`](../number.lm2#L10565):**

```lm2
number\decimal\mpdecimal\export_u32(input_rdata input_rlen input_base input_src input_ctx)
```

**Реализация C:** [mpsignal.c:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-77)

Источник: [mpdecimal.h.in:554](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-554) · [Адаптер LMX: number.lm2:10549](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10549) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [Адаптер LMX: number.lm2:10549](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10549) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:10549](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10549)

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

**Форма вызова [`mpd_finalize`](../number.lm2#L10229):**

```lm2
number\decimal\mpdecimal\finalize(input_result input_ctx)
```

**Реализация C:** [mpsignal.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-88)

Источник: [mpdecimal.h.in:555](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-555) · [Адаптер LMX: number.lm2:10221](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10221) · [mpsignal.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-88) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:10221](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10221)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_ed38237e0b8e590b"></a>
## `mpd_floor`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи наибольшего целого значения, не превышающего a. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Десятичный аргумент для вычисления наибольшего целого значения, не превышающего a. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_floor ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_floor`](../number.lm2#L9804):**

```lm2
number\decimal\mpdecimal\floor(input_result input_a input_ctx)
```

**Реализация C:** [mpsignal.c:937](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-937)

Источник: [mpdecimal.h.in:646](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-646) · [Адаптер LMX: number.lm2:9730](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9730) · [mpsignal.c:937](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-937) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:9730](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9730)

**По теме:** [DevDocs: floor (связанная операция C)](https://devdocs.io/c/numeric/math/floor) · [Википедия: Округление](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D1%80%D1%83%D0%B3%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_01bc734b808fcb23"></a>
## `mpd_fma`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a * b + c с одним окончательным округлением. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Первый множитель. |
| `b` | `const: @mpd_t` | [in] Второй множитель. |
| `c` | `const: @mpd_t` | [in] Число, прибавляемое к точному произведению до окончательного округления. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_fma ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_t * c , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_fma`](../number.lm2#L9372):**

```lm2
number\decimal\mpdecimal\fma(input_result input_a input_b input_c input_ctx)
```

**Реализация C:** [mpsignal.c:699](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-699)

Источник: [mpdecimal.h.in:619](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-619) · [Адаптер LMX: number.lm2:9358](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9358) · [mpsignal.c:699](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-699) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:9358](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9358)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_7b783662234827b7"></a>
## `mpd_format`

Сигнальные оболочки для тихих function в mpdecimal.c.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `const: @mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `fmt` | `const: @char` | Строка формата, описывающая преобразование значений в текст или из текста. † |
| `ctx` | `@mpd_context_t` | Контекст десятичной арифметики: точность, границы показателя степени, режим округления, перехватываемые состояния и флаги состояния. |

**Тип результата LMX:** `@char`.

```c
char * mpd_format ( const mpd_t * dec , const char * fmt , mpd_context_t * ctx )
```

**Нативный результат:** `char *`.

**Форма вызова [`mpd_format`](../number.lm2#L7049):**

```lm2
number\decimal\mpdecimal\format(input_dec input_fmt input_ctx)
```

**Реализация C:** [mpsignal.c:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-38)

Источник: [mpsignal.c:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-34) · [mpdecimal.h.in:550](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-550) · [Адаптер LMX: number.lm2:7037](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7037) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [Адаптер LMX: number.lm2:7037](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7037) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:7037](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7037)

**По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Экспоненциальная запись](https://ru.wikipedia.org/wiki/%D0%AD%D0%BA%D1%81%D0%BF%D0%BE%D0%BD%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_d38f4f547251826e"></a>
## `mpd_fprint`

вывод в файл

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `@FILE` | Файловый поток C, используемый операцией. † |
| `dec` | `const: @mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

```c
void mpd_fprint ( FILE * file , const mpd_t * dec )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_fprint`](../number.lm2#L6948):**

```lm2
number\decimal\mpdecimal\fprint(input_file input_dec)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Следующие две function в основном предназначены для отладки.

</details>

**Реализация C:** [io.c:1583](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=ru#line-1583)

Источник: [io.c:1581](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=ru#line-1581) · [mpdecimal.h.in:385](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-385) · [Адаптер LMX: number.lm2:6940](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6940) · [mpdecimal.h.in:386](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-386) · [Адаптер LMX: number.lm2:6940](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6940) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:6940](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6940)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_1bbb20a34c40ade4"></a>
## `mpd_from_uint128_triple`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `triple` | `const: @mpd_uint128_triple_t` | Структурное представление знака, 128-битного коэффициента и десятичного показателя для импорта. † |
| `status` | `@uint32_t` | Накопитель битовых флагов, в который побитовым OR добавляются состояния арифметики, преобразования или выделения памяти. † |

**Тип результата LMX:** `int`.

```c
int mpd_from_uint128_triple ( mpd_t * result , const mpd_uint128_triple_t * triple , uint32_t * status )
```

**Нативный результат:** `int`.

**Форма вызова [`mpd_from_uint128_triple`](../number.lm2#L10216):**

```lm2
number\decimal\mpdecimal\from_uint128_triple(input_result input_triple input_status)
```

**Реализация C:** [mpdecimal.c:8916](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-8916)

Источник: [mpdecimal.h.in:345](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-345) · [Адаптер LMX: number.lm2:10204](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10204) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:10204](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10204)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_435e1aecebe478d0"></a>
## `mpd_get_i32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mpd_t` | [in] Десятичное число для преобразования в нативное целое, возвращаемое этим вариантом. Состояния преобразования сообщаются через status либо ctx. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

**Тип результата LMX:** `int32_t`.

```c
int32_t mpd_get_i32 ( const mpd_t * a , mpd_context_t * ctx )
```

**Нативный результат:** `int32_t`.

**Форма вызова [`mpd_get_i32`](../number.lm2#L7179):**

```lm2
number\decimal\mpdecimal\get_i32(input_a input_ctx)
```

**Реализация C:** [mpsignal.c:254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-254)

Источник: [mpdecimal.h.in:575](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-575) · [Адаптер LMX: number.lm2:7170](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7170) · [mpsignal.c:254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-254) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:7170](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7170)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_0afad6e2901594f6"></a>
## `mpd_get_i64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mpd_t` | [in] Десятичное число для преобразования в нативное целое, возвращаемое этим вариантом. Состояния преобразования сообщаются через status либо ctx. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

**Тип результата LMX:** `int64_t`.

```c
int64_t mpd_get_i64 ( const mpd_t * a , mpd_context_t * ctx )
```

**Нативный результат:** `int64_t`.

**Форма вызова [`mpd_get_i64`](../number.lm2#L7192):**

```lm2
number\decimal\mpdecimal\get_i64(input_a input_ctx)
```

**Реализация C:** [mpsignal.c:266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-266)

Источник: [mpdecimal.h.in:578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-578) · [Адаптер LMX: number.lm2:7183](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7183) · [mpsignal.c:266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-266) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:7183](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7183)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_5242fb07e1bc2329"></a>
## `mpd_get_ssize`

преобразовать mpd в integer со знаком

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mpd_t` | [in] Десятичное число для преобразования в нативное целое, возвращаемое этим вариантом. Состояния преобразования сообщаются через status либо ctx. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

**Тип результата LMX:** `mpd_ssize_t`.

```c
mpd_ssize_t mpd_get_ssize ( const mpd_t * a , mpd_context_t * ctx )
```

**Нативный результат:** `mpd_ssize_t`.

**Форма вызова [`mpd_get_ssize`](../number.lm2#L7206):**

```lm2
number\decimal\mpdecimal\get_ssize(input_a input_ctx)
```

**Реализация C:** [mpsignal.c:243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-243)

Источник: [mpsignal.c:241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-241) · [mpdecimal.h.in:572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-572) · [Адаптер LMX: number.lm2:7196](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7196) · [mpsignal.c:243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-243) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:7196](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7196)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_5b6b75c11601fb0b"></a>
## `mpd_get_u32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mpd_t` | [in] Десятичное число для преобразования в нативное целое, возвращаемое этим вариантом. Состояния преобразования сообщаются через status либо ctx. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

**Тип результата LMX:** `uint32_t`.

```c
uint32_t mpd_get_u32 ( const mpd_t * a , mpd_context_t * ctx )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`mpd_get_u32`](../number.lm2#L7241):**

```lm2
number\decimal\mpdecimal\get_u32(input_a input_ctx)
```

**Реализация C:** [mpsignal.c:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-300)

Источник: [mpdecimal.h.in:576](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-576) · [Адаптер LMX: number.lm2:7232](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7232) · [mpsignal.c:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-300) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:7232](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7232)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_712d27a88a56aeaa"></a>
## `mpd_get_u64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mpd_t` | [in] Десятичное число для преобразования в нативное целое, возвращаемое этим вариантом. Состояния преобразования сообщаются через status либо ctx. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

**Тип результата LMX:** `uint64_t`.

```c
uint64_t mpd_get_u64 ( const mpd_t * a , mpd_context_t * ctx )
```

**Нативный результат:** `uint64_t`.

**Форма вызова [`mpd_get_u64`](../number.lm2#L7254):**

```lm2
number\decimal\mpdecimal\get_u64(input_a input_ctx)
```

**Реализация C:** [mpsignal.c:312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-312)

Источник: [mpdecimal.h.in:579](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-579) · [Адаптер LMX: number.lm2:7245](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7245) · [mpsignal.c:312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-312) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:7245](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7245)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_70c1fc322c4abf05"></a>
## `mpd_get_uint`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mpd_t` | [in] Десятичное число для преобразования в нативное целое, возвращаемое этим вариантом. Состояния преобразования сообщаются через status либо ctx. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

**Тип результата LMX:** `mpd_uint_t`.

```c
mpd_uint_t mpd_get_uint ( const mpd_t * a , mpd_context_t * ctx )
```

**Нативный результат:** `mpd_uint_t`.

**Форма вызова [`mpd_get_uint`](../number.lm2#L7228):**

```lm2
number\decimal\mpdecimal\get_uint(input_a input_ctx)
```

**Реализация C:** [mpsignal.c:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-278)

Источник: [mpdecimal.h.in:573](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-573) · [Адаптер LMX: number.lm2:7210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7210) · [mpsignal.c:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-278) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:7210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7210)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_13172771ffe6e2ab"></a>
## `mpd_getclamp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `const: @mpd_context_t` | Контекст десятичной арифметики: точность, границы показателя степени, режим округления, перехватываемые состояния и флаги состояния. |

**Тип результата LMX:** `int`.

```c
int mpd_getclamp ( const mpd_context_t * ctx )
```

**Нативный результат:** `int`.

**Форма вызова [`mpd_getclamp`](../number.lm2#L10810):**

```lm2
number\decimal\mpdecimal\getclamp(input_ctx)
```

**Реализация C:** [context.c:184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=ru#line-184)

Источник: [mpdecimal.h.in:282](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-282) · [Адаптер LMX: number.lm2:10804](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10804) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [Адаптер LMX: number.lm2:10804](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10804)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_145070c7718f46fe"></a>
## `mpd_getcr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `const: @mpd_context_t` | Контекст десятичной арифметики: точность, границы показателя степени, режим округления, перехватываемые состояния и флаги состояния. |

**Тип результата LMX:** `int`.

```c
int mpd_getcr ( const mpd_context_t * ctx )
```

**Нативный результат:** `int`.

**Форма вызова [`mpd_getcr`](../number.lm2#L10816):**

```lm2
number\decimal\mpdecimal\getcr(input_ctx)
```

**Реализация C:** [context.c:190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=ru#line-190)

Источник: [mpdecimal.h.in:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-283) · [Адаптер LMX: number.lm2:10804](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10804) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [Адаптер LMX: number.lm2:10804](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10804)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_6fedd5139b965241"></a>
## `mpd_getemax`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `const: @mpd_context_t` | Контекст десятичной арифметики: точность, границы показателя степени, режим округления, перехватываемые состояния и флаги состояния. |

**Тип результата LMX:** `mpd_ssize_t`.

```c
mpd_ssize_t mpd_getemax ( const mpd_context_t * ctx )
```

**Нативный результат:** `mpd_ssize_t`.

**Форма вызова [`mpd_getemax`](../number.lm2#L10846):**

```lm2
number\decimal\mpdecimal\getemax(input_ctx)
```

**Реализация C:** [context.c:154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=ru#line-154)

Источник: [mpdecimal.h.in:277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-277) · [Адаптер LMX: number.lm2:10826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10826) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [Адаптер LMX: number.lm2:10826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10826)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_4a1f18758f1a2cb7"></a>
## `mpd_getemin`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `const: @mpd_context_t` | Контекст десятичной арифметики: точность, границы показателя степени, режим округления, перехватываемые состояния и флаги состояния. |

**Тип результата LMX:** `mpd_ssize_t`.

```c
mpd_ssize_t mpd_getemin ( const mpd_context_t * ctx )
```

**Нативный результат:** `mpd_ssize_t`.

**Форма вызова [`mpd_getemin`](../number.lm2#L10852):**

```lm2
number\decimal\mpdecimal\getemin(input_ctx)
```

**Реализация C:** [context.c:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=ru#line-160)

Источник: [mpdecimal.h.in:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-278) · [Адаптер LMX: number.lm2:10826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10826) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [Адаптер LMX: number.lm2:10826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10826)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_08b7c7e3c17d284b"></a>
## `mpd_getprec`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `const: @mpd_context_t` | Контекст десятичной арифметики: точность, границы показателя степени, режим округления, перехватываемые состояния и флаги состояния. |

**Тип результата LMX:** `mpd_ssize_t`.

```c
mpd_ssize_t mpd_getprec ( const mpd_context_t * ctx )
```

**Нативный результат:** `mpd_ssize_t`.

**Форма вызова [`mpd_getprec`](../number.lm2#L10858):**

```lm2
number\decimal\mpdecimal\getprec(input_ctx)
```

**Реализация C:** [context.c:148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=ru#line-148)

Источник: [mpdecimal.h.in:276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-276) · [Адаптер LMX: number.lm2:10826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10826) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [Адаптер LMX: number.lm2:10826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10826)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_7c729c39c08813ba"></a>
## `mpd_getround`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `const: @mpd_context_t` | Контекст десятичной арифметики: точность, границы показателя степени, режим округления, перехватываемые состояния и флаги состояния. |

**Тип результата LMX:** `int`.

```c
int mpd_getround ( const mpd_context_t * ctx )
```

**Нативный результат:** `int`.

**Форма вызова [`mpd_getround`](../number.lm2#L10822):**

```lm2
number\decimal\mpdecimal\getround(input_ctx)
```

**Реализация C:** [context.c:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=ru#line-166)

Источник: [mpdecimal.h.in:279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-279) · [Адаптер LMX: number.lm2:10804](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10804) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [Адаптер LMX: number.lm2:10804](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10804)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Округление](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D1%80%D1%83%D0%B3%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_ff82cbb5d5755068"></a>
## `mpd_getstatus`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `const: @mpd_context_t` | Контекст десятичной арифметики: точность, границы показателя степени, режим округления, перехватываемые состояния и флаги состояния. |

**Тип результата LMX:** `uint32_t`.

```c
uint32_t mpd_getstatus ( const mpd_context_t * ctx )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`mpd_getstatus`](../number.lm2#L10868):**

```lm2
number\decimal\mpdecimal\getstatus(input_ctx)
```

**Реализация C:** [context.c:178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=ru#line-178)

Источник: [mpdecimal.h.in:281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-281) · [Адаптер LMX: number.lm2:10862](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10862) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [Адаптер LMX: number.lm2:10862](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10862)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_529227235a96e38d"></a>
## `mpd_gettraps`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `const: @mpd_context_t` | Контекст десятичной арифметики: точность, границы показателя степени, режим округления, перехватываемые состояния и флаги состояния. |

**Тип результата LMX:** `uint32_t`.

```c
uint32_t mpd_gettraps ( const mpd_context_t * ctx )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`mpd_gettraps`](../number.lm2#L10874):**

```lm2
number\decimal\mpdecimal\gettraps(input_ctx)
```

**Реализация C:** [context.c:172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=ru#line-172)

Источник: [mpdecimal.h.in:280](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-280) · [Адаптер LMX: number.lm2:10862](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10862) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [Адаптер LMX: number.lm2:10862](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10862)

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

**Форма вызова [`mpd_ieee_context`](../number.lm2#L7375):**

```lm2
number\decimal\mpdecimal\ieee_context(input_ctx input_bits)
```

**Реализация C:** [context.c:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=ru#line-128)

Источник: [mpdecimal.h.in:274](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-274) · [Адаптер LMX: number.lm2:7367](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7367) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [Адаптер LMX: number.lm2:7367](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7367)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_08e799d296751bd7"></a>
## `mpd_import_u16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `srcdata` | `const: @uint16_t` | Входной массив беззнаковых цифр в заданном основании, начиная с младшей. † |
| `srclen` | `size_t` | Число цифр заданного основания в srcdata. † |
| `srcsign` | `uint8_t` | Знак, присваиваемый импортируемому модулю числа. † |
| `base` | `uint32_t` | Основание внешнего представления беззнаковыми цифрами. † |
| `ctx` | `@mpd_context_t` | Контекст десятичной арифметики: точность, границы показателя степени, режим округления, перехватываемые состояния и флаги состояния. |

```c
void mpd_import_u16 ( mpd_t * result , const uint16_t * srcdata , size_t srclen , uint8_t srcsign , uint32_t base , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_import_u16`](../number.lm2#L7601):**

```lm2
number\decimal\mpdecimal\import_u16(input_result input_srcdata input_srclen input_srcsign input_base input_ctx)
```

**Реализация C:** [mpsignal.c:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-48)

Источник: [mpdecimal.h.in:551](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-551) · [Адаптер LMX: number.lm2:7585](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7585) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [Адаптер LMX: number.lm2:7585](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7585) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:7585](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7585)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_eccd2c01e9a87a8f"></a>
## `mpd_import_u32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `srcdata` | `const: @uint32_t` | Входной массив беззнаковых цифр в заданном основании, начиная с младшей. † |
| `srclen` | `size_t` | Число цифр заданного основания в srcdata. † |
| `srcsign` | `uint8_t` | Знак, присваиваемый импортируемому модулю числа. † |
| `base` | `uint32_t` | Основание внешнего представления беззнаковыми цифрами. † |
| `ctx` | `@mpd_context_t` | Контекст десятичной арифметики: точность, границы показателя степени, режим округления, перехватываемые состояния и флаги состояния. |

```c
void mpd_import_u32 ( mpd_t * result , const uint32_t * srcdata , size_t srclen , uint8_t srcsign , uint32_t base , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_import_u32`](../number.lm2#L7648):**

```lm2
number\decimal\mpdecimal\import_u32(input_result input_srcdata input_srclen input_srcsign input_base input_ctx)
```

**Реализация C:** [mpsignal.c:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-57)

Источник: [mpdecimal.h.in:552](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-552) · [Адаптер LMX: number.lm2:7632](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7632) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [Адаптер LMX: number.lm2:7632](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7632) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:7632](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7632)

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

**Форма вызова [`mpd_init`](../number.lm2#L7454):**

```lm2
number\decimal\mpdecimal\init(input_ctx input_prec)
```

**Реализация C:** [context.c:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=ru#line-67)

Источник: [mpdecimal.h.in:269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-269) · [Адаптер LMX: number.lm2:7447](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7447) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [Адаптер LMX: number.lm2:7447](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7447)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_ac06d3393d94ae30"></a>
## `mpd_invert`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи поцифрового логического дополнения a. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Логический десятичный операнд: неотрицательное целое с нулевым показателем и цифрами коэффициента только 0 или 1. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_invert ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_invert`](../number.lm2#L9814):**

```lm2
number\decimal\mpdecimal\invert(input_result input_a input_ctx)
```

**Реализация C:** [mpsignal.c:374](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-374)

Источник: [mpdecimal.h.in:587](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-587) · [Адаптер LMX: number.lm2:9730](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9730) · [mpsignal.c:374](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-374) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:9730](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9730)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_e22525231df81cfb"></a>
## `mpd_invroot`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи величины 1/sqrt(a). Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Десятичный аргумент для вычисления величины 1/sqrt(a). |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_invroot ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_invroot`](../number.lm2#L9823):**

```lm2
number\decimal\mpdecimal\invroot(input_result input_a input_ctx)
```

**Реализация C:** [mpsignal.c:961](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-961)

Источник: [mpdecimal.h.in:649](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-649) · [Адаптер LMX: number.lm2:9730](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9730) · [mpsignal.c:961](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-961) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:9730](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9730)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_a2f12331cb3937ba"></a>
## `mpd_iscanonical`

Канонический

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `const: @mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

**Тип результата LMX:** `int`.

```c
int mpd_iscanonical ( const mpd_t * dec )
```

**Нативный результат:** `int`.

**Форма вызова [`mpd_iscanonical`](../number.lm2#L10946):**

```lm2
number\decimal\mpdecimal\iscanonical(input_dec)
```

**Реализация C:** [mpdecimal.c:265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-265)

Источник: [mpdecimal.c:263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-263) · [mpdecimal.h.in:691](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-691) · [Адаптер LMX: number.lm2:10932](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10932) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:10932](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10932)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_71ec1312554d65d6"></a>
## `mpd_isconst_data`

Данные десятичной дроби являются константой

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `const: @mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

**Тип результата LMX:** `int`.

```c
int mpd_isconst_data ( const mpd_t * dec )
```

**Нативный результат:** `int`.

**Форма вызова [`mpd_isconst_data`](../number.lm2#L10953):**

```lm2
number\decimal\mpdecimal\isconst_data(input_dec)
```

**Реализация C:** [mpdecimal.c:440](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-440)

Источник: [mpdecimal.c:438](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-438) · [mpdecimal.h.in:725](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-725) · [Адаптер LMX: number.lm2:10932](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10932) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:10932](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10932)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_5e5c6e384e7409b8"></a>
## `mpd_isdynamic`

Динамический десятичный

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `const: @mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

**Тип результата LMX:** `int`.

```c
int mpd_isdynamic ( const mpd_t * dec )
```

**Нативный результат:** `int`.

**Форма вызова [`mpd_isdynamic`](../number.lm2#L10960):**

```lm2
number\decimal\mpdecimal\isdynamic(input_dec)
```

**Реализация C:** [mpdecimal.c:405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-405)

Источник: [mpdecimal.c:403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-403) · [mpdecimal.h.in:720](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-720) · [Адаптер LMX: number.lm2:10932](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10932) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:10932](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10932)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_d73a84583b8f4765"></a>
## `mpd_isdynamic_data`

Данные десятичной дроби являются динамическими

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `const: @mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

**Тип результата LMX:** `int`.

```c
int mpd_isdynamic_data ( const mpd_t * dec )
```

**Нативный результат:** `int`.

**Форма вызова [`mpd_isdynamic_data`](../number.lm2#L10967):**

```lm2
number\decimal\mpdecimal\isdynamic_data(input_dec)
```

**Реализация C:** [mpdecimal.c:419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-419)

Источник: [mpdecimal.c:417](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-417) · [mpdecimal.h.in:722](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-722) · [Адаптер LMX: number.lm2:10932](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10932) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:10932](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10932)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_f5dd710f31057ab6"></a>
## `mpd_iseven`

даже десятичное, определено только для целых чисел

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `const: @mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

**Тип результата LMX:** `int`.

```c
int mpd_iseven ( const mpd_t * dec )
```

**Нативный результат:** `int`.

**Форма вызова [`mpd_iseven`](../number.lm2#L10974):**

```lm2
number\decimal\mpdecimal\iseven(input_dec)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Четное: Не определено для нецелых чисел!

</details>

**Реализация C:** [mpdecimal.c:1042](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1042)

Источник: [mpdecimal.c:1040](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1040) · [mpdecimal.h.in:713](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-713) · [Адаптер LMX: number.lm2:10932](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10932) · [mpdecimal.h.in:714](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-714) · [Адаптер LMX: number.lm2:10932](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10932) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:10932](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10932)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_6a6b415d6a11242a"></a>
## `mpd_isfinite`

Конечный

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `const: @mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

**Тип результата LMX:** `int`.

```c
int mpd_isfinite ( const mpd_t * dec )
```

**Нативный результат:** `int`.

**Форма вызова [`mpd_isfinite`](../number.lm2#L10981):**

```lm2
number\decimal\mpdecimal\isfinite(input_dec)
```

**Реализация C:** [mpdecimal.c:273](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-273)

Источник: [mpdecimal.c:271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-271) · [mpdecimal.h.in:692](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-692) · [Адаптер LMX: number.lm2:10932](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10932) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:10932](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10932)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_c7b483e2e0620cda"></a>
## `mpd_isinfinite`

бесконечный

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `const: @mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

**Тип результата LMX:** `int`.

```c
int mpd_isinfinite ( const mpd_t * dec )
```

**Нативный результат:** `int`.

**Форма вызова [`mpd_isinfinite`](../number.lm2#L10988):**

```lm2
number\decimal\mpdecimal\isinfinite(input_dec)
```

**Реализация C:** [mpdecimal.c:280](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-280)

Источник: [mpdecimal.c:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-278) · [mpdecimal.h.in:693](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-693) · [Адаптер LMX: number.lm2:10932](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10932) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:10932](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10932)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_fd44a07c1065ed64"></a>
## `mpd_isinteger`

integer

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `const: @mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

**Тип результата LMX:** `int`.

```c
int mpd_isinteger ( const mpd_t * dec )
```

**Нативный результат:** `int`.

**Форма вызова [`mpd_isinteger`](../number.lm2#L10995):**

```lm2
number\decimal\mpdecimal\isinteger(input_dec)
```

**Реализация C:** [mpdecimal.c:963](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-963)

Источник: [mpdecimal.c:961](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-961) · [mpdecimal.h.in:694](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-694) · [Адаптер LMX: number.lm2:10932](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10932) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:10932](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10932)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_f9b9bcda6a9ed3b3"></a>
## `mpd_isnan`

NaN

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `const: @mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

**Тип результата LMX:** `int`.

```c
int mpd_isnan ( const mpd_t * dec )
```

**Нативный результат:** `int`.

**Форма вызова [`mpd_isnan`](../number.lm2#L11002):**

```lm2
number\decimal\mpdecimal\isnan(input_dec)
```

**Реализация C:** [mpdecimal.c:287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-287)

Источник: [mpdecimal.c:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-285) · [mpdecimal.h.in:695](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-695) · [Адаптер LMX: number.lm2:10932](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10932) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:10932](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10932)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_592e38f9dfe2d49d"></a>
## `mpd_isnegative`

Отрицательный

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `const: @mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

**Тип результата LMX:** `int`.

```c
int mpd_isnegative ( const mpd_t * dec )
```

**Нативный результат:** `int`.

**Форма вызова [`mpd_isnegative`](../number.lm2#L11009):**

```lm2
number\decimal\mpdecimal\isnegative(input_dec)
```

**Реализация C:** [mpdecimal.c:294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-294)

Источник: [mpdecimal.c:292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-292) · [mpdecimal.h.in:696](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-696) · [Адаптер LMX: number.lm2:10932](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10932) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:10932](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10932)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_0475f1eeda7df703"></a>
## `mpd_isnormal`

Нормальный

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `const: @mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `ctx` | `const: @mpd_context_t` | Контекст десятичной арифметики: точность, границы показателя степени, режим округления, перехватываемые состояния и флаги состояния. |

**Тип результата LMX:** `int`.

```c
int mpd_isnormal ( const mpd_t * dec , const mpd_context_t * ctx )
```

**Нативный результат:** `int`.

**Форма вызова [`mpd_isnormal`](../number.lm2#L7099):**

```lm2
number\decimal\mpdecimal\isnormal(input_dec input_ctx)
```

**Реализация C:** [mpdecimal.c:350](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-350)

Источник: [mpdecimal.c:348](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-348) · [mpdecimal.h.in:705](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-705) · [Адаптер LMX: number.lm2:7089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7089) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [Адаптер LMX: number.lm2:7089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7089) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:7089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7089)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_e615780f3b646b67"></a>
## `mpd_isodd`

нечетное десятичное число, определено только для целых чисел

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `const: @mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

**Тип результата LMX:** `int`.

```c
int mpd_isodd ( const mpd_t * dec )
```

**Нативный результат:** `int`.

**Форма вызова [`mpd_isodd`](../number.lm2#L11016):**

```lm2
number\decimal\mpdecimal\isodd(input_dec)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Нечетное десятичное число: не определено для нецелых чисел!

</details>

**Реализация C:** [mpdecimal.c:1027](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1027)

Источник: [mpdecimal.c:1025](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1025) · [mpdecimal.h.in:711](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-711) · [Адаптер LMX: number.lm2:10932](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10932) · [mpdecimal.h.in:712](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-712) · [Адаптер LMX: number.lm2:10932](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10932) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:10932](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10932)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_68c290204d363445"></a>
## `mpd_isoddcoeff`

нечетный коэффициент

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `const: @mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

**Тип результата LMX:** `int`.

```c
int mpd_isoddcoeff ( const mpd_t * dec )
```

**Нативный результат:** `int`.

**Форма вызова [`mpd_isoddcoeff`](../number.lm2#L11023):**

```lm2
number\decimal\mpdecimal\isoddcoeff(input_dec)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Нечетный коэффициент

</details>

**Реализация C:** [mpdecimal.c:377](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-377)

Источник: [mpdecimal.c:375](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-375) · [mpdecimal.h.in:709](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-709) · [Адаптер LMX: number.lm2:10932](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10932) · [mpdecimal.h.in:710](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-710) · [Адаптер LMX: number.lm2:10932](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10932) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:10932](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10932)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_c03cff54fa9a8e02"></a>
## `mpd_isoddword`

странное слово

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `word` | `mpd_uint_t` | Внутреннее слово коэффициента для проверки чётности, крайней десятичной цифры либо числа цифр. † |

**Тип результата LMX:** `int`.

```c
int mpd_isoddword ( mpd_uint_t word )
```

**Нативный результат:** `int`.

**Форма вызова [`mpd_isoddword`](../number.lm2#L10765):**

```lm2
number\decimal\mpdecimal\isoddword(input_word)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Странное слово

</details>

**Реализация C:** [mpdecimal.c:370](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-370)

Источник: [mpdecimal.c:368](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-368) · [mpdecimal.h.in:707](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-707) · [Адаптер LMX: number.lm2:10758](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10758) · [mpdecimal.h.in:708](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-708) · [Адаптер LMX: number.lm2:10758](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10758)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_e041158fb91b2036"></a>
## `mpd_ispositive`

Позитивный

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `const: @mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

**Тип результата LMX:** `int`.

```c
int mpd_ispositive ( const mpd_t * dec )
```

**Нативный результат:** `int`.

**Форма вызова [`mpd_ispositive`](../number.lm2#L11030):**

```lm2
number\decimal\mpdecimal\ispositive(input_dec)
```

**Реализация C:** [mpdecimal.c:301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-301)

Источник: [mpdecimal.c:299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-299) · [mpdecimal.h.in:697](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-697) · [Адаптер LMX: number.lm2:10932](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10932) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:10932](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10932)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_8f6cb5d4c8418cfc"></a>
## `mpd_isqnan`

qNaN

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `const: @mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

**Тип результата LMX:** `int`.

```c
int mpd_isqnan ( const mpd_t * dec )
```

**Нативный результат:** `int`.

**Форма вызова [`mpd_isqnan`](../number.lm2#L11037):**

```lm2
number\decimal\mpdecimal\isqnan(input_dec)
```

**Реализация C:** [mpdecimal.c:308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-308)

Источник: [mpdecimal.c:306](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-306) · [mpdecimal.h.in:698](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-698) · [Адаптер LMX: number.lm2:10932](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10932) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:10932](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10932)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_1a75c510f43ce698"></a>
## `mpd_isshared_data`

Данные десятичной дроби являются общими

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `const: @mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

**Тип результата LMX:** `int`.

```c
int mpd_isshared_data ( const mpd_t * dec )
```

**Нативный результат:** `int`.

**Форма вызова [`mpd_isshared_data`](../number.lm2#L11044):**

```lm2
number\decimal\mpdecimal\isshared_data(input_dec)
```

**Реализация C:** [mpdecimal.c:433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-433)

Источник: [mpdecimal.c:431](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-431) · [mpdecimal.h.in:724](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-724) · [Адаптер LMX: number.lm2:10932](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10932) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:10932](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10932)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_358fd1cd648c302d"></a>
## `mpd_issigned`

Подписано

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `const: @mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

**Тип результата LMX:** `int`.

```c
int mpd_issigned ( const mpd_t * dec )
```

**Нативный результат:** `int`.

**Форма вызова [`mpd_issigned`](../number.lm2#L11051):**

```lm2
number\decimal\mpdecimal\issigned(input_dec)
```

**Реализация C:** [mpdecimal.c:315](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-315)

Источник: [mpdecimal.c:313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-313) · [mpdecimal.h.in:699](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-699) · [Адаптер LMX: number.lm2:10932](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10932) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:10932](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10932)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_20e50fd967f98896"></a>
## `mpd_issnan`

sNaN

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `const: @mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

**Тип результата LMX:** `int`.

```c
int mpd_issnan ( const mpd_t * dec )
```

**Нативный результат:** `int`.

**Форма вызова [`mpd_issnan`](../number.lm2#L11058):**

```lm2
number\decimal\mpdecimal\issnan(input_dec)
```

**Реализация C:** [mpdecimal.c:322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-322)

Источник: [mpdecimal.c:320](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-320) · [mpdecimal.h.in:700](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-700) · [Адаптер LMX: number.lm2:10932](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10932) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:10932](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10932)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_5061a32c3bfa2262"></a>
## `mpd_isspecial`

Специальный

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `const: @mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

**Тип результата LMX:** `int`.

```c
int mpd_isspecial ( const mpd_t * dec )
```

**Нативный результат:** `int`.

**Форма вызова [`mpd_isspecial`](../number.lm2#L11065):**

```lm2
number\decimal\mpdecimal\isspecial(input_dec)
```

**Реализация C:** [mpdecimal.c:329](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-329)

Источник: [mpdecimal.c:327](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-327) · [mpdecimal.h.in:701](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-701) · [Адаптер LMX: number.lm2:10932](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10932) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:10932](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10932)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_bcc6e5530a67a0fb"></a>
## `mpd_isstatic`

Статическая десятичная дробь

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `const: @mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

**Тип результата LMX:** `int`.

```c
int mpd_isstatic ( const mpd_t * dec )
```

**Нативный результат:** `int`.

**Форма вызова [`mpd_isstatic`](../number.lm2#L11072):**

```lm2
number\decimal\mpdecimal\isstatic(input_dec)
```

**Реализация C:** [mpdecimal.c:412](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-412)

Источник: [mpdecimal.c:410](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-410) · [mpdecimal.h.in:721](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-721) · [Адаптер LMX: number.lm2:10932](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10932) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:10932](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10932)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_262d570a2a8963ff"></a>
## `mpd_isstatic_data`

Данные десятичной дроби являются статическими

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `const: @mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

**Тип результата LMX:** `int`.

```c
int mpd_isstatic_data ( const mpd_t * dec )
```

**Нативный результат:** `int`.

**Форма вызова [`mpd_isstatic_data`](../number.lm2#L11079):**

```lm2
number\decimal\mpdecimal\isstatic_data(input_dec)
```

**Реализация C:** [mpdecimal.c:426](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-426)

Источник: [mpdecimal.c:424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-424) · [mpdecimal.h.in:723](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-723) · [Адаптер LMX: number.lm2:10932](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10932) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:10932](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10932)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_e046a8b57bffed16"></a>
## `mpd_issubnormal`

Субнормальный

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `const: @mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `ctx` | `const: @mpd_context_t` | Контекст десятичной арифметики: точность, границы показателя степени, режим округления, перехватываемые состояния и флаги состояния. |

**Тип результата LMX:** `int`.

```c
int mpd_issubnormal ( const mpd_t * dec , const mpd_context_t * ctx )
```

**Нативный результат:** `int`.

**Форма вызова [`mpd_issubnormal`](../number.lm2#L7108):**

```lm2
number\decimal\mpdecimal\issubnormal(input_dec input_ctx)
```

**Реализация C:** [mpdecimal.c:360](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-360)

Источник: [mpdecimal.c:358](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-358) · [mpdecimal.h.in:706](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-706) · [Адаптер LMX: number.lm2:7089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7089) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [Адаптер LMX: number.lm2:7089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7089) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:7089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7089)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_e851652c9faba5b2"></a>
## `mpd_iszero`

Ноль

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `const: @mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

**Тип результата LMX:** `int`.

```c
int mpd_iszero ( const mpd_t * dec )
```

**Нативный результат:** `int`.

**Форма вызова [`mpd_iszero`](../number.lm2#L11086):**

```lm2
number\decimal\mpdecimal\iszero(input_dec)
```

**Реализация C:** [mpdecimal.c:336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-336)

Источник: [mpdecimal.c:334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-334) · [mpdecimal.h.in:702](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-702) · [Адаптер LMX: number.lm2:10932](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10932) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:10932](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10932)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_a8f774903c308497"></a>
## `mpd_iszerocoeff`

не определено для специальных номеров

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `const: @mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

**Тип результата LMX:** `int`.

```c
int mpd_iszerocoeff ( const mpd_t * dec )
```

**Нативный результат:** `int`.

**Форма вызова [`mpd_iszerocoeff`](../number.lm2#L11093):**

```lm2
number\decimal\mpdecimal\iszerocoeff(input_dec)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Проверка на ноль, если специальные предложения уже исключены

</details>

**Реализация C:** [mpdecimal.c:343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-343)

Источник: [mpdecimal.c:341](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-341) · [mpdecimal.h.in:703](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-703) · [Адаптер LMX: number.lm2:10932](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10932) · [mpdecimal.h.in:704](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-704) · [Адаптер LMX: number.lm2:10932](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10932) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:10932](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10932)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_9852f93ef4ffacc6"></a>
## `mpd_ln`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи натурального логарифма a. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Десятичный аргумент для вычисления натурального логарифма a. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_ln ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_ln`](../number.lm2#L9832):**

```lm2
number\decimal\mpdecimal\ln(input_result input_a input_ctx)
```

**Реализация C:** [mpsignal.c:708](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-708)

Источник: [mpdecimal.h.in:620](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-620) · [Адаптер LMX: number.lm2:9730](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9730) · [mpsignal.c:708](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-708) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:9730](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9730)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Показательная функция](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%BA%D0%B0%D0%B7%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_0592de724d7cafab"></a>
## `mpd_log10`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи десятичного логарифма a. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Десятичный аргумент для вычисления десятичного логарифма a. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_log10 ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_log10`](../number.lm2#L9841):**

```lm2
number\decimal\mpdecimal\log10(input_result input_a input_ctx)
```

**Реализация C:** [mpsignal.c:716](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-716)

Источник: [mpdecimal.h.in:621](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-621) · [Адаптер LMX: number.lm2:9730](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9730) · [mpsignal.c:716](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-716) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:9730](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9730)

**По теме:** [DevDocs: log10 (связанная операция C)](https://devdocs.io/c/numeric/math/log10) · [Википедия: Показательная функция](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%BA%D0%B0%D0%B7%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_6056ebc35b53b4b3"></a>
## `mpd_logb`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи скорректированного десятичного показателя a в виде десятичного числа. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Десятичный аргумент для вычисления скорректированного десятичного показателя a в виде десятичного числа. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_logb ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_logb`](../number.lm2#L9850):**

```lm2
number\decimal\mpdecimal\logb(input_result input_a input_ctx)
```

**Реализация C:** [mpsignal.c:382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-382)

Источник: [mpdecimal.h.in:588](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-588) · [Адаптер LMX: number.lm2:9730](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9730) · [mpsignal.c:382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-382) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:9730](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9730)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_acb9bf6efca24a86"></a>
## `mpd_lsd`

младшая значащая цифра слова

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `word` | `mpd_uint_t` | Внутреннее слово коэффициента для проверки чётности, крайней десятичной цифры либо числа цифр. † |

**Тип результата LMX:** `mpd_uint_t`.

```c
mpd_uint_t mpd_lsd ( mpd_uint_t word )
```

**Нативный результат:** `mpd_uint_t`.

**Форма вызова [`mpd_lsd`](../number.lm2#L10747):**

```lm2
number\decimal\mpdecimal\lsd(input_word)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Младшая значащая цифра слова

</details>

**Реализация C:** [mpdecimal.c:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-240)

Источник: [mpdecimal.c:238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-238) · [mpdecimal.h.in:685](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-685) · [Адаптер LMX: number.lm2:10740](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10740) · [mpdecimal.h.in:686](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-686) · [Адаптер LMX: number.lm2:10740](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10740)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_e760e0d7a553359f"></a>
## `mpd_lsnprint_flags`

условия печати в buffer в виде списка

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@char` | Буфер для текстового списка имён десятичных состояний. † |
| `nmemb` | `int` | Вместимость выходного буфера описания состояний в символах. † |
| `flags` | `uint32_t` | Битовая маска состояний, имена включённых битов которой выводятся. † |
| `flag_string` | `const: @[]@char` | Таблица имён битов десятичных состояний либо сигналов. † |

**Тип результата LMX:** `int`.

```c
int mpd_lsnprint_flags ( char * dest , int nmemb , uint32_t flags , const char * flag_string [ ] )
```

**Нативный результат:** `int`.

**Форма вызова [`mpd_lsnprint_flags`](../number.lm2#L6997):**

```lm2
number\decimal\mpdecimal\lsnprint_flags(input_dest input_nmemb input_flags input_flag_string)
```

**Реализация C:** [io.c:1503](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=ru#line-1503)

Источник: [io.c:1501](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=ru#line-1501) · [mpdecimal.h.in:382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-382) · [Адаптер LMX: number.lm2:6985](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6985)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_36313788b7d65c73"></a>
## `mpd_lsnprint_signals`

вывести сигналы в buffer в виде списка

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@char` | Буфер для текстового списка имён десятичных состояний. † |
| `nmemb` | `int` | Вместимость выходного буфера описания состояний в символах. † |
| `flags` | `uint32_t` | Битовая маска состояний, имена включённых битов которой выводятся. † |
| `signal_string` | `const: @[]@char` | Таблица имён битов десятичных состояний либо сигналов. † |

**Тип результата LMX:** `int`.

```c
int mpd_lsnprint_signals ( char * dest , int nmemb , uint32_t flags , const char * signal_string [ ] )
```

**Нативный результат:** `int`.

**Форма вызова [`mpd_lsnprint_signals`](../number.lm2#L7013):**

```lm2
number\decimal\mpdecimal\lsnprint_signals(input_dest input_nmemb input_flags input_signal_string)
```

**Реализация C:** [io.c:1539](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=ru#line-1539)

Источник: [io.c:1537](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=ru#line-1537) · [mpdecimal.h.in:383](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-383) · [Адаптер LMX: number.lm2:7001](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7001)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_93d79bb5ae1d6dfb"></a>
## `mpd_max`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи большего из a и b. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Первое сравниваемое десятичное число. |
| `b` | `const: @mpd_t` | [in] Второе сравниваемое десятичное число. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_max ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_max`](../number.lm2#L9540):**

```lm2
number\decimal\mpdecimal\max(input_result input_a input_b input_ctx)
```

**Реализация C:** [mpsignal.c:724](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-724)

Источник: [mpdecimal.h.in:622](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-622) · [Адаптер LMX: number.lm2:9494](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9494) · [mpsignal.c:724](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-724) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:9494](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9494)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_a91ab4677f5752cc"></a>
## `mpd_max_mag`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи выбранного значения с большей абсолютной величиной. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Первое число, сравниваемое по абсолютной величине. |
| `b` | `const: @mpd_t` | [in] Второе число, сравниваемое по абсолютной величине. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_max_mag ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_max_mag`](../number.lm2#L9550):**

```lm2
number\decimal\mpdecimal\max_mag(input_result input_a input_b input_ctx)
```

**Реализация C:** [mpsignal.c:732](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-732)

Источник: [mpdecimal.h.in:623](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-623) · [Адаптер LMX: number.lm2:9494](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9494) · [mpsignal.c:732](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-732) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:9494](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9494)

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

**Форма вызова [`mpd_maxcoeff`](../number.lm2#L10237):**

```lm2
number\decimal\mpdecimal\maxcoeff(input_result input_ctx)
```

**Реализация C:** [mpsignal.c:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-126)

Источник: [mpdecimal.h.in:559](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-559) · [Адаптер LMX: number.lm2:10221](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10221) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [Адаптер LMX: number.lm2:10221](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10221) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:10221](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10221)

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

**Форма вызова [`mpd_maxcontext`](../number.lm2#L11184):**

```lm2
number\decimal\mpdecimal\maxcontext(input_ctx)
```

**Реализация C:** [context.c:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=ru#line-86)

Источник: [mpdecimal.h.in:271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-271) · [Адаптер LMX: number.lm2:11167](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-11167) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [Адаптер LMX: number.lm2:11167](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-11167)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_02d329312e25acd8"></a>
## `mpd_min`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи меньшего из a и b. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Первое сравниваемое десятичное число. |
| `b` | `const: @mpd_t` | [in] Второе сравниваемое десятичное число. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_min ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_min`](../number.lm2#L9560):**

```lm2
number\decimal\mpdecimal\min(input_result input_a input_b input_ctx)
```

**Реализация C:** [mpsignal.c:740](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-740)

Источник: [mpdecimal.h.in:624](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-624) · [Адаптер LMX: number.lm2:9494](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9494) · [mpsignal.c:740](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-740) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:9494](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9494)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_f4a3d6c350632d60"></a>
## `mpd_min_mag`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи выбранного значения с меньшей абсолютной величиной. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Первое число, сравниваемое по абсолютной величине. |
| `b` | `const: @mpd_t` | [in] Второе число, сравниваемое по абсолютной величине. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_min_mag ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_min_mag`](../number.lm2#L9570):**

```lm2
number\decimal\mpdecimal\min_mag(input_result input_a input_b input_ctx)
```

**Реализация C:** [mpsignal.c:748](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-748)

Источник: [mpdecimal.h.in:625](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-625) · [Адаптер LMX: number.lm2:9494](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9494) · [mpsignal.c:748](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-748) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:9494](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9494)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_992d33353bcc8903"></a>
## `mpd_minalloc`

Уменьшите размер memory для коэффициента до MPD_MINALLOC. Теоретически, realloc может дать сбой даже при уменьшении размера memory. Но в этом случае старая область memory всегда достаточно велика, поэтому проверка MPD_Malloc_error не является обязательной.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

```c
void mpd_minalloc ( mpd_t * result )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_minalloc`](../number.lm2#L11225):**

```lm2
number\decimal\mpdecimal\minalloc(input_result)
```

**Реализация C:** [mpdecimal.c:572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-572)

Источник: [mpdecimal.c:565](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-565) · [mpdecimal.h.in:793](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-793) · [Адаптер LMX: number.lm2:11210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-11210) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:11210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-11210)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_ee73ef4823f9361a"></a>
## `mpd_minus`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи числа с противоположным знаком к a. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Десятичный аргумент для вычисления числа с противоположным знаком к a. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_minus ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_minus`](../number.lm2#L9859):**

```lm2
number\decimal\mpdecimal\minus(input_result input_a input_ctx)
```

**Реализация C:** [mpsignal.c:756](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-756)

Источник: [mpdecimal.h.in:626](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-626) · [Адаптер LMX: number.lm2:9730](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9730) · [mpsignal.c:756](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-756) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:9730](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9730)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_751febe7d1019078"></a>
## `mpd_msd`

самая значащая цифра слова

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `word` | `mpd_uint_t` | Внутреннее слово коэффициента для проверки чётности, крайней десятичной цифры либо числа цифр. † |

**Тип результата LMX:** `mpd_uint_t`.

```c
mpd_uint_t mpd_msd ( mpd_uint_t word )
```

**Нативный результат:** `mpd_uint_t`.

**Форма вызова [`mpd_msd`](../number.lm2#L10754):**

```lm2
number\decimal\mpdecimal\msd(input_word)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Самая значащая цифра слова

</details>

**Реализация C:** [mpdecimal.c:230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-230)

Источник: [mpdecimal.c:228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-228) · [mpdecimal.h.in:683](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-683) · [Адаптер LMX: number.lm2:10740](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10740) · [mpdecimal.h.in:684](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-684) · [Адаптер LMX: number.lm2:10740](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10740)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_e04b279200f89c9e"></a>
## `mpd_msword`

Самое значимое слово

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `const: @mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

**Тип результата LMX:** `mpd_uint_t`.

```c
mpd_uint_t mpd_msword ( const mpd_t * dec )
```

**Нативный результат:** `mpd_uint_t`.

**Форма вызова [`mpd_msword`](../number.lm2#L11122):**

```lm2
number\decimal\mpdecimal\msword(input_dec)
```

**Реализация C:** [mpdecimal.c:222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-222)

Источник: [mpdecimal.c:220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-220) · [mpdecimal.h.in:681](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-681) · [Адаптер LMX: number.lm2:11115](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-11115) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:11115](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-11115)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_658171793694bd94"></a>
## `mpd_mul`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект, в который записывается a * b с округлением по ctx. Нужна память десятичного объекта, например полученного от mpd_qnew или mpd_new; прежнее числовое значение этого объекта не участвует в операции. |
| `a` | `const: @mpd_t` | [in] Первый десятичный множитель. |
| `b` | `const: @mpd_t` | [in] Второй десятичный множитель. |
| `ctx` | `@mpd_context_t` | [in,out] Настройки точности, границ показателя, округления и clamp. Операция также добавляет флаги возникших состояний в ctx.status и вызывает обработчик для состояний, выбранных в ctx.traps. |

```c
void mpd_mul ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_mul`](../number.lm2#L9582):**

```lm2
number\decimal\mpdecimal\mul(input_result input_a input_b input_ctx)
```

**Реализация C:** [mpsignal.c:764](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-764)

Источник: [mpdecimal.h.in:627](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-627) · [Адаптер LMX: number.lm2:9494](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9494) · [mpsignal.c:763](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-763) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [Адаптер LMX: number.lm2:9494](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9494) · [context.c:277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=ru#line-277) · [mpalloc.c:180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpalloc.c&lang=ru#line-180)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_7d4fbb46411386b2"></a>
## `mpd_mul_i32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a * b. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Первый множитель. |
| `b` | `int32_t` | [in] Второй множитель. Этот вариант принимает b как нативное целое и преобразует его в десятичное число для вычисления. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_mul_i32 ( mpd_t * result , const mpd_t * a , int32_t b , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_mul_i32`](../number.lm2#L8146):**

```lm2
number\decimal\mpdecimal\mul_i32(input_result input_a input_b input_ctx)
```

**Реализация C:** [mpsignal.c:780](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-780)

Источник: [mpdecimal.h.in:629](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-629) · [Адаптер LMX: number.lm2:8111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8111) · [mpsignal.c:780](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-780) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:8111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8111)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_6dfc76af2e264aa9"></a>
## `mpd_mul_i64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a * b. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Первый множитель. |
| `b` | `int64_t` | [in] Второй множитель. Этот вариант принимает b как нативное целое и преобразует его в десятичное число для вычисления. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_mul_i64 ( mpd_t * result , const mpd_t * a , int64_t b , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_mul_i64`](../number.lm2#L8261):**

```lm2
number\decimal\mpdecimal\mul_i64(input_result input_a input_b input_ctx)
```

**Реализация C:** [mpsignal.c:789](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-789)

Источник: [mpdecimal.h.in:657](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-657) · [Адаптер LMX: number.lm2:8226](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8226) · [mpsignal.c:789](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-789) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:8226](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8226)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_7163c5353185566f"></a>
## `mpd_mul_ssize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a * b. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Первый множитель. |
| `b` | `mpd_ssize_t` | [in] Второй множитель. Этот вариант принимает b как нативное целое и преобразует его в десятичное число для вычисления. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_mul_ssize ( mpd_t * result , const mpd_t * a , mpd_ssize_t b , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_mul_ssize`](../number.lm2#L8435):**

```lm2
number\decimal\mpdecimal\mul_ssize(input_result input_a input_b input_ctx)
```

**Реализация C:** [mpsignal.c:772](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-772)

Источник: [mpdecimal.h.in:628](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-628) · [Адаптер LMX: number.lm2:8400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8400) · [mpsignal.c:772](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-772) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:8400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8400)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_1b7c6b1492f30dbf"></a>
## `mpd_mul_u32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a * b. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Первый множитель. |
| `b` | `uint32_t` | [in] Второй множитель. Этот вариант принимает b как нативное целое и преобразует его в десятичное число для вычисления. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_mul_u32 ( mpd_t * result , const mpd_t * a , uint32_t b , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_mul_u32`](../number.lm2#L10073):**

```lm2
number\decimal\mpdecimal\mul_u32(input_result input_a input_b input_ctx)
```

**Реализация C:** [mpsignal.c:806](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-806)

Источник: [mpdecimal.h.in:631](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-631) · [Адаптер LMX: number.lm2:10038](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10038) · [mpsignal.c:806](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-806) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:10038](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10038)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_93dce99ed77f0eba"></a>
## `mpd_mul_u64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a * b. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Первый множитель. |
| `b` | `uint64_t` | [in] Второй множитель. Этот вариант принимает b как нативное целое и преобразует его в десятичное число для вычисления. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_mul_u64 ( mpd_t * result , const mpd_t * a , uint64_t b , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_mul_u64`](../number.lm2#L10188):**

```lm2
number\decimal\mpdecimal\mul_u64(input_result input_a input_b input_ctx)
```

**Реализация C:** [mpsignal.c:815](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-815)

Источник: [mpdecimal.h.in:658](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-658) · [Адаптер LMX: number.lm2:10153](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10153) · [mpsignal.c:815](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-815) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:10153](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10153)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_8fddc64a4c26fa30"></a>
## `mpd_mul_uint`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a * b. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Первый множитель. |
| `b` | `mpd_uint_t` | [in] Второй множитель. Этот вариант принимает b как нативное целое и преобразует его в десятичное число для вычисления. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_mul_uint ( mpd_t * result , const mpd_t * a , mpd_uint_t b , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_mul_uint`](../number.lm2#L8655):**

```lm2
number\decimal\mpdecimal\mul_uint(input_result input_a input_b input_ctx)
```

**Реализация C:** [mpsignal.c:798](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-798)

Источник: [mpdecimal.h.in:630](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-630) · [Адаптер LMX: number.lm2:8620](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8620) · [mpsignal.c:798](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-798) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:8620](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8620)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_a5ecc508be7676bd"></a>
## `mpd_new`

Выделите новую десятичную дробь. Вызывающий абонент может проверить NULL или MPD_Malloc_error. Вызывается при ошибке.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@mpd_context_t` | Контекст десятичной арифметики: точность, границы показателя степени, режим округления, перехватываемые состояния и флаги состояния. |

**Тип результата LMX:** `@mpd_t`.

```c
mpd_t * mpd_new ( mpd_context_t * ctx )
```

**Нативный результат:** `mpd_t *`.

**Форма вызова [`mpd_new`](../number.lm2#L11163):**

```lm2
number\decimal\mpdecimal\new(input_ctx)
```

**Реализация C:** [mpalloc.c:189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpalloc.c&lang=ru#line-189)

Источник: [mpalloc.c:186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpalloc.c&lang=ru#line-186) · [mpdecimal.h.in:786](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-786) · [Адаптер LMX: number.lm2:11156](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-11156) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [Адаптер LMX: number.lm2:11156](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-11156)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_6ac4f06f9d02a7f7"></a>
## `mpd_next_minus`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи наибольшего представимого десятичного числа, меньшего a. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Десятичный аргумент для вычисления наибольшего представимого десятичного числа, меньшего a. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_next_minus ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_next_minus`](../number.lm2#L9868):**

```lm2
number\decimal\mpdecimal\next_minus(input_result input_a input_ctx)
```

**Реализация C:** [mpsignal.c:824](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-824)

Источник: [mpdecimal.h.in:632](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-632) · [Адаптер LMX: number.lm2:9730](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9730) · [mpsignal.c:824](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-824) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:9730](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9730)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_0d6b603ec2cf368e"></a>
## `mpd_next_plus`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи наименьшего представимого десятичного числа, большего a. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Десятичный аргумент для вычисления наименьшего представимого десятичного числа, большего a. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_next_plus ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_next_plus`](../number.lm2#L9877):**

```lm2
number\decimal\mpdecimal\next_plus(input_result input_a input_ctx)
```

**Реализация C:** [mpsignal.c:832](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-832)

Источник: [mpdecimal.h.in:633](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-633) · [Адаптер LMX: number.lm2:9730](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9730) · [mpsignal.c:832](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-832) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:9730](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9730)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_d674b8be1dd7f132"></a>
## `mpd_next_toward`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи следующего представимого десятичного числа от a в направлении b. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Исходное десятичное число. |
| `b` | `const: @mpd_t` | [in] Целевое число, задающее направление шага среди представимых чисел. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_next_toward ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_next_toward`](../number.lm2#L9592):**

```lm2
number\decimal\mpdecimal\next_toward(input_result input_a input_b input_ctx)
```

**Реализация C:** [mpsignal.c:840](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-840)

Источник: [mpdecimal.h.in:634](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-634) · [Адаптер LMX: number.lm2:9494](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9494) · [mpsignal.c:840](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-840) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:9494](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9494)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_1bc23dd33b6e319e"></a>
## `mpd_or`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи поцифрового логического OR над a и b. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Первый логический десятичный операнд: неотрицательный, с нулевым показателем и цифрами коэффициента 0 или 1. |
| `b` | `const: @mpd_t` | [in] Второй логический десятичный операнд: неотрицательный, с нулевым показателем и цифрами коэффициента 0 или 1. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_or ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_or`](../number.lm2#L9604):**

```lm2
number\decimal\mpdecimal\or(input_result input_a input_b input_ctx)
```

**Реализация C:** [mpsignal.c:390](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-390)

Источник: [mpdecimal.h.in:589](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-589) · [Адаптер LMX: number.lm2:9494](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9494) · [mpsignal.c:390](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-390) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:9494](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9494)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_a808ad21e2c84351"></a>
## `mpd_parse_fmt_str`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `spec` | `@mpd_spec_t` | Настройки форматирования десятичного числа: ширина поля, точность, форма записи, выравнивание, знак и разделители разрядов. |
| `fmt` | `const: @char` | Спецификация формата для разбора в дескриптор форматирования десятичного числа. † |
| `caps` | `int` | Начальное предпочтение прописных или строчных букв при форматировании. † |

**Тип результата LMX:** `int`.

```c
int mpd_parse_fmt_str ( mpd_spec_t * spec , const char * fmt , int caps )
```

**Нативный результат:** `int`.

**Форма вызова [`mpd_parse_fmt_str`](../number.lm2#L7501):**

```lm2
number\decimal\mpdecimal\parse_fmt_str(input_spec input_fmt input_caps)
```

**Реализация C:** [io.c:790](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=ru#line-790)

Источник: [mpdecimal.h.in:373](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-373) · [Адаптер LMX: number.lm2:7491](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7491) · [mpdecimal.h.in:354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-354) · [Адаптер LMX: number.lm2:7491](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7491)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Экспоненциальная запись](https://ru.wikipedia.org/wiki/%D0%AD%D0%BA%D1%81%D0%BF%D0%BE%D0%BD%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_3cf0f91b99ff1b71"></a>
## `mpd_plus`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a с округлением по контексту. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Десятичный аргумент для вычисления a с округлением по контексту. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_plus ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_plus`](../number.lm2#L9886):**

```lm2
number\decimal\mpdecimal\plus(input_result input_a input_ctx)
```

**Реализация C:** [mpsignal.c:848](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-848)

Источник: [mpdecimal.h.in:635](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-635) · [Адаптер LMX: number.lm2:9730](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9730) · [mpsignal.c:848](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-848) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:9730](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9730)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_0ef0772c3b4bcb54"></a>
## `mpd_pow`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи base в степени exp. Хранимое числовое значение заменяется результатом. |
| `base` | `const: @mpd_t` | [in] Десятичное основание степени. |
| `exp` | `const: @mpd_t` | [in] Десятичный показатель степени. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_pow ( mpd_t * result , const mpd_t * base , const mpd_t * exp , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_pow`](../number.lm2#L9689):**

```lm2
number\decimal\mpdecimal\pow(input_result input_base input_exp input_ctx)
```

**Реализация C:** [mpsignal.c:856](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-856)

Источник: [mpdecimal.h.in:636](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-636) · [Адаптер LMX: number.lm2:9677](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9677) · [mpsignal.c:856](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-856) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:9677](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9677)

**По теме:** [DevDocs: pow (связанная операция C)](https://devdocs.io/c/numeric/math/pow) · [Википедия: Возведение в степень](https://ru.wikipedia.org/wiki/%D0%92%D0%BE%D0%B7%D0%B2%D0%B5%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5_%D0%B2_%D1%81%D1%82%D0%B5%D0%BF%D0%B5%D0%BD%D1%8C) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_cec3100ecd97d96f"></a>
## `mpd_powmod`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи base в степени exp по модулю mod. Хранимое числовое значение заменяется результатом. |
| `base` | `const: @mpd_t` | [in] Десятичное основание степени. |
| `exp` | `const: @mpd_t` | [in] Десятичный показатель степени. |
| `mod` | `const: @mpd_t` | [in] Модуль, по которому сокращается результат степени; операнды модульной степени должны иметь целые значения. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_powmod ( mpd_t * result , const mpd_t * base , const mpd_t * exp , const mpd_t * mod , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_powmod`](../number.lm2#L9391):**

```lm2
number\decimal\mpdecimal\powmod(input_result input_base input_exp input_mod input_ctx)
```

**Реализация C:** [mpsignal.c:864](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-864)

Источник: [mpdecimal.h.in:637](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-637) · [Адаптер LMX: number.lm2:9376](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9376) · [mpsignal.c:864](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-864) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:9376](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9376)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Возведение в степень](https://ru.wikipedia.org/wiki/%D0%92%D0%BE%D0%B7%D0%B2%D0%B5%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5_%D0%B2_%D1%81%D1%82%D0%B5%D0%BF%D0%B5%D0%BD%D1%8C) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_8aadd68b829eada2"></a>
## `mpd_print`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `const: @mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

```c
void mpd_print ( const mpd_t * dec )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_print`](../number.lm2#L11142):**

```lm2
number\decimal\mpdecimal\print(input_dec)
```

**Реализация C:** [io.c:1598](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=ru#line-1598)

Источник: [mpdecimal.h.in:387](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-387) · [Адаптер LMX: number.lm2:11137](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-11137) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:11137](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-11137)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_b99290af41e6056e"></a>
## `mpd_qabs`

Абсолютное значение А. Если a отрицательно, результат такой же, как и результат операции минус. В противном случае результат является результатом операции плюс.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи модуля a. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Десятичный аргумент для вычисления модуля a. |
| `ctx` | `const: @mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qabs ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_qabs`](../number.lm2#L8706):**

```lm2
number\decimal\mpdecimal\qabs(input_result input_a input_ctx input_status)
```

**Реализация C:** [mpdecimal.c:3291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3291)

Источник: [mpdecimal.c:3285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3285) · [mpdecimal.h.in:474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-474) · [Адаптер LMX: number.lm2:8691](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8691) · [mpdecimal.c:3291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3291) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:8691](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8691)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_71229a12ce10b866"></a>
## `mpd_qabs_uint`

То же, что и выше, но получает абсолютное значение, т. е. знак игнорируется.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `const: @mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `status` | `@uint32_t` | Накопитель битовых флагов, в который побитовым OR добавляются состояния арифметики, преобразования или выделения памяти. † |

**Тип результата LMX:** `mpd_uint_t`.

```c
mpd_uint_t mpd_qabs_uint ( const mpd_t * dec , uint32_t * status )
```

**Нативный результат:** `mpd_uint_t`.

**Форма вызова [`mpd_qabs_uint`](../number.lm2#L7311):**

```lm2
number\decimal\mpdecimal\qabs_uint(input_dec input_status)
```

**Реализация C:** [mpdecimal.c:1405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1405)

Источник: [mpdecimal.c:1403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1403) · [mpdecimal.h.in:422](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-422) · [Адаптер LMX: number.lm2:7301](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7301) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:7301](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7301)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_b79dfc9443157755"></a>
## `mpd_qadd`

Добавьте а и б.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект, в который записывается a + b с округлением по ctx. Нужна память десятичного объекта, например полученного от mpd_qnew или mpd_new; прежнее числовое значение этого объекта не участвует в операции. |
| `a` | `const: @mpd_t` | [in] Первое десятичное слагаемое. |
| `b` | `const: @mpd_t` | [in] Второе десятичное слагаемое. |
| `ctx` | `const: @mpd_context_t` | [in] Настройки вычисления результата: десятичная точность, границы показателя степени, режим округления и clamp. Эта quiet-операция сообщает новые состояния через status. |
| `status` | `@uint32_t` | [in,out] Накопитель флагов состояний, возникших при вычислении, например округления, неточного результата или деления на ноль. Новые биты добавляются побитовым OR; начальное значение 0 позволяет получить состояния только этого вызова. |

```c
void mpd_qadd ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_qadd`](../number.lm2#L9088):**

```lm2
number\decimal\mpdecimal\qadd(input_result input_a input_b input_ctx input_status)
```

**Реализация C:** [mpdecimal.c:3493](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3493)

Источник: [mpdecimal.c:3491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3491) · [mpdecimal.h.in:488](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-488) · [Адаптер LMX: number.lm2:9070](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9070) · [mpdecimal.c:3492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3492) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [Адаптер LMX: number.lm2:9070](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9070) · [mpalloc.c:180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpalloc.c&lang=ru#line-180) · [mpdecimal.h.in:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-216) · [Адаптер LMX: number.lm2:9070](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9070)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_606e3e1110cf4caa"></a>
## `mpd_qadd_i32`

Добавьте десятичную дробь и int32_t.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a + b. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Первое слагаемое. |
| `b` | `int32_t` | [in] Второе слагаемое. Этот вариант принимает b как нативное целое и преобразует его в десятичное число для вычисления. |
| `ctx` | `const: @mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qadd_i32 ( mpd_t * result , const mpd_t * a , int32_t b , const mpd_context_t * ctx , uint32_t * status )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_qadd_i32`](../number.lm2#L8065):**

```lm2
number\decimal\mpdecimal\qadd_i32(input_result input_a input_b input_ctx input_status)
```

**Реализация C:** [mpdecimal.c:3611](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3611)

Источник: [mpdecimal.c:3609](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3609) · [mpdecimal.h.in:490](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-490) · [Адаптер LMX: number.lm2:8048](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8048) · [mpdecimal.c:3611](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3611) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:8048](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8048)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_883b11bcdea005c4"></a>
## `mpd_qadd_i64`

Добавьте десятичную дробь и int64_t.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a + b. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Первое слагаемое. |
| `b` | `int64_t` | [in] Второе слагаемое. Этот вариант принимает b как нативное целое и преобразует его в десятичное число для вычисления. |
| `ctx` | `const: @mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qadd_i64 ( mpd_t * result , const mpd_t * a , int64_t b , const mpd_context_t * ctx , uint32_t * status )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_qadd_i64`](../number.lm2#L8179):**

```lm2
number\decimal\mpdecimal\qadd_i64(input_result input_a input_b input_ctx input_status)
```

**Реализация C — варианты исходников:** [mpdecimal.c:3628](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3628) · [mpdecimal.c:3644](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3644)

Источник: [mpdecimal.c:3626](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3626) · [mpdecimal.h.in:522](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-522) · [Адаптер LMX: number.lm2:8162](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8162) · [mpdecimal.c:3628](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3628) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:8162](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8162)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_e0f96347066959b0"></a>
## `mpd_qadd_ssize`

Добавьте десятичную дробь и mpd_ssize_t.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a + b. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Первое слагаемое. |
| `b` | `mpd_ssize_t` | [in] Второе слагаемое. Этот вариант принимает b как нативное целое и преобразует его в десятичное число для вычисления. |
| `ctx` | `const: @mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qadd_ssize ( mpd_t * result , const mpd_t * a , mpd_ssize_t b , const mpd_context_t * ctx , uint32_t * status )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_qadd_ssize`](../number.lm2#L8294):**

```lm2
number\decimal\mpdecimal\qadd_ssize(input_result input_a input_b input_ctx input_status)
```

**Реализация C:** [mpdecimal.c:3555](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3555)

Источник: [mpdecimal.c:3553](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3553) · [mpdecimal.h.in:489](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-489) · [Адаптер LMX: number.lm2:8277](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8277) · [mpdecimal.c:3555](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3555) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:8277](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8277)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_ddd8e28f7c76f34b"></a>
## `mpd_qadd_u32`

Добавьте десятичную дробь и uint32_t.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a + b. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Первое слагаемое. |
| `b` | `uint32_t` | [in] Второе слагаемое. Этот вариант принимает b как нативное целое и преобразует его в десятичное число для вычисления. |
| `ctx` | `const: @mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qadd_u32 ( mpd_t * result , const mpd_t * a , uint32_t b , const mpd_context_t * ctx , uint32_t * status )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_qadd_u32`](../number.lm2#L9992):**

```lm2
number\decimal\mpdecimal\qadd_u32(input_result input_a input_b input_ctx input_status)
```

**Реализация C:** [mpdecimal.c:3619](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3619)

Источник: [mpdecimal.c:3617](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3617) · [mpdecimal.h.in:492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-492) · [Адаптер LMX: number.lm2:9975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9975) · [mpdecimal.c:3619](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3619) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:9975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9975)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_3ca6baf373ac8d93"></a>
## `mpd_qadd_u64`

Добавьте десятичную дробь и uint64_t.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a + b. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Первое слагаемое. |
| `b` | `uint64_t` | [in] Второе слагаемое. Этот вариант принимает b как нативное целое и преобразует его в десятичное число для вычисления. |
| `ctx` | `const: @mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qadd_u64 ( mpd_t * result , const mpd_t * a , uint64_t b , const mpd_context_t * ctx , uint32_t * status )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_qadd_u64`](../number.lm2#L10106):**

```lm2
number\decimal\mpdecimal\qadd_u64(input_result input_a input_b input_ctx input_status)
```

**Реализация C — варианты исходников:** [mpdecimal.c:3636](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3636) · [mpdecimal.c:3658](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3658)

Источник: [mpdecimal.c:3634](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3634) · [mpdecimal.h.in:523](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-523) · [Адаптер LMX: number.lm2:10089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10089) · [mpdecimal.c:3636](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3636) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:10089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10089)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_b0dfb4fa5a0cb834"></a>
## `mpd_qadd_uint`

Добавьте десятичную дробь и mpd_uint_t.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a + b. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Первое слагаемое. |
| `b` | `mpd_uint_t` | [in] Второе слагаемое. Этот вариант принимает b как нативное целое и преобразует его в десятичное число для вычисления. |
| `ctx` | `const: @mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qadd_uint ( mpd_t * result , const mpd_t * a , mpd_uint_t b , const mpd_context_t * ctx , uint32_t * status )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_qadd_uint`](../number.lm2#L8573):**

```lm2
number\decimal\mpdecimal\qadd_uint(input_result input_a input_b input_ctx input_status)
```

**Реализация C:** [mpdecimal.c:3569](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3569)

Источник: [mpdecimal.c:3567](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3567) · [mpdecimal.h.in:491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-491) · [Адаптер LMX: number.lm2:8556](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8556) · [mpdecimal.c:3569](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3569) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:8556](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8556)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_4f79ca6e450aac40"></a>
## `mpd_qand`

Логическое И

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи поцифрового логического AND над a и b. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Первый логический десятичный операнд: неотрицательный, с нулевым показателем и цифрами коэффициента 0 или 1. |
| `b` | `const: @mpd_t` | [in] Второй логический десятичный операнд: неотрицательный, с нулевым показателем и цифрами коэффициента 0 или 1. |
| `ctx` | `const: @mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qand ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_qand`](../number.lm2#L9103):**

```lm2
number\decimal\mpdecimal\qand(input_result input_a input_b input_ctx input_status)
```

**Реализация C:** [mpdecimal.c:2679](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2679)

Источник: [mpdecimal.c:2677](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2677) · [mpdecimal.h.in:445](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-445) · [Адаптер LMX: number.lm2:9070](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9070) · [mpdecimal.c:2679](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2679) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:9070](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9070)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_e5c59dd6791dd0ee"></a>
## `mpd_qceil`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи наименьшего целого значения, не меньшего a. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Десятичный аргумент для вычисления наименьшего целого значения, не меньшего a. |
| `ctx` | `const: @mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qceil ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_qceil`](../number.lm2#L8717):**

```lm2
number\decimal\mpdecimal\qceil(input_result input_a input_ctx input_status)
```

**Реализация C:** [mpdecimal.c:7519](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-7519)

Источник: [mpdecimal.h.in:472](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-472) · [Адаптер LMX: number.lm2:8691](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8691) · [mpdecimal.c:7519](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-7519) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:8691](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8691)

**По теме:** [DevDocs: ceil (связанная операция C)](https://devdocs.io/c/numeric/math/ceil) · [Википедия: Округление](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D1%80%D1%83%D0%B3%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_670008978d38ee2a"></a>
## `mpd_qcheck_nan`

тихие function

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `nanresult` | `@mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `a` | `const: @mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `ctx` | `const: @mpd_context_t` | Контекст десятичной арифметики: точность, границы показателя степени, режим округления, перехватываемые состояния и флаги состояния. |
| `status` | `@uint32_t` | Накопитель битовых флагов, в который побитовым OR добавляются состояния арифметики, преобразования или выделения памяти. † |

**Тип результата LMX:** `int`.

```c
int mpd_qcheck_nan ( mpd_t * nanresult , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

**Нативный результат:** `int`.

**Форма вызова [`mpd_qcheck_nan`](../number.lm2#L8687):**

```lm2
number\decimal\mpdecimal\qcheck_nan(input_nanresult input_a input_ctx input_status)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Проверьте, является ли операнд NaN, скопируйте его в результат и верните 1, если это так. Копирование может завершиться неудачей, поскольку NaN могут иметь payload, которая не помещается в MPD_MINALLOC.

</details>

**Реализация C:** [mpdecimal.c:1622](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1622)

Источник: [mpdecimal.c:1616](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1616) · [mpdecimal.h.in:431](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-431) · [Адаптер LMX: number.lm2:8671](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8671) · [mpdecimal.h.in:432](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-432) · [Адаптер LMX: number.lm2:8671](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8671) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:8671](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8671) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [Адаптер LMX: number.lm2:8671](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8671)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_bcc60070c8ec89c0"></a>
## `mpd_qcheck_nans`

Проверьте, является ли какой-либо операнд NaN, скопируйте его в результат и верните 1, если это так. Копирование может завершиться неудачей, поскольку NaN могут иметь payload, которая не помещается в MPD_MINALLOC.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `nanresult` | `@mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `a` | `const: @mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `b` | `const: @mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `ctx` | `const: @mpd_context_t` | Контекст десятичной арифметики: точность, границы показателя степени, режим округления, перехватываемые состояния и флаги состояния. |
| `status` | `@uint32_t` | Накопитель битовых флагов, в который побитовым OR добавляются состояния арифметики, преобразования или выделения памяти. † |

**Тип результата LMX:** `int`.

```c
int mpd_qcheck_nans ( mpd_t * nanresult , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

**Нативный результат:** `int`.

**Форма вызова [`mpd_qcheck_nans`](../number.lm2#L8961):**

```lm2
number\decimal\mpdecimal\qcheck_nans(input_nanresult input_a input_b input_ctx input_status)
```

**Реализация C:** [mpdecimal.c:1641](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1641)

Источник: [mpdecimal.c:1635](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1635) · [mpdecimal.h.in:433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-433) · [Адаптер LMX: number.lm2:8941](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8941) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:8941](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8941) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [Адаптер LMX: number.lm2:8941](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8941)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_020356dd5cf38d5f"></a>
## `mpd_qcmp`

Сравните два значения и верните integer результат.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `b` | `const: @mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `status` | `@uint32_t` | Накопитель битовых флагов, в который побитовым OR добавляются состояния арифметики, преобразования или выделения памяти. † |

**Тип результата LMX:** `int`.

```c
int mpd_qcmp ( const mpd_t * a , const mpd_t * b , uint32_t * status )
```

**Нативный результат:** `int`.

**Форма вызова [`mpd_qcmp`](../number.lm2#L7165):**

```lm2
number\decimal\mpdecimal\qcmp(input_a input_b input_status)
```

**Реализация C:** [mpdecimal.c:2326](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2326)

Источник: [mpdecimal.c:2324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2324) · [mpdecimal.h.in:460](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-460) · [Адаптер LMX: number.lm2:7152](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7152) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:7152](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7152)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_7f9ce503b5d41254"></a>
## `mpd_qcompare`

Сравните a и b, преобразуйте обычный integer результат в десятичный и сохраните его в 'result'. Для удобства возвращается integer результат сравнения. Сравнения с участием NaN возвращают NaN/INT_MAX.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `a` | `const: @mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `b` | `const: @mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `ctx` | `const: @mpd_context_t` | Контекст десятичной арифметики: точность, границы показателя степени, режим округления, перехватываемые состояния и флаги состояния. |
| `status` | `@uint32_t` | Накопитель битовых флагов, в который побитовым OR добавляются состояния арифметики, преобразования или выделения памяти. † |

**Тип результата LMX:** `int`.

```c
int mpd_qcompare ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

**Нативный результат:** `int`.

**Форма вызова [`mpd_qcompare`](../number.lm2#L9051):**

```lm2
number\decimal\mpdecimal\qcompare(input_result input_a input_b input_ctx input_status)
```

**Реализация C:** [mpdecimal.c:2344](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2344)

Источник: [mpdecimal.c:2338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2338) · [mpdecimal.h.in:461](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-461) · [Адаптер LMX: number.lm2:9031](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9031) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:9031](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9031) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [Адаптер LMX: number.lm2:9031](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9031)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_efb7fa4825a621ec"></a>
## `mpd_qcompare_signal`

То же, что mpd_compare(), но сигнал для всех NaN, т. е. также для тихих NaN.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `a` | `const: @mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `b` | `const: @mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `ctx` | `const: @mpd_context_t` | Контекст десятичной арифметики: точность, границы показателя степени, режим округления, перехватываемые состояния и флаги состояния. |
| `status` | `@uint32_t` | Накопитель битовых флагов, в который побитовым OR добавляются состояния арифметики, преобразования или выделения памяти. † |

**Тип результата LMX:** `int`.

```c
int mpd_qcompare_signal ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

**Нативный результат:** `int`.

**Форма вызова [`mpd_qcompare_signal`](../number.lm2#L9066):**

```lm2
number\decimal\mpdecimal\qcompare_signal(input_result input_a input_b input_ctx input_status)
```

**Реализация C:** [mpdecimal.c:2362](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2362)

Источник: [mpdecimal.c:2360](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2360) · [mpdecimal.h.in:462](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-462) · [Адаптер LMX: number.lm2:9031](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9031) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:9031](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9031) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [Адаптер LMX: number.lm2:9031](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9031)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_9b320d3db0ab648d"></a>
## `mpd_qcopy`

Скопируйте десятичную дробь. В случае ошибки статус устанавливается на MPD_Malloc_error.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Исходное десятичное число для копирования. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

**Тип результата LMX:** `int`.

```c
int mpd_qcopy ( mpd_t * result , const mpd_t * a , uint32_t * status )
```

**Нативный результат:** `int`.

**Форма вызова [`mpd_qcopy`](../number.lm2#L9950):**

```lm2
number\decimal\mpdecimal\qcopy(input_result input_a input_status)
```

**Реализация C:** [mpdecimal.c:2001](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2001)

Источник: [mpdecimal.c:1997](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1997) · [mpdecimal.h.in:438](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-438) · [Адаптер LMX: number.lm2:9938](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9938) · [mpdecimal.c:2001](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2001) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:9938](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9938)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_c5a62eca2e305b12"></a>
## `mpd_qcopy_abs`

Скопируйте десятичную дробь и установите положительный знак. В случае ошибки статус устанавливается на MPD_Malloc_error.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи модуля a. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Исходное десятичное число для копирования. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

**Тип результата LMX:** `int`.

```c
int mpd_qcopy_abs ( mpd_t * result , const mpd_t * a , uint32_t * status )
```

**Нативный результат:** `int`.

**Форма вызова [`mpd_qcopy_abs`](../number.lm2#L9960):**

```lm2
number\decimal\mpdecimal\qcopy_abs(input_result input_a input_status)
```

**Реализация C:** [mpdecimal.c:2080](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2080)

Источник: [mpdecimal.c:2075](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2075) · [mpdecimal.h.in:441](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-441) · [Адаптер LMX: number.lm2:9938](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9938) · [mpdecimal.c:2080](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2080) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:9938](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9938)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_8659fee3d7ef72f3"></a>
## `mpd_qcopy_cxx`

То же, что mpd_qcopy, но в случае ошибки не присваивайте результату значение NaN.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `a` | `const: @mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

**Тип результата LMX:** `int`.

```c
int mpd_qcopy_cxx ( mpd_t * result , const mpd_t * a )
```

**Нативный результат:** `int`.

**Форма вызова [`mpd_qcopy_cxx`](../number.lm2#L8021):**

```lm2
number\decimal\mpdecimal\qcopy_cxx(input_result input_a)
```

**Реализация C:** [mpdecimal.c:2020](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2020)

Источник: [mpdecimal.c:2018](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2018) · [mpdecimal.h.in:439](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-439) · [Адаптер LMX: number.lm2:8011](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8011) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:8011](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8011)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_75203af1e97af0bd"></a>
## `mpd_qcopy_negate`

Скопируйте десятичную дробь и отмените знак. В случае ошибки статус устанавливается на MPD_Malloc_error.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a с изменённым знаком. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Исходное десятичное число для копирования. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

**Тип результата LMX:** `int`.

```c
int mpd_qcopy_negate ( mpd_t * result , const mpd_t * a , uint32_t * status )
```

**Нативный результат:** `int`.

**Форма вызова [`mpd_qcopy_negate`](../number.lm2#L9970):**

```lm2
number\decimal\mpdecimal\qcopy_negate(input_result input_a input_status)
```

**Реализация C:** [mpdecimal.c:2094](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2094)

Источник: [mpdecimal.c:2089](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2089) · [mpdecimal.h.in:442](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-442) · [Адаптер LMX: number.lm2:9938](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9938) · [mpdecimal.c:2094](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2094) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:9938](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9938)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_149f4d77a49a1627"></a>
## `mpd_qcopy_sign`

Скопируйте десятичную дробь, установив знак первого операнда на знак второго операнда. В случае ошибки статус устанавливается на MPD_Malloc_error.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи значения a со знаком b. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Исходное десятичное число для копирования. |
| `b` | `const: @mpd_t` | [in] Десятичное число, от которого берётся только знак результата копирования. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

**Тип результата LMX:** `int`.

```c
int mpd_qcopy_sign ( mpd_t * result , const mpd_t * a , const mpd_t * b , uint32_t * status )
```

**Нативный результат:** `int`.

**Форма вызова [`mpd_qcopy_sign`](../number.lm2#L9709):**

```lm2
number\decimal\mpdecimal\qcopy_sign(input_result input_a input_b input_status)
```

**Реализация C:** [mpdecimal.c:2108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2108)

Источник: [mpdecimal.c:2103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2103) · [mpdecimal.h.in:443](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-443) · [Адаптер LMX: number.lm2:9694](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9694) · [mpdecimal.c:2108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2108) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:9694](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9694)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_675e1a28f6926ab4"></a>
## `mpd_qdiv`

Разделить а на б.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `q` | `@mpd_t` | [out] Подготовленный десятичный объект, в который записывается a / b с округлением по ctx. Нужна память десятичного объекта, например полученного от mpd_qnew или mpd_new; прежнее числовое значение этого объекта не участвует в операции. |
| `a` | `const: @mpd_t` | [in] Десятичное делимое: числитель частного. |
| `b` | `const: @mpd_t` | [in] Десятичный делитель: знаменатель частного; нулевое значение обрабатывается по правилам флагов состояния десятичной арифметики. |
| `ctx` | `const: @mpd_context_t` | [in] Настройки вычисления результата: десятичная точность, границы показателя степени, режим округления и clamp. Эта quiet-операция сообщает новые состояния через status. |
| `status` | `@uint32_t` | [in,out] Накопитель флагов состояний, возникших при вычислении, например округления, неточного результата или деления на ноль. Новые биты добавляются побитовым OR; начальное значение 0 позволяет получить состояния только этого вызова. |

```c
void mpd_qdiv ( mpd_t * q , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_qdiv`](../number.lm2#L8984):**

```lm2
number\decimal\mpdecimal\qdiv(input_q input_a input_b input_ctx input_status)
```

**Реализация C:** [mpdecimal.c:3877](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3877)

Источник: [mpdecimal.c:3875](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3875) · [mpdecimal.h.in:504](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-504) · [Адаптер LMX: number.lm2:8965](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8965) · [mpdecimal.c:3876](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3876) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [Адаптер LMX: number.lm2:8965](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8965) · [mpalloc.c:180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpalloc.c&lang=ru#line-180) · [mpdecimal.h.in:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-216) · [Адаптер LMX: number.lm2:8965](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8965)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_ff9f4e346eb8a039"></a>
## `mpd_qdiv_i32`

Разделите десятичную дробь на int32_t.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a / b. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Делимое (числитель). |
| `b` | `int32_t` | [in] Делитель (знаменатель). Этот вариант принимает b как нативное целое и преобразует его в десятичное число для вычисления. |
| `ctx` | `const: @mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qdiv_i32 ( mpd_t * result , const mpd_t * a , int32_t b , const mpd_context_t * ctx , uint32_t * status )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_qdiv_i32`](../number.lm2#L8079):**

```lm2
number\decimal\mpdecimal\qdiv_i32(input_result input_a input_b input_ctx input_status)
```

**Реализация C:** [mpdecimal.c:4219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-4219)

Источник: [mpdecimal.c:4217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-4217) · [mpdecimal.h.in:506](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-506) · [Адаптер LMX: number.lm2:8048](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8048) · [mpdecimal.c:4219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-4219) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:8048](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8048)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_ca1392721b2366b2"></a>
## `mpd_qdiv_i64`

Разделите десятичную дробь на int64_t.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a / b. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Делимое (числитель). |
| `b` | `int64_t` | [in] Делитель (знаменатель). Этот вариант принимает b как нативное целое и преобразует его в десятичное число для вычисления. |
| `ctx` | `const: @mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qdiv_i64 ( mpd_t * result , const mpd_t * a , int64_t b , const mpd_context_t * ctx , uint32_t * status )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_qdiv_i64`](../number.lm2#L8193):**

```lm2
number\decimal\mpdecimal\qdiv_i64(input_result input_a input_b input_ctx input_status)
```

**Реализация C — варианты исходников:** [mpdecimal.c:4236](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-4236) · [mpdecimal.c:4252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-4252)

Источник: [mpdecimal.c:4234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-4234) · [mpdecimal.h.in:528](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-528) · [Адаптер LMX: number.lm2:8162](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8162) · [mpdecimal.c:4236](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-4236) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:8162](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8162)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_016297d8bbf3779c"></a>
## `mpd_qdiv_ssize`

Разделите десятичную дробь на mpd_ssize_t.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a / b. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Делимое (числитель). |
| `b` | `mpd_ssize_t` | [in] Делитель (знаменатель). Этот вариант принимает b как нативное целое и преобразует его в десятичное число для вычисления. |
| `ctx` | `const: @mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qdiv_ssize ( mpd_t * result , const mpd_t * a , mpd_ssize_t b , const mpd_context_t * ctx , uint32_t * status )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_qdiv_ssize`](../number.lm2#L8308):**

```lm2
number\decimal\mpdecimal\qdiv_ssize(input_result input_a input_b input_ctx input_status)
```

**Реализация C:** [mpdecimal.c:4191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-4191)

Источник: [mpdecimal.c:4189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-4189) · [mpdecimal.h.in:505](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-505) · [Адаптер LMX: number.lm2:8277](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8277) · [mpdecimal.c:4191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-4191) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:8277](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8277)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_db968b725c18c373"></a>
## `mpd_qdiv_u32`

Разделите десятичную дробь на uint32_t.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a / b. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Делимое (числитель). |
| `b` | `uint32_t` | [in] Делитель (знаменатель). Этот вариант принимает b как нативное целое и преобразует его в десятичное число для вычисления. |
| `ctx` | `const: @mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qdiv_u32 ( mpd_t * result , const mpd_t * a , uint32_t b , const mpd_context_t * ctx , uint32_t * status )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_qdiv_u32`](../number.lm2#L10006):**

```lm2
number\decimal\mpdecimal\qdiv_u32(input_result input_a input_b input_ctx input_status)
```

**Реализация C:** [mpdecimal.c:4227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-4227)

Источник: [mpdecimal.c:4225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-4225) · [mpdecimal.h.in:508](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-508) · [Адаптер LMX: number.lm2:9975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9975) · [mpdecimal.c:4227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-4227) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:9975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9975)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_efb3d7b071d5a085"></a>
## `mpd_qdiv_u64`

Разделите десятичную дробь на uint64_t.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a / b. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Делимое (числитель). |
| `b` | `uint64_t` | [in] Делитель (знаменатель). Этот вариант принимает b как нативное целое и преобразует его в десятичное число для вычисления. |
| `ctx` | `const: @mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qdiv_u64 ( mpd_t * result , const mpd_t * a , uint64_t b , const mpd_context_t * ctx , uint32_t * status )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_qdiv_u64`](../number.lm2#L10120):**

```lm2
number\decimal\mpdecimal\qdiv_u64(input_result input_a input_b input_ctx input_status)
```

**Реализация C — варианты исходников:** [mpdecimal.c:4244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-4244) · [mpdecimal.c:4266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-4266)

Источник: [mpdecimal.c:4242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-4242) · [mpdecimal.h.in:529](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-529) · [Адаптер LMX: number.lm2:10089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10089) · [mpdecimal.c:4244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-4244) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:10089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10089)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_e3cb76cb8e47cd87"></a>
## `mpd_qdiv_uint`

Разделите десятичную дробь на mpd_uint_t.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a / b. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Делимое (числитель). |
| `b` | `mpd_uint_t` | [in] Делитель (знаменатель). Этот вариант принимает b как нативное целое и преобразует его в десятичное число для вычисления. |
| `ctx` | `const: @mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qdiv_uint ( mpd_t * result , const mpd_t * a , mpd_uint_t b , const mpd_context_t * ctx , uint32_t * status )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_qdiv_uint`](../number.lm2#L8587):**

```lm2
number\decimal\mpdecimal\qdiv_uint(input_result input_a input_b input_ctx input_status)
```

**Реализация C:** [mpdecimal.c:4205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-4205)

Источник: [mpdecimal.c:4203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-4203) · [mpdecimal.h.in:507](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-507) · [Адаптер LMX: number.lm2:8556](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8556) · [mpdecimal.c:4205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-4205) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:8556](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8556)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_6bf299916a8ad17c"></a>
## `mpd_qdivint`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `q` | `@mpd_t` | [out] Подготовленный десятичный объект для записи целой части частного a / b. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Делимое. |
| `b` | `const: @mpd_t` | [in] Делитель. |
| `ctx` | `const: @mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qdivint ( mpd_t * q , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_qdivint`](../number.lm2#L8996):**

```lm2
number\decimal\mpdecimal\qdivint(input_q input_a input_b input_ctx input_status)
```

**Реализация C:** [mpdecimal.c:4147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-4147)

Источник: [mpdecimal.h.in:509](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-509) · [Адаптер LMX: number.lm2:8965](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8965) · [mpdecimal.c:4147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-4147) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:8965](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8965)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_340202c4d1e70c89"></a>
## `mpd_qdivmod`

integer деление с остатком.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `q` | `@mpd_t` | [out] Подготовленный десятичный объект для целой части частного. |
| `r` | `@mpd_t` | [out] Подготовленный десятичный объект для остатка. |
| `a` | `const: @mpd_t` | [in] Делимое для вычисления частного и остатка. |
| `b` | `const: @mpd_t` | [in] Делитель для вычисления частного и остатка. |
| `ctx` | `const: @mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qdivmod ( mpd_t * q , mpd_t * r , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_qdivmod`](../number.lm2#L10259):**

```lm2
number\decimal\mpdecimal\qdivmod(input_q input_r input_a input_b input_ctx input_status)
```

**Реализация C:** [mpdecimal.c:4094](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-4094)

Источник: [mpdecimal.c:4092](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-4092) · [mpdecimal.h.in:512](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-512) · [Адаптер LMX: number.lm2:10242](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10242) · [mpdecimal.c:4094](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-4094) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:10242](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10242)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_aef3fb57ade467d9"></a>
## `mpd_qexp`

опыт(а)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи натуральной экспоненты a. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Десятичный аргумент для вычисления натуральной экспоненты a. |
| `ctx` | `const: @mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qexp ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_qexp`](../number.lm2#L8729):**

```lm2
number\decimal\mpdecimal\qexp(input_result input_a input_ctx input_status)
```

**Реализация C:** [mpdecimal.c:4494](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-4494)

Источник: [mpdecimal.c:4492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-4492) · [mpdecimal.h.in:515](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-515) · [Адаптер LMX: number.lm2:8691](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8691) · [mpdecimal.c:4494](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-4494) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:8691](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8691)

**По теме:** [DevDocs: exp (связанная операция C)](https://devdocs.io/c/numeric/math/exp) · [Википедия: Показательная функция](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%BA%D0%B0%D0%B7%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_9647db99b3d1b28f"></a>
## `mpd_qexport_u16`

Преобразуйте integer mpd_t в integer множественной точности с основанием <= 2**16. . Наименьшее значащее слово результата — (*rdata)[0].

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rdata` | `@@uint16_t` | Адрес указателя на выходной массив цифр; экспорт заполняет его цифрами выбранного основания. † |
| `rlen` | `size_t` | Доступная длина выходного массива в цифрах uint16_t или uint32_t. † |
| `base` | `uint32_t` | Основание внешнего представления беззнаковыми цифрами. † |
| `src` | `const: @mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `status` | `@uint32_t` | Накопитель битовых флагов, в который побитовым OR добавляются состояния арифметики, преобразования или выделения памяти. † |

**Тип результата LMX:** `size_t`.

```c
size_t mpd_qexport_u16 ( uint16_t * * rdata , size_t rlen , uint32_t base , const mpd_t * src , uint32_t * status )
```

**Результат:** В случае успеха — точная длина rdata, в противном случае SIZE_MAX.

**Форма вызова [`mpd_qexport_u16`](../number.lm2#L10544):**

```lm2
number\decimal\mpdecimal\qexport_u16(input_rdata input_rlen input_base input_src input_status)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Если rdata — NULL, пространство выделяется function, а rlen не имеет значения.
В случае ошибки любое выделенное storage освобождается, а rdata возвращается к NULL.

Если rdata не NULL, он должен быть выделен одной из function выделения libmpdec, и rlen должен быть правильным. При необходимости function изменит размер rdata. В случае ошибки вызывающая сторона должна освободить rdata.

</details>

**Реализация C:** [mpdecimal.c:8522](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-8522)

Источник: [mpdecimal.c:8506](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-8506) · [mpdecimal.h.in:540](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-540) · [Адаптер LMX: number.lm2:10525](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10525) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:10525](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10525)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_0805eaa8914e5267"></a>
## `mpd_qexport_u32`

Преобразуйте integer mpd_t в integer множественной точности с основанием <= UINT32_MAX. Наименее значимое слово результата — (*rdata)[0].

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rdata` | `@@uint32_t` | Адрес указателя на выходной массив цифр; экспорт заполняет его цифрами выбранного основания. † |
| `rlen` | `size_t` | Доступная длина выходного массива в цифрах uint16_t или uint32_t. † |
| `base` | `uint32_t` | Основание внешнего представления беззнаковыми цифрами. † |
| `src` | `const: @mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `status` | `@uint32_t` | Накопитель битовых флагов, в который побитовым OR добавляются состояния арифметики, преобразования или выделения памяти. † |

**Тип результата LMX:** `size_t`.

```c
size_t mpd_qexport_u32 ( uint32_t * * rdata , size_t rlen , uint32_t base , const mpd_t * src , uint32_t * status )
```

**Результат:** В случае успеха — точная длина rdata, в противном случае SIZE_MAX.

**Форма вызова [`mpd_qexport_u32`](../number.lm2#L10589):**

```lm2
number\decimal\mpdecimal\qexport_u32(input_rdata input_rlen input_base input_src input_status)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Если rdata — NULL, пространство выделяется function, а rlen не имеет значения.
В случае ошибки любое выделенное storage освобождается, а rdata возвращается к NULL.

Если rdata не NULL, он должен быть выделен одной из function выделения libmpdec, и rlen должен быть правильным. При необходимости function изменит размер rdata. В случае ошибки вызывающая сторона должна освободить rdata.

</details>

**Реализация C:** [mpdecimal.c:8601](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-8601)

Источник: [mpdecimal.c:8585](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-8585) · [mpdecimal.h.in:542](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-542) · [Адаптер LMX: number.lm2:10570](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10570) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:10570](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10570)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_b2f41b533db33542"></a>
## `mpd_qfinalize`

Завершите все операции.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [in,out] Уже вычисленный десятичный результат, который требуется округлить и привести к точности, границам показателя и правилам clamp контекста. |
| `ctx` | `const: @mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qfinalize ( mpd_t * result , const mpd_context_t * ctx , uint32_t * status )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_qfinalize`](../number.lm2#L7995):**

```lm2
number\decimal\mpdecimal\qfinalize(input_result input_ctx input_status)
```

**Реализация C:** [mpdecimal.c:1965](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1965)

Источник: [mpdecimal.c:1963](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1963) · [mpdecimal.h.in:434](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-434) · [Адаптер LMX: number.lm2:7983](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7983) · [mpdecimal.c:1965](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1965) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:7983](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7983)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_093dd491fc821701"></a>
## `mpd_qfloor`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи наибольшего целого значения, не превышающего a. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Десятичный аргумент для вычисления наибольшего целого значения, не превышающего a. |
| `ctx` | `const: @mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qfloor ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_qfloor`](../number.lm2#L8740):**

```lm2
number\decimal\mpdecimal\qfloor(input_result input_a input_ctx input_status)
```

**Реализация C:** [mpdecimal.c:7502](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-7502)

Источник: [mpdecimal.h.in:471](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-471) · [Адаптер LMX: number.lm2:8691](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8691) · [mpdecimal.c:7502](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-7502) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:8691](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8691)

**По теме:** [DevDocs: floor (связанная операция C)](https://devdocs.io/c/numeric/math/floor) · [Википедия: Округление](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D1%80%D1%83%D0%B3%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_ec520e2df1f1eab2"></a>
## `mpd_qfma`

Слитное умножение-сложение: (a * b) + c, с одним окончательным округлением.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a * b + c с одним окончательным округлением. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Первый множитель. |
| `b` | `const: @mpd_t` | [in] Второй множитель. |
| `c` | `const: @mpd_t` | [in] Число, прибавляемое к точному произведению до окончательного округления. |
| `ctx` | `const: @mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qfma ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_t * c , const mpd_context_t * ctx , uint32_t * status )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_qfma`](../number.lm2#L9330):**

```lm2
number\decimal\mpdecimal\qfma(input_result input_a input_b input_c input_ctx input_status)
```

**Реализация C:** [mpdecimal.c:4635](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-4635)

Источник: [mpdecimal.c:4633](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-4633) · [mpdecimal.h.in:503](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-503) · [Адаптер LMX: number.lm2:9312](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9312) · [mpdecimal.c:4635](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-4635) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:9312](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9312)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_9debdd19922f91b2"></a>
## `mpd_qformat`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `const: @mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `fmt` | `const: @char` | Строка формата, описывающая преобразование значений в текст или из текста. † |
| `ctx` | `const: @mpd_context_t` | Контекст десятичной арифметики: точность, границы показателя степени, режим округления, перехватываемые состояния и флаги состояния. |
| `status` | `@uint32_t` | Накопитель битовых флагов, в который побитовым OR добавляются состояния арифметики, преобразования или выделения памяти. † |

**Тип результата LMX:** `@char`.

```c
char * mpd_qformat ( const mpd_t * dec , const char * fmt , const mpd_context_t * ctx , uint32_t * status )
```

**Нативный результат:** `char *`.

**Форма вызова [`mpd_qformat`](../number.lm2#L7032):**

```lm2
number\decimal\mpdecimal\qformat(input_dec input_fmt input_ctx input_status)
```

**Реализация C:** [io.c:1413](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=ru#line-1413)

Источник: [mpdecimal.h.in:375](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-375) · [Адаптер LMX: number.lm2:7018](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7018) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [Адаптер LMX: number.lm2:7018](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7018) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:7018](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7018)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Экспоненциальная запись](https://ru.wikipedia.org/wiki/%D0%AD%D0%BA%D1%81%D0%BF%D0%BE%D0%BD%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_decd3c79bbfa1a25"></a>
## `mpd_qformat_spec`

Возвращает строковое представление mpd_t, отформатированное в соответствии с 'spec'. Предполагается, что спецификация format действительна. Ошибки memory отображаются как обычно. Эта function работает тихо.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `const: @mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `spec` | `const: @mpd_spec_t` | Настройки форматирования десятичного числа: ширина поля, точность, форма записи, выравнивание, знак и разделители разрядов. |
| `ctx` | `const: @mpd_context_t` | Контекст десятичной арифметики: точность, границы показателя степени, режим округления, перехватываемые состояния и флаги состояния. |
| `status` | `@uint32_t` | Накопитель битовых флагов, в который побитовым OR добавляются состояния арифметики, преобразования или выделения памяти. † |

**Тип результата LMX:** `@char`.

```c
char * mpd_qformat_spec ( const mpd_t * dec , const mpd_spec_t * spec , const mpd_context_t * ctx , uint32_t * status )
```

**Нативный результат:** `char *`.

**Форма вызова [`mpd_qformat_spec`](../number.lm2#L7130):**

```lm2
number\decimal\mpdecimal\qformat_spec(input_dec input_spec input_ctx input_status)
```

**Реализация C:** [io.c:1256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=ru#line-1256)

Источник: [io.c:1250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=ru#line-1250) · [mpdecimal.h.in:374](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-374) · [Адаптер LMX: number.lm2:7113](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7113) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [Адаптер LMX: number.lm2:7113](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7113) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:7113](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7113) · [mpdecimal.h.in:354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-354) · [Адаптер LMX: number.lm2:7113](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7113)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Экспоненциальная запись](https://ru.wikipedia.org/wiki/%D0%AD%D0%BA%D1%81%D0%BF%D0%BE%D0%BD%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_9e35051f12bc7545"></a>
## `mpd_qget_i32`

спокойно получить int32_t из десятичной дроби

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `const: @mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `status` | `@uint32_t` | Накопитель битовых флагов, в который побитовым OR добавляются состояния арифметики, преобразования или выделения памяти. † |

**Тип результата LMX:** `int32_t`.

```c
int32_t mpd_qget_i32 ( const mpd_t * dec , uint32_t * status )
```

**Нативный результат:** `int32_t`.

**Форма вызова [`mpd_qget_i32`](../number.lm2#L7269):**

```lm2
number\decimal\mpdecimal\qget_i32(input_dec input_status)
```

**Реализация C — варианты исходников:** [mpdecimal.c:1557](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1557) · [mpdecimal.c:1605](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1605)

Источник: [mpdecimal.c:1555](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1555) · [mpdecimal.h.in:424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-424) · [Адаптер LMX: number.lm2:7259](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7259) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:7259](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7259)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_41254ebc3e87e90a"></a>
## `mpd_qget_i64`

спокойно получить int64_t из десятичной дроби

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `const: @mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `status` | `@uint32_t` | Накопитель битовых флагов, в который побитовым OR добавляются состояния арифметики, преобразования или выделения памяти. † |

**Тип результата LMX:** `int64_t`.

```c
int64_t mpd_qget_i64 ( const mpd_t * dec , uint32_t * status )
```

**Нативный результат:** `int64_t`.

**Форма вызова [`mpd_qget_i64`](../number.lm2#L7283):**

```lm2
number\decimal\mpdecimal\qget_i64(input_dec input_status)
```

**Реализация C — варианты исходников:** [mpdecimal.c:1531](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1531) · [mpdecimal.c:1587](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1587)

Источник: [mpdecimal.c:1529](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1529) · [mpdecimal.h.in:427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-427) · [Адаптер LMX: number.lm2:7273](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7273) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:7273](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7273)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_17241ea38e45538a"></a>
## `mpd_qget_ssize`

спокойно получить integer type C из mpd_t

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `const: @mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `status` | `@uint32_t` | Накопитель битовых флагов, в который побитовым OR добавляются состояния арифметики, преобразования или выделения памяти. † |

**Тип результата LMX:** `mpd_ssize_t`.

```c
mpd_ssize_t mpd_qget_ssize ( const mpd_t * dec , uint32_t * status )
```

**Нативный результат:** `mpd_ssize_t`.

**Форма вызова [`mpd_qget_ssize`](../number.lm2#L7297):**

```lm2
number\decimal\mpdecimal\qget_ssize(input_dec input_status)
```

<details>
<summary>Подробности из документации библиотеки</summary>

спокойно получить mpd_ssize_t из десятичной дроби

</details>

**Реализация C:** [mpdecimal.c:1412](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1412)

Источник: [mpdecimal.c:1410](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1410) · [mpdecimal.h.in:419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-419) · [Адаптер LMX: number.lm2:7287](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7287) · [mpdecimal.h.in:420](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-420) · [Адаптер LMX: number.lm2:7287](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7287) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:7287](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7287)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_dc79ed094fd93a9a"></a>
## `mpd_qget_u32`

спокойно получить uint32_t из десятичной дроби

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `const: @mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `status` | `@uint32_t` | Накопитель битовых флагов, в который побитовым OR добавляются состояния арифметики, преобразования или выделения памяти. † |

**Тип результата LMX:** `uint32_t`.

```c
uint32_t mpd_qget_u32 ( const mpd_t * dec , uint32_t * status )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`mpd_qget_u32`](../number.lm2#L7334):**

```lm2
number\decimal\mpdecimal\qget_u32(input_dec input_status)
```

**Реализация C — варианты исходников:** [mpdecimal.c:1538](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1538) · [mpdecimal.c:1598](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1598)

Источник: [mpdecimal.c:1536](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1536) · [mpdecimal.h.in:425](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-425) · [Адаптер LMX: number.lm2:7324](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7324) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:7324](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7324)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_e1fc065c9085093b"></a>
## `mpd_qget_u64`

спокойно получить uint64_t из десятичной дроби

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `const: @mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `status` | `@uint32_t` | Накопитель битовых флагов, в который побитовым OR добавляются состояния арифметики, преобразования или выделения памяти. † |

**Тип результата LMX:** `uint64_t`.

```c
uint64_t mpd_qget_u64 ( const mpd_t * dec , uint32_t * status )
```

**Нативный результат:** `uint64_t`.

**Форма вызова [`mpd_qget_u64`](../number.lm2#L7348):**

```lm2
number\decimal\mpdecimal\qget_u64(input_dec input_status)
```

**Реализация C — варианты исходников:** [mpdecimal.c:1524](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1524) · [mpdecimal.c:1577](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1577)

Источник: [mpdecimal.c:1522](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1522) · [mpdecimal.h.in:428](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-428) · [Адаптер LMX: number.lm2:7338](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7338) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:7338](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7338)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_d90f35955c7ddbdf"></a>
## `mpd_qget_uint`

Устанавливает Invalid_operation для: - специальных чисел - отрицательных чисел (кроме отрицательного нуля) - нецелых чисел - переполнения

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `const: @mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `status` | `@uint32_t` | Накопитель битовых флагов, в который побитовым OR добавляются состояния арифметики, преобразования или выделения памяти. † |

**Тип результата LMX:** `mpd_uint_t`.

```c
mpd_uint_t mpd_qget_uint ( const mpd_t * dec , uint32_t * status )
```

**Нативный результат:** `mpd_uint_t`.

**Форма вызова [`mpd_qget_uint`](../number.lm2#L7320):**

```lm2
number\decimal\mpdecimal\qget_uint(input_dec input_status)
```

**Реализация C:** [mpdecimal.c:1398](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1398)

Источник: [mpdecimal.c:1390](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1390) · [mpdecimal.h.in:421](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-421) · [Адаптер LMX: number.lm2:7301](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7301) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:7301](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7301)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_28e1cc46235459ac"></a>
## `mpd_qimport_u16`

Преобразует integer множественной точности с основанием <= UINT16_MAX+1  в mpd_t. Наименее значимое слово источника — srcdata[0].

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `srcdata` | `const: @uint16_t` | Входной массив беззнаковых цифр в заданном основании, начиная с младшей. † |
| `srclen` | `size_t` | Число цифр заданного основания в srcdata. † |
| `srcsign` | `uint8_t` | Знак, присваиваемый импортируемому модулю числа. † |
| `srcbase` | `uint32_t` | Основание внешнего представления беззнаковыми цифрами. † |
| `ctx` | `const: @mpd_context_t` | Контекст десятичной арифметики: точность, границы показателя степени, режим округления, перехватываемые состояния и флаги состояния. |
| `status` | `@uint32_t` | Накопитель битовых флагов, в который побитовым OR добавляются состояния арифметики, преобразования или выделения памяти. † |

```c
void mpd_qimport_u16 ( mpd_t * result , const uint16_t * srcdata , size_t srclen , uint8_t srcsign , uint32_t srcbase , const mpd_context_t * ctx , uint32_t * status )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_qimport_u16`](../number.lm2#L7580):**

```lm2
number\decimal\mpdecimal\qimport_u16(input_result input_srcdata input_srclen input_srcsign input_srcbase input_ctx input_status)
```

**Реализация C:** [mpdecimal.c:8684](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-8684)

Источник: [mpdecimal.c:8679](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-8679) · [mpdecimal.h.in:534](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-534) · [Адаптер LMX: number.lm2:7559](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7559) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [Адаптер LMX: number.lm2:7559](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7559) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:7559](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7559)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_2d674b5c4eb091cc"></a>
## `mpd_qimport_u32`

Преобразует integer множественной точности с основанием <= UINT32_MAX в mpd_t. Наименее значимое слово источника — srcdata[0].

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `srcdata` | `const: @uint32_t` | Входной массив беззнаковых цифр в заданном основании, начиная с младшей. † |
| `srclen` | `size_t` | Число цифр заданного основания в srcdata. † |
| `srcsign` | `uint8_t` | Знак, присваиваемый импортируемому модулю числа. † |
| `srcbase` | `uint32_t` | Основание внешнего представления беззнаковыми цифрами. † |
| `ctx` | `const: @mpd_context_t` | Контекст десятичной арифметики: точность, границы показателя степени, режим округления, перехватываемые состояния и флаги состояния. |
| `status` | `@uint32_t` | Накопитель битовых флагов, в который побитовым OR добавляются состояния арифметики, преобразования или выделения памяти. † |

```c
void mpd_qimport_u32 ( mpd_t * result , const uint32_t * srcdata , size_t srclen , uint8_t srcsign , uint32_t srcbase , const mpd_context_t * ctx , uint32_t * status )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_qimport_u32`](../number.lm2#L7627):**

```lm2
number\decimal\mpdecimal\qimport_u32(input_result input_srcdata input_srclen input_srcsign input_srcbase input_ctx input_status)
```

**Реализация C:** [mpdecimal.c:8738](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-8738)

Источник: [mpdecimal.c:8733](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-8733) · [mpdecimal.h.in:537](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-537) · [Адаптер LMX: number.lm2:7606](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7606) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [Адаптер LMX: number.lm2:7606](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7606) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:7606](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7606)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_e3ebf7c4fd9cc377"></a>
## `mpd_qinvert`

Логическое исключающее ИЛИ

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи поцифрового логического дополнения a. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Логический десятичный операнд: неотрицательное целое с нулевым показателем и цифрами коэффициента только 0 или 1. |
| `ctx` | `const: @mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qinvert ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_qinvert`](../number.lm2#L8753):**

```lm2
number\decimal\mpdecimal\qinvert(input_result input_a input_ctx input_status)
```

**Реализация C:** [mpdecimal.c:2802](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2802)

Источник: [mpdecimal.c:2800](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2800) · [mpdecimal.h.in:446](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-446) · [Адаптер LMX: number.lm2:8691](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8691) · [mpdecimal.c:2802](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2802) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:8691](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8691)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_9bd682fa5402afbe"></a>
## `mpd_qinvroot`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи величины 1/sqrt(a). Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Десятичный аргумент для вычисления величины 1/sqrt(a). |
| `ctx` | `const: @mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qinvroot ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_qinvroot`](../number.lm2#L8764):**

```lm2
number\decimal\mpdecimal\qinvroot(input_result input_a input_ctx input_status)
```

**Реализация C:** [mpdecimal.c:7996](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-7996)

Источник: [mpdecimal.h.in:520](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-520) · [Адаптер LMX: number.lm2:8691](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8691) · [mpdecimal.c:7996](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-7996) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:8691](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8691)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_fabd6609c690af90"></a>
## `mpd_qln`

пер(а)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи натурального логарифма a. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Десятичный аргумент для вычисления натурального логарифма a. |
| `ctx` | `const: @mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qln ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_qln`](../number.lm2#L8776):**

```lm2
number\decimal\mpdecimal\qln(input_result input_a input_ctx input_status)
```

**Реализация C:** [mpdecimal.c:5059](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-5059)

Источник: [mpdecimal.c:5057](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-5057) · [mpdecimal.h.in:517](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-517) · [Адаптер LMX: number.lm2:8691](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8691) · [mpdecimal.c:5059](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-5059) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:8691](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8691)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Показательная функция](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%BA%D0%B0%D0%B7%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_37a30720fef15926"></a>
## `mpd_qln10`

Установите 'result' в журнал (10). Ошибка Ulp: abs(result - log(10)) < ulp(log(10)) Относительная ошибка: abs(result - log(10)) < 5 * 10**-prec * log(10)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `prec` | `mpd_ssize_t` | Требуемая арифметическая точность операции. † |
| `status` | `@uint32_t` | Накопитель битовых флагов, в который побитовым OR добавляются состояния арифметики, преобразования или выделения памяти. † |

```c
void mpd_qln10 ( mpd_t * result , mpd_ssize_t prec , uint32_t * status )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_qln10`](../number.lm2#L7919):**

```lm2
number\decimal\mpdecimal\qln10(input_result input_prec input_status)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Примечание. Относительная ошибка не выводится из ошибки ulp, а рассчитывается отдельно с использованием того факта, что 23/10 < log(10) < 24/10.

</details>

**Реализация C:** [mpdecimal.c:4753](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-4753)

Источник: [mpdecimal.c:4744](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-4744) · [mpdecimal.h.in:516](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-516) · [Адаптер LMX: number.lm2:7907](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7907) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:7907](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7907)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_8a17312f63bd317b"></a>
## `mpd_qlog10`

log10(а)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи десятичного логарифма a. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Десятичный аргумент для вычисления десятичного логарифма a. |
| `ctx` | `const: @mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qlog10 ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_qlog10`](../number.lm2#L8788):**

```lm2
number\decimal\mpdecimal\qlog10(input_result input_a input_ctx input_status)
```

**Реализация C:** [mpdecimal.c:5251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-5251)

Источник: [mpdecimal.c:5249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-5249) · [mpdecimal.h.in:518](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-518) · [Адаптер LMX: number.lm2:8691](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8691) · [mpdecimal.c:5251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-5251) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:8691](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8691)

**По теме:** [DevDocs: log10 (связанная операция C)](https://devdocs.io/c/numeric/math/log10) · [Википедия: Показательная функция](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%BA%D0%B0%D0%B7%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_a5f5f85a75b8edd7"></a>
## `mpd_qlogb`

Экспонента величины старшей цифры операнда.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи скорректированного десятичного показателя a в виде десятичного числа. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Десятичный аргумент для вычисления скорректированного десятичного показателя a в виде десятичного числа. |
| `ctx` | `const: @mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qlogb ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_qlogb`](../number.lm2#L8800):**

```lm2
number\decimal\mpdecimal\qlogb(input_result input_a input_ctx input_status)
```

**Реализация C:** [mpdecimal.c:2850](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2850)

Источник: [mpdecimal.c:2848](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2848) · [mpdecimal.h.in:447](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-447) · [Адаптер LMX: number.lm2:8691](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8691) · [mpdecimal.c:2850](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2850) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:8691](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8691)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_9e3d6c3a1bd9eabb"></a>
## `mpd_qmax`

Максимум из двух операндов.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи большего из a и b. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Первое сравниваемое десятичное число. |
| `b` | `const: @mpd_t` | [in] Второе сравниваемое десятичное число. |
| `ctx` | `const: @mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qmax ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_qmax`](../number.lm2#L9117):**

```lm2
number\decimal\mpdecimal\qmax(input_result input_a input_b input_ctx input_status)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Максимум из двух операндов.

Внимание: если один операнд является молчаливым NaN, а другой — числовым, возвращается числовой операнд. Возможно, это не то, чего можно ожидать.

</details>

**Реализация C:** [mpdecimal.c:5416](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-5416)

Источник: [mpdecimal.c:5410](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-5410) · [mpdecimal.h.in:475](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-475) · [Адаптер LMX: number.lm2:9070](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9070) · [mpdecimal.c:5416](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-5416) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:9070](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9070)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_0cb14819fcddb332"></a>
## `mpd_qmax_mag`

Максимальная величина: То же, что и mpd_max(), но операнды сравниваются без учета их знака.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи выбранного значения с большей абсолютной величиной. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Первое число, сравниваемое по абсолютной величине. |
| `b` | `const: @mpd_t` | [in] Второе число, сравниваемое по абсолютной величине. |
| `ctx` | `const: @mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qmax_mag ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_qmax_mag`](../number.lm2#L9130):**

```lm2
number\decimal\mpdecimal\qmax_mag(input_result input_a input_b input_ctx input_status)
```

**Реализация C:** [mpdecimal.c:5452](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-5452)

Источник: [mpdecimal.c:5447](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-5447) · [mpdecimal.h.in:476](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-476) · [Адаптер LMX: number.lm2:9070](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9070) · [mpdecimal.c:5452](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-5452) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:9070](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9070)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_93920f6cab7b1740"></a>
## `mpd_qmaxcoeff`

Установите коэффициент на все девятки.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `ctx` | `const: @mpd_context_t` | Контекст десятичной арифметики: точность, границы показателя степени, режим округления, перехватываемые состояния и флаги состояния. |
| `status` | `@uint32_t` | Накопитель битовых флагов, в который побитовым OR добавляются состояния арифметики, преобразования или выделения памяти. † |

```c
void mpd_qmaxcoeff ( mpd_t * result , const mpd_context_t * ctx , uint32_t * status )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_qmaxcoeff`](../number.lm2#L8006):**

```lm2
number\decimal\mpdecimal\qmaxcoeff(input_result input_ctx input_status)
```

**Реализация C:** [mpdecimal.c:786](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-786)

Источник: [mpdecimal.c:784](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-784) · [mpdecimal.h.in:399](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-399) · [Адаптер LMX: number.lm2:7983](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7983) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [Адаптер LMX: number.lm2:7983](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7983) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:7983](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7983)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_8a9ca3aa9ce56c3e"></a>
## `mpd_qmin`

Минимум из двух операндов.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи меньшего из a и b. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Первое сравниваемое десятичное число. |
| `b` | `const: @mpd_t` | [in] Второе сравниваемое десятичное число. |
| `ctx` | `const: @mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qmin ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_qmin`](../number.lm2#L9144):**

```lm2
number\decimal\mpdecimal\qmin(input_result input_a input_b input_ctx input_status)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Минимум из двух операндов.

Внимание: если один операнд является молчаливым NaN, а другой — числовым, возвращается числовой операнд. Возможно, это не то, чего можно ожидать.

</details>

**Реализация C:** [mpdecimal.c:5489](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-5489)

Источник: [mpdecimal.c:5483](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-5483) · [mpdecimal.h.in:477](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-477) · [Адаптер LMX: number.lm2:9070](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9070) · [mpdecimal.c:5489](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-5489) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:9070](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9070)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_d2a60ea2ddc2db9a"></a>
## `mpd_qmin_mag`

Минимальная величина: То же, что и mpd_min(), но операнды сравниваются без учета их знака.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи выбранного значения с меньшей абсолютной величиной. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Первое число, сравниваемое по абсолютной величине. |
| `b` | `const: @mpd_t` | [in] Второе число, сравниваемое по абсолютной величине. |
| `ctx` | `const: @mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qmin_mag ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_qmin_mag`](../number.lm2#L9157):**

```lm2
number\decimal\mpdecimal\qmin_mag(input_result input_a input_b input_ctx input_status)
```

**Реализация C:** [mpdecimal.c:5525](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-5525)

Источник: [mpdecimal.c:5520](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-5520) · [mpdecimal.h.in:478](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-478) · [Адаптер LMX: number.lm2:9070](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9070) · [mpdecimal.c:5525](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-5525) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:9070](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9070)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_ef03962884862062"></a>
## `mpd_qminus`

Как operator минус.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи числа с противоположным знаком к a. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Десятичный аргумент для вычисления числа с противоположным знаком к a. |
| `ctx` | `const: @mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qminus ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_qminus`](../number.lm2#L8812):**

```lm2
number\decimal\mpdecimal\qminus(input_result input_a input_ctx input_status)
```

**Реализация C:** [mpdecimal.c:6244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-6244)

Источник: [mpdecimal.c:6242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-6242) · [mpdecimal.h.in:479](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-479) · [Адаптер LMX: number.lm2:8691](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8691) · [mpdecimal.c:6244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-6244) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:8691](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8691)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_d863b5fe7cab85b2"></a>
## `mpd_qmul`

Умножьте а и б.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект, в который записывается a * b с округлением по ctx. Нужна память десятичного объекта, например полученного от mpd_qnew или mpd_new; прежнее числовое значение этого объекта не участвует в операции. |
| `a` | `const: @mpd_t` | [in] Первый десятичный множитель. |
| `b` | `const: @mpd_t` | [in] Второй десятичный множитель. |
| `ctx` | `const: @mpd_context_t` | [in] Настройки вычисления результата: десятичная точность, границы показателя степени, режим округления и clamp. Эта quiet-операция сообщает новые состояния через status. |
| `status` | `@uint32_t` | [in,out] Накопитель флагов состояний, возникших при вычислении, например округления, неточного результата или деления на ноль. Новые биты добавляются побитовым OR; начальное значение 0 позволяет получить состояния только этого вызова. |

```c
void mpd_qmul ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_qmul`](../number.lm2#L9172):**

```lm2
number\decimal\mpdecimal\qmul(input_result input_a input_b input_ctx input_status)
```

**Реализация C:** [mpdecimal.c:6135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-6135)

Источник: [mpdecimal.c:6133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-6133) · [mpdecimal.h.in:498](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-498) · [Адаптер LMX: number.lm2:9070](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9070) · [mpdecimal.c:6134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-6134) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [Адаптер LMX: number.lm2:9070](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9070) · [mpalloc.c:180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpalloc.c&lang=ru#line-180) · [mpdecimal.h.in:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-216) · [Адаптер LMX: number.lm2:9070](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9070)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_19d79e50d213d26b"></a>
## `mpd_qmul_i32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a * b. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Первый множитель. |
| `b` | `int32_t` | [in] Второй множитель. Этот вариант принимает b как нативное целое и преобразует его в десятичное число для вычисления. |
| `ctx` | `const: @mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qmul_i32 ( mpd_t * result , const mpd_t * a , int32_t b , const mpd_context_t * ctx , uint32_t * status )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_qmul_i32`](../number.lm2#L8092):**

```lm2
number\decimal\mpdecimal\qmul_i32(input_result input_a input_b input_ctx input_status)
```

**Реализация C:** [mpdecimal.c:6185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-6185)

Источник: [mpdecimal.h.in:500](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-500) · [Адаптер LMX: number.lm2:8048](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8048) · [mpdecimal.c:6185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-6185) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:8048](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8048)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_ac9baed4b96110e0"></a>
## `mpd_qmul_i64`

Умножьте десятичную дробь на int64_t.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a * b. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Первый множитель. |
| `b` | `int64_t` | [in] Второй множитель. Этот вариант принимает b как нативное целое и преобразует его в десятичное число для вычисления. |
| `ctx` | `const: @mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qmul_i64 ( mpd_t * result , const mpd_t * a , int64_t b , const mpd_context_t * ctx , uint32_t * status )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_qmul_i64`](../number.lm2#L8207):**

```lm2
number\decimal\mpdecimal\qmul_i64(input_result input_a input_b input_ctx input_status)
```

**Реализация C — варианты исходников:** [mpdecimal.c:6200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-6200) · [mpdecimal.c:6215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-6215)

Источник: [mpdecimal.c:6213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-6213) · [mpdecimal.h.in:526](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-526) · [Адаптер LMX: number.lm2:8162](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8162) · [mpdecimal.c:6200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-6200) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:8162](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8162)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_5e29d02cfcb3c6b0"></a>
## `mpd_qmul_ssize`

Умножьте десятичную дробь на mpd_ssize_t.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a * b. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Первый множитель. |
| `b` | `mpd_ssize_t` | [in] Второй множитель. Этот вариант принимает b как нативное целое и преобразует его в десятичное число для вычисления. |
| `ctx` | `const: @mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qmul_ssize ( mpd_t * result , const mpd_t * a , mpd_ssize_t b , const mpd_context_t * ctx , uint32_t * status )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_qmul_ssize`](../number.lm2#L8322):**

```lm2
number\decimal\mpdecimal\qmul_ssize(input_result input_a input_b input_ctx input_status)
```

**Реализация C:** [mpdecimal.c:6158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-6158)

Источник: [mpdecimal.c:6156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-6156) · [mpdecimal.h.in:499](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-499) · [Адаптер LMX: number.lm2:8277](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8277) · [mpdecimal.c:6158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-6158) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:8277](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8277)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_6f919e037927ea8c"></a>
## `mpd_qmul_u32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a * b. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Первый множитель. |
| `b` | `uint32_t` | [in] Второй множитель. Этот вариант принимает b как нативное целое и преобразует его в десятичное число для вычисления. |
| `ctx` | `const: @mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qmul_u32 ( mpd_t * result , const mpd_t * a , uint32_t b , const mpd_context_t * ctx , uint32_t * status )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_qmul_u32`](../number.lm2#L10019):**

```lm2
number\decimal\mpdecimal\qmul_u32(input_result input_a input_b input_ctx input_status)
```

**Реализация C:** [mpdecimal.c:6192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-6192)

Источник: [mpdecimal.h.in:502](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-502) · [Адаптер LMX: number.lm2:9975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9975) · [mpdecimal.c:6192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-6192) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:9975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9975)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_49006c534c2dcd4a"></a>
## `mpd_qmul_u64`

Умножьте десятичную дробь на uint64_t.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a * b. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Первый множитель. |
| `b` | `uint64_t` | [in] Второй множитель. Этот вариант принимает b как нативное целое и преобразует его в десятичное число для вычисления. |
| `ctx` | `const: @mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qmul_u64 ( mpd_t * result , const mpd_t * a , uint64_t b , const mpd_context_t * ctx , uint32_t * status )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_qmul_u64`](../number.lm2#L10134):**

```lm2
number\decimal\mpdecimal\qmul_u64(input_result input_a input_b input_ctx input_status)
```

**Реализация C — варианты исходников:** [mpdecimal.c:6207](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-6207) · [mpdecimal.c:6229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-6229)

Источник: [mpdecimal.c:6227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-6227) · [mpdecimal.h.in:527](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-527) · [Адаптер LMX: number.lm2:10089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10089) · [mpdecimal.c:6207](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-6207) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:10089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10089)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_75a1678993e9aeb6"></a>
## `mpd_qmul_uint`

Умножьте десятичную дробь на mpd_uint_t.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a * b. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Первый множитель. |
| `b` | `mpd_uint_t` | [in] Второй множитель. Этот вариант принимает b как нативное целое и преобразует его в десятичное число для вычисления. |
| `ctx` | `const: @mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qmul_uint ( mpd_t * result , const mpd_t * a , mpd_uint_t b , const mpd_context_t * ctx , uint32_t * status )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_qmul_uint`](../number.lm2#L8601):**

```lm2
number\decimal\mpdecimal\qmul_uint(input_result input_a input_b input_ctx input_status)
```

**Реализация C:** [mpdecimal.c:6172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-6172)

Источник: [mpdecimal.c:6170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-6170) · [mpdecimal.h.in:501](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-501) · [Адаптер LMX: number.lm2:8556](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8556) · [mpdecimal.c:6172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-6172) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:8556](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8556)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_19c3ecc32242fd28"></a>
## `mpd_qncopy`

Верните вновь выделенную копию операнда. В случае ошибки статус устанавливается на MPD_Malloc_error, а return value — NULL.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

**Тип результата LMX:** `@mpd_t`.

```c
mpd_t * mpd_qncopy ( const mpd_t * a )
```

**Нативный результат:** `mpd_t *`.

**Форма вызова [`mpd_qncopy`](../number.lm2#L10897):**

```lm2
number\decimal\mpdecimal\qncopy(input_a)
```

**Реализация C:** [mpdecimal.c:2059](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2059)

Источник: [mpdecimal.c:2054](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2054) · [mpdecimal.h.in:440](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-440) · [Адаптер LMX: number.lm2:10889](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10889) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:10889](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10889)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_b31e30c78061e850"></a>
## `mpd_qnew`

Выделите новую десятичную дробь с коэффициентом длины MPD_MINALLOC. В случае ошибки return value — NULL.

### Аргументы

Без аргументов.

**Тип результата LMX:** `@mpd_t`.

```c
mpd_t * mpd_qnew ( void )
```

**Нативный результат:** `mpd_t *`.

**Форма вызова [`mpd_qnew`](../number.lm2#L10799):**

```lm2
number\decimal\mpdecimal\qnew()
```

**Реализация C:** [mpalloc.c:181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpalloc.c&lang=ru#line-181)

Источник: [mpalloc.c:178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpalloc.c&lang=ru#line-178) · [mpdecimal.h.in:785](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-785) · [Адаптер LMX: number.lm2:10793](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10793)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_745e861197f94930"></a>
## `mpd_qnew_size`

Выделите новую десятичную дробь с коэффициентом длины 'nwords'. В случае ошибки return value — NULL.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `nwords` | `mpd_ssize_t` | Требуемая вместимость коэффициента в словах mpd_uint_t. † |

**Тип результата LMX:** `@mpd_t`.

```c
mpd_t * mpd_qnew_size ( mpd_ssize_t nwords )
```

**Нативный результат:** `mpd_t *`.

**Форма вызова [`mpd_qnew_size`](../number.lm2#L10705):**

```lm2
number\decimal\mpdecimal\qnew_size(input_nwords)
```

<a id="worked-capi_745e861197f94930"></a>
**Пример на LMX · `mpd_qnew_size`**

Сохраним адрес, возвращённый `qnew_size`, и проверим его перед обращением к данным.

```lm2
@number\decimal\mpdecimal\mpd_t: address := number\decimal\mpdecimal\qnew_size(nwords)
int: hasAddress := address != 0
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

**Реализация C:** [mpalloc.c:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpalloc.c&lang=ru#line-152)

Источник: [mpalloc.c:149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpalloc.c&lang=ru#line-149) · [mpdecimal.h.in:787](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-787) · [Адаптер LMX: number.lm2:10699](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10699)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_5b9fecbb7b8cfaf0"></a>
## `mpd_qnext_minus`

Наибольшее представимое число, меньшее операнда.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи наибольшего представимого десятичного числа, меньшего a. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Десятичный аргумент для вычисления наибольшего представимого десятичного числа, меньшего a. |
| `ctx` | `const: @mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qnext_minus ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_qnext_minus`](../number.lm2#L8824):**

```lm2
number\decimal\mpdecimal\qnext_minus(input_result input_a input_ctx input_status)
```

**Реализация C:** [mpdecimal.c:6286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-6286)

Источник: [mpdecimal.c:6284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-6284) · [mpdecimal.h.in:481](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-481) · [Адаптер LMX: number.lm2:8691](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8691) · [mpdecimal.c:6286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-6286) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:8691](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8691)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_96d85cd8365ae635"></a>
## `mpd_qnext_plus`

Наименьшее представимое число, большее операнда.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи наименьшего представимого десятичного числа, большего a. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Десятичный аргумент для вычисления наименьшего представимого десятичного числа, большего a. |
| `ctx` | `const: @mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qnext_plus ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_qnext_plus`](../number.lm2#L8836):**

```lm2
number\decimal\mpdecimal\qnext_plus(input_result input_a input_ctx input_status)
```

**Реализация C:** [mpdecimal.c:6333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-6333)

Источник: [mpdecimal.c:6331](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-6331) · [mpdecimal.h.in:482](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-482) · [Адаптер LMX: number.lm2:8691](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8691) · [mpdecimal.c:6333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-6333) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:8691](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8691)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_e26da8851357f325"></a>
## `mpd_qnext_toward`

Число, ближайшее к первому операнду и направленное ко второму операнду.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи следующего представимого десятичного числа от a в направлении b. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Исходное десятичное число. |
| `b` | `const: @mpd_t` | [in] Целевое число, задающее направление шага среди представимых чисел. |
| `ctx` | `const: @mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qnext_toward ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_qnext_toward`](../number.lm2#L9185):**

```lm2
number\decimal\mpdecimal\qnext_toward(input_result input_a input_b input_ctx input_status)
```

**Реализация C:** [mpdecimal.c:6383](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-6383)

Источник: [mpdecimal.c:6378](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-6378) · [mpdecimal.h.in:483](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-483) · [Адаптер LMX: number.lm2:9070](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9070) · [mpdecimal.c:6383](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-6383) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:9070](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9070)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_488391b1388b7c4c"></a>
## `mpd_qor`

Логическое Или

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи поцифрового логического OR над a и b. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Первый логический десятичный операнд: неотрицательный, с нулевым показателем и цифрами коэффициента 0 или 1. |
| `b` | `const: @mpd_t` | [in] Второй логический десятичный операнд: неотрицательный, с нулевым показателем и цифрами коэффициента 0 или 1. |
| `ctx` | `const: @mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qor ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_qor`](../number.lm2#L9200):**

```lm2
number\decimal\mpdecimal\qor(input_result input_a input_b input_ctx input_status)
```

**Реализация C:** [mpdecimal.c:2870](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2870)

Источник: [mpdecimal.c:2868](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2868) · [mpdecimal.h.in:448](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-448) · [Адаптер LMX: number.lm2:9070](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9070) · [mpdecimal.c:2870](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2870) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:9070](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9070)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_6466e823e524dba1"></a>
## `mpd_qplus`

Как operator плюс.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a с округлением по контексту. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Десятичный аргумент для вычисления a с округлением по контексту. |
| `ctx` | `const: @mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qplus ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_qplus`](../number.lm2#L8848):**

```lm2
number\decimal\mpdecimal\qplus(input_result input_a input_ctx input_status)
```

**Реализация C:** [mpdecimal.c:6265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-6265)

Источник: [mpdecimal.c:6263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-6263) · [mpdecimal.h.in:480](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-480) · [Адаптер LMX: number.lm2:8691](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8691) · [mpdecimal.c:6265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-6265) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:8691](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8691)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_79193ceb05a901f3"></a>
## `mpd_qpow`

Степенная function: base**exp

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи base в степени exp. Хранимое числовое значение заменяется результатом. |
| `base` | `const: @mpd_t` | [in] Десятичное основание степени. |
| `exp` | `const: @mpd_t` | [in] Десятичный показатель степени. |
| `ctx` | `const: @mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qpow ( mpd_t * result , const mpd_t * base , const mpd_t * exp , const mpd_context_t * ctx , uint32_t * status )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_qpow`](../number.lm2#L9307):**

```lm2
number\decimal\mpdecimal\qpow(input_result input_base input_exp input_ctx input_status)
```

**Реализация C:** [mpdecimal.c:6851](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-6851)

Источник: [mpdecimal.c:6849](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-6849) · [mpdecimal.h.in:513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-513) · [Адаптер LMX: number.lm2:9291](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9291) · [mpdecimal.c:6851](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-6851) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:9291](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9291)

**По теме:** [DevDocs: pow (связанная операция C)](https://devdocs.io/c/numeric/math/pow) · [Википедия: Возведение в степень](https://ru.wikipedia.org/wiki/%D0%92%D0%BE%D0%B7%D0%B2%D0%B5%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5_%D0%B2_%D1%81%D1%82%D0%B5%D0%BF%D0%B5%D0%BD%D1%8C) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_af078543fe38acf7"></a>
## `mpd_qpowmod`

function powmod: (base**exp) % mod

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи base в степени exp по модулю mod. Хранимое числовое значение заменяется результатом. |
| `base` | `const: @mpd_t` | [in] Десятичное основание степени. |
| `exp` | `const: @mpd_t` | [in] Десятичный показатель степени. |
| `mod` | `const: @mpd_t` | [in] Модуль, по которому сокращается результат степени; операнды модульной степени должны иметь целые значения. |
| `ctx` | `const: @mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qpowmod ( mpd_t * result , const mpd_t * base , const mpd_t * exp , const mpd_t * mod , const mpd_context_t * ctx , uint32_t * status )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_qpowmod`](../number.lm2#L9353):**

```lm2
number\decimal\mpdecimal\qpowmod(input_result input_base input_exp input_mod input_ctx input_status)
```

**Реализация C:** [mpdecimal.c:6972](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-6972)

Источник: [mpdecimal.c:6970](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-6970) · [mpdecimal.h.in:514](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-514) · [Адаптер LMX: number.lm2:9334](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9334) · [mpdecimal.c:6972](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-6972) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:9334](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9334)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Возведение в степень](https://ru.wikipedia.org/wiki/%D0%92%D0%BE%D0%B7%D0%B2%D0%B5%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5_%D0%B2_%D1%81%D1%82%D0%B5%D0%BF%D0%B5%D0%BD%D1%8C) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_67cacf9280bf8050"></a>
## `mpd_qquantize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a, округлённого к показателю степени, заданному b. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Десятичное число, которое округляется к заданному кванту. |
| `b` | `const: @mpd_t` | [in] Десятичное число, показатель которого задаёт квант результата; коэффициент b не задаёт числовое значение результата. |
| `ctx` | `const: @mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qquantize ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_qquantize`](../number.lm2#L9213):**

```lm2
number\decimal\mpdecimal\qquantize(input_result input_a input_b input_ctx input_status)
```

**Реализация C:** [mpdecimal.c:7104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-7104)

Источник: [mpdecimal.h.in:484](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-484) · [Адаптер LMX: number.lm2:9070](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9070) · [mpdecimal.c:7104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-7104) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:9070](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9070)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Округление](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D1%80%D1%83%D0%B3%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

<a id="scenario-more_science_round_money_to_cents"></a>
**Округление денежной суммы до сотых**

Округлим десятичное 1.005 до двух знаков после точки. Режим HALF_EVEN округляет точную середину к ближайшему значению с чётной последней цифрой.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/extensions/base_mpdecimal.lm2"

RoundMoneyToCents:
    return: int
    run:
        number\decimal\mpdecimal\mpd_context_t: context
        uint32_t: status := 0
        number\decimal\defaultcontext(@context)
        context\prec := 28
        context\round := MpDecimalNative\roundHalfEven()
        context\traps := 0
        @number\decimal\mpdecimal\mpd_t: amount := number\decimal\qnew()
        @number\decimal\mpdecimal\mpd_t: quantum := number\decimal\qnew()
        @number\decimal\mpdecimal\mpd_t: rounded := number\decimal\qnew()
        Standard\assert(amount != 0 && quantum != 0 && rounded != 0)
        number\decimal\qset_string(amount "1.005" @context @status)
        number\decimal\qset_string(quantum "0.01" @context @status)
        Standard\assert(status = 0)
        number\decimal\qquantize(rounded amount quantum @context @status)
        Standard\assert(status = (MpDecimalNative\roundedFlag() | MpDecimalNative\inexactFlag()))
        @char: text := number\decimal\to_sci(rounded 1)
        Standard\assert(text != 0)
        Standard\assert(Standard\strcmp(text "1.00") = 0)
        MpDecimalNative\freeText(text)
        number\decimal\del(rounded)
        number\decimal\del(quantum)
        number\decimal\del(amount)
        Standard\puts("HALF_EVEN: 1.005 -> 1.00; Rounded + Inexact")
        return: 0
```

Получаем 1.00. Флаги Rounded и Inexact показывают, что округление выполнено и исходное значение изменилось; строки и десятичные объекты освобождаются.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_round_money_to_cents.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_round_money_to_cents.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_e485cf6bd2ae63ed"></a>
## `mpd_qreduce`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a с удалёнными незначащими завершающими нулями коэффициента. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Десятичный аргумент для вычисления a с удалёнными незначащими завершающими нулями коэффициента. |
| `ctx` | `const: @mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qreduce ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_qreduce`](../number.lm2#L8859):**

```lm2
number\decimal\mpdecimal\qreduce(input_result input_a input_ctx input_status)
```

**Реализация C:** [mpdecimal.c:7178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-7178)

Источник: [mpdecimal.h.in:487](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-487) · [Адаптер LMX: number.lm2:8691](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8691) · [mpdecimal.c:7178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-7178) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:8691](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8691)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_1673691791886939"></a>
## `mpd_qrem`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@mpd_t` | [out] Подготовленный десятичный объект для записи остатка от деления a на b. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Делимое, остаток которого вычисляется. |
| `b` | `const: @mpd_t` | [in] Делитель, по которому вычисляется остаток. |
| `ctx` | `const: @mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qrem ( mpd_t * r , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_qrem`](../number.lm2#L9015):**

```lm2
number\decimal\mpdecimal\qrem(input_r input_a input_b input_ctx input_status)
```

**Реализация C:** [mpdecimal.c:7215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-7215)

Источник: [mpdecimal.h.in:510](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-510) · [Адаптер LMX: number.lm2:9000](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9000) · [mpdecimal.c:7215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-7215) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:9000](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9000)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_df72f2e9d547c6ed"></a>
## `mpd_qrem_near`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@mpd_t` | [out] Подготовленный десятичный объект для записи остатка для ближайшего целого частного; при равенстве выбирается чётное частное. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Делимое. |
| `b` | `const: @mpd_t` | [in] Делитель. |
| `ctx` | `const: @mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qrem_near ( mpd_t * r , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_qrem_near`](../number.lm2#L9027):**

```lm2
number\decimal\mpdecimal\qrem_near(input_r input_a input_b input_ctx input_status)
```

**Реализация C:** [mpdecimal.c:7252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-7252)

Источник: [mpdecimal.h.in:511](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-511) · [Адаптер LMX: number.lm2:9000](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9000) · [mpdecimal.c:7252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-7252) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:9000](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9000)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_c04bca4415f09a4d"></a>
## `mpd_qrescale`

Измените масштаб числа так, чтобы оно имело показатель 'exp'. Не учитывает точность context, emax, emin, но использует режим округления. Специальные номера спокойно копируются. Ограничения:

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a, приведённого к десятичному показателю exp. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Десятичное число, квант которого изменяется. |
| `exp` | `mpd_ssize_t` | [in] Требуемый десятичный показатель результата, задающий позицию младшей цифры коэффициента. |
| `ctx` | `const: @mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qrescale ( mpd_t * result , const mpd_t * a , mpd_ssize_t exp , const mpd_context_t * ctx , uint32_t * status )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_qrescale`](../number.lm2#L8358):**

```lm2
number\decimal\mpdecimal\qrescale(input_result input_a input_exp input_ctx input_status)
```

<details>
<summary>Подробности из документации библиотеки</summary>

MPD_MIN_ETINY <= exp <= MPD_MAX_EMAX+1
result->цифры <= MPD_MAX_PREC+1

</details>

**Реализация C:** [mpdecimal.c:7403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-7403)

Источник: [mpdecimal.c:7394](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-7394) · [mpdecimal.h.in:485](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-485) · [Адаптер LMX: number.lm2:8340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8340) · [mpdecimal.c:7403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-7403) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:8340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8340)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Округление](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D1%80%D1%83%D0%B3%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_c39d576f5003d26d"></a>
## `mpd_qrescale_fmt`

То же, что mpd_qrescale, но с ослабленными ограничениями. Результат этой function следует использовать только для форматирования числа и никогда в качестве входных данных для других операций.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a, приведённого к десятичному показателю exp. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Десятичное число, квант которого изменяется. |
| `exp` | `mpd_ssize_t` | [in] Требуемый десятичный показатель результата, задающий позицию младшей цифры коэффициента. |
| `ctx` | `const: @mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qrescale_fmt ( mpd_t * result , const mpd_t * a , mpd_ssize_t exp , const mpd_context_t * ctx , uint32_t * status )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_qrescale_fmt`](../number.lm2#L8373):**

```lm2
number\decimal\mpdecimal\qrescale_fmt(input_result input_a input_exp input_ctx input_status)
```

<details>
<summary>Подробности из документации библиотеки</summary>

MPD_MIN_ETINY-MPD_MAX_PREC <= exp <= MPD_MAX_EMAX+1
result->цифры <= MPD_MAX_PREC+1

</details>

**Реализация C:** [mpdecimal.c:7423](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-7423)

Источник: [mpdecimal.c:7414](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-7414) · [mpdecimal.h.in:486](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-486) · [Адаптер LMX: number.lm2:8340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8340) · [mpdecimal.c:7423](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-7423) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:8340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8340)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Округление](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D1%80%D1%83%D0%B3%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_920e4c6e112d2fa5"></a>
## `mpd_qresize`

Измените размер коэффициента. Существующие данные до 'nwords' остаются нетронутыми. В случае успеха верните 1, в противном случае — 0.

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

**Нативный результат:** `int`.

**Форма вызова [`mpd_qresize`](../number.lm2#L7893):**

```lm2
number\decimal\mpdecimal\qresize(input_result input_nwords input_status)
```

<details>
<summary>Подробности из документации библиотеки</summary>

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

</details>

**Реализация C:** [mpdecimal.c:498](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-498)

Источник: [mpdecimal.c:473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-473) · [mpdecimal.h.in:791](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-791) · [Адаптер LMX: number.lm2:7881](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7881) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:7881](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7881)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_3a751992f1d4af59"></a>
## `mpd_qresize_zero`

То же, что mpd_qresize, но полный коэффициент (включая старую область memory!) инициализируется нулем.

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

**Нативный результат:** `int`.

**Форма вызова [`mpd_qresize_zero`](../number.lm2#L7903):**

```lm2
number\decimal\mpdecimal\qresize_zero(input_result input_nwords input_status)
```

**Реализация C:** [mpdecimal.c:543](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-543)

Источник: [mpdecimal.c:540](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-540) · [mpdecimal.h.in:792](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-792) · [Адаптер LMX: number.lm2:7881](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7881) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:7881](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7881)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_c9a9330bfe182707"></a>
## `mpd_qrotate`

Поверните коэффициент 'a' на цифры 'b'. 'b' должно быть integer с показателем 0.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи коэффициента a, циклически сдвинутого на b десятичных цифр в пределах точности контекста. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Десятичное число, цифры коэффициента которого циклически сдвигаются. |
| `b` | `const: @mpd_t` | [in] Знаковое число цифр, представленное как целое с нулевым показателем; положительное означает сдвиг влево, отрицательное — вправо. |
| `ctx` | `const: @mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qrotate ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_qrotate`](../number.lm2#L9227):**

```lm2
number\decimal\mpdecimal\qrotate(input_result input_a input_b input_ctx input_status)
```

**Реализация C:** [mpdecimal.c:2966](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2966)

Источник: [mpdecimal.c:2961](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2961) · [mpdecimal.h.in:453](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-453) · [Адаптер LMX: number.lm2:9070](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9070) · [mpdecimal.c:2966](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2966) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:9070](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9070)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_6ac06cb7ec3cc9c9"></a>
## `mpd_qround_to_int`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a, округлённого до целого по режиму контекста. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Десятичный аргумент для вычисления a, округлённого до целого по режиму контекста. |
| `ctx` | `const: @mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qround_to_int ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_qround_to_int`](../number.lm2#L8871):**

```lm2
number\decimal\mpdecimal\qround_to_int(input_result input_a input_ctx input_status)
```

**Реализация C:** [mpdecimal.c:7483](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-7483)

Источник: [mpdecimal.h.in:469](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-469) · [Адаптер LMX: number.lm2:8691](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8691) · [mpdecimal.c:7483](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-7483) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:8691](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8691)

**По теме:** [DevDocs: Числовые преобразования в C: по теме](https://devdocs.io/c/language/conversion) · [Википедия: Округление](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D1%80%D1%83%D0%B3%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_8956a9c8b7048a50"></a>
## `mpd_qround_to_intx`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a, округлённого до целого с сообщением о неточности и округлении. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Десятичный аргумент для вычисления a, округлённого до целого с сообщением о неточности и округлении. |
| `ctx` | `const: @mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qround_to_intx ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_qround_to_intx`](../number.lm2#L8883):**

```lm2
number\decimal\mpdecimal\qround_to_intx(input_result input_a input_ctx input_status)
```

**Реализация C:** [mpdecimal.c:7476](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-7476)

Источник: [mpdecimal.h.in:468](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-468) · [Адаптер LMX: number.lm2:8691](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8691) · [mpdecimal.c:7476](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-7476) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:8691](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8691)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Округление](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D1%80%D1%83%D0%B3%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_2db6aa67476e26f4"></a>
## `mpd_qscaleb`

b должно быть integer с показателем 0 и находиться в диапазоне +-2*(emax + prec). XXX: На мой взгляд +-(2*emax + prec) было бы более разумно. Результатом является a со значением b, добавленным к его показателю.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a, умноженного на 10 в степени b. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Десятичное число, показатель которого изменяется. |
| `b` | `const: @mpd_t` | [in] Целое приращение показателя, представленное с нулевым десятичным показателем; реализация проверяет допустимый диапазон, зависящий от контекста. |
| `ctx` | `const: @mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qscaleb ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_qscaleb`](../number.lm2#L9242):**

```lm2
number\decimal\mpdecimal\qscaleb(input_result input_a input_b input_ctx input_status)
```

**Реализация C:** [mpdecimal.c:3042](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3042)

Источник: [mpdecimal.c:3036](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3036) · [mpdecimal.h.in:449](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-449) · [Адаптер LMX: number.lm2:9070](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9070) · [mpdecimal.c:3042](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3042) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:9070](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9070)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_30a11435d6e09686"></a>
## `mpd_qset_i32`

спокойно установите десятичную дробь из int32_t

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи переданного нативного целого в виде десятичного числа. Хранимое числовое значение заменяется результатом. |
| `a` | `int32_t` | [in] Нативное целое, которое записывается в десятичный объект. |
| `ctx` | `const: @mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qset_i32 ( mpd_t * result , int32_t a , const mpd_context_t * ctx , uint32_t * status )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_qset_i32`](../number.lm2#L7667):**

```lm2
number\decimal\mpdecimal\qset_i32(input_result input_a input_ctx input_status)
```

**Реализация C:** [mpdecimal.c:1183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1183)

Источник: [mpdecimal.c:1181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1181) · [mpdecimal.h.in:403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-403) · [Адаптер LMX: number.lm2:7653](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7653) · [mpdecimal.c:1183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1183) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:7653](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7653)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_e90730f1fcd7cc7e"></a>
## `mpd_qset_i64`

спокойно установите десятичную дробь из int64_t

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи переданного нативного целого в виде десятичного числа. Хранимое числовое значение заменяется результатом. |
| `a` | `int64_t` | [in] Нативное целое, которое записывается в десятичный объект. |
| `ctx` | `const: @mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qset_i64 ( mpd_t * result , int64_t a , const mpd_context_t * ctx , uint32_t * status )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_qset_i64`](../number.lm2#L7724):**

```lm2
number\decimal\mpdecimal\qset_i64(input_result input_a input_ctx input_status)
```

**Реализация C:** [mpdecimal.c:1262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1262)

Источник: [mpdecimal.c:1260](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1260) · [mpdecimal.h.in:407](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-407) · [Адаптер LMX: number.lm2:7710](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7710) · [mpdecimal.c:1262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1262) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:7710](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7710)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_c79286b082b0cf21"></a>
## `mpd_qset_i64_exact`

спокойно установите десятичную дробь из int64_t, используйте maxcontext для преобразования

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `a` | `int64_t` | Нативное 64-битное целое для точной записи в десятичный объект. † |
| `status` | `@uint32_t` | Накопитель битовых флагов, в который побитовым OR добавляются состояния арифметики, преобразования или выделения памяти. † |

```c
void mpd_qset_i64_exact ( mpd_t * result , int64_t a , uint32_t * status )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_qset_i64_exact`](../number.lm2#L7778):**

```lm2
number\decimal\mpdecimal\qset_i64_exact(input_result input_a input_status)
```

**Реализация C:** [mpdecimal.c:1274](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1274)

Источник: [mpdecimal.c:1272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1272) · [mpdecimal.h.in:409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-409) · [Адаптер LMX: number.lm2:7767](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7767) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:7767](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7767)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_a477bc711ace37b5"></a>
## `mpd_qset_ssize`

спокойно присвойте integer type C mpd_t

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи переданного нативного целого в виде десятичного числа. Хранимое числовое значение заменяется результатом. |
| `a` | `mpd_ssize_t` | [in] Нативное целое, которое записывается в десятичный объект. |
| `ctx` | `const: @mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qset_ssize ( mpd_t * result , mpd_ssize_t a , const mpd_context_t * ctx , uint32_t * status )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_qset_ssize`](../number.lm2#L7812):**

```lm2
number\decimal\mpdecimal\qset_ssize(input_result input_a input_ctx input_status)
```

<details>
<summary>Подробности из документации библиотеки</summary>

спокойно установите десятичную дробь из mpd_ssize_t

</details>

**Реализация C:** [mpdecimal.c:1165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1165)

Источник: [mpdecimal.c:1163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1163) · [mpdecimal.h.in:401](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-401) · [Адаптер LMX: number.lm2:7798](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7798) · [mpdecimal.h.in:402](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-402) · [Адаптер LMX: number.lm2:7798](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7798) · [mpdecimal.c:1165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1165) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:7798](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7798)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_b790c46b3c00b5e5"></a>
## `mpd_qset_string`

присвоение из string

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `@mpd_t` | [out] Подготовленный десятичный объект для записи десятичного значения, разобранного из s. Хранимое числовое значение заменяется результатом. |
| `s` | `const: @char` | [in] Завершённый нулём текст десятичного числа: знак, коэффициент, необязательный показатель либо поддерживаемая запись специального значения. |
| `ctx` | `const: @mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qset_string ( mpd_t * dec , const char * s , const mpd_context_t * ctx , uint32_t * status )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_qset_string`](../number.lm2#L7521):**

```lm2
number\decimal\mpdecimal\qset_string(input_dec input_s input_ctx input_status)
```

<details>
<summary>Подробности из документации библиотеки</summary>

преобразовать string символов в десятичную дробь

</details>

**Реализация C:** [io.c:198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=ru#line-198)

Источник: [io.c:196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=ru#line-196) · [mpdecimal.h.in:389](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-389) · [Адаптер LMX: number.lm2:7506](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7506) · [mpdecimal.h.in:390](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-390) · [Адаптер LMX: number.lm2:7506](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7506) · [io.c:198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=ru#line-198) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:7506](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7506)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Экспоненциальная запись](https://ru.wikipedia.org/wiki/%D0%AD%D0%BA%D1%81%D0%BF%D0%BE%D0%BD%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_9c6a984297435eba"></a>
## `mpd_qset_string_exact`

преобразовать string символов в десятичную дробь, использовать maxcontext для преобразования

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `@mpd_t` | [out] Подготовленный десятичный объект для записи десятичного значения, разобранного из s. Хранимое числовое значение заменяется результатом. |
| `s` | `const: @char` | [in] Завершённый нулём текст десятичного числа: знак, коэффициент, необязательный показатель либо поддерживаемая запись специального значения. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qset_string_exact ( mpd_t * dec , const char * s , uint32_t * status )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_qset_string_exact`](../number.lm2#L7554):**

```lm2
number\decimal\mpdecimal\qset_string_exact(input_dec input_s input_status)
```

**Реализация C:** [io.c:330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=ru#line-330)

Источник: [io.c:328](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=ru#line-328) · [mpdecimal.h.in:391](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-391) · [Адаптер LMX: number.lm2:7542](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7542) · [io.c:330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=ru#line-330) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:7542](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7542)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Экспоненциальная запись](https://ru.wikipedia.org/wiki/%D0%AD%D0%BA%D1%81%D0%BF%D0%BE%D0%BD%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_ac12e26543937568"></a>
## `mpd_qset_u32`

спокойно установите десятичную дробь из uint32_t

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи переданного нативного целого в виде десятичного числа. Хранимое числовое значение заменяется результатом. |
| `a` | `uint32_t` | [in] Нативное целое, которое записывается в десятичный объект. |
| `ctx` | `const: @mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qset_u32 ( mpd_t * result , uint32_t a , const mpd_context_t * ctx , uint32_t * status )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_qset_u32`](../number.lm2#L10296):**

```lm2
number\decimal\mpdecimal\qset_u32(input_result input_a input_ctx input_status)
```

**Реализация C:** [mpdecimal.c:1191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1191)

Источник: [mpdecimal.c:1189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1189) · [mpdecimal.h.in:405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-405) · [Адаптер LMX: number.lm2:10282](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10282) · [mpdecimal.c:1191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1191) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:10282](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10282)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_beabe232dc00a5ce"></a>
## `mpd_qset_u64`

спокойно установите десятичную дробь из uint64_t

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи переданного нативного целого в виде десятичного числа. Хранимое числовое значение заменяется результатом. |
| `a` | `uint64_t` | [in] Нативное целое, которое записывается в десятичный объект. |
| `ctx` | `const: @mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qset_u64 ( mpd_t * result , uint64_t a , const mpd_context_t * ctx , uint32_t * status )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_qset_u64`](../number.lm2#L10370):**

```lm2
number\decimal\mpdecimal\qset_u64(input_result input_a input_ctx input_status)
```

**Реализация C:** [mpdecimal.c:1295](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1295)

Источник: [mpdecimal.c:1293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1293) · [mpdecimal.h.in:408](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-408) · [Адаптер LMX: number.lm2:10356](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10356) · [mpdecimal.c:1295](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1295) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:10356](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10356)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_b38e775e5300a3e0"></a>
## `mpd_qset_u64_exact`

спокойно установите десятичную дробь из uint64_t, используйте maxcontext для преобразования

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `a` | `uint64_t` | Нативное 64-битное целое для точной записи в десятичный объект. † |
| `status` | `@uint32_t` | Накопитель битовых флагов, в который побитовым OR добавляются состояния арифметики, преобразования или выделения памяти. † |

```c
void mpd_qset_u64_exact ( mpd_t * result , uint64_t a , uint32_t * status )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_qset_u64_exact`](../number.lm2#L10424):**

```lm2
number\decimal\mpdecimal\qset_u64_exact(input_result input_a input_status)
```

**Реализация C:** [mpdecimal.c:1307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1307)

Источник: [mpdecimal.c:1305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1305) · [mpdecimal.h.in:410](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-410) · [Адаптер LMX: number.lm2:10413](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10413) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:10413](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10413)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_9e47ba39072b00e2"></a>
## `mpd_qset_uint`

спокойно установите десятичную дробь из mpd_uint_t

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи переданного нативного целого в виде десятичного числа. Хранимое числовое значение заменяется результатом. |
| `a` | `mpd_uint_t` | [in] Нативное целое, которое записывается в десятичный объект. |
| `ctx` | `const: @mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qset_uint ( mpd_t * result , mpd_uint_t a , const mpd_context_t * ctx , uint32_t * status )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_qset_uint`](../number.lm2#L7938):**

```lm2
number\decimal\mpdecimal\qset_uint(input_result input_a input_ctx input_status)
```

**Реализация C:** [mpdecimal.c:1174](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1174)

Источник: [mpdecimal.c:1172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1172) · [mpdecimal.h.in:404](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-404) · [Адаптер LMX: number.lm2:7924](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7924) · [mpdecimal.c:1174](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1174) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:7924](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7924)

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

**Форма вызова [`mpd_qsetclamp`](../number.lm2#L7387):**

```lm2
number\decimal\mpdecimal\qsetclamp(input_ctx input_c)
```

**Реализация C:** [context.c:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=ru#line-257)

Источник: [mpdecimal.h.in:291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-291) · [Адаптер LMX: number.lm2:7379](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7379) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [Адаптер LMX: number.lm2:7379](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7379)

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

**Форма вызова [`mpd_qsetcr`](../number.lm2#L7394):**

```lm2
number\decimal\mpdecimal\qsetcr(input_ctx input_c)
```

**Реализация C:** [context.c:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=ru#line-267)

Источник: [mpdecimal.h.in:292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-292) · [Адаптер LMX: number.lm2:7379](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7379) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [Адаптер LMX: number.lm2:7379](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7379)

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

**Форма вызова [`mpd_qsetemax`](../number.lm2#L7419):**

```lm2
number\decimal\mpdecimal\qsetemax(input_ctx input_emax)
```

**Реализация C:** [context.c:207](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=ru#line-207)

Источник: [mpdecimal.h.in:286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-286) · [Адаптер LMX: number.lm2:7411](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7411) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [Адаптер LMX: number.lm2:7411](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7411)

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

**Форма вызова [`mpd_qsetemin`](../number.lm2#L7431):**

```lm2
number\decimal\mpdecimal\qsetemin(input_ctx input_emin)
```

**Реализация C:** [context.c:217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=ru#line-217)

Источник: [mpdecimal.h.in:287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-287) · [Адаптер LMX: number.lm2:7423](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7423) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [Адаптер LMX: number.lm2:7423](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7423)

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

**Форма вызова [`mpd_qsetprec`](../number.lm2#L7443):**

```lm2
number\decimal\mpdecimal\qsetprec(input_ctx input_prec)
```

**Реализация C:** [context.c:197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=ru#line-197)

Источник: [mpdecimal.h.in:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-285) · [Адаптер LMX: number.lm2:7435](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7435) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [Адаптер LMX: number.lm2:7435](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7435)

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

**Форма вызова [`mpd_qsetround`](../number.lm2#L7406):**

```lm2
number\decimal\mpdecimal\qsetround(input_ctx input_newround)
```

**Реализация C:** [context.c:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=ru#line-227)

Источник: [mpdecimal.h.in:288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-288) · [Адаптер LMX: number.lm2:7398](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7398) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [Адаптер LMX: number.lm2:7398](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7398)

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

**Форма вызова [`mpd_qsetstatus`](../number.lm2#L7467):**

```lm2
number\decimal\mpdecimal\qsetstatus(input_ctx input_flags)
```

**Реализация C:** [context.c:247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=ru#line-247)

Источник: [mpdecimal.h.in:290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-290) · [Адаптер LMX: number.lm2:7459](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7459) · [context.c:246](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=ru#line-246) · [mpdecimal.h.in:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-216) · [Адаптер LMX: number.lm2:7459](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7459)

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

**Форма вызова [`mpd_qsettraps`](../number.lm2#L7474):**

```lm2
number\decimal\mpdecimal\qsettraps(input_ctx input_flags)
```

**Реализация C:** [context.c:237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=ru#line-237)

Источник: [mpdecimal.h.in:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-289) · [Адаптер LMX: number.lm2:7459](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7459) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [Адаптер LMX: number.lm2:7459](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7459)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_c8c308eeae705e29"></a>
## `mpd_qshift`

То же, что и mpd_shiftn(), но сдвиг задается десятичной дробью b, которая должна быть integer с нулевым показателем степени. Бесконечность остается бесконечностью.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи коэффициента a, сдвинутого на b десятичных цифр. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Десятичное число, коэффициент которого сдвигается. |
| `b` | `const: @mpd_t` | [in] Знаковое число десятичных цифр сдвига, представленное как целое с нулевым показателем; положительное задаёт сдвиг влево, отрицательное — вправо. |
| `ctx` | `const: @mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qshift ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_qshift`](../number.lm2#L9257):**

```lm2
number\decimal\mpdecimal\qshift(input_result input_a input_b input_ctx input_status)
```

**Реализация C:** [mpdecimal.c:3144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3144)

Источник: [mpdecimal.c:3139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3139) · [mpdecimal.h.in:457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-457) · [Адаптер LMX: number.lm2:9070](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9070) · [mpdecimal.c:3144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3144) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:9070](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9070)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_658f87de6557b09a"></a>
## `mpd_qshiftl`

Сдвиг коэффициента операнда влево, без проверки специальных значений. Оба операнда могут быть одним и тем же pointer. Если длину результата необходимо увеличить, mpd_qresize() может завершиться неудачей с MPD_Malloc_error.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `a` | `const: @mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `n` | `mpd_ssize_t` | Число десятичных цифр коэффициента для сдвига влево или вправо. † |
| `status` | `@uint32_t` | Накопитель битовых флагов, в который побитовым OR добавляются состояния арифметики, преобразования или выделения памяти. † |

**Тип результата LMX:** `int`.

```c
int mpd_qshiftl ( mpd_t * result , const mpd_t * a , mpd_ssize_t n , uint32_t * status )
```

**Нативный результат:** `int`.

**Форма вызова [`mpd_qshiftl`](../number.lm2#L8530):**

```lm2
number\decimal\mpdecimal\qshiftl(input_result input_a input_n input_status)
```

**Реализация C:** [mpdecimal.c:2503](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2503)

Источник: [mpdecimal.c:2497](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2497) · [mpdecimal.h.in:454](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-454) · [Адаптер LMX: number.lm2:8514](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8514) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:8514](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8514)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_8eeb727359cdd77d"></a>
## `mpd_qshiftn`

Сдвиньте коэффициент на n цифр, положительное n — сдвиг влево. В случае сдвига влево результат обезглавливается, чтобы соответствовать точности context. Если вы этого не хотите, используйте mpd_shiftl().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `a` | `const: @mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `n` | `mpd_ssize_t` | Знаковое число десятичных позиций сдвига; знак выбирает сдвиг влево либо вправо. † |
| `ctx` | `const: @mpd_context_t` | Контекст десятичной арифметики: точность, границы показателя степени, режим округления, перехватываемые состояния и флаги состояния. |
| `status` | `@uint32_t` | Накопитель битовых флагов, в который побитовым OR добавляются состояния арифметики, преобразования или выделения памяти. † |

```c
void mpd_qshiftn ( mpd_t * result , const mpd_t * a , mpd_ssize_t n , const mpd_context_t * ctx , uint32_t * status )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_qshiftn`](../number.lm2#L8395):**

```lm2
number\decimal\mpdecimal\qshiftn(input_result input_a input_n input_ctx input_status)
```

**Реализация C:** [mpdecimal.c:3112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3112)

Источник: [mpdecimal.c:3106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3106) · [mpdecimal.h.in:458](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-458) · [Адаптер LMX: number.lm2:8377](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8377) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:8377](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8377) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [Адаптер LMX: number.lm2:8377](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8377)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_4f304f75db6656d5"></a>
## `mpd_qshiftr`

Сдвиг коэффициента операнда вправо, без проверки специальных значений. Оба операнда могут быть одним и тем же pointer. Возвращает индикатор округления, который будет использоваться функцией mpd_rnd_incr(). Если длину результата необходимо увеличить, mpd_qcopy() или mpd_qresize() может завершиться неудачей с MPD_Malloc_error. В этих случаях возвращается MPD_UINT_MAX.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `a` | `const: @mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `n` | `mpd_ssize_t` | Число десятичных цифр коэффициента для сдвига влево или вправо. † |
| `status` | `@uint32_t` | Накопитель битовых флагов, в который побитовым OR добавляются состояния арифметики, преобразования или выделения памяти. † |

**Тип результата LMX:** `mpd_uint_t`.

```c
mpd_uint_t mpd_qshiftr ( mpd_t * result , const mpd_t * a , mpd_ssize_t n , uint32_t * status )
```

**Нативный результат:** `mpd_uint_t`.

**Форма вызова [`mpd_qshiftr`](../number.lm2#L8551):**

```lm2
number\decimal\mpdecimal\qshiftr(input_result input_a input_n input_status)
```

**Реализация C:** [mpdecimal.c:2630](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2630)

Источник: [mpdecimal.c:2622](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2622) · [mpdecimal.h.in:455](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-455) · [Адаптер LMX: number.lm2:8534](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8534) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:8534](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8534)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_749f22bbac3b28ab"></a>
## `mpd_qshiftr_inplace`

Заместительный сдвиг коэффициента вправо, без проверки на спец. Возвращает индикатор округления для mpd_rnd_incr(). function не может дать сбой.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `n` | `mpd_ssize_t` | Число десятичных цифр коэффициента для сдвига влево или вправо. † |

**Тип результата LMX:** `mpd_uint_t`.

```c
mpd_uint_t mpd_qshiftr_inplace ( mpd_t * result , mpd_ssize_t n )
```

**Нативный результат:** `mpd_uint_t`.

**Форма вызова [`mpd_qshiftr_inplace`](../number.lm2#L7793):**

```lm2
number\decimal\mpdecimal\qshiftr_inplace(input_result input_n)
```

<a id="worked-capi_749f22bbac3b28ab"></a>
**Пример на LMX · `mpd_qshiftr_inplace`**

Соберём входные данные для `qshiftr_inplace` в одном описании метода.

```lm2
ReadQshiftrInplace:
    @number\decimal\mpdecimal\mpd_t: givenResult
    number\decimal\mpdecimal\mpd_ssize_t: n
    return: number\decimal\mpdecimal\mpd_uint_t
    run:
        return: number\decimal\mpdecimal\qshiftr_inplace(givenResult n)
```

При вызове `run` получим значение типа `mpd_uint_t`. Его можно передать следующему методу с таким же типом входа.

**Реализация C:** [mpdecimal.c:2593](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2593)

Источник: [mpdecimal.c:2587](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2587) · [mpdecimal.h.in:456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-456) · [Адаптер LMX: number.lm2:7783](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7783) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:7783](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7783)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_f86e399e7488426c"></a>
## `mpd_qsqrt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи квадратного корня из a. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Десятичный аргумент для вычисления квадратного корня из a. |
| `ctx` | `const: @mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qsqrt ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_qsqrt`](../number.lm2#L8894):**

```lm2
number\decimal\mpdecimal\qsqrt(input_result input_a input_ctx input_status)
```

**Реализация C:** [mpdecimal.c:8168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-8168)

Источник: [mpdecimal.h.in:519](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-519) · [Адаптер LMX: number.lm2:8691](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8691) · [mpdecimal.c:8168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-8168) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:8691](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8691)

**По теме:** [DevDocs: sqrt (связанная операция C)](https://devdocs.io/c/numeric/math/sqrt) · [Википедия: Корень (математика)](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D0%B5%D0%BD%D1%8C_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_e163903178c6d215"></a>
## `mpd_qsset_i32`

спокойно установите статическую десятичную дробь из int32_t

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Статический десятичный объект с уже подготовленным буфером коэффициента минимум на два слова mpd_uint_t для записи переданного нативного целого в виде десятичного числа. Этот вариант непосредственно использует переданный буфер. |
| `a` | `int32_t` | [in] Нативное целое, которое записывается в десятичный объект. |
| `ctx` | `const: @mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qsset_i32 ( mpd_t * result , int32_t a , const mpd_context_t * ctx , uint32_t * status )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_qsset_i32`](../number.lm2#L7680):**

```lm2
number\decimal\mpdecimal\qsset_i32(input_result input_a input_ctx input_status)
```

**Реализация C:** [mpdecimal.c:1131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1131)

Источник: [mpdecimal.c:1129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1129) · [mpdecimal.h.in:415](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-415) · [Адаптер LMX: number.lm2:7653](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7653) · [mpdecimal.c:1131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1131) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:7653](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7653)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_13254895d9bdcdab"></a>
## `mpd_qsset_i64`

спокойно установите статическую десятичную дробь из int64_t

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Статический десятичный объект с уже подготовленным буфером коэффициента минимум на два слова mpd_uint_t для записи переданного нативного целого в виде десятичного числа. Этот вариант непосредственно использует переданный буфер. |
| `a` | `int64_t` | [in] Нативное целое, которое записывается в десятичный объект. |
| `ctx` | `const: @mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qsset_i64 ( mpd_t * result , int64_t a , const mpd_context_t * ctx , uint32_t * status )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_qsset_i64`](../number.lm2#L7737):**

```lm2
number\decimal\mpdecimal\qsset_i64(input_result input_a input_ctx input_status)
```

**Реализация C:** [mpdecimal.c:1148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1148)

Источник: [mpdecimal.c:1146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1146) · [mpdecimal.h.in:667](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-667) · [Адаптер LMX: number.lm2:7710](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7710) · [mpdecimal.c:1148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1148) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:7710](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7710)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_0cebec6b55f2d282"></a>
## `mpd_qsset_ssize`

спокойно присвойте integer type C mpd_t со статическим коэффициентом

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Статический десятичный объект с уже подготовленным буфером коэффициента минимум на два слова mpd_uint_t для записи переданного нативного целого в виде десятичного числа. Этот вариант непосредственно использует переданный буфер. |
| `a` | `mpd_ssize_t` | [in] Нативное целое, которое записывается в десятичный объект. |
| `ctx` | `const: @mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qsset_ssize ( mpd_t * result , mpd_ssize_t a , const mpd_context_t * ctx , uint32_t * status )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_qsset_ssize`](../number.lm2#L7825):**

```lm2
number\decimal\mpdecimal\qsset_ssize(input_result input_a input_ctx input_status)
```

<details>
<summary>Подробности из документации библиотеки</summary>

спокойно установите статическую десятичную дробь из mpd_ssize_t

</details>

**Реализация C:** [mpdecimal.c:1097](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1097)

Источник: [mpdecimal.c:1095](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1095) · [mpdecimal.h.in:413](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-413) · [Адаптер LMX: number.lm2:7798](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7798) · [mpdecimal.h.in:414](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-414) · [Адаптер LMX: number.lm2:7798](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7798) · [mpdecimal.c:1097](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1097) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:7798](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7798)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_811b08b4f675a6e2"></a>
## `mpd_qsset_u32`

спокойно установите статическую десятичную дробь из uint32_t

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Статический десятичный объект с уже подготовленным буфером коэффициента минимум на два слова mpd_uint_t для записи переданного нативного целого в виде десятичного числа. Этот вариант непосредственно использует переданный буфер. |
| `a` | `uint32_t` | [in] Нативное целое, которое записывается в десятичный объект. |
| `ctx` | `const: @mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qsset_u32 ( mpd_t * result , uint32_t a , const mpd_context_t * ctx , uint32_t * status )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_qsset_u32`](../number.lm2#L10309):**

```lm2
number\decimal\mpdecimal\qsset_u32(input_result input_a input_ctx input_status)
```

**Реализация C:** [mpdecimal.c:1139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1139)

Источник: [mpdecimal.c:1137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1137) · [mpdecimal.h.in:417](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-417) · [Адаптер LMX: number.lm2:10282](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10282) · [mpdecimal.c:1139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1139) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:10282](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10282)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_e942bb9198ed978d"></a>
## `mpd_qsset_u64`

спокойно установите статическую десятичную дробь из uint64_t

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Статический десятичный объект с уже подготовленным буфером коэффициента минимум на два слова mpd_uint_t для записи переданного нативного целого в виде десятичного числа. Этот вариант непосредственно использует переданный буфер. |
| `a` | `uint64_t` | [in] Нативное целое, которое записывается в десятичный объект. |
| `ctx` | `const: @mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qsset_u64 ( mpd_t * result , uint64_t a , const mpd_context_t * ctx , uint32_t * status )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_qsset_u64`](../number.lm2#L10383):**

```lm2
number\decimal\mpdecimal\qsset_u64(input_result input_a input_ctx input_status)
```

**Реализация C:** [mpdecimal.c:1156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1156)

Источник: [mpdecimal.c:1154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1154) · [mpdecimal.h.in:668](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-668) · [Адаптер LMX: number.lm2:10356](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10356) · [mpdecimal.c:1156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1156) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:10356](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10356)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_f37720e9e6a0f6bf"></a>
## `mpd_qsset_uint`

спокойно установите статическую десятичную дробь из mpd_uint_t

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Статический десятичный объект с уже подготовленным буфером коэффициента минимум на два слова mpd_uint_t для записи переданного нативного целого в виде десятичного числа. Этот вариант непосредственно использует переданный буфер. |
| `a` | `mpd_uint_t` | [in] Нативное целое, которое записывается в десятичный объект. |
| `ctx` | `const: @mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qsset_uint ( mpd_t * result , mpd_uint_t a , const mpd_context_t * ctx , uint32_t * status )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_qsset_uint`](../number.lm2#L7951):**

```lm2
number\decimal\mpdecimal\qsset_uint(input_result input_a input_ctx input_status)
```

**Реализация C:** [mpdecimal.c:1122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1122)

Источник: [mpdecimal.c:1120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1120) · [mpdecimal.h.in:416](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-416) · [Адаптер LMX: number.lm2:7924](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7924) · [mpdecimal.c:1122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1122) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:7924](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7924)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_5fc2e21609a0d300"></a>
## `mpd_qsub`

Вычтите б из а.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект, в который записывается a - b с округлением по ctx. Нужна память десятичного объекта, например полученного от mpd_qnew или mpd_new; прежнее числовое значение этого объекта не участвует в операции. |
| `a` | `const: @mpd_t` | [in] Десятичное уменьшаемое: число, из которого вычитается b. |
| `b` | `const: @mpd_t` | [in] Десятичное вычитаемое: число, которое вычитается из a. |
| `ctx` | `const: @mpd_context_t` | [in] Настройки вычисления результата: десятичная точность, границы показателя степени, режим округления и clamp. Эта quiet-операция сообщает новые состояния через status. |
| `status` | `@uint32_t` | [in,out] Накопитель флагов состояний, возникших при вычислении, например округления, неточного результата или деления на ноль. Новые биты добавляются побитовым OR; начальное значение 0 позволяет получить состояния только этого вызова. |

```c
void mpd_qsub ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_qsub`](../number.lm2#L9272):**

```lm2
number\decimal\mpdecimal\qsub(input_result input_a input_b input_ctx input_status)
```

**Реализация C:** [mpdecimal.c:3524](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3524)

Источник: [mpdecimal.c:3522](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3522) · [mpdecimal.h.in:493](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-493) · [Адаптер LMX: number.lm2:9070](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9070) · [mpdecimal.c:3523](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3523) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [Адаптер LMX: number.lm2:9070](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9070) · [mpalloc.c:180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpalloc.c&lang=ru#line-180) · [mpdecimal.h.in:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-216) · [Адаптер LMX: number.lm2:9070](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9070)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_424ad2423d51f09d"></a>
## `mpd_qsub_i32`

Вычтите int32_t из десятичной дроби.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a - b. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Уменьшаемое: число, из которого вычитается b. |
| `b` | `int32_t` | [in] Вычитаемое: число, которое вычитается из a. Этот вариант принимает b как нативное целое и преобразует его в десятичное число для вычисления. |
| `ctx` | `const: @mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qsub_i32 ( mpd_t * result , const mpd_t * a , int32_t b , const mpd_context_t * ctx , uint32_t * status )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_qsub_i32`](../number.lm2#L8106):**

```lm2
number\decimal\mpdecimal\qsub_i32(input_result input_a input_b input_ctx input_status)
```

**Реализация C:** [mpdecimal.c:3673](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3673)

Источник: [mpdecimal.c:3671](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3671) · [mpdecimal.h.in:495](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-495) · [Адаптер LMX: number.lm2:8048](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8048) · [mpdecimal.c:3673](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3673) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:8048](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8048)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_bf4435d33ecb474c"></a>
## `mpd_qsub_i64`

Вычтите int64_t из десятичной дроби.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a - b. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Уменьшаемое: число, из которого вычитается b. |
| `b` | `int64_t` | [in] Вычитаемое: число, которое вычитается из a. Этот вариант принимает b как нативное целое и преобразует его в десятичное число для вычисления. |
| `ctx` | `const: @mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qsub_i64 ( mpd_t * result , const mpd_t * a , int64_t b , const mpd_context_t * ctx , uint32_t * status )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_qsub_i64`](../number.lm2#L8221):**

```lm2
number\decimal\mpdecimal\qsub_i64(input_result input_a input_b input_ctx input_status)
```

**Реализация C — варианты исходников:** [mpdecimal.c:3690](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3690) · [mpdecimal.c:3706](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3706)

Источник: [mpdecimal.c:3688](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3688) · [mpdecimal.h.in:524](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-524) · [Адаптер LMX: number.lm2:8162](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8162) · [mpdecimal.c:3690](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3690) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:8162](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8162)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_0c89616659ab257a"></a>
## `mpd_qsub_ssize`

Вычтите mpd_ssize_t из десятичной дроби.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a - b. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Уменьшаемое: число, из которого вычитается b. |
| `b` | `mpd_ssize_t` | [in] Вычитаемое: число, которое вычитается из a. Этот вариант принимает b как нативное целое и преобразует его в десятичное число для вычисления. |
| `ctx` | `const: @mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qsub_ssize ( mpd_t * result , const mpd_t * a , mpd_ssize_t b , const mpd_context_t * ctx , uint32_t * status )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_qsub_ssize`](../number.lm2#L8336):**

```lm2
number\decimal\mpdecimal\qsub_ssize(input_result input_a input_b input_ctx input_status)
```

**Реализация C:** [mpdecimal.c:3583](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3583)

Источник: [mpdecimal.c:3581](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3581) · [mpdecimal.h.in:494](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-494) · [Адаптер LMX: number.lm2:8277](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8277) · [mpdecimal.c:3583](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3583) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:8277](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8277)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_373a884711400340"></a>
## `mpd_qsub_u32`

Вычтите uint32_t из десятичной дроби.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a - b. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Уменьшаемое: число, из которого вычитается b. |
| `b` | `uint32_t` | [in] Вычитаемое: число, которое вычитается из a. Этот вариант принимает b как нативное целое и преобразует его в десятичное число для вычисления. |
| `ctx` | `const: @mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qsub_u32 ( mpd_t * result , const mpd_t * a , uint32_t b , const mpd_context_t * ctx , uint32_t * status )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_qsub_u32`](../number.lm2#L10033):**

```lm2
number\decimal\mpdecimal\qsub_u32(input_result input_a input_b input_ctx input_status)
```

**Реализация C:** [mpdecimal.c:3681](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3681)

Источник: [mpdecimal.c:3679](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3679) · [mpdecimal.h.in:497](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-497) · [Адаптер LMX: number.lm2:9975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9975) · [mpdecimal.c:3681](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3681) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:9975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9975)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_4dc04436fb9438c7"></a>
## `mpd_qsub_u64`

Вычтите uint64_t из десятичной дроби.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a - b. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Уменьшаемое: число, из которого вычитается b. |
| `b` | `uint64_t` | [in] Вычитаемое: число, которое вычитается из a. Этот вариант принимает b как нативное целое и преобразует его в десятичное число для вычисления. |
| `ctx` | `const: @mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qsub_u64 ( mpd_t * result , const mpd_t * a , uint64_t b , const mpd_context_t * ctx , uint32_t * status )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_qsub_u64`](../number.lm2#L10148):**

```lm2
number\decimal\mpdecimal\qsub_u64(input_result input_a input_b input_ctx input_status)
```

**Реализация C — варианты исходников:** [mpdecimal.c:3698](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3698) · [mpdecimal.c:3720](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3720)

Источник: [mpdecimal.c:3696](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3696) · [mpdecimal.h.in:525](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-525) · [Адаптер LMX: number.lm2:10089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10089) · [mpdecimal.c:3698](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3698) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:10089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10089)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_1b5f3e8fdb2876bb"></a>
## `mpd_qsub_uint`

Вычтите mpd_uint_t из десятичной дроби.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a - b. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Уменьшаемое: число, из которого вычитается b. |
| `b` | `mpd_uint_t` | [in] Вычитаемое: число, которое вычитается из a. Этот вариант принимает b как нативное целое и преобразует его в десятичное число для вычисления. |
| `ctx` | `const: @mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qsub_uint ( mpd_t * result , const mpd_t * a , mpd_uint_t b , const mpd_context_t * ctx , uint32_t * status )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_qsub_uint`](../number.lm2#L8615):**

```lm2
number\decimal\mpdecimal\qsub_uint(input_result input_a input_b input_ctx input_status)
```

**Реализация C:** [mpdecimal.c:3597](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3597)

Источник: [mpdecimal.c:3595](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3595) · [mpdecimal.h.in:496](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-496) · [Адаптер LMX: number.lm2:8556](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8556) · [mpdecimal.c:3597](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3597) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:8556](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8556)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_e49e59c223fd51e0"></a>
## `mpd_qtrunc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи целой части a, усечённой к нулю. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Десятичный аргумент для вычисления целой части a, усечённой к нулю. |
| `ctx` | `const: @mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qtrunc ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_qtrunc`](../number.lm2#L8905):**

```lm2
number\decimal\mpdecimal\qtrunc(input_result input_a input_ctx input_status)
```

**Реализация C:** [mpdecimal.c:7490](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-7490)

Источник: [mpdecimal.h.in:470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-470) · [Адаптер LMX: number.lm2:8691](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8691) · [mpdecimal.c:7490](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-7490) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:8691](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8691)

**По теме:** [DevDocs: trunc (связанная операция C)](https://devdocs.io/c/numeric/math/trunc) · [Википедия: Округление](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D1%80%D1%83%D0%B3%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_416c8d6d5b87b32e"></a>
## `mpd_quantize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `a` | `const: @mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `b` | `const: @mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `ctx` | `@mpd_context_t` | Контекст десятичной арифметики: точность, границы показателя степени, режим округления, перехватываемые состояния и флаги состояния. |

```c
void mpd_quantize ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_quantize`](../number.lm2#L9616):**

```lm2
number\decimal\mpdecimal\quantize(input_result input_a input_b input_ctx)
```

**Реализация C:** [mpsignal.c:873](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-873)

Источник: [mpdecimal.h.in:638](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-638) · [Адаптер LMX: number.lm2:9494](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9494) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:9494](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9494) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [Адаптер LMX: number.lm2:9494](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9494)

**По теме:** [DevDocs: Числовые преобразования в C: по теме](https://devdocs.io/c/language/conversion) · [Википедия: Округление](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D1%80%D1%83%D0%B3%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_cf938dd69d1ba55e"></a>
## `mpd_qxor`

Логическое исключающее ИЛИ

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи поцифрового логического XOR над a и b. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Первый логический десятичный операнд: неотрицательный, с нулевым показателем и цифрами коэффициента 0 или 1. |
| `b` | `const: @mpd_t` | [in] Второй логический десятичный операнд: неотрицательный, с нулевым показателем и цифрами коэффициента 0 или 1. |
| `ctx` | `const: @mpd_context_t` | [in] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Новые состояния сообщаются отдельно через status. |
| `status` | `@uint32_t` | [in,out] Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова. |

```c
void mpd_qxor ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_qxor`](../number.lm2#L9287):**

```lm2
number\decimal\mpdecimal\qxor(input_result input_a input_b input_ctx input_status)
```

**Реализация C:** [mpdecimal.c:3189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3189)

Источник: [mpdecimal.c:3187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3187) · [mpdecimal.h.in:450](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-450) · [Адаптер LMX: number.lm2:9070](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9070) · [mpdecimal.c:3189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3189) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:9070](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9070)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_f065b1982630f0cd"></a>
## `mpd_radix`

Радикс

### Аргументы

Без аргументов.

**Тип результата LMX:** `long`.

```c
long mpd_radix ( void )
```

**Нативный результат:** `long`.

**Форма вызова [`mpd_radix`](../number.lm2#L10790):**

```lm2
number\decimal\mpdecimal\radix()
```

**Реализация C:** [mpdecimal.c:398](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-398)

Источник: [mpdecimal.c:396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-396) · [mpdecimal.h.in:719](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-719) · [Адаптер LMX: number.lm2:10784](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10784)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_7432ef6918014c08"></a>
## `mpd_realloc`

realloc с проверкой переполнения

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

**Нативный результат:** `void *`.

**Форма вызова [`mpd_realloc`](../number.lm2#L6965):**

```lm2
number\decimal\mpdecimal\realloc(input_ptr input_nmemb input_size input_err)
```

**Реализация C:** [mpalloc.c:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpalloc.c&lang=ru#line-109)

Источник: [mpalloc.c:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpalloc.c&lang=ru#line-107) · [mpdecimal.h.in:782](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-782) · [Адаптер LMX: number.lm2:6953](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6953)

**По теме:** [DevDocs: realloc (связанная операция C)](https://devdocs.io/c/memory/realloc) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_9c6e3b286c77684b"></a>
## `mpd_reduce`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a с удалёнными незначащими завершающими нулями коэффициента. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Десятичный аргумент для вычисления a с удалёнными незначащими завершающими нулями коэффициента. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_reduce ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_reduce`](../number.lm2#L9895):**

```lm2
number\decimal\mpdecimal\reduce(input_result input_a input_ctx)
```

**Реализация C:** [mpsignal.c:889](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-889)

Источник: [mpdecimal.h.in:640](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-640) · [Адаптер LMX: number.lm2:9730](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9730) · [mpsignal.c:889](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-889) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:9730](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9730)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_930566aece8b5697"></a>
## `mpd_rem`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@mpd_t` | [out] Подготовленный десятичный объект для записи остатка от деления a на b. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Делимое, остаток которого вычисляется. |
| `b` | `const: @mpd_t` | [in] Делитель, по которому вычисляется остаток. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_rem ( mpd_t * r , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_rem`](../number.lm2#L9437):**

```lm2
number\decimal\mpdecimal\rem(input_r input_a input_b input_ctx)
```

**Реализация C:** [mpsignal.c:897](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-897)

Источник: [mpdecimal.h.in:641](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-641) · [Адаптер LMX: number.lm2:9425](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9425) · [mpsignal.c:897](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-897) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:9425](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9425)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_e3dfa222a01b0454"></a>
## `mpd_rem_near`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@mpd_t` | [out] Подготовленный десятичный объект для записи остатка для ближайшего целого частного; при равенстве выбирается чётное частное. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Делимое. |
| `b` | `const: @mpd_t` | [in] Делитель. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_rem_near ( mpd_t * r , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_rem_near`](../number.lm2#L9447):**

```lm2
number\decimal\mpdecimal\rem_near(input_r input_a input_b input_ctx)
```

**Реализация C:** [mpsignal.c:905](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-905)

Источник: [mpdecimal.h.in:642](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-642) · [Адаптер LMX: number.lm2:9425](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9425) · [mpsignal.c:905](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-905) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:9425](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9425)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_e46e832305fff667"></a>
## `mpd_rescale`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a, приведённого к десятичному показателю exp. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Десятичное число, квант которого изменяется. |
| `exp` | `mpd_ssize_t` | [in] Требуемый десятичный показатель результата, задающий позицию младшей цифры коэффициента. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_rescale ( mpd_t * result , const mpd_t * a , mpd_ssize_t exp , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_rescale`](../number.lm2#L8463):**

```lm2
number\decimal\mpdecimal\rescale(input_result input_a input_exp input_ctx)
```

**Реализация C:** [mpsignal.c:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-881)

Источник: [mpdecimal.h.in:639](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-639) · [Адаптер LMX: number.lm2:8450](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8450) · [mpsignal.c:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-881) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:8450](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8450)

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

**Форма вызова [`mpd_resize`](../number.lm2#L7867):**

```lm2
number\decimal\mpdecimal\resize(input_result input_nwords input_ctx)
```

**Реализация C:** [mpdecimal.c:588](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-588)

Источник: [mpdecimal.h.in:795](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-795) · [Адаптер LMX: number.lm2:7856](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7856) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [Адаптер LMX: number.lm2:7856](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7856) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:7856](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7856)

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

**Форма вызова [`mpd_resize_zero`](../number.lm2#L7876):**

```lm2
number\decimal\mpdecimal\resize_zero(input_result input_nwords input_ctx)
```

**Реализация C:** [mpdecimal.c:599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-599)

Источник: [mpdecimal.h.in:796](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-796) · [Адаптер LMX: number.lm2:7856](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7856) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [Адаптер LMX: number.lm2:7856](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7856) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:7856](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7856)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_c5c5029b23f8741e"></a>
## `mpd_rotate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи коэффициента a, циклически сдвинутого на b десятичных цифр в пределах точности контекста. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Десятичное число, цифры коэффициента которого циклически сдвигаются. |
| `b` | `const: @mpd_t` | [in] Знаковое число цифр, представленное как целое с нулевым показателем; положительное означает сдвиг влево, отрицательное — вправо. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_rotate ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_rotate`](../number.lm2#L9627):**

```lm2
number\decimal\mpdecimal\rotate(input_result input_a input_b input_ctx)
```

**Реализация C:** [mpsignal.c:398](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-398)

Источник: [mpdecimal.h.in:590](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-590) · [Адаптер LMX: number.lm2:9494](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9494) · [mpsignal.c:398](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-398) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:9494](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9494)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_86352a1681e974ab"></a>
## `mpd_round_to_int`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a, округлённого до целого по режиму контекста. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Десятичный аргумент для вычисления a, округлённого до целого по режиму контекста. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_round_to_int ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_round_to_int`](../number.lm2#L9905):**

```lm2
number\decimal\mpdecimal\round_to_int(input_result input_a input_ctx)
```

**Реализация C:** [mpsignal.c:921](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-921)

Источник: [mpdecimal.h.in:644](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-644) · [Адаптер LMX: number.lm2:9730](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9730) · [mpsignal.c:921](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-921) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:9730](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9730)

**По теме:** [DevDocs: Числовые преобразования в C: по теме](https://devdocs.io/c/language/conversion) · [Википедия: Округление](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D1%80%D1%83%D0%B3%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_b9c598e307f2610e"></a>
## `mpd_round_to_intx`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a, округлённого до целого с сообщением о неточности и округлении. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Десятичный аргумент для вычисления a, округлённого до целого с сообщением о неточности и округлении. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_round_to_intx ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_round_to_intx`](../number.lm2#L9915):**

```lm2
number\decimal\mpdecimal\round_to_intx(input_result input_a input_ctx)
```

**Реализация C:** [mpsignal.c:913](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-913)

Источник: [mpdecimal.h.in:643](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-643) · [Адаптер LMX: number.lm2:9730](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9730) · [mpsignal.c:913](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-913) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:9730](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9730)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Округление](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D1%80%D1%83%D0%B3%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_efadacc0e1ed6a0d"></a>
## `mpd_same_quantum`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `b` | `const: @mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

**Тип результата LMX:** `int`.

```c
int mpd_same_quantum ( const mpd_t * a , const mpd_t * b )
```

**Нативный результат:** `int`.

**Форма вызова [`mpd_same_quantum`](../number.lm2#L10928):**

```lm2
number\decimal\mpdecimal\same_quantum(input_a input_b)
```

**Реализация C:** [mpdecimal.c:7536](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-7536)

Источник: [mpdecimal.h.in:451](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-451) · [Адаптер LMX: number.lm2:10901](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10901) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:10901](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10901)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_5d7cba2ff2aa429f"></a>
## `mpd_scaleb`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a, умноженного на 10 в степени b. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Десятичное число, показатель которого изменяется. |
| `b` | `const: @mpd_t` | [in] Целое приращение показателя, представленное с нулевым десятичным показателем; реализация проверяет допустимый диапазон, зависящий от контекста. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_scaleb ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_scaleb`](../number.lm2#L9638):**

```lm2
number\decimal\mpdecimal\scaleb(input_result input_a input_b input_ctx)
```

**Реализация C:** [mpsignal.c:406](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-406)

Источник: [mpdecimal.h.in:591](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-591) · [Адаптер LMX: number.lm2:9494](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9494) · [mpsignal.c:406](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-406) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:9494](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9494)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_7cdd6d59b4a78de9"></a>
## `mpd_set_const_data`

Установить данные в константу

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

```c
void mpd_set_const_data ( mpd_t * result )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_set_const_data`](../number.lm2#L11232):**

```lm2
number\decimal\mpdecimal\set_const_data(input_result)
```

**Реализация C:** [mpdecimal.c:717](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-717)

Источник: [mpdecimal.c:715](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-715) · [mpdecimal.h.in:748](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-748) · [Адаптер LMX: number.lm2:11210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-11210) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:11210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-11210)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_696c1de3b48d09ac"></a>
## `mpd_set_dynamic`

Установить динамический

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

```c
void mpd_set_dynamic ( mpd_t * result )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_set_dynamic`](../number.lm2#L11239):**

```lm2
number\decimal\mpdecimal\set_dynamic(input_result)
```

**Реализация C:** [mpdecimal.c:680](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-680)

Источник: [mpdecimal.c:678](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-678) · [mpdecimal.h.in:743](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-743) · [Адаптер LMX: number.lm2:11210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-11210) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:11210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-11210)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_7fa2e124afca33ec"></a>
## `mpd_set_dynamic_data`

Установите динамические данные

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

```c
void mpd_set_dynamic_data ( mpd_t * result )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_set_dynamic_data`](../number.lm2#L11246):**

```lm2
number\decimal\mpdecimal\set_dynamic_data(input_result)
```

**Реализация C:** [mpdecimal.c:694](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-694)

Источник: [mpdecimal.c:692](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-692) · [mpdecimal.h.in:745](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-745) · [Адаптер LMX: number.lm2:11210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-11210) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:11210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-11210)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_4a879a9d551a11b3"></a>
## `mpd_set_flags`

Установите flag, сохраняющие атрибуты memory.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `flags` | `uint8_t` | Флаги представления десятичного объекта, отличные от флагов арифметических состояний. † |

```c
void mpd_set_flags ( mpd_t * result , uint8_t flags )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_set_flags`](../number.lm2#L10437):**

```lm2
number\decimal\mpdecimal\set_flags(input_result input_flags)
```

**Реализация C:** [mpdecimal.c:732](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-732)

Источник: [mpdecimal.c:730](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-730) · [mpdecimal.h.in:750](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-750) · [Адаптер LMX: number.lm2:10429](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10429) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:10429](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10429)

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

**Форма вызова [`mpd_set_i32`](../number.lm2#L7695):**

```lm2
number\decimal\mpdecimal\set_i32(input_result input_a input_ctx)
```

**Реализация C:** [mpsignal.c:197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-197)

Источник: [mpdecimal.h.in:565](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-565) · [Адаптер LMX: number.lm2:7685](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7685) · [mpsignal.c:197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-197) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:7685](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7685)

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

**Форма вызова [`mpd_set_i64`](../number.lm2#L7752):**

```lm2
number\decimal\mpdecimal\set_i64(input_result input_a input_ctx)
```

**Реализация C:** [mpsignal.c:206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-206)

Источник: [mpdecimal.h.in:569](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-569) · [Адаптер LMX: number.lm2:7742](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7742) · [mpsignal.c:206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-206) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:7742](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7742)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_9c9572159f27bf97"></a>
## `mpd_set_infinity`

Установить бесконечность

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

```c
void mpd_set_infinity ( mpd_t * result )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_set_infinity`](../number.lm2#L11253):**

```lm2
number\decimal\mpdecimal\set_infinity(input_result)
```

**Реализация C:** [mpdecimal.c:642](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-642)

Источник: [mpdecimal.c:640](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-640) · [mpdecimal.h.in:738](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-738) · [Адаптер LMX: number.lm2:11210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-11210) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:11210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-11210)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_fb680819e2214c44"></a>
## `mpd_set_negative`

Установить на отрицательный

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

```c
void mpd_set_negative ( mpd_t * result )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_set_negative`](../number.lm2#L11260):**

```lm2
number\decimal\mpdecimal\set_negative(input_result)
```

**Реализация C:** [mpdecimal.c:666](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-666)

Источник: [mpdecimal.c:664](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-664) · [mpdecimal.h.in:741](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-741) · [Адаптер LMX: number.lm2:11210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-11210) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:11210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-11210)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_62db07bba1f38cc0"></a>
## `mpd_set_positive`

Настройтесь на позитив

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

```c
void mpd_set_positive ( mpd_t * result )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_set_positive`](../number.lm2#L11267):**

```lm2
number\decimal\mpdecimal\set_positive(input_result)
```

**Реализация C:** [mpdecimal.c:673](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-673)

Источник: [mpdecimal.c:671](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-671) · [mpdecimal.h.in:742](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-742) · [Адаптер LMX: number.lm2:11210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-11210) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:11210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-11210)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_c2f97f04a02f75a1"></a>
## `mpd_set_qnan`

Установить qNaN

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

```c
void mpd_set_qnan ( mpd_t * result )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_set_qnan`](../number.lm2#L11274):**

```lm2
number\decimal\mpdecimal\set_qnan(input_result)
```

**Реализация C:** [mpdecimal.c:650](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-650)

Источник: [mpdecimal.c:648](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-648) · [mpdecimal.h.in:739](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-739) · [Адаптер LMX: number.lm2:11210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-11210) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:11210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-11210)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_845fb43957813535"></a>
## `mpd_set_shared_data`

Сделать данные общими

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

```c
void mpd_set_shared_data ( mpd_t * result )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_set_shared_data`](../number.lm2#L11281):**

```lm2
number\decimal\mpdecimal\set_shared_data(input_result)
```

**Реализация C:** [mpdecimal.c:709](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-709)

Источник: [mpdecimal.c:707](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-707) · [mpdecimal.h.in:747](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-747) · [Адаптер LMX: number.lm2:11210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-11210) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:11210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-11210)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_bcabcce5036cb73e"></a>
## `mpd_set_sign`

Установить знак

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `sign` | `uint8_t` | Знаковый бит для десятичного значения. † |

```c
void mpd_set_sign ( mpd_t * result , uint8_t sign )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_set_sign`](../number.lm2#L10449):**

```lm2
number\decimal\mpdecimal\set_sign(input_result input_sign)
```

**Реализация C:** [mpdecimal.c:624](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-624)

Источник: [mpdecimal.c:622](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-622) · [mpdecimal.h.in:735](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-735) · [Адаптер LMX: number.lm2:10441](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10441) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:10441](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10441)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_6f0371a9040fc06d"></a>
## `mpd_set_snan`

Установить sNaN

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

```c
void mpd_set_snan ( mpd_t * result )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_set_snan`](../number.lm2#L11288):**

```lm2
number\decimal\mpdecimal\set_snan(input_result)
```

**Реализация C:** [mpdecimal.c:658](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-658)

Источник: [mpdecimal.c:656](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-656) · [mpdecimal.h.in:740](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-740) · [Адаптер LMX: number.lm2:11210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-11210) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:11210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-11210)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_a209d3fa84fe84a6"></a>
## `mpd_set_ssize`

установить mpd из integer со знаком

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи переданного нативного целого в виде десятичного числа. Хранимое числовое значение заменяется результатом. |
| `a` | `mpd_ssize_t` | [in] Нативное целое, которое записывается в десятичный объект. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_set_ssize ( mpd_t * result , mpd_ssize_t a , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_set_ssize`](../number.lm2#L7841):**

```lm2
number\decimal\mpdecimal\set_ssize(input_result input_a input_ctx)
```

**Реализация C:** [mpsignal.c:189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-189)

Источник: [mpsignal.c:187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-187) · [mpdecimal.h.in:564](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-564) · [Адаптер LMX: number.lm2:7830](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7830) · [mpsignal.c:189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-189) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:7830](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7830)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_fe43a77da9c31e6d"></a>
## `mpd_set_static`

Статический

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

```c
void mpd_set_static ( mpd_t * result )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_set_static`](../number.lm2#L11295):**

```lm2
number\decimal\mpdecimal\set_static(input_result)
```

**Реализация C:** [mpdecimal.c:687](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-687)

Источник: [mpdecimal.c:685](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-685) · [mpdecimal.h.in:744](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-744) · [Адаптер LMX: number.lm2:11210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-11210) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:11210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-11210)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_99cd67865d0c4ad2"></a>
## `mpd_set_static_data`

Установить статические данные

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

```c
void mpd_set_static_data ( mpd_t * result )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_set_static_data`](../number.lm2#L11302):**

```lm2
number\decimal\mpdecimal\set_static_data(input_result)
```

**Реализация C:** [mpdecimal.c:701](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-701)

Источник: [mpdecimal.c:699](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-699) · [mpdecimal.h.in:746](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-746) · [Адаптер LMX: number.lm2:11210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-11210) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:11210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-11210)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_eb39b3f1d3245c8c"></a>
## `mpd_set_string`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи десятичного значения, разобранного из s. Хранимое числовое значение заменяется результатом. |
| `s` | `const: @char` | [in] Завершённый нулём текст десятичного числа: знак, коэффициент, необязательный показатель либо поддерживаемая запись специального значения. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_set_string ( mpd_t * result , const char * s , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_set_string`](../number.lm2#L7537):**

```lm2
number\decimal\mpdecimal\set_string(input_result input_s input_ctx)
```

**Реализация C:** [mpsignal.c:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-118)

Источник: [mpdecimal.h.in:558](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-558) · [Адаптер LMX: number.lm2:7526](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7526) · [mpsignal.c:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-118) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:7526](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7526)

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

**Форма вызова [`mpd_set_u32`](../number.lm2#L10324):**

```lm2
number\decimal\mpdecimal\set_u32(input_result input_a input_ctx)
```

**Реализация C:** [mpsignal.c:224](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-224)

Источник: [mpdecimal.h.in:567](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-567) · [Адаптер LMX: number.lm2:10314](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10314) · [mpsignal.c:224](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-224) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:10314](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10314)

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

**Форма вызова [`mpd_set_u64`](../number.lm2#L10398):**

```lm2
number\decimal\mpdecimal\set_u64(input_result input_a input_ctx)
```

**Реализация C:** [mpsignal.c:233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-233)

Источник: [mpdecimal.h.in:570](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-570) · [Адаптер LMX: number.lm2:10388](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10388) · [mpsignal.c:233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-233) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:10388](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10388)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_c061783771108727"></a>
## `mpd_set_uint`

установить mpd из unsigned integer

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи переданного нативного целого в виде десятичного числа. Хранимое числовое значение заменяется результатом. |
| `a` | `mpd_uint_t` | [in] Нативное целое, которое записывается в десятичный объект. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_set_uint ( mpd_t * result , mpd_uint_t a , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_set_uint`](../number.lm2#L7967):**

```lm2
number\decimal\mpdecimal\set_uint(input_result input_a input_ctx)
```

**Реализация C:** [mpsignal.c:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-216)

Источник: [mpsignal.c:214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-214) · [mpdecimal.h.in:566](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-566) · [Адаптер LMX: number.lm2:7956](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7956) · [mpsignal.c:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-216) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:7956](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7956)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_20c51e6173227caf"></a>
## `mpd_setdigits`

установить количество десятичных цифр в коэффициенте

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

```c
void mpd_setdigits ( mpd_t * result )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_setdigits`](../number.lm2#L11309):**

```lm2
number\decimal\mpdecimal\setdigits(input_result)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Установите цифры. Предположение: result->len инициализирован и > 0.

</details>

**Реализация C:** [mpdecimal.c:616](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-616)

Источник: [mpdecimal.c:614](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-614) · [mpdecimal.h.in:733](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-733) · [Адаптер LMX: number.lm2:11210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-11210) · [mpdecimal.h.in:734](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-734) · [Адаптер LMX: number.lm2:11210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-11210) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:11210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-11210)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_d984798d3580c9d6"></a>
## `mpd_seterror`

установлен в NaN с flag ошибок

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `flags` | `uint32_t` | Биты десятичных состояний для записи и, у сигнализирующего варианта, проверки по включённым trap. † |
| `status` | `@uint32_t` | Накопитель битовых флагов, в который побитовым OR добавляются состояния арифметики, преобразования или выделения памяти. † |

```c
void mpd_seterror ( mpd_t * result , uint32_t flags , uint32_t * status )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_seterror`](../number.lm2#L10351):**

```lm2
number\decimal\mpdecimal\seterror(input_result input_flags input_status)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Установить результат NaN со статусом ошибки

</details>

**Реализация C:** [mpdecimal.c:1086](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1086)

Источник: [mpdecimal.c:1084](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1084) · [mpdecimal.h.in:393](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-393) · [Адаптер LMX: number.lm2:10339](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10339) · [mpdecimal.h.in:394](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-394) · [Адаптер LMX: number.lm2:10339](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10339) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:10339](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10339)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_449b5b3db138e472"></a>
## `mpd_setminalloc`

Установите гарантированное минимальное количество слов-коэффициентов. function можно использовать один раз при запуске программы. Установка MPD_MINALLOC значений, выходящих за пределы допустимого диапазона, является катастрофической ошибкой, поэтому в этом случае function завершается, а не полагается на то, что пользователь проверит return value.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `mpd_ssize_t` | Минимальный выделяемый размер коэффициента в словах mpd_uint_t. † |

```c
void mpd_setminalloc ( mpd_ssize_t n )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_setminalloc`](../number.lm2#L10695):**

```lm2
number\decimal\mpdecimal\setminalloc(input_n)
```

**Реализация C:** [context.c:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=ru#line-50)

Источник: [context.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=ru#line-45) · [mpdecimal.h.in:268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-268) · [Адаптер LMX: number.lm2:10688](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10688)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_73e9658e26b13252"></a>
## `mpd_setspecial`

установить специальное значение со знаком и type

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `sign` | `uint8_t` | Знаковый бит для десятичного значения. † |
| `type` | `uint8_t` | Категория специального значения, например бесконечность или NaN. † |

```c
void mpd_setspecial ( mpd_t * result , uint8_t sign , uint8_t type )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_setspecial`](../number.lm2#L10464):**

```lm2
number\decimal\mpdecimal\setspecial(input_result input_sign input_type)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Установить специальный номер из тройки

</details>

**Реализация C:** [mpdecimal.c:1076](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1076)

Источник: [mpdecimal.c:1074](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1074) · [mpdecimal.h.in:395](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-395) · [Адаптер LMX: number.lm2:10454](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10454) · [mpdecimal.h.in:396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-396) · [Адаптер LMX: number.lm2:10454](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10454) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:10454](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10454)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_ff500135bebfbb6d"></a>
## `mpd_sh_alloc`

struct hack malloc с проверкой переполнения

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

**Нативный результат:** `void *`.

**Форма вызова [`mpd_sh_alloc`](../number.lm2#L10643):**

```lm2
number\decimal\mpdecimal\sh_alloc(input_struct_size input_nmemb input_size)
```

**Реализация C:** [mpalloc.c:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpalloc.c&lang=ru#line-131)

Источник: [mpalloc.c:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpalloc.c&lang=ru#line-129) · [mpdecimal.h.in:783](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-783) · [Адаптер LMX: number.lm2:10633](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10633)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_ebbd3b7c86b18cb7"></a>
## `mpd_shift`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи коэффициента a, сдвинутого на b десятичных цифр. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Десятичное число, коэффициент которого сдвигается. |
| `b` | `const: @mpd_t` | [in] Знаковое число десятичных цифр сдвига, представленное как целое с нулевым показателем; положительное задаёт сдвиг влево, отрицательное — вправо. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_shift ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_shift`](../number.lm2#L9649):**

```lm2
number\decimal\mpdecimal\shift(input_result input_a input_b input_ctx)
```

**Реализация C:** [mpsignal.c:441](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-441)

Источник: [mpdecimal.h.in:595](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-595) · [Адаптер LMX: number.lm2:9494](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9494) · [mpsignal.c:441](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-441) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:9494](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9494)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_73d0eed52429178c"></a>
## `mpd_shiftl`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `a` | `const: @mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `n` | `mpd_ssize_t` | Число десятичных цифр коэффициента для сдвига влево или вправо. † |
| `ctx` | `@mpd_context_t` | Контекст десятичной арифметики: точность, границы показателя степени, режим округления, перехватываемые состояния и флаги состояния. |

```c
void mpd_shiftl ( mpd_t * result , const mpd_t * a , mpd_ssize_t n , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_shiftl`](../number.lm2#L8498):**

```lm2
number\decimal\mpdecimal\shiftl(input_result input_a input_n input_ctx)
```

**Реализация C:** [mpsignal.c:414](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-414)

Источник: [mpdecimal.h.in:592](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-592) · [Адаптер LMX: number.lm2:8485](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8485) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:8485](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8485) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [Адаптер LMX: number.lm2:8485](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8485)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_955eea628b7a2a13"></a>
## `mpd_shiftn`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `a` | `const: @mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `n` | `mpd_ssize_t` | Знаковое число десятичных позиций сдвига; знак выбирает сдвиг влево либо вправо. † |
| `ctx` | `@mpd_context_t` | Контекст десятичной арифметики: точность, границы показателя степени, режим округления, перехватываемые состояния и флаги состояния. |

```c
void mpd_shiftn ( mpd_t * result , const mpd_t * a , mpd_ssize_t n , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_shiftn`](../number.lm2#L8509):**

```lm2
number\decimal\mpdecimal\shiftn(input_result input_a input_n input_ctx)
```

**Реализация C:** [mpsignal.c:433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-433)

Источник: [mpdecimal.h.in:594](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-594) · [Адаптер LMX: number.lm2:8485](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8485) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:8485](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8485) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [Адаптер LMX: number.lm2:8485](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8485)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_8af0624450a22123"></a>
## `mpd_shiftr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `a` | `const: @mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `n` | `mpd_ssize_t` | Число десятичных цифр коэффициента для сдвига влево или вправо. † |
| `ctx` | `@mpd_context_t` | Контекст десятичной арифметики: точность, границы показателя степени, режим округления, перехватываемые состояния и флаги состояния. |

**Тип результата LMX:** `mpd_uint_t`.

```c
mpd_uint_t mpd_shiftr ( mpd_t * result , const mpd_t * a , mpd_ssize_t n , mpd_context_t * ctx )
```

**Нативный результат:** `mpd_uint_t`.

**Форма вызова [`mpd_shiftr`](../number.lm2#L8481):**

```lm2
number\decimal\mpdecimal\shiftr(input_result input_a input_n input_ctx)
```

**Реализация C:** [mpsignal.c:422](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-422)

Источник: [mpdecimal.h.in:593](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-593) · [Адаптер LMX: number.lm2:8467](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8467) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:8467](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8467) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [Адаптер LMX: number.lm2:8467](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8467)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_d34a5e3ddeed4266"></a>
## `mpd_sign`

0, если десятичное число положительное, 1, если десятичное число отрицательное.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `const: @mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t mpd_sign ( const mpd_t * dec )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`mpd_sign`](../number.lm2#L11133):**

```lm2
number\decimal\mpdecimal\sign(input_dec)
```

**Реализация C:** [mpdecimal.c:384](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-384)

Источник: [mpdecimal.c:382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-382) · [mpdecimal.h.in:715](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-715) · [Адаптер LMX: number.lm2:11126](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-11126) · [mpdecimal.h.in:716](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-716) · [Адаптер LMX: number.lm2:11126](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-11126) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:11126](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-11126)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_6b30829bfd70e2c6"></a>
## `mpd_signcpy`

скопировать знак из другой десятичной дроби

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `a` | `const: @mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

```c
void mpd_signcpy ( mpd_t * result , const mpd_t * a )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_signcpy`](../number.lm2#L8043):**

```lm2
number\decimal\mpdecimal\signcpy(input_result input_a)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Скопировать знак из другой десятичной дроби

</details>

**Реализация C:** [mpdecimal.c:632](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-632)

Источник: [mpdecimal.c:630](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-630) · [mpdecimal.h.in:736](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-736) · [Адаптер LMX: number.lm2:8025](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8025) · [mpdecimal.h.in:737](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-737) · [Адаптер LMX: number.lm2:8025](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8025) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:8025](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8025)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_ec944a3a3d0217e0"></a>
## `mpd_sizeinbase`

Пространство, необходимое для представления integer mpd_t в базе 'base'.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `base` | `uint32_t` | Основание внешнего представления беззнаковыми цифрами. † |

**Тип результата LMX:** `size_t`.

```c
size_t mpd_sizeinbase ( const mpd_t * a , uint32_t base )
```

**Нативный результат:** `size_t`.

**Форма вызова [`mpd_sizeinbase`](../number.lm2#L7362):**

```lm2
number\decimal\mpdecimal\sizeinbase(input_a input_base)
```

**Реализация C:** [mpdecimal.c:8225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-8225)

Источник: [mpdecimal.c:8223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-8223) · [mpdecimal.h.in:533](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-533) · [Адаптер LMX: number.lm2:7353](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7353) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:7353](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7353)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_2f8fb6fa09f49f91"></a>
## `mpd_snprint_flags`

условия печати в buffer, разделенные пробелами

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

**Нативный результат:** `int`.

**Форма вызова [`mpd_snprint_flags`](../number.lm2#L6980):**

```lm2
number\decimal\mpdecimal\snprint_flags(input_dest input_nmemb input_flags)
```

**Реализация C:** [io.c:1478](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=ru#line-1478)

Источник: [io.c:1476](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=ru#line-1476) · [mpdecimal.h.in:381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-381) · [Адаптер LMX: number.lm2:6970](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6970)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_d37617e3865b5ae4"></a>
## `mpd_sqrt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи квадратного корня из a. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Десятичный аргумент для вычисления квадратного корня из a. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_sqrt ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_sqrt`](../number.lm2#L9924):**

```lm2
number\decimal\mpdecimal\sqrt(input_result input_a input_ctx)
```

**Реализация C:** [mpsignal.c:953](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-953)

Источник: [mpdecimal.h.in:648](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-648) · [Адаптер LMX: number.lm2:9730](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9730) · [mpsignal.c:953](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-953) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:9730](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9730)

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

**Форма вызова [`mpd_sset_i32`](../number.lm2#L7705):**

```lm2
number\decimal\mpdecimal\sset_i32(input_result input_a input_ctx)
```

**Реализация C:** [mpsignal.c:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-143)

Источник: [mpdecimal.h.in:561](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-561) · [Адаптер LMX: number.lm2:7685](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7685) · [mpsignal.c:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-143) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:7685](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7685)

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

**Форма вызова [`mpd_sset_i64`](../number.lm2#L7762):**

```lm2
number\decimal\mpdecimal\sset_i64(input_result input_a input_ctx)
```

**Реализация C:** [mpsignal.c:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-152)

Источник: [mpdecimal.h.in:669](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-669) · [Адаптер LMX: number.lm2:7742](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7742) · [mpsignal.c:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-152) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:7742](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7742)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_3d124cfe6ed39ab2"></a>
## `mpd_sset_ssize`

установить статический mpd из integer со знаком

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Статический десятичный объект с уже подготовленным буфером коэффициента минимум на два слова mpd_uint_t для записи переданного нативного целого в виде десятичного числа. Этот вариант непосредственно использует переданный буфер. |
| `a` | `mpd_ssize_t` | [in] Нативное целое, которое записывается в десятичный объект. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_sset_ssize ( mpd_t * result , mpd_ssize_t a , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_sset_ssize`](../number.lm2#L7852):**

```lm2
number\decimal\mpdecimal\sset_ssize(input_result input_a input_ctx)
```

**Реализация C:** [mpsignal.c:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-135)

Источник: [mpsignal.c:133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-133) · [mpdecimal.h.in:560](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-560) · [Адаптер LMX: number.lm2:7830](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7830) · [mpsignal.c:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-135) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:7830](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7830)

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

**Форма вызова [`mpd_sset_u32`](../number.lm2#L10334):**

```lm2
number\decimal\mpdecimal\sset_u32(input_result input_a input_ctx)
```

**Реализация C:** [mpsignal.c:170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-170)

Источник: [mpdecimal.h.in:563](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-563) · [Адаптер LMX: number.lm2:10314](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10314) · [mpsignal.c:170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-170) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:10314](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10314)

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

**Форма вызова [`mpd_sset_u64`](../number.lm2#L10408):**

```lm2
number\decimal\mpdecimal\sset_u64(input_result input_a input_ctx)
```

**Реализация C:** [mpsignal.c:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-179)

Источник: [mpdecimal.h.in:670](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-670) · [Адаптер LMX: number.lm2:10388](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10388) · [mpsignal.c:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-179) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:10388](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10388)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_c380eb506f2570ac"></a>
## `mpd_sset_uint`

установить статический mpd из unsigned integer

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Статический десятичный объект с уже подготовленным буфером коэффициента минимум на два слова mpd_uint_t для записи переданного нативного целого в виде десятичного числа. Этот вариант непосредственно использует переданный буфер. |
| `a` | `mpd_uint_t` | [in] Нативное целое, которое записывается в десятичный объект. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_sset_uint ( mpd_t * result , mpd_uint_t a , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_sset_uint`](../number.lm2#L7978):**

```lm2
number\decimal\mpdecimal\sset_uint(input_result input_a input_ctx)
```

**Реализация C:** [mpsignal.c:162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-162)

Источник: [mpsignal.c:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-160) · [mpdecimal.h.in:562](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-562) · [Адаптер LMX: number.lm2:7956](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7956) · [mpsignal.c:162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-162) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:7956](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7956)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_17e994e2adea7842"></a>
## `mpd_sub`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект, в который записывается a - b с округлением по ctx. Нужна память десятичного объекта, например полученного от mpd_qnew или mpd_new; прежнее числовое значение этого объекта не участвует в операции. |
| `a` | `const: @mpd_t` | [in] Десятичное уменьшаемое: число, из которого вычитается b. |
| `b` | `const: @mpd_t` | [in] Десятичное вычитаемое: число, которое вычитается из a. |
| `ctx` | `@mpd_context_t` | [in,out] Настройки точности, границ показателя, округления и clamp. Операция также добавляет флаги возникших состояний в ctx.status и вызывает обработчик для состояний, выбранных в ctx.traps. |

```c
void mpd_sub ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_sub`](../number.lm2#L9661):**

```lm2
number\decimal\mpdecimal\sub(input_result input_a input_b input_ctx)
```

**Реализация C:** [mpsignal.c:503](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-503)

Источник: [mpdecimal.h.in:606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-606) · [Адаптер LMX: number.lm2:9494](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9494) · [mpsignal.c:502](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-502) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [Адаптер LMX: number.lm2:9494](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9494) · [context.c:277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=ru#line-277) · [mpalloc.c:180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpalloc.c&lang=ru#line-180)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_6c7b4439dea41840"></a>
## `mpd_sub_i32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a - b. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Уменьшаемое: число, из которого вычитается b. |
| `b` | `int32_t` | [in] Вычитаемое: число, которое вычитается из a. Этот вариант принимает b как нативное целое и преобразует его в десятичное число для вычисления. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_sub_i32 ( mpd_t * result , const mpd_t * a , int32_t b , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_sub_i32`](../number.lm2#L8157):**

```lm2
number\decimal\mpdecimal\sub_i32(input_result input_a input_b input_ctx)
```

**Реализация C:** [mpsignal.c:571](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-571)

Источник: [mpdecimal.h.in:608](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-608) · [Адаптер LMX: number.lm2:8111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8111) · [mpsignal.c:571](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-571) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:8111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8111)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_cf648ea1e37d78bf"></a>
## `mpd_sub_i64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a - b. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Уменьшаемое: число, из которого вычитается b. |
| `b` | `int64_t` | [in] Вычитаемое: число, которое вычитается из a. Этот вариант принимает b как нативное целое и преобразует его в десятичное число для вычисления. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_sub_i64 ( mpd_t * result , const mpd_t * a , int64_t b , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_sub_i64`](../number.lm2#L8272):**

```lm2
number\decimal\mpdecimal\sub_i64(input_result input_a input_b input_ctx)
```

**Реализация C:** [mpsignal.c:580](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-580)

Источник: [mpdecimal.h.in:653](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-653) · [Адаптер LMX: number.lm2:8226](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8226) · [mpsignal.c:580](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-580) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:8226](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8226)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_48eeae7501a0b7f7"></a>
## `mpd_sub_ssize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a - b. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Уменьшаемое: число, из которого вычитается b. |
| `b` | `mpd_ssize_t` | [in] Вычитаемое: число, которое вычитается из a. Этот вариант принимает b как нативное целое и преобразует его в десятичное число для вычисления. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_sub_ssize ( mpd_t * result , const mpd_t * a , mpd_ssize_t b , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_sub_ssize`](../number.lm2#L8446):**

```lm2
number\decimal\mpdecimal\sub_ssize(input_result input_a input_b input_ctx)
```

**Реализация C:** [mpsignal.c:563](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-563)

Источник: [mpdecimal.h.in:607](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-607) · [Адаптер LMX: number.lm2:8400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8400) · [mpsignal.c:563](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-563) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:8400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8400)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_f208c54809865e57"></a>
## `mpd_sub_u32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a - b. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Уменьшаемое: число, из которого вычитается b. |
| `b` | `uint32_t` | [in] Вычитаемое: число, которое вычитается из a. Этот вариант принимает b как нативное целое и преобразует его в десятичное число для вычисления. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_sub_u32 ( mpd_t * result , const mpd_t * a , uint32_t b , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_sub_u32`](../number.lm2#L10084):**

```lm2
number\decimal\mpdecimal\sub_u32(input_result input_a input_b input_ctx)
```

**Реализация C:** [mpsignal.c:597](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-597)

Источник: [mpdecimal.h.in:610](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-610) · [Адаптер LMX: number.lm2:10038](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10038) · [mpsignal.c:597](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-597) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:10038](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10038)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_11a7b35a18b2263b"></a>
## `mpd_sub_u64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a - b. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Уменьшаемое: число, из которого вычитается b. |
| `b` | `uint64_t` | [in] Вычитаемое: число, которое вычитается из a. Этот вариант принимает b как нативное целое и преобразует его в десятичное число для вычисления. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_sub_u64 ( mpd_t * result , const mpd_t * a , uint64_t b , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_sub_u64`](../number.lm2#L10199):**

```lm2
number\decimal\mpdecimal\sub_u64(input_result input_a input_b input_ctx)
```

**Реализация C:** [mpsignal.c:606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-606)

Источник: [mpdecimal.h.in:654](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-654) · [Адаптер LMX: number.lm2:10153](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10153) · [mpsignal.c:606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-606) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:10153](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10153)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_7aedc756f877e822"></a>
## `mpd_sub_uint`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи a - b. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Уменьшаемое: число, из которого вычитается b. |
| `b` | `mpd_uint_t` | [in] Вычитаемое: число, которое вычитается из a. Этот вариант принимает b как нативное целое и преобразует его в десятичное число для вычисления. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_sub_uint ( mpd_t * result , const mpd_t * a , mpd_uint_t b , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_sub_uint`](../number.lm2#L8666):**

```lm2
number\decimal\mpdecimal\sub_uint(input_result input_a input_b input_ctx)
```

**Реализация C:** [mpsignal.c:589](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-589)

Источник: [mpdecimal.h.in:609](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-609) · [Адаптер LMX: number.lm2:8620](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8620) · [mpsignal.c:589](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-589) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:8620](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8620)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_be3b64fd80f351ac"></a>
## `mpd_to_eng`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `const: @mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `fmt` | `int` | Ненулевое значение выбирает прописные буквы в записи числа, нуль — строчные. † |

**Тип результата LMX:** `@char`.

```c
char * mpd_to_eng ( const mpd_t * dec , int fmt )
```

**Нативный результат:** `char *`.

**Форма вызова [`mpd_to_eng`](../number.lm2#L7062):**

```lm2
number\decimal\mpdecimal\to_eng(input_dec input_fmt)
```

**Реализация C:** [io.c:660](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=ru#line-660)

Источник: [mpdecimal.h.in:369](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-369) · [Адаптер LMX: number.lm2:7054](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7054) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:7054](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7054)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Экспоненциальная запись](https://ru.wikipedia.org/wiki/%D0%AD%D0%BA%D1%81%D0%BF%D0%BE%D0%BD%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_27bc65fbb08e2ac4"></a>
## `mpd_to_eng_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `res` | `@@char` | Место для указателя на сформированную числовую строку. † |
| `dec` | `const: @mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `fmt` | `int` | Ненулевое значение выбирает прописные буквы в записи числа, нуль — строчные. † |

**Тип результата LMX:** `mpd_ssize_t`.

```c
mpd_ssize_t mpd_to_eng_size ( char * * res , const mpd_t * dec , int fmt )
```

**Нативный результат:** `mpd_ssize_t`.

**Форма вызова [`mpd_to_eng_size`](../number.lm2#L10491):**

```lm2
number\decimal\mpdecimal\to_eng_size(input_res input_dec input_fmt)
```

**Реализация C:** [io.c:680](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=ru#line-680)

Источник: [mpdecimal.h.in:371](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-371) · [Адаптер LMX: number.lm2:10481](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10481) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:10481](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10481)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Экспоненциальная запись](https://ru.wikipedia.org/wiki/%D0%AD%D0%BA%D1%81%D0%BF%D0%BE%D0%BD%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_c66a0b2cee26d33b"></a>
## `mpd_to_sci`

вывод в string

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `const: @mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `fmt` | `int` | Ненулевое значение выбирает прописные буквы в записи числа, нуль — строчные. † |

**Тип результата LMX:** `@char`.

```c
char * mpd_to_sci ( const mpd_t * dec , int fmt )
```

**Нативный результат:** `char *`.

**Форма вызова [`mpd_to_sci`](../number.lm2#L7070):**

```lm2
number\decimal\mpdecimal\to_sci(input_dec input_fmt)
```

**Реализация C:** [io.c:649](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=ru#line-649)

Источник: [mpdecimal.h.in:367](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-367) · [Адаптер LMX: number.lm2:7054](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7054) · [mpdecimal.h.in:368](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-368) · [Адаптер LMX: number.lm2:7054](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7054) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:7054](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7054)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_bb338f5ca9b58195"></a>
## `mpd_to_sci_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `res` | `@@char` | Место для указателя на сформированную числовую строку. † |
| `dec` | `const: @mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |
| `fmt` | `int` | Ненулевое значение выбирает прописные буквы в записи числа, нуль — строчные. † |

**Тип результата LMX:** `mpd_ssize_t`.

```c
mpd_ssize_t mpd_to_sci_size ( char * * res , const mpd_t * dec , int fmt )
```

**Нативный результат:** `mpd_ssize_t`.

**Форма вызова [`mpd_to_sci_size`](../number.lm2#L10499):**

```lm2
number\decimal\mpdecimal\to_sci_size(input_res input_dec input_fmt)
```

**Реализация C:** [io.c:671](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=ru#line-671)

Источник: [mpdecimal.h.in:370](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-370) · [Адаптер LMX: number.lm2:10481](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10481) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:10481](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10481)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_d473c0bb2cc674ce"></a>
## `mpd_trail_zeros`

Возвращает количество конечных нулей. Никакие ошибки невозможны.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dec` | `const: @mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

**Тип результата LMX:** `mpd_ssize_t`.

```c
mpd_ssize_t mpd_trail_zeros ( const mpd_t * dec )
```

**Нативный результат:** `mpd_ssize_t`.

**Форма вызова [`mpd_trail_zeros`](../number.lm2#L11111):**

```lm2
number\decimal\mpdecimal\trail_zeros(input_dec)
```

**Реализация C:** [mpdecimal.c:927](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-927)

Источник: [mpdecimal.c:925](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-925) · [mpdecimal.h.in:726](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-726) · [Адаптер LMX: number.lm2:11097](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-11097) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:11097](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-11097)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_3dd4a717653dfa48"></a>
## `mpd_trunc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи целой части a, усечённой к нулю. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Десятичный аргумент для вычисления целой части a, усечённой к нулю. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_trunc ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_trunc`](../number.lm2#L9933):**

```lm2
number\decimal\mpdecimal\trunc(input_result input_a input_ctx)
```

**Реализация C:** [mpsignal.c:929](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-929)

Источник: [mpdecimal.h.in:645](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-645) · [Адаптер LMX: number.lm2:9730](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9730) · [mpsignal.c:929](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-929) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:9730](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9730)

**По теме:** [DevDocs: trunc (связанная операция C)](https://devdocs.io/c/numeric/math/trunc) · [Википедия: Округление](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D1%80%D1%83%D0%B3%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_d88161a96035c632"></a>
## `mpd_uint_zero`

Заполните пункт назначения нулями

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@mpd_uint_t` | Массив слов коэффициента для заполнения нулями. † |
| `len` | `mpd_size_t` | Число обнуляемых слов коэффициента. † |

```c
void mpd_uint_zero ( mpd_uint_t * dest , mpd_size_t len )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_uint_zero`](../number.lm2#L10476):**

```lm2
number\decimal\mpdecimal\uint_zero(input_dest input_len)
```

**Реализация C:** [mpdecimal.c:452](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-452)

Источник: [mpdecimal.c:450](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-450) · [mpdecimal.h.in:790](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-790) · [Адаптер LMX: number.lm2:10469](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10469)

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

**Форма вызова [`mpd_validate_lconv`](../number.lm2#L11195):**

```lm2
number\decimal\mpdecimal\validate_lconv(input_spec)
```

**Реализация C:** [io.c:767](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=ru#line-767)

Источник: [mpdecimal.h.in:372](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-372) · [Адаптер LMX: number.lm2:11189](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-11189) · [mpdecimal.h.in:354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-354) · [Адаптер LMX: number.lm2:11189](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-11189)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_e8ef50354fd09630"></a>
## `mpd_version`

### Аргументы

Без аргументов.

**Тип результата LMX:** `const: @char`.

```c
const char * mpd_version ( void )
```

**Нативный результат:** `const char *`.

**Форма вызова [`mpd_version`](../number.lm2#L10781):**

```lm2
number\decimal\mpdecimal\version()
```

**Реализация C:** [mpdecimal.c:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-129)

Источник: [mpdecimal.h.in:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-76) · [Адаптер LMX: number.lm2:10776](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10776)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_d105d3542d797f06"></a>
## `mpd_word_digits`

Цифры в слове, в первую очередь, полезны для самого значимого слова.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `word` | `mpd_uint_t` | Внутреннее слово коэффициента для проверки чётности, крайней десятичной цифры либо числа цифр. † |

**Тип результата LMX:** `int`.

```c
int mpd_word_digits ( mpd_uint_t word )
```

**Нативный результат:** `int`.

**Форма вызова [`mpd_word_digits`](../number.lm2#L10772):**

```lm2
number\decimal\mpdecimal\word_digits(input_word)
```

**Реализация C — варианты исходников:** [mpdecimal.c:142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-142) · [mpdecimal.c:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-179)

Источник: [mpdecimal.c:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-140) · [mpdecimal.h.in:682](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-682) · [Адаптер LMX: number.lm2:10758](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10758)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_89c6527768ba62f2"></a>
## `mpd_xor`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | [out] Подготовленный десятичный объект для записи поцифрового логического XOR над a и b. Хранимое числовое значение заменяется результатом. |
| `a` | `const: @mpd_t` | [in] Первый логический десятичный операнд: неотрицательный, с нулевым показателем и цифрами коэффициента 0 или 1. |
| `b` | `const: @mpd_t` | [in] Второй логический десятичный операнд: неотрицательный, с нулевым показателем и цифрами коэффициента 0 или 1. |
| `ctx` | `@mpd_context_t` | [in,out] Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp. Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap. |

```c
void mpd_xor ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_xor`](../number.lm2#L9673):**

```lm2
number\decimal\mpdecimal\xor(input_result input_a input_b input_ctx)
```

**Реализация C:** [mpsignal.c:449](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-449)

Источник: [mpdecimal.h.in:596](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-596) · [Адаптер LMX: number.lm2:9494](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9494) · [mpsignal.c:449](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-449) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-1) · [Адаптер LMX: number.lm2:9494](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9494)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_535f4954735a01ca"></a>
## `mpd_zerocoeff`

установить коэффициент равным нулю или всем девяткам

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@mpd_t` | Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент. † |

```c
void mpd_zerocoeff ( mpd_t * result )
```

**Нативный результат:** `void`.

**Форма вызова [`mpd_zerocoeff`](../number.lm2#L11316):**

```lm2
number\decimal\mpdecimal\zerocoeff(input_result)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Установить коэффициент равным нулю

</details>

**Реализация C:** [mpdecimal.c:776](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-776)

Источник: [mpdecimal.c:774](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-774) · [mpdecimal.h.in:397](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-397) · [Адаптер LMX: number.lm2:11210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-11210) · [mpdecimal.h.in:398](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-398) · [Адаптер LMX: number.lm2:11210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-11210) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:11210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-11210)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)
