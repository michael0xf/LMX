# archives:kuba_zip — method reference

Pinned source version: `v0.3.15+miniz.3.1.2`. License: MIT; bundled miniz retains MIT and Unlicense notices.

<a id="example"></a>
## LMX example · `zip_entry_size`

Open a ZIP entry containing the three bytes `abc`. Before reading it, check whether a four-byte buffer is large enough.

```lm2
EntryFitsBuffer:
    @archive\kuba_zip\struct_zip_t: archiveFile
    return: int
    run:
        ulonglong: size := archive\kuba_zip\zip_entry_size(archiveFile)
        return: size <= 4
```

The uncompressed size is 3. This is the required capacity even if the entry takes more space in the archive.

[`zip_entry_size`](#method-capi_f65ca532064869ff)

## Practical examples

- [Store a named file in ZIP](#scenario-more_data_kuba_zip_entry)

## Function examples

[`zip_entries_delete`](#worked-capi_58c22a1bf46c20dd) · [`zip_entry_close`](#worked-capi_a9d9a36d16d6e7df) · [`zip_entry_comp_size`](#worked-capi_00c60ebb8e58b467)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

<a id="method-capi_8ac385023df4bdf0"></a>
## `zip_close`

Closes the zip archive, releases resources - always finalize.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zip` | `@struct_zip_t` | zip archive handler. |

```c
extern ZIP_EXPORT void zip_close ( struct zip_t * zip )
```

**Native result:** `void`.

**Upstream usage excerpt:**

```c
for (i = file_start; i < argc; i++) {
  const char *fname = argv[i];

  if (zip_entry_open(zip, fname) != 0) {
    fprintf(stderr, "Error: cannot create entry '%s'\n", fname);
    zip_close(zip);
    return 1;
  }
  if (zip_entry_fwrite(zip, fname) != 0) {
    fprintf(stderr, "Error: cannot write '%s'\n", fname);
    zip_entry_close(zip);
    zip_close(zip);
    return 1;
```

Specify files, archive name and operation as command arguments. Example license — MIT; bundled miniz retains MIT and Unlicense notices.

**Call shape [`zip_close`](../archive.lm2#L840):**

```lm2
archive\kuba_zip\zip_close(input_zip)
```

**C implementation:** [zip.c:1685](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-1685)

Source: [zip.h:211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-211) · [LMX adapter: archive.lm2:835](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-835) · [zip.h:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-216) · [LMX adapter: archive.lm2:835](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-835) · [zipcli.c:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fkuba_zip%2Fcmd%2Fzipcli.c&lang=en#line-118)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [C source: zip.h:216 (kuba_zip: zip_close)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-216) · [LMX adapter: archive.lm2:835](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-835)


<a id="method-capi_cd79a07b71af3108"></a>
## `zip_create`

Creates a new archive and puts files into a single zip archive.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zipname` | `const: @char` | zip archive file. |
| `filenames` | `const: @[]@char` | input files. |
| `len` | `size_t` | : number of input files. |

**LMX result type:** `int`.

```c
extern ZIP_EXPORT int zip_create ( const char * zipname , const char * filenames [ ] , size_t len )
```

**Result:** the return code - 0 on success, negative number (< 0) on error.

**Call shape [`zip_create`](../archive.lm2#L305):**

```lm2
archive\kuba_zip\zip_create(input_zipname input_filenames input_len)
```

**C implementation:** [zip.c:3333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-3333)

Source: [zip.h:690](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-690) · [LMX adapter: archive.lm2:294](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-294) · [zip.h:699](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-699) · [LMX adapter: archive.lm2:294](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-294)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [C source: zip.h:699 (kuba_zip: zip_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-699) · [LMX adapter: archive.lm2:294](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-294)


<a id="method-capi_51d14c89a1023d41"></a>
## `zip_cstream_close`

Closes the zip archive, releases resources - always finalize. This function is an alias for zip_close function.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zip` | `@struct_zip_t` | zip archive handler. |

```c
extern ZIP_EXPORT void zip_cstream_close ( struct zip_t * zip )
```

**Native result:** `void`.

**Call shape [`zip_cstream_close`](../archive.lm2#L846):**

```lm2
archive\kuba_zip\zip_cstream_close(input_zip)
```

**C implementation:** [zip.c:3327](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-3327)

Source: [zip.h:680](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-680) · [LMX adapter: archive.lm2:835](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-835) · [zip.h:686](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-686) · [LMX adapter: archive.lm2:835](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-835)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [C source: zip.h:686 (kuba_zip: zip_cstream_close)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-686) · [LMX adapter: archive.lm2:835](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-835)


<a id="method-capi_605708a1f79615e9"></a>
## `zip_cstream_open`

Opens zip archive from existing FILE stream with compression level using the given mode. The stream will not be closed when calling zip_close.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@FILE` | C FILE stream. |
| `level` | `int` | compression level (0-9 are the standard zlib-style levels). |
| `mode` | `char` | file access mode. This mode should be equivalent to the mode provided when opening the file. - 'r': opens a file for reading/extracting (the file must exists). - 'w': creates an empty file for writing. - 'a': appends to an existing archive. |

**LMX result type:** `@struct_zip_t`.

```c
extern ZIP_EXPORT struct zip_t * zip_cstream_open ( FILE * stream , int level , char mode )
```

**Result:** the zip archive handler or NULL on error

**Call shape [`zip_cstream_open`](../archive.lm2#L500):**

```lm2
archive\kuba_zip\zip_cstream_open(input_stream input_level input_mode)
```

**C implementation:** [zip.c:3232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-3232)

Source: [zip.h:645](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-645) · [LMX adapter: archive.lm2:486](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-486) · [zip.h:659](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-659) · [LMX adapter: archive.lm2:486](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-486)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [C source: zip.h:659 (kuba_zip: zip_cstream_open)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-659) · [LMX adapter: archive.lm2:486](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-486)


<a id="method-capi_e02077be556131c7"></a>
## `zip_cstream_openwitherror`

Opens zip archive from existing FILE stream with compression level using the given mode. The function additionally returns @param errnum - The stream will not be closed when calling zip_close.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@FILE` | C FILE stream. |
| `level` | `int` | compression level (0-9 are the standard zlib-style levels). |
| `mode` | `char` | file access mode. - 'r': opens a file for reading/extracting (the file must exists). - 'w': creates an empty file for writing. - 'a': appends to an existing archive. |
| `errnum` | `@int` | 0 on success, negative number (< 0) on error. |

**LMX result type:** `@struct_zip_t`.

```c
extern ZIP_EXPORT struct zip_t * zip_cstream_openwitherror ( FILE * stream , int level , char mode , int * errnum )
```

**Result:** the zip archive handler or NULL on error

**Call shape [`zip_cstream_openwitherror`](../archive.lm2#L520):**

```lm2
archive\kuba_zip\zip_cstream_openwitherror(input_stream input_level input_mode input_errnum)
```

**C implementation:** [zip.c:3237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-3237)

Source: [zip.h:662](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-662) · [LMX adapter: archive.lm2:505](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-505) · [zip.h:678](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-678) · [LMX adapter: archive.lm2:505](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-505)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [C source: zip.h:678 (kuba_zip: zip_cstream_openwitherror)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-678) · [LMX adapter: archive.lm2:505](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-505)


<a id="method-capi_58c22a1bf46c20dd"></a>
## `zip_entries_delete`

Deletes zip archive entries.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zip` | `@struct_zip_t` | zip archive handler. |
| `entries` | `const: @[]@char` | array of zip archive entries to be deleted. |
| `len` | `size_t` | the number of entries to be deleted. |

**LMX result type:** `native_ssize_t`.

```c
extern ZIP_EXPORT ssize_t zip_entries_delete ( struct zip_t * zip , char * const entries [ ] , size_t len )
```

**Result:** the number of deleted entries, or negative number (< 0) on error.

**Call shape [`zip_entries_delete`](../archive.lm2#L536):**

```lm2
archive\kuba_zip\zip_entries_delete(input_zip input_entries input_len)
```

<a id="worked-capi_58c22a1bf46c20dd"></a>
**LMX example · `zip_entries_delete`**

Collect the inputs of `zip_entries_delete` in one method description.

```lm2
ReadZipEntriesDelete:
    @archive\kuba_zip\struct_zip_t: zip
    const: @[]@char: entries
    size_t: len
    return: native_ssize_t
    run:
        return: archive\kuba_zip\zip_entries_delete(zip entries len)
```

Calling `run` yields a `native_ssize_t` value that another method of the same input type can receive.

**C implementation:** [zip.c:2958](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-2958)

Source: [zip.h:518](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-518) · [LMX adapter: archive.lm2:525](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-525) · [zip.h:526](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-526) · [LMX adapter: archive.lm2:525](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-525)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [C source: zip.h:526 (kuba_zip: zip_entries_delete)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-526) · [LMX adapter: archive.lm2:525](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-525)


<a id="method-capi_7310ee83d2f9a8a6"></a>
## `zip_entries_deletebyindex`

Deletes zip archive entries.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zip` | `@struct_zip_t` | zip archive handler. |
| `entries` | `@[]size_t` | array of zip archive entries indices to be deleted. |
| `len` | `size_t` | the number of entries to be deleted. |

**LMX result type:** `native_ssize_t`.

```c
extern ZIP_EXPORT ssize_t zip_entries_deletebyindex ( struct zip_t * zip , size_t entries [ ] , size_t len )
```

**Result:** the number of deleted entries, or negative number (< 0) on error.

**Call shape [`zip_entries_deletebyindex`](../archive.lm2#L682):**

```lm2
archive\kuba_zip\zip_entries_deletebyindex(input_zip input_entries input_len)
```

**C implementation:** [zip.c:2996](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-2996)

Source: [zip.h:529](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-529) · [LMX adapter: archive.lm2:671](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-671) · [zip.h:537](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-537) · [LMX adapter: archive.lm2:671](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-671)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [C source: zip.h:537 (kuba_zip: zip_entries_deletebyindex)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-537) · [LMX adapter: archive.lm2:671](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-671)


<a id="method-capi_cafd60720e1ee524"></a>
## `zip_entries_total`

Returns the number of all entries (files and directories) in the zip archive.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zip` | `@struct_zip_t` | zip archive handler. |

**LMX result type:** `native_ssize_t`.

```c
extern ZIP_EXPORT ssize_t zip_entries_total ( struct zip_t * zip )
```

**Result:** the return code - the number of entries on success, negative number
(< 0) on error.

**Upstream usage excerpt:**

```c
#endif
}

/* Lists archive entries in a tabular format (size, compressed, CRC, name). */
static int list_archive(struct zip_t *zip, char *const *entries, int nentries) {
  ssize_t total = zip_entries_total(zip);
  ssize_t i;
  unsigned long long total_uncomp = 0, total_comp = 0;
  int count = 0;
  char sbuf[32];

  printf(" %-11s %-11s %-5s  %s\n", "Size", "Compressed", "CRC32", "Name");
  printf(" %-11s %-11s %-5s  %s\n", "-----------", "-----------", "--------",
```

Specify files, archive name and operation as command arguments. Example license — MIT; bundled miniz retains MIT and Unlicense notices.

**Call shape [`zip_entries_total`](../archive.lm2#L773):**

```lm2
archive\kuba_zip\zip_entries_total(input_zip)
```

**C implementation:** [zip.c:2947](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-2947)

Source: [zip.h:505](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-505) · [LMX adapter: archive.lm2:766](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-766) · [zip.h:514](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-514) · [LMX adapter: archive.lm2:766](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-766) · [unzipcli.c:127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fkuba_zip%2Fcmd%2Funzipcli.c&lang=en#line-127)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [C source: zip.h:514 (kuba_zip: zip_entries_total)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-514) · [LMX adapter: archive.lm2:766](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-766)


<a id="method-capi_a9d9a36d16d6e7df"></a>
## `zip_entry_close`

Closes a zip entry, flushes buffer and releases resources.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zip` | `@struct_zip_t` | zip archive handler. |

**LMX result type:** `int`.

```c
extern ZIP_EXPORT int zip_entry_close ( struct zip_t * zip )
```

**Result:** the return code - 0 on success, negative number (< 0) on error.

**Upstream usage excerpt:**

```c
    zip_close(zip);
    return 1;
  }
  if (zip_entry_fwrite(zip, fname) != 0) {
    fprintf(stderr, "Error: cannot write '%s'\n", fname);
    zip_entry_close(zip);
    zip_close(zip);
    return 1;
  }
  zip_entry_close(zip);

  printf("  adding: %s\n", fname);
}
```

Specify files, archive name and operation as command arguments. Example license — MIT; bundled miniz retains MIT and Unlicense notices.

**Call shape [`zip_entry_close`](../archive.lm2#L741):**

```lm2
archive\kuba_zip\zip_entry_close(input_zip)
```

<a id="worked-capi_a9d9a36d16d6e7df"></a>
**LMX example · `zip_entry_close`**

Check whether `zip_entry_close` succeeded.

```lm2
int: status := archive\kuba_zip\zip_entry_close(zip)
int: succeeded := status = 0
```

Success gives 1. On failure `status` retains the original diagnostic code.

**C implementation:** [zip.c:2098](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-2098)

Source: [zip.h:280](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-280) · [LMX adapter: archive.lm2:734](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-734) · [zip.h:287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-287) · [LMX adapter: archive.lm2:734](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-734) · [zipcli.c:123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fkuba_zip%2Fcmd%2Fzipcli.c&lang=en#line-123)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [C source: zip.h:287 (kuba_zip: zip_entry_close)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-287) · [LMX adapter: archive.lm2:734](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-734)


<a id="method-capi_00c60ebb8e58b467"></a>
## `zip_entry_comp_size`

Returns the compressed size of the current zip entry.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zip` | `@struct_zip_t` | zip archive handler. |

**LMX result type:** `ulonglong`.

```c
extern ZIP_EXPORT unsigned long long zip_entry_comp_size ( struct zip_t * zip )
```

**Result:** the compressed size in bytes.

**Upstream usage excerpt:**

```c
  zip_entry_close(zip);
  continue;
}

unsigned long long uncomp = zip_entry_size(zip);
unsigned long long comp = zip_entry_comp_size(zip);
unsigned int crc = zip_entry_crc32(zip);
int isdir = zip_entry_isdir(zip);

size_human(uncomp, sbuf, sizeof(sbuf));
printf(" %11s", sbuf);
size_human(comp, sbuf, sizeof(sbuf));
printf(" %11s", sbuf);
```

Specify files, archive name and operation as command arguments. Example license — MIT; bundled miniz retains MIT and Unlicense notices.

**Call shape [`zip_entry_comp_size`](../archive.lm2#L802):**

```lm2
archive\kuba_zip\zip_entry_comp_size(input_zip)
```

<a id="worked-capi_00c60ebb8e58b467"></a>
**LMX example · `zip_entry_comp_size`**

Compare the result of `zip_entry_comp_size` with a threshold of 16, including the boundary.

```lm2
ulonglong: measured := archive\kuba_zip\zip_entry_comp_size(zip)
int: atLeast16 := measured >= 16
```

The test is false for 15 and true for 16. The measured value remains available.

**C implementation:** [zip.c:2389](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-2389)

Source: [zip.h:353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-353) · [LMX adapter: archive.lm2:795](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-795) · [zip.h:360](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-360) · [LMX adapter: archive.lm2:795](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-795) · [unzipcli.c:148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fkuba_zip%2Fcmd%2Funzipcli.c&lang=en#line-148)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [C source: zip.h:360 (kuba_zip: zip_entry_comp_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-360) · [LMX adapter: archive.lm2:795](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-795)


<a id="method-capi_f38e3feb24123668"></a>
## `zip_entry_crc32`

Returns CRC-32 checksum of the current zip entry.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zip` | `@struct_zip_t` | zip archive handler. |

**LMX result type:** `uint`.

```c
extern ZIP_EXPORT unsigned int zip_entry_crc32 ( struct zip_t * zip )
```

**Result:** the CRC-32 checksum.

**Upstream usage excerpt:**

```c
  continue;
}

unsigned long long uncomp = zip_entry_size(zip);
unsigned long long comp = zip_entry_comp_size(zip);
unsigned int crc = zip_entry_crc32(zip);
int isdir = zip_entry_isdir(zip);

size_human(uncomp, sbuf, sizeof(sbuf));
printf(" %11s", sbuf);
size_human(comp, sbuf, sizeof(sbuf));
printf(" %11s", sbuf);
printf(" %08x", crc);
```

Specify files, archive name and operation as command arguments. Example license — MIT; bundled miniz retains MIT and Unlicense notices.

**Call shape [`zip_entry_crc32`](../archive.lm2#L791):**

```lm2
archive\kuba_zip\zip_entry_crc32(input_zip)
```

**C implementation:** [zip.c:2393](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-2393)

Source: [zip.h:362](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-362) · [LMX adapter: archive.lm2:784](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-784) · [zip.h:369](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-369) · [LMX adapter: archive.lm2:784](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-784) · [unzipcli.c:149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fkuba_zip%2Fcmd%2Funzipcli.c&lang=en#line-149)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [C source: zip.h:369 (kuba_zip: zip_entry_crc32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-369) · [LMX adapter: archive.lm2:784](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-784)


<a id="method-capi_2beb7545f08ce267"></a>
## `zip_entry_dir_offset`

Returns byte offset of the current zip entry in the archive's central directory.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zip` | `@struct_zip_t` | zip archive handler. |

**LMX result type:** `ulonglong`.

```c
extern ZIP_EXPORT unsigned long long zip_entry_dir_offset ( struct zip_t * zip )
```

**Result:** the offset in bytes.

**Call shape [`zip_entry_dir_offset`](../archive.lm2#L809):**

```lm2
archive\kuba_zip\zip_entry_dir_offset(input_zip)
```

**C implementation:** [zip.c:2397](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-2397)

Source: [zip.h:371](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-371) · [LMX adapter: archive.lm2:795](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-795) · [zip.h:379](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-379) · [LMX adapter: archive.lm2:795](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-795)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [C source: zip.h:379 (kuba_zip: zip_entry_dir_offset)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-379) · [LMX adapter: archive.lm2:795](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-795)


<a id="method-capi_2c6db1713f7cb10c"></a>
## `zip_entry_extract`

Extracts the current zip entry using a callback function (on_extract).

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zip` | `@struct_zip_t` | zip archive handler. |
| `on_extract` | `zip_entry_extract_on_extract_callback` | callback function. |
| `arg` | `@` | opaque pointer (optional argument, which you can pass to the on_extract callback) |

**LMX result type:** `int`.

```c
extern ZIP_EXPORT int zip_entry_extract ( struct zip_t * zip , size_t ( * on_extract ) ( void * arg , uint64_t offset , const void * data , size_t size ) , void * arg )
```

**Result:** the return code - 0 on success, negative number (< 0) on error.

**Call shape [`zip_entry_extract`](../archive.lm2#L718):**

```lm2
archive\kuba_zip\zip_entry_extract(input_zip input_on_extract input_arg)
```

**C implementation:** [zip.c:2906](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-2906)

Source: [zip.h:487](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-487) · [LMX adapter: archive.lm2:706](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-706) · [zip.h:498](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-498) · [LMX adapter: archive.lm2:706](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-706)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [C source: zip.h:498 (kuba_zip: zip_entry_extract)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-498) · [LMX adapter: archive.lm2:706](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-706)


<a id="method-capi_a5c7a6280c53f37b"></a>
## `zip_entry_fread`

Extracts the current zip entry into output file.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zip` | `@struct_zip_t` | zip archive handler. |
| `filename` | `const: @char` | output file. |

**LMX result type:** `int`.

```c
extern ZIP_EXPORT int zip_entry_fread ( struct zip_t * zip , const char * filename )
```

**Result:** the return code - 0 on success, negative number (< 0) on error.

**Upstream usage excerpt:**

```c
  }
  fwrite(buf, 1, (size_t)n, fp);
  fclose(fp);
  free(buf);
} else {
  if (zip_entry_fread(zip, fullpath) != 0) {
    fprintf(stderr, "  error: cannot extract '%s'\n", name);
    zip_entry_close(zip);
    continue;
  }
}

unsigned long long sz = zip_entry_size(zip);
```

Specify files, archive name and operation as command arguments. Example license — MIT; bundled miniz retains MIT and Unlicense notices.

**Call shape [`zip_entry_fread`](../archive.lm2#L571):**

```lm2
archive\kuba_zip\zip_entry_fread(input_zip input_filename)
```

**C implementation:** [zip.c:2837](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-2837)

Source: [zip.h:477](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-477) · [LMX adapter: archive.lm2:562](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-562) · [zip.h:485](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-485) · [LMX adapter: archive.lm2:562](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-562) · [unzipcli.c:252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fkuba_zip%2Fcmd%2Funzipcli.c&lang=en#line-252)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [C source: zip.h:485 (kuba_zip: zip_entry_fread)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-485) · [LMX adapter: archive.lm2:562](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-562)


<a id="method-capi_53802a76bc6d0a84"></a>
## `zip_entry_fwrite`

Compresses a file for the current zip entry.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zip` | `@struct_zip_t` | zip archive handler. |
| `filename` | `const: @char` | input file. |

**LMX result type:** `int`.

```c
extern ZIP_EXPORT int zip_entry_fwrite ( struct zip_t * zip , const char * filename )
```

**Result:** the return code - 0 on success, negative number (< 0) on error.

**Upstream usage excerpt:**

```c
if (zip_entry_open(zip, fname) != 0) {
  fprintf(stderr, "Error: cannot create entry '%s'\n", fname);
  zip_close(zip);
  return 1;
}
if (zip_entry_fwrite(zip, fname) != 0) {
  fprintf(stderr, "Error: cannot write '%s'\n", fname);
  zip_entry_close(zip);
  zip_close(zip);
  return 1;
}
zip_entry_close(zip);

```

Specify files, archive name and operation as command arguments. Example license — MIT; bundled miniz retains MIT and Unlicense notices.

**Call shape [`zip_entry_fwrite`](../archive.lm2#L579):**

```lm2
archive\kuba_zip\zip_entry_fwrite(input_zip input_filename)
```

**C implementation:** [zip.c:2461](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-2461)

Source: [zip.h:404](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-404) · [LMX adapter: archive.lm2:562](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-562) · [zip.h:412](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-412) · [LMX adapter: archive.lm2:562](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-562) · [zipcli.c:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fkuba_zip%2Fcmd%2Fzipcli.c&lang=en#line-121)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [C source: zip.h:412 (kuba_zip: zip_entry_fwrite)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-412) · [LMX adapter: archive.lm2:562](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-562)


<a id="method-capi_2e8ec1f70a1f0c9b"></a>
## `zip_entry_header_offset`

Returns the current zip entry's local header file offset in bytes.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zip` | `@struct_zip_t` | zip archive handler. |

**LMX result type:** `ulonglong`.

```c
extern ZIP_EXPORT unsigned long long zip_entry_header_offset ( struct zip_t * zip )
```

**Result:** the entry's local header file offset in bytes.

**Call shape [`zip_entry_header_offset`](../archive.lm2#L816):**

```lm2
archive\kuba_zip\zip_entry_header_offset(input_zip)
```

**C implementation:** [zip.c:2401](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-2401)

Source: [zip.h:381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-381) · [LMX adapter: archive.lm2:795](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-795) · [zip.h:388](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-388) · [LMX adapter: archive.lm2:795](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-795)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [C source: zip.h:388 (kuba_zip: zip_entry_header_offset)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-388) · [LMX adapter: archive.lm2:795](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-795)


<a id="method-capi_a6c3caf17c7afbd3"></a>
## `zip_entry_index`

Returns an index of the current zip entry.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zip` | `@struct_zip_t` | zip archive handler. |

**LMX result type:** `native_ssize_t`.

```c
extern ZIP_EXPORT ssize_t zip_entry_index ( struct zip_t * zip )
```

**Result:** the index on success, negative number (< 0) on error.

**Call shape [`zip_entry_index`](../archive.lm2#L780):**

```lm2
archive\kuba_zip\zip_entry_index(input_zip)
```

**C implementation:** [zip.c:2334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-2334)

Source: [zip.h:305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-305) · [LMX adapter: archive.lm2:766](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-766) · [zip.h:312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-312) · [LMX adapter: archive.lm2:766](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-766)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [C source: zip.h:312 (kuba_zip: zip_entry_index)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-312) · [LMX adapter: archive.lm2:766](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-766)


<a id="method-capi_912de4f45cdab70e"></a>
## `zip_entry_isdir`

Determines if the current zip entry is a directory entry.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zip` | `@struct_zip_t` | zip archive handler. |

**LMX result type:** `int`.

```c
extern ZIP_EXPORT int zip_entry_isdir ( struct zip_t * zip )
```

**Result:** the return code - 1 (true), 0 (false), negative number (< 0) on
error.

**Upstream usage excerpt:**

```c
}

unsigned long long uncomp = zip_entry_size(zip);
unsigned long long comp = zip_entry_comp_size(zip);
unsigned int crc = zip_entry_crc32(zip);
int isdir = zip_entry_isdir(zip);

size_human(uncomp, sbuf, sizeof(sbuf));
printf(" %11s", sbuf);
size_human(comp, sbuf, sizeof(sbuf));
printf(" %11s", sbuf);
printf(" %08x", crc);
printf("  %s%s\n", name, isdir ? "/" : "");
```

Specify files, archive name and operation as command arguments. Example license — MIT; bundled miniz retains MIT and Unlicense notices.

**Call shape [`zip_entry_isdir`](../archive.lm2#L748):**

```lm2
archive\kuba_zip\zip_entry_isdir(input_zip)
```

**C implementation:** [zip.c:2343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-2343)

Source: [zip.h:314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-314) · [LMX adapter: archive.lm2:734](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-734) · [zip.h:322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-322) · [LMX adapter: archive.lm2:734](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-734) · [unzipcli.c:150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fkuba_zip%2Fcmd%2Funzipcli.c&lang=en#line-150)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [C source: zip.h:322 (kuba_zip: zip_entry_isdir)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-322) · [LMX adapter: archive.lm2:734](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-734)


<a id="method-capi_24fc15f4a09683db"></a>
## `zip_entry_issymlink`

Determines if the current zip entry is a symlink.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zip` | `@struct_zip_t` | zip archive handler. |

**LMX result type:** `int`.

```c
extern ZIP_EXPORT int zip_entry_issymlink ( struct zip_t * zip )
```

**Result:** the return code - 1 (true), 0 (false), negative number (< 0) on
error.

**Call shape [`zip_entry_issymlink`](../archive.lm2#L755):**

```lm2
archive\kuba_zip\zip_entry_issymlink(input_zip)
```

**C implementation:** [zip.c:2366](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-2366)

Source: [zip.h:324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-324) · [LMX adapter: archive.lm2:734](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-734) · [zip.h:332](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-332) · [LMX adapter: archive.lm2:734](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-734)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [C source: zip.h:332 (kuba_zip: zip_entry_issymlink)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-332) · [LMX adapter: archive.lm2:734](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-734)


<a id="method-capi_3b5826a9745bb4f1"></a>
## `zip_entry_name`

Returns a local name of the current zip entry.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zip` | `@struct_zip_t` | : zip archive handler. |

**LMX result type:** `const: @char`.

```c
extern ZIP_EXPORT const char * zip_entry_name ( struct zip_t * zip )
```

**Result:** the pointer to the current zip entry name, or NULL on error.

**Upstream usage excerpt:**

```c

for (i = 0; i < total; i++) {
  if (zip_entry_openbyindex(zip, (size_t)i) != 0)
    continue;

  const char *name = zip_entry_name(zip);
  if (!should_process(name, entries, nentries)) {
    zip_entry_close(zip);
    continue;
  }

  unsigned long long uncomp = zip_entry_size(zip);
  unsigned long long comp = zip_entry_comp_size(zip);
```

Specify files, archive name and operation as command arguments. Example license — MIT; bundled miniz retains MIT and Unlicense notices.

**Call shape [`zip_entry_name`](../archive.lm2#L730):**

```lm2
archive\kuba_zip\zip_entry_name(input_zip)
```

<details>
<summary>Details from the library documentation</summary>

The main difference between user's entry name and local entry name
is optional relative path.
Following .ZIP File Format Specification - the path stored MUST not contain
a drive or device letter, or a leading slash.
All slashes MUST be forward slashes '/' as opposed to backwards slashes '\'
for compatibility with Amiga and UNIX file systems etc.

</details>

**C implementation:** [zip.c:2326](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-2326)

Source: [zip.h:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-289) · [LMX adapter: archive.lm2:723](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-723) · [zip.h:303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-303) · [LMX adapter: archive.lm2:723](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-723) · [unzipcli.c:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fkuba_zip%2Fcmd%2Funzipcli.c&lang=en#line-141)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [C source: zip.h:303 (kuba_zip: zip_entry_name)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-303) · [LMX adapter: archive.lm2:723](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-723)


<a id="method-capi_2f6646e260c16e97"></a>
## `zip_entry_noallocread`

Extracts the current zip entry into a memory buffer using no memory allocation.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zip` | `@struct_zip_t` | zip archive handler. |
| `buf` | `@` | preallocated output buffer. |
| `bufsize` | `size_t` | output buffer size (in bytes). |

**LMX result type:** `native_ssize_t`.

```c
extern ZIP_EXPORT ssize_t zip_entry_noallocread ( struct zip_t * zip , void * buf , size_t bufsize )
```

**Result:** the return code - the number of bytes actually read on success.
Otherwise a negative number (< 0) on error (e.g. bufsize is not
large enough).

**Call shape [`zip_entry_noallocread`](../archive.lm2#L612):**

```lm2
archive\kuba_zip\zip_entry_noallocread(input_zip input_buf input_bufsize)
```

<details>
<summary>Details from the library documentation</summary>

note: ensure supplied output buffer is large enough.
zip_entry_size function (returns uncompressed size for the current
entry) can be handy to estimate how big buffer is needed.
For large entries, please take a look at zip_entry_extract function.

</details>

**C implementation:** [zip.c:2713](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-2713)

Source: [zip.h:436](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-436) · [LMX adapter: archive.lm2:600](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-600) · [zip.h:453](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-453) · [LMX adapter: archive.lm2:600](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-600)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [C source: zip.h:453 (kuba_zip: zip_entry_noallocread)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-453) · [LMX adapter: archive.lm2:600](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-600)


<a id="method-capi_365c13157eb57695"></a>
## `zip_entry_noallocreadwithoffset`

Extracts the part of the current zip entry into a memory buffer using no memory allocation for the buffer.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zip` | `@struct_zip_t` | zip archive handler. |
| `offset` | `size_t` | the offset of the entry (in bytes). |
| `size` | `size_t` | requested number of bytes (in bytes). |
| `buf` | `@` | preallocated output buffer. |

**LMX result type:** `native_ssize_t`.

```c
extern ZIP_EXPORT ssize_t zip_entry_noallocreadwithoffset ( struct zip_t * zip , size_t offset , size_t size , void * buf )
```

**Result:** the return code - the number of bytes actually read on success.
Otherwise a negative number (< 0) on error (e.g. offset is too
large).

**Call shape [`zip_entry_noallocreadwithoffset`](../archive.lm2#L701):**

```lm2
archive\kuba_zip\zip_entry_noallocreadwithoffset(input_zip input_offset input_size input_buf)
```

<details>
<summary>Details from the library documentation</summary>

note: the iterator api uses an allocation to create its state
note: each call will iterate from the start of the entry

</details>

**C implementation:** [zip.c:2758](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-2758)

Source: [zip.h:456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-456) · [LMX adapter: archive.lm2:687](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-687) · [zip.h:472](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-472) · [LMX adapter: archive.lm2:687](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-687)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [C source: zip.h:472 (kuba_zip: zip_entry_noallocreadwithoffset)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-472) · [LMX adapter: archive.lm2:687](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-687)


<a id="method-capi_6b944e7fb95e80e3"></a>
## `zip_entry_open`

Opens an entry by name in the zip archive.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zip` | `@struct_zip_t` | zip archive handler. |
| `entryname` | `const: @char` | an entry name in local dictionary. |

**LMX result type:** `int`.

```c
extern ZIP_EXPORT int zip_entry_open ( struct zip_t * zip , const char * entryname )
```

**Result:** the return code - 0 on success, negative number (< 0) on error.

**Upstream usage excerpt:**

```c
}

for (i = file_start; i < argc; i++) {
  const char *fname = argv[i];

  if (zip_entry_open(zip, fname) != 0) {
    fprintf(stderr, "Error: cannot create entry '%s'\n", fname);
    zip_close(zip);
    return 1;
  }
  if (zip_entry_fwrite(zip, fname) != 0) {
    fprintf(stderr, "Error: cannot write '%s'\n", fname);
    zip_entry_close(zip);
```

Specify files, archive name and operation as command arguments. Example license — MIT; bundled miniz retains MIT and Unlicense notices.

**Call shape [`zip_entry_open`](../archive.lm2#L550):**

```lm2
archive\kuba_zip\zip_entry_open(input_zip input_entryname)
```

<details>
<summary>Details from the library documentation</summary>

For zip archive opened in 'w' or 'a' mode the function will append
a new entry. In readonly mode the function tries to locate the entry
in global dictionary.

</details>

**C implementation:** [zip.c:2011](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-2011)

Source: [zip.h:238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-238) · [LMX adapter: archive.lm2:541](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-541) · [zip.h:250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-250) · [LMX adapter: archive.lm2:541](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-541) · [zipcli.c:116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fkuba_zip%2Fcmd%2Fzipcli.c&lang=en#line-116)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [C source: zip.h:250 (kuba_zip: zip_entry_open)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-250) · [LMX adapter: archive.lm2:541](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-541)


<a id="method-capi_2395e31527190e2f"></a>
## `zip_entry_openbyindex`

Opens a new entry by index in the zip archive.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zip` | `@struct_zip_t` | zip archive handler. |
| `index` | `size_t` | index in local dictionary. |

**LMX result type:** `int`.

```c
extern ZIP_EXPORT int zip_entry_openbyindex ( struct zip_t * zip , size_t index )
```

**Result:** the return code - 0 on success, negative number (< 0) on error.

**Upstream usage excerpt:**

```c
printf(" %-11s %-11s %-5s  %s\n", "Size", "Compressed", "CRC32", "Name");
printf(" %-11s %-11s %-5s  %s\n", "-----------", "-----------", "--------",
       "----");

for (i = 0; i < total; i++) {
  if (zip_entry_openbyindex(zip, (size_t)i) != 0)
    continue;

  const char *name = zip_entry_name(zip);
  if (!should_process(name, entries, nentries)) {
    zip_entry_close(zip);
    continue;
  }
```

Specify files, archive name and operation as command arguments. Example license — MIT; bundled miniz retains MIT and Unlicense notices.

**Call shape [`zip_entry_openbyindex`](../archive.lm2#L666):**

```lm2
archive\kuba_zip\zip_entry_openbyindex(input_zip input_index)
```

<details>
<summary>Details from the library documentation</summary>

This function is only valid if zip archive was opened in 'r' (readonly)
mode.

</details>

**C implementation:** [zip.c:2019](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-2019)

Source: [zip.h:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-267) · [LMX adapter: archive.lm2:657](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-657) · [zip.h:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-278) · [LMX adapter: archive.lm2:657](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-657) · [unzipcli.c:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fkuba_zip%2Fcmd%2Funzipcli.c&lang=en#line-138)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [C source: zip.h:278 (kuba_zip: zip_entry_openbyindex)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-278) · [LMX adapter: archive.lm2:657](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-657)


<a id="method-capi_b9101252565df1f9"></a>
## `zip_entry_opencasesensitive`

Opens an entry by name in the zip archive.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zip` | `@struct_zip_t` | zip archive handler. |
| `entryname` | `const: @char` | an entry name in local dictionary (case sensitive). |

**LMX result type:** `int`.

```c
extern ZIP_EXPORT int zip_entry_opencasesensitive ( struct zip_t * zip , const char * entryname )
```

**Result:** the return code - 0 on success, negative number (< 0) on error.

**Call shape [`zip_entry_opencasesensitive`](../archive.lm2#L558):**

```lm2
archive\kuba_zip\zip_entry_opencasesensitive(input_zip input_entryname)
```

<details>
<summary>Details from the library documentation</summary>

For zip archive opened in 'w' or 'a' mode the function will append
a new entry. In readonly mode the function tries to locate the entry
in global dictionary (case sensitive).

</details>

**C implementation:** [zip.c:2015](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-2015)

Source: [zip.h:252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-252) · [LMX adapter: archive.lm2:541](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-541) · [zip.h:264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-264) · [LMX adapter: archive.lm2:541](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-541)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [C source: zip.h:264 (kuba_zip: zip_entry_opencasesensitive)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-264) · [LMX adapter: archive.lm2:541](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-541)


<a id="method-capi_4f17861b68c605b4"></a>
## `zip_entry_read`

Extracts the current zip entry into output buffer.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zip` | `@struct_zip_t` | zip archive handler. |
| `buf` | `@@` | output buffer. |
| `bufsize` | `@size_t` | output buffer size (in bytes). |

**LMX result type:** `native_ssize_t`.

```c
extern ZIP_EXPORT ssize_t zip_entry_read ( struct zip_t * zip , void * * buf , size_t * bufsize )
```

**Result:** the return code - the number of bytes actually read on success.
Otherwise a negative number (< 0) on error.

**Upstream usage excerpt:**

```c
}

if (password) {
  void *buf = NULL;
  size_t bufsize = 0;
  ssize_t n = zip_entry_read(zip, &buf, &bufsize);
  if (n < 0) {
    fprintf(stderr, "  error: %s: %s\n", name, zip_strerror((int)n));
    zip_entry_close(zip);
    continue;
  }
  FILE *fp = fopen(fullpath, "wb");
  if (!fp) {
```

Specify files, archive name and operation as command arguments. Example license — MIT; bundled miniz retains MIT and Unlicense notices.

**Call shape [`zip_entry_read`](../archive.lm2#L629):**

```lm2
archive\kuba_zip\zip_entry_read(input_zip input_buf input_bufsize)
```

<details>
<summary>Details from the library documentation</summary>

The function allocates sufficient memory for a output buffer.

note: remember to release memory allocated for a output buffer.
for large entries, please take a look at zip_entry_extract function.

</details>

**C implementation:** [zip.c:2679](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-2679)

Source: [zip.h:418](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-418) · [LMX adapter: archive.lm2:617](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-617) · [zip.h:433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-433) · [LMX adapter: archive.lm2:617](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-617) · [unzipcli.c:235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fkuba_zip%2Fcmd%2Funzipcli.c&lang=en#line-235)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [C source: zip.h:433 (kuba_zip: zip_entry_read)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-433) · [LMX adapter: archive.lm2:617](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-617)


<a id="method-capi_f65ca532064869ff"></a>
## `zip_entry_size`

Returns the uncompressed size of the current zip entry. Alias for zip_entry_uncomp_size (for backward compatibility).

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zip` | `@struct_zip_t` | zip archive handler. |

**LMX result type:** `ulonglong`.

```c
extern ZIP_EXPORT unsigned long long zip_entry_size ( struct zip_t * zip )
```

**Result:** the uncompressed size in bytes.

**Upstream usage excerpt:**

```c
if (!should_process(name, entries, nentries)) {
  zip_entry_close(zip);
  continue;
}

unsigned long long uncomp = zip_entry_size(zip);
unsigned long long comp = zip_entry_comp_size(zip);
unsigned int crc = zip_entry_crc32(zip);
int isdir = zip_entry_isdir(zip);

size_human(uncomp, sbuf, sizeof(sbuf));
printf(" %11s", sbuf);
size_human(comp, sbuf, sizeof(sbuf));
```

Specify files, archive name and operation as command arguments. Example license — MIT; bundled miniz retains MIT and Unlicense notices.

**Call shape [`zip_entry_size`](../archive.lm2#L824):**

```lm2
archive\kuba_zip\zip_entry_size(input_zip)
```

**C implementation:** [zip.c:2381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-2381)

Source: [zip.h:334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-334) · [LMX adapter: archive.lm2:795](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-795) · [zip.h:342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-342) · [LMX adapter: archive.lm2:795](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-795) · [unzipcli.c:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fkuba_zip%2Fcmd%2Funzipcli.c&lang=en#line-147)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [C source: zip.h:342 (kuba_zip: zip_entry_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-342) · [LMX adapter: archive.lm2:795](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-795)


<a id="method-capi_229c88073ab9303c"></a>
## `zip_entry_uncomp_size`

Returns the uncompressed size of the current zip entry.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zip` | `@struct_zip_t` | zip archive handler. |

**LMX result type:** `ulonglong`.

```c
extern ZIP_EXPORT unsigned long long zip_entry_uncomp_size ( struct zip_t * zip )
```

**Result:** the uncompressed size in bytes.

**Call shape [`zip_entry_uncomp_size`](../archive.lm2#L831):**

```lm2
archive\kuba_zip\zip_entry_uncomp_size(input_zip)
```

**C implementation:** [zip.c:2385](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-2385)

Source: [zip.h:344](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-344) · [LMX adapter: archive.lm2:795](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-795) · [zip.h:351](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-351) · [LMX adapter: archive.lm2:795](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-795)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [C source: zip.h:351 (kuba_zip: zip_entry_uncomp_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-351) · [LMX adapter: archive.lm2:795](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-795)


<a id="method-capi_7a31ad0555924465"></a>
## `zip_entry_write`

Compresses an input buffer for the current zip entry.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zip` | `@struct_zip_t` | zip archive handler. |
| `buf` | `const: @` | input buffer. |
| `bufsize` | `size_t` | input buffer size (in bytes). |

**LMX result type:** `int`.

```c
extern ZIP_EXPORT int zip_entry_write ( struct zip_t * zip , const void * buf , size_t bufsize )
```

**Result:** the return code - 0 on success, negative number (< 0) on error.

**Call shape [`zip_entry_write`](../archive.lm2#L595):**

```lm2
archive\kuba_zip\zip_entry_write(input_zip input_buf input_bufsize)
```

**C implementation:** [zip.c:2407](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-2407)

Source: [zip.h:392](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-392) · [LMX adapter: archive.lm2:584](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-584) · [zip.h:401](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-401) · [LMX adapter: archive.lm2:584](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-584)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [C source: zip.h:401 (kuba_zip: zip_entry_write)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-401) · [LMX adapter: archive.lm2:584](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-584)

<a id="scenario-more_data_kuba_zip_entry"></a>
**Store a named file in ZIP**

Create a ZIP containing one notes.txt entry, then reopen it for reading. An entry name locates its content without extracting other files.

```lm3
include: "../bindings/archive.lm2"
include: "../bindings/standard.lm2"

KubaZipEntry:
    return: int
    run:
        @archive\kuba_zip\struct_zip_t: zipArchive := archive\zip_open("notes.zip", 6, 'w')
        [6]char: text
        Standard\memset(@text[0], 0, 6)
        Standard\assert(zipArchive != 0)
        Standard\assert(archive\zip_entry_open(zipArchive, "notes.txt") = 0)
        Standard\assert(archive\zip_entry_write(zipArchive, "hello", 5) = 0)
        Standard\assert(archive\zip_entry_close(zipArchive) = 0)
        archive\zip_close(zipArchive)
        zipArchive := archive\zip_open("notes.zip", 0, 'r')
        Standard\assert(zipArchive != 0 && archive\zip_entry_open(zipArchive, "notes.txt") = 0)
        Standard\assert(archive\zip_entry_size(zipArchive) = 5)
        Standard\assert(archive\zip_entry_noallocread(zipArchive, @text[0], 5) = 5 && Standard\strcmp(@text[0], "hello") = 0)
        Standard\assert(archive\zip_entry_close(zipArchive) = 0)
        archive\zip_close(zipArchive)
        Standard\assert(Standard\remove("notes.zip") = 0)
        Standard\puts("ZIP notes.txt: hello")
        return: 0
```

The entry contains five bytes and reads back as hello. Close the entry before the archive and remove the temporary ZIP after checking it.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_kuba_zip_entry.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_kuba_zip_entry.lm3&lang=en&ref=main#line-1)


<a id="method-capi_d77a201e748c0329"></a>
## `zip_extract`

Extracts a zip archive file into directory.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zipname` | `const: @char` | zip archive file. |
| `dir` | `const: @char` | output directory. |
| `on_extract_entry` | `zip_extract_on_extract_entry_callback` | on extract callback. |
| `arg` | `@` | opaque pointer. |

**LMX result type:** `int`.

```c
extern ZIP_EXPORT int zip_extract ( const char * zipname , const char * dir , int ( * on_extract_entry ) ( const char * filename , void * arg ) , void * arg )
```

**Result:** the return code - 0 on success, negative number (< 0) on error.

**Call shape [`zip_extract`](../archive.lm2#L323):**

```lm2
archive\kuba_zip\zip_extract(input_zipname input_dir input_on_extract_entry input_arg)
```

<details>
<summary>Details from the library documentation</summary>

If on_extract_entry is not NULL, the callback will be called after
successfully extracted each zip entry.
Returning a negative value from the callback will cause abort and return an
error. The last argument (void *arg) is optional, which you can use to pass
data to the on_extract_entry callback.

</details>

**C implementation:** [zip.c:3382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-3382)

Source: [zip.h:706](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-706) · [LMX adapter: archive.lm2:310](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-310) · [zip.h:722](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-722) · [LMX adapter: archive.lm2:310](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-310)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [C source: zip.h:722 (kuba_zip: zip_extract)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-722) · [LMX adapter: archive.lm2:310](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-310)


<a id="method-capi_530dcb56943e3feb"></a>
## `zip_is64`

Determines if the archive has a zip64 end of central directory headers.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zip` | `@struct_zip_t` | zip archive handler. |

**LMX result type:** `int`.

```c
extern ZIP_EXPORT int zip_is64 ( struct zip_t * zip )
```

**Result:** the return code - 1 (true), 0 (false), negative number (< 0) on
error.

**Call shape [`zip_is64`](../archive.lm2#L762):**

```lm2
archive\kuba_zip\zip_is64(input_zip)
```

**C implementation:** [zip.c:1708](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-1708)

Source: [zip.h:218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-218) · [LMX adapter: archive.lm2:734](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-734) · [zip.h:226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-226) · [LMX adapter: archive.lm2:734](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-734)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [C source: zip.h:226 (kuba_zip: zip_is64)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-226) · [LMX adapter: archive.lm2:734](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-734)


<a id="method-capi_9d75fc1847b88a41"></a>
## `zip_offset`

Returns the offset in the stream where the zip header is located.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zip` | `@struct_zip_t` | zip archive handler. |
| `offset` | `@uint64_t` | zip header offset. |

**LMX result type:** `int`.

```c
extern ZIP_EXPORT int zip_offset ( struct zip_t * zip , uint64_t * offset )
```

**Result:** the return code - 0 if successful, negative number (< 0) on error.

**Call shape [`zip_offset`](../archive.lm2#L652):**

```lm2
archive\kuba_zip\zip_offset(input_zip input_offset)
```

**C implementation:** [zip.c:1717](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-1717)

Source: [zip.h:228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-228) · [LMX adapter: archive.lm2:643](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-643) · [zip.h:236](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-236) · [LMX adapter: archive.lm2:643](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-643)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [C source: zip.h:236 (kuba_zip: zip_offset)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-236) · [LMX adapter: archive.lm2:643](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-643)


<a id="method-capi_04eb4cc70b84b6f0"></a>
## `zip_open`

Opens zip archive with compression level using the given mode.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zipname` | `const: @char` | zip archive file name. |
| `level` | `int` | compression level (0-9 are the standard zlib-style levels). |
| `mode` | `char` | file access mode. - 'r': opens a file for reading/extracting (the file must exists). - 'w': creates an empty file for writing. - 'a': appends to an existing archive. |

**LMX result type:** `@struct_zip_t`.

```c
extern ZIP_EXPORT struct zip_t * zip_open ( const char * zipname , int level , char mode )
```

**Result:** the zip archive handler or NULL on error

**Upstream usage excerpt:**

```c
char **entry_filters = (nentries > 0) ? &argv[entry_start] : NULL;

if (password) {
  zip = zip_open_with_password(archive, 0, 'r', password);
} else {
  zip = zip_open(archive, 0, 'r');
}
if (!zip) {
  fprintf(stderr, "Error: cannot open '%s'\n", archive);
  return 1;
}

printf("Archive:  %s\n", archive);
```

Specify files, archive name and operation as command arguments. Example license — MIT; bundled miniz retains MIT and Unlicense notices.

**Call shape [`zip_open`](../archive.lm2#L340):**

```lm2
archive\kuba_zip\zip_open(input_zipname input_level input_mode)
```

**C implementation:** [zip.c:1482](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-1482)

Source: [zip.h:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-147) · [LMX adapter: archive.lm2:328](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-328) · [zip.h:159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-159) · [LMX adapter: archive.lm2:328](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-328) · [unzipcli.c:336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fkuba_zip%2Fcmd%2Funzipcli.c&lang=en#line-336)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [C source: zip.h:159 (kuba_zip: zip_open)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-159) · [LMX adapter: archive.lm2:328](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-328)


<a id="method-capi_91cecfc8b91873e3"></a>
## `zip_open_with_password`

Opens zip archive with a password for encryption/decryption using Traditional PKWARE Encryption.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zipname` | `const: @char` | zip archive file name. |
| `level` | `int` | compression level (0-9 are the standard zlib-style levels). |
| `mode` | `char` | file access mode ('r', 'w', 'a'). |
| `password` | `const: @char` | the password for encryption (write) or decryption (read). Pass NULL for no encryption. |

**LMX result type:** `@struct_zip_t`.

```c
extern ZIP_EXPORT struct zip_t * zip_open_with_password ( const char * zipname , int level , char mode , const char * password )
```

**Result:** the zip archive handler or NULL on error

**Upstream usage excerpt:**

```c
int entry_start = positional_start + 1;
int nentries = argc - entry_start;
char **entry_filters = (nentries > 0) ? &argv[entry_start] : NULL;

if (password) {
  zip = zip_open_with_password(archive, 0, 'r', password);
} else {
  zip = zip_open(archive, 0, 'r');
}
if (!zip) {
  fprintf(stderr, "Error: cannot open '%s'\n", archive);
  return 1;
}
```

Specify files, archive name and operation as command arguments. Example license — MIT; bundled miniz retains MIT and Unlicense notices.

**Call shape [`zip_open_with_password`](../archive.lm2#L359):**

```lm2
archive\kuba_zip\zip_open_with_password(input_zipname input_level input_mode input_password)
```

**C implementation:** [zip.c:1587](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-1587)

Source: [zip.h:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-179) · [LMX adapter: archive.lm2:345](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-345) · [zip.h:191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-191) · [LMX adapter: archive.lm2:345](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-345) · [unzipcli.c:334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fkuba_zip%2Fcmd%2Funzipcli.c&lang=en#line-334)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [C source: zip.h:191 (kuba_zip: zip_open_with_password)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-191) · [LMX adapter: archive.lm2:345](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-345)


<a id="method-capi_4c9bd5bcf68436db"></a>
## `zip_open_with_password_and_error`

Opens zip archive with a password, additionally returning an error code.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zipname` | `const: @char` | zip archive file name. |
| `level` | `int` | compression level (0-9 are the standard zlib-style levels). |
| `mode` | `char` | file access mode ('r', 'w', 'a'). |
| `password` | `const: @char` | the password for encryption (write) or decryption (read). Pass NULL for no encryption. |
| `errnum` | `@int` | 0 on success, negative number (< 0) on error. |

**LMX result type:** `@struct_zip_t`.

```c
extern ZIP_EXPORT struct zip_t * zip_open_with_password_and_error ( const char * zipname , int level , char mode , const char * password , int * errnum )
```

**Result:** the zip archive handler or NULL on error

**Upstream usage excerpt:**

```c
  usage(argv[0]);
  return 1;
}

if (password) {
  zip = zip_open_with_password_and_error(outname, level, mode, password,
                                         &errnum);
} else {
  zip = zip_openwitherror(outname, level, mode, &errnum);
}
if (!zip) {
  fprintf(stderr, "Error: cannot open '%s': %s\n", outname,
          zip_strerror(errnum));
```

Specify files, archive name and operation as command arguments. Example license — MIT; bundled miniz retains MIT and Unlicense notices.

**Call shape [`zip_open_with_password_and_error`](../archive.lm2#L380):**

```lm2
archive\kuba_zip\zip_open_with_password_and_error(input_zipname input_level input_mode input_password input_errnum)
```

**C implementation:** [zip.c:1594](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-1594)

Source: [zip.h:195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-195) · [LMX adapter: archive.lm2:364](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-364) · [zip.h:208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-208) · [LMX adapter: archive.lm2:364](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-364) · [zipcli.c:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fkuba_zip%2Fcmd%2Fzipcli.c&lang=en#line-102)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [C source: zip.h:208 (kuba_zip: zip_open_with_password_and_error)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-208) · [LMX adapter: archive.lm2:364](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-364)


<a id="method-capi_91d8527519970d95"></a>
## `zip_openwitherror`

Opens zip archive with compression level using the given mode. The function additionally returns @param errnum -

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zipname` | `const: @char` | zip archive file name. |
| `level` | `int` | compression level (0-9 are the standard zlib-style levels). |
| `mode` | `char` | file access mode. - 'r': opens a file for reading/extracting (the file must exists). - 'w': creates an empty file for writing. - 'a': appends to an existing archive. |
| `errnum` | `@int` | 0 on success, negative number (< 0) on error. |

**LMX result type:** `@struct_zip_t`.

```c
extern ZIP_EXPORT struct zip_t * zip_openwitherror ( const char * zipname , int level , char mode , int * errnum )
```

**Result:** the zip archive handler or NULL on error

**Upstream usage excerpt:**

```c

if (password) {
  zip = zip_open_with_password_and_error(outname, level, mode, password,
                                         &errnum);
} else {
  zip = zip_openwitherror(outname, level, mode, &errnum);
}
if (!zip) {
  fprintf(stderr, "Error: cannot open '%s': %s\n", outname,
          zip_strerror(errnum));
  return 1;
}

```

Specify files, archive name and operation as command arguments. Example license — MIT; bundled miniz retains MIT and Unlicense notices.

**Call shape [`zip_openwitherror`](../archive.lm2#L399):**

```lm2
archive\kuba_zip\zip_openwitherror(input_zipname input_level input_mode input_errnum)
```

**C implementation:** [zip.c:1487](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-1487)

Source: [zip.h:162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-162) · [LMX adapter: archive.lm2:385](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-385) · [zip.h:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-177) · [LMX adapter: archive.lm2:385](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-385) · [zipcli.c:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fkuba_zip%2Fcmd%2Fzipcli.c&lang=en#line-105)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [C source: zip.h:177 (kuba_zip: zip_openwitherror)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-177) · [LMX adapter: archive.lm2:385](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-385)


<a id="method-capi_852d4628b1e51572"></a>
## `zip_stream_close`

Close zip archive releases resources.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zip` | `@struct_zip_t` | zip archive handler. |

```c
extern ZIP_EXPORT void zip_stream_close ( struct zip_t * zip )
```

**Native result:** `void`.

**Call shape [`zip_stream_close`](../archive.lm2#L852):**

```lm2
archive\kuba_zip\zip_stream_close(input_zip)
```

**C implementation:** [zip.c:3207](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-3207)

Source: [zip.h:636](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-636) · [LMX adapter: archive.lm2:835](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-835) · [zip.h:643](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-643) · [LMX adapter: archive.lm2:835](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-835)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [C source: zip.h:643 (kuba_zip: zip_stream_close)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-643) · [LMX adapter: archive.lm2:835](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-835)


<a id="method-capi_3e8e7542a5e49038"></a>
## `zip_stream_copy`

Copy zip archive stream output buffer.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zip` | `@struct_zip_t` | zip archive handler. |
| `buf` | `@@` | output buffer. User should free buf. |
| `bufsize` | `@size_t` | output buffer size (in bytes). |

**LMX result type:** `native_ssize_t`.

```c
extern ZIP_EXPORT ssize_t zip_stream_copy ( struct zip_t * zip , void * * buf , size_t * bufsize )
```

**Result:** copy size

**Call shape [`zip_stream_copy`](../archive.lm2#L638):**

```lm2
archive\kuba_zip\zip_stream_copy(input_zip input_buf input_bufsize)
```

**C implementation:** [zip.c:3176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-3176)

Source: [zip.h:624](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-624) · [LMX adapter: archive.lm2:617](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-617) · [zip.h:633](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-633) · [LMX adapter: archive.lm2:617](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-617)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [C source: zip.h:633 (kuba_zip: zip_stream_copy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-633) · [LMX adapter: archive.lm2:617](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-617)


<a id="method-capi_4fa962875eff8aa2"></a>
## `zip_stream_extract`

Extracts a zip archive stream into directory.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `const: @char` | zip archive stream. |
| `size` | `size_t` | stream size. |
| `dir` | `const: @char` | output directory. |
| `on_extract` | `zip_stream_extract_on_extract_callback` | on extract callback. |
| `arg` | `@` | opaque pointer. |

**LMX result type:** `int`.

```c
extern ZIP_EXPORT int zip_stream_extract ( const char * stream , size_t size , const char * dir , int ( * on_extract ) ( const char * filename , void * arg ) , void * arg )
```

**Result:** the return code - 0 on success, negative number (< 0) on error.

**Call shape [`zip_stream_extract`](../archive.lm2#L419):**

```lm2
archive\kuba_zip\zip_stream_extract(input_stream input_size input_dir input_on_extract input_arg)
```

<details>
<summary>Details from the library documentation</summary>

If on_extract is not NULL, the callback will be called after
successfully extracted each zip entry.
Returning a negative value from the callback will cause abort and return an
error. The last argument (void *arg) is optional, which you can use to pass
data to the on_extract callback.

</details>

**C implementation:** [zip.c:3039](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-3039)

Source: [zip.h:545](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-545) · [LMX adapter: archive.lm2:404](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-404) · [zip.h:563](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-563) · [LMX adapter: archive.lm2:404](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-404)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [C source: zip.h:563 (kuba_zip: zip_stream_extract)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-563) · [LMX adapter: archive.lm2:404](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-404)


<a id="method-capi_6cf5f7a2e65c7a2d"></a>
## `zip_stream_open`

Opens zip archive stream into memory.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `const: @char` | zip archive stream. |
| `size` | `size_t` | stream size. |
| `level` | `int` | compression level (0-9 are the standard zlib-style levels). |
| `mode` | `char` | file access mode. - 'r': opens a file for reading/extracting (the file must exists). - 'w': creates an empty file for writing. - 'd': deletes entries from an existing archive. The caller retains ownership of the stream buffer. Use zip_stream_copy() to obtain the modified archive. |

**LMX result type:** `@struct_zip_t`.

```c
extern ZIP_EXPORT struct zip_t * zip_stream_open ( const char * stream , size_t size , int level , char mode )
```

**Result:** the zip archive handler or NULL on error

**Call shape [`zip_stream_open`](../archive.lm2#L439):**

```lm2
archive\kuba_zip\zip_stream_open(input_stream input_size input_level input_mode)
```

**C implementation:** [zip.c:3059](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-3059)

Source: [zip.h:569](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-569) · [LMX adapter: archive.lm2:424](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-424) · [zip.h:584](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-584) · [LMX adapter: archive.lm2:424](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-424)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [C source: zip.h:584 (kuba_zip: zip_stream_open)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-584) · [LMX adapter: archive.lm2:424](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-424)


<a id="method-capi_f55c5dab39ed07d4"></a>
## `zip_stream_open_with_password`

Opens zip archive stream into memory with a password.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `const: @char` | zip archive stream. |
| `size` | `size_t` | stream size. |
| `level` | `int` | compression level (0-9 are the standard zlib-style levels). |
| `mode` | `char` | file access mode ('r', 'w', 'd'). |
| `password` | `const: @char` | the password for encryption/decryption. Pass NULL for none. |

**LMX result type:** `@struct_zip_t`.

```c
extern ZIP_EXPORT struct zip_t * zip_stream_open_with_password ( const char * stream , size_t size , int level , char mode , const char * password )
```

**Result:** the zip archive handler or NULL on error

**Call shape [`zip_stream_open_with_password`](../archive.lm2#L459):**

```lm2
archive\kuba_zip\zip_stream_open_with_password(input_stream input_size input_level input_mode input_password)
```

**C implementation:** [zip.c:3065](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-3065)

Source: [zip.h:587](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-587) · [LMX adapter: archive.lm2:444](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-444) · [zip.h:599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-599) · [LMX adapter: archive.lm2:444](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-444)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [C source: zip.h:599 (kuba_zip: zip_stream_open_with_password)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-599) · [LMX adapter: archive.lm2:444](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-444)


<a id="method-capi_954666ac4401e4b1"></a>
## `zip_stream_openwitherror`

Opens zip archive stream into memory. The function additionally returns @param errnum -

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `const: @char` | zip archive stream. |
| `size` | `size_t` | stream size.* |
| `level` | `int` | compression level (0-9 are the standard zlib-style levels). |
| `mode` | `char` | file access mode. - 'r': opens a file for reading/extracting (the file must exists). - 'w': creates an empty file for writing. - 'd': deletes entries from an existing archive. The caller retains ownership of the stream buffer. Use zip_stream_copy() to obtain the modified archive. |
| `errnum` | `@int` | 0 on success, negative number (< 0) on error. |

**LMX result type:** `@struct_zip_t`.

```c
extern ZIP_EXPORT struct zip_t * zip_stream_openwitherror ( const char * stream , size_t size , int level , char mode , int * errnum )
```

**Result:** the zip archive handler or NULL on error

**Call shape [`zip_stream_openwitherror`](../archive.lm2#L481):**

```lm2
archive\kuba_zip\zip_stream_openwitherror(input_stream input_size input_level input_mode input_errnum)
```

**C implementation:** [zip.c:3077](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-3077)

Source: [zip.h:602](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-602) · [LMX adapter: archive.lm2:464](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-464) · [zip.h:619](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-619) · [LMX adapter: archive.lm2:464](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-464)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [C source: zip.h:619 (kuba_zip: zip_stream_openwitherror)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-619) · [LMX adapter: archive.lm2:464](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-464)


<a id="method-capi_28d1d364fc475166"></a>
## `zip_strerror`

Looks up the error message string corresponding to an error number.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `errnum` | `int` | error number |

**LMX result type:** `const: @char`.

```c
extern ZIP_EXPORT const char * zip_strerror ( int errnum )
```

**Result:** error message string corresponding to errnum or NULL if error is
not found.

**Upstream usage excerpt:**

```c
} else {
  zip = zip_openwitherror(outname, level, mode, &errnum);
}
if (!zip) {
  fprintf(stderr, "Error: cannot open '%s': %s\n", outname,
          zip_strerror(errnum));
  return 1;
}

for (i = file_start; i < argc; i++) {
  const char *fname = argv[i];

  if (zip_entry_open(zip, fname) != 0) {
```

Specify files, archive name and operation as command arguments. Example license — MIT; bundled miniz retains MIT and Unlicense notices.

**Call shape [`zip_strerror`](../archive.lm2#L289):**

```lm2
archive\kuba_zip\zip_strerror(input_errnum)
```

**C implementation:** [zip.c:355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-355)

Source: [zip.h:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-131) · [LMX adapter: archive.lm2:282](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-282) · [zip.h:137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-137) · [LMX adapter: archive.lm2:282](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-282) · [zipcli.c:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fkuba_zip%2Fcmd%2Fzipcli.c&lang=en#line-109)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [C source: zip.h:137 (kuba_zip: zip_strerror)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=en#line-137) · [LMX adapter: archive.lm2:282](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-282)
