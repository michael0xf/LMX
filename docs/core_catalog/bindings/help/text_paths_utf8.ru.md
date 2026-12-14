# text_paths:utf8 — справка по методам

Закреплённая версия исходников: `pre-ai`. Лицензия: Unlicense.

<a id="example"></a>
## Пример на LMX · `utf8codepointsize`

Найдём размер строки UTF-8 из одного знака евро. Его номер в Unicode равен `U+20AC`.

```lm2
EuroSignStorage:
    return: size_t
    run:
        codePoint :text\utf8\utf8_int32_t 0x20AC
        bytes :size_t text\utf8\utf8codepointsize(codePoint)
        return: bytes + 1
```

Знак занимает 3 байта. Если строка должна заканчиваться нулём, для неё нужно 4 байта.

[`utf8codepointsize`](#method-capi_53f1a42c1a9d876a)

## Практические примеры

- [Сравнить и привести регистр Unicode](#scenario-data_utf8_case)
- [Различить число символов и байтов UTF-8](#scenario-data_utf8_lengths)
- [Пройти строку по кодовым точкам](#scenario-data_utf8_walk)

## Примеры вызовов

[`utf8size`](#worked-capi_c88f69cfeff3c4d1)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_e6711380456bad58"></a>
## `utf8casecmp`

Возвращает меньше, чем 0, 0, , больше, чем 0, если src1 < src2, src1 == src2, src1 > src2 соответственно, без учета регистра.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `src1` | `const: @utf8_int8_t` | Символьные данные в кодировке UTF-8. † |
| `src2` | `const: @utf8_int8_t` | Символьные данные в кодировке UTF-8. † |

**Тип результата LMX:** `utf8_nonnull_utf8_pure_int`.

```c
utf8_constexpr14 utf8_nonnull utf8_pure int utf8casecmp ( const utf8_int8_t * src1 , const utf8_int8_t * src2 )
```

**Нативный результат:** `utf8_nonnull utf8_pure int`.

**Форма вызова [`utf8casecmp`](../text.lm2#L11737):**

```lm2
text\utf8\utf8casecmp(input_src1 input_src2)
```

**Реализация в заголовке:** [utf8.h:322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-322) · [Адаптер LMX: text.lm2:11730](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11730)

Источник: [utf8.h:133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-133) · [Адаптер LMX: text.lm2:11730](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11730) · [utf8.h:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-136) · [Адаптер LMX: text.lm2:11730](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11730)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Исходник C: utf8.h:136 (utf8: utf8casecmp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-136) · [Адаптер LMX: text.lm2:11730](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11730)


<a id="method-capi_232a6c001a15f2c5"></a>
## `utf8casestr`

Положение иглы string utf8 в стоге сена string utf8, без учета регистра.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `haystack` | `const: @utf8_int8_t` | Символьные данные в кодировке UTF-8. † |
| `needle` | `const: @utf8_int8_t` | Символьные данные в кодировке UTF-8. † |

**Тип результата LMX:** `@utf8_nonnull_utf8_pure_utf8_int8_t`.

```c
utf8_constexpr14 utf8_nonnull utf8_pure utf8_int8_t * utf8casestr ( const utf8_int8_t * haystack , const utf8_int8_t * needle )
```

**Нативный результат:** `utf8_nonnull utf8_pure utf8_int8_t *`.

**Форма вызова [`utf8casestr`](../text.lm2#L11719):**

```lm2
text\utf8\utf8casestr(input_haystack input_needle)
```

**Реализация в заголовке:** [utf8.h:997](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-997) · [Адаптер LMX: text.lm2:11712](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11712)

Источник: [utf8.h:238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-238) · [Адаптер LMX: text.lm2:11712](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11712) · [utf8.h:241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-241) · [Адаптер LMX: text.lm2:11712](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11712)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Исходник C: utf8.h:241 (utf8: utf8casestr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-241) · [Адаптер LMX: text.lm2:11712](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11712)


<a id="method-capi_2906612735113e7f"></a>
## `utf8cat`

Добавьте string utf8 src к string utf8 dst.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dst` | `utf8_int8_t_ptr_utf8_restrict` | Изменяемая строка UTF-8 с завершающим нулём и местом для добавляемых байтов. † |
| `src` | `const_utf8_int8_t_ptr_utf8_restrict` | Исходная строка UTF-8 с завершающим нулём, байты которой добавляются. † |

**Тип результата LMX:** `@utf8_nonnull_utf8_weak_utf8_int8_t`.

```c
utf8_nonnull utf8_weak utf8_int8_t * utf8cat ( utf8_int8_t * utf8_restrict dst , const utf8_int8_t * utf8_restrict src )
```

**Нативный результат:** `utf8_nonnull utf8_weak utf8_int8_t *`.

**Форма вызова [`utf8cat`](../text.lm2#L11672):**

```lm2
text\utf8\utf8cat(input_dst input_src)
```

**Реализация в заголовке:** [utf8.h:352](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-352) · [Адаптер LMX: text.lm2:11663](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11663)

Источник: [utf8.h:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-138) · [Адаптер LMX: text.lm2:11663](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11663) · [utf8.h:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-140) · [Адаптер LMX: text.lm2:11663](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11663)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Исходник C: utf8.h:140 (utf8: utf8cat)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-140) · [Адаптер LMX: text.lm2:11663](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11663)


<a id="method-capi_4a78281581f3d204"></a>
## `utf8catcodepoint`

Запишите кодовую точку в данную string и верните адрес в следующее место после записанной кодовой точки. Передайте количество byte, оставшихся в buffer, в n. Если для кодовой точки недостаточно места, эта function возвращает значение null.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `@utf8_int8_t` | Символьные данные в кодировке UTF-8. † |
| `chr` | `utf8_int32_t` | Кодовая точка Unicode для кодирования, поиска либо проверки. † |
| `n` | `size_t` | Число оставшихся доступных для записи байтов для кодирования кодовой точки. † |

**Тип результата LMX:** `@utf8_nonnull_utf8_weak_utf8_int8_t`.

```c
utf8_nonnull utf8_weak utf8_int8_t * utf8catcodepoint ( utf8_int8_t * str , utf8_int32_t chr , size_t n )
```

**Нативный результат:** `utf8_nonnull utf8_weak utf8_int8_t *`.

**Форма вызова [`utf8catcodepoint`](../text.lm2#L11658):**

```lm2
text\utf8\utf8catcodepoint(input_str input_chr input_n)
```

**Реализация в заголовке:** [utf8.h:1265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-1265) · [Адаптер LMX: text.lm2:11646](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11646)

Источник: [utf8.h:270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-270) · [Адаптер LMX: text.lm2:11646](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11646) · [utf8.h:275](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-275) · [Адаптер LMX: text.lm2:11646](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11646)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Исходник C: utf8.h:275 (utf8: utf8catcodepoint)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-275) · [Адаптер LMX: text.lm2:11646](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11646)


<a id="method-capi_886733e3c7c58baf"></a>
## `utf8chr`

Найдите первое совпадение кодовой точки utf8 chr в string utf8 src.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `src` | `const: @utf8_int8_t` | Символьные данные в кодировке UTF-8. † |
| `chr` | `utf8_int32_t` | Кодовая точка Unicode для кодирования, поиска либо проверки. † |

**Тип результата LMX:** `@utf8_nonnull_utf8_pure_utf8_int8_t`.

```c
utf8_constexpr14 utf8_nonnull utf8_pure utf8_int8_t * utf8chr ( const utf8_int8_t * src , utf8_int32_t chr )
```

**Нативный результат:** `utf8_nonnull utf8_pure utf8_int8_t *`.

**Форма вызова [`utf8chr`](../text.lm2#L11609):**

```lm2
text\utf8\utf8chr(input_src input_chr)
```

**Реализация в заголовке:** [utf8.h:371](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-371) · [Адаптер LMX: text.lm2:11601](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11601)

Источник: [utf8.h:142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-142) · [Адаптер LMX: text.lm2:11601](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11601) · [utf8.h:144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-144) · [Адаптер LMX: text.lm2:11601](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11601)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Исходник C: utf8.h:144 (utf8: utf8chr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-144) · [Адаптер LMX: text.lm2:11601](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11601)


<a id="method-capi_35d7f1dc07c470be"></a>
## `utf8cmp`

Возвращает меньше, чем 0, 0, , больше, чем 0, если src1 < src2, src1 == src2, src1 > src2 соответственно.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `src1` | `const: @utf8_int8_t` | Символьные данные в кодировке UTF-8. † |
| `src2` | `const: @utf8_int8_t` | Символьные данные в кодировке UTF-8. † |

**Тип результата LMX:** `utf8_nonnull_utf8_pure_int`.

```c
utf8_constexpr14 utf8_nonnull utf8_pure int utf8cmp ( const utf8_int8_t * src1 , const utf8_int8_t * src2 )
```

**Нативный результат:** `utf8_nonnull utf8_pure int`.

**Форма вызова [`utf8cmp`](../text.lm2#L11744):**

```lm2
text\utf8\utf8cmp(input_src1 input_src2)
```

**Реализация в заголовке:** [utf8.h:412](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-412) · [Адаптер LMX: text.lm2:11730](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11730)

Источник: [utf8.h:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-146) · [Адаптер LMX: text.lm2:11730](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11730) · [utf8.h:148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-148) · [Адаптер LMX: text.lm2:11730](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11730)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Исходник C: utf8.h:148 (utf8: utf8cmp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-148) · [Адаптер LMX: text.lm2:11730](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11730)


<a id="method-capi_39a4a737ac469144"></a>
## `utf8codepoint`

Устанавливает out_codepoint в текущий код utf8 в str и возвращает адрес следующего кодового знака utf8 после текущего в str.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `const_utf8_int8_t_ptr_utf8_restrict` | Позиция строки UTF-8 для декодирования текущей кодовой точки перед переходом к следующей либо предыдущей. † |
| `out_codepoint` | `utf8_int32_t_ptr_utf8_restrict` | Принимает декодированную кодовую точку Unicode. † |

**Тип результата LMX:** `@utf8_nonnull_utf8_int8_t`.

```c
utf8_constexpr14 utf8_nonnull utf8_int8_t * utf8codepoint ( const utf8_int8_t * utf8_restrict str , utf8_int32_t * utf8_restrict out_codepoint )
```

**Нативный результат:** `utf8_nonnull utf8_int8_t *`.

**Форма вызова [`utf8codepoint`](../text.lm2#L11485):**

```lm2
text\utf8\utf8codepoint(input_str input_out_codepoint)
```

**Реализация в заголовке:** [utf8.h:1212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-1212) · [Адаптер LMX: text.lm2:11475](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11475)

Источник: [utf8.h:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-257) · [Адаптер LMX: text.lm2:11475](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11475) · [utf8.h:260](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-260) · [Адаптер LMX: text.lm2:11475](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11475)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Исходник C: utf8.h:260 (utf8: utf8codepoint)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-260) · [Адаптер LMX: text.lm2:11475](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11475)

<a id="scenario-data_utf8_walk"></a>
**Пройти строку по кодовым точкам**

Буква A, греческая омега и смайлик занимают разное число байтов в UTF-8. Декодер возвращает адрес следующей кодовой точки, поэтому вручную вычислять длину каждого символа не нужно.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/text.lm2"

Utf8Walk:
    return: int
    run:
        cursorBytes :[]char "AΩ🙂\0"
        cursor :@text\utf8\utf8_int8_t @cursorBytes[0]
        codepoint :text\utf8\utf8_int32_t 0
        Standard\assert(text\utf8valid(cursor) = 0)
        cursor := text\utf8codepoint(cursor, @codepoint)
        Standard\assert(codepoint = 0x41)
        cursor := text\utf8codepoint(cursor, @codepoint)
        Standard\assert(codepoint = 0x3A9)
        cursor := text\utf8codepoint(cursor, @codepoint)
        Standard\assert(codepoint = 0x1F642 && cursor[0] = 0)
        Standard\puts("U+0041 U+03A9 U+1F642")
        return: 0
```

Последовательно получаем U+0041, U+03A9 и U+1F642, после чего указатель достигает завершающего нуля. Строка при обходе не изменяется.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_utf8_walk.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_utf8_walk.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_ccb68f0c180bb2ef"></a>
## `utf8codepointcalcsize`

Вычисляет размер следующего кода utf8 в str.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `const: @utf8_int8_t` | Символьные данные в кодировке UTF-8. † |

**Тип результата LMX:** `utf8_nonnull_size_t`.

```c
utf8_constexpr14 utf8_nonnull size_t utf8codepointcalcsize ( const utf8_int8_t * str )
```

**Нативный результат:** `utf8_nonnull size_t`.

**Форма вызова [`utf8codepointcalcsize`](../text.lm2#L11811):**

```lm2
text\utf8\utf8codepointcalcsize(input_str)
```

**Реализация в заголовке:** [utf8.h:1237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-1237) · [Адаптер LMX: text.lm2:11805](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11805)

Источник: [utf8.h:263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-263) · [Адаптер LMX: text.lm2:11805](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11805) · [utf8.h:265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-265) · [Адаптер LMX: text.lm2:11805](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11805)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Исходник C: utf8.h:265 (utf8: utf8codepointcalcsize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-265) · [Адаптер LMX: text.lm2:11805](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11805)


<a id="method-capi_53f1a42c1a9d876a"></a>
## `utf8codepointsize`

Возвращает размер заданной кодовой точки в byte.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `chr` | `utf8_int32_t` | Кодовая точка Unicode для кодирования, поиска либо проверки. † |

**Тип результата LMX:** `size_t`.

```c
utf8_constexpr14 size_t utf8codepointsize ( utf8_int32_t chr )
```

**Нативный результат:** `size_t`.

**Форма вызова [`utf8codepointsize`](../text.lm2#L11860):**

```lm2
text\utf8\utf8codepointsize(input_chr)
```

**Реализация в заголовке:** [utf8.h:1253](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-1253) · [Адаптер LMX: text.lm2:11854](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11854)

Источник: [utf8.h:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-267) · [Адаптер LMX: text.lm2:11854](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11854) · [utf8.h:268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-268) · [Адаптер LMX: text.lm2:11854](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11854)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Исходник C: utf8.h:268 (utf8: utf8codepointsize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-268) · [Адаптер LMX: text.lm2:11854](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11854)


<a id="method-capi_54e0658770c43c1e"></a>
## `utf8coll`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `src1` | `const: @utf8_int8_t` | Символьные данные в кодировке UTF-8. † |
| `src2` | `const: @utf8_int8_t` | Символьные данные в кодировке UTF-8. † |

**Тип результата LMX:** `utf8_constexpr14_impl_int`.

```c
utf8_constexpr14_impl int utf8coll ( const utf8_int8_t * src1 , const utf8_int8_t * src2 )
```

**Нативный результат:** `utf8_constexpr14_impl int`.

**Форма вызова `utf8coll`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

Источник: [utf8.h:429](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-429) · [Описание LMX: text_paths_utf8.lmx:55](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_paths_utf8.lmx&lang=ru#line-55)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Исходник C: utf8.h:429 (utf8: utf8coll)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-429) · [Описание LMX: text_paths_utf8.lmx:55](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_paths_utf8.lmx&lang=ru#line-55)


<a id="method-capi_fac68830b9d34f04"></a>
## `utf8cpy`

Скопируйте string utf8 src в memory, выделенную в dst.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dst` | `utf8_int8_t_ptr_utf8_restrict` | Целевое хранилище результата операции. † |
| `src` | `const_utf8_int8_t_ptr_utf8_restrict` | Исходные данные операции. † |

**Тип результата LMX:** `@utf8_nonnull_utf8_weak_utf8_int8_t`.

```c
utf8_nonnull utf8_weak utf8_int8_t * utf8cpy ( utf8_int8_t * utf8_restrict dst , const utf8_int8_t * utf8_restrict src )
```

**Нативный результат:** `utf8_nonnull utf8_weak utf8_int8_t *`.

**Форма вызова [`utf8cpy`](../text.lm2#L11679):**

```lm2
text\utf8\utf8cpy(input_dst input_src)
```

**Реализация в заголовке:** [utf8.h:432](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-432) · [Адаптер LMX: text.lm2:11663](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11663)

Источник: [utf8.h:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-151) · [Адаптер LMX: text.lm2:11663](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11663) · [utf8.h:153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-153) · [Адаптер LMX: text.lm2:11663](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11663)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Исходник C: utf8.h:153 (utf8: utf8cpy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-153) · [Адаптер LMX: text.lm2:11663](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11663)


<a id="method-capi_635fb3bca4c57100"></a>
## `utf8cspn`

Количество кодовых точек utf8 в string utf8 src, которая полностью состоит из кодовых точек utf8, а не из отклоненной string utf8.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `src` | `const: @utf8_int8_t` | Символьные данные в кодировке UTF-8. † |
| `reject` | `const: @utf8_int8_t` | Символьные данные в кодировке UTF-8. † |

**Тип результата LMX:** `utf8_nonnull_utf8_pure_size_t`.

```c
utf8_constexpr14 utf8_nonnull utf8_pure size_t utf8cspn ( const utf8_int8_t * src , const utf8_int8_t * reject )
```

**Нативный результат:** `utf8_nonnull utf8_pure size_t`.

**Форма вызова [`utf8cspn`](../text.lm2#L11768):**

```lm2
text\utf8\utf8cspn(input_src input_reject)
```

**Реализация в заголовке:** [utf8.h:448](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-448) · [Адаптер LMX: text.lm2:11760](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11760)

Источник: [utf8.h:155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-155) · [Адаптер LMX: text.lm2:11760](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11760) · [utf8.h:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-158) · [Адаптер LMX: text.lm2:11760](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11760)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Исходник C: utf8.h:158 (utf8: utf8cspn)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-158) · [Адаптер LMX: text.lm2:11760](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11760)


<a id="method-capi_02dc4a6cd8914159"></a>
## `utf8dup`

Дублируйте string utf8 src, получив ее размер, выделив новый buffer, скопировав данные, и вернув его. Или 0, если malloc не удалось.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `src` | `const: @utf8_int8_t` | Символьные данные в кодировке UTF-8. † |

**Тип результата LMX:** `@utf8_weak_utf8_int8_t`.

```c
utf8_weak utf8_int8_t * utf8dup ( const utf8_int8_t * src )
```

**Нативный результат:** `utf8_weak utf8_int8_t *`.

**Форма вызова [`utf8dup`](../text.lm2#L11779):**

```lm2
text\utf8\utf8dup(input_src)
```

**Реализация в заголовке:** [utf8.h:499](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-499) · [Адаптер LMX: text.lm2:11772](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11772)

Источник: [utf8.h:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-160) · [Адаптер LMX: text.lm2:11772](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11772) · [utf8.h:162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-162) · [Адаптер LMX: text.lm2:11772](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11772)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Исходник C: utf8.h:162 (utf8: utf8dup)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-162) · [Адаптер LMX: text.lm2:11772](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11772)


<a id="method-capi_bf9266591a899e9c"></a>
## `utf8dup_ex`

Дублируйте string utf8 src, получив ее размер, вызвав alloc_func_ptr для копирования данных в новый buffer и вернув его. Или 0, если alloc_func_ptr вернул ноль.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `src` | `const: @utf8_int8_t` | Символьные данные в кодировке UTF-8. † |
| `alloc_func_ptr` | `utf8dup_ex_alloc_func_ptr_callback` | Необязательный обработчик выделения памяти для копии строки UTF-8. † |
| `user_data` | `@utf8_int8_t` | Символьные данные в кодировке UTF-8. † |

**Тип результата LMX:** `@utf8_weak_utf8_int8_t`.

```c
utf8_weak utf8_int8_t * utf8dup_ex ( const utf8_int8_t * src , utf8_int8_t * ( * alloc_func_ptr ) ( utf8_int8_t * , size_t ) , utf8_int8_t * user_data )
```

**Нативный результат:** `utf8_weak utf8_int8_t *`.

**Форма вызова [`utf8dup_ex`](../text.lm2#L11626):**

```lm2
text\utf8\utf8dup_ex(input_src input_alloc_func_ptr input_user_data)
```

**Реализация в заголовке:** [utf8.h:503](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-503) · [Адаптер LMX: text.lm2:11614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11614)

Источник: [utf8.h:301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-301) · [Адаптер LMX: text.lm2:11614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11614) · [utf8.h:304](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-304) · [Адаптер LMX: text.lm2:11614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11614)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Исходник C: utf8.h:304 (utf8: utf8dup_ex)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-304) · [Адаптер LMX: text.lm2:11614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11614)


<a id="method-capi_dc43988428ce0c5f"></a>
## `utf8fry`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `const: @utf8_int8_t` | Символьные данные в кодировке UTF-8. † |

**Тип результата LMX:** `@utf8_constexpr14_impl_utf8_int8_t`.

```c
utf8_constexpr14_impl utf8_int8_t * utf8fry ( const utf8_int8_t * str )
```

**Нативный результат:** `utf8_constexpr14_impl utf8_int8_t *`.

**Форма вызова `utf8fry`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

Источник: [utf8.h:540](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-540) · [Описание LMX: text_paths_utf8.lmx:60](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_paths_utf8.lmx&lang=ru#line-60)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Исходник C: utf8.h:540 (utf8: utf8fry)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-540) · [Описание LMX: text_paths_utf8.lmx:60](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_paths_utf8.lmx&lang=ru#line-60)


<a id="method-capi_6cdf68dd97272057"></a>
## `utf8islower`

Возвращает 1, если заданный символ в нижнем регистре, или 0, если это не так.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `chr` | `utf8_int32_t` | Кодовая точка Unicode для кодирования, поиска либо проверки. † |

**Тип результата LMX:** `int`.

```c
utf8_constexpr14 int utf8islower ( utf8_int32_t chr )
```

**Нативный результат:** `int`.

**Форма вызова [`utf8islower`](../text.lm2#L11844):**

```lm2
text\utf8\utf8islower(input_chr)
```

**Реализация в заголовке:** [utf8.h:1309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-1309) · [Адаптер LMX: text.lm2:11838](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11838)

Источник: [utf8.h:277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-277) · [Адаптер LMX: text.lm2:11838](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11838) · [utf8.h:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-278) · [Адаптер LMX: text.lm2:11838](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11838)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Исходник C: utf8.h:278 (utf8: utf8islower)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-278) · [Адаптер LMX: text.lm2:11838](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11838)


<a id="method-capi_b5e22c2dc6c171c2"></a>
## `utf8isupper`

Возвращает 1, если заданный символ в верхнем регистре, или 0, если это не так.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `chr` | `utf8_int32_t` | Кодовая точка Unicode для кодирования, поиска либо проверки. † |

**Тип результата LMX:** `int`.

```c
utf8_constexpr14 int utf8isupper ( utf8_int32_t chr )
```

**Нативный результат:** `int`.

**Форма вызова [`utf8isupper`](../text.lm2#L11850):**

```lm2
text\utf8\utf8isupper(input_chr)
```

**Реализация в заголовке:** [utf8.h:1313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-1313) · [Адаптер LMX: text.lm2:11838](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11838)

Источник: [utf8.h:280](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-280) · [Адаптер LMX: text.lm2:11838](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11838) · [utf8.h:281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-281) · [Адаптер LMX: text.lm2:11838](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11838)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Исходник C: utf8.h:281 (utf8: utf8isupper)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-281) · [Адаптер LMX: text.lm2:11838](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11838)


<a id="method-capi_4fda53d8fdb7c33c"></a>
## `utf8len`

Количество кодовых точек utf8 в string utf8 str, исключая нулевой завершающий byte.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `const: @utf8_int8_t` | Символьные данные в кодировке UTF-8. † |

**Тип результата LMX:** `utf8_nonnull_utf8_pure_size_t`.

```c
utf8_constexpr14 utf8_nonnull utf8_pure size_t utf8len ( const utf8_int8_t * str )
```

**Нативный результат:** `utf8_nonnull utf8_pure size_t`.

**Форма вызова [`utf8len`](../text.lm2#L11821):**

```lm2
text\utf8\utf8len(input_str)
```

**Реализация в заголовке:** [utf8.h:542](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-542) · [Адаптер LMX: text.lm2:11815](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11815)

Источник: [utf8.h:164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-164) · [Адаптер LMX: text.lm2:11815](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11815) · [utf8.h:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-166) · [Адаптер LMX: text.lm2:11815](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11815)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Исходник C: utf8.h:166 (utf8: utf8len)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-166) · [Адаптер LMX: text.lm2:11815](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11815)

<a id="scenario-data_utf8_lengths"></a>
**Различить число символов и байтов UTF-8**

Сначала проверим корректность UTF-8, затем измерим строку двумя способами. Число кодовых точек нужно для обхода Unicode, а число байтов — для размера буфера.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/text.lm2"

Utf8Lengths:
    return: int
    run:
        inputBytes :[]char "Привет, LMX!\0"
        const: input :@text\utf8\utf8_int8_t @inputBytes[0]
        Standard\assert(text\utf8valid(input) = 0)
        size_t:
            characters := text\utf8len(input)
            bytes := text\utf8size_lazy(input)
        Standard\assert(characters = 12 && bytes = 18)
        Standard\assert(characters = 12 && bytes = 18)
        Standard\puts("code points: 12, bytes: 18")
        return: 0
```

Привет, LMX! содержит 12 кодовых точек и занимает 18 байт без завершающего нуля. В этом примере каждая кодовая точка соответствует отдельному видимому символу.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_utf8_lengths.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_utf8_lengths.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_0e0831e3724ca341"></a>
## `utf8lwr`

Преобразуйте данную string во все кодовые точки нижнего регистра.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `utf8_int8_t_ptr_utf8_restrict` | Изменяемая строка UTF-8, поддерживаемые буквы которой переводятся в нижний регистр на месте. † |

**Тип результата LMX:** `utf8_nonnull_utf8_weak_void`.

```c
utf8_nonnull utf8_weak void utf8lwr ( utf8_int8_t * utf8_restrict str )
```

**Нативный результат:** `utf8_nonnull utf8_weak void`.

**Форма вызова [`utf8lwr`](../text.lm2#L11888):**

```lm2
text\utf8\utf8lwr(input_str)
```

**Реализация в заголовке:** [utf8.h:1317](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-1317) · [Адаптер LMX: text.lm2:11881](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11881)

Источник: [utf8.h:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-283) · [Адаптер LMX: text.lm2:11881](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11881) · [utf8.h:284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-284) · [Адаптер LMX: text.lm2:11881](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11881)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Исходник C: utf8.h:284 (utf8: utf8lwr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-284) · [Адаптер LMX: text.lm2:11881](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11881)

<a id="scenario-data_utf8_case"></a>
**Сравнить и привести регистр Unicode**

Сначала сравним две кириллические строки без учёта регистра. Для изменения регистра создадим отдельную копию: исходная строковая константа остаётся только для чтения.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/text.lm2"

Utf8Case:
    return: int
    run:
        []char:
            upperWord := "ПРИВЕТ\0"
            lowerWord := "привет\0"
        lower :@text\utf8\utf8_int8_t text\utf8dup(@upperWord[0])
        Standard\assert(lower != 0)
        Standard\assert(text\utf8casecmp(@upperWord[0], @lowerWord[0]) = 0)
        text\utf8lwr(lower)
        Standard\assert(text\utf8cmp(lower, @lowerWord[0]) = 0)
        Standard\puts(lower)
        Standard\free(lower)
        return: 0
```

ПРИВЕТ и привет равны при таком сравнении. Копия после приведения к нижнему регистру содержит привет; после вывода освобождаем её.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_utf8_case.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_utf8_case.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_e81d3fcc84c908a8"></a>
## `utf8lwrcodepoint`

Если возможно, используйте строчные буквы кода.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cp` | `utf8_int32_t` | Кодовая точка Unicode для сопоставления поддерживаемой форме нижнего либо верхнего регистра. † |

**Тип результата LMX:** `utf8_int32_t`.

```c
utf8_constexpr14 utf8_int32_t utf8lwrcodepoint ( utf8_int32_t cp )
```

**Нативный результат:** `utf8_int32_t`.

**Форма вызова [`utf8lwrcodepoint`](../text.lm2#L11870):**

```lm2
text\utf8\utf8lwrcodepoint(input_cp)
```

**Реализация в заголовке:** [utf8.h:1351](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-1351) · [Адаптер LMX: text.lm2:11864](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11864)

Источник: [utf8.h:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-289) · [Адаптер LMX: text.lm2:11864](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11864) · [utf8.h:290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-290) · [Адаптер LMX: text.lm2:11864](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11864)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Исходник C: utf8.h:290 (utf8: utf8lwrcodepoint)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-290) · [Адаптер LMX: text.lm2:11864](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11864)


<a id="method-capi_972e0758a5a5fff8"></a>
## `utf8makevalid`

Учитывая string с нулевым завершением, делает string допустимой, заменяя недопустимые кодовые точки заменой 1-byte. В случае успеха возвращает 0.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `@utf8_int8_t` | Символьные данные в кодировке UTF-8. † |
| `replacement` | `const: utf8_int32_t` | Однобайтовая кодовая точка замены для недопустимых входных последовательностей UTF-8. † |

**Тип результата LMX:** `utf8_nonnull_utf8_weak_int`.

```c
utf8_nonnull utf8_weak int utf8makevalid ( utf8_int8_t * str , const utf8_int32_t replacement )
```

**Нативный результат:** `utf8_nonnull utf8_weak int`.

**Форма вызова [`utf8makevalid`](../text.lm2#L11641):**

```lm2
text\utf8\utf8makevalid(input_str input_replacement)
```

**Реализация в заголовке:** [utf8.h:1146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-1146) · [Адаптер LMX: text.lm2:11631](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11631)

Источник: [utf8.h:252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-252) · [Адаптер LMX: text.lm2:11631](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11631) · [utf8.h:254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-254) · [Адаптер LMX: text.lm2:11631](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11631)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Исходник C: utf8.h:254 (utf8: utf8makevalid)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-254) · [Адаптер LMX: text.lm2:11631](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11631)


<a id="method-capi_d41ec3b26ed672ad"></a>
## `utf8ncasecmp`

Возвращает меньше, чем 0, 0, , больше, чем 0, если src1 < src2, src1 == src2, src1 > src2 соответственно, без учета регистра. Проверка не более n byte каждой string utf8.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `src1` | `const: @utf8_int8_t` | Символьные данные в кодировке UTF-8. † |
| `src2` | `const: @utf8_int8_t` | Символьные данные в кодировке UTF-8. † |
| `n` | `size_t` | Максимальное число просматриваемых либо копируемых исходных байтов; это не число кодовых точек. † |

**Тип результата LMX:** `utf8_nonnull_utf8_pure_int`.

```c
utf8_constexpr14 utf8_nonnull utf8_pure int utf8ncasecmp ( const utf8_int8_t * src1 , const utf8_int8_t * src2 , size_t n )
```

**Нативный результат:** `utf8_nonnull utf8_pure int`.

**Форма вызова [`utf8ncasecmp`](../text.lm2#L11522):**

```lm2
text\utf8\utf8ncasecmp(input_src1 input_src2 input_n)
```

**Реализация в заголовке:** [utf8.h:576](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-576) · [Адаптер LMX: text.lm2:11512](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11512)

Источник: [utf8.h:172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-172) · [Адаптер LMX: text.lm2:11512](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11512) · [utf8.h:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-176) · [Адаптер LMX: text.lm2:11512](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11512)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Исходник C: utf8.h:176 (utf8: utf8ncasecmp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-176) · [Адаптер LMX: text.lm2:11512](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11512)


<a id="method-capi_9ffd9125ac9cdca7"></a>
## `utf8ncat`

Добавьте string utf8 src к string utf8 dst, записав не более n+1 byte. Может создать недопустимую string utf8, если n находится на середине кодовой точки utf8.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dst` | `utf8_int8_t_ptr_utf8_restrict` | Изменяемая строка UTF-8 с завершающим нулём и местом для добавляемых байтов. † |
| `src` | `const_utf8_int8_t_ptr_utf8_restrict` | Исходная строка UTF-8 с завершающим нулём, байты которой добавляются. † |
| `n` | `size_t` | Максимальное число добавляемых исходных байтов без добавляемого завершающего нуля. † |

**Тип результата LMX:** `@utf8_nonnull_utf8_weak_utf8_int8_t`.

```c
utf8_nonnull utf8_weak utf8_int8_t * utf8ncat ( utf8_int8_t * utf8_restrict dst , const utf8_int8_t * utf8_restrict src , size_t n )
```

**Нативный результат:** `utf8_nonnull utf8_weak utf8_int8_t *`.

**Форма вызова [`utf8ncat`](../text.lm2#L11696):**

```lm2
text\utf8\utf8ncat(input_dst input_src input_n)
```

**Реализация в заголовке:** [utf8.h:650](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-650) · [Адаптер LMX: text.lm2:11684](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11684)

Источник: [utf8.h:178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-178) · [Адаптер LMX: text.lm2:11684](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11684) · [utf8.h:182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-182) · [Адаптер LMX: text.lm2:11684](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11684)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Исходник C: utf8.h:182 (utf8: utf8ncat)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-182) · [Адаптер LMX: text.lm2:11684](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11684)


<a id="method-capi_cde14fea8273125d"></a>
## `utf8ncmp`

Возвращает меньше, чем 0, 0, , больше, чем 0, если src1 < src2, src1 == src2, src1 > src2 соответственно. Проверка не более n byte каждой string utf8.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `src1` | `const: @utf8_int8_t` | Символьные данные в кодировке UTF-8. † |
| `src2` | `const: @utf8_int8_t` | Символьные данные в кодировке UTF-8. † |
| `n` | `size_t` | Максимальное число просматриваемых либо копируемых исходных байтов; это не число кодовых точек. † |

**Тип результата LMX:** `utf8_nonnull_utf8_pure_int`.

```c
utf8_constexpr14 utf8_nonnull utf8_pure int utf8ncmp ( const utf8_int8_t * src1 , const utf8_int8_t * src2 , size_t n )
```

**Нативный результат:** `utf8_nonnull utf8_pure int`.

**Форма вызова [`utf8ncmp`](../text.lm2#L11531):**

```lm2
text\utf8\utf8ncmp(input_src1 input_src2 input_n)
```

**Реализация в заголовке:** [utf8.h:671](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-671) · [Адаптер LMX: text.lm2:11512](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11512)

Источник: [utf8.h:185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-185) · [Адаптер LMX: text.lm2:11512](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11512) · [utf8.h:189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-189) · [Адаптер LMX: text.lm2:11512](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11512)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Исходник C: utf8.h:189 (utf8: utf8ncmp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-189) · [Адаптер LMX: text.lm2:11512](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11512)


<a id="method-capi_aec90389b03506c1"></a>
## `utf8ncpy`

Скопируйте string utf8 src в memory, выделенную в dst. Копирует не более n byte. Если n попадает в кодовую точку utf8 или если в dst недостаточно места для нулевого терминатора, последняя string будет обрезана, чтобы сохранить валидность utf8.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dst` | `utf8_int8_t_ptr_utf8_restrict` | Целевое хранилище результата операции. † |
| `src` | `const_utf8_int8_t_ptr_utf8_restrict` | Исходные данные операции. † |
| `n` | `size_t` | Предел копирования в байтах; копирование сокращается для сохранения целой последовательности UTF-8 и завершающего нуля. † |

**Тип результата LMX:** `@utf8_nonnull_utf8_weak_utf8_int8_t`.

```c
utf8_nonnull utf8_weak utf8_int8_t * utf8ncpy ( utf8_int8_t * utf8_restrict dst , const utf8_int8_t * utf8_restrict src , size_t n )
```

**Нативный результат:** `utf8_nonnull utf8_weak utf8_int8_t *`.

**Форма вызова [`utf8ncpy`](../text.lm2#L11707):**

```lm2
text\utf8\utf8ncpy(input_dst input_src input_n)
```

**Реализация в заголовке:** [utf8.h:688](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-688) · [Адаптер LMX: text.lm2:11684](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11684)

Источник: [utf8.h:191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-191) · [Адаптер LMX: text.lm2:11684](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11684) · [utf8.h:198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-198) · [Адаптер LMX: text.lm2:11684](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11684)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Исходник C: utf8.h:198 (utf8: utf8ncpy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-198) · [Адаптер LMX: text.lm2:11684](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11684)


<a id="method-capi_6b3da43c17b9d43c"></a>
## `utf8ndup`

Аналогично utf8dup, за исключением того, что копируется не более n byte src. Если src длиннее n, копируются только n byte и добавляется нулевой byte.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `src` | `const: @utf8_int8_t` | Символьные данные в кодировке UTF-8. † |
| `n` | `size_t` | Максимальное число просматриваемых либо копируемых исходных байтов; это не число кодовых точек. † |

**Тип результата LMX:** `@utf8_weak_utf8_int8_t`.

```c
utf8_weak utf8_int8_t * utf8ndup ( const utf8_int8_t * src , size_t n )
```

**Нативный результат:** `utf8_weak utf8_int8_t *`.

**Форма вызова [`utf8ndup`](../text.lm2#L11545):**

```lm2
text\utf8\utf8ndup(input_src input_n)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Возвращает новую string в случае успеха, в противном случае — 0.

</details>

**Реализация в заголовке:** [utf8.h:725](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-725) · [Адаптер LMX: text.lm2:11536](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11536)

Источник: [utf8.h:201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-201) · [Адаптер LMX: text.lm2:11536](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11536) · [utf8.h:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-205) · [Адаптер LMX: text.lm2:11536](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11536)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Исходник C: utf8.h:205 (utf8: utf8ndup)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-205) · [Адаптер LMX: text.lm2:11536](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11536)


<a id="method-capi_f049d65b26e393db"></a>
## `utf8ndup_ex`

Аналогично utf8dup, за исключением того, что копируется не более n byte src. Если src длиннее n, копируются только n byte и добавляется нулевой byte.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `src` | `const: @utf8_int8_t` | Символьные данные в кодировке UTF-8. † |
| `n` | `size_t` | Максимальное число просматриваемых либо копируемых исходных байтов; это не число кодовых точек. † |
| `alloc_func_ptr` | `utf8ndup_ex_alloc_func_ptr_callback` | Необязательный обработчик выделения памяти для копии строки UTF-8. † |
| `user_data` | `@utf8_int8_t` | Символьные данные в кодировке UTF-8. † |

**Тип результата LMX:** `@utf8_weak_utf8_int8_t`.

```c
utf8_weak utf8_int8_t * utf8ndup_ex ( const utf8_int8_t * src , size_t n , utf8_int8_t * ( * alloc_func_ptr ) ( utf8_int8_t * , size_t ) , utf8_int8_t * user_data )
```

**Нативный результат:** `utf8_weak utf8_int8_t *`.

**Форма вызова [`utf8ndup_ex`](../text.lm2#L11596):**

```lm2
text\utf8\utf8ndup_ex(input_src input_n input_alloc_func_ptr input_user_data)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Возвращает новую string в случае успеха, в противном случае — 0.

</details>

**Реализация в заголовке:** [utf8.h:729](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-729) · [Адаптер LMX: text.lm2:11582](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11582)

Источник: [utf8.h:309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-309) · [Адаптер LMX: text.lm2:11582](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11582) · [utf8.h:313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-313) · [Адаптер LMX: text.lm2:11582](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11582)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Исходник C: utf8.h:313 (utf8: utf8ndup_ex)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-313) · [Адаптер LMX: text.lm2:11582](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11582)


<a id="method-capi_c987edc43b55b993"></a>
## `utf8nlen`

Аналогично utf8len, за исключением того, что просматривается не более n byte src.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `const: @utf8_int8_t` | Символьные данные в кодировке UTF-8. † |
| `n` | `size_t` | Максимальное число просматриваемых либо копируемых исходных байтов; это не число кодовых точек. † |

**Тип результата LMX:** `utf8_nonnull_utf8_pure_size_t`.

```c
utf8_constexpr14 utf8_nonnull utf8_pure size_t utf8nlen ( const utf8_int8_t * str , size_t n )
```

**Нативный результат:** `utf8_nonnull utf8_pure size_t`.

**Форма вызова [`utf8nlen`](../text.lm2#L11569):**

```lm2
text\utf8\utf8nlen(input_str input_n)
```

**Реализация в заголовке:** [utf8.h:546](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-546) · [Адаптер LMX: text.lm2:11561](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11561)

Источник: [utf8.h:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-168) · [Адаптер LMX: text.lm2:11561](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11561) · [utf8.h:169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-169) · [Адаптер LMX: text.lm2:11561](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11561)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Исходник C: utf8.h:169 (utf8: utf8nlen)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-169) · [Адаптер LMX: text.lm2:11561](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11561)


<a id="method-capi_b5f9fa92914e7c0e"></a>
## `utf8nsize_lazy`

Аналогично utf8size, за исключением того, что просматривается не более n byte src и исключается нулевой завершающий byte.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `const: @utf8_int8_t` | Символьные данные в кодировке UTF-8. † |
| `n` | `size_t` | Максимальное число просматриваемых либо копируемых исходных байтов; это не число кодовых точек. † |

**Тип результата LMX:** `utf8_nonnull_utf8_pure_size_t`.

```c
utf8_constexpr14 utf8_nonnull utf8_pure size_t utf8nsize_lazy ( const utf8_int8_t * str , size_t n )
```

**Нативный результат:** `utf8_nonnull utf8_pure size_t`.

**Форма вызова [`utf8nsize_lazy`](../text.lm2#L11577):**

```lm2
text\utf8\utf8nsize_lazy(input_str input_n)
```

**Реализация в заголовке:** [utf8.h:900](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-900) · [Адаптер LMX: text.lm2:11561](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11561)

Источник: [utf8.h:224](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-224) · [Адаптер LMX: text.lm2:11561](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11561) · [utf8.h:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-227) · [Адаптер LMX: text.lm2:11561](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11561)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Исходник C: utf8.h:227 (utf8: utf8nsize_lazy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-227) · [Адаптер LMX: text.lm2:11561](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11561)


<a id="method-capi_1b75e8745ea98eec"></a>
## `utf8nvalid`

Аналогично utf8valid, за исключением того, что просматривается не более n byte src.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `const: @utf8_int8_t` | Символьные данные в кодировке UTF-8. † |
| `n` | `size_t` | Максимальное число просматриваемых либо копируемых исходных байтов; это не число кодовых точек. † |

**Тип результата LMX:** `@utf8_nonnull_utf8_pure_utf8_int8_t`.

```c
utf8_constexpr14 utf8_nonnull utf8_pure utf8_int8_t * utf8nvalid ( const utf8_int8_t * str , size_t n )
```

**Нативный результат:** `utf8_nonnull utf8_pure utf8_int8_t *`.

**Форма вызова [`utf8nvalid`](../text.lm2#L11557):**

```lm2
text\utf8\utf8nvalid(input_str input_n)
```

**Реализация в заголовке:** [utf8.h:1047](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-1047) · [Адаптер LMX: text.lm2:11549](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11549)

Источник: [utf8.h:248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-248) · [Адаптер LMX: text.lm2:11549](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11549) · [utf8.h:250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-250) · [Адаптер LMX: text.lm2:11549](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11549)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Исходник C: utf8.h:250 (utf8: utf8nvalid)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-250) · [Адаптер LMX: text.lm2:11549](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11549)


<a id="method-capi_6d5a7259e943a550"></a>
## `utf8pbrk`

Находит в utf8 string str первое вхождение любого byte из utf8 string accept, либо возвращает 0, если совпадений нет.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `const: @utf8_int8_t` | Символьные данные в кодировке UTF-8. † |
| `accept` | `const: @utf8_int8_t` | Символьные данные в кодировке UTF-8. † |

**Тип результата LMX:** `@utf8_nonnull_utf8_pure_utf8_int8_t`.

```c
utf8_constexpr14 utf8_nonnull utf8_pure utf8_int8_t * utf8pbrk ( const utf8_int8_t * str , const utf8_int8_t * accept )
```

**Нативный результат:** `utf8_nonnull utf8_pure utf8_int8_t *`.

**Форма вызова [`utf8pbrk`](../text.lm2#L11791):**

```lm2
text\utf8\utf8pbrk(input_str input_accept)
```

**Реализация в заголовке:** [utf8.h:844](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-844) · [Адаптер LMX: text.lm2:11783](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11783)

Источник: [utf8.h:207](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-207) · [Адаптер LMX: text.lm2:11783](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11783) · [utf8.h:210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-210) · [Адаптер LMX: text.lm2:11783](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11783)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Исходник C: utf8.h:210 (utf8: utf8pbrk)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-210) · [Адаптер LMX: text.lm2:11783](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11783)


<a id="method-capi_8fd7400b89d99c6b"></a>
## `utf8rchr`

Найдите последнее совпадение кодовой точки utf8 chr в string utf8 src.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `src` | `const: @utf8_int8_t` | Символьные данные в кодировке UTF-8. † |
| `chr` | `int` | Кодовая точка Unicode для кодирования, поиска либо проверки. † |

**Тип результата LMX:** `@utf8_nonnull_utf8_pure_utf8_int8_t`.

```c
utf8_constexpr14 utf8_nonnull utf8_pure utf8_int8_t * utf8rchr ( const utf8_int8_t * src , int chr )
```

**Нативный результат:** `utf8_nonnull utf8_pure utf8_int8_t *`.

**Форма вызова [`utf8rchr`](../text.lm2#L11507):**

```lm2
text\utf8\utf8rchr(input_src input_chr)
```

**Реализация в заголовке:** [utf8.h:772](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-772) · [Адаптер LMX: text.lm2:11499](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11499)

Источник: [utf8.h:212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-212) · [Адаптер LMX: text.lm2:11499](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11499) · [utf8.h:214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-214) · [Адаптер LMX: text.lm2:11499](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11499)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Исходник C: utf8.h:214 (utf8: utf8rchr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-214) · [Адаптер LMX: text.lm2:11499](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11499)


<a id="method-capi_7f0cca0d23648775"></a>
## `utf8rcodepoint`

Устанавливает out_codepoint в текущий код utf8 в str и возвращает адрес предыдущего кодового знака utf8 перед текущим в str.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `const_utf8_int8_t_ptr_utf8_restrict` | Позиция строки UTF-8 для декодирования текущей кодовой точки перед переходом к следующей либо предыдущей. † |
| `out_codepoint` | `utf8_int32_t_ptr_utf8_restrict` | Принимает декодированную кодовую точку Unicode. † |

**Тип результата LMX:** `@utf8_nonnull_utf8_int8_t`.

```c
utf8_constexpr14 utf8_nonnull utf8_int8_t * utf8rcodepoint ( const utf8_int8_t * utf8_restrict str , utf8_int32_t * utf8_restrict out_codepoint )
```

**Нативный результат:** `utf8_nonnull utf8_int8_t *`.

**Форма вызова [`utf8rcodepoint`](../text.lm2#L11494):**

```lm2
text\utf8\utf8rcodepoint(input_str input_out_codepoint)
```

**Реализация в заголовке:** [utf8.h:1678](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-1678) · [Адаптер LMX: text.lm2:11475](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11475)

Источник: [utf8.h:295](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-295) · [Адаптер LMX: text.lm2:11475](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11475) · [utf8.h:298](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-298) · [Адаптер LMX: text.lm2:11475](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11475)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Исходник C: utf8.h:298 (utf8: utf8rcodepoint)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-298) · [Адаптер LMX: text.lm2:11475](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11475)


<a id="method-capi_c88f69cfeff3c4d1"></a>
## `utf8size`

Количество byte в string utf8 str, включая нулевой завершающий byte.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `const: @utf8_int8_t` | Символьные данные в кодировке UTF-8. † |

**Тип результата LMX:** `utf8_nonnull_utf8_pure_size_t`.

```c
utf8_constexpr14 utf8_nonnull utf8_pure size_t utf8size ( const utf8_int8_t * str )
```

**Нативный результат:** `utf8_nonnull utf8_pure size_t`.

**Форма вызова [`utf8size`](../text.lm2#L11827):**

```lm2
text\utf8\utf8size(input_str)
```

<a id="worked-capi_c88f69cfeff3c4d1"></a>
**Пример на LMX · `utf8size`**

Соберём входные данные для `utf8size` в одном описании метода.

```lm2
ReadUtf8size:
    const: str :@text\utf8\utf8_int8_t
    return: text\utf8\utf8_nonnull_utf8_pure_size_t
    run:
        return: text\utf8\utf8size(str)
```

При вызове `run` получим значение типа `utf8_nonnull_utf8_pure_size_t`. Его можно передать следующему методу с таким же типом входа.

**Реализация в заголовке:** [utf8.h:892](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-892) · [Адаптер LMX: text.lm2:11815](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11815)

Источник: [utf8.h:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-216) · [Адаптер LMX: text.lm2:11815](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11815) · [utf8.h:218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-218) · [Адаптер LMX: text.lm2:11815](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11815)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Исходник C: utf8.h:218 (utf8: utf8size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-218) · [Адаптер LMX: text.lm2:11815](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11815)


<a id="method-capi_1cdde520273e7e30"></a>
## `utf8size_lazy`

Аналогично utf8size, за исключением того, что нулевой завершающий byte исключается.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `const: @utf8_int8_t` | Символьные данные в кодировке UTF-8. † |

**Тип результата LMX:** `utf8_nonnull_utf8_pure_size_t`.

```c
utf8_constexpr14 utf8_nonnull utf8_pure size_t utf8size_lazy ( const utf8_int8_t * str )
```

**Нативный результат:** `utf8_nonnull utf8_pure size_t`.

**Форма вызова [`utf8size_lazy`](../text.lm2#L11833):**

```lm2
text\utf8\utf8size_lazy(input_str)
```

**Реализация в заголовке:** [utf8.h:896](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-896) · [Адаптер LMX: text.lm2:11815](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11815)

Источник: [utf8.h:220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-220) · [Адаптер LMX: text.lm2:11815](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11815) · [utf8.h:222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-222) · [Адаптер LMX: text.lm2:11815](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11815)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Исходник C: utf8.h:222 (utf8: utf8size_lazy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-222) · [Адаптер LMX: text.lm2:11815](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11815)


<a id="method-capi_2ac0db37a43cd112"></a>
## `utf8spn`

Количество кодовых точек utf8 в string utf8 src, которая полностью состоит из кодовых точек utf8 из string utf8 Accept.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `src` | `const: @utf8_int8_t` | Символьные данные в кодировке UTF-8. † |
| `accept` | `const: @utf8_int8_t` | Символьные данные в кодировке UTF-8. † |

**Тип результата LMX:** `utf8_nonnull_utf8_pure_size_t`.

```c
utf8_constexpr14 utf8_nonnull utf8_pure size_t utf8spn ( const utf8_int8_t * src , const utf8_int8_t * accept )
```

**Нативный результат:** `utf8_nonnull utf8_pure size_t`.

**Форма вызова [`utf8spn`](../text.lm2#L11756):**

```lm2
text\utf8\utf8spn(input_src input_accept)
```

**Реализация в заголовке:** [utf8.h:908](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-908) · [Адаптер LMX: text.lm2:11748](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11748)

Источник: [utf8.h:229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-229) · [Адаптер LMX: text.lm2:11748](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11748) · [utf8.h:232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-232) · [Адаптер LMX: text.lm2:11748](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11748)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Исходник C: utf8.h:232 (utf8: utf8spn)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-232) · [Адаптер LMX: text.lm2:11748](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11748)


<a id="method-capi_f4cc4fb5c2d48869"></a>
## `utf8str`

Положение иглы string utf8 в стоге сена string utf8.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `haystack` | `const: @utf8_int8_t` | Символьные данные в кодировке UTF-8. † |
| `needle` | `const: @utf8_int8_t` | Символьные данные в кодировке UTF-8. † |

**Тип результата LMX:** `@utf8_nonnull_utf8_pure_utf8_int8_t`.

```c
utf8_constexpr14 utf8_nonnull utf8_pure utf8_int8_t * utf8str ( const utf8_int8_t * haystack , const utf8_int8_t * needle )
```

**Нативный результат:** `utf8_nonnull utf8_pure utf8_int8_t *`.

**Форма вызова [`utf8str`](../text.lm2#L11726):**

```lm2
text\utf8\utf8str(input_haystack input_needle)
```

**Реализация в заголовке:** [utf8.h:962](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-962) · [Адаптер LMX: text.lm2:11712](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11712)

Источник: [utf8.h:234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-234) · [Адаптер LMX: text.lm2:11712](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11712) · [utf8.h:236](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-236) · [Адаптер LMX: text.lm2:11712](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11712)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Исходник C: utf8.h:236 (utf8: utf8str)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-236) · [Адаптер LMX: text.lm2:11712](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11712)


<a id="method-capi_7e21b60a12aeec03"></a>
## `utf8upr`

Преобразуйте данную string во все кодовые точки в верхнем регистре.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `utf8_int8_t_ptr_utf8_restrict` | Изменяемая строка UTF-8, поддерживаемые буквы которой переводятся в верхний регистр на месте. † |

**Тип результата LMX:** `utf8_nonnull_utf8_weak_void`.

```c
utf8_nonnull utf8_weak void utf8upr ( utf8_int8_t * utf8_restrict str )
```

**Нативный результат:** `utf8_nonnull utf8_weak void`.

**Форма вызова [`utf8upr`](../text.lm2#L11895):**

```lm2
text\utf8\utf8upr(input_str)
```

**Реализация в заголовке:** [utf8.h:1334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-1334) · [Адаптер LMX: text.lm2:11881](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11881)

Источник: [utf8.h:286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-286) · [Адаптер LMX: text.lm2:11881](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11881) · [utf8.h:287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-287) · [Адаптер LMX: text.lm2:11881](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11881)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Исходник C: utf8.h:287 (utf8: utf8upr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-287) · [Адаптер LMX: text.lm2:11881](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11881)


<a id="method-capi_6a51423fc7c61027"></a>
## `utf8uprcodepoint`

Если возможно, используйте верхний регистр кода.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cp` | `utf8_int32_t` | Кодовая точка Unicode для сопоставления поддерживаемой форме нижнего либо верхнего регистра. † |

**Тип результата LMX:** `utf8_int32_t`.

```c
utf8_constexpr14 utf8_int32_t utf8uprcodepoint ( utf8_int32_t cp )
```

**Нативный результат:** `utf8_int32_t`.

**Форма вызова [`utf8uprcodepoint`](../text.lm2#L11876):**

```lm2
text\utf8\utf8uprcodepoint(input_cp)
```

**Реализация в заголовке:** [utf8.h:1514](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-1514) · [Адаптер LMX: text.lm2:11864](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11864)

Источник: [utf8.h:292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-292) · [Адаптер LMX: text.lm2:11864](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11864) · [utf8.h:293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-293) · [Адаптер LMX: text.lm2:11864](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11864)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Исходник C: utf8.h:293 (utf8: utf8uprcodepoint)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-293) · [Адаптер LMX: text.lm2:11864](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11864)


<a id="method-capi_35a450c3f204b811"></a>
## `utf8valid`

Возвращайте 0 в случае успеха или позицию недопустимого кода utf8 в случае неудачи.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `const: @utf8_int8_t` | Символьные данные в кодировке UTF-8. † |

**Тип результата LMX:** `@utf8_nonnull_utf8_pure_utf8_int8_t`.

```c
utf8_constexpr14 utf8_nonnull utf8_pure utf8_int8_t * utf8valid ( const utf8_int8_t * str )
```

**Нативный результат:** `utf8_nonnull utf8_pure utf8_int8_t *`.

**Форма вызова [`utf8valid`](../text.lm2#L11801):**

```lm2
text\utf8\utf8valid(input_str)
```

**Реализация в заголовке:** [utf8.h:1043](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-1043) · [Адаптер LMX: text.lm2:11795](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11795)

Источник: [utf8.h:243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-243) · [Адаптер LMX: text.lm2:11795](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11795) · [utf8.h:246](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-246) · [Адаптер LMX: text.lm2:11795](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11795)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Исходник C: utf8.h:246 (utf8: utf8valid)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-246) · [Адаптер LMX: text.lm2:11795](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11795)
