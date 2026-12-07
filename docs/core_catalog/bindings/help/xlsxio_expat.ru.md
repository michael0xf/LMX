# xlsxio:expat — справка по методам

Закреплённая версия исходников: `2.11.0`. Лицензия: MIT (библиотека); для файлов CMake авторы указывают лицензию KDE BSD для системы сборки.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

<a id="method-capi_5e236de9a4cbdf48"></a>
## `XML_DefaultCurrent`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Параметр исходного C-объявления. |

```c
XMLPARSEAPI ( void ) XML_DefaultCurrent ( XML_Parser parser )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
document\markup\expat\XML_DefaultCurrent(parser := input_parser)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [expat.h:685](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L685)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_47aa5b7890ac2eb4"></a>
## `XML_ErrorString`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `code` | `enum XML_Error` | Параметр исходного C-объявления. |

```c
XMLPARSEAPI ( const XML_LChar * ) XML_ErrorString ( enum XML_Error code )
```

**Native result:** `const XML_LChar *`.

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

**Форма вызова:**

```lm2
document\markup\expat\XML_ErrorString(code := input_code)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [expat.h:1035](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1035) · [elements.c:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/expat/examples/elements.c#L110)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_580f9c57f65d092f"></a>
## `XML_ExpatVersion`

### Аргументы

Без аргументов.

```c
XMLPARSEAPI ( const XML_LChar * ) XML_ExpatVersion ( void )
```

**Native result:** `const XML_LChar *`.

**Форма вызова:**

```lm2
document\markup\expat\XML_ExpatVersion()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [expat.h:1039](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1039)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0206c199f66d1c0f"></a>
## `XML_ExpatVersionInfo`

### Аргументы

Без аргументов.

```c
XMLPARSEAPI ( XML_Expat_Version ) XML_ExpatVersionInfo ( void )
```

**Native result:** `XML_Expat_Version`.

**Форма вызова:**

```lm2
document\markup\expat\XML_ExpatVersionInfo()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [expat.h:1051](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1051)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c0746902cd2ae0dd"></a>
## `XML_ExternalEntityParserCreate`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Параметр исходного C-объявления. |
| `context` | `const XML_Char *` | Параметр исходного C-объявления. |
| `encoding` | `const XML_Char *` | Параметр исходного C-объявления. |

```c
XMLPARSEAPI ( XML_Parser ) XML_ExternalEntityParserCreate ( XML_Parser parser , const XML_Char * context , const XML_Char * encoding )
```

**Native result:** `XML_Parser`.

**Форма вызова:**

```lm2
document\markup\expat\XML_ExternalEntityParserCreate(parser := input_parser; context := input_context; encoding := input_encoding)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [expat.h:887](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L887)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_87474315b2bf15c3"></a>
## `XML_FreeContentModel`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Параметр исходного C-объявления. |
| `model` | `XML_Content *` | Параметр исходного C-объявления. |

```c
XMLPARSEAPI ( void ) XML_FreeContentModel ( XML_Parser parser , XML_Content * model )
```

**Native result:** `void`.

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

**Форма вызова:**

```lm2
document\markup\expat\XML_FreeContentModel(parser := input_parser; model := input_model)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [expat.h:1014](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1014) · [element_declarations.c:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/expat/examples/element_declarations.c#L183)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_373d980f444c88ae"></a>
## `XML_GetBase`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Параметр исходного C-объявления. |

```c
XMLPARSEAPI ( const XML_Char * ) XML_GetBase ( XML_Parser parser )
```

**Native result:** `const XML_Char *`.

**Форма вызова:**

```lm2
document\markup\expat\XML_GetBase(parser := input_parser)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [expat.h:761](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L761)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bb3ecd4e78be4eec"></a>
## `XML_GetBuffer`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Параметр исходного C-объявления. |
| `len` | `int` | Параметр исходного C-объявления. |

```c
XMLPARSEAPI ( void * ) XML_GetBuffer ( XML_Parser parser , int len )
```

**Native result:** `void *`.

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

**Форма вызова:**

```lm2
document\markup\expat\XML_GetBuffer(parser := input_parser; len := input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [expat.h:793](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L793) · [elements.c:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/expat/examples/elements.c#L90)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_98c2d91e795620fc"></a>
## `XML_GetBuffer64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Параметр исходного C-объявления. |
| `len` | `size_t` | Параметр исходного C-объявления. |

```c
XMLPARSEAPI ( void * ) XML_GetBuffer64 ( XML_Parser parser , size_t len )
```

**Native result:** `void *`.

**Форма вызова:**

```lm2
document\markup\expat\XML_GetBuffer64(parser := input_parser; len := input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [expat.h:797](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L797)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3c8b73831a16ce0a"></a>
## `XML_GetCurrentByteCount`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Параметр исходного C-объявления. |

```c
XML_ATTR_DEPRECATED ( "please use XML_GetCurrentByteCount64 instead" ) XMLPARSEAPI ( int ) XML_GetCurrentByteCount ( XML_Parser parser )
```

устарел с Expat 2.9.0.

**Native result:** `XML_ATTR_DEPRECATED ( "please use XML_GetCurrentByteCount64 instead" ) int`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

Источник: [xmlparse.c:2969](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/xmlparse.c#L2969) · [expat.h:987](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L987)


<a id="method-capi_fa19884b4c447a37"></a>
## `XML_GetCurrentByteCount64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Параметр исходного C-объявления. |

```c
XMLPARSEAPI ( uint64_t ) XML_GetCurrentByteCount64 ( XML_Parser parser )
```

**Native result:** `uint64_t`.

**Форма вызова:**

```lm2
document\markup\expat\XML_GetCurrentByteCount64(parser := input_parser)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [expat.h:989](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L989)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2e5126f02e2cb4ea"></a>
## `XML_GetCurrentByteIndex`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Параметр исходного C-объявления. |

```c
XML_ATTR_DEPRECATED ( "please use XML_GetCurrentByteIndex64 instead" ) XMLPARSEAPI ( XML_Index ) XML_GetCurrentByteIndex ( XML_Parser parser )
```

устарел с Expat 2.9.0.

**Native result:** `XML_ATTR_DEPRECATED ( "please use XML_GetCurrentByteIndex64 instead" ) XML_Index`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

Источник: [xmlparse.c:2948](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/xmlparse.c#L2948) · [expat.h:979](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L979)


<a id="method-capi_dd08d162f8255bfd"></a>
## `XML_GetCurrentByteIndex64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Параметр исходного C-объявления. |

```c
XMLPARSEAPI ( int64_t ) XML_GetCurrentByteIndex64 ( XML_Parser parser )
```

**Native result:** `int64_t`.

**Форма вызова:**

```lm2
document\markup\expat\XML_GetCurrentByteIndex64(parser := input_parser)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [expat.h:980](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L980)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8f61b7318e3fdeca"></a>
## `XML_GetCurrentColumnNumber`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Параметр исходного C-объявления. |

```c
XML_ATTR_DEPRECATED ( "please use XML_GetCurrentColumnNumber64 instead" ) XMLPARSEAPI ( XML_Size ) XML_GetCurrentColumnNumber ( XML_Parser parser )
```

устарел с Expat 2.9.0.

**Native result:** `XML_ATTR_DEPRECATED ( "please use XML_GetCurrentColumnNumber64 instead" ) XML_Size`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

Источник: [xmlparse.c:3066](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/xmlparse.c#L3066) · [expat.h:976](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L976)


<a id="method-capi_c03f745c58a8484e"></a>
## `XML_GetCurrentColumnNumber64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Параметр исходного C-объявления. |

```c
XMLPARSEAPI ( uint64_t ) XML_GetCurrentColumnNumber64 ( XML_Parser parser )
```

**Native result:** `uint64_t`.

**Форма вызова:**

```lm2
document\markup\expat\XML_GetCurrentColumnNumber64(parser := input_parser)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [expat.h:977](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L977)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1ad544854b5b006b"></a>
## `XML_GetCurrentLineNumber`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Параметр исходного C-объявления. |

```c
XML_ATTR_DEPRECATED ( "please use XML_GetCurrentLineNumber64 instead" ) XMLPARSEAPI ( XML_Size ) XML_GetCurrentLineNumber ( XML_Parser parser )
```

устарел с Expat 2.9.0.

**Native result:** `XML_ATTR_DEPRECATED ( "please use XML_GetCurrentLineNumber64 instead" ) XML_Size`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

Источник: [xmlparse.c:3043](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/xmlparse.c#L3043) · [expat.h:973](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L973)


<a id="method-capi_34b7ef32abb4b031"></a>
## `XML_GetCurrentLineNumber64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Параметр исходного C-объявления. |

```c
XMLPARSEAPI ( uint64_t ) XML_GetCurrentLineNumber64 ( XML_Parser parser )
```

**Native result:** `uint64_t`.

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

**Форма вызова:**

```lm2
document\markup\expat\XML_GetCurrentLineNumber64(parser := input_parser)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [expat.h:974](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L974) · [elements.c:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/expat/examples/elements.c#L109)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_73a8f7b613882994"></a>
## `XML_GetErrorCode`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Параметр исходного C-объявления. |

```c
XMLPARSEAPI ( enum XML_Error ) XML_GetErrorCode ( XML_Parser parser )
```

**Native result:** `enum XML_Error`.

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

**Форма вызова:**

```lm2
document\markup\expat\XML_GetErrorCode(parser := input_parser)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [expat.h:950](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L950) · [elements.c:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/expat/examples/elements.c#L110)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_11b025eec4a97283"></a>
## `XML_GetFeatureList`

### Аргументы

Без аргументов.

```c
XMLPARSEAPI ( const XML_Feature * ) XML_GetFeatureList ( void )
```

**Native result:** `const XML_Feature *`.

**Форма вызова:**

```lm2
document\markup\expat\XML_GetFeatureList()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [expat.h:1088](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1088)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_85a480f05b1d394b"></a>
## `XML_GetIdAttributeIndex`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Параметр исходного C-объявления. |

```c
XMLPARSEAPI ( int ) XML_GetIdAttributeIndex ( XML_Parser parser )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
document\markup\expat\XML_GetIdAttributeIndex(parser := input_parser)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [expat.h:779](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L779)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bac70aff323f748c"></a>
## `XML_GetInputContext`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Параметр исходного C-объявления. |
| `offset` | `int *` | Параметр исходного C-объявления. |
| `size` | `int *` | Параметр исходного C-объявления. |

```c
XML_ATTR_DEPRECATED ( "please use XML_GetInputContext64 instead" ) XMLPARSEAPI ( const char * ) XML_GetInputContext ( XML_Parser parser , int * offset , int * size )
```

устарел с Expat 2.9.0.

**Native result:** `XML_ATTR_DEPRECATED ( "please use XML_GetInputContext64 instead" ) const char *`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

Источник: [xmlparse.c:2998](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/xmlparse.c#L2998) · [expat.h:1003](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1003)


<a id="method-capi_dd8288bf54fed455"></a>
## `XML_GetInputContext64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Параметр исходного C-объявления. |
| `offset` | `int64_t *` | Параметр исходного C-объявления. |
| `size` | `uint64_t *` | Параметр исходного C-объявления. |

```c
XMLPARSEAPI ( const char * ) XML_GetInputContext64 ( XML_Parser parser , int64_t * offset , uint64_t * size )
```

**Native result:** `const char *`.

**Форма вызова:**

```lm2
document\markup\expat\XML_GetInputContext64(parser := input_parser; offset := input_offset; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [expat.h:1005](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1005)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e4b7490eea144f01"></a>
## `XML_GetParsingStatus`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Параметр исходного C-объявления. |
| `status` | `XML_ParsingStatus *` | Параметр исходного C-объявления. |

```c
XMLPARSEAPI ( void ) XML_GetParsingStatus ( XML_Parser parser , XML_ParsingStatus * status )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
document\markup\expat\XML_GetParsingStatus(parser := input_parser; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [expat.h:868](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L868)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_714bed509313ae45"></a>
## `XML_GetPropertyBool`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Параметр исходного C-объявления. |
| `property` | `enum XML_Parser_Property` | Параметр исходного C-объявления. |
| `value` | `XML_Bool *` | Параметр исходного C-объявления. |

```c
XMLPARSEAPI ( enum XML_Prop_Error ) XML_GetPropertyBool ( XML_Parser parser , enum XML_Parser_Property property , XML_Bool * value )
```

**Native result:** `enum XML_Prop_Error`.

**Форма вызова:**

```lm2
document\markup\expat\XML_GetPropertyBool(parser := input_parser; property := input_property; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [expat.h:1107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1107)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_10a19c4c3251c35f"></a>
## `XML_GetPropertyDouble`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Параметр исходного C-объявления. |
| `property` | `enum XML_Parser_Property` | Параметр исходного C-объявления. |
| `value` | `double *` | Параметр исходного C-объявления. |

```c
XMLPARSEAPI ( enum XML_Prop_Error ) XML_GetPropertyDouble ( XML_Parser parser , enum XML_Parser_Property property , double * value )
```

**Native result:** `enum XML_Prop_Error`.

**Форма вызова:**

```lm2
document\markup\expat\XML_GetPropertyDouble(parser := input_parser; property := input_property; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [expat.h:1110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1110)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_165a7bd9809470a1"></a>
## `XML_GetPropertyUInt64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Параметр исходного C-объявления. |
| `property` | `enum XML_Parser_Property` | Параметр исходного C-объявления. |
| `value` | `uint64_t *` | Параметр исходного C-объявления. |

```c
XMLPARSEAPI ( enum XML_Prop_Error ) XML_GetPropertyUInt64 ( XML_Parser parser , enum XML_Parser_Property property , uint64_t * value )
```

**Native result:** `enum XML_Prop_Error`.

**Форма вызова:**

```lm2
document\markup\expat\XML_GetPropertyUInt64(parser := input_parser; property := input_property; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [expat.h:1113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1113)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7ecae66ef4559ba7"></a>
## `XML_GetSpecifiedAttributeCount`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Параметр исходного C-объявления. |

```c
XMLPARSEAPI ( int ) XML_GetSpecifiedAttributeCount ( XML_Parser parser )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
document\markup\expat\XML_GetSpecifiedAttributeCount(parser := input_parser)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [expat.h:770](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L770)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7704fc04908fea29"></a>
## `XML_MemFree`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Параметр исходного C-объявления. |
| `ptr` | `void *` | Параметр исходного C-объявления. |

```c
XMLPARSEAPI ( void ) XML_MemFree ( XML_Parser parser , void * ptr )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
document\markup\expat\XML_MemFree(parser := input_parser; ptr := input_ptr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [expat.h:1027](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1027)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d7a9b4b51bc49ae8"></a>
## `XML_MemMalloc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Параметр исходного C-объявления. |
| `size` | `size_t` | Параметр исходного C-объявления. |

```c
XMLPARSEAPI ( void * ) XML_ATTR_MALLOC XML_ATTR_ALLOC_SIZE ( 2 ) XML_MemMalloc ( XML_Parser parser , size_t size )
```

**Native result:** `void * XML_ATTR_MALLOC XML_ATTR_ALLOC_SIZE ( 2 )`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [expat.h:1020](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1020)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7bd378b9cde779d8"></a>
## `XML_MemRealloc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Параметр исходного C-объявления. |
| `ptr` | `void *` | Параметр исходного C-объявления. |
| `size` | `size_t` | Параметр исходного C-объявления. |

```c
XMLPARSEAPI ( void * ) XML_ATTR_ALLOC_SIZE ( 3 ) XML_MemRealloc ( XML_Parser parser , void * ptr , size_t size )
```

**Native result:** `void * XML_ATTR_ALLOC_SIZE ( 3 )`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [expat.h:1024](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1024)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_05824a9ffe42e3ee"></a>
## `XML_Parse`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Параметр исходного C-объявления. |
| `s` | `const char *` | Параметр исходного C-объявления. |
| `len` | `int` | Параметр исходного C-объявления. |
| `isFinal` | `int` | Параметр исходного C-объявления. |

```c
XMLPARSEAPI ( enum XML_Status ) XML_Parse ( XML_Parser parser , const char * s , int len , int isFinal )
```

**Native result:** `enum XML_Status`.

**Форма вызова:**

```lm2
document\markup\expat\XML_Parse(parser := input_parser; s := input_s; len := input_len; isFinal := input_isFinal)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [expat.h:786](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L786)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5e8706ef1c7c4a01"></a>
## `XML_Parse64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Параметр исходного C-объявления. |
| `s` | `const char *` | Параметр исходного C-объявления. |
| `len` | `size_t` | Параметр исходного C-объявления. |
| `isFinal` | `XML_Bool` | Параметр исходного C-объявления. |

```c
XMLPARSEAPI ( enum XML_Status ) XML_Parse64 ( XML_Parser parser , const char * s , size_t len , XML_Bool isFinal )
```

**Native result:** `enum XML_Status`.

**Форма вызова:**

```lm2
document\markup\expat\XML_Parse64(parser := input_parser; s := input_s; len := input_len; isFinal := input_isFinal)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [expat.h:790](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L790)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0b4f821583baddb2"></a>
## `XML_ParseBuffer`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Параметр исходного C-объявления. |
| `len` | `int` | Параметр исходного C-объявления. |
| `isFinal` | `int` | Параметр исходного C-объявления. |

```c
XMLPARSEAPI ( enum XML_Status ) XML_ParseBuffer ( XML_Parser parser , int len , int isFinal )
```

**Native result:** `enum XML_Status`.

**Форма вызова:**

```lm2
document\markup\expat\XML_ParseBuffer(parser := input_parser; len := input_len; isFinal := input_isFinal)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [expat.h:800](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L800)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_49d7a904d935c5d9"></a>
## `XML_ParseBuffer64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Параметр исходного C-объявления. |
| `len` | `size_t` | Параметр исходного C-объявления. |
| `isFinal` | `XML_Bool` | Параметр исходного C-объявления. |

```c
XMLPARSEAPI ( enum XML_Status ) XML_ParseBuffer64 ( XML_Parser parser , size_t len , XML_Bool isFinal )
```

**Native result:** `enum XML_Status`.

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

**Форма вызова:**

```lm2
document\markup\expat\XML_ParseBuffer64(parser := input_parser; len := input_len; isFinal := input_isFinal)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [expat.h:804](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L804) · [elements.c:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/expat/examples/elements.c#L107)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4ee9f74c4d42665e"></a>
## `XML_ParserCreate`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `encoding` | `const XML_Char *` | Параметр исходного C-объявления. |

```c
XMLPARSEAPI ( XML_Parser ) XML_ParserCreate ( const XML_Char * encoding )
```

**Native result:** `XML_Parser`.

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

**Форма вызова:**

```lm2
document\markup\expat\XML_ParserCreate(encoding := input_encoding)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [expat.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L262) · [elements.c:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/expat/examples/elements.c#L77)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_86661bd30cfac284"></a>
## `XML_ParserCreateNS`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `encoding` | `const XML_Char *` | Параметр исходного C-объявления. |
| `namespaceSeparator` | `XML_Char` | Параметр исходного C-объявления. |

```c
XMLPARSEAPI ( XML_Parser ) XML_ParserCreateNS ( const XML_Char * encoding , XML_Char namespaceSeparator )
```

**Native result:** `XML_Parser`.

**Форма вызова:**

```lm2
document\markup\expat\XML_ParserCreateNS(encoding := input_encoding; namespaceSeparator := input_namespaceSeparator)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [expat.h:287](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L287)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_62bc54b9f78c93c4"></a>
## `XML_ParserCreate_MM`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `encoding` | `const XML_Char *` | Параметр исходного C-объявления. |
| `memsuite` | `const XML_Memory_Handling_Suite *` | Параметр исходного C-объявления. |
| `namespaceSeparator` | `const XML_Char *` | Параметр исходного C-объявления. |

```c
XMLPARSEAPI ( XML_Parser ) XML_ParserCreate_MM ( const XML_Char * encoding , const XML_Memory_Handling_Suite * memsuite , const XML_Char * namespaceSeparator )
```

**Native result:** `XML_Parser`.

**Форма вызова:**

```lm2
document\markup\expat\XML_ParserCreate_MM(encoding := input_encoding; memsuite := input_memsuite; namespaceSeparator := input_namespaceSeparator)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [expat.h:299](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L299)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f0c0f3421de2450d"></a>
## `XML_ParserFree`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Параметр исходного C-объявления. |

```c
XMLPARSEAPI ( void ) XML_ParserFree ( XML_Parser parser )
```

**Native result:** `void`.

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

**Форма вызова:**

```lm2
document\markup\expat\XML_ParserFree(parser := input_parser)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [expat.h:1031](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1031) · [elements.c:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/expat/examples/elements.c#L93)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4d8855cb3ef63ed4"></a>
## `XML_ParserReset`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Параметр исходного C-объявления. |
| `encoding` | `const XML_Char *` | Параметр исходного C-объявления. |

```c
XMLPARSEAPI ( XML_Bool ) XML_ParserReset ( XML_Parser parser , const XML_Char * encoding )
```

**Native result:** `XML_Bool`.

**Форма вызова:**

```lm2
document\markup\expat\XML_ParserReset(parser := input_parser; encoding := input_encoding)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [expat.h:313](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L313)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fb0a37ff6a66a134"></a>
## `XML_ResumeParser`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Параметр исходного C-объявления. |

```c
XMLPARSEAPI ( enum XML_Status ) XML_ResumeParser ( XML_Parser parser )
```

**Native result:** `enum XML_Status`.

**Форма вызова:**

```lm2
document\markup\expat\XML_ResumeParser(parser := input_parser)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [expat.h:853](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L853)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a767b61602670e98"></a>
## `XML_SetAllocTrackerActivationThreshold`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Параметр исходного C-объявления. |
| `activationThresholdBytes` | `unsigned long long` | Параметр исходного C-объявления. |

```c
XMLPARSEAPI ( XML_Bool ) XML_SetAllocTrackerActivationThreshold ( XML_Parser parser , unsigned long long activationThresholdBytes )
```

**Native result:** `XML_Bool`.

**Форма вызова:**

```lm2
document\markup\expat\XML_SetAllocTrackerActivationThreshold(parser := input_parser; activationThresholdBytes := input_activationThresholdBytes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [expat.h:1145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1145)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2592bf059f378030"></a>
## `XML_SetAllocTrackerMaximumAmplification`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Параметр исходного C-объявления. |
| `maximumAmplificationFactor` | `float` | Параметр исходного C-объявления. |

```c
XMLPARSEAPI ( XML_Bool ) XML_SetAllocTrackerMaximumAmplification ( XML_Parser parser , float maximumAmplificationFactor )
```

**Native result:** `XML_Bool`.

**Форма вызова:**

```lm2
document\markup\expat\XML_SetAllocTrackerMaximumAmplification(parser := input_parser; maximumAmplificationFactor := input_maximumAmplificationFactor)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [expat.h:1140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1140)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e8787e17092ed803"></a>
## `XML_SetAttlistDeclHandler`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Параметр исходного C-объявления. |
| `attdecl` | `XML_AttlistDeclHandler` | Параметр исходного C-объявления. |

```c
XMLPARSEAPI ( void ) XML_SetAttlistDeclHandler ( XML_Parser parser , XML_AttlistDeclHandler attdecl )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
document\markup\expat\XML_SetAttlistDeclHandler(parser := input_parser; attdecl := input_attdecl)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [expat.h:234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L234)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_aaffce21d516dc3e"></a>
## `XML_SetBase`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Параметр исходного C-объявления. |
| `base` | `const XML_Char *` | Параметр исходного C-объявления. |

```c
XMLPARSEAPI ( enum XML_Status ) XML_SetBase ( XML_Parser parser , const XML_Char * base )
```

**Native result:** `enum XML_Status`.

**Форма вызова:**

```lm2
document\markup\expat\XML_SetBase(parser := input_parser; base := input_base)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [expat.h:758](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L758)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_48901735b112caa2"></a>
## `XML_SetBillionLaughsAttackProtectionActivationThreshold`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Параметр исходного C-объявления. |
| `activationThresholdBytes` | `unsigned long long` | Параметр исходного C-объявления. |

```c
XMLPARSEAPI ( XML_Bool ) XML_SetBillionLaughsAttackProtectionActivationThreshold ( XML_Parser parser , unsigned long long activationThresholdBytes )
```

**Native result:** `XML_Bool`.

**Форма вызова:**

```lm2
document\markup\expat\XML_SetBillionLaughsAttackProtectionActivationThreshold(parser := input_parser; activationThresholdBytes := input_activationThresholdBytes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [expat.h:1135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1135)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_40989275a185221d"></a>
## `XML_SetBillionLaughsAttackProtectionMaximumAmplification`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Параметр исходного C-объявления. |
| `maximumAmplificationFactor` | `float` | Параметр исходного C-объявления. |

```c
XMLPARSEAPI ( XML_Bool ) XML_SetBillionLaughsAttackProtectionMaximumAmplification ( XML_Parser parser , float maximumAmplificationFactor )
```

**Native result:** `XML_Bool`.

**Форма вызова:**

```lm2
document\markup\expat\XML_SetBillionLaughsAttackProtectionMaximumAmplification(parser := input_parser; maximumAmplificationFactor := input_maximumAmplificationFactor)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [expat.h:1129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1129)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_728d60d2550eb950"></a>
## `XML_SetCdataSectionHandler`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Параметр исходного C-объявления. |
| `start` | `XML_StartCdataSectionHandler` | Параметр исходного C-объявления. |
| `end` | `XML_EndCdataSectionHandler` | Параметр исходного C-объявления. |

```c
XMLPARSEAPI ( void ) XML_SetCdataSectionHandler ( XML_Parser parser , XML_StartCdataSectionHandler start , XML_EndCdataSectionHandler end )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
document\markup\expat\XML_SetCdataSectionHandler(parser := input_parser; start := input_start; end := input_end)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [expat.h:599](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L599)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c6799fae3f8c5fa1"></a>
## `XML_SetCharacterDataHandler`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Параметр исходного C-объявления. |
| `handler` | `XML_CharacterDataHandler` | Параметр исходного C-объявления. |

```c
XMLPARSEAPI ( void ) XML_SetCharacterDataHandler ( XML_Parser parser , XML_CharacterDataHandler handler )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
document\markup\expat\XML_SetCharacterDataHandler(parser := input_parser; handler := input_handler)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [expat.h:589](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L589)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_be0afb9d2301c46f"></a>
## `XML_SetCommentHandler`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Параметр исходного C-объявления. |
| `handler` | `XML_CommentHandler` | Параметр исходного C-объявления. |

```c
XMLPARSEAPI ( void ) XML_SetCommentHandler ( XML_Parser parser , XML_CommentHandler handler )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
document\markup\expat\XML_SetCommentHandler(parser := input_parser; handler := input_handler)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [expat.h:596](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L596)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_dd25818782d71bf5"></a>
## `XML_SetDefaultHandler`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Параметр исходного C-объявления. |
| `handler` | `XML_DefaultHandler` | Параметр исходного C-объявления. |

```c
XMLPARSEAPI ( void ) XML_SetDefaultHandler ( XML_Parser parser , XML_DefaultHandler handler )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
document\markup\expat\XML_SetDefaultHandler(parser := input_parser; handler := input_handler)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [expat.h:616](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L616)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1336f1937a8971c3"></a>
## `XML_SetDefaultHandlerExpand`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Параметр исходного C-объявления. |
| `handler` | `XML_DefaultHandler` | Параметр исходного C-объявления. |

```c
XMLPARSEAPI ( void ) XML_SetDefaultHandlerExpand ( XML_Parser parser , XML_DefaultHandler handler )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
document\markup\expat\XML_SetDefaultHandlerExpand(parser := input_parser; handler := input_handler)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [expat.h:623](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L623)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7ebb3ba4a5a246bc"></a>
## `XML_SetDoctypeDeclHandler`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Параметр исходного C-объявления. |
| `start` | `XML_StartDoctypeDeclHandler` | Параметр исходного C-объявления. |
| `end` | `XML_EndDoctypeDeclHandler` | Параметр исходного C-объявления. |

```c
XMLPARSEAPI ( void ) XML_SetDoctypeDeclHandler ( XML_Parser parser , XML_StartDoctypeDeclHandler start , XML_EndDoctypeDeclHandler end )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
document\markup\expat\XML_SetDoctypeDeclHandler(parser := input_parser; start := input_start; end := input_end)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [expat.h:626](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L626)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3bfa2aea74fd02d2"></a>
## `XML_SetElementDeclHandler`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Параметр исходного C-объявления. |
| `eldecl` | `XML_ElementDeclHandler` | Параметр исходного C-объявления. |

```c
XMLPARSEAPI ( void ) XML_SetElementDeclHandler ( XML_Parser parser , XML_ElementDeclHandler eldecl )
```

**Native result:** `void`.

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

**Форма вызова:**

```lm2
document\markup\expat\XML_SetElementDeclHandler(parser := input_parser; eldecl := input_eldecl)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [expat.h:219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L219) · [element_declarations.c:200](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/expat/examples/element_declarations.c#L200)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2e2aa41854eb3787"></a>
## `XML_SetElementHandler`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Параметр исходного C-объявления. |
| `start` | `XML_StartElementHandler` | Параметр исходного C-объявления. |
| `end` | `XML_EndElementHandler` | Параметр исходного C-объявления. |

```c
XMLPARSEAPI ( void ) XML_SetElementHandler ( XML_Parser parser , XML_StartElementHandler start , XML_EndElementHandler end )
```

**Native result:** `void`.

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

**Форма вызова:**

```lm2
document\markup\expat\XML_SetElementHandler(parser := input_parser; start := input_start; end := input_end)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [expat.h:579](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L579) · [elements.c:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/expat/examples/elements.c#L87)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f6690b77df546973"></a>
## `XML_SetEncoding`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Параметр исходного C-объявления. |
| `encoding` | `const XML_Char *` | Параметр исходного C-объявления. |

```c
XMLPARSEAPI ( enum XML_Status ) XML_SetEncoding ( XML_Parser parser , const XML_Char * encoding )
```

**Native result:** `enum XML_Status`.

**Форма вызова:**

```lm2
document\markup\expat\XML_SetEncoding(parser := input_parser; encoding := input_encoding)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [expat.h:718](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L718)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_dee98d1c89ec874d"></a>
## `XML_SetEndCdataSectionHandler`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Параметр исходного C-объявления. |
| `end` | `XML_EndCdataSectionHandler` | Параметр исходного C-объявления. |

```c
XMLPARSEAPI ( void ) XML_SetEndCdataSectionHandler ( XML_Parser parser , XML_EndCdataSectionHandler end )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
document\markup\expat\XML_SetEndCdataSectionHandler(parser := input_parser; end := input_end)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [expat.h:608](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L608)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a6c38536e31815c5"></a>
## `XML_SetEndDoctypeDeclHandler`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Параметр исходного C-объявления. |
| `end` | `XML_EndDoctypeDeclHandler` | Параметр исходного C-объявления. |

```c
XMLPARSEAPI ( void ) XML_SetEndDoctypeDeclHandler ( XML_Parser parser , XML_EndDoctypeDeclHandler end )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
document\markup\expat\XML_SetEndDoctypeDeclHandler(parser := input_parser; end := input_end)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [expat.h:634](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L634)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0d0ec409060bdff5"></a>
## `XML_SetEndElementHandler`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Параметр исходного C-объявления. |
| `handler` | `XML_EndElementHandler` | Параметр исходного C-объявления. |

```c
XMLPARSEAPI ( void ) XML_SetEndElementHandler ( XML_Parser parser , XML_EndElementHandler handler )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
document\markup\expat\XML_SetEndElementHandler(parser := input_parser; handler := input_handler)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [expat.h:586](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L586)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_484ddf04e0aaf05d"></a>
## `XML_SetEndNamespaceDeclHandler`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Параметр исходного C-объявления. |
| `end` | `XML_EndNamespaceDeclHandler` | Параметр исходного C-объявления. |

```c
XMLPARSEAPI ( void ) XML_SetEndNamespaceDeclHandler ( XML_Parser parser , XML_EndNamespaceDeclHandler end )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
document\markup\expat\XML_SetEndNamespaceDeclHandler(parser := input_parser; end := input_end)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [expat.h:653](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L653)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_965075ee6f9785fd"></a>
## `XML_SetEntityDeclHandler`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Параметр исходного C-объявления. |
| `handler` | `XML_EntityDeclHandler` | Параметр исходного C-объявления. |

```c
XMLPARSEAPI ( void ) XML_SetEntityDeclHandler ( XML_Parser parser , XML_EntityDeclHandler handler )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
document\markup\expat\XML_SetEntityDeclHandler(parser := input_parser; handler := input_handler)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [expat.h:396](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L396)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b25eff3919e44acf"></a>
## `XML_SetExternalEntityRefHandler`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Параметр исходного C-объявления. |
| `handler` | `XML_ExternalEntityRefHandler` | Параметр исходного C-объявления. |

```c
XMLPARSEAPI ( void ) XML_SetExternalEntityRefHandler ( XML_Parser parser , XML_ExternalEntityRefHandler handler )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
document\markup\expat\XML_SetExternalEntityRefHandler(parser := input_parser; handler := input_handler)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [expat.h:661](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L661)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1c22ae0285a72254"></a>
## `XML_SetExternalEntityRefHandlerArg`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Параметр исходного C-объявления. |
| `arg` | `void *` | Параметр исходного C-объявления. |

```c
XMLPARSEAPI ( void ) XML_SetExternalEntityRefHandlerArg ( XML_Parser parser , void * arg )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
document\markup\expat\XML_SetExternalEntityRefHandlerArg(parser := input_parser; arg := input_arg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [expat.h:669](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L669)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e3adcb4782dc1a7e"></a>
## `XML_SetHashSalt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Параметр исходного C-объявления. |
| `hash_salt` | `unsigned long` | Параметр исходного C-объявления. |

```c
XML_ATTR_DEPRECATED ( "please use XML_SetHashSalt16Bytes instead" ) XMLPARSEAPI ( int ) XML_SetHashSalt ( XML_Parser parser , unsigned long hash_salt )
```

устарел с Expat 2.8.0.

**Native result:** `XML_ATTR_DEPRECATED ( "please use XML_SetHashSalt16Bytes instead" ) int`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

Источник: [xmlparse.c:2309](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/xmlparse.c#L2309) · [expat.h:934](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L934)


<a id="method-capi_b6cc821d0286eb16"></a>
## `XML_SetHashSalt16Bytes`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Параметр исходного C-объявления. |
| `entropy` | `const uint8_t [ 16 ]` | Параметр исходного C-объявления. |

```c
XMLPARSEAPI ( XML_Bool ) XML_SetHashSalt16Bytes ( XML_Parser parser , const uint8_t entropy [ 16 ] )
```

**Native result:** `XML_Bool`.

**Форма вызова:**

```lm2
document\markup\expat\XML_SetHashSalt16Bytes(parser := input_parser; entropy := input_entropy)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [expat.h:944](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L944)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b250b4e07ab4975a"></a>
## `XML_SetNamespaceDeclHandler`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Параметр исходного C-объявления. |
| `start` | `XML_StartNamespaceDeclHandler` | Параметр исходного C-объявления. |
| `end` | `XML_EndNamespaceDeclHandler` | Параметр исходного C-объявления. |

```c
XMLPARSEAPI ( void ) XML_SetNamespaceDeclHandler ( XML_Parser parser , XML_StartNamespaceDeclHandler start , XML_EndNamespaceDeclHandler end )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
document\markup\expat\XML_SetNamespaceDeclHandler(parser := input_parser; start := input_start; end := input_end)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [expat.h:644](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L644)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_efdc3dc869b1a84d"></a>
## `XML_SetNotStandaloneHandler`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Параметр исходного C-объявления. |
| `handler` | `XML_NotStandaloneHandler` | Параметр исходного C-объявления. |

```c
XMLPARSEAPI ( void ) XML_SetNotStandaloneHandler ( XML_Parser parser , XML_NotStandaloneHandler handler )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
document\markup\expat\XML_SetNotStandaloneHandler(parser := input_parser; handler := input_handler)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [expat.h:657](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L657)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ce7de13d8d9cda3a"></a>
## `XML_SetNotationDeclHandler`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Параметр исходного C-объявления. |
| `handler` | `XML_NotationDeclHandler` | Параметр исходного C-объявления. |

```c
XMLPARSEAPI ( void ) XML_SetNotationDeclHandler ( XML_Parser parser , XML_NotationDeclHandler handler )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
document\markup\expat\XML_SetNotationDeclHandler(parser := input_parser; handler := input_handler)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [expat.h:641](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L641)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_62c9b326f1331e78"></a>
## `XML_SetParamEntityParsing`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Параметр исходного C-объявления. |
| `parsing` | `enum XML_ParamEntityParsing` | Параметр исходного C-объявления. |

```c
XMLPARSEAPI ( int ) XML_SetParamEntityParsing ( XML_Parser parser , enum XML_ParamEntityParsing parsing )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
document\markup\expat\XML_SetParamEntityParsing(parser := input_parser; parsing := input_parsing)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [expat.h:921](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L921)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_eabd178e02e3e11f"></a>
## `XML_SetProcessingInstructionHandler`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Параметр исходного C-объявления. |
| `handler` | `XML_ProcessingInstructionHandler` | Параметр исходного C-объявления. |

```c
XMLPARSEAPI ( void ) XML_SetProcessingInstructionHandler ( XML_Parser parser , XML_ProcessingInstructionHandler handler )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
document\markup\expat\XML_SetProcessingInstructionHandler(parser := input_parser; handler := input_handler)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [expat.h:593](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L593)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f7993c84d3164ab8"></a>
## `XML_SetPropertyBool`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Параметр исходного C-объявления. |
| `property` | `enum XML_Parser_Property` | Параметр исходного C-объявления. |
| `value` | `XML_Bool` | Параметр исходного C-объявления. |

```c
XMLPARSEAPI ( enum XML_Prop_Error ) XML_SetPropertyBool ( XML_Parser parser , enum XML_Parser_Property property , XML_Bool value )
```

**Native result:** `enum XML_Prop_Error`.

**Форма вызова:**

```lm2
document\markup\expat\XML_SetPropertyBool(parser := input_parser; property := input_property; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [expat.h:1116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1116)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_47372c1b3b48b66b"></a>
## `XML_SetPropertyDouble`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Параметр исходного C-объявления. |
| `property` | `enum XML_Parser_Property` | Параметр исходного C-объявления. |
| `value` | `double` | Параметр исходного C-объявления. |

```c
XMLPARSEAPI ( enum XML_Prop_Error ) XML_SetPropertyDouble ( XML_Parser parser , enum XML_Parser_Property property , double value )
```

**Native result:** `enum XML_Prop_Error`.

**Форма вызова:**

```lm2
document\markup\expat\XML_SetPropertyDouble(parser := input_parser; property := input_property; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [expat.h:1119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1119)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b64ff9a5959b8413"></a>
## `XML_SetPropertyUInt64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Параметр исходного C-объявления. |
| `property` | `enum XML_Parser_Property` | Параметр исходного C-объявления. |
| `value` | `uint64_t` | Параметр исходного C-объявления. |

```c
XMLPARSEAPI ( enum XML_Prop_Error ) XML_SetPropertyUInt64 ( XML_Parser parser , enum XML_Parser_Property property , uint64_t value )
```

**Native result:** `enum XML_Prop_Error`.

**Форма вызова:**

```lm2
document\markup\expat\XML_SetPropertyUInt64(parser := input_parser; property := input_property; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [expat.h:1122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1122)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8bf773e1af9d9c4d"></a>
## `XML_SetReparseDeferralEnabled`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Параметр исходного C-объявления. |
| `enabled` | `XML_Bool` | Параметр исходного C-объявления. |

```c
XMLPARSEAPI ( XML_Bool ) XML_SetReparseDeferralEnabled ( XML_Parser parser , XML_Bool enabled )
```

**Native result:** `XML_Bool`.

**Форма вызова:**

```lm2
document\markup\expat\XML_SetReparseDeferralEnabled(parser := input_parser; enabled := input_enabled)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [expat.h:1151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1151)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1eeb86dc0a90d0ba"></a>
## `XML_SetReturnNSTriplet`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Параметр исходного C-объявления. |
| `do_nst` | `int` | Параметр исходного C-объявления. |

```c
XMLPARSEAPI ( void ) XML_SetReturnNSTriplet ( XML_Parser parser , int do_nst )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
document\markup\expat\XML_SetReturnNSTriplet(parser := input_parser; do_nst := input_do_nst)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [expat.h:702](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L702)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ffeabc04a4a77d5b"></a>
## `XML_SetSkippedEntityHandler`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Параметр исходного C-объявления. |
| `handler` | `XML_SkippedEntityHandler` | Параметр исходного C-объявления. |

```c
XMLPARSEAPI ( void ) XML_SetSkippedEntityHandler ( XML_Parser parser , XML_SkippedEntityHandler handler )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
document\markup\expat\XML_SetSkippedEntityHandler(parser := input_parser; handler := input_handler)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [expat.h:672](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L672)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_08500afb4606471b"></a>
## `XML_SetStartCdataSectionHandler`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Параметр исходного C-объявления. |
| `start` | `XML_StartCdataSectionHandler` | Параметр исходного C-объявления. |

```c
XMLPARSEAPI ( void ) XML_SetStartCdataSectionHandler ( XML_Parser parser , XML_StartCdataSectionHandler start )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
document\markup\expat\XML_SetStartCdataSectionHandler(parser := input_parser; start := input_start)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [expat.h:604](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L604)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_854408799efbcc16"></a>
## `XML_SetStartDoctypeDeclHandler`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Параметр исходного C-объявления. |
| `start` | `XML_StartDoctypeDeclHandler` | Параметр исходного C-объявления. |

```c
XMLPARSEAPI ( void ) XML_SetStartDoctypeDeclHandler ( XML_Parser parser , XML_StartDoctypeDeclHandler start )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
document\markup\expat\XML_SetStartDoctypeDeclHandler(parser := input_parser; start := input_start)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [expat.h:630](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L630)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_28d1d33903a48ba3"></a>
## `XML_SetStartElementHandler`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Параметр исходного C-объявления. |
| `handler` | `XML_StartElementHandler` | Параметр исходного C-объявления. |

```c
XMLPARSEAPI ( void ) XML_SetStartElementHandler ( XML_Parser parser , XML_StartElementHandler handler )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
document\markup\expat\XML_SetStartElementHandler(parser := input_parser; handler := input_handler)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [expat.h:583](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L583)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a8d752857e97365f"></a>
## `XML_SetStartNamespaceDeclHandler`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Параметр исходного C-объявления. |
| `start` | `XML_StartNamespaceDeclHandler` | Параметр исходного C-объявления. |

```c
XMLPARSEAPI ( void ) XML_SetStartNamespaceDeclHandler ( XML_Parser parser , XML_StartNamespaceDeclHandler start )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
document\markup\expat\XML_SetStartNamespaceDeclHandler(parser := input_parser; start := input_start)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [expat.h:649](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L649)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ffa691af2a3a42cc"></a>
## `XML_SetUnknownEncodingHandler`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Параметр исходного C-объявления. |
| `handler` | `XML_UnknownEncodingHandler` | Параметр исходного C-объявления. |
| `encodingHandlerData` | `void *` | Параметр исходного C-объявления. |

```c
XMLPARSEAPI ( void ) XML_SetUnknownEncodingHandler ( XML_Parser parser , XML_UnknownEncodingHandler handler , void * encodingHandlerData )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
document\markup\expat\XML_SetUnknownEncodingHandler(parser := input_parser; handler := input_handler; encodingHandlerData := input_encodingHandlerData)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [expat.h:676](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L676)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5ea75af69220e706"></a>
## `XML_SetUnparsedEntityDeclHandler`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Параметр исходного C-объявления. |
| `handler` | `XML_UnparsedEntityDeclHandler` | Параметр исходного C-объявления. |

```c
XMLPARSEAPI ( void ) XML_SetUnparsedEntityDeclHandler ( XML_Parser parser , XML_UnparsedEntityDeclHandler handler )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
document\markup\expat\XML_SetUnparsedEntityDeclHandler(parser := input_parser; handler := input_handler)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [expat.h:637](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L637)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_80fe0daacd35fea2"></a>
## `XML_SetUserData`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Параметр исходного C-объявления. |
| `userData` | `void *` | Параметр исходного C-объявления. |

```c
XMLPARSEAPI ( void ) XML_SetUserData ( XML_Parser parser , void * userData )
```

**Native result:** `void`.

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

**Форма вызова:**

```lm2
document\markup\expat\XML_SetUserData(parser := input_parser; userData := input_userData)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [expat.h:706](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L706) · [elements.c:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/expat/examples/elements.c#L86)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ef0ebe7d44df20aa"></a>
## `XML_SetXmlDeclHandler`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Параметр исходного C-объявления. |
| `xmldecl` | `XML_XmlDeclHandler` | Параметр исходного C-объявления. |

```c
XMLPARSEAPI ( void ) XML_SetXmlDeclHandler ( XML_Parser parser , XML_XmlDeclHandler xmldecl )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
document\markup\expat\XML_SetXmlDeclHandler(parser := input_parser; xmldecl := input_xmldecl)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [expat.h:250](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L250)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0295af201fc02376"></a>
## `XML_StopParser`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Параметр исходного C-объявления. |
| `resumable` | `XML_Bool` | Параметр исходного C-объявления. |

```c
XMLPARSEAPI ( enum XML_Status ) XML_StopParser ( XML_Parser parser , XML_Bool resumable )
```

**Native result:** `enum XML_Status`.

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

**Форма вызова:**

```lm2
document\markup\expat\XML_StopParser(parser := input_parser; resumable := input_resumable)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [expat.h:838](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L838) · [element_declarations.c:185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/expat/examples/element_declarations.c#L185)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b343026eaf45adf0"></a>
## `XML_UseForeignDTD`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Параметр исходного C-объявления. |
| `useDTD` | `XML_Bool` | Параметр исходного C-объявления. |

```c
XMLPARSEAPI ( enum XML_Error ) XML_UseForeignDTD ( XML_Parser parser , XML_Bool useDTD )
```

**Native result:** `enum XML_Error`.

**Форма вызова:**

```lm2
document\markup\expat\XML_UseForeignDTD(parser := input_parser; useDTD := input_useDTD)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [expat.h:747](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L747)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e8720628062353ae"></a>
## `XML_UseParserAsHandlerArg`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `parser` | `XML_Parser` | Параметр исходного C-объявления. |

```c
XMLPARSEAPI ( void ) XML_UseParserAsHandlerArg ( XML_Parser parser )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
document\markup\expat\XML_UseParserAsHandlerArg(parser := input_parser)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [expat.h:725](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L725)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.
