# documents:yxml — справка по методам

Закреплённая версия исходников: `66507906673b`. Лицензия: MIT.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени аргумента, его типу и контексту функции; источники приведены у соответствующей функции.

<a id="method-capi_23a6863cfadd7c26"></a>
## `yxml_eof`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@yxml_t` | Состояние потокового разборщика XML с текущими элементом, атрибутом, текстом и сведениями о вложенности. † |

**Тип результата LMX:** `yxml_ret_t`.

```c
yxml_ret_t yxml_eof ( yxml_t * )
```

Может вызываться после того, как в yxml_parse() был передан последний символ. Возвращает YXML_OK, если документ XML действителен, и YXML_EEOF в противном случае. Использование этой function на самом деле не обязательно, но ее можно использовать для обнаружения документов, которые заканчиваются неправильно. В частности, возвращается ошибка, когда документ XML не содержит (полный) корневой элемент или когда документ заканчивается в комментарии или инструкции обработки.

**Нативный результат:** `yxml_ret_t`.

**Форма вызова [`yxml_eof`](../document.lm2#L68797):**

```lm2
document\markup\yxml\yxml_eof(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [yxml.c:1053](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fyxml%2Fyxml.c&lang=ru#line-1053)

Источник: [yxml.h:137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/yxml/yxml.h#L137) · [yxml.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/yxml/yxml.h#L143) · [yxml.c:1053](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/yxml/yxml.c#L1053)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Репозиторий: yxml](https://g.blicky.net/yxml.git/)


<a id="method-capi_9ebfdf3b6695c6fa"></a>
## `yxml_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@yxml_t` | Состояние потокового разборщика XML с текущими элементом, атрибутом, текстом и сведениями о вложенности. † |
| `arg2` | `@` | Предоставленная вызывающим кодом рабочая память для имён вложенных элементов и атрибутов. † |
| `arg3` | `size_t` | Длина или размер данных, на которые ссылается `stack`. † |

```c
void yxml_init ( yxml_t * , void * , size_t )
```

**Нативный результат:** `void`.

**Форма вызова [`yxml_init`](../document.lm2#L68783):**

```lm2
document\markup\yxml\yxml_init(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [yxml.c:324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fyxml%2Fyxml.c&lang=ru#line-324)

Источник: [yxml.h:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/yxml/yxml.h#L131) · [yxml.c:324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/yxml/yxml.c#L324)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Репозиторий: yxml](https://g.blicky.net/yxml.git/)


<a id="method-capi_97192bcdb93d77e2"></a>
## `yxml_parse`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@yxml_t` | Состояние потокового разборщика XML с текущими элементом, атрибутом, текстом и сведениями о вложенности. † |
| `arg2` | `int` | Очередной входной байт, передаваемый потоковому разборщику XML. † |

**Тип результата LMX:** `yxml_ret_t`.

```c
yxml_ret_t yxml_parse ( yxml_t * , int )
```

**Нативный результат:** `yxml_ret_t`.

**Форма вызова [`yxml_parse`](../document.lm2#L68770):**

```lm2
document\markup\yxml\yxml_parse(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [yxml.c:335](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fyxml%2Fyxml.c&lang=ru#line-335)

Источник: [yxml.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/yxml/yxml.h#L134) · [yxml.c:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/yxml/yxml.c#L335)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Репозиторий: yxml](https://g.blicky.net/yxml.git/)


<a id="method-capi_0a12629201f8dfec"></a>
## `yxml_symlen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `@yxml_t` | Состояние потокового разборщика XML с текущими элементом, атрибутом, текстом и сведениями о вложенности. † |
| `s` | `const_char_ptr` | Строка имени в стеке разборщика, длина которой запрашивается. † |

**Тип результата LMX:** `size_t`.

```c
static inline size_t yxml_symlen ( yxml_t * x , const char * s )
```

Возвращает длину имени элемента (x->elem), имени атрибута (x->attr) или имени PI (x->pi). Эту function следует использовать только непосредственно после того, как token YXML_ELEMSTART, YXML_ATTRSTART  или YXML_PISTART (соответственно) были возвращены function yxml_parse(), вызов ее в любое другое время может не дать правильных результатов. Эту function также не следует использовать для string, отличных от x->elem, x->attr или x->pi.

**Нативный результат:** `size_t`.

**Форма вызова [`yxml_symlen`](../document.lm2#L68758):**

```lm2
document\markup\yxml\yxml_symlen(input_x input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [yxml.h:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fyxml%2Fyxml.h&lang=ru#line-156)

Источник: [yxml.h:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/yxml/yxml.h#L150) · [yxml.h:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/yxml/yxml.h#L156)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Репозиторий: yxml](https://g.blicky.net/yxml.git/)
