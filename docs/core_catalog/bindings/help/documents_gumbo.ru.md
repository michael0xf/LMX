# documents:gumbo — справка по методам

Закреплённая версия исходников: `v0.10.1`. Лицензия: Apache-2.0.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

<a id="method-capi_be734616003b04fd"></a>
## `gumbo_destroy_output`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `options` | `const GumboOptions *` | Параметр исходного C-объявления. |
| `output` | `GumboOutput *` | Параметр исходного C-объявления. |

```c
void gumbo_destroy_output ( const GumboOptions * options , GumboOutput * output )
```

Освободите memory, используемую для дерева разбора и ошибок синтаксического анализа.

**Native result:** `void`.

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

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Apache-2.0. Пример не запускался (NOT_RUN). Условия запуска: HTML-файл пользователя.

**Форма вызова:**

```lm2
document\markup\gumbo\gumbo_destroy_output(options := input_options; output := input_output)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gumbo.h:664](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L664) · [gumbo.h:665](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L665) · [get_title.c:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/gumbo/examples/get_title.c#L91)


<a id="method-capi_ae6679635bb5e163"></a>
## `gumbo_get_attribute`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `attrs` | `const GumboVector *` | Параметр исходного C-объявления. |
| `name` | `const char *` | Параметр исходного C-объявления. |

```c
GumboAttribute * gumbo_get_attribute ( const GumboVector * attrs , const char * name )
```

Учитывая вектор GumboAttributes, найдите тот, который имеет указанное имя, и верните его или NULL, если такого атрибута не существует. При этом используется совпадение без учета регистра, поскольку HTML не учитывает регистр.

**Native result:** `GumboAttribute *`.

**Форма вызова:**

```lm2
document\markup\gumbo\gumbo_get_attribute(attrs := input_attrs; name := input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gumbo.h:280](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L280) · [gumbo.h:285](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L285)


<a id="method-capi_dd70a688154d68a9"></a>
## `gumbo_normalize_svg_tagname`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tagname` | `const GumboStringPiece *` | Параметр исходного C-объявления. |

```c
const char * gumbo_normalize_svg_tagname ( const GumboStringPiece * tagname )
```

Исправляет регистр элементов SVG, которые не все написаны строчными буквами. http://www.whatwg.org/specs/web-apps/current-work/multipage/tree-construction.html#parsing-main-inforeign Это не делается во время анализа, поскольку нет места для хранения измененного имени тега. tag_name — это перечисление (которое будет TAG_UNKNOWN для большинства тегов SVG без специальной обработки), а original_tag_name — pointer на исходный buffer. Вместо этого мы предоставляем эту вспомогательную function, которую клиенты могут использовать для переименования тегов SVG по мере необходимости. Возвращает тэг SVG с нормализацией регистра, если найдена замена, или NULL, если нормализация не требуется. return value — это статические данные, принадлежащие библиотеке.

**Native result:** `const char *`.

**Форма вызова:**

```lm2
document\markup\gumbo\gumbo_normalize_svg_tagname(tagname := input_tagname)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gumbo.h:186](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L186) · [gumbo.h:198](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L198)


<a id="method-capi_0e1e4b31c44256f7"></a>
## `gumbo_normalized_tagname`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tag` | `GumboTag` | Параметр исходного C-объявления. |

```c
const char * gumbo_normalized_tagname ( GumboTag tag )
```

Возвращает нормализованное имя тега (обычно в нижнем регистре, за исключением внешнего контента) для перечисления GumboTag. return value — это статические данные, принадлежащие библиотеке.

**Native result:** `const char *`.

**Форма вызова:**

```lm2
document\markup\gumbo\gumbo_normalized_tagname(tag := input_tag)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gumbo.h:167](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L167) · [gumbo.h:172](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L172)


<a id="method-capi_c9ebbb232ddc24bc"></a>
## `gumbo_parse`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `buffer` | `const char *` | Параметр исходного C-объявления. |

```c
GumboOutput * gumbo_parse ( const char * buffer )
```

Анализирует buffer текста UTF8 в дерево разбора GumboNode. buffer должен существовать по крайней мере столько же, сколько дерево синтаксического анализа, поскольку некоторые field (например, original_text) указывают непосредственно на исходный buffer.

Это не поддерживает buffer длиной более 4 гигабайт.

**Native result:** `GumboOutput *`.

**Форма вызова:**

```lm2
document\markup\gumbo\gumbo_parse(buffer := input_buffer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gumbo.h:648](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L648) · [gumbo.h:655](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L655)


<a id="method-capi_53d532c4109be566"></a>
## `gumbo_parse_with_options`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `options` | `const GumboOptions *` | Параметр исходного C-объявления. |
| `buffer` | `const char *` | Параметр исходного C-объявления. |
| `buffer_length` | `size_t` | Параметр исходного C-объявления. |

```c
GumboOutput * gumbo_parse_with_options ( const GumboOptions * options , const char * buffer , size_t buffer_length )
```

