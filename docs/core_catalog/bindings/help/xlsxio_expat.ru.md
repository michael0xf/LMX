# xlsxio:expat — справка по методам

Закреплённая версия исходников: `2.11.0`. Лицензия: MIT (библиотека); для файлов CMake авторы указывают лицензию KDE BSD для системы сборки.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени аргумента, его типу и контексту функции; источники приведены у соответствующей функции.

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

**Форма вызова [`XML_DefaultCurrent`](../document.lm2#L67027):**

```lm2
document\markup\expat\XML_DefaultCurrent(input_parser)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xmlparse.c:3119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-3119)

Источник: [expat.h:685](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L685)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_47aa5b7890ac2eb4"></a>
## `XML_ErrorString`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `code` | `enum_XML_Error` | Код ошибки разбора Expat, для которого запрашивается поясняющий текст. † |

**Тип результата LMX:** `@const_XML_LChar`.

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

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT (библиотека); для файлов CMake авторы указывают лицензию KDE BSD для системы сборки. Пример не запускался (NOT_RUN). Условия запуска: XML в stdin.

**Форма вызова [`XML_ErrorString`](../document.lm2#L67197):**

```lm2
document\markup\expat\XML_ErrorString(input_code)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xmlparse.c:3134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-3134)

Источник: [expat.h:1035](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1035) · [elements.c:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/expat/examples/elements.c#L110)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_580f9c57f65d092f"></a>
## `XML_ExpatVersion`

### Аргументы

Без аргументов.

**Тип результата LMX:** `@const_XML_LChar`.

```c
XMLPARSEAPI ( const XML_LChar * ) XML_ExpatVersion ( void )
```

**Нативный результат:** `const XML_LChar *`.

**Форма вызова [`XML_ExpatVersion`](../document.lm2#L67977):**

```lm2
document\markup\expat\XML_ExpatVersion()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [xmlparse.c:3242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-3242)

Источник: [expat.h:1039](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1039)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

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

**Форма вызова [`XML_ExpatVersionInfo`](../document.lm2#L67961):**

```lm2
document\markup\expat\XML_ExpatVersionInfo()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [xmlparse.c:3261](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-3261)

Источник: [expat.h:1051](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1051)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_c0746902cd2ae0dd"></a>
## `XML_ExternalEntityParserCreate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Экземпляр XML-разборщика с состоянием разбора и зарегистрированными обработчиками. † |
| `context` | `@const_XML_Char` | Контекст ссылки на сущность из обработчика внешней сущности, включая пространства имён и открытые сущности. † |
| `encoding` | `@const_XML_Char` | Явное имя кодирования входных символов либо ноль для определения кодирования XML там, где это разрешено. † |

**Тип результата LMX:** `XML_Parser`.

```c
XMLPARSEAPI ( XML_Parser ) XML_ExternalEntityParserCreate ( XML_Parser parser , const XML_Char * context , const XML_Char * encoding )
```

**Нативный результат:** `XML_Parser`.

**Форма вызова [`XML_ExternalEntityParserCreate`](../document.lm2#L67868):**

```lm2
document\markup\expat\XML_ExternalEntityParserCreate(input_parser input_context input_encoding)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xmlparse.c:1719](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-1719)

Источник: [expat.h:887](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L887)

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

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT (библиотека); для файлов CMake авторы указывают лицензию KDE BSD для системы сборки. Пример не запускался (NOT_RUN). Условия запуска: XML в stdin.

**Форма вызова [`XML_FreeContentModel`](../document.lm2#L67809):**

```lm2
document\markup\expat\XML_FreeContentModel(input_parser input_model)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xmlparse.c:3078](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-3078)

Источник: [expat.h:1014](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1014) · [element_declarations.c:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/expat/examples/element_declarations.c#L183)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_373d980f444c88ae"></a>
## `XML_GetBase`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Экземпляр XML-разборщика с состоянием разбора и зарегистрированными обработчиками. † |

**Тип результата LMX:** `@const_XML_Char`.

```c
XMLPARSEAPI ( const XML_Char * ) XML_GetBase ( XML_Parser parser )
```

**Нативный результат:** `const XML_Char *`.

**Форма вызова [`XML_GetBase`](../document.lm2#L67000):**

```lm2
document\markup\expat\XML_GetBase(input_parser)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xmlparse.c:2040](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2040)

Источник: [expat.h:761](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L761)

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

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT (библиотека); для файлов CMake авторы указывают лицензию KDE BSD для системы сборки. Пример не запускался (NOT_RUN). Условия запуска: XML в stdin.

**Форма вызова [`XML_GetBuffer`](../document.lm2#L67753):**

```lm2
document\markup\expat\XML_GetBuffer(input_parser input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xmlparse.c:2725](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2725)

Источник: [expat.h:793](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L793) · [elements.c:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/expat/examples/elements.c#L90)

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

**Форма вызова [`XML_GetBuffer64`](../document.lm2#L67894):**

```lm2
document\markup\expat\XML_GetBuffer64(input_parser input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xmlparse.c:2738](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2738)

Источник: [expat.h:797](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L797)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_3c8b73831a16ce0a"></a>
## `XML_GetCurrentByteCount`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Экземпляр XML-разборщика с состоянием разбора и зарегистрированными обработчиками. † |

```c
XML_ATTR_DEPRECATED ( "please use XML_GetCurrentByteCount64 instead" ) XMLPARSEAPI ( int ) XML_GetCurrentByteCount ( XML_Parser parser )
```

устарел с Expat 2.9.0.

**Нативный результат:** `XML_ATTR_DEPRECATED ( "please use XML_GetCurrentByteCount64 instead" ) int`.

**Форма вызова `XML_GetCurrentByteCount`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

**Реализация C:** [xmlparse.c:2971](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2971)

Источник: [xmlparse.c:2969](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/xmlparse.c#L2969) · [expat.h:987](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L987)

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

**Форма вызова [`XML_GetCurrentByteCount64`](../document.lm2#L67009):**

```lm2
document\markup\expat\XML_GetCurrentByteCount64(input_parser)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xmlparse.c:2960](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2960)

Источник: [expat.h:989](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L989)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_2e5126f02e2cb4ea"></a>
## `XML_GetCurrentByteIndex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Экземпляр XML-разборщика с состоянием разбора и зарегистрированными обработчиками. † |

```c
XML_ATTR_DEPRECATED ( "please use XML_GetCurrentByteIndex64 instead" ) XMLPARSEAPI ( XML_Index ) XML_GetCurrentByteIndex ( XML_Parser parser )
```

устарел с Expat 2.9.0.

**Нативный результат:** `XML_ATTR_DEPRECATED ( "please use XML_GetCurrentByteIndex64 instead" ) XML_Index`.

**Форма вызова `XML_GetCurrentByteIndex`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

**Реализация C:** [xmlparse.c:2950](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2950)

Источник: [xmlparse.c:2948](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/xmlparse.c#L2948) · [expat.h:979](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L979)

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

**Форма вызова [`XML_GetCurrentByteIndex64`](../document.lm2#L66991):**

```lm2
document\markup\expat\XML_GetCurrentByteIndex64(input_parser)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xmlparse.c:2938](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2938)

Источник: [expat.h:980](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L980)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_8f61b7318e3fdeca"></a>
## `XML_GetCurrentColumnNumber`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Экземпляр XML-разборщика с состоянием разбора и зарегистрированными обработчиками. † |

```c
XML_ATTR_DEPRECATED ( "please use XML_GetCurrentColumnNumber64 instead" ) XMLPARSEAPI ( XML_Size ) XML_GetCurrentColumnNumber ( XML_Parser parser )
```

устарел с Expat 2.9.0.

**Нативный результат:** `XML_ATTR_DEPRECATED ( "please use XML_GetCurrentColumnNumber64 instead" ) XML_Size`.

**Форма вызова `XML_GetCurrentColumnNumber`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

**Реализация C:** [xmlparse.c:3068](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-3068)

Источник: [xmlparse.c:3066](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/xmlparse.c#L3066) · [expat.h:976](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L976)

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

**Форма вызова [`XML_GetCurrentColumnNumber64`](../document.lm2#L67014):**

```lm2
document\markup\expat\XML_GetCurrentColumnNumber64(input_parser)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xmlparse.c:3055](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-3055)

Источник: [expat.h:977](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L977)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_1ad544854b5b006b"></a>
## `XML_GetCurrentLineNumber`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Экземпляр XML-разборщика с состоянием разбора и зарегистрированными обработчиками. † |

```c
XML_ATTR_DEPRECATED ( "please use XML_GetCurrentLineNumber64 instead" ) XMLPARSEAPI ( XML_Size ) XML_GetCurrentLineNumber ( XML_Parser parser )
```

устарел с Expat 2.9.0.

**Нативный результат:** `XML_ATTR_DEPRECATED ( "please use XML_GetCurrentLineNumber64 instead" ) XML_Size`.

**Форма вызова `XML_GetCurrentLineNumber`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

**Реализация C:** [xmlparse.c:3045](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-3045)

Источник: [xmlparse.c:3043](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/xmlparse.c#L3043) · [expat.h:973](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L973)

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

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT (библиотека); для файлов CMake авторы указывают лицензию KDE BSD для системы сборки. Пример не запускался (NOT_RUN). Условия запуска: XML в stdin.

**Форма вызова [`XML_GetCurrentLineNumber64`](../document.lm2#L67019):**

```lm2
document\markup\expat\XML_GetCurrentLineNumber64(input_parser)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xmlparse.c:3032](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-3032)

Источник: [expat.h:974](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L974) · [elements.c:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/expat/examples/elements.c#L109)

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

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT (библиотека); для файлов CMake авторы указывают лицензию KDE BSD для системы сборки. Пример не запускался (NOT_RUN). Условия запуска: XML в stdin.

**Форма вызова [`XML_GetErrorCode`](../document.lm2#L66959):**

```lm2
document\markup\expat\XML_GetErrorCode(input_parser)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xmlparse.c:2931](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2931)

Источник: [expat.h:950](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L950) · [elements.c:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/expat/examples/elements.c#L110)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_11b025eec4a97283"></a>
## `XML_GetFeatureList`

### Аргументы

Без аргументов.

**Тип результата LMX:** `@const_XML_Feature`.

```c
XMLPARSEAPI ( const XML_Feature * ) XML_GetFeatureList ( void )
```

**Нативный результат:** `const XML_Feature *`.

**Форма вызова [`XML_GetFeatureList`](../document.lm2#L67969):**

```lm2
document\markup\expat\XML_GetFeatureList()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [xmlparse.c:3272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-3272)

Источник: [expat.h:1088](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1088)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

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

**Форма вызова [`XML_GetIdAttributeIndex`](../document.lm2#L66977):**

```lm2
document\markup\expat\XML_GetIdAttributeIndex(input_parser)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xmlparse.c:2054](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2054)

Источник: [expat.h:779](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L779)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_bac70aff323f748c"></a>
## `XML_GetInputContext`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Экземпляр XML-разборщика с состоянием разбора и зарегистрированными обработчиками. † |
| `offset` | `@int` | Принимает текущую позицию разбора как байтовое смещение внутри возвращённого буфера контекста. † |
| `size` | `@int` | Принимает полную длину доступного буфера входного контекста в байтах. † |

```c
XML_ATTR_DEPRECATED ( "please use XML_GetInputContext64 instead" ) XMLPARSEAPI ( const char * ) XML_GetInputContext ( XML_Parser parser , int * offset , int * size )
```

устарел с Expat 2.9.0.

**Нативный результат:** `XML_ATTR_DEPRECATED ( "please use XML_GetInputContext64 instead" ) const char *`.

**Форма вызова `XML_GetInputContext`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

**Реализация C:** [xmlparse.c:3000](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-3000)

Источник: [xmlparse.c:2998](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/xmlparse.c#L2998) · [expat.h:1003](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1003)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_dd8288bf54fed455"></a>
## `XML_GetInputContext64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Экземпляр XML-разборщика с состоянием разбора и зарегистрированными обработчиками. † |
| `offset` | `@int64_t` | Принимает текущую позицию разбора как байтовое смещение внутри возвращённого буфера контекста. † |
| `size` | `@uint64_t` | Принимает полную длину доступного буфера входного контекста в байтах. † |

**Тип результата LMX:** `const_char_ptr`.

```c
XMLPARSEAPI ( const char * ) XML_GetInputContext64 ( XML_Parser parser , int64_t * offset , uint64_t * size )
```

**Нативный результат:** `const char *`.

**Форма вызова [`XML_GetInputContext64`](../document.lm2#L67882):**

```lm2
document\markup\expat\XML_GetInputContext64(input_parser input_offset input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xmlparse.c:2979](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2979)

Источник: [expat.h:1005](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1005)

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

**Форма вызова [`XML_GetParsingStatus`](../document.lm2#L67820):**

```lm2
document\markup\expat\XML_GetParsingStatus(input_parser input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xmlparse.c:2923](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2923)

Источник: [expat.h:868](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L868)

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

**Форма вызова [`XML_GetPropertyBool`](../document.lm2#L67671):**

```lm2
document\markup\expat\XML_GetPropertyBool(input_parser input_property input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xmlparse.c:3529](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-3529)

Источник: [expat.h:1107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1107)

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

**Форма вызова [`XML_GetPropertyDouble`](../document.lm2#L67685):**

```lm2
document\markup\expat\XML_GetPropertyDouble(input_parser input_property input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xmlparse.c:3556](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-3556)

Источник: [expat.h:1110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1110)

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

**Форма вызова [`XML_GetPropertyUInt64`](../document.lm2#L67699):**

```lm2
document\markup\expat\XML_GetPropertyUInt64(input_parser input_property input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xmlparse.c:3585](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-3585)

Источник: [expat.h:1113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1113)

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

**Форма вызова [`XML_GetSpecifiedAttributeCount`](../document.lm2#L66982):**

```lm2
document\markup\expat\XML_GetSpecifiedAttributeCount(input_parser)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xmlparse.c:2047](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2047)

Источник: [expat.h:770](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L770)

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

**Форма вызова [`XML_MemFree`](../document.lm2#L67788):**

```lm2
document\markup\expat\XML_MemFree(input_parser input_ptr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xmlparse.c:3108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-3108)

Источник: [expat.h:1027](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1027)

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

Источник: [expat.h:1020](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1020)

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

Источник: [expat.h:1024](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1024)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_05824a9ffe42e3ee"></a>
## `XML_Parse`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Экземпляр XML-разборщика с состоянием разбора и зарегистрированными обработчиками. † |
| `s` | `const_char_ptr` | Очередной закодированный входной фрагмент XML для передачи разборщику. † |
| `len` | `int` | Число байтов текущего входного фрагмента. † |
| `isFinal` | `int` | Ненулевое значение отмечает фрагмент как последний, требуя завершённого XML-документа. † |

**Тип результата LMX:** `enum_XML_Status`.

```c
XMLPARSEAPI ( enum XML_Status ) XML_Parse ( XML_Parser parser , const char * s , int len , int isFinal )
```

**Нативный результат:** `enum XML_Status`.

**Форма вызова [`XML_Parse`](../document.lm2#L67589):**

```lm2
document\markup\expat\XML_Parse(input_parser input_s input_len input_isFinal)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xmlparse.c:2346](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2346)

Источник: [expat.h:786](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L786)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_5e8706ef1c7c4a01"></a>
## `XML_Parse64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Экземпляр XML-разборщика с состоянием разбора и зарегистрированными обработчиками. † |
| `s` | `const_char_ptr` | Очередной закодированный входной фрагмент XML для передачи разборщику. † |
| `len` | `size_t` | Число байтов текущего входного фрагмента. † |
| `isFinal` | `XML_Bool` | Ненулевое значение отмечает фрагмент как последний, требуя завершённого XML-документа. † |

**Тип результата LMX:** `enum_XML_Status`.

```c
XMLPARSEAPI ( enum XML_Status ) XML_Parse64 ( XML_Parser parser , const char * s , size_t len , XML_Bool isFinal )
```

**Нативный результат:** `enum XML_Status`.

**Форма вызова [`XML_Parse64`](../document.lm2#L67605):**

```lm2
document\markup\expat\XML_Parse64(input_parser input_s input_len input_isFinal)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xmlparse.c:2357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2357)

Источник: [expat.h:790](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L790)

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

**Форма вызова [`XML_ParseBuffer`](../document.lm2#L67767):**

```lm2
document\markup\expat\XML_ParseBuffer(input_parser input_len input_isFinal)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xmlparse.c:2606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2606)

Источник: [expat.h:800](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L800)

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

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT (библиотека); для файлов CMake авторы указывают лицензию KDE BSD для системы сборки. Пример не запускался (NOT_RUN). Условия запуска: XML в stdin.

**Форма вызова [`XML_ParseBuffer64`](../document.lm2#L67908):**

```lm2
document\markup\expat\XML_ParseBuffer64(input_parser input_len input_isFinal)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xmlparse.c:2619](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2619)

Источник: [expat.h:804](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L804) · [elements.c:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/expat/examples/elements.c#L107)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_4ee9f74c4d42665e"></a>
## `XML_ParserCreate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `encoding` | `@const_XML_Char` | Явное имя кодирования входных символов либо ноль для определения кодирования XML там, где это разрешено. † |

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

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT (библиотека); для файлов CMake авторы указывают лицензию KDE BSD для системы сборки. Пример не запускался (NOT_RUN). Условия запуска: XML в stdin.

**Форма вызова [`XML_ParserCreate`](../document.lm2#L67987):**

```lm2
document\markup\expat\XML_ParserCreate(input_encoding)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xmlparse.c:1083](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-1083)

Источник: [expat.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L262) · [elements.c:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/expat/examples/elements.c#L77)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_86661bd30cfac284"></a>
## `XML_ParserCreateNS`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `encoding` | `@const_XML_Char` | Явное имя кодирования входных символов либо ноль для определения кодирования XML там, где это разрешено. † |
| `namespaceSeparator` | `XML_Char` | Символ между URI пространства имён и локальным именем в раскрытых именах элементов и атрибутов. † |

**Тип результата LMX:** `XML_Parser`.

```c
XMLPARSEAPI ( XML_Parser ) XML_ParserCreateNS ( const XML_Char * encoding , XML_Char namespaceSeparator )
```

**Нативный результат:** `XML_Parser`.

**Форма вызова [`XML_ParserCreateNS`](../document.lm2#L67938):**

```lm2
document\markup\expat\XML_ParserCreateNS(input_encoding input_namespaceSeparator)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xmlparse.c:1088](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-1088)

Источник: [expat.h:287](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L287)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_62bc54b9f78c93c4"></a>
## `XML_ParserCreate_MM`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `encoding` | `@const_XML_Char` | Явное имя кодирования входных символов либо ноль для определения кодирования XML там, где это разрешено. † |
| `memsuite` | `@const_XML_Memory_Handling_Suite` | Обработчики выделения, изменения размера и освобождения памяти, используемые разборщиком. † |
| `namespaceSeparator` | `@const_XML_Char` | Необязательный указатель на символ разделителя пространства имён либо ноль для отключения раскрытия имён. † |

**Тип результата LMX:** `XML_Parser`.

```c
XMLPARSEAPI ( XML_Parser ) XML_ParserCreate_MM ( const XML_Char * encoding , const XML_Memory_Handling_Suite * memsuite , const XML_Char * namespaceSeparator )
```

**Нативный результат:** `XML_Parser`.

**Форма вызова [`XML_ParserCreate_MM`](../document.lm2#L67952):**

```lm2
document\markup\expat\XML_ParserCreate_MM(input_encoding input_memsuite input_namespaceSeparator)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xmlparse.c:1313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-1313)

Источник: [expat.h:299](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L299)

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

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT (библиотека); для файлов CMake авторы указывают лицензию KDE BSD для системы сборки. Пример не запускался (NOT_RUN). Условия запуска: XML в stdin.

**Форма вызова [`XML_ParserFree`](../document.lm2#L67032):**

```lm2
document\markup\expat\XML_ParserFree(input_parser)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xmlparse.c:1904](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-1904)

Источник: [expat.h:1031](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1031) · [elements.c:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/expat/examples/elements.c#L93)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_4d8855cb3ef63ed4"></a>
## `XML_ParserReset`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Экземпляр XML-разборщика с состоянием разбора и зарегистрированными обработчиками. † |
| `encoding` | `@const_XML_Char` | Явное имя кодирования входных символов либо ноль для определения кодирования XML там, где это разрешено. † |

**Тип результата LMX:** `XML_Bool`.

```c
XMLPARSEAPI ( XML_Bool ) XML_ParserReset ( XML_Parser parser , const XML_Char * encoding )
```

**Нативный результат:** `XML_Bool`.

**Форма вызова [`XML_ParserReset`](../document.lm2#L67843):**

```lm2
document\markup\expat\XML_ParserReset(input_parser input_encoding)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xmlparse.c:1626](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-1626)

Источник: [expat.h:313](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L313)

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

**Форма вызова [`XML_ResumeParser`](../document.lm2#L66968):**

```lm2
document\markup\expat\XML_ResumeParser(input_parser)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xmlparse.c:2881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2881)

Источник: [expat.h:853](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L853)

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

**Форма вызова [`XML_SetAllocTrackerActivationThreshold`](../document.lm2#L67920):**

```lm2
document\markup\expat\XML_SetAllocTrackerActivationThreshold(input_parser input_activationThresholdBytes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xmlparse.c:3417](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-3417)

Источник: [expat.h:1145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1145)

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

**Форма вызова [`XML_SetAllocTrackerMaximumAmplification`](../document.lm2#L67725):**

```lm2
document\markup\expat\XML_SetAllocTrackerMaximumAmplification(input_parser input_maximumAmplificationFactor)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xmlparse.c:3393](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-3393)

Источник: [expat.h:1140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1140)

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

**Форма вызова [`XML_SetAttlistDeclHandler`](../document.lm2#L67248):**

```lm2
document\markup\expat\XML_SetAttlistDeclHandler(input_parser input_attdecl)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xmlparse.c:2247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2247)

Источник: [expat.h:234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L234)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_aaffce21d516dc3e"></a>
## `XML_SetBase`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Экземпляр XML-разборщика с состоянием разбора и зарегистрированными обработчиками. † |
| `base` | `@const_XML_Char` | Базовый URI для разрешения относительных системных идентификаторов внешних сущностей. † |

**Тип результата LMX:** `enum_XML_Status`.

```c
XMLPARSEAPI ( enum XML_Status ) XML_SetBase ( XML_Parser parser , const XML_Char * base )
```

**Нативный результат:** `enum XML_Status`.

**Форма вызова [`XML_SetBase`](../document.lm2#L67832):**

```lm2
document\markup\expat\XML_SetBase(input_parser input_base)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xmlparse.c:2026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2026)

Источник: [expat.h:758](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L758)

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

**Форма вызова [`XML_SetBillionLaughsAttackProtectionActivationThreshold`](../document.lm2#L67926):**

```lm2
document\markup\expat\XML_SetBillionLaughsAttackProtectionActivationThreshold(input_parser input_activationThresholdBytes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xmlparse.c:3365](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-3365)

Источник: [expat.h:1135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1135)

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

**Форма вызова [`XML_SetBillionLaughsAttackProtectionMaximumAmplification`](../document.lm2#L67731):**

```lm2
document\markup\expat\XML_SetBillionLaughsAttackProtectionMaximumAmplification(input_parser input_maximumAmplificationFactor)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xmlparse.c:3341](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-3341)

Источник: [expat.h:1129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1129)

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

**Форма вызова [`XML_SetCdataSectionHandler`](../document.lm2#L67466):**

```lm2
document\markup\expat\XML_SetCdataSectionHandler(input_parser input_start input_end)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xmlparse.c:2102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2102)

Источник: [expat.h:599](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L599)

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

**Форма вызова [`XML_SetCharacterDataHandler`](../document.lm2#L67293):**

```lm2
document\markup\expat\XML_SetCharacterDataHandler(input_parser input_handler)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xmlparse.c:2082](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2082)

Источник: [expat.h:589](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L589)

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

**Форма вызова [`XML_SetCommentHandler`](../document.lm2#L67304):**

```lm2
document\markup\expat\XML_SetCommentHandler(input_parser input_handler)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xmlparse.c:2096](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2096)

Источник: [expat.h:596](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L596)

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

**Форма вызова [`XML_SetDefaultHandler`](../document.lm2#L67315):**

```lm2
document\markup\expat\XML_SetDefaultHandler(input_parser input_handler)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xmlparse.c:2126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2126)

Источник: [expat.h:616](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L616)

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

**Форма вызова [`XML_SetDefaultHandlerExpand`](../document.lm2#L67321):**

```lm2
document\markup\expat\XML_SetDefaultHandlerExpand(input_parser input_handler)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xmlparse.c:2134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2134)

Источник: [expat.h:623](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L623)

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

**Форма вызова [`XML_SetDoctypeDeclHandler`](../document.lm2#L67490):**

```lm2
document\markup\expat\XML_SetDoctypeDeclHandler(input_parser input_start input_end)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xmlparse.c:2142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2142)

Источник: [expat.h:626](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L626)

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

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT (библиотека); для файлов CMake авторы указывают лицензию KDE BSD для системы сборки. Пример не запускался (NOT_RUN). Условия запуска: XML в stdin.

**Форма вызова [`XML_SetElementDeclHandler`](../document.lm2#L67332):**

```lm2
document\markup\expat\XML_SetElementDeclHandler(input_parser input_eldecl)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xmlparse.c:2241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2241)

Источник: [expat.h:219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L219) · [element_declarations.c:200](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/expat/examples/element_declarations.c#L200)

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

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT (библиотека); для файлов CMake авторы указывают лицензию KDE BSD для системы сборки. Пример не запускался (NOT_RUN). Условия запуска: XML в stdin.

**Форма вызова [`XML_SetElementHandler`](../document.lm2#L67514):**

```lm2
document\markup\expat\XML_SetElementHandler(input_parser input_start input_end)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xmlparse.c:2061](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2061)

Источник: [expat.h:579](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L579) · [elements.c:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/expat/examples/elements.c#L87)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_f6690b77df546973"></a>
## `XML_SetEncoding`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Экземпляр XML-разборщика с состоянием разбора и зарегистрированными обработчиками. † |
| `encoding` | `@const_XML_Char` | Явное имя кодирования входных символов либо ноль для определения кодирования XML там, где это разрешено. † |

**Тип результата LMX:** `enum_XML_Status`.

```c
XMLPARSEAPI ( enum XML_Status ) XML_SetEncoding ( XML_Parser parser , const XML_Char * encoding )
```

**Нативный результат:** `enum XML_Status`.

**Форма вызова [`XML_SetEncoding`](../document.lm2#L67854):**

```lm2
document\markup\expat\XML_SetEncoding(input_parser input_encoding)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xmlparse.c:1693](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-1693)

Источник: [expat.h:718](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L718)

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

**Форма вызова [`XML_SetEndCdataSectionHandler`](../document.lm2#L67343):**

```lm2
document\markup\expat\XML_SetEndCdataSectionHandler(input_parser input_end)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xmlparse.c:2119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2119)

Источник: [expat.h:608](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L608)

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

**Форма вызова [`XML_SetEndDoctypeDeclHandler`](../document.lm2#L67354):**

```lm2
document\markup\expat\XML_SetEndDoctypeDeclHandler(input_parser input_end)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xmlparse.c:2158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2158)

Источник: [expat.h:634](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L634)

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

**Форма вызова [`XML_SetEndElementHandler`](../document.lm2#L67365):**

```lm2
document\markup\expat\XML_SetEndElementHandler(input_parser input_handler)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xmlparse.c:2076](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2076)

Источник: [expat.h:586](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L586)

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

**Форма вызова [`XML_SetEndNamespaceDeclHandler`](../document.lm2#L67376):**

```lm2
document\markup\expat\XML_SetEndNamespaceDeclHandler(input_parser input_end)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xmlparse.c:2194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2194)

Источник: [expat.h:653](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L653)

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

**Форма вызова [`XML_SetEntityDeclHandler`](../document.lm2#L67387):**

```lm2
document\markup\expat\XML_SetEntityDeclHandler(input_parser input_handler)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xmlparse.c:2253](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2253)

Источник: [expat.h:396](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L396)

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

**Форма вызова [`XML_SetExternalEntityRefHandler`](../document.lm2#L67398):**

```lm2
document\markup\expat\XML_SetExternalEntityRefHandler(input_parser input_handler)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xmlparse.c:2208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2208)

Источник: [expat.h:661](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L661)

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

**Форма вызова [`XML_SetExternalEntityRefHandlerArg`](../document.lm2#L67778):**

```lm2
document\markup\expat\XML_SetExternalEntityRefHandlerArg(input_parser input_arg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xmlparse.c:2215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2215)

Источник: [expat.h:669](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L669)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_e3adcb4782dc1a7e"></a>
## `XML_SetHashSalt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Экземпляр XML-разборщика с состоянием разбора и зарегистрированными обработчиками. † |
| `hash_salt` | `ulong` | Значение соли для рандомизации внутренних хеш-таблиц разборщика. † |

```c
XML_ATTR_DEPRECATED ( "please use XML_SetHashSalt16Bytes instead" ) XMLPARSEAPI ( int ) XML_SetHashSalt ( XML_Parser parser , unsigned long hash_salt )
```

устарел с Expat 2.8.0.

**Нативный результат:** `XML_ATTR_DEPRECATED ( "please use XML_SetHashSalt16Bytes instead" ) int`.

**Форма вызова `XML_SetHashSalt`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

**Реализация C:** [xmlparse.c:2311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2311)

Источник: [xmlparse.c:2309](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/xmlparse.c#L2309) · [expat.h:934](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L934)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)


<a id="method-capi_b6cc821d0286eb16"></a>
## `XML_SetHashSalt16Bytes`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Экземпляр XML-разборщика с состоянием разбора и зарегистрированными обработчиками. † |
| `entropy` | `const_uint8_t_array_16_parameter` | Шестнадцать байтов энтропии для рандомизации хеш-состояния разборщика. † |

**Тип результата LMX:** `XML_Bool`.

```c
XMLPARSEAPI ( XML_Bool ) XML_SetHashSalt16Bytes ( XML_Parser parser , const uint8_t entropy [ 16 ] )
```

**Нативный результат:** `XML_Bool`.

**Форма вызова [`XML_SetHashSalt16Bytes`](../document.lm2#L67617):**

```lm2
document\markup\expat\XML_SetHashSalt16Bytes(input_parser input_entropy)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xmlparse.c:2316](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2316)

Источник: [expat.h:944](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L944)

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

**Форма вызова [`XML_SetNamespaceDeclHandler`](../document.lm2#L67538):**

```lm2
document\markup\expat\XML_SetNamespaceDeclHandler(input_parser input_start input_end)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xmlparse.c:2177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2177)

Источник: [expat.h:644](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L644)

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

**Форма вызова [`XML_SetNotStandaloneHandler`](../document.lm2#L67409):**

```lm2
document\markup\expat\XML_SetNotStandaloneHandler(input_parser input_handler)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xmlparse.c:2201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2201)

Источник: [expat.h:657](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L657)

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

**Форма вызова [`XML_SetNotationDeclHandler`](../document.lm2#L67420):**

```lm2
document\markup\expat\XML_SetNotationDeclHandler(input_parser input_handler)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xmlparse.c:2171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2171)

Источник: [expat.h:641](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L641)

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

**Форма вызова [`XML_SetParamEntityParsing`](../document.lm2#L67629):**

```lm2
document\markup\expat\XML_SetParamEntityParsing(input_parser input_parsing)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xmlparse.c:2265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2265)

Источник: [expat.h:921](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L921)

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

**Форма вызова [`XML_SetProcessingInstructionHandler`](../document.lm2#L67431):**

```lm2
document\markup\expat\XML_SetProcessingInstructionHandler(input_parser input_handler)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xmlparse.c:2089](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2089)

Источник: [expat.h:593](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L593)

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

**Форма вызова [`XML_SetPropertyBool`](../document.lm2#L67643):**

```lm2
document\markup\expat\XML_SetPropertyBool(input_parser input_property input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xmlparse.c:3447](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-3447)

Источник: [expat.h:1116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1116)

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

**Форма вызова [`XML_SetPropertyDouble`](../document.lm2#L67657):**

```lm2
document\markup\expat\XML_SetPropertyDouble(input_parser input_property input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xmlparse.c:3470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-3470)

Источник: [expat.h:1119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1119)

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

**Форма вызова [`XML_SetPropertyUInt64`](../document.lm2#L67713):**

```lm2
document\markup\expat\XML_SetPropertyUInt64(input_parser input_property input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xmlparse.c:3499](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-3499)

Источник: [expat.h:1122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1122)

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

**Форма вызова [`XML_SetReparseDeferralEnabled`](../document.lm2#L67260):**

```lm2
document\markup\expat\XML_SetReparseDeferralEnabled(input_parser input_enabled)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xmlparse.c:3440](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-3440)

Источник: [expat.h:1151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1151)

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

**Форма вызова [`XML_SetReturnNSTriplet`](../document.lm2#L67742):**

```lm2
document\markup\expat\XML_SetReturnNSTriplet(input_parser input_do_nst)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xmlparse.c:2006](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2006)

Источник: [expat.h:702](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L702)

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

**Форма вызова [`XML_SetSkippedEntityHandler`](../document.lm2#L67442):**

```lm2
document\markup\expat\XML_SetSkippedEntityHandler(input_parser input_handler)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xmlparse.c:2225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2225)

Источник: [expat.h:672](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L672)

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

**Форма вызова [`XML_SetStartCdataSectionHandler`](../document.lm2#L67453):**

```lm2
document\markup\expat\XML_SetStartCdataSectionHandler(input_parser input_start)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xmlparse.c:2112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2112)

Источник: [expat.h:604](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L604)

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

**Форма вызова [`XML_SetStartDoctypeDeclHandler`](../document.lm2#L67477):**

```lm2
document\markup\expat\XML_SetStartDoctypeDeclHandler(input_parser input_start)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xmlparse.c:2151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2151)

Источник: [expat.h:630](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L630)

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

**Форма вызова [`XML_SetStartElementHandler`](../document.lm2#L67501):**

```lm2
document\markup\expat\XML_SetStartElementHandler(input_parser input_handler)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xmlparse.c:2070](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2070)

Источник: [expat.h:583](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L583)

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

**Форма вызова [`XML_SetStartNamespaceDeclHandler`](../document.lm2#L67525):**

```lm2
document\markup\expat\XML_SetStartNamespaceDeclHandler(input_parser input_start)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xmlparse.c:2187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2187)

Источник: [expat.h:649](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L649)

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

**Форма вызова [`XML_SetUnknownEncodingHandler`](../document.lm2#L67551):**

```lm2
document\markup\expat\XML_SetUnknownEncodingHandler(input_parser input_handler input_encodingHandlerData)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xmlparse.c:2232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2232)

Источник: [expat.h:676](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L676)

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

**Форма вызова [`XML_SetUnparsedEntityDeclHandler`](../document.lm2#L67562):**

```lm2
document\markup\expat\XML_SetUnparsedEntityDeclHandler(input_parser input_handler)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xmlparse.c:2164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2164)

Источник: [expat.h:637](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L637)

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

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT (библиотека); для файлов CMake авторы указывают лицензию KDE BSD для системы сборки. Пример не запускался (NOT_RUN). Условия запуска: XML в stdin.

**Форма вызова [`XML_SetUserData`](../document.lm2#L67798):**

```lm2
document\markup\expat\XML_SetUserData(input_parser input_userData)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xmlparse.c:2016](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2016)

Источник: [expat.h:706](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L706) · [elements.c:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/expat/examples/elements.c#L86)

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

**Форма вызова [`XML_SetXmlDeclHandler`](../document.lm2#L67573):**

```lm2
document\markup\expat\XML_SetXmlDeclHandler(input_parser input_xmldecl)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xmlparse.c:2259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2259)

Источник: [expat.h:250](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L250)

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

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT (библиотека); для файлов CMake авторы указывают лицензию KDE BSD для системы сборки. Пример не запускался (NOT_RUN). Условия запуска: XML в stdin.

**Форма вызова [`XML_StopParser`](../document.lm2#L67271):**

```lm2
document\markup\expat\XML_StopParser(input_parser input_resumable)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xmlparse.c:2845](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-2845)

Источник: [expat.h:838](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L838) · [element_declarations.c:185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/expat/examples/element_declarations.c#L185)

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

**Форма вызова [`XML_UseForeignDTD`](../document.lm2#L67282):**

```lm2
document\markup\expat\XML_UseForeignDTD(input_parser input_useDTD)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xmlparse.c:1990](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-1990)

Источник: [expat.h:747](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L747)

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

**Форма вызова [`XML_UseParserAsHandlerArg`](../document.lm2#L67037):**

```lm2
document\markup\expat\XML_UseParserAsHandlerArg(input_parser)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xmlparse.c:1984](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fexpat%2Flib%2Fxmlparse.c&lang=ru#line-1984)

Источник: [expat.h:725](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L725)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Expat](https://ru.wikipedia.org/wiki/Expat) · [Репозиторий: expat](https://github.com/libexpat/libexpat)
