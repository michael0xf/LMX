# gb

[Все группы операторов](../operators.ru.md) · [Последовательности](seq.ru.md)

Группа: `seq`.

<a id="library-bundles-extra-gb"></a>
## gb

C-утилиты памяти, строк, контейнеров и платформенных служб. Учитываются точный профиль платформы и владелец каждой выделенной области.

[Справка библиотеки](../../docs/core_catalog/bindings/bundles_extra_gb.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/bundles_extra_gb.lm3) · [Каталог операций](../../docs/core_catalog/catalog/bundles_extra_gb.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`seq\gb_radix_sort_u16`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1331) | `extern void gb_radix_sort_u16 ( u16 * items , u16 * temp , isize count )` |
| [`seq\gb_radix_sort_u32`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1332) | `extern void gb_radix_sort_u32 ( u32 * items , u32 * temp , isize count )` |
| [`seq\gb_radix_sort_u64`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1333) | `extern void gb_radix_sort_u64 ( u64 * items , u64 * temp , isize count )` |
| [`seq\gb_radix_sort_u8`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1330) | `extern void gb_radix_sort_u8 ( u8 * items , u8 * temp , isize count )` |
| [`seq\gb_sort`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1324) | `GB_DEF void gb_sort ( void * base , isize count , isize size , gbCompareProc compare_proc )` |

[Все группы операторов](../operators.ru.md) · [Последовательности](seq.ru.md)
