# Sizes, memory and container operations

Sizes, memory and container operations — the klib, stb and STC libraries.

[All operator groups](../operators.en.md) · [Sequences](seq.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `seq`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| klib | [Help](../../docs/core_catalog/bindings/base_klib.help.lmx) | [Adapters](../../docs/core_catalog/bindings/seq.lm2#L2513) | Containers, hash tables, strings, sorting and numerical utilities. |
| stb | [Help](../../docs/core_catalog/bindings/base_stb.help.lmx) | [Adapters](../../docs/core_catalog/bindings/seq.lm2#L5929) | Image loading and processing, fonts, geometry and utility containers. |
| STC | [Help](../../docs/core_catalog/bindings/base_stc.help.lmx) | [Adapters](../../docs/core_catalog/bindings/seq.lm2#L6253) | Typed containers, strings, views and regular expressions. |

<a id="purpose-utilities"></a>
## Sizes, memory and container operations

Support families serve dynamic arrays, bit sets, BGZF streams and coroutines. Nearby mathematical functions take their own numeric arguments rather than modify a container.

### BGZF streams

| Arguments | Meaning and use |
| --- | --- |
| `fp`, `mode`, `data`, `length`, `fd`, `fn`, `path`, `size` | A BGZF stream, bytes and chunk length; delim selects a line boundary. Pos/whence identifies a virtual position in the compressed stream. |

- [`seq\bgzf_check_EOF`](../../docs/core_catalog/bindings/seq.lm2#L3436) — Check if the BGZF end-of-file (EOF) marker is present
- [`seq\bgzf_close`](../../docs/core_catalog/bindings/seq.lm2#L3441) — Close the BGZF and free all associated resources.
- [`seq\bgzf_dopen`](../../docs/core_catalog/bindings/seq.lm2#L2613) — Open an existing file descriptor for reading or writing.
- [`seq\bgzf_flush`](../../docs/core_catalog/bindings/seq.lm2#L3446) — Write the data in the buffer to the file.
- [`seq\bgzf_flush_try`](../../docs/core_catalog/bindings/seq.lm2#L2994) — Flush the file if the remaining buffer size is smaller than _size_
- [`seq\bgzf_getc`](../../docs/core_catalog/bindings/seq.lm2#L3451) — Read one byte from a BGZF file.
- [`seq\bgzf_getline`](../../docs/core_catalog/bindings/seq.lm2#L2873) — Read one line from a BGZF file.
- [`seq\bgzf_is_bgzf`](../../docs/core_catalog/bindings/seq.lm2#L3415) — Check if a file is in the BGZF format
- [`seq\bgzf_open`](../../docs/core_catalog/bindings/seq.lm2#L3803) — Open the specified file for reading or writing.
- [`seq\bgzf_read`](../../docs/core_catalog/bindings/seq.lm2#L3144) — Read up to _length_ bytes from the file storing into _data_.
- [`seq\bgzf_read_block`](../../docs/core_catalog/bindings/seq.lm2#L3456) — Read the next BGZF block.
- [`seq\bgzf_seek`](../../docs/core_catalog/bindings/seq.lm2#L2772) — Set the file to read from the location specified by _pos_.
- [`seq\bgzf_write`](../../docs/core_catalog/bindings/seq.lm2#L3149) — Write _length_ bytes from _data_ to the file.

### Container sizes and memory

| Arguments | Meaning and use |
| --- | --- |
| `a` | The selected family’s container: array, table, queue, list or brigade. Indices and operations refer to that instance. |
| `a`, `elemsize`, `key`, `keysize`, `str`, `keyoffset`, `addlen`, `min_cap` | Element size, key and its offset within a record, or string ranges. Addlen/min_cap sets growth and minimum container capacity. |

- [`seq\c_next_pow2`](../../docs/core_catalog/bindings/seq.lm2#L6968)
- [`seq\c_popcount`](../../docs/core_catalog/bindings/seq.lm2#L6989)
- [`seq\c_strnstrn`](../../docs/core_catalog/bindings/seq.lm2#L6727)
- [`seq\stbds_arrfreef`](../../docs/core_catalog/bindings/seq.lm2#L6075)
- [`seq\stbds_arrgrowf`](../../docs/core_catalog/bindings/seq.lm2#L6042)
- [`seq\stbds_hmdel_key`](../../docs/core_catalog/bindings/seq.lm2#L6015)
- [`seq\stbds_hmfree_func`](../../docs/core_catalog/bindings/seq.lm2#L5952)
- [`seq\stbds_hmget_key`](../../docs/core_catalog/bindings/seq.lm2#L5994)
- [`seq\stbds_hmget_key_ts`](../../docs/core_catalog/bindings/seq.lm2#L5979)
- [`seq\stbds_hminit_impl`](../../docs/core_catalog/bindings/seq.lm2#L5936)
- [`seq\stbds_hmput_default`](../../docs/core_catalog/bindings/seq.lm2#L5941)
- [`seq\stbds_hmput_key`](../../docs/core_catalog/bindings/seq.lm2#L5999)
- [`seq\stbds_shmode_func`](../../docs/core_catalog/bindings/seq.lm2#L6054)
- [`seq\stbds_stralloc`](../../docs/core_catalog/bindings/seq.lm2#L6091)
- [`seq\stbds_strreset`](../../docs/core_catalog/bindings/seq.lm2#L6080)
- [`seq\stbds_unit_tests`](../../docs/core_catalog/bindings/seq.lm2#L6064)

### Bit sets

| Arguments | Meaning and use |
| --- | --- |
| `self` | The selected family’s container: array, table, queue, list or brigade. Indices and operations refer to that instance. |
| `self`, `other`, `size`, `value`, `pattern` | A bit set, another set for an operation, bit count and fill value/bit pattern. |

- [`seq\cbits_clone`](../../docs/core_catalog/bindings/seq.lm2#L7000)
- [`seq\cbits_copy`](../../docs/core_catalog/bindings/seq.lm2#L7295)
- [`seq\cbits_drop`](../../docs/core_catalog/bindings/seq.lm2#L7234)
- [`seq\cbits_move`](../../docs/core_catalog/bindings/seq.lm2#L7239)
- [`seq\cbits_resize`](../../docs/core_catalog/bindings/seq.lm2#L6700)
- [`seq\cbits_size`](../../docs/core_catalog/bindings/seq.lm2#L7244)
- [`seq\cbits_take`](../../docs/core_catalog/bindings/seq.lm2#L6739)
- [`seq\cbits_with_pattern`](../../docs/core_catalog/bindings/seq.lm2#L6979)
- [`seq\cbits_with_size`](../../docs/core_catalog/bindings/seq.lm2#L6300)

### Coroutines, time and waiting

| Arguments | Meaning and use |
| --- | --- |
| `tm`, `sec`, `arg1`, `co` | Coroutine/timer state and interval in seconds. In Sleep, arg1 specifies milliseconds; in GetSystemTimeAsFileTime it is FILETIME output storage. |

- [`seq\GetSystemTimeAsFileTime`](../../docs/core_catalog/bindings/seq.lm2#L7108)
- [`seq\Sleep`](../../docs/core_catalog/bindings/seq.lm2#L7429)
- [`seq\cco_restart_timer`](../../docs/core_catalog/bindings/seq.lm2#L7325)
- [`seq\cco_sleep_sec`](../../docs/core_catalog/bindings/seq.lm2#L6264)
- [`seq\cco_start_timer_sec`](../../docs/core_catalog/bindings/seq.lm2#L6621)
- [`seq\cco_taskrunner`](../../docs/core_catalog/bindings/seq.lm2#L7118)
- [`seq\cco_time`](../../docs/core_catalog/bindings/seq.lm2#L6942)
- [`seq\cco_timer_elapsed_sec`](../../docs/core_catalog/bindings/seq.lm2#L7330)
- [`seq\cco_timer_expired`](../../docs/core_catalog/bindings/seq.lm2#L7335)
- [`seq\cco_timer_remaining_sec`](../../docs/core_catalog/bindings/seq.lm2#L7340)

### Mathematical and statistical helpers

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b` | The selected family’s container: array, table, queue, list or brigade. Indices and operations refer to that instance. |
| `n`, `x`, `k`, `func`, `size`, `data`, `a`, `b` | Numeric inputs, data size and required accuracy. Func/data supplies the function and its state; xmin receives the located minimum. |
| `km`, `kba`, `text`, `argv`, `fp`, `ptr`, `fd`, `mode` | An allocator/data object, file source or support-parser arguments; suffix_array and n_threads specify the corresponding algorithm’s output index and worker count. |

- [`seq\coption_get`](../../docs/core_catalog/bindings/seq.lm2#L6648)
- [`seq\coption_init`](../../docs/core_catalog/bindings/seq.lm2#L6947)
- [`seq\coption_permute_`](../../docs/core_catalog/bindings/seq.lm2#L6313)
- [`seq\kba_alloc`](../../docs/core_catalog/bindings/seq.lm2#L3271) — Allocate memory from a blocked arena
- [`seq\kba_capacity`](../../docs/core_catalog/bindings/seq.lm2#L3384) — Get the capacity in byte
- [`seq\kba_destroy`](../../docs/core_catalog/bindings/seq.lm2#L3594) — Destroy a blocked arena
- [`seq\kba_init`](../../docs/core_catalog/bindings/seq.lm2#L3925) — Initialize a blocked arena
- [`seq\kba_restore`](../../docs/core_catalog/bindings/seq.lm2#L3599) — Restore the state (effectively free all memory allocated after the pairing save)
- [`seq\kba_save`](../../docs/core_catalog/bindings/seq.lm2#L3604)
- [`seq\kcalloc`](../../docs/core_catalog/bindings/seq.lm2#L3246)
- [`seq\kclose`](../../docs/core_catalog/bindings/seq.lm2#L3471)
- [`seq\ketopt`](../../docs/core_catalog/bindings/seq.lm2#L2860) — Parse command-line options and arguments
- [`seq\ketopt_permute`](../../docs/core_catalog/bindings/seq.lm2#L2747)
- [`seq\kf_betai`](../../docs/core_catalog/bindings/seq.lm2#L3947)
- [`seq\kf_erfc`](../../docs/core_catalog/bindings/seq.lm2#L3962)
- [`seq\kf_gammaq`](../../docs/core_catalog/bindings/seq.lm2#L3956)
- [`seq\kf_lgamma`](../../docs/core_catalog/bindings/seq.lm2#L3968)
- [`seq\kfree`](../../docs/core_catalog/bindings/seq.lm2#L3692)
- [`seq\km_destroy`](../../docs/core_catalog/bindings/seq.lm2#L3676)
- [`seq\km_init`](../../docs/core_catalog/bindings/seq.lm2#L3305)
- [`seq\km_init2`](../../docs/core_catalog/bindings/seq.lm2#L3222)
- [`seq\km_stat`](../../docs/core_catalog/bindings/seq.lm2#L3363)
- [`seq\km_stat_print`](../../docs/core_catalog/bindings/seq.lm2#L3681)
- [`seq\kmalloc`](../../docs/core_catalog/bindings/seq.lm2#L3211)
- [`seq\kmin_brent`](../../docs/core_catalog/bindings/seq.lm2#L2717)
- [`seq\kmin_hj`](../../docs/core_catalog/bindings/seq.lm2#L2734)
- [`seq\kn_format`](../../docs/core_catalog/bindings/seq.lm2#L2885)
- [`seq\kn_parse`](../../docs/core_catalog/bindings/seq.lm2#L3770)
- [`seq\knet_close`](../../docs/core_catalog/bindings/seq.lm2#L3461)
- [`seq\knet_dopen`](../../docs/core_catalog/bindings/seq.lm2#L2618)
- [`seq\knet_open`](../../docs/core_catalog/bindings/seq.lm2#L3426)
- [`seq\knet_read`](../../docs/core_catalog/bindings/seq.lm2#L3132)
- [`seq\knet_seek`](../../docs/core_catalog/bindings/seq.lm2#L2760)
- [`seq\knet_win32_destroy`](../../docs/core_catalog/bindings/seq.lm2#L3310)
- [`seq\knet_win32_init`](../../docs/core_catalog/bindings/seq.lm2#L3315)
- [`seq\kopen`](../../docs/core_catalog/bindings/seq.lm2#L3405)
- [`seq\kr_jump_r`](../../docs/core_catalog/bindings/seq.lm2#L3818)
- [`seq\kr_splitmix64`](../../docs/core_catalog/bindings/seq.lm2#L3904)
- [`seq\krealloc`](../../docs/core_catalog/bindings/seq.lm2#L3187)
- [`seq\krelocate`](../../docs/core_catalog/bindings/seq.lm2#L3175)
- [`seq\ksa_bwt`](../../docs/core_catalog/bindings/seq.lm2#L2844)
- [`seq\ksa_bwt64`](../../docs/core_catalog/bindings/seq.lm2#L2784)
- [`seq\ksa_sa`](../../docs/core_catalog/bindings/seq.lm2#L3074)
- [`seq\ksa_sa64`](../../docs/core_catalog/bindings/seq.lm2#L3060)
- [`seq\kt_for`](../../docs/core_catalog/bindings/seq.lm2#L2580)
- [`seq\kt_pipeline`](../../docs/core_catalog/bindings/seq.lm2#L2566)

<a id="example-capi_1d8797c65cb29796"></a>
#### Example: `seq\kf_erfc`

Evaluate the complementary error function at zero.

```lmx
Examples:
    usage:
        double: x 0.0
        return: double
        run:
            return: seq\kf_erfc(x := x)
```

The example check expects: `1.0`.

[LMX example](../../docs/core_catalog/bindings/base_klib.help.lmx#L41) · [LMX test](../../docs/core_catalog/bindings/base_klib.help.lmx#L55)

[All operator groups](../operators.en.md) · [Sequences](seq.en.md)
