# gb

[All operator groups](../operators.en.md) · [Sequences](seq.en.md)

Group: `seq`.

<a id="library-bundles-extra-gb"></a>
## gb

C utilities covering memory, strings, containers and platform services. Use the exact platform profile and each returned allocation owner.

[Library help](../../docs/core_catalog/bindings/bundles_extra_gb.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/bundles_extra_gb.lm3) · [Operation catalog](../../docs/core_catalog/catalog/bundles_extra_gb.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

| Operation | Reference and C signature |
| --- | --- |
| [`seq\gb_radix_sort_u16`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1331) | `extern void gb_radix_sort_u16 ( u16 * items , u16 * temp , isize count )` |
| [`seq\gb_radix_sort_u32`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1332) | `extern void gb_radix_sort_u32 ( u32 * items , u32 * temp , isize count )` |
| [`seq\gb_radix_sort_u64`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1333) | `extern void gb_radix_sort_u64 ( u64 * items , u64 * temp , isize count )` |
| [`seq\gb_radix_sort_u8`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1330) | `extern void gb_radix_sort_u8 ( u8 * items , u8 * temp , isize count )` |
| [`seq\gb_sort`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1324) | `GB_DEF void gb_sort ( void * base , isize count , isize size , gbCompareProc compare_proc )` |

[All operator groups](../operators.en.md) · [Sequences](seq.en.md)
