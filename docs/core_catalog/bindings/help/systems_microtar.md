# systems:microtar — method reference

Pinned source version: `v0.1.0`. License: MIT.

<a id="example"></a>
## LMX example · `mtar_read_header`

Read a TAR header from a block of 512 zero bytes. Supply storage for the header.

```lm2
EndOfArchive:
    archiveFile :@archive.microtar\mtar_t
    header :@archive.microtar\mtar_header_t
    return: int
    run:
        return: archive.microtar\mtar_read_header(archiveFile header)
```

Code −7 marks the normal end of the archive. Do not interpret the output header as a file entry in this case.

[`mtar_read_header`](#method-capi_77ed8f2eca2347c3)

## Practical examples

- [Write and locate a named TAR member](#scenario-more_systems_tar_member)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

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

**Call shape [`mtar_close`](../archive.lm2#L8195):**

```lm2
archive.microtar\mtar_close(input_tar)
```

**C implementation:** [microtar.c:211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=en#line-211)

Source: [microtar.h:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=en#line-66) · [LMX adapter: archive.lm2:8190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8190)

[Explore: How archives package many files and recover them again](../../../../html/read.html?doc=html/reading/archives.en.md&lang=en)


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

**Call shape [`mtar_finalize`](../archive.lm2#L8200):**

```lm2
archive.microtar\mtar_finalize(input_tar)
```

**C implementation:** [microtar.c:373](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=en#line-373)

Source: [microtar.h:79](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=en#line-79) · [LMX adapter: archive.lm2:8190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8190)

[Explore: How archives package many files and recover them again](../../../../html/read.html?doc=html/reading/archives.en.md&lang=en)


<a id="method-capi_11a12f4594220cea"></a>
## `mtar_find`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tar` | `@mtar_t` | TAR archive stream state retaining I/O callbacks, current position and entry-data progress. † |
| `name` | `const: @char` | Archive entry name to locate. † |
| `h` | `@mtar_header_t` | Receives the located or current entry's name, type, permissions and data size. † |

**LMX result type:** `int`.

```c
int mtar_find ( mtar_t * tar , const char * name , mtar_header_t * h )
```

**Native result:** `int`.

**Call shape [`mtar_find`](../archive.lm2#L8107):**

```lm2
archive.microtar\mtar_find(input_tar input_name input_h)
```

**C implementation:** [microtar.c:244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=en#line-244)

Source: [microtar.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=en#line-71) · [LMX adapter: archive.lm2:8098](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8098)

[Explore: How archives package many files and recover them again](../../../../html/read.html?doc=html/reading/archives.en.md&lang=en)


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

**Call shape [`mtar_next`](../archive.lm2#L8205):**

```lm2
archive.microtar\mtar_next(input_tar)
```

**C implementation:** [microtar.c:230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=en#line-230)

Source: [microtar.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=en#line-70) · [LMX adapter: archive.lm2:8190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8190)

[Explore: How archives package many files and recover them again](../../../../html/read.html?doc=html/reading/archives.en.md&lang=en)


<a id="method-capi_0ee291788cf66b28"></a>
## `mtar_open`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tar` | `@mtar_t` | TAR archive stream state retaining I/O callbacks, current position and entry-data progress. † |
| `filename` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |
| `mode` | `const: @char` | File-open mode selecting archive reading, writing or appending. † |

**LMX result type:** `int`.

```c
int mtar_open ( mtar_t * tar , const char * filename , const char * mode )
```

**Native result:** `int`.

**Call shape [`mtar_open`](../archive.lm2#L8093):**

```lm2
archive.microtar\mtar_open(input_tar input_filename input_mode)
```

**C implementation:** [microtar.c:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=en#line-177)

Source: [microtar.h:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=en#line-65) · [LMX adapter: archive.lm2:8085](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8085)

[Explore: How archives package many files and recover them again](../../../../html/read.html?doc=html/reading/archives.en.md&lang=en)

<a id="scenario-more_systems_tar_member"></a>
**Write and locate a named TAR member**

Create a TAR archive containing notes.txt and the text “milk, bread”. Finalizing writes the format’s terminating empty blocks.

```lm3
include: "../bindings/archive.lm2"
include: "../bindings/standard.lm2"
include: "../bindings/extensions/systems_microtar.lm2"

MoreSystemsTarMember:
    return: int
    run:
        tar :archive.microtar\mtar_t
        header :archive.microtar\mtar_header_t
        text :[]char "milk, bread"
        restored :[12]char
        standard.memset(@restored[0] 0 12)
        standard.assert(archive.microtar\mtar_open(@tar "notes.tar" "w") = systems_microtar.MTAR_ESUCCESS())
        standard.assert(archive.microtar\mtar_write_file_header(@tar "notes.txt" 11) = systems_microtar.MTAR_ESUCCESS())
        standard.assert(archive.microtar\mtar_write_data(@tar @text[0] 11) = systems_microtar.MTAR_ESUCCESS())
        standard.assert(archive.microtar\mtar_finalize(@tar) = systems_microtar.MTAR_ESUCCESS())
        standard.assert(archive.microtar\mtar_close(@tar) = systems_microtar.MTAR_ESUCCESS())
        standard.assert(archive.microtar\mtar_open(@tar "notes.tar" "r") = systems_microtar.MTAR_ESUCCESS())
        standard.assert(archive.microtar\mtar_find(@tar "notes.txt" @header) = systems_microtar.MTAR_ESUCCESS())
        standard.assert(header\size = 11)
        standard.assert(archive.microtar\mtar_read_data(@tar @restored[0] 11) = systems_microtar.MTAR_ESUCCESS())
        standard.assert(standard.strcmp(@restored[0] @text[0]) = 0)
        standard.assert(archive.microtar\mtar_close(@tar) = systems_microtar.MTAR_ESUCCESS())
        standard.assert(standard.remove("notes.tar") = 0)
        standard.puts("TAR: notes.txt contains 11 bytes")
        return: 0
```

Looking up the member by name returns its length, and reading restores all 11 bytes. Close the archive and remove the temporary file.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_tar_member.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_tar_member.lm3&lang=en&ref=main#line-1)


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

**Call shape [`mtar_read_data`](../archive.lm2#L8149):**

```lm2
archive.microtar\mtar_read_data(input_tar input_ptr input_size)
```

**C implementation:** [microtar.c:290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=en#line-290)

Source: [microtar.h:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=en#line-73) · [LMX adapter: archive.lm2:8140](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8140)

[Explore: How archives package many files and recover them again](../../../../html/read.html?doc=html/reading/archives.en.md&lang=en)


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

**Call shape [`mtar_read_header`](../archive.lm2#L8173):**

```lm2
archive.microtar\mtar_read_header(input_tar input_h)
```

**C implementation:** [microtar.c:270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=en#line-270)

Source: [microtar.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=en#line-72) · [LMX adapter: archive.lm2:8166](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8166)

[Explore: How archives package many files and recover them again](../../../../html/read.html?doc=html/reading/archives.en.md&lang=en)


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

**Call shape [`mtar_rewind`](../archive.lm2#L8210):**

```lm2
archive.microtar\mtar_rewind(input_tar)
```

**C implementation:** [microtar.c:223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=en#line-223)

Source: [microtar.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=en#line-69) · [LMX adapter: archive.lm2:8190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8190)

[Explore: How archives package many files and recover them again](../../../../html/read.html?doc=html/reading/archives.en.md&lang=en)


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

**Call shape [`mtar_seek`](../archive.lm2#L8185):**

```lm2
archive.microtar\mtar_seek(input_tar input_pos)
```

**C implementation:** [microtar.c:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=en#line-216)

Source: [microtar.h:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=en#line-68) · [LMX adapter: archive.lm2:8178](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8178)

[Explore: How archives package many files and recover them again](../../../../html/read.html?doc=html/reading/archives.en.md&lang=en)


<a id="method-capi_e87b93434283606d"></a>
## `mtar_strerror`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `err` | `int` | Microtar error code whose readable message is requested. † |

**LMX result type:** `const: @char`.

```c
const char * mtar_strerror ( int err )
```

**Native result:** `const char *`.

**Call shape [`mtar_strerror`](../archive.lm2#L8068):**

```lm2
archive.microtar\mtar_strerror(input_err)
```

**C implementation:** [microtar.c:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=en#line-140)

Source: [microtar.h:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=en#line-63) · [LMX adapter: archive.lm2:8063](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8063)

[Explore: How archives package many files and recover them again](../../../../html/read.html?doc=html/reading/archives.en.md&lang=en)


<a id="method-capi_a77791e16179c5fb"></a>
## `mtar_write_data`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tar` | `@mtar_t` | TAR archive stream state retaining I/O callbacks, current position and entry-data progress. † |
| `data` | `const: @` | Entry payload bytes to append to the archive. † |
| `size` | `uint` | Number of entry payload bytes to write. † |

**LMX result type:** `int`.

```c
int mtar_write_data ( mtar_t * tar , const void * data , unsigned size )
```

**Native result:** `int`.

**Call shape [`mtar_write_data`](../archive.lm2#L8135):**

```lm2
archive.microtar\mtar_write_data(input_tar input_data input_size)
```

**C implementation:** [microtar.c:357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=en#line-357)

Source: [microtar.h:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=en#line-78) · [LMX adapter: archive.lm2:8126](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8126)

[Explore: How archives package many files and recover them again](../../../../html/read.html?doc=html/reading/archives.en.md&lang=en)


<a id="method-capi_5d1c70396ff66794"></a>
## `mtar_write_dir_header`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tar` | `@mtar_t` | TAR archive stream state retaining I/O callbacks, current position and entry-data progress. † |
| `name` | `const: @char` | Path name stored for the new directory or file entry. † |

**LMX result type:** `int`.

```c
int mtar_write_dir_header ( mtar_t * tar , const char * name )
```

**Native result:** `int`.

**Call shape [`mtar_write_dir_header`](../archive.lm2#L8080):**

```lm2
archive.microtar\mtar_write_dir_header(input_tar input_name)
```

**C implementation:** [microtar.c:345](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=en#line-345)

Source: [microtar.h:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=en#line-77) · [LMX adapter: archive.lm2:8073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8073)

[Explore: How archives package many files and recover them again](../../../../html/read.html?doc=html/reading/archives.en.md&lang=en)


<a id="method-capi_b20585f4eb9815a5"></a>
## `mtar_write_file_header`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tar` | `@mtar_t` | TAR archive stream state retaining I/O callbacks, current position and entry-data progress. † |
| `name` | `const: @char` | Path name stored for the new directory or file entry. † |
| `size` | `uint` | File payload size in bytes declared by the archive entry header. † |

**LMX result type:** `int`.

```c
int mtar_write_file_header ( mtar_t * tar , const char * name , unsigned size )
```

**Native result:** `int`.

**Call shape [`mtar_write_file_header`](../archive.lm2#L8121):**

```lm2
archive.microtar\mtar_write_file_header(input_tar input_name input_size)
```

**C implementation:** [microtar.c:332](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=en#line-332)

Source: [microtar.h:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=en#line-76) · [LMX adapter: archive.lm2:8112](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8112)

[Explore: How archives package many files and recover them again](../../../../html/read.html?doc=html/reading/archives.en.md&lang=en)


<a id="method-capi_6d312216e6c118e2"></a>
## `mtar_write_header`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tar` | `@mtar_t` | TAR archive stream state retaining I/O callbacks, current position and entry-data progress. † |
| `h` | `const: @mtar_header_t` | Entry metadata to encode, including name, type, permissions and payload size. † |

**LMX result type:** `int`.

```c
int mtar_write_header ( mtar_t * tar , const mtar_header_t * h )
```

**Native result:** `int`.

**Call shape [`mtar_write_header`](../archive.lm2#L8161):**

```lm2
archive.microtar\mtar_write_header(input_tar input_h)
```

**C implementation:** [microtar.c:323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=en#line-323)

Source: [microtar.h:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=en#line-75) · [LMX adapter: archive.lm2:8154](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-8154)

[Explore: How archives package many files and recover them again](../../../../html/read.html?doc=html/reading/archives.en.md&lang=en)