Расширенная версия gumbo_parse, которая принимает явную structure параметров, buffer и длину.

**Native result:** `GumboOutput *`.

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

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Apache-2.0. Пример не запускался (NOT_RUN). Условия запуска: HTML-файл пользователя.

**Форма вызова:**

```lm2
document\markup\gumbo\gumbo_parse_with_options(options := input_options; buffer := input_buffer; buffer_length := input_buffer_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gumbo.h:657](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L657) · [gumbo.h:661](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L661) · [get_title.c:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/gumbo/examples/get_title.c#L87)


<a id="method-capi_cafcbfab56552dae"></a>
## `gumbo_string_equals`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `str1` | `const GumboStringPiece *` | Параметр исходного C-объявления. |
| `str2` | `const GumboStringPiece *` | Параметр исходного C-объявления. |

```c
bool gumbo_string_equals ( const GumboStringPiece * str1 , const GumboStringPiece * str2 )
```

Сравнивает два GumboStringPieces и возвращает true, если они равны, или false в противном случае.

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\markup\gumbo\gumbo_string_equals(str1 := input_str1; str2 := input_str2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gumbo.h:99](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L99) · [gumbo.h:103](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L103)


<a id="method-capi_b28737df7f011191"></a>
## `gumbo_string_equals_ignore_case`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `str1` | `const GumboStringPiece *` | Параметр исходного C-объявления. |
| `str2` | `const GumboStringPiece *` | Параметр исходного C-объявления. |

```c
bool gumbo_string_equals_ignore_case ( const GumboStringPiece * str1 , const GumboStringPiece * str2 )
```

Сравнивает два GumboStringPieces, игнорируя регистр, и возвращает true, если они равны, или false в противном случае.

**Native result:** `bool`.

**Форма вызова:**

```lm2
document\markup\gumbo\gumbo_string_equals_ignore_case(str1 := input_str1; str2 := input_str2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gumbo.h:106](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L106) · [gumbo.h:110](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L110)


<a id="method-capi_1e16ec3fea535930"></a>
## `gumbo_tag_enum`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tagname` | `const char *` | Параметр исходного C-объявления. |

```c
GumboTag gumbo_tag_enum ( const char * tagname )
```

Преобразует string имени тега (которая может быть в верхнем или смешанном регистре) в перечисление тегов. Версия `tag` предполагает, что `tagname` будет завершаться NULL.

**Native result:** `GumboTag`.

**Форма вызова:**

```lm2
document\markup\gumbo\gumbo_tag_enum(tagname := input_tagname)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gumbo.h:200](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L200) · [gumbo.h:204](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L204)


<a id="method-capi_7888b70b8f37675f"></a>
## `gumbo_tag_from_original_text`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `text` | `GumboStringPiece *` | Параметр исходного C-объявления. |

```c
void gumbo_tag_from_original_text ( GumboStringPiece * text )
```

Извлекает имя тега из field original_text элемента или token, удаляя символы </> и атрибуты и соответствующим образом корректируя переданный GumboStringPiece. Имя тега указано в исходном регистре и использует общий buffer с исходным текстом, чтобы упростить управление memory. Поведение не определено, если передается фрагмент string, который не представляет тег HTML (<tagname> или </tagname>). Если фрагмент string полностью пуст (pointer данных NULL), то эта function успешно завершится как недействующая.

**Native result:** `void`.

**Форма вызова:**

```lm2
document\markup\gumbo\gumbo_tag_from_original_text(text := input_text)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gumbo.h:174](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L174) · [gumbo.h:184](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L184)


<a id="method-capi_b63b50c074d02711"></a>
## `gumbo_tagn_enum`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tagname` | `const char *` | Параметр исходного C-объявления. |
| `length` | `unsigned int` | Параметр исходного C-объявления. |

```c
GumboTag gumbo_tagn_enum ( const char * tagname , unsigned int length )
```

**Native result:** `GumboTag`.

**Форма вызова:**

```lm2
document\markup\gumbo\gumbo_tagn_enum(tagname := input_tagname; length := input_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gumbo.h:205](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L205)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2671948aec07e0bd"></a>
## `gumbo_vector_index_of`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `vector` | `GumboVector *` | Параметр исходного C-объявления. |
| `element` | `const void *` | Параметр исходного C-объявления. |

```c
int gumbo_vector_index_of ( GumboVector * vector , const void * element )
```

Возвращает первый index, по которому элемент появляется в этом векторе (проверка на равенство pointer), или -1, если он никогда не появляется.

**Native result:** `int`.

**Форма вызова:**

```lm2
document\markup\gumbo\gumbo_vector_index_of(vector := input_vector; element := input_element)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [gumbo.h:138](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L138) · [gumbo.h:142](https://github.com/google/gumbo-parser/blob/3973c58d759574f2899528d2b3379e17d66dbcad/src/gumbo.h#L142)
