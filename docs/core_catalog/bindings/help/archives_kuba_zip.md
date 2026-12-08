# archives:kuba_zip — method reference

Pinned source version: `v0.3.15+miniz.3.1.2`. License: MIT; bundled miniz retains MIT and Unlicense notices.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

<a id="method-capi_8ac385023df4bdf0"></a>
## `zip_close`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zip` | `@struct_zip_t` | zip archive handler. |

```c
extern ZIP_EXPORT void zip_close ( struct zip_t * zip )
```

Closes the zip archive, releases resources - always finalize.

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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT; bundled miniz retains MIT and Unlicense notices. Execution: NOT_RUN. Source prerequisites: Имена файлов/архива и режим CLI задаются аргументами.

**Call shape [`zip_close`](../archive.lm2#L830):**

```lm2
archive\kuba_zip\zip_close(input_zip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zip.c:1685](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-1685)

Source: [zip.h:211](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L211) · [zip.h:216](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L216) · [zipcli.c:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/kuba_zip/cmd/zipcli.c#L118)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: kuba_zip: zip_close](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L216)


<a id="method-capi_cd79a07b71af3108"></a>
## `zip_create`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zipname` | `const_char_ptr` | zip archive file. |
| `filenames` | `const_char_ptr_array_parameter` | input files. |
| `len` | `size_t` | : number of input files. |

**LMX result type:** `int`.

```c
extern ZIP_EXPORT int zip_create ( const char * zipname , const char * filenames [ ] , size_t len )
```

Creates a new archive and puts files into a single zip archive.

**Result:** the return code - 0 on success, negative number (< 0) on error.

**Call shape [`zip_create`](../archive.lm2#L295):**

```lm2
archive\kuba_zip\zip_create(input_zipname input_filenames input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zip.c:3333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-3333)

Source: [zip.h:690](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L690) · [zip.h:699](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L699)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: kuba_zip: zip_create](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L699)


<a id="method-capi_51d14c89a1023d41"></a>
## `zip_cstream_close`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zip` | `@struct_zip_t` | zip archive handler. |

```c
extern ZIP_EXPORT void zip_cstream_close ( struct zip_t * zip )
```

Closes the zip archive, releases resources - always finalize. This function is an alias for zip_close function.

**Native result:** `void`.

**Call shape [`zip_cstream_close`](../archive.lm2#L836):**

```lm2
archive\kuba_zip\zip_cstream_close(input_zip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zip.c:3327](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-3327)

Source: [zip.h:680](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L680) · [zip.h:686](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L686)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: kuba_zip: zip_cstream_close](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L686)


<a id="method-capi_605708a1f79615e9"></a>
## `zip_cstream_open`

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

Opens zip archive from existing FILE stream with compression level using the given mode. The stream will not be closed when calling zip_close.

**Result:** the zip archive handler or NULL on error

**Call shape [`zip_cstream_open`](../archive.lm2#L490):**

```lm2
archive\kuba_zip\zip_cstream_open(input_stream input_level input_mode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zip.c:3232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-3232)

Source: [zip.h:645](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L645) · [zip.h:659](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L659)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: kuba_zip: zip_cstream_open](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L659)


<a id="method-capi_e02077be556131c7"></a>
## `zip_cstream_openwitherror`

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

Opens zip archive from existing FILE stream with compression level using the given mode. The function additionally returns @param errnum - The stream will not be closed when calling zip_close.

**Result:** the zip archive handler or NULL on error

**Call shape [`zip_cstream_openwitherror`](../archive.lm2#L510):**

```lm2
archive\kuba_zip\zip_cstream_openwitherror(input_stream input_level input_mode input_errnum)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zip.c:3237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-3237)

Source: [zip.h:662](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L662) · [zip.h:678](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L678)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: kuba_zip: zip_cstream_openwitherror](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L678)


<a id="method-capi_58c22a1bf46c20dd"></a>
## `zip_entries_delete`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zip` | `@struct_zip_t` | zip archive handler. |
| `entries` | `char_ptr_const_array_parameter` | array of zip archive entries to be deleted. |
| `len` | `size_t` | the number of entries to be deleted. |

**LMX result type:** `native_ssize_t`.

```c
extern ZIP_EXPORT ssize_t zip_entries_delete ( struct zip_t * zip , char * const entries [ ] , size_t len )
```

Deletes zip archive entries.

**Result:** the number of deleted entries, or negative number (< 0) on error.

**Call shape [`zip_entries_delete`](../archive.lm2#L526):**

```lm2
archive\kuba_zip\zip_entries_delete(input_zip input_entries input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zip.c:2958](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-2958)

Source: [zip.h:518](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L518) · [zip.h:526](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L526)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: kuba_zip: zip_entries_delete](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L526)


<a id="method-capi_7310ee83d2f9a8a6"></a>
## `zip_entries_deletebyindex`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zip` | `@struct_zip_t` | zip archive handler. |
| `entries` | `size_t_array_parameter` | array of zip archive entries indices to be deleted. |
| `len` | `size_t` | the number of entries to be deleted. |

**LMX result type:** `native_ssize_t`.

```c
extern ZIP_EXPORT ssize_t zip_entries_deletebyindex ( struct zip_t * zip , size_t entries [ ] , size_t len )
```

Deletes zip archive entries.

**Result:** the number of deleted entries, or negative number (< 0) on error.

**Call shape [`zip_entries_deletebyindex`](../archive.lm2#L672):**

```lm2
archive\kuba_zip\zip_entries_deletebyindex(input_zip input_entries input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zip.c:2996](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-2996)

Source: [zip.h:529](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L529) · [zip.h:537](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L537)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: kuba_zip: zip_entries_deletebyindex](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L537)


<a id="method-capi_cafd60720e1ee524"></a>
## `zip_entries_total`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zip` | `@struct_zip_t` | zip archive handler. |

**LMX result type:** `native_ssize_t`.

```c
extern ZIP_EXPORT ssize_t zip_entries_total ( struct zip_t * zip )
```

Returns the number of all entries (files and directories) in the zip archive.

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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT; bundled miniz retains MIT and Unlicense notices. Execution: NOT_RUN. Source prerequisites: Имена файлов/архива и режим CLI задаются аргументами.

**Call shape [`zip_entries_total`](../archive.lm2#L763):**

```lm2
archive\kuba_zip\zip_entries_total(input_zip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zip.c:2947](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-2947)

Source: [zip.h:505](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L505) · [zip.h:514](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L514) · [unzipcli.c:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/kuba_zip/cmd/unzipcli.c#L127)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: kuba_zip: zip_entries_total](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L514)


<a id="method-capi_a9d9a36d16d6e7df"></a>
## `zip_entry_close`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zip` | `@struct_zip_t` | zip archive handler. |

**LMX result type:** `int`.

```c
extern ZIP_EXPORT int zip_entry_close ( struct zip_t * zip )
```

Closes a zip entry, flushes buffer and releases resources.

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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT; bundled miniz retains MIT and Unlicense notices. Execution: NOT_RUN. Source prerequisites: Имена файлов/архива и режим CLI задаются аргументами.

**Call shape [`zip_entry_close`](../archive.lm2#L731):**

```lm2
archive\kuba_zip\zip_entry_close(input_zip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zip.c:2098](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-2098)

Source: [zip.h:280](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L280) · [zip.h:287](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L287) · [zipcli.c:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/kuba_zip/cmd/zipcli.c#L123)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: kuba_zip: zip_entry_close](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L287)


<a id="method-capi_00c60ebb8e58b467"></a>
## `zip_entry_comp_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zip` | `@struct_zip_t` | zip archive handler. |

**LMX result type:** `ulonglong`.

```c
extern ZIP_EXPORT unsigned long long zip_entry_comp_size ( struct zip_t * zip )
```

Returns the compressed size of the current zip entry.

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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT; bundled miniz retains MIT and Unlicense notices. Execution: NOT_RUN. Source prerequisites: Имена файлов/архива и режим CLI задаются аргументами.

**Call shape [`zip_entry_comp_size`](../archive.lm2#L792):**

```lm2
archive\kuba_zip\zip_entry_comp_size(input_zip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zip.c:2389](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-2389)

Source: [zip.h:353](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L353) · [zip.h:360](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L360) · [unzipcli.c:148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/kuba_zip/cmd/unzipcli.c#L148)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: kuba_zip: zip_entry_comp_size](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L360)


<a id="method-capi_f38e3feb24123668"></a>
## `zip_entry_crc32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zip` | `@struct_zip_t` | zip archive handler. |

**LMX result type:** `uint`.

```c
extern ZIP_EXPORT unsigned int zip_entry_crc32 ( struct zip_t * zip )
```

Returns CRC-32 checksum of the current zip entry.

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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT; bundled miniz retains MIT and Unlicense notices. Execution: NOT_RUN. Source prerequisites: Имена файлов/архива и режим CLI задаются аргументами.

**Call shape [`zip_entry_crc32`](../archive.lm2#L781):**

```lm2
archive\kuba_zip\zip_entry_crc32(input_zip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zip.c:2393](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-2393)

Source: [zip.h:362](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L362) · [zip.h:369](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L369) · [unzipcli.c:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/kuba_zip/cmd/unzipcli.c#L149)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: kuba_zip: zip_entry_crc32](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L369)


<a id="method-capi_2beb7545f08ce267"></a>
## `zip_entry_dir_offset`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zip` | `@struct_zip_t` | zip archive handler. |

**LMX result type:** `ulonglong`.

```c
extern ZIP_EXPORT unsigned long long zip_entry_dir_offset ( struct zip_t * zip )
```

Returns byte offset of the current zip entry in the archive's central directory.

**Result:** the offset in bytes.

**Call shape [`zip_entry_dir_offset`](../archive.lm2#L799):**

```lm2
archive\kuba_zip\zip_entry_dir_offset(input_zip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zip.c:2397](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-2397)

Source: [zip.h:371](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L371) · [zip.h:379](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L379)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: kuba_zip: zip_entry_dir_offset](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L379)


<a id="method-capi_2c6db1713f7cb10c"></a>
## `zip_entry_extract`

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

Extracts the current zip entry using a callback function (on_extract).

**Result:** the return code - 0 on success, negative number (< 0) on error.

**Call shape [`zip_entry_extract`](../archive.lm2#L708):**

```lm2
archive\kuba_zip\zip_entry_extract(input_zip input_on_extract input_arg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zip.c:2906](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-2906)

Source: [zip.h:487](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L487) · [zip.h:498](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L498)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: kuba_zip: zip_entry_extract](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L498)


<a id="method-capi_a5c7a6280c53f37b"></a>
## `zip_entry_fread`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zip` | `@struct_zip_t` | zip archive handler. |
| `filename` | `const_char_ptr` | output file. |

**LMX result type:** `int`.

```c
extern ZIP_EXPORT int zip_entry_fread ( struct zip_t * zip , const char * filename )
```

Extracts the current zip entry into output file.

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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT; bundled miniz retains MIT and Unlicense notices. Execution: NOT_RUN. Source prerequisites: Имена файлов/архива и режим CLI задаются аргументами.

**Call shape [`zip_entry_fread`](../archive.lm2#L561):**

```lm2
archive\kuba_zip\zip_entry_fread(input_zip input_filename)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zip.c:2837](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-2837)

Source: [zip.h:477](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L477) · [zip.h:485](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L485) · [unzipcli.c:252](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/kuba_zip/cmd/unzipcli.c#L252)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: kuba_zip: zip_entry_fread](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L485)


<a id="method-capi_53802a76bc6d0a84"></a>
## `zip_entry_fwrite`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zip` | `@struct_zip_t` | zip archive handler. |
| `filename` | `const_char_ptr` | input file. |

**LMX result type:** `int`.

```c
extern ZIP_EXPORT int zip_entry_fwrite ( struct zip_t * zip , const char * filename )
```

Compresses a file for the current zip entry.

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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT; bundled miniz retains MIT and Unlicense notices. Execution: NOT_RUN. Source prerequisites: Имена файлов/архива и режим CLI задаются аргументами.

**Call shape [`zip_entry_fwrite`](../archive.lm2#L569):**

```lm2
archive\kuba_zip\zip_entry_fwrite(input_zip input_filename)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zip.c:2461](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-2461)

Source: [zip.h:404](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L404) · [zip.h:412](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L412) · [zipcli.c:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/kuba_zip/cmd/zipcli.c#L121)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: kuba_zip: zip_entry_fwrite](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L412)


<a id="method-capi_2e8ec1f70a1f0c9b"></a>
## `zip_entry_header_offset`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zip` | `@struct_zip_t` | zip archive handler. |

**LMX result type:** `ulonglong`.

```c
extern ZIP_EXPORT unsigned long long zip_entry_header_offset ( struct zip_t * zip )
```

Returns the current zip entry's local header file offset in bytes.

**Result:** the entry's local header file offset in bytes.

**Call shape [`zip_entry_header_offset`](../archive.lm2#L806):**

```lm2
archive\kuba_zip\zip_entry_header_offset(input_zip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zip.c:2401](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-2401)

Source: [zip.h:381](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L381) · [zip.h:388](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L388)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: kuba_zip: zip_entry_header_offset](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L388)


<a id="method-capi_a6c3caf17c7afbd3"></a>
## `zip_entry_index`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zip` | `@struct_zip_t` | zip archive handler. |

**LMX result type:** `native_ssize_t`.

```c
extern ZIP_EXPORT ssize_t zip_entry_index ( struct zip_t * zip )
```

Returns an index of the current zip entry.

**Result:** the index on success, negative number (< 0) on error.

**Call shape [`zip_entry_index`](../archive.lm2#L770):**

```lm2
archive\kuba_zip\zip_entry_index(input_zip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zip.c:2334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-2334)

Source: [zip.h:305](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L305) · [zip.h:312](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L312)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: kuba_zip: zip_entry_index](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L312)


<a id="method-capi_912de4f45cdab70e"></a>
## `zip_entry_isdir`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zip` | `@struct_zip_t` | zip archive handler. |

**LMX result type:** `int`.

```c
extern ZIP_EXPORT int zip_entry_isdir ( struct zip_t * zip )
```

Determines if the current zip entry is a directory entry.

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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT; bundled miniz retains MIT and Unlicense notices. Execution: NOT_RUN. Source prerequisites: Имена файлов/архива и режим CLI задаются аргументами.

**Call shape [`zip_entry_isdir`](../archive.lm2#L738):**

```lm2
archive\kuba_zip\zip_entry_isdir(input_zip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zip.c:2343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-2343)

Source: [zip.h:314](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L314) · [zip.h:322](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L322) · [unzipcli.c:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/kuba_zip/cmd/unzipcli.c#L150)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: kuba_zip: zip_entry_isdir](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L322)


<a id="method-capi_24fc15f4a09683db"></a>
## `zip_entry_issymlink`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zip` | `@struct_zip_t` | zip archive handler. |

**LMX result type:** `int`.

```c
extern ZIP_EXPORT int zip_entry_issymlink ( struct zip_t * zip )
```

Determines if the current zip entry is a symlink.

**Result:** the return code - 1 (true), 0 (false), negative number (< 0) on
error.

**Call shape [`zip_entry_issymlink`](../archive.lm2#L745):**

```lm2
archive\kuba_zip\zip_entry_issymlink(input_zip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zip.c:2366](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-2366)

Source: [zip.h:324](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L324) · [zip.h:332](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L332)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: kuba_zip: zip_entry_issymlink](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L332)


<a id="method-capi_3b5826a9745bb4f1"></a>
## `zip_entry_name`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zip` | `@struct_zip_t` | : zip archive handler. |

**LMX result type:** `const_char_ptr`.

```c
extern ZIP_EXPORT const char * zip_entry_name ( struct zip_t * zip )
```

Returns a local name of the current zip entry.

The main difference between user's entry name and local entry name
is optional relative path.
Following .ZIP File Format Specification - the path stored MUST not contain
a drive or device letter, or a leading slash.
All slashes MUST be forward slashes '/' as opposed to backwards slashes '\'
for compatibility with Amiga and UNIX file systems etc.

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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT; bundled miniz retains MIT and Unlicense notices. Execution: NOT_RUN. Source prerequisites: Имена файлов/архива и режим CLI задаются аргументами.

**Call shape [`zip_entry_name`](../archive.lm2#L720):**

```lm2
archive\kuba_zip\zip_entry_name(input_zip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zip.c:2326](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-2326)

Source: [zip.h:289](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L289) · [zip.h:303](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L303) · [unzipcli.c:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/kuba_zip/cmd/unzipcli.c#L141)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: kuba_zip: zip_entry_name](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L303)


<a id="method-capi_2f6646e260c16e97"></a>
## `zip_entry_noallocread`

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

Extracts the current zip entry into a memory buffer using no memory allocation.

**Result:** the return code - the number of bytes actually read on success.
Otherwise a negative number (< 0) on error (e.g. bufsize is not
large enough).

note: ensure supplied output buffer is large enough.
zip_entry_size function (returns uncompressed size for the current
entry) can be handy to estimate how big buffer is needed.
For large entries, please take a look at zip_entry_extract function.

**Call shape [`zip_entry_noallocread`](../archive.lm2#L602):**

```lm2
archive\kuba_zip\zip_entry_noallocread(input_zip input_buf input_bufsize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zip.c:2713](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-2713)

Source: [zip.h:436](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L436) · [zip.h:453](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L453)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: kuba_zip: zip_entry_noallocread](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L453)


<a id="method-capi_365c13157eb57695"></a>
## `zip_entry_noallocreadwithoffset`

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

Extracts the part of the current zip entry into a memory buffer using no memory allocation for the buffer.

**Result:** the return code - the number of bytes actually read on success.
Otherwise a negative number (< 0) on error (e.g. offset is too
large).

note: the iterator api uses an allocation to create its state
note: each call will iterate from the start of the entry

**Call shape [`zip_entry_noallocreadwithoffset`](../archive.lm2#L691):**

```lm2
archive\kuba_zip\zip_entry_noallocreadwithoffset(input_zip input_offset input_size input_buf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zip.c:2758](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-2758)

Source: [zip.h:456](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L456) · [zip.h:472](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L472)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: kuba_zip: zip_entry_noallocreadwithoffset](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L472)


<a id="method-capi_6b944e7fb95e80e3"></a>
## `zip_entry_open`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zip` | `@struct_zip_t` | zip archive handler. |
| `entryname` | `const_char_ptr` | an entry name in local dictionary. |

**LMX result type:** `int`.

```c
extern ZIP_EXPORT int zip_entry_open ( struct zip_t * zip , const char * entryname )
```

Opens an entry by name in the zip archive.

For zip archive opened in 'w' or 'a' mode the function will append
a new entry. In readonly mode the function tries to locate the entry
in global dictionary.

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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT; bundled miniz retains MIT and Unlicense notices. Execution: NOT_RUN. Source prerequisites: Имена файлов/архива и режим CLI задаются аргументами.

**Call shape [`zip_entry_open`](../archive.lm2#L540):**

```lm2
archive\kuba_zip\zip_entry_open(input_zip input_entryname)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zip.c:2011](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-2011)

Source: [zip.h:238](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L238) · [zip.h:250](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L250) · [zipcli.c:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/kuba_zip/cmd/zipcli.c#L116)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: kuba_zip: zip_entry_open](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L250)


<a id="method-capi_2395e31527190e2f"></a>
## `zip_entry_openbyindex`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zip` | `@struct_zip_t` | zip archive handler. |
| `index` | `size_t` | index in local dictionary. |

**LMX result type:** `int`.

```c
extern ZIP_EXPORT int zip_entry_openbyindex ( struct zip_t * zip , size_t index )
```

Opens a new entry by index in the zip archive.

This function is only valid if zip archive was opened in 'r' (readonly)
mode.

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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT; bundled miniz retains MIT and Unlicense notices. Execution: NOT_RUN. Source prerequisites: Имена файлов/архива и режим CLI задаются аргументами.

**Call shape [`zip_entry_openbyindex`](../archive.lm2#L656):**

```lm2
archive\kuba_zip\zip_entry_openbyindex(input_zip input_index)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zip.c:2019](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-2019)

Source: [zip.h:267](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L267) · [zip.h:278](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L278) · [unzipcli.c:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/kuba_zip/cmd/unzipcli.c#L138)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: kuba_zip: zip_entry_openbyindex](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L278)


<a id="method-capi_b9101252565df1f9"></a>
## `zip_entry_opencasesensitive`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zip` | `@struct_zip_t` | zip archive handler. |
| `entryname` | `const_char_ptr` | an entry name in local dictionary (case sensitive). |

**LMX result type:** `int`.

```c
extern ZIP_EXPORT int zip_entry_opencasesensitive ( struct zip_t * zip , const char * entryname )
```

Opens an entry by name in the zip archive.

For zip archive opened in 'w' or 'a' mode the function will append
a new entry. In readonly mode the function tries to locate the entry
in global dictionary (case sensitive).

**Result:** the return code - 0 on success, negative number (< 0) on error.

**Call shape [`zip_entry_opencasesensitive`](../archive.lm2#L548):**

```lm2
archive\kuba_zip\zip_entry_opencasesensitive(input_zip input_entryname)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zip.c:2015](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-2015)

Source: [zip.h:252](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L252) · [zip.h:264](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L264)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: kuba_zip: zip_entry_opencasesensitive](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L264)


<a id="method-capi_4f17861b68c605b4"></a>
## `zip_entry_read`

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

Extracts the current zip entry into output buffer.

The function allocates sufficient memory for a output buffer.

**Result:** the return code - the number of bytes actually read on success.
Otherwise a negative number (< 0) on error.

note: remember to release memory allocated for a output buffer.
for large entries, please take a look at zip_entry_extract function.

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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT; bundled miniz retains MIT and Unlicense notices. Execution: NOT_RUN. Source prerequisites: Имена файлов/архива и режим CLI задаются аргументами.

**Call shape [`zip_entry_read`](../archive.lm2#L619):**

```lm2
archive\kuba_zip\zip_entry_read(input_zip input_buf input_bufsize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zip.c:2679](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-2679)

Source: [zip.h:418](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L418) · [zip.h:433](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L433) · [unzipcli.c:235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/kuba_zip/cmd/unzipcli.c#L235)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: kuba_zip: zip_entry_read](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L433)


<a id="method-capi_f65ca532064869ff"></a>
## `zip_entry_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zip` | `@struct_zip_t` | zip archive handler. |

**LMX result type:** `ulonglong`.

```c
extern ZIP_EXPORT unsigned long long zip_entry_size ( struct zip_t * zip )
```

Returns the uncompressed size of the current zip entry. Alias for zip_entry_uncomp_size (for backward compatibility).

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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT; bundled miniz retains MIT and Unlicense notices. Execution: NOT_RUN. Source prerequisites: Имена файлов/архива и режим CLI задаются аргументами.

**Call shape [`zip_entry_size`](../archive.lm2#L814):**

```lm2
archive\kuba_zip\zip_entry_size(input_zip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zip.c:2381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-2381)

Source: [zip.h:334](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L334) · [zip.h:342](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L342) · [unzipcli.c:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/kuba_zip/cmd/unzipcli.c#L147)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: kuba_zip: zip_entry_size](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L342)


<a id="method-capi_229c88073ab9303c"></a>
## `zip_entry_uncomp_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zip` | `@struct_zip_t` | zip archive handler. |

**LMX result type:** `ulonglong`.

```c
extern ZIP_EXPORT unsigned long long zip_entry_uncomp_size ( struct zip_t * zip )
```

Returns the uncompressed size of the current zip entry.

**Result:** the uncompressed size in bytes.

**Call shape [`zip_entry_uncomp_size`](../archive.lm2#L821):**

```lm2
archive\kuba_zip\zip_entry_uncomp_size(input_zip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zip.c:2385](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-2385)

Source: [zip.h:344](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L344) · [zip.h:351](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L351)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: kuba_zip: zip_entry_uncomp_size](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L351)


<a id="method-capi_7a31ad0555924465"></a>
## `zip_entry_write`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zip` | `@struct_zip_t` | zip archive handler. |
| `buf` | `const_void_ptr` | input buffer. |
| `bufsize` | `size_t` | input buffer size (in bytes). |

**LMX result type:** `int`.

```c
extern ZIP_EXPORT int zip_entry_write ( struct zip_t * zip , const void * buf , size_t bufsize )
```

Compresses an input buffer for the current zip entry.

**Result:** the return code - 0 on success, negative number (< 0) on error.

**Call shape [`zip_entry_write`](../archive.lm2#L585):**

```lm2
archive\kuba_zip\zip_entry_write(input_zip input_buf input_bufsize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zip.c:2407](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-2407)

Source: [zip.h:392](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L392) · [zip.h:401](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L401)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: kuba_zip: zip_entry_write](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L401)


<a id="method-capi_d77a201e748c0329"></a>
## `zip_extract`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zipname` | `const_char_ptr` | zip archive file. |
| `dir` | `const_char_ptr` | output directory. |
| `on_extract_entry` | `zip_extract_on_extract_entry_callback` | on extract callback. |
| `arg` | `@` | opaque pointer. |

**LMX result type:** `int`.

```c
extern ZIP_EXPORT int zip_extract ( const char * zipname , const char * dir , int ( * on_extract_entry ) ( const char * filename , void * arg ) , void * arg )
```

Extracts a zip archive file into directory.

If on_extract_entry is not NULL, the callback will be called after
successfully extracted each zip entry.
Returning a negative value from the callback will cause abort and return an
error. The last argument (void *arg) is optional, which you can use to pass
data to the on_extract_entry callback.

**Result:** the return code - 0 on success, negative number (< 0) on error.

**Call shape [`zip_extract`](../archive.lm2#L313):**

```lm2
archive\kuba_zip\zip_extract(input_zipname input_dir input_on_extract_entry input_arg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zip.c:3382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-3382)

Source: [zip.h:706](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L706) · [zip.h:722](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L722)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: kuba_zip: zip_extract](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L722)


<a id="method-capi_530dcb56943e3feb"></a>
## `zip_is64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zip` | `@struct_zip_t` | zip archive handler. |

**LMX result type:** `int`.

```c
extern ZIP_EXPORT int zip_is64 ( struct zip_t * zip )
```

Determines if the archive has a zip64 end of central directory headers.

**Result:** the return code - 1 (true), 0 (false), negative number (< 0) on
error.

**Call shape [`zip_is64`](../archive.lm2#L752):**

```lm2
archive\kuba_zip\zip_is64(input_zip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zip.c:1708](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-1708)

Source: [zip.h:218](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L218) · [zip.h:226](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L226)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: kuba_zip: zip_is64](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L226)


<a id="method-capi_9d75fc1847b88a41"></a>
## `zip_offset`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zip` | `@struct_zip_t` | zip archive handler. |
| `offset` | `@uint64_t` | zip header offset. |

**LMX result type:** `int`.

```c
extern ZIP_EXPORT int zip_offset ( struct zip_t * zip , uint64_t * offset )
```

Returns the offset in the stream where the zip header is located.

**Result:** the return code - 0 if successful, negative number (< 0) on error.

**Call shape [`zip_offset`](../archive.lm2#L642):**

```lm2
archive\kuba_zip\zip_offset(input_zip input_offset)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zip.c:1717](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-1717)

Source: [zip.h:228](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L228) · [zip.h:236](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L236)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: kuba_zip: zip_offset](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L236)


<a id="method-capi_04eb4cc70b84b6f0"></a>
## `zip_open`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zipname` | `const_char_ptr` | zip archive file name. |
| `level` | `int` | compression level (0-9 are the standard zlib-style levels). |
| `mode` | `char` | file access mode. - 'r': opens a file for reading/extracting (the file must exists). - 'w': creates an empty file for writing. - 'a': appends to an existing archive. |

**LMX result type:** `@struct_zip_t`.

```c
extern ZIP_EXPORT struct zip_t * zip_open ( const char * zipname , int level , char mode )
```

Opens zip archive with compression level using the given mode.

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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT; bundled miniz retains MIT and Unlicense notices. Execution: NOT_RUN. Source prerequisites: Имена файлов/архива и режим CLI задаются аргументами.

**Call shape [`zip_open`](../archive.lm2#L330):**

```lm2
archive\kuba_zip\zip_open(input_zipname input_level input_mode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zip.c:1482](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-1482)

Source: [zip.h:147](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L147) · [zip.h:159](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L159) · [unzipcli.c:336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/kuba_zip/cmd/unzipcli.c#L336)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: kuba_zip: zip_open](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L159)


<a id="method-capi_91cecfc8b91873e3"></a>
## `zip_open_with_password`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zipname` | `const_char_ptr` | zip archive file name. |
| `level` | `int` | compression level (0-9 are the standard zlib-style levels). |
| `mode` | `char` | file access mode ('r', 'w', 'a'). |
| `password` | `const_char_ptr` | the password for encryption (write) or decryption (read). Pass NULL for no encryption. |

**LMX result type:** `@struct_zip_t`.

```c
extern ZIP_EXPORT struct zip_t * zip_open_with_password ( const char * zipname , int level , char mode , const char * password )
```

Opens zip archive with a password for encryption/decryption using Traditional PKWARE Encryption.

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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT; bundled miniz retains MIT and Unlicense notices. Execution: NOT_RUN. Source prerequisites: Имена файлов/архива и режим CLI задаются аргументами.

**Call shape [`zip_open_with_password`](../archive.lm2#L349):**

```lm2
archive\kuba_zip\zip_open_with_password(input_zipname input_level input_mode input_password)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zip.c:1587](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-1587)

Source: [zip.h:179](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L179) · [zip.h:191](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L191) · [unzipcli.c:334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/kuba_zip/cmd/unzipcli.c#L334)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: kuba_zip: zip_open_with_password](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L191)


<a id="method-capi_4c9bd5bcf68436db"></a>
## `zip_open_with_password_and_error`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zipname` | `const_char_ptr` | zip archive file name. |
| `level` | `int` | compression level (0-9 are the standard zlib-style levels). |
| `mode` | `char` | file access mode ('r', 'w', 'a'). |
| `password` | `const_char_ptr` | the password for encryption (write) or decryption (read). Pass NULL for no encryption. |
| `errnum` | `@int` | 0 on success, negative number (< 0) on error. |

**LMX result type:** `@struct_zip_t`.

```c
extern ZIP_EXPORT struct zip_t * zip_open_with_password_and_error ( const char * zipname , int level , char mode , const char * password , int * errnum )
```

Opens zip archive with a password, additionally returning an error code.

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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT; bundled miniz retains MIT and Unlicense notices. Execution: NOT_RUN. Source prerequisites: Имена файлов/архива и режим CLI задаются аргументами.

**Call shape [`zip_open_with_password_and_error`](../archive.lm2#L370):**

```lm2
archive\kuba_zip\zip_open_with_password_and_error(input_zipname input_level input_mode input_password input_errnum)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zip.c:1594](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-1594)

Source: [zip.h:195](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L195) · [zip.h:208](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L208) · [zipcli.c:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/kuba_zip/cmd/zipcli.c#L102)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: kuba_zip: zip_open_with_password_and_error](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L208)


<a id="method-capi_91d8527519970d95"></a>
## `zip_openwitherror`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zipname` | `const_char_ptr` | zip archive file name. |
| `level` | `int` | compression level (0-9 are the standard zlib-style levels). |
| `mode` | `char` | file access mode. - 'r': opens a file for reading/extracting (the file must exists). - 'w': creates an empty file for writing. - 'a': appends to an existing archive. |
| `errnum` | `@int` | 0 on success, negative number (< 0) on error. |

**LMX result type:** `@struct_zip_t`.

```c
extern ZIP_EXPORT struct zip_t * zip_openwitherror ( const char * zipname , int level , char mode , int * errnum )
```

Opens zip archive with compression level using the given mode. The function additionally returns @param errnum -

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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT; bundled miniz retains MIT and Unlicense notices. Execution: NOT_RUN. Source prerequisites: Имена файлов/архива и режим CLI задаются аргументами.

**Call shape [`zip_openwitherror`](../archive.lm2#L389):**

```lm2
archive\kuba_zip\zip_openwitherror(input_zipname input_level input_mode input_errnum)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zip.c:1487](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-1487)

Source: [zip.h:162](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L162) · [zip.h:177](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L177) · [zipcli.c:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/kuba_zip/cmd/zipcli.c#L105)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: kuba_zip: zip_openwitherror](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L177)


<a id="method-capi_852d4628b1e51572"></a>
## `zip_stream_close`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zip` | `@struct_zip_t` | zip archive handler. |

```c
extern ZIP_EXPORT void zip_stream_close ( struct zip_t * zip )
```

Close zip archive releases resources.

**Native result:** `void`.

**Call shape [`zip_stream_close`](../archive.lm2#L842):**

```lm2
archive\kuba_zip\zip_stream_close(input_zip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zip.c:3207](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-3207)

Source: [zip.h:636](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L636) · [zip.h:643](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L643)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: kuba_zip: zip_stream_close](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L643)


<a id="method-capi_3e8e7542a5e49038"></a>
## `zip_stream_copy`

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

Copy zip archive stream output buffer.

**Result:** copy size

**Call shape [`zip_stream_copy`](../archive.lm2#L628):**

```lm2
archive\kuba_zip\zip_stream_copy(input_zip input_buf input_bufsize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zip.c:3176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-3176)

Source: [zip.h:624](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L624) · [zip.h:633](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L633)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: kuba_zip: zip_stream_copy](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L633)


<a id="method-capi_4fa962875eff8aa2"></a>
## `zip_stream_extract`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `const_char_ptr` | zip archive stream. |
| `size` | `size_t` | stream size. |
| `dir` | `const_char_ptr` | output directory. |
| `on_extract` | `zip_stream_extract_on_extract_callback` | on extract callback. |
| `arg` | `@` | opaque pointer. |

**LMX result type:** `int`.

```c
extern ZIP_EXPORT int zip_stream_extract ( const char * stream , size_t size , const char * dir , int ( * on_extract ) ( const char * filename , void * arg ) , void * arg )
```

Extracts a zip archive stream into directory.

If on_extract is not NULL, the callback will be called after
successfully extracted each zip entry.
Returning a negative value from the callback will cause abort and return an
error. The last argument (void *arg) is optional, which you can use to pass
data to the on_extract callback.

**Result:** the return code - 0 on success, negative number (< 0) on error.

**Call shape [`zip_stream_extract`](../archive.lm2#L409):**

```lm2
archive\kuba_zip\zip_stream_extract(input_stream input_size input_dir input_on_extract input_arg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zip.c:3039](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-3039)

Source: [zip.h:545](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L545) · [zip.h:563](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L563)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: kuba_zip: zip_stream_extract](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L563)


<a id="method-capi_6cf5f7a2e65c7a2d"></a>
## `zip_stream_open`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `const_char_ptr` | zip archive stream. |
| `size` | `size_t` | stream size. |
| `level` | `int` | compression level (0-9 are the standard zlib-style levels). |
| `mode` | `char` | file access mode. - 'r': opens a file for reading/extracting (the file must exists). - 'w': creates an empty file for writing. - 'd': deletes entries from an existing archive. The caller retains ownership of the stream buffer. Use zip_stream_copy() to obtain the modified archive. |

**LMX result type:** `@struct_zip_t`.

```c
extern ZIP_EXPORT struct zip_t * zip_stream_open ( const char * stream , size_t size , int level , char mode )
```

Opens zip archive stream into memory.

**Result:** the zip archive handler or NULL on error

**Call shape [`zip_stream_open`](../archive.lm2#L429):**

```lm2
archive\kuba_zip\zip_stream_open(input_stream input_size input_level input_mode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zip.c:3059](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-3059)

Source: [zip.h:569](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L569) · [zip.h:584](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L584)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: kuba_zip: zip_stream_open](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L584)


<a id="method-capi_f55c5dab39ed07d4"></a>
## `zip_stream_open_with_password`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `const_char_ptr` | zip archive stream. |
| `size` | `size_t` | stream size. |
| `level` | `int` | compression level (0-9 are the standard zlib-style levels). |
| `mode` | `char` | file access mode ('r', 'w', 'd'). |
| `password` | `const_char_ptr` | the password for encryption/decryption. Pass NULL for none. |

**LMX result type:** `@struct_zip_t`.

```c
extern ZIP_EXPORT struct zip_t * zip_stream_open_with_password ( const char * stream , size_t size , int level , char mode , const char * password )
```

Opens zip archive stream into memory with a password.

**Result:** the zip archive handler or NULL on error

**Call shape [`zip_stream_open_with_password`](../archive.lm2#L449):**

```lm2
archive\kuba_zip\zip_stream_open_with_password(input_stream input_size input_level input_mode input_password)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zip.c:3065](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-3065)

Source: [zip.h:587](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L587) · [zip.h:599](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L599)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: kuba_zip: zip_stream_open_with_password](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L599)


<a id="method-capi_954666ac4401e4b1"></a>
## `zip_stream_openwitherror`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `const_char_ptr` | zip archive stream. |
| `size` | `size_t` | stream size.* |
| `level` | `int` | compression level (0-9 are the standard zlib-style levels). |
| `mode` | `char` | file access mode. - 'r': opens a file for reading/extracting (the file must exists). - 'w': creates an empty file for writing. - 'd': deletes entries from an existing archive. The caller retains ownership of the stream buffer. Use zip_stream_copy() to obtain the modified archive. |
| `errnum` | `@int` | 0 on success, negative number (< 0) on error. |

**LMX result type:** `@struct_zip_t`.

```c
extern ZIP_EXPORT struct zip_t * zip_stream_openwitherror ( const char * stream , size_t size , int level , char mode , int * errnum )
```

Opens zip archive stream into memory. The function additionally returns @param errnum -

**Result:** the zip archive handler or NULL on error

**Call shape [`zip_stream_openwitherror`](../archive.lm2#L471):**

```lm2
archive\kuba_zip\zip_stream_openwitherror(input_stream input_size input_level input_mode input_errnum)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zip.c:3077](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-3077)

Source: [zip.h:602](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L602) · [zip.h:619](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L619)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: kuba_zip: zip_stream_openwitherror](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L619)


<a id="method-capi_28d1d364fc475166"></a>
## `zip_strerror`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `errnum` | `int` | error number |

**LMX result type:** `const_char_ptr`.

```c
extern ZIP_EXPORT const char * zip_strerror ( int errnum )
```

Looks up the error message string corresponding to an error number.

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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT; bundled miniz retains MIT and Unlicense notices. Execution: NOT_RUN. Source prerequisites: Имена файлов/архива и режим CLI задаются аргументами.

**Call shape [`zip_strerror`](../archive.lm2#L279):**

```lm2
archive\kuba_zip\zip_strerror(input_errnum)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zip.c:355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=en#line-355)

Source: [zip.h:131](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L131) · [zip.h:137](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L137) · [zipcli.c:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/kuba_zip/cmd/zipcli.c#L109)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: kuba_zip: zip_strerror](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L137)
