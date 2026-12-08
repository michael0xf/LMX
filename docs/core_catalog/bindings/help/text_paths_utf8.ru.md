# text_paths:utf8 — справка по методам

Закреплённая версия исходников: `pre-ai`. Лицензия: Unlicense.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени аргумента, его типу и контексту функции; источники приведены у соответствующей функции.

<a id="method-capi_e6711380456bad58"></a>
## `utf8casecmp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `src1` | `@const_utf8_int8_t` | Символьные данные в кодировке UTF-8. † |
| `src2` | `@const_utf8_int8_t` | Символьные данные в кодировке UTF-8. † |

**Тип результата LMX:** `utf8_nonnull_utf8_pure_int`.

```c
utf8_constexpr14 utf8_nonnull utf8_pure int utf8casecmp ( const utf8_int8_t * src1 , const utf8_int8_t * src2 )
```

Возвращает меньше, чем 0, 0, , больше, чем 0, если src1 < src2, src1 == src2, src1 > src2 соответственно, без учета регистра.

**Нативный результат:** `utf8_nonnull utf8_pure int`.

**Форма вызова [`utf8casecmp`](../text.lm2#L12030):**

```lm2
text\utf8\utf8casecmp(input_src1 input_src2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [utf8.h:322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-322)

Источник: [utf8.h:133](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L133) · [utf8.h:136](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L136)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Репозиторий: utf8: utf8casecmp](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L136)


<a id="method-capi_232a6c001a15f2c5"></a>
## `utf8casestr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `haystack` | `@const_utf8_int8_t` | Символьные данные в кодировке UTF-8. † |
| `needle` | `@const_utf8_int8_t` | Символьные данные в кодировке UTF-8. † |

**Тип результата LMX:** `@utf8_nonnull_utf8_pure_utf8_int8_t`.

```c
utf8_constexpr14 utf8_nonnull utf8_pure utf8_int8_t * utf8casestr ( const utf8_int8_t * haystack , const utf8_int8_t * needle )
```

Положение иглы string utf8 в стоге сена string utf8, без учета регистра.

**Нативный результат:** `utf8_nonnull utf8_pure utf8_int8_t *`.

**Форма вызова [`utf8casestr`](../text.lm2#L12011):**

```lm2
text\utf8\utf8casestr(input_haystack input_needle)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [utf8.h:997](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-997)

Источник: [utf8.h:238](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L238) · [utf8.h:241](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L241)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Репозиторий: utf8: utf8casestr](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L241)


<a id="method-capi_2906612735113e7f"></a>
## `utf8cat`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dst` | `utf8_int8_t_ptr_utf8_restrict` | Изменяемая строка UTF-8 с завершающим нулём и местом для добавляемых байтов. † |
| `src` | `const_utf8_int8_t_ptr_utf8_restrict` | Исходная строка UTF-8 с завершающим нулём, байты которой добавляются. † |

**Тип результата LMX:** `@utf8_nonnull_utf8_weak_utf8_int8_t`.

```c
utf8_nonnull utf8_weak utf8_int8_t * utf8cat ( utf8_int8_t * utf8_restrict dst , const utf8_int8_t * utf8_restrict src )
```

Добавьте string utf8 src к string utf8 dst.

**Нативный результат:** `utf8_nonnull utf8_weak utf8_int8_t *`.

**Форма вызова [`utf8cat`](../text.lm2#L11965):**

```lm2
text\utf8\utf8cat(input_dst input_src)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [utf8.h:352](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-352)

Источник: [utf8.h:138](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L138) · [utf8.h:140](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L140)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Репозиторий: utf8: utf8cat](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L140)


<a id="method-capi_4a78281581f3d204"></a>
## `utf8catcodepoint`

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

Запишите кодовую точку в данную string и верните адрес в следующее место после записанной кодовой точки. Передайте количество byte, оставшихся в buffer, в n. Если для кодовой точки недостаточно места, эта function возвращает значение null.

**Нативный результат:** `utf8_nonnull utf8_weak utf8_int8_t *`.

**Форма вызова [`utf8catcodepoint`](../text.lm2#L11952):**

```lm2
text\utf8\utf8catcodepoint(input_str input_chr input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [utf8.h:1265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-1265)

Источник: [utf8.h:270](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L270) · [utf8.h:275](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L275)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Репозиторий: utf8: utf8catcodepoint](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L275)


<a id="method-capi_886733e3c7c58baf"></a>
## `utf8chr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `src` | `@const_utf8_int8_t` | Символьные данные в кодировке UTF-8. † |
| `chr` | `utf8_int32_t` | Кодовая точка Unicode для кодирования, поиска либо проверки. † |

**Тип результата LMX:** `@utf8_nonnull_utf8_pure_utf8_int8_t`.

```c
utf8_constexpr14 utf8_nonnull utf8_pure utf8_int8_t * utf8chr ( const utf8_int8_t * src , utf8_int32_t chr )
```

Найдите первое совпадение кодовой точки utf8 chr в string utf8 src.

**Нативный результат:** `utf8_nonnull utf8_pure utf8_int8_t *`.

**Форма вызова [`utf8chr`](../text.lm2#L11905):**

```lm2
text\utf8\utf8chr(input_src input_chr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [utf8.h:371](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-371)

Источник: [utf8.h:142](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L142) · [utf8.h:144](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L144)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Репозиторий: utf8: utf8chr](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L144)


<a id="method-capi_35d7f1dc07c470be"></a>
## `utf8cmp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `src1` | `@const_utf8_int8_t` | Символьные данные в кодировке UTF-8. † |
| `src2` | `@const_utf8_int8_t` | Символьные данные в кодировке UTF-8. † |

**Тип результата LMX:** `utf8_nonnull_utf8_pure_int`.

```c
utf8_constexpr14 utf8_nonnull utf8_pure int utf8cmp ( const utf8_int8_t * src1 , const utf8_int8_t * src2 )
```

Возвращает меньше, чем 0, 0, , больше, чем 0, если src1 < src2, src1 == src2, src1 > src2 соответственно.

**Нативный результат:** `utf8_nonnull utf8_pure int`.

**Форма вызова [`utf8cmp`](../text.lm2#L12037):**

```lm2
text\utf8\utf8cmp(input_src1 input_src2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [utf8.h:412](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-412)

Источник: [utf8.h:146](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L146) · [utf8.h:148](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L148)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Репозиторий: utf8: utf8cmp](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L148)


<a id="method-capi_39a4a737ac469144"></a>
## `utf8codepoint`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `const_utf8_int8_t_ptr_utf8_restrict` | Позиция строки UTF-8 для декодирования текущей кодовой точки перед переходом к следующей либо предыдущей. † |
| `out_codepoint` | `utf8_int32_t_ptr_utf8_restrict` | Принимает декодированную кодовую точку Unicode. † |

**Тип результата LMX:** `@utf8_nonnull_utf8_int8_t`.

```c
utf8_constexpr14 utf8_nonnull utf8_int8_t * utf8codepoint ( const utf8_int8_t * utf8_restrict str , utf8_int32_t * utf8_restrict out_codepoint )
```

Устанавливает out_codepoint в текущий код utf8 в str и возвращает адрес следующего кодового знака utf8 после текущего в str.

**Нативный результат:** `utf8_nonnull utf8_int8_t *`.

**Форма вызова [`utf8codepoint`](../text.lm2#L11782):**

```lm2
text\utf8\utf8codepoint(input_str input_out_codepoint)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [utf8.h:1212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-1212)

Источник: [utf8.h:257](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L257) · [utf8.h:260](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L260)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Репозиторий: utf8: utf8codepoint](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L260)


<a id="method-capi_ccb68f0c180bb2ef"></a>
## `utf8codepointcalcsize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `@const_utf8_int8_t` | Символьные данные в кодировке UTF-8. † |

**Тип результата LMX:** `utf8_nonnull_size_t`.

```c
utf8_constexpr14 utf8_nonnull size_t utf8codepointcalcsize ( const utf8_int8_t * str )
```

Вычисляет размер следующего кода utf8 в str.

**Нативный результат:** `utf8_nonnull size_t`.

**Форма вызова [`utf8codepointcalcsize`](../text.lm2#L12107):**

```lm2
text\utf8\utf8codepointcalcsize(input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [utf8.h:1237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-1237)

Источник: [utf8.h:263](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L263) · [utf8.h:265](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L265)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Репозиторий: utf8: utf8codepointcalcsize](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L265)


<a id="method-capi_53f1a42c1a9d876a"></a>
## `utf8codepointsize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `chr` | `utf8_int32_t` | Кодовая точка Unicode для кодирования, поиска либо проверки. † |

**Тип результата LMX:** `size_t`.

```c
utf8_constexpr14 size_t utf8codepointsize ( utf8_int32_t chr )
```

Возвращает размер заданной кодовой точки в byte.

**Нативный результат:** `size_t`.

**Форма вызова [`utf8codepointsize`](../text.lm2#L12186):**

```lm2
text\utf8\utf8codepointsize(input_chr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [utf8.h:1253](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-1253)

Источник: [utf8.h:267](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L267) · [utf8.h:268](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L268)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Репозиторий: utf8: utf8codepointsize](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L268)


<a id="method-capi_54e0658770c43c1e"></a>
## `utf8coll`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `src1` | `@const_utf8_int8_t` | Символьные данные в кодировке UTF-8. † |
| `src2` | `@const_utf8_int8_t` | Символьные данные в кодировке UTF-8. † |

**Тип результата LMX:** `utf8_constexpr14_impl_int`.

```c
utf8_constexpr14_impl int utf8coll ( const utf8_int8_t * src1 , const utf8_int8_t * src2 )
```

**Нативный результат:** `utf8_constexpr14_impl int`.

**Форма вызова `utf8coll`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

Источник: [utf8.h:429](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L429)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Репозиторий: utf8: utf8coll](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L429)


<a id="method-capi_fac68830b9d34f04"></a>
## `utf8cpy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dst` | `utf8_int8_t_ptr_utf8_restrict` | Целевое хранилище результата операции. † |
| `src` | `const_utf8_int8_t_ptr_utf8_restrict` | Исходные данные операции. † |

**Тип результата LMX:** `@utf8_nonnull_utf8_weak_utf8_int8_t`.

```c
utf8_nonnull utf8_weak utf8_int8_t * utf8cpy ( utf8_int8_t * utf8_restrict dst , const utf8_int8_t * utf8_restrict src )
```

Скопируйте string utf8 src в memory, выделенную в dst.

**Нативный результат:** `utf8_nonnull utf8_weak utf8_int8_t *`.

**Форма вызова [`utf8cpy`](../text.lm2#L11972):**

```lm2
text\utf8\utf8cpy(input_dst input_src)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [utf8.h:432](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-432)

Источник: [utf8.h:151](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L151) · [utf8.h:153](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L153)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Репозиторий: utf8: utf8cpy](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L153)


<a id="method-capi_635fb3bca4c57100"></a>
## `utf8cspn`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `src` | `@const_utf8_int8_t` | Символьные данные в кодировке UTF-8. † |
| `reject` | `@const_utf8_int8_t` | Символьные данные в кодировке UTF-8. † |

**Тип результата LMX:** `utf8_nonnull_utf8_pure_size_t`.

```c
utf8_constexpr14 utf8_nonnull utf8_pure size_t utf8cspn ( const utf8_int8_t * src , const utf8_int8_t * reject )
```

Количество кодовых точек utf8 в string utf8 src, которая полностью состоит из кодовых точек utf8, а не из отклоненной string utf8.

**Нативный результат:** `utf8_nonnull utf8_pure size_t`.

**Форма вызова [`utf8cspn`](../text.lm2#L12063):**

```lm2
text\utf8\utf8cspn(input_src input_reject)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [utf8.h:448](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-448)

Источник: [utf8.h:155](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L155) · [utf8.h:158](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L158)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Репозиторий: utf8: utf8cspn](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L158)


<a id="method-capi_02dc4a6cd8914159"></a>
## `utf8dup`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `src` | `@const_utf8_int8_t` | Символьные данные в кодировке UTF-8. † |

**Тип результата LMX:** `@utf8_weak_utf8_int8_t`.

```c
utf8_weak utf8_int8_t * utf8dup ( const utf8_int8_t * src )
```

Дублируйте string utf8 src, получив ее размер, выделив новый buffer, скопировав данные, и вернув его. Или 0, если malloc не удалось.

**Нативный результат:** `utf8_weak utf8_int8_t *`.

**Форма вызова [`utf8dup`](../text.lm2#L12074):**

```lm2
text\utf8\utf8dup(input_src)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [utf8.h:499](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-499)

Источник: [utf8.h:160](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L160) · [utf8.h:162](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L162)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Репозиторий: utf8: utf8dup](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L162)


<a id="method-capi_bf9266591a899e9c"></a>
## `utf8dup_ex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `src` | `@const_utf8_int8_t` | Символьные данные в кодировке UTF-8. † |
| `alloc_func_ptr` | `utf8dup_ex_alloc_func_ptr_callback` | Необязательный обработчик выделения памяти для копии строки UTF-8. † |
| `user_data` | `@utf8_int8_t` | Символьные данные в кодировке UTF-8. † |

**Тип результата LMX:** `@utf8_weak_utf8_int8_t`.

```c
utf8_weak utf8_int8_t * utf8dup_ex ( const utf8_int8_t * src , utf8_int8_t * ( * alloc_func_ptr ) ( utf8_int8_t * , size_t ) , utf8_int8_t * user_data )
```

Дублируйте string utf8 src, получив ее размер, вызвав alloc_func_ptr для копирования данных в новый buffer и вернув его. Или 0, если alloc_func_ptr вернул ноль.

**Нативный результат:** `utf8_weak utf8_int8_t *`.

**Форма вызова [`utf8dup_ex`](../text.lm2#L11921):**

```lm2
text\utf8\utf8dup_ex(input_src input_alloc_func_ptr input_user_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [utf8.h:503](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-503)

Источник: [utf8.h:301](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L301) · [utf8.h:304](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L304)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Репозиторий: utf8: utf8dup_ex](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L304)


<a id="method-capi_dc43988428ce0c5f"></a>
## `utf8fry`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `@const_utf8_int8_t` | Символьные данные в кодировке UTF-8. † |

**Тип результата LMX:** `@utf8_constexpr14_impl_utf8_int8_t`.

```c
utf8_constexpr14_impl utf8_int8_t * utf8fry ( const utf8_int8_t * str )
```

**Нативный результат:** `utf8_constexpr14_impl utf8_int8_t *`.

**Форма вызова `utf8fry`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

Источник: [utf8.h:540](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L540)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Репозиторий: utf8: utf8fry](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L540)


<a id="method-capi_6cdf68dd97272057"></a>
## `utf8islower`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `chr` | `utf8_int32_t` | Кодовая точка Unicode для кодирования, поиска либо проверки. † |

**Тип результата LMX:** `int`.

```c
utf8_constexpr14 int utf8islower ( utf8_int32_t chr )
```

Возвращает 1, если заданный символ в нижнем регистре, или 0, если это не так.

**Нативный результат:** `int`.

**Форма вызова [`utf8islower`](../text.lm2#L12170):**

```lm2
text\utf8\utf8islower(input_chr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [utf8.h:1309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-1309)

Источник: [utf8.h:277](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L277) · [utf8.h:278](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L278)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Репозиторий: utf8: utf8islower](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L278)


<a id="method-capi_b5e22c2dc6c171c2"></a>
## `utf8isupper`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `chr` | `utf8_int32_t` | Кодовая точка Unicode для кодирования, поиска либо проверки. † |

**Тип результата LMX:** `int`.

```c
utf8_constexpr14 int utf8isupper ( utf8_int32_t chr )
```

Возвращает 1, если заданный символ в верхнем регистре, или 0, если это не так.

**Нативный результат:** `int`.

**Форма вызова [`utf8isupper`](../text.lm2#L12176):**

```lm2
text\utf8\utf8isupper(input_chr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [utf8.h:1313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-1313)

Источник: [utf8.h:280](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L280) · [utf8.h:281](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L281)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Репозиторий: utf8: utf8isupper](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L281)


<a id="method-capi_4fda53d8fdb7c33c"></a>
## `utf8len`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `@const_utf8_int8_t` | Символьные данные в кодировке UTF-8. † |

**Тип результата LMX:** `utf8_nonnull_utf8_pure_size_t`.

```c
utf8_constexpr14 utf8_nonnull utf8_pure size_t utf8len ( const utf8_int8_t * str )
```

Количество кодовых точек utf8 в string utf8 str, исключая нулевой завершающий byte.

**Нативный результат:** `utf8_nonnull utf8_pure size_t`.

**Форма вызова [`utf8len`](../text.lm2#L12117):**

```lm2
text\utf8\utf8len(input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [utf8.h:542](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-542)

Источник: [utf8.h:164](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L164) · [utf8.h:166](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L166)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Репозиторий: utf8: utf8len](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L166)


<a id="method-capi_0e0831e3724ca341"></a>
## `utf8lwr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `utf8_int8_t_ptr_utf8_restrict` | Изменяемая строка UTF-8, поддерживаемые буквы которой переводятся в нижний регистр на месте. † |

**Тип результата LMX:** `utf8_nonnull_utf8_weak_void`.

```c
utf8_nonnull utf8_weak void utf8lwr ( utf8_int8_t * utf8_restrict str )
```

Преобразуйте данную string во все кодовые точки нижнего регистра.

**Нативный результат:** `utf8_nonnull utf8_weak void`.

**Форма вызова [`utf8lwr`](../text.lm2#L12243):**

```lm2
text\utf8\utf8lwr(input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [utf8.h:1317](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-1317)

Источник: [utf8.h:283](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L283) · [utf8.h:284](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L284)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Репозиторий: utf8: utf8lwr](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L284)


<a id="method-capi_e81d3fcc84c908a8"></a>
## `utf8lwrcodepoint`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cp` | `utf8_int32_t` | Кодовая точка Unicode для сопоставления поддерживаемой форме нижнего либо верхнего регистра. † |

**Тип результата LMX:** `utf8_int32_t`.

```c
utf8_constexpr14 utf8_int32_t utf8lwrcodepoint ( utf8_int32_t cp )
```

Если возможно, используйте строчные буквы кода.

**Нативный результат:** `utf8_int32_t`.

**Форма вызова [`utf8lwrcodepoint`](../text.lm2#L12196):**

```lm2
text\utf8\utf8lwrcodepoint(input_cp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [utf8.h:1351](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-1351)

Источник: [utf8.h:289](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L289) · [utf8.h:290](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L290)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Репозиторий: utf8: utf8lwrcodepoint](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L290)


<a id="method-capi_972e0758a5a5fff8"></a>
## `utf8makevalid`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `@utf8_int8_t` | Символьные данные в кодировке UTF-8. † |
| `replacement` | `const_utf8_int32_t` | Однобайтовая кодовая точка замены для недопустимых входных последовательностей UTF-8. † |

**Тип результата LMX:** `utf8_nonnull_utf8_weak_int`.

```c
utf8_nonnull utf8_weak int utf8makevalid ( utf8_int8_t * str , const utf8_int32_t replacement )
```

Учитывая string с нулевым завершением, делает string допустимой, заменяя недопустимые кодовые точки заменой 1-byte. В случае успеха возвращает 0.

**Нативный результат:** `utf8_nonnull utf8_weak int`.

**Форма вызова [`utf8makevalid`](../text.lm2#L11935):**

```lm2
text\utf8\utf8makevalid(input_str input_replacement)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [utf8.h:1146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-1146)

Источник: [utf8.h:252](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L252) · [utf8.h:254](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L254)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Репозиторий: utf8: utf8makevalid](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L254)


<a id="method-capi_d41ec3b26ed672ad"></a>
## `utf8ncasecmp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `src1` | `@const_utf8_int8_t` | Символьные данные в кодировке UTF-8. † |
| `src2` | `@const_utf8_int8_t` | Символьные данные в кодировке UTF-8. † |
| `n` | `size_t` | Максимальное число просматриваемых либо копируемых исходных байтов; это не число кодовых точек. † |

**Тип результата LMX:** `utf8_nonnull_utf8_pure_int`.

```c
utf8_constexpr14 utf8_nonnull utf8_pure int utf8ncasecmp ( const utf8_int8_t * src1 , const utf8_int8_t * src2 , size_t n )
```

Возвращает меньше, чем 0, 0, , больше, чем 0, если src1 < src2, src1 == src2, src1 > src2 соответственно, без учета регистра. Проверка не более n byte каждой string utf8.

**Нативный результат:** `utf8_nonnull utf8_pure int`.

**Форма вызова [`utf8ncasecmp`](../text.lm2#L11819):**

```lm2
text\utf8\utf8ncasecmp(input_src1 input_src2 input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [utf8.h:576](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-576)

Источник: [utf8.h:172](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L172) · [utf8.h:176](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L176)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Репозиторий: utf8: utf8ncasecmp](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L176)


<a id="method-capi_9ffd9125ac9cdca7"></a>
## `utf8ncat`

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

Добавьте string utf8 src к string utf8 dst, записав не более n+1 byte. Может создать недопустимую string utf8, если n находится на середине кодовой точки utf8.

**Нативный результат:** `utf8_nonnull utf8_weak utf8_int8_t *`.

**Форма вызова [`utf8ncat`](../text.lm2#L11988):**

```lm2
text\utf8\utf8ncat(input_dst input_src input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [utf8.h:650](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-650)

Источник: [utf8.h:178](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L178) · [utf8.h:182](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L182)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Репозиторий: utf8: utf8ncat](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L182)


<a id="method-capi_cde14fea8273125d"></a>
## `utf8ncmp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `src1` | `@const_utf8_int8_t` | Символьные данные в кодировке UTF-8. † |
| `src2` | `@const_utf8_int8_t` | Символьные данные в кодировке UTF-8. † |
| `n` | `size_t` | Максимальное число просматриваемых либо копируемых исходных байтов; это не число кодовых точек. † |

**Тип результата LMX:** `utf8_nonnull_utf8_pure_int`.

```c
utf8_constexpr14 utf8_nonnull utf8_pure int utf8ncmp ( const utf8_int8_t * src1 , const utf8_int8_t * src2 , size_t n )
```

Возвращает меньше, чем 0, 0, , больше, чем 0, если src1 < src2, src1 == src2, src1 > src2 соответственно. Проверка не более n byte каждой string utf8.

**Нативный результат:** `utf8_nonnull utf8_pure int`.

**Форма вызова [`utf8ncmp`](../text.lm2#L11828):**

```lm2
text\utf8\utf8ncmp(input_src1 input_src2 input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [utf8.h:671](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-671)

Источник: [utf8.h:185](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L185) · [utf8.h:189](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L189)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Репозиторий: utf8: utf8ncmp](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L189)


<a id="method-capi_aec90389b03506c1"></a>
## `utf8ncpy`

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

Скопируйте string utf8 src в memory, выделенную в dst. Копирует не более n byte. Если n попадает в кодовую точку utf8 или если в dst недостаточно места для нулевого терминатора, последняя string будет обрезана, чтобы сохранить валидность utf8.

**Нативный результат:** `utf8_nonnull utf8_weak utf8_int8_t *`.

**Форма вызова [`utf8ncpy`](../text.lm2#L11998):**

```lm2
text\utf8\utf8ncpy(input_dst input_src input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [utf8.h:688](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-688)

Источник: [utf8.h:191](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L191) · [utf8.h:198](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L198)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Репозиторий: utf8: utf8ncpy](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L198)


<a id="method-capi_6b3da43c17b9d43c"></a>
## `utf8ndup`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `src` | `@const_utf8_int8_t` | Символьные данные в кодировке UTF-8. † |
| `n` | `size_t` | Максимальное число просматриваемых либо копируемых исходных байтов; это не число кодовых точек. † |

**Тип результата LMX:** `@utf8_weak_utf8_int8_t`.

```c
utf8_weak utf8_int8_t * utf8ndup ( const utf8_int8_t * src , size_t n )
```

Аналогично utf8dup, за исключением того, что копируется не более n byte src. Если src длиннее n, копируются только n byte и добавляется нулевой byte.

Возвращает новую string в случае успеха, в противном случае — 0.

**Нативный результат:** `utf8_weak utf8_int8_t *`.

**Форма вызова [`utf8ndup`](../text.lm2#L11842):**

```lm2
text\utf8\utf8ndup(input_src input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [utf8.h:725](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-725)

Источник: [utf8.h:201](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L201) · [utf8.h:205](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L205)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Репозиторий: utf8: utf8ndup](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L205)


<a id="method-capi_f049d65b26e393db"></a>
## `utf8ndup_ex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `src` | `@const_utf8_int8_t` | Символьные данные в кодировке UTF-8. † |
| `n` | `size_t` | Максимальное число просматриваемых либо копируемых исходных байтов; это не число кодовых точек. † |
| `alloc_func_ptr` | `utf8ndup_ex_alloc_func_ptr_callback` | Необязательный обработчик выделения памяти для копии строки UTF-8. † |
| `user_data` | `@utf8_int8_t` | Символьные данные в кодировке UTF-8. † |

**Тип результата LMX:** `@utf8_weak_utf8_int8_t`.

```c
utf8_weak utf8_int8_t * utf8ndup_ex ( const utf8_int8_t * src , size_t n , utf8_int8_t * ( * alloc_func_ptr ) ( utf8_int8_t * , size_t ) , utf8_int8_t * user_data )
```

Аналогично utf8dup, за исключением того, что копируется не более n byte src. Если src длиннее n, копируются только n byte и добавляется нулевой byte.

Возвращает новую string в случае успеха, в противном случае — 0.

**Нативный результат:** `utf8_weak utf8_int8_t *`.

**Форма вызова [`utf8ndup_ex`](../text.lm2#L11892):**

```lm2
text\utf8\utf8ndup_ex(input_src input_n input_alloc_func_ptr input_user_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [utf8.h:729](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-729)

Источник: [utf8.h:309](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L309) · [utf8.h:313](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L313)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Репозиторий: utf8: utf8ndup_ex](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L313)


<a id="method-capi_c987edc43b55b993"></a>
## `utf8nlen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `@const_utf8_int8_t` | Символьные данные в кодировке UTF-8. † |
| `n` | `size_t` | Максимальное число просматриваемых либо копируемых исходных байтов; это не число кодовых точек. † |

**Тип результата LMX:** `utf8_nonnull_utf8_pure_size_t`.

```c
utf8_constexpr14 utf8_nonnull utf8_pure size_t utf8nlen ( const utf8_int8_t * str , size_t n )
```

Аналогично utf8len, за исключением того, что просматривается не более n byte src.

**Нативный результат:** `utf8_nonnull utf8_pure size_t`.

**Форма вызова [`utf8nlen`](../text.lm2#L11866):**

```lm2
text\utf8\utf8nlen(input_str input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [utf8.h:546](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-546)

Источник: [utf8.h:168](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L168) · [utf8.h:169](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L169)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Репозиторий: utf8: utf8nlen](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L169)


<a id="method-capi_b5f9fa92914e7c0e"></a>
## `utf8nsize_lazy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `@const_utf8_int8_t` | Символьные данные в кодировке UTF-8. † |
| `n` | `size_t` | Максимальное число просматриваемых либо копируемых исходных байтов; это не число кодовых точек. † |

**Тип результата LMX:** `utf8_nonnull_utf8_pure_size_t`.

```c
utf8_constexpr14 utf8_nonnull utf8_pure size_t utf8nsize_lazy ( const utf8_int8_t * str , size_t n )
```

Аналогично utf8size, за исключением того, что просматривается не более n byte src и исключается нулевой завершающий byte.

**Нативный результат:** `utf8_nonnull utf8_pure size_t`.

**Форма вызова [`utf8nsize_lazy`](../text.lm2#L11874):**

```lm2
text\utf8\utf8nsize_lazy(input_str input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [utf8.h:900](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-900)

Источник: [utf8.h:224](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L224) · [utf8.h:227](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L227)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Репозиторий: utf8: utf8nsize_lazy](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L227)


<a id="method-capi_1b75e8745ea98eec"></a>
## `utf8nvalid`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `@const_utf8_int8_t` | Символьные данные в кодировке UTF-8. † |
| `n` | `size_t` | Максимальное число просматриваемых либо копируемых исходных байтов; это не число кодовых точек. † |

**Тип результата LMX:** `@utf8_nonnull_utf8_pure_utf8_int8_t`.

```c
utf8_constexpr14 utf8_nonnull utf8_pure utf8_int8_t * utf8nvalid ( const utf8_int8_t * str , size_t n )
```

Аналогично utf8valid, за исключением того, что просматривается не более n byte src.

**Нативный результат:** `utf8_nonnull utf8_pure utf8_int8_t *`.

**Форма вызова [`utf8nvalid`](../text.lm2#L11854):**

```lm2
text\utf8\utf8nvalid(input_str input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [utf8.h:1047](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-1047)

Источник: [utf8.h:248](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L248) · [utf8.h:250](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L250)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Репозиторий: utf8: utf8nvalid](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L250)


<a id="method-capi_6d5a7259e943a550"></a>
## `utf8pbrk`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `@const_utf8_int8_t` | Символьные данные в кодировке UTF-8. † |
| `accept` | `@const_utf8_int8_t` | Символьные данные в кодировке UTF-8. † |

**Тип результата LMX:** `@utf8_nonnull_utf8_pure_utf8_int8_t`.

```c
utf8_constexpr14 utf8_nonnull utf8_pure utf8_int8_t * utf8pbrk ( const utf8_int8_t * str , const utf8_int8_t * accept )
```

Находит в utf8 string str первое вхождение любого byte из utf8 string accept, либо возвращает 0, если совпадений нет.

**Нативный результат:** `utf8_nonnull utf8_pure utf8_int8_t *`.

**Форма вызова [`utf8pbrk`](../text.lm2#L12087):**

```lm2
text\utf8\utf8pbrk(input_str input_accept)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [utf8.h:844](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-844)

Источник: [utf8.h:207](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L207) · [utf8.h:210](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L210)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Репозиторий: utf8: utf8pbrk](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L210)


<a id="method-capi_8fd7400b89d99c6b"></a>
## `utf8rchr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `src` | `@const_utf8_int8_t` | Символьные данные в кодировке UTF-8. † |
| `chr` | `int` | Кодовая точка Unicode для кодирования, поиска либо проверки. † |

**Тип результата LMX:** `@utf8_nonnull_utf8_pure_utf8_int8_t`.

```c
utf8_constexpr14 utf8_nonnull utf8_pure utf8_int8_t * utf8rchr ( const utf8_int8_t * src , int chr )
```

Найдите последнее совпадение кодовой точки utf8 chr в string utf8 src.

**Нативный результат:** `utf8_nonnull utf8_pure utf8_int8_t *`.

**Форма вызова [`utf8rchr`](../text.lm2#L11803):**

```lm2
text\utf8\utf8rchr(input_src input_chr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [utf8.h:772](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-772)

Источник: [utf8.h:212](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L212) · [utf8.h:214](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L214)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Репозиторий: utf8: utf8rchr](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L214)


<a id="method-capi_7f0cca0d23648775"></a>
## `utf8rcodepoint`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `const_utf8_int8_t_ptr_utf8_restrict` | Позиция строки UTF-8 для декодирования текущей кодовой точки перед переходом к следующей либо предыдущей. † |
| `out_codepoint` | `utf8_int32_t_ptr_utf8_restrict` | Принимает декодированную кодовую точку Unicode. † |

**Тип результата LMX:** `@utf8_nonnull_utf8_int8_t`.

```c
utf8_constexpr14 utf8_nonnull utf8_int8_t * utf8rcodepoint ( const utf8_int8_t * utf8_restrict str , utf8_int32_t * utf8_restrict out_codepoint )
```

Устанавливает out_codepoint в текущий код utf8 в str и возвращает адрес предыдущего кодового знака utf8 перед текущим в str.

**Нативный результат:** `utf8_nonnull utf8_int8_t *`.

**Форма вызова [`utf8rcodepoint`](../text.lm2#L11790):**

```lm2
text\utf8\utf8rcodepoint(input_str input_out_codepoint)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [utf8.h:1678](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-1678)

Источник: [utf8.h:295](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L295) · [utf8.h:298](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L298)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Репозиторий: utf8: utf8rcodepoint](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L298)


<a id="method-capi_c88f69cfeff3c4d1"></a>
## `utf8size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `@const_utf8_int8_t` | Символьные данные в кодировке UTF-8. † |

**Тип результата LMX:** `utf8_nonnull_utf8_pure_size_t`.

```c
utf8_constexpr14 utf8_nonnull utf8_pure size_t utf8size ( const utf8_int8_t * str )
```

Количество byte в string utf8 str, включая нулевой завершающий byte.

**Нативный результат:** `utf8_nonnull utf8_pure size_t`.

**Форма вызова [`utf8size`](../text.lm2#L12123):**

```lm2
text\utf8\utf8size(input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [utf8.h:892](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-892)

Источник: [utf8.h:216](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L216) · [utf8.h:218](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L218)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Репозиторий: utf8: utf8size](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L218)


<a id="method-capi_1cdde520273e7e30"></a>
## `utf8size_lazy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `@const_utf8_int8_t` | Символьные данные в кодировке UTF-8. † |

**Тип результата LMX:** `utf8_nonnull_utf8_pure_size_t`.

```c
utf8_constexpr14 utf8_nonnull utf8_pure size_t utf8size_lazy ( const utf8_int8_t * str )
```

Аналогично utf8size, за исключением того, что нулевой завершающий byte исключается.

**Нативный результат:** `utf8_nonnull utf8_pure size_t`.

**Форма вызова [`utf8size_lazy`](../text.lm2#L12129):**

```lm2
text\utf8\utf8size_lazy(input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [utf8.h:896](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-896)

Источник: [utf8.h:220](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L220) · [utf8.h:222](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L222)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Репозиторий: utf8: utf8size_lazy](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L222)


<a id="method-capi_2ac0db37a43cd112"></a>
## `utf8spn`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `src` | `@const_utf8_int8_t` | Символьные данные в кодировке UTF-8. † |
| `accept` | `@const_utf8_int8_t` | Символьные данные в кодировке UTF-8. † |

**Тип результата LMX:** `utf8_nonnull_utf8_pure_size_t`.

```c
utf8_constexpr14 utf8_nonnull utf8_pure size_t utf8spn ( const utf8_int8_t * src , const utf8_int8_t * accept )
```

Количество кодовых точек utf8 в string utf8 src, которая полностью состоит из кодовых точек utf8 из string utf8 Accept.

**Нативный результат:** `utf8_nonnull utf8_pure size_t`.

**Форма вызова [`utf8spn`](../text.lm2#L12050):**

```lm2
text\utf8\utf8spn(input_src input_accept)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [utf8.h:908](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-908)

Источник: [utf8.h:229](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L229) · [utf8.h:232](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L232)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Репозиторий: utf8: utf8spn](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L232)


<a id="method-capi_f4cc4fb5c2d48869"></a>
## `utf8str`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `haystack` | `@const_utf8_int8_t` | Символьные данные в кодировке UTF-8. † |
| `needle` | `@const_utf8_int8_t` | Символьные данные в кодировке UTF-8. † |

**Тип результата LMX:** `@utf8_nonnull_utf8_pure_utf8_int8_t`.

```c
utf8_constexpr14 utf8_nonnull utf8_pure utf8_int8_t * utf8str ( const utf8_int8_t * haystack , const utf8_int8_t * needle )
```

Положение иглы string utf8 в стоге сена string utf8.

**Нативный результат:** `utf8_nonnull utf8_pure utf8_int8_t *`.

**Форма вызова [`utf8str`](../text.lm2#L12018):**

```lm2
text\utf8\utf8str(input_haystack input_needle)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [utf8.h:962](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-962)

Источник: [utf8.h:234](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L234) · [utf8.h:236](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L236)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Репозиторий: utf8: utf8str](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L236)


<a id="method-capi_7e21b60a12aeec03"></a>
## `utf8upr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `utf8_int8_t_ptr_utf8_restrict` | Изменяемая строка UTF-8, поддерживаемые буквы которой переводятся в верхний регистр на месте. † |

**Тип результата LMX:** `utf8_nonnull_utf8_weak_void`.

```c
utf8_nonnull utf8_weak void utf8upr ( utf8_int8_t * utf8_restrict str )
```

Преобразуйте данную string во все кодовые точки в верхнем регистре.

**Нативный результат:** `utf8_nonnull utf8_weak void`.

**Форма вызова [`utf8upr`](../text.lm2#L12249):**

```lm2
text\utf8\utf8upr(input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [utf8.h:1334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-1334)

Источник: [utf8.h:286](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L286) · [utf8.h:287](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L287)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Репозиторий: utf8: utf8upr](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L287)


<a id="method-capi_6a51423fc7c61027"></a>
## `utf8uprcodepoint`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cp` | `utf8_int32_t` | Кодовая точка Unicode для сопоставления поддерживаемой форме нижнего либо верхнего регистра. † |

**Тип результата LMX:** `utf8_int32_t`.

```c
utf8_constexpr14 utf8_int32_t utf8uprcodepoint ( utf8_int32_t cp )
```

Если возможно, используйте верхний регистр кода.

**Нативный результат:** `utf8_int32_t`.

**Форма вызова [`utf8uprcodepoint`](../text.lm2#L12202):**

```lm2
text\utf8\utf8uprcodepoint(input_cp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [utf8.h:1514](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-1514)

Источник: [utf8.h:292](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L292) · [utf8.h:293](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L293)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Репозиторий: utf8: utf8uprcodepoint](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L293)


<a id="method-capi_35a450c3f204b811"></a>
## `utf8valid`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `@const_utf8_int8_t` | Символьные данные в кодировке UTF-8. † |

**Тип результата LMX:** `@utf8_nonnull_utf8_pure_utf8_int8_t`.

```c
utf8_constexpr14 utf8_nonnull utf8_pure utf8_int8_t * utf8valid ( const utf8_int8_t * str )
```

Возвращайте 0 в случае успеха или позицию недопустимого кода utf8 в случае неудачи.

**Нативный результат:** `utf8_nonnull utf8_pure utf8_int8_t *`.

**Форма вызова [`utf8valid`](../text.lm2#L12097):**

```lm2
text\utf8\utf8valid(input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [utf8.h:1043](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-1043)

Источник: [utf8.h:243](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L243) · [utf8.h:246](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L246)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Репозиторий: utf8: utf8valid](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L246)
