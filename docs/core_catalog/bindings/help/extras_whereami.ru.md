# extras:whereami — справка по методам

Закреплённая версия исходников: `pinned upstream HEAD`. Лицензия: MIT.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

<a id="method-capi_5f8b741ff264264e"></a>
## `wai_getExecutablePath`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `out` | `char *` | Параметр исходного C-объявления. |
| `capacity` | `int` | Параметр исходного C-объявления. |
| `dirname_length` | `int *` | Параметр исходного C-объявления. |

```c
int wai_getExecutablePath ( char * out , int capacity , int * dirname_length )
```

**Native result:** `int`.

**Фрагмент исходного примера:**

```c
char* path = NULL;
int length, dirname_length;

printf("library loaded\n");

length = wai_getExecutablePath(NULL, 0, &dirname_length);
if (length > 0)
{
  path = (char*)malloc(length + 1);
  wai_getExecutablePath(path, length, &dirname_length);
  path[length] = '\0';

  printf("executable path: %s\n", path);
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN).

**Форма вызова:**

```lm2
os\path\whereami\wai_getExecutablePath(out := input_out; capacity := input_capacity; dirname_length := input_dirname_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [whereami.h:41](https://github.com/gpakosz/whereami/blob/dcb52a058dc14530ba9ae05e4339bd3ddfae0e0e/src/whereami.h#L41) · [library.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/whereami/example/library.c#L16)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_41dbd56714810e95"></a>
## `wai_getModulePath`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `out` | `char *` | Параметр исходного C-объявления. |
| `capacity` | `int` | Параметр исходного C-объявления. |
| `dirname_length` | `int *` | Параметр исходного C-объявления. |

```c
int wai_getModulePath ( char * out , int capacity , int * dirname_length )
```

**Native result:** `int`.

**Фрагмент исходного примера:**

```c
  printf("  dirname: %s\n", path);
  printf("  basename: %s\n", path + dirname_length + 1);
  free(path);
}

length = wai_getModulePath(NULL, 0, &dirname_length);
if (length > 0)
{
  path = (char*)malloc(length + 1);
  wai_getModulePath(path, length, &dirname_length);
  path[length] = '\0';

  printf("module path: %s\n", path);
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN).

**Форма вызова:**

```lm2
os\path\whereami\wai_getModulePath(out := input_out; capacity := input_capacity; dirname_length := input_dirname_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [whereami.h:63](https://github.com/gpakosz/whereami/blob/dcb52a058dc14530ba9ae05e4339bd3ddfae0e0e/src/whereami.h#L63) · [library.c:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/whereami/example/library.c#L30)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.
