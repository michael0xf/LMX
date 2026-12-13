# base:stc — справка по методам

Закреплённая версия исходников: `5.0`. Лицензия: MIT.

<a id="example"></a>
## Пример на LMX · `cregex_captures`

Скомпилируем регулярное выражение `(a)(b)`. Каждая пара скобок сохраняет часть совпадения. Добавим место и для совпадения целиком.

```lm2
MatchSlots:
    const: @seq\stc\cregex: expression
    return: int
    run:
        int: captures := seq\stc\cregex_captures(expression)
        return: captures + 1
```

Две группы и одно полное совпадение занимают три позиции.

[`cregex_captures`](#method-capi_db858b3d4647e394)

## Практические примеры

- [Выделить значение из представления строки](#scenario-more_data_stc_string_view)

## Примеры вызовов

[`c_popcount`](#worked-capi_661e888bfe3d7e20) · [`cbits_size`](#worked-capi_19dd638b323e7de6) · [`cco_time`](#worked-capi_5dce750745df44fd) · [`crand32_real`](#worked-capi_69c44d1a57682945)

[`cregex_is_match`](#worked-capi_a445887439b85bbc) · [`csview_size`](#worked-capi_b94c8d68fe07fb64)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_9130f56d572409ce"></a>
## `GetSystemTimeAsFileTime`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@struct__FILETIME` | Структура для системного времени Windows в представлении FILETIME. † |

**Тип результата LMX:** `c_LINKC_void`.

```c
_c_LINKC void GetSystemTimeAsFileTime ( struct _FILETIME * )
```

**Нативный результат:** `_c_LINKC void`.

**Форма вызова [`GetSystemTimeAsFileTime`](../seq.lm2#L7210):**

```lm2
seq\stc\GetSystemTimeAsFileTime(input_arg1)
```

Источник: [coroutine.h:375](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=ru#line-375) · [Адаптер LMX: seq.lm2:7205](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7205)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)


<a id="method-capi_814d56ceb7aedb7d"></a>
## `Sleep`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `ulong` | Интервал в миллисекундах, на который текущий поток уступает исполнение. † |

**Тип результата LMX:** `c_LINKC_void`.

```c
_c_LINKC void Sleep ( unsigned long )
```

**Нативный результат:** `_c_LINKC void`.

**Форма вызова [`Sleep`](../seq.lm2#L7315):**

```lm2
seq\stc\Sleep(input_arg1)
```

Источник: [coroutine.h:376](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=ru#line-376) · [Адаптер LMX: seq.lm2:7310](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7310)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)


<a id="method-capi_38783cc945abaa7f"></a>
## `c_basehash_n`

Общие function

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `key` | `const: @` | Входные байты, хеш которых вычисляется. † |
| `len` | `isize` | Число входных байтов, включаемых в хеш. † |

**Тип результата LMX:** `size_t`.

```c
STC_INLINE size_t c_basehash_n ( const void * key , isize len )
```

**Нативный результат:** `STC_INLINE size_t`.

**Форма вызова [`c_basehash_n`](../seq.lm2#L6228):**

```lm2
seq\stc\c_basehash_n(input_key input_len)
```

**Реализация в заголовке:** [common.h:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcommon.h&lang=ru#line-240) · [Адаптер LMX: seq.lm2:6220](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6220)

Источник: [common.h:238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcommon.h&lang=ru#line-238) · [Адаптер LMX: seq.lm2:6220](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6220) · [common.h:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcommon.h&lang=ru#line-240) · [Адаптер LMX: seq.lm2:6220](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6220)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)


<a id="method-capi_51fdf6d81b52c5ca"></a>
## `c_hash_n`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `key` | `const: @` | Входные байты, хеш которых вычисляется. † |
| `len` | `isize` | Число входных байтов, включаемых в хеш. † |

**Тип результата LMX:** `size_t`.

```c
STC_INLINE size_t c_hash_n ( const void * key , isize len )
```

**Нативный результат:** `STC_INLINE size_t`.

**Форма вызова [`c_hash_n`](../seq.lm2#L6234):**

```lm2
seq\stc\c_hash_n(input_key input_len)
```

**Реализация в заголовке:** [common.h:254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcommon.h&lang=ru#line-254) · [Адаптер LMX: seq.lm2:6220](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6220)

Источник: [common.h:254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcommon.h&lang=ru#line-254) · [Адаптер LMX: seq.lm2:6220](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6220)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)


<a id="method-capi_df58763885a12638"></a>
## `c_hash_str`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |

**Тип результата LMX:** `size_t`.

```c
STC_INLINE size_t c_hash_str ( const char * str )
```

**Нативный результат:** `STC_INLINE size_t`.

**Форма вызова [`c_hash_str`](../seq.lm2#L5803):**

```lm2
seq\stc\c_hash_str(input_str)
```

**Реализация в заголовке:** [common.h:263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcommon.h&lang=ru#line-263) · [Адаптер LMX: seq.lm2:5798](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5798)

Источник: [common.h:263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcommon.h&lang=ru#line-263) · [Адаптер LMX: seq.lm2:5798](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5798)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)


<a id="method-capi_0053192868758f75"></a>
## `c_next_pow2`

получить следующую степень двойки

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `isize` | Целая вместимость, округляемая вверх до степени двойки. † |

**Тип результата LMX:** `isize`.

```c
STC_INLINE isize c_next_pow2 ( isize n )
```

**Нативный результат:** `STC_INLINE isize`.

**Форма вызова [`c_next_pow2`](../seq.lm2#L6083):**

```lm2
seq\stc\c_next_pow2(input_n)
```

**Реализация в заголовке:** [common.h:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcommon.h&lang=ru#line-285) · [Адаптер LMX: seq.lm2:6077](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6077)

Источник: [common.h:284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcommon.h&lang=ru#line-284) · [Адаптер LMX: seq.lm2:6077](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6077) · [common.h:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcommon.h&lang=ru#line-285) · [Адаптер LMX: seq.lm2:6077](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6077)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)


<a id="method-capi_661e888bfe3d7e20"></a>
## `c_popcount`

Аналогично boost::dynamic_bitset / std::bitset

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `uintptr_t` | Целое слово, единичные биты которого подсчитываются. † |

**Тип результата LMX:** `int`.

```c
STC_INLINE int c_popcount ( uintptr_t x )
```

**Нативный результат:** `STC_INLINE int`.

**Форма вызова [`c_popcount`](../seq.lm2#L7305):**

```lm2
seq\stc\c_popcount(input_x)
```

<a id="worked-capi_661e888bfe3d7e20"></a>
**Пример на LMX · `c_popcount`**

Сравним результат `c_popcount` с порогом 16, включая саму границу.

```lm2
int: measured := seq\stc\c_popcount(x)
int: atLeast16 := measured >= 16
```

При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

<details>
<summary>Подробности из документации библиотеки</summary>

#include <stdio.h>
#include "cbits.h"

int main(void) { cbits bset = cbits_with_size(23, true); cbits_reset(&bset, 9);
cbits_resize(&bset, 43, ложь);

printf("%4d: ", (int)cbits_size(&bset)); c_forrange (i, cbits_size(&bset)) printf("%d", cbits_at(&bset, i)); puts("");
cbits_set(&bset, 28);
cbits_resize(&bset, 77, правда); cbits_resize(&bset, 93, ложь); cbits_resize(&bset, 102, правда); cbits_set_value(&bset, 99, ложь);

printf("%4d: ", (int)cbits_size(&bset)); c_forrange (i, cbits_size(&bset)) printf("%d", cbits_at(&bset, i)); ставит("");

cbits_drop(&bset); }

</details>

**Реализация в заголовке — варианты исходников:** [cbits.h:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-73) · [Адаптер LMX: seq.lm2:7299](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7299) · [cbits.h:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-75) · [Адаптер LMX: seq.lm2:7299](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7299) · [cbits.h:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-77) · [Адаптер LMX: seq.lm2:7299](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7299)

Источник: [cbits.h:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-23) · [Адаптер LMX: seq.lm2:7299](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7299) · [cbits.h:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-73) · [Адаптер LMX: seq.lm2:7299](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7299)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)


<a id="method-capi_1551b2ca9031f033"></a>
## `c_strnstrn`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |
| `slen` | `isize` | Длина в байтах ограниченного текста, в котором выполняется поиск. † |
| `needle` | `const: @char` | Байтовая последовательность для поиска в ограниченном тексте. † |
| `nlen` | `isize` | Длина искомой последовательности в байтах. † |

**Тип результата LMX:** `@char`.

```c
STC_INLINE char * c_strnstrn ( const char * str , isize slen , const char * needle , isize nlen )
```

**Нативный результат:** `STC_INLINE char *`.

**Форма вызова [`c_strnstrn`](../seq.lm2#L6176):**

```lm2
seq\stc\c_strnstrn(input_str input_slen input_needle input_nlen)
```

**Реализация в заголовке:** [common.h:296](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcommon.h&lang=ru#line-296) · [Адаптер LMX: seq.lm2:6165](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6165)

Источник: [common.h:296](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcommon.h&lang=ru#line-296) · [Адаптер LMX: seq.lm2:6165](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6165)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)


<a id="method-capi_b7675553e296f0df"></a>
## `cbits_clone`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `other` | `cbits` | Исходный битовый массив, содержимое которого копируется. † |

**Тип результата LMX:** `cbits`.

```c
STC_INLINE cbits cbits_clone ( cbits other )
```

**Нативный результат:** `STC_INLINE cbits`.

**Форма вызова [`cbits_clone`](../seq.lm2#L5752):**

```lm2
seq\stc\cbits_clone(input_other)
```

**Реализация в заголовке:** [cbits.h:169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-169) · [Адаптер LMX: seq.lm2:5747](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5747)

Источник: [cbits.h:169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-169) · [Адаптер LMX: seq.lm2:5747](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5747)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)


<a id="method-capi_1ae857ae22428f05"></a>
## `cbits_copy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@cbits` | Состояние динамического битового массива с выделенными словами и логическим числом битов. † |
| `other` | `const: @cbits` | Исходный битовый массив, содержимое которого копируется. † |

**Тип результата LMX:** `@cbits`.

```c
STC_INLINE cbits * cbits_copy ( cbits * self , const cbits * other )
```

**Нативный результат:** `STC_INLINE cbits *`.

**Форма вызова [`cbits_copy`](../seq.lm2#L6467):**

```lm2
seq\stc\cbits_copy(input_self input_other)
```

**Реализация в заголовке:** [cbits.h:175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-175) · [Адаптер LMX: seq.lm2:6460](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6460)

Источник: [cbits.h:175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-175) · [Адаптер LMX: seq.lm2:6460](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6460)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)


<a id="method-capi_44a79a73547eb73d"></a>
## `cbits_drop`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@cbits` | Состояние динамического битового массива с выделенными словами и логическим числом битов. † |

```c
STC_INLINE void cbits_drop ( cbits * self )
```

**Нативный результат:** `STC_INLINE void`.

**Форма вызова [`cbits_drop`](../seq.lm2#L6967):**

```lm2
seq\stc\cbits_drop(input_self)
```

**Реализация в заголовке:** [cbits.h:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-158) · [Адаптер LMX: seq.lm2:6963](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6963)

Источник: [cbits.h:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-158) · [Адаптер LMX: seq.lm2:6963](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6963)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)


<a id="method-capi_f95f33144e9950e9"></a>
## `cbits_move`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@cbits` | Состояние динамического битового массива с выделенными словами и логическим числом битов. † |

**Тип результата LMX:** `cbits`.

```c
STC_INLINE cbits cbits_move ( cbits * self )
```

**Нативный результат:** `STC_INLINE cbits`.

**Форма вызова [`cbits_move`](../seq.lm2#L6959):**

```lm2
seq\stc\cbits_move(input_self)
```

**Реализация в заголовке:** [cbits.h:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-203) · [Адаптер LMX: seq.lm2:6954](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6954)

Источник: [cbits.h:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-203) · [Адаптер LMX: seq.lm2:6954](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6954)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)


<a id="method-capi_689b62b5f0aafd67"></a>
## `cbits_resize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@cbits` | Состояние динамического битового массива с выделенными словами и логическим числом битов. † |
| `size` | `const: isize` | Логическое число битов получаемого битового массива. † |
| `value` | `const: native_bool` | Начальное значение, назначаемое вновь создаваемым битам. † |

**Тип результата LMX:** `native_bool`.

```c
STC_INLINE bool cbits_resize ( cbits * self , const isize size , const bool value )
```

**Нативный результат:** `STC_INLINE bool`.

**Форма вызова [`cbits_resize`](../seq.lm2#L6433):**

```lm2
seq\stc\cbits_resize(input_self input_size input_value)
```

**Реализация в заголовке:** [cbits.h:184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-184) · [Адаптер LMX: seq.lm2:6424](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6424)

Источник: [cbits.h:184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-184) · [Адаптер LMX: seq.lm2:6424](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6424)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)


<a id="method-capi_fdef4e120a886653"></a>
## `cbits_set_all`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@cbits` | Состояние динамического битового массива с выделенными словами и логическим числом битов. † |
| `value` | `const: native_bool` | Логическое значение, записываемое во все биты массива. † |

```c
STC_INLINE void cbits_set_all ( cbits * self , const bool value )
```

**Нативный результат:** `STC_INLINE void`.

**Форма вызова [`cbits_set_all`](../seq.lm2#L6444):**

```lm2
seq\stc\cbits_set_all(input_self input_value)
```

**Реализация в заголовке:** [cbits.h:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-251) · [Адаптер LMX: seq.lm2:6438](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6438)

Источник: [cbits.h:200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-200) · [Адаптер LMX: seq.lm2:6438](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6438)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)


<a id="method-capi_15f6c44e5086d162"></a>
## `cbits_set_pattern`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@cbits` | Состояние динамического битового массива с выделенными словами и логическим числом битов. † |
| `pattern` | `const: uintptr_t` | Битовый узор машинного слова, повторяемый по памяти битового массива. † |

```c
STC_INLINE void cbits_set_pattern ( cbits * self , const uintptr_t pattern )
```

**Нативный результат:** `STC_INLINE void`.

**Форма вызова [`cbits_set_pattern`](../seq.lm2#L6455):**

```lm2
seq\stc\cbits_set_pattern(input_self input_pattern)
```

**Реализация в заголовке:** [cbits.h:254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-254) · [Адаптер LMX: seq.lm2:6449](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6449)

Источник: [cbits.h:201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-201) · [Адаптер LMX: seq.lm2:6449](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6449)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)


<a id="method-capi_19dd638b323e7de6"></a>
## `cbits_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `const: @cbits` | Состояние динамического битового массива с выделенными словами и логическим числом битов. † |

**Тип результата LMX:** `isize`.

```c
STC_INLINE isize cbits_size ( const cbits * self )
```

**Нативный результат:** `STC_INLINE isize`.

**Форма вызова [`cbits_size`](../seq.lm2#L7009):**

```lm2
seq\stc\cbits_size(input_self)
```

<a id="worked-capi_19dd638b323e7de6"></a>
**Пример на LMX · `cbits_size`**

Соберём входные данные для `cbits_size` в одном описании метода.

```lm2
ReadCbitsSize:
    const: @seq\stc\cbits: self
    return: seq\stc\isize
    run:
        return: seq\stc\cbits_size(self)
```

При вызове `run` получим значение типа `isize`. Его можно передать следующему методу с таким же типом входа.

**Реализация в заголовке:** [cbits.h:159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-159) · [Адаптер LMX: seq.lm2:7004](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7004)

Источник: [cbits.h:159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-159) · [Адаптер LMX: seq.lm2:7004](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7004)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)


<a id="method-capi_114a3aa02750057c"></a>
## `cbits_take`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@cbits` | Состояние динамического битового массива с выделенными словами и логическим числом битов. † |
| `other` | `cbits` | Битовый массив, владение памятью которого передаётся целевому объекту. † |

**Тип результата LMX:** `@cbits`.

```c
STC_INLINE cbits * cbits_take ( cbits * self , cbits other )
```

**Нативный результат:** `STC_INLINE cbits *`.

**Форма вызова [`cbits_take`](../seq.lm2#L6419):**

```lm2
seq\stc\cbits_take(input_self input_other)
```

**Реализация в заголовке:** [cbits.h:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-161) · [Адаптер LMX: seq.lm2:6412](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6412)

Источник: [cbits.h:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-161) · [Адаптер LMX: seq.lm2:6412](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6412)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)


<a id="method-capi_35d64d94bfc95728"></a>
## `cbits_with_pattern`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `size` | `const: isize` | Логическое число битов получаемого битового массива. † |
| `pattern` | `const: uintptr_t` | Битовый узор машинного слова, повторяемый по памяти битового массива. † |

**Тип результата LMX:** `cbits`.

```c
STC_INLINE cbits cbits_with_pattern ( const isize size , const uintptr_t pattern )
```

**Нативный результат:** `STC_INLINE cbits`.

**Форма вызова [`cbits_with_pattern`](../seq.lm2#L6215):**

```lm2
seq\stc\cbits_with_pattern(input_size input_pattern)
```

**Реализация в заголовке:** [cbits.h:215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-215) · [Адаптер LMX: seq.lm2:6208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6208)

Источник: [cbits.h:215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-215) · [Адаптер LMX: seq.lm2:6208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6208)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)


<a id="method-capi_ea60dd8195a9ff88"></a>
## `cbits_with_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `size` | `const: isize` | Логическое число битов получаемого битового массива. † |
| `value` | `const: native_bool` | Начальное значение, назначаемое вновь создаваемым битам. † |

**Тип результата LMX:** `cbits`.

```c
STC_INLINE cbits cbits_with_size ( const isize size , const bool value )
```

**Нативный результат:** `STC_INLINE cbits`.

**Форма вызова [`cbits_with_size`](../seq.lm2#L6203):**

```lm2
seq\stc\cbits_with_size(input_size input_value)
```

**Реализация в заголовке:** [cbits.h:209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-209) · [Адаптер LMX: seq.lm2:6196](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6196)

Источник: [cbits.h:209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-209) · [Адаптер LMX: seq.lm2:6196](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6196)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)


<a id="method-capi_ea927c0bef9072f1"></a>
## `cco_make_timer_sec`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sec` | `double` | Требуемая длительность таймера либо ожидания в секундах. † |

**Тип результата LMX:** `cco_timer`.

```c
static inline cco_timer cco_make_timer_sec ( double sec )
```

**Нативный результат:** `cco_timer`.

**Форма вызова [`cco_make_timer_sec`](../seq.lm2#L6030):**

```lm2
seq\stc\cco_make_timer_sec(input_sec)
```

**Реализация в заголовке:** [coroutine.h:405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=ru#line-405) · [Адаптер LMX: seq.lm2:6025](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6025)

Источник: [coroutine.h:405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=ru#line-405) · [Адаптер LMX: seq.lm2:6025](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6025)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)


<a id="method-capi_cf8202c195d3cbf8"></a>
## `cco_restart_timer`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tm` | `@cco_timer` | Состояние таймера сопрограммы с временем начала и заданной длительностью. † |

```c
static inline void cco_restart_timer ( cco_timer * tm )
```

**Нативный результат:** `void`.

**Форма вызова [`cco_restart_timer`](../seq.lm2#L6999):**

```lm2
seq\stc\cco_restart_timer(input_tm)
```

**Реализация в заголовке:** [coroutine.h:415](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=ru#line-415) · [Адаптер LMX: seq.lm2:6995](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6995)

Источник: [coroutine.h:415](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=ru#line-415) · [Адаптер LMX: seq.lm2:6995](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6995)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)


<a id="method-capi_b3d1291644c6a3f8"></a>
## `cco_sleep_sec`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sec` | `double` | Требуемая длительность таймера либо ожидания в секундах. † |

```c
static inline void cco_sleep_sec ( double sec )
```

**Нативный результат:** `void`.

**Форма вызова [`cco_sleep_sec`](../seq.lm2#L6038):**

```lm2
seq\stc\cco_sleep_sec(input_sec)
```

**Реализация в заголовке — варианты исходников:** [coroutine.h:384](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=ru#line-384) · [Адаптер LMX: seq.lm2:6034](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6034) · [coroutine.h:395](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=ru#line-395) · [Адаптер LMX: seq.lm2:6034](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6034)

Источник: [coroutine.h:384](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=ru#line-384) · [Адаптер LMX: seq.lm2:6034](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6034)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)


<a id="method-capi_36502cebfb22ad23"></a>
## `cco_start_timer_sec`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tm` | `@cco_timer` | Состояние таймера сопрограммы с временем начала и заданной длительностью. † |
| `sec` | `double` | Требуемая длительность таймера либо ожидания в секундах. † |

```c
static inline void cco_start_timer_sec ( cco_timer * tm , double sec )
```

**Нативный результат:** `void`.

**Форма вызова [`cco_start_timer_sec`](../seq.lm2#L6478):**

```lm2
seq\stc\cco_start_timer_sec(input_tm input_sec)
```

**Реализация в заголовке:** [coroutine.h:410](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=ru#line-410) · [Адаптер LMX: seq.lm2:6472](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6472)

Источник: [coroutine.h:410](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=ru#line-410) · [Адаптер LMX: seq.lm2:6472](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6472)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)


<a id="method-capi_74261830af78f0a6"></a>
## `cco_taskrunner`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `co` | `@struct_cco_taskrunner` | Состояние исполнителя задач сопрограмм с активной задачей и ходом планирования. † |

**Тип результата LMX:** `int`.

```c
extern int cco_taskrunner ( struct cco_taskrunner * co )
```

**Нативный результат:** `int`.

**Форма вызова [`cco_taskrunner`](../seq.lm2#L7220):**

```lm2
seq\stc\cco_taskrunner(input_co)
```

**Реализация в заголовке:** [coroutine.h:258](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=ru#line-258) · [Адаптер LMX: seq.lm2:7215](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7215)

Источник: [coroutine.h:241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=ru#line-241) · [Адаптер LMX: seq.lm2:7215](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7215)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)


<a id="method-capi_5dce750745df44fd"></a>
## `cco_time`

64-битовое значение, представляющее 1/10-е использование с января 1 1601, 00:00 UTC

### Аргументы

Без аргументов.

**Тип результата LMX:** `double`.

```c
static inline double cco_time ( void )
```

**Нативный результат:** `double`.

**Форма вызова [`cco_time`](../seq.lm2#L6923):**

```lm2
seq\stc\cco_time()
```

<a id="worked-capi_5dce750745df44fd"></a>
**Пример на LMX · `cco_time`**

Измерим отклонение результата `cco_time` от опорного значения `reference`.

```lm2
double: observed := seq\stc\cco_time()
double: difference := observed - reference
```

Знак разности показывает направление отклонения. Например, для 2,5 и 2 получим 0,5.

**Реализация в заголовке — варианты исходников:** [coroutine.h:378](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=ru#line-378) · [Адаптер LMX: seq.lm2:6917](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6917) · [coroutine.h:389](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=ru#line-389) · [Адаптер LMX: seq.lm2:6917](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6917)

Источник: [coroutine.h:378](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=ru#line-378) · [Адаптер LMX: seq.lm2:6917](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6917)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)


<a id="method-capi_283d1f997ad006b6"></a>
## `cco_timer_elapsed_sec`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tm` | `@cco_timer` | Состояние таймера сопрограммы с временем начала и заданной длительностью. † |

**Тип результата LMX:** `double`.

```c
static inline double cco_timer_elapsed_sec ( cco_timer * tm )
```

**Нативный результат:** `double`.

**Форма вызова [`cco_timer_elapsed_sec`](../seq.lm2#L6977):**

```lm2
seq\stc\cco_timer_elapsed_sec(input_tm)
```

**Реализация в заголовке:** [coroutine.h:423](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=ru#line-423) · [Адаптер LMX: seq.lm2:6972](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6972)

Источник: [coroutine.h:423](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=ru#line-423) · [Адаптер LMX: seq.lm2:6972](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6972)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)


<a id="method-capi_9849480239cc5025"></a>
## `cco_timer_expired`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tm` | `@cco_timer` | Состояние таймера сопрограммы с временем начала и заданной длительностью. † |

**Тип результата LMX:** `native_bool`.

```c
static inline bool cco_timer_expired ( cco_timer * tm )
```

**Нативный результат:** `bool`.

**Форма вызова [`cco_timer_expired`](../seq.lm2#L6991):**

```lm2
seq\stc\cco_timer_expired(input_tm)
```

**Реализация в заголовке:** [coroutine.h:419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=ru#line-419) · [Адаптер LMX: seq.lm2:6986](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6986)

Источник: [coroutine.h:419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=ru#line-419) · [Адаптер LMX: seq.lm2:6986](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6986)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)


<a id="method-capi_c101cba45f4f8ac1"></a>
## `cco_timer_remaining_sec`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tm` | `@cco_timer` | Состояние таймера сопрограммы с временем начала и заданной длительностью. † |

**Тип результата LMX:** `double`.

```c
static inline double cco_timer_remaining_sec ( cco_timer * tm )
```

**Нативный результат:** `double`.

**Форма вызова [`cco_timer_remaining_sec`](../seq.lm2#L6982):**

```lm2
seq\stc\cco_timer_remaining_sec(input_tm)
```

**Реализация в заголовке:** [coroutine.h:427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=ru#line-427) · [Адаптер LMX: seq.lm2:6972](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6972)

Источник: [coroutine.h:427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=ru#line-427) · [Адаптер LMX: seq.lm2:6972](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6972)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)


<a id="method-capi_e923c076bc8143ea"></a>
## `coption_get`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `opt` | `@coption` | выход; должен быть инициализирован coption_init() при первом вызове |
| `argc` | `int` | Число элементов командной строки в argv. † |
| `argv` | `@[]@char` | Строки аргументов командной строки, просматриваемые в поиске параметров. † |
| `shortopts` | `const: @char` | Описание коротких параметров с отметками обязательных либо необязательных значений. † |
| `longopts` | `const: @coption_long` | Массив описаний длинных параметров с именами, требованиями к значениям и возвращаемыми кодами. † |

**Тип результата LMX:** `int`.

```c
static int coption_get ( coption * opt , int argc , char * argv [ ] , const char * shortopts , const coption_long * longopts )
```

**Результат:** ASCII val для короткого опциона; longopt.val для длинного опциона; -1, если argv[] полностью обработан; '?' для неизвестной опции или неоднозначной длинной опции; ':', если argument опции отсутствует

**Форма вызова [`coption_get`](../seq.lm2#L6610):**

```lm2
seq\stc\coption_get(input_opt input_argc input_argv input_shortopts input_longopts)
```

**Реализация в заголовке:** [coption.h:108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoption.h&lang=ru#line-108) · [Адаптер LMX: seq.lm2:6593](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6593)

Источник: [coption.h:103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoption.h&lang=ru#line-103) · [Адаптер LMX: seq.lm2:6593](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6593) · [coption.h:108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoption.h&lang=ru#line-108) · [Адаптер LMX: seq.lm2:6593](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6593)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)


<a id="method-capi_f228e61d8d6ee2da"></a>
## `coption_init`

### Аргументы

Без аргументов.

**Тип результата LMX:** `coption`.

```c
static inline coption coption_init ( void )
```

**Нативный результат:** `coption`.

**Форма вызова [`coption_init`](../seq.lm2#L6914):**

```lm2
seq\stc\coption_init()
```

**Реализация в заголовке:** [coption.h:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoption.h&lang=ru#line-89) · [Адаптер LMX: seq.lm2:6909](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6909)

Источник: [coption.h:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoption.h&lang=ru#line-89) · [Адаптер LMX: seq.lm2:6909](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6909)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)


<a id="method-capi_f805820a4f496ba2"></a>
## `coption_permute_`

переместить argv[j] на n элементов влево

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `argv` | `@[]@char` | Входной и выходной массив указателей аргументов, в котором один элемент переносится влево, а промежуточные сдвигаются вправо. † |
| `j` | `int` | Индекс элемента аргументов, перемещаемого влево. † |
| `n` | `int` | Число позиций, на которое argv[j] перемещается влево. † |

```c
static void coption_permute_ ( char * argv [ ] , int j , int n )
```

**Нативный результат:** `void`.

**Форма вызова [`coption_permute_`](../seq.lm2#L6098):**

```lm2
seq\stc\coption_permute_(input_argv input_j input_n)
```

**Реализация в заголовке:** [coption.h:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoption.h&lang=ru#line-95) · [Адаптер LMX: seq.lm2:6088](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6088)

Источник: [coption.h:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoption.h&lang=ru#line-94) · [Адаптер LMX: seq.lm2:6088](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6088) · [coption.h:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoption.h&lang=ru#line-95) · [Адаптер LMX: seq.lm2:6088](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6088)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)


<a id="method-capi_588cc6a864b59ec6"></a>
## `crand32_from`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `seed` | `uint32_t` | Начальное значение состояния генератора псевдослучайных чисел. † |

**Тип результата LMX:** `crand32`.

```c
STC_INLINE crand32 crand32_from ( uint32_t seed )
```

**Нативный результат:** `STC_INLINE crand32`.

**Форма вызова [`crand32_from`](../seq.lm2#L7268):**

```lm2
seq\stc\crand32_from(input_seed)
```

**Реализация в заголовке:** [random.h:185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-185) · [Адаптер LMX: seq.lm2:7263](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7263)

Источник: [random.h:185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-185) · [Адаптер LMX: seq.lm2:7263](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7263)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: random.h:185 (stc: crand32_from)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-185) · [Адаптер LMX: seq.lm2:7263](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7263)


<a id="method-capi_ba45c3005f8eb2ca"></a>
## `crand32_make_uniform`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `low` | `int32_t` | Включённая нижняя граница равномерного целочисленного распределения. † |
| `high` | `int32_t` | Включённая верхняя граница равномерного целочисленного распределения. † |

**Тип результата LMX:** `crand32_uniform_dist`.

```c
STC_INLINE crand32_uniform_dist crand32_make_uniform ( int32_t low , int32_t high )
```

**Нативный результат:** `STC_INLINE crand32_uniform_dist`.

**Форма вызова [`crand32_make_uniform`](../seq.lm2#L6050):**

```lm2
seq\stc\crand32_make_uniform(input_low input_high)
```

**Реализация в заголовке:** [random.h:202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-202) · [Адаптер LMX: seq.lm2:6043](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6043)

Источник: [random.h:202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-202) · [Адаптер LMX: seq.lm2:6043](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6043)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: random.h:202 (stc: crand32_make_uniform)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-202) · [Адаптер LMX: seq.lm2:6043](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6043)


<a id="method-capi_69c44d1a57682945"></a>
## `crand32_real`

### Аргументы

Без аргументов.

**Тип результата LMX:** `double`.

```c
STC_INLINE double crand32_real ( void )
```

**Нативный результат:** `STC_INLINE double`.

**Форма вызова [`crand32_real`](../seq.lm2#L6928):**

```lm2
seq\stc\crand32_real()
```

<a id="worked-capi_69c44d1a57682945"></a>
**Пример на LMX · `crand32_real`**

Измерим отклонение результата `crand32_real` от опорного значения `reference`.

```lm2
double: observed := seq\stc\crand32_real()
double: difference := observed - reference
```

Знак разности показывает направление отклонения. Например, для 2,5 и 2 получим 0,5.

**Реализация в заголовке:** [random.h:191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-191) · [Адаптер LMX: seq.lm2:6917](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6917)

Источник: [random.h:191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-191) · [Адаптер LMX: seq.lm2:6917](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6917)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: random.h:191 (stc: crand32_real)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-191) · [Адаптер LMX: seq.lm2:6917](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6917)


<a id="method-capi_a1d020e6e48bc2c1"></a>
## `crand32_real_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@crand32` | Изменяемое состояние генератора случайных чисел, продвигаемое при извлечении значений. † |
| `stream` | `uint32_t` | Выбор последовательности, различающий независимые потоки генератора случайных чисел. † |

**Тип результата LMX:** `double`.

```c
STC_INLINE double crand32_real_r ( crand32 * rng , uint32_t stream )
```

**Нативный результат:** `STC_INLINE double`.

**Форма вызова [`crand32_real_r`](../seq.lm2#L6632):**

```lm2
seq\stc\crand32_real_r(input_rng input_stream)
```

**Реализация в заголовке:** [random.h:174](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-174) · [Адаптер LMX: seq.lm2:6625](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6625)

Источник: [random.h:174](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-174) · [Адаптер LMX: seq.lm2:6625](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6625)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: random.h:174 (stc: crand32_real_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-174) · [Адаптер LMX: seq.lm2:6625](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6625)


<a id="method-capi_a502f5810dcd5c8a"></a>
## `crand32_seed`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `seed` | `uint32_t` | Начальное значение состояния генератора псевдослучайных чисел. † |

```c
STC_INLINE void crand32_seed ( uint32_t seed )
```

**Нативный результат:** `STC_INLINE void`.

**Форма вызова [`crand32_seed`](../seq.lm2#L7276):**

```lm2
seq\stc\crand32_seed(input_seed)
```

**Реализация в заголовке:** [random.h:182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-182) · [Адаптер LMX: seq.lm2:7272](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7272)

Источник: [random.h:182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-182) · [Адаптер LMX: seq.lm2:7272](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7272)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: random.h:182 (stc: crand32_seed)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-182) · [Адаптер LMX: seq.lm2:7272](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7272)


<a id="method-capi_2db2a89c1ea677e6"></a>
## `crand32_seed_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@crand32` | Изменяемое состояние генератора случайных чисел, продвигаемое при извлечении значений. † |
| `seed` | `uint32_t` | Начальное значение состояния генератора псевдослучайных чисел. † |

```c
STC_INLINE void crand32_seed_r ( crand32 * rng , uint32_t seed )
```

**Нативный результат:** `STC_INLINE void`.

**Форма вызова [`crand32_seed_r`](../seq.lm2#L6621):**

```lm2
seq\stc\crand32_seed_r(input_rng input_seed)
```

**Реализация в заголовке:** [random.h:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-156) · [Адаптер LMX: seq.lm2:6615](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6615)

Источник: [random.h:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-156) · [Адаптер LMX: seq.lm2:6615](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6615)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: random.h:156 (stc: crand32_seed_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-156) · [Адаптер LMX: seq.lm2:6615](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6615)


<a id="method-capi_dada9cb43f6a0463"></a>
## `crand32_uint`

### Аргументы

Без аргументов.

**Тип результата LMX:** `uint32_t`.

```c
STC_INLINE uint32_t crand32_uint ( void )
```

**Нативный результат:** `STC_INLINE uint32_t`.

**Форма вызова [`crand32_uint`](../seq.lm2#L6941):**

```lm2
seq\stc\crand32_uint()
```

**Реализация в заголовке:** [random.h:188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-188) · [Адаптер LMX: seq.lm2:6936](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6936)

Источник: [random.h:188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-188) · [Адаптер LMX: seq.lm2:6936](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6936)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: random.h:188 (stc: crand32_uint)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-188) · [Адаптер LMX: seq.lm2:6936](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6936)


<a id="method-capi_077602592beeda33"></a>
## `crand32_uint_r`

Минимальная длина периода 2^32 для каждого stream. 2^31 stream (только нечетные числа)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@crand32` | Изменяемое состояние генератора случайных чисел, продвигаемое при извлечении значений. † |
| `stream` | `uint32_t` | Выбор последовательности, различающий независимые потоки генератора случайных чисел. † |

**Тип результата LMX:** `uint32_t`.

```c
STC_INLINE uint32_t crand32_uint_r ( crand32 * rng , uint32_t stream )
```

**Нативный результат:** `STC_INLINE uint32_t`.

**Форма вызова [`crand32_uint_r`](../seq.lm2#L6644):**

```lm2
seq\stc\crand32_uint_r(input_rng input_stream)
```

**Реализация в заголовке:** [random.h:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-165) · [Адаптер LMX: seq.lm2:6636](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6636)

Источник: [random.h:164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-164) · [Адаптер LMX: seq.lm2:6636](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6636) · [random.h:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-165) · [Адаптер LMX: seq.lm2:6636](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6636)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: random.h:165 (stc: crand32_uint_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-165) · [Адаптер LMX: seq.lm2:6636](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6636)


<a id="method-capi_434330eb371ca80d"></a>
## `crand32_uniform`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `d` | `@crand32_uniform_dist` | Подготовленные параметры равномерного распределения с целочисленным интервалом и коэффициентами выборки. † |

**Тип результата LMX:** `int64_t`.

```c
STC_INLINE int64_t crand32_uniform ( crand32_uniform_dist * d )
```

**Нативный результат:** `STC_INLINE int64_t`.

**Форма вызова [`crand32_uniform`](../seq.lm2#L7151):**

```lm2
seq\stc\crand32_uniform(input_d)
```

**Реализация в заголовке:** [random.h:217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-217) · [Адаптер LMX: seq.lm2:7145](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7145)

Источник: [random.h:217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-217) · [Адаптер LMX: seq.lm2:7145](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7145)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: random.h:217 (stc: crand32_uniform)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-217) · [Адаптер LMX: seq.lm2:7145](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7145)


<a id="method-capi_e0ff6eab63085cf2"></a>
## `crand32_uniform_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@crand32` | Изменяемое состояние генератора случайных чисел, продвигаемое при извлечении значений. † |
| `stream` | `uint32_t` | Выбор последовательности, различающий независимые потоки генератора случайных чисел. † |
| `d` | `@crand32_uniform_dist` | Подготовленные параметры равномерного распределения с целочисленным интервалом и коэффициентами выборки. † |

**Тип результата LMX:** `int32_t`.

```c
STC_INLINE int32_t crand32_uniform_r ( crand32 * rng , uint32_t stream , crand32_uniform_dist * d )
```

**Нативный результат:** `STC_INLINE int32_t`.

**Форма вызова [`crand32_uniform_r`](../seq.lm2#L6659):**

```lm2
seq\stc\crand32_uniform_r(input_rng input_stream input_d)
```

**Реализация в заголовке:** [random.h:209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-209) · [Адаптер LMX: seq.lm2:6649](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6649)

Источник: [random.h:209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-209) · [Адаптер LMX: seq.lm2:6649](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6649)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: random.h:209 (stc: crand32_uniform_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-209) · [Адаптер LMX: seq.lm2:6649](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6649)


<a id="method-capi_baf3789147a850db"></a>
## `crand64_from`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `seed` | `uint64_t` | Начальное значение состояния генератора псевдослучайных чисел. † |

**Тип результата LMX:** `crand64`.

```c
STC_INLINE crand64 crand64_from ( uint64_t seed )
```

**Нативный результат:** `STC_INLINE crand64`.

**Форма вызова [`crand64_from`](../seq.lm2#L7286):**

```lm2
seq\stc\crand64_from(input_seed)
```

**Реализация в заголовке:** [random.h:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-102) · [Адаптер LMX: seq.lm2:7281](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7281)

Источник: [random.h:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-102) · [Адаптер LMX: seq.lm2:7281](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7281)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: random.h:102 (stc: crand64_from)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-102) · [Адаптер LMX: seq.lm2:7281](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7281)


<a id="method-capi_97f2b1aa7b0b2db4"></a>
## `crand64_make_uniform`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `low` | `int64_t` | Включённая нижняя граница равномерного целочисленного распределения. † |
| `high` | `int64_t` | Включённая верхняя граница равномерного целочисленного распределения. † |

**Тип результата LMX:** `crand64_uniform_dist`.

```c
STC_INLINE crand64_uniform_dist crand64_make_uniform ( int64_t low , int64_t high )
```

**Нативный результат:** `STC_INLINE crand64_uniform_dist`.

**Форма вызова [`crand64_make_uniform`](../seq.lm2#L6062):**

```lm2
seq\stc\crand64_make_uniform(input_low input_high)
```

**Реализация в заголовке:** [random.h:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-119) · [Адаптер LMX: seq.lm2:6055](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6055)

Источник: [random.h:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-119) · [Адаптер LMX: seq.lm2:6055](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6055)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: random.h:119 (stc: crand64_make_uniform)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-119) · [Адаптер LMX: seq.lm2:6055](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6055)


<a id="method-capi_79bc13c6d1ef2fbe"></a>
## `crand64_normal`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `d` | `@crand64_normal_dist` | Состояние нормального распределения со средним, отклонением и возможным сохранённым отсчётом. † |

**Тип результата LMX:** `double`.

```c
STC_API double crand64_normal ( crand64_normal_dist * d )
```

**Нативный результат:** `double`.

**Форма вызова [`crand64_normal`](../seq.lm2#L7161):**

```lm2
seq\stc\crand64_normal(input_d)
```

**Реализация в заголовке:** [random.h:246](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-246) · [Адаптер LMX: seq.lm2:7156](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7156)

Источник: [random.h:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-43) · [Адаптер LMX: seq.lm2:7156](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7156)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: random.h:43 (stc: crand64_normal)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-43) · [Адаптер LMX: seq.lm2:7156](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7156)


<a id="method-capi_0dd2972a7f0ae055"></a>
## `crand64_normal_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@crand64` | Изменяемое состояние генератора случайных чисел, продвигаемое при извлечении значений. † |
| `stream` | `uint64_t` | Выбор последовательности, различающий независимые потоки генератора случайных чисел. † |
| `d` | `@crand64_normal_dist` | Состояние нормального распределения со средним, отклонением и возможным сохранённым отсчётом. † |

**Тип результата LMX:** `double`.

```c
STC_API double crand64_normal_r ( crand64 * rng , uint64_t stream , crand64_normal_dist * d )
```

**Нативный результат:** `double`.

**Форма вызова [`crand64_normal_r`](../seq.lm2#L6707):**

```lm2
seq\stc\crand64_normal_r(input_rng input_stream input_d)
```

**Реализация в заголовке:** [random.h:230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-230) · [Адаптер LMX: seq.lm2:6698](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6698)

Источник: [random.h:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-44) · [Адаптер LMX: seq.lm2:6698](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6698)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: random.h:44 (stc: crand64_normal_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-44) · [Адаптер LMX: seq.lm2:6698](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6698)


<a id="method-capi_7aff763c7397aa02"></a>
## `crand64_real`

### Аргументы

Без аргументов.

**Тип результата LMX:** `double`.

```c
STC_INLINE double crand64_real ( void )
```

**Нативный результат:** `STC_INLINE double`.

**Форма вызова [`crand64_real`](../seq.lm2#L6933):**

```lm2
seq\stc\crand64_real()
```

**Реализация в заголовке:** [random.h:108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-108) · [Адаптер LMX: seq.lm2:6917](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6917)

Источник: [random.h:108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-108) · [Адаптер LMX: seq.lm2:6917](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6917)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: random.h:108 (stc: crand64_real)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-108) · [Адаптер LMX: seq.lm2:6917](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6917)


<a id="method-capi_94196b470a5677e0"></a>
## `crand64_real_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@crand64` | Изменяемое состояние генератора случайных чисел, продвигаемое при извлечении значений. † |
| `stream` | `uint64_t` | Выбор последовательности, различающий независимые потоки генератора случайных чисел. † |

**Тип результата LMX:** `double`.

```c
STC_INLINE double crand64_real_r ( crand64 * rng , uint64_t stream )
```

**Нативный результат:** `STC_INLINE double`.

**Форма вызова [`crand64_real_r`](../seq.lm2#L6681):**

```lm2
seq\stc\crand64_real_r(input_rng input_stream)
```

**Реализация в заголовке:** [random.h:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-91) · [Адаптер LMX: seq.lm2:6674](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6674)

Источник: [random.h:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-91) · [Адаптер LMX: seq.lm2:6674](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6674)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: random.h:91 (stc: crand64_real_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-91) · [Адаптер LMX: seq.lm2:6674](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6674)


<a id="method-capi_6e08cc81b5c9709b"></a>
## `crand64_seed`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `seed` | `uint64_t` | Начальное значение состояния генератора псевдослучайных чисел. † |

```c
STC_INLINE void crand64_seed ( uint64_t seed )
```

**Нативный результат:** `STC_INLINE void`.

**Форма вызова [`crand64_seed`](../seq.lm2#L7294):**

```lm2
seq\stc\crand64_seed(input_seed)
```

**Реализация в заголовке:** [random.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-99) · [Адаптер LMX: seq.lm2:7290](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7290)

Источник: [random.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-99) · [Адаптер LMX: seq.lm2:7290](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7290)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: random.h:99 (stc: crand64_seed)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-99) · [Адаптер LMX: seq.lm2:7290](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7290)


<a id="method-capi_42d1258d700e3319"></a>
## `crand64_seed_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@crand64` | Изменяемое состояние генератора случайных чисел, продвигаемое при извлечении значений. † |
| `seed` | `uint64_t` | Начальное значение состояния генератора псевдослучайных чисел. † |

```c
STC_INLINE void crand64_seed_r ( crand64 * rng , uint64_t seed )
```

**Нативный результат:** `STC_INLINE void`.

**Форма вызова [`crand64_seed_r`](../seq.lm2#L6670):**

```lm2
seq\stc\crand64_seed_r(input_rng input_seed)
```

**Реализация в заголовке:** [random.h:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-73) · [Адаптер LMX: seq.lm2:6664](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6664)

Источник: [random.h:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-73) · [Адаптер LMX: seq.lm2:6664](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6664)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: random.h:73 (stc: crand64_seed_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-73) · [Адаптер LMX: seq.lm2:6664](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6664)


<a id="method-capi_705e426e5cdd70df"></a>
## `crand64_uint`

### Аргументы

Без аргументов.

**Тип результата LMX:** `uint64_t`.

```c
STC_INLINE uint64_t crand64_uint ( void )
```

**Нативный результат:** `STC_INLINE uint64_t`.

**Форма вызова [`crand64_uint`](../seq.lm2#L6949):**

```lm2
seq\stc\crand64_uint()
```

**Реализация в заголовке:** [random.h:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-105) · [Адаптер LMX: seq.lm2:6944](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6944)

Источник: [random.h:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-105) · [Адаптер LMX: seq.lm2:6944](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6944)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: random.h:105 (stc: crand64_uint)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-105) · [Адаптер LMX: seq.lm2:6944](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6944)


<a id="method-capi_0453ddda334a88dd"></a>
## `crand64_uint_r`

Минимальная длина периода 2^64 для каждого stream. 2^63 stream (только нечетные числа)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@crand64` | Изменяемое состояние генератора случайных чисел, продвигаемое при извлечении значений. † |
| `stream` | `uint64_t` | Выбор последовательности, различающий независимые потоки генератора случайных чисел. † |

**Тип результата LMX:** `uint64_t`.

```c
STC_INLINE uint64_t crand64_uint_r ( crand64 * rng , uint64_t stream )
```

**Нативный результат:** `STC_INLINE uint64_t`.

**Форма вызова [`crand64_uint_r`](../seq.lm2#L6693):**

```lm2
seq\stc\crand64_uint_r(input_rng input_stream)
```

**Реализация в заголовке:** [random.h:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-82) · [Адаптер LMX: seq.lm2:6685](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6685)

Источник: [random.h:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-81) · [Адаптер LMX: seq.lm2:6685](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6685) · [random.h:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-82) · [Адаптер LMX: seq.lm2:6685](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6685)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: random.h:82 (stc: crand64_uint_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-82) · [Адаптер LMX: seq.lm2:6685](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6685)


<a id="method-capi_011466c0fa53977e"></a>
## `crand64_uniform`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `d` | `@crand64_uniform_dist` | Подготовленные параметры равномерного распределения с целочисленным интервалом и коэффициентами выборки. † |

**Тип результата LMX:** `int64_t`.

```c
STC_INLINE int64_t crand64_uniform ( crand64_uniform_dist * d )
```

**Нативный результат:** `STC_INLINE int64_t`.

**Форма вызова [`crand64_uniform`](../seq.lm2#L7172):**

```lm2
seq\stc\crand64_uniform(input_d)
```

**Реализация в заголовке:** [random.h:149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-149) · [Адаптер LMX: seq.lm2:7166](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7166)

Источник: [random.h:149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-149) · [Адаптер LMX: seq.lm2:7166](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7166)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: random.h:149 (stc: crand64_uniform)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-149) · [Адаптер LMX: seq.lm2:7166](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7166)


<a id="method-capi_e00bcec216e13b67"></a>
## `crand64_uniform_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rng` | `@crand64` | Изменяемое состояние генератора случайных чисел, продвигаемое при извлечении значений. † |
| `stream` | `uint64_t` | Выбор последовательности, различающий независимые потоки генератора случайных чисел. † |
| `d` | `@crand64_uniform_dist` | Подготовленные параметры равномерного распределения с целочисленным интервалом и коэффициентами выборки. † |

**Тип результата LMX:** `int64_t`.

```c
STC_INLINE int64_t crand64_uniform_r ( crand64 * rng , uint64_t stream , crand64_uniform_dist * d )
```

**Нативный результат:** `STC_INLINE int64_t`.

**Форма вызова [`crand64_uniform_r`](../seq.lm2#L6722):**

```lm2
seq\stc\crand64_uniform_r(input_rng input_stream input_d)
```

**Реализация в заголовке:** [random.h:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-139) · [Адаптер LMX: seq.lm2:6712](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6712)

Источник: [random.h:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-139) · [Адаптер LMX: seq.lm2:6712](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6712)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: random.h:139 (stc: crand64_uniform_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Frandom.h&lang=ru#line-139) · [Адаптер LMX: seq.lm2:6712](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6712)


<a id="method-capi_db858b3d4647e394"></a>
## `cregex_captures`

количество групп захвата в шаблоне регулярного выражения, исключая захват полного совпадения (0)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `re` | `const: @cregex` | Объект регулярного выражения со скомпилированным шаблоном и сведениями о группах захвата. † |

**Тип результата LMX:** `int`.

```c
int cregex_captures ( const cregex * re )
```

**Нативный результат:** `int`.

**Форма вызова [`cregex_captures`](../seq.lm2#L7020):**

```lm2
seq\stc\cregex_captures(input_re)
```

**Реализация C:** [cregex_prv.c:1283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fpriv%2Fcregex_prv.c&lang=ru#line-1283)

Источник: [cregex.h:108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=ru#line-108) · [Адаптер LMX: seq.lm2:7014](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7014) · [cregex.h:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=ru#line-109) · [Адаптер LMX: seq.lm2:7014](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7014)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)


<a id="method-capi_3ec8f060c162d032"></a>
## `cregex_compile`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `re` | `@cregex` | Объект регулярного выражения со скомпилированным шаблоном и сведениями о группах захвата. † |
| `pattern` | `const: @char` | Текст регулярного выражения для компиляции и поиска либо замены. † |

**Тип результата LMX:** `int`.

```c
STC_INLINE int cregex_compile ( cregex * re , const char * pattern )
```

**Нативный результат:** `STC_INLINE int`.

**Форма вызова [`cregex_compile`](../seq.lm2#L6734):**

```lm2
seq\stc\cregex_compile(input_re input_pattern)
```

**Реализация в заголовке:** [cregex.h:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=ru#line-95) · [Адаптер LMX: seq.lm2:6727](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6727)

Источник: [cregex.h:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=ru#line-95) · [Адаптер LMX: seq.lm2:6727](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6727)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)


<a id="method-capi_d90cde3232737fe3"></a>
## `cregex_compile_pro`

скомпилировать регулярное выражение по шаблону. в случае сбоя верните CREG_OK или отрицательный error code.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `re` | `@cregex` | Объект регулярного выражения со скомпилированным шаблоном и сведениями о группах захвата. † |
| `pattern` | `const: @char` | Текст регулярного выражения для компиляции и поиска либо замены. † |
| `cflags` | `int` | Флаги компиляции шаблона, например игнорирование регистра либо совпадение точки с переводом строки. † |

**Тип результата LMX:** `int`.

```c
int cregex_compile_pro ( cregex * re , const char * pattern , int cflags )
```

**Нативный результат:** `int`.

**Форма вызова [`cregex_compile_pro`](../seq.lm2#L6749):**

```lm2
seq\stc\cregex_compile_pro(input_re input_pattern input_cflags)
```

<details>
<summary>Подробности из документации библиотеки</summary>

-------------------------------------------------------------- API function

</details>

**Реализация C:** [cregex_prv.c:1276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fpriv%2Fcregex_prv.c&lang=ru#line-1276)

Источник: [cregex_prv.c:1271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fpriv%2Fcregex_prv.c&lang=ru#line-1271) · [cregex.h:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=ru#line-92) · [Адаптер LMX: seq.lm2:6739](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6739) · [cregex.h:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=ru#line-93) · [Адаптер LMX: seq.lm2:6739](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6739)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)


<a id="method-capi_2b33d15869e33f3d"></a>
## `cregex_drop`

уничтожить регулярное выражение

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `re` | `@cregex` | Объект регулярного выражения со скомпилированным шаблоном и сведениями о группах захвата. † |

```c
void cregex_drop ( cregex * re )
```

**Нативный результат:** `void`.

**Форма вызова [`cregex_drop`](../seq.lm2#L7182):**

```lm2
seq\stc\cregex_drop(input_re)
```

**Реализация C:** [cregex_prv.c:1340](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fpriv%2Fcregex_prv.c&lang=ru#line-1340)

Источник: [cregex.h:162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=ru#line-162) · [Адаптер LMX: seq.lm2:7177](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7177) · [cregex.h:163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=ru#line-163) · [Адаптер LMX: seq.lm2:7177](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7177)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)


<a id="method-capi_fe2b003e6a69ce59"></a>
## `cregex_from`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pattern` | `const: @char` | Текст регулярного выражения для компиляции и поиска либо замены. † |

**Тип результата LMX:** `cregex`.

```c
STC_INLINE cregex cregex_from ( const char * pattern )
```

**Нативный результат:** `STC_INLINE cregex`.

**Форма вызова [`cregex_from`](../seq.lm2#L5785):**

```lm2
seq\stc\cregex_from(input_pattern)
```

**Реализация в заголовке:** [cregex.h:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=ru#line-104) · [Адаптер LMX: seq.lm2:5780](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5780)

Источник: [cregex.h:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=ru#line-104) · [Адаптер LMX: seq.lm2:5780](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5780)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)


<a id="method-capi_a445887439b85bbc"></a>
## `cregex_is_match`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `re` | `const: @cregex` | Объект регулярного выражения со скомпилированным шаблоном и сведениями о группах захвата. † |
| `input` | `const: @char` | Текст либо ограниченный строковый срез для поиска совпадений регулярного выражения. † |

**Тип результата LMX:** `native_bool`.

```c
STC_INLINE bool cregex_is_match ( const cregex * re , const char * input )
```

**Нативный результат:** `STC_INLINE bool`.

**Форма вызова [`cregex_is_match`](../seq.lm2#L6490):**

```lm2
seq\stc\cregex_is_match(input_re input_input)
```

<a id="worked-capi_a445887439b85bbc"></a>
**Пример на LMX · `cregex_is_match`**

Сохраним ответ `cregex_is_match` и отметим его в счётчике истинных ответов.

```lm2
int: matches := 0
native_bool: flag := seq\stc\cregex_is_match(re input)
if: flag
    matches += 1
```

После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

**Реализация в заголовке:** [cregex.h:123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=ru#line-123) · [Адаптер LMX: seq.lm2:6483](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6483)

Источник: [cregex.h:123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=ru#line-123) · [Адаптер LMX: seq.lm2:6483](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6483)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)


<a id="method-capi_3b5387cc6267165d"></a>
## `cregex_make`

построить и вернуть регулярное выражение из шаблона. в случае сбоя верните CREG_OK или отрицательный error code.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pattern` | `const: @char` | Текст регулярного выражения для компиляции и поиска либо замены. † |
| `cflags` | `int` | Флаги компиляции шаблона, например игнорирование регистра либо совпадение точки с переводом строки. † |

**Тип результата LMX:** `cregex`.

```c
STC_INLINE cregex cregex_make ( const char * pattern , int cflags )
```

**Нативный результат:** `STC_INLINE cregex`.

**Форма вызова [`cregex_make`](../seq.lm2#L6148):**

```lm2
seq\stc\cregex_make(input_pattern input_cflags)
```

**Реализация в заголовке:** [cregex.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=ru#line-99) · [Адаптер LMX: seq.lm2:6140](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6140)

Источник: [cregex.h:98](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=ru#line-98) · [Адаптер LMX: seq.lm2:6140](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6140) · [cregex.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=ru#line-99) · [Адаптер LMX: seq.lm2:6140](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6140)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)


<a id="method-capi_dd4c6120768043c4"></a>
## `cregex_match`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `re` | `const: @cregex` | Объект регулярного выражения со скомпилированным шаблоном и сведениями о группах захвата. † |
| `input` | `const: @char` | Текст либо ограниченный строковый срез для поиска совпадений регулярного выражения. † |
| `match` | `@[]csview` | Выходной массив строковых срезов для полного совпадения и захваченных групп. † |

**Тип результата LMX:** `int`.

```c
STC_INLINE int cregex_match ( const cregex * re , const char * input , csview match [ ] )
```

**Нативный результат:** `STC_INLINE int`.

**Форма вызова [`cregex_match`](../seq.lm2#L6519):**

```lm2
seq\stc\cregex_match(input_re input_input input_match)
```

**Реализация в заголовке:** [cregex.h:120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=ru#line-120) · [Адаптер LMX: seq.lm2:6510](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6510)

Источник: [cregex.h:120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=ru#line-120) · [Адаптер LMX: seq.lm2:6510](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6510)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)


<a id="method-capi_9a4e35cc19ed9451"></a>
## `cregex_match_aio`

сопоставить + скомпилировать шаблон RE

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pattern` | `const: @char` | Текст регулярного выражения для компиляции и поиска либо замены. † |
| `input` | `const: @char` | Текст либо ограниченный строковый срез для поиска совпадений регулярного выражения. † |
| `match` | `@[]csview` | Выходной массив строковых срезов для полного совпадения и захваченных групп. † |

**Тип результата LMX:** `int`.

```c
int cregex_match_aio ( const char * pattern , const char * input , csview match [ ] )
```

**Нативный результат:** `int`.

**Форма вызова [`cregex_match_aio`](../seq.lm2#L6113):**

```lm2
seq\stc\cregex_match_aio(input_pattern input_input input_match)
```

**Реализация C:** [cregex_prv.c:1298](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fpriv%2Fcregex_prv.c&lang=ru#line-1298)

Источник: [cregex.h:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=ru#line-138) · [Адаптер LMX: seq.lm2:6103](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6103) · [cregex.h:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=ru#line-139) · [Адаптер LMX: seq.lm2:6103](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6103)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)


<a id="method-capi_e29bd49cbf965bf6"></a>
## `cregex_match_next`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `re` | `const: @cregex` | Объект регулярного выражения со скомпилированным шаблоном и сведениями о группах захвата. † |
| `input` | `const: @char` | Текст либо ограниченный строковый срез для поиска совпадений регулярного выражения. † |
| `match` | `@[]csview` | Входные и выходные срезы совпадений, сохраняющие прежнее совпадение и принимающие следующее вместе с группами захвата. † |

**Тип результата LMX:** `int`.

```c
STC_INLINE int cregex_match_next ( const cregex * re , const char * input , csview match [ ] )
```

**Нативный результат:** `STC_INLINE int`.

**Форма вызова [`cregex_match_next`](../seq.lm2#L6527):**

```lm2
seq\stc\cregex_match_next(input_re input_input input_match)
```

**Реализация в заголовке:** [cregex.h:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=ru#line-134) · [Адаптер LMX: seq.lm2:6510](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6510)

Источник: [cregex.h:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=ru#line-134) · [Адаптер LMX: seq.lm2:6510](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6510)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)


<a id="method-capi_c712bd4a776fdb20"></a>
## `cregex_match_next_sv`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `re` | `const: @cregex` | Объект регулярного выражения со скомпилированным шаблоном и сведениями о группах захвата. † |
| `input` | `csview` | Текст либо ограниченный строковый срез для поиска совпадений регулярного выражения. † |
| `match` | `@[]csview` | Входные и выходные срезы совпадений, сохраняющие прежнее совпадение и принимающие следующее вместе с группами захвата. † |

**Тип результата LMX:** `int`.

```c
STC_INLINE int cregex_match_next_sv ( const cregex * re , csview input , csview match [ ] )
```

**Нативный результат:** `STC_INLINE int`.

**Форма вызова [`cregex_match_next_sv`](../seq.lm2#L6581):**

```lm2
seq\stc\cregex_match_next_sv(input_re input_input input_match)
```

**Реализация в заголовке:** [cregex.h:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=ru#line-126) · [Адаптер LMX: seq.lm2:6571](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6571)

Источник: [cregex.h:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=ru#line-126) · [Адаптер LMX: seq.lm2:6571](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6571)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)


<a id="method-capi_30b65a9b776c12cd"></a>
## `cregex_match_pro`

верните CREG_OK, CREG_NOMATCH  или CREG_MATCHERROR.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `re` | `const: @cregex` | Объект регулярного выражения со скомпилированным шаблоном и сведениями о группах захвата. † |
| `input` | `const: @char` | Текст либо ограниченный строковый срез для поиска совпадений регулярного выражения. † |
| `match` | `@[]csview` | Выходной массив строковых срезов для полного совпадения и захваченных групп. † |
| `mflags` | `int` | Флаги поиска совпадений, управляющие применением скомпилированного выражения. † |

**Тип результата LMX:** `int`.

```c
int cregex_match_pro ( const cregex * re , const char * input , csview match [ ] , int mflags )
```

**Нативный результат:** `int`.

**Форма вызова [`cregex_match_pro`](../seq.lm2#L6544):**

```lm2
seq\stc\cregex_match_pro(input_re input_input input_match input_mflags)
```

**Реализация C:** [cregex_prv.c:1288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fpriv%2Fcregex_prv.c&lang=ru#line-1288)

Источник: [cregex.h:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=ru#line-112) · [Адаптер LMX: seq.lm2:6532](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6532) · [cregex.h:113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=ru#line-113) · [Адаптер LMX: seq.lm2:6532](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6532)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)


<a id="method-capi_6f699756a2a890e5"></a>
## `cregex_match_sv`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `re` | `const: @cregex` | Объект регулярного выражения со скомпилированным шаблоном и сведениями о группах захвата. † |
| `input` | `csview` | Текст либо ограниченный строковый срез для поиска совпадений регулярного выражения. † |
| `match` | `@[]csview` | Выходной массив строковых срезов для полного совпадения и захваченных групп. † |

**Тип результата LMX:** `int`.

```c
STC_INLINE int cregex_match_sv ( const cregex * re , csview input , csview match [ ] )
```

**Нативный результат:** `STC_INLINE int`.

**Форма вызова [`cregex_match_sv`](../seq.lm2#L6588):**

```lm2
seq\stc\cregex_match_sv(input_re input_input input_match)
```

**Реализация в заголовке:** [cregex.h:115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=ru#line-115) · [Адаптер LMX: seq.lm2:6571](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6571)

Источник: [cregex.h:115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=ru#line-115) · [Адаптер LMX: seq.lm2:6571](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6571)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)


<a id="method-capi_cfab0a381cc59115"></a>
## `cregex_replace`

замените ввод const char* на замену, используя шаблон регулярного выражения

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `re` | `const: @cregex` | Объект регулярного выражения со скомпилированным шаблоном и сведениями о группах захвата. † |
| `input` | `const: @char` | Текст либо ограниченный строковый срез для поиска совпадений регулярного выражения. † |
| `replace` | `const: @char` | Шаблон замены, вставляемый вместо совпадения, включая поддерживаемые ссылки на группы. † |

**Тип результата LMX:** `cstr`.

```c
STC_INLINE cstr cregex_replace ( const cregex * re , const char * input , const char * replace )
```

**Нативный результат:** `STC_INLINE cstr`.

**Форма вызова [`cregex_replace`](../seq.lm2#L6505):**

```lm2
seq\stc\cregex_replace(input_re input_input input_replace)
```

**Реализация в заголовке:** [cregex.h:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=ru#line-147) · [Адаптер LMX: seq.lm2:6495](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6495)

Источник: [cregex.h:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=ru#line-146) · [Адаптер LMX: seq.lm2:6495](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6495) · [cregex.h:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=ru#line-147) · [Адаптер LMX: seq.lm2:6495](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6495)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)


<a id="method-capi_47e226c366e5bcec"></a>
## `cregex_replace_aio`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pattern` | `const: @char` | Текст регулярного выражения для компиляции и поиска либо замены. † |
| `input` | `const: @char` | Текст либо ограниченный строковый срез для поиска совпадений регулярного выражения. † |
| `replace` | `const: @char` | Шаблон замены, вставляемый вместо совпадения, включая поддерживаемые ссылки на группы. † |

**Тип результата LMX:** `cstr`.

```c
STC_INLINE cstr cregex_replace_aio ( const char * pattern , const char * input , const char * replace )
```

**Нативный результат:** `STC_INLINE cstr`.

**Форма вызова [`cregex_replace_aio`](../seq.lm2#L5776):**

```lm2
seq\stc\cregex_replace_aio(input_pattern input_input input_replace)
```

**Реализация в заголовке:** [cregex.h:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=ru#line-157) · [Адаптер LMX: seq.lm2:5767](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5767)

Источник: [cregex.h:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=ru#line-157) · [Адаптер LMX: seq.lm2:5767](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5767)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)


<a id="method-capi_8713da8435ae9b33"></a>
## `cregex_replace_aio_pro`

заменить + скомпилировать шаблон RE и дополнительные argument

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pattern` | `const: @char` | Текст регулярного выражения для компиляции и поиска либо замены. † |
| `input` | `csview` | Текст либо ограниченный строковый срез для поиска совпадений регулярного выражения. † |
| `replace` | `const: @char` | Шаблон замены, вставляемый вместо совпадения, включая поддерживаемые ссылки на группы. † |
| `count` | `int` | Максимальное число заменяемых совпадений. † |
| `transform` | `cregex_replace_aio_pro_transform_callback` | Необязательный обработчик преобразования захваченной группы в текст замены в переданной результирующей строке. † |
| `crflags` | `int` | Объединённые флаги компиляции шаблона и настроек замены. † |

**Тип результата LMX:** `cstr`.

```c
cstr cregex_replace_aio_pro ( const char * pattern , csview input , const char * replace , int count , bool ( * transform ) ( int group , csview match , cstr * result ) , int crflags )
```

**Нативный результат:** `cstr`.

**Форма вызова [`cregex_replace_aio_pro`](../seq.lm2#L6135):**

```lm2
seq\stc\cregex_replace_aio_pro(input_pattern input_input input_replace input_count input_transform input_crflags)
```

**Реализация C:** [cregex_prv.c:1329](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fpriv%2Fcregex_prv.c&lang=ru#line-1329)

Источник: [cregex.h:153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=ru#line-153) · [Адаптер LMX: seq.lm2:6118](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6118) · [cregex.h:154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=ru#line-154) · [Адаптер LMX: seq.lm2:6118](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6118)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)


<a id="method-capi_9bc40a34a2ded929"></a>
## `cregex_replace_pro`

заменить ввод csview на замену, используя шаблон регулярного выражения

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `re` | `const: @cregex` | Объект регулярного выражения со скомпилированным шаблоном и сведениями о группах захвата. † |
| `input` | `csview` | Текст либо ограниченный строковый срез для поиска совпадений регулярного выражения. † |
| `replace` | `const: @char` | Шаблон замены, вставляемый вместо совпадения, включая поддерживаемые ссылки на группы. † |
| `count` | `int` | Максимальное число заменяемых совпадений. † |
| `transform` | `cregex_replace_pro_transform_callback` | Необязательный обработчик преобразования захваченной группы в текст замены в переданной результирующей строке. † |
| `rflags` | `int` | Флаги замены, управляющие перебором совпадений и построением результата. † |

**Тип результата LMX:** `cstr`.

```c
cstr cregex_replace_pro ( const cregex * re , csview input , const char * replace , int count , bool ( * transform ) ( int group , csview match , cstr * result ) , int rflags )
```

**Нативный результат:** `cstr`.

**Форма вызова [`cregex_replace_pro`](../seq.lm2#L6566):**

```lm2
seq\stc\cregex_replace_pro(input_re input_input input_replace input_count input_transform input_rflags)
```

**Реализация C:** [cregex_prv.c:1307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fpriv%2Fcregex_prv.c&lang=ru#line-1307)

Источник: [cregex.h:142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=ru#line-142) · [Адаптер LMX: seq.lm2:6549](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6549) · [cregex.h:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcregex.h&lang=ru#line-143) · [Адаптер LMX: seq.lm2:6549](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6549)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)


<a id="method-capi_d73ba06d5a316230"></a>
## `csview_advance`

csview — это строковое представление, не заканчивающееся нулем.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `it` | `csview_iter` | Итератор UTF-8, сохраняющий срез текущего символа и конечную позицию. † |
| `u8pos` | `isize` | Знаковое число кодовых точек Unicode, на которое перемещается итератор. † |

**Тип результата LMX:** `csview_iter`.

```c
csview_iter csview_advance ( csview_iter it , isize u8pos )
```

**Нативный результат:** `csview_iter`.

**Форма вызова [`csview_advance`](../seq.lm2#L6407):**

```lm2
seq\stc\csview_advance(input_it input_u8pos)
```

**Реализация в заголовке:** [csview.h:183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-183) · [Адаптер LMX: seq.lm2:6399](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6399)

Источник: [csview.h:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-23) · [Адаптер LMX: seq.lm2:6399](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6399) · [csview.h:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-36) · [Адаптер LMX: seq.lm2:6399](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6399)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: csview.h:36 (stc: csview_advance)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-36) · [Адаптер LMX: seq.lm2:6399](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6399)


<a id="method-capi_3d136fae3eabdd3e"></a>
## `csview_begin`

iterator utf8

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `const: @csview` | Описатель строкового среза с заимствованным указателем символов и длиной в байтах. † |

**Тип результата LMX:** `csview_iter`.

```c
STC_INLINE csview_iter csview_begin ( const csview * self )
```

**Нативный результат:** `STC_INLINE csview_iter`.

**Форма вызова [`csview_begin`](../seq.lm2#L7031):**

```lm2
seq\stc\csview_begin(input_self)
```

**Реализация в заголовке:** [csview.h:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-109) · [Адаптер LMX: seq.lm2:7025](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7025)

Источник: [csview.h:108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-108) · [Адаптер LMX: seq.lm2:7025](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7025) · [csview.h:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-109) · [Адаптер LMX: seq.lm2:7025](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7025)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: csview.h:109 (stc: csview_begin)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-109) · [Адаптер LMX: seq.lm2:7025](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7025)


<a id="method-capi_01bb36a15bdac590"></a>
## `csview_clear`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@csview` | Описатель строкового среза с заимствованным указателем символов и длиной в байтах. † |

```c
STC_INLINE void csview_clear ( csview * self )
```

**Нативный результат:** `STC_INLINE void`.

**Форма вызова [`csview_clear`](../seq.lm2#L7191):**

```lm2
seq\stc\csview_clear(input_self)
```

**Реализация в заголовке:** [csview.h:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-48) · [Адаптер LMX: seq.lm2:7187](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7187)

Источник: [csview.h:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-48) · [Адаптер LMX: seq.lm2:7187](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7187)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: csview.h:48 (stc: csview_clear)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-48) · [Адаптер LMX: seq.lm2:7187](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7187)


<a id="method-capi_4b3d9d7666f1931d"></a>
## `csview_cmp`

---- Вспомогательные function контейнера ----

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `const: @csview` | Один из двух сравниваемых заимствованных строковых срезов. † |
| `y` | `const: @csview` | Один из двух сравниваемых заимствованных строковых срезов. † |

**Тип результата LMX:** `int`.

```c
STC_INLINE int csview_cmp ( const csview * x , const csview * y )
```

**Нативный результат:** `STC_INLINE int`.

**Форма вызова [`csview_cmp`](../seq.lm2#L7057):**

```lm2
seq\stc\csview_cmp(input_x input_y)
```

**Реализация в заголовке:** [csview.h:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-143) · [Адаптер LMX: seq.lm2:7049](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7049)

Источник: [csview.h:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-141) · [Адаптер LMX: seq.lm2:7049](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7049) · [csview.h:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-143) · [Адаптер LMX: seq.lm2:7049](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7049)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: csview.h:143 (stc: csview_cmp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-143) · [Адаптер LMX: seq.lm2:7049](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7049)


<a id="method-capi_d3f2372a5a2fcf13"></a>
## `csview_contains`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sv` | `csview` | Заимствованный текстовый срез с символами и явной длиной в байтах для просмотра либо выделения части. † |
| `str` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |

**Тип результата LMX:** `native_bool`.

```c
STC_INLINE bool csview_contains ( csview sv , const char * str )
```

**Нативный результат:** `STC_INLINE bool`.

**Форма вызова [`csview_contains`](../seq.lm2#L6257):**

```lm2
seq\stc\csview_contains(input_sv input_str)
```

**Реализация в заголовке:** [csview.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-69) · [Адаптер LMX: seq.lm2:6250](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6250)

Источник: [csview.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-69) · [Адаптер LMX: seq.lm2:6250](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6250)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: csview.h:69 (stc: csview_contains)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-69) · [Адаптер LMX: seq.lm2:6250](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6250)


<a id="method-capi_5d64417bf3d54354"></a>
## `csview_end`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `const: @csview` | Описатель строкового среза с заимствованным указателем символов и длиной в байтах. † |

**Тип результата LMX:** `csview_iter`.

```c
STC_INLINE csview_iter csview_end ( const csview * self )
```

**Нативный результат:** `STC_INLINE csview_iter`.

**Форма вызова [`csview_end`](../seq.lm2#L7036):**

```lm2
seq\stc\csview_end(input_self)
```

**Реализация в заголовке:** [csview.h:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-114) · [Адаптер LMX: seq.lm2:7025](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7025)

Источник: [csview.h:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-114) · [Адаптер LMX: seq.lm2:7025](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7025)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: csview.h:114 (stc: csview_end)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-114) · [Адаптер LMX: seq.lm2:7025](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7025)


<a id="method-capi_ff9bba2b0e0578f8"></a>
## `csview_ends_with`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sv` | `csview` | Заимствованный текстовый срез с символами и явной длиной в байтах для просмотра либо выделения части. † |
| `str` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |

**Тип результата LMX:** `native_bool`.

```c
STC_INLINE bool csview_ends_with ( csview sv , const char * str )
```

**Нативный результат:** `STC_INLINE bool`.

**Форма вызова [`csview_ends_with`](../seq.lm2#L6263):**

```lm2
seq\stc\csview_ends_with(input_sv input_str)
```

**Реализация в заголовке:** [csview.h:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-77) · [Адаптер LMX: seq.lm2:6250](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6250)

Источник: [csview.h:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-77) · [Адаптер LMX: seq.lm2:6250](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6250)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: csview.h:77 (stc: csview_ends_with)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-77) · [Адаптер LMX: seq.lm2:6250](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6250)


<a id="method-capi_15ed5985ac226be1"></a>
## `csview_eq`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `const: @csview` | Один из двух сравниваемых заимствованных строковых срезов. † |
| `y` | `const: @csview` | Один из двух сравниваемых заимствованных строковых срезов. † |

**Тип результата LMX:** `native_bool`.

```c
STC_INLINE bool csview_eq ( const csview * x , const csview * y )
```

**Нативный результат:** `STC_INLINE bool`.

**Форма вызова [`csview_eq`](../seq.lm2#L7074):**

```lm2
seq\stc\csview_eq(input_x input_y)
```

**Реализация в заголовке:** [csview.h:149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-149) · [Адаптер LMX: seq.lm2:7067](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7067)

Источник: [csview.h:149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-149) · [Адаптер LMX: seq.lm2:7067](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7067)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: csview.h:149 (stc: csview_eq)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-149) · [Адаптер LMX: seq.lm2:7067](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7067)


<a id="method-capi_04ddced93b6bd8e3"></a>
## `csview_equals`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sv` | `csview` | Заимствованный текстовый срез с символами и явной длиной в байтах для просмотра либо выделения части. † |
| `str` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |

**Тип результата LMX:** `native_bool`.

```c
STC_INLINE bool csview_equals ( csview sv , const char * str )
```

**Нативный результат:** `STC_INLINE bool`.

**Форма вызова [`csview_equals`](../seq.lm2#L6269):**

```lm2
seq\stc\csview_equals(input_sv input_str)
```

**Реализация в заголовке:** [csview.h:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-55) · [Адаптер LMX: seq.lm2:6250](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6250)

Источник: [csview.h:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-55) · [Адаптер LMX: seq.lm2:6250](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6250)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: csview.h:55 (stc: csview_equals)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-55) · [Адаптер LMX: seq.lm2:6250](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6250)


<a id="method-capi_24e075150bf3ea2e"></a>
## `csview_equals_sv`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sv1` | `csview` | Один из двух строковых срезов, проверяемых на равенство. † |
| `sv2` | `csview` | Один из двух строковых срезов, проверяемых на равенство. † |

**Тип результата LMX:** `native_bool`.

```c
STC_INLINE bool csview_equals_sv ( csview sv1 , csview sv2 )
```

**Нативный результат:** `STC_INLINE bool`.

**Форма вызова [`csview_equals_sv`](../seq.lm2#L5964):**

```lm2
seq\stc\csview_equals_sv(input_sv1 input_sv2)
```

**Реализация в заголовке:** [csview.h:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-52) · [Адаптер LMX: seq.lm2:5957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5957)

Источник: [csview.h:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-52) · [Адаптер LMX: seq.lm2:5957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5957)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: csview.h:52 (stc: csview_equals_sv)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-52) · [Адаптер LMX: seq.lm2:5957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5957)


<a id="method-capi_20db4cab7d6d259c"></a>
## `csview_find`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sv` | `csview` | Заимствованный текстовый срез с символами и явной длиной в байтах для просмотра либо выделения части. † |
| `str` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |

**Тип результата LMX:** `isize`.

```c
STC_INLINE isize csview_find ( csview sv , const char * str )
```

**Нативный результат:** `STC_INLINE isize`.

**Форма вызова [`csview_find`](../seq.lm2#L6246):**

```lm2
seq\stc\csview_find(input_sv input_str)
```

**Реализация в заголовке:** [csview.h:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-66) · [Адаптер LMX: seq.lm2:6239](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6239)

Источник: [csview.h:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-66) · [Адаптер LMX: seq.lm2:6239](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6239)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: csview.h:66 (stc: csview_find)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-66) · [Адаптер LMX: seq.lm2:6239](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6239)


<a id="method-capi_1e7e1084a18d279c"></a>
## `csview_find_sv`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sv` | `csview` | Заимствованный текстовый срез с символами и явной длиной в байтах для просмотра либо выделения части. † |
| `search` | `csview` | Ограниченная текстовая последовательность для поиска в исходном срезе. † |

**Тип результата LMX:** `isize`.

```c
STC_INLINE isize csview_find_sv ( csview sv , csview search )
```

**Нативный результат:** `STC_INLINE isize`.

**Форма вызова [`csview_find_sv`](../seq.lm2#L5982):**

```lm2
seq\stc\csview_find_sv(input_sv input_search)
```

**Реализация в заголовке:** [csview.h:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-61) · [Адаптер LMX: seq.lm2:5975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5975)

Источник: [csview.h:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-61) · [Адаптер LMX: seq.lm2:5975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5975)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: csview.h:61 (stc: csview_find_sv)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-61) · [Адаптер LMX: seq.lm2:5975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5975)


<a id="method-capi_5d176f98dd5ad980"></a>
## `csview_from`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |

**Тип результата LMX:** `csview`.

```c
STC_INLINE csview csview_from ( const char * str )
```

**Нативный результат:** `STC_INLINE csview`.

**Форма вызова [`csview_from`](../seq.lm2#L5794):**

```lm2
seq\stc\csview_from(input_str)
```

**Реализация в заголовке:** [csview.h:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-43) · [Адаптер LMX: seq.lm2:5789](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5789)

Источник: [csview.h:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-43) · [Адаптер LMX: seq.lm2:5789](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5789)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: csview.h:43 (stc: csview_from)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-43) · [Адаптер LMX: seq.lm2:5789](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5789)


<a id="method-capi_9ca189933ffa8260"></a>
## `csview_hash`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `const: @csview` | Описатель строкового среза с заимствованным указателем символов и длиной в байтах. † |

**Тип результата LMX:** `size_t`.

```c
STC_INLINE size_t csview_hash ( const csview * self )
```

**Нативный результат:** `STC_INLINE size_t`.

**Форма вызова [`csview_hash`](../seq.lm2#L7045):**

```lm2
seq\stc\csview_hash(input_self)
```

**Реализация в заголовке:** [csview.h:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-58) · [Адаптер LMX: seq.lm2:7040](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7040)

Источник: [csview.h:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-58) · [Адаптер LMX: seq.lm2:7040](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7040)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: csview.h:58 (stc: csview_hash)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-58) · [Адаптер LMX: seq.lm2:7040](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7040)


<a id="method-capi_fa601d4c0760af48"></a>
## `csview_icmp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `const: @csview` | Один из двух сравниваемых заимствованных строковых срезов. † |
| `y` | `const: @csview` | Один из двух сравниваемых заимствованных строковых срезов. † |

**Тип результата LMX:** `int`.

```c
STC_INLINE int csview_icmp ( const csview * x , const csview * y )
```

**Нативный результат:** `STC_INLINE int`.

**Форма вызова [`csview_icmp`](../seq.lm2#L7063):**

```lm2
seq\stc\csview_icmp(input_x input_y)
```

**Реализация в заголовке:** [csview.h:163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-163) · [Адаптер LMX: seq.lm2:7049](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7049)

Источник: [csview.h:163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-163) · [Адаптер LMX: seq.lm2:7049](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7049)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: csview.h:163 (stc: csview_icmp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-163) · [Адаптер LMX: seq.lm2:7049](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7049)


<a id="method-capi_cc02524c840fca3a"></a>
## `csview_iends_with`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sv` | `csview` | Заимствованный текстовый срез с символами и явной длиной в байтах для просмотра либо выделения части. † |
| `str` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |

**Тип результата LMX:** `native_bool`.

```c
STC_INLINE bool csview_iends_with ( csview sv , const char * str )
```

**Нативный результат:** `STC_INLINE bool`.

**Форма вызова [`csview_iends_with`](../seq.lm2#L6275):**

```lm2
seq\stc\csview_iends_with(input_sv input_str)
```

**Реализация в заголовке:** [csview.h:171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-171) · [Адаптер LMX: seq.lm2:6250](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6250)

Источник: [csview.h:171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-171) · [Адаптер LMX: seq.lm2:6250](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6250)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: csview.h:171 (stc: csview_iends_with)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-171) · [Адаптер LMX: seq.lm2:6250](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6250)


<a id="method-capi_d9b68960329e4183"></a>
## `csview_ieq`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `const: @csview` | Один из двух сравниваемых заимствованных строковых срезов. † |
| `y` | `const: @csview` | Один из двух сравниваемых заимствованных строковых срезов. † |

**Тип результата LMX:** `native_bool`.

```c
STC_INLINE bool csview_ieq ( const csview * x , const csview * y )
```

**Нативный результат:** `STC_INLINE bool`.

**Форма вызова [`csview_ieq`](../seq.lm2#L7080):**

```lm2
seq\stc\csview_ieq(input_x input_y)
```

**Реализация в заголовке:** [csview.h:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-160) · [Адаптер LMX: seq.lm2:7067](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7067)

Источник: [csview.h:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-160) · [Адаптер LMX: seq.lm2:7067](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7067)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: csview.h:160 (stc: csview_ieq)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-160) · [Адаптер LMX: seq.lm2:7067](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7067)


<a id="method-capi_0c8577a3577edfec"></a>
## `csview_iequals`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sv` | `csview` | Заимствованный текстовый срез с символами и явной длиной в байтах для просмотра либо выделения части. † |
| `str` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |

**Тип результата LMX:** `native_bool`.

```c
STC_INLINE bool csview_iequals ( csview sv , const char * str )
```

**Нативный результат:** `STC_INLINE bool`.

**Форма вызова [`csview_iequals`](../seq.lm2#L6281):**

```lm2
seq\stc\csview_iequals(input_sv input_str)
```

**Реализация в заголовке:** [csview.h:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-157) · [Адаптер LMX: seq.lm2:6250](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6250)

Источник: [csview.h:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-157) · [Адаптер LMX: seq.lm2:6250](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6250)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: csview.h:157 (stc: csview_iequals)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-157) · [Адаптер LMX: seq.lm2:6250](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6250)


<a id="method-capi_3f771b71a4b7c883"></a>
## `csview_iequals_sv`

---- регистронезависимо ----

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sv1` | `csview` | Один из двух строковых срезов, проверяемых на равенство. † |
| `sv2` | `csview` | Один из двух строковых срезов, проверяемых на равенство. † |

**Тип результата LMX:** `native_bool`.

```c
STC_INLINE bool csview_iequals_sv ( csview sv1 , csview sv2 )
```

**Нативный результат:** `STC_INLINE bool`.

**Форма вызова [`csview_iequals_sv`](../seq.lm2#L5971):**

```lm2
seq\stc\csview_iequals_sv(input_sv1 input_sv2)
```

**Реализация в заголовке:** [csview.h:154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-154) · [Адаптер LMX: seq.lm2:5957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5957)

Источник: [csview.h:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-152) · [Адаптер LMX: seq.lm2:5957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5957) · [csview.h:154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-154) · [Адаптер LMX: seq.lm2:5957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5957)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: csview.h:154 (stc: csview_iequals_sv)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-154) · [Адаптер LMX: seq.lm2:5957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5957)


<a id="method-capi_b4c9b43d9ca46063"></a>
## `csview_is_empty`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sv` | `csview` | Заимствованный текстовый срез с символами и явной длиной в байтах для просмотра либо выделения части. † |

**Тип результата LMX:** `native_bool`.

```c
STC_INLINE bool csview_is_empty ( csview sv )
```

**Нативный результат:** `STC_INLINE bool`.

**Форма вызова [`csview_is_empty`](../seq.lm2#L6005):**

```lm2
seq\stc\csview_is_empty(input_sv)
```

**Реализация в заголовке:** [csview.h:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-50) · [Адаптер LMX: seq.lm2:6000](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6000)

Источник: [csview.h:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-50) · [Адаптер LMX: seq.lm2:6000](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6000)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: csview.h:50 (stc: csview_is_empty)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-50) · [Адаптер LMX: seq.lm2:6000](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6000)


<a id="method-capi_657acf5241be31c7"></a>
## `csview_istarts_with`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sv` | `csview` | Заимствованный текстовый срез с символами и явной длиной в байтах для просмотра либо выделения части. † |
| `str` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |

**Тип результата LMX:** `native_bool`.

```c
STC_INLINE bool csview_istarts_with ( csview sv , const char * str )
```

**Нативный результат:** `STC_INLINE bool`.

**Форма вызова [`csview_istarts_with`](../seq.lm2#L6287):**

```lm2
seq\stc\csview_istarts_with(input_sv input_str)
```

**Реализация в заголовке:** [csview.h:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-166) · [Адаптер LMX: seq.lm2:6250](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6250)

Источник: [csview.h:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-166) · [Адаптер LMX: seq.lm2:6250](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6250)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: csview.h:166 (stc: csview_istarts_with)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-166) · [Адаптер LMX: seq.lm2:6250](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6250)


<a id="method-capi_b872d8deb60c3d3c"></a>
## `csview_next`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `it` | `@csview_iter` | Итератор UTF-8, сохраняющий срез текущего символа и конечную позицию. † |

```c
STC_INLINE void csview_next ( csview_iter * it )
```

**Нативный результат:** `STC_INLINE void`.

**Форма вызова [`csview_next`](../seq.lm2#L7200):**

```lm2
seq\stc\csview_next(input_it)
```

**Реализация в заголовке:** [csview.h:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-117) · [Адаптер LMX: seq.lm2:7196](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7196)

Источник: [csview.h:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-117) · [Адаптер LMX: seq.lm2:7196](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7196)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: csview.h:117 (stc: csview_next)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-117) · [Адаптер LMX: seq.lm2:7196](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7196)


<a id="method-capi_b94c8d68fe07fb64"></a>
## `csview_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sv` | `csview` | Заимствованный текстовый срез с символами и явной длиной в байтах для просмотра либо выделения части. † |

**Тип результата LMX:** `isize`.

```c
STC_INLINE isize csview_size ( csview sv )
```

**Нативный результат:** `STC_INLINE isize`.

**Форма вызова [`csview_size`](../seq.lm2#L5991):**

```lm2
seq\stc\csview_size(input_sv)
```

<a id="worked-capi_b94c8d68fe07fb64"></a>
**Пример на LMX · `csview_size`**

Соберём входные данные для `csview_size` в одном описании метода.

```lm2
ReadCsviewSize:
    seq\stc\csview: sv
    return: seq\stc\isize
    run:
        return: seq\stc\csview_size(sv)
```

При вызове `run` получим значение типа `isize`. Его можно передать следующему методу с таким же типом входа.

**Реализация в заголовке:** [csview.h:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-49) · [Адаптер LMX: seq.lm2:5986](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5986)

Источник: [csview.h:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-49) · [Адаптер LMX: seq.lm2:5986](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5986)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: csview.h:49 (stc: csview_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-49) · [Адаптер LMX: seq.lm2:5986](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5986)


<a id="method-capi_387e1b17e88b626b"></a>
## `csview_slice`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sv` | `csview` | Заимствованный текстовый срез с символами и явной длиной в байтах для просмотра либо выделения части. † |
| `p1` | `isize` | Включённое начальное смещение среза в байтах. † |
| `p2` | `isize` | Исключённое конечное смещение среза в байтах. † |

**Тип результата LMX:** `csview`.

```c
STC_INLINE csview csview_slice ( csview sv , isize p1 , isize p2 )
```

**Нативный результат:** `STC_INLINE csview`.

**Форма вызова [`csview_slice`](../seq.lm2#L6355):**

```lm2
seq\stc\csview_slice(input_sv input_p1 input_p2)
```

**Реализация в заголовке:** [csview.h:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-89) · [Адаптер LMX: seq.lm2:6346](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6346)

Источник: [csview.h:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-89) · [Адаптер LMX: seq.lm2:6346](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6346)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: csview.h:89 (stc: csview_slice)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-89) · [Адаптер LMX: seq.lm2:6346](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6346)


<a id="method-capi_275877dc7eb8208f"></a>
## `csview_starts_with`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sv` | `csview` | Заимствованный текстовый срез с символами и явной длиной в байтах для просмотра либо выделения части. † |
| `str` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |

**Тип результата LMX:** `native_bool`.

```c
STC_INLINE bool csview_starts_with ( csview sv , const char * str )
```

**Нативный результат:** `STC_INLINE bool`.

**Форма вызова [`csview_starts_with`](../seq.lm2#L6293):**

```lm2
seq\stc\csview_starts_with(input_sv input_str)
```

**Реализация в заголовке:** [csview.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-72) · [Адаптер LMX: seq.lm2:6250](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6250)

Источник: [csview.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-72) · [Адаптер LMX: seq.lm2:6250](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6250)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: csview.h:72 (stc: csview_starts_with)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-72) · [Адаптер LMX: seq.lm2:6250](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6250)


<a id="method-capi_752c9c7fd337df97"></a>
## `csview_subview`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sv` | `csview` | Заимствованный текстовый срез с символами и явной длиной в байтах для просмотра либо выделения части. † |
| `pos` | `isize` | Начальное смещение требуемого среза в байтах. † |
| `len` | `isize` | Длина требуемого текстового среза в байтах. † |

**Тип результата LMX:** `csview`.

```c
STC_INLINE csview csview_subview ( csview sv , isize pos , isize len )
```

**Нативный результат:** `STC_INLINE csview`.

**Форма вызова [`csview_subview`](../seq.lm2#L6368):**

```lm2
seq\stc\csview_subview(input_sv input_pos input_len)
```

**Реализация в заголовке:** [csview.h:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-82) · [Адаптер LMX: seq.lm2:6359](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6359)

Источник: [csview.h:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-82) · [Адаптер LMX: seq.lm2:6359](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6359)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: csview.h:82 (stc: csview_subview)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-82) · [Адаптер LMX: seq.lm2:6359](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6359)


<a id="method-capi_583fb1001eb866f5"></a>
## `csview_subview_pro`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sv` | `csview` | Заимствованный текстовый срез с символами и явной длиной в байтах для просмотра либо выделения части. † |
| `pos` | `isize` | Начальное смещение требуемого среза в байтах. † |
| `n` | `isize` | Длина требуемого текстового среза в байтах. † |

**Тип результата LMX:** `csview`.

```c
csview csview_subview_pro ( csview sv , isize pos , isize n )
```

**Нативный результат:** `csview`.

**Форма вызова [`csview_subview_pro`](../seq.lm2#L6381):**

```lm2
seq\stc\csview_subview_pro(input_sv input_pos input_n)
```

**Реализация в заголовке:** [csview.h:193](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-193) · [Адаптер LMX: seq.lm2:6372](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6372)

Источник: [csview.h:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-37) · [Адаптер LMX: seq.lm2:6372](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6372)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: csview.h:37 (stc: csview_subview_pro)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-37) · [Адаптер LMX: seq.lm2:6372](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6372)


<a id="method-capi_aa7872e77a77c67f"></a>
## `csview_tail`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sv` | `csview` | Заимствованный текстовый срез с символами и явной длиной в байтах для просмотра либо выделения части. † |
| `len` | `isize` | Длина требуемого текстового среза в байтах. † |

**Тип результата LMX:** `csview`.

```c
STC_INLINE csview csview_tail ( csview sv , isize len )
```

**Нативный результат:** `STC_INLINE csview`.

**Форма вызова [`csview_tail`](../seq.lm2#L6319):**

```lm2
seq\stc\csview_tail(input_sv input_len)
```

**Реализация в заголовке:** [csview.h:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-105) · [Адаптер LMX: seq.lm2:6312](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6312)

Источник: [csview.h:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-105) · [Адаптер LMX: seq.lm2:6312](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6312)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: csview.h:105 (stc: csview_tail)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-105) · [Адаптер LMX: seq.lm2:6312](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6312)


<a id="method-capi_5fce2c51790b68de"></a>
## `csview_token`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sv` | `csview` | Заимствованный текстовый срез с символами и явной длиной в байтах для просмотра либо выделения части. † |
| `sep` | `const: @char` | Текстовый разделитель последовательных токенов. † |
| `pos` | `@isize` | Входное и выходное смещение в байтах, задающее начало поиска следующего токена. † |

**Тип результата LMX:** `csview`.

```c
csview csview_token ( csview sv , const char * sep , isize * pos )
```

**Нативный результат:** `csview`.

**Форма вызова [`csview_token`](../seq.lm2#L6307):**

```lm2
seq\stc\csview_token(input_sv input_sep input_pos)
```

**Реализация в заголовке:** [csview.h:204](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-204) · [Адаптер LMX: seq.lm2:6298](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6298)

Источник: [csview.h:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-38) · [Адаптер LMX: seq.lm2:6298](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6298)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: csview.h:38 (stc: csview_token)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-38) · [Адаптер LMX: seq.lm2:6298](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6298)


<a id="method-capi_aec28bc82f1ddabd"></a>
## `csview_trim`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sv` | `csview` | Заимствованный текстовый срез с символами и явной длиной в байтах для просмотра либо выделения части. † |

**Тип результата LMX:** `csview`.

```c
STC_INLINE csview csview_trim ( csview sv )
```

**Нативный результат:** `STC_INLINE csview`.

**Форма вызова [`csview_trim`](../seq.lm2#L5943):**

```lm2
seq\stc\csview_trim(input_sv)
```

**Реализация в заголовке:** [csview.h:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-102) · [Адаптер LMX: seq.lm2:5938](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5938)

Источник: [csview.h:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-102) · [Адаптер LMX: seq.lm2:5938](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5938)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: csview.h:102 (stc: csview_trim)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-102) · [Адаптер LMX: seq.lm2:5938](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5938)

<a id="scenario-more_data_stc_string_view"></a>
**Выделить значение из представления строки**

Представление csview хранит адрес и длину текста без копирования. Уберём пробелы по краям и выделим значение после знака равенства.

```lm3
include: "../bindings/seq.lm2"
include: "../bindings/standard.lm2"

StcStringView:
    return: int
    run:
        []char: input := "  color=blue  \0"
        seq\stc\csview: text := seq\csview_trim(seq\csview_from(@input[0]))
        seq\stc\isize: split := seq\csview_find(text, "=")
        Standard\assert(split = 5)
        seq\stc\csview: value := seq\csview_subview(text, split + 1, text\size - split - 1)
        Standard\assert(value\size = 4 && seq\csview_equals(value, "blue"))
        Standard\assert(Standard\strcmp(@input[0], "  color=blue  ") = 0)
        Standard\puts("color: blue")
        return: 0
```

Исходная строка остаётся прежней, а представление значения равно blue и занимает четыре байта. Все представления действительны, пока жив исходный текст.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_stc_string_view.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_stc_string_view.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_213874c493ba56e7"></a>
## `csview_trim_end`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sv` | `csview` | Заимствованный текстовый срез с символами и явной длиной в байтах для просмотра либо выделения части. † |

**Тип результата LMX:** `csview`.

```c
STC_INLINE csview csview_trim_end ( csview sv )
```

**Нативный результат:** `STC_INLINE csview`.

**Форма вызова [`csview_trim_end`](../seq.lm2#L5948):**

```lm2
seq\stc\csview_trim_end(input_sv)
```

**Реализация в заголовке:** [csview.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-99) · [Адаптер LMX: seq.lm2:5938](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5938)

Источник: [csview.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-99) · [Адаптер LMX: seq.lm2:5938](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5938)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: csview.h:99 (stc: csview_trim_end)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-99) · [Адаптер LMX: seq.lm2:5938](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5938)


<a id="method-capi_c326b2858b44109e"></a>
## `csview_trim_start`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sv` | `csview` | Заимствованный текстовый срез с символами и явной длиной в байтах для просмотра либо выделения части. † |

**Тип результата LMX:** `csview`.

```c
STC_INLINE csview csview_trim_start ( csview sv )
```

**Нативный результат:** `STC_INLINE csview`.

**Форма вызова [`csview_trim_start`](../seq.lm2#L5953):**

```lm2
seq\stc\csview_trim_start(input_sv)
```

**Реализация в заголовке:** [csview.h:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-96) · [Адаптер LMX: seq.lm2:5938](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5938)

Источник: [csview.h:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-96) · [Адаптер LMX: seq.lm2:5938](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5938)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: csview.h:96 (stc: csview_trim_start)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-96) · [Адаптер LMX: seq.lm2:5938](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5938)


<a id="method-capi_0e643c6b67ea4204"></a>
## `csview_u8_at`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sv` | `csview` | Заимствованный текстовый срез с символами и явной длиной в байтах для просмотра либо выделения части. † |
| `u8pos` | `isize` | Начальная позиция, отсчитываемая в кодовых точках Unicode. † |

**Тип результата LMX:** `csview_iter`.

```c
csview_iter csview_u8_at ( csview sv , isize u8pos )
```

**Нативный результат:** `csview_iter`.

**Форма вызова [`csview_u8_at`](../seq.lm2#L6341):**

```lm2
seq\stc\csview_u8_at(input_sv input_u8pos)
```

**Реализация в заголовке:** [csview.h:231](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-231) · [Адаптер LMX: seq.lm2:6334](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6334)

Источник: [csview.h:41](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-41) · [Адаптер LMX: seq.lm2:6334](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6334)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: csview.h:41 (stc: csview_u8_at)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-41) · [Адаптер LMX: seq.lm2:6334](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6334)


<a id="method-capi_745660c36cb4cebd"></a>
## `csview_u8_from`

utf8

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |
| `u8pos` | `isize` | Начальная позиция, отсчитываемая в кодовых точках Unicode. † |
| `u8len` | `isize` | Число кодовых точек Unicode, включаемых в получаемый срез. † |

**Тип результата LMX:** `csview`.

```c
STC_INLINE csview csview_u8_from ( const char * str , isize u8pos , isize u8len )
```

**Нативный результат:** `STC_INLINE csview`.

**Форма вызова [`csview_u8_from`](../seq.lm2#L6191):**

```lm2
seq\stc\csview_u8_from(input_str input_u8pos input_u8len)
```

**Реализация в заголовке:** [csview.h:124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-124) · [Адаптер LMX: seq.lm2:6181](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6181)

Источник: [csview.h:123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-123) · [Адаптер LMX: seq.lm2:6181](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6181) · [csview.h:124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-124) · [Адаптер LMX: seq.lm2:6181](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6181)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: csview.h:124 (stc: csview_u8_from)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-124) · [Адаптер LMX: seq.lm2:6181](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6181)


<a id="method-capi_4a7b1db97cc467fa"></a>
## `csview_u8_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sv` | `csview` | Заимствованный текстовый срез с символами и явной длиной в байтах для просмотра либо выделения части. † |

**Тип результата LMX:** `isize`.

```c
STC_INLINE isize csview_u8_size ( csview sv )
```

**Нативный результат:** `STC_INLINE isize`.

**Форма вызова [`csview_u8_size`](../seq.lm2#L5996):**

```lm2
seq\stc\csview_u8_size(input_sv)
```

**Реализация в заголовке:** [csview.h:127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-127) · [Адаптер LMX: seq.lm2:5986](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5986)

Источник: [csview.h:127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-127) · [Адаптер LMX: seq.lm2:5986](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5986)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: csview.h:127 (stc: csview_u8_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-127) · [Адаптер LMX: seq.lm2:5986](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5986)


<a id="method-capi_653e4eea2dc7f258"></a>
## `csview_u8_subview`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sv` | `csview` | Заимствованный текстовый срез с символами и явной длиной в байтах для просмотра либо выделения части. † |
| `u8pos` | `isize` | Начальная позиция, отсчитываемая в кодовых точках Unicode. † |
| `u8len` | `isize` | Число кодовых точек Unicode, включаемых в получаемый срез. † |

**Тип результата LMX:** `csview`.

```c
csview csview_u8_subview ( csview sv , isize u8pos , isize u8len )
```

**Нативный результат:** `csview`.

**Форма вызова [`csview_u8_subview`](../seq.lm2#L6394):**

```lm2
seq\stc\csview_u8_subview(input_sv input_u8pos input_u8len)
```

**Реализация в заголовке:** [csview.h:213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-213) · [Адаптер LMX: seq.lm2:6385](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6385)

Источник: [csview.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-39) · [Адаптер LMX: seq.lm2:6385](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6385)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: csview.h:39 (stc: csview_u8_subview)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-39) · [Адаптер LMX: seq.lm2:6385](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6385)


<a id="method-capi_0b3dbbcd329b9350"></a>
## `csview_u8_tail`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sv` | `csview` | Заимствованный текстовый срез с символами и явной длиной в байтах для просмотра либо выделения части. † |
| `u8len` | `isize` | Число кодовых точек Unicode, включаемых в получаемый срез. † |

**Тип результата LMX:** `csview`.

```c
csview csview_u8_tail ( csview sv , isize u8len )
```

**Нативный результат:** `csview`.

**Форма вызова [`csview_u8_tail`](../seq.lm2#L6330):**

```lm2
seq\stc\csview_u8_tail(input_sv input_u8len)
```

**Реализация в заголовке:** [csview.h:223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-223) · [Адаптер LMX: seq.lm2:6323](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6323)

Источник: [csview.h:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-40) · [Адаптер LMX: seq.lm2:6323](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6323)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: csview.h:40 (stc: csview_u8_tail)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-40) · [Адаптер LMX: seq.lm2:6323](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6323)


<a id="method-capi_1cafc644f0651393"></a>
## `csview_u8_valid`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sv` | `csview` | Заимствованный текстовый срез с символами и явной длиной в байтах для просмотра либо выделения части. † |

**Тип результата LMX:** `native_bool`.

```c
STC_INLINE bool csview_u8_valid ( csview sv )
```

**Нативный результат:** `STC_INLINE bool`.

**Форма вызова [`csview_u8_valid`](../seq.lm2#L6010):**

```lm2
seq\stc\csview_u8_valid(input_sv)
```

**Реализация в заголовке:** [csview.h:130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-130) · [Адаптер LMX: seq.lm2:6000](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6000)

Источник: [csview.h:130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-130) · [Адаптер LMX: seq.lm2:6000](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6000)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: csview.h:130 (stc: csview_u8_valid)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-130) · [Адаптер LMX: seq.lm2:6000](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6000)


<a id="method-capi_3e2d0ff770cd8847"></a>
## `csview_with_n`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |
| `n` | `isize` | Длина требуемого текстового среза в байтах. † |

**Тип результата LMX:** `csview`.

```c
STC_INLINE csview csview_with_n ( const char * str , isize n )
```

**Нативный результат:** `STC_INLINE csview`.

**Форма вызова [`csview_with_n`](../seq.lm2#L6160):**

```lm2
seq\stc\csview_with_n(input_str input_n)
```

**Реализация в заголовке:** [csview.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-45) · [Адаптер LMX: seq.lm2:6153](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6153)

Источник: [csview.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-45) · [Адаптер LMX: seq.lm2:6153](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6153)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: csview.h:45 (stc: csview_with_n)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcsview.h&lang=ru#line-45) · [Адаптер LMX: seq.lm2:6153](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6153)


<a id="method-capi_aa707f0518b2dce5"></a>
## `zsview_advance`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `it` | `zsview_iter` | Итератор UTF-8, сохраняющий срез текущего символа и конечную позицию. † |
| `u8pos` | `isize` | Знаковое число кодовых точек Unicode, на которое перемещается итератор. † |

**Тип результата LMX:** `zsview_iter`.

```c
STC_INLINE zsview_iter zsview_advance ( zsview_iter it , isize u8pos )
```

**Нативный результат:** `STC_INLINE zsview_iter`.

**Форма вызова [`zsview_advance`](../seq.lm2#L6905):**

```lm2
seq\stc\zsview_advance(input_it input_u8pos)
```

**Реализация в заголовке:** [zsview.h:132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-132) · [Адаптер LMX: seq.lm2:6898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6898)

Источник: [zsview.h:132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-132) · [Адаптер LMX: seq.lm2:6898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6898)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: zsview.h:132 (stc: zsview_advance)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-132) · [Адаптер LMX: seq.lm2:6898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6898)


<a id="method-capi_4bc26f6ed19700b1"></a>
## `zsview_begin`

iterator utf8

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `const: @zsview` | Описатель строкового среза с заимствованным указателем символов и длиной в байтах. † |

**Тип результата LMX:** `zsview_iter`.

```c
STC_INLINE zsview_iter zsview_begin ( const zsview * self )
```

**Нативный результат:** `STC_INLINE zsview_iter`.

**Форма вызова [`zsview_begin`](../seq.lm2#L7101):**

```lm2
seq\stc\zsview_begin(input_self)
```

**Реализация в заголовке:** [zsview.h:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-118) · [Адаптер LMX: seq.lm2:7095](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7095)

Источник: [zsview.h:116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-116) · [Адаптер LMX: seq.lm2:7095](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7095) · [zsview.h:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-118) · [Адаптер LMX: seq.lm2:7095](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7095)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: zsview.h:118 (stc: zsview_begin)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-118) · [Адаптер LMX: seq.lm2:7095](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7095)


<a id="method-capi_ae80b219be7f75b2"></a>
## `zsview_clear`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `@zsview` | Описатель строкового среза с заимствованным указателем символов и длиной в байтах. † |

```c
STC_INLINE void zsview_clear ( zsview * self )
```

**Нативный результат:** `STC_INLINE void`.

**Форма вызова [`zsview_clear`](../seq.lm2#L7229):**

```lm2
seq\stc\zsview_clear(input_self)
```

**Реализация в заголовке:** [zsview.h:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-40) · [Адаптер LMX: seq.lm2:7225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7225)

Источник: [zsview.h:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-40) · [Адаптер LMX: seq.lm2:7225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7225)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: zsview.h:40 (stc: zsview_clear)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-40) · [Адаптер LMX: seq.lm2:7225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7225)


<a id="method-capi_313a8960ccc33efe"></a>
## `zsview_cmp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `const: @zsview` | Один из двух сравниваемых заимствованных строковых срезов. † |
| `y` | `const: @zsview` | Один из двух сравниваемых заимствованных строковых срезов. † |

**Тип результата LMX:** `int`.

```c
STC_INLINE int zsview_cmp ( const zsview * x , const zsview * y )
```

**Нативный результат:** `STC_INLINE int`.

**Форма вызова [`zsview_cmp`](../seq.lm2#L7117):**

```lm2
seq\stc\zsview_cmp(input_x input_y)
```

**Реализация в заголовке:** [zsview.h:144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-144) · [Адаптер LMX: seq.lm2:7110](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7110)

Источник: [zsview.h:144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-144) · [Адаптер LMX: seq.lm2:7110](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7110)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: zsview.h:144 (stc: zsview_cmp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-144) · [Адаптер LMX: seq.lm2:7110](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7110)


<a id="method-capi_ddef91d1870be468"></a>
## `zsview_contains`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zs` | `zsview` | Заимствованный текстовый срез с символами и явной длиной в байтах для просмотра либо выделения части. † |
| `str` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |

**Тип результата LMX:** `native_bool`.

```c
STC_INLINE bool zsview_contains ( zsview zs , const char * str )
```

**Нативный результат:** `STC_INLINE bool`.

**Форма вызова [`zsview_contains`](../seq.lm2#L6772):**

```lm2
seq\stc\zsview_contains(input_zs input_str)
```

**Реализация в заголовке:** [zsview.h:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-56) · [Адаптер LMX: seq.lm2:6765](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6765)

Источник: [zsview.h:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-56) · [Адаптер LMX: seq.lm2:6765](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6765)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: zsview.h:56 (stc: zsview_contains)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-56) · [Адаптер LMX: seq.lm2:6765](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6765)


<a id="method-capi_189a69e58ea3202f"></a>
## `zsview_end`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `const: @zsview` | Описатель строкового среза с заимствованным указателем символов и длиной в байтах. † |

**Тип результата LMX:** `zsview_iter`.

```c
STC_INLINE zsview_iter zsview_end ( const zsview * self )
```

**Нативный результат:** `STC_INLINE zsview_iter`.

**Форма вызова [`zsview_end`](../seq.lm2#L7106):**

```lm2
seq\stc\zsview_end(input_self)
```

**Реализация в заголовке:** [zsview.h:122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-122) · [Адаптер LMX: seq.lm2:7095](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7095)

Источник: [zsview.h:122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-122) · [Адаптер LMX: seq.lm2:7095](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7095)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: zsview.h:122 (stc: zsview_end)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-122) · [Адаптер LMX: seq.lm2:7095](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7095)


<a id="method-capi_a31a14c088f2437a"></a>
## `zsview_ends_with`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zs` | `zsview` | Заимствованный текстовый срез с символами и явной длиной в байтах для просмотра либо выделения части. † |
| `str` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |

**Тип результата LMX:** `native_bool`.

```c
STC_INLINE bool zsview_ends_with ( zsview zs , const char * str )
```

**Нативный результат:** `STC_INLINE bool`.

**Форма вызова [`zsview_ends_with`](../seq.lm2#L6778):**

```lm2
seq\stc\zsview_ends_with(input_zs input_str)
```

**Реализация в заголовке:** [zsview.h:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-64) · [Адаптер LMX: seq.lm2:6765](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6765)

Источник: [zsview.h:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-64) · [Адаптер LMX: seq.lm2:6765](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6765)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: zsview.h:64 (stc: zsview_ends_with)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-64) · [Адаптер LMX: seq.lm2:6765](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6765)


<a id="method-capi_de69d05c1d0a0a8b"></a>
## `zsview_eq`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `const: @zsview` | Один из двух сравниваемых заимствованных строковых срезов. † |
| `y` | `const: @zsview` | Один из двух сравниваемых заимствованных строковых срезов. † |

**Тип результата LMX:** `native_bool`.

```c
STC_INLINE bool zsview_eq ( const zsview * x , const zsview * y )
```

**Нативный результат:** `STC_INLINE bool`.

**Форма вызова [`zsview_eq`](../seq.lm2#L7134):**

```lm2
seq\stc\zsview_eq(input_x input_y)
```

**Реализация в заголовке:** [zsview.h:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-147) · [Адаптер LMX: seq.lm2:7127](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7127)

Источник: [zsview.h:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-147) · [Адаптер LMX: seq.lm2:7127](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7127)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: zsview.h:147 (stc: zsview_eq)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-147) · [Адаптер LMX: seq.lm2:7127](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7127)


<a id="method-capi_1e8b8d2dc389e58d"></a>
## `zsview_equals`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zs` | `zsview` | Заимствованный текстовый срез с символами и явной длиной в байтах для просмотра либо выделения части. † |
| `str` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |

**Тип результата LMX:** `native_bool`.

```c
STC_INLINE bool zsview_equals ( zsview zs , const char * str )
```

**Нативный результат:** `STC_INLINE bool`.

**Форма вызова [`zsview_equals`](../seq.lm2#L6784):**

```lm2
seq\stc\zsview_equals(input_zs input_str)
```

**Реализация в заголовке:** [zsview.h:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-46) · [Адаптер LMX: seq.lm2:6765](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6765)

Источник: [zsview.h:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-46) · [Адаптер LMX: seq.lm2:6765](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6765)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: zsview.h:46 (stc: zsview_equals)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-46) · [Адаптер LMX: seq.lm2:6765](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6765)


<a id="method-capi_4c22d142ffd86b50"></a>
## `zsview_find`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zs` | `zsview` | Заимствованный текстовый срез с символами и явной длиной в байтах для просмотра либо выделения части. † |
| `search` | `const: @char` | Подстрока с завершающим нулём для поиска в исходном срезе. † |

**Тип результата LMX:** `isize`.

```c
STC_INLINE isize zsview_find ( zsview zs , const char * search )
```

**Нативный результат:** `STC_INLINE isize`.

**Форма вызова [`zsview_find`](../seq.lm2#L6761):**

```lm2
seq\stc\zsview_find(input_zs input_search)
```

**Реализация в заголовке:** [zsview.h:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-51) · [Адаптер LMX: seq.lm2:6754](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6754)

Источник: [zsview.h:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-51) · [Адаптер LMX: seq.lm2:6754](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6754)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: zsview.h:51 (stc: zsview_find)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-51) · [Адаптер LMX: seq.lm2:6754](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6754)


<a id="method-capi_3cc4a3f619bb1c22"></a>
## `zsview_from`

zsview — это строковое представление с нулевым завершением.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |

**Тип результата LMX:** `zsview`.

```c
STC_INLINE zsview zsview_from ( const char * str )
```

**Нативный результат:** `STC_INLINE zsview`.

**Форма вызова [`zsview_from`](../seq.lm2#L5813):**

```lm2
seq\stc\zsview_from(input_str)
```

**Реализация в заголовке:** [zsview.h:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-38) · [Адаптер LMX: seq.lm2:5807](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5807)

Источник: [zsview.h:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-24) · [Адаптер LMX: seq.lm2:5807](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5807) · [zsview.h:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-38) · [Адаптер LMX: seq.lm2:5807](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5807)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: zsview.h:38 (stc: zsview_from)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-38) · [Адаптер LMX: seq.lm2:5807](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5807)


<a id="method-capi_0997938dae921cc8"></a>
## `zsview_from_pos`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zs` | `zsview` | Заимствованный текстовый срез с символами и явной длиной в байтах для просмотра либо выделения части. † |
| `pos` | `isize` | Начальное смещение требуемого среза в байтах. † |

**Тип результата LMX:** `zsview`.

```c
STC_INLINE zsview zsview_from_pos ( zsview zs , isize pos )
```

**Нативный результат:** `STC_INLINE zsview`.

**Форма вызова [`zsview_from_pos`](../seq.lm2#L6832):**

```lm2
seq\stc\zsview_from_pos(input_zs input_pos)
```

**Реализация в заголовке:** [zsview.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-69) · [Адаптер LMX: seq.lm2:6825](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6825)

Источник: [zsview.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-69) · [Адаптер LMX: seq.lm2:6825](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6825)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: zsview.h:69 (stc: zsview_from_pos)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-69) · [Адаптер LMX: seq.lm2:6825](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6825)


<a id="method-capi_1eadc6a5e8253623"></a>
## `zsview_hash`

---- Вспомогательные function контейнера ----

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `const: @zsview` | Описатель строкового среза с заимствованным указателем символов и длиной в байтах. † |

**Тип результата LMX:** `size_t`.

```c
STC_INLINE size_t zsview_hash ( const zsview * self )
```

**Нативный результат:** `STC_INLINE size_t`.

**Форма вызова [`zsview_hash`](../seq.lm2#L7091):**

```lm2
seq\stc\zsview_hash(input_self)
```

**Реализация в заголовке:** [zsview.h:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-141) · [Адаптер LMX: seq.lm2:7085](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7085)

Источник: [zsview.h:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-139) · [Адаптер LMX: seq.lm2:7085](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7085) · [zsview.h:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-141) · [Адаптер LMX: seq.lm2:7085](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7085)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: zsview.h:141 (stc: zsview_hash)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-141) · [Адаптер LMX: seq.lm2:7085](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7085)


<a id="method-capi_7dd94195be578dd7"></a>
## `zsview_icmp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `const: @zsview` | Один из двух сравниваемых заимствованных строковых срезов. † |
| `y` | `const: @zsview` | Один из двух сравниваемых заимствованных строковых срезов. † |

**Тип результата LMX:** `int`.

```c
STC_INLINE int zsview_icmp ( const zsview * x , const zsview * y )
```

**Нативный результат:** `STC_INLINE int`.

**Форма вызова [`zsview_icmp`](../seq.lm2#L7123):**

```lm2
seq\stc\zsview_icmp(input_x input_y)
```

**Реализация в заголовке:** [zsview.h:150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-150) · [Адаптер LMX: seq.lm2:7110](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7110)

Источник: [zsview.h:150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-150) · [Адаптер LMX: seq.lm2:7110](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7110)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: zsview.h:150 (stc: zsview_icmp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-150) · [Адаптер LMX: seq.lm2:7110](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7110)


<a id="method-capi_a18c1cc8219d39cc"></a>
## `zsview_iends_with`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zs` | `zsview` | Заимствованный текстовый срез с символами и явной длиной в байтах для просмотра либо выделения части. † |
| `str` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |

**Тип результата LMX:** `native_bool`.

```c
STC_INLINE bool zsview_iends_with ( zsview zs , const char * str )
```

**Нативный результат:** `STC_INLINE bool`.

**Форма вызова [`zsview_iends_with`](../seq.lm2#L6790):**

```lm2
seq\stc\zsview_iends_with(input_zs input_str)
```

**Реализация в заголовке:** [zsview.h:164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-164) · [Адаптер LMX: seq.lm2:6765](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6765)

Источник: [zsview.h:164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-164) · [Адаптер LMX: seq.lm2:6765](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6765)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: zsview.h:164 (stc: zsview_iends_with)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-164) · [Адаптер LMX: seq.lm2:6765](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6765)


<a id="method-capi_42b2fbbd775bb905"></a>
## `zsview_ieq`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `const: @zsview` | Один из двух сравниваемых заимствованных строковых срезов. † |
| `y` | `const: @zsview` | Один из двух сравниваемых заимствованных строковых срезов. † |

**Тип результата LMX:** `native_bool`.

```c
STC_INLINE bool zsview_ieq ( const zsview * x , const zsview * y )
```

**Нативный результат:** `STC_INLINE bool`.

**Форма вызова [`zsview_ieq`](../seq.lm2#L7140):**

```lm2
seq\stc\zsview_ieq(input_x input_y)
```

**Реализация в заголовке:** [zsview.h:153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-153) · [Адаптер LMX: seq.lm2:7127](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7127)

Источник: [zsview.h:153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-153) · [Адаптер LMX: seq.lm2:7127](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7127)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: zsview.h:153 (stc: zsview_ieq)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-153) · [Адаптер LMX: seq.lm2:7127](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7127)


<a id="method-capi_a1cafb48086e35fb"></a>
## `zsview_iequals`

---- регистронезависимо ----

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zs` | `zsview` | Заимствованный текстовый срез с символами и явной длиной в байтах для просмотра либо выделения части. † |
| `str` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |

**Тип результата LMX:** `native_bool`.

```c
STC_INLINE bool zsview_iequals ( zsview zs , const char * str )
```

**Нативный результат:** `STC_INLINE bool`.

**Форма вызова [`zsview_iequals`](../seq.lm2#L6797):**

```lm2
seq\stc\zsview_iequals(input_zs input_str)
```

**Реализация в заголовке:** [zsview.h:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-158) · [Адаптер LMX: seq.lm2:6765](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6765)

Источник: [zsview.h:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-156) · [Адаптер LMX: seq.lm2:6765](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6765) · [zsview.h:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-158) · [Адаптер LMX: seq.lm2:6765](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6765)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: zsview.h:158 (stc: zsview_iequals)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-158) · [Адаптер LMX: seq.lm2:6765](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6765)


<a id="method-capi_185bf56015495ce5"></a>
## `zsview_is_empty`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zs` | `zsview` | Заимствованный текстовый срез с символами и явной длиной в байтах для просмотра либо выделения части. † |

**Тип результата LMX:** `native_bool`.

```c
STC_INLINE bool zsview_is_empty ( zsview zs )
```

**Нативный результат:** `STC_INLINE bool`.

**Форма вызова [`zsview_is_empty`](../seq.lm2#L7358):**

```lm2
seq\stc\zsview_is_empty(input_zs)
```

**Реализация в заголовке:** [zsview.h:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-44) · [Адаптер LMX: seq.lm2:7353](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7353)

Источник: [zsview.h:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-44) · [Адаптер LMX: seq.lm2:7353](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7353)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: zsview.h:44 (stc: zsview_is_empty)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-44) · [Адаптер LMX: seq.lm2:7353](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7353)


<a id="method-capi_5e0d76d4cd08a870"></a>
## `zsview_istarts_with`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zs` | `zsview` | Заимствованный текстовый срез с символами и явной длиной в байтах для просмотра либо выделения части. † |
| `str` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |

**Тип результата LMX:** `native_bool`.

```c
STC_INLINE bool zsview_istarts_with ( zsview zs , const char * str )
```

**Нативный результат:** `STC_INLINE bool`.

**Форма вызова [`zsview_istarts_with`](../seq.lm2#L6803):**

```lm2
seq\stc\zsview_istarts_with(input_zs input_str)
```

**Реализация в заголовке:** [zsview.h:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-161) · [Адаптер LMX: seq.lm2:6765](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6765)

Источник: [zsview.h:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-161) · [Адаптер LMX: seq.lm2:6765](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6765)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: zsview.h:161 (stc: zsview_istarts_with)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-161) · [Адаптер LMX: seq.lm2:6765](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6765)


<a id="method-capi_655c188e57b823e5"></a>
## `zsview_next`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `it` | `@zsview_iter` | Итератор UTF-8, сохраняющий срез текущего символа и конечную позицию. † |

```c
STC_INLINE void zsview_next ( zsview_iter * it )
```

**Нативный результат:** `STC_INLINE void`.

**Форма вызова [`zsview_next`](../seq.lm2#L7238):**

```lm2
seq\stc\zsview_next(input_it)
```

**Реализация в заголовке:** [zsview.h:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-126) · [Адаптер LMX: seq.lm2:7234](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7234)

Источник: [zsview.h:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-126) · [Адаптер LMX: seq.lm2:7234](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7234)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: zsview.h:126 (stc: zsview_next)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-126) · [Адаптер LMX: seq.lm2:7234](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7234)


<a id="method-capi_8db705bcad6c6b45"></a>
## `zsview_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zs` | `zsview` | Заимствованный текстовый срез с символами и явной длиной в байтах для просмотра либо выделения части. † |

**Тип результата LMX:** `isize`.

```c
STC_INLINE isize zsview_size ( zsview zs )
```

**Нативный результат:** `STC_INLINE isize`.

**Форма вызова [`zsview_size`](../seq.lm2#L7344):**

```lm2
seq\stc\zsview_size(input_zs)
```

**Реализация в заголовке:** [zsview.h:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-43) · [Адаптер LMX: seq.lm2:7339](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7339)

Источник: [zsview.h:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-43) · [Адаптер LMX: seq.lm2:7339](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7339)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: zsview.h:43 (stc: zsview_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-43) · [Адаптер LMX: seq.lm2:7339](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7339)


<a id="method-capi_abef0db42d236df5"></a>
## `zsview_starts_with`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zs` | `zsview` | Заимствованный текстовый срез с символами и явной длиной в байтах для просмотра либо выделения части. † |
| `str` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |

**Тип результата LMX:** `native_bool`.

```c
STC_INLINE bool zsview_starts_with ( zsview zs , const char * str )
```

**Нативный результат:** `STC_INLINE bool`.

**Форма вызова [`zsview_starts_with`](../seq.lm2#L6809):**

```lm2
seq\stc\zsview_starts_with(input_zs input_str)
```

**Реализация в заголовке:** [zsview.h:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-59) · [Адаптер LMX: seq.lm2:6765](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6765)

Источник: [zsview.h:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-59) · [Адаптер LMX: seq.lm2:6765](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6765)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: zsview.h:59 (stc: zsview_starts_with)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-59) · [Адаптер LMX: seq.lm2:6765](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6765)


<a id="method-capi_a5fa3b3065e55844"></a>
## `zsview_subview`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zs` | `zsview` | Заимствованный текстовый срез с символами и явной длиной в байтах для просмотра либо выделения части. † |
| `pos` | `isize` | Начальное смещение требуемого среза в байтах. † |
| `len` | `isize` | Длина требуемого текстового среза в байтах. † |

**Тип результата LMX:** `csview`.

```c
STC_INLINE csview zsview_subview ( zsview zs , isize pos , isize len )
```

**Нативный результат:** `STC_INLINE csview`.

**Форма вызова [`zsview_subview`](../seq.lm2#L6880):**

```lm2
seq\stc\zsview_subview(input_zs input_pos input_len)
```

**Реализация в заголовке:** [zsview.h:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-74) · [Адаптер LMX: seq.lm2:6871](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6871)

Источник: [zsview.h:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-74) · [Адаптер LMX: seq.lm2:6871](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6871)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: zsview.h:74 (stc: zsview_subview)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-74) · [Адаптер LMX: seq.lm2:6871](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6871)


<a id="method-capi_f49e0e27f4ddd469"></a>
## `zsview_sv`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zs` | `zsview` | Заимствованный текстовый срез с символами и явной длиной в байтах для просмотра либо выделения части. † |

**Тип результата LMX:** `csview`.

```c
STC_INLINE csview zsview_sv ( zsview zs )
```

**Нативный результат:** `STC_INLINE csview`.

**Форма вызова [`zsview_sv`](../seq.lm2#L7335):**

```lm2
seq\stc\zsview_sv(input_zs)
```

**Реализация в заголовке:** [zsview.h:41](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-41) · [Адаптер LMX: seq.lm2:7330](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7330)

Источник: [zsview.h:41](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-41) · [Адаптер LMX: seq.lm2:7330](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7330)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: zsview.h:41 (stc: zsview_sv)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-41) · [Адаптер LMX: seq.lm2:7330](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7330)


<a id="method-capi_0b8daca597e9fd9e"></a>
## `zsview_tail`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zs` | `zsview` | Заимствованный текстовый срез с символами и явной длиной в байтах для просмотра либо выделения части. † |
| `len` | `isize` | Длина требуемого текстового среза в байтах. † |

**Тип результата LMX:** `zsview`.

```c
STC_INLINE zsview zsview_tail ( zsview zs , isize len )
```

**Нативный результат:** `STC_INLINE zsview`.

**Форма вызова [`zsview_tail`](../seq.lm2#L6821):**

```lm2
seq\stc\zsview_tail(input_zs input_len)
```

**Реализация в заголовке:** [zsview.h:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-80) · [Адаптер LMX: seq.lm2:6814](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6814)

Источник: [zsview.h:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-80) · [Адаптер LMX: seq.lm2:6814](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6814)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: zsview.h:80 (stc: zsview_tail)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-80) · [Адаптер LMX: seq.lm2:6814](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6814)


<a id="method-capi_d8b997bdefb1b10c"></a>
## `zsview_u8_at`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zs` | `zsview` | Заимствованный текстовый срез с символами и явной длиной в байтах для просмотра либо выделения части. † |
| `u8pos` | `isize` | Начальная позиция, отсчитываемая в кодовых точках Unicode. † |

**Тип результата LMX:** `zsview_iter`.

```c
STC_INLINE zsview_iter zsview_u8_at ( zsview zs , isize u8pos )
```

**Нативный результат:** `STC_INLINE zsview_iter`.

**Форма вызова [`zsview_u8_at`](../seq.lm2#L6866):**

```lm2
seq\stc\zsview_u8_at(input_zs input_u8pos)
```

**Реализация в заголовке:** [zsview.h:103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-103) · [Адаптер LMX: seq.lm2:6859](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6859)

Источник: [zsview.h:103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-103) · [Адаптер LMX: seq.lm2:6859](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6859)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: zsview.h:103 (stc: zsview_u8_at)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-103) · [Адаптер LMX: seq.lm2:6859](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6859)


<a id="method-capi_9a099be311f3148f"></a>
## `zsview_u8_from_pos`

utf8

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zs` | `zsview` | Заимствованный текстовый срез с символами и явной длиной в байтах для просмотра либо выделения части. † |
| `u8pos` | `isize` | Начальная позиция, отсчитываемая в кодовых точках Unicode. † |

**Тип результата LMX:** `zsview`.

```c
STC_INLINE zsview zsview_u8_from_pos ( zsview zs , isize u8pos )
```

**Нативный результат:** `STC_INLINE zsview`.

**Форма вызова [`zsview_u8_from_pos`](../seq.lm2#L6855):**

```lm2
seq\stc\zsview_u8_from_pos(input_zs input_u8pos)
```

**Реализация в заголовке:** [zsview.h:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-89) · [Адаптер LMX: seq.lm2:6847](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6847)

Источник: [zsview.h:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-87) · [Адаптер LMX: seq.lm2:6847](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6847) · [zsview.h:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-89) · [Адаптер LMX: seq.lm2:6847](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6847)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: zsview.h:89 (stc: zsview_u8_from_pos)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-89) · [Адаптер LMX: seq.lm2:6847](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6847)


<a id="method-capi_bc5903e309f36dba"></a>
## `zsview_u8_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zs` | `zsview` | Заимствованный текстовый срез с символами и явной длиной в байтах для просмотра либо выделения части. † |

**Тип результата LMX:** `isize`.

```c
STC_INLINE isize zsview_u8_size ( zsview zs )
```

**Нативный результат:** `STC_INLINE isize`.

**Форма вызова [`zsview_u8_size`](../seq.lm2#L7349):**

```lm2
seq\stc\zsview_u8_size(input_zs)
```

**Реализация в заголовке:** [zsview.h:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-110) · [Адаптер LMX: seq.lm2:7339](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7339)

Источник: [zsview.h:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-110) · [Адаптер LMX: seq.lm2:7339](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7339)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: zsview.h:110 (stc: zsview_u8_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-110) · [Адаптер LMX: seq.lm2:7339](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7339)


<a id="method-capi_c0b7cdca53591efd"></a>
## `zsview_u8_subview`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zs` | `zsview` | Заимствованный текстовый срез с символами и явной длиной в байтах для просмотра либо выделения части. † |
| `u8pos` | `isize` | Начальная позиция, отсчитываемая в кодовых точках Unicode. † |
| `u8len` | `isize` | Число кодовых точек Unicode, включаемых в получаемый срез. † |

**Тип результата LMX:** `csview`.

```c
STC_INLINE csview zsview_u8_subview ( zsview zs , isize u8pos , isize u8len )
```

**Нативный результат:** `STC_INLINE csview`.

**Форма вызова [`zsview_u8_subview`](../seq.lm2#L6893):**

```lm2
seq\stc\zsview_u8_subview(input_zs input_u8pos input_u8len)
```

**Реализация в заголовке:** [zsview.h:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-100) · [Адаптер LMX: seq.lm2:6884](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6884)

Источник: [zsview.h:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-100) · [Адаптер LMX: seq.lm2:6884](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6884)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: zsview.h:100 (stc: zsview_u8_subview)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-100) · [Адаптер LMX: seq.lm2:6884](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6884)


<a id="method-capi_8d2553e3a876bd47"></a>
## `zsview_u8_tail`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zs` | `zsview` | Заимствованный текстовый срез с символами и явной длиной в байтах для просмотра либо выделения части. † |
| `u8len` | `isize` | Число кодовых точек Unicode, включаемых в получаемый срез. † |

**Тип результата LMX:** `zsview`.

```c
STC_INLINE zsview zsview_u8_tail ( zsview zs , isize u8len )
```

**Нативный результат:** `STC_INLINE zsview`.

**Форма вызова [`zsview_u8_tail`](../seq.lm2#L6843):**

```lm2
seq\stc\zsview_u8_tail(input_zs input_u8len)
```

**Реализация в заголовке:** [zsview.h:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-92) · [Адаптер LMX: seq.lm2:6836](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6836)

Источник: [zsview.h:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-92) · [Адаптер LMX: seq.lm2:6836](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6836)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: zsview.h:92 (stc: zsview_u8_tail)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-92) · [Адаптер LMX: seq.lm2:6836](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6836)


<a id="method-capi_73054bf93fa29d78"></a>
## `zsview_u8_valid`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zs` | `zsview` | Заимствованный текстовый срез с символами и явной длиной в байтах для просмотра либо выделения части. † |

**Тип результата LMX:** `native_bool`.

```c
STC_INLINE bool zsview_u8_valid ( zsview zs )
```

**Нативный результат:** `STC_INLINE bool`.

**Форма вызова [`zsview_u8_valid`](../seq.lm2#L7363):**

```lm2
seq\stc\zsview_u8_valid(input_zs)
```

**Реализация в заголовке:** [zsview.h:113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-113) · [Адаптер LMX: seq.lm2:7353](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7353)

Источник: [zsview.h:113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-113) · [Адаптер LMX: seq.lm2:7353](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7353)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходник C: zsview.h:113 (stc: zsview_u8_valid)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fzsview.h&lang=ru#line-113) · [Адаптер LMX: seq.lm2:7353](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7353)
