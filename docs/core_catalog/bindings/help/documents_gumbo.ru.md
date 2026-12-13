# documents:gumbo — справка по методам

Закреплённая версия исходников: `v0.10.1`. Лицензия: Apache-2.0.

<a id="example"></a>
## Пример на LMX · `gumbo_string_equals`

Два фрагмента текста хранятся по разным адресам. Оба содержат три байта `abc`. В каждом описании `GumboStringPiece` укажем длину 3.

```lm2
SameText:
    const: @document\markup\gumbo\GumboStringPiece: first
    const: @document\markup\gumbo\GumboStringPiece: second
    return: native_bool
    run:
        return: document\markup\gumbo\gumbo_string_equals(first second)
```

Сравнение возвращает истину, поскольку совпадают длина и содержимое фрагментов.

[`gumbo_string_equals`](#method-capi_cafcbfab56552dae)

## Практические примеры

- [Получить атрибут из восстановленного HTML](#scenario-more_data_gumbo_html)

## Примеры вызовов

[`gumbo_tag_enum`](#worked-capi_1e16ec3fea535930)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_be734616003b04fd"></a>
## `gumbo_destroy_output`

Освободите memory, используемую для дерева разбора и ошибок синтаксического анализа.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `options` | `const: @GumboOptions` | Настройки разборщика HTML, включая согласованные обработчики памяти для создания и уничтожения. † |
| `output` | `@GumboOutput` | Результат HTML-разборщика с деревом документа и сообщёнными ошибками. † |

```c
void gumbo_destroy_output ( const GumboOptions * options , GumboOutput * output )
```

**Нативный результат:** `void`.

**Фрагмент исходного примера:**

```c
  read_file(fp, &input, &input_length);
  GumboOutput* output = gumbo_parse_with_options(
      &kGumboDefaultOptions, input, input_length);
  const char* title = find_title(output->root);
  printf("%s\n", title);
  gumbo_destroy_output(&kGumboDefaultOptions, output);
  free(input);
}
```

Передайте исходный файл HTML. Лицензия примера — Apache-2.0.

**Форма вызова [`gumbo_destroy_output`](../document.lm2#L68619):**

```lm2
document\markup\gumbo\gumbo_destroy_output(input_options input_output)
```

**Реализация C:** [parser.c:4177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fparser.c&lang=ru#line-4177)

Источник: [gumbo.h:664](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fgumbo.h&lang=ru#line-664) · [Адаптер LMX: document.lm2:68611](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68611) · [gumbo.h:665](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fgumbo.h&lang=ru#line-665) · [Адаптер LMX: document.lm2:68611](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68611) · [get_title.c:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fgumbo%2Fexamples%2Fget_title.c&lang=ru#line-91)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Исходник C: gumbo.h:665 (gumbo: gumbo_destroy_output)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fgumbo.h&lang=ru#line-665) · [Адаптер LMX: document.lm2:68611](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68611)


<a id="method-capi_ae6679635bb5e163"></a>
## `gumbo_get_attribute`

Учитывая вектор GumboAttributes, найдите тот, который имеет указанное имя, и верните его или NULL, если такого атрибута не существует. При этом используется совпадение без учета регистра, поскольку HTML не учитывает регистр.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `attrs` | `const: @GumboVector` | Вектор указателей атрибутов просматриваемого элемента HTML. † |
| `name` | `const: @char` | Имя искомого атрибута HTML. † |

**Тип результата LMX:** `@GumboAttribute`.

```c
GumboAttribute * gumbo_get_attribute ( const GumboVector * attrs , const char * name )
```

**Нативный результат:** `GumboAttribute *`.

**Форма вызова [`gumbo_get_attribute`](../document.lm2#L68633):**

```lm2
document\markup\gumbo\gumbo_get_attribute(input_attrs input_name)
```

**Реализация C:** [attribute.c:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fattribute.c&lang=ru#line-28)

Источник: [gumbo.h:280](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fgumbo.h&lang=ru#line-280) · [Адаптер LMX: document.lm2:68624](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68624) · [gumbo.h:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fgumbo.h&lang=ru#line-285) · [Адаптер LMX: document.lm2:68624](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68624)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Исходник C: gumbo.h:285 (gumbo: gumbo_get_attribute)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fgumbo.h&lang=ru#line-285) · [Адаптер LMX: document.lm2:68624](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68624)


<a id="method-capi_dd70a688154d68a9"></a>
## `gumbo_normalize_svg_tagname`

Исправляет регистр элементов SVG, которые не все написаны строчными буквами. http://www.whatwg.org/specs/web-apps/current-work/multipage/tree-construction.html#parsing-main-inforeign Это не делается во время анализа, поскольку нет места для хранения измененного имени тега. tag_name — это перечисление (которое будет TAG_UNKNOWN для большинства тегов SVG без специальной обработки), а original_tag_name — pointer на исходный buffer. Вместо этого мы предоставляем эту вспомогательную function, которую клиенты могут использовать для переименования тегов SVG по мере необходимости.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tagname` | `const: @GumboStringPiece` | Исходный ограниченный текст имени тега SVG для приведения к каноническому регистру. † |

**Тип результата LMX:** `const: @char`.

```c
const char * gumbo_normalize_svg_tagname ( const GumboStringPiece * tagname )
```

**Нативный результат:** `const char *`.

**Форма вызова [`gumbo_normalize_svg_tagname`](../document.lm2#L68680):**

```lm2
document\markup\gumbo\gumbo_normalize_svg_tagname(input_tagname)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Исправляет регистр элементов SVG, которые не все написаны строчными буквами. http://www.whatwg.org/specs/web-apps/current-work/multipage/tree-construction.html#parsing-main-inforeign Это не делается во время анализа, поскольку нет места для хранения измененного имени тега. tag_name — это перечисление (которое будет TAG_UNKNOWN для большинства тегов SVG без специальной обработки), а original_tag_name — pointer на исходный buffer. Вместо этого мы предоставляем эту вспомогательную function, которую клиенты могут использовать для переименования тегов SVG по мере необходимости.

Возвращает тэг SVG с нормализацией регистра, если найдена замена, или NULL, если нормализация не требуется. return value — это статические данные, принадлежащие библиотеке.

</details>

**Реализация C:** [parser.c:1671](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fparser.c&lang=ru#line-1671)

Источник: [gumbo.h:186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fgumbo.h&lang=ru#line-186) · [Адаптер LMX: document.lm2:68670](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68670) · [gumbo.h:198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fgumbo.h&lang=ru#line-198) · [Адаптер LMX: document.lm2:68670](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68670)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Исходник C: gumbo.h:198 (gumbo: gumbo_normalize_svg_tagname)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fgumbo.h&lang=ru#line-198) · [Адаптер LMX: document.lm2:68670](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68670)


<a id="method-capi_0e1e4b31c44256f7"></a>
## `gumbo_normalized_tagname`

Возвращает нормализованное имя тега (обычно в нижнем регистре, за исключением внешнего контента) для перечисления GumboTag. return value — это статические данные, принадлежащие библиотеке.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tag` | `GumboTag` | Перечисление распознанного тега HTML, каноническое имя которого запрашивается. † |

**Тип результата LMX:** `const: @char`.

```c
const char * gumbo_normalized_tagname ( GumboTag tag )
```

**Нативный результат:** `const char *`.

**Форма вызова [`gumbo_normalized_tagname`](../document.lm2#L68531):**

```lm2
document\markup\gumbo\gumbo_normalized_tagname(input_tag)
```

**Реализация C:** [tag.c:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Ftag.c&lang=ru#line-35)

Источник: [gumbo.h:167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fgumbo.h&lang=ru#line-167) · [Адаптер LMX: document.lm2:68524](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68524) · [gumbo.h:172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fgumbo.h&lang=ru#line-172) · [Адаптер LMX: document.lm2:68524](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68524)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Исходник C: gumbo.h:172 (gumbo: gumbo_normalized_tagname)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fgumbo.h&lang=ru#line-172) · [Адаптер LMX: document.lm2:68524](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68524)


<a id="method-capi_c9ebbb232ddc24bc"></a>
## `gumbo_parse`

Анализирует buffer текста UTF8 в дерево разбора GumboNode. buffer должен существовать по крайней мере столько же, сколько дерево синтаксического анализа, поскольку некоторые field (например, original_text) указывают непосредственно на исходный buffer.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `const: @char` | Входной текст HTML для разбора в дерево документа. † |

**Тип результата LMX:** `@GumboOutput`.

```c
GumboOutput * gumbo_parse ( const char * buffer )
```

**Нативный результат:** `GumboOutput *`.

**Форма вызова [`gumbo_parse`](../document.lm2#L68553):**

```lm2
document\markup\gumbo\gumbo_parse(input_buffer)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Это не поддерживает buffer длиной более 4 гигабайт.

</details>

**Реализация C:** [parser.c:4066](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fparser.c&lang=ru#line-4066)

Источник: [gumbo.h:648](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fgumbo.h&lang=ru#line-648) · [Адаптер LMX: document.lm2:68546](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68546) · [gumbo.h:655](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fgumbo.h&lang=ru#line-655) · [Адаптер LMX: document.lm2:68546](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68546)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Исходник C: gumbo.h:655 (gumbo: gumbo_parse)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fgumbo.h&lang=ru#line-655) · [Адаптер LMX: document.lm2:68546](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68546)

<a id="scenario-more_data_gumbo_html"></a>
**Получить атрибут из восстановленного HTML**

Разберём HTML без явно написанных html и body. Gumbo добавляет эти элементы по правилам HTML, а затем позволяет читать атрибуты полученного дерева.

```lm3
include: "../bindings/document.lm2"
include: "../bindings/standard.lm2"
include: "../bindings/extensions/documents_gumbo.lm2"

GumboHtml:
    return: int
    run:
        @document\markup\gumbo\GumboOutput: output := document\markup\gumbo_parse("<p id='notice'>A&amp;B</p>")
        Standard\assert(output != 0 && output\root\v\element\tag = GumboNative\GUMBO_TAG_HTML())
        @GumboNative\Node: body := (cast: (@GumboNative\Node) output\root\v\element\children\data[1])
        @GumboNative\Node: paragraph := (cast: (@GumboNative\Node) body\v\element\children\data[0])
        @GumboNative\Node: text := (cast: (@GumboNative\Node) paragraph\v\element\children\data[0])
        Standard\assert(body\v\element\tag = GumboNative\GUMBO_TAG_BODY() && paragraph\v\element\tag = GumboNative\GUMBO_TAG_P())
        @document\markup\gumbo\GumboAttribute: id := document\markup\gumbo_get_attribute(@paragraph\v\element\attributes, "id")
        Standard\assert(id != 0 && Standard\strcmp(id\value, "notice") = 0)
        Standard\assert(text\type = GumboNative\GUMBO_NODE_TEXT() && Standard\strcmp(text\v\text\text, "A&B") = 0)
        document\markup\gumbo_destroy_output(GumboNative\defaultOptions(), output)
        Standard\puts("paragraph notice: A&B")
        return: 0
```

Найдём абзац, проверим id=notice и текст A&B после раскрытия &amp;. Выходное дерево и все принадлежащие ему строки освобождаются вместе.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_gumbo_html.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_gumbo_html.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_53d532c4109be566"></a>
## `gumbo_parse_with_options`

Расширенная версия gumbo_parse, которая принимает явную structure параметров, buffer и длину.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `options` | `const: @GumboOptions` | Настройки разборщика HTML, включая согласованные обработчики памяти для создания и уничтожения. † |
| `buffer` | `const: @char` | Входной текст HTML для разбора в дерево документа. † |
| `buffer_length` | `size_t` | Длина или размер данных, на которые ссылается `buffer`. † |

**Тип результата LMX:** `@GumboOutput`.

```c
GumboOutput * gumbo_parse_with_options ( const GumboOptions * options , const char * buffer , size_t buffer_length )
```

**Нативный результат:** `GumboOutput *`.

**Фрагмент исходного примера:**

```c
  }

  char* input;
  int input_length;
  read_file(fp, &input, &input_length);
  GumboOutput* output = gumbo_parse_with_options(
      &kGumboDefaultOptions, input, input_length);
  const char* title = find_title(output->root);
  printf("%s\n", title);
  gumbo_destroy_output(&kGumboDefaultOptions, output);
  free(input);
}
```

Передайте исходный файл HTML. Лицензия примера — Apache-2.0.

**Форма вызова [`gumbo_parse_with_options`](../document.lm2#L68606):**

```lm2
document\markup\gumbo\gumbo_parse_with_options(input_options input_buffer input_buffer_length)
```

**Реализация C:** [parser.c:4071](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fparser.c&lang=ru#line-4071)

Источник: [gumbo.h:657](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fgumbo.h&lang=ru#line-657) · [Адаптер LMX: document.lm2:68595](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68595) · [gumbo.h:661](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fgumbo.h&lang=ru#line-661) · [Адаптер LMX: document.lm2:68595](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68595) · [get_title.c:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fgumbo%2Fexamples%2Fget_title.c&lang=ru#line-87)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Исходник C: gumbo.h:661 (gumbo: gumbo_parse_with_options)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fgumbo.h&lang=ru#line-661) · [Адаптер LMX: document.lm2:68595](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68595)


<a id="method-capi_cafcbfab56552dae"></a>
## `gumbo_string_equals`

Сравнивает два GumboStringPieces и возвращает true, если они равны, или false в противном случае.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str1` | `const: @GumboStringPiece` | Один из двух ограниченных строковых фрагментов, сравниваемых на равенство. † |
| `str2` | `const: @GumboStringPiece` | Один из двух ограниченных строковых фрагментов, сравниваемых на равенство. † |

**Тип результата LMX:** `native_bool`.

```c
bool gumbo_string_equals ( const GumboStringPiece * str1 , const GumboStringPiece * str2 )
```

**Нативный результат:** `bool`.

**Форма вызова [`gumbo_string_equals`](../document.lm2#L68659):**

```lm2
document\markup\gumbo\gumbo_string_equals(input_str1 input_str2)
```

**Реализация C:** [string_piece.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fstring_piece.c&lang=ru#line-30)

Источник: [gumbo.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fgumbo.h&lang=ru#line-99) · [Адаптер LMX: document.lm2:68651](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68651) · [gumbo.h:103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fgumbo.h&lang=ru#line-103) · [Адаптер LMX: document.lm2:68651](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68651)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Исходник C: gumbo.h:103 (gumbo: gumbo_string_equals)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fgumbo.h&lang=ru#line-103) · [Адаптер LMX: document.lm2:68651](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68651)


<a id="method-capi_b28737df7f011191"></a>
## `gumbo_string_equals_ignore_case`

Сравнивает два GumboStringPieces, игнорируя регистр, и возвращает true, если они равны, или false в противном случае.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str1` | `const: @GumboStringPiece` | Один из двух ограниченных строковых фрагментов, сравниваемых на равенство. † |
| `str2` | `const: @GumboStringPiece` | Один из двух ограниченных строковых фрагментов, сравниваемых на равенство. † |

**Тип результата LMX:** `native_bool`.

```c
bool gumbo_string_equals_ignore_case ( const GumboStringPiece * str1 , const GumboStringPiece * str2 )
```

**Нативный результат:** `bool`.

**Форма вызова [`gumbo_string_equals_ignore_case`](../document.lm2#L68666):**

```lm2
document\markup\gumbo\gumbo_string_equals_ignore_case(input_str1 input_str2)
```

**Реализация C:** [string_piece.c:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fstring_piece.c&lang=ru#line-36)

Источник: [gumbo.h:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fgumbo.h&lang=ru#line-106) · [Адаптер LMX: document.lm2:68651](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68651) · [gumbo.h:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fgumbo.h&lang=ru#line-110) · [Адаптер LMX: document.lm2:68651](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68651)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Исходник C: gumbo.h:110 (gumbo: gumbo_string_equals_ignore_case)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fgumbo.h&lang=ru#line-110) · [Адаптер LMX: document.lm2:68651](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68651)


<a id="method-capi_1e16ec3fea535930"></a>
## `gumbo_tag_enum`

Преобразует string имени тега (которая может быть в верхнем или смешанном регистре) в перечисление тегов. Версия `tag` предполагает, что `tagname` будет завершаться NULL.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tagname` | `const: @char` | Текст имени тега для сопоставления перечислению распознанного тега HTML. † |

**Тип результата LMX:** `GumboTag`.

```c
GumboTag gumbo_tag_enum ( const char * tagname )
```

**Нативный результат:** `GumboTag`.

**Форма вызова [`gumbo_tag_enum`](../document.lm2#L68564):**

```lm2
document\markup\gumbo\gumbo_tag_enum(input_tagname)
```

<a id="worked-capi_1e16ec3fea535930"></a>
**Пример на LMX · `gumbo_tag_enum`**

Соберём входные данные для `gumbo_tag_enum` в одном описании метода.

```lm2
ReadGumboTagEnum:
    const: @char: tagname
    return: document\markup\gumbo\GumboTag
    run:
        return: document\markup\gumbo\gumbo_tag_enum(tagname)
```

При вызове `run` получим значение типа `GumboTag`. Его можно передать следующему методу с таким же типом входа.

**Реализация C:** [tag.c:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Ftag.c&lang=ru#line-93)

Источник: [gumbo.h:200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fgumbo.h&lang=ru#line-200) · [Адаптер LMX: document.lm2:68557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68557) · [gumbo.h:204](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fgumbo.h&lang=ru#line-204) · [Адаптер LMX: document.lm2:68557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68557)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Исходник C: gumbo.h:204 (gumbo: gumbo_tag_enum)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fgumbo.h&lang=ru#line-204) · [Адаптер LMX: document.lm2:68557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68557)


<a id="method-capi_7888b70b8f37675f"></a>
## `gumbo_tag_from_original_text`

Извлекает имя тега из field original_text элемента или token, удаляя символы </> и атрибуты и соответствующим образом корректируя переданный GumboStringPiece. Имя тега указано в исходном регистре и использует общий buffer с исходным текстом, чтобы упростить управление memory. Поведение не определено, если передается фрагмент string, который не представляет тег HTML (<tagname> или </tagname>). Если фрагмент string полностью пуст (pointer данных NULL), то эта function успешно завершится как недействующая.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `text` | `@GumboStringPiece` | Входной и выходной диапазон источника, сужаемый от исходной разметки до имени тега. † |

```c
void gumbo_tag_from_original_text ( GumboStringPiece * text )
```

**Нативный результат:** `void`.

**Форма вызова [`gumbo_tag_from_original_text`](../document.lm2#L68646):**

```lm2
document\markup\gumbo\gumbo_tag_from_original_text(input_text)
```

**Реализация C:** [tag.c:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Ftag.c&lang=ru#line-40)

Источник: [gumbo.h:174](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fgumbo.h&lang=ru#line-174) · [Адаптер LMX: document.lm2:68638](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68638) · [gumbo.h:184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fgumbo.h&lang=ru#line-184) · [Адаптер LMX: document.lm2:68638](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68638)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Исходник C: gumbo.h:184 (gumbo: gumbo_tag_from_original_text)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fgumbo.h&lang=ru#line-184) · [Адаптер LMX: document.lm2:68638](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68638)


<a id="method-capi_b63b50c074d02711"></a>
## `gumbo_tagn_enum`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tagname` | `const: @char` | Текст имени тега для сопоставления перечислению распознанного тега HTML. † |
| `length` | `uint` | Длина имени тега в байтах. † |

**Тип результата LMX:** `GumboTag`.

```c
GumboTag gumbo_tagn_enum ( const char * tagname , unsigned int length )
```

**Нативный результат:** `GumboTag`.

**Форма вызова [`gumbo_tagn_enum`](../document.lm2#L68576):**

```lm2
document\markup\gumbo\gumbo_tagn_enum(input_tagname input_length)
```

**Реализация C:** [tag.c:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Ftag.c&lang=ru#line-80)

Источник: [gumbo.h:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fgumbo.h&lang=ru#line-205) · [Адаптер LMX: document.lm2:68569](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68569)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Исходник C: gumbo.h:205 (gumbo: gumbo_tagn_enum)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fgumbo.h&lang=ru#line-205) · [Адаптер LMX: document.lm2:68569](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68569)


<a id="method-capi_2671948aec07e0bd"></a>
## `gumbo_vector_index_of`

Возвращает первый index, по которому элемент появляется в этом векторе (проверка на равенство pointer), или -1, если он никогда не появляется.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `vector` | `@GumboVector` | Вектор указателей, в котором ищется адрес элемента. † |
| `element` | `const: @` | Адрес элемента для поиска по равенству указателей. † |

**Тип результата LMX:** `int`.

```c
int gumbo_vector_index_of ( GumboVector * vector , const void * element )
```

**Нативный результат:** `int`.

**Форма вызова [`gumbo_vector_index_of`](../document.lm2#L68590):**

```lm2
document\markup\gumbo\gumbo_vector_index_of(input_vector input_element)
```

**Реализация C:** [vector.c:85](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fvector.c&lang=ru#line-85)

Источник: [gumbo.h:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fgumbo.h&lang=ru#line-138) · [Адаптер LMX: document.lm2:68581](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68581) · [gumbo.h:142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fgumbo.h&lang=ru#line-142) · [Адаптер LMX: document.lm2:68581](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68581)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Исходник C: gumbo.h:142 (gumbo: gumbo_vector_index_of)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgumbo%2Fsrc%2Fgumbo.h&lang=ru#line-142) · [Адаптер LMX: document.lm2:68581](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-68581)
