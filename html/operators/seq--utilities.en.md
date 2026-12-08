# Sizes, memory and container operations

Sizes, memory and container operations — the klib, stb and STC libraries.

[All operator groups](../operators.en.md) · [Sequences](seq.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `seq`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| klib | [Help](../../docs/core_catalog/bindings/base_klib.help.lm2) | [Adapters](../../docs/core_catalog/bindings/seq.lm2#L2522) | Containers, hash tables, strings, sorting and numerical utilities. |
| stb | [Help](../../docs/core_catalog/bindings/base_stb.help.lm2) | [Adapters](../../docs/core_catalog/bindings/seq.lm2#L5560) | Image loading and processing, fonts, geometry and utility containers. |
| STC | [Help](../../docs/core_catalog/bindings/base_stc.help.lm2) | [Adapters](../../docs/core_catalog/bindings/seq.lm2#L5801) | Typed containers, strings, views and regular expressions. |

<a id="purpose-utilities"></a>
## Sizes, memory and container operations

Support families serve dynamic arrays, bit sets, BGZF streams and coroutines. Nearby mathematical functions take their own numeric arguments rather than modify a container.

### BGZF streams

| Arguments | Meaning and use |
| --- | --- |
| `fp`, `mode`, `data`, `length`, `fd`, `fn`, `path`, `size` | A BGZF stream, bytes and chunk length; delim selects a line boundary. Pos/whence identifies a virtual position in the compressed stream. |

- [`seq\bgzf_check_EOF`](../../docs/core_catalog/bindings/seq.lm2#L4324)

  Check if the BGZF end-of-file (EOF) marker is present

  **Result:** 1 if EOF is present; 0 if not or on I/O error

  **Call shape [`bgzf_check_EOF`](../../docs/core_catalog/bindings/seq.lm2#L4324):**

  ```lm2
  seq\klib\bgzf_check_EOF(input_fp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bgzf.c:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=en#line-460)

  Source: [bgzf.h:137](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L137) · [bgzf.h:143](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L143)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_87da63c2c0b7a463).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib: bgzf_check_EOF](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L143)

- [`seq\bgzf_close`](../../docs/core_catalog/bindings/seq.lm2#L4331)

  Close the BGZF and free all associated resources.

  **Result:** 0 on success and -1 on error

  **Call shape [`bgzf_close`](../../docs/core_catalog/bindings/seq.lm2#L4331):**

  ```lm2
  seq\klib\bgzf_close(input_fp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bgzf.c:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=en#line-433)

  Source: [bgzf.h:86](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L86) · [bgzf.h:92](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L92)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_f50ac6a22fbbccee).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib: bgzf_close](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L92)

- [`seq\bgzf_dopen`](../../docs/core_catalog/bindings/seq.lm2#L3307)

  Open an existing file descriptor for reading or writing.

  **Result:** BGZF file handler; 0 on error

  **Call shape [`bgzf_dopen`](../../docs/core_catalog/bindings/seq.lm2#L3307):**

  ```lm2
  seq\klib\bgzf_dopen(input_fd input_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bgzf.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=en#line-154)

  Source: [bgzf.h:69](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L69) · [bgzf.h:77](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L77)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_485ef2424e2c4cf8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib: bgzf_dopen](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L77)

- [`seq\bgzf_flush`](../../docs/core_catalog/bindings/seq.lm2#L4337)

  Write the data in the buffer to the file.

  **Call shape [`bgzf_flush`](../../docs/core_catalog/bindings/seq.lm2#L4337):**

  ```lm2
  seq\klib\bgzf_flush(input_fp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bgzf.c:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=en#line-391)

  Source: [bgzf.h:114](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L114) · [bgzf.h:117](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L117)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_ebd7fe240f351982).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib: bgzf_flush](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L117)

- [`seq\bgzf_flush_try`](../../docs/core_catalog/bindings/seq.lm2#L3590)

  Flush the file if the remaining buffer size is smaller than _size_

  **Call shape [`bgzf_flush_try`](../../docs/core_catalog/bindings/seq.lm2#L3590):**

  ```lm2
  seq\klib\bgzf_flush_try(input_fp input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bgzf.c:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=en#line-407)

  Source: [bgzf.h:165](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L165) · [bgzf.h:168](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L168)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_56fe30f9a753d09e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib: bgzf_flush_try](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L168)

- [`seq\bgzf_getc`](../../docs/core_catalog/bindings/seq.lm2#L4344)

  Read one byte from a BGZF file. It is faster than bgzf_read()

  **Result:** byte read; -1 on end-of-file or error

  **Call shape [`bgzf_getc`](../../docs/core_catalog/bindings/seq.lm2#L4344):**

  ```lm2
  seq\klib\bgzf_getc(input_fp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bgzf.c:505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=en#line-505)

  Source: [bgzf.h:170](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L170) · [bgzf.h:175](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L175)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_81ab0deea6128d3d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib: bgzf_getc](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L175)

- [`seq\bgzf_getline`](../../docs/core_catalog/bindings/seq.lm2#L3577)

  Read one line from a BGZF file. It is faster than bgzf_getc()

  **Result:** length of the string; 0 on end-of-file; negative on error

  **Call shape [`bgzf_getline`](../../docs/core_catalog/bindings/seq.lm2#L3577):**

  ```lm2
  seq\klib\bgzf_getline(input_fp input_delim input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bgzf.c:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=en#line-525)

  Source: [bgzf.h:177](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L177) · [bgzf.h:185](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L185)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_349a1e80170a7bc3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib: bgzf_getline](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L185)

- [`seq\bgzf_is_bgzf`](../../docs/core_catalog/bindings/seq.lm2#L2564)

  Check if a file is in the BGZF format

  **Result:** 1 if _fn_ is BGZF; 0 if not or on I/O error

  **Call shape [`bgzf_is_bgzf`](../../docs/core_catalog/bindings/seq.lm2#L2564):**

  ```lm2
  seq\klib\bgzf_is_bgzf(input_fn)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bgzf.c:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=en#line-493)

  Source: [bgzf.h:145](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L145) · [bgzf.h:151](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L151)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_95c28d4ddeed065c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib: bgzf_is_bgzf](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L151)

- [`seq\bgzf_open`](../../docs/core_catalog/bindings/seq.lm2#L2585)

  Open the specified file for reading or writing.

  **Call shape [`bgzf_open`](../../docs/core_catalog/bindings/seq.lm2#L2585):**

  ```lm2
  seq\klib\bgzf_open(input_path input_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bgzf.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=en#line-137)

  Source: [bgzf.h:81](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L81) · [bgzf.h:84](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L84)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_d8853ded5ecc1cf0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib: bgzf_open](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L84)

- [`seq\bgzf_read`](../../docs/core_catalog/bindings/seq.lm2#L3606)

  Read up to _length_ bytes from the file storing into _data_.

  **Result:** number of bytes actually read; 0 on end-of-file and -1 on error

  **Call shape [`bgzf_read`](../../docs/core_catalog/bindings/seq.lm2#L3606):**

  ```lm2
  seq\klib\bgzf_read(input_fp input_data input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bgzf.c:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=en#line-363)

  Source: [bgzf.h:94](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L94) · [bgzf.h:102](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L102)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_82e5a7ae726769ca).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib: bgzf_read](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L102)

- [`seq\bgzf_read_block`](../../docs/core_catalog/bindings/seq.lm2#L4350)

  Read the next BGZF block.

  **Call shape [`bgzf_read_block`](../../docs/core_catalog/bindings/seq.lm2#L4350):**

  ```lm2
  seq\klib\bgzf_read_block(input_fp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bgzf.c:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=en#line-328)

  Source: [bgzf.h:187](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L187) · [bgzf.h:190](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L190)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_787f4bf5c702b0f4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib: bgzf_read_block](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L190)

- [`seq\bgzf_seek`](../../docs/core_catalog/bindings/seq.lm2#L3561)

  Set the file to read from the location specified by _pos_.

  **Result:** 0 on success and -1 on error

  **Call shape [`bgzf_seek`](../../docs/core_catalog/bindings/seq.lm2#L3561):**

  ```lm2
  seq\klib\bgzf_seek(input_fp input_pos input_whence)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bgzf.c:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=en#line-472)

  Source: [bgzf.h:127](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L127) · [bgzf.h:135](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L135)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_193863d0615ac20f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib: bgzf_seek](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L135)

- [`seq\bgzf_write`](../../docs/core_catalog/bindings/seq.lm2#L3533)

  Write _length_ bytes from _data_ to the file.

  **Result:** number of bytes actually written; -1 on error

  **Call shape [`bgzf_write`](../../docs/core_catalog/bindings/seq.lm2#L3533):**

  ```lm2
  seq\klib\bgzf_write(input_fp input_data input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bgzf.c:414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=en#line-414)

  Source: [bgzf.h:104](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L104) · [bgzf.h:112](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L112)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_bbe2962e08dbdaca).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib: bgzf_write](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L112)

### Container sizes and memory

| Arguments | Meaning and use |
| --- | --- |
| `a` | The selected family’s container: array, table, queue, list or brigade. Indices and operations refer to that instance. |
| `a`, `elemsize`, `key`, `keysize`, `str`, `keyoffset`, `addlen`, `min_cap` | Element size, key and its offset within a record, or string ranges. Addlen/min_cap sets growth and minimum container capacity. |

- [`seq\c_next_pow2`](../../docs/core_catalog/bindings/seq.lm2#L6220)

  get next power of two

  **Call shape [`c_next_pow2`](../../docs/core_catalog/bindings/seq.lm2#L6220):**

  ```lm2
  seq\stc\c_next_pow2(input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [common.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcommon.h&lang=en#line-285)

  Source: [common.h:284](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/common.h#L284) · [common.h:285](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/common.h#L285)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_0053192868758f75).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)

- [`seq\c_popcount`](../../docs/core_catalog/bindings/seq.lm2#L7431)

  Similar to boost::dynamic_bitset / std::bitset

  **Call shape [`c_popcount`](../../docs/core_catalog/bindings/seq.lm2#L7431):**

  ```lm2
  seq\stc\c_popcount(input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header — source variants:** [cbits.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=en#line-73) · [cbits.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=en#line-75) · [cbits.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=en#line-77)

  Source: [cbits.h:23](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cbits.h#L23) · [cbits.h:73](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cbits.h#L73)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_661e888bfe3d7e20).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)

- [`seq\c_strnstrn`](../../docs/core_catalog/bindings/seq.lm2#L6311)

  **Call shape [`c_strnstrn`](../../docs/core_catalog/bindings/seq.lm2#L6311):**

  ```lm2
  seq\stc\c_strnstrn(input_str input_slen input_needle input_nlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [common.h:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcommon.h&lang=en#line-296)

  Source: [common.h:296](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/common.h#L296)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_1551b2ca9031f033).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)

- [`seq\stbds_arrfreef`](../../docs/core_catalog/bindings/seq.lm2#L5739)

  **Call shape [`stbds_arrfreef`](../../docs/core_catalog/bindings/seq.lm2#L5739):**

  ```lm2
  seq\stb\stbds_arrfreef(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_ds.h:855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-855)

  Source: [stb_ds.h:535](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L535) · [stb_ds.h:535](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_ds.h#L535)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_5af6aae7126dd558).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`seq\stbds_arrgrowf`](../../docs/core_catalog/bindings/seq.lm2#L5685)

  stbds_arr implementation

  **Call shape [`stbds_arrgrowf`](../../docs/core_catalog/bindings/seq.lm2#L5685):**

  ```lm2
  seq\stb\stbds_arrgrowf(input_a input_elemsize input_addlen input_min_cap)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_ds.h:819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-819)

  Source: [stb_ds.h:812](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L812) · [stb_ds.h:534](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L534)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_1c35c966fdd19f62).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`seq\stbds_hmdel_key`](../../docs/core_catalog/bindings/seq.lm2#L5653)

  **Call shape [`stbds_hmdel_key`](../../docs/core_catalog/bindings/seq.lm2#L5653):**

  ```lm2
  seq\stb\stbds_hmdel_key(input_a input_elemsize input_key input_keysize input_keyoffset input_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_ds.h:1512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-1512)

  Source: [stb_ds.h:541](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L541) · [stb_ds.h:541](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_ds.h#L541)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_54e384ec538dab20).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`seq\stbds_hmfree_func`](../../docs/core_catalog/bindings/seq.lm2#L5586)

  **Call shape [`stbds_hmfree_func`](../../docs/core_catalog/bindings/seq.lm2#L5586):**

  ```lm2
  seq\stb\stbds_hmfree_func(input_p input_elemsize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_ds.h:1273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-1273)

  Source: [stb_ds.h:536](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L536) · [stb_ds.h:536](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_ds.h#L536)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_e05defe3141c41e9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`seq\stbds_hmget_key`](../../docs/core_catalog/bindings/seq.lm2#L5604)

  **Call shape [`stbds_hmget_key`](../../docs/core_catalog/bindings/seq.lm2#L5604):**

  ```lm2
  seq\stb\stbds_hmget_key(input_a input_elemsize input_key input_keysize input_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_ds.h:1362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-1362)

  Source: [stb_ds.h:537](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L537) · [stb_ds.h:537](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_ds.h#L537)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_f794267d886a135f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`seq\stbds_hmget_key_ts`](../../docs/core_catalog/bindings/seq.lm2#L5633)

  **Call shape [`stbds_hmget_key_ts`](../../docs/core_catalog/bindings/seq.lm2#L5633):**

  ```lm2
  seq\stb\stbds_hmget_key_ts(input_a input_elemsize input_key input_keysize input_temp input_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_ds.h:1327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-1327)

  Source: [stb_ds.h:538](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L538) · [stb_ds.h:538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_ds.h#L538)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_5ddb6bd12218d75c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`seq\stbds_hminit_impl`](../../docs/core_catalog/bindings/seq.lm2#L5570)

  **Call shape [`stbds_hminit_impl`](../../docs/core_catalog/bindings/seq.lm2#L5570):**

  ```lm2
  seq\stb\stbds_hminit_impl(input_a input_elemsize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_ds.h:1349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-1349)

  Source: [stb_ds.h:543](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L543) · [stb_ds.h:543](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_ds.h#L543)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_9d091ee7573457a6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`seq\stbds_hmput_default`](../../docs/core_catalog/bindings/seq.lm2#L5576)

  **Call shape [`stbds_hmput_default`](../../docs/core_catalog/bindings/seq.lm2#L5576):**

  ```lm2
  seq\stb\stbds_hmput_default(input_a input_elemsize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_ds.h:1376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-1376)

  Source: [stb_ds.h:539](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L539) · [stb_ds.h:539](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_ds.h#L539)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_1f2a5c9bca062d35).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`seq\stbds_hmput_key`](../../docs/core_catalog/bindings/seq.lm2#L5613)

  **Call shape [`stbds_hmput_key`](../../docs/core_catalog/bindings/seq.lm2#L5613):**

  ```lm2
  seq\stb\stbds_hmput_key(input_a input_elemsize input_key input_keysize input_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_ds.h:1393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-1393)

  Source: [stb_ds.h:540](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L540) · [stb_ds.h:540](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_ds.h#L540)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_657ae7af41d95dd2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`seq\stbds_shmode_func`](../../docs/core_catalog/bindings/seq.lm2#L5721)

  **Call shape [`stbds_shmode_func`](../../docs/core_catalog/bindings/seq.lm2#L5721):**

  ```lm2
  seq\stb\stbds_shmode_func(input_elemsize input_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_ds.h:1501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-1501)

  Source: [stb_ds.h:542](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L542) · [stb_ds.h:542](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_ds.h#L542)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_1c0923d7e39681fe).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`seq\stbds_stralloc`](../../docs/core_catalog/bindings/seq.lm2#L5709)

  **Call shape [`stbds_stralloc`](../../docs/core_catalog/bindings/seq.lm2#L5709):**

  ```lm2
  seq\stb\stbds_stralloc(input_a input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_ds.h:1591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-1591)

  Source: [stb_ds.h:523](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L523) · [stb_ds.h:523](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_ds.h#L523)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_c0df1e39f82fde06).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`seq\stbds_strreset`](../../docs/core_catalog/bindings/seq.lm2#L5748)

  **Call shape [`stbds_strreset`](../../docs/core_catalog/bindings/seq.lm2#L5748):**

  ```lm2
  seq\stb\stbds_strreset(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [stb_ds.h:1639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-1639)

  Source: [stb_ds.h:524](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L524) · [stb_ds.h:524](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_ds.h#L524)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_893096e1f030d522).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`seq\stbds_unit_tests`](../../docs/core_catalog/bindings/seq.lm2#L5730)

  have to #define STBDS_UNIT_TESTS to call this

  **Call shape [`stbds_unit_tests`](../../docs/core_catalog/bindings/seq.lm2#L5730):**

  ```lm2
  seq\stb\stbds_unit_tests()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **Implementation in header:** [stb_ds.h:1682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-1682)

  Source: [stb_ds.h:526](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L526) · [stb_ds.h:527](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L527)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_361fda3e73429a48).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

### Bit sets

| Arguments | Meaning and use |
| --- | --- |
| `self` | The selected family’s container: array, table, queue, list or brigade. Indices and operations refer to that instance. |
| `self`, `other`, `size`, `value`, `pattern` | A bit set, another set for an operation, bit count and fill value/bit pattern. |

- [`seq\cbits_clone`](../../docs/core_catalog/bindings/seq.lm2#L5829)

  **Call shape [`cbits_clone`](../../docs/core_catalog/bindings/seq.lm2#L5829):**

  ```lm2
  seq\stc\cbits_clone(input_other)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cbits.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=en#line-169)

  Source: [cbits.h:169](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cbits.h#L169)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_b7675553e296f0df).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)

- [`seq\cbits_copy`](../../docs/core_catalog/bindings/seq.lm2#L6602)

  **Call shape [`cbits_copy`](../../docs/core_catalog/bindings/seq.lm2#L6602):**

  ```lm2
  seq\stc\cbits_copy(input_self input_other)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cbits.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=en#line-175)

  Source: [cbits.h:175](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cbits.h#L175)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_1ae857ae22428f05).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)

- [`seq\cbits_drop`](../../docs/core_catalog/bindings/seq.lm2#L7095)

  **Call shape [`cbits_drop`](../../docs/core_catalog/bindings/seq.lm2#L7095):**

  ```lm2
  seq\stc\cbits_drop(input_self)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cbits.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=en#line-158)

  Source: [cbits.h:158](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cbits.h#L158)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_44a79a73547eb73d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)

- [`seq\cbits_move`](../../docs/core_catalog/bindings/seq.lm2#L7087)

  **Call shape [`cbits_move`](../../docs/core_catalog/bindings/seq.lm2#L7087):**

  ```lm2
  seq\stc\cbits_move(input_self)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cbits.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=en#line-203)

  Source: [cbits.h:203](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cbits.h#L203)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_f95f33144e9950e9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)

- [`seq\cbits_resize`](../../docs/core_catalog/bindings/seq.lm2#L6568)

  **Call shape [`cbits_resize`](../../docs/core_catalog/bindings/seq.lm2#L6568):**

  ```lm2
  seq\stc\cbits_resize(input_self input_size input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cbits.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=en#line-184)

  Source: [cbits.h:184](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cbits.h#L184)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_689b62b5f0aafd67).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)

- [`seq\cbits_size`](../../docs/core_catalog/bindings/seq.lm2#L7137)

  **Call shape [`cbits_size`](../../docs/core_catalog/bindings/seq.lm2#L7137):**

  ```lm2
  seq\stc\cbits_size(input_self)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cbits.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=en#line-159)

  Source: [cbits.h:159](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cbits.h#L159)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_19dd638b323e7de6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)

- [`seq\cbits_take`](../../docs/core_catalog/bindings/seq.lm2#L6554)

  **Call shape [`cbits_take`](../../docs/core_catalog/bindings/seq.lm2#L6554):**

  ```lm2
  seq\stc\cbits_take(input_self input_other)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cbits.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=en#line-161)

  Source: [cbits.h:161](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cbits.h#L161)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_114a3aa02750057c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)

- [`seq\cbits_with_pattern`](../../docs/core_catalog/bindings/seq.lm2#L6350)

  **Call shape [`cbits_with_pattern`](../../docs/core_catalog/bindings/seq.lm2#L6350):**

  ```lm2
  seq\stc\cbits_with_pattern(input_size input_pattern)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cbits.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=en#line-215)

  Source: [cbits.h:215](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cbits.h#L215)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_35d64d94bfc95728).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)

- [`seq\cbits_with_size`](../../docs/core_catalog/bindings/seq.lm2#L6338)

  **Call shape [`cbits_with_size`](../../docs/core_catalog/bindings/seq.lm2#L6338):**

  ```lm2
  seq\stc\cbits_with_size(input_size input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cbits.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=en#line-209)

  Source: [cbits.h:209](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/cbits.h#L209)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_ea60dd8195a9ff88).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)

### Coroutines, time and waiting

| Arguments | Meaning and use |
| --- | --- |
| `tm`, `sec`, `arg1`, `co` | Coroutine/timer state and interval in seconds. In Sleep, arg1 specifies milliseconds; in GetSystemTimeAsFileTime it is FILETIME output storage. |

- [`seq\GetSystemTimeAsFileTime`](../../docs/core_catalog/bindings/seq.lm2#L7336)

  **Call shape [`GetSystemTimeAsFileTime`](../../docs/core_catalog/bindings/seq.lm2#L7336):**

  ```lm2
  seq\stc\GetSystemTimeAsFileTime(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [coroutine.h:375](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/coroutine.h#L375)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_9130f56d572409ce).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)

- [`seq\Sleep`](../../docs/core_catalog/bindings/seq.lm2#L7441)

  **Call shape [`Sleep`](../../docs/core_catalog/bindings/seq.lm2#L7441):**

  ```lm2
  seq\stc\Sleep(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [coroutine.h:376](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/coroutine.h#L376)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_814d56ceb7aedb7d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)

- [`seq\cco_restart_timer`](../../docs/core_catalog/bindings/seq.lm2#L7127)

  **Call shape [`cco_restart_timer`](../../docs/core_catalog/bindings/seq.lm2#L7127):**

  ```lm2
  seq\stc\cco_restart_timer(input_tm)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [coroutine.h:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=en#line-415)

  Source: [coroutine.h:415](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/coroutine.h#L415)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_cf8202c195d3cbf8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)

- [`seq\cco_sleep_sec`](../../docs/core_catalog/bindings/seq.lm2#L6175)

  **Call shape [`cco_sleep_sec`](../../docs/core_catalog/bindings/seq.lm2#L6175):**

  ```lm2
  seq\stc\cco_sleep_sec(input_sec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header — source variants:** [coroutine.h:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=en#line-384) · [coroutine.h:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=en#line-395)

  Source: [coroutine.h:384](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/coroutine.h#L384)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_b3d1291644c6a3f8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)

- [`seq\cco_start_timer_sec`](../../docs/core_catalog/bindings/seq.lm2#L6613)

  **Call shape [`cco_start_timer_sec`](../../docs/core_catalog/bindings/seq.lm2#L6613):**

  ```lm2
  seq\stc\cco_start_timer_sec(input_tm input_sec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [coroutine.h:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=en#line-410)

  Source: [coroutine.h:410](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/coroutine.h#L410)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_36502cebfb22ad23).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)

- [`seq\cco_taskrunner`](../../docs/core_catalog/bindings/seq.lm2#L7346)

  **Call shape [`cco_taskrunner`](../../docs/core_catalog/bindings/seq.lm2#L7346):**

  ```lm2
  seq\stc\cco_taskrunner(input_co)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [coroutine.h:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=en#line-258)

  Source: [coroutine.h:241](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/coroutine.h#L241)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_74261830af78f0a6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)

- [`seq\cco_time`](../../docs/core_catalog/bindings/seq.lm2#L7051)

  64-bit value representing 1/10th usecs since Jan 1 1601, 00:00 UTC

  **Call shape [`cco_time`](../../docs/core_catalog/bindings/seq.lm2#L7051):**

  ```lm2
  seq\stc\cco_time()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **Implementation in header — source variants:** [coroutine.h:378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=en#line-378) · [coroutine.h:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=en#line-389)

  Source: [coroutine.h:378](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/coroutine.h#L378)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_5dce750745df44fd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)

- [`seq\cco_timer_elapsed_sec`](../../docs/core_catalog/bindings/seq.lm2#L7105)

  **Call shape [`cco_timer_elapsed_sec`](../../docs/core_catalog/bindings/seq.lm2#L7105):**

  ```lm2
  seq\stc\cco_timer_elapsed_sec(input_tm)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [coroutine.h:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=en#line-423)

  Source: [coroutine.h:423](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/coroutine.h#L423)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_283d1f997ad006b6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)

- [`seq\cco_timer_expired`](../../docs/core_catalog/bindings/seq.lm2#L7119)

  **Call shape [`cco_timer_expired`](../../docs/core_catalog/bindings/seq.lm2#L7119):**

  ```lm2
  seq\stc\cco_timer_expired(input_tm)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [coroutine.h:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=en#line-419)

  Source: [coroutine.h:419](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/coroutine.h#L419)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_9849480239cc5025).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)

- [`seq\cco_timer_remaining_sec`](../../docs/core_catalog/bindings/seq.lm2#L7110)

  **Call shape [`cco_timer_remaining_sec`](../../docs/core_catalog/bindings/seq.lm2#L7110):**

  ```lm2
  seq\stc\cco_timer_remaining_sec(input_tm)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [coroutine.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=en#line-427)

  Source: [coroutine.h:427](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/coroutine.h#L427)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_c101cba45f4f8ac1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)

### Mathematical and statistical helpers

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b` | The selected family’s container: array, table, queue, list or brigade. Indices and operations refer to that instance. |
| `n`, `x`, `k`, `func`, `size`, `data`, `a`, `b` | Numeric inputs, data size and required accuracy. Func/data supplies the function and its state; xmin receives the located minimum. |
| `km`, `kba`, `text`, `argv`, `fp`, `ptr`, `fd`, `mode` | An allocator/data object, file source or support-parser arguments; suffix_array and n_threads specify the corresponding algorithm’s output index and worker count. |

- [`seq\coption_get`](../../docs/core_catalog/bindings/seq.lm2#L6740)

  **Result:** ASCII val for a short option; longopt.val for a long option;
  -1 if argv[] is fully processed; '?' for an unknown option or
  an ambiguous long option; ':' if an option argument is missing

  **Call shape [`coption_get`](../../docs/core_catalog/bindings/seq.lm2#L6740):**

  ```lm2
  seq\stc\coption_get(input_opt input_argc input_argv input_shortopts input_longopts)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [coption.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoption.h&lang=en#line-108)

  Source: [coption.h:103](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/coption.h#L103) · [coption.h:108](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/coption.h#L108)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_e923c076bc8143ea).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)

- [`seq\coption_init`](../../docs/core_catalog/bindings/seq.lm2#L7042)

  **Call shape [`coption_init`](../../docs/core_catalog/bindings/seq.lm2#L7042):**

  ```lm2
  seq\stc\coption_init()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **Implementation in header:** [coption.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoption.h&lang=en#line-89)

  Source: [coption.h:89](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/coption.h#L89)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_f228e61d8d6ee2da).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)

- [`seq\coption_permute_`](../../docs/core_catalog/bindings/seq.lm2#L6234)

  move argv[j] over n elements to the left

  **Call shape [`coption_permute_`](../../docs/core_catalog/bindings/seq.lm2#L6234):**

  ```lm2
  seq\stc\coption_permute_(input_argv input_j input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [coption.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoption.h&lang=en#line-95)

  Source: [coption.h:94](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/coption.h#L94) · [coption.h:95](https://github.com/stclib/STC/blob/0ccf9c3d6e114d99fc698a0200b7ecec995d5ad2/include/stc/coption.h#L95)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_f805820a4f496ba2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)

- [`seq\kba_alloc`](../../docs/core_catalog/bindings/seq.lm2#L3701)

  Allocate memory from a blocked arena

  **Result:** pointer to the memory on success; NULL on insufficient memory or
  when len is longer than block length

  **Call shape [`kba_alloc`](../../docs/core_catalog/bindings/seq.lm2#L3701):**

  ```lm2
  seq\klib\kba_alloc(input_kba input_len input_aln)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kbarena.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.c&lang=en#line-62)

  Source: [kbarena.h:22](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbarena.h#L22) · [kbarena.h:31](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbarena.h#L31)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_2b30ff58570fae00).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\kba_capacity`](../../docs/core_catalog/bindings/seq.lm2#L2687)

  Get the capacity in byte

  **Call shape [`kba_capacity`](../../docs/core_catalog/bindings/seq.lm2#L2687):**

  ```lm2
  seq\klib\kba_capacity(input_ba_)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kbarena.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.c&lang=en#line-52)

  Source: [kbarena.h:39](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbarena.h#L39) · [kbarena.h:40](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbarena.h#L40)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_f6d2f072a45130d1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\kba_destroy`](../../docs/core_catalog/bindings/seq.lm2#L4267)

  Destroy a blocked arena

  **Call shape [`kba_destroy`](../../docs/core_catalog/bindings/seq.lm2#L4267):**

  ```lm2
  seq\klib\kba_destroy(input_kba)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kbarena.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.c&lang=en#line-42)

  Source: [kbarena.h:19](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbarena.h#L19) · [kbarena.h:20](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbarena.h#L20)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_7618572d6b658ce5).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\kba_init`](../../docs/core_catalog/bindings/seq.lm2#L4577)

  Initialize a blocked arena

  **Result:** pointer to a blocked arena

  **Call shape [`kba_init`](../../docs/core_catalog/bindings/seq.lm2#L4577):**

  ```lm2
  seq\klib\kba_init(input_blen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kbarena.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.c&lang=en#line-29)

  Source: [kbarena.h:10](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbarena.h#L10) · [kbarena.h:17](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbarena.h#L17)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_bd8c66105a13329d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\kba_restore`](../../docs/core_catalog/bindings/seq.lm2#L4252)

  Restore the state (effectively free all memory allocated after the pairing save)

  **Call shape [`kba_restore`](../../docs/core_catalog/bindings/seq.lm2#L4252):**

  ```lm2
  seq\klib\kba_restore(input_kba)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kbarena.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.c&lang=en#line-96)

  Source: [kbarena.h:36](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbarena.h#L36) · [kbarena.h:37](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbarena.h#L37)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_45db50e4dcaf93f8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\kba_save`](../../docs/core_catalog/bindings/seq.lm2#L4258)

  Save the state

  **Call shape [`kba_save`](../../docs/core_catalog/bindings/seq.lm2#L4258):**

  ```lm2
  seq\klib\kba_save(input_kba)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kbarena.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.c&lang=en#line-86)

  Source: [kbarena.h:33](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbarena.h#L33) · [kbarena.h:34](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbarena.h#L34)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_ef03f2a5b75c09d2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\kcalloc`](../../docs/core_catalog/bindings/seq.lm2#L3685)

  **Call shape [`kcalloc`](../../docs/core_catalog/bindings/seq.lm2#L3685):**

  ```lm2
  seq\klib\kcalloc(input_km input_count input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kalloc.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.c&lang=en#line-157)

  Source: [kalloc.h:17](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kalloc.h#L17)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_6bfaf7ab6ec12b22).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\kclose`](../../docs/core_catalog/bindings/seq.lm2#L4242)

  **Call shape [`kclose`](../../docs/core_catalog/bindings/seq.lm2#L4242):**

  ```lm2
  seq\klib\kclose(input_handle)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kopen.c:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkopen.c&lang=en#line-305)

  Source: [kopen.h:8](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/lmx/kopen.h#L8)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_7ed11dd71058eaf8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\ketopt`](../../docs/core_catalog/bindings/seq.lm2#L3938)

  Parse command-line options and arguments

  **Result:** ASCII for a short option; ko_longopt_t::val for a long option; -1 if
  argv[] is fully processed; '?' for an unknown option or an ambiguous
  long option; ':' if an option argument is missing

  **Call shape [`ketopt`](../../docs/core_catalog/bindings/seq.lm2#L3938):**

  ```lm2
  seq\klib\ketopt(input_s input_argc input_argv input_permute input_ostr input_longopts)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ketopt.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fketopt.h&lang=en#line-56)

  Source: [ketopt.h:36](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/ketopt.h#L36) · [ketopt.h:56](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/ketopt.h#L56)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_267113ae0eade2bf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\ketopt_permute`](../../docs/core_catalog/bindings/seq.lm2#L3095)

  **Call shape [`ketopt_permute`](../../docs/core_catalog/bindings/seq.lm2#L3095):**

  ```lm2
  seq\klib\ketopt_permute(input_argv input_j input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ketopt.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fketopt.h&lang=en#line-27)

  Source: [ketopt.h:27](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/ketopt.h#L27)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_164756a04184d721).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\kf_betai`](../../docs/core_catalog/bindings/seq.lm2#L2709)

  **Call shape [`kf_betai`](../../docs/core_catalog/bindings/seq.lm2#L2709):**

  ```lm2
  seq\klib\kf_betai(input_a input_b input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kmath.c:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.c&lang=en#line-405)

  Source: [kmath.h:32](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kmath.h#L32)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_066063310a7efb8e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\kf_erfc`](../../docs/core_catalog/bindings/seq.lm2#L2737)

  complementary error function {2}{\sqrt{\pi}} \int_x^{\infty} e^{-t^2} dt AS66, 2nd algorithm, http://lib.stat.cmu.edu/apstat/66

  **LMX example:**

  ```lm2
  seq\klib\kf_erfc(0.0)
  ```

  Source-grounded example from the component help. Expected result: 1.0. Execution: NOT_RUN.

  **Call shape [`kf_erfc`](../../docs/core_catalog/bindings/seq.lm2#L2737):**

  ```lm2
  seq\klib\kf_erfc(input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kmath.c:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.c&lang=en#line-287)

  Source: [kmath.c:283](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kmath.c#L283) · [kmath.h:29](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kmath.h#L29)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_1d8797c65cb29796).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\kf_gammaq`](../../docs/core_catalog/bindings/seq.lm2#L2726)

  **Call shape [`kf_gammaq`](../../docs/core_catalog/bindings/seq.lm2#L2726):**

  ```lm2
  seq\klib\kf_gammaq(input_s input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kmath.c:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.c&lang=en#line-369)

  Source: [kmath.h:31](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kmath.h#L31)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_1292d6a1fe0b9bfc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\kf_lgamma`](../../docs/core_catalog/bindings/seq.lm2#L2747)

  ****************** Special functions * *******************

  **Call shape [`kf_lgamma`](../../docs/core_catalog/bindings/seq.lm2#L2747):**

  ```lm2
  seq\klib\kf_lgamma(input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kmath.c:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.c&lang=en#line-268)

  Source: [kmath.c:264](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kmath.c#L264) · [kmath.h:24](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kmath.h#L24)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_f822c21eb8a00132).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\kfree`](../../docs/core_catalog/bindings/seq.lm2#L4277)

  **Call shape [`kfree`](../../docs/core_catalog/bindings/seq.lm2#L4277):**

  ```lm2
  seq\klib\kfree(input_km input_ptr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kalloc.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.c&lang=en#line-80)

  Source: [kalloc.h:18](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kalloc.h#L18)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_4c0805b572634c48).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\km_destroy`](../../docs/core_catalog/bindings/seq.lm2#L4285)

  **Call shape [`km_destroy`](../../docs/core_catalog/bindings/seq.lm2#L4285):**

  ```lm2
  seq\klib\km_destroy(input_km)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kalloc.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.c&lang=en#line-50)

  Source: [kalloc.h:22](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kalloc.h#L22)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_6c112a6e25587cc7).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\km_init`](../../docs/core_catalog/bindings/seq.lm2#L4217)

  **Call shape [`km_init`](../../docs/core_catalog/bindings/seq.lm2#L4217):**

  ```lm2
  seq\klib\km_init()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [kalloc.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.c&lang=en#line-48)

  Source: [kalloc.h:20](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kalloc.h#L20)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_a7848bf20e3dea50).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\km_init2`](../../docs/core_catalog/bindings/seq.lm2#L3660)

  **Call shape [`km_init2`](../../docs/core_catalog/bindings/seq.lm2#L3660):**

  ```lm2
  seq\klib\km_init2(input_km_par input_min_core_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kalloc.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.c&lang=en#line-38)

  Source: [kalloc.h:21](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kalloc.h#L21)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_dbf9d7c0252d5a23).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\km_stat`](../../docs/core_catalog/bindings/seq.lm2#L3292)

  **Call shape [`km_stat`](../../docs/core_catalog/bindings/seq.lm2#L3292):**

  ```lm2
  seq\klib\km_stat(input__km input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kalloc.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.c&lang=en#line-197)

  Source: [kalloc.h:23](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kalloc.h#L23)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_5690b54fd4babcc9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\km_stat_print`](../../docs/core_catalog/bindings/seq.lm2#L2695)

  **Call shape [`km_stat_print`](../../docs/core_catalog/bindings/seq.lm2#L2695):**

  ```lm2
  seq\klib\km_stat_print(input_km)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kalloc.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.c&lang=en#line-218)

  Source: [kalloc.h:24](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kalloc.h#L24)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_6dd29116e31cbe03).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\kmalloc`](../../docs/core_catalog/bindings/seq.lm2#L3671)

  **Call shape [`kmalloc`](../../docs/core_catalog/bindings/seq.lm2#L3671):**

  ```lm2
  seq\klib\kmalloc(input_km input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kalloc.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.c&lang=en#line-128)

  Source: [kalloc.h:14](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kalloc.h#L14)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_d8a4ee7ef195d3fc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\kmin_brent`](../../docs/core_catalog/bindings/seq.lm2#L3483)

  I copied this function somewhere several years ago with some of my modifications, but I forgot the source.

  **Call shape [`kmin_brent`](../../docs/core_catalog/bindings/seq.lm2#L3483):**

  ```lm2
  seq\klib\kmin_brent(input_func input_a input_b input_data input_tol input_xmin)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kmath.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.c&lang=en#line-88)

  Source: [kmath.c:87](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kmath.c#L87) · [kmath.h:22](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kmath.h#L22)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_457bab0de5be9faa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\kmin_hj`](../../docs/core_catalog/bindings/seq.lm2#L3505)

  **Call shape [`kmin_hj`](../../docs/core_catalog/bindings/seq.lm2#L3505):**

  ```lm2
  seq\klib\kmin_hj(input_func input_n input_x input_data input_r input_eps input_max_calls)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kmath.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.c&lang=en#line-46)

  Source: [kmath.h:21](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kmath.h#L21)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_733be385083c2ea9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\kn_format`](../../docs/core_catalog/bindings/seq.lm2#L3891)

  **Call shape [`kn_format`](../../docs/core_catalog/bindings/seq.lm2#L3891):**

  ```lm2
  seq\klib\kn_format(input_node input_root input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [knhx.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknhx.c&lang=en#line-145)

  Source: [knhx.h:29](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/knhx.h#L29)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_60b0e8fef4bd3302).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\kn_parse`](../../docs/core_catalog/bindings/seq.lm2#L3193)

  **Call shape [`kn_parse`](../../docs/core_catalog/bindings/seq.lm2#L3193):**

  ```lm2
  seq\klib\kn_parse(input_nhx input__n input__error)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [knhx.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknhx.c&lang=en#line-44)

  Source: [knhx.h:28](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/knhx.h#L28)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_69f6d1e03ed29dc4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\knet_close`](../../docs/core_catalog/bindings/seq.lm2#L4492)

  **Call shape [`knet_close`](../../docs/core_catalog/bindings/seq.lm2#L4492):**

  ```lm2
  seq\klib\knet_close(input_fp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [knetfile.c:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.c&lang=en#line-572)

  Source: [knetfile.h:69](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/knetfile.h#L69)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_ebfedf6fb5774ca8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\knet_dopen`](../../docs/core_catalog/bindings/seq.lm2#L3319)

  This only works with local files.

  **Call shape [`knet_dopen`](../../docs/core_catalog/bindings/seq.lm2#L3319):**

  ```lm2
  seq\klib\knet_dopen(input_fd input_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [knetfile.c:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.c&lang=en#line-495)

  Source: [knetfile.h:53](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/knetfile.h#L53) · [knetfile.h:56](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/knetfile.h#L56)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_70284ead63756455).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\knet_open`](../../docs/core_catalog/bindings/seq.lm2#L2553)

  ***************** Generic routines * ******************

  **Call shape [`knet_open`](../../docs/core_catalog/bindings/seq.lm2#L2553):**

  ```lm2
  seq\klib\knet_open(input_fn input_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [knetfile.c:451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.c&lang=en#line-451)

  Source: [knetfile.c:447](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/knetfile.c#L447) · [knetfile.h:51](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/knetfile.h#L51)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_9f83cf5ffdc79db7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\knet_read`](../../docs/core_catalog/bindings/seq.lm2#L4042)

  If ->is_ready==0, this routine updates ->fd; otherwise, it simply reads from ->fd.

  **Call shape [`knet_read`](../../docs/core_catalog/bindings/seq.lm2#L4042):**

  ```lm2
  seq\klib\knet_read(input_fp input_buf input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [knetfile.c:503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.c&lang=en#line-503)

  Source: [knetfile.h:58](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/knetfile.h#L58) · [knetfile.h:62](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/knetfile.h#L62)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_1b4b6a2b89a8d2b4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\knet_seek`](../../docs/core_catalog/bindings/seq.lm2#L4027)

  This routine only sets ->offset and ->is_ready=0. It does not communicate with the FTP server.

  **Call shape [`knet_seek`](../../docs/core_catalog/bindings/seq.lm2#L4027):**

  ```lm2
  seq\klib\knet_seek(input_fp input_off input_whence)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [knetfile.c:531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.c&lang=en#line-531)

  Source: [knetfile.h:64](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/knetfile.h#L64) · [knetfile.h:68](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/knetfile.h#L68)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_ff18aab6c6890b92).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\knet_win32_destroy`](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_d2635788711bcae8)

  **Call form `knet_win32_destroy`:** C99 f() does not establish the argument contract

  **C implementation:** [knetfile.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.c&lang=en#line-139)

  Source: [knetfile.h:48](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/knetfile.h#L48)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_d2635788711bcae8).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\knet_win32_init`](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_55800a160677fdd8)

  **Call form `knet_win32_init`:** C99 f() does not establish the argument contract

  **C implementation:** [knetfile.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.c&lang=en#line-134)

  Source: [knetfile.h:47](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/knetfile.h#L47)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_55800a160677fdd8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\kopen`](../../docs/core_catalog/bindings/seq.lm2#L3179)

  **Call shape [`kopen`](../../docs/core_catalog/bindings/seq.lm2#L3179):**

  ```lm2
  seq\klib\kopen(input_filename input_fd)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kopen.c:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkopen.c&lang=en#line-236)

  Source: [kopen.h:7](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/lmx/kopen.h#L7)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_8b130bd833d3b248).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\kr_jump_r`](../../docs/core_catalog/bindings/seq.lm2#L4519)

  **Call shape [`kr_jump_r`](../../docs/core_catalog/bindings/seq.lm2#L4519):**

  ```lm2
  seq\klib\kr_jump_r(input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [krng.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkrng.h&lang=en#line-27)

  Source: [krng.h:27](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/krng.h#L27)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_5227200831c24753).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\kr_splitmix64`](../../docs/core_catalog/bindings/seq.lm2#L4596)

  **Call shape [`kr_splitmix64`](../../docs/core_catalog/bindings/seq.lm2#L4596):**

  ```lm2
  seq\klib\kr_splitmix64(input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [krng.h:8](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkrng.h&lang=en#line-8)

  Source: [krng.h:8](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/krng.h#L8)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_15e106d5859a0bf6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\krealloc`](../../docs/core_catalog/bindings/seq.lm2#L3648)

  **Call shape [`krealloc`](../../docs/core_catalog/bindings/seq.lm2#L3648):**

  ```lm2
  seq\klib\krealloc(input_km input_ptr input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kalloc.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.c&lang=en#line-168)

  Source: [kalloc.h:15](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kalloc.h#L15)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_f79ee37bb30d4da2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\krelocate`](../../docs/core_catalog/bindings/seq.lm2#L3635)

  **Call shape [`krelocate`](../../docs/core_catalog/bindings/seq.lm2#L3635):**

  ```lm2
  seq\klib\krelocate(input_km input_ap input_n_bytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kalloc.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.c&lang=en#line-187)

  Source: [kalloc.h:16](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kalloc.h#L16)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_70387ab551504eea).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\ksa_bwt`](../../docs/core_catalog/bindings/seq.lm2#L4176)

  **Call shape [`ksa_bwt`](../../docs/core_catalog/bindings/seq.lm2#L4176):**

  ```lm2
  seq\klib\ksa_bwt(input_text input_n input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ksa.c:231 (SAIS_BWT)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fksa.c&lang=en#line-231)

  Source: [ksa.h:10](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/lmx/ksa.h#L10)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_1ef1fe81deae22a0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\ksa_bwt64`](../../docs/core_catalog/bindings/seq.lm2#L4162)

  **Call shape [`ksa_bwt64`](../../docs/core_catalog/bindings/seq.lm2#L4162):**

  ```lm2
  seq\klib\ksa_bwt64(input_text input_n input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ksa.c:231 (SAIS_BWT)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fksa.c&lang=en#line-231)

  Source: [ksa.h:12](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/lmx/ksa.h#L12)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_6a62bb59ad999d66).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\ksa_sa`](../../docs/core_catalog/bindings/seq.lm2#L3249)

  **Call shape [`ksa_sa`](../../docs/core_catalog/bindings/seq.lm2#L3249):**

  ```lm2
  seq\klib\ksa_sa(input_text input_suffix_array input_n input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ksa.c:224 (SAIS_MAIN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fksa.c&lang=en#line-224)

  Source: [ksa.h:9](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/lmx/ksa.h#L9)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_ccdc0bc387d82b22).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\ksa_sa64`](../../docs/core_catalog/bindings/seq.lm2#L3233)

  **Call shape [`ksa_sa64`](../../docs/core_catalog/bindings/seq.lm2#L3233):**

  ```lm2
  seq\klib\ksa_sa64(input_text input_suffix_array input_n input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ksa.c:224 (SAIS_MAIN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fksa.c&lang=en#line-224)

  Source: [ksa.h:11](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/lmx/ksa.h#L11)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_0a4b483227fbe3ae).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\kt_for`](../../docs/core_catalog/bindings/seq.lm2#L3361)

  **Call shape [`kt_for`](../../docs/core_catalog/bindings/seq.lm2#L3361):**

  ```lm2
  seq\klib\kt_for(input_n_threads input_func input_data input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kthread.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkthread.c&lang=en#line-48)

  Source: [kthread.h:8](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kthread.h#L8)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_82b9d4ab2138a4b3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\kt_pipeline`](../../docs/core_catalog/bindings/seq.lm2#L3376)

  **Call shape [`kt_pipeline`](../../docs/core_catalog/bindings/seq.lm2#L3376):**

  ```lm2
  seq\klib\kt_pipeline(input_n_threads input_func input_shared_data input_n_steps)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kthread.c:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkthread.c&lang=en#line-228)

  Source: [kthread.h:9](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kthread.h#L9)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_8efff6fdce9faf4f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

<a id="example-capi_1d8797c65cb29796"></a>
#### Example: `seq\kf_erfc`

Evaluate the complementary error function at zero.

```lm2
Examples:
    usage:
        double: x 0.0
        return: double
        run:
            return: seq\kf_erfc(x)
```

With these initialized values, the call in CODE is:

```lm2
C99Help_base_klib\Examples\usage\run()
```

The check expects the native result: `1.0 ± 0.000000000001`.

[LMX example](../../docs/core_catalog/bindings/base_klib.help.lm2#L42) · [LMX test](../../docs/core_catalog/bindings/base_klib.help.lm2#L54)

Test execution status: `NOT_RUN`.
