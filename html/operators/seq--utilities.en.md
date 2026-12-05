# Sizes, memory and container operations

Sizes, memory and container operations — the klib, stb and STC libraries.

[All operator groups](../operators.en.md) · [Sequences](seq.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `seq`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| klib | [Help](../../docs/core_catalog/bindings/base_klib.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_klib.lm3) | Containers, hash tables, strings, sorting and numerical utilities. |
| stb | [Help](../../docs/core_catalog/bindings/base_stb.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_stb.lm3) | Image loading and processing, fonts, geometry and utility containers. |
| STC | [Help](../../docs/core_catalog/bindings/base_stc.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_stc.lm3) | Typed containers, strings, views and regular expressions. |

<a id="purpose-utilities"></a>
## Sizes, memory and container operations

Support families serve dynamic arrays, bit sets, BGZF streams and coroutines. Nearby mathematical functions take their own numeric arguments rather than modify a container.

### BGZF streams

| Arguments | Meaning and use |
| --- | --- |
| `fp`, `mode`, `data`, `length`, `fd`, `fn`, `path`, `size` | A BGZF stream, bytes and chunk length; delim selects a line boundary. Pos/whence identifies a virtual position in the compressed stream. |

- [`seq\bgzf_check_EOF`](../../docs/core_catalog/bindings/base_klib.lm3#L1346) — Check if the BGZF end-of-file (EOF) marker is present
- [`seq\bgzf_close`](../../docs/core_catalog/bindings/base_klib.lm3#L1358) — Close the BGZF and free all associated resources.
- [`seq\bgzf_dopen`](../../docs/core_catalog/bindings/base_klib.lm3#L1370) — Open an existing file descriptor for reading or writing.
- [`seq\bgzf_flush`](../../docs/core_catalog/bindings/base_klib.lm3#L1383) — Write the data in the buffer to the file.
- [`seq\bgzf_flush_try`](../../docs/core_catalog/bindings/base_klib.lm3#L1395) — Flush the file if the remaining buffer size is smaller than _size_
- [`seq\bgzf_getc`](../../docs/core_catalog/bindings/base_klib.lm3#L1408) — Read one byte from a BGZF file.
- [`seq\bgzf_getline`](../../docs/core_catalog/bindings/base_klib.lm3#L1420) — Read one line from a BGZF file.
- [`seq\bgzf_is_bgzf`](../../docs/core_catalog/bindings/base_klib.lm3#L1434) — Check if a file is in the BGZF format
- [`seq\bgzf_open`](../../docs/core_catalog/bindings/base_klib.lm3#L1446) — Open the specified file for reading or writing.
- [`seq\bgzf_read`](../../docs/core_catalog/bindings/base_klib.lm3#L1459) — Read up to _length_ bytes from the file storing into _data_.
- [`seq\bgzf_read_block`](../../docs/core_catalog/bindings/base_klib.lm3#L1473) — Read the next BGZF block.
- [`seq\bgzf_seek`](../../docs/core_catalog/bindings/base_klib.lm3#L1485) — Set the file to read from the location specified by _pos_.
- [`seq\bgzf_write`](../../docs/core_catalog/bindings/base_klib.lm3#L1512) — Write _length_ bytes from _data_ to the file.

### Container sizes and memory

| Arguments | Meaning and use |
| --- | --- |
| `a` | The selected family’s container: array, table, queue, list or brigade. Indices and operations refer to that instance. |
| `a`, `elemsize`, `key`, `keysize`, `str`, `keyoffset`, `addlen`, `min_cap` | Element size, key and its offset within a record, or string ranges. Addlen/min_cap sets growth and minimum container capacity. |

- [`seq\c_next_pow2`](../../docs/core_catalog/bindings/base_stc.lm3#L1328)
- [`seq\c_popcount`](../../docs/core_catalog/bindings/base_stc.lm3#L1340)
- [`seq\c_strnstrn`](../../docs/core_catalog/bindings/base_stc.lm3#L1352)
- [`seq\stbds_arrfreef`](../../docs/core_catalog/bindings/base_stb.lm3#L3064)
- [`seq\stbds_arrgrowf`](../../docs/core_catalog/bindings/base_stb.lm3#L3076)
- [`seq\stbds_hmdel_key`](../../docs/core_catalog/bindings/base_stb.lm3#L3118)
- [`seq\stbds_hmfree_func`](../../docs/core_catalog/bindings/base_stb.lm3#L3135)
- [`seq\stbds_hmget_key`](../../docs/core_catalog/bindings/base_stb.lm3#L3148)
- [`seq\stbds_hmget_key_ts`](../../docs/core_catalog/bindings/base_stb.lm3#L3164)
- [`seq\stbds_hminit_impl`](../../docs/core_catalog/bindings/base_stb.lm3#L3181)
- [`seq\stbds_hmput_default`](../../docs/core_catalog/bindings/base_stb.lm3#L3194)
- [`seq\stbds_hmput_key`](../../docs/core_catalog/bindings/base_stb.lm3#L3207)
- [`seq\stbds_shmode_func`](../../docs/core_catalog/bindings/base_stb.lm3#L3235)
- [`seq\stbds_stralloc`](../../docs/core_catalog/bindings/base_stb.lm3#L3248)
- [`seq\stbds_strreset`](../../docs/core_catalog/bindings/base_stb.lm3#L3261)
- [`seq\stbds_unit_tests`](../../docs/core_catalog/bindings/base_stb.lm3#L3273)

### Bit sets

| Arguments | Meaning and use |
| --- | --- |
| `self` | The selected family’s container: array, table, queue, list or brigade. Indices and operations refer to that instance. |
| `self`, `other`, `size`, `value`, `pattern` | A bit set, another set for an operation, bit count and fill value/bit pattern. |

- [`seq\cbits_clone`](../../docs/core_catalog/bindings/base_stc.lm3#L1367)
- [`seq\cbits_copy`](../../docs/core_catalog/bindings/base_stc.lm3#L1379)
- [`seq\cbits_drop`](../../docs/core_catalog/bindings/base_stc.lm3#L1392)
- [`seq\cbits_move`](../../docs/core_catalog/bindings/base_stc.lm3#L1404)
- [`seq\cbits_resize`](../../docs/core_catalog/bindings/base_stc.lm3#L1416)
- [`seq\cbits_size`](../../docs/core_catalog/bindings/base_stc.lm3#L1456)
- [`seq\cbits_take`](../../docs/core_catalog/bindings/base_stc.lm3#L1468)
- [`seq\cbits_with_pattern`](../../docs/core_catalog/bindings/base_stc.lm3#L1481)
- [`seq\cbits_with_size`](../../docs/core_catalog/bindings/base_stc.lm3#L1494)

### Coroutines, time and waiting

| Arguments | Meaning and use |
| --- | --- |
| `tm`, `sec`, `arg1`, `co` | Coroutine/timer state and interval in seconds. In Sleep, arg1 specifies milliseconds; in GetSystemTimeAsFileTime it is FILETIME output storage. |

- [`seq\GetSystemTimeAsFileTime`](../../docs/core_catalog/bindings/base_stc.lm3#L1266)
- [`seq\Sleep`](../../docs/core_catalog/bindings/base_stc.lm3#L1278)
- [`seq\cco_restart_timer`](../../docs/core_catalog/bindings/base_stc.lm3#L1519)
- [`seq\cco_sleep_sec`](../../docs/core_catalog/bindings/base_stc.lm3#L1531)
- [`seq\cco_start_timer_sec`](../../docs/core_catalog/bindings/base_stc.lm3#L1543)
- [`seq\cco_taskrunner`](../../docs/core_catalog/bindings/base_stc.lm3#L1556)
- [`seq\cco_time`](../../docs/core_catalog/bindings/base_stc.lm3#L1568)
- [`seq\cco_timer_elapsed_sec`](../../docs/core_catalog/bindings/base_stc.lm3#L1579)
- [`seq\cco_timer_expired`](../../docs/core_catalog/bindings/base_stc.lm3#L1591)
- [`seq\cco_timer_remaining_sec`](../../docs/core_catalog/bindings/base_stc.lm3#L1603)

### Mathematical and statistical helpers

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b` | The selected family’s container: array, table, queue, list or brigade. Indices and operations refer to that instance. |
| `n`, `x`, `k`, `func`, `size`, `data`, `a`, `b` | Numeric inputs, data size and required accuracy. Func/data supplies the function and its state; xmin receives the located minimum. |
| `km`, `kba`, `text`, `argv`, `fp`, `ptr`, `fd`, `mode` | An allocator/data object, file source or support-parser arguments; suffix_array and n_threads specify the corresponding algorithm’s output index and worker count. |

- [`seq\coption_get`](../../docs/core_catalog/bindings/base_stc.lm3#L1615)
- [`seq\coption_init`](../../docs/core_catalog/bindings/base_stc.lm3#L1631)
- [`seq\coption_permute_`](../../docs/core_catalog/bindings/base_stc.lm3#L1642)
- [`seq\kba_alloc`](../../docs/core_catalog/bindings/base_klib.lm3#L1771) — Allocate memory from a blocked arena
- [`seq\kba_capacity`](../../docs/core_catalog/bindings/base_klib.lm3#L1785) — Get the capacity in byte
- [`seq\kba_destroy`](../../docs/core_catalog/bindings/base_klib.lm3#L1797) — Destroy a blocked arena
- [`seq\kba_init`](../../docs/core_catalog/bindings/base_klib.lm3#L1809) — Initialize a blocked arena
- [`seq\kba_restore`](../../docs/core_catalog/bindings/base_klib.lm3#L1821) — Restore the state (effectively free all memory allocated after the pairing save)
- [`seq\kba_save`](../../docs/core_catalog/bindings/base_klib.lm3#L1833)
- [`seq\kcalloc`](../../docs/core_catalog/bindings/base_klib.lm3#L1870)
- [`seq\kclose`](../../docs/core_catalog/bindings/base_klib.lm3#L1884)
- [`seq\ketopt`](../../docs/core_catalog/bindings/base_klib.lm3#L2119) — Parse command-line options and arguments
- [`seq\ketopt_permute`](../../docs/core_catalog/bindings/base_klib.lm3#L2136)
- [`seq\kf_betai`](../../docs/core_catalog/bindings/base_klib.lm3#L1289)
- [`seq\kf_erfc`](../../docs/core_catalog/bindings/base_klib.lm3#L1299)
- [`seq\kf_gammaq`](../../docs/core_catalog/bindings/base_klib.lm3#L1316)
- [`seq\kf_lgamma`](../../docs/core_catalog/bindings/base_klib.lm3#L1325)
- [`seq\kfree`](../../docs/core_catalog/bindings/base_klib.lm3#L2150)
- [`seq\km_destroy`](../../docs/core_catalog/bindings/base_klib.lm3#L2226)
- [`seq\km_init`](../../docs/core_catalog/bindings/base_klib.lm3#L2238)
- [`seq\km_init2`](../../docs/core_catalog/bindings/base_klib.lm3#L2249)
- [`seq\km_stat`](../../docs/core_catalog/bindings/base_klib.lm3#L2262)
- [`seq\km_stat_print`](../../docs/core_catalog/bindings/base_klib.lm3#L2275)
- [`seq\kmalloc`](../../docs/core_catalog/bindings/base_klib.lm3#L2287)
- [`seq\kmin_brent`](../../docs/core_catalog/bindings/base_klib.lm3#L2316)
- [`seq\kmin_hj`](../../docs/core_catalog/bindings/base_klib.lm3#L2333)
- [`seq\kn_format`](../../docs/core_catalog/bindings/base_klib.lm3#L2400)
- [`seq\kn_parse`](../../docs/core_catalog/bindings/base_klib.lm3#L2414)
- [`seq\knet_close`](../../docs/core_catalog/bindings/base_klib.lm3#L2428)
- [`seq\knet_dopen`](../../docs/core_catalog/bindings/base_klib.lm3#L2440)
- [`seq\knet_open`](../../docs/core_catalog/bindings/base_klib.lm3#L2453)
- [`seq\knet_read`](../../docs/core_catalog/bindings/base_klib.lm3#L2466)
- [`seq\knet_seek`](../../docs/core_catalog/bindings/base_klib.lm3#L2480)
- [`seq\knet_win32_destroy`](../../docs/core_catalog/bindings/base_klib.lm3#L2494)
- [`seq\knet_win32_init`](../../docs/core_catalog/bindings/base_klib.lm3#L2505)
- [`seq\kopen`](../../docs/core_catalog/bindings/base_klib.lm3#L2516)
- [`seq\kr_jump_r`](../../docs/core_catalog/bindings/base_klib.lm3#L2647)
- [`seq\kr_splitmix64`](../../docs/core_catalog/bindings/base_klib.lm3#L2671)
- [`seq\krealloc`](../../docs/core_catalog/bindings/base_klib.lm3#L2696)
- [`seq\krelocate`](../../docs/core_catalog/bindings/base_klib.lm3#L2710)
- [`seq\ksa_bwt`](../../docs/core_catalog/bindings/base_klib.lm3#L2773)
- [`seq\ksa_bwt64`](../../docs/core_catalog/bindings/base_klib.lm3#L2787)
- [`seq\ksa_sa`](../../docs/core_catalog/bindings/base_klib.lm3#L2801)
- [`seq\ksa_sa64`](../../docs/core_catalog/bindings/base_klib.lm3#L2816)
- [`seq\kt_for`](../../docs/core_catalog/bindings/base_klib.lm3#L2993)
- [`seq\kt_pipeline`](../../docs/core_catalog/bindings/base_klib.lm3#L3047)

<a id="example-capi_1d8797c65cb29796"></a>
#### Example: `seq\kf_erfc`

Evaluate the complementary error function at zero.

```lmx
Examples:
    usage:
        double: x 0.0
        return: double
        run:
            return: C99Direct_capi_1d8797c65cb29796\invoke(x := x)
```

The example check expects: `1.0`.

[LMX example](../../docs/core_catalog/bindings/base_klib.help.lmx#L39) · [LMX test](../../docs/core_catalog/bindings/base_klib.help.lmx#L53)

[All operator groups](../operators.en.md) · [Sequences](seq.en.md)
