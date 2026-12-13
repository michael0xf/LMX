# archives:kuba_zip — справка по методам

Закреплённая версия исходников: `v0.3.15+miniz.3.1.2`. Лицензия: MIT; во включённом miniz сохранены уведомления MIT и Unlicense.

<a id="example"></a>
## Пример на LMX · `zip_entry_size`

Откроем в ZIP запись с тремя байтами `abc`. До чтения проверим, хватит ли четырёх байтов для её содержимого.

```lm2
EntryFitsBuffer:
    @archive\kuba_zip\struct_zip_t: archiveFile
    return: int
    run:
        ulonglong: size := archive\kuba_zip\zip_entry_size(archiveFile)
        return: size <= 4
```

Размер после распаковки равен 3. Именно он определяет нужную ёмкость, даже если в архиве запись занимает больше места.

[`zip_entry_size`](#method-capi_f65ca532064869ff)

## Практические примеры

- [Сохранить именованный файл в ZIP](#scenario-more_data_kuba_zip_entry)

## Примеры вызовов

[`zip_entries_delete`](#worked-capi_58c22a1bf46c20dd) · [`zip_entry_close`](#worked-capi_a9d9a36d16d6e7df) · [`zip_entry_comp_size`](#worked-capi_00c60ebb8e58b467)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

<a id="method-capi_8ac385023df4bdf0"></a>
## `zip_close`

Закрывает zip-архив, освобождает ресурсы — всегда финализируйте.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zip` | `@struct_zip_t` | обработчик zip-архива. |

```c
extern ZIP_EXPORT void zip_close ( struct zip_t * zip )
```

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

Имена файлов, архив и режим работы задаются в аргументах команды. Лицензия примера — MIT; bundled miniz retains MIT and Unlicense notices.

**Форма вызова [`zip_close`](../archive.lm2#L840):**

```lm2
archive\kuba_zip\zip_close(input_zip)
```

**Реализация C:** [zip.c:1685](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-1685)

Источник: [zip.h:211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-211) · [Адаптер LMX: archive.lm2:835](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-835) · [zip.h:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-216) · [Адаптер LMX: archive.lm2:835](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-835) · [zipcli.c:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fkuba_zip%2Fcmd%2Fzipcli.c&lang=ru#line-118)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Исходник C: zip.h:216 (kuba_zip: zip_close)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-216) · [Адаптер LMX: archive.lm2:835](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-835)


<a id="method-capi_cd79a07b71af3108"></a>
## `zip_create`

Создает новый архив и помещает файлы в один zip-архив.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zipname` | `const: @char` | zip-архивный файл. |
| `filenames` | `const: @[]@char` | входные файлы. |
| `len` | `size_t` | : количество входных файлов. |

**Тип результата LMX:** `int`.

```c
extern ZIP_EXPORT int zip_create ( const char * zipname , const char * filenames [ ] , size_t len )
```

**Результат:** код возврата — 0 в случае успеха, отрицательное число (< 0) в случае ошибки.

**Форма вызова [`zip_create`](../archive.lm2#L305):**

```lm2
archive\kuba_zip\zip_create(input_zipname input_filenames input_len)
```

**Реализация C:** [zip.c:3333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-3333)

Источник: [zip.h:690](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-690) · [Адаптер LMX: archive.lm2:294](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-294) · [zip.h:699](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-699) · [Адаптер LMX: archive.lm2:294](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-294)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Исходник C: zip.h:699 (kuba_zip: zip_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-699) · [Адаптер LMX: archive.lm2:294](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-294)


<a id="method-capi_51d14c89a1023d41"></a>
## `zip_cstream_close`

Закрывает zip-архив, освобождает ресурсы — всегда финализируйте. Эта function является псевдонимом function zip_close.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zip` | `@struct_zip_t` | обработчик zip-архива. |

```c
extern ZIP_EXPORT void zip_cstream_close ( struct zip_t * zip )
```

**Нативный результат:** `void`.

**Форма вызова [`zip_cstream_close`](../archive.lm2#L846):**

```lm2
archive\kuba_zip\zip_cstream_close(input_zip)
```

**Реализация C:** [zip.c:3327](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-3327)

Источник: [zip.h:680](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-680) · [Адаптер LMX: archive.lm2:835](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-835) · [zip.h:686](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-686) · [Адаптер LMX: archive.lm2:835](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-835)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Исходник C: zip.h:686 (kuba_zip: zip_cstream_close)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-686) · [Адаптер LMX: archive.lm2:835](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-835)


<a id="method-capi_605708a1f79615e9"></a>
## `zip_cstream_open`

Открывает zip-архив из существующего stream FILE с уровнем сжатия, используя заданный режим. stream не закроется при вызове zip_close.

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

**Результат:** обработчик zip-архива или NULL при ошибке

**Форма вызова [`zip_cstream_open`](../archive.lm2#L500):**

```lm2
archive\kuba_zip\zip_cstream_open(input_stream input_level input_mode)
```

**Реализация C:** [zip.c:3232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-3232)

Источник: [zip.h:645](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-645) · [Адаптер LMX: archive.lm2:486](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-486) · [zip.h:659](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-659) · [Адаптер LMX: archive.lm2:486](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-486)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Исходник C: zip.h:659 (kuba_zip: zip_cstream_open)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-659) · [Адаптер LMX: archive.lm2:486](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-486)


<a id="method-capi_e02077be556131c7"></a>
## `zip_cstream_openwitherror`

Открывает zip-архив из существующего stream FILE с уровнем сжатия, используя заданный режим. function дополнительно возвращает @param errnum — stream не будет закрыт при вызове zip_close.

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

**Результат:** обработчик zip-архива или NULL при ошибке

**Форма вызова [`zip_cstream_openwitherror`](../archive.lm2#L520):**

```lm2
archive\kuba_zip\zip_cstream_openwitherror(input_stream input_level input_mode input_errnum)
```

**Реализация C:** [zip.c:3237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-3237)

Источник: [zip.h:662](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-662) · [Адаптер LMX: archive.lm2:505](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-505) · [zip.h:678](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-678) · [Адаптер LMX: archive.lm2:505](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-505)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Исходник C: zip.h:678 (kuba_zip: zip_cstream_openwitherror)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-678) · [Адаптер LMX: archive.lm2:505](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-505)


<a id="method-capi_58c22a1bf46c20dd"></a>
## `zip_entries_delete`

Удаляет записи zip-архива.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zip` | `@struct_zip_t` | обработчик zip-архива. |
| `entries` | `const: @[]@char` | array записей zip-архива, которые необходимо удалить. |
| `len` | `size_t` | количество записей, подлежащих удалению. |

**Тип результата LMX:** `native_ssize_t`.

```c
extern ZIP_EXPORT ssize_t zip_entries_delete ( struct zip_t * zip , char * const entries [ ] , size_t len )
```

**Результат:** количество удаленных записей или отрицательное число (< 0) в случае ошибки.

**Форма вызова [`zip_entries_delete`](../archive.lm2#L536):**

```lm2
archive\kuba_zip\zip_entries_delete(input_zip input_entries input_len)
```

<a id="worked-capi_58c22a1bf46c20dd"></a>
**Пример на LMX · `zip_entries_delete`**

Соберём входные данные для `zip_entries_delete` в одном описании метода.

```lm2
ReadZipEntriesDelete:
    @archive\kuba_zip\struct_zip_t: zip
    const: @[]@char: entries
    size_t: len
    return: native_ssize_t
    run:
        return: archive\kuba_zip\zip_entries_delete(zip entries len)
```

При вызове `run` получим значение типа `native_ssize_t`. Его можно передать следующему методу с таким же типом входа.

**Реализация C:** [zip.c:2958](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-2958)

Источник: [zip.h:518](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-518) · [Адаптер LMX: archive.lm2:525](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-525) · [zip.h:526](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-526) · [Адаптер LMX: archive.lm2:525](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-525)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Исходник C: zip.h:526 (kuba_zip: zip_entries_delete)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-526) · [Адаптер LMX: archive.lm2:525](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-525)


<a id="method-capi_7310ee83d2f9a8a6"></a>
## `zip_entries_deletebyindex`

Удаляет записи zip-архива.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zip` | `@struct_zip_t` | обработчик zip-архива. |
| `entries` | `@[]size_t` | array index записей zip-архива, которые необходимо удалить. |
| `len` | `size_t` | количество записей, подлежащих удалению. |

**Тип результата LMX:** `native_ssize_t`.

```c
extern ZIP_EXPORT ssize_t zip_entries_deletebyindex ( struct zip_t * zip , size_t entries [ ] , size_t len )
```

**Результат:** количество удаленных записей или отрицательное число (< 0) в случае ошибки.

**Форма вызова [`zip_entries_deletebyindex`](../archive.lm2#L682):**

```lm2
archive\kuba_zip\zip_entries_deletebyindex(input_zip input_entries input_len)
```

**Реализация C:** [zip.c:2996](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-2996)

Источник: [zip.h:529](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-529) · [Адаптер LMX: archive.lm2:671](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-671) · [zip.h:537](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-537) · [Адаптер LMX: archive.lm2:671](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-671)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Исходник C: zip.h:537 (kuba_zip: zip_entries_deletebyindex)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-537) · [Адаптер LMX: archive.lm2:671](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-671)


<a id="method-capi_cafd60720e1ee524"></a>
## `zip_entries_total`

Возвращает количество всех записей (файлов и каталогов) в zip-архиве.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zip` | `@struct_zip_t` | обработчик zip-архива. |

**Тип результата LMX:** `native_ssize_t`.

```c
extern ZIP_EXPORT ssize_t zip_entries_total ( struct zip_t * zip )
```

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

Имена файлов, архив и режим работы задаются в аргументах команды. Лицензия примера — MIT; bundled miniz retains MIT and Unlicense notices.

**Форма вызова [`zip_entries_total`](../archive.lm2#L773):**

```lm2
archive\kuba_zip\zip_entries_total(input_zip)
```

**Реализация C:** [zip.c:2947](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-2947)

Источник: [zip.h:505](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-505) · [Адаптер LMX: archive.lm2:766](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-766) · [zip.h:514](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-514) · [Адаптер LMX: archive.lm2:766](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-766) · [unzipcli.c:127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fkuba_zip%2Fcmd%2Funzipcli.c&lang=ru#line-127)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Исходник C: zip.h:514 (kuba_zip: zip_entries_total)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-514) · [Адаптер LMX: archive.lm2:766](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-766)


<a id="method-capi_a9d9a36d16d6e7df"></a>
## `zip_entry_close`

Закрывает запись zip, очищает buffer и освобождает ресурсы.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zip` | `@struct_zip_t` | обработчик zip-архива. |

**Тип результата LMX:** `int`.

```c
extern ZIP_EXPORT int zip_entry_close ( struct zip_t * zip )
```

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

Имена файлов, архив и режим работы задаются в аргументах команды. Лицензия примера — MIT; bundled miniz retains MIT and Unlicense notices.

**Форма вызова [`zip_entry_close`](../archive.lm2#L741):**

```lm2
archive\kuba_zip\zip_entry_close(input_zip)
```

<a id="worked-capi_a9d9a36d16d6e7df"></a>
**Пример на LMX · `zip_entry_close`**

Проверим, успешно ли завершился вызов `zip_entry_close`.

```lm2
int: status := archive\kuba_zip\zip_entry_close(zip)
int: succeeded := status = 0
```

При успехе получим 1. При ошибке исходный код остаётся в `status`, по нему можно уточнить причину.

**Реализация C:** [zip.c:2098](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-2098)

Источник: [zip.h:280](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-280) · [Адаптер LMX: archive.lm2:734](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-734) · [zip.h:287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-287) · [Адаптер LMX: archive.lm2:734](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-734) · [zipcli.c:123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fkuba_zip%2Fcmd%2Fzipcli.c&lang=ru#line-123)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Исходник C: zip.h:287 (kuba_zip: zip_entry_close)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-287) · [Адаптер LMX: archive.lm2:734](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-734)


<a id="method-capi_00c60ebb8e58b467"></a>
## `zip_entry_comp_size`

Возвращает сжатый размер текущей записи zip.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zip` | `@struct_zip_t` | обработчик zip-архива. |

**Тип результата LMX:** `ulonglong`.

```c
extern ZIP_EXPORT unsigned long long zip_entry_comp_size ( struct zip_t * zip )
```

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

Имена файлов, архив и режим работы задаются в аргументах команды. Лицензия примера — MIT; bundled miniz retains MIT and Unlicense notices.

**Форма вызова [`zip_entry_comp_size`](../archive.lm2#L802):**

```lm2
archive\kuba_zip\zip_entry_comp_size(input_zip)
```

<a id="worked-capi_00c60ebb8e58b467"></a>
**Пример на LMX · `zip_entry_comp_size`**

Сравним результат `zip_entry_comp_size` с порогом 16, включая саму границу.

```lm2
ulonglong: measured := archive\kuba_zip\zip_entry_comp_size(zip)
int: atLeast16 := measured >= 16
```

При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

**Реализация C:** [zip.c:2389](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-2389)

Источник: [zip.h:353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-353) · [Адаптер LMX: archive.lm2:795](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-795) · [zip.h:360](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-360) · [Адаптер LMX: archive.lm2:795](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-795) · [unzipcli.c:148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fkuba_zip%2Fcmd%2Funzipcli.c&lang=ru#line-148)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Исходник C: zip.h:360 (kuba_zip: zip_entry_comp_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-360) · [Адаптер LMX: archive.lm2:795](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-795)


<a id="method-capi_f38e3feb24123668"></a>
## `zip_entry_crc32`

Возвращает контрольную сумму CRC-32  текущей записи zip.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zip` | `@struct_zip_t` | обработчик zip-архива. |

**Тип результата LMX:** `uint`.

```c
extern ZIP_EXPORT unsigned int zip_entry_crc32 ( struct zip_t * zip )
```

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

Имена файлов, архив и режим работы задаются в аргументах команды. Лицензия примера — MIT; bundled miniz retains MIT and Unlicense notices.

**Форма вызова [`zip_entry_crc32`](../archive.lm2#L791):**

```lm2
archive\kuba_zip\zip_entry_crc32(input_zip)
```

**Реализация C:** [zip.c:2393](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-2393)

Источник: [zip.h:362](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-362) · [Адаптер LMX: archive.lm2:784](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-784) · [zip.h:369](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-369) · [Адаптер LMX: archive.lm2:784](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-784) · [unzipcli.c:149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fkuba_zip%2Fcmd%2Funzipcli.c&lang=ru#line-149)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Циклический избыточный код](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D0%BA%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%B7%D0%B1%D1%8B%D1%82%D0%BE%D1%87%D0%BD%D1%8B%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Исходник C: zip.h:369 (kuba_zip: zip_entry_crc32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-369) · [Адаптер LMX: archive.lm2:784](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-784)


<a id="method-capi_2beb7545f08ce267"></a>
## `zip_entry_dir_offset`

Возвращает offset в byte текущей записи zip в центральном каталоге архива.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zip` | `@struct_zip_t` | обработчик zip-архива. |

**Тип результата LMX:** `ulonglong`.

```c
extern ZIP_EXPORT unsigned long long zip_entry_dir_offset ( struct zip_t * zip )
```

**Результат:** offset в byte.

**Форма вызова [`zip_entry_dir_offset`](../archive.lm2#L809):**

```lm2
archive\kuba_zip\zip_entry_dir_offset(input_zip)
```

**Реализация C:** [zip.c:2397](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-2397)

Источник: [zip.h:371](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-371) · [Адаптер LMX: archive.lm2:795](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-795) · [zip.h:379](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-379) · [Адаптер LMX: archive.lm2:795](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-795)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Исходник C: zip.h:379 (kuba_zip: zip_entry_dir_offset)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-379) · [Адаптер LMX: archive.lm2:795](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-795)


<a id="method-capi_2c6db1713f7cb10c"></a>
## `zip_entry_extract`

Извлекает текущую запись zip с помощью callback (on_extract).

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

**Результат:** код возврата — 0 в случае успеха, отрицательное число (< 0) в случае ошибки.

**Форма вызова [`zip_entry_extract`](../archive.lm2#L718):**

```lm2
archive\kuba_zip\zip_entry_extract(input_zip input_on_extract input_arg)
```

**Реализация C:** [zip.c:2906](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-2906)

Источник: [zip.h:487](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-487) · [Адаптер LMX: archive.lm2:706](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-706) · [zip.h:498](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-498) · [Адаптер LMX: archive.lm2:706](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-706)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Исходник C: zip.h:498 (kuba_zip: zip_entry_extract)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-498) · [Адаптер LMX: archive.lm2:706](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-706)


<a id="method-capi_a5c7a6280c53f37b"></a>
## `zip_entry_fread`

Извлекает текущую запись zip в выходной файл.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zip` | `@struct_zip_t` | обработчик zip-архива. |
| `filename` | `const: @char` | выходной файл. |

**Тип результата LMX:** `int`.

```c
extern ZIP_EXPORT int zip_entry_fread ( struct zip_t * zip , const char * filename )
```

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

Имена файлов, архив и режим работы задаются в аргументах команды. Лицензия примера — MIT; bundled miniz retains MIT and Unlicense notices.

**Форма вызова [`zip_entry_fread`](../archive.lm2#L571):**

```lm2
archive\kuba_zip\zip_entry_fread(input_zip input_filename)
```

**Реализация C:** [zip.c:2837](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-2837)

Источник: [zip.h:477](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-477) · [Адаптер LMX: archive.lm2:562](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-562) · [zip.h:485](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-485) · [Адаптер LMX: archive.lm2:562](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-562) · [unzipcli.c:252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fkuba_zip%2Fcmd%2Funzipcli.c&lang=ru#line-252)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Исходник C: zip.h:485 (kuba_zip: zip_entry_fread)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-485) · [Адаптер LMX: archive.lm2:562](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-562)


<a id="method-capi_53802a76bc6d0a84"></a>
## `zip_entry_fwrite`

Сжимает файл для текущей записи zip.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zip` | `@struct_zip_t` | обработчик zip-архива. |
| `filename` | `const: @char` | входной файл. |

**Тип результата LMX:** `int`.

```c
extern ZIP_EXPORT int zip_entry_fwrite ( struct zip_t * zip , const char * filename )
```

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

Имена файлов, архив и режим работы задаются в аргументах команды. Лицензия примера — MIT; bundled miniz retains MIT and Unlicense notices.

**Форма вызова [`zip_entry_fwrite`](../archive.lm2#L579):**

```lm2
archive\kuba_zip\zip_entry_fwrite(input_zip input_filename)
```

**Реализация C:** [zip.c:2461](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-2461)

Источник: [zip.h:404](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-404) · [Адаптер LMX: archive.lm2:562](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-562) · [zip.h:412](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-412) · [Адаптер LMX: archive.lm2:562](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-562) · [zipcli.c:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fkuba_zip%2Fcmd%2Fzipcli.c&lang=ru#line-121)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Исходник C: zip.h:412 (kuba_zip: zip_entry_fwrite)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-412) · [Адаптер LMX: archive.lm2:562](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-562)


<a id="method-capi_2e8ec1f70a1f0c9b"></a>
## `zip_entry_header_offset`

Возвращает offset локального файла заголовка текущей записи zip в byte.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zip` | `@struct_zip_t` | обработчик zip-архива. |

**Тип результата LMX:** `ulonglong`.

```c
extern ZIP_EXPORT unsigned long long zip_entry_header_offset ( struct zip_t * zip )
```

**Результат:** offset локального файла заголовка записи в byte.

**Форма вызова [`zip_entry_header_offset`](../archive.lm2#L816):**

```lm2
archive\kuba_zip\zip_entry_header_offset(input_zip)
```

**Реализация C:** [zip.c:2401](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-2401)

Источник: [zip.h:381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-381) · [Адаптер LMX: archive.lm2:795](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-795) · [zip.h:388](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-388) · [Адаптер LMX: archive.lm2:795](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-795)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Исходник C: zip.h:388 (kuba_zip: zip_entry_header_offset)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-388) · [Адаптер LMX: archive.lm2:795](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-795)


<a id="method-capi_a6c3caf17c7afbd3"></a>
## `zip_entry_index`

Возвращает index текущей записи zip.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zip` | `@struct_zip_t` | обработчик zip-архива. |

**Тип результата LMX:** `native_ssize_t`.

```c
extern ZIP_EXPORT ssize_t zip_entry_index ( struct zip_t * zip )
```

**Результат:** index успеха, отрицательное число (< 0) — ошибка.

**Форма вызова [`zip_entry_index`](../archive.lm2#L780):**

```lm2
archive\kuba_zip\zip_entry_index(input_zip)
```

**Реализация C:** [zip.c:2334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-2334)

Источник: [zip.h:305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-305) · [Адаптер LMX: archive.lm2:766](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-766) · [zip.h:312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-312) · [Адаптер LMX: archive.lm2:766](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-766)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Исходник C: zip.h:312 (kuba_zip: zip_entry_index)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-312) · [Адаптер LMX: archive.lm2:766](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-766)


<a id="method-capi_912de4f45cdab70e"></a>
## `zip_entry_isdir`

Определяет, является ли текущая запись zip записью каталога.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zip` | `@struct_zip_t` | обработчик zip-архива. |

**Тип результата LMX:** `int`.

```c
extern ZIP_EXPORT int zip_entry_isdir ( struct zip_t * zip )
```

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

Имена файлов, архив и режим работы задаются в аргументах команды. Лицензия примера — MIT; bundled miniz retains MIT and Unlicense notices.

**Форма вызова [`zip_entry_isdir`](../archive.lm2#L748):**

```lm2
archive\kuba_zip\zip_entry_isdir(input_zip)
```

**Реализация C:** [zip.c:2343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-2343)

Источник: [zip.h:314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-314) · [Адаптер LMX: archive.lm2:734](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-734) · [zip.h:322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-322) · [Адаптер LMX: archive.lm2:734](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-734) · [unzipcli.c:150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fkuba_zip%2Fcmd%2Funzipcli.c&lang=ru#line-150)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Исходник C: zip.h:322 (kuba_zip: zip_entry_isdir)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-322) · [Адаптер LMX: archive.lm2:734](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-734)


<a id="method-capi_24fc15f4a09683db"></a>
## `zip_entry_issymlink`

Определяет, является ли текущая запись zip символической ссылкой.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zip` | `@struct_zip_t` | обработчик zip-архива. |

**Тип результата LMX:** `int`.

```c
extern ZIP_EXPORT int zip_entry_issymlink ( struct zip_t * zip )
```

**Результат:** код возврата - 1 (истина), 0 (ложь), отрицательное число (< 0) при ошибке.

**Форма вызова [`zip_entry_issymlink`](../archive.lm2#L755):**

```lm2
archive\kuba_zip\zip_entry_issymlink(input_zip)
```

**Реализация C:** [zip.c:2366](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-2366)

Источник: [zip.h:324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-324) · [Адаптер LMX: archive.lm2:734](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-734) · [zip.h:332](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-332) · [Адаптер LMX: archive.lm2:734](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-734)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Исходник C: zip.h:332 (kuba_zip: zip_entry_issymlink)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-332) · [Адаптер LMX: archive.lm2:734](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-734)


<a id="method-capi_3b5826a9745bb4f1"></a>
## `zip_entry_name`

Возвращает локальное имя текущей записи zip.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zip` | `@struct_zip_t` | : обработчик zip-архива. |

**Тип результата LMX:** `const: @char`.

```c
extern ZIP_EXPORT const char * zip_entry_name ( struct zip_t * zip )
```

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

Имена файлов, архив и режим работы задаются в аргументах команды. Лицензия примера — MIT; bundled miniz retains MIT and Unlicense notices.

**Форма вызова [`zip_entry_name`](../archive.lm2#L730):**

```lm2
archive\kuba_zip\zip_entry_name(input_zip)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Основное различие между именем пользовательской записи и именем локальной записи — это необязательный относительный путь.
В соответствии со спецификацией format файла .ZIP — сохраненный путь не должен содержать букву диска или устройства или косую черту в начале.
Все косые черты должны быть прямыми '/', а не обратными косыми чертами '\' для совместимости с файловыми системами Amiga, UNIX и т. д.

</details>

**Реализация C:** [zip.c:2326](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-2326)

Источник: [zip.h:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-289) · [Адаптер LMX: archive.lm2:723](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-723) · [zip.h:303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-303) · [Адаптер LMX: archive.lm2:723](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-723) · [unzipcli.c:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fkuba_zip%2Fcmd%2Funzipcli.c&lang=ru#line-141)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Исходник C: zip.h:303 (kuba_zip: zip_entry_name)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-303) · [Адаптер LMX: archive.lm2:723](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-723)


<a id="method-capi_2f6646e260c16e97"></a>
## `zip_entry_noallocread`

Извлекает текущую запись zip в buffer memory, не выделяя memory.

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

**Результат:** код возврата — количество byte, фактически прочитанных в случае успеха.
В противном случае отрицательное число (< 0) в случае ошибки (например, размер буфера недостаточно велик).

**Форма вызова [`zip_entry_noallocread`](../archive.lm2#L612):**

```lm2
archive\kuba_zip\zip_entry_noallocread(input_zip input_buf input_bufsize)
```

<details>
<summary>Подробности из документации библиотеки</summary>

примечание: убедитесь, что предоставленный output buffer достаточно велик.
function zip_entry_size (возвращает несжатый размер текущей записи) может быть полезна для оценки необходимого размера buffer.
Для больших записей используйте function zip_entry_extract.

</details>

**Реализация C:** [zip.c:2713](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-2713)

Источник: [zip.h:436](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-436) · [Адаптер LMX: archive.lm2:600](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-600) · [zip.h:453](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-453) · [Адаптер LMX: archive.lm2:600](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-600)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Исходник C: zip.h:453 (kuba_zip: zip_entry_noallocread)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-453) · [Адаптер LMX: archive.lm2:600](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-600)


<a id="method-capi_365c13157eb57695"></a>
## `zip_entry_noallocreadwithoffset`

Извлекает часть текущей записи zip в buffer memory, не выделяя memory для buffer.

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

**Результат:** код возврата — количество byte, фактически прочитанных в случае успеха.
В противном случае отрицательное число (< 0) в случае ошибки (например, offset слишком велико).

**Форма вызова [`zip_entry_noallocreadwithoffset`](../archive.lm2#L701):**

```lm2
archive\kuba_zip\zip_entry_noallocreadwithoffset(input_zip input_offset input_size input_buf)
```

<details>
<summary>Подробности из документации библиотеки</summary>

примечание: API-интерфейс iterator использует выделение для создания своего состояния
примечание: каждый вызов будет повторяться с начала записи

</details>

**Реализация C:** [zip.c:2758](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-2758)

Источник: [zip.h:456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-456) · [Адаптер LMX: archive.lm2:687](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-687) · [zip.h:472](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-472) · [Адаптер LMX: archive.lm2:687](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-687)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Исходник C: zip.h:472 (kuba_zip: zip_entry_noallocreadwithoffset)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-472) · [Адаптер LMX: archive.lm2:687](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-687)


<a id="method-capi_6b944e7fb95e80e3"></a>
## `zip_entry_open`

Открывает запись по имени в zip-архиве.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zip` | `@struct_zip_t` | обработчик zip-архива. |
| `entryname` | `const: @char` | имя записи в локальном словаре. |

**Тип результата LMX:** `int`.

```c
extern ZIP_EXPORT int zip_entry_open ( struct zip_t * zip , const char * entryname )
```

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

Имена файлов, архив и режим работы задаются в аргументах команды. Лицензия примера — MIT; bundled miniz retains MIT and Unlicense notices.

**Форма вызова [`zip_entry_open`](../archive.lm2#L550):**

```lm2
archive\kuba_zip\zip_entry_open(input_zip input_entryname)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Для zip-архива, открытого в режиме 'w' или 'a', function добавит новую запись. В режиме только для чтения function пытается найти запись в глобальном словаре.

</details>

**Реализация C:** [zip.c:2011](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-2011)

Источник: [zip.h:238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-238) · [Адаптер LMX: archive.lm2:541](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-541) · [zip.h:250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-250) · [Адаптер LMX: archive.lm2:541](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-541) · [zipcli.c:116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fkuba_zip%2Fcmd%2Fzipcli.c&lang=ru#line-116)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Исходник C: zip.h:250 (kuba_zip: zip_entry_open)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-250) · [Адаптер LMX: archive.lm2:541](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-541)


<a id="method-capi_2395e31527190e2f"></a>
## `zip_entry_openbyindex`

Открывает новую запись по index в zip-архиве.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zip` | `@struct_zip_t` | обработчик zip-архива. |
| `index` | `size_t` | index в локальном словаре. |

**Тип результата LMX:** `int`.

```c
extern ZIP_EXPORT int zip_entry_openbyindex ( struct zip_t * zip , size_t index )
```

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

Имена файлов, архив и режим работы задаются в аргументах команды. Лицензия примера — MIT; bundled miniz retains MIT and Unlicense notices.

**Форма вызова [`zip_entry_openbyindex`](../archive.lm2#L666):**

```lm2
archive\kuba_zip\zip_entry_openbyindex(input_zip input_index)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Эта function действительна только в том случае, если zip-архив был открыт в режиме 'r' (только чтение).

</details>

**Реализация C:** [zip.c:2019](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-2019)

Источник: [zip.h:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-267) · [Адаптер LMX: archive.lm2:657](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-657) · [zip.h:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-278) · [Адаптер LMX: archive.lm2:657](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-657) · [unzipcli.c:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fkuba_zip%2Fcmd%2Funzipcli.c&lang=ru#line-138)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Исходник C: zip.h:278 (kuba_zip: zip_entry_openbyindex)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-278) · [Адаптер LMX: archive.lm2:657](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-657)


<a id="method-capi_b9101252565df1f9"></a>
## `zip_entry_opencasesensitive`

Открывает запись по имени в zip-архиве.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zip` | `@struct_zip_t` | обработчик zip-архива. |
| `entryname` | `const: @char` | имя записи в локальном словаре (с учетом регистра). |

**Тип результата LMX:** `int`.

```c
extern ZIP_EXPORT int zip_entry_opencasesensitive ( struct zip_t * zip , const char * entryname )
```

**Результат:** код возврата — 0 в случае успеха, отрицательное число (< 0) в случае ошибки.

**Форма вызова [`zip_entry_opencasesensitive`](../archive.lm2#L558):**

```lm2
archive\kuba_zip\zip_entry_opencasesensitive(input_zip input_entryname)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Для zip-архива, открытого в режиме 'w' или 'a', function добавит новую запись. В режиме только для чтения function пытается найти запись в глобальном словаре (с учетом регистра).

</details>

**Реализация C:** [zip.c:2015](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-2015)

Источник: [zip.h:252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-252) · [Адаптер LMX: archive.lm2:541](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-541) · [zip.h:264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-264) · [Адаптер LMX: archive.lm2:541](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-541)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Исходник C: zip.h:264 (kuba_zip: zip_entry_opencasesensitive)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-264) · [Адаптер LMX: archive.lm2:541](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-541)


<a id="method-capi_4f17861b68c605b4"></a>
## `zip_entry_read`

Извлекает текущую запись zip в output buffer.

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

**Результат:** код возврата — количество byte, фактически прочитанных в случае успеха.
В противном случае в случае ошибки — отрицательное число (< 0).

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

Имена файлов, архив и режим работы задаются в аргументах команды. Лицензия примера — MIT; bundled miniz retains MIT and Unlicense notices.

**Форма вызова [`zip_entry_read`](../archive.lm2#L629):**

```lm2
archive\kuba_zip\zip_entry_read(input_zip input_buf input_bufsize)
```

<details>
<summary>Подробности из документации библиотеки</summary>

function выделяет достаточно memory для output buffer.

примечание: не забудьте освободить memory, выделенную для output buffer.
для больших записей обратите внимание на function zip_entry_extract.

</details>

**Реализация C:** [zip.c:2679](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-2679)

Источник: [zip.h:418](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-418) · [Адаптер LMX: archive.lm2:617](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-617) · [zip.h:433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-433) · [Адаптер LMX: archive.lm2:617](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-617) · [unzipcli.c:235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fkuba_zip%2Fcmd%2Funzipcli.c&lang=ru#line-235)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Исходник C: zip.h:433 (kuba_zip: zip_entry_read)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-433) · [Адаптер LMX: archive.lm2:617](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-617)


<a id="method-capi_f65ca532064869ff"></a>
## `zip_entry_size`

Возвращает несжатый размер текущей записи zip. Псевдоним zip_entry_uncomp_size (для обратной совместимости).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zip` | `@struct_zip_t` | обработчик zip-архива. |

**Тип результата LMX:** `ulonglong`.

```c
extern ZIP_EXPORT unsigned long long zip_entry_size ( struct zip_t * zip )
```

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

Имена файлов, архив и режим работы задаются в аргументах команды. Лицензия примера — MIT; bundled miniz retains MIT and Unlicense notices.

**Форма вызова [`zip_entry_size`](../archive.lm2#L824):**

```lm2
archive\kuba_zip\zip_entry_size(input_zip)
```

**Реализация C:** [zip.c:2381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-2381)

Источник: [zip.h:334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-334) · [Адаптер LMX: archive.lm2:795](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-795) · [zip.h:342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-342) · [Адаптер LMX: archive.lm2:795](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-795) · [unzipcli.c:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fkuba_zip%2Fcmd%2Funzipcli.c&lang=ru#line-147)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Исходник C: zip.h:342 (kuba_zip: zip_entry_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-342) · [Адаптер LMX: archive.lm2:795](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-795)


<a id="method-capi_229c88073ab9303c"></a>
## `zip_entry_uncomp_size`

Возвращает несжатый размер текущей записи zip.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zip` | `@struct_zip_t` | обработчик zip-архива. |

**Тип результата LMX:** `ulonglong`.

```c
extern ZIP_EXPORT unsigned long long zip_entry_uncomp_size ( struct zip_t * zip )
```

**Результат:** несжатый размер в byte.

**Форма вызова [`zip_entry_uncomp_size`](../archive.lm2#L831):**

```lm2
archive\kuba_zip\zip_entry_uncomp_size(input_zip)
```

**Реализация C:** [zip.c:2385](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-2385)

Источник: [zip.h:344](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-344) · [Адаптер LMX: archive.lm2:795](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-795) · [zip.h:351](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-351) · [Адаптер LMX: archive.lm2:795](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-795)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Исходник C: zip.h:351 (kuba_zip: zip_entry_uncomp_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-351) · [Адаптер LMX: archive.lm2:795](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-795)


<a id="method-capi_7a31ad0555924465"></a>
## `zip_entry_write`

Сжимает input buffer для текущей записи zip.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zip` | `@struct_zip_t` | обработчик zip-архива. |
| `buf` | `const: @` | input buffer. |
| `bufsize` | `size_t` | размер input buffer (в byte). |

**Тип результата LMX:** `int`.

```c
extern ZIP_EXPORT int zip_entry_write ( struct zip_t * zip , const void * buf , size_t bufsize )
```

**Результат:** код возврата — 0 в случае успеха, отрицательное число (< 0) в случае ошибки.

**Форма вызова [`zip_entry_write`](../archive.lm2#L595):**

```lm2
archive\kuba_zip\zip_entry_write(input_zip input_buf input_bufsize)
```

**Реализация C:** [zip.c:2407](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-2407)

Источник: [zip.h:392](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-392) · [Адаптер LMX: archive.lm2:584](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-584) · [zip.h:401](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-401) · [Адаптер LMX: archive.lm2:584](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-584)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Исходник C: zip.h:401 (kuba_zip: zip_entry_write)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-401) · [Адаптер LMX: archive.lm2:584](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-584)

<a id="scenario-more_data_kuba_zip_entry"></a>
**Сохранить именованный файл в ZIP**

Создадим ZIP с одной записью notes.txt, затем откроем архив для чтения. Имя записи позволяет найти содержимое без распаковки остальных файлов.

```lm3
include: "../bindings/archive.lm2"
include: "../bindings/standard.lm2"

KubaZipEntry:
    return: int
    run:
        @archive\kuba_zip\struct_zip_t: zipArchive := archive\zip_open("notes.zip", 6, 'w')
        [6]char: text
        Standard\memset(@text[0], 0, 6)
        Standard\assert(zipArchive != 0)
        Standard\assert(archive\zip_entry_open(zipArchive, "notes.txt") = 0)
        Standard\assert(archive\zip_entry_write(zipArchive, "hello", 5) = 0)
        Standard\assert(archive\zip_entry_close(zipArchive) = 0)
        archive\zip_close(zipArchive)
        zipArchive := archive\zip_open("notes.zip", 0, 'r')
        Standard\assert(zipArchive != 0 && archive\zip_entry_open(zipArchive, "notes.txt") = 0)
        Standard\assert(archive\zip_entry_size(zipArchive) = 5)
        Standard\assert(archive\zip_entry_noallocread(zipArchive, @text[0], 5) = 5 && Standard\strcmp(@text[0], "hello") = 0)
        Standard\assert(archive\zip_entry_close(zipArchive) = 0)
        archive\zip_close(zipArchive)
        Standard\assert(Standard\remove("notes.zip") = 0)
        Standard\puts("ZIP notes.txt: hello")
        return: 0
```

Размер записи равен пяти байтам, прочитанный текст — hello. Закроем запись перед архивом и удалим временный ZIP после проверки.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_kuba_zip_entry.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_kuba_zip_entry.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_d77a201e748c0329"></a>
## `zip_extract`

Извлекает файл zip-архива в каталог.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zipname` | `const: @char` | zip-архивный файл. |
| `dir` | `const: @char` | выходной каталог. |
| `on_extract_entry` | `zip_extract_on_extract_entry_callback` | при callback извлечения. |
| `arg` | `@` | непрозрачный pointer. |

**Тип результата LMX:** `int`.

```c
extern ZIP_EXPORT int zip_extract ( const char * zipname , const char * dir , int ( * on_extract_entry ) ( const char * filename , void * arg ) , void * arg )
```

**Результат:** код возврата — 0 в случае успеха, отрицательное число (< 0) в случае ошибки.

**Форма вызова [`zip_extract`](../archive.lm2#L323):**

```lm2
archive\kuba_zip\zip_extract(input_zipname input_dir input_on_extract_entry input_arg)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Если on_extract_entry не NULL, callback будет вызван после успешного извлечения каждой записи zip.
Возврат отрицательного значения из callback приведет к прерыванию и возврату ошибки. Последний argument (void *arg) является необязательным, его можно использовать для передачи данных в callback on_extract_entry.

</details>

**Реализация C:** [zip.c:3382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-3382)

Источник: [zip.h:706](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-706) · [Адаптер LMX: archive.lm2:310](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-310) · [zip.h:722](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-722) · [Адаптер LMX: archive.lm2:310](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-310)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Исходник C: zip.h:722 (kuba_zip: zip_extract)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-722) · [Адаптер LMX: archive.lm2:310](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-310)


<a id="method-capi_530dcb56943e3feb"></a>
## `zip_is64`

Определяет, имеет ли архив конец заголовков центрального каталога в формате zip64.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zip` | `@struct_zip_t` | обработчик zip-архива. |

**Тип результата LMX:** `int`.

```c
extern ZIP_EXPORT int zip_is64 ( struct zip_t * zip )
```

**Результат:** код возврата - 1 (истина), 0 (ложь), отрицательное число (< 0) при ошибке.

**Форма вызова [`zip_is64`](../archive.lm2#L762):**

```lm2
archive\kuba_zip\zip_is64(input_zip)
```

**Реализация C:** [zip.c:1708](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-1708)

Источник: [zip.h:218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-218) · [Адаптер LMX: archive.lm2:734](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-734) · [zip.h:226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-226) · [Адаптер LMX: archive.lm2:734](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-734)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Исходник C: zip.h:226 (kuba_zip: zip_is64)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-226) · [Адаптер LMX: archive.lm2:734](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-734)


<a id="method-capi_9d75fc1847b88a41"></a>
## `zip_offset`

Возвращает offset в stream, где находится zip-заголовок.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zip` | `@struct_zip_t` | обработчик zip-архива. |
| `offset` | `@uint64_t` | offset заголовка почтового индекса. |

**Тип результата LMX:** `int`.

```c
extern ZIP_EXPORT int zip_offset ( struct zip_t * zip , uint64_t * offset )
```

**Результат:** код возврата — 0 в случае успеха, отрицательное число (< 0) в случае ошибки.

**Форма вызова [`zip_offset`](../archive.lm2#L652):**

```lm2
archive\kuba_zip\zip_offset(input_zip input_offset)
```

**Реализация C:** [zip.c:1717](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-1717)

Источник: [zip.h:228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-228) · [Адаптер LMX: archive.lm2:643](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-643) · [zip.h:236](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-236) · [Адаптер LMX: archive.lm2:643](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-643)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Исходник C: zip.h:236 (kuba_zip: zip_offset)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-236) · [Адаптер LMX: archive.lm2:643](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-643)


<a id="method-capi_04eb4cc70b84b6f0"></a>
## `zip_open`

Открывает zip-архив с заданным уровнем сжатия в заданном режиме.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zipname` | `const: @char` | имя файла zip-архива. |
| `level` | `int` | уровень сжатия (0-9  — стандартные уровни в стиле zlib). |
| `mode` | `char` | режим доступа к файлам. - 'r': открывает файл для чтения/извлечения (файл должен существовать). - 'w': создает пустой файл для записи. - 'a': добавляется к существующему архиву. |

**Тип результата LMX:** `@struct_zip_t`.

```c
extern ZIP_EXPORT struct zip_t * zip_open ( const char * zipname , int level , char mode )
```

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

Имена файлов, архив и режим работы задаются в аргументах команды. Лицензия примера — MIT; bundled miniz retains MIT and Unlicense notices.

**Форма вызова [`zip_open`](../archive.lm2#L340):**

```lm2
archive\kuba_zip\zip_open(input_zipname input_level input_mode)
```

**Реализация C:** [zip.c:1482](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-1482)

Источник: [zip.h:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-147) · [Адаптер LMX: archive.lm2:328](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-328) · [zip.h:159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-159) · [Адаптер LMX: archive.lm2:328](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-328) · [unzipcli.c:336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fkuba_zip%2Fcmd%2Funzipcli.c&lang=ru#line-336)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Исходник C: zip.h:159 (kuba_zip: zip_open)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-159) · [Адаптер LMX: archive.lm2:328](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-328)


<a id="method-capi_91cecfc8b91873e3"></a>
## `zip_open_with_password`

Открывает zip-архив с паролем для шифрования/дешифрования с использованием традиционного шифрования PKWARE.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zipname` | `const: @char` | имя файла zip-архива. |
| `level` | `int` | уровень сжатия (0-9  — стандартные уровни в стиле zlib). |
| `mode` | `char` | режим доступа к файлам ('r', 'w', 'a'). |
| `password` | `const: @char` | пароль для шифрования (запись) или дешифрования (чтение). Передайте NULL, чтобы не использовать шифрование. |

**Тип результата LMX:** `@struct_zip_t`.

```c
extern ZIP_EXPORT struct zip_t * zip_open_with_password ( const char * zipname , int level , char mode , const char * password )
```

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

Имена файлов, архив и режим работы задаются в аргументах команды. Лицензия примера — MIT; bundled miniz retains MIT and Unlicense notices.

**Форма вызова [`zip_open_with_password`](../archive.lm2#L359):**

```lm2
archive\kuba_zip\zip_open_with_password(input_zipname input_level input_mode input_password)
```

**Реализация C:** [zip.c:1587](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-1587)

Источник: [zip.h:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-179) · [Адаптер LMX: archive.lm2:345](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-345) · [zip.h:191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-191) · [Адаптер LMX: archive.lm2:345](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-345) · [unzipcli.c:334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fkuba_zip%2Fcmd%2Funzipcli.c&lang=ru#line-334)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Исходник C: zip.h:191 (kuba_zip: zip_open_with_password)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-191) · [Адаптер LMX: archive.lm2:345](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-345)


<a id="method-capi_4c9bd5bcf68436db"></a>
## `zip_open_with_password_and_error`

Открывает zip-архив с паролем, дополнительно возвращая error code.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zipname` | `const: @char` | имя файла zip-архива. |
| `level` | `int` | уровень сжатия (0-9  — стандартные уровни в стиле zlib). |
| `mode` | `char` | режим доступа к файлам ('r', 'w', 'a'). |
| `password` | `const: @char` | пароль для шифрования (запись) или дешифрования (чтение). Передайте NULL, чтобы не использовать шифрование. |
| `errnum` | `@int` | 0 в случае успеха, отрицательное число (< 0) в случае ошибки. |

**Тип результата LMX:** `@struct_zip_t`.

```c
extern ZIP_EXPORT struct zip_t * zip_open_with_password_and_error ( const char * zipname , int level , char mode , const char * password , int * errnum )
```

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

Имена файлов, архив и режим работы задаются в аргументах команды. Лицензия примера — MIT; bundled miniz retains MIT and Unlicense notices.

**Форма вызова [`zip_open_with_password_and_error`](../archive.lm2#L380):**

```lm2
archive\kuba_zip\zip_open_with_password_and_error(input_zipname input_level input_mode input_password input_errnum)
```

**Реализация C:** [zip.c:1594](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-1594)

Источник: [zip.h:195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-195) · [Адаптер LMX: archive.lm2:364](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-364) · [zip.h:208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-208) · [Адаптер LMX: archive.lm2:364](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-364) · [zipcli.c:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fkuba_zip%2Fcmd%2Fzipcli.c&lang=ru#line-102)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Исходник C: zip.h:208 (kuba_zip: zip_open_with_password_and_error)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-208) · [Адаптер LMX: archive.lm2:364](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-364)


<a id="method-capi_91d8527519970d95"></a>
## `zip_openwitherror`

Открывает zip-архив с заданным уровнем сжатия в заданном режиме. function дополнительно возвращает @param errnum —

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zipname` | `const: @char` | имя файла zip-архива. |
| `level` | `int` | уровень сжатия (0-9  — стандартные уровни в стиле zlib). |
| `mode` | `char` | режим доступа к файлам. - 'r': открывает файл для чтения/извлечения (файл должен существовать). - 'w': создает пустой файл для записи. - 'a': добавляется к существующему архиву. |
| `errnum` | `@int` | 0 в случае успеха, отрицательное число (< 0) в случае ошибки. |

**Тип результата LMX:** `@struct_zip_t`.

```c
extern ZIP_EXPORT struct zip_t * zip_openwitherror ( const char * zipname , int level , char mode , int * errnum )
```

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

Имена файлов, архив и режим работы задаются в аргументах команды. Лицензия примера — MIT; bundled miniz retains MIT and Unlicense notices.

**Форма вызова [`zip_openwitherror`](../archive.lm2#L399):**

```lm2
archive\kuba_zip\zip_openwitherror(input_zipname input_level input_mode input_errnum)
```

**Реализация C:** [zip.c:1487](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-1487)

Источник: [zip.h:162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-162) · [Адаптер LMX: archive.lm2:385](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-385) · [zip.h:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-177) · [Адаптер LMX: archive.lm2:385](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-385) · [zipcli.c:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fkuba_zip%2Fcmd%2Fzipcli.c&lang=ru#line-105)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Исходник C: zip.h:177 (kuba_zip: zip_openwitherror)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-177) · [Адаптер LMX: archive.lm2:385](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-385)


<a id="method-capi_852d4628b1e51572"></a>
## `zip_stream_close`

Закрытие zip-архива освобождает ресурсы.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `zip` | `@struct_zip_t` | обработчик zip-архива. |

```c
extern ZIP_EXPORT void zip_stream_close ( struct zip_t * zip )
```

**Нативный результат:** `void`.

**Форма вызова [`zip_stream_close`](../archive.lm2#L852):**

```lm2
archive\kuba_zip\zip_stream_close(input_zip)
```

**Реализация C:** [zip.c:3207](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-3207)

Источник: [zip.h:636](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-636) · [Адаптер LMX: archive.lm2:835](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-835) · [zip.h:643](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-643) · [Адаптер LMX: archive.lm2:835](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-835)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Исходник C: zip.h:643 (kuba_zip: zip_stream_close)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-643) · [Адаптер LMX: archive.lm2:835](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-835)


<a id="method-capi_3e8e7542a5e49038"></a>
## `zip_stream_copy`

Скопируйте output buffer stream zip-архива.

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

**Результат:** размер копии

**Форма вызова [`zip_stream_copy`](../archive.lm2#L638):**

```lm2
archive\kuba_zip\zip_stream_copy(input_zip input_buf input_bufsize)
```

**Реализация C:** [zip.c:3176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-3176)

Источник: [zip.h:624](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-624) · [Адаптер LMX: archive.lm2:617](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-617) · [zip.h:633](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-633) · [Адаптер LMX: archive.lm2:617](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-617)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Исходник C: zip.h:633 (kuba_zip: zip_stream_copy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-633) · [Адаптер LMX: archive.lm2:617](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-617)


<a id="method-capi_4fa962875eff8aa2"></a>
## `zip_stream_extract`

Извлекает stream zip-архива в каталог.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `const: @char` | stream zip-архива. |
| `size` | `size_t` | размер stream. |
| `dir` | `const: @char` | выходной каталог. |
| `on_extract` | `zip_stream_extract_on_extract_callback` | при callback извлечения. |
| `arg` | `@` | непрозрачный pointer. |

**Тип результата LMX:** `int`.

```c
extern ZIP_EXPORT int zip_stream_extract ( const char * stream , size_t size , const char * dir , int ( * on_extract ) ( const char * filename , void * arg ) , void * arg )
```

**Результат:** код возврата — 0 в случае успеха, отрицательное число (< 0) в случае ошибки.

**Форма вызова [`zip_stream_extract`](../archive.lm2#L419):**

```lm2
archive\kuba_zip\zip_stream_extract(input_stream input_size input_dir input_on_extract input_arg)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Если on_extract не NULL, callback будет вызван после успешного извлечения каждой записи zip.
Возврат отрицательного значения из callback приведет к прерыванию и возврату ошибки. Последний argument (void *arg) является необязательным, его можно использовать для передачи данных в callback on_extract.

</details>

**Реализация C:** [zip.c:3039](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-3039)

Источник: [zip.h:545](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-545) · [Адаптер LMX: archive.lm2:404](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-404) · [zip.h:563](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-563) · [Адаптер LMX: archive.lm2:404](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-404)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Исходник C: zip.h:563 (kuba_zip: zip_stream_extract)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-563) · [Адаптер LMX: archive.lm2:404](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-404)


<a id="method-capi_6cf5f7a2e65c7a2d"></a>
## `zip_stream_open`

Открывает stream zip-архива в memory.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `const: @char` | stream zip-архива. |
| `size` | `size_t` | размер stream. |
| `level` | `int` | уровень сжатия (0-9  — стандартные уровни в стиле zlib). |
| `mode` | `char` | режим доступа к файлам. - 'r': открывает файл для чтения/извлечения (файл должен существовать). - 'w': создает пустой файл для записи. - 'd': удаляет записи из существующего архива. Вызывающая сторона сохраняет право собственности на buffer stream. Используйте zip_stream_copy() для получения измененного архива. |

**Тип результата LMX:** `@struct_zip_t`.

```c
extern ZIP_EXPORT struct zip_t * zip_stream_open ( const char * stream , size_t size , int level , char mode )
```

**Результат:** обработчик zip-архива или NULL при ошибке

**Форма вызова [`zip_stream_open`](../archive.lm2#L439):**

```lm2
archive\kuba_zip\zip_stream_open(input_stream input_size input_level input_mode)
```

**Реализация C:** [zip.c:3059](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-3059)

Источник: [zip.h:569](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-569) · [Адаптер LMX: archive.lm2:424](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-424) · [zip.h:584](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-584) · [Адаптер LMX: archive.lm2:424](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-424)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Исходник C: zip.h:584 (kuba_zip: zip_stream_open)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-584) · [Адаптер LMX: archive.lm2:424](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-424)


<a id="method-capi_f55c5dab39ed07d4"></a>
## `zip_stream_open_with_password`

Открывает stream zip-архива в memory с паролем.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `const: @char` | stream zip-архива. |
| `size` | `size_t` | размер stream. |
| `level` | `int` | уровень сжатия (0-9  — стандартные уровни в стиле zlib). |
| `mode` | `char` | режим доступа к файлам ('r', 'w', 'd'). |
| `password` | `const: @char` | пароль для шифрования/дешифрования. Передайте NULL, если нет. |

**Тип результата LMX:** `@struct_zip_t`.

```c
extern ZIP_EXPORT struct zip_t * zip_stream_open_with_password ( const char * stream , size_t size , int level , char mode , const char * password )
```

**Результат:** обработчик zip-архива или NULL при ошибке

**Форма вызова [`zip_stream_open_with_password`](../archive.lm2#L459):**

```lm2
archive\kuba_zip\zip_stream_open_with_password(input_stream input_size input_level input_mode input_password)
```

**Реализация C:** [zip.c:3065](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-3065)

Источник: [zip.h:587](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-587) · [Адаптер LMX: archive.lm2:444](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-444) · [zip.h:599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-599) · [Адаптер LMX: archive.lm2:444](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-444)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Исходник C: zip.h:599 (kuba_zip: zip_stream_open_with_password)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-599) · [Адаптер LMX: archive.lm2:444](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-444)


<a id="method-capi_954666ac4401e4b1"></a>
## `zip_stream_openwitherror`

Открывает stream zip-архива в memory. function дополнительно возвращает @param errnum —

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `const: @char` | stream zip-архива. |
| `size` | `size_t` | размер stream.* |
| `level` | `int` | уровень сжатия (0-9  — стандартные уровни в стиле zlib). |
| `mode` | `char` | режим доступа к файлам. - 'r': открывает файл для чтения/извлечения (файл должен существовать). - 'w': создает пустой файл для записи. - 'd': удаляет записи из существующего архива. Вызывающая сторона сохраняет право собственности на buffer stream. Используйте zip_stream_copy() для получения измененного архива. |
| `errnum` | `@int` | 0 в случае успеха, отрицательное число (< 0) в случае ошибки. |

**Тип результата LMX:** `@struct_zip_t`.

```c
extern ZIP_EXPORT struct zip_t * zip_stream_openwitherror ( const char * stream , size_t size , int level , char mode , int * errnum )
```

**Результат:** обработчик zip-архива или NULL при ошибке

**Форма вызова [`zip_stream_openwitherror`](../archive.lm2#L481):**

```lm2
archive\kuba_zip\zip_stream_openwitherror(input_stream input_size input_level input_mode input_errnum)
```

**Реализация C:** [zip.c:3077](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-3077)

Источник: [zip.h:602](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-602) · [Адаптер LMX: archive.lm2:464](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-464) · [zip.h:619](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-619) · [Адаптер LMX: archive.lm2:464](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-464)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Исходник C: zip.h:619 (kuba_zip: zip_stream_openwitherror)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-619) · [Адаптер LMX: archive.lm2:464](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-464)


<a id="method-capi_28d1d364fc475166"></a>
## `zip_strerror`

Ищет string сообщения об ошибке, соответствующую номеру ошибки.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `errnum` | `int` | номер ошибки |

**Тип результата LMX:** `const: @char`.

```c
extern ZIP_EXPORT const char * zip_strerror ( int errnum )
```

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

Имена файлов, архив и режим работы задаются в аргументах команды. Лицензия примера — MIT; bundled miniz retains MIT and Unlicense notices.

**Форма вызова [`zip_strerror`](../archive.lm2#L289):**

```lm2
archive\kuba_zip\zip_strerror(input_errnum)
```

**Реализация C:** [zip.c:355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-355)

Источник: [zip.h:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-131) · [Адаптер LMX: archive.lm2:282](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-282) · [zip.h:137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-137) · [Адаптер LMX: archive.lm2:282](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-282) · [zipcli.c:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fkuba_zip%2Fcmd%2Fzipcli.c&lang=ru#line-109)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Исходник C: zip.h:137 (kuba_zip: zip_strerror)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-137) · [Адаптер LMX: archive.lm2:282](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-282)
