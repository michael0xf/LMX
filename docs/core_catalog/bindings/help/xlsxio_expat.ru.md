# xlsxio:expat — справка по методам

Закреплённая версия исходников: `2.11.0`. Лицензия: MIT (библиотека); для файлов CMake авторы указывают лицензию KDE BSD для системы сборки.

<a id="example"></a>
## Пример на LMX · `XML_GetCurrentLineNumber64`

В XML запишем `<root>`, `<item/>` и `</root>` на трёх строках без переноса после последней. Запросим позицию Expat по окончании разбора.

```lm2
XmlLine:
    parser :document\markup\expat\XML_Parser
    return: uint64_t
    run:
        return: document\markup\expat\XML_GetCurrentLineNumber64(parser)
```

Нумерация начинается с единицы. После закрывающего тега текущей остаётся строка 3.

[`XML_GetCurrentLineNumber64`](#method-capi_34b7ef32abb4b031)

## Практические примеры

- [Читать XML событиями Expat](#scenario-more_data_expat_events)

## Примеры вызовов

[`XML_GetCurrentByteCount64`](#worked-capi_fa19884b4c447a37) · [`XML_GetSpecifiedAttributeCount`](#worked-capi_7ecae66ef4559ba7) · [`XML_SetHashSalt16Bytes`](#worked-capi_b6cc821d0286eb16)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_5e236de9a4cbdf48"></a>
## `XML_DefaultCurrent`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Экземпляр XML-разборщика с состоянием разбора и зарегистрированными обработчиками. † |

```c
XMLPARSEAPI ( void ) XML_DefaultCurrent ( XML_Parser parser )
```

**Нативный результат:** `void`.

**Форма вызова [`XML_DefaultCurrent`](../document.lm2#L66566):**

```lm2
document\markup\expat\XML_DefaultCurrent(input_parser)
```

**Реализация C:** [xmlparse.c:3119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-3119)

Источник: [expat.h:685](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-685) · [Адаптер LMX: document.lm2:66562](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66562)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_47aa5b7890ac2eb4"></a>
## `XML_ErrorString`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `code` | `enum_XML_Error` | Код ошибки разбора Expat, для которого запрашивается поясняющий текст. † |

**Тип результата LMX:** `const: @XML_LChar`.

```c
XMLPARSEAPI ( const XML_LChar * ) XML_ErrorString ( enum XML_Error code )
```

**Нативный результат:** `const XML_LChar *`.

**Фрагмент исходного примера:**

```c
  done = feof(stdin) ? XML_TRUE : XML_FALSE;

  if (XML_ParseBuffer64(parser, len, done) == XML_STATUS_ERROR) {
    fprintf(stderr, "Parse error at line %" PRIu64 ":\n%" XML_FMT_STR "\n",
            XML_GetCurrentLineNumber64(parser),
            XML_ErrorString(XML_GetErrorCode(parser)));
    XML_ParserFree(parser);
    return 1;
  }
} while (! done);

XML_ParserFree(parser);
return 0;
```

Передайте XML через стандартный ввод. Лицензия примера — MIT (library); upstream-declared KDE BSD buildsystem license for CMake files.

**Форма вызова [`XML_ErrorString`](../document.lm2#L66586):**

```lm2
document\markup\expat\XML_ErrorString(input_code)
```

**Реализация C:** [xmlparse.c:3134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-3134)

Источник: [expat.h:1035](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-1035) · [Адаптер LMX: document.lm2:66581](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66581) · [elements.c:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fexpat%2Fexamples%2Felements.c&lang=ru#line-110)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_580f9c57f65d092f"></a>
## `XML_ExpatVersion`

### Аргументы

Без аргументов.

**Тип результата LMX:** `const: @XML_LChar`.

```c
XMLPARSEAPI ( const XML_LChar * ) XML_ExpatVersion ( void )
```

**Нативный результат:** `const XML_LChar *`.

**Форма вызова [`XML_ExpatVersion`](../document.lm2#L67340):**

```lm2
document\markup\expat\XML_ExpatVersion()
```

**Реализация C:** [xmlparse.c:3242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-3242)

Источник: [expat.h:1039](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-1039) · [Адаптер LMX: document.lm2:67335](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67335)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_0206c199f66d1c0f"></a>
## `XML_ExpatVersionInfo`

### Аргументы

Без аргументов.

**Тип результата LMX:** `XML_Expat_Version`.

```c
XMLPARSEAPI ( XML_Expat_Version ) XML_ExpatVersionInfo ( void )
```

**Нативный результат:** `XML_Expat_Version`.

**Форма вызова [`XML_ExpatVersionInfo`](../document.lm2#L67324):**

```lm2
document\markup\expat\XML_ExpatVersionInfo()
```

**Реализация C:** [xmlparse.c:3261](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-3261)

Источник: [expat.h:1051](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-1051) · [Адаптер LMX: document.lm2:67319](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67319)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_c0746902cd2ae0dd"></a>
## `XML_ExternalEntityParserCreate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Экземпляр XML-разборщика с состоянием разбора и зарегистрированными обработчиками. † |
| `context` | `const: @XML_Char` | Контекст ссылки на сущность из обработчика внешней сущности, включая пространства имён и открытые сущности. † |
| `encoding` | `const: @XML_Char` | Явное имя кодирования входных символов либо ноль для определения кодирования XML там, где это разрешено. † |

**Тип результата LMX:** `XML_Parser`.

```c
XMLPARSEAPI ( XML_Parser ) XML_ExternalEntityParserCreate ( XML_Parser parser , const XML_Char * context , const XML_Char * encoding )
```

**Нативный результат:** `XML_Parser`.

**Форма вызова [`XML_ExternalEntityParserCreate`](../document.lm2#L67225):**

```lm2
document\markup\expat\XML_ExternalEntityParserCreate(input_parser input_context input_encoding)
```

**Реализация C:** [xmlparse.c:1719](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-1719)

Источник: [expat.h:887](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-887) · [Адаптер LMX: document.lm2:67215](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67215)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_87474315b2bf15c3"></a>
## `XML_FreeContentModel`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Экземпляр XML-разборщика с состоянием разбора и зарегистрированными обработчиками. † |
| `model` | `@XML_Content` | Модель содержимого элемента, выделенная для обработчика объявления элемента, для освобождения. † |

```c
XMLPARSEAPI ( void ) XML_FreeContentModel ( XML_Parser parser , XML_Content * model )
```

**Нативный результат:** `void`.

**Фрагмент исходного примера:**

```c
static void XMLCALL
handleElementDeclaration(void *userData, const XML_Char *name,
                         XML_Content *model) {
  XML_Parser parser = userData;
  const bool success = dumpContentModel(name, model);
  XML_FreeContentModel(parser, model);
  if (! success) {
    XML_StopParser(parser, /* resumable= */ XML_FALSE);
  }
}

int
main(void) {
```

Передайте XML через стандартный ввод. Лицензия примера — MIT (library); upstream-declared KDE BSD buildsystem license for CMake files.

**Форма вызова [`XML_FreeContentModel`](../document.lm2#L67163):**

```lm2
document\markup\expat\XML_FreeContentModel(input_parser input_model)
```

**Реализация C:** [xmlparse.c:3078](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-3078)

Источник: [expat.h:1014](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-1014) · [Адаптер LMX: document.lm2:67157](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67157) · [element_declarations.c:183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fexpat%2Fexamples%2Felement_declarations.c&lang=ru#line-183)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_373d980f444c88ae"></a>
## `XML_GetBase`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Экземпляр XML-разборщика с состоянием разбора и зарегистрированными обработчиками. † |

**Тип результата LMX:** `const: @XML_Char`.

```c
XMLPARSEAPI ( const XML_Char * ) XML_GetBase ( XML_Parser parser )
```

**Нативный результат:** `const XML_Char *`.

**Форма вызова [`XML_GetBase`](../document.lm2#L66539):**

```lm2
document\markup\expat\XML_GetBase(input_parser)
```

**Реализация C:** [xmlparse.c:2040](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2040)

Источник: [expat.h:761](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-761) · [Адаптер LMX: document.lm2:66534](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66534)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_bb3ecd4e78be4eec"></a>
## `XML_GetBuffer`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Экземпляр XML-разборщика с состоянием разбора и зарегистрированными обработчиками. † |
| `len` | `int` | Минимальная доступная для записи вместимость в байтах для следующего входного фрагмента. † |

**Тип результата LMX:** `@`.

```c
XMLPARSEAPI ( void * ) XML_GetBuffer ( XML_Parser parser , int len )
```

**Нативный результат:** `void *`.

**Фрагмент исходного примера:**

```c

XML_SetUserData(parser, &depth);
XML_SetElementHandler(parser, startElement, endElement);

do {
  void *const buf = XML_GetBuffer(parser, BUFFER_SIZE);
  if (! buf) {
    fprintf(stderr, "Couldn't allocate memory for buffer\n");
    XML_ParserFree(parser);
    return 1;
  }

  const size_t len = fread(buf, 1, BUFFER_SIZE, stdin);
```

Передайте XML через стандартный ввод. Лицензия примера — MIT (library); upstream-declared KDE BSD buildsystem license for CMake files.

**Форма вызова [`XML_GetBuffer`](../document.lm2#L67108):**

```lm2
document\markup\expat\XML_GetBuffer(input_parser input_len)
```

**Реализация C:** [xmlparse.c:2725](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2725)

Источник: [expat.h:793](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-793) · [Адаптер LMX: document.lm2:67101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67101) · [elements.c:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fexpat%2Fexamples%2Felements.c&lang=ru#line-90)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_98c2d91e795620fc"></a>
## `XML_GetBuffer64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Экземпляр XML-разборщика с состоянием разбора и зарегистрированными обработчиками. † |
| `len` | `size_t` | Минимальная доступная для записи вместимость в байтах для следующего входного фрагмента. † |

**Тип результата LMX:** `@`.

```c
XMLPARSEAPI ( void * ) XML_GetBuffer64 ( XML_Parser parser , size_t len )
```

**Нативный результат:** `void *`.

**Форма вызова [`XML_GetBuffer64`](../document.lm2#L67251):**

```lm2
document\markup\expat\XML_GetBuffer64(input_parser input_len)
```

**Реализация C:** [xmlparse.c:2738](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2738)

Источник: [expat.h:797](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-797) · [Адаптер LMX: document.lm2:67244](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67244)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_3c8b73831a16ce0a"></a>
## `XML_GetCurrentByteCount`

устарел с Expat 2.9.0.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Экземпляр XML-разборщика с состоянием разбора и зарегистрированными обработчиками. † |

```c
XML_ATTR_DEPRECATED ( "please use XML_GetCurrentByteCount64 instead" ) XMLPARSEAPI ( int ) XML_GetCurrentByteCount ( XML_Parser parser )
```

**Нативный результат:** `XML_ATTR_DEPRECATED ( "please use XML_GetCurrentByteCount64 instead" ) int`.

**Форма вызова `XML_GetCurrentByteCount`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

**Реализация C:** [xmlparse.c:2971](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2971)

Источник: [xmlparse.c:2969](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2969) · [expat.h:987](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-987) · [Описание LMX: xlsxio_expat.lmx:76](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fxlsxio_expat.lmx&lang=ru#line-76)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_fa19884b4c447a37"></a>
## `XML_GetCurrentByteCount64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Экземпляр XML-разборщика с состоянием разбора и зарегистрированными обработчиками. † |

**Тип результата LMX:** `uint64_t`.

```c
XMLPARSEAPI ( uint64_t ) XML_GetCurrentByteCount64 ( XML_Parser parser )
```

**Нативный результат:** `uint64_t`.

**Форма вызова [`XML_GetCurrentByteCount64`](../document.lm2#L66548):**

```lm2
document\markup\expat\XML_GetCurrentByteCount64(input_parser)
```

<a id="worked-capi_fa19884b4c447a37"></a>
**Пример на LMX · `XML_GetCurrentByteCount64`**

Сравним результат `XML_GetCurrentByteCount64` с порогом 16, включая саму границу.

```lm2
measured :uint64_t document\markup\expat\XML_GetCurrentByteCount64(parser)
atLeast16 :int (measured >= 16)
```

При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

**Реализация C:** [xmlparse.c:2960](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2960)

Источник: [expat.h:989](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-989) · [Адаптер LMX: document.lm2:66543](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66543)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_2e5126f02e2cb4ea"></a>
## `XML_GetCurrentByteIndex`

устарел с Expat 2.9.0.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Экземпляр XML-разборщика с состоянием разбора и зарегистрированными обработчиками. † |

```c
XML_ATTR_DEPRECATED ( "please use XML_GetCurrentByteIndex64 instead" ) XMLPARSEAPI ( XML_Index ) XML_GetCurrentByteIndex ( XML_Parser parser )
```

**Нативный результат:** `XML_ATTR_DEPRECATED ( "please use XML_GetCurrentByteIndex64 instead" ) XML_Index`.

**Форма вызова `XML_GetCurrentByteIndex`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

**Реализация C:** [xmlparse.c:2950](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2950)

Источник: [xmlparse.c:2948](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2948) · [expat.h:979](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-979) · [Описание LMX: xlsxio_expat.lmx:78](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fxlsxio_expat.lmx&lang=ru#line-78)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_dd08d162f8255bfd"></a>
## `XML_GetCurrentByteIndex64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Экземпляр XML-разборщика с состоянием разбора и зарегистрированными обработчиками. † |

**Тип результата LMX:** `int64_t`.

```c
XMLPARSEAPI ( int64_t ) XML_GetCurrentByteIndex64 ( XML_Parser parser )
```

**Нативный результат:** `int64_t`.

**Форма вызова [`XML_GetCurrentByteIndex64`](../document.lm2#L66530):**

```lm2
document\markup\expat\XML_GetCurrentByteIndex64(input_parser)
```

**Реализация C:** [xmlparse.c:2938](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2938)

Источник: [expat.h:980](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-980) · [Адаптер LMX: document.lm2:66525](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66525)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_8f61b7318e3fdeca"></a>
## `XML_GetCurrentColumnNumber`

устарел с Expat 2.9.0.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Экземпляр XML-разборщика с состоянием разбора и зарегистрированными обработчиками. † |

```c
XML_ATTR_DEPRECATED ( "please use XML_GetCurrentColumnNumber64 instead" ) XMLPARSEAPI ( XML_Size ) XML_GetCurrentColumnNumber ( XML_Parser parser )
```

**Нативный результат:** `XML_ATTR_DEPRECATED ( "please use XML_GetCurrentColumnNumber64 instead" ) XML_Size`.

**Форма вызова `XML_GetCurrentColumnNumber`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

**Реализация C:** [xmlparse.c:3068](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-3068)

Источник: [xmlparse.c:3066](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-3066) · [expat.h:976](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-976) · [Описание LMX: xlsxio_expat.lmx:80](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fxlsxio_expat.lmx&lang=ru#line-80)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_c03f745c58a8484e"></a>
## `XML_GetCurrentColumnNumber64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Экземпляр XML-разборщика с состоянием разбора и зарегистрированными обработчиками. † |

**Тип результата LMX:** `uint64_t`.

```c
XMLPARSEAPI ( uint64_t ) XML_GetCurrentColumnNumber64 ( XML_Parser parser )
```

**Нативный результат:** `uint64_t`.

**Форма вызова [`XML_GetCurrentColumnNumber64`](../document.lm2#L66553):**

```lm2
document\markup\expat\XML_GetCurrentColumnNumber64(input_parser)
```

**Реализация C:** [xmlparse.c:3055](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-3055)

Источник: [expat.h:977](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-977) · [Адаптер LMX: document.lm2:66543](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66543)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_1ad544854b5b006b"></a>
## `XML_GetCurrentLineNumber`

устарел с Expat 2.9.0.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Экземпляр XML-разборщика с состоянием разбора и зарегистрированными обработчиками. † |

```c
XML_ATTR_DEPRECATED ( "please use XML_GetCurrentLineNumber64 instead" ) XMLPARSEAPI ( XML_Size ) XML_GetCurrentLineNumber ( XML_Parser parser )
```

**Нативный результат:** `XML_ATTR_DEPRECATED ( "please use XML_GetCurrentLineNumber64 instead" ) XML_Size`.

**Форма вызова `XML_GetCurrentLineNumber`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

**Реализация C:** [xmlparse.c:3045](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-3045)

Источник: [xmlparse.c:3043](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-3043) · [expat.h:973](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-973) · [Описание LMX: xlsxio_expat.lmx:82](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fxlsxio_expat.lmx&lang=ru#line-82)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_34b7ef32abb4b031"></a>
## `XML_GetCurrentLineNumber64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Экземпляр XML-разборщика с состоянием разбора и зарегистрированными обработчиками. † |

**Тип результата LMX:** `uint64_t`.

```c
XMLPARSEAPI ( uint64_t ) XML_GetCurrentLineNumber64 ( XML_Parser parser )
```

**Нативный результат:** `uint64_t`.

**Фрагмент исходного примера:**

```c

  done = feof(stdin) ? XML_TRUE : XML_FALSE;

  if (XML_ParseBuffer64(parser, len, done) == XML_STATUS_ERROR) {
    fprintf(stderr, "Parse error at line %" PRIu64 ":\n%" XML_FMT_STR "\n",
            XML_GetCurrentLineNumber64(parser),
            XML_ErrorString(XML_GetErrorCode(parser)));
    XML_ParserFree(parser);
    return 1;
  }
} while (! done);

XML_ParserFree(parser);
```

Передайте XML через стандартный ввод. Лицензия примера — MIT (library); upstream-declared KDE BSD buildsystem license for CMake files.

**Форма вызова [`XML_GetCurrentLineNumber64`](../document.lm2#L66558):**

```lm2
document\markup\expat\XML_GetCurrentLineNumber64(input_parser)
```

**Реализация C:** [xmlparse.c:3032](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-3032)

Источник: [expat.h:974](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-974) · [Адаптер LMX: document.lm2:66543](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66543) · [elements.c:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fexpat%2Fexamples%2Felements.c&lang=ru#line-109)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_73a8f7b613882994"></a>
## `XML_GetErrorCode`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Экземпляр XML-разборщика с состоянием разбора и зарегистрированными обработчиками. † |

**Тип результата LMX:** `enum_XML_Error`.

```c
XMLPARSEAPI ( enum XML_Error ) XML_GetErrorCode ( XML_Parser parser )
```

**Нативный результат:** `enum XML_Error`.

**Фрагмент исходного примера:**

```c
  done = feof(stdin) ? XML_TRUE : XML_FALSE;

  if (XML_ParseBuffer64(parser, len, done) == XML_STATUS_ERROR) {
    fprintf(stderr, "Parse error at line %" PRIu64 ":\n%" XML_FMT_STR "\n",
            XML_GetCurrentLineNumber64(parser),
            XML_ErrorString(XML_GetErrorCode(parser)));
    XML_ParserFree(parser);
    return 1;
  }
} while (! done);

XML_ParserFree(parser);
return 0;
```

Передайте XML через стандартный ввод. Лицензия примера — MIT (library); upstream-declared KDE BSD buildsystem license for CMake files.

**Форма вызова [`XML_GetErrorCode`](../document.lm2#L66498):**

```lm2
document\markup\expat\XML_GetErrorCode(input_parser)
```

**Реализация C:** [xmlparse.c:2931](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2931)

Источник: [expat.h:950](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-950) · [Адаптер LMX: document.lm2:66493](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66493) · [elements.c:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fexpat%2Fexamples%2Felements.c&lang=ru#line-110)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_11b025eec4a97283"></a>
## `XML_GetFeatureList`

### Аргументы

Без аргументов.

**Тип результата LMX:** `const: @XML_Feature`.

```c
XMLPARSEAPI ( const XML_Feature * ) XML_GetFeatureList ( void )
```

**Нативный результат:** `const XML_Feature *`.

**Форма вызова [`XML_GetFeatureList`](../document.lm2#L67332):**

```lm2
document\markup\expat\XML_GetFeatureList()
```

**Реализация C:** [xmlparse.c:3272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-3272)

Источник: [expat.h:1088](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-1088) · [Адаптер LMX: document.lm2:67327](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67327)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_85a480f05b1d394b"></a>
## `XML_GetIdAttributeIndex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Экземпляр XML-разборщика с состоянием разбора и зарегистрированными обработчиками. † |

**Тип результата LMX:** `int`.

```c
XMLPARSEAPI ( int ) XML_GetIdAttributeIndex ( XML_Parser parser )
```

**Нативный результат:** `int`.

**Форма вызова [`XML_GetIdAttributeIndex`](../document.lm2#L66516):**

```lm2
document\markup\expat\XML_GetIdAttributeIndex(input_parser)
```

**Реализация C:** [xmlparse.c:2054](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2054)

Источник: [expat.h:779](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-779) · [Адаптер LMX: document.lm2:66511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66511)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_bac70aff323f748c"></a>
## `XML_GetInputContext`

устарел с Expat 2.9.0.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Экземпляр XML-разборщика с состоянием разбора и зарегистрированными обработчиками. † |
| `offset` | `@int` | Принимает текущую позицию разбора как байтовое смещение внутри возвращённого буфера контекста. † |
| `size` | `@int` | Принимает полную длину доступного буфера входного контекста в байтах. † |

```c
XML_ATTR_DEPRECATED ( "please use XML_GetInputContext64 instead" ) XMLPARSEAPI ( const char * ) XML_GetInputContext ( XML_Parser parser , int * offset , int * size )
```

**Нативный результат:** `XML_ATTR_DEPRECATED ( "please use XML_GetInputContext64 instead" ) const char *`.

**Форма вызова `XML_GetInputContext`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

**Реализация C:** [xmlparse.c:3000](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-3000)

Источник: [xmlparse.c:2998](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2998) · [expat.h:1003](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-1003) · [Описание LMX: xlsxio_expat.lmx:90](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fxlsxio_expat.lmx&lang=ru#line-90)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_dd8288bf54fed455"></a>
## `XML_GetInputContext64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Экземпляр XML-разборщика с состоянием разбора и зарегистрированными обработчиками. † |
| `offset` | `@int64_t` | Принимает текущую позицию разбора как байтовое смещение внутри возвращённого буфера контекста. † |
| `size` | `@uint64_t` | Принимает полную длину доступного буфера входного контекста в байтах. † |

**Тип результата LMX:** `const: @char`.

```c
XMLPARSEAPI ( const char * ) XML_GetInputContext64 ( XML_Parser parser , int64_t * offset , uint64_t * size )
```

**Нативный результат:** `const char *`.

**Форма вызова [`XML_GetInputContext64`](../document.lm2#L67239):**

```lm2
document\markup\expat\XML_GetInputContext64(input_parser input_offset input_size)
```

**Реализация C:** [xmlparse.c:2979](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2979)

Источник: [expat.h:1005](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-1005) · [Адаптер LMX: document.lm2:67230](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67230)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_e4b7490eea144f01"></a>
## `XML_GetParsingStatus`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Экземпляр XML-разборщика с состоянием разбора и зарегистрированными обработчиками. † |
| `status` | `@XML_ParsingStatus` | Принимает активное, приостановленное либо завершённое состояние разборщика и признак последнего буфера. † |

```c
XMLPARSEAPI ( void ) XML_GetParsingStatus ( XML_Parser parser , XML_ParsingStatus * status )
```

**Нативный результат:** `void`.

**Форма вызова [`XML_GetParsingStatus`](../document.lm2#L67174):**

```lm2
document\markup\expat\XML_GetParsingStatus(input_parser input_status)
```

**Реализация C:** [xmlparse.c:2923](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2923)

Источник: [expat.h:868](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-868) · [Адаптер LMX: document.lm2:67168](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67168)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_714bed509313ae45"></a>
## `XML_GetPropertyBool`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Экземпляр XML-разборщика с состоянием разбора и зарегистрированными обработчиками. † |
| `property` | `enum_XML_Parser_Property` | Идентификатор свойства разборщика, тип значения которого должен соответствовать этой функции доступа. † |
| `value` | `@XML_Bool` | Принимает текущее значение выбранного свойства разборщика. † |

**Тип результата LMX:** `enum_XML_Prop_Error`.

```c
XMLPARSEAPI ( enum XML_Prop_Error ) XML_GetPropertyBool ( XML_Parser parser , enum XML_Parser_Property property , XML_Bool * value )
```

**Нативный результат:** `enum XML_Prop_Error`.

**Форма вызова [`XML_GetPropertyBool`](../document.lm2#L67025):**

```lm2
document\markup\expat\XML_GetPropertyBool(input_parser input_property input_value)
```

**Реализация C:** [xmlparse.c:3529](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-3529)

Источник: [expat.h:1107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-1107) · [Адаптер LMX: document.lm2:67016](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67016)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_10a19c4c3251c35f"></a>
## `XML_GetPropertyDouble`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Экземпляр XML-разборщика с состоянием разбора и зарегистрированными обработчиками. † |
| `property` | `enum_XML_Parser_Property` | Идентификатор свойства разборщика, тип значения которого должен соответствовать этой функции доступа. † |
| `value` | `@double` | Принимает текущее значение выбранного свойства разборщика. † |

**Тип результата LMX:** `enum_XML_Prop_Error`.

```c
XMLPARSEAPI ( enum XML_Prop_Error ) XML_GetPropertyDouble ( XML_Parser parser , enum XML_Parser_Property property , double * value )
```

**Нативный результат:** `enum XML_Prop_Error`.

**Форма вызова [`XML_GetPropertyDouble`](../document.lm2#L67039):**

```lm2
document\markup\expat\XML_GetPropertyDouble(input_parser input_property input_value)
```

**Реализация C:** [xmlparse.c:3556](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-3556)

Источник: [expat.h:1110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-1110) · [Адаптер LMX: document.lm2:67030](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67030)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_165a7bd9809470a1"></a>
## `XML_GetPropertyUInt64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Экземпляр XML-разборщика с состоянием разбора и зарегистрированными обработчиками. † |
| `property` | `enum_XML_Parser_Property` | Идентификатор свойства разборщика, тип значения которого должен соответствовать этой функции доступа. † |
| `value` | `@uint64_t` | Принимает текущее значение выбранного свойства разборщика. † |

**Тип результата LMX:** `enum_XML_Prop_Error`.

```c
XMLPARSEAPI ( enum XML_Prop_Error ) XML_GetPropertyUInt64 ( XML_Parser parser , enum XML_Parser_Property property , uint64_t * value )
```

**Нативный результат:** `enum XML_Prop_Error`.

**Форма вызова [`XML_GetPropertyUInt64`](../document.lm2#L67053):**

```lm2
document\markup\expat\XML_GetPropertyUInt64(input_parser input_property input_value)
```

**Реализация C:** [xmlparse.c:3585](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-3585)

Источник: [expat.h:1113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-1113) · [Адаптер LMX: document.lm2:67044](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67044)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_7ecae66ef4559ba7"></a>
## `XML_GetSpecifiedAttributeCount`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Экземпляр XML-разборщика с состоянием разбора и зарегистрированными обработчиками. † |

**Тип результата LMX:** `int`.

```c
XMLPARSEAPI ( int ) XML_GetSpecifiedAttributeCount ( XML_Parser parser )
```

**Нативный результат:** `int`.

**Форма вызова [`XML_GetSpecifiedAttributeCount`](../document.lm2#L66521):**

```lm2
document\markup\expat\XML_GetSpecifiedAttributeCount(input_parser)
```

<a id="worked-capi_7ecae66ef4559ba7"></a>
**Пример на LMX · `XML_GetSpecifiedAttributeCount`**

Сравним результат `XML_GetSpecifiedAttributeCount` с порогом 16, включая саму границу.

```lm2
int:
    measured := document\markup\expat\XML_GetSpecifiedAttributeCount(parser)
    atLeast16 := measured >= 16
```

При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

**Реализация C:** [xmlparse.c:2047](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2047)

Источник: [expat.h:770](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-770) · [Адаптер LMX: document.lm2:66511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66511)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_7704fc04908fea29"></a>
## `XML_MemFree`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Экземпляр XML-разборщика с состоянием разбора и зарегистрированными обработчиками. † |
| `ptr` | `@` | Существующее выделение, управляемое функциями памяти этого разборщика. † |

```c
XMLPARSEAPI ( void ) XML_MemFree ( XML_Parser parser , void * ptr )
```

**Нативный результат:** `void`.

**Форма вызова [`XML_MemFree`](../document.lm2#L67142):**

```lm2
document\markup\expat\XML_MemFree(input_parser input_ptr)
```

**Реализация C:** [xmlparse.c:3108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-3108)

Источник: [expat.h:1027](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-1027) · [Адаптер LMX: document.lm2:67136](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67136)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_d7a9b4b51bc49ae8"></a>
## `XML_MemMalloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Экземпляр XML-разборщика с состоянием разбора и зарегистрированными обработчиками. † |
| `size` | `size_t` | Требуемый размер выделения в байтах. † |

```c
XMLPARSEAPI ( void * ) XML_ATTR_MALLOC XML_ATTR_ALLOC_SIZE ( 2 ) XML_MemMalloc ( XML_Parser parser , size_t size )
```

**Нативный результат:** `void * XML_ATTR_MALLOC XML_ATTR_ALLOC_SIZE ( 2 )`.

**Форма вызова `XML_MemMalloc`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация C:** [xmlparse.c:3088](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-3088)

Источник: [expat.h:1020](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-1020) · [Описание LMX: xlsxio_expat.lmx:99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fxlsxio_expat.lmx&lang=ru#line-99)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_7bd378b9cde779d8"></a>
## `XML_MemRealloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Экземпляр XML-разборщика с состоянием разбора и зарегистрированными обработчиками. † |
| `ptr` | `@` | Существующее выделение, управляемое функциями памяти этого разборщика. † |
| `size` | `size_t` | Требуемый размер выделения в байтах. † |

```c
XMLPARSEAPI ( void * ) XML_ATTR_ALLOC_SIZE ( 3 ) XML_MemRealloc ( XML_Parser parser , void * ptr , size_t size )
```

**Нативный результат:** `void * XML_ATTR_ALLOC_SIZE ( 3 )`.

**Форма вызова `XML_MemRealloc`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация C:** [xmlparse.c:3098](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-3098)

Источник: [expat.h:1024](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-1024) · [Описание LMX: xlsxio_expat.lmx:100](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fxlsxio_expat.lmx&lang=ru#line-100)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_05824a9ffe42e3ee"></a>
## `XML_Parse`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Экземпляр XML-разборщика с состоянием разбора и зарегистрированными обработчиками. † |
| `s` | `const: @char` | Очередной закодированный входной фрагмент XML для передачи разборщику. † |
| `len` | `int` | Число байтов текущего входного фрагмента. † |
| `isFinal` | `int` | Ненулевое значение отмечает фрагмент как последний, требуя завершённого XML-документа. † |

**Тип результата LMX:** `enum_XML_Status`.

```c
XMLPARSEAPI ( enum XML_Status ) XML_Parse ( XML_Parser parser , const char * s , int len , int isFinal )
```

**Нативный результат:** `enum XML_Status`.

**Форма вызова [`XML_Parse`](../document.lm2#L66942):**

```lm2
document\markup\expat\XML_Parse(input_parser input_s input_len input_isFinal)
```

**Реализация C:** [xmlparse.c:2346](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2346)

Источник: [expat.h:786](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-786) · [Адаптер LMX: document.lm2:66932](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66932)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)

<a id="scenario-more_data_expat_events"></a>
**Читать XML событиями Expat**

Передадим документ XML двумя частями. Обработчики считают открытые элементы и собирают текст; они сохраняют состояние между вызовами XML_Parse.

```lm3
include: "../bindings/document.lm2"
include: "../bindings/standard.lm2"
include: "../bindings/extensions/xlsxio_expat.lm2"

ExpatEvents:
    return: int
    run:
        parser :document\markup\expat\XML_Parser document\markup\XML_ParserCreate(0)
        ExpatNative\Events: events
        Standard\memset(@events, 0, sizeof(events))
        Standard\assert(parser != 0)
        document\markup\XML_SetUserData(parser, @events)
        document\markup\XML_SetElementHandler(parser, ExpatNative\startCallback(), ExpatNative\endCallback())
        document\markup\XML_SetCharacterDataHandler(parser, ExpatNative\textCallback())
        Standard\assert(document\markup\XML_Parse(parser, "<root><value>4", 14, ExpatNative\XML_FALSE()) = ExpatNative\XML_STATUS_OK())
        Standard\assert(document\markup\XML_Parse(parser, "2</value></root>", 16, ExpatNative\XML_TRUE()) = ExpatNative\XML_STATUS_OK())
        Standard\assert(events\starts = 2 && events\depth = 0 && Standard\strcmp(@(events\text[0]), "42") = 0)
        document\markup\XML_ParserFree(parser)
        Standard\puts("Expat: 2 elements, text 42")
        return: 0
```

После последней части прочитаны два элемента, глубина вернулась к нулю, а текст равен 42. Флаг последней части заставляет парсер проверить завершённость XML.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_expat_events.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_expat_events.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_5e8706ef1c7c4a01"></a>
## `XML_Parse64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Экземпляр XML-разборщика с состоянием разбора и зарегистрированными обработчиками. † |
| `s` | `const: @char` | Очередной закодированный входной фрагмент XML для передачи разборщику. † |
| `len` | `size_t` | Число байтов текущего входного фрагмента. † |
| `isFinal` | `XML_Bool` | Ненулевое значение отмечает фрагмент как последний, требуя завершённого XML-документа. † |

**Тип результата LMX:** `enum_XML_Status`.

```c
XMLPARSEAPI ( enum XML_Status ) XML_Parse64 ( XML_Parser parser , const char * s , size_t len , XML_Bool isFinal )
```

**Нативный результат:** `enum XML_Status`.

**Форма вызова [`XML_Parse64`](../document.lm2#L66958):**

```lm2
document\markup\expat\XML_Parse64(input_parser input_s input_len input_isFinal)
```

**Реализация C:** [xmlparse.c:2357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2357)

Источник: [expat.h:790](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-790) · [Адаптер LMX: document.lm2:66947](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66947)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_0b4f821583baddb2"></a>
## `XML_ParseBuffer`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Экземпляр XML-разборщика с состоянием разбора и зарегистрированными обработчиками. † |
| `len` | `int` | Число байтов текущего входного фрагмента. † |
| `isFinal` | `int` | Ненулевое значение отмечает фрагмент как последний, требуя завершённого XML-документа. † |

**Тип результата LMX:** `enum_XML_Status`.

```c
XMLPARSEAPI ( enum XML_Status ) XML_ParseBuffer ( XML_Parser parser , int len , int isFinal )
```

**Нативный результат:** `enum XML_Status`.

**Форма вызова [`XML_ParseBuffer`](../document.lm2#L67121):**

```lm2
document\markup\expat\XML_ParseBuffer(input_parser input_len input_isFinal)
```

**Реализация C:** [xmlparse.c:2606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2606)

Источник: [expat.h:800](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-800) · [Адаптер LMX: document.lm2:67113](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67113)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_49d7a904d935c5d9"></a>
## `XML_ParseBuffer64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Экземпляр XML-разборщика с состоянием разбора и зарегистрированными обработчиками. † |
| `len` | `size_t` | Число байтов текущего входного фрагмента. † |
| `isFinal` | `XML_Bool` | Ненулевое значение отмечает фрагмент как последний, требуя завершённого XML-документа. † |

**Тип результата LMX:** `enum_XML_Status`.

```c
XMLPARSEAPI ( enum XML_Status ) XML_ParseBuffer64 ( XML_Parser parser , size_t len , XML_Bool isFinal )
```

**Нативный результат:** `enum XML_Status`.

**Фрагмент исходного примера:**

```c
    return 1;
  }

  done = feof(stdin) ? XML_TRUE : XML_FALSE;

  if (XML_ParseBuffer64(parser, len, done) == XML_STATUS_ERROR) {
    fprintf(stderr, "Parse error at line %" PRIu64 ":\n%" XML_FMT_STR "\n",
            XML_GetCurrentLineNumber64(parser),
            XML_ErrorString(XML_GetErrorCode(parser)));
    XML_ParserFree(parser);
    return 1;
  }
} while (! done);
```

Передайте XML через стандартный ввод. Лицензия примера — MIT (library); upstream-declared KDE BSD buildsystem license for CMake files.

**Форма вызова [`XML_ParseBuffer64`](../document.lm2#L67265):**

```lm2
document\markup\expat\XML_ParseBuffer64(input_parser input_len input_isFinal)
```

**Реализация C:** [xmlparse.c:2619](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2619)

Источник: [expat.h:804](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-804) · [Адаптер LMX: document.lm2:67256](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67256) · [elements.c:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fexpat%2Fexamples%2Felements.c&lang=ru#line-107)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_4ee9f74c4d42665e"></a>
## `XML_ParserCreate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `encoding` | `const: @XML_Char` | Явное имя кодирования входных символов либо ноль для определения кодирования XML там, где это разрешено. † |

**Тип результата LMX:** `XML_Parser`.

```c
XMLPARSEAPI ( XML_Parser ) XML_ParserCreate ( const XML_Char * encoding )
```

**Нативный результат:** `XML_Parser`.

**Фрагмент исходного примера:**

```c
  *depthPtr -= 1;
}

int
main(void) {
  XML_Parser parser = XML_ParserCreate(NULL);
  XML_Bool done;
  size_t depth = 0;

  if (! parser) {
    fprintf(stderr, "Couldn't allocate memory for parser\n");
    return 1;
  }
```

Передайте XML через стандартный ввод. Лицензия примера — MIT (library); upstream-declared KDE BSD buildsystem license for CMake files.

**Форма вызова [`XML_ParserCreate`](../document.lm2#L67351):**

```lm2
document\markup\expat\XML_ParserCreate(input_encoding)
```

**Реализация C:** [xmlparse.c:1083](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-1083)

Источник: [expat.h:262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-262) · [Адаптер LMX: document.lm2:67345](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67345) · [elements.c:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fexpat%2Fexamples%2Felements.c&lang=ru#line-77)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_86661bd30cfac284"></a>
## `XML_ParserCreateNS`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `encoding` | `const: @XML_Char` | Явное имя кодирования входных символов либо ноль для определения кодирования XML там, где это разрешено. † |
| `namespaceSeparator` | `XML_Char` | Символ между URI пространства имён и локальным именем в раскрытых именах элементов и атрибутов. † |

**Тип результата LMX:** `XML_Parser`.

```c
XMLPARSEAPI ( XML_Parser ) XML_ParserCreateNS ( const XML_Char * encoding , XML_Char namespaceSeparator )
```

**Нативный результат:** `XML_Parser`.

**Форма вызова [`XML_ParserCreateNS`](../document.lm2#L67299):**

```lm2
document\markup\expat\XML_ParserCreateNS(input_encoding input_namespaceSeparator)
```

**Реализация C:** [xmlparse.c:1088](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-1088)

Источник: [expat.h:287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-287) · [Адаптер LMX: document.lm2:67290](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67290)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_62bc54b9f78c93c4"></a>
## `XML_ParserCreate_MM`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `encoding` | `const: @XML_Char` | Явное имя кодирования входных символов либо ноль для определения кодирования XML там, где это разрешено. † |
| `memsuite` | `const: @XML_Memory_Handling_Suite` | Обработчики выделения, изменения размера и освобождения памяти, используемые разборщиком. † |
| `namespaceSeparator` | `const: @XML_Char` | Необязательный указатель на символ разделителя пространства имён либо ноль для отключения раскрытия имён. † |

**Тип результата LMX:** `XML_Parser`.

```c
XMLPARSEAPI ( XML_Parser ) XML_ParserCreate_MM ( const XML_Char * encoding , const XML_Memory_Handling_Suite * memsuite , const XML_Char * namespaceSeparator )
```

**Нативный результат:** `XML_Parser`.

**Форма вызова [`XML_ParserCreate_MM`](../document.lm2#L67315):**

```lm2
document\markup\expat\XML_ParserCreate_MM(input_encoding input_memsuite input_namespaceSeparator)
```

**Реализация C:** [xmlparse.c:1313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-1313)

Источник: [expat.h:299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-299) · [Адаптер LMX: document.lm2:67304](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67304)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_f0c0f3421de2450d"></a>
## `XML_ParserFree`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Экземпляр XML-разборщика с состоянием разбора и зарегистрированными обработчиками. † |

```c
XMLPARSEAPI ( void ) XML_ParserFree ( XML_Parser parser )
```

**Нативный результат:** `void`.

**Фрагмент исходного примера:**

```c

do {
  void *const buf = XML_GetBuffer(parser, BUFFER_SIZE);
  if (! buf) {
    fprintf(stderr, "Couldn't allocate memory for buffer\n");
    XML_ParserFree(parser);
    return 1;
  }

  const size_t len = fread(buf, 1, BUFFER_SIZE, stdin);

  if (ferror(stdin)) {
    fprintf(stderr, "Read error\n");
```

Передайте XML через стандартный ввод. Лицензия примера — MIT (library); upstream-declared KDE BSD buildsystem license for CMake files.

**Форма вызова [`XML_ParserFree`](../document.lm2#L66571):**

```lm2
document\markup\expat\XML_ParserFree(input_parser)
```

**Реализация C:** [xmlparse.c:1904](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-1904)

Источник: [expat.h:1031](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-1031) · [Адаптер LMX: document.lm2:66562](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66562) · [elements.c:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fexpat%2Fexamples%2Felements.c&lang=ru#line-93)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_4d8855cb3ef63ed4"></a>
## `XML_ParserReset`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Экземпляр XML-разборщика с состоянием разбора и зарегистрированными обработчиками. † |
| `encoding` | `const: @XML_Char` | Явное имя кодирования входных символов либо ноль для определения кодирования XML там, где это разрешено. † |

**Тип результата LMX:** `XML_Bool`.

```c
XMLPARSEAPI ( XML_Bool ) XML_ParserReset ( XML_Parser parser , const XML_Char * encoding )
```

**Нативный результат:** `XML_Bool`.

**Форма вызова [`XML_ParserReset`](../document.lm2#L67198):**

```lm2
document\markup\expat\XML_ParserReset(input_parser input_encoding)
```

**Реализация C:** [xmlparse.c:1626](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-1626)

Источник: [expat.h:313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-313) · [Адаптер LMX: document.lm2:67190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67190)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_fb0a37ff6a66a134"></a>
## `XML_ResumeParser`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Экземпляр XML-разборщика с состоянием разбора и зарегистрированными обработчиками. † |

**Тип результата LMX:** `enum_XML_Status`.

```c
XMLPARSEAPI ( enum XML_Status ) XML_ResumeParser ( XML_Parser parser )
```

**Нативный результат:** `enum XML_Status`.

**Форма вызова [`XML_ResumeParser`](../document.lm2#L66507):**

```lm2
document\markup\expat\XML_ResumeParser(input_parser)
```

**Реализация C:** [xmlparse.c:2881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2881)

Источник: [expat.h:853](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-853) · [Адаптер LMX: document.lm2:66502](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66502)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_a767b61602670e98"></a>
## `XML_SetAllocTrackerActivationThreshold`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Экземпляр XML-разборщика с состоянием разбора и зарегистрированными обработчиками. † |
| `activationThresholdBytes` | `ulonglong` | Порог выделенной памяти в байтах, после которого включается проверка усиления расхода памяти. † |

**Тип результата LMX:** `XML_Bool`.

```c
XMLPARSEAPI ( XML_Bool ) XML_SetAllocTrackerActivationThreshold ( XML_Parser parser , unsigned long long activationThresholdBytes )
```

**Нативный результат:** `XML_Bool`.

**Форма вызова [`XML_SetAllocTrackerActivationThreshold`](../document.lm2#L67278):**

```lm2
document\markup\expat\XML_SetAllocTrackerActivationThreshold(input_parser input_activationThresholdBytes)
```

**Реализация C:** [xmlparse.c:3417](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-3417)

Источник: [expat.h:1145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-1145) · [Адаптер LMX: document.lm2:67270](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67270)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_2592bf059f378030"></a>
## `XML_SetAllocTrackerMaximumAmplification`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Экземпляр XML-разборщика с состоянием разбора и зарегистрированными обработчиками. † |
| `maximumAmplificationFactor` | `float` | Максимальное разрешённое отношение, используемое защитой разборщика от усиления расхода памяти. † |

**Тип результата LMX:** `XML_Bool`.

```c
XMLPARSEAPI ( XML_Bool ) XML_SetAllocTrackerMaximumAmplification ( XML_Parser parser , float maximumAmplificationFactor )
```

**Нативный результат:** `XML_Bool`.

**Форма вызова [`XML_SetAllocTrackerMaximumAmplification`](../document.lm2#L67080):**

```lm2
document\markup\expat\XML_SetAllocTrackerMaximumAmplification(input_parser input_maximumAmplificationFactor)
```

**Реализация C:** [xmlparse.c:3393](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-3393)

Источник: [expat.h:1140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-1140) · [Адаптер LMX: document.lm2:67072](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67072)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_e8787e17092ed803"></a>
## `XML_SetAttlistDeclHandler`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Экземпляр XML-разборщика с состоянием разбора и зарегистрированными обработчиками. † |
| `attdecl` | `XML_AttlistDeclHandler` | Обработчик объявлений списков атрибутов. † |

```c
XMLPARSEAPI ( void ) XML_SetAttlistDeclHandler ( XML_Parser parser , XML_AttlistDeclHandler attdecl )
```

**Нативный результат:** `void`.

**Форма вызова [`XML_SetAttlistDeclHandler`](../document.lm2#L66597):**

```lm2
document\markup\expat\XML_SetAttlistDeclHandler(input_parser input_attdecl)
```

**Реализация C:** [xmlparse.c:2247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2247)

Источник: [expat.h:234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-234) · [Адаптер LMX: document.lm2:66591](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66591)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_aaffce21d516dc3e"></a>
## `XML_SetBase`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Экземпляр XML-разборщика с состоянием разбора и зарегистрированными обработчиками. † |
| `base` | `const: @XML_Char` | Базовый URI для разрешения относительных системных идентификаторов внешних сущностей. † |

**Тип результата LMX:** `enum_XML_Status`.

```c
XMLPARSEAPI ( enum XML_Status ) XML_SetBase ( XML_Parser parser , const XML_Char * base )
```

**Нативный результат:** `enum XML_Status`.

**Форма вызова [`XML_SetBase`](../document.lm2#L67186):**

```lm2
document\markup\expat\XML_SetBase(input_parser input_base)
```

**Реализация C:** [xmlparse.c:2026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2026)

Источник: [expat.h:758](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-758) · [Адаптер LMX: document.lm2:67179](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67179)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_48901735b112caa2"></a>
## `XML_SetBillionLaughsAttackProtectionActivationThreshold`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Экземпляр XML-разборщика с состоянием разбора и зарегистрированными обработчиками. † |
| `activationThresholdBytes` | `ulonglong` | Порог обработанного входа в байтах, после которого включается проверка усиления при раскрытии сущностей. † |

**Тип результата LMX:** `XML_Bool`.

```c
XMLPARSEAPI ( XML_Bool ) XML_SetBillionLaughsAttackProtectionActivationThreshold ( XML_Parser parser , unsigned long long activationThresholdBytes )
```

**Нативный результат:** `XML_Bool`.

**Форма вызова [`XML_SetBillionLaughsAttackProtectionActivationThreshold`](../document.lm2#L67285):**

```lm2
document\markup\expat\XML_SetBillionLaughsAttackProtectionActivationThreshold(input_parser input_activationThresholdBytes)
```

**Реализация C:** [xmlparse.c:3365](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-3365)

Источник: [expat.h:1135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-1135) · [Адаптер LMX: document.lm2:67270](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67270)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_40989275a185221d"></a>
## `XML_SetBillionLaughsAttackProtectionMaximumAmplification`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Экземпляр XML-разборщика с состоянием разбора и зарегистрированными обработчиками. † |
| `maximumAmplificationFactor` | `float` | Максимальный разрешённый коэффициент увеличения входа при раскрытии сущностей. † |

**Тип результата LMX:** `XML_Bool`.

```c
XMLPARSEAPI ( XML_Bool ) XML_SetBillionLaughsAttackProtectionMaximumAmplification ( XML_Parser parser , float maximumAmplificationFactor )
```

**Нативный результат:** `XML_Bool`.

**Форма вызова [`XML_SetBillionLaughsAttackProtectionMaximumAmplification`](../document.lm2#L67086):**

```lm2
document\markup\expat\XML_SetBillionLaughsAttackProtectionMaximumAmplification(input_parser input_maximumAmplificationFactor)
```

**Реализация C:** [xmlparse.c:3341](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-3341)

Источник: [expat.h:1129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-1129) · [Адаптер LMX: document.lm2:67072](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67072)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_728d60d2550eb950"></a>
## `XML_SetCdataSectionHandler`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Экземпляр XML-разборщика с состоянием разбора и зарегистрированными обработчиками. † |
| `start` | `XML_StartCdataSectionHandler` | Обработчик начала разделов CDATA. † |
| `end` | `XML_EndCdataSectionHandler` | Обработчик окончания разделов CDATA. † |

```c
XMLPARSEAPI ( void ) XML_SetCdataSectionHandler ( XML_Parser parser , XML_StartCdataSectionHandler start , XML_EndCdataSectionHandler end )
```

**Нативный результат:** `void`.

**Форма вызова [`XML_SetCdataSectionHandler`](../document.lm2#L66818):**

```lm2
document\markup\expat\XML_SetCdataSectionHandler(input_parser input_start input_end)
```

**Реализация C:** [xmlparse.c:2102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2102)

Источник: [expat.h:599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-599) · [Адаптер LMX: document.lm2:66810](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66810)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_c6799fae3f8c5fa1"></a>
## `XML_SetCharacterDataHandler`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Экземпляр XML-разборщика с состоянием разбора и зарегистрированными обработчиками. † |
| `handler` | `XML_CharacterDataHandler` | Обработчик фрагментов символьных данных. † |

```c
XMLPARSEAPI ( void ) XML_SetCharacterDataHandler ( XML_Parser parser , XML_CharacterDataHandler handler )
```

**Нативный результат:** `void`.

**Форма вызова [`XML_SetCharacterDataHandler`](../document.lm2#L66644):**

```lm2
document\markup\expat\XML_SetCharacterDataHandler(input_parser input_handler)
```

**Реализация C:** [xmlparse.c:2082](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2082)

Источник: [expat.h:589](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-589) · [Адаптер LMX: document.lm2:66638](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66638)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_be0afb9d2301c46f"></a>
## `XML_SetCommentHandler`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Экземпляр XML-разборщика с состоянием разбора и зарегистрированными обработчиками. † |
| `handler` | `XML_CommentHandler` | Обработчик комментариев XML. † |

```c
XMLPARSEAPI ( void ) XML_SetCommentHandler ( XML_Parser parser , XML_CommentHandler handler )
```

**Нативный результат:** `void`.

**Форма вызова [`XML_SetCommentHandler`](../document.lm2#L66655):**

```lm2
document\markup\expat\XML_SetCommentHandler(input_parser input_handler)
```

**Реализация C:** [xmlparse.c:2096](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2096)

Источник: [expat.h:596](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-596) · [Адаптер LMX: document.lm2:66649](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66649)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_dd25818782d71bf5"></a>
## `XML_SetDefaultHandler`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Экземпляр XML-разборщика с состоянием разбора и зарегистрированными обработчиками. † |
| `handler` | `XML_DefaultHandler` | Обработчик исходной разметки, не обработанной более специальным обработчиком. † |

```c
XMLPARSEAPI ( void ) XML_SetDefaultHandler ( XML_Parser parser , XML_DefaultHandler handler )
```

**Нативный результат:** `void`.

**Форма вызова [`XML_SetDefaultHandler`](../document.lm2#L66666):**

```lm2
document\markup\expat\XML_SetDefaultHandler(input_parser input_handler)
```

**Реализация C:** [xmlparse.c:2126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2126)

Источник: [expat.h:616](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-616) · [Адаптер LMX: document.lm2:66660](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66660)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_1336f1937a8971c3"></a>
## `XML_SetDefaultHandlerExpand`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Экземпляр XML-разборщика с состоянием разбора и зарегистрированными обработчиками. † |
| `handler` | `XML_DefaultHandler` | Обработчик не обработанного другими обработчиками текста с раскрытием внутренних сущностей. † |

```c
XMLPARSEAPI ( void ) XML_SetDefaultHandlerExpand ( XML_Parser parser , XML_DefaultHandler handler )
```

**Нативный результат:** `void`.

**Форма вызова [`XML_SetDefaultHandlerExpand`](../document.lm2#L66672):**

```lm2
document\markup\expat\XML_SetDefaultHandlerExpand(input_parser input_handler)
```

**Реализация C:** [xmlparse.c:2134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2134)

Источник: [expat.h:623](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-623) · [Адаптер LMX: document.lm2:66660](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66660)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_7ebb3ba4a5a246bc"></a>
## `XML_SetDoctypeDeclHandler`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Экземпляр XML-разборщика с состоянием разбора и зарегистрированными обработчиками. † |
| `start` | `XML_StartDoctypeDeclHandler` | Обработчик начала объявлений типа документа. † |
| `end` | `XML_EndDoctypeDeclHandler` | Обработчик окончания объявлений типа документа. † |

```c
XMLPARSEAPI ( void ) XML_SetDoctypeDeclHandler ( XML_Parser parser , XML_StartDoctypeDeclHandler start , XML_EndDoctypeDeclHandler end )
```

**Нативный результат:** `void`.

**Форма вызова [`XML_SetDoctypeDeclHandler`](../document.lm2#L66842):**

```lm2
document\markup\expat\XML_SetDoctypeDeclHandler(input_parser input_start input_end)
```

**Реализация C:** [xmlparse.c:2142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2142)

Источник: [expat.h:626](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-626) · [Адаптер LMX: document.lm2:66834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66834)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_3bfa2aea74fd02d2"></a>
## `XML_SetElementDeclHandler`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Экземпляр XML-разборщика с состоянием разбора и зарегистрированными обработчиками. † |
| `eldecl` | `XML_ElementDeclHandler` | Обработчик объявлений моделей содержимого элементов. † |

```c
XMLPARSEAPI ( void ) XML_SetElementDeclHandler ( XML_Parser parser , XML_ElementDeclHandler eldecl )
```

**Нативный результат:** `void`.

**Фрагмент исходного примера:**

```c
  fprintf(stderr, "Couldn't allocate memory for parser\n");
  return 1;
}

XML_SetUserData(parser, parser);
XML_SetElementDeclHandler(parser, handleElementDeclaration);

do {
  void *const buf = XML_GetBuffer(parser, BUFFER_SIZE);
  if (! buf) {
    fprintf(stderr, "Couldn't allocate memory for buffer\n");
    XML_ParserFree(parser);
    return 1;
```

Передайте XML через стандартный ввод. Лицензия примера — MIT (library); upstream-declared KDE BSD buildsystem license for CMake files.

**Форма вызова [`XML_SetElementDeclHandler`](../document.lm2#L66683):**

```lm2
document\markup\expat\XML_SetElementDeclHandler(input_parser input_eldecl)
```

**Реализация C:** [xmlparse.c:2241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2241)

Источник: [expat.h:219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-219) · [Адаптер LMX: document.lm2:66677](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66677) · [element_declarations.c:200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fexpat%2Fexamples%2Felement_declarations.c&lang=ru#line-200)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_2e2aa41854eb3787"></a>
## `XML_SetElementHandler`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Экземпляр XML-разборщика с состоянием разбора и зарегистрированными обработчиками. † |
| `start` | `XML_StartElementHandler` | Обработчик начала элементов. † |
| `end` | `XML_EndElementHandler` | Обработчик окончания элементов. † |

```c
XMLPARSEAPI ( void ) XML_SetElementHandler ( XML_Parser parser , XML_StartElementHandler start , XML_EndElementHandler end )
```

**Нативный результат:** `void`.

**Фрагмент исходного примера:**

```c
  fprintf(stderr, "Couldn't allocate memory for parser\n");
  return 1;
}

XML_SetUserData(parser, &depth);
XML_SetElementHandler(parser, startElement, endElement);

do {
  void *const buf = XML_GetBuffer(parser, BUFFER_SIZE);
  if (! buf) {
    fprintf(stderr, "Couldn't allocate memory for buffer\n");
    XML_ParserFree(parser);
    return 1;
```

Передайте XML через стандартный ввод. Лицензия примера — MIT (library); upstream-declared KDE BSD buildsystem license for CMake files.

**Форма вызова [`XML_SetElementHandler`](../document.lm2#L66866):**

```lm2
document\markup\expat\XML_SetElementHandler(input_parser input_start input_end)
```

**Реализация C:** [xmlparse.c:2061](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2061)

Источник: [expat.h:579](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-579) · [Адаптер LMX: document.lm2:66858](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66858) · [elements.c:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fexpat%2Fexamples%2Felements.c&lang=ru#line-87)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_f6690b77df546973"></a>
## `XML_SetEncoding`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Экземпляр XML-разборщика с состоянием разбора и зарегистрированными обработчиками. † |
| `encoding` | `const: @XML_Char` | Явное имя кодирования входных символов либо ноль для определения кодирования XML там, где это разрешено. † |

**Тип результата LMX:** `enum_XML_Status`.

```c
XMLPARSEAPI ( enum XML_Status ) XML_SetEncoding ( XML_Parser parser , const XML_Char * encoding )
```

**Нативный результат:** `enum XML_Status`.

**Форма вызова [`XML_SetEncoding`](../document.lm2#L67210):**

```lm2
document\markup\expat\XML_SetEncoding(input_parser input_encoding)
```

**Реализация C:** [xmlparse.c:1693](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-1693)

Источник: [expat.h:718](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-718) · [Адаптер LMX: document.lm2:67202](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67202)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_dee98d1c89ec874d"></a>
## `XML_SetEndCdataSectionHandler`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Экземпляр XML-разборщика с состоянием разбора и зарегистрированными обработчиками. † |
| `end` | `XML_EndCdataSectionHandler` | Обработчик окончания разделов CDATA. † |

```c
XMLPARSEAPI ( void ) XML_SetEndCdataSectionHandler ( XML_Parser parser , XML_EndCdataSectionHandler end )
```

**Нативный результат:** `void`.

**Форма вызова [`XML_SetEndCdataSectionHandler`](../document.lm2#L66694):**

```lm2
document\markup\expat\XML_SetEndCdataSectionHandler(input_parser input_end)
```

**Реализация C:** [xmlparse.c:2119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2119)

Источник: [expat.h:608](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-608) · [Адаптер LMX: document.lm2:66688](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66688)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_a6c38536e31815c5"></a>
## `XML_SetEndDoctypeDeclHandler`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Экземпляр XML-разборщика с состоянием разбора и зарегистрированными обработчиками. † |
| `end` | `XML_EndDoctypeDeclHandler` | Обработчик окончания объявлений типа документа. † |

```c
XMLPARSEAPI ( void ) XML_SetEndDoctypeDeclHandler ( XML_Parser parser , XML_EndDoctypeDeclHandler end )
```

**Нативный результат:** `void`.

**Форма вызова [`XML_SetEndDoctypeDeclHandler`](../document.lm2#L66705):**

```lm2
document\markup\expat\XML_SetEndDoctypeDeclHandler(input_parser input_end)
```

**Реализация C:** [xmlparse.c:2158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2158)

Источник: [expat.h:634](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-634) · [Адаптер LMX: document.lm2:66699](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66699)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_0d0ec409060bdff5"></a>
## `XML_SetEndElementHandler`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Экземпляр XML-разборщика с состоянием разбора и зарегистрированными обработчиками. † |
| `handler` | `XML_EndElementHandler` | Обработчик закрывающих тегов элементов. † |

```c
XMLPARSEAPI ( void ) XML_SetEndElementHandler ( XML_Parser parser , XML_EndElementHandler handler )
```

**Нативный результат:** `void`.

**Форма вызова [`XML_SetEndElementHandler`](../document.lm2#L66716):**

```lm2
document\markup\expat\XML_SetEndElementHandler(input_parser input_handler)
```

**Реализация C:** [xmlparse.c:2076](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2076)

Источник: [expat.h:586](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-586) · [Адаптер LMX: document.lm2:66710](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66710)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_484ddf04e0aaf05d"></a>
## `XML_SetEndNamespaceDeclHandler`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Экземпляр XML-разборщика с состоянием разбора и зарегистрированными обработчиками. † |
| `end` | `XML_EndNamespaceDeclHandler` | Обработчик окончания объявлений пространств имён. † |

```c
XMLPARSEAPI ( void ) XML_SetEndNamespaceDeclHandler ( XML_Parser parser , XML_EndNamespaceDeclHandler end )
```

**Нативный результат:** `void`.

**Форма вызова [`XML_SetEndNamespaceDeclHandler`](../document.lm2#L66727):**

```lm2
document\markup\expat\XML_SetEndNamespaceDeclHandler(input_parser input_end)
```

**Реализация C:** [xmlparse.c:2194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2194)

Источник: [expat.h:653](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-653) · [Адаптер LMX: document.lm2:66721](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66721)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_965075ee6f9785fd"></a>
## `XML_SetEntityDeclHandler`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Экземпляр XML-разборщика с состоянием разбора и зарегистрированными обработчиками. † |
| `handler` | `XML_EntityDeclHandler` | Обработчик объявлений сущностей. † |

```c
XMLPARSEAPI ( void ) XML_SetEntityDeclHandler ( XML_Parser parser , XML_EntityDeclHandler handler )
```

**Нативный результат:** `void`.

**Форма вызова [`XML_SetEntityDeclHandler`](../document.lm2#L66738):**

```lm2
document\markup\expat\XML_SetEntityDeclHandler(input_parser input_handler)
```

**Реализация C:** [xmlparse.c:2253](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2253)

Источник: [expat.h:396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-396) · [Адаптер LMX: document.lm2:66732](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66732)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_b25eff3919e44acf"></a>
## `XML_SetExternalEntityRefHandler`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Экземпляр XML-разборщика с состоянием разбора и зарегистрированными обработчиками. † |
| `handler` | `XML_ExternalEntityRefHandler` | Обработчик ссылок, требующих входа внешней сущности. † |

```c
XMLPARSEAPI ( void ) XML_SetExternalEntityRefHandler ( XML_Parser parser , XML_ExternalEntityRefHandler handler )
```

**Нативный результат:** `void`.

**Форма вызова [`XML_SetExternalEntityRefHandler`](../document.lm2#L66749):**

```lm2
document\markup\expat\XML_SetExternalEntityRefHandler(input_parser input_handler)
```

**Реализация C:** [xmlparse.c:2208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2208)

Источник: [expat.h:661](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-661) · [Адаптер LMX: document.lm2:66743](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66743)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_1c22ae0285a72254"></a>
## `XML_SetExternalEntityRefHandlerArg`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Экземпляр XML-разборщика с состоянием разбора и зарегистрированными обработчиками. † |
| `arg` | `@` | Пользовательское значение, передаваемое вместо указателя разборщика обработчикам внешних сущностей. † |

```c
XMLPARSEAPI ( void ) XML_SetExternalEntityRefHandlerArg ( XML_Parser parser , void * arg )
```

**Нативный результат:** `void`.

**Форма вызова [`XML_SetExternalEntityRefHandlerArg`](../document.lm2#L67132):**

```lm2
document\markup\expat\XML_SetExternalEntityRefHandlerArg(input_parser input_arg)
```

**Реализация C:** [xmlparse.c:2215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2215)

Источник: [expat.h:669](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-669) · [Адаптер LMX: document.lm2:67126](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67126)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_e3adcb4782dc1a7e"></a>
## `XML_SetHashSalt`

устарел с Expat 2.8.0.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Экземпляр XML-разборщика с состоянием разбора и зарегистрированными обработчиками. † |
| `hash_salt` | `ulong` | Значение соли для рандомизации внутренних хеш-таблиц разборщика. † |

```c
XML_ATTR_DEPRECATED ( "please use XML_SetHashSalt16Bytes instead" ) XMLPARSEAPI ( int ) XML_SetHashSalt ( XML_Parser parser , unsigned long hash_salt )
```

**Нативный результат:** `XML_ATTR_DEPRECATED ( "please use XML_SetHashSalt16Bytes instead" ) int`.

**Форма вызова `XML_SetHashSalt`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

**Реализация C:** [xmlparse.c:2311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2311)

Источник: [xmlparse.c:2309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2309) · [expat.h:934](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-934) · [Описание LMX: xlsxio_expat.lmx:136](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fxlsxio_expat.lmx&lang=ru#line-136)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_b6cc821d0286eb16"></a>
## `XML_SetHashSalt16Bytes`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Экземпляр XML-разборщика с состоянием разбора и зарегистрированными обработчиками. † |
| `entropy` | `const: @[]uint8_t` | Шестнадцать байтов энтропии для рандомизации хеш-состояния разборщика. † |

**Тип результата LMX:** `XML_Bool`.

```c
XMLPARSEAPI ( XML_Bool ) XML_SetHashSalt16Bytes ( XML_Parser parser , const uint8_t entropy [ 16 ] )
```

**Нативный результат:** `XML_Bool`.

**Форма вызова [`XML_SetHashSalt16Bytes`](../document.lm2#L66970):**

```lm2
document\markup\expat\XML_SetHashSalt16Bytes(input_parser input_entropy)
```

<a id="worked-capi_b6cc821d0286eb16"></a>
**Пример на LMX · `XML_SetHashSalt16Bytes`**

Соберём входные данные для `XML_SetHashSalt16Bytes` в одном описании метода.

```lm2
ReadXMLSetHashSalt16Bytes:
    parser :document\markup\expat\XML_Parser
    const: entropy :@[]uint8_t
    return: document\markup\expat\XML_Bool
    run:
        return: document\markup\expat\XML_SetHashSalt16Bytes(parser entropy)
```

При вызове `run` получим значение типа `XML_Bool`. Его можно передать следующему методу с таким же типом входа.

**Реализация C:** [xmlparse.c:2316](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2316)

Источник: [expat.h:944](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-944) · [Адаптер LMX: document.lm2:66963](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66963)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_b250b4e07ab4975a"></a>
## `XML_SetNamespaceDeclHandler`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Экземпляр XML-разборщика с состоянием разбора и зарегистрированными обработчиками. † |
| `start` | `XML_StartNamespaceDeclHandler` | Обработчик начала объявлений пространств имён. † |
| `end` | `XML_EndNamespaceDeclHandler` | Обработчик окончания объявлений пространств имён. † |

```c
XMLPARSEAPI ( void ) XML_SetNamespaceDeclHandler ( XML_Parser parser , XML_StartNamespaceDeclHandler start , XML_EndNamespaceDeclHandler end )
```

**Нативный результат:** `void`.

**Форма вызова [`XML_SetNamespaceDeclHandler`](../document.lm2#L66890):**

```lm2
document\markup\expat\XML_SetNamespaceDeclHandler(input_parser input_start input_end)
```

**Реализация C:** [xmlparse.c:2177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2177)

Источник: [expat.h:644](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-644) · [Адаптер LMX: document.lm2:66882](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66882)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_efdc3dc869b1a84d"></a>
## `XML_SetNotStandaloneHandler`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Экземпляр XML-разборщика с состоянием разбора и зарегистрированными обработчиками. † |
| `handler` | `XML_NotStandaloneHandler` | Обработчик зависимости от внешних объявлений в неавтономном документе. † |

```c
XMLPARSEAPI ( void ) XML_SetNotStandaloneHandler ( XML_Parser parser , XML_NotStandaloneHandler handler )
```

**Нативный результат:** `void`.

**Форма вызова [`XML_SetNotStandaloneHandler`](../document.lm2#L66761):**

```lm2
document\markup\expat\XML_SetNotStandaloneHandler(input_parser input_handler)
```

**Реализация C:** [xmlparse.c:2201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2201)

Источник: [expat.h:657](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-657) · [Адаптер LMX: document.lm2:66754](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66754)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_ce7de13d8d9cda3a"></a>
## `XML_SetNotationDeclHandler`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Экземпляр XML-разборщика с состоянием разбора и зарегистрированными обработчиками. † |
| `handler` | `XML_NotationDeclHandler` | Обработчик объявлений нотаций. † |

```c
XMLPARSEAPI ( void ) XML_SetNotationDeclHandler ( XML_Parser parser , XML_NotationDeclHandler handler )
```

**Нативный результат:** `void`.

**Форма вызова [`XML_SetNotationDeclHandler`](../document.lm2#L66772):**

```lm2
document\markup\expat\XML_SetNotationDeclHandler(input_parser input_handler)
```

**Реализация C:** [xmlparse.c:2171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2171)

Источник: [expat.h:641](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-641) · [Адаптер LMX: document.lm2:66766](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66766)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_62c9b326f1331e78"></a>
## `XML_SetParamEntityParsing`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Экземпляр XML-разборщика с состоянием разбора и зарегистрированными обработчиками. † |
| `parsing` | `enum_XML_ParamEntityParsing` | Политика разбора параметрических сущностей: никогда, кроме автономных документов либо всегда. † |

**Тип результата LMX:** `int`.

```c
XMLPARSEAPI ( int ) XML_SetParamEntityParsing ( XML_Parser parser , enum XML_ParamEntityParsing parsing )
```

**Нативный результат:** `int`.

**Форма вызова [`XML_SetParamEntityParsing`](../document.lm2#L66983):**

```lm2
document\markup\expat\XML_SetParamEntityParsing(input_parser input_parsing)
```

**Реализация C:** [xmlparse.c:2265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2265)

Источник: [expat.h:921](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-921) · [Адаптер LMX: document.lm2:66975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66975)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_eabd178e02e3e11f"></a>
## `XML_SetProcessingInstructionHandler`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Экземпляр XML-разборщика с состоянием разбора и зарегистрированными обработчиками. † |
| `handler` | `XML_ProcessingInstructionHandler` | Обработчик инструкций обработки с их целью и данными. † |

```c
XMLPARSEAPI ( void ) XML_SetProcessingInstructionHandler ( XML_Parser parser , XML_ProcessingInstructionHandler handler )
```

**Нативный результат:** `void`.

**Форма вызова [`XML_SetProcessingInstructionHandler`](../document.lm2#L66783):**

```lm2
document\markup\expat\XML_SetProcessingInstructionHandler(input_parser input_handler)
```

**Реализация C:** [xmlparse.c:2089](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2089)

Источник: [expat.h:593](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-593) · [Адаптер LMX: document.lm2:66777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66777)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_f7993c84d3164ab8"></a>
## `XML_SetPropertyBool`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Экземпляр XML-разборщика с состоянием разбора и зарегистрированными обработчиками. † |
| `property` | `enum_XML_Parser_Property` | Идентификатор свойства разборщика, тип значения которого должен соответствовать этой функции доступа. † |
| `value` | `XML_Bool` | Новое значение выбранного свойства разборщика. † |

**Тип результата LMX:** `enum_XML_Prop_Error`.

```c
XMLPARSEAPI ( enum XML_Prop_Error ) XML_SetPropertyBool ( XML_Parser parser , enum XML_Parser_Property property , XML_Bool value )
```

**Нативный результат:** `enum XML_Prop_Error`.

**Форма вызова [`XML_SetPropertyBool`](../document.lm2#L66997):**

```lm2
document\markup\expat\XML_SetPropertyBool(input_parser input_property input_value)
```

**Реализация C:** [xmlparse.c:3447](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-3447)

Источник: [expat.h:1116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-1116) · [Адаптер LMX: document.lm2:66988](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66988)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_47372c1b3b48b66b"></a>
## `XML_SetPropertyDouble`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Экземпляр XML-разборщика с состоянием разбора и зарегистрированными обработчиками. † |
| `property` | `enum_XML_Parser_Property` | Идентификатор свойства разборщика, тип значения которого должен соответствовать этой функции доступа. † |
| `value` | `double` | Новое значение выбранного свойства разборщика. † |

**Тип результата LMX:** `enum_XML_Prop_Error`.

```c
XMLPARSEAPI ( enum XML_Prop_Error ) XML_SetPropertyDouble ( XML_Parser parser , enum XML_Parser_Property property , double value )
```

**Нативный результат:** `enum XML_Prop_Error`.

**Форма вызова [`XML_SetPropertyDouble`](../document.lm2#L67011):**

```lm2
document\markup\expat\XML_SetPropertyDouble(input_parser input_property input_value)
```

**Реализация C:** [xmlparse.c:3470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-3470)

Источник: [expat.h:1119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-1119) · [Адаптер LMX: document.lm2:67002](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67002)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_b64ff9a5959b8413"></a>
## `XML_SetPropertyUInt64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Экземпляр XML-разборщика с состоянием разбора и зарегистрированными обработчиками. † |
| `property` | `enum_XML_Parser_Property` | Идентификатор свойства разборщика, тип значения которого должен соответствовать этой функции доступа. † |
| `value` | `uint64_t` | Новое значение выбранного свойства разборщика. † |

**Тип результата LMX:** `enum_XML_Prop_Error`.

```c
XMLPARSEAPI ( enum XML_Prop_Error ) XML_SetPropertyUInt64 ( XML_Parser parser , enum XML_Parser_Property property , uint64_t value )
```

**Нативный результат:** `enum XML_Prop_Error`.

**Форма вызова [`XML_SetPropertyUInt64`](../document.lm2#L67067):**

```lm2
document\markup\expat\XML_SetPropertyUInt64(input_parser input_property input_value)
```

**Реализация C:** [xmlparse.c:3499](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-3499)

Источник: [expat.h:1122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-1122) · [Адаптер LMX: document.lm2:67058](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67058)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_8bf773e1af9d9c4d"></a>
## `XML_SetReparseDeferralEnabled`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Экземпляр XML-разборщика с состоянием разбора и зарегистрированными обработчиками. † |
| `enabled` | `XML_Bool` | Истина откладывает повторный разбор незавершённых крупных токенов до поступления достаточного дополнительного входа. † |

**Тип результата LMX:** `XML_Bool`.

```c
XMLPARSEAPI ( XML_Bool ) XML_SetReparseDeferralEnabled ( XML_Parser parser , XML_Bool enabled )
```

**Нативный результат:** `XML_Bool`.

**Форма вызова [`XML_SetReparseDeferralEnabled`](../document.lm2#L66610):**

```lm2
document\markup\expat\XML_SetReparseDeferralEnabled(input_parser input_enabled)
```

**Реализация C:** [xmlparse.c:3440](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-3440)

Источник: [expat.h:1151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-1151) · [Адаптер LMX: document.lm2:66602](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66602)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_1eeb86dc0a90d0ba"></a>
## `XML_SetReturnNSTriplet`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Экземпляр XML-разборщика с состоянием разбора и зарегистрированными обработчиками. † |
| `do_nst` | `int` | Ненулевое значение включает исходный префикс пространства имён в тройки раскрытых имён. † |

```c
XMLPARSEAPI ( void ) XML_SetReturnNSTriplet ( XML_Parser parser , int do_nst )
```

**Нативный результат:** `void`.

**Форма вызова [`XML_SetReturnNSTriplet`](../document.lm2#L67097):**

```lm2
document\markup\expat\XML_SetReturnNSTriplet(input_parser input_do_nst)
```

**Реализация C:** [xmlparse.c:2006](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2006)

Источник: [expat.h:702](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-702) · [Адаптер LMX: document.lm2:67091](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67091)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_ffeabc04a4a77d5b"></a>
## `XML_SetSkippedEntityHandler`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Экземпляр XML-разборщика с состоянием разбора и зарегистрированными обработчиками. † |
| `handler` | `XML_SkippedEntityHandler` | Обработчик ссылок на сущности, пропущенных разборщиком. † |

```c
XMLPARSEAPI ( void ) XML_SetSkippedEntityHandler ( XML_Parser parser , XML_SkippedEntityHandler handler )
```

**Нативный результат:** `void`.

**Форма вызова [`XML_SetSkippedEntityHandler`](../document.lm2#L66794):**

```lm2
document\markup\expat\XML_SetSkippedEntityHandler(input_parser input_handler)
```

**Реализация C:** [xmlparse.c:2225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2225)

Источник: [expat.h:672](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-672) · [Адаптер LMX: document.lm2:66788](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66788)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_08500afb4606471b"></a>
## `XML_SetStartCdataSectionHandler`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Экземпляр XML-разборщика с состоянием разбора и зарегистрированными обработчиками. † |
| `start` | `XML_StartCdataSectionHandler` | Обработчик начала разделов CDATA. † |

```c
XMLPARSEAPI ( void ) XML_SetStartCdataSectionHandler ( XML_Parser parser , XML_StartCdataSectionHandler start )
```

**Нативный результат:** `void`.

**Форма вызова [`XML_SetStartCdataSectionHandler`](../document.lm2#L66805):**

```lm2
document\markup\expat\XML_SetStartCdataSectionHandler(input_parser input_start)
```

**Реализация C:** [xmlparse.c:2112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2112)

Источник: [expat.h:604](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-604) · [Адаптер LMX: document.lm2:66799](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66799)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_854408799efbcc16"></a>
## `XML_SetStartDoctypeDeclHandler`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Экземпляр XML-разборщика с состоянием разбора и зарегистрированными обработчиками. † |
| `start` | `XML_StartDoctypeDeclHandler` | Обработчик начала объявлений типа документа. † |

```c
XMLPARSEAPI ( void ) XML_SetStartDoctypeDeclHandler ( XML_Parser parser , XML_StartDoctypeDeclHandler start )
```

**Нативный результат:** `void`.

**Форма вызова [`XML_SetStartDoctypeDeclHandler`](../document.lm2#L66829):**

```lm2
document\markup\expat\XML_SetStartDoctypeDeclHandler(input_parser input_start)
```

**Реализация C:** [xmlparse.c:2151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2151)

Источник: [expat.h:630](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-630) · [Адаптер LMX: document.lm2:66823](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66823)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_28d1d33903a48ba3"></a>
## `XML_SetStartElementHandler`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Экземпляр XML-разборщика с состоянием разбора и зарегистрированными обработчиками. † |
| `handler` | `XML_StartElementHandler` | Обработчик открывающих тегов элементов и их атрибутов. † |

```c
XMLPARSEAPI ( void ) XML_SetStartElementHandler ( XML_Parser parser , XML_StartElementHandler handler )
```

**Нативный результат:** `void`.

**Форма вызова [`XML_SetStartElementHandler`](../document.lm2#L66853):**

```lm2
document\markup\expat\XML_SetStartElementHandler(input_parser input_handler)
```

**Реализация C:** [xmlparse.c:2070](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2070)

Источник: [expat.h:583](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-583) · [Адаптер LMX: document.lm2:66847](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66847)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_a8d752857e97365f"></a>
## `XML_SetStartNamespaceDeclHandler`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Экземпляр XML-разборщика с состоянием разбора и зарегистрированными обработчиками. † |
| `start` | `XML_StartNamespaceDeclHandler` | Обработчик начала объявлений пространств имён. † |

```c
XMLPARSEAPI ( void ) XML_SetStartNamespaceDeclHandler ( XML_Parser parser , XML_StartNamespaceDeclHandler start )
```

**Нативный результат:** `void`.

**Форма вызова [`XML_SetStartNamespaceDeclHandler`](../document.lm2#L66877):**

```lm2
document\markup\expat\XML_SetStartNamespaceDeclHandler(input_parser input_start)
```

**Реализация C:** [xmlparse.c:2187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2187)

Источник: [expat.h:649](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-649) · [Адаптер LMX: document.lm2:66871](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66871)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_ffa691af2a3a42cc"></a>
## `XML_SetUnknownEncodingHandler`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Экземпляр XML-разборщика с состоянием разбора и зарегистрированными обработчиками. † |
| `handler` | `XML_UnknownEncodingHandler` | Обработчик сопоставления неизвестного имени кодирования сведениям о преобразовании символов. † |
| `encodingHandlerData` | `@` | Контекст приложения, передаваемый обработчику неизвестного кодирования. † |

```c
XMLPARSEAPI ( void ) XML_SetUnknownEncodingHandler ( XML_Parser parser , XML_UnknownEncodingHandler handler , void * encodingHandlerData )
```

**Нативный результат:** `void`.

**Форма вызова [`XML_SetUnknownEncodingHandler`](../document.lm2#L66904):**

```lm2
document\markup\expat\XML_SetUnknownEncodingHandler(input_parser input_handler input_encodingHandlerData)
```

**Реализация C:** [xmlparse.c:2232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2232)

Источник: [expat.h:676](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-676) · [Адаптер LMX: document.lm2:66895](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66895)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_5ea75af69220e706"></a>
## `XML_SetUnparsedEntityDeclHandler`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Экземпляр XML-разборщика с состоянием разбора и зарегистрированными обработчиками. † |
| `handler` | `XML_UnparsedEntityDeclHandler` | Обработчик объявлений неразбираемых сущностей. † |

```c
XMLPARSEAPI ( void ) XML_SetUnparsedEntityDeclHandler ( XML_Parser parser , XML_UnparsedEntityDeclHandler handler )
```

**Нативный результат:** `void`.

**Форма вызова [`XML_SetUnparsedEntityDeclHandler`](../document.lm2#L66915):**

```lm2
document\markup\expat\XML_SetUnparsedEntityDeclHandler(input_parser input_handler)
```

**Реализация C:** [xmlparse.c:2164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2164)

Источник: [expat.h:637](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-637) · [Адаптер LMX: document.lm2:66909](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66909)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_80fe0daacd35fea2"></a>
## `XML_SetUserData`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Экземпляр XML-разборщика с состоянием разбора и зарегистрированными обработчиками. † |
| `userData` | `@` | Контекст приложения, передаваемый обработчикам событий разбора. † |

```c
XMLPARSEAPI ( void ) XML_SetUserData ( XML_Parser parser , void * userData )
```

**Нативный результат:** `void`.

**Фрагмент исходного примера:**

```c
if (! parser) {
  fprintf(stderr, "Couldn't allocate memory for parser\n");
  return 1;
}

XML_SetUserData(parser, &depth);
XML_SetElementHandler(parser, startElement, endElement);

do {
  void *const buf = XML_GetBuffer(parser, BUFFER_SIZE);
  if (! buf) {
    fprintf(stderr, "Couldn't allocate memory for buffer\n");
    XML_ParserFree(parser);
```

Передайте XML через стандартный ввод. Лицензия примера — MIT (library); upstream-declared KDE BSD buildsystem license for CMake files.

**Форма вызова [`XML_SetUserData`](../document.lm2#L67152):**

```lm2
document\markup\expat\XML_SetUserData(input_parser input_userData)
```

**Реализация C:** [xmlparse.c:2016](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2016)

Источник: [expat.h:706](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-706) · [Адаптер LMX: document.lm2:67146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-67146) · [elements.c:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fexpat%2Fexamples%2Felements.c&lang=ru#line-86)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_ef0ebe7d44df20aa"></a>
## `XML_SetXmlDeclHandler`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Экземпляр XML-разборщика с состоянием разбора и зарегистрированными обработчиками. † |
| `xmldecl` | `XML_XmlDeclHandler` | Обработчик объявлений XML с версией, кодированием и автономностью. † |

```c
XMLPARSEAPI ( void ) XML_SetXmlDeclHandler ( XML_Parser parser , XML_XmlDeclHandler xmldecl )
```

**Нативный результат:** `void`.

**Форма вызова [`XML_SetXmlDeclHandler`](../document.lm2#L66927):**

```lm2
document\markup\expat\XML_SetXmlDeclHandler(input_parser input_xmldecl)
```

**Реализация C:** [xmlparse.c:2259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2259)

Источник: [expat.h:250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-250) · [Адаптер LMX: document.lm2:66920](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66920)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_0295af201fc02376"></a>
## `XML_StopParser`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Экземпляр XML-разборщика с состоянием разбора и зарегистрированными обработчиками. † |
| `resumable` | `XML_Bool` | Истина приостанавливает разбор с возможностью продолжения, ложь окончательно прерывает его. † |

**Тип результата LMX:** `enum_XML_Status`.

```c
XMLPARSEAPI ( enum XML_Status ) XML_StopParser ( XML_Parser parser , XML_Bool resumable )
```

**Нативный результат:** `enum XML_Status`.

**Фрагмент исходного примера:**

```c
                         XML_Content *model) {
  XML_Parser parser = userData;
  const bool success = dumpContentModel(name, model);
  XML_FreeContentModel(parser, model);
  if (! success) {
    XML_StopParser(parser, /* resumable= */ XML_FALSE);
  }
}

int
main(void) {
  XML_Parser parser = XML_ParserCreate(NULL);
  XML_Bool done;
```

Передайте XML через стандартный ввод. Лицензия примера — MIT (library); upstream-declared KDE BSD buildsystem license for CMake files.

**Форма вызова [`XML_StopParser`](../document.lm2#L66621):**

```lm2
document\markup\expat\XML_StopParser(input_parser input_resumable)
```

**Реализация C:** [xmlparse.c:2845](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2845)

Источник: [expat.h:838](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-838) · [Адаптер LMX: document.lm2:66614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66614) · [element_declarations.c:185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fexpat%2Fexamples%2Felement_declarations.c&lang=ru#line-185)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_b343026eaf45adf0"></a>
## `XML_UseForeignDTD`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Экземпляр XML-разборщика с состоянием разбора и зарегистрированными обработчиками. † |
| `useDTD` | `XML_Bool` | Истина запрашивает обработку внешнего DTD даже без объявления внешней части в документе. † |

**Тип результата LMX:** `enum_XML_Error`.

```c
XMLPARSEAPI ( enum XML_Error ) XML_UseForeignDTD ( XML_Parser parser , XML_Bool useDTD )
```

**Нативный результат:** `enum XML_Error`.

**Форма вызова [`XML_UseForeignDTD`](../document.lm2#L66633):**

```lm2
document\markup\expat\XML_UseForeignDTD(input_parser input_useDTD)
```

**Реализация C:** [xmlparse.c:1990](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-1990)

Источник: [expat.h:747](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-747) · [Адаптер LMX: document.lm2:66625](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66625)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_e8720628062353ae"></a>
## `XML_UseParserAsHandlerArg`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Экземпляр XML-разборщика с состоянием разбора и зарегистрированными обработчиками. † |

```c
XMLPARSEAPI ( void ) XML_UseParserAsHandlerArg ( XML_Parser parser )
```

**Нативный результат:** `void`.

**Форма вызова [`XML_UseParserAsHandlerArg`](../document.lm2#L66576):**

```lm2
document\markup\expat\XML_UseParserAsHandlerArg(input_parser)
```

**Реализация C:** [xmlparse.c:1984](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-1984)

Источник: [expat.h:725](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fexpat.h&lang=ru#line-725) · [Адаптер LMX: document.lm2:66562](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66562)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)
