# systems:microtar — method reference

Pinned source version: `v0.1.0`. License: MIT.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

<a id="method-capi_cca171f37c2023c0"></a>
## `mtar_close`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tar` | `@mtar_t` | TAR archive stream state retaining I/O callbacks, current position and entry-data progress. † |

**LMX result type:** `int`.

```c
int mtar_close ( mtar_t * tar )
```

**Native result:** `int`.

**Call shape [`mtar_close`](../archive.lm2#L8329):**

```lm2
archive\microtar\mtar_close(input_tar)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [microtar.c:211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=en#line-211)

Source: [microtar.h:66](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L66)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Tar (computing)](https://en.wikipedia.org/wiki/Tar_%28computing%29) · [Repository: microtar: mtar_close](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L66)


<a id="method-capi_111876a16fbcacac"></a>
## `mtar_finalize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tar` | `@mtar_t` | TAR archive stream state retaining I/O callbacks, current position and entry-data progress. † |

**LMX result type:** `int`.

```c
int mtar_finalize ( mtar_t * tar )
```

**Native result:** `int`.

**Call shape [`mtar_finalize`](../archive.lm2#L8334):**

```lm2
archive\microtar\mtar_finalize(input_tar)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [microtar.c:373](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=en#line-373)

Source: [microtar.h:79](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L79)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Tar (computing)](https://en.wikipedia.org/wiki/Tar_%28computing%29) · [Repository: microtar: mtar_finalize](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L79)


<a id="method-capi_11a12f4594220cea"></a>
## `mtar_find`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tar` | `@mtar_t` | TAR archive stream state retaining I/O callbacks, current position and entry-data progress. † |
| `name` | `const_char_ptr` | Archive entry name to locate. † |
| `h` | `@mtar_header_t` | Receives the located or current entry's name, type, permissions and data size. † |

**LMX result type:** `int`.

```c
int mtar_find ( mtar_t * tar , const char * name , mtar_header_t * h )
```

**Native result:** `int`.

**Call shape [`mtar_find`](../archive.lm2#L8221):**

```lm2
archive\microtar\mtar_find(input_tar input_name input_h)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [microtar.c:244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=en#line-244)

Source: [microtar.h:71](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L71)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Tar (computing)](https://en.wikipedia.org/wiki/Tar_%28computing%29) · [Repository: microtar: mtar_find](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L71)


<a id="method-capi_d1ae9b003cb45e02"></a>
## `mtar_next`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tar` | `@mtar_t` | TAR archive stream state retaining I/O callbacks, current position and entry-data progress. † |

**LMX result type:** `int`.

```c
int mtar_next ( mtar_t * tar )
```

**Native result:** `int`.

**Call shape [`mtar_next`](../archive.lm2#L8339):**

```lm2
archive\microtar\mtar_next(input_tar)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [microtar.c:230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=en#line-230)

Source: [microtar.h:70](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L70)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Tar (computing)](https://en.wikipedia.org/wiki/Tar_%28computing%29) · [Repository: microtar: mtar_next](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L70)


<a id="method-capi_0ee291788cf66b28"></a>
## `mtar_open`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tar` | `@mtar_t` | TAR archive stream state retaining I/O callbacks, current position and entry-data progress. † |
| `filename` | `const_char_ptr` | Filesystem path of the file or directory accessed by the operation. † |
| `mode` | `const_char_ptr` | File-open mode selecting archive reading, writing or appending. † |

**LMX result type:** `int`.

```c
int mtar_open ( mtar_t * tar , const char * filename , const char * mode )
```

**Native result:** `int`.

**Call shape [`mtar_open`](../archive.lm2#L8207):**

```lm2
archive\microtar\mtar_open(input_tar input_filename input_mode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [microtar.c:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=en#line-177)

Source: [microtar.h:65](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L65)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Tar (computing)](https://en.wikipedia.org/wiki/Tar_%28computing%29) · [Repository: microtar: mtar_open](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L65)


<a id="method-capi_423c7d59fa1ed388"></a>
## `mtar_read_data`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tar` | `@mtar_t` | TAR archive stream state retaining I/O callbacks, current position and entry-data progress. † |
| `ptr` | `@` | Destination for bytes read from the current archive entry. † |
| `size` | `uint` | Number of current-entry data bytes requested for reading. † |

**LMX result type:** `int`.

```c
int mtar_read_data ( mtar_t * tar , void * ptr , unsigned size )
```

**Native result:** `int`.

**Call shape [`mtar_read_data`](../archive.lm2#L8263):**

```lm2
archive\microtar\mtar_read_data(input_tar input_ptr input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [microtar.c:290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=en#line-290)

Source: [microtar.h:73](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L73)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Tar (computing)](https://en.wikipedia.org/wiki/Tar_%28computing%29) · [Repository: microtar: mtar_read_data](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L73)


<a id="method-capi_77ed8f2eca2347c3"></a>
## `mtar_read_header`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tar` | `@mtar_t` | TAR archive stream state retaining I/O callbacks, current position and entry-data progress. † |
| `h` | `@mtar_header_t` | Receives the located or current entry's name, type, permissions and data size. † |

**LMX result type:** `int`.

```c
int mtar_read_header ( mtar_t * tar , mtar_header_t * h )
```

**Native result:** `int`.

**Call shape [`mtar_read_header`](../archive.lm2#L8287):**

```lm2
archive\microtar\mtar_read_header(input_tar input_h)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [microtar.c:270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=en#line-270)

Source: [microtar.h:72](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L72)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Tar (computing)](https://en.wikipedia.org/wiki/Tar_%28computing%29) · [Repository: microtar: mtar_read_header](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L72)


<a id="method-capi_06b4c6c00e0ad7a1"></a>
## `mtar_rewind`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tar` | `@mtar_t` | TAR archive stream state retaining I/O callbacks, current position and entry-data progress. † |

**LMX result type:** `int`.

```c
int mtar_rewind ( mtar_t * tar )
```

**Native result:** `int`.

**Call shape [`mtar_rewind`](../archive.lm2#L8344):**

```lm2
archive\microtar\mtar_rewind(input_tar)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [microtar.c:223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=en#line-223)

Source: [microtar.h:69](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L69)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Tar (computing)](https://en.wikipedia.org/wiki/Tar_%28computing%29) · [Repository: microtar: mtar_rewind](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L69)


<a id="method-capi_a978d58cd6b21922"></a>
## `mtar_seek`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tar` | `@mtar_t` | TAR archive stream state retaining I/O callbacks, current position and entry-data progress. † |
| `pos` | `uint` | Absolute byte offset in the underlying archive stream. † |

**LMX result type:** `int`.

```c
int mtar_seek ( mtar_t * tar , unsigned pos )
```

**Native result:** `int`.

**Call shape [`mtar_seek`](../archive.lm2#L8299):**

```lm2
archive\microtar\mtar_seek(input_tar input_pos)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [microtar.c:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=en#line-216)

Source: [microtar.h:68](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L68)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Tar (computing)](https://en.wikipedia.org/wiki/Tar_%28computing%29) · [Repository: microtar: mtar_seek](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L68)


<a id="method-capi_e87b93434283606d"></a>
## `mtar_strerror`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `err` | `int` | Microtar error code whose readable message is requested. † |

**LMX result type:** `const_char_ptr`.

```c
const char * mtar_strerror ( int err )
```

**Native result:** `const char *`.

**Call shape [`mtar_strerror`](../archive.lm2#L8181):**

```lm2
archive\microtar\mtar_strerror(input_err)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [microtar.c:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=en#line-140)

Source: [microtar.h:63](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L63)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Tar (computing)](https://en.wikipedia.org/wiki/Tar_%28computing%29) · [Repository: microtar: mtar_strerror](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L63)


<a id="method-capi_a77791e16179c5fb"></a>
## `mtar_write_data`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tar` | `@mtar_t` | TAR archive stream state retaining I/O callbacks, current position and entry-data progress. † |
| `data` | `const_void_ptr` | Entry payload bytes to append to the archive. † |
| `size` | `uint` | Number of entry payload bytes to write. † |

**LMX result type:** `int`.

```c
int mtar_write_data ( mtar_t * tar , const void * data , unsigned size )
```

**Native result:** `int`.

**Call shape [`mtar_write_data`](../archive.lm2#L8249):**

```lm2
archive\microtar\mtar_write_data(input_tar input_data input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [microtar.c:357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=en#line-357)

Source: [microtar.h:78](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L78)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Tar (computing)](https://en.wikipedia.org/wiki/Tar_%28computing%29) · [Repository: microtar: mtar_write_data](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L78)


<a id="method-capi_5d1c70396ff66794"></a>
## `mtar_write_dir_header`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tar` | `@mtar_t` | TAR archive stream state retaining I/O callbacks, current position and entry-data progress. † |
| `name` | `const_char_ptr` | Path name stored for the new directory or file entry. † |

**LMX result type:** `int`.

```c
int mtar_write_dir_header ( mtar_t * tar , const char * name )
```

**Native result:** `int`.

**Call shape [`mtar_write_dir_header`](../archive.lm2#L8193):**

```lm2
archive\microtar\mtar_write_dir_header(input_tar input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [microtar.c:345](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=en#line-345)

Source: [microtar.h:77](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L77)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Tar (computing)](https://en.wikipedia.org/wiki/Tar_%28computing%29) · [Repository: microtar: mtar_write_dir_header](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L77)


<a id="method-capi_b20585f4eb9815a5"></a>
## `mtar_write_file_header`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tar` | `@mtar_t` | TAR archive stream state retaining I/O callbacks, current position and entry-data progress. † |
| `name` | `const_char_ptr` | Path name stored for the new directory or file entry. † |
| `size` | `uint` | File payload size in bytes declared by the archive entry header. † |

**LMX result type:** `int`.

```c
int mtar_write_file_header ( mtar_t * tar , const char * name , unsigned size )
```

**Native result:** `int`.

**Call shape [`mtar_write_file_header`](../archive.lm2#L8235):**

```lm2
archive\microtar\mtar_write_file_header(input_tar input_name input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [microtar.c:332](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=en#line-332)

Source: [microtar.h:76](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L76)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Tar (computing)](https://en.wikipedia.org/wiki/Tar_%28computing%29) · [Repository: microtar: mtar_write_file_header](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L76)


<a id="method-capi_6d312216e6c118e2"></a>
## `mtar_write_header`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tar` | `@mtar_t` | TAR archive stream state retaining I/O callbacks, current position and entry-data progress. † |
| `h` | `@const_mtar_header_t` | Entry metadata to encode, including name, type, permissions and payload size. † |

**LMX result type:** `int`.

```c
int mtar_write_header ( mtar_t * tar , const mtar_header_t * h )
```

**Native result:** `int`.

**Call shape [`mtar_write_header`](../archive.lm2#L8275):**

```lm2
archive\microtar\mtar_write_header(input_tar input_h)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [microtar.c:323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=en#line-323)

Source: [microtar.h:75](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L75)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Tar (computing)](https://en.wikipedia.org/wiki/Tar_%28computing%29) · [Repository: microtar: mtar_write_header](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L75)
