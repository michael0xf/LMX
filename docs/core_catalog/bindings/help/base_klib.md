# base:klib — method reference

Pinned source version: `snapshot 97a0fcb790b4`. License: MIT; LICENSE.txt and per-file notices retained.

<a id="example"></a>
## LMX example · `kf_erfc`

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

[`kf_erfc`](#method-capi_1d8797c65cb29796)

## Practical examples

- [Build a string with a number and transfer its buffer](#scenario-more_data_klib_string)

## Function examples

[`bgzf_is_bgzf`](#worked-capi_95c28d4ddeed065c) · [`kbi_popcount64`](#worked-capi_b4d0dbe3a1b44fd8) · [`kf_gammap`](#worked-capi_488079c8de741d53) · [`kf_lgamma`](#worked-capi_f822c21eb8a00132)

[`ks_resize`](#worked-capi_98f45ffff194b0e9) · [`kson_parse`](#worked-capi_0425f146f2569bbb)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_87da63c2c0b7a463"></a>
## `bgzf_check_EOF`

Check if the BGZF end-of-file (EOF) marker is present

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fp` | `@BGZF` | BGZF file handler opened for reading |

**LMX result type:** `int`.

```c
int bgzf_check_EOF ( BGZF * fp )
```

**Result:** 1 if EOF is present; 0 if not or on I/O error

**Call shape [`bgzf_check_EOF`](../seq.lm2#L4252):**

```lm2
seq\klib\bgzf_check_EOF(input_fp)
```

**C implementation:** [bgzf.c:460](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=en#line-460)

Source: [bgzf.h:137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=en#line-137) · [LMX adapter: seq.lm2:4245](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4245) · [bgzf.h:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=en#line-143) · [LMX adapter: seq.lm2:4245](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4245)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: bgzf.h:143 (klib: bgzf_check_EOF)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=en#line-143) · [LMX adapter: seq.lm2:4245](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4245)


<a id="method-capi_f50ac6a22fbbccee"></a>
## `bgzf_close`

Close the BGZF and free all associated resources.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fp` | `@BGZF` | BGZF file handler |

**LMX result type:** `int`.

```c
int bgzf_close ( BGZF * fp )
```

**Result:** 0 on success and -1 on error

**Call shape [`bgzf_close`](../seq.lm2#L4259):**

```lm2
seq\klib\bgzf_close(input_fp)
```

**C implementation:** [bgzf.c:433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=en#line-433)

Source: [bgzf.h:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=en#line-86) · [LMX adapter: seq.lm2:4245](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4245) · [bgzf.h:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=en#line-92) · [LMX adapter: seq.lm2:4245](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4245)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: bgzf.h:92 (klib: bgzf_close)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=en#line-92) · [LMX adapter: seq.lm2:4245](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4245)


<a id="method-capi_485ef2424e2c4cf8"></a>
## `bgzf_dopen`

Open an existing file descriptor for reading or writing.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fd` | `int` | file descriptor |
| `mode` | `const: @char` | mode matching /[rwu0-9]+/: 'r' for reading, 'w' for writing and a digit specifies the zlib compression level; if both 'r' and 'w' are present, 'w' is ignored. |

**LMX result type:** `@BGZF`.

```c
BGZF * bgzf_dopen ( int fd , const char * mode )
```

**Result:** BGZF file handler; 0 on error

**Call shape [`bgzf_dopen`](../seq.lm2#L3214):**

```lm2
seq\klib\bgzf_dopen(input_fd input_mode)
```

**C implementation:** [bgzf.c:154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=en#line-154)

Source: [bgzf.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=en#line-69) · [LMX adapter: seq.lm2:3204](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3204) · [bgzf.h:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=en#line-77) · [LMX adapter: seq.lm2:3204](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3204)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: bgzf.h:77 (klib: bgzf_dopen)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=en#line-77) · [LMX adapter: seq.lm2:3204](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3204)


<a id="method-capi_ebd7fe240f351982"></a>
## `bgzf_flush`

Write the data in the buffer to the file.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fp` | `@BGZF` | Blocked-gzip stream state containing the file handle and compressed/uncompressed block buffers. † |

**LMX result type:** `int`.

```c
int bgzf_flush ( BGZF * fp )
```

**Native result:** `int`.

**Call shape [`bgzf_flush`](../seq.lm2#L4265):**

```lm2
seq\klib\bgzf_flush(input_fp)
```

**C implementation:** [bgzf.c:391](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=en#line-391)

Source: [bgzf.h:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=en#line-114) · [LMX adapter: seq.lm2:4245](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4245) · [bgzf.h:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=en#line-117) · [LMX adapter: seq.lm2:4245](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4245)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: bgzf.h:117 (klib: bgzf_flush)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=en#line-117) · [LMX adapter: seq.lm2:4245](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4245)


<a id="method-capi_56fe30f9a753d09e"></a>
## `bgzf_flush_try`

Flush the file if the remaining buffer size is smaller than _size_

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fp` | `@BGZF` | Blocked-gzip stream state containing the file handle and compressed/uncompressed block buffers. † |
| `size` | `native_ssize_t` | Number of additional uncompressed bytes whose fit is checked before flushing the block. † |

**LMX result type:** `int`.

```c
int bgzf_flush_try ( BGZF * fp , ssize_t size )
```

**Native result:** `int`.

**Call shape [`bgzf_flush_try`](../seq.lm2#L3500):**

```lm2
seq\klib\bgzf_flush_try(input_fp input_size)
```

**C implementation:** [bgzf.c:407](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=en#line-407)

Source: [bgzf.h:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=en#line-165) · [LMX adapter: seq.lm2:3492](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3492) · [bgzf.h:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=en#line-168) · [LMX adapter: seq.lm2:3492](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3492)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: bgzf.h:168 (klib: bgzf_flush_try)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=en#line-168) · [LMX adapter: seq.lm2:3492](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3492)


<a id="method-capi_81ab0deea6128d3d"></a>
## `bgzf_getc`

Read one byte from a BGZF file. It is faster than bgzf_read()

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fp` | `@BGZF` | BGZF file handler |

**LMX result type:** `int`.

```c
int bgzf_getc ( BGZF * fp )
```

**Result:** byte read; -1 on end-of-file or error

**Call shape [`bgzf_getc`](../seq.lm2#L4272):**

```lm2
seq\klib\bgzf_getc(input_fp)
```

**C implementation:** [bgzf.c:505](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=en#line-505)

Source: [bgzf.h:170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=en#line-170) · [LMX adapter: seq.lm2:4245](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4245) · [bgzf.h:175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=en#line-175) · [LMX adapter: seq.lm2:4245](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4245)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: bgzf.h:175 (klib: bgzf_getc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=en#line-175) · [LMX adapter: seq.lm2:4245](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4245)


<a id="method-capi_349a1e80170a7bc3"></a>
## `bgzf_getline`

Read one line from a BGZF file. It is faster than bgzf_getc()

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fp` | `@BGZF` | BGZF file handler |
| `delim` | `int` | delimitor |
| `str` | `@kstring_t` | string to write to; must be initialized |

**LMX result type:** `int`.

```c
int bgzf_getline ( BGZF * fp , int delim , kstring_t * str )
```

**Result:** length of the string; 0 on end-of-file; negative on error

**Call shape [`bgzf_getline`](../seq.lm2#L3487):**

```lm2
seq\klib\bgzf_getline(input_fp input_delim input_str)
```

**C implementation:** [bgzf.c:525](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=en#line-525)

Source: [bgzf.h:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=en#line-177) · [LMX adapter: seq.lm2:3476](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3476) · [bgzf.h:185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=en#line-185) · [LMX adapter: seq.lm2:3476](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3476)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: bgzf.h:185 (klib: bgzf_getline)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=en#line-185) · [LMX adapter: seq.lm2:3476](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3476)


<a id="method-capi_95c28d4ddeed065c"></a>
## `bgzf_is_bgzf`

Check if a file is in the BGZF format

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fn` | `const: @char` | file name |

**LMX result type:** `int`.

```c
int bgzf_is_bgzf ( const char * fn )
```

**Result:** 1 if _fn_ is BGZF; 0 if not or on I/O error

**Call shape [`bgzf_is_bgzf`](../seq.lm2#L2530):**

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

**C implementation:** [bgzf.c:493](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=en#line-493)

Source: [bgzf.h:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=en#line-145) · [LMX adapter: seq.lm2:2523](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2523) · [bgzf.h:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=en#line-151) · [LMX adapter: seq.lm2:2523](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2523)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: bgzf.h:151 (klib: bgzf_is_bgzf)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=en#line-151) · [LMX adapter: seq.lm2:2523](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2523)


<a id="method-capi_d8853ded5ecc1cf0"></a>
## `bgzf_open`

Open the specified file for reading or writing.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |
| `mode` | `const: @char` | File access and compression mode string for the BGZF stream. † |

**LMX result type:** `@BGZF`.

```c
BGZF * bgzf_open ( const char * path , const char * mode )
```

**Native result:** `BGZF *`.

**Call shape [`bgzf_open`](../seq.lm2#L2551):**

```lm2
seq\klib\bgzf_open(input_path input_mode)
```

**C implementation:** [bgzf.c:137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=en#line-137)

Source: [bgzf.h:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=en#line-81) · [LMX adapter: seq.lm2:2543](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2543) · [bgzf.h:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=en#line-84) · [LMX adapter: seq.lm2:2543](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2543)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: bgzf.h:84 (klib: bgzf_open)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=en#line-84) · [LMX adapter: seq.lm2:2543](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2543)


<a id="method-capi_82e5a7ae726769ca"></a>
## `bgzf_read`

Read up to _length_ bytes from the file storing into _data_.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fp` | `@BGZF` | BGZF file handler |
| `data` | `@` | data array to read into |
| `length` | `native_ssize_t` | size of data to read |

**LMX result type:** `native_ssize_t`.

```c
ssize_t bgzf_read ( BGZF * fp , void * data , ssize_t length )
```

**Result:** number of bytes actually read; 0 on end-of-file and -1 on error

**Call shape [`bgzf_read`](../seq.lm2#L3516):**

```lm2
seq\klib\bgzf_read(input_fp input_data input_length)
```

**C implementation:** [bgzf.c:363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=en#line-363)

Source: [bgzf.h:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=en#line-94) · [LMX adapter: seq.lm2:3505](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3505) · [bgzf.h:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=en#line-102) · [LMX adapter: seq.lm2:3505](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3505)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: bgzf.h:102 (klib: bgzf_read)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=en#line-102) · [LMX adapter: seq.lm2:3505](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3505)


<a id="method-capi_787f4bf5c702b0f4"></a>
## `bgzf_read_block`

Read the next BGZF block.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fp` | `@BGZF` | Blocked-gzip stream state containing the file handle and compressed/uncompressed block buffers. † |

**LMX result type:** `int`.

```c
int bgzf_read_block ( BGZF * fp )
```

**Native result:** `int`.

**Call shape [`bgzf_read_block`](../seq.lm2#L4278):**

```lm2
seq\klib\bgzf_read_block(input_fp)
```

**C implementation:** [bgzf.c:328](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=en#line-328)

Source: [bgzf.h:187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=en#line-187) · [LMX adapter: seq.lm2:4245](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4245) · [bgzf.h:190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=en#line-190) · [LMX adapter: seq.lm2:4245](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4245)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: bgzf.h:190 (klib: bgzf_read_block)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=en#line-190) · [LMX adapter: seq.lm2:4245](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4245)


<a id="method-capi_193863d0615ac20f"></a>
## `bgzf_seek`

Set the file to read from the location specified by _pos_.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fp` | `@BGZF` | BGZF file handler |
| `pos` | `int64_t` | virtual file offset returned by bgzf_tell() |
| `whence` | `int` | must be SEEK_SET |

**LMX result type:** `int64_t`.

```c
int64_t bgzf_seek ( BGZF * fp , int64_t pos , int whence )
```

**Result:** 0 on success and -1 on error

**Call shape [`bgzf_seek`](../seq.lm2#L3471):**

```lm2
seq\klib\bgzf_seek(input_fp input_pos input_whence)
```

**C implementation:** [bgzf.c:472](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=en#line-472)

Source: [bgzf.h:127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=en#line-127) · [LMX adapter: seq.lm2:3460](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3460) · [bgzf.h:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=en#line-135) · [LMX adapter: seq.lm2:3460](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3460)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: bgzf.h:135 (klib: bgzf_seek)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=en#line-135) · [LMX adapter: seq.lm2:3460](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3460)


<a id="method-capi_c133e6ae9c5c5404"></a>
## `bgzf_set_cache_size`

Set the cache size. Only effective when compiled with -DBGZF_CACHE.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fp` | `@BGZF` | BGZF file handler |
| `size` | `int` | size of cache in bytes; 0 to disable caching (default) |

```c
void bgzf_set_cache_size ( BGZF * fp , int size )
```

**Native result:** `void`.

**Call shape [`bgzf_set_cache_size`](../seq.lm2#L3455):**

```lm2
seq\klib\bgzf_set_cache_size(input_fp input_size)
```

**C implementation:** [bgzf.c:455](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=en#line-455)

Source: [bgzf.h:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=en#line-157) · [LMX adapter: seq.lm2:3448](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3448) · [bgzf.h:163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=en#line-163) · [LMX adapter: seq.lm2:3448](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3448)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: bgzf.h:163 (klib: bgzf_set_cache_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=en#line-163) · [LMX adapter: seq.lm2:3448](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3448)


<a id="method-capi_bbe2962e08dbdaca"></a>
## `bgzf_write`

Write _length_ bytes from _data_ to the file.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fp` | `@BGZF` | BGZF file handler |
| `data` | `const: @` | data array to write |
| `length` | `native_ssize_t` | size of data to write |

**LMX result type:** `native_ssize_t`.

```c
ssize_t bgzf_write ( BGZF * fp , const void * data , ssize_t length )
```

**Result:** number of bytes actually written; -1 on error

**Call shape [`bgzf_write`](../seq.lm2#L3443):**

```lm2
seq\klib\bgzf_write(input_fp input_data input_length)
```

**C implementation:** [bgzf.c:414](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=en#line-414)

Source: [bgzf.h:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=en#line-104) · [LMX adapter: seq.lm2:3432](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3432) · [bgzf.h:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=en#line-112) · [LMX adapter: seq.lm2:3432](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3432)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: bgzf.h:112 (klib: bgzf_write)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=en#line-112) · [LMX adapter: seq.lm2:3432](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3432)


<a id="method-capi_97684286baa2bfe7"></a>
## `calloc2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n_row` | `int` | Number of separately allocated rows in the two-dimensional array. † |
| `n_col` | `int` | Number of zero-initialized elements in each row. † |
| `size` | `int` | Size in bytes of one array element. † |

**LMX result type:** `@@`.

```c
static inline void * * calloc2 ( int n_row , int n_col , int size )
```

**Native result:** `void * *`.

**Call shape [`calloc2`](../seq.lm2#L2699):**

```lm2
seq\klib\calloc2(input_n_row input_n_col input_size)
```

**Implementation in header:** [khmm.h:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=en#line-97) · [LMX adapter: seq.lm2:2690](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2690)

Source: [khmm.h:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=en#line-97) · [LMX adapter: seq.lm2:2690](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2690)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: khmm.h:97 (klib: calloc2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=en#line-97) · [LMX adapter: seq.lm2:2690](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2690)


<a id="method-capi_38d28ecff2186262"></a>
## `hmm_Q`

the Q function that should be maximized in EM

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hp` | `const: @hmm_par_t` | Hidden Markov model parameters: state and symbol counts, transition probabilities and emission probabilities. † |
| `he` | `const: @hmm_exp_t` | Expected transition and emission counts, together with the cached EM objective contribution. † |

**LMX result type:** `FLOAT`.

```c
FLOAT hmm_Q ( const hmm_par_t * hp , const hmm_exp_t * he )
```

**Native result:** `FLOAT`.

**Call shape [`hmm_Q`](../seq.lm2#L3705):**

```lm2
seq\klib\hmm_Q(input_hp input_he)
```

<details>
<summary>Details from the library documentation</summary>

the EM-Q function

</details>

**C implementation:** [khmm.c:363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=en#line-363)

Source: [khmm.c:361](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=en#line-361) · [khmm.h:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=en#line-88) · [LMX adapter: seq.lm2:3695](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3695) · [khmm.h:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=en#line-89) · [LMX adapter: seq.lm2:3695](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3695)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: khmm.h:89 (klib: hmm_Q)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=en#line-89) · [LMX adapter: seq.lm2:3695](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3695)


<a id="method-capi_8ab9b8dd7b27c47c"></a>
## `hmm_Q0`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hp` | `const: @hmm_par_t` | Hidden Markov model parameters: state and symbol counts, transition probabilities and emission probabilities. † |
| `he` | `@hmm_exp_t` | Expected transition and emission counts, together with the cached EM objective contribution. † |

**LMX result type:** `FLOAT`.

```c
FLOAT hmm_Q0 ( const hmm_par_t * hp , hmm_exp_t * he )
```

**Native result:** `FLOAT`.

**Call shape [`hmm_Q0`](../seq.lm2#L3764):**

```lm2
seq\klib\hmm_Q0(input_hp input_he)
```

**C implementation:** [khmm.c:326](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=en#line-326)

Source: [khmm.h:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=en#line-90) · [LMX adapter: seq.lm2:3756](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3756)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: khmm.h:90 (klib: hmm_Q0)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=en#line-90) · [LMX adapter: seq.lm2:3756](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3756)


<a id="method-capi_4d0108a8a1c8b39a"></a>
## `hmm_Viterbi`

Viterbi, forward and backward algorithms

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hp` | `const: @hmm_par_t` | Hidden Markov model parameters: state and symbol counts, transition probabilities and emission probabilities. † |
| `hd` | `@hmm_data_t` | Observation-sequence state containing symbols, forward/backward tables and decoded state paths. † |

**LMX result type:** `FLOAT`.

```c
FLOAT hmm_Viterbi ( const hmm_par_t * hp , hmm_data_t * hd )
```

**Native result:** `FLOAT`.

**Call shape [`hmm_Viterbi`](../seq.lm2#L3720):**

```lm2
seq\klib\hmm_Viterbi(input_hp input_hd)
```

<details>
<summary>Details from the library documentation</summary>

Viterbi algorithm

</details>

**C implementation:** [khmm.c:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=en#line-83)

Source: [khmm.c:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=en#line-81) · [khmm.h:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=en#line-73) · [LMX adapter: seq.lm2:3710](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3710) · [khmm.h:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=en#line-74) · [LMX adapter: seq.lm2:3710](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3710)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: khmm.h:74 (klib: hmm_Viterbi)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=en#line-74) · [LMX adapter: seq.lm2:3710](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3710)


<a id="method-capi_cdb1f0d3d77383c2"></a>
## `hmm_add_expect`

add he0 counts to he1 counts

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `he0` | `const: @hmm_exp_t` | Source expected counts added to the destination statistics. † |
| `he1` | `@hmm_exp_t` | In/out expected counts accumulating the source statistics. † |

```c
void hmm_add_expect ( const hmm_exp_t * he0 , hmm_exp_t * he1 )
```

**Native result:** `void`.

**Call shape [`hmm_add_expect`](../seq.lm2#L3641):**

```lm2
seq\klib\hmm_add_expect(input_he0 input_he1)
```

<details>
<summary>Details from the library documentation</summary>

add he0 to he1

</details>

**C implementation:** [khmm.c:346](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=en#line-346)

Source: [khmm.c:344](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=en#line-344) · [khmm.h:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=en#line-86) · [LMX adapter: seq.lm2:3634](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3634) · [khmm.h:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=en#line-87) · [LMX adapter: seq.lm2:3634](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3634)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: khmm.h:87 (klib: hmm_add_expect)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=en#line-87) · [LMX adapter: seq.lm2:3634](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3634)


<a id="method-capi_0606e983e49f42ba"></a>
## `hmm_backward`

backward algorithm

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hp` | `const: @hmm_par_t` | Hidden Markov model parameters: state and symbol counts, transition probabilities and emission probabilities. † |
| `hd` | `@hmm_data_t` | Observation-sequence state containing symbols, forward/backward tables and decoded state paths. † |

```c
void hmm_backward ( const hmm_par_t * hp , hmm_data_t * hd )
```

**Native result:** `void`.

**Call shape [`hmm_backward`](../seq.lm2#L3733):**

```lm2
seq\klib\hmm_backward(input_hp input_hd)
```

**C implementation:** [khmm.c:210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=en#line-210)

Source: [khmm.c:208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=en#line-208) · [khmm.h:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=en#line-77) · [LMX adapter: seq.lm2:3724](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3724)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: khmm.h:77 (klib: hmm_backward)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=en#line-77) · [LMX adapter: seq.lm2:3724](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3724)


<a id="method-capi_a34e58252f35fa8b"></a>
## `hmm_delete_data`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hd` | `@hmm_data_t` | Observation-sequence state containing symbols, forward/backward tables and decoded state paths. † |

```c
void hmm_delete_data ( hmm_data_t * hd )
```

**Native result:** `void`.

**Call shape [`hmm_delete_data`](../seq.lm2#L4360):**

```lm2
seq\klib\hmm_delete_data(input_hd)
```

**C implementation:** [khmm.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=en#line-46)

Source: [khmm.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=en#line-69) · [LMX adapter: seq.lm2:4355](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4355)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: khmm.h:69 (klib: hmm_delete_data)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=en#line-69) · [LMX adapter: seq.lm2:4355](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4355)


<a id="method-capi_b4ecf8377bdac2a5"></a>
## `hmm_delete_exp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `he` | `@hmm_exp_t` | Expected transition and emission counts, together with the cached EM objective contribution. † |

```c
void hmm_delete_exp ( hmm_exp_t * he )
```

**Native result:** `void`.

**Call shape [`hmm_delete_exp`](../seq.lm2#L4369):**

```lm2
seq\klib\hmm_delete_exp(input_he)
```

**C implementation:** [khmm.c:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=en#line-71)

Source: [khmm.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=en#line-72) · [LMX adapter: seq.lm2:4365](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4365)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: khmm.h:72 (klib: hmm_delete_exp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=en#line-72) · [LMX adapter: seq.lm2:4365](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4365)


<a id="method-capi_7fcbac7ebdf22e16"></a>
## `hmm_delete_par`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hp` | `@hmm_par_t` | Hidden Markov model parameters: state and symbol counts, transition probabilities and emission probabilities. † |

```c
void hmm_delete_par ( hmm_par_t * hp )
```

**Native result:** `void`.

**Call shape [`hmm_delete_par`](../seq.lm2#L4379):**

```lm2
seq\klib\hmm_delete_par(input_hp)
```

**C implementation:** [khmm.c:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=en#line-24)

Source: [khmm.h:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=en#line-66) · [LMX adapter: seq.lm2:4374](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4374)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: khmm.h:66 (klib: hmm_delete_par)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=en#line-66) · [LMX adapter: seq.lm2:4374](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4374)


<a id="method-capi_52e3a753c87ca7f4"></a>
## `hmm_expect`

expected counts of transitions and emissions

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hp` | `const: @hmm_par_t` | Hidden Markov model parameters: state and symbol counts, transition probabilities and emission probabilities. † |
| `hd` | `const: @hmm_data_t` | Observation-sequence state containing symbols, forward/backward tables and decoded state paths. † |

**LMX result type:** `@hmm_exp_t`.

```c
hmm_exp_t * hmm_expect ( const hmm_par_t * hp , const hmm_data_t * hd )
```

**Native result:** `hmm_exp_t *`.

**Call shape [`hmm_expect`](../seq.lm2#L3670):**

```lm2
seq\klib\hmm_expect(input_hp input_hd)
```

<details>
<summary>Details from the library documentation</summary>

expected counts

</details>

**C implementation:** [khmm.c:297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=en#line-297)

Source: [khmm.c:295](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=en#line-295) · [khmm.h:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=en#line-84) · [LMX adapter: seq.lm2:3660](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3660) · [khmm.h:85](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=en#line-85) · [LMX adapter: seq.lm2:3660](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3660)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: khmm.h:85 (klib: hmm_expect)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=en#line-85) · [LMX adapter: seq.lm2:3660](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3660)


<a id="method-capi_8389c1ec5280e5e2"></a>
## `hmm_forward`

forward algorithm

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hp` | `const: @hmm_par_t` | Hidden Markov model parameters: state and symbol counts, transition probabilities and emission probabilities. † |
| `hd` | `@hmm_data_t` | Observation-sequence state containing symbols, forward/backward tables and decoded state paths. † |

```c
void hmm_forward ( const hmm_par_t * hp , hmm_data_t * hd )
```

**Native result:** `void`.

**Call shape [`hmm_forward`](../seq.lm2#L3742):**

```lm2
seq\klib\hmm_forward(input_hp input_hd)
```

**C implementation:** [khmm.c:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=en#line-145)

Source: [khmm.c:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=en#line-143) · [khmm.h:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=en#line-76) · [LMX adapter: seq.lm2:3724](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3724)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: khmm.h:76 (klib: hmm_forward)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=en#line-76) · [LMX adapter: seq.lm2:3724](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3724)


<a id="method-capi_f29b7270c41e4a0e"></a>
## `hmm_lk`

log-likelihood of the observations (natural based)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hd` | `const: @hmm_data_t` | Observation-sequence state containing symbols, forward/backward tables and decoded state paths. † |

**LMX result type:** `FLOAT`.

```c
FLOAT hmm_lk ( const hmm_data_t * hd )
```

**Native result:** `FLOAT`.

**Call shape [`hmm_lk`](../seq.lm2#L4290):**

```lm2
seq\klib\hmm_lk(input_hd)
```

<details>
<summary>Details from the library documentation</summary>

log-likelihood of the observation

</details>

**C implementation:** [khmm.c:245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=en#line-245)

Source: [khmm.c:243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=en#line-243) · [khmm.h:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=en#line-78) · [LMX adapter: seq.lm2:4283](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4283) · [khmm.h:79](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=en#line-79) · [LMX adapter: seq.lm2:4283](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4283)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: khmm.h:79 (klib: hmm_lk)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=en#line-79) · [LMX adapter: seq.lm2:4283](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4283)


<a id="method-capi_56c17ecfddd8f7d6"></a>
## `hmm_new_data`

initialize and destroy hmm_data_t

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `L` | `int` | Number of observed or simulated symbols in the sequence. † |
| `seq` | `const: @char` | Encoded observation symbols whose likelihood and state path will be analysed. † |
| `hp` | `const: @hmm_par_t` | Hidden Markov model parameters: state and symbol counts, transition probabilities and emission probabilities. † |

**LMX result type:** `@hmm_data_t`.

```c
hmm_data_t * hmm_new_data ( int L , const char * seq , const hmm_par_t * hp )
```

**Native result:** `hmm_data_t *`.

**Call shape [`hmm_new_data`](../seq.lm2#L3242):**

```lm2
seq\klib\hmm_new_data(input_L input_seq input_hp)
```

<details>
<summary>Details from the library documentation</summary>

new/delete hmm_data_t

</details>

**C implementation:** [khmm.c:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=en#line-37)

Source: [khmm.c:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=en#line-35) · [khmm.h:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=en#line-67) · [LMX adapter: seq.lm2:3231](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3231) · [khmm.h:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=en#line-68) · [LMX adapter: seq.lm2:3231](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3231)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: khmm.h:68 (klib: hmm_new_data)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=en#line-68) · [LMX adapter: seq.lm2:3231](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3231)


<a id="method-capi_eef47ff45daf158f"></a>
## `hmm_new_exp`

initialize and destroy hmm_exp_t

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hp` | `const: @hmm_par_t` | Hidden Markov model parameters: state and symbol counts, transition probabilities and emission probabilities. † |

**LMX result type:** `@hmm_exp_t`.

```c
hmm_exp_t * hmm_new_exp ( const hmm_par_t * hp )
```

**Native result:** `hmm_exp_t *`.

**Call shape [`hmm_new_exp`](../seq.lm2#L4302):**

```lm2
seq\klib\hmm_new_exp(input_hp)
```

<details>
<summary>Details from the library documentation</summary>

new/delete hmm_exp_t

</details>

**C implementation:** [khmm.c:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=en#line-60)

Source: [khmm.c:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=en#line-58) · [khmm.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=en#line-70) · [LMX adapter: seq.lm2:4295](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4295) · [khmm.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=en#line-71) · [LMX adapter: seq.lm2:4295](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4295)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: khmm.h:71 (klib: hmm_new_exp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=en#line-71) · [LMX adapter: seq.lm2:4295](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4295)


<a id="method-capi_146269dc5da7c7de"></a>
## `hmm_new_par`

initialize and destroy hmm_par_t

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `int` | Number of possible observation symbols in the model alphabet. † |
| `n` | `int` | Number of hidden states in the model. † |

**LMX result type:** `@hmm_par_t`.

```c
hmm_par_t * hmm_new_par ( int m , int n )
```

**Native result:** `hmm_par_t *`.

**Call shape [`hmm_new_par`](../seq.lm2#L2686):**

```lm2
seq\klib\hmm_new_par(input_m input_n)
```

<details>
<summary>Details from the library documentation</summary>

new/delete hmm_par_t

</details>

**C implementation:** [khmm.c:10](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=en#line-10)

Source: [khmm.c:8](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=en#line-8) · [khmm.h:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=en#line-64) · [LMX adapter: seq.lm2:2678](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2678) · [khmm.h:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=en#line-65) · [LMX adapter: seq.lm2:2678](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2678)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: khmm.h:65 (klib: hmm_new_par)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=en#line-65) · [LMX adapter: seq.lm2:2678](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2678)


<a id="method-capi_896d6db68f4a1387"></a>
## `hmm_post_decode`

posterior decoding

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hp` | `const: @hmm_par_t` | Hidden Markov model parameters: state and symbol counts, transition probabilities and emission probabilities. † |
| `hd` | `@hmm_data_t` | Observation-sequence state containing symbols, forward/backward tables and decoded state paths. † |

```c
void hmm_post_decode ( const hmm_par_t * hp , hmm_data_t * hd )
```

**Native result:** `void`.

**Call shape [`hmm_post_decode`](../seq.lm2#L3751):**

```lm2
seq\klib\hmm_post_decode(input_hp input_hd)
```

**C implementation:** [khmm.c:264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=en#line-264)

Source: [khmm.c:262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=en#line-262) · [khmm.h:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=en#line-82) · [LMX adapter: seq.lm2:3724](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3724) · [khmm.h:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=en#line-83) · [LMX adapter: seq.lm2:3724](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3724)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: khmm.h:83 (klib: hmm_post_decode)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=en#line-83) · [LMX adapter: seq.lm2:3724](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3724)


<a id="method-capi_d49a601b24731755"></a>
## `hmm_post_state`

posterior probability at the position on the sequence

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hp` | `const: @hmm_par_t` | Hidden Markov model parameters: state and symbol counts, transition probabilities and emission probabilities. † |
| `hd` | `const: @hmm_data_t` | Observation-sequence state containing symbols, forward/backward tables and decoded state paths. † |
| `u` | `int` | One-based position in the observation sequence for which posterior state probabilities are calculated. † |
| `prob` | `@FLOAT` | Output array receiving one posterior probability per hidden state. † |

**LMX result type:** `FLOAT`.

```c
FLOAT hmm_post_state ( const hmm_par_t * hp , const hmm_data_t * hd , int u , FLOAT * prob )
```

**Native result:** `FLOAT`.

**Call shape [`hmm_post_state`](../seq.lm2#L3690):**

```lm2
seq\klib\hmm_post_state(input_hp input_hd input_u input_prob)
```

<details>
<summary>Details from the library documentation</summary>

posterior probability of states

</details>

**C implementation:** [khmm.c:286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=en#line-286)

Source: [khmm.c:284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=en#line-284) · [khmm.h:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=en#line-80) · [LMX adapter: seq.lm2:3675](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3675) · [khmm.h:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=en#line-81) · [LMX adapter: seq.lm2:3675](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3675)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: khmm.h:81 (klib: hmm_post_state)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=en#line-81) · [LMX adapter: seq.lm2:3675](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3675)


<a id="method-capi_4fb2bac07983c619"></a>
## `hmm_pre_backward`

precalculate hp->ae

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hp` | `@hmm_par_t` | Hidden Markov model parameters: state and symbol counts, transition probabilities and emission probabilities. † |

```c
void hmm_pre_backward ( hmm_par_t * hp )
```

**Native result:** `void`.

**Call shape [`hmm_pre_backward`](../seq.lm2#L4386):**

```lm2
seq\klib\hmm_pre_backward(input_hp)
```

**C implementation:** [khmm.c:194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=en#line-194)

Source: [khmm.c:192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=en#line-192) · [khmm.h:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=en#line-75) · [LMX adapter: seq.lm2:4374](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4374)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: khmm.h:75 (klib: hmm_pre_backward)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=en#line-75) · [LMX adapter: seq.lm2:4374](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4374)


<a id="method-capi_d936d36d9ec5b7c2"></a>
## `hmm_simulate`

simulate sequences

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hp` | `const: @hmm_par_t` | Hidden Markov model parameters: state and symbol counts, transition probabilities and emission probabilities. † |
| `L` | `int` | Number of observed or simulated symbols in the sequence. † |

**LMX result type:** `@char`.

```c
char * hmm_simulate ( const hmm_par_t * hp , int L )
```

**Native result:** `char *`.

**Call shape [`hmm_simulate`](../seq.lm2#L3655):**

```lm2
seq\klib\hmm_simulate(input_hp input_L)
```

<details>
<summary>Details from the library documentation</summary>

simulate sequence

</details>

**C implementation:** [khmm.c:386](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=en#line-386)

Source: [khmm.c:384](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=en#line-384) · [khmm.h:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=en#line-91) · [LMX adapter: seq.lm2:3646](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3646) · [khmm.h:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=en#line-92) · [LMX adapter: seq.lm2:3646](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3646)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: khmm.h:92 (klib: hmm_simulate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=en#line-92) · [LMX adapter: seq.lm2:3646](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3646)


<a id="method-capi_2b30ff58570fae00"></a>
## `kba_alloc`

Allocate memory from a blocked arena

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `kba` | `@` | Block-arena allocator state containing allocated chunks and the saved allocation checkpoint. † |
| `len` | `uint` | size of the memory to allocate |
| `aln` | `uint` | alignment; must be power of 2 |

**LMX result type:** `@`.

```c
void * kba_alloc ( void * kba , unsigned len , unsigned aln )
```

**Result:** pointer to the memory on success; NULL on insufficient memory or
when len is longer than block length

**Call shape [`kba_alloc`](../seq.lm2#L3612):**

```lm2
seq\klib\kba_alloc(input_kba input_len input_aln)
```

**C implementation:** [kbarena.c:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.c&lang=en#line-62)

Source: [kbarena.h:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.h&lang=en#line-22) · [LMX adapter: seq.lm2:3601](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3601) · [kbarena.h:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.h&lang=en#line-31) · [LMX adapter: seq.lm2:3601](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3601)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_f6d2f072a45130d1"></a>
## `kba_capacity`

Get the capacity in byte

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ba_` | `const: @` | Block-arena allocator state containing allocated chunks and the saved allocation checkpoint. † |

**LMX result type:** `size_t`.

```c
size_t kba_capacity ( const void * ba_ )
```

**Native result:** `size_t`.

**Call shape [`kba_capacity`](../seq.lm2#L2574):**

```lm2
seq\klib\kba_capacity(input_ba_)
```

**C implementation:** [kbarena.c:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.c&lang=en#line-52)

Source: [kbarena.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.h&lang=en#line-39) · [LMX adapter: seq.lm2:2567](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2567) · [kbarena.h:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.h&lang=en#line-40) · [LMX adapter: seq.lm2:2567](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2567)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_7618572d6b658ce5"></a>
## `kba_destroy`

Destroy a blocked arena

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `kba` | `@` | Block-arena allocator state containing allocated chunks and the saved allocation checkpoint. † |

```c
void kba_destroy ( void * kba )
```

**Native result:** `void`.

**Call shape [`kba_destroy`](../seq.lm2#L4195):**

```lm2
seq\klib\kba_destroy(input_kba)
```

**C implementation:** [kbarena.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.c&lang=en#line-42)

Source: [kbarena.h:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.h&lang=en#line-19) · [LMX adapter: seq.lm2:4190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4190) · [kbarena.h:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.h&lang=en#line-20) · [LMX adapter: seq.lm2:4190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4190)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_bd8c66105a13329d"></a>
## `kba_init`

Initialize a blocked arena

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `blen` | `uint` | block length in bytes |

**LMX result type:** `@`.

```c
void * kba_init ( unsigned blen )
```

**Result:** pointer to a blocked arena

**Call shape [`kba_init`](../seq.lm2#L4510):**

```lm2
seq\klib\kba_init(input_blen)
```

**C implementation:** [kbarena.c:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.c&lang=en#line-29)

Source: [kbarena.h:10](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.h&lang=en#line-10) · [LMX adapter: seq.lm2:4503](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4503) · [kbarena.h:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.h&lang=en#line-17) · [LMX adapter: seq.lm2:4503](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4503)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_45db50e4dcaf93f8"></a>
## `kba_restore`

Restore the state (effectively free all memory allocated after the pairing save)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `kba` | `@` | Block-arena allocator state containing allocated chunks and the saved allocation checkpoint. † |

**LMX result type:** `int`.

```c
int kba_restore ( void * kba )
```

**Native result:** `int`.

**Call shape [`kba_restore`](../seq.lm2#L4180):**

```lm2
seq\klib\kba_restore(input_kba)
```

**C implementation:** [kbarena.c:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.c&lang=en#line-96)

Source: [kbarena.h:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.h&lang=en#line-36) · [LMX adapter: seq.lm2:4174](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4174) · [kbarena.h:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.h&lang=en#line-37) · [LMX adapter: seq.lm2:4174](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4174)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_ef03f2a5b75c09d2"></a>
## `kba_save`

Save the state

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `kba` | `@` | Block-arena allocator state containing allocated chunks and the saved allocation checkpoint. † |

**LMX result type:** `int`.

```c
int kba_save ( void * kba )
```

**Native result:** `int`.

**Call shape [`kba_save`](../seq.lm2#L4186):**

```lm2
seq\klib\kba_save(input_kba)
```

**C implementation:** [kbarena.c:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.c&lang=en#line-86)

Source: [kbarena.h:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.h&lang=en#line-33) · [LMX adapter: seq.lm2:4174](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4174) · [kbarena.h:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.h&lang=en#line-34) · [LMX adapter: seq.lm2:4174](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4174)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_7df32c931ac1efdd"></a>
## `kbi_DNAcount64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `y` | `uint64_t` | Packed DNA symbols encoded with two bits per nucleotide. † |
| `c` | `int` | Two-bit nucleotide code whose occurrences are counted. † |

**LMX result type:** `uint64_t`.

```c
static inline uint64_t kbi_DNAcount64 ( uint64_t y , int c )
```

**Native result:** `uint64_t`.

**Call shape [`kbi_DNAcount64`](../seq.lm2#L4116):**

```lm2
seq\klib\kbi_DNAcount64(input_y input_c)
```

**Implementation in header:** [kbit.h:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbit.h&lang=en#line-13) · [LMX adapter: seq.lm2:4109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4109)

Source: [kbit.h:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbit.h&lang=en#line-13) · [LMX adapter: seq.lm2:4109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4109)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_b4d0dbe3a1b44fd8"></a>
## `kbi_popcount64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `y` | `uint64_t` | 64-bit word whose one bits are counted. † |

**LMX result type:** `uint64_t`.

```c
static inline uint64_t kbi_popcount64 ( uint64_t y )
```

**Native result:** `uint64_t`.

**Call shape [`kbi_popcount64`](../seq.lm2#L4538):**

```lm2
seq\klib\kbi_popcount64(input_y)
```

<a id="worked-capi_b4d0dbe3a1b44fd8"></a>
**LMX example · `kbi_popcount64`**

Compare the result of `kbi_popcount64` with a threshold of 16, including the boundary.

```lm2
uint64_t: measured := seq\klib\kbi_popcount64(y)
int: atLeast16 := measured >= 16
```

The test is false for 15 and true for 16. The measured value remains available.

**Implementation in header:** [kbit.h:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbit.h&lang=en#line-6) · [LMX adapter: seq.lm2:4533](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4533)

Source: [kbit.h:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbit.h&lang=en#line-6) · [LMX adapter: seq.lm2:4533](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4533)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_6bfaf7ab6ec12b22"></a>
## `kcalloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `km` | `@` | Memory-pool allocator state, or null for the standard allocation path where supported. † |
| `count` | `size_t` | Number of zero-initialized elements to allocate. † |
| `size` | `size_t` | Size of one allocated element in bytes. † |

**LMX result type:** `@`.

```c
void * kcalloc ( void * km , size_t count , size_t size )
```

**Native result:** `void *`.

**Call shape [`kcalloc`](../seq.lm2#L3596):**

```lm2
seq\klib\kcalloc(input_km input_count input_size)
```

**C implementation:** [kalloc.c:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.c&lang=en#line-157)

Source: [kalloc.h:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.h&lang=en#line-17) · [LMX adapter: seq.lm2:3587](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3587)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_7ed11dd71058eaf8"></a>
## `kclose`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `handle` | `@` | Opaque opened-input handle whose associated resources are released. † |

**LMX result type:** `int`.

```c
int kclose ( void * handle )
```

**Native result:** `int`.

**Call shape [`kclose`](../seq.lm2#L4170):**

```lm2
seq\klib\kclose(input_handle)
```

**C implementation:** [kopen.c:305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkopen.c&lang=en#line-305)

Source: [kopen.h:8](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Flmx%2Fkopen.h&lang=en#line-8) · [LMX adapter: seq.lm2:4165](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4165)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_bb652c4c124466ac"></a>
## `ke_core_sstq`

Compute eigenvalues and eigenvectors for a tridiagonal matrix

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | dimension |
| `b` | `@double` | diagonal and eigenvalues on return ([n]; in & out) |
| `c` | `@double` | subdiagonal ([n]; in) |
| `q` | `@double` | transformation matrix and eigenvectors on return ([n*n]; in & out) |
| `cal_ev` | `int` | compute eigenvectors or not (faster without vectors) |
| `eps` | `double` | precision |
| `l` | `int` | max iterations |

**LMX result type:** `int`.

```c
int ke_core_sstq ( int n , double * b , double * c , double * q , int cal_ev , double eps , int l )
```

**Result:** 0 on success; KE_EXCESS_ITER if too many iterations

**Call shape [`ke_core_sstq`](../seq.lm2#L3348):**

```lm2
seq\klib\ke_core_sstq(input_n input_b input_c input_q input_cal_ev input_eps input_l)
```

**C implementation:** [keigen.c:79](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkeigen.c&lang=en#line-79)

Source: [keigen.h:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkeigen.h&lang=en#line-34) · [LMX adapter: seq.lm2:3329](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3329) · [keigen.h:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkeigen.h&lang=en#line-47) · [LMX adapter: seq.lm2:3329](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3329)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_151dd692a6911762"></a>
## `ke_core_strq`

Transform a real symmetric matrix to a tridiagonal matrix

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | dimension |
| `q` | `@double` | input matrix and transformation matrix ([n*n]; in & out) |
| `b` | `@double` | diagonal ([n]; out) |
| `c` | `@double` | subdiagonal ([n]; out) |

```c
void ke_core_strq ( int n , double * q , double * b , double * c )
```

**Native result:** `void`.

**Call shape [`ke_core_strq`](../seq.lm2#L3324):**

```lm2
seq\klib\ke_core_strq(input_n input_q input_b input_c)
```

**C implementation:** [keigen.c:5](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkeigen.c&lang=en#line-5)

Source: [keigen.h:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkeigen.h&lang=en#line-24) · [LMX adapter: seq.lm2:3313](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3313) · [keigen.h:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkeigen.h&lang=en#line-32) · [LMX adapter: seq.lm2:3313](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3313)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_7a7904e9de8bd086"></a>
## `ke_destroy`

free memory allocated during parsing

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ke` | `@kexpr_t` | Parsed expression containing its operators, variables and bound function values. † |

```c
void ke_destroy ( kexpr_t * ke )
```

**Native result:** `void`.

**Call shape [`ke_destroy`](../seq.lm2#L4415):**

```lm2
seq\klib\ke_destroy(input_ke)
```

**C implementation:** [kexpr.c:421](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.c&lang=en#line-421)

Source: [kexpr.h:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.h&lang=en#line-34) · [LMX adapter: seq.lm2:4410](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4410) · [kexpr.h:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.h&lang=en#line-35) · [LMX adapter: seq.lm2:4410](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4410)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_dfbe229775c63c57"></a>
## `ke_eigen_sd`

Compute eigenvalues/vectors for a dense symmetric matrix

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | dimension |
| `a` | `@double` | input matrix and eigenvalues on return ([n*n]; in & out) |
| `v` | `@double` | eigenvalues ([n]; out) |
| `cal_ev` | `int` | compute eigenvectos or not (faster without vectors) |
| `eps` | `double` | precision (<=0 for default) |
| `max_iter` | `int` | Maximum number of iterations allowed by the eigenvalue solver. † |

**LMX result type:** `int`.

```c
int ke_eigen_sd ( int n , double * a , double * v , int cal_ev , double eps , int max_iter )
```

**Result:** 0 on success; KE_EXCESS_ITER if too many iterations

**Call shape [`ke_eigen_sd`](../seq.lm2#L3308):**

```lm2
seq\klib\ke_eigen_sd(input_n input_a input_v input_cal_ev input_eps input_max_iter)
```

**C implementation:** [keigen.c:175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkeigen.c&lang=en#line-175)

Source: [keigen.h:10](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkeigen.h&lang=en#line-10) · [LMX adapter: seq.lm2:3291](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3291) · [keigen.h:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkeigen.h&lang=en#line-22) · [LMX adapter: seq.lm2:3291](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3291)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_54aa953f83028ec5"></a>
## `ke_eval`

evaluate expression; return error code; final value is returned via pointers

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ke` | `const: @kexpr_t` | Parsed expression containing its operators, variables and bound function values. † |
| `_i` | `@int64_t` | Receives the evaluated value when the expression result is an integer. † |
| `_r` | `@double` | Receives the evaluated value when the expression result is real. † |
| `_s` | `const: @@char` | Receives the string pointer when the expression result is textual. † |
| `ret_type` | `@int` | Receives the evaluated result's type discriminator. † |

**LMX result type:** `int`.

```c
int ke_eval ( const kexpr_t * ke , int64_t * _i , double * _r , const char * * _s , int * ret_type )
```

**Native result:** `int`.

**Call shape [`ke_eval`](../seq.lm2#L3806):**

```lm2
seq\klib\ke_eval(input_ke input__i input__r input__s input_ret_type)
```

**C implementation:** [kexpr.c:366](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.c&lang=en#line-366)

Source: [kexpr.h:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.h&lang=en#line-56) · [LMX adapter: seq.lm2:3792](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3792) · [kexpr.h:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.h&lang=en#line-57) · [LMX adapter: seq.lm2:3792](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3792)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_204bff263cf8d2cf"></a>
## `ke_eval_int`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ke` | `const: @kexpr_t` | Parsed expression containing its operators, variables and bound function values. † |
| `err` | `@int` | Receives parsing or evaluation error information. † |

**LMX result type:** `int64_t`.

```c
int64_t ke_eval_int ( const kexpr_t * ke , int * err )
```

**Native result:** `int64_t`.

**Call shape [`ke_eval_int`](../seq.lm2#L3787):**

```lm2
seq\klib\ke_eval_int(input_ke input_err)
```

**C implementation:** [kexpr.c:401](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.c&lang=en#line-401)

Source: [kexpr.h:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.h&lang=en#line-58) · [LMX adapter: seq.lm2:3780](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3780)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_c4c2774230082fc6"></a>
## `ke_eval_real`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ke` | `const: @kexpr_t` | Parsed expression containing its operators, variables and bound function values. † |
| `err` | `@int` | Receives parsing or evaluation error information. † |

**LMX result type:** `double`.

```c
double ke_eval_real ( const kexpr_t * ke , int * err )
```

**Native result:** `double`.

**Call shape [`ke_eval_real`](../seq.lm2#L3776):**

```lm2
seq\klib\ke_eval_real(input_ke input_err)
```

**C implementation:** [kexpr.c:411](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.c&lang=en#line-411)

Source: [kexpr.h:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.h&lang=en#line-59) · [LMX adapter: seq.lm2:3769](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3769)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_fad7a63f20eb6de0"></a>
## `ke_parse`

parse an expression and return errors in $err

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `_s` | `const: @char` | Expression text to parse into the internal expression representation. † |
| `err` | `@int` | Receives parsing or evaluation error information. † |

**LMX result type:** `@kexpr_t`.

```c
kexpr_t * ke_parse ( const char * _s , int * err )
```

**Native result:** `kexpr_t *`.

**Call shape [`ke_parse`](../seq.lm2#L3075):**

```lm2
seq\klib\ke_parse(input__s input_err)
```

**C implementation:** [kexpr.c:354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.c&lang=en#line-354)

Source: [kexpr.h:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.h&lang=en#line-31) · [LMX adapter: seq.lm2:3067](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3067) · [kexpr.h:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.h&lang=en#line-32) · [LMX adapter: seq.lm2:3067](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3067)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_3315d02ab00bf953"></a>
## `ke_print`

print the expression in Reverse Polish notation (RPN)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ke` | `const: @kexpr_t` | Parsed expression containing its operators, variables and bound function values. † |

```c
void ke_print ( const kexpr_t * ke )
```

**Native result:** `void`.

**Call shape [`ke_print`](../seq.lm2#L4312):**

```lm2
seq\klib\ke_print(input_ke)
```

**C implementation:** [kexpr.c:517](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.c&lang=en#line-517)

Source: [kexpr.h:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.h&lang=en#line-61) · [LMX adapter: seq.lm2:4307](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4307) · [kexpr.h:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.h&lang=en#line-62) · [LMX adapter: seq.lm2:4307](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4307)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_c079b72b7b7175ba"></a>
## `ke_set_default_func`

set default math functions

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ke` | `@kexpr_t` | Parsed expression containing its operators, variables and bound function values. † |

**LMX result type:** `int`.

```c
int ke_set_default_func ( kexpr_t * ke )
```

**Native result:** `int`.

**Call shape [`ke_set_default_func`](../seq.lm2#L4406):**

```lm2
seq\klib\ke_set_default_func(input_ke)
```

**C implementation:** [kexpr.c:494](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.c&lang=en#line-494)

Source: [kexpr.h:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.h&lang=en#line-50) · [LMX adapter: seq.lm2:4400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4400) · [kexpr.h:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.h&lang=en#line-51) · [LMX adapter: seq.lm2:4400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4400)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_c7f2bd29dd19f81a"></a>
## `ke_set_int`

set a variable to integer value and return the occurrence of the variable

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ke` | `@kexpr_t` | Parsed expression containing its operators, variables and bound function values. † |
| `var` | `const: @char` | Name of the expression variable whose value is assigned. † |
| `x` | `int64_t` | Integer, real or string value assigned to the selected expression variable. † |

**LMX result type:** `int`.

```c
int ke_set_int ( kexpr_t * ke , const char * var , int64_t x )
```

**Native result:** `int`.

**Call shape [`ke_set_int`](../seq.lm2#L3911):**

```lm2
seq\klib\ke_set_int(input_ke input_var input_x)
```

**C implementation:** [kexpr.c:432](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.c&lang=en#line-432)

Source: [kexpr.h:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.h&lang=en#line-37) · [LMX adapter: seq.lm2:3901](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3901) · [kexpr.h:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.h&lang=en#line-38) · [LMX adapter: seq.lm2:3901](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3901)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_2152d7fcafceb936"></a>
## `ke_set_real`

set a variable to real value and return the occurrence of the variable

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ke` | `@kexpr_t` | Parsed expression containing its operators, variables and bound function values. † |
| `var` | `const: @char` | Name of the expression variable whose value is assigned. † |
| `x` | `double` | Integer, real or string value assigned to the selected expression variable. † |

**LMX result type:** `int`.

```c
int ke_set_real ( kexpr_t * ke , const char * var , double x )
```

**Native result:** `int`.

**Call shape [`ke_set_real`](../seq.lm2#L3896):**

```lm2
seq\klib\ke_set_real(input_ke input_var input_x)
```

**C implementation:** [kexpr.c:444](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.c&lang=en#line-444)

Source: [kexpr.h:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.h&lang=en#line-40) · [LMX adapter: seq.lm2:3886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3886) · [kexpr.h:41](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.h&lang=en#line-41) · [LMX adapter: seq.lm2:3886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3886)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_d01f5fe0eed0132d"></a>
## `ke_set_real_func1`

set a user-defined function

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ke` | `@kexpr_t` | Parsed expression containing its operators, variables and bound function values. † |
| `name` | `const: @char` | Function name made callable inside parsed expressions. † |
| `func` | `ke_set_real_func1_func_callback` | Native real-valued callback with the function's declared arity. † |

**LMX result type:** `int`.

```c
int ke_set_real_func1 ( kexpr_t * ke , const char * name , double ( * func ) ( double ) )
```

**Native result:** `int`.

**Call shape [`ke_set_real_func1`](../seq.lm2#L3926):**

```lm2
seq\klib\ke_set_real_func1(input_ke input_name input_func)
```

**C implementation:** [kexpr.c:472](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.c&lang=en#line-472)

Source: [kexpr.h:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.h&lang=en#line-46) · [LMX adapter: seq.lm2:3916](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3916) · [kexpr.h:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.h&lang=en#line-47) · [LMX adapter: seq.lm2:3916](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3916)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_17fe4aa4dcc1f7e2"></a>
## `ke_set_real_func2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ke` | `@kexpr_t` | Parsed expression containing its operators, variables and bound function values. † |
| `name` | `const: @char` | Function name made callable inside parsed expressions. † |
| `func` | `ke_set_real_func2_func_callback` | Native real-valued callback with the function's declared arity. † |

**LMX result type:** `int`.

```c
int ke_set_real_func2 ( kexpr_t * ke , const char * name , double ( * func ) ( double , double ) )
```

**Native result:** `int`.

**Call shape [`ke_set_real_func2`](../seq.lm2#L3940):**

```lm2
seq\klib\ke_set_real_func2(input_ke input_name input_func)
```

**C implementation:** [kexpr.c:483](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.c&lang=en#line-483)

Source: [kexpr.h:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.h&lang=en#line-48) · [LMX adapter: seq.lm2:3931](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3931)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_2801ef6b87b2af61"></a>
## `ke_set_str`

set a variable to string value and return the occurrence of the variable

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ke` | `@kexpr_t` | Parsed expression containing its operators, variables and bound function values. † |
| `var` | `const: @char` | Name of the expression variable whose value is assigned. † |
| `x` | `const: @char` | Integer, real or string value assigned to the selected expression variable. † |

**LMX result type:** `int`.

```c
int ke_set_str ( kexpr_t * ke , const char * var , const char * x )
```

**Native result:** `int`.

**Call shape [`ke_set_str`](../seq.lm2#L3881):**

```lm2
seq\klib\ke_set_str(input_ke input_var input_x)
```

**C implementation:** [kexpr.c:456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.c&lang=en#line-456)

Source: [kexpr.h:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.h&lang=en#line-43) · [LMX adapter: seq.lm2:3871](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3871) · [kexpr.h:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.h&lang=en#line-44) · [LMX adapter: seq.lm2:3871](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3871)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_02e4f818aba28355"></a>
## `ke_unset`

mark all variable as unset

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `e` | `@kexpr_t` | Parsed expression containing its operators, variables and bound function values. † |

```c
void ke_unset ( kexpr_t * e )
```

**Native result:** `void`.

**Call shape [`ke_unset`](../seq.lm2#L4396):**

```lm2
seq\klib\ke_unset(input_e)
```

**C implementation:** [kexpr.c:508](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.c&lang=en#line-508)

Source: [kexpr.h:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.h&lang=en#line-53) · [LMX adapter: seq.lm2:4391](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4391) · [kexpr.h:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.h&lang=en#line-54) · [LMX adapter: seq.lm2:4391](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4391)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_267113ae0eade2bf"></a>
## `ketopt`

Parse command-line options and arguments

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@ketopt_t` | status; shall be initialized to KETOPT_INIT on the first call |
| `argc` | `int` | length of argv[] |
| `argv` | `@[]@char` | list of command-line arguments; argv[0] is ignored |
| `permute` | `int` | non-zero to move options ahead of non-option arguments |
| `ostr` | `const: @char` | option string |
| `longopts` | `const: @ko_longopt_t` | long options |

**LMX result type:** `int`.

```c
static int ketopt ( ketopt_t * s , int argc , char * argv [ ] , int permute , const char * ostr , const ko_longopt_t * longopts )
```

**Result:** ASCII for a short option; ko_longopt_t::val for a long option; -1 if
argv[] is fully processed; '?' for an unknown option or an ambiguous
long option; ':' if an option argument is missing

**Call shape [`ketopt`](../seq.lm2#L3866):**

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

**Implementation in header:** [ketopt.h:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fketopt.h&lang=en#line-56) · [LMX adapter: seq.lm2:3848](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3848)

Source: [ketopt.h:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fketopt.h&lang=en#line-36) · [LMX adapter: seq.lm2:3848](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3848) · [ketopt.h:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fketopt.h&lang=en#line-56) · [LMX adapter: seq.lm2:3848](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3848)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_164756a04184d721"></a>
## `ketopt_permute`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `argv` | `@[]@char` | Argument-pointer array rearranged by moving one entry left. † |
| `j` | `int` | Index of the argument entry to move. † |
| `n` | `int` | Number of positions by which the selected entry moves left. † |

```c
static void ketopt_permute ( char * argv [ ] , int j , int n )
```

**Native result:** `void`.

**Call shape [`ketopt_permute`](../seq.lm2#L3002):**

```lm2
seq\klib\ketopt_permute(input_argv input_j input_n)
```

**Implementation in header:** [ketopt.h:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fketopt.h&lang=en#line-27) · [LMX adapter: seq.lm2:2994](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2994)

Source: [ketopt.h:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fketopt.h&lang=en#line-27) · [LMX adapter: seq.lm2:2994](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2994)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_066063310a7efb8e"></a>
## `kf_betai`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `double` | Shape parameter of the regularized incomplete beta function. † |
| `b` | `double` | Shape parameter of the regularized incomplete beta function. † |
| `x` | `double` | Upper integration limit of the regularized incomplete beta function. † |

**LMX result type:** `double`.

```c
double kf_betai ( double a , double b , double x )
```

**Native result:** `double`.

**Call shape [`kf_betai`](../seq.lm2#L2596):**

```lm2
seq\klib\kf_betai(input_a input_b input_x)
```

**C implementation:** [kmath.c:405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.c&lang=en#line-405)

Source: [kmath.h:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.h&lang=en#line-32) · [LMX adapter: seq.lm2:2587](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2587)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_1d8797c65cb29796"></a>
## `kf_erfc`

complementary error function {2}{\sqrt{\pi}} \int_x^{\infty} e^{-t^2} dt AS66, 2nd algorithm, http://lib.stat.cmu.edu/apstat/66

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `double` | Real argument of the complementary error function. † |

**LMX result type:** `double`.

```c
double kf_erfc ( double x )
```

**Native result:** `double`.

**LMX example:**

```lm2
seq\klib\kf_erfc(0.0)
```

Expected result — `1.0`.

**Call shape [`kf_erfc`](../seq.lm2#L2624):**

```lm2
seq\klib\kf_erfc(input_x)
```

**C implementation:** [kmath.c:287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.c&lang=en#line-287)

Source: [kmath.c:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.c&lang=en#line-283) · [kmath.h:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.h&lang=en#line-29) · [LMX adapter: seq.lm2:2617](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2617)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_488079c8de741d53"></a>
## `kf_gammap`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `double` | Shape parameter of the regularized incomplete gamma function. † |
| `z` | `double` | Integration-boundary argument of the incomplete gamma function. † |

**LMX result type:** `double`.

```c
double kf_gammap ( double s , double z )
```

**Native result:** `double`.

**Call shape [`kf_gammap`](../seq.lm2#L2607):**

```lm2
seq\klib\kf_gammap(input_s input_z)
```

<a id="worked-capi_488079c8de741d53"></a>
**LMX example · `kf_gammap`**

Measure how far the result of `kf_gammap` lies from `reference`.

```lm2
double: observed := seq\klib\kf_gammap(s z)
double: difference := observed - reference
```

The sign gives the direction. For 2.5 and 2 the difference is 0.5.

**C implementation:** [kmath.c:364](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.c&lang=en#line-364)

Source: [kmath.h:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.h&lang=en#line-30) · [LMX adapter: seq.lm2:2600](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2600)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_1292d6a1fe0b9bfc"></a>
## `kf_gammaq`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `double` | Shape parameter of the regularized incomplete gamma function. † |
| `z` | `double` | Integration-boundary argument of the incomplete gamma function. † |

**LMX result type:** `double`.

```c
double kf_gammaq ( double s , double z )
```

**Native result:** `double`.

**Call shape [`kf_gammaq`](../seq.lm2#L2613):**

```lm2
seq\klib\kf_gammaq(input_s input_z)
```

**C implementation:** [kmath.c:369](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.c&lang=en#line-369)

Source: [kmath.h:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.h&lang=en#line-31) · [LMX adapter: seq.lm2:2600](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2600)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_f822c21eb8a00132"></a>
## `kf_lgamma`

****************** Special functions * *******************

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `z` | `double` | Argument whose gamma function's logarithm is calculated. † |

**LMX result type:** `double`.

```c
double kf_lgamma ( double z )
```

**Native result:** `double`.

**Call shape [`kf_lgamma`](../seq.lm2#L2634):**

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

**C implementation:** [kmath.c:268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.c&lang=en#line-268)

Source: [kmath.c:264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.c&lang=en#line-264) · [kmath.h:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.h&lang=en#line-24) · [LMX adapter: seq.lm2:2628](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2628) · [kmath.h:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.h&lang=en#line-28) · [LMX adapter: seq.lm2:2628](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2628)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_4c0805b572634c48"></a>
## `kfree`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `km` | `@` | Memory-pool allocator state, or null for the standard allocation path where supported. † |
| `ptr` | `@` | Existing memory-pool allocation to release or resize. † |

```c
void kfree ( void * km , void * ptr )
```

**Native result:** `void`.

**Call shape [`kfree`](../seq.lm2#L4205):**

```lm2
seq\klib\kfree(input_km input_ptr)
```

**C implementation:** [kalloc.c:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.c&lang=en#line-80)

Source: [kalloc.h:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.h&lang=en#line-18) · [LMX adapter: seq.lm2:4199](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4199)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_dbe88944f6deb6a0"></a>
## `kgetline`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@kstring_t` | Dynamic string holding its character buffer, current byte length and allocated capacity. † |
| `fgets` | `@kgets_func` | Line-read callback supplying text from the custom input stream. † |
| `fp` | `@` | Custom input-stream context passed to the line-read callback. † |

**LMX result type:** `int`.

```c
int kgetline ( kstring_t * s , kgets_func * fgets , void * fp )
```

**Native result:** `int`.

**Call shape [`kgetline`](../seq.lm2#L4024):**

```lm2
seq\klib\kgetline(input_s input_fgets input_fp)
```

**C implementation:** [kstring.c:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.c&lang=en#line-109)

Source: [kstring.h:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-90) · [LMX adapter: seq.lm2:4015](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4015)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: kstring.h:90 (klib: kgetline)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-90) · [LMX adapter: seq.lm2:4015](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4015)


<a id="method-capi_c84aa7525d610f03"></a>
## `kh_hash_bytes`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `len` | `int` | Number of bytes in the hashed key. † |
| `s` | `const: @uchar` | Byte sequence used as the hash-table key. † |

**LMX result type:** `kh_inline_khint_t`.

```c
static kh_inline khint_t kh_hash_bytes ( int len , const unsigned char * s )
```

**Native result:** `kh_inline khint_t`.

**Call shape [`kh_hash_bytes`](../seq.lm2#L3254):**

```lm2
seq\klib\kh_hash_bytes(input_len input_s)
```

**Implementation in header:** [khashl.h:474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhashl.h&lang=en#line-474) · [LMX adapter: seq.lm2:3247](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3247)

Source: [khashl.h:474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhashl.h&lang=en#line-474) · [LMX adapter: seq.lm2:3247](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3247)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_fb4d44cf84051e59"></a>
## `kh_hash_str`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `kh_cstr_t` | Zero-terminated string whose key hash is calculated. † |

**LMX result type:** `kh_inline_khint_t`.

```c
static kh_inline khint_t kh_hash_str ( kh_cstr_t s )
```

**Native result:** `kh_inline khint_t`.

**Call shape [`kh_hash_str`](../seq.lm2#L2778):**

```lm2
seq\klib\kh_hash_str(input_s)
```

**Implementation in header:** [khashl.h:466](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhashl.h&lang=en#line-466) · [LMX adapter: seq.lm2:2773](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2773)

Source: [khashl.h:466](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhashl.h&lang=en#line-466) · [LMX adapter: seq.lm2:2773](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2773)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_595e61d227a3a7d0"></a>
## `kh_hash_uint32`

*********************************** Common hash and equality functions * ************************************

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `khint_t` | Unsigned integer key whose hash is calculated. † |

**LMX result type:** `kh_inline_khint_t`.

```c
static kh_inline khint_t kh_hash_uint32 ( khint_t x )
```

**Native result:** `kh_inline khint_t`.

**Call shape [`kh_hash_uint32`](../seq.lm2#L2829):**

```lm2
seq\klib\kh_hash_uint32(input_x)
```

**Implementation in header:** [khashl.h:448](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhashl.h&lang=en#line-448) · [LMX adapter: seq.lm2:2823](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2823)

Source: [khashl.h:440](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhashl.h&lang=en#line-440) · [LMX adapter: seq.lm2:2823](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2823) · [khashl.h:448](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhashl.h&lang=en#line-448) · [LMX adapter: seq.lm2:2823](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2823)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_59fb101745a9a391"></a>
## `kh_hash_uint64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `khint64_t` | Unsigned integer key whose hash is calculated. † |

**LMX result type:** `kh_inline_khint_t`.

```c
static kh_inline khint_t kh_hash_uint64 ( khint64_t x )
```

**Native result:** `kh_inline khint_t`.

**Call shape [`kh_hash_uint64`](../seq.lm2#L2808):**

```lm2
seq\klib\kh_hash_uint64(input_x)
```

**Implementation in header:** [khashl.h:457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhashl.h&lang=en#line-457) · [LMX adapter: seq.lm2:2803](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2803)

Source: [khashl.h:457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhashl.h&lang=en#line-457) · [LMX adapter: seq.lm2:2803](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2803)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_6c112a6e25587cc7"></a>
## `km_destroy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `km` | `@` | Memory-pool allocator state, or null for the standard allocation path where supported. † |

```c
void km_destroy ( void * km )
```

**Native result:** `void`.

**Call shape [`km_destroy`](../seq.lm2#L4213):**

```lm2
seq\klib\km_destroy(input_km)
```

**C implementation:** [kalloc.c:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.c&lang=en#line-50)

Source: [kalloc.h:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.h&lang=en#line-22) · [LMX adapter: seq.lm2:4209](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4209)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_a7848bf20e3dea50"></a>
## `km_init`

### Arguments

No arguments.

**LMX result type:** `@`.

```c
void * km_init ( void )
```

**Native result:** `void *`.

**Call shape [`km_init`](../seq.lm2#L4145):**

```lm2
seq\klib\km_init()
```

**C implementation:** [kalloc.c:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.c&lang=en#line-48)

Source: [kalloc.h:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.h&lang=en#line-20) · [LMX adapter: seq.lm2:4140](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4140)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_dbf9d7c0252d5a23"></a>
## `km_init2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `km_par` | `@` | Optional parent memory pool supplying backing allocations. † |
| `min_core_size` | `size_t` | Minimum backing-block size for the new memory pool, in bytes. † |

**LMX result type:** `@`.

```c
void * km_init2 ( void * km_par , size_t min_core_size )
```

**Native result:** `void *`.

**Call shape [`km_init2`](../seq.lm2#L3571):**

```lm2
seq\klib\km_init2(input_km_par input_min_core_size)
```

**C implementation:** [kalloc.c:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.c&lang=en#line-38)

Source: [kalloc.h:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.h&lang=en#line-21) · [LMX adapter: seq.lm2:3564](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3564)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_5690b54fd4babcc9"></a>
## `km_stat`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `_km` | `const: @` | Memory pool whose allocation statistics are inspected. † |
| `s` | `@km_stat_t` | Destination for pool statistics such as available bytes, block count and core count. † |

```c
void km_stat ( const void * _km , km_stat_t * s )
```

**Native result:** `void`.

**Call shape [`km_stat`](../seq.lm2#L3199):**

```lm2
seq\klib\km_stat(input__km input_s)
```

**C implementation:** [kalloc.c:197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.c&lang=en#line-197)

Source: [kalloc.h:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.h&lang=en#line-23) · [LMX adapter: seq.lm2:3193](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3193)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_6dd29116e31cbe03"></a>
## `km_stat_print`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `km` | `const: @` | Memory-pool allocator state, or null for the standard allocation path where supported. † |

```c
void km_stat_print ( const void * km )
```

**Native result:** `void`.

**Call shape [`km_stat_print`](../seq.lm2#L2582):**

```lm2
seq\klib\km_stat_print(input_km)
```

**C implementation:** [kalloc.c:218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.c&lang=en#line-218)

Source: [kalloc.h:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.h&lang=en#line-24) · [LMX adapter: seq.lm2:2578](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2578)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_d8a4ee7ef195d3fc"></a>
## `kmalloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `km` | `@` | Memory-pool allocator state, or null for the standard allocation path where supported. † |
| `size` | `size_t` | Requested allocation size in bytes. † |

**LMX result type:** `@`.

```c
void * kmalloc ( void * km , size_t size )
```

**Native result:** `void *`.

**Call shape [`kmalloc`](../seq.lm2#L3582):**

```lm2
seq\klib\kmalloc(input_km input_size)
```

**C implementation:** [kalloc.c:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.c&lang=en#line-128)

Source: [kalloc.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.h&lang=en#line-14) · [LMX adapter: seq.lm2:3575](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3575)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_0e467b574fbbaef6"></a>
## `kmemmem`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `_str` | `const: @` | Bounded input byte sequence in which the pattern is sought. † |
| `n` | `int` | Maximum number of input bytes searched. † |
| `_pat` | `const: @` | Byte pattern to locate in the input. † |
| `m` | `int` | Pattern length in bytes. † |
| `_prep` | `@@int` | In/out pointer to reusable pattern-preprocessing data for repeated substring searches. † |

**LMX result type:** `@`.

```c
void * kmemmem ( const void * _str , int n , const void * _pat , int m , int * * _prep )
```

**Native result:** `void *`.

**Call shape [`kmemmem`](../seq.lm2#L3174):**

```lm2
seq\klib\kmemmem(input__str input_n input__pat input_m input__prep)
```

**C implementation:** [kstring.c:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.c&lang=en#line-176)

Source: [kstring.h:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-77) · [LMX adapter: seq.lm2:3161](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3161)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: kstring.h:77 (klib: kmemmem)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-77) · [LMX adapter: seq.lm2:3161](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3161)


<a id="method-capi_457bab0de5be9faa"></a>
## `kmin_brent`

I copied this function somewhere several years ago with some of my modifications, but I forgot the source.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `kmin1_f` | Objective-function callback whose minimum is sought. † |
| `a` | `double` | Lower endpoint of the one-dimensional search interval. † |
| `b` | `double` | Upper endpoint of the one-dimensional search interval. † |
| `data` | `@` | Application context passed to objective-function evaluations. † |
| `tol` | `double` | Convergence tolerance for the one-dimensional minimization. † |
| `xmin` | `@double` | Receives the argument at the located function minimum. † |

**LMX result type:** `double`.

```c
double kmin_brent ( kmin1_f func , double a , double b , void * data , double tol , double * xmin )
```

**Native result:** `double`.

**Call shape [`kmin_brent`](../seq.lm2#L3393):**

```lm2
seq\klib\kmin_brent(input_func input_a input_b input_data input_tol input_xmin)
```

**C implementation:** [kmath.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.c&lang=en#line-88)

Source: [kmath.c:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.c&lang=en#line-87) · [kmath.h:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.h&lang=en#line-22) · [LMX adapter: seq.lm2:3377](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3377)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_733be385083c2ea9"></a>
## `kmin_hj`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `kmin_f` | Objective-function callback whose minimum is sought. † |
| `n` | `int` | Number of coordinates in the optimization vector. † |
| `x` | `@double` | In/out coordinate vector containing the initial guess and updated minimizer. † |
| `data` | `@` | Application context passed to objective-function evaluations. † |
| `r` | `double` | Initial relative search-step factor, also used to shrink the search radius. † |
| `eps` | `double` | Search-radius threshold for terminating the minimization. † |
| `max_calls` | `int` | Upper limit used to stop further objective-function evaluations. † |

**LMX result type:** `double`.

```c
double kmin_hj ( kmin_f func , int n , double * x , void * data , double r , double eps , int max_calls )
```

**Native result:** `double`.

**Call shape [`kmin_hj`](../seq.lm2#L3415):**

```lm2
seq\klib\kmin_hj(input_func input_n input_x input_data input_r input_eps input_max_calls)
```

**C implementation:** [kmath.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.c&lang=en#line-46)

Source: [kmath.h:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.h&lang=en#line-21) · [LMX adapter: seq.lm2:3398](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3398)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_6443aff1768f9e84"></a>
## `kmp_alloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mp` | `@` | Fixed-size object-pool state managing allocated and reusable slots. † |

**LMX result type:** `@`.

```c
void * kmp_alloc ( void * mp )
```

**Native result:** `void *`.

**Call shape [`kmp_alloc`](../seq.lm2#L4222):**

```lm2
seq\klib\kmp_alloc(input_mp)
```

**C implementation:** [kmempool.c:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmempool.c&lang=en#line-51)

Source: [kmempool.h:10](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmempool.h&lang=en#line-10) · [LMX adapter: seq.lm2:4217](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4217)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_e8c7a248698c2b49"></a>
## `kmp_destroy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mp` | `@` | Fixed-size object-pool state managing allocated and reusable slots. † |

```c
void kmp_destroy ( void * mp )
```

**Native result:** `void`.

**Call shape [`kmp_destroy`](../seq.lm2#L4240):**

```lm2
seq\klib\kmp_destroy(input_mp)
```

**C implementation:** [kmempool.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmempool.c&lang=en#line-42)

Source: [kmempool.h:9](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmempool.h&lang=en#line-9) · [LMX adapter: seq.lm2:4236](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4236)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_e12d0dc607dc2dd2"></a>
## `kmp_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mp` | `@` | Fixed-size object-pool state managing allocated and reusable slots. † |
| `p` | `@` | Object slot returned to the pool for reuse. † |

```c
void kmp_free ( void * mp , void * p )
```

**Native result:** `void`.

**Call shape [`kmp_free`](../seq.lm2#L4232):**

```lm2
seq\klib\kmp_free(input_mp input_p)
```

**C implementation:** [kmempool.c:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmempool.c&lang=en#line-65)

Source: [kmempool.h:11](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmempool.h&lang=en#line-11) · [LMX adapter: seq.lm2:4226](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4226)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_ac11ad4c97cc8455"></a>
## `kmp_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sz` | `uint` | Size of one pooled object in bytes. † |

**LMX result type:** `@`.

```c
void * kmp_init ( unsigned sz )
```

**Native result:** `void *`.

**Call shape [`kmp_init`](../seq.lm2#L4519):**

```lm2
seq\klib\kmp_init(input_sz)
```

**C implementation:** [kmempool.c:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmempool.c&lang=en#line-37)

Source: [kmempool.h:8](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmempool.h&lang=en#line-8) · [LMX adapter: seq.lm2:4514](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4514)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_60b0e8fef4bd3302"></a>
## `kn_format`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `const: @knhx1_t` | Parsed Newick/NHX tree-node array whose subtree is formatted. † |
| `root` | `int` | Index of the root node of the subtree to format. † |
| `s` | `@kstring_t` | Dynamic string receiving the serialized tree text. † |

```c
void kn_format ( const knhx1_t * node , int root , kstring_t * s )
```

**Native result:** `void`.

**Call shape [`kn_format`](../seq.lm2#L3819):**

```lm2
seq\klib\kn_format(input_node input_root input_s)
```

**C implementation:** [knhx.c:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknhx.c&lang=en#line-145)

Source: [knhx.h:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknhx.h&lang=en#line-29) · [LMX adapter: seq.lm2:3811](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3811)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_69f6d1e03ed29dc4"></a>
## `kn_parse`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `nhx` | `const: @char` | Newick/NHX tree text to parse. † |
| `_n` | `@int` | Receives the number of parsed tree nodes. † |
| `_error` | `@int` | Receives tree-parser error information. † |

**LMX result type:** `@knhx1_t`.

```c
knhx1_t * kn_parse ( const char * nhx , int * _n , int * _error )
```

**Native result:** `knhx1_t *`.

**Call shape [`kn_parse`](../seq.lm2#L3100):**

```lm2
seq\klib\kn_parse(input_nhx input__n input__error)
```

**C implementation:** [knhx.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknhx.c&lang=en#line-44)

Source: [knhx.h:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknhx.h&lang=en#line-28) · [LMX adapter: seq.lm2:3091](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3091)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_ebfedf6fb5774ca8"></a>
## `knet_close`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fp` | `@knetFile` | Network-file state wrapping a local file, HTTP or FTP input and its current position. † |

**LMX result type:** `int`.

```c
int knet_close ( knetFile * fp )
```

**Native result:** `int`.

**Call shape [`knet_close`](../seq.lm2#L4425):**

```lm2
seq\klib\knet_close(input_fp)
```

**C implementation:** [knetfile.c:572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.c&lang=en#line-572)

Source: [knetfile.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.h&lang=en#line-69) · [LMX adapter: seq.lm2:4420](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4420)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_70284ead63756455"></a>
## `knet_dopen`

This only works with local files.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fd` | `int` | Existing native file descriptor wrapped by the stream. † |
| `mode` | `const: @char` | Stream access-mode string used when opening the source. † |

**LMX result type:** `@knetFile`.

```c
knetFile * knet_dopen ( int fd , const char * mode )
```

**Native result:** `knetFile *`.

**Call shape [`knet_dopen`](../seq.lm2#L3226):**

```lm2
seq\klib\knet_dopen(input_fd input_mode)
```

**C implementation:** [knetfile.c:495](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.c&lang=en#line-495)

Source: [knetfile.h:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.h&lang=en#line-53) · [LMX adapter: seq.lm2:3218](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3218) · [knetfile.h:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.h&lang=en#line-56) · [LMX adapter: seq.lm2:3218](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3218)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_9f83cf5ffdc79db7"></a>
## `knet_open`

***************** Generic routines * ******************

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fn` | `const: @char` | Local path or supported network URL of the input file. † |
| `mode` | `const: @char` | Stream access-mode string used when opening the source. † |

**LMX result type:** `@knetFile`.

```c
knetFile * knet_open ( const char * fn , const char * mode )
```

**Native result:** `knetFile *`.

**Call shape [`knet_open`](../seq.lm2#L2519):**

```lm2
seq\klib\knet_open(input_fn input_mode)
```

**C implementation:** [knetfile.c:451](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.c&lang=en#line-451)

Source: [knetfile.c:447](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.c&lang=en#line-447) · [knetfile.h:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.h&lang=en#line-51) · [LMX adapter: seq.lm2:2511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2511)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_1b4b6a2b89a8d2b4"></a>
## `knet_read`

If ->is_ready==0, this routine updates ->fd; otherwise, it simply reads from ->fd.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fp` | `@knetFile` | Network-file state wrapping a local file, HTTP or FTP input and its current position. † |
| `buf` | `@` | Destination buffer receiving input bytes. † |
| `len` | `off_t` | Maximum number of bytes requested from the stream. † |

**LMX result type:** `off_t`.

```c
off_t knet_read ( knetFile * fp , void * buf , off_t len )
```

**Native result:** `off_t`.

**Call shape [`knet_read`](../seq.lm2#L3970):**

```lm2
seq\klib\knet_read(input_fp input_buf input_len)
```

**C implementation:** [knetfile.c:503](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.c&lang=en#line-503)

Source: [knetfile.h:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.h&lang=en#line-58) · [LMX adapter: seq.lm2:3960](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3960) · [knetfile.h:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.h&lang=en#line-62) · [LMX adapter: seq.lm2:3960](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3960)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_ff18aab6c6890b92"></a>
## `knet_seek`

This routine only sets ->offset and ->is_ready=0. It does not communicate with the FTP server.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fp` | `@knetFile` | Network-file state wrapping a local file, HTTP or FTP input and its current position. † |
| `off` | `int64_t` | Byte displacement used to reposition the stream. † |
| `whence` | `int` | Origin for the displacement: beginning, current position or end where supported. † |

**LMX result type:** `off_t`.

```c
off_t knet_seek ( knetFile * fp , int64_t off , int whence )
```

**Native result:** `off_t`.

**Call shape [`knet_seek`](../seq.lm2#L3955):**

```lm2
seq\klib\knet_seek(input_fp input_off input_whence)
```

**C implementation:** [knetfile.c:531](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.c&lang=en#line-531)

Source: [knetfile.h:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.h&lang=en#line-64) · [LMX adapter: seq.lm2:3945](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3945) · [knetfile.h:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.h&lang=en#line-68) · [LMX adapter: seq.lm2:3945](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3945)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_d2635788711bcae8"></a>
## `knet_win32_destroy`

### Arguments

The C declaration does not specify an argument prototype.

```c
void knet_win32_destroy ( )
```

**Native result:** `void`.

**Call form `knet_win32_destroy`:** C99 f() does not establish the argument contract

**C implementation:** [knetfile.c:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.c&lang=en#line-139)

Source: [knetfile.h:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.h&lang=en#line-48) · [LMX description: base_klib.lmx:419](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_klib.lmx&lang=en#line-419)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_55800a160677fdd8"></a>
## `knet_win32_init`

### Arguments

The C declaration does not specify an argument prototype.

**LMX result type:** `int`.

```c
int knet_win32_init ( )
```

**Native result:** `int`.

**Call form `knet_win32_init`:** C99 f() does not establish the argument contract

**C implementation:** [knetfile.c:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.c&lang=en#line-134)

Source: [knetfile.h:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.h&lang=en#line-47) · [LMX description: base_klib.lmx:421](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_klib.lmx&lang=en#line-421)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_8b130bd833d3b248"></a>
## `kopen`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `filename` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |
| `fd` | `@int` | Receives the native descriptor of the opened input. † |

**LMX result type:** `@`.

```c
void * kopen ( const char * filename , int * fd )
```

**Native result:** `void *`.

**Call shape [`kopen`](../seq.lm2#L3086):**

```lm2
seq\klib\kopen(input_filename input_fd)
```

**C implementation:** [kopen.c:236](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkopen.c&lang=en#line-236)

Source: [kopen.h:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Flmx%2Fkopen.h&lang=en#line-7) · [LMX adapter: seq.lm2:3079](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3079)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_6de02f8cf9193cdb"></a>
## `kputc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `c` | `int` | Character byte appended to the dynamic string. † |
| `s` | `@kstring_t` | Dynamic string holding its character buffer, current byte length and allocated capacity. † |

**LMX result type:** `int`.

```c
static inline int kputc ( int c , kstring_t * s )
```

**Native result:** `int`.

**Call shape [`kputc`](../seq.lm2#L3360):**

```lm2
seq\klib\kputc(input_c input_s)
```

**C implementation:** [knhx.c:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknhx.c&lang=en#line-110)

**Implementation in header:** [kstring.h:154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-154) · [LMX adapter: seq.lm2:3353](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3353)

Source: [kstring.h:154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-154) · [LMX adapter: seq.lm2:3353](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3353)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: kstring.h:154 (klib: kputc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-154) · [LMX adapter: seq.lm2:3353](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3353)


<a id="method-capi_07c4cc335c91daa5"></a>
## `kputc_`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `c` | `int` | Character byte appended to the dynamic string. † |
| `s` | `@kstring_t` | Dynamic string holding its character buffer, current byte length and allocated capacity. † |

**LMX result type:** `int`.

```c
static inline int kputc_ ( int c , kstring_t * s )
```

**Native result:** `int`.

**Call shape [`kputc_`](../seq.lm2#L3366):**

```lm2
seq\klib\kputc_(input_c input_s)
```

**Implementation in header:** [kstring.h:170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-170) · [LMX adapter: seq.lm2:3353](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3353)

Source: [kstring.h:170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-170) · [LMX adapter: seq.lm2:3353](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3353)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: kstring.h:170 (klib: kputc_)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-170) · [LMX adapter: seq.lm2:3353](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3353)


<a id="method-capi_f932c72937b07ab7"></a>
## `kputl`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `c` | `long` | Integer formatted in decimal and appended to the dynamic string. † |
| `s` | `@kstring_t` | Dynamic string holding its character buffer, current byte length and allocated capacity. † |

**LMX result type:** `int`.

```c
static inline int kputl ( long c , kstring_t * s )
```

**Native result:** `int`.

**Call shape [`kputl`](../seq.lm2#L3427):**

```lm2
seq\klib\kputl(input_c input_s)
```

**Implementation in header:** [kstring.h:244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-244) · [LMX adapter: seq.lm2:3420](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3420)

Source: [kstring.h:244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-244) · [LMX adapter: seq.lm2:3420](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3420)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: kstring.h:244 (klib: kputl)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-244) · [LMX adapter: seq.lm2:3420](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3420)


<a id="method-capi_1c72c7eb93234261"></a>
## `kputs`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `const: @char` | Source string or byte sequence appended to the dynamic string. † |
| `s` | `@kstring_t` | Dynamic string holding its character buffer, current byte length and allocated capacity. † |

**LMX result type:** `int`.

```c
static inline int kputs ( const char * p , kstring_t * s )
```

**Native result:** `int`.

**Call shape [`kputs`](../seq.lm2#L3112):**

```lm2
seq\klib\kputs(input_p input_s)
```

**Implementation in header:** [kstring.h:149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-149) · [LMX adapter: seq.lm2:3105](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3105)

Source: [kstring.h:149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-149) · [LMX adapter: seq.lm2:3105](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3105)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: kstring.h:149 (klib: kputs)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-149) · [LMX adapter: seq.lm2:3105](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3105)

<a id="scenario-more_data_klib_string"></a>
**Build a string with a number and transfer its buffer**

A kstring grows its buffer as text is appended. Build a sensor name and number, then detach the finished buffer from the string structure.

```lm3
include: "../bindings/seq.lm2"
include: "../bindings/standard.lm2"

KlibString:
    return: int
    run:
        seq\klib\kstring_t: text
        text\l := 0
        text\m := 0
        text\s := 0
        Standard\assert(seq\kputs("sensor-", @text) >= 0)
        Standard\assert(seq\kputw(42, @text) >= 0)
        Standard\assert(seq\ks_len(@text) = 9 && Standard\strcmp(seq\ks_str(@text), "sensor-42") = 0)
        @char: owned := seq\ks_release(@text)
        Standard\assert(owned != 0 && text\s = 0 && text\l = 0)
        Standard\puts(owned)
        Standard\free(owned)
        return: 0
```

Verify sensor-42 and length 9. After ks_release the structure is empty and the caller releases the detached buffer.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_klib_string.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_klib_string.lm3&lang=en&ref=main#line-1)


<a id="method-capi_e625cb1e50973be8"></a>
## `kputsn`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `const: @char` | Source string or byte sequence appended to the dynamic string. † |
| `l` | `int` | Number of source bytes appended. † |
| `s` | `@kstring_t` | Dynamic string holding its character buffer, current byte length and allocated capacity. † |

**LMX result type:** `int`.

```c
static inline int kputsn ( const char * p , int l , kstring_t * s )
```

**Native result:** `int`.

**Call shape [`kputsn`](../seq.lm2#L3062):**

```lm2
seq\klib\kputsn(input_p input_l input_s)
```

**C implementation — source variants:** [knhx.c:98](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknhx.c&lang=en#line-98) · [kurl.c:469](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.c&lang=en#line-469)

**Implementation in header:** [kstring.h:132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-132) · [LMX adapter: seq.lm2:3053](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3053)

Source: [kstring.h:132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-132) · [LMX adapter: seq.lm2:3053](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3053)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: kstring.h:132 (klib: kputsn)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-132) · [LMX adapter: seq.lm2:3053](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3053)


<a id="method-capi_974312389bc596d9"></a>
## `kputsn_`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `const: @` | Source string or byte sequence appended to the dynamic string. † |
| `l` | `int` | Number of source bytes appended. † |
| `s` | `@kstring_t` | Dynamic string holding its character buffer, current byte length and allocated capacity. † |

**LMX result type:** `int`.

```c
static inline int kputsn_ ( const void * p , int l , kstring_t * s )
```

**Native result:** `int`.

**Call shape [`kputsn_`](../seq.lm2#L3188):**

```lm2
seq\klib\kputsn_(input_p input_l input_s)
```

**Implementation in header:** [kstring.h:185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-185) · [LMX adapter: seq.lm2:3179](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3179)

Source: [kstring.h:185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-185) · [LMX adapter: seq.lm2:3179](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3179)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: kstring.h:185 (klib: kputsn_)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-185) · [LMX adapter: seq.lm2:3179](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3179)


<a id="method-capi_efc48c116154e556"></a>
## `kputuw`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `c` | `uint` | Integer formatted in decimal and appended to the dynamic string. † |
| `s` | `@kstring_t` | Dynamic string holding its character buffer, current byte length and allocated capacity. † |

**LMX result type:** `int`.

```c
static inline int kputuw ( unsigned c , kstring_t * s )
```

**Native result:** `int`.

**Call shape [`kputuw`](../seq.lm2#L4128):**

```lm2
seq\klib\kputuw(input_c input_s)
```

**Implementation in header:** [kstring.h:223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-223) · [LMX adapter: seq.lm2:4121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4121)

Source: [kstring.h:223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-223) · [LMX adapter: seq.lm2:4121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4121)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: kstring.h:223 (klib: kputuw)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-223) · [LMX adapter: seq.lm2:4121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4121)


<a id="method-capi_75c86f02252f7967"></a>
## `kputw`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `c` | `int` | Integer formatted in decimal and appended to the dynamic string. † |
| `s` | `@kstring_t` | Dynamic string holding its character buffer, current byte length and allocated capacity. † |

**LMX result type:** `int`.

```c
static inline int kputw ( int c , kstring_t * s )
```

**Native result:** `int`.

**Call shape [`kputw`](../seq.lm2#L3372):**

```lm2
seq\klib\kputw(input_c input_s)
```

**Implementation in header:** [kstring.h:201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-201) · [LMX adapter: seq.lm2:3353](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3353)

Source: [kstring.h:201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-201) · [LMX adapter: seq.lm2:3353](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3353)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: kstring.h:201 (klib: kputw)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-201) · [LMX adapter: seq.lm2:3353](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3353)


<a id="method-capi_e04f1401b500c272"></a>
## `kr_drand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@krng_t` | Mutable pseudorandom-generator state retaining its internal words. † |

**LMX result type:** `double`.

```c
static inline double kr_drand_r ( krng_t * r )
```

**Native result:** `double`.

**Call shape [`kr_drand_r`](../seq.lm2#L4435):**

```lm2
seq\klib\kr_drand_r(input_r)
```

**Implementation in header:** [krng.h:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkrng.h&lang=en#line-47) · [LMX adapter: seq.lm2:4430](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4430)

Source: [krng.h:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkrng.h&lang=en#line-47) · [LMX adapter: seq.lm2:4430](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4430)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_5227200831c24753"></a>
## `kr_jump_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@krng_t` | Mutable pseudorandom-generator state retaining its internal words. † |

```c
static inline void kr_jump_r ( krng_t * r )
```

**Native result:** `void`.

**Call shape [`kr_jump_r`](../seq.lm2#L4452):**

```lm2
seq\klib\kr_jump_r(input_r)
```

**Implementation in header:** [krng.h:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkrng.h&lang=en#line-27) · [LMX adapter: seq.lm2:4448](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4448)

Source: [krng.h:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkrng.h&lang=en#line-27) · [LMX adapter: seq.lm2:4448](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4448)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_4bd0f812a24298f5"></a>
## `kr_rand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@krng_t` | Mutable pseudorandom-generator state retaining its internal words. † |

**LMX result type:** `uint64_t`.

```c
static inline uint64_t kr_rand_r ( krng_t * r )
```

**Native result:** `uint64_t`.

**Call shape [`kr_rand_r`](../seq.lm2#L4444):**

```lm2
seq\klib\kr_rand_r(input_r)
```

**Implementation in header:** [krng.h:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkrng.h&lang=en#line-16) · [LMX adapter: seq.lm2:4439](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4439)

Source: [krng.h:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkrng.h&lang=en#line-16) · [LMX adapter: seq.lm2:4439](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4439)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_15e106d5859a0bf6"></a>
## `kr_splitmix64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `uint64_t` | Input word mixed into a pseudorandom 64-bit value. † |

**LMX result type:** `uint64_t`.

```c
static inline uint64_t kr_splitmix64 ( uint64_t x )
```

**Native result:** `uint64_t`.

**Call shape [`kr_splitmix64`](../seq.lm2#L4529):**

```lm2
seq\klib\kr_splitmix64(input_x)
```

**Implementation in header:** [krng.h:8](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkrng.h&lang=en#line-8) · [LMX adapter: seq.lm2:4524](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4524)

Source: [krng.h:8](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkrng.h&lang=en#line-8) · [LMX adapter: seq.lm2:4524](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4524)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_876368020a19db7b"></a>
## `kr_srand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@krng_t` | Mutable pseudorandom-generator state retaining its internal words. † |
| `seed` | `uint64_t` | Seed used to initialize the pseudorandom-number state. † |

```c
static inline void kr_srand_r ( krng_t * r , uint64_t seed )
```

**Native result:** `void`.

**Call shape [`kr_srand_r`](../seq.lm2#L3981):**

```lm2
seq\klib\kr_srand_r(input_r input_seed)
```

**Implementation in header:** [krng.h:41](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkrng.h&lang=en#line-41) · [LMX adapter: seq.lm2:3975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3975)

Source: [krng.h:41](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkrng.h&lang=en#line-41) · [LMX adapter: seq.lm2:3975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3975)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_f79ee37bb30d4da2"></a>
## `krealloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `km` | `@` | Memory-pool allocator state, or null for the standard allocation path where supported. † |
| `ptr` | `@` | Existing memory-pool allocation to release or resize. † |
| `size` | `size_t` | Requested allocation size in bytes. † |

**LMX result type:** `@`.

```c
void * krealloc ( void * km , void * ptr , size_t size )
```

**Native result:** `void *`.

**Call shape [`krealloc`](../seq.lm2#L3559):**

```lm2
seq\klib\krealloc(input_km input_ptr input_size)
```

**C implementation:** [kalloc.c:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.c&lang=en#line-168)

Source: [kalloc.h:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.h&lang=en#line-15) · [LMX adapter: seq.lm2:3550](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3550)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_70387ab551504eea"></a>
## `krelocate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `km` | `@` | Memory-pool allocator state, or null for the standard allocation path where supported. † |
| `ap` | `@` | Existing allocation copied into a new pool block and then freed. † |
| `n_bytes` | `size_t` | Number of bytes copied into the replacement allocation. † |

**LMX result type:** `@`.

```c
void * krelocate ( void * km , void * ap , size_t n_bytes )
```

**Native result:** `void *`.

**Call shape [`krelocate`](../seq.lm2#L3546):**

```lm2
seq\klib\krelocate(input_km input_ap input_n_bytes)
```

**C implementation:** [kalloc.c:187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.c&lang=en#line-187)

Source: [kalloc.h:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.h&lang=en#line-16) · [LMX adapter: seq.lm2:3537](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3537)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_dc2863b7a3402dba"></a>
## `ks_len`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@kstring_t` | Dynamic string holding its character buffer, current byte length and allocated capacity. † |

**LMX result type:** `size_t`.

```c
static inline size_t ks_len ( kstring_t * s )
```

**Native result:** `size_t`.

**Call shape [`ks_len`](../seq.lm2#L4488):**

```lm2
seq\klib\ks_len(input_s)
```

**Implementation in header:** [kstring.h:115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-115) · [LMX adapter: seq.lm2:4483](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4483)

Source: [kstring.h:115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-115) · [LMX adapter: seq.lm2:4483](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4483)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: kstring.h:115 (klib: ks_len)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-115) · [LMX adapter: seq.lm2:4483](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4483)


<a id="method-capi_36e1c3ab5cc97d26"></a>
## `ks_release`

Give ownership of the underlying buffer away to something else (making that something else responsible for freeing it), leaving the kstring_t empty and ready to be used again, or ready to go out of scope without needing free(str.s) to prevent a memory leak.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@kstring_t` | Dynamic string holding its character buffer, current byte length and allocated capacity. † |

**LMX result type:** `@char`.

```c
static inline char * ks_release ( kstring_t * s )
```

**Native result:** `char *`.

**Call shape [`ks_release`](../seq.lm2#L4474):**

```lm2
seq\klib\ks_release(input_s)
```

**Implementation in header:** [kstring.h:124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-124) · [LMX adapter: seq.lm2:4466](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4466)

Source: [kstring.h:120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-120) · [LMX adapter: seq.lm2:4466](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4466) · [kstring.h:124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-124) · [LMX adapter: seq.lm2:4466](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4466)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: kstring.h:124 (klib: ks_release)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-124) · [LMX adapter: seq.lm2:4466](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4466)


<a id="method-capi_98f45ffff194b0e9"></a>
## `ks_resize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@kstring_t` | Dynamic string holding its character buffer, current byte length and allocated capacity. † |
| `size` | `size_t` | Required dynamic-string capacity in bytes. † |

**LMX result type:** `int`.

```c
static inline int ks_resize ( kstring_t * s , size_t size )
```

**Native result:** `int`.

**Call shape [`ks_resize`](../seq.lm2#L4036):**

```lm2
seq\klib\ks_resize(input_s input_size)
```

<a id="worked-capi_98f45ffff194b0e9"></a>
**LMX example · `ks_resize`**

Compare the result of `ks_resize` with a reference value `expected` of the same type.

```lm2
int: observed := seq\klib\ks_resize(s size)
int: matches := observed = expected
```

The call runs once. On a mismatch both the actual and expected values remain available.

**Implementation in header:** [kstring.h:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-96) · [LMX adapter: seq.lm2:4029](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4029)

Source: [kstring.h:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-96) · [LMX adapter: seq.lm2:4029](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4029)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: kstring.h:96 (klib: ks_resize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-96) · [LMX adapter: seq.lm2:4029](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4029)


<a id="method-capi_285eea2cfa0cb52b"></a>
## `ks_str`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@kstring_t` | Dynamic string holding its character buffer, current byte length and allocated capacity. † |

**LMX result type:** `@char`.

```c
static inline char * ks_str ( kstring_t * s )
```

**Native result:** `char *`.

**Call shape [`ks_str`](../seq.lm2#L4479):**

```lm2
seq\klib\ks_str(input_s)
```

**Implementation in header:** [kstring.h:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-110) · [LMX adapter: seq.lm2:4466](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4466)

Source: [kstring.h:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-110) · [LMX adapter: seq.lm2:4466](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4466)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: kstring.h:110 (klib: ks_str)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-110) · [LMX adapter: seq.lm2:4466](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4466)


<a id="method-capi_1ef1fe81deae22a0"></a>
## `ksa_bwt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `text` | `@uchar` | Character data processed by this text operation. † |
| `n` | `int` | Number of symbols in the sequence being suffix-sorted or transformed. † |
| `k` | `int` | Size of the encoded input alphabet. † |

**LMX result type:** `int`.

```c
int ksa_bwt ( unsigned char * text , int n , int k )
```

**Native result:** `int`.

**Call shape [`ksa_bwt`](../seq.lm2#L4104):**

```lm2
seq\klib\ksa_bwt(input_text input_n input_k)
```

**C implementation:** [ksa.c:231 (SAIS_BWT)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fksa.c&lang=en#line-231)

Source: [ksa.h:10](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Flmx%2Fksa.h&lang=en#line-10) · [LMX adapter: seq.lm2:4095](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4095)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_6a62bb59ad999d66"></a>
## `ksa_bwt64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `text` | `@uchar` | Character data processed by this text operation. † |
| `n` | `int64_t` | Number of symbols in the sequence being suffix-sorted or transformed. † |
| `k` | `int` | Size of the encoded input alphabet. † |

**LMX result type:** `int`.

```c
int ksa_bwt64 ( unsigned char * text , int64_t n , int k )
```

**Native result:** `int`.

**Call shape [`ksa_bwt64`](../seq.lm2#L4090):**

```lm2
seq\klib\ksa_bwt64(input_text input_n input_k)
```

**C implementation:** [ksa.c:231 (SAIS_BWT)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fksa.c&lang=en#line-231)

Source: [ksa.h:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Flmx%2Fksa.h&lang=en#line-12) · [LMX adapter: seq.lm2:4081](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4081)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_ccdc0bc387d82b22"></a>
## `ksa_sa`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `text` | `const: @uchar` | Character data processed by this text operation. † |
| `suffix_array` | `@int` | Output array receiving starting positions of suffixes in sorted order. † |
| `n` | `int` | Number of symbols in the sequence being suffix-sorted or transformed. † |
| `k` | `int` | Size of the encoded input alphabet. † |

**LMX result type:** `int`.

```c
int ksa_sa ( const unsigned char * text , int * suffix_array , int n , int k )
```

**Native result:** `int`.

**Call shape [`ksa_sa`](../seq.lm2#L3156):**

```lm2
seq\klib\ksa_sa(input_text input_suffix_array input_n input_k)
```

**C implementation:** [ksa.c:224 (SAIS_MAIN)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fksa.c&lang=en#line-224)

Source: [ksa.h:9](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Flmx%2Fksa.h&lang=en#line-9) · [LMX adapter: seq.lm2:3145](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3145)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_0a4b483227fbe3ae"></a>
## `ksa_sa64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `text` | `const: @uchar` | Character data processed by this text operation. † |
| `suffix_array` | `@int64_t` | Output array receiving starting positions of suffixes in sorted order. † |
| `n` | `int64_t` | Number of symbols in the sequence being suffix-sorted or transformed. † |
| `k` | `int` | Size of the encoded input alphabet. † |

**LMX result type:** `int`.

```c
int ksa_sa64 ( const unsigned char * text , int64_t * suffix_array , int64_t n , int k )
```

**Native result:** `int`.

**Call shape [`ksa_sa64`](../seq.lm2#L3140):**

```lm2
seq\klib\ksa_sa64(input_text input_suffix_array input_n input_k)
```

**C implementation:** [ksa.c:224 (SAIS_MAIN)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fksa.c&lang=en#line-224)

Source: [ksa.h:11](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Flmx%2Fksa.h&lang=en#line-11) · [LMX adapter: seq.lm2:3129](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3129)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_d6d933ac736dd654"></a>
## `kson_by_index`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `const: @kson_node_t` | JSON array or object node whose child is looked up. † |
| `i` | `long` | Zero-based index of the requested JSON array element. † |

**LMX result type:** `const: @kson_node_t`.

```c
static inline const kson_node_t * kson_by_index ( const kson_node_t * p , long i )
```

**Native result:** `const kson_node_t *`.

**Call shape [`kson_by_index`](../seq.lm2#L3843):**

```lm2
seq\klib\kson_by_index(input_p input_i)
```

**Implementation in header:** [kson.h:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkson.h&lang=en#line-58) · [LMX adapter: seq.lm2:3836](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3836)

Source: [kson.h:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkson.h&lang=en#line-58) · [LMX adapter: seq.lm2:3836](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3836)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_3d3fc868c10ca42c"></a>
## `kson_by_key`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `const: @kson_node_t` | JSON array or object node whose child is looked up. † |
| `key` | `const: @char` | JSON object member name to look up. † |

**LMX result type:** `const: @kson_node_t`.

```c
static inline const kson_node_t * kson_by_key ( const kson_node_t * p , const char * key )
```

**Native result:** `const kson_node_t *`.

**Call shape [`kson_by_key`](../seq.lm2#L3831):**

```lm2
seq\klib\kson_by_key(input_p input_key)
```

**Implementation in header:** [kson.h:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkson.h&lang=en#line-46) · [LMX adapter: seq.lm2:3824](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3824)

Source: [kson.h:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkson.h&lang=en#line-46) · [LMX adapter: seq.lm2:3824](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3824)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_6a6994a7b0ac0713"></a>
## `kson_by_path`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `root` | `const: @kson_node_t` | Root node of the parsed JSON subtree to traverse or serialize. † |
| `path_len` | `int` | Number of path components used to traverse the JSON tree. † |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `const: @kson_node_t`.

```c
const kson_node_t * kson_by_path ( const kson_node_t * root , int path_len , ... )
```

**Native result:** `const kson_node_t *`.

**Call form `kson_by_path`:** variadic arguments require a finite typed specialization

**C implementation:** [kson.c:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkson.c&lang=en#line-138)

Source: [kson.h:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkson.h&lang=en#line-37) · [LMX description: base_klib.lmx:480](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_klib.lmx&lang=en#line-480)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_bc0a0cca7795359b"></a>
## `kson_destroy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `kson` | `@kson_t` | Parsed JSON document owning its node and text storage. † |

```c
void kson_destroy ( kson_t * kson )
```

**Native result:** `void`.

**Call shape [`kson_destroy`](../seq.lm2#L4461):**

```lm2
seq\klib\kson_destroy(input_kson)
```

**C implementation:** [kson.c:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkson.c&lang=en#line-111)

Source: [kson.h:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkson.h&lang=en#line-36) · [LMX adapter: seq.lm2:4457](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4457)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_65c59da2d3e09df6"></a>
## `kson_format`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `root` | `const: @kson_node_t` | Root node of the parsed JSON subtree to traverse or serialize. † |

```c
void kson_format ( const kson_node_t * root )
```

**Native result:** `void`.

**Call shape [`kson_format`](../seq.lm2#L4321):**

```lm2
seq\klib\kson_format(input_root)
```

**C implementation:** [kson.c:186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkson.c&lang=en#line-186)

Source: [kson.h:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkson.h&lang=en#line-38) · [LMX adapter: seq.lm2:4317](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4317)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_0425f146f2569bbb"></a>
## `kson_parse`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `json` | `const: @char` | JSON text to parse into a tree of nodes. † |

**LMX result type:** `@kson_t`.

```c
kson_t * kson_parse ( const char * json )
```

**Native result:** `kson_t *`.

**Call shape [`kson_parse`](../seq.lm2#L2539):**

```lm2
seq\klib\kson_parse(input_json)
```

<a id="worked-capi_0425f146f2569bbb"></a>
**LMX example · `kson_parse`**

Save the address returned by `kson_parse` and check it before accessing the data.

```lm2
@seq\klib\kson_t: address := seq\klib\kson_parse(json)
int: hasAddress := address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

**C implementation:** [kson.c:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkson.c&lang=en#line-121)

Source: [kson.h:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkson.h&lang=en#line-35) · [LMX adapter: seq.lm2:2534](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2534)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_e23b2bd51ed296f3"></a>
## `ksplit`

Returns 's' split by delimiter, with *n being the number of components; NULL on failue.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@kstring_t` | Dynamic string holding its character buffer, current byte length and allocated capacity. † |
| `delimiter` | `int` | Delimiter character used to split the text into fields. † |
| `n` | `@int` | Receives the number of resulting fields. † |

**LMX result type:** `@int`.

```c
static inline int * ksplit ( kstring_t * s , int delimiter , int * n )
```

**Native result:** `int *`.

**Call shape [`ksplit`](../seq.lm2#L4010):**

```lm2
seq\klib\ksplit(input_s input_delimiter input_n)
```

**Implementation in header:** [kstring.h:270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-270) · [LMX adapter: seq.lm2:4000](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4000)

Source: [kstring.h:266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-266) · [LMX adapter: seq.lm2:4000](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4000) · [kstring.h:270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-270) · [LMX adapter: seq.lm2:4000](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4000)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: kstring.h:270 (klib: ksplit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-270) · [LMX adapter: seq.lm2:4000](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4000)


<a id="method-capi_4777eee2fcedbe54"></a>
## `ksplit_core`

s MUST BE a null terminated string; l = strlen(s)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@char` | Mutable text split by replacing delimiters with zero bytes. † |
| `delimiter` | `int` | Delimiter character used to split the text into fields. † |
| `_max` | `@int` | In/out capacity of the array of field offsets. † |
| `_offsets` | `@@int` | In/out pointer to the array receiving field-start offsets. † |

**LMX result type:** `int`.

```c
int ksplit_core ( char * s , int delimiter , int * _max , int * * _offsets )
```

**Native result:** `int`.

**Call shape [`ksplit_core`](../seq.lm2#L3629):**

```lm2
seq\klib\ksplit_core(input_s input_delimiter input__max input__offsets)
```

**C implementation:** [kstring.c:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.c&lang=en#line-65)

Source: [kstring.c:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.c&lang=en#line-64) · [kstring.h:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-74) · [LMX adapter: seq.lm2:3617](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3617)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: kstring.h:74 (klib: ksplit_core)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-74) · [LMX adapter: seq.lm2:3617](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3617)


<a id="method-capi_592a35fedc146d3e"></a>
## `ksprintf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@kstring_t` | Dynamic string holding its character buffer, current byte length and allocated capacity. † |
| `fmt` | `const: @char` | Format string describing the conversion of values to or from text. † |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `int`.

```c
int ksprintf ( kstring_t * s , const char * fmt , ... ) KS_ATTR_PRINTF ( 2 , 3 )
```

**Native result:** `int`.

**Call form `ksprintf`:** variadic arguments require a finite typed specialization

**C implementation:** [kstring.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.c&lang=en#line-27)

Source: [kstring.h:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-73) · [LMX description: base_klib.lmx:487](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_klib.lmx&lang=en#line-487)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: kstring.h:73 (klib: ksprintf)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-73) · [LMX description: base_klib.lmx:487](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_klib.lmx&lang=en#line-487)


<a id="method-capi_bbdca4b3de7d1f52"></a>
## `kstrnstr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `const: @char` | Character data processed by this text operation. † |
| `pat` | `const: @char` | Zero-terminated substring to locate. † |
| `n` | `int` | Maximum number of input bytes searched. † |
| `_prep` | `@@int` | In/out pointer to reusable pattern-preprocessing data for repeated substring searches. † |

**LMX result type:** `@char`.

```c
char * kstrnstr ( const char * str , const char * pat , int n , int * * _prep )
```

**Native result:** `char *`.

**Call shape [`kstrnstr`](../seq.lm2#L3018):**

```lm2
seq\klib\kstrnstr(input_str input_pat input_n input__prep)
```

**C implementation:** [kstring.c:202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.c&lang=en#line-202)

Source: [kstring.h:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-76) · [LMX adapter: seq.lm2:3007](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3007)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: kstring.h:76 (klib: kstrnstr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-76) · [LMX adapter: seq.lm2:3007](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3007)


<a id="method-capi_7bf61c60820554bc"></a>
## `kstrstr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `const: @char` | Character data processed by this text operation. † |
| `pat` | `const: @char` | Zero-terminated substring to locate. † |
| `_prep` | `@@int` | In/out pointer to reusable pattern-preprocessing data for repeated substring searches. † |

**LMX result type:** `@char`.

```c
char * kstrstr ( const char * str , const char * pat , int * * _prep )
```

**Native result:** `char *`.

**Call shape [`kstrstr`](../seq.lm2#L3048):**

```lm2
seq\klib\kstrstr(input_str input_pat input__prep)
```

**C implementation:** [kstring.c:197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.c&lang=en#line-197)

Source: [kstring.h:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-75) · [LMX adapter: seq.lm2:3039](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3039)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: kstring.h:75 (klib: kstrstr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-75) · [LMX adapter: seq.lm2:3039](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3039)


<a id="method-capi_9b363cdd80130acb"></a>
## `kstrtok`

kstrtok() is similar to strtok_r() except that str is not modified and both str and sep can be NULL. For efficiency, it is actually recommended to set both to NULL in the subsequent calls if sep is not changed.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `const: @char` | Character data processed by this text operation. † |
| `sep` | `const: @char` | Set of delimiter characters separating tokens. † |
| `aux` | `@ks_tokaux_t` | Tokenizer state preserving the current token boundaries and scan position. † |

**LMX result type:** `@char`.

```c
char * kstrtok ( const char * str , const char * sep , ks_tokaux_t * aux )
```

**Native result:** `char *`.

**Call shape [`kstrtok`](../seq.lm2#L3034):**

```lm2
seq\klib\kstrtok(input_str input_sep input_aux)
```

**C implementation:** [kstring.c:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.c&lang=en#line-37)

Source: [kstring.h:79](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-79) · [LMX adapter: seq.lm2:3023](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3023) · [kstring.h:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-83) · [LMX adapter: seq.lm2:3023](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3023)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: kstring.h:83 (klib: kstrtok)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-83) · [LMX adapter: seq.lm2:3023](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3023)


<a id="method-capi_82b9d4ab2138a4b3"></a>
## `kt_for`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n_threads` | `int` | Number of worker threads requested for parallel processing. † |
| `func` | `kt_for_func_callback` | Callback processing one indexed work item and receiving the worker-thread index. † |
| `data` | `@` | Shared application context passed to each work-item callback. † |
| `n` | `long` | Number of indexed work items to process. † |

```c
void kt_for ( int n_threads , void ( * func ) ( void * , long , int ) , void * data , long n )
```

**Native result:** `void`.

**Call shape [`kt_for`](../seq.lm2#L3270):**

```lm2
seq\klib\kt_for(input_n_threads input_func input_data input_n)
```

**C implementation:** [kthread.c:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkthread.c&lang=en#line-48)

Source: [kthread.h:8](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkthread.h&lang=en#line-8) · [LMX adapter: seq.lm2:3259](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3259)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_78ce89e770030eef"></a>
## `kt_forpool`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `_fp` | `@` | Reusable worker-pool state used to dispatch indexed parallel tasks. † |
| `func` | `kt_forpool_func_callback` | Callback processing one indexed work item and receiving the worker-thread index. † |
| `data` | `@` | Shared application context passed to each work-item callback. † |
| `n` | `long` | Number of indexed work items to process. † |

```c
void kt_forpool ( void * _fp , void ( * func ) ( void * , long , int ) , void * data , long n )
```

**Native result:** `void`.

**Call shape [`kt_forpool`](../seq.lm2#L3532):**

```lm2
seq\klib\kt_forpool(input__fp input_func input_data input_n)
```

**C implementation:** [kthread.c:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkthread.c&lang=en#line-158)

Source: [kthread.h:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkthread.h&lang=en#line-13) · [LMX adapter: seq.lm2:3521](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3521)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_747c463067d38bd6"></a>
## `kt_forpool_destroy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `_fp` | `@` | Reusable worker-pool state used to dispatch indexed parallel tasks. † |

```c
void kt_forpool_destroy ( void * _fp )
```

**Native result:** `void`.

**Call shape [`kt_forpool_destroy`](../seq.lm2#L4161):**

```lm2
seq\klib\kt_forpool_destroy(input__fp)
```

**C implementation:** [kthread.c:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkthread.c&lang=en#line-145)

Source: [kthread.h:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkthread.h&lang=en#line-12) · [LMX adapter: seq.lm2:4157](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4157)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_070b45324d58ab3a"></a>
## `kt_forpool_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n_threads` | `int` | Number of worker threads requested for parallel processing. † |

**LMX result type:** `@`.

```c
void * kt_forpool_init ( int n_threads )
```

**Native result:** `void *`.

**Call shape [`kt_forpool_init`](../seq.lm2#L2708):**

```lm2
seq\klib\kt_forpool_init(input_n_threads)
```

**C implementation:** [kthread.c:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkthread.c&lang=en#line-126)

Source: [kthread.h:11](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkthread.h&lang=en#line-11) · [LMX adapter: seq.lm2:2703](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2703)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_8efff6fdce9faf4f"></a>
## `kt_pipeline`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n_threads` | `int` | Number of worker threads requested for parallel processing. † |
| `func` | `kt_pipeline_func_callback` | Pipeline callback processing a particular stage and its current item. † |
| `shared_data` | `@` | Shared application context passed to pipeline-stage callbacks. † |
| `n_steps` | `int` | Number of processing stages in the pipeline. † |

```c
void kt_pipeline ( int n_threads , void * ( * func ) ( void * , int , void * ) , void * shared_data , int n_steps )
```

**Native result:** `void`.

**Call shape [`kt_pipeline`](../seq.lm2#L3286):**

```lm2
seq\klib\kt_pipeline(input_n_threads input_func input_shared_data input_n_steps)
```

**C implementation:** [kthread.c:228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkthread.c&lang=en#line-228)

Source: [kthread.h:9](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkthread.h&lang=en#line-9) · [LMX adapter: seq.lm2:3275](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3275)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_561dd46dd2579bcd"></a>
## `kurl_buflen`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ku` | `@kurl_t` | Buffered URL/file input state retaining transport, buffer and current byte position. † |
| `len` | `int` | Requested input-buffer capacity in bytes. † |

**LMX result type:** `int`.

```c
int kurl_buflen ( kurl_t * ku , int len )
```

**Native result:** `int`.

**Call shape [`kurl_buflen`](../seq.lm2#L4048):**

```lm2
seq\klib\kurl_buflen(input_ku input_len)
```

**C implementation:** [kurl.c:209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.c&lang=en#line-209)

Source: [kurl.h:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.h&lang=en#line-32) · [LMX adapter: seq.lm2:4041](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4041)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_419fcb1ef4a5e3a0"></a>
## `kurl_close`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ku` | `@kurl_t` | Buffered URL/file input state retaining transport, buffer and current byte position. † |

**LMX result type:** `int`.

```c
int kurl_close ( kurl_t * ku )
```

**Native result:** `int`.

**Call shape [`kurl_close`](../seq.lm2#L4498):**

```lm2
seq\klib\kurl_close(input_ku)
```

**C implementation:** [kurl.c:127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.c&lang=en#line-127)

Source: [kurl.h:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.h&lang=en#line-29) · [LMX adapter: seq.lm2:4493](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4493)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_4939f5d3b5eb24e3"></a>
## `kurl_destroy`

### Arguments

No arguments.

```c
void kurl_destroy ( void )
```

**Native result:** `void`.

**Call shape [`kurl_destroy`](../seq.lm2#L4152):**

```lm2
seq\klib\kurl_destroy()
```

**C implementation:** [kurl.c:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.c&lang=en#line-48)

Source: [kurl.h:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.h&lang=en#line-25) · [LMX adapter: seq.lm2:4148](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4148)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_641b0b47e6c3d65c"></a>
## `kurl_dopen`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fd` | `int` | Existing native file descriptor wrapped by the stream. † |

**LMX result type:** `@kurl_t`.

```c
kurl_t * kurl_dopen ( int fd )
```

**Native result:** `kurl_t *`.

**Call shape [`kurl_dopen`](../seq.lm2#L2674):**

```lm2
seq\klib\kurl_dopen(input_fd)
```

**C implementation:** [kurl.c:195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.c&lang=en#line-195)

Source: [kurl.h:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.h&lang=en#line-28) · [LMX adapter: seq.lm2:2669](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2669)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_f8e0bd2d1d84c821"></a>
## `kurl_eof`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ku` | `const: @kurl_t` | Buffered URL/file input state retaining transport, buffer and current byte position. † |

**LMX result type:** `int`.

```c
int kurl_eof ( const kurl_t * ku )
```

**Native result:** `int`.

**Call shape [`kurl_eof`](../seq.lm2#L4331):**

```lm2
seq\klib\kurl_eof(input_ku)
```

**C implementation:** [kurl.c:281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.c&lang=en#line-281)

Source: [kurl.h:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.h&lang=en#line-35) · [LMX adapter: seq.lm2:4326](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4326)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_75a1e06a63d62b87"></a>
## `kurl_error`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ku` | `const: @kurl_t` | Buffered URL/file input state retaining transport, buffer and current byte position. † |

**LMX result type:** `int`.

```c
int kurl_error ( const kurl_t * ku )
```

**Native result:** `int`.

**Call shape [`kurl_error`](../seq.lm2#L4336):**

```lm2
seq\klib\kurl_error(input_ku)
```

**C implementation:** [kurl.c:293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.c&lang=en#line-293)

Source: [kurl.h:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.h&lang=en#line-37) · [LMX adapter: seq.lm2:4326](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4326)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_bd8691a0e231a6d6"></a>
## `kurl_fileno`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ku` | `const: @kurl_t` | Buffered URL/file input state retaining transport, buffer and current byte position. † |

**LMX result type:** `int`.

```c
int kurl_fileno ( const kurl_t * ku )
```

**Native result:** `int`.

**Call shape [`kurl_fileno`](../seq.lm2#L4341):**

```lm2
seq\klib\kurl_fileno(input_ku)
```

**C implementation:** [kurl.c:287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.c&lang=en#line-287)

Source: [kurl.h:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.h&lang=en#line-36) · [LMX adapter: seq.lm2:4326](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4326)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_7a4ddbf7679d72cd"></a>
## `kurl_init`

### Arguments

No arguments.

**LMX result type:** `int`.

```c
int kurl_init ( void )
```

**Native result:** `int`.

**Call shape [`kurl_init`](../seq.lm2#L4137):**

```lm2
seq\klib\kurl_init()
```

**C implementation:** [kurl.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.c&lang=en#line-43)

Source: [kurl.h:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.h&lang=en#line-24) · [LMX adapter: seq.lm2:4132](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4132)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_0cca500a4b08c221"></a>
## `kurl_open`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `url` | `const: @char` | URI or URL identifying the resource used by the operation. † |
| `opt` | `@kurl_opt_t` | URL-stream configuration containing transport and buffering options. † |

**LMX result type:** `@kurl_t`.

```c
kurl_t * kurl_open ( const char * url , kurl_opt_t * opt )
```

**Native result:** `kurl_t *`.

**Call shape [`kurl_open`](../seq.lm2#L3124):**

```lm2
seq\klib\kurl_open(input_url input_opt)
```

**C implementation:** [kurl.c:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.c&lang=en#line-141)

Source: [kurl.h:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.h&lang=en#line-27) · [LMX adapter: seq.lm2:3117](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3117)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_b90ee98781deacbf"></a>
## `kurl_read`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ku` | `@kurl_t` | Buffered URL/file input state retaining transport, buffer and current byte position. † |
| `buf` | `@` | Destination buffer receiving input bytes. † |
| `nbytes` | `size_t` | Amount of data measured in bytes. † |

**LMX result type:** `native_ssize_t`.

```c
ssize_t kurl_read ( kurl_t * ku , void * buf , size_t nbytes )
```

**Native result:** `ssize_t`.

**Call shape [`kurl_read`](../seq.lm2#L4076):**

```lm2
seq\klib\kurl_read(input_ku input_buf input_nbytes)
```

**C implementation:** [kurl.c:219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.c&lang=en#line-219)

Source: [kurl.h:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.h&lang=en#line-30) · [LMX adapter: seq.lm2:4067](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4067)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_23c9c8d4325d88b7"></a>
## `kurl_seek`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ku` | `@kurl_t` | Buffered URL/file input state retaining transport, buffer and current byte position. † |
| `offset` | `off_t` | Byte displacement used to reposition the stream. † |
| `whence` | `int` | Origin for the displacement: beginning, current position or end where supported. † |

**LMX result type:** `off_t`.

```c
off_t kurl_seek ( kurl_t * ku , off_t offset , int whence )
```

**Native result:** `off_t`.

**Call shape [`kurl_seek`](../seq.lm2#L4062):**

```lm2
seq\klib\kurl_seek(input_ku input_offset input_whence)
```

**C implementation:** [kurl.c:241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.c&lang=en#line-241)

Source: [kurl.h:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.h&lang=en#line-31) · [LMX adapter: seq.lm2:4053](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4053)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_fb43f7497500e365"></a>
## `kurl_tell`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ku` | `const: @kurl_t` | Buffered URL/file input state retaining transport, buffer and current byte position. † |

**LMX result type:** `off_t`.

```c
off_t kurl_tell ( const kurl_t * ku )
```

**Native result:** `off_t`.

**Call shape [`kurl_tell`](../seq.lm2#L4350):**

```lm2
seq\klib\kurl_tell(input_ku)
```

**C implementation:** [kurl.c:275](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.c&lang=en#line-275)

Source: [kurl.h:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.h&lang=en#line-34) · [LMX adapter: seq.lm2:4345](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-4345)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_d7ffd06d948c0176"></a>
## `kvsprintf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@kstring_t` | Dynamic string holding its character buffer, current byte length and allocated capacity. † |
| `fmt` | `const: @char` | Format string describing the conversion of values to or from text. † |
| `ap` | `va_list` | Native variable-argument list used by this operation. † |

**LMX result type:** `int`.

```c
int kvsprintf ( kstring_t * s , const char * fmt , va_list ap ) KS_ATTR_PRINTF ( 2 , 0 )
```

**Native result:** `int`.

**Call shape [`kvsprintf`](../seq.lm2#L3995):**

```lm2
seq\klib\kvsprintf(input_s input_fmt input_ap)
```

**C implementation:** [kstring.c:8](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.c&lang=en#line-8)

Source: [kstring.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-72) · [LMX adapter: seq.lm2:3986](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3986)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [C source: kstring.h:72 (klib: kvsprintf)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-72) · [LMX adapter: seq.lm2:3986](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-3986)


<a id="method-capi_a3a5a0cc000bbc49"></a>
## `lmx_klib_strdup`

LMX adapter, MIT. Private ISO C99 replacement for the POSIX strdup calls. Upstream source is included by the wrapper only after standard headers.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const: @char` | Zero-terminated string copied into a newly allocated buffer. † |

**LMX result type:** `@char`.

```c
static char * lmx_klib_strdup ( const char * s )
```

**Native result:** `char *`.

**Call shape [`lmx_klib_strdup`](../seq.lm2#L2562):**

```lm2
seq\klib\lmx_klib_strdup(input_s)
```

**Implementation in header:** [c99_strdup.h:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Flmx%2Fc99_strdup.h&lang=en#line-7) · [LMX adapter: seq.lm2:2555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2555)

Source: [c99_strdup.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Flmx%2Fc99_strdup.h&lang=en#line-1) · [LMX adapter: seq.lm2:2555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2555) · [c99_strdup.h:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Flmx%2Fc99_strdup.h&lang=en#line-7) · [LMX adapter: seq.lm2:2555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2555)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)
