# storage_extra:flashdb — method reference

Pinned source version: `2.2.99 header version at pinned snapshot`. License: Apache-2.0.

<a id="example"></a>
## LMX example · `fdb_calc_crc32`

Compute the FlashDB checksum of the nine ASCII bytes `123456789`. Start a new calculation at zero.

```lm2
RecordChecksum:
    const: @: bytes
    return: uint32_t
    run:
        uint32_t: initial := 0
        size_t: count := 9
        return: db\flash\flashdb\fdb_calc_crc32(initial bytes count)
```

The result is `0xCBF43926`. Use the same nine bytes when comparing the record after a read.

[`fdb_calc_crc32`](#method-capi_53cb14645e095a52)

## Practical examples

- [Keep a FlashDB setting across reopenings](#scenario-more_data_flashdb_key)

## Function examples

[`fdb_kv_iterate`](#worked-capi_2ad149b4b16779bc) · [`fdb_kv_set_default`](#worked-capi_628fca2eb651acab) · [`fdb_tsl_max_blob_count`](#worked-capi_f546146fef060058)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_4a16a46d0f1341e9"></a>
## `fdb_blob_make`

blob API

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `blob` | `fdb_blob_t` | blob object |
| `value_buf` | `const: @` | value buffer |
| `buf_len` | `size_t` | buffer length |

**LMX result type:** `fdb_blob_t`.

```c
fdb_blob_t fdb_blob_make ( fdb_blob_t blob , const void * value_buf , size_t buf_len )
```

**Result:** new blob object

**Call shape [`fdb_blob_make`](../db.lm2#L15824):**

```lm2
db\flash\flashdb\fdb_blob_make(input_blob input_value_buf input_buf_len)
```

<details>
<summary>Details from the library documentation</summary>

Make a blob object.

</details>

**C implementation:** [fdb_utils.c:221](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_utils.c&lang=en#line-221)

Source: [fdb_utils.c:212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_utils.c&lang=en#line-212) · [flashdb.h:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-44) · [LMX adapter: db.lm2:15813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15813) · [flashdb.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-45) · [LMX adapter: db.lm2:15813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15813)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Key–value database](https://en.wikipedia.org/wiki/Key%E2%80%93value_database) · [C source: flashdb.h:45 (flashdb: fdb_blob_make)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-45) · [LMX adapter: db.lm2:15813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15813)


<a id="method-capi_3d736e02188a006b"></a>
## `fdb_blob_read`

Read the blob object in database.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `db` | `fdb_db_t` | database object |
| `blob` | `fdb_blob_t` | blob object |

**LMX result type:** `size_t`.

```c
size_t fdb_blob_read ( fdb_db_t db , fdb_blob_t blob )
```

**Result:** read length

**Call shape [`fdb_blob_read`](../db.lm2#L15838):**

```lm2
db\flash\flashdb\fdb_blob_read(input_db input_blob)
```

**C implementation:** [fdb_utils.c:237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_utils.c&lang=en#line-237)

Source: [fdb_utils.c:229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_utils.c&lang=en#line-229) · [flashdb.h:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-46) · [LMX adapter: db.lm2:15829](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15829)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Key–value database](https://en.wikipedia.org/wiki/Key%E2%80%93value_database) · [C source: flashdb.h:46 (flashdb: fdb_blob_read)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-46) · [LMX adapter: db.lm2:15829](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15829)


<a id="method-capi_53cb14645e095a52"></a>
## `fdb_calc_crc32`

fdb_utils.c

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `crc` | `uint32_t` | accumulated CRC32 value, must be 0 on first call |
| `buf` | `const: @` | buffer to calculate CRC32 value for |
| `size` | `size_t` | bytes in buffer |

**LMX result type:** `uint32_t`.

```c
uint32_t fdb_calc_crc32 ( uint32_t crc , const void * buf , size_t size )
```

**Result:** calculated CRC32 value

**Call shape [`fdb_calc_crc32`](../db.lm2#L16188):**

```lm2
db\flash\flashdb\fdb_calc_crc32(input_crc input_buf input_size)
```

<details>
<summary>Details from the library documentation</summary>

Calculate the CRC32 value of a memory buffer.

</details>

**C implementation:** [fdb_utils.c:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_utils.c&lang=en#line-77)

Source: [fdb_utils.c:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_utils.c&lang=en#line-68) · [flashdb.h:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-73) · [LMX adapter: db.lm2:16177](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16177) · [flashdb.h:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-74) · [LMX adapter: db.lm2:16177](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16177)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Key–value database](https://en.wikipedia.org/wiki/Key%E2%80%93value_database) · [C source: flashdb.h:74 (flashdb: fdb_calc_crc32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-74) · [LMX adapter: db.lm2:16177](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16177)


<a id="method-capi_98e496e51cb69bb3"></a>
## `fdb_kv_del`

Delete an KV.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `db` | `fdb_kvdb_t` | database object |
| `key` | `const: @char` | KV name |

**LMX result type:** `fdb_err_t`.

```c
fdb_err_t fdb_kv_del ( fdb_kvdb_t db , const char * key )
```

**Result:** result

**Call shape [`fdb_kv_del`](../db.lm2#L15880):**

```lm2
db\flash\flashdb\fdb_kv_del(input_db input_key)
```

**C implementation:** [fdb_kvdb.c:1337](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=en#line-1337)

Source: [fdb_kvdb.c:1329](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=en#line-1329) · [flashdb.h:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-53) · [LMX adapter: db.lm2:15871](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15871)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Key–value database](https://en.wikipedia.org/wiki/Key%E2%80%93value_database) · [C source: flashdb.h:53 (flashdb: fdb_kv_del)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-53) · [LMX adapter: db.lm2:15871](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15871)


<a id="method-capi_3fc2f12d82f1df10"></a>
## `fdb_kv_get`

Get an KV value by key name.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `db` | `fdb_kvdb_t` | database object |
| `key` | `const: @char` | KV name |

**LMX result type:** `@char`.

```c
char * fdb_kv_get ( fdb_kvdb_t db , const char * key )
```

**Result:** value

**Call shape [`fdb_kv_get`](../db.lm2#L15893):**

```lm2
db\flash\flashdb\fdb_kv_get(input_db input_key)
```

<details>
<summary>Details from the library documentation</summary>

note: this function is NOT supported reentrant
note: this function is DEPRECATED

</details>

**C implementation:** [fdb_kvdb.c:792](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=en#line-792)

Source: [fdb_kvdb.c:781](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=en#line-781) · [flashdb.h:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-50) · [LMX adapter: db.lm2:15884](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15884)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Key–value database](https://en.wikipedia.org/wiki/Key%E2%80%93value_database) · [C source: flashdb.h:50 (flashdb: fdb_kv_get)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-50) · [LMX adapter: db.lm2:15884](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15884)


<a id="method-capi_1b5fc2e51410825f"></a>
## `fdb_kv_get_blob`

Get a blob KV value by key name.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `db` | `fdb_kvdb_t` | database object |
| `key` | `const: @char` | KV name |
| `blob` | `fdb_blob_t` | blob object |

**LMX result type:** `size_t`.

```c
size_t fdb_kv_get_blob ( fdb_kvdb_t db , const char * key , fdb_blob_t blob )
```

**Result:** the actually get size on successful

**Call shape [`fdb_kv_get_blob`](../db.lm2#L15960):**

```lm2
db\flash\flashdb\fdb_kv_get_blob(input_db input_key input_blob)
```

**C implementation:** [fdb_kvdb.c:761](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=en#line-761)

Source: [fdb_kvdb.c:752](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=en#line-752) · [flashdb.h:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-52) · [LMX adapter: db.lm2:15949](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15949)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Key–value database](https://en.wikipedia.org/wiki/Key%E2%80%93value_database) · [C source: flashdb.h:52 (flashdb: fdb_kv_get_blob)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-52) · [LMX adapter: db.lm2:15949](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15949)


<a id="method-capi_35b1e5bc84f6024a"></a>
## `fdb_kv_get_obj`

Get a KV object by key name

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `db` | `fdb_kvdb_t` | database object |
| `key` | `const: @char` | KV name |
| `kv` | `fdb_kv_t` | KV object |

**LMX result type:** `fdb_kv_t`.

```c
fdb_kv_t fdb_kv_get_obj ( fdb_kvdb_t db , const char * key , fdb_kv_t kv )
```

**Result:** KV object when is not NULL

**Call shape [`fdb_kv_get_obj`](../db.lm2#L15976):**

```lm2
db\flash\flashdb\fdb_kv_get_obj(input_db input_key input_kv)
```

**C implementation:** [fdb_kvdb.c:715](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=en#line-715)

Source: [fdb_kvdb.c:706](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=en#line-706) · [flashdb.h:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-54) · [LMX adapter: db.lm2:15965](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15965)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Key–value database](https://en.wikipedia.org/wiki/Key%E2%80%93value_database) · [C source: flashdb.h:54 (flashdb: fdb_kv_get_obj)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-54) · [LMX adapter: db.lm2:15965](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15965)


<a id="method-capi_2ad149b4b16779bc"></a>
## `fdb_kv_iterate`

The KV database iterator.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `db` | `fdb_kvdb_t` | database object |
| `itr` | `fdb_kv_iterator_t` | the iterator structure |

**LMX result type:** `native_bool`.

```c
bool fdb_kv_iterate ( fdb_kvdb_t db , fdb_kv_iterator_t itr )
```

**Result:** false if iteration is ended, true if iteration is not ended.

**Call shape [`fdb_kv_iterate`](../db.lm2#L16003):**

```lm2
db\flash\flashdb\fdb_kv_iterate(input_db input_itr)
```

<a id="worked-capi_2ad149b4b16779bc"></a>
**LMX example · `fdb_kv_iterate`**

Walk the database using an initialized iterator. Count one entry for every successful step.

```lm2
size_t: count := 0
while: db\flash\flashdb\fdb_kv_iterate(store iterator)
    count += 1
```

The function returns false once there are no more entries. For an empty database the count stays at zero.

**C implementation:** [fdb_kvdb.c:1946](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=en#line-1946)

Source: [fdb_kvdb.c:1938](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=en#line-1938) · [flashdb.h:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-59) · [LMX adapter: db.lm2:15994](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15994)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Key–value database](https://en.wikipedia.org/wiki/Key%E2%80%93value_database) · [C source: flashdb.h:59 (flashdb: fdb_kv_iterate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-59) · [LMX adapter: db.lm2:15994](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15994)


<a id="method-capi_815edbea5ceb9f87"></a>
## `fdb_kv_iterator_init`

The KV database initialization.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `db` | `fdb_kvdb_t` | database object |
| `itr` | `fdb_kv_iterator_t` | iterator structure to be initialized |

**LMX result type:** `fdb_kv_iterator_t`.

```c
fdb_kv_iterator_t fdb_kv_iterator_init ( fdb_kvdb_t db , fdb_kv_iterator_t itr )
```

**Result:** pointer to the iterator initialized.

**Call shape [`fdb_kv_iterator_init`](../db.lm2#L15990):**

```lm2
db\flash\flashdb\fdb_kv_iterator_init(input_db input_itr)
```

**C implementation:** [fdb_kvdb.c:1924](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=en#line-1924)

Source: [fdb_kvdb.c:1916](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=en#line-1916) · [flashdb.h:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-58) · [LMX adapter: db.lm2:15981](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15981)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Key–value database](https://en.wikipedia.org/wiki/Key%E2%80%93value_database) · [C source: flashdb.h:58 (flashdb: fdb_kv_iterator_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-58) · [LMX adapter: db.lm2:15981](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15981)


<a id="method-capi_d2bff7ccd8c25c97"></a>
## `fdb_kv_print`

Print all KV.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `db` | `fdb_kvdb_t` | database object |

```c
void fdb_kv_print ( fdb_kvdb_t db )
```

**Native result:** `void`.

**Call shape [`fdb_kv_print`](../db.lm2#L15715):**

```lm2
db\flash\flashdb\fdb_kv_print(input_db)
```

**C implementation:** [fdb_kvdb.c:1553](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=en#line-1553)

Source: [fdb_kvdb.c:1548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=en#line-1548) · [flashdb.h:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-57) · [LMX adapter: db.lm2:15710](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15710)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Key–value database](https://en.wikipedia.org/wiki/Key%E2%80%93value_database) · [C source: flashdb.h:57 (flashdb: fdb_kv_print)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-57) · [LMX adapter: db.lm2:15710](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15710)


<a id="method-capi_06c2c98d9b511577"></a>
## `fdb_kv_set`

Key-Value API like a KV DB

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `db` | `fdb_kvdb_t` | database object |
| `key` | `const: @char` | KV name |
| `value` | `const: @char` | KV value |

**LMX result type:** `fdb_err_t`.

```c
fdb_err_t fdb_kv_set ( fdb_kvdb_t db , const char * key , const char * value )
```

**Result:** result

**Call shape [`fdb_kv_set`](../db.lm2#L15909):**

```lm2
db\flash\flashdb\fdb_kv_set(input_db input_key input_value)
```

<details>
<summary>Details from the library documentation</summary>

Set a string KV. If it value is NULL, delete it.
If not find it in flash, then create it.

</details>

**C implementation:** [fdb_kvdb.c:1431](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=en#line-1431)

Source: [fdb_kvdb.c:1421](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=en#line-1421) · [flashdb.h:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-48) · [LMX adapter: db.lm2:15898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15898) · [flashdb.h:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-49) · [LMX adapter: db.lm2:15898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15898)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Key–value database](https://en.wikipedia.org/wiki/Key%E2%80%93value_database) · [C source: flashdb.h:49 (flashdb: fdb_kv_set)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-49) · [LMX adapter: db.lm2:15898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15898)

<a id="scenario-more_data_flashdb_key"></a>
**Keep a FlashDB setting across reopenings**

Enable FlashDB’s file mode with four 4096-byte sectors. Store mode=auto and close the database so that reopening checks persisted data.

```lm3
include: "../bindings/db.lm2"
include: "../bindings/standard.lm2"
include: "../bindings/extensions/storage_extra_flashdb.lm2"

FlashdbKey:
    return: int
    run:
        FlashdbNative\Database: database
        db\flash\flashdb\struct_fdb_default_kv: defaults
        Standard\memset(@database, 0, sizeof(database))
        Standard\memset(@defaults, 0, sizeof(defaults))
        uint32_t: sectorSize := 4096
        uint32_t: maximumSize := 16384
        native_bool: fileMode := true
        db\flash\fdb_kvdb_control(@database, FlashdbNative\FDB_KVDB_CTRL_SET_SEC_SIZE(), @sectorSize)
        db\flash\fdb_kvdb_control(@database, FlashdbNative\FDB_KVDB_CTRL_SET_MAX_SIZE(), @maximumSize)
        db\flash\fdb_kvdb_control(@database, FlashdbNative\FDB_KVDB_CTRL_SET_FILE_MODE(), @fileMode)
        Standard\assert(db\flash\fdb_kvdb_init(@database, "example", ".", @defaults, 0) = FlashdbNative\FDB_NO_ERR())
        Standard\assert(db\flash\fdb_kv_set(@database, "mode", "auto") = FlashdbNative\FDB_NO_ERR())
        Standard\assert(db\flash\fdb_kvdb_deinit(@database) = FlashdbNative\FDB_NO_ERR())
        Standard\memset(@database, 0, sizeof(database))
        db\flash\fdb_kvdb_control(@database, FlashdbNative\FDB_KVDB_CTRL_SET_SEC_SIZE(), @sectorSize)
        db\flash\fdb_kvdb_control(@database, FlashdbNative\FDB_KVDB_CTRL_SET_MAX_SIZE(), @maximumSize)
        db\flash\fdb_kvdb_control(@database, FlashdbNative\FDB_KVDB_CTRL_SET_FILE_MODE(), @fileMode)
        Standard\assert(db\flash\fdb_kvdb_init(@database, "example", ".", @defaults, 0) = FlashdbNative\FDB_NO_ERR())
        const: @char: value := db\flash\fdb_kv_get(@database, "mode")
        Standard\assert(value != 0 && Standard\strcmp(value, "auto") = 0)
        Standard\assert(db\flash\fdb_kvdb_check(@database) = FlashdbNative\FDB_NO_ERR() && db\flash\fdb_kvdb_deinit(@database) = FlashdbNative\FDB_NO_ERR())
        [32]char: path
        int: i := 0
        while: i < 4
            Standard\assert(FlashdbNative\storageFileName(path, length(path), i) > 0)
            Standard\remove(@path[0])
            i := i + 1
        Standard\puts("FlashDB after reopen: mode=auto")
        return: 0
```

After reopening, mode is still auto and the database integrity check succeeds. The returned string belongs to the database; read it before closing and remove the example’s files.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_flashdb_key.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_flashdb_key.lm3&lang=en&ref=main#line-1)


<a id="method-capi_70bb472b684b63b9"></a>
## `fdb_kv_set_blob`

Set a blob KV. If it blob value is NULL, delete it. If not find it in flash, then create it.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `db` | `fdb_kvdb_t` | database object |
| `key` | `const: @char` | KV name |
| `blob` | `fdb_blob_t` | blob object |

**LMX result type:** `fdb_err_t`.

```c
fdb_err_t fdb_kv_set_blob ( fdb_kvdb_t db , const char * key , fdb_blob_t blob )
```

**Result:** result

**Call shape [`fdb_kv_set_blob`](../db.lm2#L15945):**

```lm2
db\flash\flashdb\fdb_kv_set_blob(input_db input_key input_blob)
```

**C implementation:** [fdb_kvdb.c:1401](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=en#line-1401)

Source: [fdb_kvdb.c:1391](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=en#line-1391) · [flashdb.h:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-51) · [LMX adapter: db.lm2:15934](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15934)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Key–value database](https://en.wikipedia.org/wiki/Key%E2%80%93value_database) · [C source: flashdb.h:51 (flashdb: fdb_kv_set_blob)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-51) · [LMX adapter: db.lm2:15934](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15934)


<a id="method-capi_628fca2eb651acab"></a>
## `fdb_kv_set_default`

recovery all KV to default.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `db` | `fdb_kvdb_t` | database object |

**LMX result type:** `fdb_err_t`.

```c
fdb_err_t fdb_kv_set_default ( fdb_kvdb_t db )
```

**Result:** result

**Call shape [`fdb_kv_set_default`](../db.lm2#L15692):**

```lm2
db\flash\flashdb\fdb_kv_set_default(input_db)
```

<a id="worked-capi_628fca2eb651acab"></a>
**LMX example · `fdb_kv_set_default`**

Restore the defaults in a test database after checking the settings. This operation replaces saved entries.

```lm2
db\flash\flashdb\fdb_err_t: status := db\flash\flashdb\fdb_kv_set_default(testStore)
int: restored := status = 0
```

A zero status confirms that the defaults were restored. The next test can then rely on the initial settings.

**C implementation:** [fdb_kvdb.c:1494](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=en#line-1494)

Source: [fdb_kvdb.c:1488](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=en#line-1488) · [flashdb.h:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-56) · [LMX adapter: db.lm2:15685](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15685)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Key–value database](https://en.wikipedia.org/wiki/Key%E2%80%93value_database) · [C source: flashdb.h:56 (flashdb: fdb_kv_set_default)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-56) · [LMX adapter: db.lm2:15685](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15685)


<a id="method-capi_c205c0f8b5997740"></a>
## `fdb_kv_to_blob`

Convert the KV object to blob object

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `kv` | `fdb_kv_t` | KV object |
| `blob` | `fdb_blob_t` | blob object |

**LMX result type:** `fdb_blob_t`.

```c
fdb_blob_t fdb_kv_to_blob ( fdb_kv_t kv , fdb_blob_t blob )
```

**Result:** new blob object

**Call shape [`fdb_kv_to_blob`](../db.lm2#L15866):**

```lm2
db\flash\flashdb\fdb_kv_to_blob(input_kv input_blob)
```

**C implementation:** [fdb_kvdb.c:743](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=en#line-743)

Source: [fdb_kvdb.c:735](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=en#line-735) · [flashdb.h:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-55) · [LMX adapter: db.lm2:15857](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15857)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Key–value database](https://en.wikipedia.org/wiki/Key%E2%80%93value_database) · [C source: flashdb.h:55 (flashdb: fdb_kv_to_blob)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-55) · [LMX adapter: db.lm2:15857](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15857)


<a id="method-capi_779431ee1686438b"></a>
## `fdb_kvdb_check`

The database inergrity check

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `db` | `fdb_kvdb_t` | database object |

**LMX result type:** `fdb_err_t`.

```c
fdb_err_t fdb_kvdb_check ( fdb_kvdb_t db )
```

**Result:** result, FDB_NO_ERR: check OK

**Call shape [`fdb_kvdb_check`](../db.lm2#L15699):**

```lm2
db\flash\flashdb\fdb_kvdb_check(input_db)
```

**C implementation:** [fdb_kvdb.c:2003](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=en#line-2003)

Source: [fdb_kvdb.c:1996](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=en#line-1996) · [flashdb.h:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-37) · [LMX adapter: db.lm2:15685](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15685)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Key–value database](https://en.wikipedia.org/wiki/Key%E2%80%93value_database) · [C source: flashdb.h:37 (flashdb: fdb_kvdb_check)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-37) · [LMX adapter: db.lm2:15685](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15685)


<a id="method-capi_a5f7f34f4267829a"></a>
## `fdb_kvdb_control`

This function will get or set some options of the database

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `db` | `fdb_kvdb_t` | database object |
| `cmd` | `int` | the control command |
| `arg` | `@` | the argument |

```c
void fdb_kvdb_control ( fdb_kvdb_t db , int cmd , void * arg )
```

**Native result:** `void`.

**Call shape [`fdb_kvdb_control`](../db.lm2#L16017):**

```lm2
db\flash\flashdb\fdb_kvdb_control(input_db input_cmd input_arg)
```

**C implementation:** [fdb_kvdb.c:1743](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=en#line-1743)

Source: [fdb_kvdb.c:1736](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=en#line-1736) · [flashdb.h:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-36) · [LMX adapter: db.lm2:16008](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16008)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Key–value database](https://en.wikipedia.org/wiki/Key%E2%80%93value_database) · [C source: flashdb.h:36 (flashdb: fdb_kvdb_control)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-36) · [LMX adapter: db.lm2:16008](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16008)


<a id="method-capi_6806010c766cf349"></a>
## `fdb_kvdb_deinit`

The KV database initialization.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `db` | `fdb_kvdb_t` | database object |

**LMX result type:** `fdb_err_t`.

```c
fdb_err_t fdb_kvdb_deinit ( fdb_kvdb_t db )
```

**Result:** result

**Call shape [`fdb_kvdb_deinit`](../db.lm2#L15706):**

```lm2
db\flash\flashdb\fdb_kvdb_deinit(input_db)
```

**C implementation:** [fdb_kvdb.c:1906](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=en#line-1906)

Source: [fdb_kvdb.c:1899](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=en#line-1899) · [flashdb.h:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-38) · [LMX adapter: db.lm2:15685](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15685)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Key–value database](https://en.wikipedia.org/wiki/Key%E2%80%93value_database) · [C source: flashdb.h:38 (flashdb: fdb_kvdb_deinit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-38) · [LMX adapter: db.lm2:15685](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15685)


<a id="method-capi_8a77e48d180e5fbd"></a>
## `fdb_kvdb_init`

FlashDB database API

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `db` | `fdb_kvdb_t` | database object |
| `name` | `const: @char` | database name |
| `path` | `const: @char` | FAL mode: partition name, file mode: database saved directory path |
| `default_kv` | `@struct_fdb_default_kv` | the default KV set @see fdb_default_kv |
| `user_data` | `@` | user data |

**LMX result type:** `fdb_err_t`.

```c
fdb_err_t fdb_kvdb_init ( fdb_kvdb_t db , const char * name , const char * path , struct fdb_default_kv * default_kv , void * user_data )
```

**Result:** result

**Call shape [`fdb_kvdb_init`](../db.lm2#L15929):**

```lm2
db\flash\flashdb\fdb_kvdb_init(input_db input_name input_path input_default_kv input_user_data)
```

<details>
<summary>Details from the library documentation</summary>

The KV database initialization.

</details>

**C implementation:** [fdb_kvdb.c:1811](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=en#line-1811)

Source: [fdb_kvdb.c:1800](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=en#line-1800) · [flashdb.h:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-33) · [LMX adapter: db.lm2:15914](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15914) · [flashdb.h:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-34) · [LMX adapter: db.lm2:15914](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15914)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Key–value database](https://en.wikipedia.org/wiki/Key%E2%80%93value_database) · [C source: flashdb.h:34 (flashdb: fdb_kvdb_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-34) · [LMX adapter: db.lm2:15914](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15914)


<a id="method-capi_53d690312f4cd225"></a>
## `fdb_tsdb_control`

This function will get or set some options of the database

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `db` | `fdb_tsdb_t` | database object |
| `cmd` | `int` | the control command |
| `arg` | `@` | the argument |

```c
void fdb_tsdb_control ( fdb_tsdb_t db , int cmd , void * arg )
```

**Native result:** `void`.

**Call shape [`fdb_tsdb_control`](../db.lm2#L16158):**

```lm2
db\flash\flashdb\fdb_tsdb_control(input_db input_cmd input_arg)
```

**C implementation:** [fdb_tsdb.c:940](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=en#line-940)

Source: [fdb_tsdb.c:933](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=en#line-933) · [flashdb.h:41](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-41) · [LMX adapter: db.lm2:16149](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16149)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Key–value database](https://en.wikipedia.org/wiki/Key%E2%80%93value_database) · [C source: flashdb.h:41 (flashdb: fdb_tsdb_control)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-41) · [LMX adapter: db.lm2:16149](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16149)


<a id="method-capi_f2202867f1de65bf"></a>
## `fdb_tsdb_deinit`

The time series database deinitialization.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `db` | `fdb_tsdb_t` | database object |

**LMX result type:** `fdb_err_t`.

```c
fdb_err_t fdb_tsdb_deinit ( fdb_tsdb_t db )
```

**Result:** result

**Call shape [`fdb_tsdb_deinit`](../db.lm2#L15747):**

```lm2
db\flash\flashdb\fdb_tsdb_deinit(input_db)
```

**C implementation:** [fdb_tsdb.c:1114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=en#line-1114)

Source: [fdb_tsdb.c:1107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=en#line-1107) · [flashdb.h:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-42) · [LMX adapter: db.lm2:15740](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15740)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Key–value database](https://en.wikipedia.org/wiki/Key%E2%80%93value_database) · [C source: flashdb.h:42 (flashdb: fdb_tsdb_deinit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-42) · [LMX adapter: db.lm2:15740](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15740)


<a id="method-capi_ca803d6e3eef0857"></a>
## `fdb_tsdb_init`

The time series database initialization.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `db` | `fdb_tsdb_t` | database object |
| `name` | `const: @char` | database name |
| `path` | `const: @char` | FAL mode: partition name, file mode: database saved directory path |
| `get_time` | `fdb_get_time` | get current time function |
| `max_len` | `size_t` | maximum length of each log |
| `user_data` | `@` | user data |

**LMX result type:** `fdb_err_t`.

```c
fdb_err_t fdb_tsdb_init ( fdb_tsdb_t db , const char * name , const char * path , fdb_get_time get_time , size_t max_len , void * user_data )
```

**Result:** result

**Call shape [`fdb_tsdb_init`](../db.lm2#L16039):**

```lm2
db\flash\flashdb\fdb_tsdb_init(input_db input_name input_path input_get_time input_max_len input_user_data)
```

**C implementation:** [fdb_tsdb.c:1020](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=en#line-1020)

Source: [fdb_tsdb.c:1008](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=en#line-1008) · [flashdb.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-39) · [LMX adapter: db.lm2:16022](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16022)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Key–value database](https://en.wikipedia.org/wiki/Key%E2%80%93value_database) · [C source: flashdb.h:39 (flashdb: fdb_tsdb_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-39) · [LMX adapter: db.lm2:16022](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16022)


<a id="method-capi_623cac68d2242bb3"></a>
## `fdb_tsl_append`

Time series log API like a TSDB

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `db` | `fdb_tsdb_t` | database object |
| `blob` | `fdb_blob_t` | log blob data |

**LMX result type:** `fdb_err_t`.

```c
fdb_err_t fdb_tsl_append ( fdb_tsdb_t db , fdb_blob_t blob )
```

**Result:** result

**Call shape [`fdb_tsl_append`](../db.lm2#L16053):**

```lm2
db\flash\flashdb\fdb_tsl_append(input_db input_blob)
```

<details>
<summary>Details from the library documentation</summary>

Append a new log to TSDB.

</details>

**C implementation:** [fdb_tsdb.c:509](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=en#line-509)

Source: [fdb_tsdb.c:501](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=en#line-501) · [flashdb.h:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-61) · [LMX adapter: db.lm2:16044](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16044) · [flashdb.h:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-62) · [LMX adapter: db.lm2:16044](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16044)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Key–value database](https://en.wikipedia.org/wiki/Key%E2%80%93value_database) · [C source: flashdb.h:62 (flashdb: fdb_tsl_append)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-62) · [LMX adapter: db.lm2:16044](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16044)


<a id="method-capi_6bd71d10c64285be"></a>
## `fdb_tsl_append_with_ts`

Append a new log to TSDB with specific timestamp.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `db` | `fdb_tsdb_t` | database object |
| `blob` | `fdb_blob_t` | log blob data |
| `timestamp` | `fdb_time_t` | Application-supplied timestamp assigned to the new time-series log record, in the configured fdb_time_t time domain. † |

**LMX result type:** `fdb_err_t`.

```c
fdb_err_t fdb_tsl_append_with_ts ( fdb_tsdb_t db , fdb_blob_t blob , fdb_time_t timestamp )
```

**Result:** result

**Call shape [`fdb_tsl_append_with_ts`](../db.lm2#L16070):**

```lm2
db\flash\flashdb\fdb_tsl_append_with_ts(input_db input_blob input_timestamp)
```

**C implementation:** [fdb_tsdb.c:533](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=en#line-533)

Source: [fdb_tsdb.c:525](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=en#line-525) · [flashdb.h:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-63) · [LMX adapter: db.lm2:16058](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16058) · [fdb_tsdb.c:525](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=en#line-525)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Key–value database](https://en.wikipedia.org/wiki/Key%E2%80%93value_database) · [C source: flashdb.h:63 (flashdb: fdb_tsl_append_with_ts)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-63) · [LMX adapter: db.lm2:16058](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16058)


<a id="method-capi_ab0d367b26e8894d"></a>
## `fdb_tsl_clean`

Clean all the data in the TSDB.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `db` | `fdb_tsdb_t` | database object |

```c
void fdb_tsl_clean ( fdb_tsdb_t db )
```

**Native result:** `void`.

**Call shape [`fdb_tsl_clean`](../db.lm2#L15768):**

```lm2
db\flash\flashdb\fdb_tsl_clean(input_db)
```

<details>
<summary>Details from the library documentation</summary>

note: It's DANGEROUS. This operation is not reversible.

</details>

**C implementation:** [fdb_tsdb.c:926](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=en#line-926)

Source: [fdb_tsdb.c:919](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=en#line-919) · [flashdb.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-70) · [LMX adapter: db.lm2:15763](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15763)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Key–value database](https://en.wikipedia.org/wiki/Key%E2%80%93value_database) · [C source: flashdb.h:70 (flashdb: fdb_tsl_clean)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-70) · [LMX adapter: db.lm2:15763](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15763)


<a id="method-capi_6895792beda91572"></a>
## `fdb_tsl_iter`

The TSDB iterator for each TSL.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `db` | `fdb_tsdb_t` | database object |
| `cb` | `fdb_tsl_cb` | callback |
| `cb_arg` | `@` | callback argument |

```c
void fdb_tsl_iter ( fdb_tsdb_t db , fdb_tsl_cb cb , void * cb_arg )
```

**Native result:** `void`.

**Call shape [`fdb_tsl_iter`](../db.lm2#L16120):**

```lm2
db\flash\flashdb\fdb_tsl_iter(input_db input_cb input_cb_arg)
```

**C implementation:** [fdb_tsdb.c:556](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=en#line-556)

Source: [fdb_tsdb.c:549](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=en#line-549) · [flashdb.h:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-64) · [LMX adapter: db.lm2:16111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16111)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Key–value database](https://en.wikipedia.org/wiki/Key%E2%80%93value_database) · [C source: flashdb.h:64 (flashdb: fdb_tsl_iter)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-64) · [LMX adapter: db.lm2:16111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16111)


<a id="method-capi_7079b27bf2efbd99"></a>
## `fdb_tsl_iter_by_time`

The TSDB iterator for each TSL by timestamp.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `db` | `fdb_tsdb_t` | database object |
| `from` | `fdb_time_t` | starting timestamp. It will be a reverse iterator when ending timestamp less than starting timestamp |
| `to` | `fdb_time_t` | ending timestamp |
| `cb` | `fdb_tsl_cb` | callback |
| `cb_arg` | `@` | Application context passed to the callback for each visited time-series log record. † |

```c
void fdb_tsl_iter_by_time ( fdb_tsdb_t db , fdb_time_t from , fdb_time_t to , fdb_tsl_cb cb , void * cb_arg )
```

**Native result:** `void`.

**Call shape [`fdb_tsl_iter_by_time`](../db.lm2#L16089):**

```lm2
db\flash\flashdb\fdb_tsl_iter_by_time(input_db input_from input_to input_cb input_cb_arg)
```

**C implementation:** [fdb_tsdb.c:691](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=en#line-691)

Source: [fdb_tsdb.c:682](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=en#line-682) · [flashdb.h:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-66) · [LMX adapter: db.lm2:16075](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16075) · [fdb_tsdb.c:682](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=en#line-682)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Key–value database](https://en.wikipedia.org/wiki/Key%E2%80%93value_database) · [C source: flashdb.h:66 (flashdb: fdb_tsl_iter_by_time)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-66) · [LMX adapter: db.lm2:16075](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16075)


<a id="method-capi_6eb072a33ab15218"></a>
## `fdb_tsl_iter_reverse`

The TSDB iterator for each TSL.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `db` | `fdb_tsdb_t` | database object |
| `cb` | `fdb_tsl_cb` | callback |
| `cb_arg` | `@` | Application context passed to the callback for each visited time-series log record. † |

```c
void fdb_tsl_iter_reverse ( fdb_tsdb_t db , fdb_tsl_cb cb , void * cb_arg )
```

**Native result:** `void`.

**Call shape [`fdb_tsl_iter_reverse`](../db.lm2#L16128):**

```lm2
db\flash\flashdb\fdb_tsl_iter_reverse(input_db input_cb input_cb_arg)
```

**C implementation:** [fdb_tsdb.c:606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=en#line-606)

Source: [fdb_tsdb.c:599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=en#line-599) · [flashdb.h:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-65) · [LMX adapter: db.lm2:16111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16111) · [fdb_tsdb.c:599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=en#line-599)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Key–value database](https://en.wikipedia.org/wiki/Key%E2%80%93value_database) · [C source: flashdb.h:65 (flashdb: fdb_tsl_iter_reverse)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-65) · [LMX adapter: db.lm2:16111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16111)


<a id="method-capi_f546146fef060058"></a>
## `fdb_tsl_max_blob_count`

Get the maximum number of blobs that a TSL can hold, assuming all blobs are max_len (or FDB_TSDB_FIXED_BLOB_SIZE if defined).

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `db` | `fdb_tsdb_t` | database object |

**LMX result type:** `size_t`.

```c
size_t fdb_tsl_max_blob_count ( fdb_tsdb_t db )
```

**Result:** the database capacity

**Call shape [`fdb_tsl_max_blob_count`](../db.lm2#L15759):**

```lm2
db\flash\flashdb\fdb_tsl_max_blob_count(input_db)
```

<a id="worked-capi_f546146fef060058"></a>
**LMX example · `fdb_tsl_max_blob_count`**

A log receives one reading per minute. Check whether its total capacity covers a day if each reading uses the maximum allowed space.

```lm2
size_t: minutes := 1440
size_t: capacity := db\flash\flashdb\fdb_tsl_max_blob_count(logStore)
int: fullDay := capacity >= minutes
```

One day requires 1,440 entries. The capacity estimate covers the entire log, including space already in use.

**C implementation:** [fdb_tsdb.c:814](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=en#line-814)

Source: [fdb_tsdb.c:807](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=en#line-807) · [flashdb.h:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-68) · [LMX adapter: db.lm2:15751](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15751)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Key–value database](https://en.wikipedia.org/wiki/Key%E2%80%93value_database) · [C source: flashdb.h:68 (flashdb: fdb_tsl_max_blob_count)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-68) · [LMX adapter: db.lm2:15751](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15751)


<a id="method-capi_bd98824c7c76f034"></a>
## `fdb_tsl_query_count`

Query some TSL's count by timestamp and status.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `db` | `fdb_tsdb_t` | database object |
| `from` | `fdb_time_t` | starting timestamp |
| `to` | `fdb_time_t` | ending timestamp |
| `status` | `fdb_tsl_status_t` | status |

**LMX result type:** `size_t`.

```c
size_t fdb_tsl_query_count ( fdb_tsdb_t db , fdb_time_t from , fdb_time_t to , fdb_tsl_status_t status )
```

**Native result:** `size_t`.

**Call shape [`fdb_tsl_query_count`](../db.lm2#L16106):**

```lm2
db\flash\flashdb\fdb_tsl_query_count(input_db input_from input_to input_status)
```

**C implementation:** [fdb_tsdb.c:790](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=en#line-790)

Source: [fdb_tsdb.c:782](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=en#line-782) · [flashdb.h:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-67) · [LMX adapter: db.lm2:16094](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16094)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Key–value database](https://en.wikipedia.org/wiki/Key%E2%80%93value_database) · [C source: flashdb.h:67 (flashdb: fdb_tsl_query_count)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-67) · [LMX adapter: db.lm2:16094](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16094)


<a id="method-capi_42139e95233cfaf0"></a>
## `fdb_tsl_set_status`

Set the TSL status.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `db` | `fdb_tsdb_t` | database object |
| `tsl` | `fdb_tsl_t` | TSL object |
| `status` | `fdb_tsl_status_t` | status |

**LMX result type:** `fdb_err_t`.

```c
fdb_err_t fdb_tsl_set_status ( fdb_tsdb_t db , fdb_tsl_t tsl , fdb_tsl_status_t status )
```

**Result:** result

**Call shape [`fdb_tsl_set_status`](../db.lm2#L16144):**

```lm2
db\flash\flashdb\fdb_tsl_set_status(input_db input_tsl input_status)
```

**C implementation:** [fdb_tsdb.c:838](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=en#line-838)

Source: [fdb_tsdb.c:829](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=en#line-829) · [flashdb.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-69) · [LMX adapter: db.lm2:16133](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16133)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Key–value database](https://en.wikipedia.org/wiki/Key%E2%80%93value_database) · [C source: flashdb.h:69 (flashdb: fdb_tsl_set_status)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-69) · [LMX adapter: db.lm2:16133](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16133)


<a id="method-capi_b78d80e43a83c1f6"></a>
## `fdb_tsl_to_blob`

Convert the TSL object to blob object

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tsl` | `fdb_tsl_t` | TSL object |
| `blob` | `fdb_blob_t` | blob object |

**LMX result type:** `fdb_blob_t`.

```c
fdb_blob_t fdb_tsl_to_blob ( fdb_tsl_t tsl , fdb_blob_t blob )
```

**Result:** new blob object

**Call shape [`fdb_tsl_to_blob`](../db.lm2#L16172):**

```lm2
db\flash\flashdb\fdb_tsl_to_blob(input_tsl input_blob)
```

**C implementation:** [fdb_tsdb.c:857](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=en#line-857)

Source: [fdb_tsdb.c:849](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=en#line-849) · [flashdb.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-71) · [LMX adapter: db.lm2:16163](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16163)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Key–value database](https://en.wikipedia.org/wiki/Key%E2%80%93value_database) · [C source: flashdb.h:71 (flashdb: fdb_tsl_to_blob)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=en#line-71) · [LMX adapter: db.lm2:16163](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16163)


<a id="method-capi_7623fd8e8d7d9abc"></a>
## `lmx_fdb_set_callbacks`

Set before initialization; use native typed fields, never void

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `db` | `fdb_db_t` | FlashDB database instance whose concurrency callbacks are configured. † |
| `lock` | `lmx_fdb_callback` | Callback acquiring the database lock before a protected FlashDB operation. † |
| `unlock` | `lmx_fdb_callback` | Callback releasing the database lock after a protected FlashDB operation. † |

```c
static inline void lmx_fdb_set_callbacks ( fdb_db_t db , lmx_fdb_callback lock , lmx_fdb_callback unlock )
```

**Native result:** `void`.

**Call shape [`lmx_fdb_set_callbacks`](../db.lm2#L15852):**

```lm2
db\flash\flashdb\lmx_fdb_set_callbacks(input_db input_lock input_unlock)
```

**Implementation in header:** [lmx_flashdb_callbacks.h:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fstorage_extra%2Fconfig%2Flmx_flashdb_callbacks.h&lang=en#line-7) · [LMX adapter: db.lm2:15843](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15843)

Source: [lmx_flashdb_callbacks.h:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fstorage_extra%2Fconfig%2Flmx_flashdb_callbacks.h&lang=en#line-6) · [LMX adapter: db.lm2:15843](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15843) · [lmx_flashdb_callbacks.h:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fstorage_extra%2Fconfig%2Flmx_flashdb_callbacks.h&lang=en#line-7) · [LMX adapter: db.lm2:15843](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-15843)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Key–value database](https://en.wikipedia.org/wiki/Key%E2%80%93value_database) · [Repository: flashdb](https://github.com/armink/FlashDB)
