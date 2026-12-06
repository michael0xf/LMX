# Sizes, memory and container operations

Sizes, memory and container operations — the klib, stb and STC libraries.

[All operator groups](../operators.en.md) · [Sequences](seq.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `seq`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| klib | [Help](../../docs/core_catalog/bindings/base_klib.help.lm2) | [Adapters](../../docs/core_catalog/bindings/seq.lm2#L2101) | Containers, hash tables, strings, sorting and numerical utilities. |
| stb | [Help](../../docs/core_catalog/bindings/base_stb.help.lm2) | [Adapters](../../docs/core_catalog/bindings/seq.lm2#L4679) | Image loading and processing, fonts, geometry and utility containers. |
| STC | [Help](../../docs/core_catalog/bindings/base_stc.help.lm2) | [Adapters](../../docs/core_catalog/bindings/seq.lm2#L4910) | Typed containers, strings, views and regular expressions. |

<a id="purpose-utilities"></a>
## Sizes, memory and container operations

Support families serve dynamic arrays, bit sets, BGZF streams and coroutines. Nearby mathematical functions take their own numeric arguments rather than modify a container.

### BGZF streams

| Arguments | Meaning and use |
| --- | --- |
| `fp`, `mode`, `data`, `length`, `fd`, `fn`, `path`, `size` | A BGZF stream, bytes and chunk length; delim selects a line boundary. Pos/whence identifies a virtual position in the compressed stream. |

- [`seq\bgzf_check_EOF`](../../docs/core_catalog/bindings/seq.lm2#L3632)

  Check if the BGZF end-of-file (EOF) marker is present

  **Result:** 1 if EOF is present; 0 if not or on I/O error

  **Call shape:**

  ```lm2
  seq\klib\bgzf_check_EOF(fp := input_fp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bgzf.h:137](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L137) · [bgzf.h:143](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L143)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_87da63c2c0b7a463).

- [`seq\bgzf_close`](../../docs/core_catalog/bindings/seq.lm2#L3639)

  Close the BGZF and free all associated resources.

  **Result:** 0 on success and -1 on error

  **Call shape:**

  ```lm2
  seq\klib\bgzf_close(fp := input_fp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bgzf.h:86](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L86) · [bgzf.h:92](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L92)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_f50ac6a22fbbccee).

- [`seq\bgzf_dopen`](../../docs/core_catalog/bindings/seq.lm2#L2907)

  Open an existing file descriptor for reading or writing.

  **Result:** BGZF file handler; 0 on error

  **Call shape:**

  ```lm2
  seq\klib\bgzf_dopen(fd := input_fd; mode := input_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bgzf.h:69](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L69) · [bgzf.h:77](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L77)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_485ef2424e2c4cf8).

- [`seq\bgzf_flush`](../../docs/core_catalog/bindings/seq.lm2#L3645)

  Write the data in the buffer to the file.

  **Call shape:**

  ```lm2
  seq\klib\bgzf_flush(fp := input_fp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bgzf.h:114](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L114) · [bgzf.h:117](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L117)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_ebd7fe240f351982).

- [`seq\bgzf_flush_try`](../../docs/core_catalog/bindings/seq.lm2#L3202)

  Flush the file if the remaining buffer size is smaller than _size_

  **Call shape:**

  ```lm2
  seq\klib\bgzf_flush_try(fp := input_fp; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bgzf.h:165](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L165) · [bgzf.h:168](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L168)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_56fe30f9a753d09e).

- [`seq\bgzf_getc`](../../docs/core_catalog/bindings/seq.lm2#L3652)

  Read one byte from a BGZF file. It is faster than bgzf_read()

  **Result:** byte read; -1 on end-of-file or error

  **Call shape:**

  ```lm2
  seq\klib\bgzf_getc(fp := input_fp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bgzf.h:170](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L170) · [bgzf.h:175](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L175)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_81ab0deea6128d3d).

- [`seq\bgzf_getline`](../../docs/core_catalog/bindings/seq.lm2#L3230)

  Read one line from a BGZF file. It is faster than bgzf_getc()

  **Result:** length of the string; 0 on end-of-file; negative on error

  **Call shape:**

  ```lm2
  seq\klib\bgzf_getline(fp := input_fp; delim := input_delim; str := input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bgzf.h:177](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L177) · [bgzf.h:185](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L185)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_349a1e80170a7bc3).

- [`seq\bgzf_is_bgzf`](../../docs/core_catalog/bindings/seq.lm2#L2154)

  Check if a file is in the BGZF format

  **Result:** 1 if _fn_ is BGZF; 0 if not or on I/O error

  **Call shape:**

  ```lm2
  seq\klib\bgzf_is_bgzf(fn := input_fn)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bgzf.h:145](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L145) · [bgzf.h:151](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L151)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_95c28d4ddeed065c).

- [`seq\bgzf_open`](../../docs/core_catalog/bindings/seq.lm2#L2175)

  Open the specified file for reading or writing.

  **Call shape:**

  ```lm2
  seq\klib\bgzf_open(path := input_path; mode := input_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bgzf.h:81](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L81) · [bgzf.h:84](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L84)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_d8853ded5ecc1cf0).

- [`seq\bgzf_read`](../../docs/core_catalog/bindings/seq.lm2#L3246)

  Read up to _length_ bytes from the file storing into _data_.

  **Result:** number of bytes actually read; 0 on end-of-file and -1 on error

  **Call shape:**

  ```lm2
  seq\klib\bgzf_read(fp := input_fp; data := input_data; length := input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bgzf.h:94](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L94) · [bgzf.h:102](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L102)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_82e5a7ae726769ca).

- [`seq\bgzf_read_block`](../../docs/core_catalog/bindings/seq.lm2#L3658)

  Read the next BGZF block.

  **Call shape:**

  ```lm2
  seq\klib\bgzf_read_block(fp := input_fp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bgzf.h:187](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L187) · [bgzf.h:190](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L190)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_787f4bf5c702b0f4).

- [`seq\bgzf_seek`](../../docs/core_catalog/bindings/seq.lm2#L3173)

  Set the file to read from the location specified by _pos_.

  **Result:** 0 on success and -1 on error

  **Call shape:**

  ```lm2
  seq\klib\bgzf_seek(fp := input_fp; pos := input_pos; whence := input_whence)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bgzf.h:127](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L127) · [bgzf.h:135](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L135)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_193863d0615ac20f).

- [`seq\bgzf_write`](../../docs/core_catalog/bindings/seq.lm2#L3189)

  Write _length_ bytes from _data_ to the file.

  **Result:** number of bytes actually written; -1 on error

  **Call shape:**

  ```lm2
  seq\klib\bgzf_write(fp := input_fp; data := input_data; length := input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bgzf.h:104](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L104) · [bgzf.h:112](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L112)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_bbe2962e08dbdaca).

### Container sizes and memory

| Arguments | Meaning and use |
| --- | --- |
| `a` | The selected family’s container: array, table, queue, list or brigade. Indices and operations refer to that instance. |
| `a`, `elemsize`, `key`, `keysize`, `str`, `keyoffset`, `addlen`, `min_cap` | Element size, key and its offset within a record, or string ranges. Addlen/min_cap sets growth and minimum container capacity. |

- [`seq\c_next_pow2`](../../docs/core_catalog/bindings/seq.lm2#L5030)

  get next power of two

  **Call shape:**

  ```lm2
  seq\stc\c_next_pow2(n := input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [common.h:284](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/common.h#L284) · [common.h:285](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/common.h#L285)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_0053192868758f75).

- [`seq\c_popcount`](../../docs/core_catalog/bindings/seq.lm2#L5299)

  Similar to boost::dynamic_bitset / std::bitset

  **Call shape:**

  ```lm2
  seq\stc\c_popcount(x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cbits.h:23](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cbits.h#L23) · [cbits.h:73](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cbits.h#L73)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_661e888bfe3d7e20).

- [`seq\c_strnstrn`](../../docs/core_catalog/bindings/seq.lm2#L5606)

  **Call shape:**

  ```lm2
  seq\stc\c_strnstrn(str := input_str; slen := input_slen; needle := input_needle; nlen := input_nlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [common.h:296](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/common.h#L296)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_1551b2ca9031f033).

- [`seq\stbds_arrfreef`](../../docs/core_catalog/bindings/seq.lm2#L4858)

  **Call shape:**

  ```lm2
  seq\stb\stbds_arrfreef(a := input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stb_ds.h:535](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L535)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_5af6aae7126dd558).

- [`seq\stbds_arrgrowf`](../../docs/core_catalog/bindings/seq.lm2#L4804)

  stbds_arr implementation

  **Call shape:**

  ```lm2
  seq\stb\stbds_arrgrowf(a := input_a; elemsize := input_elemsize; addlen := input_addlen; min_cap := input_min_cap)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stb_ds.h:812](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L812) · [stb_ds.h:534](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L534)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_1c35c966fdd19f62).

- [`seq\stbds_hmdel_key`](../../docs/core_catalog/bindings/seq.lm2#L4772)

  **Call shape:**

  ```lm2
  seq\stb\stbds_hmdel_key(a := input_a; elemsize := input_elemsize; key := input_key; keysize := input_keysize; keyoffset := input_keyoffset; mode := input_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stb_ds.h:541](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L541)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_54e384ec538dab20).

- [`seq\stbds_hmfree_func`](../../docs/core_catalog/bindings/seq.lm2#L4705)

  **Call shape:**

  ```lm2
  seq\stb\stbds_hmfree_func(p := input_p; elemsize := input_elemsize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stb_ds.h:536](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L536)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_e05defe3141c41e9).

- [`seq\stbds_hmget_key`](../../docs/core_catalog/bindings/seq.lm2#L4723)

  **Call shape:**

  ```lm2
  seq\stb\stbds_hmget_key(a := input_a; elemsize := input_elemsize; key := input_key; keysize := input_keysize; mode := input_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stb_ds.h:537](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L537)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_f794267d886a135f).

- [`seq\stbds_hmget_key_ts`](../../docs/core_catalog/bindings/seq.lm2#L4752)

  **Call shape:**

  ```lm2
  seq\stb\stbds_hmget_key_ts(a := input_a; elemsize := input_elemsize; key := input_key; keysize := input_keysize; temp := input_temp; mode := input_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stb_ds.h:538](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L538)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_5ddb6bd12218d75c).

- [`seq\stbds_hminit_impl`](../../docs/core_catalog/bindings/seq.lm2#L4689)

  **Call shape:**

  ```lm2
  seq\stb\stbds_hminit_impl(a := input_a; elemsize := input_elemsize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stb_ds.h:543](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L543)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_9d091ee7573457a6).

- [`seq\stbds_hmput_default`](../../docs/core_catalog/bindings/seq.lm2#L4695)

  **Call shape:**

  ```lm2
  seq\stb\stbds_hmput_default(a := input_a; elemsize := input_elemsize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stb_ds.h:539](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L539)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_1f2a5c9bca062d35).

- [`seq\stbds_hmput_key`](../../docs/core_catalog/bindings/seq.lm2#L4732)

  **Call shape:**

  ```lm2
  seq\stb\stbds_hmput_key(a := input_a; elemsize := input_elemsize; key := input_key; keysize := input_keysize; mode := input_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stb_ds.h:540](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L540)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_657ae7af41d95dd2).

- [`seq\stbds_shmode_func`](../../docs/core_catalog/bindings/seq.lm2#L4840)

  **Call shape:**

  ```lm2
  seq\stb\stbds_shmode_func(elemsize := input_elemsize; mode := input_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stb_ds.h:542](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L542)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_1c0923d7e39681fe).

- [`seq\stbds_stralloc`](../../docs/core_catalog/bindings/seq.lm2#L4816)

  **Call shape:**

  ```lm2
  seq\stb\stbds_stralloc(a := input_a; str := input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stb_ds.h:523](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L523)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_c0df1e39f82fde06).

- [`seq\stbds_strreset`](../../docs/core_catalog/bindings/seq.lm2#L4867)

  **Call shape:**

  ```lm2
  seq\stb\stbds_strreset(a := input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stb_ds.h:524](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L524)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_893096e1f030d522).

- [`seq\stbds_unit_tests`](../../docs/core_catalog/bindings/seq.lm2#L4849)

  have to #define STBDS_UNIT_TESTS to call this

  **Call shape:**

  ```lm2
  seq\stb\stbds_unit_tests()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [stb_ds.h:526](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L526) · [stb_ds.h:527](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L527)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_361fda3e73429a48).

### Bit sets

| Arguments | Meaning and use |
| --- | --- |
| `self` | The selected family’s container: array, table, queue, list or brigade. Indices and operations refer to that instance. |
| `self`, `other`, `size`, `value`, `pattern` | A bit set, another set for an operation, bit count and fill value/bit pattern. |

- [`seq\cbits_clone`](../../docs/core_catalog/bindings/seq.lm2#L4918)

  **Call shape:**

  ```lm2
  seq\stc\cbits_clone(other := input_other)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cbits.h:169](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cbits.h#L169)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_b7675553e296f0df).

- [`seq\cbits_copy`](../../docs/core_catalog/bindings/seq.lm2#L5975)

  **Call shape:**

  ```lm2
  seq\stc\cbits_copy(self := input_self; other := input_other)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cbits.h:175](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cbits.h#L175)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_1ae857ae22428f05).

- [`seq\cbits_drop`](../../docs/core_catalog/bindings/seq.lm2#L6230)

  **Call shape:**

  ```lm2
  seq\stc\cbits_drop(self := input_self)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cbits.h:158](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cbits.h#L158)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_44a79a73547eb73d).

- [`seq\cbits_move`](../../docs/core_catalog/bindings/seq.lm2#L6222)

  **Call shape:**

  ```lm2
  seq\stc\cbits_move(self := input_self)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cbits.h:203](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cbits.h#L203)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_f95f33144e9950e9).

- [`seq\cbits_resize`](../../docs/core_catalog/bindings/seq.lm2#L5989)

  **Call shape:**

  ```lm2
  seq\stc\cbits_resize(self := input_self; size := input_size; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cbits.h:184](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cbits.h#L184)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_689b62b5f0aafd67).

- [`seq\cbits_size`](../../docs/core_catalog/bindings/seq.lm2#L5040)

  **Call shape:**

  ```lm2
  seq\stc\cbits_size(self := input_self)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cbits.h:159](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cbits.h#L159)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_19dd638b323e7de6).

- [`seq\cbits_take`](../../docs/core_catalog/bindings/seq.lm2#L5952)

  **Call shape:**

  ```lm2
  seq\stc\cbits_take(self := input_self; other := input_other)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cbits.h:161](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cbits.h#L161)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_114a3aa02750057c).

- [`seq\cbits_with_pattern`](../../docs/core_catalog/bindings/seq.lm2#L5753)

  **Call shape:**

  ```lm2
  seq\stc\cbits_with_pattern(size := input_size; pattern := input_pattern)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cbits.h:215](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cbits.h#L215)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_35d64d94bfc95728).

- [`seq\cbits_with_size`](../../docs/core_catalog/bindings/seq.lm2#L5765)

  **Call shape:**

  ```lm2
  seq\stc\cbits_with_size(size := input_size; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cbits.h:209](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cbits.h#L209)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_ea60dd8195a9ff88).

### Coroutines, time and waiting

| Arguments | Meaning and use |
| --- | --- |
| `tm`, `sec`, `arg1`, `co` | Coroutine/timer state and interval in seconds. In Sleep, arg1 specifies milliseconds; in GetSystemTimeAsFileTime it is FILETIME output storage. |

- [`seq\GetSystemTimeAsFileTime`](../../docs/core_catalog/bindings/seq.lm2#L5232)

  **Call shape:**

  ```lm2
  seq\stc\GetSystemTimeAsFileTime(arg1 := input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [coroutine.h:375](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/coroutine.h#L375)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_9130f56d572409ce).

- [`seq\Sleep`](../../docs/core_catalog/bindings/seq.lm2#L5252)

  **Call shape:**

  ```lm2
  seq\stc\Sleep(arg1 := input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [coroutine.h:376](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/coroutine.h#L376)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_814d56ceb7aedb7d).

- [`seq\cco_restart_timer`](../../docs/core_catalog/bindings/seq.lm2#L6262)

  **Call shape:**

  ```lm2
  seq\stc\cco_restart_timer(tm := input_tm)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [coroutine.h:415](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/coroutine.h#L415)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_cf8202c195d3cbf8).

- [`seq\cco_sleep_sec`](../../docs/core_catalog/bindings/seq.lm2#L5355)

  **Call shape:**

  ```lm2
  seq\stc\cco_sleep_sec(sec := input_sec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [coroutine.h:384](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/coroutine.h#L384)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_b3d1291644c6a3f8).

- [`seq\cco_start_timer_sec`](../../docs/core_catalog/bindings/seq.lm2#L6011)

  **Call shape:**

  ```lm2
  seq\stc\cco_start_timer_sec(tm := input_tm; sec := input_sec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [coroutine.h:410](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/coroutine.h#L410)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_36502cebfb22ad23).

- [`seq\cco_taskrunner`](../../docs/core_catalog/bindings/seq.lm2#L5242)

  **Call shape:**

  ```lm2
  seq\stc\cco_taskrunner(co := input_co)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [coroutine.h:241](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/coroutine.h#L241)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_74261830af78f0a6).

- [`seq\cco_time`](../../docs/core_catalog/bindings/seq.lm2#L6202)

  64-bit value representing 1/10th usecs since Jan 1 1601, 00:00 UTC

  **Call shape:**

  ```lm2
  seq\stc\cco_time()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [coroutine.h:378](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/coroutine.h#L378) · [coroutine.h:378](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/coroutine.h#L378)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_5dce750745df44fd).

- [`seq\cco_timer_elapsed_sec`](../../docs/core_catalog/bindings/seq.lm2#L6249)

  **Call shape:**

  ```lm2
  seq\stc\cco_timer_elapsed_sec(tm := input_tm)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [coroutine.h:423](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/coroutine.h#L423)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_283d1f997ad006b6).

- [`seq\cco_timer_expired`](../../docs/core_catalog/bindings/seq.lm2#L6240)

  **Call shape:**

  ```lm2
  seq\stc\cco_timer_expired(tm := input_tm)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [coroutine.h:419](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/coroutine.h#L419)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_9849480239cc5025).

- [`seq\cco_timer_remaining_sec`](../../docs/core_catalog/bindings/seq.lm2#L6254)

  **Call shape:**

  ```lm2
  seq\stc\cco_timer_remaining_sec(tm := input_tm)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [coroutine.h:427](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/coroutine.h#L427)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_c101cba45f4f8ac1).

### Mathematical and statistical helpers

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b` | The selected family’s container: array, table, queue, list or brigade. Indices and operations refer to that instance. |
| `n`, `x`, `k`, `func`, `size`, `data`, `a`, `b` | Numeric inputs, data size and required accuracy. Func/data supplies the function and its state; xmin receives the located minimum. |
| `km`, `kba`, `text`, `argv`, `fp`, `ptr`, `fd`, `mode` | An allocator/data object, file source or support-parser arguments; suffix_array and n_threads specify the corresponding algorithm’s output index and worker count. |

- [`seq\coption_get`](../../docs/core_catalog/bindings/seq.lm2#L6031)

  **Result:** ASCII val for a short option; longopt.val for a long option;
  -1 if argv[] is fully processed; '?' for an unknown option or
  an ambiguous long option; ':' if an option argument is missing

  **Call shape:**

  ```lm2
  seq\stc\coption_get(opt := input_opt; argc := input_argc; argv := input_argv; shortopts := input_shortopts; longopts := input_longopts)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [coption.h:103](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/coption.h#L103) · [coption.h:108](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/coption.h#L108)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_e923c076bc8143ea).

- [`seq\coption_init`](../../docs/core_catalog/bindings/seq.lm2#L6177)

  **Call shape:**

  ```lm2
  seq\stc\coption_init()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [coption.h:89](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/coption.h#L89)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_f228e61d8d6ee2da).

- [`seq\coption_permute_`](../../docs/core_catalog/bindings/seq.lm2#L5542)

  move argv[j] over n elements to the left

  **Call shape:**

  ```lm2
  seq\stc\coption_permute_(argv := input_argv; j := input_j; n := input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [coption.h:94](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/coption.h#L94) · [coption.h:95](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/coption.h#L95)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_f805820a4f496ba2).

- [`seq\kba_alloc`](../../docs/core_catalog/bindings/seq.lm2#L3157)

  Allocate memory from a blocked arena

  **Result:** pointer to the memory on success; NULL on insufficient memory or
  when len is longer than block length

  **Call shape:**

  ```lm2
  seq\klib\kba_alloc(kba := input_kba; len := input_len; aln := input_aln)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [kbarena.h:22](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbarena.h#L22) · [kbarena.h:31](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbarena.h#L31)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_2b30ff58570fae00).

- [`seq\kba_capacity`](../../docs/core_catalog/bindings/seq.lm2#L2267)

  Get the capacity in byte

  **Call shape:**

  ```lm2
  seq\klib\kba_capacity(ba_ := input_ba_)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [kbarena.h:39](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbarena.h#L39) · [kbarena.h:40](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbarena.h#L40)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_f6d2f072a45130d1).

- [`seq\kba_destroy`](../../docs/core_catalog/bindings/seq.lm2#L3575)

  Destroy a blocked arena

  **Call shape:**

  ```lm2
  seq\klib\kba_destroy(kba := input_kba)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [kbarena.h:19](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbarena.h#L19) · [kbarena.h:20](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbarena.h#L20)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_7618572d6b658ce5).

- [`seq\kba_init`](../../docs/core_catalog/bindings/seq.lm2#L3815)

  Initialize a blocked arena

  **Result:** pointer to a blocked arena

  **Call shape:**

  ```lm2
  seq\klib\kba_init(blen := input_blen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [kbarena.h:10](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbarena.h#L10) · [kbarena.h:17](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbarena.h#L17)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_bd8c66105a13329d).

- [`seq\kba_restore`](../../docs/core_catalog/bindings/seq.lm2#L3560)

  Restore the state (effectively free all memory allocated after the pairing save)

  **Call shape:**

  ```lm2
  seq\klib\kba_restore(kba := input_kba)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [kbarena.h:36](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbarena.h#L36) · [kbarena.h:37](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbarena.h#L37)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_45db50e4dcaf93f8).

- [`seq\kba_save`](../../docs/core_catalog/bindings/seq.lm2#L3566)

  Save the state

  **Call shape:**

  ```lm2
  seq\klib\kba_save(kba := input_kba)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [kbarena.h:33](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbarena.h#L33) · [kbarena.h:34](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbarena.h#L34)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_ef03f2a5b75c09d2).

- [`seq\kcalloc`](../../docs/core_catalog/bindings/seq.lm2#L3141)

  **Call shape:**

  ```lm2
  seq\klib\kcalloc(km := input_km; count := input_count; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [kalloc.h:17](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kalloc.h#L17)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_6bfaf7ab6ec12b22).

- [`seq\kclose`](../../docs/core_catalog/bindings/seq.lm2#L3550)

  **Call shape:**

  ```lm2
  seq\klib\kclose(handle := input_handle)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [kopen.h:8](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/lmx/kopen.h#L8)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_7ed11dd71058eaf8).

- [`seq\ketopt`](../../docs/core_catalog/bindings/seq.lm2#L3269)

  Parse command-line options and arguments

  **Result:** ASCII for a short option; ko_longopt_t::val for a long option; -1 if
  argv[] is fully processed; '?' for an unknown option or an ambiguous
  long option; ':' if an option argument is missing

  **Call shape:**

  ```lm2
  seq\klib\ketopt(s := input_s; argc := input_argc; argv := input_argv; permute := input_permute; ostr := input_ostr; longopts := input_longopts)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ketopt.h:36](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/ketopt.h#L36) · [ketopt.h:56](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/ketopt.h#L56)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_267113ae0eade2bf).

- [`seq\ketopt_permute`](../../docs/core_catalog/bindings/seq.lm2#L2446)

  **Call shape:**

  ```lm2
  seq\klib\ketopt_permute(argv := input_argv; j := input_j; n := input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ketopt.h:27](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/ketopt.h#L27)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_164756a04184d721).

- [`seq\kf_betai`](../../docs/core_catalog/bindings/seq.lm2#L2308)

  **Call shape:**

  ```lm2
  seq\klib\kf_betai(a := input_a; b := input_b; x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [kmath.h:32](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kmath.h#L32)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_066063310a7efb8e).

- [`seq\kf_erfc`](../../docs/core_catalog/bindings/seq.lm2#L2336)

  complementary error function {2}{\sqrt{\pi}} \int_x^{\infty} e^{-t^2} dt AS66, 2nd algorithm, http://lib.stat.cmu.edu/apstat/66

  **LMX example:**

  ```lm2
  seq\klib\kf_erfc(0.0)
  ```

  Source-grounded example from the component help. Expected result: 1.0. Execution: NOT_RUN.

  Source: [kmath.c:283](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kmath.c#L283) · [kmath.h:29](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kmath.h#L29)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_1d8797c65cb29796).

- [`seq\kf_gammaq`](../../docs/core_catalog/bindings/seq.lm2#L2325)

  **Call shape:**

  ```lm2
  seq\klib\kf_gammaq(s := input_s; z := input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [kmath.h:31](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kmath.h#L31)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_1292d6a1fe0b9bfc).

- [`seq\kf_lgamma`](../../docs/core_catalog/bindings/seq.lm2#L2346)

  ****************** Special functions * *******************

  **Call shape:**

  ```lm2
  seq\klib\kf_lgamma(z := input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [kmath.c:264](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kmath.c#L264) · [kmath.h:24](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kmath.h#L24)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_f822c21eb8a00132).

- [`seq\kfree`](../../docs/core_catalog/bindings/seq.lm2#L3585)

  **Call shape:**

  ```lm2
  seq\klib\kfree(km := input_km; ptr := input_ptr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [kalloc.h:18](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kalloc.h#L18)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_4c0805b572634c48).

- [`seq\km_destroy`](../../docs/core_catalog/bindings/seq.lm2#L3593)

  **Call shape:**

  ```lm2
  seq\klib\km_destroy(km := input_km)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [kalloc.h:22](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kalloc.h#L22)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_6c112a6e25587cc7).

- [`seq\km_init`](../../docs/core_catalog/bindings/seq.lm2#L3525)

  **Call shape:**

  ```lm2
  seq\klib\km_init()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [kalloc.h:20](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kalloc.h#L20)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_a7848bf20e3dea50).

- [`seq\km_init2`](../../docs/core_catalog/bindings/seq.lm2#L3116)

  **Call shape:**

  ```lm2
  seq\klib\km_init2(km_par := input_km_par; min_core_size := input_min_core_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [kalloc.h:21](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kalloc.h#L21)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_dbf9d7c0252d5a23).

- [`seq\km_stat`](../../docs/core_catalog/bindings/seq.lm2#L2840)

  **Call shape:**

  ```lm2
  seq\klib\km_stat(_km := input__km; s := input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [kalloc.h:23](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kalloc.h#L23)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_5690b54fd4babcc9).

- [`seq\km_stat_print`](../../docs/core_catalog/bindings/seq.lm2#L2275)

  **Call shape:**

  ```lm2
  seq\klib\km_stat_print(km := input_km)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [kalloc.h:24](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kalloc.h#L24)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_6dd29116e31cbe03).

- [`seq\kmalloc`](../../docs/core_catalog/bindings/seq.lm2#L3127)

  **Call shape:**

  ```lm2
  seq\klib\kmalloc(km := input_km; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [kalloc.h:14](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kalloc.h#L14)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_d8a4ee7ef195d3fc).

- [`seq\kmin_brent`](../../docs/core_catalog/bindings/seq.lm2#L2411)

  I copied this function somewhere several years ago with some of my modifications, but I forgot the source.

  **Call shape:**

  ```lm2
  seq\klib\kmin_brent(func := input_func; a := input_a; b := input_b; data := input_data; tol := input_tol; xmin := input_xmin)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [kmath.c:87](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kmath.c#L87) · [kmath.h:22](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kmath.h#L22)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_457bab0de5be9faa).

- [`seq\kmin_hj`](../../docs/core_catalog/bindings/seq.lm2#L2433)

  **Call shape:**

  ```lm2
  seq\klib\kmin_hj(func := input_func; n := input_n; x := input_x; data := input_data; r := input_r; eps := input_eps; max_calls := input_max_calls)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [kmath.h:21](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kmath.h#L21)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_733be385083c2ea9).

- [`seq\kn_format`](../../docs/core_catalog/bindings/seq.lm2#L2741)

  **Call shape:**

  ```lm2
  seq\klib\kn_format(node := input_node; root := input_root; s := input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [knhx.h:29](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/knhx.h#L29)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_60b0e8fef4bd3302).

- [`seq\kn_parse`](../../docs/core_catalog/bindings/seq.lm2#L2568)

  **Call shape:**

  ```lm2
  seq\klib\kn_parse(nhx := input_nhx; _n := input__n; _error := input__error)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [knhx.h:28](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/knhx.h#L28)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_69f6d1e03ed29dc4).

- [`seq\knet_close`](../../docs/core_catalog/bindings/seq.lm2#L3730)

  **Call shape:**

  ```lm2
  seq\klib\knet_close(fp := input_fp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [knetfile.h:69](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/knetfile.h#L69)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_ebfedf6fb5774ca8).

- [`seq\knet_dopen`](../../docs/core_catalog/bindings/seq.lm2#L2919)

  This only works with local files.

  **Call shape:**

  ```lm2
  seq\klib\knet_dopen(fd := input_fd; mode := input_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [knetfile.h:53](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/knetfile.h#L53) · [knetfile.h:56](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/knetfile.h#L56)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_70284ead63756455).

- [`seq\knet_open`](../../docs/core_catalog/bindings/seq.lm2#L2143)

  ***************** Generic routines * ******************

  **Call shape:**

  ```lm2
  seq\klib\knet_open(fn := input_fn; mode := input_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [knetfile.c:447](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/knetfile.c#L447) · [knetfile.h:51](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/knetfile.h#L51)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_9f83cf5ffdc79db7).

- [`seq\knet_read`](../../docs/core_catalog/bindings/seq.lm2#L3373)

  If ->is_ready==0, this routine updates ->fd; otherwise, it simply reads from ->fd.

  **Call shape:**

  ```lm2
  seq\klib\knet_read(fp := input_fp; buf := input_buf; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [knetfile.h:58](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/knetfile.h#L58) · [knetfile.h:62](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/knetfile.h#L62)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_1b4b6a2b89a8d2b4).

- [`seq\knet_seek`](../../docs/core_catalog/bindings/seq.lm2#L3358)

  This routine only sets ->offset and ->is_ready=0. It does not communicate with the FTP server.

  **Call shape:**

  ```lm2
  seq\klib\knet_seek(fp := input_fp; off := input_off; whence := input_whence)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [knetfile.h:64](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/knetfile.h#L64) · [knetfile.h:68](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/knetfile.h#L68)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_ff18aab6c6890b92).

- [`seq\knet_win32_destroy`](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_d2635788711bcae8)

  **Call form:** C99 f() does not establish the argument contract

  Source: [knetfile.h:48](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/knetfile.h#L48)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_d2635788711bcae8).

- [`seq\knet_win32_init`](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_55800a160677fdd8)

  **Call form:** C99 f() does not establish the argument contract

  Source: [knetfile.h:47](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/knetfile.h#L47)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_55800a160677fdd8).

- [`seq\kopen`](../../docs/core_catalog/bindings/seq.lm2#L2554)

  **Call shape:**

  ```lm2
  seq\klib\kopen(filename := input_filename; fd := input_fd)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [kopen.h:7](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/lmx/kopen.h#L7)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_8b130bd833d3b248).

- [`seq\kr_jump_r`](../../docs/core_catalog/bindings/seq.lm2#L3757)

  **Call shape:**

  ```lm2
  seq\klib\kr_jump_r(r := input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [krng.h:27](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/krng.h#L27)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_5227200831c24753).

- [`seq\kr_splitmix64`](../../docs/core_catalog/bindings/seq.lm2#L2285)

  **Call shape:**

  ```lm2
  seq\klib\kr_splitmix64(x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [krng.h:8](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/krng.h#L8)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_15e106d5859a0bf6).

- [`seq\krealloc`](../../docs/core_catalog/bindings/seq.lm2#L3104)

  **Call shape:**

  ```lm2
  seq\klib\krealloc(km := input_km; ptr := input_ptr; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [kalloc.h:15](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kalloc.h#L15)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_f79ee37bb30d4da2).

- [`seq\krelocate`](../../docs/core_catalog/bindings/seq.lm2#L3091)

  **Call shape:**

  ```lm2
  seq\klib\krelocate(km := input_km; ap := input_ap; n_bytes := input_n_bytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [kalloc.h:16](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kalloc.h#L16)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_70387ab551504eea).

- [`seq\ksa_bwt`](../../docs/core_catalog/bindings/seq.lm2#L2868)

  **Call shape:**

  ```lm2
  seq\klib\ksa_bwt(text := input_text; n := input_n; k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ksa.h:10](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/lmx/ksa.h#L10)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_1ef1fe81deae22a0).

- [`seq\ksa_bwt64`](../../docs/core_catalog/bindings/seq.lm2#L2854)

  **Call shape:**

  ```lm2
  seq\klib\ksa_bwt64(text := input_text; n := input_n; k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ksa.h:12](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/lmx/ksa.h#L12)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_6a62bb59ad999d66).

- [`seq\ksa_sa`](../../docs/core_catalog/bindings/seq.lm2#L2797)

  **Call shape:**

  ```lm2
  seq\klib\ksa_sa(text := input_text; suffix_array := input_suffix_array; n := input_n; k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ksa.h:9](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/lmx/ksa.h#L9)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_ccdc0bc387d82b22).

- [`seq\ksa_sa64`](../../docs/core_catalog/bindings/seq.lm2#L2781)

  **Call shape:**

  ```lm2
  seq\klib\ksa_sa64(text := input_text; suffix_array := input_suffix_array; n := input_n; k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ksa.h:11](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/lmx/ksa.h#L11)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_0a4b483227fbe3ae).

- [`seq\kt_for`](../../docs/core_catalog/bindings/seq.lm2#L2976)

  **Call shape:**

  ```lm2
  seq\klib\kt_for(n_threads := input_n_threads; func := input_func; data := input_data; n := input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [kthread.h:8](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kthread.h#L8)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_82b9d4ab2138a4b3).

- [`seq\kt_pipeline`](../../docs/core_catalog/bindings/seq.lm2#L2961)

  **Call shape:**

  ```lm2
  seq\klib\kt_pipeline(n_threads := input_n_threads; func := input_func; shared_data := input_shared_data; n_steps := input_n_steps)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [kthread.h:9](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kthread.h#L9)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_8efff6fdce9faf4f).

<a id="example-capi_1d8797c65cb29796"></a>
#### Example: `seq\kf_erfc`

Evaluate the complementary error function at zero.

```lm2
Examples:
    usage:
        double: x 0.0
        return: double
        run:
            return: seq\kf_erfc(x := x)
```

With these initialized values, the call in CODE is:

```lm2
C99Help_base_klib\Examples\usage\run()
```

The check expects the native result: `1.0 ± 0.000000000001`.

[LMX example](../../docs/core_catalog/bindings/base_klib.help.lm2#L41) · [LMX test](../../docs/core_catalog/bindings/base_klib.help.lm2#L53)

Test execution status: `NOT_RUN`.
