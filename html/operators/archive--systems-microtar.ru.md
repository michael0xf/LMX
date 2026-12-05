# microtar

[Все группы операторов](../operators.ru.md) · [Архивы и сжатие](archive.ru.md)

Группа: `archive`.

<a id="library-systems-microtar"></a>
## microtar

Компактное чтение и запись TAR с явными callbacks read, write, seek и close.

[Справка библиотеки](../../docs/core_catalog/bindings/systems_microtar.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/systems_microtar.lm3) · [Каталог операций](../../docs/core_catalog/catalog/systems_microtar.lmx)

### Пример

Распознавание полностью нулевого заголовка TAR как штатного конца архива.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_systems_microtar\capi_77ed8f2eca2347c3(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg_tar` | A valid mtar\_t with position zero and synchronous in-memory read/seek callbacks over at least 512 zero bytes. |
| `arg_h` | An admitted writable mtar\_header\_t output object whose contents are ignored for MTAR\_ENULLRECORD. |

Условия примера:

- The read callback supplies the entire requested header and returns MTAR\_ESUCCESS; the seek callback accepts rewind to offset zero.
- The fixture owns both the memory-backed archive and output structure; no filesystem or network access is necessary.

В проверке примера ожидается: `-7`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/systems_microtar.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`archive\mtar_close`](../../third_party/lmx_c99_compact/vendor/microtar/src/microtar.h#L66) | `int mtar_close ( mtar_t * tar )` |
| [`archive\mtar_finalize`](../../third_party/lmx_c99_compact/vendor/microtar/src/microtar.h#L79) | `int mtar_finalize ( mtar_t * tar )` |
| [`archive\mtar_find`](../../third_party/lmx_c99_compact/vendor/microtar/src/microtar.h#L71) | `int mtar_find ( mtar_t * tar , const char * name , mtar_header_t * h )` |
| [`archive\mtar_next`](../../third_party/lmx_c99_compact/vendor/microtar/src/microtar.h#L70) | `int mtar_next ( mtar_t * tar )` |
| [`archive\mtar_open`](../../third_party/lmx_c99_compact/vendor/microtar/src/microtar.h#L65) | `int mtar_open ( mtar_t * tar , const char * filename , const char * mode )` |
| [`archive\mtar_read_data`](../../third_party/lmx_c99_compact/vendor/microtar/src/microtar.h#L73) | `int mtar_read_data ( mtar_t * tar , void * ptr , unsigned size )` |
| [`archive\mtar_read_header`](../../third_party/lmx_c99_compact/vendor/microtar/src/microtar.h#L72) | `int mtar_read_header ( mtar_t * tar , mtar_header_t * h )` |
| [`archive\mtar_rewind`](../../third_party/lmx_c99_compact/vendor/microtar/src/microtar.h#L69) | `int mtar_rewind ( mtar_t * tar )` |
| [`archive\mtar_seek`](../../third_party/lmx_c99_compact/vendor/microtar/src/microtar.h#L68) | `int mtar_seek ( mtar_t * tar , unsigned pos )` |
| [`archive\mtar_strerror`](../../third_party/lmx_c99_compact/vendor/microtar/src/microtar.h#L63) | `const char * mtar_strerror ( int err )` |
| [`archive\mtar_write_data`](../../third_party/lmx_c99_compact/vendor/microtar/src/microtar.h#L78) | `int mtar_write_data ( mtar_t * tar , const void * data , unsigned size )` |
| [`archive\mtar_write_dir_header`](../../third_party/lmx_c99_compact/vendor/microtar/src/microtar.h#L77) | `int mtar_write_dir_header ( mtar_t * tar , const char * name )` |
| [`archive\mtar_write_file_header`](../../third_party/lmx_c99_compact/vendor/microtar/src/microtar.h#L76) | `int mtar_write_file_header ( mtar_t * tar , const char * name , unsigned size )` |
| [`archive\mtar_write_header`](../../third_party/lmx_c99_compact/vendor/microtar/src/microtar.h#L75) | `int mtar_write_header ( mtar_t * tar , const mtar_header_t * h )` |

[Все группы операторов](../operators.ru.md) · [Архивы и сжатие](archive.ru.md)
