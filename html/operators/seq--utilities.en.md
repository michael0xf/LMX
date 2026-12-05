# Sizes, memory and container operations

Sizes, memory and container operations — the klib, stb and STC libraries.

[All operator groups](../operators.en.md) · [Sequences](seq.en.md)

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

- `seq\bgzf_check_EOF` — Check if the BGZF end-of-file (EOF) marker is present
- `seq\bgzf_close` — Close the BGZF and free all associated resources.
- `seq\bgzf_dopen` — Open an existing file descriptor for reading or writing.
- `seq\bgzf_flush` — Write the data in the buffer to the file.
- `seq\bgzf_flush_try` — Flush the file if the remaining buffer size is smaller than _size_
- `seq\bgzf_getc` — Read one byte from a BGZF file.
- `seq\bgzf_getline` — Read one line from a BGZF file.
- `seq\bgzf_is_bgzf` — Check if a file is in the BGZF format
- `seq\bgzf_open` — Open the specified file for reading or writing.
- `seq\bgzf_read` — Read up to _length_ bytes from the file storing into _data_.
- `seq\bgzf_read_block` — Read the next BGZF block.
- `seq\bgzf_seek` — Set the file to read from the location specified by _pos_.
- `seq\bgzf_write` — Write _length_ bytes from _data_ to the file.

### Container sizes and memory

- `seq\c_next_pow2`
- `seq\c_popcount`
- `seq\c_strnstrn`
- `seq\stbds_arrfreef`
- `seq\stbds_arrgrowf`
- `seq\stbds_hmdel_key`
- `seq\stbds_hmfree_func`
- `seq\stbds_hmget_key`
- `seq\stbds_hmget_key_ts`
- `seq\stbds_hminit_impl`
- `seq\stbds_hmput_default`
- `seq\stbds_hmput_key`
- `seq\stbds_shmode_func`
- `seq\stbds_stralloc`
- `seq\stbds_strreset`
- `seq\stbds_unit_tests`

### Bit sets

- `seq\cbits_clone`
- `seq\cbits_copy`
- `seq\cbits_drop`
- `seq\cbits_move`
- `seq\cbits_resize`
- `seq\cbits_size`
- `seq\cbits_take`
- `seq\cbits_with_pattern`
- `seq\cbits_with_size`

### Coroutines, time and waiting

- `seq\GetSystemTimeAsFileTime`
- `seq\Sleep`
- `seq\cco_restart_timer`
- `seq\cco_sleep_sec`
- `seq\cco_start_timer_sec`
- `seq\cco_taskrunner`
- `seq\cco_time`
- `seq\cco_timer_elapsed_sec`
- `seq\cco_timer_expired`
- `seq\cco_timer_remaining_sec`

### Mathematical and statistical helpers

- `seq\coption_get`
- `seq\coption_init`
- `seq\coption_permute_`
- `seq\kba_alloc` — Allocate memory from a blocked arena
- `seq\kba_capacity` — Get the capacity in byte
- `seq\kba_destroy` — Destroy a blocked arena
- `seq\kba_init` — Initialize a blocked arena
- `seq\kba_restore` — Restore the state (effectively free all memory allocated after the pairing save)
- `seq\kba_save`
- `seq\kcalloc`
- `seq\kclose`
- `seq\ketopt` — Parse command-line options and arguments
- `seq\ketopt_permute`
- `seq\kf_betai`
- `seq\kf_erfc`
- `seq\kf_gammaq`
- `seq\kf_lgamma`
- `seq\kfree`
- `seq\km_destroy`
- `seq\km_init`
- `seq\km_init2`
- `seq\km_stat`
- `seq\km_stat_print`
- `seq\kmalloc`
- `seq\kmin_brent`
- `seq\kmin_hj`
- `seq\kn_format`
- `seq\kn_parse`
- `seq\knet_close`
- `seq\knet_dopen`
- `seq\knet_open`
- `seq\knet_read`
- `seq\knet_seek`
- `seq\knet_win32_destroy`
- `seq\knet_win32_init`
- `seq\kopen`
- `seq\kr_jump_r`
- `seq\kr_splitmix64`
- `seq\krealloc`
- `seq\krelocate`
- `seq\ksa_bwt`
- `seq\ksa_bwt64`
- `seq\ksa_sa`
- `seq\ksa_sa64`
- `seq\kt_for`
- `seq\kt_pipeline`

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
