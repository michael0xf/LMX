# Регулярные выражения

[Все группы операторов](../operators.ru.md)

Группа: `text\regex`.

<a id="library-knowledge-extra-pcre2"></a>
## pcre2

Компиляция и сопоставление регулярных выражений с явными контекстами, хранилищем результатов и шириной кодовой единицы.

[Справка библиотеки](../../docs/core_catalog/bindings/knowledge_extra_pcre2.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3) · [Каталог операций](../../docs/core_catalog/catalog/knowledge_extra_pcre2.lmx)

### Пример

Проверка хранилища результата, рассчитанного на три пары смещений захватов.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_knowledge_extra_pcre2\capi_0000e6895c02782f(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg1` | Non-null pcre2\_match\_data\_8 created successfully by pcre2\_match\_data\_create\_8(3,NULL). |

Условия примера:

- Use the 8-bit PCRE2 profile consistently; free the match data with pcre2\_match\_data\_free\_8 after use.

В проверке примера ожидается: `3`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/knowledge_extra_pcre2.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

#### `pcre2/src/pcre2.h.in`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`text\regex\pcre2_callout_enumerate_16`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) | `extern int pcre2_callout_enumerate_16 ( const pcre2_code_16 * , int ( * ) ( pcre2_callout_enumerate_block_16 * , void * ) , void * )` |
| [`text\regex\pcre2_callout_enumerate_32`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) | `extern int pcre2_callout_enumerate_32 ( const pcre2_code_32 * , int ( * ) ( pcre2_callout_enumerate_block_32 * , void * ) , void * )` |
| [`text\regex\pcre2_callout_enumerate_8`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) | `extern int pcre2_callout_enumerate_8 ( const pcre2_code_8 * , int ( * ) ( pcre2_callout_enumerate_block_8 * , void * ) , void * )` |
| [`text\regex\pcre2_code_copy_16`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) | `extern pcre2_code_16 * pcre2_code_copy_16 ( const pcre2_code_16 * )` |
| [`text\regex\pcre2_code_copy_32`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) | `extern pcre2_code_32 * pcre2_code_copy_32 ( const pcre2_code_32 * )` |
| [`text\regex\pcre2_code_copy_8`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) | `extern pcre2_code_8 * pcre2_code_copy_8 ( const pcre2_code_8 * )` |
| [`text\regex\pcre2_code_copy_with_tables_16`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) | `extern pcre2_code_16 * pcre2_code_copy_with_tables_16 ( const pcre2_code_16 * )` |
| [`text\regex\pcre2_code_copy_with_tables_32`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) | `extern pcre2_code_32 * pcre2_code_copy_with_tables_32 ( const pcre2_code_32 * )` |
| [`text\regex\pcre2_code_copy_with_tables_8`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) | `extern pcre2_code_8 * pcre2_code_copy_with_tables_8 ( const pcre2_code_8 * )` |
| [`text\regex\pcre2_code_free_16`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) | `extern void pcre2_code_free_16 ( pcre2_code_16 * )` |
| [`text\regex\pcre2_code_free_32`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) | `extern void pcre2_code_free_32 ( pcre2_code_32 * )` |
| [`text\regex\pcre2_code_free_8`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) | `extern void pcre2_code_free_8 ( pcre2_code_8 * )` |
| [`text\regex\pcre2_compile_16`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) | `extern pcre2_code_16 * pcre2_compile_16 ( PCRE2_SPTR16 , size_t , uint32_t , int * , size_t * , pcre2_compile_context_16 * )` |
| [`text\regex\pcre2_compile_32`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) | `extern pcre2_code_32 * pcre2_compile_32 ( PCRE2_SPTR32 , size_t , uint32_t , int * , size_t * , pcre2_compile_context_32 * )` |
| [`text\regex\pcre2_compile_8`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) | `extern pcre2_code_8 * pcre2_compile_8 ( PCRE2_SPTR8 , size_t , uint32_t , int * , size_t * , pcre2_compile_context_8 * )` |
| [`text\regex\pcre2_compile_context_copy_16`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) | `extern pcre2_compile_context_16 * pcre2_compile_context_copy_16 ( pcre2_compile_context_16 * )` |
| [`text\regex\pcre2_compile_context_copy_32`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) | `extern pcre2_compile_context_32 * pcre2_compile_context_copy_32 ( pcre2_compile_context_32 * )` |
| [`text\regex\pcre2_compile_context_copy_8`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) | `extern pcre2_compile_context_8 * pcre2_compile_context_copy_8 ( pcre2_compile_context_8 * )` |
| [`text\regex\pcre2_compile_context_create_16`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) | `extern pcre2_compile_context_16 * pcre2_compile_context_create_16 ( pcre2_general_context_16 * )` |
| [`text\regex\pcre2_compile_context_create_32`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) | `extern pcre2_compile_context_32 * pcre2_compile_context_create_32 ( pcre2_general_context_32 * )` |
| [`text\regex\pcre2_compile_context_create_8`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) | `extern pcre2_compile_context_8 * pcre2_compile_context_create_8 ( pcre2_general_context_8 * )` |
| [`text\regex\pcre2_compile_context_free_16`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) | `extern void pcre2_compile_context_free_16 ( pcre2_compile_context_16 * )` |
| [`text\regex\pcre2_compile_context_free_32`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) | `extern void pcre2_compile_context_free_32 ( pcre2_compile_context_32 * )` |
| [`text\regex\pcre2_compile_context_free_8`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) | `extern void pcre2_compile_context_free_8 ( pcre2_compile_context_8 * )` |
| [`text\regex\pcre2_config_16`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) | `extern int pcre2_config_16 ( uint32_t , void * )` |
| [`text\regex\pcre2_config_32`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) | `extern int pcre2_config_32 ( uint32_t , void * )` |
| [`text\regex\pcre2_config_8`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) | `extern int pcre2_config_8 ( uint32_t , void * )` |
| [`text\regex\pcre2_convert_context_copy_16`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) | `extern pcre2_convert_context_16 * pcre2_convert_context_copy_16 ( pcre2_convert_context_16 * )` |
| [`text\regex\pcre2_convert_context_copy_32`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) | `extern pcre2_convert_context_32 * pcre2_convert_context_copy_32 ( pcre2_convert_context_32 * )` |
| [`text\regex\pcre2_convert_context_copy_8`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) | `extern pcre2_convert_context_8 * pcre2_convert_context_copy_8 ( pcre2_convert_context_8 * )` |
| [`text\regex\pcre2_convert_context_create_16`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) | `extern pcre2_convert_context_16 * pcre2_convert_context_create_16 ( pcre2_general_context_16 * )` |
| [`text\regex\pcre2_convert_context_create_32`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) | `extern pcre2_convert_context_32 * pcre2_convert_context_create_32 ( pcre2_general_context_32 * )` |
| [`text\regex\pcre2_convert_context_create_8`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) | `extern pcre2_convert_context_8 * pcre2_convert_context_create_8 ( pcre2_general_context_8 * )` |
| [`text\regex\pcre2_convert_context_free_16`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) | `extern void pcre2_convert_context_free_16 ( pcre2_convert_context_16 * )` |
| [`text\regex\pcre2_convert_context_free_32`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) | `extern void pcre2_convert_context_free_32 ( pcre2_convert_context_32 * )` |
| [`text\regex\pcre2_convert_context_free_8`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) | `extern void pcre2_convert_context_free_8 ( pcre2_convert_context_8 * )` |
| [`text\regex\pcre2_converted_pattern_free_16`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) | `extern void pcre2_converted_pattern_free_16 ( PCRE2_UCHAR16 * )` |
| [`text\regex\pcre2_converted_pattern_free_32`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) | `extern void pcre2_converted_pattern_free_32 ( PCRE2_UCHAR32 * )` |
| [`text\regex\pcre2_converted_pattern_free_8`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) | `extern void pcre2_converted_pattern_free_8 ( PCRE2_UCHAR8 * )` |
| [`text\regex\pcre2_dfa_match_16`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) | `extern int pcre2_dfa_match_16 ( const pcre2_code_16 * , PCRE2_SPTR16 , size_t , size_t , uint32_t , pcre2_match_data_16 * , pcre2_match_context_16 * , int * , size_t )` |
| [`text\regex\pcre2_dfa_match_32`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) | `extern int pcre2_dfa_match_32 ( const pcre2_code_32 * , PCRE2_SPTR32 , size_t , size_t , uint32_t , pcre2_match_data_32 * , pcre2_match_context_32 * , int * , size_t )` |
| [`text\regex\pcre2_dfa_match_8`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) | `extern int pcre2_dfa_match_8 ( const pcre2_code_8 * , PCRE2_SPTR8 , size_t , size_t , uint32_t , pcre2_match_data_8 * , pcre2_match_context_8 * , int * , size_t )` |
| [`text\regex\pcre2_general_context_copy_16`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) | `extern pcre2_general_context_16 * pcre2_general_context_copy_16 ( pcre2_general_context_16 * )` |
| [`text\regex\pcre2_general_context_copy_32`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) | `extern pcre2_general_context_32 * pcre2_general_context_copy_32 ( pcre2_general_context_32 * )` |
| [`text\regex\pcre2_general_context_copy_8`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) | `extern pcre2_general_context_8 * pcre2_general_context_copy_8 ( pcre2_general_context_8 * )` |
| [`text\regex\pcre2_general_context_create_16`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) | `extern pcre2_general_context_16 * pcre2_general_context_create_16 ( void * ( * ) ( size_t , void * ) , void ( * ) ( void * , void * ) , void * )` |
| [`text\regex\pcre2_general_context_create_32`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) | `extern pcre2_general_context_32 * pcre2_general_context_create_32 ( void * ( * ) ( size_t , void * ) , void ( * ) ( void * , void * ) , void * )` |
| [`text\regex\pcre2_general_context_create_8`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) | `extern pcre2_general_context_8 * pcre2_general_context_create_8 ( void * ( * ) ( size_t , void * ) , void ( * ) ( void * , void * ) , void * )` |
| [`text\regex\pcre2_general_context_free_16`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) | `extern void pcre2_general_context_free_16 ( pcre2_general_context_16 * )` |
| [`text\regex\pcre2_general_context_free_32`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) | `extern void pcre2_general_context_free_32 ( pcre2_general_context_32 * )` |
| [`text\regex\pcre2_general_context_free_8`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) | `extern void pcre2_general_context_free_8 ( pcre2_general_context_8 * )` |
| [`text\regex\pcre2_get_error_message_16`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) | `extern int pcre2_get_error_message_16 ( int , PCRE2_UCHAR16 * , size_t )` |
| [`text\regex\pcre2_get_error_message_32`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) | `extern int pcre2_get_error_message_32 ( int , PCRE2_UCHAR32 * , size_t )` |
| [`text\regex\pcre2_get_error_message_8`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) | `extern int pcre2_get_error_message_8 ( int , PCRE2_UCHAR8 * , size_t )` |
| [`text\regex\pcre2_get_mark_16`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) | `extern PCRE2_SPTR16 pcre2_get_mark_16 ( pcre2_match_data_16 * )` |
| [`text\regex\pcre2_get_mark_32`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) | `extern PCRE2_SPTR32 pcre2_get_mark_32 ( pcre2_match_data_32 * )` |
| [`text\regex\pcre2_get_mark_8`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) | `extern PCRE2_SPTR8 pcre2_get_mark_8 ( pcre2_match_data_8 * )` |
| [`text\regex\pcre2_get_match_data_heapframes_size_16`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) | `extern size_t pcre2_get_match_data_heapframes_size_16 ( pcre2_match_data_16 * )` |
| [`text\regex\pcre2_get_match_data_heapframes_size_32`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) | `extern size_t pcre2_get_match_data_heapframes_size_32 ( pcre2_match_data_32 * )` |
| [`text\regex\pcre2_get_match_data_heapframes_size_8`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) | `extern size_t pcre2_get_match_data_heapframes_size_8 ( pcre2_match_data_8 * )` |
| [`text\regex\pcre2_get_match_data_size_16`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) | `extern size_t pcre2_get_match_data_size_16 ( pcre2_match_data_16 * )` |
| [`text\regex\pcre2_get_match_data_size_32`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) | `extern size_t pcre2_get_match_data_size_32 ( pcre2_match_data_32 * )` |
| [`text\regex\pcre2_get_match_data_size_8`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) | `extern size_t pcre2_get_match_data_size_8 ( pcre2_match_data_8 * )` |
| [`text\regex\pcre2_get_ovector_count_16`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) | `extern uint32_t pcre2_get_ovector_count_16 ( pcre2_match_data_16 * )` |
| [`text\regex\pcre2_get_ovector_count_32`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) | `extern uint32_t pcre2_get_ovector_count_32 ( pcre2_match_data_32 * )` |
| [`text\regex\pcre2_get_ovector_count_8`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) | `extern uint32_t pcre2_get_ovector_count_8 ( pcre2_match_data_8 * )` |
| [`text\regex\pcre2_get_ovector_pointer_16`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) | `extern size_t * pcre2_get_ovector_pointer_16 ( pcre2_match_data_16 * )` |
| [`text\regex\pcre2_get_ovector_pointer_32`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) | `extern size_t * pcre2_get_ovector_pointer_32 ( pcre2_match_data_32 * )` |
| [`text\regex\pcre2_get_ovector_pointer_8`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) | `extern size_t * pcre2_get_ovector_pointer_8 ( pcre2_match_data_8 * )` |
| [`text\regex\pcre2_get_startchar_16`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) | `extern size_t pcre2_get_startchar_16 ( pcre2_match_data_16 * )` |
| [`text\regex\pcre2_get_startchar_32`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) | `extern size_t pcre2_get_startchar_32 ( pcre2_match_data_32 * )` |
| [`text\regex\pcre2_get_startchar_8`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) | `extern size_t pcre2_get_startchar_8 ( pcre2_match_data_8 * )` |
| [`text\regex\pcre2_jit_compile_16`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) | `extern int pcre2_jit_compile_16 ( pcre2_code_16 * , uint32_t )` |
| [`text\regex\pcre2_jit_compile_32`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) | `extern int pcre2_jit_compile_32 ( pcre2_code_32 * , uint32_t )` |
| [`text\regex\pcre2_jit_compile_8`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) | `extern int pcre2_jit_compile_8 ( pcre2_code_8 * , uint32_t )` |
| [`text\regex\pcre2_jit_free_unused_memory_16`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) | `extern void pcre2_jit_free_unused_memory_16 ( pcre2_general_context_16 * )` |
| [`text\regex\pcre2_jit_free_unused_memory_32`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) | `extern void pcre2_jit_free_unused_memory_32 ( pcre2_general_context_32 * )` |
| [`text\regex\pcre2_jit_free_unused_memory_8`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) | `extern void pcre2_jit_free_unused_memory_8 ( pcre2_general_context_8 * )` |
| [`text\regex\pcre2_jit_match_16`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) | `extern int pcre2_jit_match_16 ( const pcre2_code_16 * , PCRE2_SPTR16 , size_t , size_t , uint32_t , pcre2_match_data_16 * , pcre2_match_context_16 * )` |
| [`text\regex\pcre2_jit_match_32`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) | `extern int pcre2_jit_match_32 ( const pcre2_code_32 * , PCRE2_SPTR32 , size_t , size_t , uint32_t , pcre2_match_data_32 * , pcre2_match_context_32 * )` |
| [`text\regex\pcre2_jit_match_8`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) | `extern int pcre2_jit_match_8 ( const pcre2_code_8 * , PCRE2_SPTR8 , size_t , size_t , uint32_t , pcre2_match_data_8 * , pcre2_match_context_8 * )` |
| [`text\regex\pcre2_jit_stack_assign_16`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) | `extern void pcre2_jit_stack_assign_16 ( pcre2_match_context_16 * , pcre2_jit_callback_16 , void * )` |
| [`text\regex\pcre2_jit_stack_assign_32`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) | `extern void pcre2_jit_stack_assign_32 ( pcre2_match_context_32 * , pcre2_jit_callback_32 , void * )` |
| [`text\regex\pcre2_jit_stack_assign_8`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) | `extern void pcre2_jit_stack_assign_8 ( pcre2_match_context_8 * , pcre2_jit_callback_8 , void * )` |
| [`text\regex\pcre2_jit_stack_create_16`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) | `extern pcre2_jit_stack_16 * pcre2_jit_stack_create_16 ( size_t , size_t , pcre2_general_context_16 * )` |
| [`text\regex\pcre2_jit_stack_create_32`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) | `extern pcre2_jit_stack_32 * pcre2_jit_stack_create_32 ( size_t , size_t , pcre2_general_context_32 * )` |
| [`text\regex\pcre2_jit_stack_create_8`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) | `extern pcre2_jit_stack_8 * pcre2_jit_stack_create_8 ( size_t , size_t , pcre2_general_context_8 * )` |
| [`text\regex\pcre2_jit_stack_free_16`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) | `extern void pcre2_jit_stack_free_16 ( pcre2_jit_stack_16 * )` |
| [`text\regex\pcre2_jit_stack_free_32`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) | `extern void pcre2_jit_stack_free_32 ( pcre2_jit_stack_32 * )` |
| [`text\regex\pcre2_jit_stack_free_8`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) | `extern void pcre2_jit_stack_free_8 ( pcre2_jit_stack_8 * )` |
| [`text\regex\pcre2_maketables_16`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) | `extern const uint8_t * pcre2_maketables_16 ( pcre2_general_context_16 * )` |
| [`text\regex\pcre2_maketables_32`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) | `extern const uint8_t * pcre2_maketables_32 ( pcre2_general_context_32 * )` |
| [`text\regex\pcre2_maketables_8`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) | `extern const uint8_t * pcre2_maketables_8 ( pcre2_general_context_8 * )` |
| [`text\regex\pcre2_maketables_free_16`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) | `extern void pcre2_maketables_free_16 ( pcre2_general_context_16 * , const uint8_t * )` |
| [`text\regex\pcre2_maketables_free_32`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) | `extern void pcre2_maketables_free_32 ( pcre2_general_context_32 * , const uint8_t * )` |
| [`text\regex\pcre2_maketables_free_8`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) | `extern void pcre2_maketables_free_8 ( pcre2_general_context_8 * , const uint8_t * )` |
| [`text\regex\pcre2_match_16`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) | `extern int pcre2_match_16 ( const pcre2_code_16 * , PCRE2_SPTR16 , size_t , size_t , uint32_t , pcre2_match_data_16 * , pcre2_match_context_16 * )` |
| [`text\regex\pcre2_match_32`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) | `extern int pcre2_match_32 ( const pcre2_code_32 * , PCRE2_SPTR32 , size_t , size_t , uint32_t , pcre2_match_data_32 * , pcre2_match_context_32 * )` |
| [`text\regex\pcre2_match_8`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) | `extern int pcre2_match_8 ( const pcre2_code_8 * , PCRE2_SPTR8 , size_t , size_t , uint32_t , pcre2_match_data_8 * , pcre2_match_context_8 * )` |
| [`text\regex\pcre2_match_context_copy_16`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) | `extern pcre2_match_context_16 * pcre2_match_context_copy_16 ( pcre2_match_context_16 * )` |
| [`text\regex\pcre2_match_context_copy_32`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) | `extern pcre2_match_context_32 * pcre2_match_context_copy_32 ( pcre2_match_context_32 * )` |
| [`text\regex\pcre2_match_context_copy_8`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) | `extern pcre2_match_context_8 * pcre2_match_context_copy_8 ( pcre2_match_context_8 * )` |
| [`text\regex\pcre2_match_context_create_16`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) | `extern pcre2_match_context_16 * pcre2_match_context_create_16 ( pcre2_general_context_16 * )` |
| [`text\regex\pcre2_match_context_create_32`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) | `extern pcre2_match_context_32 * pcre2_match_context_create_32 ( pcre2_general_context_32 * )` |
| [`text\regex\pcre2_match_context_create_8`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) | `extern pcre2_match_context_8 * pcre2_match_context_create_8 ( pcre2_general_context_8 * )` |
| [`text\regex\pcre2_match_context_free_16`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) | `extern void pcre2_match_context_free_16 ( pcre2_match_context_16 * )` |
| [`text\regex\pcre2_match_context_free_32`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) | `extern void pcre2_match_context_free_32 ( pcre2_match_context_32 * )` |
| [`text\regex\pcre2_match_context_free_8`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) | `extern void pcre2_match_context_free_8 ( pcre2_match_context_8 * )` |
| [`text\regex\pcre2_match_data_create_16`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) | `extern pcre2_match_data_16 * pcre2_match_data_create_16 ( uint32_t , pcre2_general_context_16 * )` |
| [`text\regex\pcre2_match_data_create_32`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) | `extern pcre2_match_data_32 * pcre2_match_data_create_32 ( uint32_t , pcre2_general_context_32 * )` |
| [`text\regex\pcre2_match_data_create_8`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) | `extern pcre2_match_data_8 * pcre2_match_data_create_8 ( uint32_t , pcre2_general_context_8 * )` |
| [`text\regex\pcre2_match_data_create_from_pattern_16`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) | `extern pcre2_match_data_16 * pcre2_match_data_create_from_pattern_16 ( const pcre2_code_16 * , pcre2_general_context_16 * )` |
| [`text\regex\pcre2_match_data_create_from_pattern_32`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) | `extern pcre2_match_data_32 * pcre2_match_data_create_from_pattern_32 ( const pcre2_code_32 * , pcre2_general_context_32 * )` |
| [`text\regex\pcre2_match_data_create_from_pattern_8`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) | `extern pcre2_match_data_8 * pcre2_match_data_create_from_pattern_8 ( const pcre2_code_8 * , pcre2_general_context_8 * )` |
| [`text\regex\pcre2_match_data_free_16`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) | `extern void pcre2_match_data_free_16 ( pcre2_match_data_16 * )` |
| [`text\regex\pcre2_match_data_free_32`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) | `extern void pcre2_match_data_free_32 ( pcre2_match_data_32 * )` |
| [`text\regex\pcre2_match_data_free_8`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) | `extern void pcre2_match_data_free_8 ( pcre2_match_data_8 * )` |
| [`text\regex\pcre2_next_match_16`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) | `extern int pcre2_next_match_16 ( pcre2_match_data_16 * , size_t * , uint32_t * )` |
| [`text\regex\pcre2_next_match_32`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) | `extern int pcre2_next_match_32 ( pcre2_match_data_32 * , size_t * , uint32_t * )` |
| [`text\regex\pcre2_next_match_8`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) | `extern int pcre2_next_match_8 ( pcre2_match_data_8 * , size_t * , uint32_t * )` |
| [`text\regex\pcre2_pattern_convert_16`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) | `extern int pcre2_pattern_convert_16 ( PCRE2_SPTR16 , size_t , uint32_t , PCRE2_UCHAR16 * * , size_t * , pcre2_convert_context_16 * )` |
| [`text\regex\pcre2_pattern_convert_32`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) | `extern int pcre2_pattern_convert_32 ( PCRE2_SPTR32 , size_t , uint32_t , PCRE2_UCHAR32 * * , size_t * , pcre2_convert_context_32 * )` |
| [`text\regex\pcre2_pattern_convert_8`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) | `extern int pcre2_pattern_convert_8 ( PCRE2_SPTR8 , size_t , uint32_t , PCRE2_UCHAR8 * * , size_t * , pcre2_convert_context_8 * )` |
| [`text\regex\pcre2_pattern_info_16`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) | `extern int pcre2_pattern_info_16 ( const pcre2_code_16 * , uint32_t , void * )` |
| [`text\regex\pcre2_pattern_info_32`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) | `extern int pcre2_pattern_info_32 ( const pcre2_code_32 * , uint32_t , void * )` |
| [`text\regex\pcre2_pattern_info_8`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) | `extern int pcre2_pattern_info_8 ( const pcre2_code_8 * , uint32_t , void * )` |
| [`text\regex\pcre2_serialize_decode_16`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) | `extern int32_t pcre2_serialize_decode_16 ( pcre2_code_16 * * , int32_t , const uint8_t * , pcre2_general_context_16 * )` |
| [`text\regex\pcre2_serialize_decode_32`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) | `extern int32_t pcre2_serialize_decode_32 ( pcre2_code_32 * * , int32_t , const uint8_t * , pcre2_general_context_32 * )` |
| [`text\regex\pcre2_serialize_decode_8`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) | `extern int32_t pcre2_serialize_decode_8 ( pcre2_code_8 * * , int32_t , const uint8_t * , pcre2_general_context_8 * )` |
| [`text\regex\pcre2_serialize_encode_16`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) | `extern int32_t pcre2_serialize_encode_16 ( const pcre2_code_16 * * , int32_t , uint8_t * * , size_t * , pcre2_general_context_16 * )` |
| [`text\regex\pcre2_serialize_encode_32`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) | `extern int32_t pcre2_serialize_encode_32 ( const pcre2_code_32 * * , int32_t , uint8_t * * , size_t * , pcre2_general_context_32 * )` |
| [`text\regex\pcre2_serialize_encode_8`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) | `extern int32_t pcre2_serialize_encode_8 ( const pcre2_code_8 * * , int32_t , uint8_t * * , size_t * , pcre2_general_context_8 * )` |
| [`text\regex\pcre2_serialize_free_16`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) | `extern void pcre2_serialize_free_16 ( uint8_t * )` |
| [`text\regex\pcre2_serialize_free_32`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) | `extern void pcre2_serialize_free_32 ( uint8_t * )` |
| [`text\regex\pcre2_serialize_free_8`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) | `extern void pcre2_serialize_free_8 ( uint8_t * )` |
| [`text\regex\pcre2_serialize_get_number_of_codes_16`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) | `extern int32_t pcre2_serialize_get_number_of_codes_16 ( const uint8_t * )` |
| [`text\regex\pcre2_serialize_get_number_of_codes_32`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) | `extern int32_t pcre2_serialize_get_number_of_codes_32 ( const uint8_t * )` |
| [`text\regex\pcre2_serialize_get_number_of_codes_8`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) | `extern int32_t pcre2_serialize_get_number_of_codes_8 ( const uint8_t * )` |
| [`text\regex\pcre2_set_bsr_16`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) | `extern int pcre2_set_bsr_16 ( pcre2_compile_context_16 * , uint32_t )` |
| [`text\regex\pcre2_set_bsr_32`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) | `extern int pcre2_set_bsr_32 ( pcre2_compile_context_32 * , uint32_t )` |
| [`text\regex\pcre2_set_bsr_8`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) | `extern int pcre2_set_bsr_8 ( pcre2_compile_context_8 * , uint32_t )` |
| [`text\regex\pcre2_set_callout_16`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) | `extern int pcre2_set_callout_16 ( pcre2_match_context_16 * , int ( * ) ( pcre2_callout_block_16 * , void * ) , void * )` |
| [`text\regex\pcre2_set_callout_32`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) | `extern int pcre2_set_callout_32 ( pcre2_match_context_32 * , int ( * ) ( pcre2_callout_block_32 * , void * ) , void * )` |
| [`text\regex\pcre2_set_callout_8`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) | `extern int pcre2_set_callout_8 ( pcre2_match_context_8 * , int ( * ) ( pcre2_callout_block_8 * , void * ) , void * )` |
| [`text\regex\pcre2_set_character_tables_16`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) | `extern int pcre2_set_character_tables_16 ( pcre2_compile_context_16 * , const uint8_t * )` |
| [`text\regex\pcre2_set_character_tables_32`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) | `extern int pcre2_set_character_tables_32 ( pcre2_compile_context_32 * , const uint8_t * )` |
| [`text\regex\pcre2_set_character_tables_8`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) | `extern int pcre2_set_character_tables_8 ( pcre2_compile_context_8 * , const uint8_t * )` |
| [`text\regex\pcre2_set_compile_extra_options_16`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) | `extern int pcre2_set_compile_extra_options_16 ( pcre2_compile_context_16 * , uint32_t )` |
| [`text\regex\pcre2_set_compile_extra_options_32`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) | `extern int pcre2_set_compile_extra_options_32 ( pcre2_compile_context_32 * , uint32_t )` |
| [`text\regex\pcre2_set_compile_extra_options_8`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) | `extern int pcre2_set_compile_extra_options_8 ( pcre2_compile_context_8 * , uint32_t )` |
| [`text\regex\pcre2_set_compile_recursion_guard_16`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) | `extern int pcre2_set_compile_recursion_guard_16 ( pcre2_compile_context_16 * , int ( * ) ( uint32_t , void * ) , void * )` |
| [`text\regex\pcre2_set_compile_recursion_guard_32`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) | `extern int pcre2_set_compile_recursion_guard_32 ( pcre2_compile_context_32 * , int ( * ) ( uint32_t , void * ) , void * )` |
| [`text\regex\pcre2_set_compile_recursion_guard_8`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) | `extern int pcre2_set_compile_recursion_guard_8 ( pcre2_compile_context_8 * , int ( * ) ( uint32_t , void * ) , void * )` |
| [`text\regex\pcre2_set_depth_limit_16`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) | `extern int pcre2_set_depth_limit_16 ( pcre2_match_context_16 * , uint32_t )` |
| [`text\regex\pcre2_set_depth_limit_32`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) | `extern int pcre2_set_depth_limit_32 ( pcre2_match_context_32 * , uint32_t )` |
| [`text\regex\pcre2_set_depth_limit_8`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) | `extern int pcre2_set_depth_limit_8 ( pcre2_match_context_8 * , uint32_t )` |
| [`text\regex\pcre2_set_glob_escape_16`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) | `extern int pcre2_set_glob_escape_16 ( pcre2_convert_context_16 * , uint32_t )` |
| [`text\regex\pcre2_set_glob_escape_32`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) | `extern int pcre2_set_glob_escape_32 ( pcre2_convert_context_32 * , uint32_t )` |
| [`text\regex\pcre2_set_glob_escape_8`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) | `extern int pcre2_set_glob_escape_8 ( pcre2_convert_context_8 * , uint32_t )` |
| [`text\regex\pcre2_set_glob_separator_16`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) | `extern int pcre2_set_glob_separator_16 ( pcre2_convert_context_16 * , uint32_t )` |
| [`text\regex\pcre2_set_glob_separator_32`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) | `extern int pcre2_set_glob_separator_32 ( pcre2_convert_context_32 * , uint32_t )` |
| [`text\regex\pcre2_set_glob_separator_8`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) | `extern int pcre2_set_glob_separator_8 ( pcre2_convert_context_8 * , uint32_t )` |
| [`text\regex\pcre2_set_heap_limit_16`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) | `extern int pcre2_set_heap_limit_16 ( pcre2_match_context_16 * , uint32_t )` |
| [`text\regex\pcre2_set_heap_limit_32`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) | `extern int pcre2_set_heap_limit_32 ( pcre2_match_context_32 * , uint32_t )` |
| [`text\regex\pcre2_set_heap_limit_8`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) | `extern int pcre2_set_heap_limit_8 ( pcre2_match_context_8 * , uint32_t )` |
| [`text\regex\pcre2_set_match_limit_16`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) | `extern int pcre2_set_match_limit_16 ( pcre2_match_context_16 * , uint32_t )` |
| [`text\regex\pcre2_set_match_limit_32`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) | `extern int pcre2_set_match_limit_32 ( pcre2_match_context_32 * , uint32_t )` |
| [`text\regex\pcre2_set_match_limit_8`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) | `extern int pcre2_set_match_limit_8 ( pcre2_match_context_8 * , uint32_t )` |
| [`text\regex\pcre2_set_max_pattern_compiled_length_16`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) | `extern int pcre2_set_max_pattern_compiled_length_16 ( pcre2_compile_context_16 * , size_t )` |
| [`text\regex\pcre2_set_max_pattern_compiled_length_32`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) | `extern int pcre2_set_max_pattern_compiled_length_32 ( pcre2_compile_context_32 * , size_t )` |
| [`text\regex\pcre2_set_max_pattern_compiled_length_8`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) | `extern int pcre2_set_max_pattern_compiled_length_8 ( pcre2_compile_context_8 * , size_t )` |
| [`text\regex\pcre2_set_max_pattern_length_16`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) | `extern int pcre2_set_max_pattern_length_16 ( pcre2_compile_context_16 * , size_t )` |
| [`text\regex\pcre2_set_max_pattern_length_32`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) | `extern int pcre2_set_max_pattern_length_32 ( pcre2_compile_context_32 * , size_t )` |
| [`text\regex\pcre2_set_max_pattern_length_8`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) | `extern int pcre2_set_max_pattern_length_8 ( pcre2_compile_context_8 * , size_t )` |
| [`text\regex\pcre2_set_max_varlookbehind_16`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) | `extern int pcre2_set_max_varlookbehind_16 ( pcre2_compile_context_16 * , uint32_t )` |
| [`text\regex\pcre2_set_max_varlookbehind_32`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) | `extern int pcre2_set_max_varlookbehind_32 ( pcre2_compile_context_32 * , uint32_t )` |
| [`text\regex\pcre2_set_max_varlookbehind_8`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) | `extern int pcre2_set_max_varlookbehind_8 ( pcre2_compile_context_8 * , uint32_t )` |
| [`text\regex\pcre2_set_newline_16`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) | `extern int pcre2_set_newline_16 ( pcre2_compile_context_16 * , uint32_t )` |
| [`text\regex\pcre2_set_newline_32`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) | `extern int pcre2_set_newline_32 ( pcre2_compile_context_32 * , uint32_t )` |
| [`text\regex\pcre2_set_newline_8`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) | `extern int pcre2_set_newline_8 ( pcre2_compile_context_8 * , uint32_t )` |
| [`text\regex\pcre2_set_offset_limit_16`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) | `extern int pcre2_set_offset_limit_16 ( pcre2_match_context_16 * , size_t )` |
| [`text\regex\pcre2_set_offset_limit_32`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) | `extern int pcre2_set_offset_limit_32 ( pcre2_match_context_32 * , size_t )` |
| [`text\regex\pcre2_set_offset_limit_8`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) | `extern int pcre2_set_offset_limit_8 ( pcre2_match_context_8 * , size_t )` |
| [`text\regex\pcre2_set_optimize_16`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) | `extern int pcre2_set_optimize_16 ( pcre2_compile_context_16 * , uint32_t )` |
| [`text\regex\pcre2_set_optimize_32`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) | `extern int pcre2_set_optimize_32 ( pcre2_compile_context_32 * , uint32_t )` |
| [`text\regex\pcre2_set_optimize_8`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) | `extern int pcre2_set_optimize_8 ( pcre2_compile_context_8 * , uint32_t )` |
| [`text\regex\pcre2_set_parens_nest_limit_16`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) | `extern int pcre2_set_parens_nest_limit_16 ( pcre2_compile_context_16 * , uint32_t )` |
| [`text\regex\pcre2_set_parens_nest_limit_32`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) | `extern int pcre2_set_parens_nest_limit_32 ( pcre2_compile_context_32 * , uint32_t )` |
| [`text\regex\pcre2_set_parens_nest_limit_8`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) | `extern int pcre2_set_parens_nest_limit_8 ( pcre2_compile_context_8 * , uint32_t )` |
| [`text\regex\pcre2_set_recursion_limit_16`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) | `extern int pcre2_set_recursion_limit_16 ( pcre2_match_context_16 * , uint32_t )` |
| [`text\regex\pcre2_set_recursion_limit_32`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) | `extern int pcre2_set_recursion_limit_32 ( pcre2_match_context_32 * , uint32_t )` |
| [`text\regex\pcre2_set_recursion_limit_8`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) | `extern int pcre2_set_recursion_limit_8 ( pcre2_match_context_8 * , uint32_t )` |
| [`text\regex\pcre2_set_recursion_memory_management_16`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) | `extern int pcre2_set_recursion_memory_management_16 ( pcre2_match_context_16 * , void * ( * ) ( size_t , void * ) , void ( * ) ( void * , void * ) , void * )` |
| [`text\regex\pcre2_set_recursion_memory_management_32`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) | `extern int pcre2_set_recursion_memory_management_32 ( pcre2_match_context_32 * , void * ( * ) ( size_t , void * ) , void ( * ) ( void * , void * ) , void * )` |
| [`text\regex\pcre2_set_recursion_memory_management_8`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) | `extern int pcre2_set_recursion_memory_management_8 ( pcre2_match_context_8 * , void * ( * ) ( size_t , void * ) , void ( * ) ( void * , void * ) , void * )` |
| [`text\regex\pcre2_set_substitute_callout_16`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) | `extern int pcre2_set_substitute_callout_16 ( pcre2_match_context_16 * , int ( * ) ( pcre2_substitute_callout_block_16 * , void * ) , void * )` |
| [`text\regex\pcre2_set_substitute_callout_32`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) | `extern int pcre2_set_substitute_callout_32 ( pcre2_match_context_32 * , int ( * ) ( pcre2_substitute_callout_block_32 * , void * ) , void * )` |
| [`text\regex\pcre2_set_substitute_callout_8`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) | `extern int pcre2_set_substitute_callout_8 ( pcre2_match_context_8 * , int ( * ) ( pcre2_substitute_callout_block_8 * , void * ) , void * )` |
| [`text\regex\pcre2_set_substitute_case_callout_16`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) | `extern int pcre2_set_substitute_case_callout_16 ( pcre2_match_context_16 * , size_t ( * ) ( PCRE2_SPTR16 , size_t , PCRE2_UCHAR16 * , size_t , int , void * ) , void * )` |
| [`text\regex\pcre2_set_substitute_case_callout_32`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) | `extern int pcre2_set_substitute_case_callout_32 ( pcre2_match_context_32 * , size_t ( * ) ( PCRE2_SPTR32 , size_t , PCRE2_UCHAR32 * , size_t , int , void * ) , void * )` |
| [`text\regex\pcre2_set_substitute_case_callout_8`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) | `extern int pcre2_set_substitute_case_callout_8 ( pcre2_match_context_8 * , size_t ( * ) ( PCRE2_SPTR8 , size_t , PCRE2_UCHAR8 * , size_t , int , void * ) , void * )` |
| [`text\regex\pcre2_substitute_16`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) | `extern int pcre2_substitute_16 ( const pcre2_code_16 * , PCRE2_SPTR16 , size_t , size_t , uint32_t , pcre2_match_data_16 * , pcre2_match_context_16 * , PCRE2_SPTR16 , size_t , PCRE2_UCHAR16 * , size_t * )` |
| [`text\regex\pcre2_substitute_32`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) | `extern int pcre2_substitute_32 ( const pcre2_code_32 * , PCRE2_SPTR32 , size_t , size_t , uint32_t , pcre2_match_data_32 * , pcre2_match_context_32 * , PCRE2_SPTR32 , size_t , PCRE2_UCHAR32 * , size_t * )` |
| [`text\regex\pcre2_substitute_8`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) | `extern int pcre2_substitute_8 ( const pcre2_code_8 * , PCRE2_SPTR8 , size_t , size_t , uint32_t , pcre2_match_data_8 * , pcre2_match_context_8 * , PCRE2_SPTR8 , size_t , PCRE2_UCHAR8 * , size_t * )` |
| [`text\regex\pcre2_substring_copy_byname_16`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) | `extern int pcre2_substring_copy_byname_16 ( pcre2_match_data_16 * , PCRE2_SPTR16 , PCRE2_UCHAR16 * , size_t * )` |
| [`text\regex\pcre2_substring_copy_byname_32`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) | `extern int pcre2_substring_copy_byname_32 ( pcre2_match_data_32 * , PCRE2_SPTR32 , PCRE2_UCHAR32 * , size_t * )` |
| [`text\regex\pcre2_substring_copy_byname_8`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) | `extern int pcre2_substring_copy_byname_8 ( pcre2_match_data_8 * , PCRE2_SPTR8 , PCRE2_UCHAR8 * , size_t * )` |
| [`text\regex\pcre2_substring_copy_bynumber_16`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) | `extern int pcre2_substring_copy_bynumber_16 ( pcre2_match_data_16 * , uint32_t , PCRE2_UCHAR16 * , size_t * )` |
| [`text\regex\pcre2_substring_copy_bynumber_32`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) | `extern int pcre2_substring_copy_bynumber_32 ( pcre2_match_data_32 * , uint32_t , PCRE2_UCHAR32 * , size_t * )` |
| [`text\regex\pcre2_substring_copy_bynumber_8`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) | `extern int pcre2_substring_copy_bynumber_8 ( pcre2_match_data_8 * , uint32_t , PCRE2_UCHAR8 * , size_t * )` |
| [`text\regex\pcre2_substring_free_16`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) | `extern void pcre2_substring_free_16 ( PCRE2_UCHAR16 * )` |
| [`text\regex\pcre2_substring_free_32`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) | `extern void pcre2_substring_free_32 ( PCRE2_UCHAR32 * )` |
| [`text\regex\pcre2_substring_free_8`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) | `extern void pcre2_substring_free_8 ( PCRE2_UCHAR8 * )` |
| [`text\regex\pcre2_substring_get_byname_16`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) | `extern int pcre2_substring_get_byname_16 ( pcre2_match_data_16 * , PCRE2_SPTR16 , PCRE2_UCHAR16 * * , size_t * )` |
| [`text\regex\pcre2_substring_get_byname_32`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) | `extern int pcre2_substring_get_byname_32 ( pcre2_match_data_32 * , PCRE2_SPTR32 , PCRE2_UCHAR32 * * , size_t * )` |
| [`text\regex\pcre2_substring_get_byname_8`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) | `extern int pcre2_substring_get_byname_8 ( pcre2_match_data_8 * , PCRE2_SPTR8 , PCRE2_UCHAR8 * * , size_t * )` |
| [`text\regex\pcre2_substring_get_bynumber_16`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) | `extern int pcre2_substring_get_bynumber_16 ( pcre2_match_data_16 * , uint32_t , PCRE2_UCHAR16 * * , size_t * )` |
| [`text\regex\pcre2_substring_get_bynumber_32`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) | `extern int pcre2_substring_get_bynumber_32 ( pcre2_match_data_32 * , uint32_t , PCRE2_UCHAR32 * * , size_t * )` |
| [`text\regex\pcre2_substring_get_bynumber_8`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) | `extern int pcre2_substring_get_bynumber_8 ( pcre2_match_data_8 * , uint32_t , PCRE2_UCHAR8 * * , size_t * )` |
| [`text\regex\pcre2_substring_length_byname_16`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) | `extern int pcre2_substring_length_byname_16 ( pcre2_match_data_16 * , PCRE2_SPTR16 , size_t * )` |
| [`text\regex\pcre2_substring_length_byname_32`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) | `extern int pcre2_substring_length_byname_32 ( pcre2_match_data_32 * , PCRE2_SPTR32 , size_t * )` |
| [`text\regex\pcre2_substring_length_byname_8`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) | `extern int pcre2_substring_length_byname_8 ( pcre2_match_data_8 * , PCRE2_SPTR8 , size_t * )` |
| [`text\regex\pcre2_substring_length_bynumber_16`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) | `extern int pcre2_substring_length_bynumber_16 ( pcre2_match_data_16 * , uint32_t , size_t * )` |
| [`text\regex\pcre2_substring_length_bynumber_32`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) | `extern int pcre2_substring_length_bynumber_32 ( pcre2_match_data_32 * , uint32_t , size_t * )` |
| [`text\regex\pcre2_substring_length_bynumber_8`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) | `extern int pcre2_substring_length_bynumber_8 ( pcre2_match_data_8 * , uint32_t , size_t * )` |
| [`text\regex\pcre2_substring_list_free_16`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) | `extern void pcre2_substring_list_free_16 ( PCRE2_UCHAR16 * * )` |
| [`text\regex\pcre2_substring_list_free_32`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) | `extern void pcre2_substring_list_free_32 ( PCRE2_UCHAR32 * * )` |
| [`text\regex\pcre2_substring_list_free_8`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) | `extern void pcre2_substring_list_free_8 ( PCRE2_UCHAR8 * * )` |
| [`text\regex\pcre2_substring_list_get_16`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) | `extern int pcre2_substring_list_get_16 ( pcre2_match_data_16 * , PCRE2_UCHAR16 * * * , size_t * * )` |
| [`text\regex\pcre2_substring_list_get_32`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) | `extern int pcre2_substring_list_get_32 ( pcre2_match_data_32 * , PCRE2_UCHAR32 * * * , size_t * * )` |
| [`text\regex\pcre2_substring_list_get_8`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) | `extern int pcre2_substring_list_get_8 ( pcre2_match_data_8 * , PCRE2_UCHAR8 * * * , size_t * * )` |
| [`text\regex\pcre2_substring_nametable_scan_16`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) | `extern int pcre2_substring_nametable_scan_16 ( const pcre2_code_16 * , PCRE2_SPTR16 , PCRE2_SPTR16 * , PCRE2_SPTR16 * )` |
| [`text\regex\pcre2_substring_nametable_scan_32`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) | `extern int pcre2_substring_nametable_scan_32 ( const pcre2_code_32 * , PCRE2_SPTR32 , PCRE2_SPTR32 * , PCRE2_SPTR32 * )` |
| [`text\regex\pcre2_substring_nametable_scan_8`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) | `extern int pcre2_substring_nametable_scan_8 ( const pcre2_code_8 * , PCRE2_SPTR8 , PCRE2_SPTR8 * , PCRE2_SPTR8 * )` |
| [`text\regex\pcre2_substring_number_from_name_16`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026) | `extern int pcre2_substring_number_from_name_16 ( const pcre2_code_16 * , PCRE2_SPTR16 )` |
| [`text\regex\pcre2_substring_number_from_name_32`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030) | `extern int pcre2_substring_number_from_name_32 ( const pcre2_code_32 * , PCRE2_SPTR32 )` |
| [`text\regex\pcre2_substring_number_from_name_8`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022) | `extern int pcre2_substring_number_from_name_8 ( const pcre2_code_8 * , PCRE2_SPTR8 )` |

#### `pcre2/src/pcre2posix.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`text\regex\pcre2_regcomp`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2posix.h#L159) | `PCRE2POSIX_EXP_DECL int PCRE2_CALL_CONVENTION pcre2_regcomp ( regex_t * , const char * , int )` |
| [`text\regex\pcre2_regerror`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2posix.h#L162) | `PCRE2POSIX_EXP_DECL size_t PCRE2_CALL_CONVENTION pcre2_regerror ( int , const regex_t * , char * , size_t )` |
| [`text\regex\pcre2_regexec`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2posix.h#L160) | `PCRE2POSIX_EXP_DECL int PCRE2_CALL_CONVENTION pcre2_regexec ( const regex_t * , const char * , size_t , regmatch_t * , int )` |
| [`text\regex\pcre2_regfree`](../../third_party/lmx_c99_compact/vendor/pcre2/src/pcre2posix.h#L163) | `PCRE2POSIX_EXP_DECL void PCRE2_CALL_CONVENTION pcre2_regfree ( regex_t * )` |

[Все группы операторов](../operators.ru.md)
