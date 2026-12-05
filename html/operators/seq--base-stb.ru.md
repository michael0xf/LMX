# stb

[Все группы операторов](../operators.ru.md) · [Последовательности](seq.ru.md)

Группа: `seq`.

<a id="library-base-stb"></a>
## stb

Утилиты для изображений, текста, геометрии и вспомогательных задач с отдельными макросами реализации. Адаптер следует правилам реализации и владения своего заголовка.

[Справка библиотеки](../../docs/core_catalog/bindings/base_stb.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/base_stb.lm3) · [Каталог операций](../../docs/core_catalog/catalog/base_stb.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`seq\stbds_arrfreef`](../../third_party/lmx_c99_compact/vendor/stb/stb_ds.h#L535) | `extern void stbds_arrfreef ( void * a )` |
| [`seq\stbds_arrgrowf`](../../third_party/lmx_c99_compact/vendor/stb/stb_ds.h#L534) | `extern void * stbds_arrgrowf ( void * a , size_t elemsize , size_t addlen , size_t min_cap )` |
| [`seq\stbds_hash_bytes`](../../third_party/lmx_c99_compact/vendor/stb/stb_ds.h#L518) | `extern size_t stbds_hash_bytes ( void * p , size_t len , size_t seed )` |
| [`seq\stbds_hash_string`](../../third_party/lmx_c99_compact/vendor/stb/stb_ds.h#L519) | `extern size_t stbds_hash_string ( char * str , size_t seed )` |
| [`seq\stbds_hmdel_key`](../../third_party/lmx_c99_compact/vendor/stb/stb_ds.h#L541) | `extern void * stbds_hmdel_key ( void * a , size_t elemsize , const void * key , size_t keysize , size_t keyoffset , int mode )` |
| [`seq\stbds_hmfree_func`](../../third_party/lmx_c99_compact/vendor/stb/stb_ds.h#L536) | `extern void stbds_hmfree_func ( void * p , size_t elemsize )` |
| [`seq\stbds_hmget_key`](../../third_party/lmx_c99_compact/vendor/stb/stb_ds.h#L537) | `extern void * stbds_hmget_key ( void * a , size_t elemsize , const void * key , size_t keysize , int mode )` |
| [`seq\stbds_hmget_key_ts`](../../third_party/lmx_c99_compact/vendor/stb/stb_ds.h#L538) | `extern void * stbds_hmget_key_ts ( void * a , size_t elemsize , const void * key , size_t keysize , ptrdiff_t * temp , int mode )` |
| [`seq\stbds_hminit_impl`](../../third_party/lmx_c99_compact/vendor/stb/stb_ds.h#L543) | `extern void * stbds_hminit_impl ( void * a , size_t elemsize )` |
| [`seq\stbds_hmput_default`](../../third_party/lmx_c99_compact/vendor/stb/stb_ds.h#L539) | `extern void * stbds_hmput_default ( void * a , size_t elemsize )` |
| [`seq\stbds_hmput_key`](../../third_party/lmx_c99_compact/vendor/stb/stb_ds.h#L540) | `extern void * stbds_hmput_key ( void * a , size_t elemsize , const void * key , size_t keysize , int mode )` |
| [`seq\stbds_rand_seed`](../../third_party/lmx_c99_compact/vendor/stb/stb_ds.h#L515) | `extern void stbds_rand_seed ( size_t seed )` |
| [`seq\stbds_shmode_func`](../../third_party/lmx_c99_compact/vendor/stb/stb_ds.h#L542) | `extern void * stbds_shmode_func ( size_t elemsize , int mode )` |
| [`seq\stbds_stralloc`](../../third_party/lmx_c99_compact/vendor/stb/stb_ds.h#L523) | `extern char * stbds_stralloc ( stbds_string_arena * a , char * str )` |
| [`seq\stbds_strreset`](../../third_party/lmx_c99_compact/vendor/stb/stb_ds.h#L524) | `extern void stbds_strreset ( stbds_string_arena * a )` |
| [`seq\stbds_unit_tests`](../../third_party/lmx_c99_compact/vendor/stb/stb_ds.h#L527) | `extern void stbds_unit_tests ( void )` |

[Все группы операторов](../operators.ru.md) · [Последовательности](seq.ru.md)
