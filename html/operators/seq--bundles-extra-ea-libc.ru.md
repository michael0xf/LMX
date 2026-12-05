# Embedded Artistry libc

[Все группы операторов](../operators.ru.md) · [Последовательности](seq.ru.md)

Группа: `seq`.

<a id="library-bundles-extra-ea-libc"></a>
## Embedded Artistry libc

Переносимые libc-подобные операции в пространстве имён lmx_ea_, без конфликтов с libc системы. Операции памяти, потоков и форматирования сохраняют собственные правила владения.

[Справка библиотеки](../../docs/core_catalog/bindings/bundles_extra_ea_libc.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3) · [Каталог операций](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`seq\lmx_ea_bsearch`](../../third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L59) | `void * lmx_ea_bsearch ( const void * key , const void * base , size_t count , size_t size , int ( * compare ) ( const void * , const void * ) )` |
| [`seq\lmx_ea_heapsort`](../../third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L62) | `int lmx_ea_heapsort ( void * base , size_t count , size_t size , int ( * compare ) ( const void * , const void * ) )` |
| [`seq\lmx_ea_heapsort_r`](../../third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L63) | `int lmx_ea_heapsort_r ( void * base , size_t count , size_t size , void * context , int ( * compare ) ( void * , const void * , const void * ) )` |
| [`seq\lmx_ea_qsort`](../../third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L60) | `void lmx_ea_qsort ( void * base , size_t count , size_t size , int ( * compare ) ( const void * , const void * ) )` |
| [`seq\lmx_ea_qsort_r`](../../third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L61) | `void lmx_ea_qsort_r ( void * base , size_t count , size_t size , void * context , int ( * compare ) ( void * , const void * , const void * ) )` |

[Все группы операторов](../operators.ru.md) · [Последовательности](seq.ru.md)
