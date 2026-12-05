# Embedded Artistry libc

[All operator groups](../operators.en.md) · [Sequences](seq.en.md)

Group: `seq`.

<a id="library-bundles-extra-ea-libc"></a>
## Embedded Artistry libc

Portable libc-style helpers behind the lmx_ea_ namespace, avoiding collisions with host libc exports. Each allocation, stream and formatting helper retains its specific ownership contract.

[Library help](../../docs/core_catalog/bindings/bundles_extra_ea_libc.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3) · [Operation catalog](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

| Operation | Reference and C signature |
| --- | --- |
| [`seq\lmx_ea_bsearch`](../../third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L59) | `void * lmx_ea_bsearch ( const void * key , const void * base , size_t count , size_t size , int ( * compare ) ( const void * , const void * ) )` |
| [`seq\lmx_ea_heapsort`](../../third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L62) | `int lmx_ea_heapsort ( void * base , size_t count , size_t size , int ( * compare ) ( const void * , const void * ) )` |
| [`seq\lmx_ea_heapsort_r`](../../third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L63) | `int lmx_ea_heapsort_r ( void * base , size_t count , size_t size , void * context , int ( * compare ) ( void * , const void * , const void * ) )` |
| [`seq\lmx_ea_qsort`](../../third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L60) | `void lmx_ea_qsort ( void * base , size_t count , size_t size , int ( * compare ) ( const void * , const void * ) )` |
| [`seq\lmx_ea_qsort_r`](../../third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L61) | `void lmx_ea_qsort_r ( void * base , size_t count , size_t size , void * context , int ( * compare ) ( void * , const void * , const void * ) )` |

[All operator groups](../operators.en.md) · [Sequences](seq.en.md)
