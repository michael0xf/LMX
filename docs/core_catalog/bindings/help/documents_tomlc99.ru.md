# documents:tomlc99 — справка по методам

Закреплённая версия исходников: `62ce93ceb713`. Лицензия: MIT.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени аргумента, его типу и контексту функции; источники приведены у соответствующей функции.

<a id="method-capi_9210f89c0c483df3"></a>
## `toml_array_at`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arr` | `@const_toml_array_t` | Разобранный массив TOML с элементами и сведениями об их виде. † |
| `idx` | `int` | Индекс требуемого элемента массива, начиная с нуля. † |

**Тип результата LMX:** `@toml_array_t`.

```c
TOML_EXTERN toml_array_t * toml_array_at ( const toml_array_t * arr , int idx )
```

... получить array или таблицу по index.

**Нативный результат:** `toml_array_t *`.

**Фрагмент исходного примера:**

```c

const int n = toml_array_nelem(curarr);
for (int i = 0; i < n; i++) {
  printf("%s", i > 0 ? "," : "");

  if (0 != (arr = toml_array_at(curarr, i))) {
    print_array(arr);
    continue;
  }

  if (0 != (tab = toml_table_at(curarr, i))) {
    print_table(tab);
    continue;
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: TOML в stdin либо пользовательском файле.

**Форма вызова [`toml_array_at`](../document.lm2#L23744):**

```lm2
document\config\tomlc99\toml_array_at(input_arr input_idx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [toml.c:1956](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-1956)

Источник: [toml.h:102](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L102) · [toml.h:103](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L103) · [toml_json.c:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tomlc99/toml_json.c#L168)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: TOML](https://ru.wikipedia.org/wiki/TOML) · [Репозиторий: tomlc99: toml_array_at](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L103)


<a id="method-capi_77e21fd890345d6b"></a>
## `toml_array_in`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tab` | `@const_toml_table_t` | Разобранная таблица TOML с парами ключ/значение, массивами и вложенными таблицами. † |
| `key` | `const_char_ptr` | Ключ поля таблицы, определяющий искомое значение. † |

**Тип результата LMX:** `@toml_array_t`.

```c
TOML_EXTERN toml_array_t * toml_array_in ( const toml_table_t * tab , const char * key )
```

.. получить array или таблицу с помощью ключа.

**Нативный результат:** `toml_array_t *`.

**Фрагмент исходного примера:**

```c
  print_escape_string(key);
  printf("\":");

  if (0 != (raw = toml_raw_in(curtab, key))) {
    print_raw(raw);
  } else if (0 != (arr = toml_array_in(curtab, key))) {
    print_array(arr);
  } else if (0 != (tab = toml_table_in(curtab, key))) {
    print_table(tab);
  } else {
    abort();
  }
}
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: TOML в stdin либо пользовательском файле.

**Форма вызова [`toml_array_in`](../document.lm2#L23863):**

```lm2
document\config\tomlc99\toml_array_in(input_tab input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [toml.c:1906](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-1906)

Источник: [toml.h:120](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L120) · [toml.h:121](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L121) · [toml_json.c:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tomlc99/toml_json.c#L129)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: TOML](https://ru.wikipedia.org/wiki/TOML) · [Репозиторий: tomlc99: toml_array_in](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L121)


<a id="method-capi_9f74ed88731bde31"></a>
## `toml_array_key`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arr` | `@const_toml_array_t` | Разобранный массив TOML с элементами и сведениями об их виде. † |

**Тип результата LMX:** `const_char_ptr`.

```c
TOML_EXTERN const char * toml_array_key ( const toml_array_t * arr )
```

Вернуть ключ array

**Нативный результат:** `const char *`.

**Форма вызова [`toml_array_key`](../document.lm2#L24004):**

```lm2
document\config\tomlc99\toml_array_key(input_arr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [toml.c:1942](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-1942)

Источник: [toml.h:138](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L138) · [toml.h:139](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L139)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: TOML](https://ru.wikipedia.org/wiki/TOML) · [Репозиторий: tomlc99: toml_array_key](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L139)


<a id="method-capi_6bac848a8e56de2f"></a>
## `toml_array_kind`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arr` | `@const_toml_array_t` | Разобранный массив TOML с элементами и сведениями об их виде. † |

**Тип результата LMX:** `char`.

```c
TOML_EXTERN char toml_array_kind ( const toml_array_t * arr )
```

Возвращает тип array: 't'able, 'a'rray, 'v'alue, 'm'ixed.

**Нативный результат:** `char`.

**Фрагмент исходного примера:**

```c
  }
  printf("]");
}

static void print_array(toml_array_t *curarr) {
  if (toml_array_kind(curarr) == 't') {
    print_table_array(curarr);
    return;
  }

  printf("[");

  const char *raw;
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: TOML в stdin либо пользовательском файле.

**Форма вызова [`toml_array_kind`](../document.lm2#L23987):**

```lm2
document\config\tomlc99\toml_array_kind(input_arr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [toml.c:1928](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-1928)

Источник: [toml.h:129](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L129) · [toml.h:130](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L130) · [toml_json.c:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tomlc99/toml_json.c#L153)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: TOML](https://ru.wikipedia.org/wiki/TOML) · [Репозиторий: tomlc99: toml_array_kind](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L130)


<a id="method-capi_f17a05b71ce615c8"></a>
## `toml_array_nelem`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arr` | `@const_toml_array_t` | Разобранный массив TOML с элементами и сведениями об их виде. † |

**Тип результата LMX:** `int`.

```c
TOML_EXTERN int toml_array_nelem ( const toml_array_t * arr )
```

... получить размер array.

**Нативный результат:** `int`.

**Фрагмент исходного примера:**

```c

const char *raw;
toml_array_t *arr;
toml_table_t *tab;

const int n = toml_array_nelem(curarr);
for (int i = 0; i < n; i++) {
  printf("%s", i > 0 ? "," : "");

  if (0 != (arr = toml_array_at(curarr, i))) {
    print_array(arr);
    continue;
  }
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: TOML в stdin либо пользовательском файле.

**Форма вызова [`toml_array_nelem`](../document.lm2#L24014):**

```lm2
document\config\tomlc99\toml_array_nelem(input_arr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [toml.c:1940](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-1940)

Источник: [toml.h:94](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L94) · [toml.h:95](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L95) · [toml_json.c:164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tomlc99/toml_json.c#L164)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: TOML](https://ru.wikipedia.org/wiki/TOML) · [Репозиторий: tomlc99: toml_array_nelem](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L95)


<a id="method-capi_637e536d5d965baf"></a>
## `toml_array_type`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arr` | `@const_toml_array_t` | Разобранный массив TOML с элементами и сведениями об их виде. † |

**Тип результата LMX:** `char`.

```c
TOML_EXTERN char toml_array_type ( const toml_array_t * arr )
```

Для type array 'v'alue верните type значений i:int, d:double, b:bool, s:string, t:time, D:date, T:timestamp, 'm'ixed 0, если неизвестно.

**Нативный результат:** `char`.

**Форма вызова [`toml_array_type`](../document.lm2#L23994):**

```lm2
document\config\tomlc99\toml_array_type(input_arr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [toml.c:1930](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-1930)

Источник: [toml.h:132](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L132) · [toml.h:136](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L136)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: TOML](https://ru.wikipedia.org/wiki/TOML) · [Репозиторий: tomlc99: toml_array_type](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L136)


<a id="method-capi_b4e770b49faa2f07"></a>
## `toml_bool_at`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arr` | `@const_toml_array_t` | Разобранный массив TOML с элементами и сведениями об их виде. † |
| `idx` | `int` | Индекс требуемого элемента массива, начиная с нуля. † |

**Тип результата LMX:** `toml_datum_t`.

```c
TOML_EXTERN toml_datum_t toml_bool_at ( const toml_array_t * arr , int idx )
```

**Нативный результат:** `toml_datum_t`.

**Фрагмент исходного примера:**

```c
  printf(",\n");
  free(d.u.s);
  continue;
}

d = toml_bool_at(curarr, i);
if (d.ok) {
  prindent();
  printf("%s,\n", d.u.b ? "true" : "false");
  continue;
}

d = toml_int_at(curarr, i);
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: TOML в stdin либо пользовательском файле.

**Форма вызова [`toml_bool_at`](../document.lm2#L23766):**

```lm2
document\config\tomlc99\toml_bool_at(input_arr input_idx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [toml.c:2272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-2272)

Источник: [toml.h:98](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L98) · [toml_cat.c:246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tomlc99/toml_cat.c#L246)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: TOML](https://ru.wikipedia.org/wiki/TOML) · [Репозиторий: tomlc99: toml_bool_at](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L98)


<a id="method-capi_ea0cd8ac819a0185"></a>
## `toml_bool_in`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arr` | `@const_toml_table_t` | Разобранный массив TOML с элементами и сведениями об их виде. † |
| `key` | `const_char_ptr` | Ключ поля таблицы, определяющий искомое значение. † |

**Тип результата LMX:** `toml_datum_t`.

```c
TOML_EXTERN toml_datum_t toml_bool_in ( const toml_table_t * arr , const char * key )
```

**Нативный результат:** `toml_datum_t`.

**Фрагмент исходного примера:**

```c
  printf(",\n");
  free(d.u.s);
  continue;
}

d = toml_bool_in(curtab, key);
if (d.ok) {
  prindent();
  printf("%s = %s,\n", key, d.u.b ? "true" : "false");
  continue;
}

d = toml_int_in(curtab, key);
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: TOML в stdin либо пользовательском файле.

**Форма вызова [`toml_bool_in`](../document.lm2#L23814):**

```lm2
document\config\tomlc99\toml_bool_in(input_arr input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [toml.c:2333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-2333)

Источник: [toml.h:114](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L114) · [toml_cat.c:170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tomlc99/toml_cat.c#L170)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: TOML](https://ru.wikipedia.org/wiki/TOML) · [Репозиторий: tomlc99: toml_bool_in](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L114)


<a id="method-capi_f21c5d51df147b8d"></a>
## `toml_double_at`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arr` | `@const_toml_array_t` | Разобранный массив TOML с элементами и сведениями об их виде. † |
| `idx` | `int` | Индекс требуемого элемента массива, начиная с нуля. † |

**Тип результата LMX:** `toml_datum_t`.

```c
TOML_EXTERN toml_datum_t toml_double_at ( const toml_array_t * arr , int idx )
```

**Нативный результат:** `toml_datum_t`.

**Фрагмент исходного примера:**

```c
  prindent();
  printf("%" PRId64 ",\n", d.u.i);
  continue;
}

d = toml_double_at(curarr, i);
if (d.ok) {
  prindent();
  printf("%f,\n", d.u.d);
  continue;
}

d = toml_timestamp_at(curarr, i);
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: TOML в stdin либо пользовательском файле.

**Форма вызова [`toml_double_at`](../document.lm2#L23772):**

```lm2
document\config\tomlc99\toml_double_at(input_arr input_idx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [toml.c:2286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-2286)

Источник: [toml.h:100](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L100) · [toml_cat.c:260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tomlc99/toml_cat.c#L260)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: TOML](https://ru.wikipedia.org/wiki/TOML) · [Репозиторий: tomlc99: toml_double_at](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L100)


<a id="method-capi_730875c89f027077"></a>
## `toml_double_in`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arr` | `@const_toml_table_t` | Разобранный массив TOML с элементами и сведениями об их виде. † |
| `key` | `const_char_ptr` | Ключ поля таблицы, определяющий искомое значение. † |

**Тип результата LMX:** `toml_datum_t`.

```c
TOML_EXTERN toml_datum_t toml_double_in ( const toml_table_t * arr , const char * key )
```

**Нативный результат:** `toml_datum_t`.

**Фрагмент исходного примера:**

```c
  prindent();
  printf("%s = %" PRId64 ",\n", key, d.u.i);
  continue;
}

d = toml_double_in(curtab, key);
if (d.ok) {
  prindent();
  printf("%s = %f,\n", key, d.u.d);
  continue;
}

d = toml_timestamp_in(curtab, key);
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: TOML в stdin либо пользовательском файле.

**Форма вызова [`toml_double_in`](../document.lm2#L23820):**

```lm2
document\config\tomlc99\toml_double_in(input_arr input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [toml.c:2347](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-2347)

Источник: [toml.h:116](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L116) · [toml_cat.c:184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tomlc99/toml_cat.c#L184)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: TOML](https://ru.wikipedia.org/wiki/TOML) · [Репозиторий: tomlc99: toml_double_in](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L116)


<a id="method-capi_7a6fd6cc0cb8d1f7"></a>
## `toml_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tab` | `@toml_table_t` | Разобранная таблица TOML с парами ключ/значение, массивами и вложенными таблицами. † |

```c
TOML_EXTERN void toml_free ( toml_table_t * tab )
```

Освободите таблицу, возвращенную function toml_parse() или toml_parse_file(). После вызова этой function любые handle, к которым осуществляется прямой или косвенный доступ через эту вкладку, перестают быть действительными.

**Нативный результат:** `void`.

**Фрагмент исходного примера:**

```c
  }

  print_table(tab);
  printf("\n");

  toml_free(tab);
}

int main(int argc, const char *argv[]) {
  int i;
  if (argc == 1) {
    cat(stdin);
  } else {
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: TOML в stdin либо пользовательском файле.

**Форма вызова [`toml_free`](../document.lm2#L24058):**

```lm2
document\config\tomlc99\toml_free(input_tab)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [toml.c:1583](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-1583)

Источник: [toml.h:58](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L58) · [toml.h:62](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L62) · [toml_json.c:204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tomlc99/toml_json.c#L204)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: TOML](https://ru.wikipedia.org/wiki/TOML) · [Репозиторий: tomlc99: toml_free](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L62)


<a id="method-capi_4374b2a1f03ccada"></a>
## `toml_int_at`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arr` | `@const_toml_array_t` | Разобранный массив TOML с элементами и сведениями об их виде. † |
| `idx` | `int` | Индекс требуемого элемента массива, начиная с нуля. † |

**Тип результата LMX:** `toml_datum_t`.

```c
TOML_EXTERN toml_datum_t toml_int_at ( const toml_array_t * arr , int idx )
```

**Нативный результат:** `toml_datum_t`.

**Фрагмент исходного примера:**

```c
  prindent();
  printf("%s,\n", d.u.b ? "true" : "false");
  continue;
}

d = toml_int_at(curarr, i);
if (d.ok) {
  prindent();
  printf("%" PRId64 ",\n", d.u.i);
  continue;
}

d = toml_double_at(curarr, i);
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: TOML в stdin либо пользовательском файле.

**Форма вызова [`toml_int_at`](../document.lm2#L23778):**

```lm2
document\config\tomlc99\toml_int_at(input_arr input_idx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [toml.c:2279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-2279)

Источник: [toml.h:99](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L99) · [toml_cat.c:253](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tomlc99/toml_cat.c#L253)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: TOML](https://ru.wikipedia.org/wiki/TOML) · [Репозиторий: tomlc99: toml_int_at](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L99)


<a id="method-capi_bb64740d2b42fc09"></a>
## `toml_int_in`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arr` | `@const_toml_table_t` | Разобранный массив TOML с элементами и сведениями об их виде. † |
| `key` | `const_char_ptr` | Ключ поля таблицы, определяющий искомое значение. † |

**Тип результата LMX:** `toml_datum_t`.

```c
TOML_EXTERN toml_datum_t toml_int_in ( const toml_table_t * arr , const char * key )
```

**Нативный результат:** `toml_datum_t`.

**Фрагмент исходного примера:**

```c
  prindent();
  printf("%s = %s,\n", key, d.u.b ? "true" : "false");
  continue;
}

d = toml_int_in(curtab, key);
if (d.ok) {
  prindent();
  printf("%s = %" PRId64 ",\n", key, d.u.i);
  continue;
}

d = toml_double_in(curtab, key);
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: TOML в stdin либо пользовательском файле.

**Форма вызова [`toml_int_in`](../document.lm2#L23826):**

```lm2
document\config\tomlc99\toml_int_in(input_arr input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [toml.c:2340](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-2340)

Источник: [toml.h:115](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L115) · [toml_cat.c:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tomlc99/toml_cat.c#L177)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: TOML](https://ru.wikipedia.org/wiki/TOML) · [Репозиторий: tomlc99: toml_int_in](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L115)


<a id="method-capi_59e49fa8ca06d773"></a>
## `toml_key_exists`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tab` | `@const_toml_table_t` | Разобранная таблица TOML с парами ключ/значение, массивами и вложенными таблицами. † |
| `key` | `const_char_ptr` | Ключ поля таблицы, определяющий искомое значение. † |

**Тип результата LMX:** `int`.

```c
TOML_EXTERN int toml_key_exists ( const toml_table_t * tab , const char * key )
```

... возвращает 1, если ключ существует на вкладке, 0 в противном случае.

**Нативный результат:** `int`.

**Форма вызова [`toml_key_exists`](../document.lm2#L23851):**

```lm2
document\config\tomlc99\toml_key_exists(input_tab input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [toml.c:1880](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-1880)

Источник: [toml.h:109](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L109) · [toml.h:110](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L110)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: TOML](https://ru.wikipedia.org/wiki/TOML) · [Репозиторий: tomlc99: toml_key_exists](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L110)


<a id="method-capi_013ef6d12a9986db"></a>
## `toml_key_in`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tab` | `@const_toml_table_t` | Разобранная таблица TOML с парами ключ/значение, массивами и вложенными таблицами. † |
| `keyidx` | `int` | Позиция перечисляемого ключа таблицы, начиная с нуля. † |

**Тип результата LMX:** `const_char_ptr`.

```c
TOML_EXTERN const char * toml_key_in ( const toml_table_t * tab , int keyidx )
```

... получить ключ в таблице keyidx. Верните 0, если оно выходит за пределы диапазона.

**Нативный результат:** `const char *`.

**Фрагмент исходного примера:**

```c
const char *raw;
toml_array_t *arr;
toml_table_t *tab;

printf("{");
for (i = 0; 0 != (key = toml_key_in(curtab, i)); i++) {

  printf("%s\"", i > 0 ? "," : "");
  print_escape_string(key);
  printf("\":");

  if (0 != (raw = toml_raw_in(curtab, key))) {
    print_raw(raw);
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: TOML в stdin либо пользовательском файле.

**Форма вызова [`toml_key_in`](../document.lm2#L23898):**

```lm2
document\config\tomlc99\toml_key_in(input_tab input_keyidx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [toml.c:1865](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-1865)

Источник: [toml.h:107](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L107) · [toml.h:108](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L108) · [toml_json.c:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tomlc99/toml_json.c#L121)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: TOML](https://ru.wikipedia.org/wiki/TOML) · [Репозиторий: tomlc99: toml_key_in](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L108)


<a id="method-capi_e9da4580c34079bf"></a>
## `toml_parse`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conf` | `@char` | String должна завершаться NUL. |
| `errbuf` | `@char` | Буфер для поясняющего сообщения об ошибке разбора. † |
| `errbufsz` | `int` | Вместимость буфера сообщения об ошибке в байтах. † |

**Тип результата LMX:** `@toml_table_t`.

```c
TOML_EXTERN toml_table_t * toml_parse ( char * conf , char * errbuf , int errbufsz )
```

Разберите string, содержащую полную конфигурацию. Вернуть таблицу в случае успеха или 0 в противном случае. Вызывающий должен после использования toml_free(возвращаемое значение).

**Нативный результат:** `toml_table_t *`.

**Форма вызова [`toml_parse`](../document.lm2#L23731):**

```lm2
document\config\tomlc99\toml_parse(input_conf input_errbuf input_errbufsz)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [toml.c:1402](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-1402)

Источник: [toml.h:51](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L51) · [toml.h:55](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L55) · [toml.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tomlc99/toml.h#L55)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: TOML](https://ru.wikipedia.org/wiki/TOML) · [Репозиторий: tomlc99: toml_parse](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L55)


<a id="method-capi_a7e2c8a4373ace87"></a>
## `toml_parse_file`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fp` | `@FILE` | Файловый поток C, используемый операцией. † |
| `errbuf` | `@char` | Буфер для поясняющего сообщения об ошибке разбора. † |
| `errbufsz` | `int` | Вместимость буфера сообщения об ошибке в байтах. † |

**Тип результата LMX:** `@toml_table_t`.

```c
TOML_EXTERN toml_table_t * toml_parse_file ( FILE * fp , char * errbuf , int errbufsz )
```

Разобрать файл. Вернуть таблицу в случае успеха или 0 в противном случае. Вызывающий должен после использования toml_free(возвращаемое значение).

**Нативный результат:** `toml_table_t *`.

**Фрагмент исходного примера:**

```c
}

static void cat(FILE *fp) {
  char errbuf[200];

  toml_table_t *tab = toml_parse_file(fp, errbuf, sizeof(errbuf));
  if (!tab) {
    fprintf(stderr, "ERROR: %s\n", errbuf);
    exit(1);
  }

  print_table(tab);
  printf("\n");
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: TOML в stdin либо пользовательском файле.

**Форма вызова [`toml_parse_file`](../document.lm2#L23715):**

```lm2
document\config\tomlc99\toml_parse_file(input_fp input_errbuf input_errbufsz)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [toml.c:1480](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-1480)

Источник: [toml.h:46](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L46) · [toml.h:49](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L49) · [toml_json.c:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tomlc99/toml_json.c#L195)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: TOML](https://ru.wikipedia.org/wiki/TOML) · [Репозиторий: tomlc99: toml_parse_file](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L49)


<a id="method-capi_ac66702396f1ee0a"></a>
## `toml_raw_at`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arr` | `@const_toml_array_t` | Разобранный массив TOML с элементами и сведениями об их виде. † |
| `idx` | `int` | Индекс требуемого элемента массива, начиная с нуля. † |

**Тип результата LMX:** `toml_raw_t`.

```c
TOML_EXTERN toml_raw_t toml_raw_at ( const toml_array_t * arr , int idx )
```

**Нативный результат:** `toml_raw_t`.

**Фрагмент исходного примера:**

```c
if (0 != (tab = toml_table_at(curarr, i))) {
  print_table(tab);
  continue;
}

raw = toml_raw_at(curarr, i);
if (raw) {
  print_raw(raw);
  continue;
}

fflush(stdout);
fprintf(stderr, "ERROR: unable to decode value in array\n");
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: TOML в stdin либо пользовательском файле.

**Форма вызова [`toml_raw_at`](../document.lm2#L23802):**

```lm2
document\config\tomlc99\toml_raw_at(input_arr input_idx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [toml.c:1924](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-1924)

Источник: [toml.h:167](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L167) · [toml_json.c:178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tomlc99/toml_json.c#L178)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: TOML](https://ru.wikipedia.org/wiki/TOML) · [Репозиторий: tomlc99: toml_raw_at](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L167)


<a id="method-capi_84c69666f59c6af0"></a>
## `toml_raw_in`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tab` | `@const_toml_table_t` | Разобранная таблица TOML с парами ключ/значение, массивами и вложенными таблицами. † |
| `key` | `const_char_ptr` | Ключ поля таблицы, определяющий искомое значение. † |

**Тип результата LMX:** `toml_raw_t`.

```c
TOML_EXTERN toml_raw_t toml_raw_in ( const toml_table_t * tab , const char * key )
```

**Нативный результат:** `toml_raw_t`.

**Фрагмент исходного примера:**

```c

printf("%s\"", i > 0 ? "," : "");
print_escape_string(key);
printf("\":");

if (0 != (raw = toml_raw_in(curtab, key))) {
  print_raw(raw);
} else if (0 != (arr = toml_array_in(curtab, key))) {
  print_array(arr);
} else if (0 != (tab = toml_table_in(curtab, key))) {
  print_table(tab);
} else {
  abort();
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: TOML в stdin либо пользовательском файле.

**Форма вызова [`toml_raw_in`](../document.lm2#L23885):**

```lm2
document\config\tomlc99\toml_raw_in(input_tab input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [toml.c:1897](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-1897)

Источник: [toml.h:166](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L166) · [toml_json.c:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tomlc99/toml_json.c#L127)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: TOML](https://ru.wikipedia.org/wiki/TOML) · [Репозиторий: tomlc99: toml_raw_in](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L166)


<a id="method-capi_e50847cc2583c521"></a>
## `toml_rtob`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `toml_raw_t` | Исходный текст значения TOML для преобразования в требуемое машинное значение. † |
| `ret` | `@int` | Принимает разобранное логическое значение как ноль либо ненулевое значение. † |

**Тип результата LMX:** `int`.

```c
TOML_EXTERN int toml_rtob ( toml_raw_t s , int * ret )
```

Необработанное значение в boolean значение

**Нативный результат:** `int`.

**Фрагмент исходного примера:**

```c
  print_escape_string(sval);
  printf("\"}");
  free(sval);
} else if (0 == toml_rtoi(s, &ival)) {
  printf("{\"type\":\"integer\",\"value\":\"%" PRId64 "\"}", ival);
} else if (0 == toml_rtob(s, &bval)) {
  printf("{\"type\":\"bool\",\"value\":\"%s\"}", bval ? "true" : "false");
} else if (0 == toml_rtod_ex(s, &dval, dbuf, sizeof(dbuf))) {
  printf("{\"type\":\"float\",\"value\":\"%s\"}", dbuf);
} else if (0 == toml_rtots(s, &ts)) {
  char millisec[10];
  if (ts.millisec)
    sprintf(millisec, ".%03d", *ts.millisec);
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: TOML в stdin либо пользовательском файле.

**Форма вызова [`toml_rtob`](../document.lm2#L23939):**

```lm2
document\config\tomlc99\toml_rtob(input_s input_ret)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [toml.c:2055](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-2055)

Источник: [toml.c:2054](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.c#L2054) · [toml.h:169](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L169) · [toml_json.c:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tomlc99/toml_json.c#L83)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: TOML](https://ru.wikipedia.org/wiki/TOML) · [Репозиторий: tomlc99: toml_rtob](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L169)


<a id="method-capi_3b2dc3718998dc4e"></a>
## `toml_rtod`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `toml_raw_t` | Исходный текст значения TOML для преобразования в требуемое машинное значение. † |
| `ret` | `@double` | Принимает разобранное вещественное число двойной точности. † |

**Тип результата LMX:** `int`.

```c
TOML_EXTERN int toml_rtod ( toml_raw_t s , double * ret )
```

**Нативный результат:** `int`.

**Форма вызова [`toml_rtod`](../document.lm2#L23910):**

```lm2
document\config\tomlc99\toml_rtod(input_s input_ret)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [toml.c:2205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-2205)

Источник: [toml.h:171](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L171)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: TOML](https://ru.wikipedia.org/wiki/TOML) · [Репозиторий: tomlc99: toml_rtod](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L171)


<a id="method-capi_8568099e3eb2b62c"></a>
## `toml_rtod_ex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `toml_raw_t` | Исходный текст значения TOML для преобразования в требуемое машинное значение. † |
| `ret` | `@double` | Принимает разобранное вещественное число двойной точности. † |
| `buf` | `@char` | Предоставленный вызывающим кодом временный текстовый буфер преобразования вещественного литерала. † |
| `buflen` | `int` | Длина или размер данных, на которые ссылается `buf`. † |

**Тип результата LMX:** `int`.

```c
TOML_EXTERN int toml_rtod_ex ( toml_raw_t s , double * ret , char * buf , int buflen )
```

**Нативный результат:** `int`.

**Фрагмент исходного примера:**

```c
  free(sval);
} else if (0 == toml_rtoi(s, &ival)) {
  printf("{\"type\":\"integer\",\"value\":\"%" PRId64 "\"}", ival);
} else if (0 == toml_rtob(s, &bval)) {
  printf("{\"type\":\"bool\",\"value\":\"%s\"}", bval ? "true" : "false");
} else if (0 == toml_rtod_ex(s, &dval, dbuf, sizeof(dbuf))) {
  printf("{\"type\":\"float\",\"value\":\"%s\"}", dbuf);
} else if (0 == toml_rtots(s, &ts)) {
  char millisec[10];
  if (ts.millisec)
    sprintf(millisec, ".%03d", *ts.millisec);
  else
    millisec[0] = 0;
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: TOML в stdin либо пользовательском файле.

**Форма вызова [`toml_rtod_ex`](../document.lm2#L23926):**

```lm2
document\config\tomlc99\toml_rtod_ex(input_s input_ret input_buf input_buflen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [toml.c:2146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-2146)

Источник: [toml.h:172](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L172) · [toml_json.c:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tomlc99/toml_json.c#L85)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: TOML](https://ru.wikipedia.org/wiki/TOML) · [Репозиторий: tomlc99: toml_rtod_ex](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L172)


<a id="method-capi_aa4ef7b1d4a1edb2"></a>
## `toml_rtoi`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `toml_raw_t` | Исходный текст значения TOML для преобразования в требуемое машинное значение. † |
| `ret` | `@int64_t` | Принимает разобранное знаковое 64-битное целое. † |

**Тип результата LMX:** `int`.

```c
TOML_EXTERN int toml_rtoi ( toml_raw_t s , int64_t * ret )
```

Необработанное значение до integer

**Нативный результат:** `int`.

**Фрагмент исходного примера:**

```c
if (0 == toml_rtos(s, &sval)) {
  printf("{\"type\":\"string\",\"value\":\"");
  print_escape_string(sval);
  printf("\"}");
  free(sval);
} else if (0 == toml_rtoi(s, &ival)) {
  printf("{\"type\":\"integer\",\"value\":\"%" PRId64 "\"}", ival);
} else if (0 == toml_rtob(s, &bval)) {
  printf("{\"type\":\"bool\",\"value\":\"%s\"}", bval ? "true" : "false");
} else if (0 == toml_rtod_ex(s, &dval, dbuf, sizeof(dbuf))) {
  printf("{\"type\":\"float\",\"value\":\"%s\"}", dbuf);
} else if (0 == toml_rtots(s, &ts)) {
  char millisec[10];
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: TOML в stdin либо пользовательском файле.

**Форма вызова [`toml_rtoi`](../document.lm2#L23952):**

```lm2
document\config\tomlc99\toml_rtoi(input_s input_ret)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [toml.c:2073](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-2073)

Источник: [toml.c:2072](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.c#L2072) · [toml.h:170](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L170) · [toml_json.c:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tomlc99/toml_json.c#L81)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: TOML](https://ru.wikipedia.org/wiki/TOML) · [Репозиторий: tomlc99: toml_rtoi](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L170)


<a id="method-capi_67f34b1f9c2c77e8"></a>
## `toml_rtos`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `toml_raw_t` | Исходный текст значения TOML для преобразования в требуемое машинное значение. † |
| `ret` | `@@char` | Принимает выделенную декодированную строку с обработанным экранированием. † |

**Тип результата LMX:** `int`.

```c
TOML_EXTERN int toml_rtos ( toml_raw_t s , char * * ret )
```

**Нативный результат:** `int`.

**Фрагмент исходного примера:**

```c
int bval;
double dval;
toml_timestamp_t ts;
char dbuf[100];

if (0 == toml_rtos(s, &sval)) {
  printf("{\"type\":\"string\",\"value\":\"");
  print_escape_string(sval);
  printf("\"}");
  free(sval);
} else if (0 == toml_rtoi(s, &ival)) {
  printf("{\"type\":\"integer\",\"value\":\"%" PRId64 "\"}", ival);
} else if (0 == toml_rtob(s, &bval)) {
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: TOML в stdin либо пользовательском файле.

**Форма вызова [`toml_rtos`](../document.lm2#L23964):**

```lm2
document\config\tomlc99\toml_rtos(input_s input_ret)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [toml.c:2210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-2210)

Источник: [toml.h:168](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L168) · [toml_json.c:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tomlc99/toml_json.c#L76)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: TOML](https://ru.wikipedia.org/wiki/TOML) · [Репозиторий: tomlc99: toml_rtos](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L168)


<a id="method-capi_27222b4a885694a1"></a>
## `toml_rtots`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `toml_raw_t` | Исходный текст значения TOML для преобразования в требуемое машинное значение. † |
| `ret` | `@toml_timestamp_t` | Принимает разобранные компоненты даты и времени и имеющееся смещение часового пояса. † |

**Тип результата LMX:** `int`.

```c
TOML_EXTERN int toml_rtots ( toml_raw_t s , toml_timestamp_t * ret )
```

**Нативный результат:** `int`.

**Фрагмент исходного примера:**

```c
  printf("{\"type\":\"integer\",\"value\":\"%" PRId64 "\"}", ival);
} else if (0 == toml_rtob(s, &bval)) {
  printf("{\"type\":\"bool\",\"value\":\"%s\"}", bval ? "true" : "false");
} else if (0 == toml_rtod_ex(s, &dval, dbuf, sizeof(dbuf))) {
  printf("{\"type\":\"float\",\"value\":\"%s\"}", dbuf);
} else if (0 == toml_rtots(s, &ts)) {
  char millisec[10];
  if (ts.millisec)
    sprintf(millisec, ".%03d", *ts.millisec);
  else
    millisec[0] = 0;
  if (ts.year && ts.hour) {
    printf("{\"type\":\"%s\",\"value\":\"%04d-%02d-%02dT%02d:%02d:%02d%"
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: TOML в stdin либо пользовательском файле.

**Форма вызова [`toml_rtots`](../document.lm2#L23976):**

```lm2
document\config\tomlc99\toml_rtots(input_s input_ret)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [toml.c:1966](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-1966)

Источник: [toml.h:173](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L173) · [toml_json.c:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tomlc99/toml_json.c#L87)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: TOML](https://ru.wikipedia.org/wiki/TOML) · [Репозиторий: tomlc99: toml_rtots](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L173)


<a id="method-capi_6addb3a4df304d5a"></a>
## `toml_set_memutil`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `xxmalloc` | `allocator` | Пользовательский обработчик выделения памяти разобранного TOML. † |
| `xxfree` | `toml_set_memutil_xxfree_callback` | Пользовательский обработчик освобождения памяти, соответствующий настроенному выделителю. † |

```c
TOML_EXTERN void toml_set_memutil ( void * ( * xxmalloc ) ( size_t ) , void ( * xxfree ) ( void * ) )
```

**Нативный результат:** `void`.

**Форма вызова [`toml_set_memutil`](../document.lm2#L23671):**

```lm2
document\config\tomlc99\toml_set_memutil(input_xxmalloc input_xxfree)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [toml.c:41](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-41)

Источник: [toml.h:158](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L158)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: TOML](https://ru.wikipedia.org/wiki/TOML) · [Репозиторий: tomlc99: toml_set_memutil](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L158)


<a id="method-capi_01b0211771c2d7b3"></a>
## `toml_string_at`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arr` | `@const_toml_array_t` | Разобранный массив TOML с элементами и сведениями об их виде. † |
| `idx` | `int` | Индекс требуемого элемента массива, начиная с нуля. † |

**Тип результата LMX:** `toml_datum_t`.

```c
TOML_EXTERN toml_datum_t toml_string_at ( const toml_array_t * arr , int idx )
```

... получить значения с помощью index.

**Нативный результат:** `toml_datum_t`.

**Фрагмент исходного примера:**

```c
  prindent();
  printf("},\n");
  continue;
}

d = toml_string_at(curarr, i);
if (d.ok) {
  prindent();
  print_string(d.u.s);
  printf(",\n");
  free(d.u.s);
  continue;
}
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: TOML в stdin либо пользовательском файле.

**Форма вызова [`toml_string_at`](../document.lm2#L23785):**

```lm2
document\config\tomlc99\toml_string_at(input_arr input_idx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [toml.c:2265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-2265)

Источник: [toml.h:96](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L96) · [toml.h:97](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L97) · [toml_cat.c:237](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tomlc99/toml_cat.c#L237)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: TOML](https://ru.wikipedia.org/wiki/TOML) · [Репозиторий: tomlc99: toml_string_at](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L97)


<a id="method-capi_0094f31730766ec6"></a>
## `toml_string_in`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arr` | `@const_toml_table_t` | Разобранный массив TOML с элементами и сведениями об их виде. † |
| `key` | `const_char_ptr` | Ключ поля таблицы, определяющий искомое значение. † |

**Тип результата LMX:** `toml_datum_t`.

```c
TOML_EXTERN toml_datum_t toml_string_in ( const toml_table_t * arr , const char * key )
```

... получить значения с помощью ключа.

**Нативный результат:** `toml_datum_t`.

**Фрагмент исходного примера:**

```c
  printf("},\n");
  stacktop--;
  continue;
}

d = toml_string_in(curtab, key);
if (d.ok) {
  prindent();
  printf("%s = ", key);
  print_string(d.u.s);
  printf(",\n");
  free(d.u.s);
  continue;
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: TOML в stdin либо пользовательском файле.

**Форма вызова [`toml_string_in`](../document.lm2#L23833):**

```lm2
document\config\tomlc99\toml_string_in(input_arr input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [toml.c:2323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-2323)

Источник: [toml.h:111](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L111) · [toml.h:112](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L112) · [toml_cat.c:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tomlc99/toml_cat.c#L160)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: TOML](https://ru.wikipedia.org/wiki/TOML) · [Репозиторий: tomlc99: toml_string_in](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L112)


<a id="method-capi_84c3a3ce64cc9632"></a>
## `toml_table_at`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arr` | `@const_toml_array_t` | Разобранный массив TOML с элементами и сведениями об их виде. † |
| `idx` | `int` | Индекс требуемого элемента массива, начиная с нуля. † |

**Тип результата LMX:** `@toml_table_t`.

```c
TOML_EXTERN toml_table_t * toml_table_at ( const toml_array_t * arr , int idx )
```

**Нативный результат:** `toml_table_t *`.

**Фрагмент исходного примера:**

```c
static void print_table_array(toml_array_t *curarr) {
  int i;
  toml_table_t *tab;

  printf("[");
  for (i = 0; 0 != (tab = toml_table_at(curarr, i)); i++) {
    printf("%s", i > 0 ? "," : "");
    print_table(tab);
  }
  printf("]");
}

static void print_array(toml_array_t *curarr) {
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: TOML в stdin либо пользовательском файле.

**Форма вызова [`toml_table_at`](../document.lm2#L23755):**

```lm2
document\config\tomlc99\toml_table_at(input_arr input_idx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [toml.c:1960](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-1960)

Источник: [toml.h:104](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L104) · [toml_json.c:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tomlc99/toml_json.c#L145)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: TOML](https://ru.wikipedia.org/wiki/TOML) · [Репозиторий: tomlc99: toml_table_at](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L104)


<a id="method-capi_75f98c4e30a945af"></a>
## `toml_table_in`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tab` | `@const_toml_table_t` | Разобранная таблица TOML с парами ключ/значение, массивами и вложенными таблицами. † |
| `key` | `const_char_ptr` | Ключ поля таблицы, определяющий искомое значение. † |

**Тип результата LMX:** `@toml_table_t`.

```c
TOML_EXTERN toml_table_t * toml_table_in ( const toml_table_t * tab , const char * key )
```

**Нативный результат:** `toml_table_t *`.

**Фрагмент исходного примера:**

```c

    if (0 != (raw = toml_raw_in(curtab, key))) {
      print_raw(raw);
    } else if (0 != (arr = toml_array_in(curtab, key))) {
      print_array(arr);
    } else if (0 != (tab = toml_table_in(curtab, key))) {
      print_table(tab);
    } else {
      abort();
    }
  }
  printf("}");
}
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: TOML в stdin либо пользовательском файле.

**Форма вызова [`toml_table_in`](../document.lm2#L23874):**

```lm2
document\config\tomlc99\toml_table_in(input_tab input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [toml.c:1915](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-1915)

Источник: [toml.h:123](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L123) · [toml_json.c:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tomlc99/toml_json.c#L131)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: TOML](https://ru.wikipedia.org/wiki/TOML) · [Репозиторий: tomlc99: toml_table_in](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L123)


<a id="method-capi_1161bfb9f7724054"></a>
## `toml_table_key`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tab` | `@const_toml_table_t` | Разобранная таблица TOML с парами ключ/значение, массивами и вложенными таблицами. † |

**Тип результата LMX:** `const_char_ptr`.

```c
TOML_EXTERN const char * toml_table_key ( const toml_table_t * tab )
```

Вернуть ключ таблицы

**Нативный результат:** `const char *`.

**Форма вызова [`toml_table_key`](../document.lm2#L24025):**

```lm2
document\config\tomlc99\toml_table_key(input_tab)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [toml.c:1952](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-1952)

Источник: [toml.h:150](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L150) · [toml.h:151](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L151)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: TOML](https://ru.wikipedia.org/wiki/TOML) · [Репозиторий: tomlc99: toml_table_key](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L151)


<a id="method-capi_68b9cbed05e47c9a"></a>
## `toml_table_narr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tab` | `@const_toml_table_t` | Разобранная таблица TOML с парами ключ/значение, массивами и вложенными таблицами. † |

**Тип результата LMX:** `int`.

```c
TOML_EXTERN int toml_table_narr ( const toml_table_t * tab )
```

Возвращает количество array в таблице

**Нативный результат:** `int`.

**Форма вызова [`toml_table_narr`](../document.lm2#L24035):**

```lm2
document\config\tomlc99\toml_table_narr(input_tab)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [toml.c:1948](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-1948)

Источник: [toml.h:144](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L144) · [toml.h:145](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L145)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: TOML](https://ru.wikipedia.org/wiki/TOML) · [Репозиторий: tomlc99: toml_table_narr](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L145)


<a id="method-capi_378a55c6d3ed52a8"></a>
## `toml_table_nkval`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tab` | `@const_toml_table_t` | Разобранная таблица TOML с парами ключ/значение, массивами и вложенными таблицами. † |

**Тип результата LMX:** `int`.

```c
TOML_EXTERN int toml_table_nkval ( const toml_table_t * tab )
```

Вернуть количество значений ключа в таблице

**Нативный результат:** `int`.

**Форма вызова [`toml_table_nkval`](../document.lm2#L24041):**

```lm2
document\config\tomlc99\toml_table_nkval(input_tab)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [toml.c:1946](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-1946)

Источник: [toml.h:141](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L141) · [toml.h:142](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L142)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: TOML](https://ru.wikipedia.org/wiki/TOML) · [Репозиторий: tomlc99: toml_table_nkval](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L142)


<a id="method-capi_0eade40fe32480b6"></a>
## `toml_table_ntab`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tab` | `@const_toml_table_t` | Разобранная таблица TOML с парами ключ/значение, массивами и вложенными таблицами. † |

**Тип результата LMX:** `int`.

```c
TOML_EXTERN int toml_table_ntab ( const toml_table_t * tab )
```

Возвращает количество подтаблиц в таблице

**Нативный результат:** `int`.

**Форма вызова [`toml_table_ntab`](../document.lm2#L24047):**

```lm2
document\config\tomlc99\toml_table_ntab(input_tab)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [toml.c:1950](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-1950)

Источник: [toml.h:147](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L147) · [toml.h:148](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L148)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: TOML](https://ru.wikipedia.org/wiki/TOML) · [Репозиторий: tomlc99: toml_table_ntab](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L148)


<a id="method-capi_c38484a05faf165c"></a>
## `toml_timestamp_at`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arr` | `@const_toml_array_t` | Разобранный массив TOML с элементами и сведениями об их виде. † |
| `idx` | `int` | Индекс требуемого элемента массива, начиная с нуля. † |

**Тип результата LMX:** `toml_datum_t`.

```c
TOML_EXTERN toml_datum_t toml_timestamp_at ( const toml_array_t * arr , int idx )
```

**Нативный результат:** `toml_datum_t`.

**Фрагмент исходного примера:**

```c
  prindent();
  printf("%f,\n", d.u.d);
  continue;
}

d = toml_timestamp_at(curarr, i);
if (d.ok) {
  prindent();
  print_timestamp(d);
  printf(",\n");
  free(d.u.ts);
  continue;
}
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: TOML в stdin либо пользовательском файле.

**Форма вызова [`toml_timestamp_at`](../document.lm2#L23791):**

```lm2
document\config\tomlc99\toml_timestamp_at(input_arr input_idx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [toml.c:2293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-2293)

Источник: [toml.h:101](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L101) · [toml_cat.c:267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tomlc99/toml_cat.c#L267)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: TOML](https://ru.wikipedia.org/wiki/TOML) · [Репозиторий: tomlc99: toml_timestamp_at](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L101)


<a id="method-capi_17a10be1d9259004"></a>
## `toml_timestamp_in`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arr` | `@const_toml_table_t` | Разобранный массив TOML с элементами и сведениями об их виде. † |
| `key` | `const_char_ptr` | Ключ поля таблицы, определяющий искомое значение. † |

**Тип результата LMX:** `toml_datum_t`.

```c
TOML_EXTERN toml_datum_t toml_timestamp_in ( const toml_table_t * arr , const char * key )
```

**Нативный результат:** `toml_datum_t`.

**Фрагмент исходного примера:**

```c
  prindent();
  printf("%s = %f,\n", key, d.u.d);
  continue;
}

d = toml_timestamp_in(curtab, key);
if (d.ok) {
  prindent();
  printf("%s = ", key);
  print_timestamp(d);
  printf(",\n");
  free(d.u.ts);
  continue;
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: TOML в stdin либо пользовательском файле.

**Форма вызова [`toml_timestamp_in`](../document.lm2#L23839):**

```lm2
document\config\tomlc99\toml_timestamp_in(input_arr input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [toml.c:2354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-2354)

Источник: [toml.h:118](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L118) · [toml_cat.c:191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tomlc99/toml_cat.c#L191)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: TOML](https://ru.wikipedia.org/wiki/TOML) · [Репозиторий: tomlc99: toml_timestamp_in](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L118)


<a id="method-capi_47901208b90c119c"></a>
## `toml_ucs_to_utf8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `code` | `int64_t` | Кодовая точка Unicode для кодирования в байты UTF-8. † |
| `buf` | `char_array_6_parameter` | Буфер для последовательности байтов UTF-8 одной кодовой точки. † |

**Тип результата LMX:** `int`.

```c
TOML_EXTERN int toml_ucs_to_utf8 ( int64_t code , char buf [ 6 ] )
```

Преобразуйте код UCS char  в код utf8 и верните его в buf. Возвращает #byte, использованных в buf для кодирования char или -1 в случае ошибки.

**Нативный результат:** `int`.

**Форма вызова [`toml_ucs_to_utf8`](../document.lm2#L23700):**

```lm2
document\config\tomlc99\toml_ucs_to_utf8(input_code input_buf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [toml.c:198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-198)

Источник: [toml.c:193](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.c#L193) · [toml.h:157](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L157)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: TOML](https://ru.wikipedia.org/wiki/TOML) · [Репозиторий: tomlc99: toml_ucs_to_utf8](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L157)


<a id="method-capi_d2ce916e8e035c7e"></a>
## `toml_utf8_to_ucs`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `orig` | `const_char_ptr` | Входная последовательность UTF-8 для декодирования одной кодовой точки. † |
| `len` | `int` | Число доступных входных байтов. † |
| `ret` | `@int64_t` | Принимает декодированную кодовую точку Unicode. † |

**Тип результата LMX:** `int`.

```c
TOML_EXTERN int toml_utf8_to_ucs ( const char * orig , int len , int64_t * ret )
```

Преобразуйте char в utf8 в UCS и сохраните его в *ret. Возвращает количество использованных byte или -1 в случае сбоя.

**Нативный результат:** `int`.

**Форма вызова [`toml_utf8_to_ucs`](../document.lm2#L23686):**

```lm2
document\config\tomlc99\toml_utf8_to_ucs(input_orig input_len input_ret)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [toml.c:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-97)

Источник: [toml.c:93](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.c#L93) · [toml.h:156](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L156)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: TOML](https://ru.wikipedia.org/wiki/TOML) · [Репозиторий: tomlc99: toml_utf8_to_ucs](https://github.com/cktan/tomlc99/blob/62ce93ceb713dc49909d0fef1411f9d37bef83f2/toml.h#L156)
