# base:klib — method reference

Pinned source version: `snapshot 97a0fcb790b4`. License: MIT; LICENSE.txt and per-file notices retained.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

<a id="method-capi_87da63c2c0b7a463"></a>
## `bgzf_check_EOF`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fp` | `@BGZF` | BGZF file handler opened for reading |

**LMX result type:** `int`.

```c
int bgzf_check_EOF ( BGZF * fp )
```

Check if the BGZF end-of-file (EOF) marker is present

**Result:** 1 if EOF is present; 0 if not or on I/O error

**Call shape [`bgzf_check_EOF`](../seq.lm2#L4324):**

```lm2
seq\klib\bgzf_check_EOF(input_fp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bgzf.c:460](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=en#line-460)

Source: [bgzf.h:137](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L137) · [bgzf.h:143](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L143)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib: bgzf_check_EOF](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L143)


<a id="method-capi_f50ac6a22fbbccee"></a>
## `bgzf_close`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fp` | `@BGZF` | BGZF file handler |

**LMX result type:** `int`.

```c
int bgzf_close ( BGZF * fp )
```

Close the BGZF and free all associated resources.

**Result:** 0 on success and -1 on error

**Call shape [`bgzf_close`](../seq.lm2#L4331):**

```lm2
seq\klib\bgzf_close(input_fp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bgzf.c:433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=en#line-433)

Source: [bgzf.h:86](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L86) · [bgzf.h:92](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L92)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib: bgzf_close](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L92)


<a id="method-capi_485ef2424e2c4cf8"></a>
## `bgzf_dopen`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fd` | `int` | file descriptor |
| `mode` | `const_char_ptr` | mode matching /[rwu0-9]+/: 'r' for reading, 'w' for writing and a digit specifies the zlib compression level; if both 'r' and 'w' are present, 'w' is ignored. |

**LMX result type:** `@BGZF`.

```c
BGZF * bgzf_dopen ( int fd , const char * mode )
```

Open an existing file descriptor for reading or writing.

**Result:** BGZF file handler; 0 on error

**Call shape [`bgzf_dopen`](../seq.lm2#L3307):**

```lm2
seq\klib\bgzf_dopen(input_fd input_mode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bgzf.c:154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=en#line-154)

Source: [bgzf.h:69](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L69) · [bgzf.h:77](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L77)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib: bgzf_dopen](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L77)


<a id="method-capi_ebd7fe240f351982"></a>
## `bgzf_flush`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fp` | `@BGZF` | Blocked-gzip stream state containing the file handle and compressed/uncompressed block buffers. † |

**LMX result type:** `int`.

```c
int bgzf_flush ( BGZF * fp )
```

Write the data in the buffer to the file.

**Native result:** `int`.

**Call shape [`bgzf_flush`](../seq.lm2#L4337):**

```lm2
seq\klib\bgzf_flush(input_fp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bgzf.c:391](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=en#line-391)

Source: [bgzf.h:114](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L114) · [bgzf.h:117](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L117)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib: bgzf_flush](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L117)


<a id="method-capi_56fe30f9a753d09e"></a>
## `bgzf_flush_try`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fp` | `@BGZF` | Blocked-gzip stream state containing the file handle and compressed/uncompressed block buffers. † |
| `size` | `native_ssize_t` | Number of additional uncompressed bytes whose fit is checked before flushing the block. † |

**LMX result type:** `int`.

```c
int bgzf_flush_try ( BGZF * fp , ssize_t size )
```

Flush the file if the remaining buffer size is smaller than _size_

**Native result:** `int`.

**Call shape [`bgzf_flush_try`](../seq.lm2#L3590):**

```lm2
seq\klib\bgzf_flush_try(input_fp input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bgzf.c:407](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=en#line-407)

Source: [bgzf.h:165](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L165) · [bgzf.h:168](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L168)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib: bgzf_flush_try](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L168)


<a id="method-capi_81ab0deea6128d3d"></a>
## `bgzf_getc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fp` | `@BGZF` | BGZF file handler |

**LMX result type:** `int`.

```c
int bgzf_getc ( BGZF * fp )
```

Read one byte from a BGZF file. It is faster than bgzf_read()

**Result:** byte read; -1 on end-of-file or error

**Call shape [`bgzf_getc`](../seq.lm2#L4344):**

```lm2
seq\klib\bgzf_getc(input_fp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bgzf.c:505](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=en#line-505)

Source: [bgzf.h:170](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L170) · [bgzf.h:175](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L175)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib: bgzf_getc](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L175)


<a id="method-capi_349a1e80170a7bc3"></a>
## `bgzf_getline`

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

Read one line from a BGZF file. It is faster than bgzf_getc()

**Result:** length of the string; 0 on end-of-file; negative on error

**Call shape [`bgzf_getline`](../seq.lm2#L3577):**

```lm2
seq\klib\bgzf_getline(input_fp input_delim input_str)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bgzf.c:525](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=en#line-525)

Source: [bgzf.h:177](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L177) · [bgzf.h:185](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L185)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib: bgzf_getline](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L185)


<a id="method-capi_95c28d4ddeed065c"></a>
## `bgzf_is_bgzf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fn` | `const_char_ptr` | file name |

**LMX result type:** `int`.

```c
int bgzf_is_bgzf ( const char * fn )
```

Check if a file is in the BGZF format

**Result:** 1 if _fn_ is BGZF; 0 if not or on I/O error

**Call shape [`bgzf_is_bgzf`](../seq.lm2#L2564):**

```lm2
seq\klib\bgzf_is_bgzf(input_fn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bgzf.c:493](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=en#line-493)

Source: [bgzf.h:145](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L145) · [bgzf.h:151](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L151)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib: bgzf_is_bgzf](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L151)


<a id="method-capi_d8853ded5ecc1cf0"></a>
## `bgzf_open`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `const_char_ptr` | Filesystem path of the file or directory accessed by the operation. † |
| `mode` | `const_char_ptr` | File access and compression mode string for the BGZF stream. † |

**LMX result type:** `@BGZF`.

```c
BGZF * bgzf_open ( const char * path , const char * mode )
```

Open the specified file for reading or writing.

**Native result:** `BGZF *`.

**Call shape [`bgzf_open`](../seq.lm2#L2585):**

```lm2
seq\klib\bgzf_open(input_path input_mode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bgzf.c:137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=en#line-137)

Source: [bgzf.h:81](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L81) · [bgzf.h:84](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L84)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib: bgzf_open](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L84)


<a id="method-capi_82e5a7ae726769ca"></a>
## `bgzf_read`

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

Read up to _length_ bytes from the file storing into _data_.

**Result:** number of bytes actually read; 0 on end-of-file and -1 on error

**Call shape [`bgzf_read`](../seq.lm2#L3606):**

```lm2
seq\klib\bgzf_read(input_fp input_data input_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bgzf.c:363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=en#line-363)

Source: [bgzf.h:94](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L94) · [bgzf.h:102](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L102)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib: bgzf_read](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L102)


<a id="method-capi_787f4bf5c702b0f4"></a>
## `bgzf_read_block`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fp` | `@BGZF` | Blocked-gzip stream state containing the file handle and compressed/uncompressed block buffers. † |

**LMX result type:** `int`.

```c
int bgzf_read_block ( BGZF * fp )
```

Read the next BGZF block.

**Native result:** `int`.

**Call shape [`bgzf_read_block`](../seq.lm2#L4350):**

```lm2
seq\klib\bgzf_read_block(input_fp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bgzf.c:328](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=en#line-328)

Source: [bgzf.h:187](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L187) · [bgzf.h:190](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L190)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib: bgzf_read_block](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L190)


<a id="method-capi_193863d0615ac20f"></a>
## `bgzf_seek`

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

Set the file to read from the location specified by _pos_.

**Result:** 0 on success and -1 on error

**Call shape [`bgzf_seek`](../seq.lm2#L3561):**

```lm2
seq\klib\bgzf_seek(input_fp input_pos input_whence)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bgzf.c:472](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=en#line-472)

Source: [bgzf.h:127](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L127) · [bgzf.h:135](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L135)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib: bgzf_seek](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L135)


<a id="method-capi_c133e6ae9c5c5404"></a>
## `bgzf_set_cache_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fp` | `@BGZF` | BGZF file handler |
| `size` | `int` | size of cache in bytes; 0 to disable caching (default) |

```c
void bgzf_set_cache_size ( BGZF * fp , int size )
```

Set the cache size. Only effective when compiled with -DBGZF_CACHE.

**Native result:** `void`.

**Call shape [`bgzf_set_cache_size`](../seq.lm2#L3545):**

```lm2
seq\klib\bgzf_set_cache_size(input_fp input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bgzf.c:455](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=en#line-455)

Source: [bgzf.h:157](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L157) · [bgzf.h:163](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L163)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib: bgzf_set_cache_size](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L163)


<a id="method-capi_bbe2962e08dbdaca"></a>
## `bgzf_write`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fp` | `@BGZF` | BGZF file handler |
| `data` | `const_void_ptr` | data array to write |
| `length` | `native_ssize_t` | size of data to write |

**LMX result type:** `native_ssize_t`.

```c
ssize_t bgzf_write ( BGZF * fp , const void * data , ssize_t length )
```

Write _length_ bytes from _data_ to the file.

**Result:** number of bytes actually written; -1 on error

**Call shape [`bgzf_write`](../seq.lm2#L3533):**

```lm2
seq\klib\bgzf_write(input_fp input_data input_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bgzf.c:414](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=en#line-414)

Source: [bgzf.h:104](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L104) · [bgzf.h:112](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L112)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib: bgzf_write](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L112)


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

**Call shape [`calloc2`](../seq.lm2#L2812):**

```lm2
seq\klib\calloc2(input_n_row input_n_col input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [khmm.h:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=en#line-97)

Source: [khmm.h:97](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L97)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib: calloc2](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L97)


<a id="method-capi_38d28ecff2186262"></a>
## `hmm_Q`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hp` | `@const_hmm_par_t` | Hidden Markov model parameters: state and symbol counts, transition probabilities and emission probabilities. † |
| `he` | `@const_hmm_exp_t` | Expected transition and emission counts, together with the cached EM objective contribution. † |

**LMX result type:** `FLOAT`.

```c
FLOAT hmm_Q ( const hmm_par_t * hp , const hmm_exp_t * he )
```

the Q function that should be maximized in EM

the EM-Q function

**Native result:** `FLOAT`.

**Call shape [`hmm_Q`](../seq.lm2#L3786):**

```lm2
seq\klib\hmm_Q(input_hp input_he)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [khmm.c:363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=en#line-363)

Source: [khmm.c:361](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.c#L361) · [khmm.h:88](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L88) · [khmm.h:89](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L89)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib: hmm_Q](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L89)


<a id="method-capi_8ab9b8dd7b27c47c"></a>
## `hmm_Q0`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hp` | `@const_hmm_par_t` | Hidden Markov model parameters: state and symbol counts, transition probabilities and emission probabilities. † |
| `he` | `@hmm_exp_t` | Expected transition and emission counts, together with the cached EM objective contribution. † |

**LMX result type:** `FLOAT`.

```c
FLOAT hmm_Q0 ( const hmm_par_t * hp , hmm_exp_t * he )
```

**Native result:** `FLOAT`.

**Call shape [`hmm_Q0`](../seq.lm2#L3836):**

```lm2
seq\klib\hmm_Q0(input_hp input_he)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [khmm.c:326](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=en#line-326)

Source: [khmm.h:90](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L90)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib: hmm_Q0](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L90)


<a id="method-capi_4d0108a8a1c8b39a"></a>
## `hmm_Viterbi`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hp` | `@const_hmm_par_t` | Hidden Markov model parameters: state and symbol counts, transition probabilities and emission probabilities. † |
| `hd` | `@hmm_data_t` | Observation-sequence state containing symbols, forward/backward tables and decoded state paths. † |

**LMX result type:** `FLOAT`.

```c
FLOAT hmm_Viterbi ( const hmm_par_t * hp , hmm_data_t * hd )
```

Viterbi, forward and backward algorithms

Viterbi algorithm

**Native result:** `FLOAT`.

**Call shape [`hmm_Viterbi`](../seq.lm2#L3799):**

```lm2
seq\klib\hmm_Viterbi(input_hp input_hd)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [khmm.c:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=en#line-83)

Source: [khmm.c:81](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.c#L81) · [khmm.h:73](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L73) · [khmm.h:74](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L74)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib: hmm_Viterbi](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L74)


<a id="method-capi_cdb1f0d3d77383c2"></a>
## `hmm_add_expect`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `he0` | `@const_hmm_exp_t` | Source expected counts added to the destination statistics. † |
| `he1` | `@hmm_exp_t` | In/out expected counts accumulating the source statistics. † |

```c
void hmm_add_expect ( const hmm_exp_t * he0 , hmm_exp_t * he1 )
```

add he0 counts to he1 counts

add he0 to he1

**Native result:** `void`.

**Call shape [`hmm_add_expect`](../seq.lm2#L3730):**

```lm2
seq\klib\hmm_add_expect(input_he0 input_he1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [khmm.c:346](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=en#line-346)

Source: [khmm.c:344](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.c#L344) · [khmm.h:86](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L86) · [khmm.h:87](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L87)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib: hmm_add_expect](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L87)


<a id="method-capi_0606e983e49f42ba"></a>
## `hmm_backward`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hp` | `@const_hmm_par_t` | Hidden Markov model parameters: state and symbol counts, transition probabilities and emission probabilities. † |
| `hd` | `@hmm_data_t` | Observation-sequence state containing symbols, forward/backward tables and decoded state paths. † |

```c
void hmm_backward ( const hmm_par_t * hp , hmm_data_t * hd )
```

backward algorithm

**Native result:** `void`.

**Call shape [`hmm_backward`](../seq.lm2#L3810):**

```lm2
seq\klib\hmm_backward(input_hp input_hd)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [khmm.c:210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=en#line-210)

Source: [khmm.c:208](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.c#L208) · [khmm.h:77](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L77)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib: hmm_backward](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L77)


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

**Call shape [`hmm_delete_data`](../seq.lm2#L4429):**

```lm2
seq\klib\hmm_delete_data(input_hd)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [khmm.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=en#line-46)

Source: [khmm.h:69](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L69)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib: hmm_delete_data](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L69)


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

**Call shape [`hmm_delete_exp`](../seq.lm2#L4438):**

```lm2
seq\klib\hmm_delete_exp(input_he)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [khmm.c:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=en#line-71)

Source: [khmm.h:72](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L72)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib: hmm_delete_exp](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L72)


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

**Call shape [`hmm_delete_par`](../seq.lm2#L4447):**

```lm2
seq\klib\hmm_delete_par(input_hp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [khmm.c:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=en#line-24)

Source: [khmm.h:66](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L66)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib: hmm_delete_par](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L66)


<a id="method-capi_52e3a753c87ca7f4"></a>
## `hmm_expect`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hp` | `@const_hmm_par_t` | Hidden Markov model parameters: state and symbol counts, transition probabilities and emission probabilities. † |
| `hd` | `@const_hmm_data_t` | Observation-sequence state containing symbols, forward/backward tables and decoded state paths. † |

**LMX result type:** `@hmm_exp_t`.

```c
hmm_exp_t * hmm_expect ( const hmm_par_t * hp , const hmm_data_t * hd )
```

expected counts of transitions and emissions

expected counts

**Native result:** `hmm_exp_t *`.

**Call shape [`hmm_expect`](../seq.lm2#L3756):**

```lm2
seq\klib\hmm_expect(input_hp input_hd)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [khmm.c:297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=en#line-297)

Source: [khmm.c:295](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.c#L295) · [khmm.h:84](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L84) · [khmm.h:85](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L85)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib: hmm_expect](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L85)


<a id="method-capi_8389c1ec5280e5e2"></a>
## `hmm_forward`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hp` | `@const_hmm_par_t` | Hidden Markov model parameters: state and symbol counts, transition probabilities and emission probabilities. † |
| `hd` | `@hmm_data_t` | Observation-sequence state containing symbols, forward/backward tables and decoded state paths. † |

```c
void hmm_forward ( const hmm_par_t * hp , hmm_data_t * hd )
```

forward algorithm

**Native result:** `void`.

**Call shape [`hmm_forward`](../seq.lm2#L3817):**

```lm2
seq\klib\hmm_forward(input_hp input_hd)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [khmm.c:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=en#line-145)

Source: [khmm.c:143](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.c#L143) · [khmm.h:76](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L76)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib: hmm_forward](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L76)


<a id="method-capi_f29b7270c41e4a0e"></a>
## `hmm_lk`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hd` | `@const_hmm_data_t` | Observation-sequence state containing symbols, forward/backward tables and decoded state paths. † |

**LMX result type:** `FLOAT`.

```c
FLOAT hmm_lk ( const hmm_data_t * hd )
```

log-likelihood of the observations (natural based)

log-likelihood of the observation

**Native result:** `FLOAT`.

**Call shape [`hmm_lk`](../seq.lm2#L4361):**

```lm2
seq\klib\hmm_lk(input_hd)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [khmm.c:245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=en#line-245)

Source: [khmm.c:243](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.c#L243) · [khmm.h:78](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L78) · [khmm.h:79](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L79)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib: hmm_lk](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L79)


<a id="method-capi_56c17ecfddd8f7d6"></a>
## `hmm_new_data`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `L` | `int` | Number of observed or simulated symbols in the sequence. † |
| `seq` | `const_char_ptr` | Encoded observation symbols whose likelihood and state path will be analysed. † |
| `hp` | `@const_hmm_par_t` | Hidden Markov model parameters: state and symbol counts, transition probabilities and emission probabilities. † |

**LMX result type:** `@hmm_data_t`.

```c
hmm_data_t * hmm_new_data ( int L , const char * seq , const hmm_par_t * hp )
```

initialize and destroy hmm_data_t

new/delete hmm_data_t

**Native result:** `hmm_data_t *`.

**Call shape [`hmm_new_data`](../seq.lm2#L3334):**

```lm2
seq\klib\hmm_new_data(input_L input_seq input_hp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [khmm.c:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=en#line-37)

Source: [khmm.c:35](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.c#L35) · [khmm.h:67](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L67) · [khmm.h:68](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L68)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib: hmm_new_data](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L68)


<a id="method-capi_eef47ff45daf158f"></a>
## `hmm_new_exp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hp` | `@const_hmm_par_t` | Hidden Markov model parameters: state and symbol counts, transition probabilities and emission probabilities. † |

**LMX result type:** `@hmm_exp_t`.

```c
hmm_exp_t * hmm_new_exp ( const hmm_par_t * hp )
```

initialize and destroy hmm_exp_t

new/delete hmm_exp_t

**Native result:** `hmm_exp_t *`.

**Call shape [`hmm_new_exp`](../seq.lm2#L4372):**

```lm2
seq\klib\hmm_new_exp(input_hp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [khmm.c:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=en#line-60)

Source: [khmm.c:58](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.c#L58) · [khmm.h:70](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L70) · [khmm.h:71](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L71)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib: hmm_new_exp](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L71)


<a id="method-capi_146269dc5da7c7de"></a>
## `hmm_new_par`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `int` | Number of possible observation symbols in the model alphabet. † |
| `n` | `int` | Number of hidden states in the model. † |

**LMX result type:** `@hmm_par_t`.

```c
hmm_par_t * hmm_new_par ( int m , int n )
```

initialize and destroy hmm_par_t

new/delete hmm_par_t

**Native result:** `hmm_par_t *`.

**Call shape [`hmm_new_par`](../seq.lm2#L2799):**

```lm2
seq\klib\hmm_new_par(input_m input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [khmm.c:10](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=en#line-10)

Source: [khmm.c:8](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.c#L8) · [khmm.h:64](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L64) · [khmm.h:65](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L65)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib: hmm_new_par](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L65)


<a id="method-capi_896d6db68f4a1387"></a>
## `hmm_post_decode`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hp` | `@const_hmm_par_t` | Hidden Markov model parameters: state and symbol counts, transition probabilities and emission probabilities. † |
| `hd` | `@hmm_data_t` | Observation-sequence state containing symbols, forward/backward tables and decoded state paths. † |

```c
void hmm_post_decode ( const hmm_par_t * hp , hmm_data_t * hd )
```

posterior decoding

**Native result:** `void`.

**Call shape [`hmm_post_decode`](../seq.lm2#L3824):**

```lm2
seq\klib\hmm_post_decode(input_hp input_hd)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [khmm.c:264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=en#line-264)

Source: [khmm.c:262](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.c#L262) · [khmm.h:82](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L82) · [khmm.h:83](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L83)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib: hmm_post_decode](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L83)


<a id="method-capi_d49a601b24731755"></a>
## `hmm_post_state`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hp` | `@const_hmm_par_t` | Hidden Markov model parameters: state and symbol counts, transition probabilities and emission probabilities. † |
| `hd` | `@const_hmm_data_t` | Observation-sequence state containing symbols, forward/backward tables and decoded state paths. † |
| `u` | `int` | One-based position in the observation sequence for which posterior state probabilities are calculated. † |
| `prob` | `@FLOAT` | Output array receiving one posterior probability per hidden state. † |

**LMX result type:** `FLOAT`.

```c
FLOAT hmm_post_state ( const hmm_par_t * hp , const hmm_data_t * hd , int u , FLOAT * prob )
```

posterior probability at the position on the sequence

posterior probability of states

**Native result:** `FLOAT`.

**Call shape [`hmm_post_state`](../seq.lm2#L3773):**

```lm2
seq\klib\hmm_post_state(input_hp input_hd input_u input_prob)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [khmm.c:286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=en#line-286)

Source: [khmm.c:284](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.c#L284) · [khmm.h:80](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L80) · [khmm.h:81](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L81)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib: hmm_post_state](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L81)


<a id="method-capi_4fb2bac07983c619"></a>
## `hmm_pre_backward`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hp` | `@hmm_par_t` | Hidden Markov model parameters: state and symbol counts, transition probabilities and emission probabilities. † |

```c
void hmm_pre_backward ( hmm_par_t * hp )
```

precalculate hp->ae

**Native result:** `void`.

**Call shape [`hmm_pre_backward`](../seq.lm2#L4453):**

```lm2
seq\klib\hmm_pre_backward(input_hp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [khmm.c:194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=en#line-194)

Source: [khmm.c:192](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.c#L192) · [khmm.h:75](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L75)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib: hmm_pre_backward](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L75)


<a id="method-capi_d936d36d9ec5b7c2"></a>
## `hmm_simulate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hp` | `@const_hmm_par_t` | Hidden Markov model parameters: state and symbol counts, transition probabilities and emission probabilities. † |
| `L` | `int` | Number of observed or simulated symbols in the sequence. † |

**LMX result type:** `@char`.

```c
char * hmm_simulate ( const hmm_par_t * hp , int L )
```

simulate sequences

simulate sequence

**Native result:** `char *`.

**Call shape [`hmm_simulate`](../seq.lm2#L3743):**

```lm2
seq\klib\hmm_simulate(input_hp input_L)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [khmm.c:386](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=en#line-386)

Source: [khmm.c:384](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.c#L384) · [khmm.h:91](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L91) · [khmm.h:92](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L92)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib: hmm_simulate](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L92)


<a id="method-capi_2b30ff58570fae00"></a>
## `kba_alloc`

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

Allocate memory from a blocked arena

**Result:** pointer to the memory on success; NULL on insufficient memory or
when len is longer than block length

**Call shape [`kba_alloc`](../seq.lm2#L3701):**

```lm2
seq\klib\kba_alloc(input_kba input_len input_aln)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kbarena.c:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.c&lang=en#line-62)

Source: [kbarena.h:22](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbarena.h#L22) · [kbarena.h:31](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbarena.h#L31)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_f6d2f072a45130d1"></a>
## `kba_capacity`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ba_` | `const_void_ptr` | Block-arena allocator state containing allocated chunks and the saved allocation checkpoint. † |

**LMX result type:** `size_t`.

```c
size_t kba_capacity ( const void * ba_ )
```

Get the capacity in byte

**Native result:** `size_t`.

**Call shape [`kba_capacity`](../seq.lm2#L2687):**

```lm2
seq\klib\kba_capacity(input_ba_)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kbarena.c:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.c&lang=en#line-52)

Source: [kbarena.h:39](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbarena.h#L39) · [kbarena.h:40](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbarena.h#L40)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_7618572d6b658ce5"></a>
## `kba_destroy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `kba` | `@` | Block-arena allocator state containing allocated chunks and the saved allocation checkpoint. † |

```c
void kba_destroy ( void * kba )
```

Destroy a blocked arena

**Native result:** `void`.

**Call shape [`kba_destroy`](../seq.lm2#L4267):**

```lm2
seq\klib\kba_destroy(input_kba)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kbarena.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.c&lang=en#line-42)

Source: [kbarena.h:19](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbarena.h#L19) · [kbarena.h:20](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbarena.h#L20)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_bd8c66105a13329d"></a>
## `kba_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `blen` | `uint` | block length in bytes |

**LMX result type:** `@`.

```c
void * kba_init ( unsigned blen )
```

Initialize a blocked arena

**Result:** pointer to a blocked arena

**Call shape [`kba_init`](../seq.lm2#L4577):**

```lm2
seq\klib\kba_init(input_blen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kbarena.c:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.c&lang=en#line-29)

Source: [kbarena.h:10](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbarena.h#L10) · [kbarena.h:17](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbarena.h#L17)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_45db50e4dcaf93f8"></a>
## `kba_restore`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `kba` | `@` | Block-arena allocator state containing allocated chunks and the saved allocation checkpoint. † |

**LMX result type:** `int`.

```c
int kba_restore ( void * kba )
```

Restore the state (effectively free all memory allocated after the pairing save)

**Native result:** `int`.

**Call shape [`kba_restore`](../seq.lm2#L4252):**

```lm2
seq\klib\kba_restore(input_kba)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kbarena.c:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.c&lang=en#line-96)

Source: [kbarena.h:36](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbarena.h#L36) · [kbarena.h:37](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbarena.h#L37)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_ef03f2a5b75c09d2"></a>
## `kba_save`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `kba` | `@` | Block-arena allocator state containing allocated chunks and the saved allocation checkpoint. † |

**LMX result type:** `int`.

```c
int kba_save ( void * kba )
```

Save the state

**Native result:** `int`.

**Call shape [`kba_save`](../seq.lm2#L4258):**

```lm2
seq\klib\kba_save(input_kba)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kbarena.c:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.c&lang=en#line-86)

Source: [kbarena.h:33](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbarena.h#L33) · [kbarena.h:34](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbarena.h#L34)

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

**Call shape [`kbi_DNAcount64`](../seq.lm2#L4188):**

```lm2
seq\klib\kbi_DNAcount64(input_y input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [kbit.h:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbit.h&lang=en#line-13)

Source: [kbit.h:13](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbit.h#L13)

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

**Call shape [`kbi_popcount64`](../seq.lm2#L4605):**

```lm2
seq\klib\kbi_popcount64(input_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [kbit.h:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbit.h&lang=en#line-6)

Source: [kbit.h:6](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbit.h#L6)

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

**Call shape [`kcalloc`](../seq.lm2#L3685):**

```lm2
seq\klib\kcalloc(input_km input_count input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kalloc.c:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.c&lang=en#line-157)

Source: [kalloc.h:17](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kalloc.h#L17)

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

**Call shape [`kclose`](../seq.lm2#L4242):**

```lm2
seq\klib\kclose(input_handle)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kopen.c:305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkopen.c&lang=en#line-305)

Source: [kopen.h:8](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/lmx/kopen.h#L8)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_bb652c4c124466ac"></a>
## `ke_core_sstq`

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

Compute eigenvalues and eigenvectors for a tridiagonal matrix

**Result:** 0 on success; KE_EXCESS_ITER if too many iterations

**Call shape [`ke_core_sstq`](../seq.lm2#L3438):**

```lm2
seq\klib\ke_core_sstq(input_n input_b input_c input_q input_cal_ev input_eps input_l)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [keigen.c:79](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkeigen.c&lang=en#line-79)

Source: [keigen.h:34](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/keigen.h#L34) · [keigen.h:47](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/keigen.h#L47)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_151dd692a6911762"></a>
## `ke_core_strq`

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

Transform a real symmetric matrix to a tridiagonal matrix

**Native result:** `void`.

**Call shape [`ke_core_strq`](../seq.lm2#L3414):**

```lm2
seq\klib\ke_core_strq(input_n input_q input_b input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [keigen.c:5](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkeigen.c&lang=en#line-5)

Source: [keigen.h:24](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/keigen.h#L24) · [keigen.h:32](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/keigen.h#L32)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_7a7904e9de8bd086"></a>
## `ke_destroy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ke` | `@kexpr_t` | Parsed expression containing its operators, variables and bound function values. † |

```c
void ke_destroy ( kexpr_t * ke )
```

free memory allocated during parsing

**Native result:** `void`.

**Call shape [`ke_destroy`](../seq.lm2#L4482):**

```lm2
seq\klib\ke_destroy(input_ke)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kexpr.c:421](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.c&lang=en#line-421)

Source: [kexpr.h:34](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L34) · [kexpr.h:35](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L35)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_dfbe229775c63c57"></a>
## `ke_eigen_sd`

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

Compute eigenvalues/vectors for a dense symmetric matrix

**Result:** 0 on success; KE_EXCESS_ITER if too many iterations

**Call shape [`ke_eigen_sd`](../seq.lm2#L3398):**

```lm2
seq\klib\ke_eigen_sd(input_n input_a input_v input_cal_ev input_eps input_max_iter)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [keigen.c:175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkeigen.c&lang=en#line-175)

Source: [keigen.h:10](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/keigen.h#L10) · [keigen.h:22](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/keigen.h#L22)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_54aa953f83028ec5"></a>
## `ke_eval`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ke` | `@const_kexpr_t` | Parsed expression containing its operators, variables and bound function values. † |
| `_i` | `@int64_t` | Receives the evaluated value when the expression result is an integer. † |
| `_r` | `@double` | Receives the evaluated value when the expression result is real. † |
| `_s` | `const_char_ptr_ptr` | Receives the string pointer when the expression result is textual. † |
| `ret_type` | `@int` | Receives the evaluated result's type discriminator. † |

**LMX result type:** `int`.

```c
int ke_eval ( const kexpr_t * ke , int64_t * _i , double * _r , const char * * _s , int * ret_type )
```

evaluate expression; return error code; final value is returned via pointers

**Native result:** `int`.

**Call shape [`ke_eval`](../seq.lm2#L3878):**

```lm2
seq\klib\ke_eval(input_ke input__i input__r input__s input_ret_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kexpr.c:366](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.c&lang=en#line-366)

Source: [kexpr.h:56](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L56) · [kexpr.h:57](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L57)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_204bff263cf8d2cf"></a>
## `ke_eval_int`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ke` | `@const_kexpr_t` | Parsed expression containing its operators, variables and bound function values. † |
| `err` | `@int` | Receives parsing or evaluation error information. † |

**LMX result type:** `int64_t`.

```c
int64_t ke_eval_int ( const kexpr_t * ke , int * err )
```

**Native result:** `int64_t`.

**Call shape [`ke_eval_int`](../seq.lm2#L3859):**

```lm2
seq\klib\ke_eval_int(input_ke input_err)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kexpr.c:401](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.c&lang=en#line-401)

Source: [kexpr.h:58](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L58)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_c4c2774230082fc6"></a>
## `ke_eval_real`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ke` | `@const_kexpr_t` | Parsed expression containing its operators, variables and bound function values. † |
| `err` | `@int` | Receives parsing or evaluation error information. † |

**LMX result type:** `double`.

```c
double ke_eval_real ( const kexpr_t * ke , int * err )
```

**Native result:** `double`.

**Call shape [`ke_eval_real`](../seq.lm2#L3848):**

```lm2
seq\klib\ke_eval_real(input_ke input_err)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kexpr.c:411](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.c&lang=en#line-411)

Source: [kexpr.h:59](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L59)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_fad7a63f20eb6de0"></a>
## `ke_parse`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `_s` | `const_char_ptr` | Expression text to parse into the internal expression representation. † |
| `err` | `@int` | Receives parsing or evaluation error information. † |

**LMX result type:** `@kexpr_t`.

```c
kexpr_t * ke_parse ( const char * _s , int * err )
```

parse an expression and return errors in $err

**Native result:** `kexpr_t *`.

**Call shape [`ke_parse`](../seq.lm2#L3168):**

```lm2
seq\klib\ke_parse(input__s input_err)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kexpr.c:354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.c&lang=en#line-354)

Source: [kexpr.h:31](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L31) · [kexpr.h:32](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L32)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_3315d02ab00bf953"></a>
## `ke_print`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ke` | `@const_kexpr_t` | Parsed expression containing its operators, variables and bound function values. † |

```c
void ke_print ( const kexpr_t * ke )
```

print the expression in Reverse Polish notation (RPN)

**Native result:** `void`.

**Call shape [`ke_print`](../seq.lm2#L4382):**

```lm2
seq\klib\ke_print(input_ke)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kexpr.c:517](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.c&lang=en#line-517)

Source: [kexpr.h:61](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L61) · [kexpr.h:62](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L62)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_c079b72b7b7175ba"></a>
## `ke_set_default_func`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ke` | `@kexpr_t` | Parsed expression containing its operators, variables and bound function values. † |

**LMX result type:** `int`.

```c
int ke_set_default_func ( kexpr_t * ke )
```

set default math functions

**Native result:** `int`.

**Call shape [`ke_set_default_func`](../seq.lm2#L4473):**

```lm2
seq\klib\ke_set_default_func(input_ke)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kexpr.c:494](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.c&lang=en#line-494)

Source: [kexpr.h:50](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L50) · [kexpr.h:51](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L51)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_c7f2bd29dd19f81a"></a>
## `ke_set_int`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ke` | `@kexpr_t` | Parsed expression containing its operators, variables and bound function values. † |
| `var` | `const_char_ptr` | Name of the expression variable whose value is assigned. † |
| `x` | `int64_t` | Integer, real or string value assigned to the selected expression variable. † |

**LMX result type:** `int`.

```c
int ke_set_int ( kexpr_t * ke , const char * var , int64_t x )
```

set a variable to integer value and return the occurrence of the variable

**Native result:** `int`.

**Call shape [`ke_set_int`](../seq.lm2#L3983):**

```lm2
seq\klib\ke_set_int(input_ke input_var input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kexpr.c:432](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.c&lang=en#line-432)

Source: [kexpr.h:37](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L37) · [kexpr.h:38](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L38)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_2152d7fcafceb936"></a>
## `ke_set_real`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ke` | `@kexpr_t` | Parsed expression containing its operators, variables and bound function values. † |
| `var` | `const_char_ptr` | Name of the expression variable whose value is assigned. † |
| `x` | `double` | Integer, real or string value assigned to the selected expression variable. † |

**LMX result type:** `int`.

```c
int ke_set_real ( kexpr_t * ke , const char * var , double x )
```

set a variable to real value and return the occurrence of the variable

**Native result:** `int`.

**Call shape [`ke_set_real`](../seq.lm2#L3968):**

```lm2
seq\klib\ke_set_real(input_ke input_var input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kexpr.c:444](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.c&lang=en#line-444)

Source: [kexpr.h:40](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L40) · [kexpr.h:41](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L41)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_d01f5fe0eed0132d"></a>
## `ke_set_real_func1`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ke` | `@kexpr_t` | Parsed expression containing its operators, variables and bound function values. † |
| `name` | `const_char_ptr` | Function name made callable inside parsed expressions. † |
| `func` | `ke_set_real_func1_func_callback` | Native real-valued callback with the function's declared arity. † |

**LMX result type:** `int`.

```c
int ke_set_real_func1 ( kexpr_t * ke , const char * name , double ( * func ) ( double ) )
```

set a user-defined function

**Native result:** `int`.

**Call shape [`ke_set_real_func1`](../seq.lm2#L3998):**

```lm2
seq\klib\ke_set_real_func1(input_ke input_name input_func)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kexpr.c:472](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.c&lang=en#line-472)

Source: [kexpr.h:46](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L46) · [kexpr.h:47](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L47)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_17fe4aa4dcc1f7e2"></a>
## `ke_set_real_func2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ke` | `@kexpr_t` | Parsed expression containing its operators, variables and bound function values. † |
| `name` | `const_char_ptr` | Function name made callable inside parsed expressions. † |
| `func` | `ke_set_real_func2_func_callback` | Native real-valued callback with the function's declared arity. † |

**LMX result type:** `int`.

```c
int ke_set_real_func2 ( kexpr_t * ke , const char * name , double ( * func ) ( double , double ) )
```

**Native result:** `int`.

**Call shape [`ke_set_real_func2`](../seq.lm2#L4012):**

```lm2
seq\klib\ke_set_real_func2(input_ke input_name input_func)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kexpr.c:483](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.c&lang=en#line-483)

Source: [kexpr.h:48](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L48)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_2801ef6b87b2af61"></a>
## `ke_set_str`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ke` | `@kexpr_t` | Parsed expression containing its operators, variables and bound function values. † |
| `var` | `const_char_ptr` | Name of the expression variable whose value is assigned. † |
| `x` | `const_char_ptr` | Integer, real or string value assigned to the selected expression variable. † |

**LMX result type:** `int`.

```c
int ke_set_str ( kexpr_t * ke , const char * var , const char * x )
```

set a variable to string value and return the occurrence of the variable

**Native result:** `int`.

**Call shape [`ke_set_str`](../seq.lm2#L3953):**

```lm2
seq\klib\ke_set_str(input_ke input_var input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kexpr.c:456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.c&lang=en#line-456)

Source: [kexpr.h:43](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L43) · [kexpr.h:44](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L44)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_02e4f818aba28355"></a>
## `ke_unset`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `e` | `@kexpr_t` | Parsed expression containing its operators, variables and bound function values. † |

```c
void ke_unset ( kexpr_t * e )
```

mark all variable as unset

**Native result:** `void`.

**Call shape [`ke_unset`](../seq.lm2#L4463):**

```lm2
seq\klib\ke_unset(input_e)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kexpr.c:508](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.c&lang=en#line-508)

Source: [kexpr.h:53](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L53) · [kexpr.h:54](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L54)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_267113ae0eade2bf"></a>
## `ketopt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@ketopt_t` | status; shall be initialized to KETOPT_INIT on the first call |
| `argc` | `int` | length of argv[] |
| `argv` | `char_ptr_array_parameter` | list of command-line arguments; argv[0] is ignored |
| `permute` | `int` | non-zero to move options ahead of non-option arguments |
| `ostr` | `const_char_ptr` | option string |
| `longopts` | `@const_ko_longopt_t` | long options |

**LMX result type:** `int`.

```c
static int ketopt ( ketopt_t * s , int argc , char * argv [ ] , int permute , const char * ostr , const ko_longopt_t * longopts )
```

Parse command-line options and arguments

This fuction has a similar interface to GNU's getopt_long(). Each call
parses one option and returns the option name.  s->arg points to the option
argument if present. The function returns -1 when all command-line arguments
are parsed. In this case, s->ind is the index of the first non-option
argument.

**Result:** ASCII for a short option; ko_longopt_t::val for a long option; -1 if
argv[] is fully processed; '?' for an unknown option or an ambiguous
long option; ':' if an option argument is missing

**Call shape [`ketopt`](../seq.lm2#L3938):**

```lm2
seq\klib\ketopt(input_s input_argc input_argv input_permute input_ostr input_longopts)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [ketopt.h:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fketopt.h&lang=en#line-56)

Source: [ketopt.h:36](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/ketopt.h#L36) · [ketopt.h:56](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/ketopt.h#L56)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_164756a04184d721"></a>
## `ketopt_permute`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `argv` | `char_ptr_array_parameter` | Argument-pointer array rearranged by moving one entry left. † |
| `j` | `int` | Index of the argument entry to move. † |
| `n` | `int` | Number of positions by which the selected entry moves left. † |

```c
static void ketopt_permute ( char * argv [ ] , int j , int n )
```

**Native result:** `void`.

**Call shape [`ketopt_permute`](../seq.lm2#L3095):**

```lm2
seq\klib\ketopt_permute(input_argv input_j input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [ketopt.h:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fketopt.h&lang=en#line-27)

Source: [ketopt.h:27](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/ketopt.h#L27)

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

**Call shape [`kf_betai`](../seq.lm2#L2709):**

```lm2
seq\klib\kf_betai(input_a input_b input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kmath.c:405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.c&lang=en#line-405)

Source: [kmath.h:32](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kmath.h#L32)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_1d8797c65cb29796"></a>
## `kf_erfc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `double` | Real argument of the complementary error function. † |

**LMX result type:** `double`.

```c
double kf_erfc ( double x )
```

complementary error function {2}{\sqrt{\pi}} \int_x^{\infty} e^{-t^2} dt AS66, 2nd algorithm, http://lib.stat.cmu.edu/apstat/66

**Native result:** `double`.

**LMX example:**

```lm2
seq\klib\kf_erfc(0.0)
```

Source-grounded example from the component help. Expected result: 1.0. Execution: NOT_RUN.

**Call shape [`kf_erfc`](../seq.lm2#L2737):**

```lm2
seq\klib\kf_erfc(input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kmath.c:287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.c&lang=en#line-287)

Source: [kmath.c:283](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kmath.c#L283) · [kmath.h:29](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kmath.h#L29)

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

**Call shape [`kf_gammap`](../seq.lm2#L2720):**

```lm2
seq\klib\kf_gammap(input_s input_z)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kmath.c:364](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.c&lang=en#line-364)

Source: [kmath.h:30](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kmath.h#L30)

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

**Call shape [`kf_gammaq`](../seq.lm2#L2726):**

```lm2
seq\klib\kf_gammaq(input_s input_z)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kmath.c:369](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.c&lang=en#line-369)

Source: [kmath.h:31](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kmath.h#L31)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_f822c21eb8a00132"></a>
## `kf_lgamma`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `z` | `double` | Argument whose gamma function's logarithm is calculated. † |

**LMX result type:** `double`.

```c
double kf_lgamma ( double z )
```

****************** Special functions * *******************

Log gamma function
{\Gamma(z)}
AS245, 2nd algorithm, http://lib.stat.cmu.edu/apstat/245

**Native result:** `double`.

**Call shape [`kf_lgamma`](../seq.lm2#L2747):**

```lm2
seq\klib\kf_lgamma(input_z)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kmath.c:268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.c&lang=en#line-268)

Source: [kmath.c:264](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kmath.c#L264) · [kmath.h:24](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kmath.h#L24) · [kmath.h:28](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kmath.h#L28)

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

**Call shape [`kfree`](../seq.lm2#L4277):**

```lm2
seq\klib\kfree(input_km input_ptr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kalloc.c:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.c&lang=en#line-80)

Source: [kalloc.h:18](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kalloc.h#L18)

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

**Call shape [`kgetline`](../seq.lm2#L4096):**

```lm2
seq\klib\kgetline(input_s input_fgets input_fp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kstring.c:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.c&lang=en#line-109)

Source: [kstring.h:90](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L90)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib: kgetline](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L90)


<a id="method-capi_c84aa7525d610f03"></a>
## `kh_hash_bytes`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `len` | `int` | Number of bytes in the hashed key. † |
| `s` | `const_uchar_ptr` | Byte sequence used as the hash-table key. † |

**LMX result type:** `kh_inline_khint_t`.

```c
static kh_inline khint_t kh_hash_bytes ( int len , const unsigned char * s )
```

**Native result:** `kh_inline khint_t`.

**Call shape [`kh_hash_bytes`](../seq.lm2#L3346):**

```lm2
seq\klib\kh_hash_bytes(input_len input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [khashl.h:474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhashl.h&lang=en#line-474)

Source: [khashl.h:474](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khashl.h#L474)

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

**Call shape [`kh_hash_str`](../seq.lm2#L2891):**

```lm2
seq\klib\kh_hash_str(input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [khashl.h:466](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhashl.h&lang=en#line-466)

Source: [khashl.h:466](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khashl.h#L466)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_595e61d227a3a7d0"></a>
## `kh_hash_uint32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `khint_t` | Unsigned integer key whose hash is calculated. † |

**LMX result type:** `kh_inline_khint_t`.

```c
static kh_inline khint_t kh_hash_uint32 ( khint_t x )
```

*********************************** Common hash and equality functions * ************************************

**Native result:** `kh_inline khint_t`.

**Call shape [`kh_hash_uint32`](../seq.lm2#L2942):**

```lm2
seq\klib\kh_hash_uint32(input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [khashl.h:448](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhashl.h&lang=en#line-448)

Source: [khashl.h:440](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khashl.h#L440) · [khashl.h:448](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khashl.h#L448)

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

**Call shape [`kh_hash_uint64`](../seq.lm2#L2921):**

```lm2
seq\klib\kh_hash_uint64(input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [khashl.h:457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhashl.h&lang=en#line-457)

Source: [khashl.h:457](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khashl.h#L457)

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

**Call shape [`km_destroy`](../seq.lm2#L4285):**

```lm2
seq\klib\km_destroy(input_km)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kalloc.c:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.c&lang=en#line-50)

Source: [kalloc.h:22](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kalloc.h#L22)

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

**Call shape [`km_init`](../seq.lm2#L4217):**

```lm2
seq\klib\km_init()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [kalloc.c:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.c&lang=en#line-48)

Source: [kalloc.h:20](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kalloc.h#L20)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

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

**Call shape [`km_init2`](../seq.lm2#L3660):**

```lm2
seq\klib\km_init2(input_km_par input_min_core_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kalloc.c:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.c&lang=en#line-38)

Source: [kalloc.h:21](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kalloc.h#L21)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_5690b54fd4babcc9"></a>
## `km_stat`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `_km` | `const_void_ptr` | Memory pool whose allocation statistics are inspected. † |
| `s` | `@km_stat_t` | Destination for pool statistics such as available bytes, block count and core count. † |

```c
void km_stat ( const void * _km , km_stat_t * s )
```

**Native result:** `void`.

**Call shape [`km_stat`](../seq.lm2#L3292):**

```lm2
seq\klib\km_stat(input__km input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kalloc.c:197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.c&lang=en#line-197)

Source: [kalloc.h:23](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kalloc.h#L23)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_6dd29116e31cbe03"></a>
## `km_stat_print`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `km` | `const_void_ptr` | Memory-pool allocator state, or null for the standard allocation path where supported. † |

```c
void km_stat_print ( const void * km )
```

**Native result:** `void`.

**Call shape [`km_stat_print`](../seq.lm2#L2695):**

```lm2
seq\klib\km_stat_print(input_km)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kalloc.c:218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.c&lang=en#line-218)

Source: [kalloc.h:24](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kalloc.h#L24)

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

**Call shape [`kmalloc`](../seq.lm2#L3671):**

```lm2
seq\klib\kmalloc(input_km input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kalloc.c:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.c&lang=en#line-128)

Source: [kalloc.h:14](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kalloc.h#L14)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_0e467b574fbbaef6"></a>
## `kmemmem`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `_str` | `const_void_ptr` | Bounded input byte sequence in which the pattern is sought. † |
| `n` | `int` | Maximum number of input bytes searched. † |
| `_pat` | `const_void_ptr` | Byte pattern to locate in the input. † |
| `m` | `int` | Pattern length in bytes. † |
| `_prep` | `@@int` | In/out pointer to reusable pattern-preprocessing data for repeated substring searches. † |

**LMX result type:** `@`.

```c
void * kmemmem ( const void * _str , int n , const void * _pat , int m , int * * _prep )
```

**Native result:** `void *`.

**Call shape [`kmemmem`](../seq.lm2#L3267):**

```lm2
seq\klib\kmemmem(input__str input_n input__pat input_m input__prep)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kstring.c:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.c&lang=en#line-176)

Source: [kstring.h:77](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L77)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib: kmemmem](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L77)


<a id="method-capi_457bab0de5be9faa"></a>
## `kmin_brent`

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

I copied this function somewhere several years ago with some of my modifications, but I forgot the source.

**Native result:** `double`.

**Call shape [`kmin_brent`](../seq.lm2#L3483):**

```lm2
seq\klib\kmin_brent(input_func input_a input_b input_data input_tol input_xmin)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kmath.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.c&lang=en#line-88)

Source: [kmath.c:87](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kmath.c#L87) · [kmath.h:22](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kmath.h#L22)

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

**Call shape [`kmin_hj`](../seq.lm2#L3505):**

```lm2
seq\klib\kmin_hj(input_func input_n input_x input_data input_r input_eps input_max_calls)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kmath.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.c&lang=en#line-46)

Source: [kmath.h:21](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kmath.h#L21)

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

**Call shape [`kmp_alloc`](../seq.lm2#L4294):**

```lm2
seq\klib\kmp_alloc(input_mp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kmempool.c:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmempool.c&lang=en#line-51)

Source: [kmempool.h:10](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kmempool.h#L10)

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

**Call shape [`kmp_destroy`](../seq.lm2#L4312):**

```lm2
seq\klib\kmp_destroy(input_mp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kmempool.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmempool.c&lang=en#line-42)

Source: [kmempool.h:9](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kmempool.h#L9)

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

**Call shape [`kmp_free`](../seq.lm2#L4304):**

```lm2
seq\klib\kmp_free(input_mp input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kmempool.c:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmempool.c&lang=en#line-65)

Source: [kmempool.h:11](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kmempool.h#L11)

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

**Call shape [`kmp_init`](../seq.lm2#L4586):**

```lm2
seq\klib\kmp_init(input_sz)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kmempool.c:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmempool.c&lang=en#line-37)

Source: [kmempool.h:8](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kmempool.h#L8)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_60b0e8fef4bd3302"></a>
## `kn_format`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `@const_knhx1_t` | Parsed Newick/NHX tree-node array whose subtree is formatted. † |
| `root` | `int` | Index of the root node of the subtree to format. † |
| `s` | `@kstring_t` | Dynamic string receiving the serialized tree text. † |

```c
void kn_format ( const knhx1_t * node , int root , kstring_t * s )
```

**Native result:** `void`.

**Call shape [`kn_format`](../seq.lm2#L3891):**

```lm2
seq\klib\kn_format(input_node input_root input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [knhx.c:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknhx.c&lang=en#line-145)

Source: [knhx.h:29](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/knhx.h#L29)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_69f6d1e03ed29dc4"></a>
## `kn_parse`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `nhx` | `const_char_ptr` | Newick/NHX tree text to parse. † |
| `_n` | `@int` | Receives the number of parsed tree nodes. † |
| `_error` | `@int` | Receives tree-parser error information. † |

**LMX result type:** `@knhx1_t`.

```c
knhx1_t * kn_parse ( const char * nhx , int * _n , int * _error )
```

**Native result:** `knhx1_t *`.

**Call shape [`kn_parse`](../seq.lm2#L3193):**

```lm2
seq\klib\kn_parse(input_nhx input__n input__error)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [knhx.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknhx.c&lang=en#line-44)

Source: [knhx.h:28](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/knhx.h#L28)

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

**Call shape [`knet_close`](../seq.lm2#L4492):**

```lm2
seq\klib\knet_close(input_fp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [knetfile.c:572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.c&lang=en#line-572)

Source: [knetfile.h:69](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/knetfile.h#L69)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_70284ead63756455"></a>
## `knet_dopen`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fd` | `int` | Existing native file descriptor wrapped by the stream. † |
| `mode` | `const_char_ptr` | Stream access-mode string used when opening the source. † |

**LMX result type:** `@knetFile`.

```c
knetFile * knet_dopen ( int fd , const char * mode )
```

This only works with local files.

**Native result:** `knetFile *`.

**Call shape [`knet_dopen`](../seq.lm2#L3319):**

```lm2
seq\klib\knet_dopen(input_fd input_mode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [knetfile.c:495](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.c&lang=en#line-495)

Source: [knetfile.h:53](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/knetfile.h#L53) · [knetfile.h:56](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/knetfile.h#L56)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_9f83cf5ffdc79db7"></a>
## `knet_open`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fn` | `const_char_ptr` | Local path or supported network URL of the input file. † |
| `mode` | `const_char_ptr` | Stream access-mode string used when opening the source. † |

**LMX result type:** `@knetFile`.

```c
knetFile * knet_open ( const char * fn , const char * mode )
```

***************** Generic routines * ******************

**Native result:** `knetFile *`.

**Call shape [`knet_open`](../seq.lm2#L2553):**

```lm2
seq\klib\knet_open(input_fn input_mode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [knetfile.c:451](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.c&lang=en#line-451)

Source: [knetfile.c:447](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/knetfile.c#L447) · [knetfile.h:51](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/knetfile.h#L51)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_1b4b6a2b89a8d2b4"></a>
## `knet_read`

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

If ->is_ready==0, this routine updates ->fd; otherwise, it simply reads from ->fd.

**Native result:** `off_t`.

**Call shape [`knet_read`](../seq.lm2#L4042):**

```lm2
seq\klib\knet_read(input_fp input_buf input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [knetfile.c:503](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.c&lang=en#line-503)

Source: [knetfile.h:58](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/knetfile.h#L58) · [knetfile.h:62](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/knetfile.h#L62)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_ff18aab6c6890b92"></a>
## `knet_seek`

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

This routine only sets ->offset and ->is_ready=0. It does not communicate with the FTP server.

**Native result:** `off_t`.

**Call shape [`knet_seek`](../seq.lm2#L4027):**

```lm2
seq\klib\knet_seek(input_fp input_off input_whence)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [knetfile.c:531](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.c&lang=en#line-531)

Source: [knetfile.h:64](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/knetfile.h#L64) · [knetfile.h:68](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/knetfile.h#L68)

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

Source: [knetfile.h:48](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/knetfile.h#L48)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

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

Source: [knetfile.h:47](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/knetfile.h#L47)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_8b130bd833d3b248"></a>
## `kopen`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `filename` | `const_char_ptr` | Filesystem path of the file or directory accessed by the operation. † |
| `fd` | `@int` | Receives the native descriptor of the opened input. † |

**LMX result type:** `@`.

```c
void * kopen ( const char * filename , int * fd )
```

**Native result:** `void *`.

**Call shape [`kopen`](../seq.lm2#L3179):**

```lm2
seq\klib\kopen(input_filename input_fd)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kopen.c:236](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkopen.c&lang=en#line-236)

Source: [kopen.h:7](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/lmx/kopen.h#L7)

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

**Call shape [`kputc`](../seq.lm2#L3450):**

```lm2
seq\klib\kputc(input_c input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [knhx.c:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknhx.c&lang=en#line-110)

**Implementation in header:** [kstring.h:154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-154)

Source: [kstring.h:154](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L154)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib: kputc](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L154)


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

**Call shape [`kputc_`](../seq.lm2#L3456):**

```lm2
seq\klib\kputc_(input_c input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [kstring.h:170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-170)

Source: [kstring.h:170](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L170)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib: kputc_](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L170)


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

**Call shape [`kputl`](../seq.lm2#L3517):**

```lm2
seq\klib\kputl(input_c input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [kstring.h:244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-244)

Source: [kstring.h:244](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L244)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib: kputl](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L244)


<a id="method-capi_1c72c7eb93234261"></a>
## `kputs`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `const_char_ptr` | Source string or byte sequence appended to the dynamic string. † |
| `s` | `@kstring_t` | Dynamic string holding its character buffer, current byte length and allocated capacity. † |

**LMX result type:** `int`.

```c
static inline int kputs ( const char * p , kstring_t * s )
```

**Native result:** `int`.

**Call shape [`kputs`](../seq.lm2#L3205):**

```lm2
seq\klib\kputs(input_p input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [kstring.h:149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-149)

Source: [kstring.h:149](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L149)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib: kputs](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L149)


<a id="method-capi_e625cb1e50973be8"></a>
## `kputsn`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `const_char_ptr` | Source string or byte sequence appended to the dynamic string. † |
| `l` | `int` | Number of source bytes appended. † |
| `s` | `@kstring_t` | Dynamic string holding its character buffer, current byte length and allocated capacity. † |

**LMX result type:** `int`.

```c
static inline int kputsn ( const char * p , int l , kstring_t * s )
```

**Native result:** `int`.

**Call shape [`kputsn`](../seq.lm2#L3155):**

```lm2
seq\klib\kputsn(input_p input_l input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [knhx.c:98](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknhx.c&lang=en#line-98) · [kurl.c:469](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.c&lang=en#line-469)

**Implementation in header:** [kstring.h:132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-132)

Source: [kstring.h:132](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L132)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib: kputsn](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L132)


<a id="method-capi_974312389bc596d9"></a>
## `kputsn_`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `const_void_ptr` | Source string or byte sequence appended to the dynamic string. † |
| `l` | `int` | Number of source bytes appended. † |
| `s` | `@kstring_t` | Dynamic string holding its character buffer, current byte length and allocated capacity. † |

**LMX result type:** `int`.

```c
static inline int kputsn_ ( const void * p , int l , kstring_t * s )
```

**Native result:** `int`.

**Call shape [`kputsn_`](../seq.lm2#L3281):**

```lm2
seq\klib\kputsn_(input_p input_l input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [kstring.h:185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-185)

Source: [kstring.h:185](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L185)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib: kputsn_](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L185)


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

**Call shape [`kputuw`](../seq.lm2#L4200):**

```lm2
seq\klib\kputuw(input_c input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [kstring.h:223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-223)

Source: [kstring.h:223](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L223)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib: kputuw](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L223)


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

**Call shape [`kputw`](../seq.lm2#L3462):**

```lm2
seq\klib\kputw(input_c input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [kstring.h:201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-201)

Source: [kstring.h:201](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L201)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib: kputw](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L201)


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

**Call shape [`kr_drand_r`](../seq.lm2#L4502):**

```lm2
seq\klib\kr_drand_r(input_r)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [krng.h:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkrng.h&lang=en#line-47)

Source: [krng.h:47](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/krng.h#L47)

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

**Call shape [`kr_jump_r`](../seq.lm2#L4519):**

```lm2
seq\klib\kr_jump_r(input_r)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [krng.h:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkrng.h&lang=en#line-27)

Source: [krng.h:27](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/krng.h#L27)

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

**Call shape [`kr_rand_r`](../seq.lm2#L4511):**

```lm2
seq\klib\kr_rand_r(input_r)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [krng.h:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkrng.h&lang=en#line-16)

Source: [krng.h:16](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/krng.h#L16)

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

**Call shape [`kr_splitmix64`](../seq.lm2#L4596):**

```lm2
seq\klib\kr_splitmix64(input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [krng.h:8](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkrng.h&lang=en#line-8)

Source: [krng.h:8](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/krng.h#L8)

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

**Call shape [`kr_srand_r`](../seq.lm2#L4053):**

```lm2
seq\klib\kr_srand_r(input_r input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [krng.h:41](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkrng.h&lang=en#line-41)

Source: [krng.h:41](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/krng.h#L41)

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

**Call shape [`krealloc`](../seq.lm2#L3648):**

```lm2
seq\klib\krealloc(input_km input_ptr input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kalloc.c:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.c&lang=en#line-168)

Source: [kalloc.h:15](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kalloc.h#L15)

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

**Call shape [`krelocate`](../seq.lm2#L3635):**

```lm2
seq\klib\krelocate(input_km input_ap input_n_bytes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kalloc.c:187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.c&lang=en#line-187)

Source: [kalloc.h:16](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kalloc.h#L16)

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

**Call shape [`ks_len`](../seq.lm2#L4555):**

```lm2
seq\klib\ks_len(input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [kstring.h:115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-115)

Source: [kstring.h:115](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L115)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib: ks_len](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L115)


<a id="method-capi_36e1c3ab5cc97d26"></a>
## `ks_release`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@kstring_t` | Dynamic string holding its character buffer, current byte length and allocated capacity. † |

**LMX result type:** `@char`.

```c
static inline char * ks_release ( kstring_t * s )
```

Give ownership of the underlying buffer away to something else (making that something else responsible for freeing it), leaving the kstring_t empty and ready to be used again, or ready to go out of scope without needing free(str.s) to prevent a memory leak.

**Native result:** `char *`.

**Call shape [`ks_release`](../seq.lm2#L4541):**

```lm2
seq\klib\ks_release(input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [kstring.h:124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-124)

Source: [kstring.h:120](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L120) · [kstring.h:124](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L124)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib: ks_release](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L124)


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

**Call shape [`ks_resize`](../seq.lm2#L4108):**

```lm2
seq\klib\ks_resize(input_s input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [kstring.h:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-96)

Source: [kstring.h:96](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L96)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib: ks_resize](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L96)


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

**Call shape [`ks_str`](../seq.lm2#L4546):**

```lm2
seq\klib\ks_str(input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [kstring.h:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-110)

Source: [kstring.h:110](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L110)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib: ks_str](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L110)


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

**Call shape [`ksa_bwt`](../seq.lm2#L4176):**

```lm2
seq\klib\ksa_bwt(input_text input_n input_k)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ksa.c:231 (SAIS_BWT)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fksa.c&lang=en#line-231)

Source: [ksa.h:10](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/lmx/ksa.h#L10)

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

**Call shape [`ksa_bwt64`](../seq.lm2#L4162):**

```lm2
seq\klib\ksa_bwt64(input_text input_n input_k)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ksa.c:231 (SAIS_BWT)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fksa.c&lang=en#line-231)

Source: [ksa.h:12](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/lmx/ksa.h#L12)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_ccdc0bc387d82b22"></a>
## `ksa_sa`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `text` | `const_uchar_ptr` | Character data processed by this text operation. † |
| `suffix_array` | `@int` | Output array receiving starting positions of suffixes in sorted order. † |
| `n` | `int` | Number of symbols in the sequence being suffix-sorted or transformed. † |
| `k` | `int` | Size of the encoded input alphabet. † |

**LMX result type:** `int`.

```c
int ksa_sa ( const unsigned char * text , int * suffix_array , int n , int k )
```

**Native result:** `int`.

**Call shape [`ksa_sa`](../seq.lm2#L3249):**

```lm2
seq\klib\ksa_sa(input_text input_suffix_array input_n input_k)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ksa.c:224 (SAIS_MAIN)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fksa.c&lang=en#line-224)

Source: [ksa.h:9](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/lmx/ksa.h#L9)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_0a4b483227fbe3ae"></a>
## `ksa_sa64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `text` | `const_uchar_ptr` | Character data processed by this text operation. † |
| `suffix_array` | `@int64_t` | Output array receiving starting positions of suffixes in sorted order. † |
| `n` | `int64_t` | Number of symbols in the sequence being suffix-sorted or transformed. † |
| `k` | `int` | Size of the encoded input alphabet. † |

**LMX result type:** `int`.

```c
int ksa_sa64 ( const unsigned char * text , int64_t * suffix_array , int64_t n , int k )
```

**Native result:** `int`.

**Call shape [`ksa_sa64`](../seq.lm2#L3233):**

```lm2
seq\klib\ksa_sa64(input_text input_suffix_array input_n input_k)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ksa.c:224 (SAIS_MAIN)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fksa.c&lang=en#line-224)

Source: [ksa.h:11](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/lmx/ksa.h#L11)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_d6d933ac736dd654"></a>
## `kson_by_index`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@const_kson_node_t` | JSON array or object node whose child is looked up. † |
| `i` | `long` | Zero-based index of the requested JSON array element. † |

**LMX result type:** `@const_kson_node_t`.

```c
static inline const kson_node_t * kson_by_index ( const kson_node_t * p , long i )
```

**Native result:** `const kson_node_t *`.

**Call shape [`kson_by_index`](../seq.lm2#L3915):**

```lm2
seq\klib\kson_by_index(input_p input_i)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [kson.h:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkson.h&lang=en#line-58)

Source: [kson.h:58](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kson.h#L58)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_3d3fc868c10ca42c"></a>
## `kson_by_key`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@const_kson_node_t` | JSON array or object node whose child is looked up. † |
| `key` | `const_char_ptr` | JSON object member name to look up. † |

**LMX result type:** `@const_kson_node_t`.

```c
static inline const kson_node_t * kson_by_key ( const kson_node_t * p , const char * key )
```

**Native result:** `const kson_node_t *`.

**Call shape [`kson_by_key`](../seq.lm2#L3903):**

```lm2
seq\klib\kson_by_key(input_p input_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [kson.h:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkson.h&lang=en#line-46)

Source: [kson.h:46](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kson.h#L46)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_6a6994a7b0ac0713"></a>
## `kson_by_path`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `root` | `@const_kson_node_t` | Root node of the parsed JSON subtree to traverse or serialize. † |
| `path_len` | `int` | Number of path components used to traverse the JSON tree. † |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `@const_kson_node_t`.

```c
const kson_node_t * kson_by_path ( const kson_node_t * root , int path_len , ... )
```

**Native result:** `const kson_node_t *`.

**Call form `kson_by_path`:** variadic arguments require a finite typed specialization

**C implementation:** [kson.c:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkson.c&lang=en#line-138)

Source: [kson.h:37](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kson.h#L37)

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

**Call shape [`kson_destroy`](../seq.lm2#L4528):**

```lm2
seq\klib\kson_destroy(input_kson)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kson.c:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkson.c&lang=en#line-111)

Source: [kson.h:36](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kson.h#L36)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_65c59da2d3e09df6"></a>
## `kson_format`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `root` | `@const_kson_node_t` | Root node of the parsed JSON subtree to traverse or serialize. † |

```c
void kson_format ( const kson_node_t * root )
```

**Native result:** `void`.

**Call shape [`kson_format`](../seq.lm2#L4391):**

```lm2
seq\klib\kson_format(input_root)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kson.c:186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkson.c&lang=en#line-186)

Source: [kson.h:38](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kson.h#L38)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_0425f146f2569bbb"></a>
## `kson_parse`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `json` | `const_char_ptr` | JSON text to parse into a tree of nodes. † |

**LMX result type:** `@kson_t`.

```c
kson_t * kson_parse ( const char * json )
```

**Native result:** `kson_t *`.

**Call shape [`kson_parse`](../seq.lm2#L2573):**

```lm2
seq\klib\kson_parse(input_json)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kson.c:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkson.c&lang=en#line-121)

Source: [kson.h:35](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kson.h#L35)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_e23b2bd51ed296f3"></a>
## `ksplit`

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

Returns 's' split by delimiter, with *n being the number of components; NULL on failue.

**Native result:** `int *`.

**Call shape [`ksplit`](../seq.lm2#L4082):**

```lm2
seq\klib\ksplit(input_s input_delimiter input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [kstring.h:270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=en#line-270)

Source: [kstring.h:266](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L266) · [kstring.h:270](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L270)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib: ksplit](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L270)


<a id="method-capi_4777eee2fcedbe54"></a>
## `ksplit_core`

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

s MUST BE a null terminated string; l = strlen(s)

**Native result:** `int`.

**Call shape [`ksplit_core`](../seq.lm2#L3718):**

```lm2
seq\klib\ksplit_core(input_s input_delimiter input__max input__offsets)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kstring.c:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.c&lang=en#line-65)

Source: [kstring.c:64](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.c#L64) · [kstring.h:74](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L74)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib: ksplit_core](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L74)


<a id="method-capi_592a35fedc146d3e"></a>
## `ksprintf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@kstring_t` | Dynamic string holding its character buffer, current byte length and allocated capacity. † |
| `fmt` | `const_char_ptr` | Format string describing the conversion of values to or from text. † |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `int`.

```c
int ksprintf ( kstring_t * s , const char * fmt , ... ) KS_ATTR_PRINTF ( 2 , 3 )
```

**Native result:** `int`.

**Call form `ksprintf`:** variadic arguments require a finite typed specialization

**C implementation:** [kstring.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.c&lang=en#line-27)

Source: [kstring.h:73](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L73)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib: ksprintf](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L73)


<a id="method-capi_bbdca4b3de7d1f52"></a>
## `kstrnstr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `const_char_ptr` | Character data processed by this text operation. † |
| `pat` | `const_char_ptr` | Zero-terminated substring to locate. † |
| `n` | `int` | Maximum number of input bytes searched. † |
| `_prep` | `@@int` | In/out pointer to reusable pattern-preprocessing data for repeated substring searches. † |

**LMX result type:** `@char`.

```c
char * kstrnstr ( const char * str , const char * pat , int n , int * * _prep )
```

**Native result:** `char *`.

**Call shape [`kstrnstr`](../seq.lm2#L3111):**

```lm2
seq\klib\kstrnstr(input_str input_pat input_n input__prep)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kstring.c:202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.c&lang=en#line-202)

Source: [kstring.h:76](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L76)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib: kstrnstr](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L76)


<a id="method-capi_7bf61c60820554bc"></a>
## `kstrstr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `const_char_ptr` | Character data processed by this text operation. † |
| `pat` | `const_char_ptr` | Zero-terminated substring to locate. † |
| `_prep` | `@@int` | In/out pointer to reusable pattern-preprocessing data for repeated substring searches. † |

**LMX result type:** `@char`.

```c
char * kstrstr ( const char * str , const char * pat , int * * _prep )
```

**Native result:** `char *`.

**Call shape [`kstrstr`](../seq.lm2#L3141):**

```lm2
seq\klib\kstrstr(input_str input_pat input__prep)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kstring.c:197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.c&lang=en#line-197)

Source: [kstring.h:75](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L75)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib: kstrstr](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L75)


<a id="method-capi_9b363cdd80130acb"></a>
## `kstrtok`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `const_char_ptr` | Character data processed by this text operation. † |
| `sep` | `const_char_ptr` | Set of delimiter characters separating tokens. † |
| `aux` | `@ks_tokaux_t` | Tokenizer state preserving the current token boundaries and scan position. † |

**LMX result type:** `@char`.

```c
char * kstrtok ( const char * str , const char * sep , ks_tokaux_t * aux )
```

kstrtok() is similar to strtok_r() except that str is not modified and both str and sep can be NULL. For efficiency, it is actually recommended to set both to NULL in the subsequent calls if sep is not changed.

**Native result:** `char *`.

**Call shape [`kstrtok`](../seq.lm2#L3127):**

```lm2
seq\klib\kstrtok(input_str input_sep input_aux)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kstring.c:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.c&lang=en#line-37)

Source: [kstring.h:79](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L79) · [kstring.h:83](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L83)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib: kstrtok](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L83)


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

**Call shape [`kt_for`](../seq.lm2#L3361):**

```lm2
seq\klib\kt_for(input_n_threads input_func input_data input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kthread.c:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkthread.c&lang=en#line-48)

Source: [kthread.h:8](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kthread.h#L8)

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

**Call shape [`kt_forpool`](../seq.lm2#L3621):**

```lm2
seq\klib\kt_forpool(input__fp input_func input_data input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kthread.c:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkthread.c&lang=en#line-158)

Source: [kthread.h:13](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kthread.h#L13)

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

**Call shape [`kt_forpool_destroy`](../seq.lm2#L4233):**

```lm2
seq\klib\kt_forpool_destroy(input__fp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kthread.c:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkthread.c&lang=en#line-145)

Source: [kthread.h:12](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kthread.h#L12)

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

**Call shape [`kt_forpool_init`](../seq.lm2#L2821):**

```lm2
seq\klib\kt_forpool_init(input_n_threads)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kthread.c:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkthread.c&lang=en#line-126)

Source: [kthread.h:11](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kthread.h#L11)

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

**Call shape [`kt_pipeline`](../seq.lm2#L3376):**

```lm2
seq\klib\kt_pipeline(input_n_threads input_func input_shared_data input_n_steps)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kthread.c:228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkthread.c&lang=en#line-228)

Source: [kthread.h:9](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kthread.h#L9)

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

**Call shape [`kurl_buflen`](../seq.lm2#L4120):**

```lm2
seq\klib\kurl_buflen(input_ku input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kurl.c:209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.c&lang=en#line-209)

Source: [kurl.h:32](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kurl.h#L32)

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

**Call shape [`kurl_close`](../seq.lm2#L4565):**

```lm2
seq\klib\kurl_close(input_ku)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kurl.c:127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.c&lang=en#line-127)

Source: [kurl.h:29](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kurl.h#L29)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_4939f5d3b5eb24e3"></a>
## `kurl_destroy`

### Arguments

No arguments.

```c
void kurl_destroy ( void )
```

**Native result:** `void`.

**Call shape [`kurl_destroy`](../seq.lm2#L4224):**

```lm2
seq\klib\kurl_destroy()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [kurl.c:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.c&lang=en#line-48)

Source: [kurl.h:25](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kurl.h#L25)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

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

**Call shape [`kurl_dopen`](../seq.lm2#L2787):**

```lm2
seq\klib\kurl_dopen(input_fd)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kurl.c:195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.c&lang=en#line-195)

Source: [kurl.h:28](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kurl.h#L28)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_f8e0bd2d1d84c821"></a>
## `kurl_eof`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ku` | `@const_kurl_t` | Buffered URL/file input state retaining transport, buffer and current byte position. † |

**LMX result type:** `int`.

```c
int kurl_eof ( const kurl_t * ku )
```

**Native result:** `int`.

**Call shape [`kurl_eof`](../seq.lm2#L4401):**

```lm2
seq\klib\kurl_eof(input_ku)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kurl.c:281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.c&lang=en#line-281)

Source: [kurl.h:35](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kurl.h#L35)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_75a1e06a63d62b87"></a>
## `kurl_error`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ku` | `@const_kurl_t` | Buffered URL/file input state retaining transport, buffer and current byte position. † |

**LMX result type:** `int`.

```c
int kurl_error ( const kurl_t * ku )
```

**Native result:** `int`.

**Call shape [`kurl_error`](../seq.lm2#L4406):**

```lm2
seq\klib\kurl_error(input_ku)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kurl.c:293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.c&lang=en#line-293)

Source: [kurl.h:37](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kurl.h#L37)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_bd8691a0e231a6d6"></a>
## `kurl_fileno`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ku` | `@const_kurl_t` | Buffered URL/file input state retaining transport, buffer and current byte position. † |

**LMX result type:** `int`.

```c
int kurl_fileno ( const kurl_t * ku )
```

**Native result:** `int`.

**Call shape [`kurl_fileno`](../seq.lm2#L4411):**

```lm2
seq\klib\kurl_fileno(input_ku)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kurl.c:287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.c&lang=en#line-287)

Source: [kurl.h:36](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kurl.h#L36)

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

**Call shape [`kurl_init`](../seq.lm2#L4209):**

```lm2
seq\klib\kurl_init()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [kurl.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.c&lang=en#line-43)

Source: [kurl.h:24](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kurl.h#L24)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_0cca500a4b08c221"></a>
## `kurl_open`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `url` | `const_char_ptr` | URI or URL identifying the resource used by the operation. † |
| `opt` | `@kurl_opt_t` | URL-stream configuration containing transport and buffering options. † |

**LMX result type:** `@kurl_t`.

```c
kurl_t * kurl_open ( const char * url , kurl_opt_t * opt )
```

**Native result:** `kurl_t *`.

**Call shape [`kurl_open`](../seq.lm2#L3217):**

```lm2
seq\klib\kurl_open(input_url input_opt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kurl.c:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.c&lang=en#line-141)

Source: [kurl.h:27](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kurl.h#L27)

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

**Call shape [`kurl_read`](../seq.lm2#L4148):**

```lm2
seq\klib\kurl_read(input_ku input_buf input_nbytes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kurl.c:219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.c&lang=en#line-219)

Source: [kurl.h:30](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kurl.h#L30)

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

**Call shape [`kurl_seek`](../seq.lm2#L4134):**

```lm2
seq\klib\kurl_seek(input_ku input_offset input_whence)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kurl.c:241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.c&lang=en#line-241)

Source: [kurl.h:31](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kurl.h#L31)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_fb43f7497500e365"></a>
## `kurl_tell`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ku` | `@const_kurl_t` | Buffered URL/file input state retaining transport, buffer and current byte position. † |

**LMX result type:** `off_t`.

```c
off_t kurl_tell ( const kurl_t * ku )
```

**Native result:** `off_t`.

**Call shape [`kurl_tell`](../seq.lm2#L4420):**

```lm2
seq\klib\kurl_tell(input_ku)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kurl.c:275](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.c&lang=en#line-275)

Source: [kurl.h:34](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kurl.h#L34)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_d7ffd06d948c0176"></a>
## `kvsprintf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@kstring_t` | Dynamic string holding its character buffer, current byte length and allocated capacity. † |
| `fmt` | `const_char_ptr` | Format string describing the conversion of values to or from text. † |
| `ap` | `va_list` | Native variable-argument list used by this operation. † |

**LMX result type:** `int`.

```c
int kvsprintf ( kstring_t * s , const char * fmt , va_list ap ) KS_ATTR_PRINTF ( 2 , 0 )
```

**Native result:** `int`.

**Call shape [`kvsprintf`](../seq.lm2#L4067):**

```lm2
seq\klib\kvsprintf(input_s input_fmt input_ap)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kstring.c:8](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.c&lang=en#line-8)

Source: [kstring.h:72](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L72)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib: kvsprintf](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L72)


<a id="method-capi_a3a5a0cc000bbc49"></a>
## `lmx_klib_strdup`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const_char_ptr` | Zero-terminated string copied into a newly allocated buffer. † |

**LMX result type:** `@char`.

```c
static char * lmx_klib_strdup ( const char * s )
```

LMX adapter, MIT. Private ISO C99 replacement for the POSIX strdup calls. Upstream source is included by the wrapper only after standard headers.

**Native result:** `char *`.

**Call shape [`lmx_klib_strdup`](../seq.lm2#L2596):**

```lm2
seq\klib\lmx_klib_strdup(input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [c99_strdup.h:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Flmx%2Fc99_strdup.h&lang=en#line-7)

Source: [c99_strdup.h:1](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/lmx/c99_strdup.h#L1) · [c99_strdup.h:7](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/lmx/c99_strdup.h#L7)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)
