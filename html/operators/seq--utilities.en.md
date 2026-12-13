# Sizes, memory and container operations

Sizes, memory and container operations — the klib, stb and STC libraries.

[All operator groups](../operators.en.md) · [Sequences](seq.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `seq`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| klib | [Help](../../docs/core_catalog/bindings/base_klib.help.lm2) · [Example](../../docs/core_catalog/bindings/help/base_klib.md#example) | [Adapters](../../docs/core_catalog/bindings/seq.lm2#L2488) | Containers, hash tables, strings, sorting and numerical utilities. |
| stb | [Help](../../docs/core_catalog/bindings/base_stb.help.lm2) · [Example](../../docs/core_catalog/bindings/help/base_stb.md#example) | [Adapters](../../docs/core_catalog/bindings/seq.lm2#L5483) | Image loading and processing, fonts, geometry and utility containers. |
| STC | [Help](../../docs/core_catalog/bindings/base_stc.help.lm2) · [Example](../../docs/core_catalog/bindings/help/base_stc.md#example) | [Adapters](../../docs/core_catalog/bindings/seq.lm2#L5724) | Typed containers, strings, views and regular expressions. |

<a id="purpose-utilities"></a>
## Sizes, memory and container operations

Support families serve dynamic arrays, bit sets, BGZF streams and coroutines. Nearby mathematical functions take their own numeric arguments rather than modify a container.

### BGZF streams

| Arguments | Meaning and use |
| --- | --- |
| `fp`, `mode`, `data`, `length`, `fd`, `fn`, `path`, `size` | A BGZF stream, bytes and chunk length; delim selects a line boundary. Pos/whence identifies a virtual position in the compressed stream. |

- [`seq\bgzf_check_EOF`](../../docs/core_catalog/bindings/seq.lm2#L4252)

  Check if the BGZF end-of-file (EOF) marker is present

  **Result:** 1 if EOF is present; 0 if not or on I/O error

  **Call shape [`bgzf_check_EOF`](../../docs/core_catalog/bindings/seq.lm2#L4252):**

  ```lm2
  seq\klib\bgzf_check_EOF(input_fp)
  ```

  **C implementation:** [bgzf.c:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=en#line-460)

  Source: [bgzf.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=en#line-137) · [LMX adapter: seq.lm2:4245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4245) · [bgzf.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=en#line-143) · [LMX adapter: seq.lm2:4245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4245)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_87da63c2c0b7a463).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: bgzf.h:143 (klib: bgzf_check_EOF)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=en#line-143) · [LMX adapter: seq.lm2:4245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4245)

- [`seq\bgzf_close`](../../docs/core_catalog/bindings/seq.lm2#L4259)

  Close the BGZF and free all associated resources.

  **Result:** 0 on success and -1 on error

  **Call shape [`bgzf_close`](../../docs/core_catalog/bindings/seq.lm2#L4259):**

  ```lm2
  seq\klib\bgzf_close(input_fp)
  ```

  **C implementation:** [bgzf.c:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=en#line-433)

  Source: [bgzf.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=en#line-86) · [LMX adapter: seq.lm2:4245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4245) · [bgzf.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=en#line-92) · [LMX adapter: seq.lm2:4245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4245)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_f50ac6a22fbbccee).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: bgzf.h:92 (klib: bgzf_close)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=en#line-92) · [LMX adapter: seq.lm2:4245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4245)

- [`seq\bgzf_dopen`](../../docs/core_catalog/bindings/seq.lm2#L3214)

  Open an existing file descriptor for reading or writing.

  **Result:** BGZF file handler; 0 on error

  **Call shape [`bgzf_dopen`](../../docs/core_catalog/bindings/seq.lm2#L3214):**

  ```lm2
  seq\klib\bgzf_dopen(input_fd input_mode)
  ```

  **C implementation:** [bgzf.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=en#line-154)

  Source: [bgzf.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=en#line-69) · [LMX adapter: seq.lm2:3204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3204) · [bgzf.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=en#line-77) · [LMX adapter: seq.lm2:3204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3204)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_485ef2424e2c4cf8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: bgzf.h:77 (klib: bgzf_dopen)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=en#line-77) · [LMX adapter: seq.lm2:3204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3204)

- [`seq\bgzf_flush`](../../docs/core_catalog/bindings/seq.lm2#L4265)

  Write the data in the buffer to the file.

  **Call shape [`bgzf_flush`](../../docs/core_catalog/bindings/seq.lm2#L4265):**

  ```lm2
  seq\klib\bgzf_flush(input_fp)
  ```

  **C implementation:** [bgzf.c:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=en#line-391)

  Source: [bgzf.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=en#line-114) · [LMX adapter: seq.lm2:4245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4245) · [bgzf.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=en#line-117) · [LMX adapter: seq.lm2:4245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4245)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_ebd7fe240f351982).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: bgzf.h:117 (klib: bgzf_flush)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=en#line-117) · [LMX adapter: seq.lm2:4245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4245)

- [`seq\bgzf_flush_try`](../../docs/core_catalog/bindings/seq.lm2#L3500)

  Flush the file if the remaining buffer size is smaller than _size_

  **Call shape [`bgzf_flush_try`](../../docs/core_catalog/bindings/seq.lm2#L3500):**

  ```lm2
  seq\klib\bgzf_flush_try(input_fp input_size)
  ```

  **C implementation:** [bgzf.c:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=en#line-407)

  Source: [bgzf.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=en#line-165) · [LMX adapter: seq.lm2:3492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3492) · [bgzf.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=en#line-168) · [LMX adapter: seq.lm2:3492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3492)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_56fe30f9a753d09e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: bgzf.h:168 (klib: bgzf_flush_try)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=en#line-168) · [LMX adapter: seq.lm2:3492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3492)

- [`seq\bgzf_getc`](../../docs/core_catalog/bindings/seq.lm2#L4272)

  Read one byte from a BGZF file. It is faster than bgzf_read()

  **Result:** byte read; -1 on end-of-file or error

  **Call shape [`bgzf_getc`](../../docs/core_catalog/bindings/seq.lm2#L4272):**

  ```lm2
  seq\klib\bgzf_getc(input_fp)
  ```

  **C implementation:** [bgzf.c:505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=en#line-505)

  Source: [bgzf.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=en#line-170) · [LMX adapter: seq.lm2:4245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4245) · [bgzf.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=en#line-175) · [LMX adapter: seq.lm2:4245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4245)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_81ab0deea6128d3d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: bgzf.h:175 (klib: bgzf_getc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=en#line-175) · [LMX adapter: seq.lm2:4245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4245)

- [`seq\bgzf_getline`](../../docs/core_catalog/bindings/seq.lm2#L3487)

  Read one line from a BGZF file. It is faster than bgzf_getc()

  **Result:** length of the string; 0 on end-of-file; negative on error

  **Call shape [`bgzf_getline`](../../docs/core_catalog/bindings/seq.lm2#L3487):**

  ```lm2
  seq\klib\bgzf_getline(input_fp input_delim input_str)
  ```

  **C implementation:** [bgzf.c:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=en#line-525)

  Source: [bgzf.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=en#line-177) · [LMX adapter: seq.lm2:3476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3476) · [bgzf.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=en#line-185) · [LMX adapter: seq.lm2:3476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3476)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_349a1e80170a7bc3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: bgzf.h:185 (klib: bgzf_getline)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=en#line-185) · [LMX adapter: seq.lm2:3476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3476)

- [`seq\bgzf_is_bgzf`](../../docs/core_catalog/bindings/seq.lm2#L2530)

  Check if a file is in the BGZF format

  **Result:** 1 if _fn_ is BGZF; 0 if not or on I/O error

  **Call shape [`bgzf_is_bgzf`](../../docs/core_catalog/bindings/seq.lm2#L2530):**

  ```lm2
  seq\klib\bgzf_is_bgzf(input_fn)
  ```

  <a id="worked-capi_95c28d4ddeed065c"></a>
  **LMX example · `bgzf_is_bgzf`**

  Record the answer from `bgzf_is_bgzf` and count true results.

  ```lm2
  int: matches := 0
  int: flag := seq\klib\bgzf_is_bgzf(fn)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **C implementation:** [bgzf.c:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=en#line-493)

  Source: [bgzf.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=en#line-145) · [LMX adapter: seq.lm2:2523](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2523) · [bgzf.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=en#line-151) · [LMX adapter: seq.lm2:2523](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2523)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_95c28d4ddeed065c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: bgzf.h:151 (klib: bgzf_is_bgzf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=en#line-151) · [LMX adapter: seq.lm2:2523](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2523)

- [`seq\bgzf_open`](../../docs/core_catalog/bindings/seq.lm2#L2551)

  Open the specified file for reading or writing.

  **Call shape [`bgzf_open`](../../docs/core_catalog/bindings/seq.lm2#L2551):**

  ```lm2
  seq\klib\bgzf_open(input_path input_mode)
  ```

  **C implementation:** [bgzf.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=en#line-137)

  Source: [bgzf.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=en#line-81) · [LMX adapter: seq.lm2:2543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2543) · [bgzf.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=en#line-84) · [LMX adapter: seq.lm2:2543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2543)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_d8853ded5ecc1cf0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: bgzf.h:84 (klib: bgzf_open)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=en#line-84) · [LMX adapter: seq.lm2:2543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2543)

- [`seq\bgzf_read`](../../docs/core_catalog/bindings/seq.lm2#L3516)

  Read up to _length_ bytes from the file storing into _data_.

  **Result:** number of bytes actually read; 0 on end-of-file and -1 on error

  **Call shape [`bgzf_read`](../../docs/core_catalog/bindings/seq.lm2#L3516):**

  ```lm2
  seq\klib\bgzf_read(input_fp input_data input_length)
  ```

  **C implementation:** [bgzf.c:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=en#line-363)

  Source: [bgzf.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=en#line-94) · [LMX adapter: seq.lm2:3505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3505) · [bgzf.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=en#line-102) · [LMX adapter: seq.lm2:3505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3505)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_82e5a7ae726769ca).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: bgzf.h:102 (klib: bgzf_read)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=en#line-102) · [LMX adapter: seq.lm2:3505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3505)

- [`seq\bgzf_read_block`](../../docs/core_catalog/bindings/seq.lm2#L4278)

  Read the next BGZF block.

  **Call shape [`bgzf_read_block`](../../docs/core_catalog/bindings/seq.lm2#L4278):**

  ```lm2
  seq\klib\bgzf_read_block(input_fp)
  ```

  **C implementation:** [bgzf.c:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=en#line-328)

  Source: [bgzf.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=en#line-187) · [LMX adapter: seq.lm2:4245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4245) · [bgzf.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=en#line-190) · [LMX adapter: seq.lm2:4245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4245)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_787f4bf5c702b0f4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: bgzf.h:190 (klib: bgzf_read_block)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=en#line-190) · [LMX adapter: seq.lm2:4245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4245)

- [`seq\bgzf_seek`](../../docs/core_catalog/bindings/seq.lm2#L3471)

  Set the file to read from the location specified by _pos_.

  **Result:** 0 on success and -1 on error

  **Call shape [`bgzf_seek`](../../docs/core_catalog/bindings/seq.lm2#L3471):**

  ```lm2
  seq\klib\bgzf_seek(input_fp input_pos input_whence)
  ```

  **C implementation:** [bgzf.c:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=en#line-472)

  Source: [bgzf.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=en#line-127) · [LMX adapter: seq.lm2:3460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3460) · [bgzf.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=en#line-135) · [LMX adapter: seq.lm2:3460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3460)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_193863d0615ac20f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: bgzf.h:135 (klib: bgzf_seek)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=en#line-135) · [LMX adapter: seq.lm2:3460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3460)

- [`seq\bgzf_write`](../../docs/core_catalog/bindings/seq.lm2#L3443)

  Write _length_ bytes from _data_ to the file.

  **Result:** number of bytes actually written; -1 on error

  **Call shape [`bgzf_write`](../../docs/core_catalog/bindings/seq.lm2#L3443):**

  ```lm2
  seq\klib\bgzf_write(input_fp input_data input_length)
  ```

  **C implementation:** [bgzf.c:414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=en#line-414)

  Source: [bgzf.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=en#line-104) · [LMX adapter: seq.lm2:3432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3432) · [bgzf.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=en#line-112) · [LMX adapter: seq.lm2:3432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3432)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_bbe2962e08dbdaca).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: bgzf.h:112 (klib: bgzf_write)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=en#line-112) · [LMX adapter: seq.lm2:3432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3432)

### Container sizes and memory

| Arguments | Meaning and use |
| --- | --- |
| `a` | The selected family’s container: array, table, queue, list or brigade. Indices and operations refer to that instance. |
| `a`, `elemsize`, `key`, `keysize`, `str`, `keyoffset`, `addlen`, `min_cap` | Element size, key and its offset within a record, or string ranges. Addlen/min_cap sets growth and minimum container capacity. |

- [`seq\c_next_pow2`](../../docs/core_catalog/bindings/seq.lm2#L6083)

  get next power of two

  **Call shape [`c_next_pow2`](../../docs/core_catalog/bindings/seq.lm2#L6083):**

  ```lm2
  seq\stc\c_next_pow2(input_n)
  ```

  **Implementation in header:** [common.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcommon.h&lang=en#line-285) · [LMX adapter: seq.lm2:6077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6077)

  Source: [common.h:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcommon.h&lang=en#line-284) · [LMX adapter: seq.lm2:6077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6077) · [common.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcommon.h&lang=en#line-285) · [LMX adapter: seq.lm2:6077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6077)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_0053192868758f75).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)

- [`seq\c_popcount`](../../docs/core_catalog/bindings/seq.lm2#L7305)

  Similar to boost::dynamic_bitset / std::bitset

  **Call shape [`c_popcount`](../../docs/core_catalog/bindings/seq.lm2#L7305):**

  ```lm2
  seq\stc\c_popcount(input_x)
  ```

  <a id="worked-capi_661e888bfe3d7e20"></a>
  **LMX example · `c_popcount`**

  Compare the result of `c_popcount` with a threshold of 16, including the boundary.

  ```lm2
  int: measured := seq\stc\c_popcount(x)
  int: atLeast16 := measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  <details>
  <summary>Details from the library documentation</summary>

  #include <stdio.h>
  #include "cbits.h"

  int main(void) {
  cbits bset = cbits_with_size(23, true);
  cbits_reset(&bset, 9);
  cbits_resize(&bset, 43, false);

  printf("%4d: ", (int)cbits_size(&bset));
  c_forrange (i, cbits_size(&bset))
  printf("%d", cbits_at(&bset, i));
  puts("");
  cbits_set(&bset, 28);
  cbits_resize(&bset, 77, true);
  cbits_resize(&bset, 93, false);
  cbits_resize(&bset, 102, true);
  cbits_set_value(&bset, 99, false);

  printf("%4d: ", (int)cbits_size(&bset));
  c_forrange (i, cbits_size(&bset))
  printf("%d", cbits_at(&bset, i));
  puts("");

  cbits_drop(&bset);
  }

  </details>

  **Implementation in header — source variants:** [cbits.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=en#line-73) · [LMX adapter: seq.lm2:7299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7299) · [cbits.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=en#line-75) · [LMX adapter: seq.lm2:7299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7299) · [cbits.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=en#line-77) · [LMX adapter: seq.lm2:7299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7299)

  Source: [cbits.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=en#line-23) · [LMX adapter: seq.lm2:7299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7299) · [cbits.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=en#line-73) · [LMX adapter: seq.lm2:7299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7299)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_661e888bfe3d7e20).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)

- [`seq\c_strnstrn`](../../docs/core_catalog/bindings/seq.lm2#L6176)

  **Call shape [`c_strnstrn`](../../docs/core_catalog/bindings/seq.lm2#L6176):**

  ```lm2
  seq\stc\c_strnstrn(input_str input_slen input_needle input_nlen)
  ```

  **Implementation in header:** [common.h:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcommon.h&lang=en#line-296) · [LMX adapter: seq.lm2:6165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6165)

  Source: [common.h:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcommon.h&lang=en#line-296) · [LMX adapter: seq.lm2:6165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6165)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_1551b2ca9031f033).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)

- [`seq\stbds_arrfreef`](../../docs/core_catalog/bindings/seq.lm2#L5662)

  **Call shape [`stbds_arrfreef`](../../docs/core_catalog/bindings/seq.lm2#L5662):**

  ```lm2
  seq\stb\stbds_arrfreef(input_a)
  ```

  **Implementation in header:** [stb_ds.h:855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-855) · [LMX adapter: seq.lm2:5658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5658)

  Source: [stb_ds.h:535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-535) · [LMX adapter: seq.lm2:5658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5658) · [stb_ds.h:535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-535) · [LMX adapter: seq.lm2:5658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5658)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_5af6aae7126dd558).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`seq\stbds_arrgrowf`](../../docs/core_catalog/bindings/seq.lm2#L5608)

  stbds_arr implementation

  **Call shape [`stbds_arrgrowf`](../../docs/core_catalog/bindings/seq.lm2#L5608):**

  ```lm2
  seq\stb\stbds_arrgrowf(input_a input_elemsize input_addlen input_min_cap)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  int *prev_allocs[65536];
  int num_prev;

  </details>

  **Implementation in header:** [stb_ds.h:819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-819) · [LMX adapter: seq.lm2:5596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5596)

  Source: [stb_ds.h:812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-812) · [LMX adapter: seq.lm2:5596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5596) · [stb_ds.h:534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-534) · [LMX adapter: seq.lm2:5596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5596)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_1c35c966fdd19f62).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`seq\stbds_hmdel_key`](../../docs/core_catalog/bindings/seq.lm2#L5576)

  **Call shape [`stbds_hmdel_key`](../../docs/core_catalog/bindings/seq.lm2#L5576):**

  ```lm2
  seq\stb\stbds_hmdel_key(input_a input_elemsize input_key input_keysize input_keyoffset input_mode)
  ```

  **Implementation in header:** [stb_ds.h:1512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-1512) · [LMX adapter: seq.lm2:5561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5561)

  Source: [stb_ds.h:541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-541) · [LMX adapter: seq.lm2:5561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5561) · [stb_ds.h:541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-541) · [LMX adapter: seq.lm2:5561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5561)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_54e384ec538dab20).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`seq\stbds_hmfree_func`](../../docs/core_catalog/bindings/seq.lm2#L5509)

  **Call shape [`stbds_hmfree_func`](../../docs/core_catalog/bindings/seq.lm2#L5509):**

  ```lm2
  seq\stb\stbds_hmfree_func(input_p input_elemsize)
  ```

  **Implementation in header:** [stb_ds.h:1273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-1273) · [LMX adapter: seq.lm2:5503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5503)

  Source: [stb_ds.h:536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-536) · [LMX adapter: seq.lm2:5503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5503) · [stb_ds.h:536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-536) · [LMX adapter: seq.lm2:5503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5503)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_e05defe3141c41e9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`seq\stbds_hmget_key`](../../docs/core_catalog/bindings/seq.lm2#L5527)

  **Call shape [`stbds_hmget_key`](../../docs/core_catalog/bindings/seq.lm2#L5527):**

  ```lm2
  seq\stb\stbds_hmget_key(input_a input_elemsize input_key input_keysize input_mode)
  ```

  **Implementation in header:** [stb_ds.h:1362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-1362) · [LMX adapter: seq.lm2:5514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5514)

  Source: [stb_ds.h:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-537) · [LMX adapter: seq.lm2:5514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5514) · [stb_ds.h:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-537) · [LMX adapter: seq.lm2:5514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5514)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_f794267d886a135f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`seq\stbds_hmget_key_ts`](../../docs/core_catalog/bindings/seq.lm2#L5556)

  **Call shape [`stbds_hmget_key_ts`](../../docs/core_catalog/bindings/seq.lm2#L5556):**

  ```lm2
  seq\stb\stbds_hmget_key_ts(input_a input_elemsize input_key input_keysize input_temp input_mode)
  ```

  **Implementation in header:** [stb_ds.h:1327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-1327) · [LMX adapter: seq.lm2:5541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5541)

  Source: [stb_ds.h:538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-538) · [LMX adapter: seq.lm2:5541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5541) · [stb_ds.h:538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-538) · [LMX adapter: seq.lm2:5541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5541)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_5ddb6bd12218d75c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`seq\stbds_hminit_impl`](../../docs/core_catalog/bindings/seq.lm2#L5493)

  **Call shape [`stbds_hminit_impl`](../../docs/core_catalog/bindings/seq.lm2#L5493):**

  ```lm2
  seq\stb\stbds_hminit_impl(input_a input_elemsize)
  ```

  **Implementation in header:** [stb_ds.h:1349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-1349) · [LMX adapter: seq.lm2:5486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5486)

  Source: [stb_ds.h:543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-543) · [LMX adapter: seq.lm2:5486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5486) · [stb_ds.h:543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-543) · [LMX adapter: seq.lm2:5486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5486)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_9d091ee7573457a6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`seq\stbds_hmput_default`](../../docs/core_catalog/bindings/seq.lm2#L5499)

  **Call shape [`stbds_hmput_default`](../../docs/core_catalog/bindings/seq.lm2#L5499):**

  ```lm2
  seq\stb\stbds_hmput_default(input_a input_elemsize)
  ```

  **Implementation in header:** [stb_ds.h:1376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-1376) · [LMX adapter: seq.lm2:5486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5486)

  Source: [stb_ds.h:539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-539) · [LMX adapter: seq.lm2:5486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5486) · [stb_ds.h:539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-539) · [LMX adapter: seq.lm2:5486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5486)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_1f2a5c9bca062d35).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`seq\stbds_hmput_key`](../../docs/core_catalog/bindings/seq.lm2#L5536)

  **Call shape [`stbds_hmput_key`](../../docs/core_catalog/bindings/seq.lm2#L5536):**

  ```lm2
  seq\stb\stbds_hmput_key(input_a input_elemsize input_key input_keysize input_mode)
  ```

  **Implementation in header:** [stb_ds.h:1393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-1393) · [LMX adapter: seq.lm2:5514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5514)

  Source: [stb_ds.h:540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-540) · [LMX adapter: seq.lm2:5514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5514) · [stb_ds.h:540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-540) · [LMX adapter: seq.lm2:5514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5514)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_657ae7af41d95dd2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`seq\stbds_shmode_func`](../../docs/core_catalog/bindings/seq.lm2#L5644)

  **Call shape [`stbds_shmode_func`](../../docs/core_catalog/bindings/seq.lm2#L5644):**

  ```lm2
  seq\stb\stbds_shmode_func(input_elemsize input_mode)
  ```

  **Implementation in header:** [stb_ds.h:1501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-1501) · [LMX adapter: seq.lm2:5637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5637)

  Source: [stb_ds.h:542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-542) · [LMX adapter: seq.lm2:5637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5637) · [stb_ds.h:542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-542) · [LMX adapter: seq.lm2:5637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5637)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_1c0923d7e39681fe).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`seq\stbds_stralloc`](../../docs/core_catalog/bindings/seq.lm2#L5632)

  **Call shape [`stbds_stralloc`](../../docs/core_catalog/bindings/seq.lm2#L5632):**

  ```lm2
  seq\stb\stbds_stralloc(input_a input_str)
  ```

  **Implementation in header:** [stb_ds.h:1591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-1591) · [LMX adapter: seq.lm2:5625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5625)

  Source: [stb_ds.h:523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-523) · [LMX adapter: seq.lm2:5625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5625) · [stb_ds.h:523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-523) · [LMX adapter: seq.lm2:5625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5625)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_c0df1e39f82fde06).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`seq\stbds_strreset`](../../docs/core_catalog/bindings/seq.lm2#L5671)

  **Call shape [`stbds_strreset`](../../docs/core_catalog/bindings/seq.lm2#L5671):**

  ```lm2
  seq\stb\stbds_strreset(input_a)
  ```

  **Implementation in header:** [stb_ds.h:1639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-1639) · [LMX adapter: seq.lm2:5667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5667)

  Source: [stb_ds.h:524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-524) · [LMX adapter: seq.lm2:5667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5667) · [stb_ds.h:524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-524) · [LMX adapter: seq.lm2:5667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5667)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_893096e1f030d522).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`seq\stbds_unit_tests`](../../docs/core_catalog/bindings/seq.lm2#L5653)

  have to #define STBDS_UNIT_TESTS to call this

  **Call shape [`stbds_unit_tests`](../../docs/core_catalog/bindings/seq.lm2#L5653):**

  ```lm2
  seq\stb\stbds_unit_tests()
  ```

  **Implementation in header:** [stb_ds.h:1682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-1682) · [LMX adapter: seq.lm2:5648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5648)

  Source: [stb_ds.h:526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-526) · [LMX adapter: seq.lm2:5648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5648) · [stb_ds.h:527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=en#line-527) · [LMX adapter: seq.lm2:5648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5648)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_361fda3e73429a48).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

### Bit sets

| Arguments | Meaning and use |
| --- | --- |
| `self` | The selected family’s container: array, table, queue, list or brigade. Indices and operations refer to that instance. |
| `self`, `other`, `size`, `value`, `pattern` | A bit set, another set for an operation, bit count and fill value/bit pattern. |

- [`seq\cbits_clone`](../../docs/core_catalog/bindings/seq.lm2#L5752)

  **Call shape [`cbits_clone`](../../docs/core_catalog/bindings/seq.lm2#L5752):**

  ```lm2
  seq\stc\cbits_clone(input_other)
  ```

  **Implementation in header:** [cbits.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=en#line-169) · [LMX adapter: seq.lm2:5747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5747)

  Source: [cbits.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=en#line-169) · [LMX adapter: seq.lm2:5747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-5747)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_b7675553e296f0df).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)

- [`seq\cbits_copy`](../../docs/core_catalog/bindings/seq.lm2#L6467)

  **Call shape [`cbits_copy`](../../docs/core_catalog/bindings/seq.lm2#L6467):**

  ```lm2
  seq\stc\cbits_copy(input_self input_other)
  ```

  **Implementation in header:** [cbits.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=en#line-175) · [LMX adapter: seq.lm2:6460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6460)

  Source: [cbits.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=en#line-175) · [LMX adapter: seq.lm2:6460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6460)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_1ae857ae22428f05).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)

- [`seq\cbits_drop`](../../docs/core_catalog/bindings/seq.lm2#L6967)

  **Call shape [`cbits_drop`](../../docs/core_catalog/bindings/seq.lm2#L6967):**

  ```lm2
  seq\stc\cbits_drop(input_self)
  ```

  **Implementation in header:** [cbits.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=en#line-158) · [LMX adapter: seq.lm2:6963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6963)

  Source: [cbits.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=en#line-158) · [LMX adapter: seq.lm2:6963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6963)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_44a79a73547eb73d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)

- [`seq\cbits_move`](../../docs/core_catalog/bindings/seq.lm2#L6959)

  **Call shape [`cbits_move`](../../docs/core_catalog/bindings/seq.lm2#L6959):**

  ```lm2
  seq\stc\cbits_move(input_self)
  ```

  **Implementation in header:** [cbits.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=en#line-203) · [LMX adapter: seq.lm2:6954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6954)

  Source: [cbits.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=en#line-203) · [LMX adapter: seq.lm2:6954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6954)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_f95f33144e9950e9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)

- [`seq\cbits_resize`](../../docs/core_catalog/bindings/seq.lm2#L6433)

  **Call shape [`cbits_resize`](../../docs/core_catalog/bindings/seq.lm2#L6433):**

  ```lm2
  seq\stc\cbits_resize(input_self input_size input_value)
  ```

  **Implementation in header:** [cbits.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=en#line-184) · [LMX adapter: seq.lm2:6424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6424)

  Source: [cbits.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=en#line-184) · [LMX adapter: seq.lm2:6424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6424)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_689b62b5f0aafd67).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)

- [`seq\cbits_size`](../../docs/core_catalog/bindings/seq.lm2#L7009)

  **Call shape [`cbits_size`](../../docs/core_catalog/bindings/seq.lm2#L7009):**

  ```lm2
  seq\stc\cbits_size(input_self)
  ```

  <a id="worked-capi_19dd638b323e7de6"></a>
  **LMX example · `cbits_size`**

  Collect the inputs of `cbits_size` in one method description.

  ```lm2
  ReadCbitsSize:
      const: @seq\stc\cbits: self
      return: seq\stc\isize
      run:
          return: seq\stc\cbits_size(self)
  ```

  Calling `run` yields a `isize` value that another method of the same input type can receive.

  **Implementation in header:** [cbits.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=en#line-159) · [LMX adapter: seq.lm2:7004](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7004)

  Source: [cbits.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=en#line-159) · [LMX adapter: seq.lm2:7004](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7004)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_19dd638b323e7de6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)

- [`seq\cbits_take`](../../docs/core_catalog/bindings/seq.lm2#L6419)

  **Call shape [`cbits_take`](../../docs/core_catalog/bindings/seq.lm2#L6419):**

  ```lm2
  seq\stc\cbits_take(input_self input_other)
  ```

  **Implementation in header:** [cbits.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=en#line-161) · [LMX adapter: seq.lm2:6412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6412)

  Source: [cbits.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=en#line-161) · [LMX adapter: seq.lm2:6412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6412)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_114a3aa02750057c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)

- [`seq\cbits_with_pattern`](../../docs/core_catalog/bindings/seq.lm2#L6215)

  **Call shape [`cbits_with_pattern`](../../docs/core_catalog/bindings/seq.lm2#L6215):**

  ```lm2
  seq\stc\cbits_with_pattern(input_size input_pattern)
  ```

  **Implementation in header:** [cbits.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=en#line-215) · [LMX adapter: seq.lm2:6208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6208)

  Source: [cbits.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=en#line-215) · [LMX adapter: seq.lm2:6208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6208)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_35d64d94bfc95728).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)

- [`seq\cbits_with_size`](../../docs/core_catalog/bindings/seq.lm2#L6203)

  **Call shape [`cbits_with_size`](../../docs/core_catalog/bindings/seq.lm2#L6203):**

  ```lm2
  seq\stc\cbits_with_size(input_size input_value)
  ```

  **Implementation in header:** [cbits.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=en#line-209) · [LMX adapter: seq.lm2:6196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6196)

  Source: [cbits.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=en#line-209) · [LMX adapter: seq.lm2:6196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6196)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_ea60dd8195a9ff88).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)

### Coroutines, time and waiting

| Arguments | Meaning and use |
| --- | --- |
| `tm`, `sec`, `arg1`, `co` | Coroutine/timer state and interval in seconds. In Sleep, arg1 specifies milliseconds; in GetSystemTimeAsFileTime it is FILETIME output storage. |

- [`seq\GetSystemTimeAsFileTime`](../../docs/core_catalog/bindings/seq.lm2#L7210)

  **Call shape [`GetSystemTimeAsFileTime`](../../docs/core_catalog/bindings/seq.lm2#L7210):**

  ```lm2
  seq\stc\GetSystemTimeAsFileTime(input_arg1)
  ```

  Source: [coroutine.h:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=en#line-375) · [LMX adapter: seq.lm2:7205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7205)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_9130f56d572409ce).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)

- [`seq\Sleep`](../../docs/core_catalog/bindings/seq.lm2#L7315)

  **Call shape [`Sleep`](../../docs/core_catalog/bindings/seq.lm2#L7315):**

  ```lm2
  seq\stc\Sleep(input_arg1)
  ```

  Source: [coroutine.h:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=en#line-376) · [LMX adapter: seq.lm2:7310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7310)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_814d56ceb7aedb7d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)

- [`seq\cco_restart_timer`](../../docs/core_catalog/bindings/seq.lm2#L6999)

  **Call shape [`cco_restart_timer`](../../docs/core_catalog/bindings/seq.lm2#L6999):**

  ```lm2
  seq\stc\cco_restart_timer(input_tm)
  ```

  **Implementation in header:** [coroutine.h:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=en#line-415) · [LMX adapter: seq.lm2:6995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6995)

  Source: [coroutine.h:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=en#line-415) · [LMX adapter: seq.lm2:6995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6995)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_cf8202c195d3cbf8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)

- [`seq\cco_sleep_sec`](../../docs/core_catalog/bindings/seq.lm2#L6038)

  **Call shape [`cco_sleep_sec`](../../docs/core_catalog/bindings/seq.lm2#L6038):**

  ```lm2
  seq\stc\cco_sleep_sec(input_sec)
  ```

  **Implementation in header — source variants:** [coroutine.h:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=en#line-384) · [LMX adapter: seq.lm2:6034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6034) · [coroutine.h:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=en#line-395) · [LMX adapter: seq.lm2:6034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6034)

  Source: [coroutine.h:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=en#line-384) · [LMX adapter: seq.lm2:6034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6034)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_b3d1291644c6a3f8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)

- [`seq\cco_start_timer_sec`](../../docs/core_catalog/bindings/seq.lm2#L6478)

  **Call shape [`cco_start_timer_sec`](../../docs/core_catalog/bindings/seq.lm2#L6478):**

  ```lm2
  seq\stc\cco_start_timer_sec(input_tm input_sec)
  ```

  **Implementation in header:** [coroutine.h:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=en#line-410) · [LMX adapter: seq.lm2:6472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6472)

  Source: [coroutine.h:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=en#line-410) · [LMX adapter: seq.lm2:6472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6472)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_36502cebfb22ad23).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)

- [`seq\cco_taskrunner`](../../docs/core_catalog/bindings/seq.lm2#L7220)

  **Call shape [`cco_taskrunner`](../../docs/core_catalog/bindings/seq.lm2#L7220):**

  ```lm2
  seq\stc\cco_taskrunner(input_co)
  ```

  **Implementation in header:** [coroutine.h:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=en#line-258) · [LMX adapter: seq.lm2:7215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7215)

  Source: [coroutine.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=en#line-241) · [LMX adapter: seq.lm2:7215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-7215)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_74261830af78f0a6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)

- [`seq\cco_time`](../../docs/core_catalog/bindings/seq.lm2#L6923)

  64-bit value representing 1/10th usecs since Jan 1 1601, 00:00 UTC

  **Call shape [`cco_time`](../../docs/core_catalog/bindings/seq.lm2#L6923):**

  ```lm2
  seq\stc\cco_time()
  ```

  <a id="worked-capi_5dce750745df44fd"></a>
  **LMX example · `cco_time`**

  Measure how far the result of `cco_time` lies from `reference`.

  ```lm2
  double: observed := seq\stc\cco_time()
  double: difference := observed - reference
  ```

  The sign gives the direction. For 2.5 and 2 the difference is 0.5.

  **Implementation in header — source variants:** [coroutine.h:378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=en#line-378) · [LMX adapter: seq.lm2:6917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6917) · [coroutine.h:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=en#line-389) · [LMX adapter: seq.lm2:6917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6917)

  Source: [coroutine.h:378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=en#line-378) · [LMX adapter: seq.lm2:6917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6917)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_5dce750745df44fd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)

- [`seq\cco_timer_elapsed_sec`](../../docs/core_catalog/bindings/seq.lm2#L6977)

  **Call shape [`cco_timer_elapsed_sec`](../../docs/core_catalog/bindings/seq.lm2#L6977):**

  ```lm2
  seq\stc\cco_timer_elapsed_sec(input_tm)
  ```

  **Implementation in header:** [coroutine.h:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=en#line-423) · [LMX adapter: seq.lm2:6972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6972)

  Source: [coroutine.h:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=en#line-423) · [LMX adapter: seq.lm2:6972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6972)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_283d1f997ad006b6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)

- [`seq\cco_timer_expired`](../../docs/core_catalog/bindings/seq.lm2#L6991)

  **Call shape [`cco_timer_expired`](../../docs/core_catalog/bindings/seq.lm2#L6991):**

  ```lm2
  seq\stc\cco_timer_expired(input_tm)
  ```

  **Implementation in header:** [coroutine.h:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=en#line-419) · [LMX adapter: seq.lm2:6986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6986)

  Source: [coroutine.h:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=en#line-419) · [LMX adapter: seq.lm2:6986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6986)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_9849480239cc5025).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)

- [`seq\cco_timer_remaining_sec`](../../docs/core_catalog/bindings/seq.lm2#L6982)

  **Call shape [`cco_timer_remaining_sec`](../../docs/core_catalog/bindings/seq.lm2#L6982):**

  ```lm2
  seq\stc\cco_timer_remaining_sec(input_tm)
  ```

  **Implementation in header:** [coroutine.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=en#line-427) · [LMX adapter: seq.lm2:6972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6972)

  Source: [coroutine.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=en#line-427) · [LMX adapter: seq.lm2:6972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6972)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_c101cba45f4f8ac1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)

### Mathematical and statistical helpers

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b` | The selected family’s container: array, table, queue, list or brigade. Indices and operations refer to that instance. |
| `n`, `x`, `k`, `func`, `size`, `data`, `a`, `b` | Numeric inputs, data size and required accuracy. Func/data supplies the function and its state; xmin receives the located minimum. |
| `km`, `kba`, `text`, `argv`, `fp`, `ptr`, `fd`, `mode` | An allocator/data object, file source or support-parser arguments; suffix_array and n_threads specify the corresponding algorithm’s output index and worker count. |

- [`seq\coption_get`](../../docs/core_catalog/bindings/seq.lm2#L6610)

  **Result:** ASCII val for a short option; longopt.val for a long option;
  -1 if argv[] is fully processed; '?' for an unknown option or
  an ambiguous long option; ':' if an option argument is missing

  **Call shape [`coption_get`](../../docs/core_catalog/bindings/seq.lm2#L6610):**

  ```lm2
  seq\stc\coption_get(input_opt input_argc input_argv input_shortopts input_longopts)
  ```

  **Implementation in header:** [coption.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoption.h&lang=en#line-108) · [LMX adapter: seq.lm2:6593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6593)

  Source: [coption.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoption.h&lang=en#line-103) · [LMX adapter: seq.lm2:6593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6593) · [coption.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoption.h&lang=en#line-108) · [LMX adapter: seq.lm2:6593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6593)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_e923c076bc8143ea).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)

- [`seq\coption_init`](../../docs/core_catalog/bindings/seq.lm2#L6914)

  **Call shape [`coption_init`](../../docs/core_catalog/bindings/seq.lm2#L6914):**

  ```lm2
  seq\stc\coption_init()
  ```

  **Implementation in header:** [coption.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoption.h&lang=en#line-89) · [LMX adapter: seq.lm2:6909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6909)

  Source: [coption.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoption.h&lang=en#line-89) · [LMX adapter: seq.lm2:6909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6909)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_f228e61d8d6ee2da).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)

- [`seq\coption_permute_`](../../docs/core_catalog/bindings/seq.lm2#L6098)

  move argv[j] over n elements to the left

  **Call shape [`coption_permute_`](../../docs/core_catalog/bindings/seq.lm2#L6098):**

  ```lm2
  seq\stc\coption_permute_(input_argv input_j input_n)
  ```

  **Implementation in header:** [coption.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoption.h&lang=en#line-95) · [LMX adapter: seq.lm2:6088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6088)

  Source: [coption.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoption.h&lang=en#line-94) · [LMX adapter: seq.lm2:6088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6088) · [coption.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoption.h&lang=en#line-95) · [LMX adapter: seq.lm2:6088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-6088)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stc.md#method-capi_f805820a4f496ba2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Generic programming](https://en.wikipedia.org/wiki/Generic_programming) · [Repository: stc](https://github.com/stclib/STC)

- [`seq\kba_alloc`](../../docs/core_catalog/bindings/seq.lm2#L3612)

  Allocate memory from a blocked arena

  **Result:** pointer to the memory on success; NULL on insufficient memory or
  when len is longer than block length

  **Call shape [`kba_alloc`](../../docs/core_catalog/bindings/seq.lm2#L3612):**

  ```lm2
  seq\klib\kba_alloc(input_kba input_len input_aln)
  ```

  **C implementation:** [kbarena.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.c&lang=en#line-62)

  Source: [kbarena.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.h&lang=en#line-22) · [LMX adapter: seq.lm2:3601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3601) · [kbarena.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.h&lang=en#line-31) · [LMX adapter: seq.lm2:3601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3601)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_2b30ff58570fae00).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\kba_capacity`](../../docs/core_catalog/bindings/seq.lm2#L2574)

  Get the capacity in byte

  **Call shape [`kba_capacity`](../../docs/core_catalog/bindings/seq.lm2#L2574):**

  ```lm2
  seq\klib\kba_capacity(input_ba_)
  ```

  **C implementation:** [kbarena.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.c&lang=en#line-52)

  Source: [kbarena.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.h&lang=en#line-39) · [LMX adapter: seq.lm2:2567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2567) · [kbarena.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.h&lang=en#line-40) · [LMX adapter: seq.lm2:2567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2567)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_f6d2f072a45130d1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\kba_destroy`](../../docs/core_catalog/bindings/seq.lm2#L4195)

  Destroy a blocked arena

  **Call shape [`kba_destroy`](../../docs/core_catalog/bindings/seq.lm2#L4195):**

  ```lm2
  seq\klib\kba_destroy(input_kba)
  ```

  **C implementation:** [kbarena.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.c&lang=en#line-42)

  Source: [kbarena.h:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.h&lang=en#line-19) · [LMX adapter: seq.lm2:4190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4190) · [kbarena.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.h&lang=en#line-20) · [LMX adapter: seq.lm2:4190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4190)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_7618572d6b658ce5).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\kba_init`](../../docs/core_catalog/bindings/seq.lm2#L4510)

  Initialize a blocked arena

  **Result:** pointer to a blocked arena

  **Call shape [`kba_init`](../../docs/core_catalog/bindings/seq.lm2#L4510):**

  ```lm2
  seq\klib\kba_init(input_blen)
  ```

  **C implementation:** [kbarena.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.c&lang=en#line-29)

  Source: [kbarena.h:10](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.h&lang=en#line-10) · [LMX adapter: seq.lm2:4503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4503) · [kbarena.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.h&lang=en#line-17) · [LMX adapter: seq.lm2:4503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4503)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_bd8c66105a13329d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\kba_restore`](../../docs/core_catalog/bindings/seq.lm2#L4180)

  Restore the state (effectively free all memory allocated after the pairing save)

  **Call shape [`kba_restore`](../../docs/core_catalog/bindings/seq.lm2#L4180):**

  ```lm2
  seq\klib\kba_restore(input_kba)
  ```

  **C implementation:** [kbarena.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.c&lang=en#line-96)

  Source: [kbarena.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.h&lang=en#line-36) · [LMX adapter: seq.lm2:4174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4174) · [kbarena.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.h&lang=en#line-37) · [LMX adapter: seq.lm2:4174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4174)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_45db50e4dcaf93f8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\kba_save`](../../docs/core_catalog/bindings/seq.lm2#L4186)

  Save the state

  **Call shape [`kba_save`](../../docs/core_catalog/bindings/seq.lm2#L4186):**

  ```lm2
  seq\klib\kba_save(input_kba)
  ```

  **C implementation:** [kbarena.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.c&lang=en#line-86)

  Source: [kbarena.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.h&lang=en#line-33) · [LMX adapter: seq.lm2:4174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4174) · [kbarena.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.h&lang=en#line-34) · [LMX adapter: seq.lm2:4174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4174)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_ef03f2a5b75c09d2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\kcalloc`](../../docs/core_catalog/bindings/seq.lm2#L3596)

  **Call shape [`kcalloc`](../../docs/core_catalog/bindings/seq.lm2#L3596):**

  ```lm2
  seq\klib\kcalloc(input_km input_count input_size)
  ```

  **C implementation:** [kalloc.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.c&lang=en#line-157)

  Source: [kalloc.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.h&lang=en#line-17) · [LMX adapter: seq.lm2:3587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3587)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_6bfaf7ab6ec12b22).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\kclose`](../../docs/core_catalog/bindings/seq.lm2#L4170)

  **Call shape [`kclose`](../../docs/core_catalog/bindings/seq.lm2#L4170):**

  ```lm2
  seq\klib\kclose(input_handle)
  ```

  **C implementation:** [kopen.c:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkopen.c&lang=en#line-305)

  Source: [kopen.h:8](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Flmx%2Fkopen.h&lang=en#line-8) · [LMX adapter: seq.lm2:4165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4165)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_7ed11dd71058eaf8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\ketopt`](../../docs/core_catalog/bindings/seq.lm2#L3866)

  Parse command-line options and arguments

  **Result:** ASCII for a short option; ko_longopt_t::val for a long option; -1 if
  argv[] is fully processed; '?' for an unknown option or an ambiguous
  long option; ':' if an option argument is missing

  **Call shape [`ketopt`](../../docs/core_catalog/bindings/seq.lm2#L3866):**

  ```lm2
  seq\klib\ketopt(input_s input_argc input_argv input_permute input_ostr input_longopts)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This fuction has a similar interface to GNU's getopt_long(). Each call
  parses one option and returns the option name.  s->arg points to the option
  argument if present. The function returns -1 when all command-line arguments
  are parsed. In this case, s->ind is the index of the first non-option
  argument.

  </details>

  **Implementation in header:** [ketopt.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fketopt.h&lang=en#line-56) · [LMX adapter: seq.lm2:3848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3848)

  Source: [ketopt.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fketopt.h&lang=en#line-36) · [LMX adapter: seq.lm2:3848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3848) · [ketopt.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fketopt.h&lang=en#line-56) · [LMX adapter: seq.lm2:3848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3848)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_267113ae0eade2bf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\ketopt_permute`](../../docs/core_catalog/bindings/seq.lm2#L3002)

  **Call shape [`ketopt_permute`](../../docs/core_catalog/bindings/seq.lm2#L3002):**

  ```lm2
  seq\klib\ketopt_permute(input_argv input_j input_n)
  ```

  **Implementation in header:** [ketopt.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fketopt.h&lang=en#line-27) · [LMX adapter: seq.lm2:2994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2994)

  Source: [ketopt.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fketopt.h&lang=en#line-27) · [LMX adapter: seq.lm2:2994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2994)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_164756a04184d721).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\kf_betai`](../../docs/core_catalog/bindings/seq.lm2#L2596)

  **Call shape [`kf_betai`](../../docs/core_catalog/bindings/seq.lm2#L2596):**

  ```lm2
  seq\klib\kf_betai(input_a input_b input_x)
  ```

  **C implementation:** [kmath.c:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.c&lang=en#line-405)

  Source: [kmath.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.h&lang=en#line-32) · [LMX adapter: seq.lm2:2587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2587)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_066063310a7efb8e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\kf_erfc`](../../docs/core_catalog/bindings/seq.lm2#L2624)

  complementary error function {2}{\sqrt{\pi}} \int_x^{\infty} e^{-t^2} dt AS66, 2nd algorithm, http://lib.stat.cmu.edu/apstat/66

  **LMX example:**

  ```lm2
  seq\klib\kf_erfc(0.0)
  ```

  Expected result — `1.0`.

  **Call shape [`kf_erfc`](../../docs/core_catalog/bindings/seq.lm2#L2624):**

  ```lm2
  seq\klib\kf_erfc(input_x)
  ```

  **C implementation:** [kmath.c:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.c&lang=en#line-287)

  Source: [kmath.c:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.c&lang=en#line-283) · [kmath.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.h&lang=en#line-29) · [LMX adapter: seq.lm2:2617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2617)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_1d8797c65cb29796).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\kf_gammaq`](../../docs/core_catalog/bindings/seq.lm2#L2613)

  **Call shape [`kf_gammaq`](../../docs/core_catalog/bindings/seq.lm2#L2613):**

  ```lm2
  seq\klib\kf_gammaq(input_s input_z)
  ```

  **C implementation:** [kmath.c:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.c&lang=en#line-369)

  Source: [kmath.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.h&lang=en#line-31) · [LMX adapter: seq.lm2:2600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2600)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_1292d6a1fe0b9bfc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\kf_lgamma`](../../docs/core_catalog/bindings/seq.lm2#L2634)

  ****************** Special functions * *******************

  **Call shape [`kf_lgamma`](../../docs/core_catalog/bindings/seq.lm2#L2634):**

  ```lm2
  seq\klib\kf_lgamma(input_z)
  ```

  <a id="worked-capi_f822c21eb8a00132"></a>
  **LMX example · `kf_lgamma`**

  Measure how far the result of `kf_lgamma` lies from `reference`.

  ```lm2
  double: observed := seq\klib\kf_lgamma(z)
  double: difference := observed - reference
  ```

  The sign gives the direction. For 2.5 and 2 the difference is 0.5.

  <details>
  <summary>Details from the library documentation</summary>

  Log gamma function
  {\Gamma(z)}
  AS245, 2nd algorithm, http://lib.stat.cmu.edu/apstat/245

  </details>

  **C implementation:** [kmath.c:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.c&lang=en#line-268)

  Source: [kmath.c:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.c&lang=en#line-264) · [kmath.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.h&lang=en#line-24) · [LMX adapter: seq.lm2:2628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2628)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_f822c21eb8a00132).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\kfree`](../../docs/core_catalog/bindings/seq.lm2#L4205)

  **Call shape [`kfree`](../../docs/core_catalog/bindings/seq.lm2#L4205):**

  ```lm2
  seq\klib\kfree(input_km input_ptr)
  ```

  **C implementation:** [kalloc.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.c&lang=en#line-80)

  Source: [kalloc.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.h&lang=en#line-18) · [LMX adapter: seq.lm2:4199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4199)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_4c0805b572634c48).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\km_destroy`](../../docs/core_catalog/bindings/seq.lm2#L4213)

  **Call shape [`km_destroy`](../../docs/core_catalog/bindings/seq.lm2#L4213):**

  ```lm2
  seq\klib\km_destroy(input_km)
  ```

  **C implementation:** [kalloc.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.c&lang=en#line-50)

  Source: [kalloc.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.h&lang=en#line-22) · [LMX adapter: seq.lm2:4209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4209)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_6c112a6e25587cc7).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\km_init`](../../docs/core_catalog/bindings/seq.lm2#L4145)

  **Call shape [`km_init`](../../docs/core_catalog/bindings/seq.lm2#L4145):**

  ```lm2
  seq\klib\km_init()
  ```

  **C implementation:** [kalloc.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.c&lang=en#line-48)

  Source: [kalloc.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.h&lang=en#line-20) · [LMX adapter: seq.lm2:4140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4140)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_a7848bf20e3dea50).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\km_init2`](../../docs/core_catalog/bindings/seq.lm2#L3571)

  **Call shape [`km_init2`](../../docs/core_catalog/bindings/seq.lm2#L3571):**

  ```lm2
  seq\klib\km_init2(input_km_par input_min_core_size)
  ```

  **C implementation:** [kalloc.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.c&lang=en#line-38)

  Source: [kalloc.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.h&lang=en#line-21) · [LMX adapter: seq.lm2:3564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3564)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_dbf9d7c0252d5a23).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\km_stat`](../../docs/core_catalog/bindings/seq.lm2#L3199)

  **Call shape [`km_stat`](../../docs/core_catalog/bindings/seq.lm2#L3199):**

  ```lm2
  seq\klib\km_stat(input__km input_s)
  ```

  **C implementation:** [kalloc.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.c&lang=en#line-197)

  Source: [kalloc.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.h&lang=en#line-23) · [LMX adapter: seq.lm2:3193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3193)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_5690b54fd4babcc9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\km_stat_print`](../../docs/core_catalog/bindings/seq.lm2#L2582)

  **Call shape [`km_stat_print`](../../docs/core_catalog/bindings/seq.lm2#L2582):**

  ```lm2
  seq\klib\km_stat_print(input_km)
  ```

  **C implementation:** [kalloc.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.c&lang=en#line-218)

  Source: [kalloc.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.h&lang=en#line-24) · [LMX adapter: seq.lm2:2578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2578)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_6dd29116e31cbe03).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\kmalloc`](../../docs/core_catalog/bindings/seq.lm2#L3582)

  **Call shape [`kmalloc`](../../docs/core_catalog/bindings/seq.lm2#L3582):**

  ```lm2
  seq\klib\kmalloc(input_km input_size)
  ```

  **C implementation:** [kalloc.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.c&lang=en#line-128)

  Source: [kalloc.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.h&lang=en#line-14) · [LMX adapter: seq.lm2:3575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3575)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_d8a4ee7ef195d3fc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\kmin_brent`](../../docs/core_catalog/bindings/seq.lm2#L3393)

  I copied this function somewhere several years ago with some of my modifications, but I forgot the source.

  **Call shape [`kmin_brent`](../../docs/core_catalog/bindings/seq.lm2#L3393):**

  ```lm2
  seq\klib\kmin_brent(input_func input_a input_b input_data input_tol input_xmin)
  ```

  **C implementation:** [kmath.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.c&lang=en#line-88)

  Source: [kmath.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.c&lang=en#line-87) · [kmath.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.h&lang=en#line-22) · [LMX adapter: seq.lm2:3377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3377)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_457bab0de5be9faa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\kmin_hj`](../../docs/core_catalog/bindings/seq.lm2#L3415)

  **Call shape [`kmin_hj`](../../docs/core_catalog/bindings/seq.lm2#L3415):**

  ```lm2
  seq\klib\kmin_hj(input_func input_n input_x input_data input_r input_eps input_max_calls)
  ```

  **C implementation:** [kmath.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.c&lang=en#line-46)

  Source: [kmath.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.h&lang=en#line-21) · [LMX adapter: seq.lm2:3398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3398)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_733be385083c2ea9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\kn_format`](../../docs/core_catalog/bindings/seq.lm2#L3819)

  **Call shape [`kn_format`](../../docs/core_catalog/bindings/seq.lm2#L3819):**

  ```lm2
  seq\klib\kn_format(input_node input_root input_s)
  ```

  **C implementation:** [knhx.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknhx.c&lang=en#line-145)

  Source: [knhx.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknhx.h&lang=en#line-29) · [LMX adapter: seq.lm2:3811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3811)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_60b0e8fef4bd3302).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\kn_parse`](../../docs/core_catalog/bindings/seq.lm2#L3100)

  **Call shape [`kn_parse`](../../docs/core_catalog/bindings/seq.lm2#L3100):**

  ```lm2
  seq\klib\kn_parse(input_nhx input__n input__error)
  ```

  **C implementation:** [knhx.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknhx.c&lang=en#line-44)

  Source: [knhx.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknhx.h&lang=en#line-28) · [LMX adapter: seq.lm2:3091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3091)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_69f6d1e03ed29dc4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\knet_close`](../../docs/core_catalog/bindings/seq.lm2#L4425)

  **Call shape [`knet_close`](../../docs/core_catalog/bindings/seq.lm2#L4425):**

  ```lm2
  seq\klib\knet_close(input_fp)
  ```

  **C implementation:** [knetfile.c:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.c&lang=en#line-572)

  Source: [knetfile.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.h&lang=en#line-69) · [LMX adapter: seq.lm2:4420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4420)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_ebfedf6fb5774ca8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\knet_dopen`](../../docs/core_catalog/bindings/seq.lm2#L3226)

  This only works with local files.

  **Call shape [`knet_dopen`](../../docs/core_catalog/bindings/seq.lm2#L3226):**

  ```lm2
  seq\klib\knet_dopen(input_fd input_mode)
  ```

  **C implementation:** [knetfile.c:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.c&lang=en#line-495)

  Source: [knetfile.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.h&lang=en#line-53) · [LMX adapter: seq.lm2:3218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3218) · [knetfile.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.h&lang=en#line-56) · [LMX adapter: seq.lm2:3218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3218)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_70284ead63756455).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\knet_open`](../../docs/core_catalog/bindings/seq.lm2#L2519)

  ***************** Generic routines * ******************

  **Call shape [`knet_open`](../../docs/core_catalog/bindings/seq.lm2#L2519):**

  ```lm2
  seq\klib\knet_open(input_fn input_mode)
  ```

  **C implementation:** [knetfile.c:451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.c&lang=en#line-451)

  Source: [knetfile.c:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.c&lang=en#line-447) · [knetfile.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.h&lang=en#line-51) · [LMX adapter: seq.lm2:2511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2511)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_9f83cf5ffdc79db7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\knet_read`](../../docs/core_catalog/bindings/seq.lm2#L3970)

  If ->is_ready==0, this routine updates ->fd; otherwise, it simply reads from ->fd.

  **Call shape [`knet_read`](../../docs/core_catalog/bindings/seq.lm2#L3970):**

  ```lm2
  seq\klib\knet_read(input_fp input_buf input_len)
  ```

  **C implementation:** [knetfile.c:503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.c&lang=en#line-503)

  Source: [knetfile.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.h&lang=en#line-58) · [LMX adapter: seq.lm2:3960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3960) · [knetfile.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.h&lang=en#line-62) · [LMX adapter: seq.lm2:3960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3960)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_1b4b6a2b89a8d2b4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\knet_seek`](../../docs/core_catalog/bindings/seq.lm2#L3955)

  This routine only sets ->offset and ->is_ready=0. It does not communicate with the FTP server.

  **Call shape [`knet_seek`](../../docs/core_catalog/bindings/seq.lm2#L3955):**

  ```lm2
  seq\klib\knet_seek(input_fp input_off input_whence)
  ```

  **C implementation:** [knetfile.c:531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.c&lang=en#line-531)

  Source: [knetfile.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.h&lang=en#line-64) · [LMX adapter: seq.lm2:3945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3945) · [knetfile.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.h&lang=en#line-68) · [LMX adapter: seq.lm2:3945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3945)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_ff18aab6c6890b92).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\knet_win32_destroy`](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_d2635788711bcae8)

  **Call form `knet_win32_destroy`:** C99 f() does not establish the argument contract

  **C implementation:** [knetfile.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.c&lang=en#line-139)

  Source: [knetfile.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.h&lang=en#line-48) · [LMX description: base_klib.lmx:419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_klib.lmx&lang=en#line-419)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_d2635788711bcae8).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\knet_win32_init`](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_55800a160677fdd8)

  **Call form `knet_win32_init`:** C99 f() does not establish the argument contract

  **C implementation:** [knetfile.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.c&lang=en#line-134)

  Source: [knetfile.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.h&lang=en#line-47) · [LMX description: base_klib.lmx:421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_klib.lmx&lang=en#line-421)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_55800a160677fdd8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\kopen`](../../docs/core_catalog/bindings/seq.lm2#L3086)

  **Call shape [`kopen`](../../docs/core_catalog/bindings/seq.lm2#L3086):**

  ```lm2
  seq\klib\kopen(input_filename input_fd)
  ```

  **C implementation:** [kopen.c:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkopen.c&lang=en#line-236)

  Source: [kopen.h:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Flmx%2Fkopen.h&lang=en#line-7) · [LMX adapter: seq.lm2:3079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3079)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_8b130bd833d3b248).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\kr_jump_r`](../../docs/core_catalog/bindings/seq.lm2#L4452)

  **Call shape [`kr_jump_r`](../../docs/core_catalog/bindings/seq.lm2#L4452):**

  ```lm2
  seq\klib\kr_jump_r(input_r)
  ```

  **Implementation in header:** [krng.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkrng.h&lang=en#line-27) · [LMX adapter: seq.lm2:4448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4448)

  Source: [krng.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkrng.h&lang=en#line-27) · [LMX adapter: seq.lm2:4448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4448)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_5227200831c24753).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\kr_splitmix64`](../../docs/core_catalog/bindings/seq.lm2#L4529)

  **Call shape [`kr_splitmix64`](../../docs/core_catalog/bindings/seq.lm2#L4529):**

  ```lm2
  seq\klib\kr_splitmix64(input_x)
  ```

  **Implementation in header:** [krng.h:8](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkrng.h&lang=en#line-8) · [LMX adapter: seq.lm2:4524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4524)

  Source: [krng.h:8](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkrng.h&lang=en#line-8) · [LMX adapter: seq.lm2:4524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4524)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_15e106d5859a0bf6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\krealloc`](../../docs/core_catalog/bindings/seq.lm2#L3559)

  **Call shape [`krealloc`](../../docs/core_catalog/bindings/seq.lm2#L3559):**

  ```lm2
  seq\klib\krealloc(input_km input_ptr input_size)
  ```

  **C implementation:** [kalloc.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.c&lang=en#line-168)

  Source: [kalloc.h:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.h&lang=en#line-15) · [LMX adapter: seq.lm2:3550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3550)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_f79ee37bb30d4da2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\krelocate`](../../docs/core_catalog/bindings/seq.lm2#L3546)

  **Call shape [`krelocate`](../../docs/core_catalog/bindings/seq.lm2#L3546):**

  ```lm2
  seq\klib\krelocate(input_km input_ap input_n_bytes)
  ```

  **C implementation:** [kalloc.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.c&lang=en#line-187)

  Source: [kalloc.h:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.h&lang=en#line-16) · [LMX adapter: seq.lm2:3537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3537)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_70387ab551504eea).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\ksa_bwt`](../../docs/core_catalog/bindings/seq.lm2#L4104)

  **Call shape [`ksa_bwt`](../../docs/core_catalog/bindings/seq.lm2#L4104):**

  ```lm2
  seq\klib\ksa_bwt(input_text input_n input_k)
  ```

  **C implementation:** [ksa.c:231 (SAIS_BWT)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fksa.c&lang=en#line-231)

  Source: [ksa.h:10](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Flmx%2Fksa.h&lang=en#line-10) · [LMX adapter: seq.lm2:4095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4095)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_1ef1fe81deae22a0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\ksa_bwt64`](../../docs/core_catalog/bindings/seq.lm2#L4090)

  **Call shape [`ksa_bwt64`](../../docs/core_catalog/bindings/seq.lm2#L4090):**

  ```lm2
  seq\klib\ksa_bwt64(input_text input_n input_k)
  ```

  **C implementation:** [ksa.c:231 (SAIS_BWT)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fksa.c&lang=en#line-231)

  Source: [ksa.h:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Flmx%2Fksa.h&lang=en#line-12) · [LMX adapter: seq.lm2:4081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4081)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_6a62bb59ad999d66).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\ksa_sa`](../../docs/core_catalog/bindings/seq.lm2#L3156)

  **Call shape [`ksa_sa`](../../docs/core_catalog/bindings/seq.lm2#L3156):**

  ```lm2
  seq\klib\ksa_sa(input_text input_suffix_array input_n input_k)
  ```

  **C implementation:** [ksa.c:224 (SAIS_MAIN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fksa.c&lang=en#line-224)

  Source: [ksa.h:9](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Flmx%2Fksa.h&lang=en#line-9) · [LMX adapter: seq.lm2:3145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3145)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_ccdc0bc387d82b22).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\ksa_sa64`](../../docs/core_catalog/bindings/seq.lm2#L3140)

  **Call shape [`ksa_sa64`](../../docs/core_catalog/bindings/seq.lm2#L3140):**

  ```lm2
  seq\klib\ksa_sa64(input_text input_suffix_array input_n input_k)
  ```

  **C implementation:** [ksa.c:224 (SAIS_MAIN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fksa.c&lang=en#line-224)

  Source: [ksa.h:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Flmx%2Fksa.h&lang=en#line-11) · [LMX adapter: seq.lm2:3129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3129)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_0a4b483227fbe3ae).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\kt_for`](../../docs/core_catalog/bindings/seq.lm2#L3270)

  **Call shape [`kt_for`](../../docs/core_catalog/bindings/seq.lm2#L3270):**

  ```lm2
  seq\klib\kt_for(input_n_threads input_func input_data input_n)
  ```

  **C implementation:** [kthread.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkthread.c&lang=en#line-48)

  Source: [kthread.h:8](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkthread.h&lang=en#line-8) · [LMX adapter: seq.lm2:3259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3259)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_82b9d4ab2138a4b3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

- [`seq\kt_pipeline`](../../docs/core_catalog/bindings/seq.lm2#L3286)

  **Call shape [`kt_pipeline`](../../docs/core_catalog/bindings/seq.lm2#L3286):**

  ```lm2
  seq\klib\kt_pipeline(input_n_threads input_func input_shared_data input_n_steps)
  ```

  **C implementation:** [kthread.c:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkthread.c&lang=en#line-228)

  Source: [kthread.h:9](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkthread.h&lang=en#line-9) · [LMX adapter: seq.lm2:3275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3275)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_8efff6fdce9faf4f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

<a id="example-capi_1d8797c65cb29796"></a>
#### LMX example · `kf_erfc`

Find the probability of exceeding the mean of a standard normal distribution. Here the complementary error function `erfc` takes argument 0.

```lm2
UpperHalf:
    return: double
    run:
        double: offset := 0.0
        double: tail := seq\klib\kf_erfc(offset)
        return: tail / 2.0
```

The value of `erfc(0)` is 1. Dividing by two gives a probability of 0.5.

[`kf_erfc`](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_1d8797c65cb29796) · [Reference inputs](../../docs/core_catalog/bindings/base_klib.help.lm2#L42) · [Call check](../../docs/core_catalog/bindings/base_klib.help.lm2#L54)

**Practical examples**

- [Build a string with a number and transfer its buffer](../../docs/core_catalog/bindings/help/base_klib.md#scenario-more_data_klib_string)
