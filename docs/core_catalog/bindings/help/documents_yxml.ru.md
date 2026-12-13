# documents:yxml — справка по методам

Закреплённая версия исходников: `66507906673b`. Лицензия: MIT.

<a id="example"></a>
## Пример на LMX · `yxml_symlen`

Остановим разбор XML на событии открытия `<root>`. В `elementName` передадим указатель `elem` из этого события.

```lm2
RootNameLength:
    @document\markup\yxml\yxml_t: parser
    const: @char: elementName
    return: size_t
    run:
        return: document\markup\yxml\yxml_symlen(parser elementName)
```

Имя `root` занимает 4 байта. Измерить его нужно до того, как разборщик перейдёт к следующему событию.

[`yxml_symlen`](#method-capi_0a12629201f8dfec)

## Практические примеры

- [Читать события XML по одному байту](#scenario-data_yxml_stream)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_23a6863cfadd7c26"></a>
## `yxml_eof`

Может вызываться после того, как в yxml_parse() был передан последний символ. Возвращает YXML_OK, если документ XML действителен, и YXML_EEOF в противном случае. Использование этой function на самом деле не обязательно, но ее можно использовать для обнаружения документов, которые заканчиваются неправильно. В частности, возвращается ошибка, когда документ XML не содержит (полный) корневой элемент или когда документ заканчивается в комментарии или инструкции обработки.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@yxml_t` | Состояние потокового разборщика XML с текущими элементом, атрибутом, текстом и сведениями о вложенности. † |

**Тип результата LMX:** `yxml_ret_t`.

```c
yxml_ret_t yxml_eof ( yxml_t * )
```

**Нативный результат:** `yxml_ret_t`.

**Форма вызова [`yxml_eof`](../document.lm2#L69626):**

```lm2
document\markup\yxml\yxml_eof(input_arg1)
```

**Реализация C:** [yxml.c:1053](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fyxml%2Fyxml.c&lang=ru#line-1053)

Источник: [yxml.h:137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fyxml%2Fyxml.h&lang=ru#line-137) · [Адаптер LMX: document.lm2:69616](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-69616) · [yxml.h:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fyxml%2Fyxml.h&lang=ru#line-143) · [Адаптер LMX: document.lm2:69616](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-69616) · [yxml.c:1053](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fyxml%2Fyxml.c&lang=ru#line-1053)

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

**Форма вызова [`yxml_init`](../document.lm2#L69611):**

```lm2
document\markup\yxml\yxml_init(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [yxml.c:324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fyxml%2Fyxml.c&lang=ru#line-324)

Источник: [yxml.h:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fyxml%2Fyxml.h&lang=ru#line-131) · [Адаптер LMX: document.lm2:69602](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-69602) · [yxml.c:324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fyxml%2Fyxml.c&lang=ru#line-324)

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

**Форма вызова [`yxml_parse`](../document.lm2#L69597):**

```lm2
document\markup\yxml\yxml_parse(input_arg1 input_arg2)
```

**Реализация C:** [yxml.c:335](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fyxml%2Fyxml.c&lang=ru#line-335)

Источник: [yxml.h:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fyxml%2Fyxml.h&lang=ru#line-134) · [Адаптер LMX: document.lm2:69589](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-69589) · [yxml.c:335](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fyxml%2Fyxml.c&lang=ru#line-335)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Репозиторий: yxml](https://g.blicky.net/yxml.git/)

<a id="scenario-data_yxml_stream"></a>
**Читать события XML по одному байту**

Передадим XML последовательно и посчитаем события открытия и закрытия элементов. После последнего байта явно проверим завершённость документа, затем тем же парсером проверим ошибочное закрытие тега.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/document.lm2"
include: "../bindings/extensions/yxml.lm2"

YxmlStream:
    return: int
    run:
        []char: inputBytes := "<shelf><book/><book/></shelf>\0"
        const: @char: input := @inputBytes[0]
        []char: invalidBytes := "<a></b>\0"
        const: @char: invalid := @invalidBytes[0]
        @char: stack := Standard\malloc(512)
        document\markup\yxml\yxml_t: parser
        document\markup\yxml\yxml_ret_t: event
        int:
            starts := 0
            ends := 0
            rejected := 0
        size_t: i := 0
        Standard\assert(stack != 0)
        document\markup\yxml_init(@parser, stack, 512)
        while: input[i] != 0
            event := document\markup\yxml_parse(@parser, input[i])
            Standard\assert(event >= 0)
            if: event = YxmlNative\YXML_ELEMSTART()
                starts := starts + 1
            if: event = YxmlNative\YXML_ELEMEND()
                ends := ends + 1
            i := i + 1
        Standard\assert(document\markup\yxml_eof(@parser) = YxmlNative\YXML_OK())
        Standard\assert(starts = 3 && ends = 3)
        document\markup\yxml_init(@parser, stack, 512)
        i := 0
        while: invalid[i] != 0
            event := document\markup\yxml_parse(@parser, invalid[i])
            if: event < 0
                rejected := 1
                break
            i := i + 1
        Standard\assert(rejected)
        Standard\free(stack)
        Standard\puts("elements: 3, malformed XML rejected")
        return: 0
```

Для shelf с двумя пустыми book получаем по три открытия и закрытия. Строка `<a></b>` отвергается; рабочий стек освобождаем после обоих разборов.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_yxml_stream.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_yxml_stream.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_0a12629201f8dfec"></a>
## `yxml_symlen`

Возвращает длину имени элемента (x->elem), имени атрибута (x->attr) или имени PI (x->pi). Эту function следует использовать только непосредственно после того, как token YXML_ELEMSTART, YXML_ATTRSTART  или YXML_PISTART (соответственно) были возвращены function yxml_parse(), вызов ее в любое другое время может не дать правильных результатов. Эту function также не следует использовать для string, отличных от x->elem, x->attr или x->pi.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `@yxml_t` | Состояние потокового разборщика XML с текущими элементом, атрибутом, текстом и сведениями о вложенности. † |
| `s` | `const: @char` | Строка имени в стеке разборщика, длина которой запрашивается. † |

**Тип результата LMX:** `size_t`.

```c
static inline size_t yxml_symlen ( yxml_t * x , const char * s )
```

**Нативный результат:** `size_t`.

**Форма вызова [`yxml_symlen`](../document.lm2#L69584):**

```lm2
document\markup\yxml\yxml_symlen(input_x input_s)
```

**Реализация в заголовке:** [yxml.h:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fyxml%2Fyxml.h&lang=ru#line-156) · [Адаптер LMX: document.lm2:69574](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-69574)

Источник: [yxml.h:150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fyxml%2Fyxml.h&lang=ru#line-150) · [Адаптер LMX: document.lm2:69574](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-69574) · [yxml.h:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fyxml%2Fyxml.h&lang=ru#line-156) · [Адаптер LMX: document.lm2:69574](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-69574)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Репозиторий: yxml](https://g.blicky.net/yxml.git/)
