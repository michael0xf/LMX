# storage_extra:flashdb — method reference

Pinned source version: `2.2.99 header version at pinned snapshot`. License: Apache-2.0.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

<a id="method-capi_4a16a46d0f1341e9"></a>
## `fdb_blob_make`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `blob` | `fdb_blob_t` | blob object |
| `value_buf` | `const void *` | value buffer |
| `buf_len` | `size_t` | buffer length |

```c
fdb_blob_t fdb_blob_make ( fdb_blob_t blob , const void * value_buf , size_t buf_len )
```

blob API

Make a blob object.

**Result:** new blob object

**Call shape:**

```lm2
db\flash\flashdb\fdb_blob_make(blob := input_blob; value_buf := input_value_buf; buf_len := input_buf_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fdb_utils.c:212](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_utils.c#L212) · [flashdb.h:44](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L44) · [flashdb.h:45](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L45)


<a id="method-capi_3d736e02188a006b"></a>
## `fdb_blob_read`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `db` | `fdb_db_t` | database object |
| `blob` | `fdb_blob_t` | blob object |

```c
size_t fdb_blob_read ( fdb_db_t db , fdb_blob_t blob )
```

Read the blob object in database.

**Result:** read length

**Call shape:**

```lm2
db\flash\flashdb\fdb_blob_read(db := input_db; blob := input_blob)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fdb_utils.c:229](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_utils.c#L229) · [flashdb.h:46](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L46)


<a id="method-capi_53cb14645e095a52"></a>
## `fdb_calc_crc32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `crc` | `uint32_t` | accumulated CRC32 value, must be 0 on first call |
| `buf` | `const void *` | buffer to calculate CRC32 value for |
| `size` | `size_t` | bytes in buffer |

```c
uint32_t fdb_calc_crc32 ( uint32_t crc , const void * buf , size_t size )
```

fdb_utils.c

Calculate the CRC32 value of a memory buffer.

**Result:** calculated CRC32 value

**Call shape:**

```lm2
db\flash\flashdb\fdb_calc_crc32(crc := input_crc; buf := input_buf; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fdb_utils.c:68](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_utils.c#L68) · [flashdb.h:73](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L73) · [flashdb.h:74](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L74)


<a id="method-capi_98e496e51cb69bb3"></a>
## `fdb_kv_del`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `db` | `fdb_kvdb_t` | database object |
| `key` | `const char *` | KV name |

```c
fdb_err_t fdb_kv_del ( fdb_kvdb_t db , const char * key )
```

Delete an KV.

**Result:** result

**Call shape:**

```lm2
db\flash\flashdb\fdb_kv_del(db := input_db; key := input_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fdb_kvdb.c:1329](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_kvdb.c#L1329) · [flashdb.h:53](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L53)


<a id="method-capi_3fc2f12d82f1df10"></a>
## `fdb_kv_get`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `db` | `fdb_kvdb_t` | database object |
| `key` | `const char *` | KV name |

```c
char * fdb_kv_get ( fdb_kvdb_t db , const char * key )
```

Get an KV value by key name.

**Result:** value

note: this function is NOT supported reentrant
note: this function is DEPRECATED

**Call shape:**

```lm2
db\flash\flashdb\fdb_kv_get(db := input_db; key := input_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fdb_kvdb.c:781](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_kvdb.c#L781) · [flashdb.h:50](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L50)


<a id="method-capi_1b5fc2e51410825f"></a>
## `fdb_kv_get_blob`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `db` | `fdb_kvdb_t` | database object |
| `key` | `const char *` | KV name |
| `blob` | `fdb_blob_t` | blob object |

```c
size_t fdb_kv_get_blob ( fdb_kvdb_t db , const char * key , fdb_blob_t blob )
```

Get a blob KV value by key name.

**Result:** the actually get size on successful

**Call shape:**

```lm2
db\flash\flashdb\fdb_kv_get_blob(db := input_db; key := input_key; blob := input_blob)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fdb_kvdb.c:752](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_kvdb.c#L752) · [flashdb.h:52](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L52)


<a id="method-capi_35b1e5bc84f6024a"></a>
## `fdb_kv_get_obj`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `db` | `fdb_kvdb_t` | database object |
| `key` | `const char *` | KV name |
| `kv` | `fdb_kv_t` | KV object |

```c
fdb_kv_t fdb_kv_get_obj ( fdb_kvdb_t db , const char * key , fdb_kv_t kv )
```

Get a KV object by key name

**Result:** KV object when is not NULL

**Call shape:**

```lm2
db\flash\flashdb\fdb_kv_get_obj(db := input_db; key := input_key; kv := input_kv)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fdb_kvdb.c:706](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_kvdb.c#L706) · [flashdb.h:54](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L54)


<a id="method-capi_2ad149b4b16779bc"></a>
## `fdb_kv_iterate`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `db` | `fdb_kvdb_t` | database object |
| `itr` | `fdb_kv_iterator_t` | the iterator structure |

```c
bool fdb_kv_iterate ( fdb_kvdb_t db , fdb_kv_iterator_t itr )
```

The KV database iterator.

**Result:** false if iteration is ended, true if iteration is not ended.

**Call shape:**

```lm2
db\flash\flashdb\fdb_kv_iterate(db := input_db; itr := input_itr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fdb_kvdb.c:1938](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_kvdb.c#L1938) · [flashdb.h:59](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L59)


<a id="method-capi_815edbea5ceb9f87"></a>
## `fdb_kv_iterator_init`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `db` | `fdb_kvdb_t` | database object |
| `itr` | `fdb_kv_iterator_t` | iterator structure to be initialized |

```c
fdb_kv_iterator_t fdb_kv_iterator_init ( fdb_kvdb_t db , fdb_kv_iterator_t itr )
```

The KV database initialization.

**Result:** pointer to the iterator initialized.

**Call shape:**

```lm2
db\flash\flashdb\fdb_kv_iterator_init(db := input_db; itr := input_itr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fdb_kvdb.c:1916](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_kvdb.c#L1916) · [flashdb.h:58](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L58)


<a id="method-capi_d2bff7ccd8c25c97"></a>
## `fdb_kv_print`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `db` | `fdb_kvdb_t` | database object |

```c
void fdb_kv_print ( fdb_kvdb_t db )
```

Print all KV.

**Native result:** `void`.

**Call shape:**

```lm2
db\flash\flashdb\fdb_kv_print(db := input_db)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fdb_kvdb.c:1548](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_kvdb.c#L1548) · [flashdb.h:57](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L57)


<a id="method-capi_06c2c98d9b511577"></a>
## `fdb_kv_set`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `db` | `fdb_kvdb_t` | database object |
| `key` | `const char *` | KV name |
| `value` | `const char *` | KV value |

```c
fdb_err_t fdb_kv_set ( fdb_kvdb_t db , const char * key , const char * value )
```

Key-Value API like a KV DB

Set a string KV. If it value is NULL, delete it.
If not find it in flash, then create it.

**Result:** result

**Call shape:**

```lm2
db\flash\flashdb\fdb_kv_set(db := input_db; key := input_key; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fdb_kvdb.c:1421](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_kvdb.c#L1421) · [flashdb.h:48](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L48) · [flashdb.h:49](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L49)


<a id="method-capi_70bb472b684b63b9"></a>
## `fdb_kv_set_blob`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `db` | `fdb_kvdb_t` | database object |
| `key` | `const char *` | KV name |
| `blob` | `fdb_blob_t` | blob object |

```c
fdb_err_t fdb_kv_set_blob ( fdb_kvdb_t db , const char * key , fdb_blob_t blob )
```

Set a blob KV. If it blob value is NULL, delete it. If not find it in flash, then create it.

**Result:** result

**Call shape:**

```lm2
db\flash\flashdb\fdb_kv_set_blob(db := input_db; key := input_key; blob := input_blob)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fdb_kvdb.c:1391](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_kvdb.c#L1391) · [flashdb.h:51](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L51)


<a id="method-capi_628fca2eb651acab"></a>
## `fdb_kv_set_default`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `db` | `fdb_kvdb_t` | database object |

```c
fdb_err_t fdb_kv_set_default ( fdb_kvdb_t db )
```

recovery all KV to default.

**Result:** result

**Call shape:**

```lm2
db\flash\flashdb\fdb_kv_set_default(db := input_db)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fdb_kvdb.c:1488](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_kvdb.c#L1488) · [flashdb.h:56](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L56)


<a id="method-capi_c205c0f8b5997740"></a>
## `fdb_kv_to_blob`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `kv` | `fdb_kv_t` | KV object |
| `blob` | `fdb_blob_t` | blob object |

```c
fdb_blob_t fdb_kv_to_blob ( fdb_kv_t kv , fdb_blob_t blob )
```

Convert the KV object to blob object

**Result:** new blob object

**Call shape:**

```lm2
db\flash\flashdb\fdb_kv_to_blob(kv := input_kv; blob := input_blob)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fdb_kvdb.c:735](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_kvdb.c#L735) · [flashdb.h:55](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L55)


<a id="method-capi_779431ee1686438b"></a>
## `fdb_kvdb_check`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `db` | `fdb_kvdb_t` | database object |

```c
fdb_err_t fdb_kvdb_check ( fdb_kvdb_t db )
```

The database inergrity check

**Result:** result, FDB_NO_ERR: check OK

**Call shape:**

```lm2
db\flash\flashdb\fdb_kvdb_check(db := input_db)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fdb_kvdb.c:1996](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_kvdb.c#L1996) · [flashdb.h:37](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L37)


<a id="method-capi_a5f7f34f4267829a"></a>
## `fdb_kvdb_control`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `db` | `fdb_kvdb_t` | database object |
| `cmd` | `int` | the control command |
| `arg` | `void *` | the argument |

```c
void fdb_kvdb_control ( fdb_kvdb_t db , int cmd , void * arg )
```

This function will get or set some options of the database

**Native result:** `void`.

**Call shape:**

```lm2
db\flash\flashdb\fdb_kvdb_control(db := input_db; cmd := input_cmd; arg := input_arg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fdb_kvdb.c:1736](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_kvdb.c#L1736) · [flashdb.h:36](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L36)


<a id="method-capi_6806010c766cf349"></a>
## `fdb_kvdb_deinit`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `db` | `fdb_kvdb_t` | database object |

```c
fdb_err_t fdb_kvdb_deinit ( fdb_kvdb_t db )
```

The KV database initialization.

**Result:** result

**Call shape:**

```lm2
db\flash\flashdb\fdb_kvdb_deinit(db := input_db)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fdb_kvdb.c:1899](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_kvdb.c#L1899) · [flashdb.h:38](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L38)


<a id="method-capi_8a77e48d180e5fbd"></a>
## `fdb_kvdb_init`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `db` | `fdb_kvdb_t` | database object |
| `name` | `const char *` | database name |
| `path` | `const char *` | FAL mode: partition name, file mode: database saved directory path |
| `default_kv` | `struct fdb_default_kv *` | the default KV set @see fdb_default_kv |
| `user_data` | `void *` | user data |

```c
fdb_err_t fdb_kvdb_init ( fdb_kvdb_t db , const char * name , const char * path , struct fdb_default_kv * default_kv , void * user_data )
```

FlashDB database API

The KV database initialization.

**Result:** result

**Call shape:**

```lm2
db\flash\flashdb\fdb_kvdb_init(db := input_db; name := input_name; path := input_path; default_kv := input_default_kv; user_data := input_user_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fdb_kvdb.c:1800](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_kvdb.c#L1800) · [flashdb.h:33](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L33) · [flashdb.h:34](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L34)


<a id="method-capi_53d690312f4cd225"></a>
## `fdb_tsdb_control`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `db` | `fdb_tsdb_t` | database object |
| `cmd` | `int` | the control command |
| `arg` | `void *` | the argument |

```c
void fdb_tsdb_control ( fdb_tsdb_t db , int cmd , void * arg )
```

This function will get or set some options of the database

**Native result:** `void`.

**Call shape:**

```lm2
db\flash\flashdb\fdb_tsdb_control(db := input_db; cmd := input_cmd; arg := input_arg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fdb_tsdb.c:933](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_tsdb.c#L933) · [flashdb.h:41](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L41)


<a id="method-capi_f2202867f1de65bf"></a>
## `fdb_tsdb_deinit`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `db` | `fdb_tsdb_t` | database object |

```c
fdb_err_t fdb_tsdb_deinit ( fdb_tsdb_t db )
```

The time series database deinitialization.

**Result:** result

**Call shape:**

```lm2
db\flash\flashdb\fdb_tsdb_deinit(db := input_db)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fdb_tsdb.c:1107](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_tsdb.c#L1107) · [flashdb.h:42](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L42)


<a id="method-capi_ca803d6e3eef0857"></a>
## `fdb_tsdb_init`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `db` | `fdb_tsdb_t` | database object |
| `name` | `const char *` | database name |
| `path` | `const char *` | FAL mode: partition name, file mode: database saved directory path |
| `get_time` | `fdb_get_time` | get current time function |
| `max_len` | `size_t` | maximum length of each log |
| `user_data` | `void *` | user data |

```c
fdb_err_t fdb_tsdb_init ( fdb_tsdb_t db , const char * name , const char * path , fdb_get_time get_time , size_t max_len , void * user_data )
```

The time series database initialization.

**Result:** result

**Call shape:**

```lm2
db\flash\flashdb\fdb_tsdb_init(db := input_db; name := input_name; path := input_path; get_time := input_get_time; max_len := input_max_len; user_data := input_user_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fdb_tsdb.c:1008](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_tsdb.c#L1008) · [flashdb.h:39](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L39)


<a id="method-capi_623cac68d2242bb3"></a>
## `fdb_tsl_append`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `db` | `fdb_tsdb_t` | database object |
| `blob` | `fdb_blob_t` | log blob data |

```c
fdb_err_t fdb_tsl_append ( fdb_tsdb_t db , fdb_blob_t blob )
```

Time series log API like a TSDB

Append a new log to TSDB.

**Result:** result

**Call shape:**

```lm2
db\flash\flashdb\fdb_tsl_append(db := input_db; blob := input_blob)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fdb_tsdb.c:501](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_tsdb.c#L501) · [flashdb.h:61](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L61) · [flashdb.h:62](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L62)


<a id="method-capi_6bd71d10c64285be"></a>
## `fdb_tsl_append_with_ts`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `db` | `fdb_tsdb_t` | database object |
| `blob` | `fdb_blob_t` | log blob data |
| `timestamp` | `fdb_time_t` | Parameter of the source C declaration. |

```c
fdb_err_t fdb_tsl_append_with_ts ( fdb_tsdb_t db , fdb_blob_t blob , fdb_time_t timestamp )
```

Append a new log to TSDB with specific timestamp.

**Result:** result

**Call shape:**

```lm2
db\flash\flashdb\fdb_tsl_append_with_ts(db := input_db; blob := input_blob; timestamp := input_timestamp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fdb_tsdb.c:525](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_tsdb.c#L525) · [flashdb.h:63](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L63)


<a id="method-capi_ab0d367b26e8894d"></a>
## `fdb_tsl_clean`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `db` | `fdb_tsdb_t` | database object |

```c
void fdb_tsl_clean ( fdb_tsdb_t db )
```

Clean all the data in the TSDB.

**Native result:** `void`.

note: It's DANGEROUS. This operation is not reversible.

**Call shape:**

```lm2
db\flash\flashdb\fdb_tsl_clean(db := input_db)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fdb_tsdb.c:919](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_tsdb.c#L919) · [flashdb.h:70](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L70)


<a id="method-capi_6895792beda91572"></a>
## `fdb_tsl_iter`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `db` | `fdb_tsdb_t` | database object |
| `cb` | `fdb_tsl_cb` | callback |
| `cb_arg` | `void *` | callback argument |

```c
void fdb_tsl_iter ( fdb_tsdb_t db , fdb_tsl_cb cb , void * cb_arg )
```

The TSDB iterator for each TSL.

**Native result:** `void`.

**Call shape:**

```lm2
db\flash\flashdb\fdb_tsl_iter(db := input_db; cb := input_cb; cb_arg := input_cb_arg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fdb_tsdb.c:549](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_tsdb.c#L549) · [flashdb.h:64](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L64)


<a id="method-capi_7079b27bf2efbd99"></a>
## `fdb_tsl_iter_by_time`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `db` | `fdb_tsdb_t` | database object |
| `from` | `fdb_time_t` | starting timestamp. It will be a reverse iterator when ending timestamp less than starting timestamp |
| `to` | `fdb_time_t` | ending timestamp |
| `cb` | `fdb_tsl_cb` | callback |
| `cb_arg` | `void *` | Parameter of the source C declaration. |

```c
void fdb_tsl_iter_by_time ( fdb_tsdb_t db , fdb_time_t from , fdb_time_t to , fdb_tsl_cb cb , void * cb_arg )
```

The TSDB iterator for each TSL by timestamp.

**Native result:** `void`.

**Call shape:**

```lm2
db\flash\flashdb\fdb_tsl_iter_by_time(db := input_db; from := input_from; to := input_to; cb := input_cb; cb_arg := input_cb_arg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fdb_tsdb.c:682](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_tsdb.c#L682) · [flashdb.h:66](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L66)


<a id="method-capi_6eb072a33ab15218"></a>
## `fdb_tsl_iter_reverse`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `db` | `fdb_tsdb_t` | database object |
| `cb` | `fdb_tsl_cb` | callback |
| `cb_arg` | `void *` | Parameter of the source C declaration. |

```c
void fdb_tsl_iter_reverse ( fdb_tsdb_t db , fdb_tsl_cb cb , void * cb_arg )
```

The TSDB iterator for each TSL.

**Native result:** `void`.

**Call shape:**

```lm2
db\flash\flashdb\fdb_tsl_iter_reverse(db := input_db; cb := input_cb; cb_arg := input_cb_arg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fdb_tsdb.c:599](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_tsdb.c#L599) · [flashdb.h:65](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L65)


<a id="method-capi_f546146fef060058"></a>
## `fdb_tsl_max_blob_count`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `db` | `fdb_tsdb_t` | database object |

```c
size_t fdb_tsl_max_blob_count ( fdb_tsdb_t db )
```

Get the maximum number of blobs that a TSL can hold, assuming all blobs are max_len (or FDB_TSDB_FIXED_BLOB_SIZE if defined).

**Result:** the database capacity

**Call shape:**

```lm2
db\flash\flashdb\fdb_tsl_max_blob_count(db := input_db)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fdb_tsdb.c:807](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_tsdb.c#L807) · [flashdb.h:68](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L68)


<a id="method-capi_bd98824c7c76f034"></a>
## `fdb_tsl_query_count`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `db` | `fdb_tsdb_t` | database object |
| `from` | `fdb_time_t` | starting timestamp |
| `to` | `fdb_time_t` | ending timestamp |
| `status` | `fdb_tsl_status_t` | status |

```c
size_t fdb_tsl_query_count ( fdb_tsdb_t db , fdb_time_t from , fdb_time_t to , fdb_tsl_status_t status )
```

Query some TSL's count by timestamp and status.

**Native result:** `size_t`.

**Call shape:**

```lm2
db\flash\flashdb\fdb_tsl_query_count(db := input_db; from := input_from; to := input_to; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fdb_tsdb.c:782](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_tsdb.c#L782) · [flashdb.h:67](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L67)


<a id="method-capi_42139e95233cfaf0"></a>
## `fdb_tsl_set_status`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `db` | `fdb_tsdb_t` | database object |
| `tsl` | `fdb_tsl_t` | TSL object |
| `status` | `fdb_tsl_status_t` | status |

```c
fdb_err_t fdb_tsl_set_status ( fdb_tsdb_t db , fdb_tsl_t tsl , fdb_tsl_status_t status )
```

Set the TSL status.

**Result:** result

**Call shape:**

```lm2
db\flash\flashdb\fdb_tsl_set_status(db := input_db; tsl := input_tsl; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fdb_tsdb.c:829](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_tsdb.c#L829) · [flashdb.h:69](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L69)


<a id="method-capi_b78d80e43a83c1f6"></a>
## `fdb_tsl_to_blob`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tsl` | `fdb_tsl_t` | TSL object |
| `blob` | `fdb_blob_t` | blob object |

```c
fdb_blob_t fdb_tsl_to_blob ( fdb_tsl_t tsl , fdb_blob_t blob )
```

Convert the TSL object to blob object

**Result:** new blob object

**Call shape:**

```lm2
db\flash\flashdb\fdb_tsl_to_blob(tsl := input_tsl; blob := input_blob)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fdb_tsdb.c:849](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_tsdb.c#L849) · [flashdb.h:71](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L71)


<a id="method-capi_7623fd8e8d7d9abc"></a>
## `lmx_fdb_set_callbacks`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `db` | `fdb_db_t` | Parameter of the source C declaration. |
| `lock` | `lmx_fdb_callback` | Parameter of the source C declaration. |
| `unlock` | `lmx_fdb_callback` | Parameter of the source C declaration. |

```c
static inline void lmx_fdb_set_callbacks ( fdb_db_t db , lmx_fdb_callback lock , lmx_fdb_callback unlock )
```

Set before initialization; use native typed fields, never void

**Native result:** `void`.

**Call shape:**

```lm2
db\flash\flashdb\lmx_fdb_set_callbacks(db := input_db; lock := input_lock; unlock := input_unlock)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_flashdb_callbacks.h:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/storage_extra/config/lmx_flashdb_callbacks.h#L6) · [lmx_flashdb_callbacks.h:7](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/storage_extra/config/lmx_flashdb_callbacks.h#L7)
