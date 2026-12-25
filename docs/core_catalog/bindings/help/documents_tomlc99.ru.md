# documents:tomlc99 — справка по методам

Закреплённая версия исходников: `62ce93ceb713`. Лицензия: MIT.

<a id="example"></a>
## Пример на LMX · `toml_array_nelem`

Прочитаем TOML с записью `values = [1, 2, 3]`. Получим массив через `toml_array_in` и сохраним корневую таблицу на время чтения.

```lm2
ValuesCount:
    const: values :@document.config\tomlc99\toml_array_t
    return: int
    run:
        return: document.config\tomlc99\toml_array_nelem(values)
```

Длина массива равна 3, поэтому доступны индексы 0, 1 и 2. После работы с массивом освободите таблицу через `toml_free`.

[`toml_array_nelem`](#method-capi_f17a05b71ce615c8)

## Практические примеры

- [Суммировать массив из TOML](#scenario-data_toml_array)
- [Получить самостоятельную строку из TOML](#scenario-data_toml_owned_string)
- [Прочитать настройки вложенной таблицы TOML](#scenario-data_toml_server)

## Примеры вызовов

[`toml_array_key`](#worked-capi_9f74ed88731bde31) · [`toml_int_in`](#worked-capi_bb64740d2b42fc09) · [`toml_key_exists`](#worked-capi_59e49fa8ca06d773) · [`toml_string_in`](#worked-capi_0094f31730766ec6)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_9210f89c0c483df3"></a>
## `toml_array_at`

... получить array или таблицу по index.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arr` | `const: @toml_array_t` | Разобранный массив TOML с элементами и сведениями об их виде. † |
| `idx` | `int` | Индекс требуемого элемента массива, начиная с нуля. † |

**Тип результата LMX:** `@toml_array_t`.

```c
TOML_EXTERN toml_array_t * toml_array_at ( const toml_array_t * arr , int idx )
```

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

Передайте TOML через стандартный ввод или укажите файл. Лицензия примера — MIT.

**Форма вызова [`toml_array_at`](../document.lm2#L23789):**

```lm2
document.config\tomlc99\toml_array_at(input_arr input_idx)
```

**Реализация C:** [toml.c:1956](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-1956)

Источник: [toml.h:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-102) · [LMX adapter: document.lm2:23781](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23781) · [toml.h:103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-103) · [LMX adapter: document.lm2:23781](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23781) · [toml_json.c:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_json.c&lang=ru#line-168)

[По теме: Как INI, TOML и YAML задают configuration](../../../../html/read.html?doc=html/reading/configuration.ru.md&lang=ru)


<a id="method-capi_77e21fd890345d6b"></a>
## `toml_array_in`

.. получить array или таблицу с помощью ключа.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tab` | `const: @toml_table_t` | Разобранная таблица TOML с парами ключ/значение, массивами и вложенными таблицами. † |
| `key` | `const: @char` | Ключ поля таблицы, определяющий искомое значение. † |

**Тип результата LMX:** `@toml_array_t`.

```c
TOML_EXTERN toml_array_t * toml_array_in ( const toml_table_t * tab , const char * key )
```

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

Передайте TOML через стандартный ввод или укажите файл. Лицензия примера — MIT.

**Форма вызова [`toml_array_in`](../document.lm2#L23908):**

```lm2
document.config\tomlc99\toml_array_in(input_tab input_key)
```

**Реализация C:** [toml.c:1906](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-1906)

Источник: [toml.h:120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-120) · [LMX adapter: document.lm2:23900](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23900) · [toml.h:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-121) · [LMX adapter: document.lm2:23900](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23900) · [toml_json.c:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_json.c&lang=ru#line-129)

[По теме: Как INI, TOML и YAML задают configuration](../../../../html/read.html?doc=html/reading/configuration.ru.md&lang=ru)


<a id="method-capi_9f74ed88731bde31"></a>
## `toml_array_key`

Вернуть ключ array

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arr` | `const: @toml_array_t` | Разобранный массив TOML с элементами и сведениями об их виде. † |

**Тип результата LMX:** `const: @char`.

```c
TOML_EXTERN const char * toml_array_key ( const toml_array_t * arr )
```

**Нативный результат:** `const char *`.

**Форма вызова [`toml_array_key`](../document.lm2#L24049):**

```lm2
document.config\tomlc99\toml_array_key(input_arr)
```

<a id="worked-capi_9f74ed88731bde31"></a>
**Пример на LMX · `toml_array_key`**

Сохраним адрес, возвращённый `toml_array_key`, и проверим его перед обращением к данным.

```lm2
const: address :@char document.config\tomlc99\toml_array_key(arr)
hasAddress :int (address != 0)
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

**Реализация C:** [toml.c:1942](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-1942)

Источник: [toml.h:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-138) · [LMX adapter: document.lm2:24043](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24043) · [toml.h:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-139) · [LMX adapter: document.lm2:24043](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24043)

[По теме: Как INI, TOML и YAML задают configuration](../../../../html/read.html?doc=html/reading/configuration.ru.md&lang=ru)


<a id="method-capi_6bac848a8e56de2f"></a>
## `toml_array_kind`

Возвращает тип array: 't'able, 'a'rray, 'v'alue, 'm'ixed.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arr` | `const: @toml_array_t` | Разобранный массив TOML с элементами и сведениями об их виде. † |

**Тип результата LMX:** `char`.

```c
TOML_EXTERN char toml_array_kind ( const toml_array_t * arr )
```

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

Передайте TOML через стандартный ввод или укажите файл. Лицензия примера — MIT.

**Форма вызова [`toml_array_kind`](../document.lm2#L24032):**

```lm2
document.config\tomlc99\toml_array_kind(input_arr)
```

**Реализация C:** [toml.c:1928](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-1928)

Источник: [toml.h:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-129) · [LMX adapter: document.lm2:24026](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24026) · [toml.h:130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-130) · [LMX adapter: document.lm2:24026](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24026) · [toml_json.c:153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_json.c&lang=ru#line-153)

[По теме: Как INI, TOML и YAML задают configuration](../../../../html/read.html?doc=html/reading/configuration.ru.md&lang=ru)


<a id="method-capi_f17a05b71ce615c8"></a>
## `toml_array_nelem`

... получить размер array.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arr` | `const: @toml_array_t` | Разобранный массив TOML с элементами и сведениями об их виде. † |

**Тип результата LMX:** `int`.

```c
TOML_EXTERN int toml_array_nelem ( const toml_array_t * arr )
```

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

Передайте TOML через стандартный ввод или укажите файл. Лицензия примера — MIT.

**Форма вызова [`toml_array_nelem`](../document.lm2#L24059):**

```lm2
document.config\tomlc99\toml_array_nelem(input_arr)
```

**Реализация C:** [toml.c:1940](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-1940)

Источник: [toml.h:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-94) · [LMX adapter: document.lm2:24053](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24053) · [toml.h:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-95) · [LMX adapter: document.lm2:24053](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24053) · [toml_json.c:164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_json.c&lang=ru#line-164)

[По теме: Как INI, TOML и YAML задают configuration](../../../../html/read.html?doc=html/reading/configuration.ru.md&lang=ru)


<a id="method-capi_637e536d5d965baf"></a>
## `toml_array_type`

Для type array 'v'alue верните type значений i:int, d:double, b:bool, s:string, t:time, D:date, T:timestamp, 'm'ixed 0, если неизвестно.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arr` | `const: @toml_array_t` | Разобранный массив TOML с элементами и сведениями об их виде. † |

**Тип результата LMX:** `char`.

```c
TOML_EXTERN char toml_array_type ( const toml_array_t * arr )
```

**Нативный результат:** `char`.

**Форма вызова [`toml_array_type`](../document.lm2#L24039):**

```lm2
document.config\tomlc99\toml_array_type(input_arr)
```

**Реализация C:** [toml.c:1930](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-1930)

Источник: [toml.h:132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-132) · [LMX adapter: document.lm2:24026](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24026) · [toml.h:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-136) · [LMX adapter: document.lm2:24026](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24026)

[По теме: Как INI, TOML и YAML задают configuration](../../../../html/read.html?doc=html/reading/configuration.ru.md&lang=ru)


<a id="method-capi_b4e770b49faa2f07"></a>
## `toml_bool_at`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arr` | `const: @toml_array_t` | Разобранный массив TOML с элементами и сведениями об их виде. † |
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

Передайте TOML через стандартный ввод или укажите файл. Лицензия примера — MIT.

**Форма вызова [`toml_bool_at`](../document.lm2#L23811):**

```lm2
document.config\tomlc99\toml_bool_at(input_arr input_idx)
```

**Реализация C:** [toml.c:2272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-2272)

Источник: [toml.h:98](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-98) · [LMX adapter: document.lm2:23804](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23804) · [toml_cat.c:246](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_cat.c&lang=ru#line-246)

[По теме: Как INI, TOML и YAML задают configuration](../../../../html/read.html?doc=html/reading/configuration.ru.md&lang=ru)


<a id="method-capi_ea0cd8ac819a0185"></a>
## `toml_bool_in`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arr` | `const: @toml_table_t` | Разобранный массив TOML с элементами и сведениями об их виде. † |
| `key` | `const: @char` | Ключ поля таблицы, определяющий искомое значение. † |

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

Передайте TOML через стандартный ввод или укажите файл. Лицензия примера — MIT.

**Форма вызова [`toml_bool_in`](../document.lm2#L23859):**

```lm2
document.config\tomlc99\toml_bool_in(input_arr input_key)
```

**Реализация C:** [toml.c:2333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-2333)

Источник: [toml.h:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-114) · [LMX adapter: document.lm2:23852](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23852) · [toml_cat.c:170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_cat.c&lang=ru#line-170)

[По теме: Как INI, TOML и YAML задают configuration](../../../../html/read.html?doc=html/reading/configuration.ru.md&lang=ru)


<a id="method-capi_f21c5d51df147b8d"></a>
## `toml_double_at`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arr` | `const: @toml_array_t` | Разобранный массив TOML с элементами и сведениями об их виде. † |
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

Передайте TOML через стандартный ввод или укажите файл. Лицензия примера — MIT.

**Форма вызова [`toml_double_at`](../document.lm2#L23817):**

```lm2
document.config\tomlc99\toml_double_at(input_arr input_idx)
```

**Реализация C:** [toml.c:2286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-2286)

Источник: [toml.h:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-100) · [LMX adapter: document.lm2:23804](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23804) · [toml_cat.c:260](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_cat.c&lang=ru#line-260)

[По теме: Как INI, TOML и YAML задают configuration](../../../../html/read.html?doc=html/reading/configuration.ru.md&lang=ru)


<a id="method-capi_730875c89f027077"></a>
## `toml_double_in`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arr` | `const: @toml_table_t` | Разобранный массив TOML с элементами и сведениями об их виде. † |
| `key` | `const: @char` | Ключ поля таблицы, определяющий искомое значение. † |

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

Передайте TOML через стандартный ввод или укажите файл. Лицензия примера — MIT.

**Форма вызова [`toml_double_in`](../document.lm2#L23865):**

```lm2
document.config\tomlc99\toml_double_in(input_arr input_key)
```

**Реализация C:** [toml.c:2347](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-2347)

Источник: [toml.h:116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-116) · [LMX adapter: document.lm2:23852](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23852) · [toml_cat.c:184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_cat.c&lang=ru#line-184)

[По теме: Как INI, TOML и YAML задают configuration](../../../../html/read.html?doc=html/reading/configuration.ru.md&lang=ru)


<a id="method-capi_7a6fd6cc0cb8d1f7"></a>
## `toml_free`

Освободите таблицу, возвращенную function toml_parse() или toml_parse_file(). После вызова этой function любые handle, к которым осуществляется прямой или косвенный доступ через эту вкладку, перестают быть действительными.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tab` | `@toml_table_t` | Разобранная таблица TOML с парами ключ/значение, массивами и вложенными таблицами. † |

```c
TOML_EXTERN void toml_free ( toml_table_t * tab )
```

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

Передайте TOML через стандартный ввод или укажите файл. Лицензия примера — MIT.

**Форма вызова [`toml_free`](../document.lm2#L24103):**

```lm2
document.config\tomlc99\toml_free(input_tab)
```

**Реализация C:** [toml.c:1583](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-1583)

Источник: [toml.h:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-58) · [LMX adapter: document.lm2:24097](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24097) · [toml.h:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-62) · [LMX adapter: document.lm2:24097](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24097) · [toml_json.c:204](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_json.c&lang=ru#line-204)

[По теме: Как INI, TOML и YAML задают configuration](../../../../html/read.html?doc=html/reading/configuration.ru.md&lang=ru)


<a id="method-capi_4374b2a1f03ccada"></a>
## `toml_int_at`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arr` | `const: @toml_array_t` | Разобранный массив TOML с элементами и сведениями об их виде. † |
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

Передайте TOML через стандартный ввод или укажите файл. Лицензия примера — MIT.

**Форма вызова [`toml_int_at`](../document.lm2#L23823):**

```lm2
document.config\tomlc99\toml_int_at(input_arr input_idx)
```

**Реализация C:** [toml.c:2279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-2279)

Источник: [toml.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-99) · [LMX adapter: document.lm2:23804](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23804) · [toml_cat.c:253](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_cat.c&lang=ru#line-253)

[По теме: Как INI, TOML и YAML задают configuration](../../../../html/read.html?doc=html/reading/configuration.ru.md&lang=ru)


<a id="method-capi_bb64740d2b42fc09"></a>
## `toml_int_in`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arr` | `const: @toml_table_t` | Разобранный массив TOML с элементами и сведениями об их виде. † |
| `key` | `const: @char` | Ключ поля таблицы, определяющий искомое значение. † |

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

Передайте TOML через стандартный ввод или укажите файл. Лицензия примера — MIT.

**Форма вызова [`toml_int_in`](../document.lm2#L23871):**

```lm2
document.config\tomlc99\toml_int_in(input_arr input_key)
```

<a id="worked-capi_bb64740d2b42fc09"></a>
**Пример на LMX · `toml_int_in`**

Фрагмент разбирает `retries = 3` и читает это целое.

```lm2
sourceBytes :[]char "retries = 3\n\0"
error :[200]char
settings :@document.config\tomlc99\toml_table_t document.config\tomlc99\toml_parse(@sourceBytes[0] @error[0] 200)
keyName :[]char "retries\0"
document.config\tomlc99\toml_int_in(settings @keyName[0])
```

Результат toml_datum_t включает признак ok и значение. После ok приложение проверяет диапазон: например, от 0 до 5 включительно.

**Реализация C:** [toml.c:2340](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-2340)

Источник: [toml.h:115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-115) · [LMX adapter: document.lm2:23852](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23852) · [toml_cat.c:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_cat.c&lang=ru#line-177)

[По теме: Как INI, TOML и YAML задают configuration](../../../../html/read.html?doc=html/reading/configuration.ru.md&lang=ru)


<a id="method-capi_59e49fa8ca06d773"></a>
## `toml_key_exists`

... возвращает 1, если ключ существует на вкладке, 0 в противном случае.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tab` | `const: @toml_table_t` | Разобранная таблица TOML с парами ключ/значение, массивами и вложенными таблицами. † |
| `key` | `const: @char` | Ключ поля таблицы, определяющий искомое значение. † |

**Тип результата LMX:** `int`.

```c
TOML_EXTERN int toml_key_exists ( const toml_table_t * tab , const char * key )
```

**Нативный результат:** `int`.

**Форма вызова [`toml_key_exists`](../document.lm2#L23896):**

```lm2
document.config\tomlc99\toml_key_exists(input_tab input_key)
```

<a id="worked-capi_59e49fa8ca06d773"></a>
**Пример на LMX · `toml_key_exists`**

Фрагмент разбирает `retries = 3` и спрашивает, есть ли key retries.

```lm2
sourceBytes :[]char "retries = 3\n\0"
error :[200]char
settings :@document.config\tomlc99\toml_table_t document.config\tomlc99\toml_parse(@sourceBytes[0] @error[0] 200)
keyName :[]char "retries\0"
document.config\tomlc99\toml_key_exists(settings @keyName[0])
```

Наличие key не сообщает его type или допустимость значения. Это первый вопрос перед выбором default, значения по умолчанию.

**Реализация C:** [toml.c:1880](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-1880)

Источник: [toml.h:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-109) · [LMX adapter: document.lm2:23888](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23888) · [toml.h:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-110) · [LMX adapter: document.lm2:23888](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23888)

[По теме: Как INI, TOML и YAML задают configuration](../../../../html/read.html?doc=html/reading/configuration.ru.md&lang=ru)


<a id="method-capi_013ef6d12a9986db"></a>
## `toml_key_in`

... получить ключ в таблице keyidx. Верните 0, если оно выходит за пределы диапазона.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tab` | `const: @toml_table_t` | Разобранная таблица TOML с парами ключ/значение, массивами и вложенными таблицами. † |
| `keyidx` | `int` | Позиция перечисляемого ключа таблицы, начиная с нуля. † |

**Тип результата LMX:** `const: @char`.

```c
TOML_EXTERN const char * toml_key_in ( const toml_table_t * tab , int keyidx )
```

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

Передайте TOML через стандартный ввод или укажите файл. Лицензия примера — MIT.

**Форма вызова [`toml_key_in`](../document.lm2#L23943):**

```lm2
document.config\tomlc99\toml_key_in(input_tab input_keyidx)
```

**Реализация C:** [toml.c:1865](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-1865)

Источник: [toml.h:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-107) · [LMX adapter: document.lm2:23935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23935) · [toml.h:108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-108) · [LMX adapter: document.lm2:23935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23935) · [toml_json.c:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_json.c&lang=ru#line-121)

[По теме: Как INI, TOML и YAML задают configuration](../../../../html/read.html?doc=html/reading/configuration.ru.md&lang=ru)


<a id="method-capi_e9da4580c34079bf"></a>
## `toml_parse`

Разберите string, содержащую полную конфигурацию. Вернуть таблицу в случае успеха или 0 в противном случае. Вызывающий должен после использования toml_free(возвращаемое значение).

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

**Нативный результат:** `toml_table_t *`.

**Форма вызова [`toml_parse`](../document.lm2#L23776):**

```lm2
document.config\tomlc99\toml_parse(input_conf input_errbuf input_errbufsz)
```

**Реализация C:** [toml.c:1402](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-1402)

Источник: [toml.h:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-51) · [LMX adapter: document.lm2:23766](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23766) · [toml.h:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-55) · [LMX adapter: document.lm2:23766](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23766) · [toml.h:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-55) · [LMX adapter: document.lm2:23766](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23766)

[По теме: Как INI, TOML и YAML задают configuration](../../../../html/read.html?doc=html/reading/configuration.ru.md&lang=ru)


<a id="method-capi_a7e2c8a4373ace87"></a>
## `toml_parse_file`

Разобрать файл. Вернуть таблицу в случае успеха или 0 в противном случае. Вызывающий должен после использования toml_free(возвращаемое значение).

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

Передайте TOML через стандартный ввод или укажите файл. Лицензия примера — MIT.

**Форма вызова [`toml_parse_file`](../document.lm2#L23761):**

```lm2
document.config\tomlc99\toml_parse_file(input_fp input_errbuf input_errbufsz)
```

**Реализация C:** [toml.c:1480](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-1480)

Источник: [toml.h:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-46) · [LMX adapter: document.lm2:23751](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23751) · [toml.h:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-49) · [LMX adapter: document.lm2:23751](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23751) · [toml_json.c:195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_json.c&lang=ru#line-195)

[По теме: Как INI, TOML и YAML задают configuration](../../../../html/read.html?doc=html/reading/configuration.ru.md&lang=ru)


<a id="method-capi_ac66702396f1ee0a"></a>
## `toml_raw_at`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arr` | `const: @toml_array_t` | Разобранный массив TOML с элементами и сведениями об их виде. † |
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

Передайте TOML через стандартный ввод или укажите файл. Лицензия примера — MIT.

**Форма вызова [`toml_raw_at`](../document.lm2#L23847):**

```lm2
document.config\tomlc99\toml_raw_at(input_arr input_idx)
```

**Реализация C:** [toml.c:1924](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-1924)

Источник: [toml.h:167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-167) · [LMX adapter: document.lm2:23840](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23840) · [toml_json.c:178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_json.c&lang=ru#line-178)

[По теме: Как INI, TOML и YAML задают configuration](../../../../html/read.html?doc=html/reading/configuration.ru.md&lang=ru)

<a id="scenario-data_toml_array"></a>
**Суммировать массив из TOML**

Получим массив weights из конфигурации и прочитаем каждое значение как 64-битное целое. Размер массива задаёт границу цикла, а успешное преобразование проверяется для каждого элемента.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/document.lm2"

TomlArray:
    return: int
    run:
        []char:
            weightsKey := "weights\0"
            sourceBytes := "weights = [3, 5, 8]\n\0"
        const: source :@char @sourceBytes[0]
        @char:
            configuration := standard.malloc(standard.strlen(source) + 1)
            error := standard.malloc(200)
        standard.assert(configuration != 0 && error != 0)
        standard.strcpy(configuration, source)
        root :@document.config\tomlc99\toml_table_t document.config\toml_parse(configuration, error, 200)
        standard.assert(root != 0)
        weights :@document.config\tomlc99\toml_array_t document.config\toml_array_in(root, @weightsKey[0])
        standard.assert(weights != 0)
        count :int document.config\toml_array_nelem(weights)
        int64_t:
            total := 0
            value := 0
        i :int 0
        while: i < count
            standard.assert(document.config\toml_rtoi(document.config\toml_raw_at(weights, i), @value) = 0)
            total := total + value
            i := i + 1
        standard.assert(count = 3 && total = 16)
        standard.assert(count = 3 && total = 16)
        standard.puts("weights: 3, total: 16")
        document.config\toml_free(root)
        standard.free(error)
        standard.free(configuration)
        return: 0
```

Три веса 3, 5 и 8 дают сумму 16. Сам массив принадлежит дереву TOML и освобождается вместе с корнем.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_toml_array.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_toml_array.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_84c69666f59c6af0"></a>
## `toml_raw_in`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tab` | `const: @toml_table_t` | Разобранная таблица TOML с парами ключ/значение, массивами и вложенными таблицами. † |
| `key` | `const: @char` | Ключ поля таблицы, определяющий искомое значение. † |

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

Передайте TOML через стандартный ввод или укажите файл. Лицензия примера — MIT.

**Форма вызова [`toml_raw_in`](../document.lm2#L23930):**

```lm2
document.config\tomlc99\toml_raw_in(input_tab input_key)
```

**Реализация C:** [toml.c:1897](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-1897)

Источник: [toml.h:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-166) · [LMX adapter: document.lm2:23923](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23923) · [toml_json.c:127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_json.c&lang=ru#line-127)

[По теме: Как INI, TOML и YAML задают configuration](../../../../html/read.html?doc=html/reading/configuration.ru.md&lang=ru)


<a id="method-capi_e50847cc2583c521"></a>
## `toml_rtob`

Необработанное значение в boolean значение

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `toml_raw_t` | Исходный текст значения TOML для преобразования в требуемое машинное значение. † |
| `ret` | `@int` | Принимает разобранное логическое значение как ноль либо ненулевое значение. † |

**Тип результата LMX:** `int`.

```c
TOML_EXTERN int toml_rtob ( toml_raw_t s , int * ret )
```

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

Передайте TOML через стандартный ввод или укажите файл. Лицензия примера — MIT.

**Форма вызова [`toml_rtob`](../document.lm2#L23984):**

```lm2
document.config\tomlc99\toml_rtob(input_s input_ret)
```

**Реализация C:** [toml.c:2055](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-2055)

Источник: [toml.c:2054](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-2054) · [toml.h:169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-169) · [LMX adapter: document.lm2:23976](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23976) · [toml_json.c:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_json.c&lang=ru#line-83)

[По теме: Как INI, TOML и YAML задают configuration](../../../../html/read.html?doc=html/reading/configuration.ru.md&lang=ru)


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

**Форма вызова [`toml_rtod`](../document.lm2#L23955):**

```lm2
document.config\tomlc99\toml_rtod(input_s input_ret)
```

**Реализация C:** [toml.c:2205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-2205)

Источник: [toml.h:171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-171) · [LMX adapter: document.lm2:23948](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23948)

[По теме: Как INI, TOML и YAML задают configuration](../../../../html/read.html?doc=html/reading/configuration.ru.md&lang=ru)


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

Передайте TOML через стандартный ввод или укажите файл. Лицензия примера — MIT.

**Форма вызова [`toml_rtod_ex`](../document.lm2#L23971):**

```lm2
document.config\tomlc99\toml_rtod_ex(input_s input_ret input_buf input_buflen)
```

**Реализация C:** [toml.c:2146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-2146)

Источник: [toml.h:172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-172) · [LMX adapter: document.lm2:23960](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23960) · [toml_json.c:85](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_json.c&lang=ru#line-85)

[По теме: Как INI, TOML и YAML задают configuration](../../../../html/read.html?doc=html/reading/configuration.ru.md&lang=ru)


<a id="method-capi_aa4ef7b1d4a1edb2"></a>
## `toml_rtoi`

Необработанное значение до integer

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `toml_raw_t` | Исходный текст значения TOML для преобразования в требуемое машинное значение. † |
| `ret` | `@int64_t` | Принимает разобранное знаковое 64-битное целое. † |

**Тип результата LMX:** `int`.

```c
TOML_EXTERN int toml_rtoi ( toml_raw_t s , int64_t * ret )
```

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

Передайте TOML через стандартный ввод или укажите файл. Лицензия примера — MIT.

**Форма вызова [`toml_rtoi`](../document.lm2#L23997):**

```lm2
document.config\tomlc99\toml_rtoi(input_s input_ret)
```

**Реализация C:** [toml.c:2073](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-2073)

Источник: [toml.c:2072](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-2072) · [toml.h:170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-170) · [LMX adapter: document.lm2:23989](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23989) · [toml_json.c:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_json.c&lang=ru#line-81)

[По теме: Как INI, TOML и YAML задают configuration](../../../../html/read.html?doc=html/reading/configuration.ru.md&lang=ru)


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

Передайте TOML через стандартный ввод или укажите файл. Лицензия примера — MIT.

**Форма вызова [`toml_rtos`](../document.lm2#L24009):**

```lm2
document.config\tomlc99\toml_rtos(input_s input_ret)
```

**Реализация C:** [toml.c:2210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-2210)

Источник: [toml.h:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-168) · [LMX adapter: document.lm2:24002](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24002) · [toml_json.c:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_json.c&lang=ru#line-76)

[По теме: Как INI, TOML и YAML задают configuration](../../../../html/read.html?doc=html/reading/configuration.ru.md&lang=ru)

<a id="scenario-data_toml_owned_string"></a>
**Получить самостоятельную строку из TOML**

Преобразуем записанную в TOML строку с последовательностью \n в строку с настоящим переводом строки. toml_rtos создаёт отдельный буфер, поэтому полученное значение можно сохранить после удаления дерева конфигурации.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/document.lm2"

TomlOwnedString:
    return: int
    run:
        []char:
            titleKey := "title\0"
            sourceBytes := "title = \"Line\\nTwo\"\n\0"
        const: source :@char @sourceBytes[0]
        @char:
            configuration := standard.malloc(standard.strlen(source) + 1)
            error := standard.malloc(200)
            title := 0
        standard.assert(configuration != 0 && error != 0)
        standard.strcpy(configuration, source)
        root :@document.config\tomlc99\toml_table_t document.config\toml_parse(configuration, error, 200)
        standard.assert(root != 0)
        standard.assert(document.config\toml_rtos(document.config\toml_raw_in(root, @titleKey[0]), @title) = 0)
        standard.assert(title != 0)
        document.config\toml_free(root)
        standard.free(error)
        standard.free(configuration)
        standard.assert(standard.strcmp(title, "Line\nTwo") = 0)
        standard.assert(standard.strlen(title) = 8)
        standard.puts("title bytes: 8")
        standard.free(title)
        return: 0
```

После освобождения дерева строка по-прежнему содержит Line, перевод строки и Two — всего 8 байт. Её собственный буфер освобождаем последним.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_toml_owned_string.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_toml_owned_string.lm3&lang=ru&ref=main#line-1)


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

Передайте TOML через стандартный ввод или укажите файл. Лицензия примера — MIT.

**Форма вызова [`toml_rtots`](../document.lm2#L24021):**

```lm2
document.config\tomlc99\toml_rtots(input_s input_ret)
```

**Реализация C:** [toml.c:1966](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-1966)

Источник: [toml.h:173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-173) · [LMX adapter: document.lm2:24014](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24014) · [toml_json.c:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_json.c&lang=ru#line-87)

[По теме: Как INI, TOML и YAML задают configuration](../../../../html/read.html?doc=html/reading/configuration.ru.md&lang=ru)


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

**Форма вызова [`toml_set_memutil`](../document.lm2#L23717):**

```lm2
document.config\tomlc99\toml_set_memutil(input_xxmalloc input_xxfree)
```

**Реализация C:** [toml.c:41](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-41)

Источник: [toml.h:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-158) · [LMX adapter: document.lm2:23711](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23711)

[По теме: Как INI, TOML и YAML задают configuration](../../../../html/read.html?doc=html/reading/configuration.ru.md&lang=ru)


<a id="method-capi_01b0211771c2d7b3"></a>
## `toml_string_at`

... получить значения с помощью index.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arr` | `const: @toml_array_t` | Разобранный массив TOML с элементами и сведениями об их виде. † |
| `idx` | `int` | Индекс требуемого элемента массива, начиная с нуля. † |

**Тип результата LMX:** `toml_datum_t`.

```c
TOML_EXTERN toml_datum_t toml_string_at ( const toml_array_t * arr , int idx )
```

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

Передайте TOML через стандартный ввод или укажите файл. Лицензия примера — MIT.

**Форма вызова [`toml_string_at`](../document.lm2#L23830):**

```lm2
document.config\tomlc99\toml_string_at(input_arr input_idx)
```

**Реализация C:** [toml.c:2265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-2265)

Источник: [toml.h:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-96) · [LMX adapter: document.lm2:23804](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23804) · [toml.h:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-97) · [LMX adapter: document.lm2:23804](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23804) · [toml_cat.c:237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_cat.c&lang=ru#line-237)

[По теме: Как INI, TOML и YAML задают configuration](../../../../html/read.html?doc=html/reading/configuration.ru.md&lang=ru)


<a id="method-capi_0094f31730766ec6"></a>
## `toml_string_in`

... получить значения с помощью ключа.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arr` | `const: @toml_table_t` | Разобранный массив TOML с элементами и сведениями об их виде. † |
| `key` | `const: @char` | Ключ поля таблицы, определяющий искомое значение. † |

**Тип результата LMX:** `toml_datum_t`.

```c
TOML_EXTERN toml_datum_t toml_string_in ( const toml_table_t * arr , const char * key )
```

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

Передайте TOML через стандартный ввод или укажите файл. Лицензия примера — MIT.

**Форма вызова [`toml_string_in`](../document.lm2#L23878):**

```lm2
document.config\tomlc99\toml_string_in(input_arr input_key)
```

<a id="worked-capi_0094f31730766ec6"></a>
**Пример на LMX · `toml_string_in`**

Фрагмент разбирает `retries = "3"` и читает эту string.

```lm2
sourceBytes :[]char "retries = \"3\"\n\0"
error :[200]char
settings :@document.config\tomlc99\toml_table_t document.config\tomlc99\toml_parse(@sourceBytes[0] @error[0] 200)
keyName :[]char "retries\0"
document.config\tomlc99\toml_string_in(settings @keyName[0])
```

Теперь type — string. Успех чтения не делает её integer; выделенную library строку освобождают согласно её договору после использования.

**Реализация C:** [toml.c:2323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-2323)

Источник: [toml.h:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-111) · [LMX adapter: document.lm2:23852](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23852) · [toml.h:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-112) · [LMX adapter: document.lm2:23852](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23852) · [toml_cat.c:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_cat.c&lang=ru#line-160)

[По теме: Как INI, TOML и YAML задают configuration](../../../../html/read.html?doc=html/reading/configuration.ru.md&lang=ru)


<a id="method-capi_84c3a3ce64cc9632"></a>
## `toml_table_at`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arr` | `const: @toml_array_t` | Разобранный массив TOML с элементами и сведениями об их виде. † |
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

Передайте TOML через стандартный ввод или укажите файл. Лицензия примера — MIT.

**Форма вызова [`toml_table_at`](../document.lm2#L23800):**

```lm2
document.config\tomlc99\toml_table_at(input_arr input_idx)
```

**Реализация C:** [toml.c:1960](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-1960)

Источник: [toml.h:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-104) · [LMX adapter: document.lm2:23793](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23793) · [toml_json.c:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_json.c&lang=ru#line-145)

[По теме: Как INI, TOML и YAML задают configuration](../../../../html/read.html?doc=html/reading/configuration.ru.md&lang=ru)


<a id="method-capi_75f98c4e30a945af"></a>
## `toml_table_in`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tab` | `const: @toml_table_t` | Разобранная таблица TOML с парами ключ/значение, массивами и вложенными таблицами. † |
| `key` | `const: @char` | Ключ поля таблицы, определяющий искомое значение. † |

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

Передайте TOML через стандартный ввод или укажите файл. Лицензия примера — MIT.

**Форма вызова [`toml_table_in`](../document.lm2#L23919):**

```lm2
document.config\tomlc99\toml_table_in(input_tab input_key)
```

**Реализация C:** [toml.c:1915](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-1915)

Источник: [toml.h:123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-123) · [LMX adapter: document.lm2:23912](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23912) · [toml_json.c:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_json.c&lang=ru#line-131)

[По теме: Как INI, TOML и YAML задают configuration](../../../../html/read.html?doc=html/reading/configuration.ru.md&lang=ru)

<a id="scenario-data_toml_server"></a>
**Прочитать настройки вложенной таблицы TOML**

Разберём секцию server и отдельно преобразуем её значения в целое число и логический признак. Проверка преобразования отличает корректное значение от отсутствующего поля или неверного типа.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/document.lm2"

TomlServer:
    return: int
    run:
        []char:
            sectionName := "server\0"
            portKey := "port\0"
            enabledKey := "enabled\0"
            sourceBytes := "[server]\nport = 8080\nenabled = true\n\0"
        const: source :@char @sourceBytes[0]
        @char:
            configuration := standard.malloc(standard.strlen(source) + 1)
            error := standard.malloc(200)
        standard.assert(configuration != 0 && error != 0)
        standard.strcpy(configuration, source)
        root :@document.config\tomlc99\toml_table_t document.config\toml_parse(configuration, error, 200)
        standard.assert(root != 0)
        server :@document.config\tomlc99\toml_table_t document.config\toml_table_in(root, @sectionName[0])
        standard.assert(server != 0)
        port :int64_t 0
        enabled :int 0
        standard.assert(document.config\toml_rtoi(document.config\toml_raw_in(server, @portKey[0]), @port) = 0)
        standard.assert(document.config\toml_rtob(document.config\toml_raw_in(server, @enabledKey[0]), @enabled) = 0)
        standard.assert(port = 8080 && enabled = 1)
        standard.assert(port = 8080 && enabled = 1)
        standard.puts("server port: 8080, enabled: 1")
        document.config\toml_free(root)
        standard.free(error)
        standard.free(configuration)
        return: 0
```

Порт равен 8080, enabled включён. После чтения настроек освобождаем дерево конфигурации и рабочие буферы.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_toml_server.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_toml_server.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_1161bfb9f7724054"></a>
## `toml_table_key`

Вернуть ключ таблицы

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tab` | `const: @toml_table_t` | Разобранная таблица TOML с парами ключ/значение, массивами и вложенными таблицами. † |

**Тип результата LMX:** `const: @char`.

```c
TOML_EXTERN const char * toml_table_key ( const toml_table_t * tab )
```

**Нативный результат:** `const char *`.

**Форма вызова [`toml_table_key`](../document.lm2#L24070):**

```lm2
document.config\tomlc99\toml_table_key(input_tab)
```

**Реализация C:** [toml.c:1952](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-1952)

Источник: [toml.h:150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-150) · [LMX adapter: document.lm2:24064](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24064) · [toml.h:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-151) · [LMX adapter: document.lm2:24064](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24064)

[По теме: Как INI, TOML и YAML задают configuration](../../../../html/read.html?doc=html/reading/configuration.ru.md&lang=ru)


<a id="method-capi_68b9cbed05e47c9a"></a>
## `toml_table_narr`

Возвращает количество array в таблице

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tab` | `const: @toml_table_t` | Разобранная таблица TOML с парами ключ/значение, массивами и вложенными таблицами. † |

**Тип результата LMX:** `int`.

```c
TOML_EXTERN int toml_table_narr ( const toml_table_t * tab )
```

**Нативный результат:** `int`.

**Форма вызова [`toml_table_narr`](../document.lm2#L24080):**

```lm2
document.config\tomlc99\toml_table_narr(input_tab)
```

**Реализация C:** [toml.c:1948](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-1948)

Источник: [toml.h:144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-144) · [LMX adapter: document.lm2:24074](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24074) · [toml.h:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-145) · [LMX adapter: document.lm2:24074](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24074)

[По теме: Как INI, TOML и YAML задают configuration](../../../../html/read.html?doc=html/reading/configuration.ru.md&lang=ru)


<a id="method-capi_378a55c6d3ed52a8"></a>
## `toml_table_nkval`

Вернуть количество значений ключа в таблице

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tab` | `const: @toml_table_t` | Разобранная таблица TOML с парами ключ/значение, массивами и вложенными таблицами. † |

**Тип результата LMX:** `int`.

```c
TOML_EXTERN int toml_table_nkval ( const toml_table_t * tab )
```

**Нативный результат:** `int`.

**Форма вызова [`toml_table_nkval`](../document.lm2#L24086):**

```lm2
document.config\tomlc99\toml_table_nkval(input_tab)
```

**Реализация C:** [toml.c:1946](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-1946)

Источник: [toml.h:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-141) · [LMX adapter: document.lm2:24074](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24074) · [toml.h:142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-142) · [LMX adapter: document.lm2:24074](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24074)

[По теме: Как INI, TOML и YAML задают configuration](../../../../html/read.html?doc=html/reading/configuration.ru.md&lang=ru)


<a id="method-capi_0eade40fe32480b6"></a>
## `toml_table_ntab`

Возвращает количество подтаблиц в таблице

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tab` | `const: @toml_table_t` | Разобранная таблица TOML с парами ключ/значение, массивами и вложенными таблицами. † |

**Тип результата LMX:** `int`.

```c
TOML_EXTERN int toml_table_ntab ( const toml_table_t * tab )
```

**Нативный результат:** `int`.

**Форма вызова [`toml_table_ntab`](../document.lm2#L24092):**

```lm2
document.config\tomlc99\toml_table_ntab(input_tab)
```

**Реализация C:** [toml.c:1950](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-1950)

Источник: [toml.h:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-147) · [LMX adapter: document.lm2:24074](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24074) · [toml.h:148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-148) · [LMX adapter: document.lm2:24074](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-24074)

[По теме: Как INI, TOML и YAML задают configuration](../../../../html/read.html?doc=html/reading/configuration.ru.md&lang=ru)


<a id="method-capi_c38484a05faf165c"></a>
## `toml_timestamp_at`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arr` | `const: @toml_array_t` | Разобранный массив TOML с элементами и сведениями об их виде. † |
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

Передайте TOML через стандартный ввод или укажите файл. Лицензия примера — MIT.

**Форма вызова [`toml_timestamp_at`](../document.lm2#L23836):**

```lm2
document.config\tomlc99\toml_timestamp_at(input_arr input_idx)
```

**Реализация C:** [toml.c:2293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-2293)

Источник: [toml.h:101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-101) · [LMX adapter: document.lm2:23804](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23804) · [toml_cat.c:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_cat.c&lang=ru#line-267)

[По теме: Как INI, TOML и YAML задают configuration](../../../../html/read.html?doc=html/reading/configuration.ru.md&lang=ru)


<a id="method-capi_17a10be1d9259004"></a>
## `toml_timestamp_in`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arr` | `const: @toml_table_t` | Разобранный массив TOML с элементами и сведениями об их виде. † |
| `key` | `const: @char` | Ключ поля таблицы, определяющий искомое значение. † |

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

Передайте TOML через стандартный ввод или укажите файл. Лицензия примера — MIT.

**Форма вызова [`toml_timestamp_in`](../document.lm2#L23884):**

```lm2
document.config\tomlc99\toml_timestamp_in(input_arr input_key)
```

**Реализация C:** [toml.c:2354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-2354)

Источник: [toml.h:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-118) · [LMX adapter: document.lm2:23852](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23852) · [toml_cat.c:191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftomlc99%2Ftoml_cat.c&lang=ru#line-191)

[По теме: Как INI, TOML и YAML задают configuration](../../../../html/read.html?doc=html/reading/configuration.ru.md&lang=ru)


<a id="method-capi_47901208b90c119c"></a>
## `toml_ucs_to_utf8`

Преобразуйте код UCS char  в код utf8 и верните его в buf. Возвращает #byte, использованных в buf для кодирования char или -1 в случае ошибки.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `code` | `int64_t` | Кодовая точка Unicode для кодирования в байты UTF-8. † |
| `buf` | `@[]char` | Буфер для последовательности байтов UTF-8 одной кодовой точки. † |

**Тип результата LMX:** `int`.

```c
TOML_EXTERN int toml_ucs_to_utf8 ( int64_t code , char buf [ 6 ] )
```

**Нативный результат:** `int`.

**Форма вызова [`toml_ucs_to_utf8`](../document.lm2#L23746):**

```lm2
document.config\tomlc99\toml_ucs_to_utf8(input_code input_buf)
```

**Реализация C:** [toml.c:198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-198)

Источник: [toml.c:193](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-193) · [toml.h:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-157) · [LMX adapter: document.lm2:23737](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23737)

[По теме: Как INI, TOML и YAML задают configuration](../../../../html/read.html?doc=html/reading/configuration.ru.md&lang=ru)


<a id="method-capi_d2ce916e8e035c7e"></a>
## `toml_utf8_to_ucs`

Преобразуйте char в utf8 в UCS и сохраните его в *ret. Возвращает количество использованных byte или -1 в случае сбоя.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `orig` | `const: @char` | Входная последовательность UTF-8 для декодирования одной кодовой точки. † |
| `len` | `int` | Число доступных входных байтов. † |
| `ret` | `@int64_t` | Принимает декодированную кодовую точку Unicode. † |

**Тип результата LMX:** `int`.

```c
TOML_EXTERN int toml_utf8_to_ucs ( const char * orig , int len , int64_t * ret )
```

**Нативный результат:** `int`.

**Форма вызова [`toml_utf8_to_ucs`](../document.lm2#L23732):**

```lm2
document.config\tomlc99\toml_utf8_to_ucs(input_orig input_len input_ret)
```

**Реализация C:** [toml.c:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-97)

Источник: [toml.c:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.c&lang=ru#line-93) · [toml.h:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftomlc99%2Ftoml.h&lang=ru#line-156) · [LMX adapter: document.lm2:23722](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-23722)

[По теме: Как INI, TOML и YAML задают configuration](../../../../html/read.html?doc=html/reading/configuration.ru.md&lang=ru)
