# archives:kuba_zip — справка по методам

Закреплённая версия исходников: `v0.3.15+miniz.3.1.2`. Лицензия: MIT; во включённом miniz сохранены уведомления MIT и Unlicense.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

<a id="method-capi_8ac385023df4bdf0"></a>
## `zip_close`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zip` | `@struct_zip_t` | обработчик zip-архива. |

```c
extern ZIP_EXPORT void zip_close ( struct zip_t * zip )
```

Закрывает zip-архив, освобождает ресурсы — всегда финализируйте.

**Нативный результат:** `void`.

**Фрагмент исходного примера:**

```c
for (i = file_start; i < argc; i++) {
  const char *fname = argv[i];

  if (zip_entry_open(zip, fname) != 0) {
    fprintf(stderr, "Error: cannot create entry '%s'\n", fname);
    zip_close(zip);
    return 1;
  }
  if (zip_entry_fwrite(zip, fname) != 0) {
    fprintf(stderr, "Error: cannot write '%s'\n", fname);
    zip_entry_close(zip);
    zip_close(zip);
    return 1;
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT; во включённом miniz сохранены уведомления MIT и Unlicense. Пример не запускался (NOT_RUN). Условия запуска: Имена файлов или архива и режим командной строки задаются аргументами.

**Форма вызова [`zip_close`](../archive.lm2#L830):**

```lm2
archive\kuba_zip\zip_close(input_zip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [zip.c:1685](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-1685)

Источник: [zip.h:211](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L211) · [zip.h:216](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L216) · [zipcli.c:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/kuba_zip/cmd/zipcli.c#L118)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: kuba_zip: zip_close](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L216)


<a id="method-capi_cd79a07b71af3108"></a>
## `zip_create`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zipname` | `const_char_ptr` | zip-архивный файл. |
| `filenames` | `const_char_ptr_array_parameter` | входные файлы. |
| `len` | `size_t` | : количество входных файлов. |

**Тип результата LMX:** `int`.

```c
extern ZIP_EXPORT int zip_create ( const char * zipname , const char * filenames [ ] , size_t len )
```

Создает новый архив и помещает файлы в один zip-архив.

**Результат:** код возврата — 0 в случае успеха, отрицательное число (< 0) в случае ошибки.

**Форма вызова [`zip_create`](../archive.lm2#L295):**

```lm2
archive\kuba_zip\zip_create(input_zipname input_filenames input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [zip.c:3333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-3333)

Источник: [zip.h:690](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L690) · [zip.h:699](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L699)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: kuba_zip: zip_create](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L699)


<a id="method-capi_51d14c89a1023d41"></a>
## `zip_cstream_close`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zip` | `@struct_zip_t` | обработчик zip-архива. |

```c
extern ZIP_EXPORT void zip_cstream_close ( struct zip_t * zip )
```

Закрывает zip-архив, освобождает ресурсы — всегда финализируйте. Эта function является псевдонимом function zip_close.

**Нативный результат:** `void`.

**Форма вызова [`zip_cstream_close`](../archive.lm2#L836):**

```lm2
archive\kuba_zip\zip_cstream_close(input_zip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [zip.c:3327](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-3327)

Источник: [zip.h:680](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L680) · [zip.h:686](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L686)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: kuba_zip: zip_cstream_close](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L686)


<a id="method-capi_605708a1f79615e9"></a>
## `zip_cstream_open`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `@FILE` | C FILE stream. |
| `level` | `int` | уровень сжатия (0-9  — стандартные уровни в стиле zlib). |
| `mode` | `char` | режим доступа к файлам. Этот режим должен быть эквивалентен режиму, предоставляемому при открытии файла. - 'r': открывает файл для чтения/извлечения (файл должен существовать). - 'w': создает пустой файл для записи. - 'a': добавляется к существующему архиву. |

**Тип результата LMX:** `@struct_zip_t`.

```c
extern ZIP_EXPORT struct zip_t * zip_cstream_open ( FILE * stream , int level , char mode )
```

Открывает zip-архив из существующего stream FILE с уровнем сжатия, используя заданный режим. stream не закроется при вызове zip_close.

**Результат:** обработчик zip-архива или NULL при ошибке

**Форма вызова [`zip_cstream_open`](../archive.lm2#L490):**

```lm2
archive\kuba_zip\zip_cstream_open(input_stream input_level input_mode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [zip.c:3232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-3232)

Источник: [zip.h:645](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L645) · [zip.h:659](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L659)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: kuba_zip: zip_cstream_open](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L659)


<a id="method-capi_e02077be556131c7"></a>
## `zip_cstream_openwitherror`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `@FILE` | C FILE stream. |
| `level` | `int` | уровень сжатия (0-9  — стандартные уровни в стиле zlib). |
| `mode` | `char` | режим доступа к файлам. - 'r': открывает файл для чтения/извлечения (файл должен существовать). - 'w': создает пустой файл для записи. - 'a': добавляется к существующему архиву. |
| `errnum` | `@int` | 0 в случае успеха, отрицательное число (< 0) в случае ошибки. |

**Тип результата LMX:** `@struct_zip_t`.

```c
extern ZIP_EXPORT struct zip_t * zip_cstream_openwitherror ( FILE * stream , int level , char mode , int * errnum )
```

Открывает zip-архив из существующего stream FILE с уровнем сжатия, используя заданный режим. function дополнительно возвращает @param errnum — stream не будет закрыт при вызове zip_close.

**Результат:** обработчик zip-архива или NULL при ошибке

**Форма вызова [`zip_cstream_openwitherror`](../archive.lm2#L510):**

```lm2
archive\kuba_zip\zip_cstream_openwitherror(input_stream input_level input_mode input_errnum)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [zip.c:3237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-3237)

Источник: [zip.h:662](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L662) · [zip.h:678](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L678)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: kuba_zip: zip_cstream_openwitherror](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L678)


<a id="method-capi_58c22a1bf46c20dd"></a>
## `zip_entries_delete`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zip` | `@struct_zip_t` | обработчик zip-архива. |
| `entries` | `char_ptr_const_array_parameter` | array записей zip-архива, которые необходимо удалить. |
| `len` | `size_t` | количество записей, подлежащих удалению. |

**Тип результата LMX:** `native_ssize_t`.

```c
extern ZIP_EXPORT ssize_t zip_entries_delete ( struct zip_t * zip , char * const entries [ ] , size_t len )
```

Удаляет записи zip-архива.

**Результат:** количество удаленных записей или отрицательное число (< 0) в случае ошибки.

**Форма вызова [`zip_entries_delete`](../archive.lm2#L526):**

```lm2
archive\kuba_zip\zip_entries_delete(input_zip input_entries input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [zip.c:2958](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-2958)

Источник: [zip.h:518](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L518) · [zip.h:526](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L526)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: kuba_zip: zip_entries_delete](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L526)


<a id="method-capi_7310ee83d2f9a8a6"></a>
## `zip_entries_deletebyindex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zip` | `@struct_zip_t` | обработчик zip-архива. |
| `entries` | `size_t_array_parameter` | array index записей zip-архива, которые необходимо удалить. |
| `len` | `size_t` | количество записей, подлежащих удалению. |

**Тип результата LMX:** `native_ssize_t`.

```c
extern ZIP_EXPORT ssize_t zip_entries_deletebyindex ( struct zip_t * zip , size_t entries [ ] , size_t len )
```

Удаляет записи zip-архива.

**Результат:** количество удаленных записей или отрицательное число (< 0) в случае ошибки.

**Форма вызова [`zip_entries_deletebyindex`](../archive.lm2#L672):**

```lm2
archive\kuba_zip\zip_entries_deletebyindex(input_zip input_entries input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [zip.c:2996](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-2996)

Источник: [zip.h:529](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L529) · [zip.h:537](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L537)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: kuba_zip: zip_entries_deletebyindex](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L537)


<a id="method-capi_cafd60720e1ee524"></a>
## `zip_entries_total`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zip` | `@struct_zip_t` | обработчик zip-архива. |

**Тип результата LMX:** `native_ssize_t`.

```c
extern ZIP_EXPORT ssize_t zip_entries_total ( struct zip_t * zip )
```

Возвращает количество всех записей (файлов и каталогов) в zip-архиве.

**Результат:** код возврата — количество записей в случае успеха, отрицательное число (< 0) в случае ошибки.

**Фрагмент исходного примера:**

```c
#endif
}

/* Lists archive entries in a tabular format (size, compressed, CRC, name). */
static int list_archive(struct zip_t *zip, char *const *entries, int nentries) {
  ssize_t total = zip_entries_total(zip);
  ssize_t i;
  unsigned long long total_uncomp = 0, total_comp = 0;
  int count = 0;
  char sbuf[32];

  printf(" %-11s %-11s %-5s  %s\n", "Size", "Compressed", "CRC32", "Name");
  printf(" %-11s %-11s %-5s  %s\n", "-----------", "-----------", "--------",
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT; во включённом miniz сохранены уведомления MIT и Unlicense. Пример не запускался (NOT_RUN). Условия запуска: Имена файлов или архива и режим командной строки задаются аргументами.

**Форма вызова [`zip_entries_total`](../archive.lm2#L763):**

```lm2
archive\kuba_zip\zip_entries_total(input_zip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [zip.c:2947](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-2947)

Источник: [zip.h:505](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L505) · [zip.h:514](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L514) · [unzipcli.c:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/kuba_zip/cmd/unzipcli.c#L127)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: kuba_zip: zip_entries_total](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L514)


<a id="method-capi_a9d9a36d16d6e7df"></a>
## `zip_entry_close`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zip` | `@struct_zip_t` | обработчик zip-архива. |

**Тип результата LMX:** `int`.

```c
extern ZIP_EXPORT int zip_entry_close ( struct zip_t * zip )
```

Закрывает запись zip, очищает buffer и освобождает ресурсы.

**Результат:** код возврата — 0 в случае успеха, отрицательное число (< 0) в случае ошибки.

**Фрагмент исходного примера:**

```c
    zip_close(zip);
    return 1;
  }
  if (zip_entry_fwrite(zip, fname) != 0) {
    fprintf(stderr, "Error: cannot write '%s'\n", fname);
    zip_entry_close(zip);
    zip_close(zip);
    return 1;
  }
  zip_entry_close(zip);

  printf("  adding: %s\n", fname);
}
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT; во включённом miniz сохранены уведомления MIT и Unlicense. Пример не запускался (NOT_RUN). Условия запуска: Имена файлов или архива и режим командной строки задаются аргументами.

**Форма вызова [`zip_entry_close`](../archive.lm2#L731):**

```lm2
archive\kuba_zip\zip_entry_close(input_zip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [zip.c:2098](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-2098)

Источник: [zip.h:280](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L280) · [zip.h:287](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L287) · [zipcli.c:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/kuba_zip/cmd/zipcli.c#L123)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: kuba_zip: zip_entry_close](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L287)


<a id="method-capi_00c60ebb8e58b467"></a>
## `zip_entry_comp_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zip` | `@struct_zip_t` | обработчик zip-архива. |

**Тип результата LMX:** `ulonglong`.

```c
extern ZIP_EXPORT unsigned long long zip_entry_comp_size ( struct zip_t * zip )
```

Возвращает сжатый размер текущей записи zip.

**Результат:** сжатый размер в byte.

**Фрагмент исходного примера:**

```c
  zip_entry_close(zip);
  continue;
}

unsigned long long uncomp = zip_entry_size(zip);
unsigned long long comp = zip_entry_comp_size(zip);
unsigned int crc = zip_entry_crc32(zip);
int isdir = zip_entry_isdir(zip);

size_human(uncomp, sbuf, sizeof(sbuf));
printf(" %11s", sbuf);
size_human(comp, sbuf, sizeof(sbuf));
printf(" %11s", sbuf);
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT; во включённом miniz сохранены уведомления MIT и Unlicense. Пример не запускался (NOT_RUN). Условия запуска: Имена файлов или архива и режим командной строки задаются аргументами.

**Форма вызова [`zip_entry_comp_size`](../archive.lm2#L792):**

```lm2
archive\kuba_zip\zip_entry_comp_size(input_zip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [zip.c:2389](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-2389)

Источник: [zip.h:353](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L353) · [zip.h:360](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L360) · [unzipcli.c:148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/kuba_zip/cmd/unzipcli.c#L148)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: kuba_zip: zip_entry_comp_size](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L360)


<a id="method-capi_f38e3feb24123668"></a>
## `zip_entry_crc32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zip` | `@struct_zip_t` | обработчик zip-архива. |

**Тип результата LMX:** `uint`.

```c
extern ZIP_EXPORT unsigned int zip_entry_crc32 ( struct zip_t * zip )
```

Возвращает контрольную сумму CRC-32  текущей записи zip.

**Результат:** контрольная сумма CRC-32 .

**Фрагмент исходного примера:**

```c
  continue;
}

unsigned long long uncomp = zip_entry_size(zip);
unsigned long long comp = zip_entry_comp_size(zip);
unsigned int crc = zip_entry_crc32(zip);
int isdir = zip_entry_isdir(zip);

size_human(uncomp, sbuf, sizeof(sbuf));
printf(" %11s", sbuf);
size_human(comp, sbuf, sizeof(sbuf));
printf(" %11s", sbuf);
printf(" %08x", crc);
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT; во включённом miniz сохранены уведомления MIT и Unlicense. Пример не запускался (NOT_RUN). Условия запуска: Имена файлов или архива и режим командной строки задаются аргументами.

**Форма вызова [`zip_entry_crc32`](../archive.lm2#L781):**

```lm2
archive\kuba_zip\zip_entry_crc32(input_zip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [zip.c:2393](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-2393)

Источник: [zip.h:362](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L362) · [zip.h:369](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L369) · [unzipcli.c:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/kuba_zip/cmd/unzipcli.c#L149)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Циклический избыточный код](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D0%BA%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%B7%D0%B1%D1%8B%D1%82%D0%BE%D1%87%D0%BD%D1%8B%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: kuba_zip: zip_entry_crc32](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L369)


<a id="method-capi_2beb7545f08ce267"></a>
## `zip_entry_dir_offset`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zip` | `@struct_zip_t` | обработчик zip-архива. |

**Тип результата LMX:** `ulonglong`.

```c
extern ZIP_EXPORT unsigned long long zip_entry_dir_offset ( struct zip_t * zip )
```

Возвращает offset в byte текущей записи zip в центральном каталоге архива.

**Результат:** offset в byte.

**Форма вызова [`zip_entry_dir_offset`](../archive.lm2#L799):**

```lm2
archive\kuba_zip\zip_entry_dir_offset(input_zip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [zip.c:2397](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-2397)

Источник: [zip.h:371](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L371) · [zip.h:379](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L379)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: kuba_zip: zip_entry_dir_offset](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L379)


<a id="method-capi_2c6db1713f7cb10c"></a>
## `zip_entry_extract`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zip` | `@struct_zip_t` | обработчик zip-архива. |
| `on_extract` | `zip_entry_extract_on_extract_callback` | callback. |
| `arg` | `@` | непрозрачный pointer (необязательный argument, который можно передать callback on_extract) |

**Тип результата LMX:** `int`.

```c
extern ZIP_EXPORT int zip_entry_extract ( struct zip_t * zip , size_t ( * on_extract ) ( void * arg , uint64_t offset , const void * data , size_t size ) , void * arg )
```

Извлекает текущую запись zip с помощью callback (on_extract).

**Результат:** код возврата — 0 в случае успеха, отрицательное число (< 0) в случае ошибки.

**Форма вызова [`zip_entry_extract`](../archive.lm2#L708):**

```lm2
archive\kuba_zip\zip_entry_extract(input_zip input_on_extract input_arg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [zip.c:2906](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-2906)

Источник: [zip.h:487](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L487) · [zip.h:498](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L498)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: kuba_zip: zip_entry_extract](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L498)


<a id="method-capi_a5c7a6280c53f37b"></a>
## `zip_entry_fread`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zip` | `@struct_zip_t` | обработчик zip-архива. |
| `filename` | `const_char_ptr` | выходной файл. |

**Тип результата LMX:** `int`.

```c
extern ZIP_EXPORT int zip_entry_fread ( struct zip_t * zip , const char * filename )
```

Извлекает текущую запись zip в выходной файл.

**Результат:** код возврата — 0 в случае успеха, отрицательное число (< 0) в случае ошибки.

**Фрагмент исходного примера:**

```c
  }
  fwrite(buf, 1, (size_t)n, fp);
  fclose(fp);
  free(buf);
} else {
  if (zip_entry_fread(zip, fullpath) != 0) {
    fprintf(stderr, "  error: cannot extract '%s'\n", name);
    zip_entry_close(zip);
    continue;
  }
}

unsigned long long sz = zip_entry_size(zip);
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT; во включённом miniz сохранены уведомления MIT и Unlicense. Пример не запускался (NOT_RUN). Условия запуска: Имена файлов или архива и режим командной строки задаются аргументами.

**Форма вызова [`zip_entry_fread`](../archive.lm2#L561):**

```lm2
archive\kuba_zip\zip_entry_fread(input_zip input_filename)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [zip.c:2837](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-2837)

Источник: [zip.h:477](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L477) · [zip.h:485](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L485) · [unzipcli.c:252](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/kuba_zip/cmd/unzipcli.c#L252)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: kuba_zip: zip_entry_fread](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L485)


<a id="method-capi_53802a76bc6d0a84"></a>
## `zip_entry_fwrite`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zip` | `@struct_zip_t` | обработчик zip-архива. |
| `filename` | `const_char_ptr` | входной файл. |

**Тип результата LMX:** `int`.

```c
extern ZIP_EXPORT int zip_entry_fwrite ( struct zip_t * zip , const char * filename )
```

Сжимает файл для текущей записи zip.

**Результат:** код возврата — 0 в случае успеха, отрицательное число (< 0) в случае ошибки.

**Фрагмент исходного примера:**

```c
if (zip_entry_open(zip, fname) != 0) {
  fprintf(stderr, "Error: cannot create entry '%s'\n", fname);
  zip_close(zip);
  return 1;
}
if (zip_entry_fwrite(zip, fname) != 0) {
  fprintf(stderr, "Error: cannot write '%s'\n", fname);
  zip_entry_close(zip);
  zip_close(zip);
  return 1;
}
zip_entry_close(zip);

```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT; во включённом miniz сохранены уведомления MIT и Unlicense. Пример не запускался (NOT_RUN). Условия запуска: Имена файлов или архива и режим командной строки задаются аргументами.

**Форма вызова [`zip_entry_fwrite`](../archive.lm2#L569):**

```lm2
archive\kuba_zip\zip_entry_fwrite(input_zip input_filename)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [zip.c:2461](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-2461)

Источник: [zip.h:404](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L404) · [zip.h:412](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L412) · [zipcli.c:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/kuba_zip/cmd/zipcli.c#L121)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: kuba_zip: zip_entry_fwrite](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L412)


<a id="method-capi_2e8ec1f70a1f0c9b"></a>
## `zip_entry_header_offset`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zip` | `@struct_zip_t` | обработчик zip-архива. |

**Тип результата LMX:** `ulonglong`.

```c
extern ZIP_EXPORT unsigned long long zip_entry_header_offset ( struct zip_t * zip )
```

Возвращает offset локального файла заголовка текущей записи zip в byte.

**Результат:** offset локального файла заголовка записи в byte.

**Форма вызова [`zip_entry_header_offset`](../archive.lm2#L806):**

```lm2
archive\kuba_zip\zip_entry_header_offset(input_zip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [zip.c:2401](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-2401)

Источник: [zip.h:381](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L381) · [zip.h:388](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L388)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: kuba_zip: zip_entry_header_offset](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L388)


<a id="method-capi_a6c3caf17c7afbd3"></a>
## `zip_entry_index`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zip` | `@struct_zip_t` | обработчик zip-архива. |

**Тип результата LMX:** `native_ssize_t`.

```c
extern ZIP_EXPORT ssize_t zip_entry_index ( struct zip_t * zip )
```

Возвращает index текущей записи zip.

**Результат:** index успеха, отрицательное число (< 0) — ошибка.

**Форма вызова [`zip_entry_index`](../archive.lm2#L770):**

```lm2
archive\kuba_zip\zip_entry_index(input_zip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [zip.c:2334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-2334)

Источник: [zip.h:305](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L305) · [zip.h:312](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L312)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: kuba_zip: zip_entry_index](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L312)


<a id="method-capi_912de4f45cdab70e"></a>
## `zip_entry_isdir`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zip` | `@struct_zip_t` | обработчик zip-архива. |

**Тип результата LMX:** `int`.

```c
extern ZIP_EXPORT int zip_entry_isdir ( struct zip_t * zip )
```

Определяет, является ли текущая запись zip записью каталога.

**Результат:** код возврата - 1 (истина), 0 (ложь), отрицательное число (< 0) при ошибке.

**Фрагмент исходного примера:**

```c
}

unsigned long long uncomp = zip_entry_size(zip);
unsigned long long comp = zip_entry_comp_size(zip);
unsigned int crc = zip_entry_crc32(zip);
int isdir = zip_entry_isdir(zip);

size_human(uncomp, sbuf, sizeof(sbuf));
printf(" %11s", sbuf);
size_human(comp, sbuf, sizeof(sbuf));
printf(" %11s", sbuf);
printf(" %08x", crc);
printf("  %s%s\n", name, isdir ? "/" : "");
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT; во включённом miniz сохранены уведомления MIT и Unlicense. Пример не запускался (NOT_RUN). Условия запуска: Имена файлов или архива и режим командной строки задаются аргументами.

**Форма вызова [`zip_entry_isdir`](../archive.lm2#L738):**

```lm2
archive\kuba_zip\zip_entry_isdir(input_zip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [zip.c:2343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-2343)

Источник: [zip.h:314](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L314) · [zip.h:322](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L322) · [unzipcli.c:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/kuba_zip/cmd/unzipcli.c#L150)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: kuba_zip: zip_entry_isdir](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L322)


<a id="method-capi_24fc15f4a09683db"></a>
## `zip_entry_issymlink`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zip` | `@struct_zip_t` | обработчик zip-архива. |

**Тип результата LMX:** `int`.

```c
extern ZIP_EXPORT int zip_entry_issymlink ( struct zip_t * zip )
```

Определяет, является ли текущая запись zip символической ссылкой.

**Результат:** код возврата - 1 (истина), 0 (ложь), отрицательное число (< 0) при ошибке.

**Форма вызова [`zip_entry_issymlink`](../archive.lm2#L745):**

```lm2
archive\kuba_zip\zip_entry_issymlink(input_zip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [zip.c:2366](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-2366)

Источник: [zip.h:324](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L324) · [zip.h:332](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L332)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: kuba_zip: zip_entry_issymlink](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L332)


<a id="method-capi_3b5826a9745bb4f1"></a>
## `zip_entry_name`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zip` | `@struct_zip_t` | : обработчик zip-архива. |

**Тип результата LMX:** `const_char_ptr`.

```c
extern ZIP_EXPORT const char * zip_entry_name ( struct zip_t * zip )
```

Возвращает локальное имя текущей записи zip.

Основное различие между именем пользовательской записи и именем локальной записи — это необязательный относительный путь.
В соответствии со спецификацией format файла .ZIP — сохраненный путь не должен содержать букву диска или устройства или косую черту в начале.
Все косые черты должны быть прямыми '/', а не обратными косыми чертами '\' для совместимости с файловыми системами Amiga, UNIX и т. д.

**Результат:** pointer на имя текущей записи zip или NULL в случае ошибки.

**Фрагмент исходного примера:**

```c

for (i = 0; i < total; i++) {
  if (zip_entry_openbyindex(zip, (size_t)i) != 0)
    continue;

  const char *name = zip_entry_name(zip);
  if (!should_process(name, entries, nentries)) {
    zip_entry_close(zip);
    continue;
  }

  unsigned long long uncomp = zip_entry_size(zip);
  unsigned long long comp = zip_entry_comp_size(zip);
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT; во включённом miniz сохранены уведомления MIT и Unlicense. Пример не запускался (NOT_RUN). Условия запуска: Имена файлов или архива и режим командной строки задаются аргументами.

**Форма вызова [`zip_entry_name`](../archive.lm2#L720):**

```lm2
archive\kuba_zip\zip_entry_name(input_zip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [zip.c:2326](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-2326)

Источник: [zip.h:289](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L289) · [zip.h:303](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L303) · [unzipcli.c:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/kuba_zip/cmd/unzipcli.c#L141)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: kuba_zip: zip_entry_name](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L303)


<a id="method-capi_2f6646e260c16e97"></a>
## `zip_entry_noallocread`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zip` | `@struct_zip_t` | обработчик zip-архива. |
| `buf` | `@` | предварительно выделенный output buffer. |
| `bufsize` | `size_t` | размер output buffer (в byte). |

**Тип результата LMX:** `native_ssize_t`.

```c
extern ZIP_EXPORT ssize_t zip_entry_noallocread ( struct zip_t * zip , void * buf , size_t bufsize )
```

Извлекает текущую запись zip в buffer memory, не выделяя memory.

**Результат:** код возврата — количество byte, фактически прочитанных в случае успеха.
В противном случае отрицательное число (< 0) в случае ошибки (например, размер буфера недостаточно велик).

примечание: убедитесь, что предоставленный output buffer достаточно велик.
function zip_entry_size (возвращает несжатый размер текущей записи) может быть полезна для оценки необходимого размера buffer.
Для больших записей используйте function zip_entry_extract.

**Форма вызова [`zip_entry_noallocread`](../archive.lm2#L602):**

```lm2
archive\kuba_zip\zip_entry_noallocread(input_zip input_buf input_bufsize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [zip.c:2713](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-2713)

Источник: [zip.h:436](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L436) · [zip.h:453](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L453)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: kuba_zip: zip_entry_noallocread](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L453)


<a id="method-capi_365c13157eb57695"></a>
## `zip_entry_noallocreadwithoffset`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zip` | `@struct_zip_t` | обработчик zip-архива. |
| `offset` | `size_t` | offset записи (в byte). |
| `size` | `size_t` | запрошенное количество byte (в byte). |
| `buf` | `@` | предварительно выделенный output buffer. |

**Тип результата LMX:** `native_ssize_t`.

```c
extern ZIP_EXPORT ssize_t zip_entry_noallocreadwithoffset ( struct zip_t * zip , size_t offset , size_t size , void * buf )
```

Извлекает часть текущей записи zip в buffer memory, не выделяя memory для buffer.

**Результат:** код возврата — количество byte, фактически прочитанных в случае успеха.
В противном случае отрицательное число (< 0) в случае ошибки (например, offset слишком велико).

примечание: API-интерфейс iterator использует выделение для создания своего состояния
примечание: каждый вызов будет повторяться с начала записи

**Форма вызова [`zip_entry_noallocreadwithoffset`](../archive.lm2#L691):**

```lm2
archive\kuba_zip\zip_entry_noallocreadwithoffset(input_zip input_offset input_size input_buf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [zip.c:2758](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-2758)

Источник: [zip.h:456](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L456) · [zip.h:472](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L472)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: kuba_zip: zip_entry_noallocreadwithoffset](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L472)


<a id="method-capi_6b944e7fb95e80e3"></a>
## `zip_entry_open`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zip` | `@struct_zip_t` | обработчик zip-архива. |
| `entryname` | `const_char_ptr` | имя записи в локальном словаре. |

**Тип результата LMX:** `int`.

```c
extern ZIP_EXPORT int zip_entry_open ( struct zip_t * zip , const char * entryname )
```

Открывает запись по имени в zip-архиве.

Для zip-архива, открытого в режиме 'w' или 'a', function добавит новую запись. В режиме только для чтения function пытается найти запись в глобальном словаре.

**Результат:** код возврата — 0 в случае успеха, отрицательное число (< 0) в случае ошибки.

**Фрагмент исходного примера:**

```c
}

for (i = file_start; i < argc; i++) {
  const char *fname = argv[i];

  if (zip_entry_open(zip, fname) != 0) {
    fprintf(stderr, "Error: cannot create entry '%s'\n", fname);
    zip_close(zip);
    return 1;
  }
  if (zip_entry_fwrite(zip, fname) != 0) {
    fprintf(stderr, "Error: cannot write '%s'\n", fname);
    zip_entry_close(zip);
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT; во включённом miniz сохранены уведомления MIT и Unlicense. Пример не запускался (NOT_RUN). Условия запуска: Имена файлов или архива и режим командной строки задаются аргументами.

**Форма вызова [`zip_entry_open`](../archive.lm2#L540):**

```lm2
archive\kuba_zip\zip_entry_open(input_zip input_entryname)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [zip.c:2011](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-2011)

Источник: [zip.h:238](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L238) · [zip.h:250](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L250) · [zipcli.c:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/kuba_zip/cmd/zipcli.c#L116)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: kuba_zip: zip_entry_open](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L250)


<a id="method-capi_2395e31527190e2f"></a>
## `zip_entry_openbyindex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zip` | `@struct_zip_t` | обработчик zip-архива. |
| `index` | `size_t` | index в локальном словаре. |

**Тип результата LMX:** `int`.

```c
extern ZIP_EXPORT int zip_entry_openbyindex ( struct zip_t * zip , size_t index )
```

Открывает новую запись по index в zip-архиве.

Эта function действительна только в том случае, если zip-архив был открыт в режиме 'r' (только чтение).

**Результат:** код возврата — 0 в случае успеха, отрицательное число (< 0) в случае ошибки.

**Фрагмент исходного примера:**

```c
printf(" %-11s %-11s %-5s  %s\n", "Size", "Compressed", "CRC32", "Name");
printf(" %-11s %-11s %-5s  %s\n", "-----------", "-----------", "--------",
       "----");

for (i = 0; i < total; i++) {
  if (zip_entry_openbyindex(zip, (size_t)i) != 0)
    continue;

  const char *name = zip_entry_name(zip);
  if (!should_process(name, entries, nentries)) {
    zip_entry_close(zip);
    continue;
  }
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT; во включённом miniz сохранены уведомления MIT и Unlicense. Пример не запускался (NOT_RUN). Условия запуска: Имена файлов или архива и режим командной строки задаются аргументами.

**Форма вызова [`zip_entry_openbyindex`](../archive.lm2#L656):**

```lm2
archive\kuba_zip\zip_entry_openbyindex(input_zip input_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [zip.c:2019](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-2019)

Источник: [zip.h:267](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L267) · [zip.h:278](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L278) · [unzipcli.c:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/kuba_zip/cmd/unzipcli.c#L138)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: kuba_zip: zip_entry_openbyindex](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L278)


<a id="method-capi_b9101252565df1f9"></a>
## `zip_entry_opencasesensitive`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zip` | `@struct_zip_t` | обработчик zip-архива. |
| `entryname` | `const_char_ptr` | имя записи в локальном словаре (с учетом регистра). |

**Тип результата LMX:** `int`.

```c
extern ZIP_EXPORT int zip_entry_opencasesensitive ( struct zip_t * zip , const char * entryname )
```

Открывает запись по имени в zip-архиве.

Для zip-архива, открытого в режиме 'w' или 'a', function добавит новую запись. В режиме только для чтения function пытается найти запись в глобальном словаре (с учетом регистра).

**Результат:** код возврата — 0 в случае успеха, отрицательное число (< 0) в случае ошибки.

**Форма вызова [`zip_entry_opencasesensitive`](../archive.lm2#L548):**

```lm2
archive\kuba_zip\zip_entry_opencasesensitive(input_zip input_entryname)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [zip.c:2015](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-2015)

Источник: [zip.h:252](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L252) · [zip.h:264](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L264)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: kuba_zip: zip_entry_opencasesensitive](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L264)


<a id="method-capi_4f17861b68c605b4"></a>
## `zip_entry_read`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zip` | `@struct_zip_t` | обработчик zip-архива. |
| `buf` | `@@` | output buffer. |
| `bufsize` | `@size_t` | размер output buffer (в byte). |

**Тип результата LMX:** `native_ssize_t`.

```c
extern ZIP_EXPORT ssize_t zip_entry_read ( struct zip_t * zip , void * * buf , size_t * bufsize )
```

Извлекает текущую запись zip в output buffer.

function выделяет достаточно memory для output buffer.

**Результат:** код возврата — количество byte, фактически прочитанных в случае успеха.
В противном случае в случае ошибки — отрицательное число (< 0).

примечание: не забудьте освободить memory, выделенную для output buffer.
для больших записей обратите внимание на function zip_entry_extract.

**Фрагмент исходного примера:**

```c
}

if (password) {
  void *buf = NULL;
  size_t bufsize = 0;
  ssize_t n = zip_entry_read(zip, &buf, &bufsize);
  if (n < 0) {
    fprintf(stderr, "  error: %s: %s\n", name, zip_strerror((int)n));
    zip_entry_close(zip);
    continue;
  }
  FILE *fp = fopen(fullpath, "wb");
  if (!fp) {
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT; во включённом miniz сохранены уведомления MIT и Unlicense. Пример не запускался (NOT_RUN). Условия запуска: Имена файлов или архива и режим командной строки задаются аргументами.

**Форма вызова [`zip_entry_read`](../archive.lm2#L619):**

```lm2
archive\kuba_zip\zip_entry_read(input_zip input_buf input_bufsize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [zip.c:2679](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-2679)

Источник: [zip.h:418](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L418) · [zip.h:433](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L433) · [unzipcli.c:235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/kuba_zip/cmd/unzipcli.c#L235)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: kuba_zip: zip_entry_read](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L433)


<a id="method-capi_f65ca532064869ff"></a>
## `zip_entry_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zip` | `@struct_zip_t` | обработчик zip-архива. |

**Тип результата LMX:** `ulonglong`.

```c
extern ZIP_EXPORT unsigned long long zip_entry_size ( struct zip_t * zip )
```

Возвращает несжатый размер текущей записи zip. Псевдоним zip_entry_uncomp_size (для обратной совместимости).

**Результат:** несжатый размер в byte.

**Фрагмент исходного примера:**

```c
if (!should_process(name, entries, nentries)) {
  zip_entry_close(zip);
  continue;
}

unsigned long long uncomp = zip_entry_size(zip);
unsigned long long comp = zip_entry_comp_size(zip);
unsigned int crc = zip_entry_crc32(zip);
int isdir = zip_entry_isdir(zip);

size_human(uncomp, sbuf, sizeof(sbuf));
printf(" %11s", sbuf);
size_human(comp, sbuf, sizeof(sbuf));
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT; во включённом miniz сохранены уведомления MIT и Unlicense. Пример не запускался (NOT_RUN). Условия запуска: Имена файлов или архива и режим командной строки задаются аргументами.

**Форма вызова [`zip_entry_size`](../archive.lm2#L814):**

```lm2
archive\kuba_zip\zip_entry_size(input_zip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [zip.c:2381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-2381)

Источник: [zip.h:334](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L334) · [zip.h:342](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L342) · [unzipcli.c:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/kuba_zip/cmd/unzipcli.c#L147)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: kuba_zip: zip_entry_size](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L342)


<a id="method-capi_229c88073ab9303c"></a>
## `zip_entry_uncomp_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zip` | `@struct_zip_t` | обработчик zip-архива. |

**Тип результата LMX:** `ulonglong`.

```c
extern ZIP_EXPORT unsigned long long zip_entry_uncomp_size ( struct zip_t * zip )
```

Возвращает несжатый размер текущей записи zip.

**Результат:** несжатый размер в byte.

**Форма вызова [`zip_entry_uncomp_size`](../archive.lm2#L821):**

```lm2
archive\kuba_zip\zip_entry_uncomp_size(input_zip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [zip.c:2385](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-2385)

Источник: [zip.h:344](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L344) · [zip.h:351](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L351)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: kuba_zip: zip_entry_uncomp_size](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L351)


<a id="method-capi_7a31ad0555924465"></a>
## `zip_entry_write`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zip` | `@struct_zip_t` | обработчик zip-архива. |
| `buf` | `const_void_ptr` | input buffer. |
| `bufsize` | `size_t` | размер input buffer (в byte). |

**Тип результата LMX:** `int`.

```c
extern ZIP_EXPORT int zip_entry_write ( struct zip_t * zip , const void * buf , size_t bufsize )
```

Сжимает input buffer для текущей записи zip.

**Результат:** код возврата — 0 в случае успеха, отрицательное число (< 0) в случае ошибки.

**Форма вызова [`zip_entry_write`](../archive.lm2#L585):**

```lm2
archive\kuba_zip\zip_entry_write(input_zip input_buf input_bufsize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [zip.c:2407](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-2407)

Источник: [zip.h:392](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L392) · [zip.h:401](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L401)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: kuba_zip: zip_entry_write](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L401)


<a id="method-capi_d77a201e748c0329"></a>
## `zip_extract`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zipname` | `const_char_ptr` | zip-архивный файл. |
| `dir` | `const_char_ptr` | выходной каталог. |
| `on_extract_entry` | `zip_extract_on_extract_entry_callback` | при callback извлечения. |
| `arg` | `@` | непрозрачный pointer. |

**Тип результата LMX:** `int`.

```c
extern ZIP_EXPORT int zip_extract ( const char * zipname , const char * dir , int ( * on_extract_entry ) ( const char * filename , void * arg ) , void * arg )
```

Извлекает файл zip-архива в каталог.

Если on_extract_entry не NULL, callback будет вызван после успешного извлечения каждой записи zip.
Возврат отрицательного значения из callback приведет к прерыванию и возврату ошибки. Последний argument (void *arg) является необязательным, его можно использовать для передачи данных в callback on_extract_entry.

**Результат:** код возврата — 0 в случае успеха, отрицательное число (< 0) в случае ошибки.

**Форма вызова [`zip_extract`](../archive.lm2#L313):**

```lm2
archive\kuba_zip\zip_extract(input_zipname input_dir input_on_extract_entry input_arg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [zip.c:3382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-3382)

Источник: [zip.h:706](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L706) · [zip.h:722](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L722)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: kuba_zip: zip_extract](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L722)


<a id="method-capi_530dcb56943e3feb"></a>
## `zip_is64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zip` | `@struct_zip_t` | обработчик zip-архива. |

**Тип результата LMX:** `int`.

```c
extern ZIP_EXPORT int zip_is64 ( struct zip_t * zip )
```

Определяет, имеет ли архив конец заголовков центрального каталога в формате zip64.

**Результат:** код возврата - 1 (истина), 0 (ложь), отрицательное число (< 0) при ошибке.

**Форма вызова [`zip_is64`](../archive.lm2#L752):**

```lm2
archive\kuba_zip\zip_is64(input_zip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [zip.c:1708](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-1708)

Источник: [zip.h:218](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L218) · [zip.h:226](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L226)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: kuba_zip: zip_is64](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L226)


<a id="method-capi_9d75fc1847b88a41"></a>
## `zip_offset`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zip` | `@struct_zip_t` | обработчик zip-архива. |
| `offset` | `@uint64_t` | offset заголовка почтового индекса. |

**Тип результата LMX:** `int`.

```c
extern ZIP_EXPORT int zip_offset ( struct zip_t * zip , uint64_t * offset )
```

Возвращает offset в stream, где находится zip-заголовок.

**Результат:** код возврата — 0 в случае успеха, отрицательное число (< 0) в случае ошибки.

**Форма вызова [`zip_offset`](../archive.lm2#L642):**

```lm2
archive\kuba_zip\zip_offset(input_zip input_offset)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [zip.c:1717](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-1717)

Источник: [zip.h:228](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L228) · [zip.h:236](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L236)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: kuba_zip: zip_offset](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L236)


<a id="method-capi_04eb4cc70b84b6f0"></a>
## `zip_open`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zipname` | `const_char_ptr` | имя файла zip-архива. |
| `level` | `int` | уровень сжатия (0-9  — стандартные уровни в стиле zlib). |
| `mode` | `char` | режим доступа к файлам. - 'r': открывает файл для чтения/извлечения (файл должен существовать). - 'w': создает пустой файл для записи. - 'a': добавляется к существующему архиву. |

**Тип результата LMX:** `@struct_zip_t`.

```c
extern ZIP_EXPORT struct zip_t * zip_open ( const char * zipname , int level , char mode )
```

Открывает zip-архив с заданным уровнем сжатия в заданном режиме.

**Результат:** обработчик zip-архива или NULL при ошибке

**Фрагмент исходного примера:**

```c
char **entry_filters = (nentries > 0) ? &argv[entry_start] : NULL;

if (password) {
  zip = zip_open_with_password(archive, 0, 'r', password);
} else {
  zip = zip_open(archive, 0, 'r');
}
if (!zip) {
  fprintf(stderr, "Error: cannot open '%s'\n", archive);
  return 1;
}

printf("Archive:  %s\n", archive);
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT; во включённом miniz сохранены уведомления MIT и Unlicense. Пример не запускался (NOT_RUN). Условия запуска: Имена файлов или архива и режим командной строки задаются аргументами.

**Форма вызова [`zip_open`](../archive.lm2#L330):**

```lm2
archive\kuba_zip\zip_open(input_zipname input_level input_mode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [zip.c:1482](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-1482)

Источник: [zip.h:147](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L147) · [zip.h:159](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L159) · [unzipcli.c:336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/kuba_zip/cmd/unzipcli.c#L336)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: kuba_zip: zip_open](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L159)


<a id="method-capi_91cecfc8b91873e3"></a>
## `zip_open_with_password`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zipname` | `const_char_ptr` | имя файла zip-архива. |
| `level` | `int` | уровень сжатия (0-9  — стандартные уровни в стиле zlib). |
| `mode` | `char` | режим доступа к файлам ('r', 'w', 'a'). |
| `password` | `const_char_ptr` | пароль для шифрования (запись) или дешифрования (чтение). Передайте NULL, чтобы не использовать шифрование. |

**Тип результата LMX:** `@struct_zip_t`.

```c
extern ZIP_EXPORT struct zip_t * zip_open_with_password ( const char * zipname , int level , char mode , const char * password )
```

Открывает zip-архив с паролем для шифрования/дешифрования с использованием традиционного шифрования PKWARE.

**Результат:** обработчик zip-архива или NULL при ошибке

**Фрагмент исходного примера:**

```c
int entry_start = positional_start + 1;
int nentries = argc - entry_start;
char **entry_filters = (nentries > 0) ? &argv[entry_start] : NULL;

if (password) {
  zip = zip_open_with_password(archive, 0, 'r', password);
} else {
  zip = zip_open(archive, 0, 'r');
}
if (!zip) {
  fprintf(stderr, "Error: cannot open '%s'\n", archive);
  return 1;
}
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT; во включённом miniz сохранены уведомления MIT и Unlicense. Пример не запускался (NOT_RUN). Условия запуска: Имена файлов или архива и режим командной строки задаются аргументами.

**Форма вызова [`zip_open_with_password`](../archive.lm2#L349):**

```lm2
archive\kuba_zip\zip_open_with_password(input_zipname input_level input_mode input_password)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [zip.c:1587](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-1587)

Источник: [zip.h:179](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L179) · [zip.h:191](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L191) · [unzipcli.c:334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/kuba_zip/cmd/unzipcli.c#L334)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: kuba_zip: zip_open_with_password](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L191)


<a id="method-capi_4c9bd5bcf68436db"></a>
## `zip_open_with_password_and_error`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zipname` | `const_char_ptr` | имя файла zip-архива. |
| `level` | `int` | уровень сжатия (0-9  — стандартные уровни в стиле zlib). |
| `mode` | `char` | режим доступа к файлам ('r', 'w', 'a'). |
| `password` | `const_char_ptr` | пароль для шифрования (запись) или дешифрования (чтение). Передайте NULL, чтобы не использовать шифрование. |
| `errnum` | `@int` | 0 в случае успеха, отрицательное число (< 0) в случае ошибки. |

**Тип результата LMX:** `@struct_zip_t`.

```c
extern ZIP_EXPORT struct zip_t * zip_open_with_password_and_error ( const char * zipname , int level , char mode , const char * password , int * errnum )
```

Открывает zip-архив с паролем, дополнительно возвращая error code.

**Результат:** обработчик zip-архива или NULL при ошибке

**Фрагмент исходного примера:**

```c
  usage(argv[0]);
  return 1;
}

if (password) {
  zip = zip_open_with_password_and_error(outname, level, mode, password,
                                         &errnum);
} else {
  zip = zip_openwitherror(outname, level, mode, &errnum);
}
if (!zip) {
  fprintf(stderr, "Error: cannot open '%s': %s\n", outname,
          zip_strerror(errnum));
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT; во включённом miniz сохранены уведомления MIT и Unlicense. Пример не запускался (NOT_RUN). Условия запуска: Имена файлов или архива и режим командной строки задаются аргументами.

**Форма вызова [`zip_open_with_password_and_error`](../archive.lm2#L370):**

```lm2
archive\kuba_zip\zip_open_with_password_and_error(input_zipname input_level input_mode input_password input_errnum)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [zip.c:1594](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-1594)

Источник: [zip.h:195](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L195) · [zip.h:208](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L208) · [zipcli.c:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/kuba_zip/cmd/zipcli.c#L102)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: kuba_zip: zip_open_with_password_and_error](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L208)


<a id="method-capi_91d8527519970d95"></a>
## `zip_openwitherror`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zipname` | `const_char_ptr` | имя файла zip-архива. |
| `level` | `int` | уровень сжатия (0-9  — стандартные уровни в стиле zlib). |
| `mode` | `char` | режим доступа к файлам. - 'r': открывает файл для чтения/извлечения (файл должен существовать). - 'w': создает пустой файл для записи. - 'a': добавляется к существующему архиву. |
| `errnum` | `@int` | 0 в случае успеха, отрицательное число (< 0) в случае ошибки. |

**Тип результата LMX:** `@struct_zip_t`.

```c
extern ZIP_EXPORT struct zip_t * zip_openwitherror ( const char * zipname , int level , char mode , int * errnum )
```

Открывает zip-архив с заданным уровнем сжатия в заданном режиме. function дополнительно возвращает @param errnum —

**Результат:** обработчик zip-архива или NULL при ошибке

**Фрагмент исходного примера:**

```c

if (password) {
  zip = zip_open_with_password_and_error(outname, level, mode, password,
                                         &errnum);
} else {
  zip = zip_openwitherror(outname, level, mode, &errnum);
}
if (!zip) {
  fprintf(stderr, "Error: cannot open '%s': %s\n", outname,
          zip_strerror(errnum));
  return 1;
}

```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT; во включённом miniz сохранены уведомления MIT и Unlicense. Пример не запускался (NOT_RUN). Условия запуска: Имена файлов или архива и режим командной строки задаются аргументами.

**Форма вызова [`zip_openwitherror`](../archive.lm2#L389):**

```lm2
archive\kuba_zip\zip_openwitherror(input_zipname input_level input_mode input_errnum)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [zip.c:1487](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-1487)

Источник: [zip.h:162](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L162) · [zip.h:177](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L177) · [zipcli.c:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/kuba_zip/cmd/zipcli.c#L105)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: kuba_zip: zip_openwitherror](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L177)


<a id="method-capi_852d4628b1e51572"></a>
## `zip_stream_close`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zip` | `@struct_zip_t` | обработчик zip-архива. |

```c
extern ZIP_EXPORT void zip_stream_close ( struct zip_t * zip )
```

Закрытие zip-архива освобождает ресурсы.

**Нативный результат:** `void`.

**Форма вызова [`zip_stream_close`](../archive.lm2#L842):**

```lm2
archive\kuba_zip\zip_stream_close(input_zip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [zip.c:3207](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-3207)

Источник: [zip.h:636](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L636) · [zip.h:643](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L643)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: kuba_zip: zip_stream_close](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L643)


<a id="method-capi_3e8e7542a5e49038"></a>
## `zip_stream_copy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zip` | `@struct_zip_t` | обработчик zip-архива. |
| `buf` | `@@` | output buffer. Пользователь должен освободить buf. |
| `bufsize` | `@size_t` | размер output buffer (в byte). |

**Тип результата LMX:** `native_ssize_t`.

```c
extern ZIP_EXPORT ssize_t zip_stream_copy ( struct zip_t * zip , void * * buf , size_t * bufsize )
```

Скопируйте output buffer stream zip-архива.

**Результат:** размер копии

**Форма вызова [`zip_stream_copy`](../archive.lm2#L628):**

```lm2
archive\kuba_zip\zip_stream_copy(input_zip input_buf input_bufsize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [zip.c:3176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-3176)

Источник: [zip.h:624](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L624) · [zip.h:633](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L633)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: kuba_zip: zip_stream_copy](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L633)


<a id="method-capi_4fa962875eff8aa2"></a>
## `zip_stream_extract`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `const_char_ptr` | stream zip-архива. |
| `size` | `size_t` | размер stream. |
| `dir` | `const_char_ptr` | выходной каталог. |
| `on_extract` | `zip_stream_extract_on_extract_callback` | при callback извлечения. |
| `arg` | `@` | непрозрачный pointer. |

**Тип результата LMX:** `int`.

```c
extern ZIP_EXPORT int zip_stream_extract ( const char * stream , size_t size , const char * dir , int ( * on_extract ) ( const char * filename , void * arg ) , void * arg )
```

Извлекает stream zip-архива в каталог.

Если on_extract не NULL, callback будет вызван после успешного извлечения каждой записи zip.
Возврат отрицательного значения из callback приведет к прерыванию и возврату ошибки. Последний argument (void *arg) является необязательным, его можно использовать для передачи данных в callback on_extract.

**Результат:** код возврата — 0 в случае успеха, отрицательное число (< 0) в случае ошибки.

**Форма вызова [`zip_stream_extract`](../archive.lm2#L409):**

```lm2
archive\kuba_zip\zip_stream_extract(input_stream input_size input_dir input_on_extract input_arg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [zip.c:3039](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-3039)

Источник: [zip.h:545](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L545) · [zip.h:563](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L563)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: kuba_zip: zip_stream_extract](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L563)


<a id="method-capi_6cf5f7a2e65c7a2d"></a>
## `zip_stream_open`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `const_char_ptr` | stream zip-архива. |
| `size` | `size_t` | размер stream. |
| `level` | `int` | уровень сжатия (0-9  — стандартные уровни в стиле zlib). |
| `mode` | `char` | режим доступа к файлам. - 'r': открывает файл для чтения/извлечения (файл должен существовать). - 'w': создает пустой файл для записи. - 'd': удаляет записи из существующего архива. Вызывающая сторона сохраняет право собственности на buffer stream. Используйте zip_stream_copy() для получения измененного архива. |

**Тип результата LMX:** `@struct_zip_t`.

```c
extern ZIP_EXPORT struct zip_t * zip_stream_open ( const char * stream , size_t size , int level , char mode )
```

Открывает stream zip-архива в memory.

**Результат:** обработчик zip-архива или NULL при ошибке

**Форма вызова [`zip_stream_open`](../archive.lm2#L429):**

```lm2
archive\kuba_zip\zip_stream_open(input_stream input_size input_level input_mode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [zip.c:3059](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-3059)

Источник: [zip.h:569](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L569) · [zip.h:584](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L584)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: kuba_zip: zip_stream_open](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L584)


<a id="method-capi_f55c5dab39ed07d4"></a>
## `zip_stream_open_with_password`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `const_char_ptr` | stream zip-архива. |
| `size` | `size_t` | размер stream. |
| `level` | `int` | уровень сжатия (0-9  — стандартные уровни в стиле zlib). |
| `mode` | `char` | режим доступа к файлам ('r', 'w', 'd'). |
| `password` | `const_char_ptr` | пароль для шифрования/дешифрования. Передайте NULL, если нет. |

**Тип результата LMX:** `@struct_zip_t`.

```c
extern ZIP_EXPORT struct zip_t * zip_stream_open_with_password ( const char * stream , size_t size , int level , char mode , const char * password )
```

Открывает stream zip-архива в memory с паролем.

**Результат:** обработчик zip-архива или NULL при ошибке

**Форма вызова [`zip_stream_open_with_password`](../archive.lm2#L449):**

```lm2
archive\kuba_zip\zip_stream_open_with_password(input_stream input_size input_level input_mode input_password)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [zip.c:3065](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-3065)

Источник: [zip.h:587](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L587) · [zip.h:599](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L599)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: kuba_zip: zip_stream_open_with_password](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L599)


<a id="method-capi_954666ac4401e4b1"></a>
## `zip_stream_openwitherror`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `const_char_ptr` | stream zip-архива. |
| `size` | `size_t` | размер stream.* |
| `level` | `int` | уровень сжатия (0-9  — стандартные уровни в стиле zlib). |
| `mode` | `char` | режим доступа к файлам. - 'r': открывает файл для чтения/извлечения (файл должен существовать). - 'w': создает пустой файл для записи. - 'd': удаляет записи из существующего архива. Вызывающая сторона сохраняет право собственности на buffer stream. Используйте zip_stream_copy() для получения измененного архива. |
| `errnum` | `@int` | 0 в случае успеха, отрицательное число (< 0) в случае ошибки. |

**Тип результата LMX:** `@struct_zip_t`.

```c
extern ZIP_EXPORT struct zip_t * zip_stream_openwitherror ( const char * stream , size_t size , int level , char mode , int * errnum )
```

Открывает stream zip-архива в memory. function дополнительно возвращает @param errnum —

**Результат:** обработчик zip-архива или NULL при ошибке

**Форма вызова [`zip_stream_openwitherror`](../archive.lm2#L471):**

```lm2
archive\kuba_zip\zip_stream_openwitherror(input_stream input_size input_level input_mode input_errnum)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [zip.c:3077](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-3077)

Источник: [zip.h:602](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L602) · [zip.h:619](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L619)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: kuba_zip: zip_stream_openwitherror](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L619)


<a id="method-capi_28d1d364fc475166"></a>
## `zip_strerror`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `errnum` | `int` | номер ошибки |

**Тип результата LMX:** `const_char_ptr`.

```c
extern ZIP_EXPORT const char * zip_strerror ( int errnum )
```

Ищет string сообщения об ошибке, соответствующую номеру ошибки.

**Результат:** string сообщения об ошибке, соответствующая errnum или NULL, если ошибка не найдена.

**Фрагмент исходного примера:**

```c
} else {
  zip = zip_openwitherror(outname, level, mode, &errnum);
}
if (!zip) {
  fprintf(stderr, "Error: cannot open '%s': %s\n", outname,
          zip_strerror(errnum));
  return 1;
}

for (i = file_start; i < argc; i++) {
  const char *fname = argv[i];

  if (zip_entry_open(zip, fname) != 0) {
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT; во включённом miniz сохранены уведомления MIT и Unlicense. Пример не запускался (NOT_RUN). Условия запуска: Имена файлов или архива и режим командной строки задаются аргументами.

**Форма вызова [`zip_strerror`](../archive.lm2#L279):**

```lm2
archive\kuba_zip\zip_strerror(input_errnum)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [zip.c:355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-355)

Источник: [zip.h:131](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L131) · [zip.h:137](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L137) · [zipcli.c:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/kuba_zip/cmd/zipcli.c#L109)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: kuba_zip: zip_strerror](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L137)
